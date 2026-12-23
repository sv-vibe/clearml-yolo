"""Image export negotiates whole-file cloning and retains independent fallback files."""

import errno
import os
import sys
from pathlib import Path

import pytest

from clearml_yolo.adapters.storage import reflink


def test_native_clone_is_independent(tmp_path: Path) -> None:
    source, target = tmp_path / "input.jpg", tmp_path / "output.jpg"
    source.write_bytes(os.urandom(65537))
    source.chmod(0o444)
    cloned = reflink.clone_or_copy(source, target)
    before = source.read_bytes()
    assert target.read_bytes() == before
    assert not target.samefile(source)
    target.write_bytes(b"edited")
    assert source.read_bytes() == before
    if not cloned:
        pytest.skip("Native FICLONE unavailable on this filesystem")


@pytest.mark.parametrize("code", [errno.EOPNOTSUPP, errno.EXDEV, errno.ENOTTY, errno.EINVAL, errno.ENOSYS])
def test_unavailable_clone_copies_bytes(tmp_path: Path, monkeypatch: pytest.MonkeyPatch, code: int) -> None:
    fcntl = pytest.importorskip("fcntl")
    source, target = tmp_path / "input.jpg", tmp_path / "output.jpg"
    source.write_bytes(b"image data")

    def unsupported(destination_fd: int, operation: int, source_fd: int) -> None:
        assert operation == fcntl.FICLONE
        assert os.fstat(source_fd).st_ino == source.stat().st_ino
        assert os.fstat(destination_fd).st_ino == target.stat().st_ino
        raise OSError(code, "clone unavailable")

    monkeypatch.setattr(fcntl, "ioctl", unsupported)
    assert not reflink.clone_or_copy(source, target)
    assert target.read_bytes() == source.read_bytes()
    source.write_bytes(b"modified")
    assert target.read_bytes() == b"image data"


@pytest.mark.parametrize("code", [errno.EPERM, errno.ENOSPC, errno.EIO])
def test_real_clone_failures_propagate(tmp_path: Path, monkeypatch: pytest.MonkeyPatch, code: int) -> None:
    fcntl = pytest.importorskip("fcntl")
    source, target = tmp_path / "input.jpg", tmp_path / "output.jpg"
    source.write_bytes(b"image data")

    def fail(_destination_fd: int, _operation: int, _source_fd: int) -> None:
        raise OSError(code, "clone failed")

    monkeypatch.setattr(fcntl, "ioctl", fail)
    with pytest.raises(OSError, match="clone failed") as info:
        reflink.clone_or_copy(source, target)
    assert info.value.errno == code
    assert not target.exists()


def test_existing_destination_is_untouched(tmp_path: Path) -> None:
    source, target = tmp_path / "input.jpg", tmp_path / "output.jpg"
    source.write_bytes(b"image")
    target.symlink_to(source)
    with pytest.raises(FileExistsError):
        reflink.clone_or_copy(source, target)
    assert target.is_symlink()
    assert source.read_bytes() == b"image"


def test_non_linux_copy(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    source, target = tmp_path / "input.jpg", tmp_path / "output.jpg"
    source.write_bytes(b"image")
    monkeypatch.setattr(sys, "platform", "darwin")
    assert not reflink.clone_or_copy(source, target)
    assert target.read_bytes() == source.read_bytes()
