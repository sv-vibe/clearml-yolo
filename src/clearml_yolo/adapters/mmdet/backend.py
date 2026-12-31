"""Run the original MMDetection configs with MMEngine's own runner.

The adapter changes only what a run must own: the dataset, the output directory, the device,
the seed and the settings the user sees under ``model.train`` and ``model.predict``. Data
pipelines, optimizer rules, schedules, hooks and losses stay as MMDetection ships them.
The SDK objects are untyped at this boundary; project records remain typed.
"""

import importlib.metadata
import json
import math
import os
from collections.abc import Callable, Generator, Mapping, Sequence
from contextlib import contextmanager
from pathlib import Path
from typing import Any

import pandas as pd
import yaml
from loguru import logger

from clearml_yolo.adapters.mmdet.options import CONFIGS, configured, nodes, preprocessing
from clearml_yolo.adapters.observability.progress import image_progress
from clearml_yolo.adapters.runtime.distributed import global_batch_per_rank
from clearml_yolo.adapters.storage.filesystem import validate_output_tree
from clearml_yolo.application.contracts import PREDICTION_COLUMNS, PreparedDataset
from clearml_yolo.application.training_workers import BatchProbeRequest, ProbeRankResult
from clearml_yolo.core.models import (
    MMDET_RECIPES,
    BackendTrainResult,
    CheckpointMetadata,
    Device,
    ModelConfig,
    PredictSettings,
    TrainSettings,
)
from clearml_yolo.core.transforms import TransformConfig

_BEST = "coco/bbox_mAP"
_ANNOTATIONS = "_annotations.coco.json"


def _require_sdk() -> None:
    try:
        importlib.metadata.version("cy-mmdet")
    except importlib.metadata.PackageNotFoundError as error:
        raise ImportError(
            "MMDetection presets need cy-mmdet. Install it as described in docs/configuration/mmdet.md; "
            "cy-docs prints where the documentation is."
        ) from error


def _device(value: Device) -> str:
    """Return ``cpu`` or one ``cuda:N``; multi-GPU training gives each rank its own index."""
    if isinstance(value, list):
        if len(value) != 1:
            raise ValueError("MMDetection runs on one device in each process")
        value = value[0]
    if value is None or value == "cuda":
        import torch

        return f"cuda:{torch.cuda.current_device()}" if torch.cuda.is_available() else "cpu"
    if isinstance(value, int) or value.isdecimal():
        return f"cuda:{value}"
    if value != "cpu" and not value.removeprefix("cuda:").isdecimal():
        raise ValueError(f"MMDetection device {value!r} is unsupported; use CPU or CUDA")
    return value


@contextmanager
def _native_process(device: str) -> Generator[None, None, None]:
    """Give MMEngine the selected device and undo its process-wide settings afterwards."""
    import cv2
    import torch
    from mmengine.device import utils as native_device

    selected, threads = native_device.DEVICE, cv2.getNumThreads()
    start_method = torch.multiprocessing.get_start_method(allow_none=True)
    native_device.DEVICE = device.partition(":")[0]
    current = torch.cuda.current_device() if device != "cpu" else None
    if device != "cpu":
        torch.cuda.set_device(device)
    try:
        yield
    finally:
        if current is not None:
            torch.cuda.set_device(current)
        native_device.DEVICE = selected
        cv2.setNumThreads(threads)
        torch.multiprocessing.set_start_method(start_method, force=True)


def _dataset(prepared: PreparedDataset) -> tuple[Path, Path, tuple[str, ...]]:
    if prepared.dataset_format != "coco":
        raise ValueError("MMDetection requires the prepared COCO dataset format")
    contents = yaml.safe_load(prepared.data.read_text(encoding="utf-8"))
    values = contents["names"]
    names = tuple(values[key] for key in sorted(values)) if isinstance(values, dict) else tuple(values)
    # An absolute path replaces the parent.
    root = prepared.data.parent / contents.get("path", "")
    files = [root / contents[split] / _ANNOTATIONS for split in ("train", "val")]
    for split, path in zip(("train", "val"), files, strict=True):
        records = json.loads(path.read_text(encoding="utf-8"))
        # MMDetection numbers the labels by the category order of the file.
        if tuple(category["name"] for category in records["categories"]) != names:
            raise ValueError(f"The {split} categories disagree with the dataset class order")
        if not records["annotations"]:
            raise ValueError(f"The {split} split needs labeled boxes")
    return files[0], files[1], names


def native_config(
    config: ModelConfig, train: Path, val: Path, names: tuple[str, ...], output: Path, *, world_size: int = 1
) -> Any:
    """Load the original config and bind only the dataset, the output and the visible settings."""
    from cy_mmdet.config import bind_dataset

    settings = config.train
    native = configured(config)
    _apply_limits(native.model, config.predict, len(names))
    bind_dataset(native, train, val, list(names))
    native.work_dir = str(output)
    native.launcher = "pytorch" if world_size > 1 else "none"
    native.randomness = {"seed": settings.seed}
    native.train_cfg.max_epochs = settings.epochs
    native.train_dataloader.batch_size = global_batch_per_rank(settings.batch, world_size)
    for loader in (native.train_dataloader, native.val_dataloader):
        loader.num_workers = settings.workers
        loader.persistent_workers = settings.workers > 0
    native.optim_wrapper.optimizer.update(lr=settings.lr, weight_decay=settings.weight_decay)
    if settings.grad_accum_steps > 1:
        native.optim_wrapper.accumulative_counts = settings.grad_accum_steps
    if settings.amp:
        # The same change as the --amp option of MMDetection's own training script.
        native.optim_wrapper.type = "AmpOptimWrapper"
        native.optim_wrapper.setdefault("loss_scale", "dynamic")
    if settings.weights is not None:
        native.model.backbone.pop("init_cfg", None)
        native.load_from = str(settings.weights)
    elif settings.backbone_weights is not None:
        native.model.backbone.setdefault("init_cfg", {"type": "Pretrained"})
        native.model.backbone.init_cfg.checkpoint = str(settings.backbone_weights)
    elif settings.pretrained:
        raise ValueError("Prepare the MMDetection backbone before native construction")
    else:
        native.model.backbone.pop("init_cfg", None)
    native.default_hooks.checkpoint.update(save_best=_BEST, rule="greater")
    native.default_hooks.checkpoint.setdefault("max_keep_ckpts", 1)
    return native


def _warn_schedule(settings: TrainSettings, preset: str, native: Any, *, custom: bool) -> None:
    floors = [rule["eta_min"] for rule in nodes(native.get("param_scheduler")) if "eta_min" in rule]
    if floors and settings.lr <= max(floors):
        logger.warning(
            "mmdet/{} ends its original schedule at the fixed learning rate {}, which is not below "
            "model.train.lr={}; the learning rate will not decay",
            preset,
            max(floors),
            settings.lr,
        )
    original = MMDET_RECIPES[preset]["train"]["epochs"]
    if settings.epochs != original and not custom:
        logger.warning(
            "mmdet/{} keeps the learning rate schedule of its original {} epochs; model.train.epochs={} only "
            "changes when training stops",
            preset,
            original,
            settings.epochs,
        )


def _scaled_learning_rate(native: Any, settings: TrainSettings) -> float:
    """Return the rate MMEngine starts from; auto_scale_lr changes it by the total batch."""
    scaling = native.get("auto_scale_lr") or {}
    if not scaling.get("enable") or settings.batch is None:
        return settings.lr
    scaled = settings.lr * settings.batch / float(scaling["base_batch_size"])
    logger.warning("auto_scale_lr changes model.train.lr from {} to {}", settings.lr, scaled)
    return scaled


def _stored_tensors(weights: Path) -> dict[str, Any]:
    from mmengine.runner.checkpoint import CheckpointLoader

    payload = CheckpointLoader.load_checkpoint(str(weights), map_location="cpu")
    # MMEngine uses "state_dict"; Swin and PVT publish their tensors under "model".
    for key in ("state_dict", "model"):
        if isinstance(payload.get(key), Mapping):
            return dict(payload[key])
    return dict(payload)


def _match_prefix(native: Any, weights: Path) -> None:
    """Read a backbone from a whole model file or from a backbone file, whichever it is."""
    initial = native.model.backbone.init_cfg
    initial.pop("prefix", None)
    if any(name.startswith("backbone.") for name in _stored_tensors(weights)):
        initial.prefix = "backbone."


def _new_tensors(names: list[str], current: dict[str, Any], stored: dict[str, Any]) -> list[str]:
    """Return tensors whose values are nowhere in the file; a backbone can rename what it loads."""
    import torch

    by_shape: dict[Any, list[Any]] = {}
    for value in stored.values():
        if isinstance(value, torch.Tensor):
            by_shape.setdefault(value.shape, []).append(value)

    def found(value: Any) -> bool:
        return any(torch.equal(source.to(value), value) for source in by_shape.get(value.shape, []))

    return [name for name in names if not found(current[name])]


def _verify_loaded(model: Any, weights: Path, *, full: bool, custom: bool = False) -> None:
    """MMEngine only logs tensors it cannot load, so compare the model with the file.

    A full checkpoint may have another number of classes: a head tensor can then differ in shape
    and keeps its new values, but every tensor name must exist. A ``custom`` model may add layers
    or rename stored tensors while loading; then the file must still supply some of its values.
    """
    import torch

    stored = _stored_tensors(weights)
    if not full:
        stored = {key.removeprefix("backbone."): value for key, value in stored.items()}
    current = {
        name: value
        for name, value in (model if full else model.backbone).state_dict().items()
        if not name.endswith("num_batches_tracked")
    }
    replaced, missing = [], []
    for name, value in current.items():
        source = stored.get(name)
        if full and source is not None and source.shape != value.shape and not name.startswith(("backbone.", "neck.")):
            replaced.append(name)
        elif source is None or source.shape != value.shape or not torch.equal(source.to(value), value):
            missing.append(name)
    if missing and custom:
        new = _new_tensors(missing, current, stored)
        if len(new) < len(current):
            replaced, missing = replaced + new, []
    if missing:
        raise RuntimeError(f"The MMDetection weights in {weights} do not fit this preset: {missing[0]}")
    if replaced:
        logger.warning(
            "{} of {} tensors are not in {} and start from new values: {}",
            len(replaced),
            len(current),
            weights,
            replaced,
        )


class _OwnerHook:
    """Mixin for an MMEngine hook that reports scalars to the invocation owner."""

    def __init__(
        self, report: Callable[[str, float, int], None], weights: Path | None, *, full: bool, custom: bool = False
    ) -> None:
        self.report = report
        self.weights = weights
        self.full = full
        self.custom = custom
        self.metrics: dict[str, float] = {}

    def before_train(self, runner: Any) -> None:
        if self.weights is not None:
            model = runner.model.module if hasattr(runner.model, "module") else runner.model
            _verify_loaded(model, self.weights, full=self.full, custom=self.custom)

    def after_train_epoch(self, runner: Any) -> None:
        for name, buffer in runner.message_hub.log_scalars.items():
            if name.startswith("train/") and "loss" in name:
                value = float(buffer.mean(len(runner.train_dataloader)))
                if not math.isfinite(value):
                    raise FloatingPointError(f"MMDetection {name} is {value} in epoch {runner.epoch}")
                self._emit(runner, name, value, runner.epoch)

    def after_val_epoch(self, runner: Any, metrics: dict[str, Any] | None = None) -> None:
        # The runner has already counted the finished training epoch.
        # COCO evaluation returns -1 for a metric without objects, for example small ones.
        values = {
            f"val/{name.rpartition('/')[2]}": float(value) for name, value in (metrics or {}).items() if value >= 0
        }
        for name, value in values.items():
            self._emit(runner, name, value, runner.epoch - 1)
        best = "val/" + _BEST.rpartition("/")[2]
        if values.get(best, -math.inf) > self.metrics.get(best, -math.inf):
            self.metrics = values

    def _emit(self, runner: Any, name: str, value: float, step: int) -> None:
        if runner.rank == 0:
            self.report(name, value, step)


def train(
    config: ModelConfig,
    prepared: PreparedDataset,
    output: Path,
    report: Callable[[str, float, int], None],
    *,
    transforms: TransformConfig | None = None,
) -> BackendTrainResult:
    _require_sdk()
    if transforms is not None and transforms.mode != "native":
        raise ValueError("MMDetection presets keep their original augmentation; use transforms=default")
    output = validate_output_tree(output)
    settings = config.train
    initial = settings.weights or settings.backbone_weights
    if initial is not None and not initial.is_file():
        raise FileNotFoundError(initial)
    train_file, val_file, names = _dataset(prepared)
    world = int(os.environ.get("WORLD_SIZE", "1"))
    native = native_config(config, train_file, val_file, names, output, world_size=world)
    _warn_schedule(
        settings,
        config.preset,
        native,
        custom=any(key.partition(".")[0] == "param_scheduler" for key in config.cfg_options),
    )
    if settings.weights is None and settings.backbone_weights is not None:
        _match_prefix(native, settings.backbone_weights)
    # Fail before training rather than after it.
    described = preprocessing(native)
    learning_rate = _scaled_learning_rate(native, settings)
    output.mkdir(parents=True, exist_ok=True)
    from mmdet.utils import register_all_modules
    from mmengine import dist
    from mmengine.hooks import CheckpointHook, Hook
    from mmengine.runner import Runner

    register_all_modules()
    hook = type("OwnerHook", (_OwnerHook, Hook), {})(
        report,
        initial,
        full=settings.weights is not None,
        custom=any(key.startswith("model") for key in config.cfg_options),
    )
    with _native_process(_device(settings.device)):
        runner = Runner.from_cfg(native)
        runner.register_hook(hook, priority="LOWEST")
        runner.train()
        dist.barrier()
    checkpoint = next(item for item in runner.hooks if isinstance(item, CheckpointHook))
    best = getattr(checkpoint, "best_ckpt_path", None)
    if best is None or not Path(best).is_file():
        raise RuntimeError(
            "No validation epoch found any object, so MMDetection selected no best checkpoint. The original "
            "schedules warm up for 500 or 1000 iterations; train for longer or check the learning rate"
        )
    effective = {
        **settings.model_dump(mode="json"),
        "world_size": world,
        "scaled_lr": learning_rate,
        "mmdet_config": CONFIGS[config.preset],
        "cfg_options": config.cfg_options,
        # JSON turns the tuples of the native config into plain lists.
        "mmdet": json.loads(json.dumps(native.to_dict())),
    }
    return BackendTrainResult(
        weights=Path(best),
        metadata=CheckpointMetadata(
            backend="mmdet",
            preset=config.preset,
            class_names=names,
            preprocessing=described,
            dependencies={
                name: importlib.metadata.version(name)
                for name in ("torch", "torchvision", "cy-mmdet", "cy-mmcv", "onedl-mmengine", "onedl-mmdetection")
            },
        ),
        effective_args=effective,
        metrics=hook.metrics,
        artifacts=[path for path in (output / Path(CONFIGS[config.preset]).name,) if path.is_file()],
    )


def _apply_limits(model: Any, settings: PredictSettings, classes: int) -> None:
    """Set the original post-processing limits; two-stage models keep them in ``rcnn``."""
    target = model.test_cfg.get("rcnn", model.test_cfg)
    # DINO selects the best of its queries for each class and cannot return more.
    queries = model.get("num_queries")
    target.max_per_img = min(settings.max_det, queries * classes) if queries else settings.max_det
    if "score_thr" in target:
        target.score_thr = settings.conf
    if "nms" in target:
        target.nms.iou_threshold = settings.iou


def _load(descriptor: CheckpointMetadata, weights: Path, settings: PredictSettings) -> Any:
    from cy_mmdet.predict import load_checkpoint_config
    from mmdet.apis import init_detector
    from mmengine.runner.checkpoint import CheckpointLoader

    try:
        native, names = load_checkpoint_config(weights)
    except KeyError as error:
        raise ValueError(f"The checkpoint does not store its MMDetection config and classes: {weights}") from error
    if tuple(names) != descriptor.class_names:
        raise ValueError("The MMDetection checkpoint classes disagree with its descriptor")
    if preprocessing(native) != descriptor.preprocessing:
        raise ValueError("The MMDetection checkpoint preprocessing disagrees with its descriptor")
    _apply_limits(native.model, settings, len(names))
    model = init_detector(native, str(weights), device=_device(settings.device))
    # MMEngine only logs tensors it cannot load.
    stored = CheckpointLoader.load_checkpoint(str(weights), map_location="cpu")["state_dict"]
    loaded = {key: value.shape for key, value in model.state_dict().items()}
    if {key: value.shape for key, value in stored.items()} != loaded:
        raise RuntimeError(f"The MMDetection checkpoint does not match its stored config: {weights}")
    return model


def predict(
    config: ModelConfig,
    descriptor: CheckpointMetadata,
    weights: Path,
    image_paths: Sequence[str],
    settings: PredictSettings,
) -> pd.DataFrame:
    _require_sdk()
    size = descriptor.preprocessing.size
    if settings.imgsz not in {None, size}:
        # The recipe rejects this; only a comparison shares its resolution with another family.
        logger.warning("mmdet/{} is scored at its trained imgsz={}, not {}", descriptor.preset, size, settings.imgsz)
    if settings.half:
        raise ValueError("MMDetection presets do not support half")
    rows: list[list[Any]] = []
    if image_paths:
        if not weights.is_file():
            raise FileNotFoundError(weights)
        import torch
        from mmcv.transforms import Compose
        from mmdet.utils import get_test_pipeline_cfg, register_all_modules
        from mmengine.dataset import pseudo_collate

        register_all_modules()
        model = _load(descriptor, weights, settings)
        pipeline = Compose(get_test_pipeline_cfg(model.cfg))
        with image_progress(len(image_paths)) as advance:
            for offset in range(0, len(image_paths), settings.batch):
                paths = list(image_paths[offset : offset + settings.batch])
                samples = [pipeline({"img_path": path, "img_id": index}) for index, path in enumerate(paths)]
                with torch.no_grad():
                    outputs = model.test_step(pseudo_collate(samples))
                for path, output in zip(paths, outputs, strict=True):
                    found = output.pred_instances.cpu()
                    found = found[found.scores >= settings.conf]
                    for label, score, box in zip(
                        found.labels.tolist(), found.scores.tolist(), found.bboxes.tolist(), strict=True
                    ):
                        rows.append([path, descriptor.class_names[label], score, *box])
                advance(len(paths))
    frame = pd.DataFrame(rows, columns=PREDICTION_COLUMNS)
    frame.attrs.update(
        image_paths=list(image_paths),
        normalized_imgsz=[size, size] if isinstance(size, int) else list(size),
        effective_args=settings.model_dump(mode="json")
        | {"backend": config.backend, "preset": descriptor.preset, "imgsz": size, "model": str(weights)}
        | ({"nms": False, "iou": None} if descriptor.preset == "dino_r50" else {}),
    )
    return frame


def probe(_request: BatchProbeRequest) -> ProbeRankResult:
    raise ValueError("MMDetection presets have no batch estimates; set model.train.batch explicitly")
