"""Native DEIMv2 and D-FINE solvers and postprocessing behind the portable detector interface.

The un-packaged upstream registry, config and model objects are intentionally opaque
here. No SDK, task or telemetry ownership is imported from ClearML.
"""

import importlib
import importlib.metadata
import math
import os
from collections.abc import Callable, Iterator, Sequence
from contextlib import chdir
from dataclasses import dataclass
from pathlib import Path
from typing import Any, cast

import pandas as pd
import yaml

from clearml_yolo.adapters.deim.family import solver_family
from clearml_yolo.adapters.deim.source import load_source, native_coco_modules
from clearml_yolo.adapters.deim.transforms import (
    TrainingTransform,
    bridge_transforms,
    custom_training_recipe,
)
from clearml_yolo.adapters.observability.progress import image_progress
from clearml_yolo.adapters.runtime.distributed import global_batch_per_rank
from clearml_yolo.adapters.storage.filesystem import validate_output_tree
from clearml_yolo.application.contracts import PREDICTION_COLUMNS, PreparedDataset
from clearml_yolo.application.training_workers import BatchProbeRequest, ProbeRankResult
from clearml_yolo.core.models import (
    BackendTrainResult,
    CheckpointMetadata,
    Device,
    ImageSize,
    ModelConfig,
    PredictSettings,
    Preprocessing,
    validate_dfine_size,
)
from clearml_yolo.core.transforms import TransformConfig

_DEFAULT_IOU = 0.7
_MINIMUM_SIZE = 128
_STRIDE = 32
# Decoder buffers derived from the evaluation size, and tensors sized by the class count.
_SIZE_BUFFERS = frozenset({"decoder.anchors", "decoder.valid_mask"})
_CLASS_TENSORS = ("decoder.denoising_class_embed.", "decoder.enc_score_head.", "decoder.dec_score_head.")


def _size(value: ImageSize) -> tuple[int, int]:
    height, width = (value, value) if isinstance(value, int) else value
    if min(height, width) < _MINIMUM_SIZE or height % 32 or width % 32:
        raise ValueError("DEIMv2 dimensions must be divisible by 32 and at least 128")
    return height, width


def _model_size(config: ModelConfig, value: ImageSize, preset: str | None = None) -> tuple[int, int]:
    if config.backend == "dfine":
        return validate_dfine_size(preset or config.preset, value)
    return _size(value)


def _device(value: Device, label: str = "DEIMv2") -> str:
    if isinstance(value, list):
        if len(value) != 1:
            raise ValueError(f"{label} multi-device execution is unsupported by this adapter")
        value = value[0]
    if isinstance(value, int) or (isinstance(value, str) and value.isdecimal()):
        return f"cuda:{value}"
    if value is None:
        import torch

        return "cuda" if torch.cuda.is_available() else "cpu"
    if "," in value:
        raise ValueError(f"{label} multi-device execution is unsupported by this adapter")
    if value not in {"cpu", "cuda"} and not value.startswith("cuda:"):
        raise ValueError(f"{label} device {value!r} is unsupported; use CPU or one CUDA device")
    return value


class _OwnerWriter:
    def __init__(self, report: Callable[[str, float, int], None]) -> None:
        self.report = report
        self.metrics: dict[str, float] = {}
        self.enabled = True

    def add_scalar(self, tag: str, value: float, step: int) -> None:
        if self.enabled and math.isfinite(value):
            self.metrics[tag] = value
            self.report(tag, value, step)

    def add_text(self, _tag: str, _value: str, _step: int) -> None:
        """Native config is returned as structured effective_args, not text telemetry."""

    def close(self) -> None:
        """The writer owns no files or background resources."""


def _native_writer(report: Callable[[str, float, int], None]) -> _OwnerWriter:
    from torch.utils import tensorboard

    # BaseConfig's public writer setter requires an actual SummaryWriter instance.
    # Our mixin handles every native call and owns no TensorBoard resources.
    writer_type = type("OwnerWriter", (_OwnerWriter, tensorboard.SummaryWriter), {})
    return cast(_OwnerWriter, writer_type(report))


def _config(config: ModelConfig, names: tuple[str, ...], size: tuple[int, int]) -> Any:
    family = solver_family(config.backend)
    source = config.source_dir
    if source is None:
        from clearml_yolo.adapters.assets.sources import prepare_source

        source, _ = prepare_source(family.source)
    core, _ = load_source(source, family.source)
    path = source / family.config.format(preset=config.preset)
    cfg = core.YAMLConfig(
        str(path.resolve()),
        num_classes=len(names),
        remap_mscoco_category=False,
        eval_spatial_size=list(size),
    )
    # Even prediction must not accidentally initialize from an upstream cwd-relative asset.
    if family.configured_backbone:
        cfg.yaml_cfg["DINOv3STAs"]["weights_path"] = None
    else:
        cfg.yaml_cfg["HGNetv2"]["pretrained"] = False
    return cfg


def _prepare_loaders(
    cfg: Any,
    prepared: PreparedDataset,
    config: ModelConfig,
    transforms: TransformConfig | None = None,
) -> None:
    family = solver_family(config.backend)
    height, width = _model_size(config, config.train.imgsz)
    if height != width:
        raise ValueError(f"{family.label} native multiscale training requires a square imgsz")
    for split, folder_name in (("train", "train"), ("val", "valid")):
        folder = prepared.data.parent / folder_name
        loader = cfg.yaml_cfg[f"{split}_dataloader"]
        loader["dataset"].update(img_folder=str(folder), ann_file=str(folder / "_annotations.coco.json"))
        loader.update(total_batch_size=config.train.batch, num_workers=config.train.workers)
        loader["drop_last"] = False
        if split == "train" and transforms is not None and transforms.mode == "albumentations":
            custom_training_recipe(
                loader["dataset"]["transforms"],
                loader["collate_fn"],
                batch_augmentation=family.batch_augmentation,
            )
        for operation in loader["dataset"]["transforms"]["ops"]:
            if operation["type"] == "Resize":
                operation["size"] = [height, width]
            elif operation["type"] == "Mosaic":
                operation["output_size"] = height // 2
        loader["collate_fn"]["base_size"] = height
    for loader in (cfg.train_dataloader, cfg.val_dataloader):
        # The native dataset deliberately exposes its configured callable through this
        # pinned private field. Replacing objects here leaves the upstream registry intact.
        bridge_transforms(loader.dataset._transforms)  # noqa: SLF001
        if loader.collate_fn.scales is not None:
            loader.collate_fn.scales = [scale for scale in loader.collate_fn.scales if scale >= _MINIMUM_SIZE]
    if transforms is not None and transforms.mode == "albumentations":
        dataset = cfg.train_dataloader.dataset
        # Replace only this training dataset instance, never the upstream registry.
        dataset._transforms = TrainingTransform(  # noqa: SLF001
            dataset,
            dataset._transforms,  # noqa: SLF001
            transforms,
            config.train.seed,
        )


def _validate_training(config: ModelConfig) -> None:
    label = solver_family(config.backend).label
    if config.source_dir is None:
        raise ValueError(f"{label} requires source_dir pointing to the approved upstream checkout")
    if config.train.grad_accum_steps != 1:
        raise ValueError(f"{label} native grad_accum_steps other than 1 is unsupported")
    for weights in (config.train.weights, config.train.backbone_weights):
        if weights is not None and not weights.is_file():
            raise FileNotFoundError(weights)
    if config.train.pretrained and config.train.weights is None and config.train.backbone_weights is None:
        raise ValueError(f"{label} pretrained training requires explicit weights or backbone_weights")


def training_world(config: ModelConfig) -> tuple[int, int]:
    """Verify the supervisor initialized distribution before native construction."""
    import torch.distributed as dist

    requested = int(os.environ.get("WORLD_SIZE", "1"))
    world = dist.get_world_size() if dist.is_initialized() else 1
    rank = dist.get_rank() if dist.is_initialized() else 0
    if requested > 1 and requested != world:
        label = solver_family(config.backend).label
        raise RuntimeError(f"{label} distributed workers require an initialized matching process group")
    global_batch_per_rank(config.train.batch, world)
    return rank, world


def synchronize_buffers(model: Any) -> None:
    """Make rank-zero running statistics authoritative before EMA/evaluation."""
    import torch
    import torch.distributed as dist

    if dist.is_initialized():
        with torch.no_grad():
            for buffer in model.buffers():
                dist.broadcast(buffer, src=0)


@dataclass(frozen=True)
class _ValidationShard:
    length: int
    rank: int
    world: int

    def __iter__(self) -> Iterator[int]:
        return iter(range(self.rank, self.length, self.world))

    def __len__(self) -> int:
        return len(range(self.rank, self.length, self.world))


@dataclass(frozen=True)
class _ValidationLoader:
    loader: Any
    synchronize: Callable[[], None]

    def __iter__(self) -> Iterator[Any]:
        self.synchronize()
        yield from self.loader

    def __len__(self) -> int:
        # Native progress divides by len(loader) even for empty shards. Reporting
        # a denominator of one avoids that bug without fabricating any samples.
        return max(1, len(self.loader))


class _SynchronizedEMA:
    """Wrap the opaque native EMA without replacing upstream methods or classes."""

    def __init__(self, native: Any) -> None:
        self.native = native

    @property
    def module(self) -> Any:
        return self.native.module

    @property
    def decay(self) -> float:
        return float(self.native.decay)

    @decay.setter
    def decay(self, value: float) -> None:
        self.native.decay = value

    def update(self, model: Any) -> None:
        synchronize_buffers(model)
        self.native.update(model)

    def state_dict(self) -> Any:
        return self.native.state_dict()

    def load_state_dict(self, state: Any) -> None:
        self.native.load_state_dict(state)


class _DistributedSolver:
    """Native solver mixin for exact validation shards and synchronized EMA buffers."""

    cfg: Any
    model: Any
    ema: Any
    optimizer: Any
    val_dataloader: Any

    def train(self) -> None:
        import torch.distributed as dist

        # The other base is loaded from the verified native registry at runtime.
        cast(Any, super()).train()
        self.model.broadcast_buffers = False
        if self.ema is not None:
            self.ema = _SynchronizedEMA(self.ema)

        def synchronize_after_step(_optimizer: Any, _args: Any, _kwargs: Any) -> None:
            synchronize_buffers(self.model)

        self.optimizer.register_step_post_hook(synchronize_after_step)
        loader = self.val_dataloader
        shard = _ValidationShard(len(loader.dataset), dist.get_rank(), dist.get_world_size())
        validation = type(loader)(
            loader.dataset,
            batch_size=loader.batch_size,
            sampler=shard,
            drop_last=False,
            collate_fn=loader.collate_fn,
            pin_memory=loader.pin_memory,
            num_workers=loader.num_workers,
        )
        # With broadcast_buffers disabled, native no-grad evaluation has no DDP
        # forward collectives. Unequal/empty shards can reach the final gather safely.
        self.val_dataloader = _ValidationLoader(
            validation, lambda: synchronize_buffers(self.ema.module if self.ema else self.model)
        )


def _validate_tuning(model: Any, weights: Path) -> None:
    import torch

    payload = torch.load(weights, map_location="cpu", weights_only=True)
    expected = payload["ema"]["module"] if "ema" in payload else payload["model"]
    backbone = {key: value for key, value in model.state_dict().items() if key.startswith("backbone.")}
    # Native tuning silently drops incompatible keys. Require the full unchanged
    # backbone while retaining its native class-head adjustment for new vocabularies.
    if not backbone or not all(
        key in expected and value.shape == expected[key].shape for key, value in backbone.items()
    ):
        raise ValueError("Full detector weights do not contain a compatible backbone")


def _validate_complete_tuning(model: Any, weights: Path) -> None:
    """Allow only class-dependent and size-derived tensors to differ from the preset.

    D-FINE n and s share one backbone, so a backbone check alone would accept the other
    preset and native tuning would silently leave most of the detector random.
    """
    import torch

    payload = torch.load(weights, map_location="cpu", weights_only=True)
    available = payload["ema"]["module"] if "ema" in payload else payload["model"]
    unmatched = [
        key
        for key, value in model.state_dict().items()
        if key not in _SIZE_BUFFERS
        and not key.startswith(_CLASS_TENSORS)
        and (key not in available or value.shape != available[key].shape)
    ]
    if unmatched:
        raise ValueError(
            f"Full weights do not match the selected preset: {len(unmatched)} incompatible tensors, "
            f"first {unmatched[0]}"
        )


def _load_backbone(model: Any, weights: Path) -> None:
    import torch

    model.backbone.load_state_dict(torch.load(weights, map_location="cpu", weights_only=True))


def _scale_group_rates(optimizer: dict[str, Any], lr: float) -> None:
    """Keep the preset's backbone-to-head learning rate ratio under the configured lr."""
    scale = lr / optimizer["lr"]
    for group in optimizer["params"]:
        if "lr" in group:
            group["lr"] *= scale


def _fit(solver: Any, output: Path) -> None:
    output = validate_output_tree(output).resolve()
    output.mkdir(parents=True, exist_ok=True)
    # Native numerical diagnostics use cwd-relative NaN.pth; keep them in this run.
    with chdir(output):
        solver.fit()


def training_configuration(config: ModelConfig, names: tuple[str, ...], output: Path) -> tuple[Any, Any]:
    """Resolve the same native optimizer, precision, EMA and pretrained recipe for probes."""
    family = solver_family(config.backend)
    _validate_training(config)
    training_world(config)
    size = _model_size(config, config.train.imgsz)
    device = _device(config.train.device, family.label)
    cfg = _config(config, names, size)
    _, solver_module = load_source(config.source_dir, family.source)
    native_misc = importlib.import_module(solver_module.__package__.rsplit(".", 1)[0] + ".misc.dist_utils")  # noqa: TID251 - verified DEIM runtime namespace
    native_misc.setup_seed(config.train.seed)
    cfg.yaml_cfg[family.epochs_key] = config.train.epochs
    cfg.yaml_cfg.update(
        device=device,
        output_dir=str(output),
        use_amp=config.train.amp and device != "cpu",
        use_ema=config.train.use_ema,
        sync_bn=False,
    )
    # YAMLConfig copies scalar fields into BaseConfig during __init__, before these changes.
    cfg.device = device
    setattr(cfg, family.epochs_key, config.train.epochs)
    cfg.output_dir = str(output)
    cfg.use_amp = config.train.amp and device != "cpu"
    cfg.use_ema = config.train.use_ema
    cfg.sync_bn = False
    if family.configured_backbone:
        cfg.yaml_cfg["DINOv3STAs"]["weights_path"] = (
            str(config.train.backbone_weights.resolve()) if config.train.backbone_weights else None
        )
    else:
        _scale_group_rates(cfg.yaml_cfg["optimizer"], config.train.lr)
    cfg.yaml_cfg["optimizer"]["lr"] = config.train.lr
    cfg.yaml_cfg["optimizer"]["weight_decay"] = config.train.weight_decay
    if config.train.weights is not None:
        cfg.tuning = str(config.train.weights.resolve())
        cfg.yaml_cfg["tuning"] = cfg.tuning
        validate = _validate_tuning if family.configured_backbone else _validate_complete_tuning
        validate(cfg.model, config.train.weights.resolve())
    elif config.train.backbone_weights is not None and not family.configured_backbone:
        _load_backbone(cfg.model, config.train.backbone_weights.resolve())
    return cfg, solver_module


def train(
    config: ModelConfig,
    prepared: PreparedDataset,
    output: Path,
    report: Callable[[str, float, int], None],
    *,
    transforms: TransformConfig | None = None,
) -> BackendTrainResult:
    output = validate_output_tree(output)
    family = solver_family(config.backend)
    _validate_training(config)
    output = output.resolve()
    prepared = prepared.model_copy(update={"data": prepared.data.resolve()})
    contents = yaml.safe_load(prepared.data.read_text())
    configured_names = contents["names"]
    names = (
        tuple(configured_names[key] for key in sorted(configured_names))
        if isinstance(configured_names, dict)
        else tuple(configured_names)
    )
    rank, world = training_world(config)
    cfg, solver_module = training_configuration(config, names, output)
    writer = _native_writer(report)
    writer.enabled = rank == 0
    cfg.writer = writer
    with native_coco_modules():
        _prepare_loaders(cfg, prepared, config, transforms)
    solver_type = solver_module.TASKS["detection"]
    if world > 1:
        solver_type = type("CYDistributedDEIMSolver", (_DistributedSolver, solver_type), {})
    solver = solver_type(cfg)
    try:
        _fit(solver, output)
    finally:
        writer.close()
    if world > 1:
        import torch.distributed as dist

        dist.barrier()
    stage_two = output / "best_stg2.pth"
    weights = stage_two if stage_two.is_file() else output / "best_stg1.pth"
    if not weights.is_file():
        raise RuntimeError(f"{family.label} native training did not produce a stage-best checkpoint")
    metadata = CheckpointMetadata(
        backend=config.backend,
        preset=config.preset,
        class_names=names,
        preprocessing=Preprocessing(resize="stretch", size=config.train.imgsz, mean=family.mean, std=family.std),
        dependencies={name: importlib.metadata.version(name) for name in ("torch", "torchvision", "faster-coco-eval")},
        source_revision=family.tree.revision,
    )
    return BackendTrainResult(
        weights=weights,
        metadata=metadata,
        effective_args=cfg.yaml_cfg,
        metrics=writer.metrics,
        artifacts=[path for path in (output / "log.txt",) if path.is_file()],
    )


def _load_weights(model: Any, weights: Path) -> None:
    import torch

    payload = torch.load(weights, map_location="cpu", weights_only=True)
    state = dict(payload["ema"]["module"] if "ema" in payload else payload["model"])
    # The model already holds anchors for its own evaluation size. Those from training
    # do not fit another imgsz. Every learned tensor still loads strictly.
    current = model.state_dict()
    state.update({key: current[key] for key in _SIZE_BUFFERS if key in current})
    model.load_state_dict(state)


def _native_predict(
    cfg: Any,
    descriptor: CheckpointMetadata,
    weights: Path,
    image_paths: Sequence[str],
    settings: PredictSettings,
    size: tuple[int, int],
) -> list[dict[str, Any]]:
    import torch
    from torchvision.transforms.v2 import functional

    # isort: split
    from PIL import Image

    device = _device(settings.device)
    model = cfg.model.to(device).eval()
    _load_weights(model, weights)
    postprocessor = cfg.postprocessor.to(device)
    rows: list[dict[str, Any]] = []
    with image_progress(len(image_paths)) as advance, torch.inference_mode():
        for offset in range(0, len(image_paths), settings.batch):
            paths = image_paths[offset : offset + settings.batch]
            tensors, originals = [], []
            for path in paths:
                with Image.open(path) as source:
                    image = source.convert("RGB")
                    # Native xyxy scaling repeats [width, height], unlike many DETR APIs.
                    originals.append([image.width, image.height])
                    tensor = functional.pil_to_tensor(image).float() / 255
                tensor = functional.resize(tensor, list(size))
                tensors.append(
                    functional.normalize(tensor, descriptor.preprocessing.mean, descriptor.preprocessing.std)
                )
            outputs = model(torch.stack(tensors).to(device))
            predictions = postprocessor(outputs, torch.tensor(originals, device=device))
            for path, prediction in zip(paths, predictions, strict=True):
                rows.extend(_rows(path, prediction, descriptor.class_names, settings))
            advance(len(paths))
    return rows


def _rows(
    path: str,
    prediction: Any,
    names: tuple[str, ...],
    settings: PredictSettings,
) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    for box, score, label in zip(
        prediction["boxes"].cpu().tolist(),
        prediction["scores"].cpu().tolist(),
        prediction["labels"].cpu().tolist(),
        strict=True,
    ):
        if not 0 <= label < len(names) or score < settings.conf:
            continue
        rows.append(
            dict(
                zip(
                    PREDICTION_COLUMNS,
                    [path, names[label], float(score), *map(float, box)],
                    strict=True,
                )
            )
        )
        if len(rows) >= settings.max_det:
            break
    return rows


def predict(
    config: ModelConfig,
    descriptor: CheckpointMetadata,
    weights: Path,
    image_paths: Sequence[str],
    settings: PredictSettings,
) -> pd.DataFrame:
    family = solver_family(config.backend)
    preprocessing = descriptor.preprocessing
    if preprocessing.resize != "stretch" or preprocessing.stride != _STRIDE:
        raise ValueError(f"Checkpoint preprocessing is incompatible with native {family.label}")
    if config.backend == "dfine" and (preprocessing.mean, preprocessing.std) != (family.mean, family.std):
        raise ValueError(
            "D-FINE checkpoints expect images scaled to 0-1 without normalization; "
            "set preprocessing mean=[0,0,0] and std=[1,1,1]"
        )
    if settings.iou != _DEFAULT_IOU or settings.half:
        raise ValueError(f"{family.label} nondefault iou and half controls are unsupported")
    size = _model_size(config, settings.imgsz or preprocessing.size, descriptor.preset)
    rows: list[dict[str, Any]] = []
    if image_paths:
        if not weights.is_file():
            raise FileNotFoundError(weights)
        native_config = config.model_copy(update={"preset": descriptor.preset})
        cfg = _config(native_config, descriptor.class_names, size)
        cfg.yaml_cfg[family.postprocessor]["num_top_queries"] = min(
            settings.max_det,
            cfg.yaml_cfg[family.decoder]["num_queries"] * len(descriptor.class_names),
        )
        rows = _native_predict(cfg, descriptor, weights, image_paths, settings, size)
    frame = pd.DataFrame(rows, columns=PREDICTION_COLUMNS)
    frame.attrs.update(
        image_paths=list(image_paths),
        normalized_imgsz=list(size),
        effective_args=settings.model_dump(mode="json")
        | {
            "backend": config.backend,
            "preset": descriptor.preset,
            "imgsz": list(size),
            "nms": False,
            "model": str(weights),
        },
    )
    return frame


def probe(request: BatchProbeRequest) -> ProbeRankResult:
    from clearml_yolo.adapters.deim.probe import probe as run_probe

    return run_probe(request)
