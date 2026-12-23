"""Whole-file image clones for local filesystems and NFS 4.2 servers supporting CLONE."""

import errno
import shutil
import sys
from pathlib import Path

from clearml_yolo.adapters.storage.filesystem import write_path

_UNSUPPORTED_ERRNOS = {errno.EOPNOTSUPP, errno.ENOTTY, errno.EXDEV, errno.EINVAL, errno.ENOSYS}


class ReflinkUnsupportedError(OSError):
    """The filesystem pair or platform cannot perform this clone."""


def clone_file(source_fd: int, destination_fd: int) -> None:
    """Let Linux negotiate FICLONE, including the optional NFS 4.2 CLONE operation."""
    if sys.platform != "linux":
        raise ReflinkUnsupportedError(errno.ENOSYS, "reflinks require Linux FICLONE")
    import fcntl

    try:
        fcntl.ioctl(destination_fd, fcntl.FICLONE, source_fd)
    except OSError as error:
        if error.errno in _UNSUPPORTED_ERRNOS:
            raise ReflinkUnsupportedError(error.errno, "filesystem does not support FICLONE") from error
        raise


def clone_or_copy(source: Path, destination: Path) -> bool:
    """Create an independent image, returning whether the filesystem cloned it."""
    with source.open("rb") as incoming:
        outgoing = write_path(destination).open("xb")
        complete = False
        try:
            with outgoing:
                try:
                    clone_file(incoming.fileno(), outgoing.fileno())
                except ReflinkUnsupportedError:
                    shutil.copyfileobj(incoming, outgoing)
                    cloned = False
                else:
                    cloned = True
            complete = True
            return cloned
        finally:
            if not complete:
                destination.unlink(missing_ok=True)
