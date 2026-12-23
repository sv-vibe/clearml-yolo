"""Periodic image sharing across published dataset cache entries."""

import re
import stat
from collections.abc import Iterator
from contextlib import ExitStack
from datetime import UTC, datetime, timedelta
from pathlib import Path

from filelock import FileLock, Timeout
from loguru import logger
from pydantic import BaseModel, ValidationError

from clearml_yolo.adapters.observability.diagnostics import log_exception
from clearml_yolo.adapters.storage.dedup import deduplicate_files
from clearml_yolo.adapters.storage.filesystem import durable_replace_text, write_path
from clearml_yolo.application.contracts import DatasetFormat

CURRENT_PREPARATION_VERSION = 4


class CacheCompletion(BaseModel):
    preparation_version: int
    identity: str
    input_sha256: str
    dataset_format: DatasetFormat
    split_counts: dict[str, int]
    required_files: list[str]
    artifacts: list[str]


def _due(marker: Path) -> bool:
    try:
        mode = marker.lstat().st_mode
    except FileNotFoundError:
        return True
    if not stat.S_ISREG(mode):
        raise ValueError("Cache maintenance marker must be a regular file")
    try:
        last = datetime.fromisoformat(marker.read_text(encoding="ascii").strip())
    except FileNotFoundError:
        return True
    except ValueError:
        last = None
    if last is None or last.tzinfo is None or last > datetime.now(UTC):
        logger.warning("Invalid cache maintenance timestamp at {}, running deduplication", marker)
        return True
    return datetime.now(UTC) - last >= timedelta(days=30)


def _entry_images(entry: Path) -> Iterator[Path]:
    marker = entry / "completion.json"
    if marker.is_symlink() or not marker.is_file():
        return
    try:
        completion = CacheCompletion.model_validate_json(marker.read_bytes())
    except ValidationError:
        return
    if completion.identity != entry.name or not 1 <= completion.preparation_version <= CURRENT_PREPARATION_VERSION:
        return
    folders = (
        {"train", "valid", "test"}
        if completion.dataset_format == "coco"
        else {"images/train", "images/val", "images/test"}
    )
    if completion.dataset_format != "coco" and (entry / "images").is_symlink():
        return
    folders = {folder for folder in folders if not (entry / folder).is_symlink()}
    for value in completion.required_files:
        relative = Path(value)
        if relative.parent.as_posix() in folders:
            yield entry / relative


def _images(root: Path, locks: ExitStack) -> Iterator[Path]:
    for entry in root.iterdir():
        if not re.fullmatch(r"[0-9a-f]{64}", entry.name) or entry.is_symlink() or not entry.is_dir():
            continue
        try:
            locks.enter_context(_lock(root, entry.name))
        except Timeout:
            continue
        yield from _entry_images(entry)


def _lock(root: Path, name: str) -> FileLock:
    path = root / ".locks" / f"{name}.lock"
    if path.is_symlink() or path.parent.is_symlink():
        raise ValueError("Unsafe dataset maintenance lock path")
    return FileLock(write_path(path), timeout=0, fallback_to_soft=False, preserve_lock_file=True)


def maintain_cache(root: Path) -> None:
    """Run after releasing the consumer lock. A failed pass stays due."""
    marker = root / ".last_reflink"
    try:
        if not _due(marker):
            return
        with _lock(root, "reflink"):
            if not _due(marker):
                return
            with ExitStack() as locks:
                result = deduplicate_files(_images(root, locks))
            logger.info(
                "Dataset reflinks scanned={} cloned={} skipped={} failures={}",
                result.scanned,
                result.reflinked,
                result.skipped,
                result.failures,
            )
            if result.failures:
                logger.warning("Dataset cache maintenance incomplete, will retry on next use")
                return
            durable_replace_text(marker, datetime.now(UTC).isoformat() + "\n", prefix=".last_reflink-")
    except Timeout:
        return
    except (OSError, ValueError, RuntimeError) as error:
        log_exception("Dataset cache maintenance failed, will retry on next use", error)
