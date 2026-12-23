"""Local dataset and paired benchmark quality contracts."""

from pathlib import Path

import numpy as np
import pytest
from PIL import Image

from clearml_yolo.adapters.yolo.benchmark_data import class_names, evaluate, prepare, samples


def _dataset(root: Path) -> Path:
    data = root / "data.yaml"
    data.write_text("path: files\nval: images/val\ntrain: [train.txt]\nnames: {1: bolt, 0: nut}\nnc: 2\n")
    directory = root / "files/images/val"
    directory.mkdir(parents=True)
    (root / "files/labels/val").mkdir(parents=True)
    for index in range(5):
        Image.new("RGB", (4, 2), "red").save(directory / f"{index}.png")
    (directory / "alias.png").hardlink_to(directory / "0.png")
    (root / "files/train.txt").write_text("".join(f"./images/val/{i}.png\n" for i in range(5)))
    return data


def test_disjoint_seeded_draw(tmp_path: Path) -> None:
    data = _dataset(tmp_path)
    assert class_names(data) == ["nut", "bolt"]
    quality, calibration = samples(data, "val", "train", 3, 10, 42)
    assert (quality, calibration) == samples(data, "val", "train", 3, 10, 42)
    assert len(quality) == 3
    assert len(calibration) == 2
    assert len({path.stat().st_ino for path in quality + calibration}) == 5
    assert samples(data, "val", "missing", 3, 0, 42) == (quality, [])
    with pytest.raises(ValueError, match="No calibration"):
        samples(data, "val", "train", 10, 1, 42)


@pytest.mark.parametrize("names", ["{}", "{1: bolt}", "[nut, nut]", "[null]", "[bolt]"])
def test_invalid_class_metadata(tmp_path: Path, names: str) -> None:
    data = tmp_path / "data.yaml"
    data.write_text(f"names: {names}\nnc: 2")
    with pytest.raises(ValueError, match=r"class|Class"):
        class_names(data)


def test_letterbox_and_label_validation(tmp_path: Path) -> None:
    data = _dataset(tmp_path)
    path = data.parent / "files/images/val/0.png"
    label = data.parent / "files/labels/val/0.txt"
    label.write_text("1 0.5 0.5 1 1\n")
    image, target = prepare(path, 9, 8, 2, labeled=True)
    assert tuple(image.shape) == (1, 3, 9, 8)
    np.testing.assert_allclose(image[0, :, 0, 0].numpy(), 114 / 255)
    assert image[0, :, 2, 0].tolist() == [1, 0, 0]
    assert target.tolist() == [[1, 0, 2, 8, 6]]
    label.write_text("2 0.5 0.5 1 1\n")
    with pytest.raises(ValueError, match="class 2"):
        prepare(path, 9, 8, 2, labeled=True)
    assert prepare(path, 9, 8, 2, labeled=False)[1].shape == (0, 5)
    assert label.read_text() == "2 0.5 0.5 1 1\n"


def test_evaluate_matches_ranked_detections_and_preserves_input() -> None:
    import torch

    good = torch.tensor([4, 4, 8, 4, 0, 0.9]).reshape(1, 6, 1)
    target = torch.tensor([[1.0, 0, 2, 8, 6]])
    empty = torch.empty((0, 5))
    assert min(evaluate([good], [target], 2)) > 0.99
    assert evaluate([torch.zeros_like(good)], [target], 2) == (0, 0)
    assert good[0, 0, 0].item() == 4
    assert max(evaluate([good, good], [empty, target], 2)) < 0.6
    with pytest.raises(ValueError, match="Nonfinite"):
        evaluate([good * float("nan")], [target], 2)
    with pytest.raises(ValueError, match="foreground"):
        evaluate([good], [empty], 2)


def test_local_source_validation(tmp_path: Path) -> None:
    data = _dataset(tmp_path)
    with pytest.raises(ValueError, match="invalid YOLO split"):
        samples(data, "test", "train", 1, 0, 7)
    with pytest.raises(ValueError, match="Quality limit"):
        samples(data, "val", "train", 0, 0, 7)
    (tmp_path / "files/train.txt").write_text("")
    with pytest.raises(ValueError, match="No images"):
        samples(data, "train", "val", 1, 0, 7)
    data.write_text("names: [")
    with pytest.raises(ValueError, match="Invalid dataset YAML"):
        class_names(data)


def test_manifest_order_independent_of_directory_walk(tmp_path: Path) -> None:
    data = _dataset(tmp_path)
    manifest = tmp_path / "files/train.txt"
    images = [f"./images/val/{index}.png" for index in range(5)]
    manifest.write_text("\n".join(reversed(images)))
    quality, _ = samples(data, "train", "val", 3, 0, 42)
    assert [path.name for path in quality] == ["4.png", "2.png", "3.png"]
