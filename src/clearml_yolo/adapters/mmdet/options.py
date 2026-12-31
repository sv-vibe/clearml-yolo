"""Apply MMDetection's own ``--cfg-options`` to an original config, except what CY owns."""

import ast
from collections.abc import Iterator, Mapping
from typing import Any

from loguru import logger

from clearml_yolo.core.models import ModelConfig, Preprocessing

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
        "compile",
        "activation_checkpointing",
        "efficient_conv_bn_eval",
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
AMP_KEYS = frozenset({"loss_scale", "dtype", "use_fsdp"})
MISSING = object()
BACKBONE_WEIGHTS = "model.backbone.init_cfg"
# MMDetection backbones that keep BatchNorm at its initial statistics unless norm_eval=False.
NORM_EVAL_BY_DEFAULT = frozenset(
    {
        "DetectoRS_ResNeXt",
        "DetectoRS_ResNet",
        "Darknet",
        "HRNet",
        "RegNet",
        "Res2Net",
        "ResNeSt",
        "ResNeXt",
        "ResNet",
        "ResNetV1d",
        "TridentResNet",
    }
)
# Here frozen_stages is a count, so 0 freezes nothing. Elsewhere 0 freezes the first layers.
COUNTS_FROZEN_STAGES = frozenset({"Darknet", "EfficientNet"})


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


def preprocessing(native: Any) -> Preprocessing:
    """Describe the input of a trained checkpoint."""
    source = native.model.get("data_preprocessor") or {}
    if not source.get("mean") or not source.get("std"):
        raise ValueError("The MMDetection data_preprocessor needs mean and std")
    resize, size = input_size(native)
    mean, std = ([float(value) / 255 for value in source[key]] for key in ("mean", "std"))
    return Preprocessing.model_validate(
        {
            "resize": resize,
            "size": size,
            "mean": mean,
            "std": std,
            "stride": source.get("pad_size_divisor", 32),
            "color": "RGB" if source.get("bgr_to_rgb") else "BGR",
        }
    )


def extra_checkpoints(model: Any) -> list[str]:
    """Find weights that a model part would load by itself, outside CY's asset handling."""
    return [
        str(node.get("pretrained") or node.get("checkpoint"))
        for node in nodes(model)
        if isinstance(node.get("pretrained") or node.get("checkpoint"), str)
    ]


def _merge(target: dict[str, Any], values: Mapping[str, Any], prefix: str) -> None:
    for key, value in values.items():
        path = f"{prefix}{key}"
        if key not in target:
            target[key] = value
        elif isinstance(target[key], dict) and isinstance(value, dict):
            _merge(target[key], value, f"{path}.")
        elif target[key] != value:
            raise ValueError(f"model.cfg_options sets {path} twice")


def nested(options: Mapping[str, Any]) -> dict[str, Any]:
    """Join dotted and nested keys; MMEngine alone would let a later section replace earlier keys."""
    result: dict[str, Any] = {}
    for dotted, value in options.items():
        *parents, name = dotted.split(".")
        branch: Any = {name: value}
        for parent in reversed(parents):
            branch = {parent: branch}
        _merge(result, branch, "")
    return result


def _reject_owned_names(options: Any) -> None:
    for node in nodes(options):
        for key, value in node.items():
            name = str(key).rpartition(".")[2]
            if name in DATASET_KEYS or (name == "num_classes" and value != COCO_CLASSES):
                raise ValueError(f"model.cfg_options cannot set {key}; CY takes it from {_DATASET}")
    if found := extra_checkpoints(options.get("model")):
        raise ValueError(
            f"model.cfg_options cannot load {found[0]}; use model.train.backbone_weights or model.train.weights"
        )


def _reject_changes(original: Any, native: Any) -> None:
    for path, setting in OWNED.items():
        changed = lookup(native, path)
        if path == BACKBONE_WEIGHTS and changed is MISSING:
            continue  # A replaced backbone gets its weights from model.train.
        if lookup(original, path) != changed:
            advice = f"; use {setting}" if setting else "; CY needs the original value"
            raise ValueError(f"model.cfg_options cannot change {path}{advice}")
    for loader in ("train_dataloader", "val_dataloader", "test_dataloader"):
        datasets = [node for node in nodes(native[loader]) if str(node.get("type", "")).endswith("Dataset")]
        if sum(node["type"] == "CocoDataset" for node in datasets) != 1:
            raise ValueError(f"model.cfg_options must keep exactly one CocoDataset in {loader}")


def _keeps_initial_values(backbone: Any) -> bool:
    """Tell whether a backbone never trains some layers or never updates its BatchNorm statistics."""
    kind = str(backbone.get("type")).rpartition(".")[2]
    if backbone.get("frozen_stages", -1) >= (1 if kind in COUNTS_FROZEN_STAGES else 0):
        return True
    # norm_eval does not affect GroupNorm or LayerNorm.
    batch_norm = "BN" in str((backbone.get("norm_cfg") or {}).get("type", "BN"))
    return batch_norm and bool(backbone.get("norm_eval", kind in NORM_EVAL_BY_DEFAULT))


def _require_visible_values(config: ModelConfig, native: Any) -> None:
    """Keep the recorded settings true when options change what they describe."""
    _, size = input_size(native)
    if config.train.imgsz != size:
        expected = size if isinstance(size, int) else list(size)
        raise ValueError(f"The MMDetection test pipeline uses {expected}; set model.train.imgsz={expected}")
    if config.train.use_ema != has_ema(native):
        raise ValueError(f"Set model.train.use_ema={str(has_ema(native)).lower()} to match custom_hooks")
    if not config.train.amp and (found := AMP_KEYS & native.optim_wrapper.keys()):
        raise ValueError(f"optim_wrapper.{min(found)} needs model.train.amp=true")
    train = config.train
    started = train.pretrained or train.weights is not None or train.backbone_weights is not None
    if not started and _keeps_initial_values(native.model.backbone):
        raise ValueError(
            "The MMDetection backbone keeps frozen_stages or norm_eval, so it cannot train from random weights; "
            "provide weights, or unfreeze it: frozen_stages=-1 (0 for EfficientNet) and norm_eval=false"
        )
    if native.val_dataloader.dataset.pipeline != native.test_dataloader.dataset.pipeline:
        logger.warning(
            "Validation and prediction use different MMDetection pipelines (val_dataloader, test_dataloader)"
        )


def configured(config: ModelConfig) -> Any:
    """Return the original config with the user's options, before CY binds the run."""
    native = original_config(config.preset)
    if not config.cfg_options:
        return native
    options = nested(_native_value(config.cfg_options))
    for section in options:
        if section not in SECTIONS:
            hint = "; use train_dataloader.dataset.pipeline" if section == "train_pipeline" else ""
            hint = "; use val_dataloader and test_dataloader" if section == "test_pipeline" else hint
            raise ValueError(f"model.cfg_options.{section} is set by CY or has no effect in MMDetection{hint}")
    _reject_owned_names(options)
    original = native.copy()
    try:
        native.merge_from_dict(options)
    except (AttributeError, KeyError, TypeError) as error:
        raise ValueError(f"MMDetection cannot apply model.cfg_options: {error}") from error
    try:
        _reject_changes(original, native)
        _require_visible_values(config, native)
        preprocessing(native)
    except (AttributeError, KeyError, TypeError) as error:
        raise ValueError(f"model.cfg_options builds an invalid MMDetection config: {error}") from error
    return native
