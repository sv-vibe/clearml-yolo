"""Linux host-local short transactions independent of NFS paths and aliases."""

import fcntl
import json
import os
import re
import stat
import sys
import time
from collections.abc import Generator
from contextlib import contextmanager, suppress
from pathlib import Path
from typing import Literal, NamedTuple
from uuid import uuid4

_DEFAULT_ROOT = Path("/tmp/clearml-yolo-queue")  # noqa: S108 - explicit host-global namespace
_SHARED_MODE = 0o1777
_BINDING_RECORD = "coordination-root.json"


class HostBinding(NamedTuple):
    """What the host binding record says about the selected coordination root."""

    status: Literal["unbound", "bound", "mismatch"]
    bound: Path | None


def binding_directory(root: Path | None = None) -> Path:
    """The directory that holds host bindings: the administrator's choice, else the built-in one."""
    return (_DEFAULT_ROOT if root is None else root).resolve()


def require_shared_directory(path: Path, label: str) -> None:
    """Refuse an existing shared directory that queue users cannot share; never create or change it.

    The queue creates these directories with mode 1777. One that an administrator created
    keeps its mode, so a mode that shuts other users out is reported instead of surfacing
    later as a failed write. A directory restricted to a group stays the administrator's choice.
    """
    try:
        status = path.lstat()
    except FileNotFoundError:
        return
    if not stat.S_ISDIR(status.st_mode):
        raise RuntimeError(f"{label} is not a directory: {path}")
    mode = stat.S_IMODE(status.st_mode)
    problem = ""
    if mode & stat.S_IWOTH:
        if not mode & stat.S_IXOTH:
            problem = "other users cannot traverse it"
        elif not mode & stat.S_ISVTX:
            problem = "every user can write to it, but it lacks the sticky bit"
    elif not mode & stat.S_IWGRP:
        problem = "only its owner can write to it"
    elif not mode & stat.S_IXGRP:
        problem = "members of its group cannot traverse it"
    if problem:
        raise RuntimeError(
            f"{label} {path} has mode {mode:04o}: {problem}; every queue user needs it shared, "
            f"so its owner or an administrator runs: chmod 1777 {path}"
        )
    if not os.access(path, os.W_OK | os.X_OK):
        raise RuntimeError(f"{label} {path} is not writable by this user; check its group and access rules")


def _require_host(host_id: str) -> None:
    if sys.platform != "linux" or not re.fullmatch(r"[A-Za-z0-9_-]+", host_id):
        raise RuntimeError("Shared queue requires a supported Linux host identity")


def host_directory(host_id: str, root: Path | None = None) -> Path:
    _require_host(host_id)
    base = _DEFAULT_ROOT if root is None else root
    directory = base / host_id
    for path in (base, directory):
        try:
            path.mkdir(mode=_SHARED_MODE, parents=True)
        except FileExistsError:
            pass
        else:
            path.chmod(_SHARED_MODE)
        if path.is_symlink() or not path.is_dir():
            raise RuntimeError("Host-local queue namespace is invalid")
        # A directory someone else created keeps its mode, so an unusable one is reported here.
        require_shared_directory(path, "Queue coordination directory")
    _validate_namespace(directory, host_id)
    return directory


def _read_binding(path: Path, host_id: str) -> Path:
    descriptor = os.open(path, os.O_RDONLY | os.O_NOFOLLOW)
    with os.fdopen(descriptor, "r", encoding="utf-8") as source:
        status = os.fstat(source.fileno())
        if not stat.S_ISREG(status.st_mode) or stat.S_IMODE(status.st_mode) & 0o022:
            raise RuntimeError("Queue coordination binding is not a protected regular record")
        try:
            record = json.load(source)
        except (ValueError, UnicodeError) as error:
            raise RuntimeError("Queue coordination binding is corrupt") from error
    if (
        not isinstance(record, dict)
        or set(record) != {"protocol", "owner_uid", "host_id", "root"}
        or type(record["protocol"]) is not int
        or record["protocol"] != 1
        or type(record["owner_uid"]) is not int
        or record["owner_uid"] != status.st_uid
        or record["host_id"] != host_id
        or not isinstance(record["root"], str)
        or not Path(record["root"]).is_absolute()
    ):
        raise RuntimeError("Queue coordination binding is corrupt")
    return Path(record["root"])


def _publish_binding(path: Path, host_id: str, root: Path) -> None:
    temporary = path.with_name(f".coordination-{uuid4().hex}.tmp")
    descriptor = os.open(temporary, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o644)
    try:
        with os.fdopen(descriptor, "w", encoding="utf-8") as output:
            os.fchmod(output.fileno(), 0o644)
            json.dump(
                {"protocol": 1, "owner_uid": os.geteuid(), "host_id": host_id, "root": str(root)},
                output,
            )
            output.flush()
            os.fsync(output.fileno())
        os.link(temporary, path)
        directory = os.open(path.parent, os.O_RDONLY | os.O_DIRECTORY)
        try:
            os.fsync(directory)
        finally:
            os.close(directory)
    finally:
        temporary.unlink(missing_ok=True)


def binding_mismatch(bound: Path, selected: Path) -> str:
    return (
        f"Host coordination is already bound to {bound}, not {selected.resolve()}; "
        "set coordination_root to the bound location"
    )


def inspect_binding(host_id: str, root: Path, *, bootstrap_root: Path | None = None) -> HostBinding:
    """Read the host binding for `config`: no directory, lock or record is created."""
    _require_host(host_id)
    path = binding_directory(bootstrap_root) / host_id / _BINDING_RECORD
    if not (path.exists() or path.is_symlink()):
        return HostBinding("unbound", None)
    bound = _read_binding(path, host_id)
    return HostBinding("bound" if bound == root.resolve() else "mismatch", bound)


def bind_coordination_root(host_id: str, root: Path, *, bootstrap_root: Path | None = None) -> None:
    """Prevent cooperating users and queue roots from selecting separate GPU locks.

    The bootstrap namespace remains authoritative even when storage changes: it is the
    built-in directory unless the administrator's system-wide setting names another one.
    Relocation is an administrator maintenance action, never an implicit migration.
    """
    if not root.is_absolute():
        raise ValueError("Queue coordination root must be an absolute path")
    selected = root.resolve()
    bootstrap = binding_directory(bootstrap_root)
    with host_transaction(host_id, name="coordination-binding.lock", root=bootstrap):
        directory = host_directory(host_id, bootstrap)
        path = directory / _BINDING_RECORD
        if path.exists() or path.is_symlink():
            bound = _read_binding(path, host_id)
            if bound != selected:
                raise RuntimeError(binding_mismatch(bound, selected))
            host_directory(host_id, selected)
            return
        # Lock in the same NFS -> GPU order as guardian startup. Preserve every
        # existing lock/evidence file: even an unlocked file can describe recovery.
        with (
            host_transaction(host_id, root=bootstrap),
            host_transaction(host_id, name="gpu-transaction.lock", root=bootstrap),
        ):
            harmless = {"coordination-binding.lock", "nfs-transaction.lock", "gpu-transaction.lock"}
            if selected != bootstrap and any(
                item.name not in harmless and not item.name.startswith("namespace-") for item in directory.iterdir()
            ):
                raise RuntimeError(
                    "Existing host coordination evidence requires maintenance before relocation; "
                    "keep the current coordination root to preserve recovery"
                )
            host_directory(host_id, selected)
            _publish_binding(path, host_id, selected)


def _validate_namespace(directory: Path, host_id: str) -> None:
    boot = Path("/proc/sys/kernel/random/boot_id").read_text(encoding="ascii").strip()
    # A new kernel boot invalidates PID identities, not durable GPU quarantine.
    # Keep previous boot metadata and claims untouched for explicit owner recovery.
    path = directory / f"namespace-{boot}.json"
    namespace = str(Path("/proc/self/ns/pid").readlink())
    if not path.exists():
        temporary = directory / f".namespace-{uuid4().hex}.tmp"
        record = {
            "protocol": 1,
            "owner_uid": os.geteuid(),
            "host_id": host_id,
            "boot_id": boot,
            "pid_namespace": namespace,
        }
        descriptor = os.open(temporary, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o644)
        try:
            with os.fdopen(descriptor, "w", encoding="utf-8") as output:
                # Cross-user discovery cannot depend on the first actor's umask.
                os.fchmod(output.fileno(), 0o644)
                output.write(json.dumps(record))
                output.flush()
                os.fsync(output.fileno())
            with suppress(FileExistsError):
                os.link(temporary, path)
        finally:
            temporary.unlink(missing_ok=True)
    status = path.lstat()
    if not stat.S_ISREG(status.st_mode) or stat.S_IMODE(status.st_mode) & 0o022:
        raise RuntimeError("Local namespace metadata is not a protected regular record")
    record = json.loads(path.read_text(encoding="utf-8"))
    if (
        not isinstance(record, dict)
        or set(record) != {"protocol", "owner_uid", "host_id", "boot_id", "pid_namespace"}
        or type(record["protocol"]) is not int
        or record["protocol"] != 1
        or record["owner_uid"] != status.st_uid
        or record["host_id"] != host_id
    ):
        raise RuntimeError("Local namespace protocol/ownership is corrupt")
    if record["boot_id"] != boot or record["pid_namespace"] != namespace:
        raise RuntimeError("Shared host boot/PID namespace differs; GPU admission is unsupported")


def shared_descriptor(path: Path) -> int:
    try:
        descriptor = os.open(path, os.O_RDWR | os.O_NOFOLLOW)
    except FileNotFoundError:
        try:
            descriptor = os.open(path, os.O_RDWR | os.O_CREAT | os.O_EXCL | os.O_NOFOLLOW, 0o666)
        except FileExistsError:
            descriptor = os.open(path, os.O_RDWR | os.O_NOFOLLOW)
    status = os.fstat(descriptor)
    if not stat.S_ISREG(status.st_mode):
        os.close(descriptor)
        raise RuntimeError("Host-local queue coordination requires regular lock files")
    if status.st_uid == os.geteuid():
        os.fchmod(descriptor, 0o666)
    return descriptor


@contextmanager
def host_transaction(
    host_id: str, *, name: str = "nfs-transaction.lock", root: Path | None = None
) -> Generator[None, None, None]:
    descriptor = shared_descriptor(host_directory(host_id, root) / name)
    deadline = time.monotonic() + 10
    acquired = False
    try:
        while not acquired:
            try:
                fcntl.flock(descriptor, fcntl.LOCK_EX | fcntl.LOCK_NB)
                acquired = True
            except BlockingIOError:
                if time.monotonic() >= deadline:
                    raise RuntimeError("Host-local queue transaction timed out") from None
                time.sleep(0.02)
        yield
    finally:
        if acquired:
            fcntl.flock(descriptor, fcntl.LOCK_UN)
        os.close(descriptor)
