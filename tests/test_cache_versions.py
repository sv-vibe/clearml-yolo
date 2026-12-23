"""Managed version references are optional hints. Original bytes remain authoritative."""

import os
from dataclasses import replace
from pathlib import Path

import pytest
from PIL import Image

from clearml_yolo.adapters.storage import dataset_export, reflink
from clearml_yolo.adapters.storage.cache_versions import parent_images
from clearml_yolo.adapters.storage.dataset_cache import cached_dataset
from clearml_yolo.adapters.storage.dataset_records import validate_published_csv


def test_reuse_parent_across_split_changes(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    root = tmp_path / "cache"
    source = tmp_path / "truth.csv"
    header = "image_name,image_path,instance_label,bbox_x_tl,bbox_y_tl,bbox_x_br,bbox_y_br,split\n"
    for name in ("a.jpg", "b.jpg", "c.jpg"):
        Image.new("RGB", (16, 16)).save(tmp_path / name)
    source.write_text(header + "a.jpg,a.jpg,cat,1,1,12,12,train\nb.jpg,b.jpg,cat,1,1,12,12,val\n")
    version = "../opaque-id"
    first = replace(validate_published_csv(source), managed_dataset_id=version)
    with cached_dataset(first, root) as data:
        entry = data.data.parent
        with parent_images(root, version, "flat") as locked:
            assert not locked
    previous = entry / "images/train/a.jpg"
    with parent_images(root, version, "flat") as available:
        assert available["a.jpg"] == previous
    with parent_images(root, version, "coco") as absent:
        assert not absent
    source.write_text(header + "a.jpg,a.jpg,dog,2,2,10,10,val\nc.jpg,c.jpg,dog,2,2,10,10,train\n")
    child = replace(validate_published_csv(source), managed_dataset_id="second", managed_parent_id=version)
    original = reflink.clone_or_copy
    used: list[Path] = []

    def track(src: Path, dst: Path) -> bool:
        used.append(src)
        return original(src, dst)

    monkeypatch.setattr(dataset_export, "clone_or_copy", track)
    real_stat = Path.stat

    def different_disk(path: Path, *, follow_symlinks: bool = True) -> os.stat_result:
        state = real_stat(path, follow_symlinks=follow_symlinks)
        if path == tmp_path / "a.jpg":
            return os.stat_result((*state[:2], state.st_dev + 1, *state[3:]))
        return state

    monkeypatch.setattr(Path, "stat", different_disk)
    with cached_dataset(child, root) as prepared:
        output = prepared.data.parent
        assert used == [previous, tmp_path / "c.jpg"]
        assert (output / "images/val/a.jpg").read_bytes() == previous.read_bytes()
        assert not (output / "images/val/b.jpg").exists()
        assert (output / "labels/val/a.txt").read_text() != (entry / "labels/train/a.txt").read_text()
    assert (entry / "images/val/b.jpg").is_file()


def test_stale_replica_cannot_substitute_bytes(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    source, stale, output = (tmp_path / name for name in ("original.jpg", "stale.jpg", "output.jpg"))
    source.write_bytes(b"right")
    stale.write_bytes(b"wrong")
    writer = dataset_export._ImageWriter(source.stat().st_dev, {}, ())
    monkeypatch.setattr(writer, "_candidates", lambda *_: iter([tmp_path / "gone.jpg", stale]))
    writer.write("original.jpg", source, output)
    assert writer.reused == 0
    assert output.read_bytes() == source.read_bytes()
