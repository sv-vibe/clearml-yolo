"""Apply MMDetection's own ``--cfg-options`` to an original config, except what CY owns."""

import ast
from collections.abc import Iterator, Mapping
from typing import Any

from loguru import logger

from clearml_yolo.core.models import ModelConfig

CONFIGS = {
    "rtmdet_tiny": "rtmdet/rtmdet_tiny_8xb32-300e_coco.py",
    "rtmdet_s": "rtmdet/rtmdet_s_8xb32-300e_coco.py",
    "rtmdet_m": "rtmdet/rtmdet_m_8xb32-300e_coco.py",
    "rtmdet_l": "rtmdet/rtmdet_l_8xb32-300e_coco.py",
    "dino_r50": "dino/dino-4scale_r50_8xb2-12e_coco.py",
    "faster_rcnn_r50": "faster_rcnn/faster-rcnn_r50_fpn_1x_coco.py",
    "cascade_rcnn_r50": "cascade_rcnn/cascade-rcnn_r50_fpn_1x_coco.py",
    "retinanet_r50": "retinanet/retinanet_r50_fpn_1x_coco.py",
}
# The sections that MMEngine's runner reads. Other names, such as train_pipeline, are only
# variables of the config file: changing them after loading has no effect.
SECTIONS = frozenset(
    {
        "model",
        "train_dataloader",
        "val_dataloader",
        "test_dataloader",
        "train_cfg",
        "val_cfg",
        "optim_wrapper",
        "param_scheduler",
        "auto_scale_lr",
        "default_hooks",
        "custom_hooks",
        "env_cfg",
        "log_processor",
        "log_level",
        "sync_bn",
        "find_unused_parameters",
        "model_wrapper_cfg",
    }
)
_DATASET = "the ground_truth table"
# A path that must keep its original value, and the CY setting to use for it.
OWNED: dict[str, str] = {
    "train_cfg.max_epochs": "model.train.epochs",
    "train_cfg.type": "",
    "train_cfg.by_epoch": "",
    "train_dataloader.batch_size": "model.train.batch",
    "train_dataloader.num_workers": "model.train.workers",
    "train_dataloader.persistent_workers": "model.train.workers",
    "val_dataloader.num_workers": "model.train.workers",
    "val_dataloader.persistent_workers": "model.train.workers",
    "optim_wrapper.type": "model.train.amp",
    "optim_wrapper.optimizer.lr": "model.train.lr",
    "optim_wrapper.optimizer.weight_decay": "model.train.weight_decay",
    "optim_wrapper.accumulative_counts": "model.train.grad_accum_steps",
    "model.backbone.init_cfg": "model.train.pretrained or model.train.backbone_weights",
    "default_hooks.checkpoint.type": "",
    "default_hooks.checkpoint.save_best": "",
    "default_hooks.checkpoint.rule": "",
    "default_hooks.checkpoint.out_dir": "",
    **{
        f"model.test_cfg.{prefix}{name}": f"model.predict.{setting}"
        for prefix in ("", "rcnn.")
        for name, setting in (("score_thr", "conf"), ("nms.iou_threshold", "iou"), ("max_per_img", "max_det"))
    },
}
DATASET_KEYS = frozenset({"ann_file", "data_root", "data_prefix", "metainfo"})
COCO_CLASSES = 80
MISSING = object()


def nodes(value: Any) -> Iterator[Any]:
    """Yield every mapping in a config value."""
    if isinstance(value, Mapping):
        yield value
        value = value.values()
    elif not isinstance(value, list | tuple):
        return
    for item in value:
        yield from nodes(item)


def lookup(config: Any, path: str) -> Any:
    """Read a dotted path from a config or one of its parts, or return ``MISSING``."""
    for key in path.split("."):
        # MMEngine's top-level Config is not a Mapping, although its parts are.
        if not hasattr(config, "keys") or key not in config:
            return MISSING
        config = config[key]
    return config


def _native_value(value: Any) -> Any:
    """Read ``"(640, 640)"`` as a tuple, as MMDetection's command line does."""
    if isinstance(value, Mapping):
        return {str(key): _native_value(item) for key, item in value.items()}
    if isinstance(value, list):
        return [_native_value(item) for item in value]
    if isinstance(value, str) and value.startswith("(") and value.endswith(")"):
        try:
            parsed = ast.literal_eval(value)
        except (SyntaxError, ValueError) as error:
            raise ValueError(f"model.cfg_options has an invalid tuple: {value}") from error
        return parsed if isinstance(parsed, tuple) else value
    return value


def original_config(preset: str) -> Any:
    from cy_mmdet.config import config_path
    from mmengine.config import Config

    return Config.fromfile(config_path(CONFIGS[preset]))


def has_ema(native: Any) -> bool:
    return any(hook.get("type") == "EMAHook" for hook in native.get("custom_hooks") or [])


def input_size(native: Any) -> tuple[str, int | tuple[int, int]]:
    """Describe how the test pipeline resizes an image, with sizes as height and width."""
    pipeline = list(nodes(native.test_dataloader.dataset.pipeline))
    resize = next((step for step in pipeline if step.get("type") == "Resize"), None)
    if resize is None or not isinstance(resize.get("scale"), tuple):
        raise ValueError("The MMDetection test pipeline needs a Resize step with a (width, height) scale")
    width, height = resize["scale"]
    if resize.get("keep_ratio") and not any(step.get("type") == "Pad" and step.get("size") for step in pipeline):
        return "shortest_edge", min(width, height)
    size = width if width == height else (height, width)
    return ("letterbox" if resize.get("keep_ratio") else "stretch"), size


def _reject_owned_names(options: Any) -> None:
    for node in nodes(options):
        for key, value in node.items():
            name = str(key).rpartition(".")[2]
            if name in DATASET_KEYS or (name == "num_classes" and value != COCO_CLASSES):
                raise ValueError(f"model.cfg_options cannot set {key}; CY takes it from {_DATASET}")


def _reject_changes(original: Any, native: Any) -> None:
    for path, setting in OWNED.items():
        if lookup(original, path) != lookup(native, path):
            advice = f"; use {setting}" if setting else "; CY needs the original value"
            raise ValueError(f"model.cfg_options cannot change {path}{advice}")
    for loader in ("train_dataloader", "val_dataloader", "test_dataloader"):
        datasets = [node for node in nodes(native[loader]) if str(node.get("type", "")).endswith("Dataset")]
        if sum(node["type"] == "CocoDataset" for node in datasets) != 1:
            raise ValueError(f"model.cfg_options must keep exactly one CocoDataset in {loader}")


def _require_visible_values(config: ModelConfig, native: Any) -> None:
    """Keep the recorded settings true when options change what they describe."""
    _, size = input_size(native)
    if config.train.imgsz != size:
        expected = size if isinstance(size, int) else list(size)
        raise ValueError(f"The MMDetection test pipeline uses {expected}; set model.train.imgsz={expected}")
    if config.train.use_ema != has_ema(native):
        raise ValueError(f"Set model.train.use_ema={str(has_ema(native)).lower()} to match custom_hooks")
    if native.val_dataloader.dataset.pipeline != native.test_dataloader.dataset.pipeline:
        logger.warning(
            "Validation and prediction use different MMDetection pipelines (val_dataloader, test_dataloader)"
        )


def configured(config: ModelConfig) -> Any:
    """Return the original config with the user's options, before CY binds the run."""
    native = original_config(config.preset)
    if not config.cfg_options:
        return native
    options = _native_value(config.cfg_options)
    for key in options:
        section = key.partition(".")[0]
        if section not in SECTIONS:
            hint = "; use train_dataloader.dataset.pipeline" if section == "train_pipeline" else ""
            hint = "; use val_dataloader and test_dataloader" if section == "test_pipeline" else hint
            raise ValueError(f"model.cfg_options.{section} is set by CY or has no effect in MMDetection{hint}")
    _reject_owned_names(options)
    original = native.copy()
    try:
        native.merge_from_dict(options)
    except (KeyError, TypeError) as error:
        raise ValueError(f"MMDetection cannot apply model.cfg_options: {error}") from error
    _reject_changes(original, native)
    _require_visible_values(config, native)
    return native
