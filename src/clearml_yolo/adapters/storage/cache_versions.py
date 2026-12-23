"""Look up an idle managed parent by finalized ClearML ID. Index entries are hints."""

import hashlib
import re
from collections.abc import Generator
from contextlib import ExitStack, contextmanager
from pathlib import Path

from filelock import FileLock, Timeout
from pydantic import BaseModel

from clearml_yolo.adapters.observability.diagnostics import log_exception
from clearml_yolo.adapters.storage.cache_maintenance import CURRENT_PREPARATION_VERSION, CacheCompletion
from clearml_yolo.adapters.storage.filesystem import durable_replace_text, write_path
from clearml_yolo.application.contracts import DatasetFormat


class _Image(BaseModel):
    image_name: str
    generated_path: Path


class _Manifest(BaseModel):
    images: list[_Image]


def _index(root: Path, version: str, dataset_format: DatasetFormat) -> Path:
    folder = root / ".versions"
    if folder.is_symlink():
        raise ValueError("Cache version index must not be a symlink")
    key = hashlib.sha256(version.encode()).hexdigest()
    path = folder / f"{key}.{dataset_format}"
    if path.is_symlink():
        raise ValueError("Cache version reference must not be a symlink")
    return path


def record_version(root: Path, version: str, dataset_format: DatasetFormat, identity: str) -> None:
    try:
        index = _index(root, version, dataset_format)
        write_path(index.parent).mkdir(exist_ok=True)
        if not index.is_file() or index.read_text(encoding="ascii").strip() != identity:
            durable_replace_text(index, identity + "\n", prefix=".version-")
    except (OSError, ValueError) as error:
        log_exception("Could not index managed dataset for future reuse", error)


def _parent(root: Path, version: str, dataset_format: DatasetFormat, stack: ExitStack) -> dict[str, Path]:
    index = _index(root, version, dataset_format)
    if not index.is_file():
        return {}
    key = index.read_text(encoding="ascii").strip()
    if not re.fullmatch(r"[a-f0-9]{64}", key):
        return {}
    entry = root / key
    lock = root / ".locks" / f"{key}.lock"
    if lock.is_symlink() or lock.parent.is_symlink() or entry.is_symlink() or not entry.is_dir():
        return {}
    stack.enter_context(FileLock(write_path(lock), timeout=0, fallback_to_soft=False, preserve_lock_file=True))
    completion = entry / "completion.json"
    manifest = entry / "preparation.json"
    if completion.is_symlink() or manifest.is_symlink():
        return {}
    record = CacheCompletion.model_validate_json(completion.read_bytes())
    if (
        record.identity != key
        or record.dataset_format != dataset_format
        or record.preparation_version != CURRENT_PREPARATION_VERSION
    ):
        return {}
    return _inventory(entry, record, manifest)


def _inventory(entry: Path, record: CacheCompletion, manifest: Path) -> dict[str, Path]:
    required = set(record.required_files)
    images = _Manifest.model_validate_json(manifest.read_bytes()).images
    result: dict[str, Path] = {}
    for image in images:
        path = image.generated_path
        relative = path.relative_to(entry)
        if ".." in relative.parts or relative.as_posix() not in required:
            return {}
        result[image.image_name] = path
    return result


@contextmanager
def parent_images(
    root: Path, version: str | None, dataset_format: DatasetFormat
) -> Generator[dict[str, Path], None, None]:
    """Never wait for an ancestor while holding a child lock."""
    with ExitStack() as stack:
        try:
            images = _parent(root, version, dataset_format, stack) if version else {}
        except Timeout:
            images = {}
        except (OSError, ValueError, NotImplementedError) as error:
            log_exception("Ignoring unavailable managed parent cache", error)
            images = {}
        yield images
