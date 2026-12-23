"""Discover read-only cveta2 mirrors of an exact project-relative image key."""

import os
import stat
from collections.abc import Iterator
from pathlib import Path

from loguru import logger
from pydantic import BaseModel
from ruamel.yaml import YAML
from ruamel.yaml.error import YAMLError


class _GlobalConfig(BaseModel):
    cache_folders: tuple[str, ...] = ()


def _roots(folders: tuple[str, ...]) -> tuple[Path, ...]:
    roots: list[Path] = []
    for value in folders:
        path = Path(value)
        if not path.is_absolute() or {"..", "."}.intersection(value.split("/")):
            raise ValueError("Invalid cveta2 cache root")
        try:
            root = path.resolve(strict=True)
        except (OSError, RuntimeError):
            continue
        if root == root.parent or any(root.is_relative_to(other) or other.is_relative_to(root) for other in roots):
            raise ValueError("Ambiguous cveta2 cache roots")
        roots.append(root)
    return tuple(roots)


def replica_roots() -> tuple[Path, ...]:
    """Read only the explicit global config, without consulting cveta2 credentials."""
    config = os.environ.get("CVETA2_GLOBAL_CONFIG")
    if not config:
        return ()
    try:
        data = YAML(typ="safe").load(Path(config).expanduser().read_text(encoding="utf-8"))
        return _roots(_GlobalConfig.model_validate(data).cache_folders)
    except (OSError, ValueError, RuntimeError, YAMLError):
        # YAML and model errors can contain private config values.
        logger.warning("Cannot use CVETA2_GLOBAL_CONFIG cache_folders, continuing without image mirrors")
        return ()


def _regular_device(root: Path, key: Path) -> int | None:
    current = root
    try:
        for directory in key.parts[:-1]:
            current /= directory
            if not stat.S_ISDIR(current.lstat().st_mode):
                return None
        image = (current / key.name).lstat()
    except OSError:
        return None
    return image.st_dev if stat.S_ISREG(image.st_mode) else None


def local_replicas(source: Path, roots: tuple[Path, ...], device: int) -> Iterator[Path]:
    """Yield matching paths in folder order. Callers must verify the image bytes."""
    owner = next((root for root in roots if source.is_relative_to(root)), None)
    if owner is None:
        return
    key = source.relative_to(owner)
    parts = key.parts
    if not parts[3:] or parts[0] != "images" or ".." in parts:
        return
    project, _, identifier = parts[2].rpartition(".")
    if not project or not identifier.isascii() or not identifier.isdigit():
        return
    if _regular_device(owner, key) is None:
        return
    for root in roots:
        if root != owner and _regular_device(root, key) == device:
            yield root / key
