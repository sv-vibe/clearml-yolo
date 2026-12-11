"""`config` checks the host binding and directory modes that every other subcommand relies on."""

import json
import os
import stat
from pathlib import Path

import pytest

from cy_queue.adapters.queue import coordination, settings
from cy_queue.adapters.queue.coordination import (
    HostBinding,
    bind_coordination_root,
    host_directory,
    inspect_binding,
    require_shared_directory,
)
from cy_queue.adapters.queue.identity import current_identity
from cy_queue.adapters.queue.settings import load_binding_root, load_queue_settings
from cy_queue.adapters.queue.storage import NFSQueueStore
from cy_queue.entrypoints import queue
from scheduler_tests.queue_cli_helpers import configure_queue


def _directory(path: Path, mode: int) -> Path:
    path.mkdir()
    path.chmod(mode)
    return path


@pytest.mark.parametrize("mode", [0o1777, 0o3777, 0o770, 0o2770, 0o775, 0o2775, 0o1770])
def test_shared_and_group_restricted_directories_are_accepted(tmp_path: Path, mode: int) -> None:
    directory = _directory(tmp_path / "shared", mode)
    require_shared_directory(directory, "Queue root")
    assert stat.S_IMODE(directory.stat().st_mode) == mode


@pytest.mark.parametrize(
    ("mode", "problem"),
    [
        (0o760, "members of its group cannot traverse it"),
        (0o1776, "other users cannot traverse it"),
        (0o755, "only its owner can write to it"),
        (0o700, "only its owner can write to it"),
        (0o1755, "only its owner can write to it"),
        (0o777, "every user can write to it, but it lacks the sticky bit"),
        (0o757, "every user can write to it, but it lacks the sticky bit"),
    ],
)
def test_directory_that_users_cannot_share_is_reported_with_its_fix(tmp_path: Path, mode: int, problem: str) -> None:
    directory = _directory(tmp_path / "private", mode)
    with pytest.raises(RuntimeError) as failure:
        require_shared_directory(directory, "Queue root")
    assert str(failure.value) == (
        f"Queue root {directory} has mode {mode:04o}: {problem}; every queue user needs it shared, "
        f"so its owner or an administrator runs: chmod 1777 {directory}"
    )
    assert stat.S_IMODE(directory.stat().st_mode) == mode


def test_missing_directory_passes_and_is_not_created(tmp_path: Path) -> None:
    require_shared_directory(tmp_path / "absent", "Queue root")
    assert list(tmp_path.iterdir()) == []


def test_non_directory_and_unwritable_directory_are_reported(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    file = tmp_path / "file"
    file.write_text("", encoding="utf-8")
    with pytest.raises(RuntimeError, match=f"^Queue root is not a directory: {file}$"):
        require_shared_directory(file, "Queue root")
    link = tmp_path / "link"
    shared = _directory(tmp_path / "shared", 0o1777)
    link.symlink_to(shared)
    with pytest.raises(RuntimeError, match=f"^Queue root is not a directory: {link}$"):
        require_shared_directory(link, "Queue root")
    requested: list[tuple[Path, int]] = []

    def denied(path: Path, mode: int) -> bool:
        requested.append((path, mode))
        return False

    monkeypatch.setattr(os, "access", denied)
    with pytest.raises(RuntimeError) as failure:
        require_shared_directory(shared, "Queue root")
    assert str(failure.value) == (f"Queue root {shared} is not writable by this user; check its group and access rules")
    assert requested == [(shared, os.W_OK | os.X_OK)]


def test_first_use_reports_an_existing_private_coordination_or_queue_root(tmp_path: Path) -> None:
    coordination_root = _directory(tmp_path / "coordination", 0o755)
    with pytest.raises(RuntimeError, match=f"^Queue coordination directory {coordination_root} has mode 0755: "):
        host_directory("test-host", coordination_root)
    assert list(coordination_root.iterdir()) == []
    coordination_root.chmod(0o1777)
    host = _directory(coordination_root / "test-host", 0o700)
    with pytest.raises(RuntimeError, match=f"^Queue coordination directory {host} has mode 0700: "):
        host_directory("test-host", coordination_root)
    root = _directory(tmp_path / "queue", 0o755)
    identity = current_identity()
    with pytest.raises(RuntimeError, match=f"^Queue root {root} has mode 0755: only its owner"):
        NFSQueueStore(root, identity, local_root=tmp_path / "local")
    assert list(root.iterdir()) == []
    root.chmod(0o1777)
    assert NFSQueueStore(root, identity, local_root=tmp_path / "local").root == root


def test_binding_inspection_reads_without_creating_anything(tmp_path: Path) -> None:
    bootstrap = tmp_path / "bootstrap"
    selected = tmp_path / "coordination"
    assert inspect_binding("test-host", selected, bootstrap_root=bootstrap) == HostBinding("unbound", None)
    assert list(tmp_path.iterdir()) == []
    bind_coordination_root("test-host", selected, bootstrap_root=bootstrap)
    before = sorted(path.relative_to(tmp_path) for path in tmp_path.rglob("*"))
    assert inspect_binding("test-host", selected, bootstrap_root=bootstrap) == HostBinding("bound", selected)
    assert inspect_binding("test-host", tmp_path / "other", bootstrap_root=bootstrap) == HostBinding(
        "mismatch", selected
    )
    assert inspect_binding("other-host", selected, bootstrap_root=bootstrap) == HostBinding("unbound", None)
    assert sorted(path.relative_to(tmp_path) for path in tmp_path.rglob("*")) == before


def test_binding_inspection_uses_the_built_in_directory_by_default(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.setattr(coordination, "_DEFAULT_ROOT", tmp_path / "built-in")
    selected = tmp_path / "coordination"
    bind_coordination_root("test-host", selected)
    assert (tmp_path / "built-in" / "test-host" / "coordination-root.json").is_file()
    assert inspect_binding("test-host", selected) == HostBinding("bound", selected)


def test_binding_inspection_refuses_unsafe_records_and_host_names(tmp_path: Path) -> None:
    bootstrap = tmp_path / "bootstrap"
    selected = tmp_path / "coordination"
    bind_coordination_root("test-host", selected, bootstrap_root=bootstrap)
    record = bootstrap / "test-host" / "coordination-root.json"
    with pytest.raises(RuntimeError, match="supported Linux host identity"):
        inspect_binding("../test-host", selected, bootstrap_root=bootstrap)
    record.chmod(0o666)
    with pytest.raises(RuntimeError, match="not a protected regular record"):
        inspect_binding("test-host", selected, bootstrap_root=bootstrap)
    record.unlink()
    record.symlink_to(tmp_path / "missing")
    with pytest.raises(OSError, match="symbolic link"):
        inspect_binding("test-host", selected, bootstrap_root=bootstrap)


def _host_configuration(path: Path, body: str, mode: int = 0o644) -> Path:
    path.write_text(body, encoding="utf-8")
    path.chmod(mode)
    return path


def test_system_setting_names_the_binding_root(tmp_path: Path) -> None:
    assert load_binding_root(tmp_path / "absent.toml") is None
    binding_root = _directory(tmp_path / "binding", 0o1777)
    path = _host_configuration(tmp_path / "queue.toml", f"[host]\nbinding_root = {json.dumps(str(binding_root))}\n")
    assert load_binding_root(path, owner_uid=os.geteuid()) == binding_root


def test_system_setting_must_belong_to_the_administrator(tmp_path: Path) -> None:
    binding_root = _directory(tmp_path / "binding", 0o1777)
    body = f"[host]\nbinding_root = {json.dumps(str(binding_root))}\n"
    path = _host_configuration(tmp_path / "queue.toml", body)
    refusal = (
        f"System queue configuration {path} must be a regular file that belongs to UID {{uid}} "
        "and that no other user can write"
    )
    if os.geteuid() != 0:
        with pytest.raises(ValueError, match="belongs to UID 0 ") as failure:
            load_binding_root(path)
        assert str(failure.value) == refusal.format(uid=0)
    for mode in (0o664, 0o646):
        path.chmod(mode)
        with pytest.raises(ValueError, match="no other user can write") as failure:
            load_binding_root(path, owner_uid=os.geteuid())
        assert str(failure.value) == refusal.format(uid=os.geteuid())
    path.chmod(0o644)
    link = tmp_path / "link.toml"
    link.symlink_to(path)
    with pytest.raises(OSError, match="symbolic link"):
        load_binding_root(link, owner_uid=os.geteuid())
    with pytest.raises(ValueError, match="must be a regular file"):
        load_binding_root(binding_root, owner_uid=os.geteuid())


@pytest.mark.parametrize(
    "body",
    [
        "not toml [",
        "[host]\n",
        '[host]\nbinding_root = "/srv/binding"\nextra = 1\n',
        "[host]\nbinding_root = 1\n",
        '[queue]\nbinding_root = "/srv/binding"\n',
    ],
)
def test_invalid_system_setting_is_refused(tmp_path: Path, body: str) -> None:
    path = _host_configuration(tmp_path / "queue.toml", body)
    with pytest.raises(ValueError, match="expected") as failure:
        load_binding_root(path, owner_uid=os.geteuid())
    assert str(failure.value) == f"Invalid system queue configuration {path}: expected [host] with binding_root"


def test_system_binding_root_must_be_an_existing_absolute_directory(tmp_path: Path) -> None:
    path = _host_configuration(tmp_path / "queue.toml", '[host]\nbinding_root = "relative/binding"\n')
    with pytest.raises(ValueError, match=r"^host\.binding_root must be an absolute path$"):
        load_binding_root(path, owner_uid=os.geteuid())
    missing = tmp_path / "missing"
    _host_configuration(path, f"[host]\nbinding_root = {json.dumps(str(missing))}\n")
    with pytest.raises(ValueError, match="not an existing directory") as failure:
        load_binding_root(path, owner_uid=os.geteuid())
    assert str(failure.value) == (
        f"host.binding_root {missing} from {path} is not an existing directory; "
        "the administrator creates it with mode 1777"
    )
    assert not missing.exists()


def _run(monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str], *arguments: str) -> tuple[int, str, str]:
    monkeypatch.setattr("sys.argv", ["cy-queue", *arguments])
    code = 0
    try:
        queue.main()
    except SystemExit as stopped:
        code = int(stopped.code or 0)
    captured = capsys.readouterr()
    return code, captured.out, captured.err


def test_config_reports_unbound_bound_and_mismatched_host_binding(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    configure_queue(tmp_path, monkeypatch)
    before = sorted(path.name for path in tmp_path.iterdir())
    code, out, err = _run(monkeypatch, capsys, "config", "--json")
    assert (code, err) == (0, "")
    values = json.loads(out)
    assert list(values)[6:] == ["binding_root", "host_binding"]
    assert values["binding_root"] == str(tmp_path / "bootstrap")
    assert values["host_binding"] == "unbound"
    code, out, _ = _run(monkeypatch, capsys, "config")
    assert code == 0
    assert out.splitlines()[6:] == [f"binding root: {tmp_path / 'bootstrap'}", "host binding: unbound"]
    assert sorted(path.name for path in tmp_path.iterdir()) == before

    bind_coordination_root(current_identity().host_id, tmp_path / "locks")
    code, out, err = _run(monkeypatch, capsys, "config", "--json")
    assert (code, err) == (0, "")
    assert json.loads(out)["host_binding"] == "bound"
    code, out, _ = _run(monkeypatch, capsys, "config")
    assert out.splitlines()[7] == "host binding: bound"

    config = tmp_path / "queue.toml"
    config.write_text(config.read_text(encoding="utf-8").replace("/locks", "/elsewhere"), encoding="utf-8")
    refusal = (
        f"cy-queue: Host coordination is already bound to {tmp_path / 'locks'}, not {tmp_path / 'elsewhere'}; "
        "set coordination_root to the bound location\n"
    )
    for arguments in (("config", "--json"), ("config",), ("gpu", "list")):
        # `config` refuses the settings with the message every other subcommand gives.
        assert _run(monkeypatch, capsys, *arguments) == (1, "", refusal)
    assert not (tmp_path / "elsewhere").exists()


@pytest.mark.parametrize(
    ("name", "label"),
    [("queue", "Queue root"), ("locks", "Queue coordination root"), ("bootstrap", "Host binding root")],
)
def test_config_reports_an_existing_directory_other_users_cannot_write(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
    capsys: pytest.CaptureFixture[str],
    name: str,
    label: str,
) -> None:
    configure_queue(tmp_path, monkeypatch)
    directory = _directory(tmp_path / name, 0o755)
    code, out, err = _run(monkeypatch, capsys, "config", "--json")
    assert (code, out) == (1, "")
    assert err == (
        f"cy-queue: {label} {directory} has mode 0755: only its owner can write to it; every queue user needs "
        f"it shared, so its owner or an administrator runs: chmod 1777 {directory}\n"
    )
    assert stat.S_IMODE(directory.stat().st_mode) == 0o755
    assert list(directory.iterdir()) == []
    directory.chmod(0o1777)
    code, _, err = _run(monkeypatch, capsys, "config", "--json")
    assert (code, err) == (0, "")


def test_administrator_binding_root_replaces_the_built_in_one_for_every_subcommand(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    configure_queue(tmp_path, monkeypatch)
    binding_root = _directory(tmp_path / "administrator", 0o1777)
    system = _host_configuration(tmp_path / "system.toml", f"[host]\nbinding_root = {json.dumps(str(binding_root))}\n")
    monkeypatch.setattr(settings, "_HOST_CONFIG", system)
    monkeypatch.setattr(settings, "_HOST_CONFIG_OWNER_UID", os.geteuid())
    assert load_queue_settings().binding_root == binding_root

    code, out, err = _run(monkeypatch, capsys, "config", "--json")
    assert (code, err) == (0, "")
    assert json.loads(out)["binding_root"] == str(binding_root)
    assert json.loads(out)["host_binding"] == "unbound"
    assert list(binding_root.iterdir()) == []

    code, _, err = _run(monkeypatch, capsys, "gpu", "enable", "GPU-00000000-0000-0000-0000-000000000000")
    assert (code, err) == (0, "")
    record = binding_root / current_identity().host_id / "coordination-root.json"
    assert json.loads(record.read_text(encoding="utf-8"))["root"] == str(tmp_path / "locks")
    assert not (tmp_path / "bootstrap").exists()
    code, out, _ = _run(monkeypatch, capsys, "config", "--json")
    assert code == 0
    assert json.loads(out)["host_binding"] == "bound"

    binding_root.chmod(0o755)
    code, _, err = _run(monkeypatch, capsys, "gpu", "list")
    assert code == 1
    assert err.startswith(f"cy-queue: Queue coordination directory {binding_root} has mode 0755: ")


def test_without_the_system_file_settings_select_the_built_in_binding_root(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    configure_queue(tmp_path, monkeypatch)
    monkeypatch.setattr(settings, "_HOST_CONFIG", tmp_path / "absent.toml")
    assert load_queue_settings().binding_root is None
    assert coordination.binding_directory(None) == tmp_path / "bootstrap"
