"""MMDetection presets run the original configs and reject settings those configs cannot express."""

import json
import math
from pathlib import Path
from types import SimpleNamespace
from typing import Any

import numpy as np
import pandas as pd
import pytest
import yaml
from hypothesis import given
from hypothesis import strategies as st
from omegaconf import OmegaConf
from PIL import Image

from clearml_yolo.adapters.assets.execution import prepare_model_assets
from clearml_yolo.adapters.mmdet import backend
from clearml_yolo.adapters.mmdet.assets import pretrained_asset
from clearml_yolo.adapters.storage.checkpoint import bind_checkpoint
from clearml_yolo.application.contracts import PreparedDataset
from clearml_yolo.core.batch_estimation import model_catalogue
from clearml_yolo.core.models import (
    MMDET_RECIPES,
    PRESETS,
    CheckpointMetadata,
    ModelConfig,
    Preprocessing,
    model_preset,
)
from clearml_yolo.entrypoints.hydra import validation
from clearml_yolo.entrypoints.hydra.transforms import prepare_transforms
from cy_queue.adapters.runtime.gpu_resources import _model_paths

NAMES = ("car", "person")
WITH_BACKBONE = [preset for preset in MMDET_RECIPES if preset not in {"rtmdet_m", "rtmdet_l"}]


def _dataset(root: Path, *, names: tuple[str, ...] = NAMES) -> PreparedDataset:
    """Write COCO files with relative image names, as the CY dataset cache does."""
    for split, count in (("train", 4), ("valid", 2)):
        directory = root / split
        directory.mkdir(parents=True)
        images, annotations = [], []
        for number in range(count):
            pixels = np.full((96, 128, 3), 40, dtype=np.uint8)
            pixels[20:70, 10:55] = (220, 60, 60)
            Image.fromarray(pixels).save(directory / f"{number}.png")
            images.append({"id": number, "file_name": f"{number}.png", "width": 128, "height": 96})
            annotations.append(
                {
                    "id": number + 1,
                    "image_id": number,
                    "category_id": 0,
                    "bbox": [10, 20, 45, 50],
                    "area": 2250,
                    "iscrowd": 0,
                }
            )
        categories = [{"id": index, "name": name} for index, name in enumerate(NAMES)]
        (directory / "_annotations.coco.json").write_text(
            json.dumps({"images": images, "annotations": annotations, "categories": categories})
        )
    data = root / "data.yaml"
    data.write_text(yaml.safe_dump({"names": list(names), "train": "train", "val": "valid"}))
    return PreparedDataset(data=data, ground_truth=data, manifest=data, dataset_format="coco", artifacts=[])


def _config(preset: str, **train: Any) -> ModelConfig:
    return ModelConfig.model_validate({"backend": "mmdet", "preset": preset, "train": train})


@pytest.mark.parametrize("preset", MMDET_RECIPES)
def test_defaults_equal_the_original_config(preset: str) -> None:
    pytest.importorskip("cy_mmdet")
    from cy_mmdet.config import config_path
    from mmengine.config import Config

    native = Config.fromfile(config_path(backend.CONFIGS[preset]))
    config = model_preset(f"mmdet/{preset}")
    train, predict, optimizer = config.train, config.predict, native.optim_wrapper.optimizer
    assert train.epochs == native.train_cfg.max_epochs
    assert (train.batch, train.workers) == (native.train_dataloader.batch_size, native.train_dataloader.num_workers)
    assert (train.lr, train.weight_decay) == (optimizer.lr, optimizer.weight_decay)
    assert train.amp == (native.optim_wrapper.type == "AmpOptimWrapper")
    assert train.use_ema == any(hook.type == "EMAHook" for hook in native.get("custom_hooks", []))
    assert train.pretrained == (native.model.backbone.get("init_cfg") is not None)
    limits = native.model.test_cfg.get("rcnn", native.model.test_cfg)
    assert predict.max_det == limits.max_per_img
    assert predict.conf == limits.get("score_thr", 0.0)
    if "nms" in limits:
        assert predict.iou == limits.nms.iou_threshold


@pytest.mark.parametrize("preset", MMDET_RECIPES)
def test_binding_changes_only_what_the_run_owns(preset: str, tmp_path: Path) -> None:
    pytest.importorskip("cy_mmdet")
    from cy_mmdet.config import config_path
    from mmengine.config import Config

    weights = tmp_path / "backbone.pth"
    initial = {"backbone_weights": weights} if preset in WITH_BACKBONE else {}
    native = backend.native_config(
        _config(preset, **initial), tmp_path / "train.json", tmp_path / "val.json", NAMES, tmp_path
    )
    original = Config.fromfile(config_path(backend.CONFIGS[preset]))
    for key in ("train_pipeline", "test_pipeline", "param_scheduler", "optim_wrapper", "train_cfg", "auto_scale_lr"):
        assert native.get(key) == original.get(key), key
    assert native.get("custom_hooks") == original.get("custom_hooks")
    if initial:
        assert native.model.backbone.init_cfg.checkpoint == str(weights)
        native.model.backbone.init_cfg.checkpoint = original.model.backbone.init_cfg.checkpoint

    def differences(left: Any, right: Any, path: str = "model") -> set[str]:
        if isinstance(left, dict) and isinstance(right, dict) and left.keys() == right.keys():
            return {item for key in left for item in differences(left[key], right[key], f"{path}.{key}")}
        if isinstance(left, list) and isinstance(right, list) and len(left) == len(right):
            pairs = zip(left, right, strict=True)
            return {item for a, b in pairs for item in differences(a, b, path)}
        return set() if left == right else {path.rpartition(".")[2]}

    assert differences(native.model.to_dict(), original.model.to_dict()) == {"num_classes"}


def test_two_gpus_split_the_global_batch(tmp_path: Path) -> None:
    pytest.importorskip("cy_mmdet")
    config = _config("rtmdet_tiny", batch=64, pretrained=False, workers=0, amp=True, grad_accum_steps=2)
    native = backend.native_config(config, tmp_path / "t.json", tmp_path / "v.json", NAMES, tmp_path, world_size=2)
    assert (native.train_dataloader.batch_size, native.launcher) == (32, "pytorch")
    assert not native.train_dataloader.persistent_workers
    assert native.optim_wrapper.type == "AmpOptimWrapper"
    assert native.optim_wrapper.accumulative_counts == 2
    assert "init_cfg" not in native.model.backbone


@pytest.mark.parametrize(
    ("preset", "values", "message"),
    [
        ("rtmdet_tiny", {"train": {"imgsz": 960}}, "imgsz=640"),
        ("dino_r50", {"predict": {"imgsz": 640}}, "imgsz=800"),
        ("rtmdet_tiny", {"train": {"batch": None}}, "set model.train.batch explicitly"),
        ("rtmdet_tiny", {"train": {"use_ema": False}}, "original use_ema=true"),
        ("retinanet_r50", {"train": {"use_ema": True}}, "original use_ema=false"),
        ("cascade_rcnn_r50", {"train": {"amp": True}}, "wrong feature level"),
        ("dino_r50", {"train": {"pretrained": False}}, "cannot train from random weights"),
        ("dino_r50", {"train": {"device": "mps"}}, "CPU or CUDA"),
        ("dino_r50", {"train": {"device": "cpu", "amp": True}}, "needs CUDA"),
        ("rtmdet_l", {"train": {"pretrained": True}}, "no pretrained backbone"),
        ("rtmdet_m", {"train": {"backbone_weights": "b.pth"}}, "no pretrained backbone"),
        ("dino_r50", {"train": {"weights": "a.pth", "backbone_weights": "b.pth"}}, "takes either"),
        ("dino_r50", {"predict": {"iou": 0.5}}, "has no NMS"),
        ("dino_r50", {"train": {"augmentation": {}}}, "augmentation does not match"),
    ],
)
def test_settings_without_a_native_equivalent_are_rejected(preset: str, values: dict[str, Any], message: str) -> None:
    with pytest.raises(ValueError, match=message):
        ModelConfig.model_validate({"backend": "mmdet", "preset": preset, **values})


@given(st.sampled_from(sorted(MMDET_RECIPES)), st.integers(1, 500), st.floats(1e-6, 1))
def test_an_override_keeps_every_other_native_value(preset: str, epochs: int, lr: float) -> None:
    config = _config(preset, epochs=epochs, lr=lr)
    expected = model_preset(f"mmdet/{preset}").train.model_copy(update={"epochs": epochs, "lr": lr})
    assert config.train == expected
    # A published recipe must select the same run when it is replayed.
    assert ModelConfig.model_validate(config.public_recipe()) == config


def test_custom_augmentation_is_rejected_before_the_run() -> None:
    config = OmegaConf.create(
        {
            "model": model_preset("mmdet/rtmdet_s").public_recipe(),
            "transforms": {"mode": "albumentations", "pipeline_file": "missing.json", "snapshot": None},
        }
    )
    with pytest.raises(ValueError, match="keep their original augmentation"):
        prepare_transforms(config)


def test_a_missing_extra_names_the_install_command(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(validation, "find_spec", lambda _name: None)
    values = {"model": model_preset("mmdet/rtmdet_s").public_recipe()}
    with pytest.raises(ValueError, match=r"Install cy-training-pipelines\[mmdet\]"):
        validation._direct_values(values, lambda: None)


def test_batch_estimation_does_not_offer_mmdet() -> None:
    assert not any(variant.backend == "mmdet" for variant in model_catalogue())


@pytest.mark.parametrize("name", [name for name in PRESETS if name != "ultralytics"])
def test_the_queue_schedules_every_detector_family(name: str) -> None:
    assert _model_paths({"model": {"backend": name}}) == ("model.train", "model.predict")


def test_assets_are_requested_only_when_the_original_config_uses_them(monkeypatch: pytest.MonkeyPatch) -> None:
    requested: list[Any] = []

    def resolve(specs: tuple[Any, ...]) -> tuple[Any, ...]:
        requested.extend(specs)
        return tuple(SimpleNamespace(override=spec.override, path=Path("cached") / spec.filename) for spec in specs)

    monkeypatch.setattr("clearml_yolo.adapters.assets.execution.resolve_assets", resolve)
    for preset in MMDET_RECIPES:
        requested.clear()
        prepared, _ = prepare_model_assets(model_preset(f"mmdet/{preset}"), training=True)
        assert [spec.filename for spec in requested] == (
            [prepared.train.backbone_weights.name] if prepared.train.backbone_weights else []
        )
        assert bool(requested) == (preset in WITH_BACKBONE)
    assert all(pretrained_asset(preset).checksum for preset in WITH_BACKBONE)


def test_the_resnet_asset_is_the_file_the_original_config_names() -> None:
    pytest.importorskip("cy_mmdet")
    from mmengine.runner.checkpoint import get_torchvision_models

    assert pretrained_asset("dino_r50").canonical_url == get_torchvision_models()["resnet50"]


def test_a_class_order_that_mmdetection_would_change_is_rejected(tmp_path: Path) -> None:
    with pytest.raises(ValueError, match="class order"):
        backend._dataset(_dataset(tmp_path, names=("person", "car")))


def test_only_mmdet_checkpoints_may_record_bgr() -> None:
    preprocessing = Preprocessing(resize="stretch", size=512, color="BGR")
    with pytest.raises(ValueError, match="Only MMDetection"):
        CheckpointMetadata(backend="rfdetr", preset="small", class_names=NAMES, preprocessing=preprocessing)


def test_a_nonfinite_loss_stops_training() -> None:
    buffer = SimpleNamespace(mean=lambda _count: math.nan)
    runner = SimpleNamespace(
        message_hub=SimpleNamespace(log_scalars={"train/loss": buffer}), train_dataloader=[0], epoch=3, rank=0
    )
    with pytest.raises(FloatingPointError, match="epoch 3"):
        backend._OwnerHook(lambda *_: None, None, full=False).after_train_epoch(runner)


def test_train_bind_and_predict_on_cpu(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    pytest.importorskip("cy_mmdet")
    from mmengine.device import utils as native_device

    monkeypatch.setenv("CY_HOME", str(tmp_path))
    prepared = _dataset(tmp_path / "data")
    config = _config("rtmdet_tiny", device="cpu", epochs=1, batch=2, workers=0, pretrained=False)
    scalars: list[tuple[str, float, int]] = []
    original = backend.native_config

    def keep_every_score(*args: Any, **kwargs: Any) -> Any:
        # Two iterations of the warm-up leave every score below the original threshold.
        native = original(*args, **kwargs)
        native.model.test_cfg.score_thr = 0.0
        return native

    monkeypatch.setattr(backend, "native_config", keep_every_score)
    before = native_device.DEVICE
    result = backend.train(config, prepared, tmp_path / "out", lambda *values: scalars.append(values))
    assert before == native_device.DEVICE
    assert {("train/loss", 0), ("val/bbox_mAP", 0)} <= {(name, step) for name, _, step in scalars}
    assert result.metadata.preprocessing.color == "BGR"
    yaml.safe_dump(result.effective_args)
    descriptor = bind_checkpoint(result.weights, result.metadata)
    images = [str(tmp_path / "data/valid" / f"{number}.png") for number in range(2)]

    def predictions(batch: int) -> Any:
        settings = config.predict.model_copy(update={"device": "cpu", "batch": batch, "max_det": 5, "conf": 0.0})
        return backend.predict(config, descriptor, result.weights, images, settings)

    single = predictions(1)
    # A comparison may share the resolution of another family.
    shared = config.predict.model_copy(update={"device": "cpu", "imgsz": 960, "max_det": 5, "conf": 0.0})
    compared = backend.predict(config, descriptor, result.weights, images, shared)
    pd.testing.assert_frame_equal(compared, single)
    assert compared.attrs["normalized_imgsz"] == [640, 640]
    assert single.attrs["image_paths"] == images
    assert set(single["image_name"]) == set(images)
    assert single.groupby("image_name").size().max() <= 5
    paired = predictions(2)
    assert single["instance_label"].tolist() == paired["instance_label"].tolist()
    np.testing.assert_allclose(single["confidence"], paired["confidence"], atol=1e-5)
    other = descriptor.model_copy(update={"class_names": ("a", "b")})
    with pytest.raises(ValueError, match="disagree with its descriptor"):
        backend.predict(config, other, result.weights, images, config.predict)


def test_weights_that_do_not_fit_are_rejected(tmp_path: Path) -> None:
    pytest.importorskip("mmengine")
    import torch

    def model(classes: int, *, width: int = 2) -> Any:
        return torch.nn.ModuleDict({"backbone": torch.nn.Linear(width, 2), "head": torch.nn.Linear(2, classes)})

    source = model(3)
    path = tmp_path / "weights.pth"
    torch.save({"state_dict": source.state_dict()}, path)
    target = model(5)
    target["backbone"].load_state_dict(source["backbone"].state_dict())
    backend._verify_loaded(target, path, full=True)
    backend._verify_loaded(source, path, full=False)
    with pytest.raises(RuntimeError, match=r"do not fit this preset: backbone\.weight"):
        backend._verify_loaded(model(3, width=4), path, full=True)
    target["encoder"] = torch.nn.Linear(2, 2)
    with pytest.raises(RuntimeError, match=r"do not fit this preset: encoder\.weight"):
        backend._verify_loaded(target, path, full=True)


def test_dino_never_asks_for_more_boxes_than_it_has() -> None:
    model = OmegaConf.create({"num_queries": 900, "test_cfg": {"max_per_img": 300}})
    settings = model_preset("mmdet/dino_r50").predict.model_copy(update={"max_det": 1000, "iou": 0.5})
    backend._apply_limits(model, settings, 1)
    assert model.test_cfg.max_per_img == 900


def test_metrics_without_objects_are_not_reported() -> None:
    reported: list[str] = []
    hook = backend._OwnerHook(lambda name, _value, _step: reported.append(name), None, full=False)
    hook.after_val_epoch(SimpleNamespace(rank=0, epoch=1), {"coco/bbox_mAP": 0.0, "coco/bbox_mAP_s": -1.0})
    assert reported == ["val/bbox_mAP"]
    assert hook.metrics == {"val/bbox_mAP": 0.0}
