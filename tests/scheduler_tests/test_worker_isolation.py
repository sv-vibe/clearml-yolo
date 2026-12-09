"""One job's unusable private file must not stop the owner's worker."""

import os
import sys
import time
from collections.abc import Generator
from contextlib import contextmanager
from pathlib import Path

import pytest
from loguru import logger

from cy_queue.adapters.queue.identity import process_birth
from cy_queue.adapters.queue.records import WorkerRecord
from cy_queue.adapters.queue.runtime import QueueProcesses
from cy_queue.adapters.queue.storage import NFSQueueStore
from cy_queue.application.queue import QueueService
from cy_queue.core.queue import GPUObservation, JobSnapshot, PublicJob, WorkerIdentity

pytestmark = pytest.mark.usefixtures("queue_memory")

_SNAPSHOT_WARNING = (
    "WARNING: job-{job} | private snapshot is missing, unreadable or changed; "
    "the worker skips its status and keeps serving the other jobs\n"
)
_SCRIPT = "import sys; from pathlib import Path; (Path(sys.argv[1]) / sys.argv[2]).write_text('ran')"


class _OneGPU:
    def snapshot(self) -> tuple[GPUObservation, ...]:
        return (GPUObservation(uuid="GPU-a", available=True),)


class _NoGPUs:
    def snapshot(self) -> tuple[GPUObservation, ...]:
        return ()


def _snapshot(project: Path, label: str, interpreter: str = sys.executable) -> JobSnapshot:
    return JobSnapshot(
        command="train",
        label=label,
        config_json="{}",
        project_root=str(project),
        cwd=str(project),
        interpreter=interpreter,
        package_version="1",
        package_identity="hash",
    )


def _service(project: Path, inventory: object) -> tuple[QueueService, NFSQueueStore, QueueProcesses]:
    identity = WorkerIdentity(owner_uid=os.geteuid(), host_id="host", boot_id="boot")
    store = NFSQueueStore(project / "queue", identity)
    processes = QueueProcesses(
        store,
        identity,
        local_root=project / "local",
        command_builder=lambda snapshot, _path, _devices: [
            snapshot.interpreter,
            "-c",
            _SCRIPT,
            str(project),
            f"{snapshot.label}.ran",
        ],
    )
    return QueueService(store, inventory, processes, identity), store, processes  # type: ignore[arg-type]


def _status(project: Path, identifier: str, mode: int) -> Path:
    path = project / ".cy" / "queue-status" / f"{identifier}.json"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text('{"progress": "half"}', encoding="utf-8")
    path.chmod(mode)
    return path


@contextmanager
def _warnings() -> Generator[list[str], None, None]:
    messages: list[str] = []
    sink = logger.add(messages.append, format="{level}: {message}", level="WARNING")
    try:
        yield messages
    finally:
        logger.remove(sink)


def _job(store: NFSQueueStore, identifier: str) -> PublicJob:
    return next(job for job in store.view().jobs if job.id == identifier)


def test_worker_fails_faulty_pending_jobs_and_starts_the_healthy_one(tmp_path: Path) -> None:
    service, store, processes = _service(tmp_path, _OneGPU())
    vanished = tmp_path / "removed-python"
    vanished.write_text("#!/bin/false\n", encoding="utf-8")
    archived, changed, gone, healthy = service.submit(
        (
            _snapshot(tmp_path, "archived"),
            _snapshot(tmp_path, "changed"),
            _snapshot(tmp_path, "gone", str(vanished)),
            _snapshot(tmp_path, "healthy"),
        )
    )
    store.update(archived.id, "completed")
    service.archive((archived.id,))
    store.snapshot_path(archived.id).unlink()
    store.snapshot_path(changed.id).write_text("changed", encoding="utf-8")
    vanished.unlink()

    with _warnings() as messages, processes.worker_registration():
        assert service.tick() == 0
        assert _job(store, changed.id).state == "failed"
        assert service.tick() == 0
        assert _job(store, gone.id).state == "failed"
        assert service.tick() == 1
        deadline = time.monotonic() + 20
        while _job(store, healthy.id).state != "completed" or processes.reserved():
            assert time.monotonic() < deadline
            assert service.tick() == 0
            time.sleep(0.05)

    assert (tmp_path / "healthy.ran").read_text(encoding="utf-8") == "ran"
    assert not (tmp_path / "changed.ran").exists()
    assert not (tmp_path / "gone.ran").exists()
    assert _job(store, changed.id).error == (
        "Private queue snapshot hash mismatch; execution refused; submit the job again"
    )
    error = _job(store, gone.id).error
    assert error is not None
    assert error.startswith(f"Cannot probe process supervision in {vanished}: ")
    assert error.endswith("; submit the job again from a working environment")
    assert _job(store, archived.id).state == "completed"
    assert _job(store, healthy.id).error is None
    for job in (changed, gone):
        assert not (store.snapshot_path(job.id).parent / "guardian.json").exists()
    # Each unusable snapshot is reported once, however many polls see it.
    assert sorted(messages) == [_SNAPSHOT_WARNING.format(job=1), _SNAPSHOT_WARNING.format(job=2)]


def test_worker_warns_once_per_cause_and_again_after_the_cause_returns(tmp_path: Path) -> None:
    service, store, _ = _service(tmp_path, _NoGPUs())
    broad, healthy = service.submit((_snapshot(tmp_path, "broad"), _snapshot(tmp_path, "healthy")))
    for job in (broad, healthy):
        store.update(job.id, "completed")
    status = _status(tmp_path, broad.id, 0o644)
    _status(tmp_path, healthy.id, 0o600)
    expected = (
        "WARNING: job-1 | progress file is unreadable, open to other users or too large; "
        "the worker skips its status and keeps serving the other jobs\n"
    )
    with _warnings() as messages:
        assert service.tick() == 0
        assert service.tick() == 0
        assert messages == [expected]
        assert _job(store, broad.id).progress is None
        assert _job(store, healthy.id).progress == "half"
        status.chmod(0o600)
        assert service.tick() == 0
        assert messages == [expected]
        assert _job(store, broad.id).progress == "half"
        status.write_text("x" * 65537, encoding="utf-8")
        assert service.tick() == 0
        assert messages == [expected, expected]
        store.snapshot_path(broad.id).unlink()
        assert service.tick() == 0
    assert messages[2:] == [_SNAPSHOT_WARNING.format(job=1)]


@pytest.mark.parametrize("fault", ["corrupt", "broad"])
def test_unusable_launch_record_sends_only_that_job_to_recovery(tmp_path: Path, fault: str) -> None:
    service, store, processes = _service(tmp_path, _NoGPUs())
    faulty, other = service.submit((_snapshot(tmp_path, "faulty"), _snapshot(tmp_path, "other")))
    assert store.prepare_start(faulty.id, ("GPU-a",), "{}")
    launch = store.snapshot_path(faulty.id).parent / "launch.json"
    if fault == "corrupt":
        launch.write_text("not a record", encoding="utf-8")
        launch.chmod(0o600)
    else:
        launch.write_text("{}", encoding="utf-8")
        launch.chmod(0o644)
    assert processes.refresh() == ()
    recovered = _job(store, faulty.id)
    assert recovered.state == "recovery_required"
    assert recovered.error == "Execution state is uncertain; owner recovery required"
    assert _job(store, other.id).state == "pending"


@pytest.mark.parametrize(
    ("mode", "born_offset", "state"),
    [(0o600, 0, "starting"), (0o644, 0, "recovery_required"), (0o600, 1, "recovery_required")],
    ids=["live-private", "live-open-to-others", "dead-private"],
)
def test_launch_record_keeps_a_job_only_when_private_and_its_launcher_lives(
    tmp_path: Path, mode: int, born_offset: int, state: str
) -> None:
    service, store, processes = _service(tmp_path, _NoGPUs())
    job = service.submit((_snapshot(tmp_path, "launched"),))[0]
    assert store.prepare_start(job.id, ("GPU-a",), "{}")
    born = process_birth(os.getpid())
    assert born is not None
    record = WorkerRecord(identity=store.identity, pid=os.getpid(), born=born + born_offset, heartbeat=time.time())
    launch = store.snapshot_path(job.id).parent / "launch.json"
    launch.write_text(record.model_dump_json(), encoding="utf-8")
    launch.chmod(mode)
    assert processes.refresh() == ()
    assert _job(store, job.id).state == state


def test_start_does_not_fail_a_job_that_changed_after_it_was_selected(tmp_path: Path) -> None:
    service, store, processes = _service(tmp_path, _NoGPUs())
    selected = service.submit((_snapshot(tmp_path, "selected"),))[0]
    store.snapshot_path(selected.id).write_text("changed", encoding="utf-8")
    store.cancel(selected.id)
    assert processes.start(selected, ("GPU-a",)) is False
    current = _job(store, selected.id)
    assert current.state == "cancelled"
    assert current.error == "Job was cancelled before its command started"


def test_shared_record_failure_still_stops_the_worker_poll(tmp_path: Path) -> None:
    service, store, _ = _service(tmp_path, _NoGPUs())
    job = service.submit((_snapshot(tmp_path, "shared"),))[0]
    store.public_path(job.id).write_text('{"protocol":999}', encoding="utf-8")
    with pytest.raises(RuntimeError, match="corrupt"):
        service.tick()
