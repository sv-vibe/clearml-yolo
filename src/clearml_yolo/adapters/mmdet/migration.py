"""Translate an existing MMDetection 3.x config into a CY recipe that builds the same config."""

from collections.abc import Mapping
from pathlib import Path
from typing import Any
from urllib.parse import urlsplit

from clearml_yolo.adapters.mmdet.options import (
    COCO_CLASSES,
    CONFIGS,
    DATASET_KEYS,
    MISSING,
    OWNED,
    SECTIONS,
    configured,
    has_ema,
    input_size,
    lookup,
    nodes,
    original_config,
)
from clearml_yolo.core.models import ModelConfig

_DELETE = "_delete_"
_REPLACED_BY_CY = ("work_dir", "resume", "visualizer", "val_evaluator", "test_evaluator")


def _plain(value: Any) -> Any:
    """Copy a config value as YAML data; tuples use MMDetection's command-line text form."""
    if isinstance(value, Mapping):
        return {str(key): _plain(item) for key, item in value.items()}
    if isinstance(value, tuple) and not any(True for _ in nodes(value)):
        return repr(value)
    if isinstance(value, list | tuple):
        return [_plain(item) for item in value]
    if value is None or isinstance(value, bool | int | float | str):
        return value
    raise ValueError(f"The config value has no YAML form: {value!r}")


def _needs_delete(value: Any) -> bool:
    return isinstance(value, dict) and _DELETE in value


def difference(base: Any, target: Any) -> Any:
    """Return the ``cfg_options`` value that turns ``base`` into ``target``."""
    if isinstance(base, Mapping) and isinstance(target, Mapping):
        if base.keys() - target.keys():
            return {_DELETE: True, **_plain(target)}
        changed = {}
        for key, value in target.items():
            if key not in base:
                changed[key] = _plain(value)
            elif base[key] != value or type(base[key]) is not type(value):
                changed[key] = difference(base[key], value)
        return changed
    if isinstance(base, list) and isinstance(target, list) and len(base) == len(target):
        pairs = {str(index): pair for index, pair in enumerate(zip(base, target, strict=True)) if pair[0] != pair[1]}
        if all(isinstance(item, Mapping) for pair in pairs.values() for item in pair):
            changed = {index: difference(*pair) for index, pair in pairs.items()}
            # MMEngine cannot delete keys inside one list item.
            if not any(_needs_delete(value) for value in changed.values()):
                return changed
    if isinstance(target, Mapping):
        return {_DELETE: True, **_plain(target)}
    return _plain(target)


def _assign(config: Any, path: str, value: Any) -> None:
    parent, _, name = path.rpartition(".")
    node = lookup(config, parent)
    if not isinstance(node, Mapping):
        return
    if value is MISSING:
        node.pop(name, None)  # type: ignore[attr-defined]  # ConfigDict is a mutable mapping
    else:
        node[name] = value  # type: ignore[index]


def _require_supported(source: Any) -> None:
    if "train_dataloader" not in source or "optim_wrapper" not in source:
        raise ValueError("Only complete MMDetection 3.x training configs can be migrated")
    if source.get("custom_imports"):
        raise ValueError("The config imports custom code (custom_imports), which CY does not load")
    loop = source.train_cfg
    if loop.get("type", "EpochBasedTrainLoop") != "EpochBasedTrainLoop" or not loop.get("by_epoch", True):
        raise ValueError("CY supports only epoch-based training")


def _drop_default_scope(source: Any) -> None:
    """Remove the marks of ``mmdet::`` bases; CY's originals already use that scope."""
    for section in source.values():
        for node in nodes(section):
            if node.get("_scope_") == "mmdet":
                del node["_scope_"]


def _reset_dataset(source: Any) -> None:
    """Drop what CY takes from the ground truth: files, class names and the class count."""
    counts = {node["num_classes"] for node in nodes(source.model) if "num_classes" in node}
    if len(counts) > 1:
        raise ValueError(f"The model uses several class counts: {sorted(counts)}")
    for node in nodes(source.model):
        if "num_classes" in node:
            node["num_classes"] = COCO_CLASSES
    for section in ("train_dataloader", "val_dataloader", "test_dataloader"):
        for node in nodes(source[section]):
            if node.get("type") == "CocoDataset":
                for key in DATASET_KEYS:
                    node.pop(key, None)


def _select(source: Any, preset: str | None) -> str:
    """Choose the preset with the fewest differences in the same detector type."""
    candidates = {name: original_config(name).model for name in CONFIGS if preset in {None, name}}
    matching = {name: model for name, model in candidates.items() if model.type == source.model.type}
    if not matching:
        raise ValueError(f"No mmdet preset matches the detector type {source.model.type}")
    return min(matching, key=lambda name: len(str(difference(matching[name], source.model))))


def _file(location: str, setting: str, notes: list[str]) -> str:
    if "://" in location:
        name = Path(urlsplit(location).path).name or urlsplit(location).netloc
        notes.append(f"Download {location} and set model.train.{setting} to the file; it now names {name}")
        return name
    return location


def _visible_settings(source: Any, original: Any, notes: list[str]) -> dict[str, Any]:
    optimizer, loader = source.optim_wrapper, source.train_dataloader
    for name in ("lr", "weight_decay"):
        if optimizer.optimizer.get(name) is None:
            raise ValueError(f"The optimizer does not set {name}")
    seed = (source.get("randomness") or {}).get("seed")
    if seed is None:
        notes.append("The config sets no seed; CY uses model.train.seed=0")
    if source.val_dataloader.get("num_workers") != loader.get("num_workers"):
        notes.append("model.train.workers now applies to training and validation")
    amp = optimizer.get("type") == "AmpOptimWrapper"
    if amp and source.model.type in {"FasterRCNN", "CascadeRCNN"}:
        notes.append("AMP is off: MMDetection trains large boxes of two-stage models incorrectly with it")
        amp = False
    train: dict[str, Any] = {
        "epochs": source.train_cfg.max_epochs,
        "batch": loader.batch_size,
        "workers": loader.num_workers,
        "lr": optimizer.optimizer.lr,
        "weight_decay": optimizer.optimizer.weight_decay,
        "grad_accum_steps": optimizer.get("accumulative_counts", 1),
        "seed": seed or 0,
        "amp": amp,
        "use_ema": has_ema(source),
        "imgsz": input_size(source)[1],
    }
    if source.get("load_from"):
        train["weights"] = _file(source.load_from, "weights", notes)
    else:
        initial = lookup(source, "model.backbone.init_cfg")
        train["pretrained"] = isinstance(initial, Mapping) and initial.get("type") == "Pretrained"
        if train["pretrained"] and initial != lookup(original, "model.backbone.init_cfg"):
            train["backbone_weights"] = _file(initial["checkpoint"], "backbone_weights", notes)
    return train


def _without_files(value: Any) -> Any:
    """Ignore annotation paths, which always differ and have their own note."""
    if isinstance(value, Mapping):
        return {key: item for key, item in value.items() if key != "ann_file"}
    return value


def _limits(source: Any) -> dict[str, Any]:
    limits = source.model.test_cfg.get("rcnn", source.model.test_cfg)
    found = {
        "conf": lookup(limits, "score_thr"),
        "iou": lookup(limits, "nms.iou_threshold"),
        "max_det": lookup(limits, "max_per_img"),
    }
    return {key: value for key, value in found.items() if value is not MISSING}


def migrate(path: Path, preset: str | None = None) -> tuple[ModelConfig, list[str]]:
    """Return the recipe and the points a user must still handle."""
    from mmengine.config import Config

    source = Config.fromfile(path, import_custom_modules=False)
    _require_supported(source)
    _drop_default_scope(source)
    selected = _select(source, preset)
    original = original_config(selected)
    notes: list[str] = []
    files = [str(node["ann_file"]) for node in nodes(source.train_dataloader) if node.get("ann_file")]
    listed = ", ".join(files) or "no annotation file"
    notes.append(f"The dataset is not migrated ({listed}); set ground_truth to a CY CSV")
    train, predict = _visible_settings(source, original, notes), _limits(source)
    notes.extend(
        f"{name} is not migrated; CY manages it"
        for name in _REPLACED_BY_CY
        if source.get(name) and _without_files(source[name]) != _without_files(original.get(name))
    )
    _reset_dataset(source)
    expected = original.copy()
    _reset_dataset(expected)
    for owned in OWNED:
        _assign(source, owned, lookup(expected, owned))
    options = {}
    for section in sorted(SECTIONS & (source.keys() | expected.keys())):
        if section == "auto_scale_lr" and section not in source:
            continue  # It is off unless a config enables it.
        if section == "custom_hooks" and section not in source:
            source[section] = []
        if section not in source:
            raise ValueError(f"The config removes the section {section}")
        if section not in expected or source[section] != expected[section]:
            options[section] = difference(expected.get(section, MISSING), source[section])
    recipe = ModelConfig.model_validate(
        {"backend": "mmdet", "preset": selected, "train": train, "predict": predict, "cfg_options": options}
    )
    rebuilt = configured(recipe)
    _reset_dataset(rebuilt)
    for section in options:
        if rebuilt[section] != source[section]:
            raise RuntimeError(f"The migrated recipe does not reproduce the section {section}")
    return recipe, notes
