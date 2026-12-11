"""A YOLO probe trial whose target assignment ran out of memory is never a fitting trial."""

from contextlib import nullcontext
from pathlib import Path
from types import SimpleNamespace
from typing import Any

import pytest

from clearml_yolo.adapters.integrations import probe_worker
from clearml_yolo.adapters.yolo import batch_probe
from clearml_yolo.adapters.yolo.config import native_defaults
from clearml_yolo.application.training_workers import BatchProbeRequest, ProbeRankResult
from test_yolo_probe_precision import _request, restore_native_randomness  # noqa: F401 - isolate native RNG policy

_ARCHITECTURE = {
    "nc": 1,
    "backbone": [[-1, 1, "Conv", [8, 3, 2]]],
    "head": [[[-1], 1, "Detect", ["nc"]]],
}
_TRAINING_IMAGES = 2
_VALIDATION_IMAGES = 4


def _model(*, end2end: bool = False) -> Any:
    from ultralytics.nn.tasks import DetectionModel

    model: Any = DetectionModel(  # type: ignore[no-untyped-call]
        _ARCHITECTURE | ({"end2end": True} if end2end else {}), nc=1, verbose=False
    )
    model.args = SimpleNamespace(**native_defaults())
    return model


def _exhaust_assignment(monkeypatch: pytest.MonkeyPatch, images: int, error: RuntimeError) -> list[int]:
    """Fail the installed assignment for one batch size, as a device too small for it would.

    Only CY's side of the SDK boundary is simulated: the installed ``forward`` and its
    per-image retry stay in place and decide what happens to the failure.
    """
    from ultralytics.utils.tal import TaskAlignedAssigner

    assignment = TaskAlignedAssigner._forward
    attempts: list[int] = []

    def exhausted(self: Any, pd_scores: Any, *args: Any, **kwargs: Any) -> Any:
        attempts.append(pd_scores.shape[0])
        if pd_scores.shape[0] == images:
            raise error
        return assignment(self, pd_scores, *args, **kwargs)  # type: ignore[no-untyped-call]

    monkeypatch.setattr(TaskAlignedAssigner, "_forward", exhausted)
    return attempts


def _cpu_probe(monkeypatch: pytest.MonkeyPatch, tmp_path: Path) -> BatchProbeRequest:
    """Run the real probe on CPU: only CUDA admission and asset download are replaced."""
    import torch
    from ultralytics import models

    weights = _model()
    # Initialize optimizer SDK imports before replacing CUDA device admission.
    torch.optim.SGD(weights.parameters(), lr=0.01)
    device_type = torch.device

    def cpu_device(kind: str, rank: int) -> torch.device:
        # The native optimizer needs the real type for isinstance().
        monkeypatch.setattr(torch, "device", device_type)
        assert (kind, rank) == ("cuda", 0)
        return device_type("cpu")

    monkeypatch.setenv("LOCAL_RANK", "0")
    monkeypatch.setattr(models, "YOLO", lambda _architecture: SimpleNamespace(model=weights))
    monkeypatch.setattr(torch, "device", cpu_device)
    monkeypatch.setattr(torch.cuda, "reset_peak_memory_stats", lambda _device: None)
    monkeypatch.setattr(torch.cuda, "synchronize", lambda _device: None)
    monkeypatch.setattr(torch.cuda, "mem_get_info", lambda _device: (1024, 2048))
    monkeypatch.setattr(torch.cuda, "memory_reserved", lambda _device: 0)
    monkeypatch.setattr(torch.cuda, "max_memory_reserved", lambda _device: 0)
    request = _request(tmp_path, False)
    return request.model_copy(
        update={
            "global_batch": _TRAINING_IMAGES,
            "yolo": {"amp": False, "compile": False, "optimizer": "SGD", "nbs": _TRAINING_IMAGES},
        }
    )


def _worker_receipt(monkeypatch: pytest.MonkeyPatch, tmp_path: Path, request: BatchProbeRequest) -> ProbeRankResult:
    path = tmp_path / "request.json"
    path.write_text(request.model_dump_json(), encoding="utf-8")
    monkeypatch.setattr(probe_worker, "native_rank", lambda **_: nullcontext())
    code = probe_worker.run(path)
    receipt = ProbeRankResult.model_validate_json((tmp_path / "rank-0.json").read_text(encoding="utf-8"))
    assert code == (0 if receipt.status == "success" else 1)
    return receipt


@pytest.mark.parametrize("images", [_TRAINING_IMAGES, _VALIDATION_IMAGES])
def test_assignment_out_of_memory_in_training_or_validation_is_an_oom_receipt(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path, images: int
) -> None:
    import torch

    request = _cpu_probe(monkeypatch, tmp_path)
    attempts = _exhaust_assignment(monkeypatch, images, torch.cuda.OutOfMemoryError("CUDA out of memory. Tried 2 GiB"))

    receipt = _worker_receipt(monkeypatch, tmp_path, request)

    assert receipt.status == "oom"
    assert receipt.token == request.token
    assert receipt.actual_global_batch is None
    assert receipt.diagnostic == "OutOfMemoryError: CUDA out of memory. Tried 2 GiB"
    # The failing assignment is the last one: no image was assigned on its own afterwards.
    assert attempts[-1] == images
    assert 1 not in attempts


def test_simulated_exhaustion_is_what_an_unguarded_probe_records_as_fitting(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    """Pin the installed SDK behaviour the guard exists for; a change here retires the guard."""
    import torch

    request = _cpu_probe(monkeypatch, tmp_path)
    attempts = _exhaust_assignment(monkeypatch, _TRAINING_IMAGES, torch.cuda.OutOfMemoryError("CUDA out of memory"))
    monkeypatch.setattr(batch_probe, "_forbid_assignment_fallback", lambda _model: None)

    receipt = _worker_receipt(monkeypatch, tmp_path, request)

    assert receipt.status == "success"
    assert receipt.actual_global_batch == _TRAINING_IMAGES
    assert attempts[:3] == [_TRAINING_IMAGES, 1, 1]


def test_probe_without_exhaustion_still_fits(monkeypatch: pytest.MonkeyPatch, tmp_path: Path) -> None:
    request = _cpu_probe(monkeypatch, tmp_path)
    attempts = _exhaust_assignment(monkeypatch, 0, RuntimeError("unreachable"))

    receipt = _worker_receipt(monkeypatch, tmp_path, request)

    assert receipt.status == "success"
    assert receipt.actual_global_batch == _TRAINING_IMAGES
    assert set(attempts) == {_TRAINING_IMAGES, _VALIDATION_IMAGES}


@pytest.mark.parametrize(
    ("error", "expected"),
    [
        # Installed Ultralytics retries on this text alone; the worker confirms capacity by type.
        (RuntimeError("CUDA error: out of memory"), "error"),
        (RuntimeError("shape mismatch"), "error"),
        (FloatingPointError("nonfinite assignment"), "nonfinite"),
    ],
)
def test_other_assignment_failures_keep_their_classification(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path, error: RuntimeError, expected: str
) -> None:
    request = _cpu_probe(monkeypatch, tmp_path)
    attempts = _exhaust_assignment(monkeypatch, _TRAINING_IMAGES, error)

    receipt = _worker_receipt(monkeypatch, tmp_path, request)

    assert receipt.status == expected
    assert receipt.diagnostic == f"{type(error).__name__}: {error}"
    assert attempts == [_TRAINING_IMAGES]


def _assignment_inputs(images: int) -> tuple[Any, ...]:
    import torch

    anchors = torch.tensor([[4.0, 4.0], [12.0, 4.0], [4.0, 12.0], [12.0, 12.0]])
    boxes = torch.tensor([[0.0, 0.0, 8.0, 8.0]]).repeat(images, 4, 1)
    return (
        torch.full((images, 4, 1), 0.5),
        boxes,
        anchors,
        torch.zeros((images, 1, 1), dtype=torch.long),
        boxes[:, :1],
        torch.ones((images, 1, 1)),
    )


def test_guarded_assigner_raises_the_original_failure_instead_of_retrying(monkeypatch: pytest.MonkeyPatch) -> None:
    import torch
    from ultralytics.utils.tal import TaskAlignedAssigner

    error = torch.cuda.OutOfMemoryError("CUDA out of memory")
    attempts = _exhaust_assignment(monkeypatch, 2, error)
    unguarded: Any = TaskAlignedAssigner(topk=1, num_classes=1, stride=[8])
    guarded: Any = TaskAlignedAssigner(topk=1, num_classes=1, stride=[8])
    batch_probe._reraise_assignment_failure(guarded)

    # Version guard: installed Ultralytics completes this assignment one image at a time.
    assert unguarded(*_assignment_inputs(2))[3].shape == (2, 4)
    assert attempts == [2, 1, 1]
    attempts.clear()

    with pytest.raises(torch.cuda.OutOfMemoryError) as raised:
        guarded(*_assignment_inputs(2))
    assert raised.value is error
    assert attempts == [2]
    # The guard is per assigner and does not disturb assignments that fit.
    assert unguarded(*_assignment_inputs(1))[3].shape == (1, 4)
    fitting: Any = TaskAlignedAssigner(topk=1, num_classes=1, stride=[8])
    batch_probe._reraise_assignment_failure(fitting)
    assert fitting(*_assignment_inputs(3))[3].shape == (3, 4)
    assert fitting(*_assignment_inputs(3))[3].shape == (3, 4)


@pytest.mark.parametrize("end2end", [False, True])
def test_every_assigner_of_the_installed_criterion_is_guarded(end2end: bool) -> None:
    from ultralytics.utils.loss import E2ELoss, v8DetectionLoss

    model = _model(end2end=end2end)

    batch_probe._forbid_assignment_fallback(model)

    assert type(model.criterion) is (E2ELoss if end2end else v8DetectionLoss)
    criterion: Any = model.criterion
    losses = [criterion.one2many, criterion.one2one] if end2end else [criterion]
    assert all("_forward" in vars(loss.assigner) for loss in losses)
    # The criterion native ``loss`` will use is the guarded one.
    batch_probe._forbid_assignment_fallback(model)
    assert model.criterion is criterion


def test_guard_reaches_the_criterion_behind_parallel_and_compile_wrappers() -> None:
    import torch

    model = _model()
    wrapped = torch.nn.DataParallel(model)

    batch_probe._forbid_assignment_fallback(wrapped)

    assert "_forward" in vars(model.criterion.assigner)


def test_guard_refuses_a_criterion_without_assigners() -> None:
    model = _model()
    model.criterion = SimpleNamespace(assigner=None)

    with pytest.raises(RuntimeError, match=r"^Installed YOLO criterion has no task-aligned assigner to guard$"):
        batch_probe._forbid_assignment_fallback(model)


@pytest.mark.parametrize("assignment", [None, "renamed"])
def test_guard_refuses_an_assigner_without_the_private_assignment(assignment: object) -> None:
    assigner = SimpleNamespace() if assignment is None else SimpleNamespace(_forward=assignment)

    with pytest.raises(TypeError, match=r"^Installed YOLO task-aligned assigner has no _forward assignment to guard$"):
        batch_probe._reraise_assignment_failure(assigner)


def test_guard_passes_every_assignment_argument_through() -> None:
    # Rotated and pose assigners receive batch-first keyword tensors.
    assigner = SimpleNamespace(_forward=lambda *args, **kwargs: (args, kwargs))

    batch_probe._reraise_assignment_failure(assigner)

    assert assigner._forward(1, 2, angles=3) == ((1, 2), {"angles": 3})
