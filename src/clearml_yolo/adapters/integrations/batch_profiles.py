"""Bind estimator compatibility to installed recipes and concrete execution settings.

A profile identifies everything that changes memory use: architecture, nominal and largest
effective input shape (native multiscale included), precision, compilation, optimizer paths
(YOLO ``optimizer=auto`` measures both ``AdamW`` and ``MuSGD``), accumulation, EMA, a digest
of the training recipe plus any custom augmentation snapshot, installed dependency, CUDA
library and compiler versions, and the installed CY distribution version. Settings
that do not change memory use (routing, epochs, workers, logging) and resolved default asset
paths are left out so they do not split measurements.

YOLO recipes come from ``batch_probe_settings``, which rejects controls a probe cannot
reproduce; custom augmentation requires a resolved snapshot before measurement.
"""

import hashlib
import importlib.metadata
import json
import math
import platform
from typing import Any

from clearml_yolo.adapters.assets.execution import prepare_model_assets
from clearml_yolo.adapters.runtime.gpu_inventory import GPUDevice
from clearml_yolo.adapters.yolo.config import TRAIN_KEYS, batch_probe_settings
from clearml_yolo.core.assets import SOURCE_BACKENDS, SOURCE_TREES
from clearml_yolo.core.batch_estimation import GPUHardware, ModelVariant, TrainingProfile
from clearml_yolo.core.models import ModelConfig, model_preset
from clearml_yolo.core.transforms import TransformConfig, TransformSnapshot


def _digest(value: object) -> str:
    return hashlib.sha256(json.dumps(value, sort_keys=True, default=str).encode()).hexdigest()


def _implementation() -> str:
    """Identify the implementation by its owning distribution release."""
    return "cy-training-pipelines:" + importlib.metadata.version("cy-training-pipelines")


def _versions(backend: str, *, custom: bool = False) -> dict[str, str]:
    packages = ["torch", "torchvision", "numpy"]
    if backend == "ultralytics":
        packages += ["ultralytics", "albumentations"]
    elif backend == "rfdetr":
        packages += ["rfdetr", "pytorch-lightning", "timm", "pycocotools"]
    elif backend in SOURCE_BACKENDS:
        packages += ["timm", "faster-coco-eval"]
    else:
        packages += ["timm", "pycocotools"]
    if custom and "albumentations" not in packages:
        packages.append("albumentations")
    # The profile key predates the cy-training-pipelines distribution name; keep it stable.
    versions = {"clearml-yolo": importlib.metadata.version("cy-training-pipelines")}
    versions.update((name, importlib.metadata.version(name)) for name in packages)
    versions["python"] = platform.python_version()
    # CUDA libraries and the compiler can change allocation and kernel behavior
    # independently of Torch's package version (including editable environments).
    versions.update(
        (distribution.metadata["Name"], distribution.version)
        for distribution in importlib.metadata.distributions()
        if distribution.metadata["Name"].lower().startswith(("nvidia-", "triton"))
    )
    if backend in SOURCE_BACKENDS:
        kind = SOURCE_BACKENDS[backend]
        versions[kind] = SOURCE_TREES[kind].revision
    return versions


def _transform_snapshot(transforms: TransformConfig | None) -> TransformSnapshot | None:
    if transforms is None or transforms.mode == "native":
        return None
    if transforms.snapshot is None:
        raise ValueError("Custom augmentation requires a resolved snapshot before measurement")
    return TransformSnapshot.model_validate(transforms.snapshot.model_dump(mode="json"))


def _native_shape(backend: str, preset: str, imgsz: int, rounded: int, *, custom: bool) -> int:
    if custom:
        return rounded
    # D-FINE n is the one preset whose original recipe trains at a single scale.
    if backend == "deimv2" or (backend == "dfine" and preset != "n"):
        return int(imgsz * 1.25 / 32) * 32
    if backend == "rfdetr":
        # Pinned presets use patch_size=16, num_windows=2, expanded offset +5.
        return (imgsz // 32 + 5) * 32
    return rounded


def training_profile(
    model: ModelVariant,
    imgsz: int,
    devices: tuple[GPUDevice, ...],
    *,
    native: ModelConfig | None = None,
    yolo: dict[str, Any] | None = None,
    transforms: TransformConfig | None = None,
) -> TrainingProfile:
    if not devices:
        raise ValueError("Saved batch estimates require explicitly resolved CUDA devices")
    snapshot = _transform_snapshot(transforms)
    nominal = (imgsz, imgsz)
    stride = 32
    rounded = math.ceil(imgsz / stride) * stride
    if model.backend == "ultralytics":
        values = batch_probe_settings(model.architecture, yolo)
        scale = float(values["multi_scale"])
        effective = (int(rounded * (1 + scale) + stride) - 1) // stride * stride if scale > 0 else rounded
        effective = max(effective, rounded)
        optimizer = str(values["optimizer"])
        optimizers = ("AdamW", "MuSGD") if optimizer == "auto" else (optimizer,)
        ignored = {
            "device",
            "batch",
            "imgsz",
            "model",
            "data",
            "project",
            "name",
            "save_dir",
            "epochs",
            "workers",
            "exist_ok",
            "mode",
            "save",
            "save_period",
            "plots",
            "verbose",
            "patience",
            "time",
            "val",
            # CSV preparation owns the contiguous class vocabulary; the synthetic
            # target generator already uses that same zero-based convention.
            "cls_remap",
        }
        recipe = {key: value for key, value in values.items() if key in TRAIN_KEYS - ignored}
        precision = str(values["amp"])
        compilation = values["compile"]
        accumulation = f"nominal:{values['nbs']}"
        ema = True
    else:
        selected = native or model_preset(model.selection)
        values = selected.train.model_dump(mode="json")
        if native is not None and selected.train.pretrained:
            # Execution receives resolved assets; normalize only exact default asset paths.
            default, _ = prepare_model_assets(model_preset(model.selection), training=True)
            for key in ("weights", "backbone_weights"):
                if values[key] == default.train.model_dump(mode="json")[key]:
                    values[key] = None
        ignored = {"device", "batch", "imgsz", "epochs", "workers", "seed"}
        recipe = {key: value for key, value in values.items() if key not in ignored}
        if model.backend in SOURCE_BACKENDS:
            recipe["source_revision"] = SOURCE_TREES[SOURCE_BACKENDS[model.backend]].revision
        optimizers = ("AdamW",)
        precision = "native-auto" if selected.train.amp else "fp32"
        compilation = False
        accumulation = f"fixed:{selected.train.grad_accum_steps}"
        ema = selected.train.use_ema
        effective = _native_shape(model.backend, model.preset, imgsz, rounded, custom=snapshot is not None)
    if snapshot is not None:
        recipe["custom_pipeline_sha256"] = snapshot.sha256
    return TrainingProfile(
        model=model,
        nominal_size=nominal,
        effective_size=(effective, effective),
        gpus=tuple(GPUHardware(name=d.name, total_memory_bytes=d.total_memory_bytes, uuid=d.uuid) for d in devices),
        dependencies=_versions(model.backend, custom=snapshot is not None),
        precision=precision,
        compilation=compilation,
        optimizers=optimizers,
        accumulation=accumulation,
        ema=ema,
        augmentation=_digest(recipe),
        implementation_revision=_implementation(),
    )
