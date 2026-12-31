"""Translate an existing MMDetection 3.x config into a CY recipe that builds the same config."""

import inspect
from collections.abc import Mapping
from pathlib import Path
from typing import Any
from urllib.parse import urlsplit

from clearml_yolo.adapters.mmdet.options import (
    AMP_KEYS,
    BACKBONE_WEIGHTS,
    COCO_CLASSES,
    CONFIGS,
    DATASET_KEYS,
    MISSING,
    OWNED,
    SECTIONS,
    configured,
    extra_checkpoints,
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
    if source.optim_wrapper.get("type", "OptimWrapper") not in {"OptimWrapper", "AmpOptimWrapper"}:
        raise ValueError(f"The optimizer wrapper {source.optim_wrapper.type} is not supported")
    for section in ("train_dataloader", "val_dataloader", "test_dataloader"):
        for node in nodes(source[section]):
            if "ann_file" in node and node.get("type") != "CocoDataset":
                raise ValueError(f"Only CocoDataset can be migrated, not {node.get('type')}")
    parts = {key: value for key, value in source.model.items() if key != "backbone"}
    backbone = {key: value for key, value in source.model.backbone.items() if key != "init_cfg"}
    if found := extra_checkpoints([parts, backbone]):
        raise ValueError(f"The model loads {found[0]} outside backbone.init_cfg, which CY does not support")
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


def _note_owned_changes(source: Any, expected: Any, notes: list[str]) -> None:
    """Report original values that CY replaces and that no recipe setting carries."""
    hook = source.default_hooks.get("checkpoint") or {}
    for key in ("save_best", "rule", "out_dir"):
        value = hook.get(key)
        if value is not None and (key, value) not in {
            ("save_best", "auto"),
            ("save_best", "coco/bbox_mAP"),
            ("rule", "greater"),
        }:
            notes.append(f"default_hooks.checkpoint.{key}={value} is not migrated; CY selects by coco/bbox_mAP")
    for loader in ("train_dataloader", "val_dataloader"):
        value = source[loader].get("persistent_workers")
        if value is not None and value != expected[loader].get("persistent_workers"):
            notes.append(f"{loader}.persistent_workers={value} is not migrated; CY keeps workers between epochs")


def _select(source: Any, preset: str | None) -> str:
    """Choose the preset with the fewest differences in the same detector type."""
    candidates = {name: original_config(name).model for name in CONFIGS if preset in {None, name}}
    matching = {name: model for name, model in candidates.items() if model.type == source.model.type}
    if not matching:
        raise ValueError(f"No mmdet preset matches the detector type {source.model.type}")
    return min(matching, key=lambda name: len(str(difference(matching[name], source.model))))


def _url(location: str) -> str:
    """Resolve the short names of model zoos to the address that MMEngine downloads."""
    from mmengine.runner.checkpoint import get_external_models, get_torchvision_models

    scheme, _, name = location.partition("://")
    if scheme in {"torchvision", "modelzoo"}:
        return str(get_torchvision_models().get(name, location))
    if scheme in {"open-mmlab", "openmmlab"}:
        return str(get_external_models().get(name, location))
    return location


def _file(location: str, setting: str, notes: list[str]) -> str:
    location = _url(location)
    if "://" in location:
        name = Path(urlsplit(location).path).name or urlsplit(location).netloc
        notes.append(f"Download {location} and set model.train.{setting} to the file; it now names {name}")
        return name
    return location


def _weight_decay(optimizer: Any) -> float:
    """Return the configured value, or the default of the optimizer class."""
    if optimizer.get("weight_decay") is not None:
        return float(optimizer.weight_decay)
    # Importing the module registers PyTorch's optimizers.
    from mmengine.optim import OPTIMIZERS

    parameters = inspect.signature(OPTIMIZERS.get(optimizer.type)).parameters
    if "weight_decay" not in parameters:
        raise ValueError(f"The optimizer {optimizer.type} has no weight_decay")
    return float(parameters["weight_decay"].default)


def _initial_weights(source: Any, original: Any, notes: list[str]) -> dict[str, Any]:
    """Translate load_from or the pretrained backbone."""
    train: dict[str, Any] = {}
    if source.get("load_from"):
        return {"weights": _file(source.load_from, "weights", notes)}
    initial = lookup(source, BACKBONE_WEIGHTS)
    # Some backbones take a checkpoint without type='Pretrained'.
    train["pretrained"] = isinstance(initial, Mapping) and bool(initial.get("checkpoint"))
    if not train["pretrained"] and initial is not MISSING and initial:
        notes.append(f"model.backbone.init_cfg={initial} is not migrated; the backbone uses its default initialization")
    if train["pretrained"] and initial != lookup(original, BACKBONE_WEIGHTS):
        train["backbone_weights"] = _file(initial["checkpoint"], "backbone_weights", notes)
    return train


def _visible_settings(source: Any, original: Any, notes: list[str]) -> dict[str, Any]:
    optimizer, loader = source.optim_wrapper, source.train_dataloader
    if optimizer.optimizer.get("lr") is None:
        raise ValueError("The optimizer does not set lr")
    seed = (source.get("randomness") or {}).get("seed")
    if seed is None:
        notes.append("The config sets no seed; CY uses model.train.seed=0")
    if extra := (source.get("randomness") or {}).keys() - {"seed"}:
        notes.append(f"randomness.{', '.join(sorted(extra))} is not migrated; CY sets only the seed")
    if source.val_dataloader.get("num_workers") != loader.get("num_workers"):
        notes.append("model.train.workers now applies to training and validation")
    amp = optimizer.get("type") == "AmpOptimWrapper"
    if amp and source.model.type in {"FasterRCNN", "CascadeRCNN"}:
        notes.append("AMP is off: MMDetection trains large boxes of two-stage models incorrectly with it")
        amp = False
    if not amp:
        for key in AMP_KEYS:
            optimizer.pop(key, None)
    train: dict[str, Any] = {
        "epochs": source.train_cfg.max_epochs,
        "batch": loader.batch_size,
        "workers": loader.num_workers,
        "lr": optimizer.optimizer.lr,
        "weight_decay": _weight_decay(optimizer.optimizer),
        "grad_accum_steps": optimizer.get("accumulative_counts", 1),
        "seed": seed or 0,
        "amp": amp,
        "use_ema": has_ema(source),
        "imgsz": input_size(source)[1],
    }
    return train | _initial_weights(source, original, notes)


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


def _options(source: Any, expected: Any) -> dict[str, Any]:
    """Collect the differences of every section that the runner reads."""
    options = {}
    for section in sorted(SECTIONS & (source.keys() | expected.keys())):
        if section == "auto_scale_lr" and section not in source:
            continue  # It is off unless a config enables it.
        if section == "custom_hooks" and section not in source:
            source[section] = []
        if section not in source:
            raise ValueError(f"The config removes the section {section}")
        if section not in expected or source[section] != expected[section]:
            options[section] = (
                difference(expected[section], source[section]) if section in expected else _plain(source[section])
            )
    return options


def migrate(path: Path, preset: str | None = None) -> tuple[ModelConfig, list[str]]:
    """Return the recipe and the points a user must still handle."""
    from mmengine.config import Config

    source = Config.fromfile(path, import_custom_modules=False)
    _require_supported(source)
    _drop_default_scope(source)
    if source.get("data_preprocessor") and "data_preprocessor" not in source.model:
        source.model.data_preprocessor = source.data_preprocessor  # As MMEngine's runner does.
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
    _note_owned_changes(source, original, notes)
    _reset_dataset(source)
    expected = original.copy()
    _reset_dataset(expected)
    for owned in OWNED:
        _assign(source, owned, lookup(expected, owned))
    for config in (source, expected):
        _assign(config, BACKBONE_WEIGHTS, MISSING)
    options = _options(source, expected)
    recipe = ModelConfig.model_validate(
        {"backend": "mmdet", "preset": selected, "train": train, "predict": predict, "cfg_options": options}
    )
    rebuilt = configured(recipe)
    _reset_dataset(rebuilt)
    _assign(rebuilt, BACKBONE_WEIGHTS, MISSING)
    for section in options:
        if rebuilt[section] != source[section]:
            raise ValueError(f"The migrated recipe does not reproduce the section {section}")
    return recipe, notes
