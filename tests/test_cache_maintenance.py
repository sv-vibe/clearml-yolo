"""Automatic image sharing is scoped to idle, completed entries and is retryable."""

from collections.abc import Iterable
from datetime import UTC, datetime, timedelta
from pathlib import Path

import pytest
from filelock import FileLock

from clearml_yolo.adapters.storage import cache_maintenance as maintenance
from clearml_yolo.adapters.storage.dedup import DedupResult


def _entry(root: Path, key: str, *, legacy: bool = False) -> Path:
    directory = root / (key * 64)
    image = directory / ("images/train/name.jpg" if legacy else "valid/name.jpg")
    image.parent.mkdir(parents=True)
    image.write_bytes(b"identical")
    completion = maintenance.CacheCompletion(
        identity=directory.name,
        preparation_version=3 if legacy else 4,
        dataset_format="ndjson" if legacy else "coco",
        input_sha256="b" * 64,
        split_counts={"train" if legacy else "val": 1},
        required_files=[
            str(image.relative_to(directory)),
            "completion.json",
            "../outside.jpg",
            "labels/train/name.jpg",
        ],
        artifacts=[],
    )
    (directory / "completion.json").write_text(completion.model_dump_json())
    return image


def test_monthly_inventory_and_retry(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    root = tmp_path / "cache"
    locks = root / ".locks"
    locks.mkdir(parents=True)
    first, second = _entry(root, "a", legacy=True), _entry(root, "b")
    _entry(root, "c")
    (root / ("d" * 64)).symlink_to(first.parent.parent.parent)
    (root / ("e" * 64)).mkdir()
    (root / ".staging").mkdir()
    (root / ".staging" / "name.jpg").write_bytes(b"identical")
    marker = root / ".last_reflink"
    seen: list[set[Path]] = []

    def scan(paths: Iterable[Path]) -> DedupResult:
        seen.append(set(paths))
        return DedupResult(failures=int(len(seen) == 1))

    monkeypatch.setattr(maintenance, "deduplicate_files", scan)
    with FileLock(locks / "reflink.lock", preserve_lock_file=True):
        maintenance.maintain_cache(root)
    assert not seen
    assert not marker.exists()
    with FileLock(locks / ("c" * 64 + ".lock"), preserve_lock_file=True):
        maintenance.maintain_cache(root)
        assert not marker.exists()
        maintenance.maintain_cache(root)
        saved = marker.read_text()
        assert datetime.fromisoformat(saved.strip()).tzinfo == UTC
        maintenance.maintain_cache(root)
        assert marker.read_text() == saved
        assert seen == [{first, second}] * 2
        for stamp in ("broken", "2020-01-01", (datetime.now(UTC) - timedelta(days=30)).isoformat()):
            marker.write_text(stamp)
            maintenance.maintain_cache(root)
            assert marker.read_text() != stamp
        assert seen == [{first, second}] * 5


def test_cache_use_runs_after_unlock_and_retries_missing_marker(tmp_path: Path) -> None:
    from PIL import Image

    from clearml_yolo.adapters.storage.dataset_cache import cached_dataset

    root = tmp_path / "cache"
    source = tmp_path / "data.csv"
    source.write_text(
        "image_name,image_path,instance_label,bbox_x_tl,bbox_y_tl,bbox_x_br,bbox_y_br,split\n"
        "a.jpg,a.jpg,cat,1,1,11,11,train\nb.jpg,b.jpg,cat,1,1,11,11,val\n"
    )
    for name in ("a.jpg", "b.jpg"):
        Image.new("RGB", (16, 16)).save(tmp_path / name)
    marker = root / ".last_reflink"
    for _ in range(2):
        with cached_dataset(source, root):
            assert not marker.exists()
        assert marker.is_file()
        marker.unlink()


def test_maintenance_io_failure_is_nonfatal(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    (tmp_path / ".locks").mkdir()

    def fail(_paths: Iterable[Path]) -> DedupResult:
        raise OSError("offline")

    monkeypatch.setattr(maintenance, "deduplicate_files", fail)
    maintenance.maintain_cache(tmp_path)
    assert not (tmp_path / ".last_reflink").exists()


@pytest.mark.parametrize("version", [1, 2, 3])
def test_legacy_inventory_skips_loop_without_losing_other_entries(tmp_path: Path, version: int) -> None:
    (tmp_path / ".locks").mkdir()
    first = _entry(tmp_path, "a", legacy=True)
    entry = first.parents[2]
    marker = entry / "completion.json"
    completion = maintenance.CacheCompletion.model_validate_json(marker.read_bytes())
    completion.preparation_version = version
    marker.write_text(completion.model_dump_json())
    assert list(maintenance._entry_images(entry)) == [first]
    (entry / "images").rename(entry / "original")
    (entry / "images").symlink_to("images")
    assert not list(maintenance._entry_images(entry))
    _entry(tmp_path, "b")
    maintenance.maintain_cache(tmp_path)
    assert (tmp_path / ".last_reflink").is_file()
