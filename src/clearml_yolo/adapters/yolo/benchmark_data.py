"""Read local YOLO detection samples and score paired benchmark predictions."""

from pathlib import Path
from typing import Any

import numpy as np
import yaml

_BOX_FIELDS = 4
_RAW_RANK = 3


def _dataset(data: Path) -> dict[str, Any]:
    try:
        config = yaml.safe_load(data.read_text(encoding="utf-8"))
    except yaml.YAMLError as exc:
        raise ValueError(f"Invalid dataset YAML: {data}") from exc
    if not isinstance(config, dict) or not config:
        raise ValueError(f"Expected a YOLO dataset mapping in {data}")
    return config


def class_names(data: Path) -> list[str]:
    config = _dataset(data)
    names = config.get("names")
    if isinstance(names, dict):
        indexed = {str(key): name for key, name in names.items()}
        if set(indexed) != {str(index) for index in range(len(names))}:
            raise ValueError("Class indices must be consecutive starting at zero")
        names = [indexed[str(index)] for index in range(len(indexed))]
    if not isinstance(names, list) or not names or not all(isinstance(name, str) and name.strip() for name in names):
        raise ValueError(f"Expected non-empty class names in {data}")
    if len(set(names)) != len(names) or config.get("nc", len(names)) != len(names):
        raise ValueError("Expected distinct class names matching nc")
    return names


def _split(root: Path, config: dict[str, Any], split: str) -> list[Path]:
    from clearml_yolo.adapters.yolo.ground_truth import _collect_images

    entry = config.get(split)
    sources = entry if isinstance(entry, list) else [entry]
    entries = []
    for source in sources:
        if not isinstance(source, str) or not source.strip():
            raise ValueError(f"Missing or invalid YOLO split {split!r}")
        entries.append(str(root / source))
    paths = _collect_images(entries, split)
    if not paths:
        raise ValueError(f"No images in split {split!r}")
    return paths


def _draw(paths: list[Path], limit: int, seed: int, used: set[tuple[int, int]]) -> list[Path]:
    """Keep lexical paths for sidecars but deduplicate file aliases, including hard links."""
    result = []
    for index in np.random.default_rng(seed).permutation(len(paths)):
        path = paths[int(index)]
        if not path.is_file():
            raise ValueError(f"Expected a regular image file: {path}")
        stat = path.stat()
        key = stat.st_dev, stat.st_ino
        if key not in used:
            used.add(key)
            result.append(path)
            if len(result) == limit:
                break
    return result


def samples(
    data: Path,
    quality_split: str,
    calibration_split: str,
    quality_limit: int,
    calibration_limit: int,
    seed: int,
) -> tuple[list[Path], list[Path]]:
    if quality_limit < 1 or calibration_limit < 0:
        raise ValueError("Quality limit must be positive and calibration limit non-negative")
    config = _dataset(data)
    base = config.get("path", ".")
    if not isinstance(base, str) or not base:
        raise ValueError("Expected a local dataset path")
    root = data.absolute().parent / base
    used: set[tuple[int, int]] = set()
    quality = _draw(_split(root, config, quality_split), quality_limit, seed, used)
    if not calibration_limit:
        return quality, []
    calibration = _draw(_split(root, config, calibration_split), calibration_limit, seed, used)
    if not calibration:
        raise ValueError("No calibration images remain after excluding the quality sample")
    return quality, calibration


def prepare(path: Path, height: int, width: int, classes: int, *, labeled: bool) -> tuple[Any, Any]:
    """Apply the same rounded, centered letterbox geometry to pixels and targets."""
    import torch
    from ultralytics.data.augment import LetterBox
    from ultralytics.data.utils import img2label_paths
    from ultralytics.utils.patches import imread

    from clearml_yolo.adapters.yolo.ground_truth import _parse_label_file

    image = imread(path)
    if image is None:
        raise ValueError(f"Cannot decode image: {path}")
    original_h, original_w = image.shape[:2]
    ratio = min(height / original_h, width / original_w)
    w, h = max(1, round(original_w * ratio)), max(1, round(original_h * ratio))
    x, y = (width - w) // 2, (height - h) // 2
    canvas = LetterBox(new_shape=(height, width))(image=image)
    if not isinstance(canvas, np.ndarray):
        raise TypeError("Expected pixels from Ultralytics LetterBox")
    rgb = np.ascontiguousarray(canvas[:, :, ::-1].transpose(2, 0, 1))
    tensor = torch.from_numpy(rgb).unsqueeze(0).float().div_(255)
    label = Path(img2label_paths([str(path)])[0])
    rows = []
    if labeled and label.is_file():
        names = {index: str(index) for index in range(classes)}
        rows = [[int(key), *box] for key, *box in _parse_label_file(label, names)]
    targets = torch.tensor(rows, dtype=torch.float32).reshape(-1, 5)
    centers = targets[:, 1:3] * torch.tensor([w, h])
    half_size = targets[:, 3:5] * torch.tensor([w, h]) / 2
    targets[:, 1:3] = centers - half_size + torch.tensor([x, y])
    targets[:, 3:5] = centers + half_size + torch.tensor([x, y])
    return tensor, targets


def evaluate(predictions: list[Any], targets: list[Any], classes: int) -> tuple[float, float]:
    """Return mean AP at IoU 0.50:0.95 and AP50 as fractions on classes with foreground."""
    import torch
    from ultralytics.utils.metrics import _match_iou, ap_per_class, box_iou  # noqa: PLC2701 - match reference AP
    from ultralytics.utils.nms import non_max_suppression

    if not any(len(target) for target in targets):
        raise ValueError("Quality sample requires labeled foreground objects")
    thresholds = np.linspace(0.5, 0.95, 10, dtype=np.float32)
    stats = []
    for prediction, target in zip(predictions, targets, strict=True):
        if prediction.ndim != _RAW_RANK or tuple(prediction.shape[:2]) != (1, classes + _BOX_FIELDS):
            raise ValueError(f"Expected raw YOLO detection output, received {prediction.shape}")
        if not torch.isfinite(prediction).all():
            raise ValueError("Nonfinite YOLO detection output")
        detections = non_max_suppression(prediction.clone(), 0.001, 0.7, max_det=300, nc=classes)[0]
        iou = box_iou(target[:, 1:], detections[:, :4]) * (target[:, 0, None] == detections[:, 5])
        hits = _match_iou(iou.numpy(), thresholds)
        stats.append((hits, detections[:, 4].numpy(), detections[:, 5].numpy(), target[:, 0].numpy()))
    true_positive, confidence, predicted, actual = map(np.concatenate, zip(*stats, strict=True))
    ap = ap_per_class(true_positive, confidence, predicted, actual)[5]
    if not np.isfinite(ap).all() or not ap.size:
        raise ValueError("Cannot compute finite benchmark AP")
    return float(ap.mean()), float(ap[:, 0].mean())
