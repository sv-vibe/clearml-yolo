"""MMDetection options and migration on a small config, without MMDetection itself.

The other MMDetection tests use the original configs and need the separate cy-mmdet package.
These need only MMEngine, whose real ``Config`` reads and merges the config here.
"""

import json
import sys
from pathlib import Path
from types import ModuleType
from typing import Any

import pytest
import torch
import yaml
from loguru import logger
from mmengine.config import Config
from mmengine.device import utils as native_device

from clearml_yolo.adapters.mmdet import backend, migration, options
from clearml_yolo.application.contracts import PreparedDataset
from clearml_yolo.core.models import ModelConfig, model_preset
from clearml_yolo.entrypoints.hydra.config_tree import dump_config_tree

# A shortened RetinaNet config in the MMDetection 3.x layout.
SMALL = """
model = dict(
    type="RetinaNet",
    data_preprocessor=dict(
        type="DetDataPreprocessor",
        mean=[123.675, 116.28, 103.53],
        std=[58.395, 57.12, 57.375],
        bgr_to_rgb=True,
        pad_size_divisor=32,
    ),
    backbone=dict(
        type="ResNet", depth=50, frozen_stages=1, norm_eval=True, init_cfg=dict(type="Pretrained", checkpoint="torchvision://resnet50")
    ),
    neck=dict(type="FPN", in_channels=[256, 512, 1024, 2048], out_channels=256, num_outs=5),
    bbox_head=dict(type="RetinaHead", num_classes=80, in_channels=256),
    test_cfg=dict(nms_pre=1000, score_thr=0.05, nms=dict(type="nms", iou_threshold=0.5), max_per_img=100),
)
train_dataloader = dict(
    batch_size=2,
    num_workers=2,
    persistent_workers=True,
    dataset=dict(
        type="CocoDataset",
        data_root="data/coco/",
        ann_file="annotations/instances_train2017.json",
        data_prefix=dict(img="train2017/"),
        pipeline=[
            dict(type="LoadImageFromFile"),
            dict(type="LoadAnnotations", with_bbox=True),
            dict(type="Resize", scale=(1333, 800), keep_ratio=True),
            dict(type="RandomFlip", prob=0.5),
            dict(type="PackDetInputs"),
        ],
    ),
)
val_dataloader = dict(
    batch_size=1,
    num_workers=2,
    persistent_workers=True,
    dataset=dict(
        type="CocoDataset",
        data_root="data/coco/",
        ann_file="annotations/instances_val2017.json",
        data_prefix=dict(img="val2017/"),
        test_mode=True,
        pipeline=[
            dict(type="LoadImageFromFile"),
            dict(type="Resize", scale=(1333, 800), keep_ratio=True),
            dict(type="PackDetInputs"),
        ],
    ),
)
test_dataloader = val_dataloader
train_cfg = dict(type="EpochBasedTrainLoop", max_epochs=12, val_interval=1)
val_cfg = dict(type="ValLoop")
optim_wrapper = dict(type="OptimWrapper", optimizer=dict(type="SGD", lr=0.01, momentum=0.9, weight_decay=0.0001))
param_scheduler = [dict(type="MultiStepLR", begin=0, end=12, by_epoch=True, milestones=[8, 11], gamma=0.1)]
auto_scale_lr = dict(enable=False, base_batch_size=16)
default_hooks = dict(checkpoint=dict(type="CheckpointHook", interval=1))
log_level = "INFO"
"""


def _original(preset: str) -> Any:
    native = Config.fromstring(SMALL, ".py")
    if preset == "faster_rcnn_r50":
        native.model.type = "FasterRCNN"
        native.model.test_cfg = {"rcnn": native.model.test_cfg}
    elif preset != "retinanet_r50":
        native.model.type = preset
    return native


@pytest.fixture(autouse=True)
def small_configs(monkeypatch: pytest.MonkeyPatch, tmp_path: Path) -> None:
    monkeypatch.setenv("CY_HOME", str(tmp_path))
    monkeypatch.setattr(options, "original_config", _original)
    monkeypatch.setattr(migration, "original_config", _original)


@pytest.fixture
def warnings() -> Any:
    messages: list[str] = []
    handler = logger.add(lambda message: messages.append(str(message)), level="WARNING")
    yield messages
    logger.remove(handler)


def _config(cfg_options: dict[str, Any] | None = None, **train: Any) -> ModelConfig:
    values = {"backend": "mmdet", "preset": "retinanet_r50", "cfg_options": cfg_options or {}, "train": train}
    return ModelConfig.model_validate(values)


def _write(directory: Path, text: str) -> Path:
    (directory / "base.py").write_text(SMALL, encoding="utf-8")
    path = directory / "mine.py"
    path.write_text(f"_base_ = 'base.py'\n{text}", encoding="utf-8")
    return path


# Options


def test_no_options_keep_the_original() -> None:
    assert options.configured(_config()).to_dict() == _original("retinanet_r50").to_dict()


@pytest.mark.parametrize("reverse", [False, True])
def test_dotted_and_nested_keys_of_one_section_both_apply(reverse: bool) -> None:
    values: list[tuple[str, Any]] = [("model.neck.num_outs", 6), ("model", {"backbone": {"frozen_stages": 2}})]
    native = options.configured(_config(dict(values[::-1] if reverse else values)))
    assert (native.model.neck.num_outs, native.model.backbone.frozen_stages) == (6, 2)
    assert native.model.neck.out_channels == 256


def test_one_value_cannot_be_set_twice() -> None:
    with pytest.raises(ValueError, match="twice"):
        options.configured(_config({"model.neck.num_outs": 6, "model": {"neck": {"num_outs": 7}}}))


@pytest.mark.parametrize("index", [3, "3"])
def test_a_list_item_is_changed_by_its_index(index: int | str) -> None:
    values = {"train_dataloader": {"dataset": {"pipeline": {index: {"prob": 0.1}}}}}
    pipeline = options.configured(_config(values)).train_dataloader.dataset.pipeline
    assert pipeline[3] == {"type": "RandomFlip", "prob": 0.1}
    assert len(pipeline) == 5


def test_text_tuples_become_tuples_inside_lists() -> None:
    values = {"model.neck.sizes": ["(1, 2)", "(3)", "(x"]}
    assert options.configured(_config(values)).model.neck.sizes == [(1, 2), "(3)", "(x"]


@pytest.mark.parametrize(
    ("values", "message"),
    [
        ({"train_cfg.max_epochs": 5}, r"use model\.train\.epochs"),
        ({"optim_wrapper": {"optimizer": {"lr": 1}}}, r"use model\.train\.lr"),
        ({"model.test_cfg.score_thr": 0.3}, r"use model\.predict\.conf"),
        ({"default_hooks.checkpoint.save_best": "auto"}, "CY needs the original value"),
        ({"train_dataloader.dataset.ann_file": "a.json"}, "ground_truth"),
        ({"model.bbox_head.num_classes": 3}, "ground_truth"),
        ({"custom_hooks": [{"type": "EMAHook"}]}, r"use_ema=true"),
        ({"train_pipeline": []}, r"use train_dataloader\.dataset\.pipeline"),
        ({"test_pipeline": []}, r"use val_dataloader and test_dataloader"),
        ({"work_dir": "x"}, "set by CY"),
        ({"model.neck.init_cfg": {"type": "Pretrained", "checkpoint": "a.pth"}}, "cannot load"),
        ({"optim_wrapper.loss_scale": 512}, r"needs model\.train\.amp=true"),
        ({"model.data_preprocessor": {"_delete_": True, "type": "DetDataPreprocessor"}}, "mean and std"),
        ({"custom_hooks": ["x"]}, "invalid MMDetection config"),
        ({"train_dataloader.dataset.pipeline.99.x": 1}, "cannot apply"),
        ({"model.neck.x": "(1, y)"}, "invalid tuple"),
        ({"train_dataloader.dataset": {"_delete_": True, "type": "ConcatDataset", "datasets": []}}, "exactly one"),
    ],
)
def test_settings_that_cy_owns_are_rejected(values: dict[str, Any], message: str) -> None:
    with pytest.raises(ValueError, match=message):
        options.configured(_config(values))


def test_different_validation_and_test_pipelines_warn(warnings: list[str]) -> None:
    options.configured(_config({"val_dataloader.dataset.pipeline.0.color_type": "color"}))
    assert any("different MMDetection pipelines" in message for message in warnings)


@pytest.mark.parametrize(
    ("resize", "pad", "expected"),
    [
        ({"scale": (1333, 800), "keep_ratio": True}, None, ("shortest_edge", 800)),
        ({"scale": (640, 640), "keep_ratio": True}, (640, 640), ("letterbox", 640)),
        ({"scale": (640, 480), "keep_ratio": False}, None, ("stretch", (480, 640))),
    ],
)
def test_the_input_size_is_height_then_width(resize: dict[str, Any], pad: Any, expected: tuple[str, Any]) -> None:
    native = _original("retinanet_r50")
    steps = [{"type": "Resize", **resize}] + ([{"type": "Pad", "size": pad}] if pad else [])
    native.test_dataloader.dataset.pipeline = steps
    assert options.input_size(native) == expected


def test_a_pipeline_without_a_fixed_scale_is_rejected() -> None:
    native = _original("retinanet_r50")
    native.test_dataloader.dataset.pipeline = [{"type": "Resize", "scale_factor": 2}]
    with pytest.raises(ValueError, match="needs a Resize step"):
        options.input_size(native)


# Migration


def test_the_original_config_migrates_to_the_plain_preset(tmp_path: Path) -> None:
    recipe, notes = migration.migrate(_write(tmp_path, ""))
    assert recipe == model_preset("mmdet/retinanet_r50")
    assert notes[0].startswith("The dataset is not migrated (annotations/instances_train2017.json)")


CUSTOM = """
model = dict(
    backbone=dict(depth=101, init_cfg=dict(type='Pretrained', checkpoint='torchvision://resnet101')),
    neck=dict(_delete_=True, type='PAFPN', in_channels=[256, 512, 1024, 2048], out_channels=256, num_outs=5),
    bbox_head=dict(num_classes=3),
    test_cfg=dict(score_thr=0.01, nms=dict(type='soft_nms', iou_threshold=0.6), max_per_img=50))
pipeline = [
    dict(type='LoadImageFromFile'), dict(type='LoadAnnotations', with_bbox=True),
    dict(type='RandomChoiceResize', scales=[(1333, 640), (1333, 800)], keep_ratio=True),
    dict(type='PackDetInputs')]
train_dataloader = dict(batch_size=4, num_workers=6, dataset=dict(
    _delete_=True, type='RepeatDataset', times=3,
    dataset=dict(type='CocoDataset', ann_file='train.json', metainfo=dict(classes=('a', 'b', 'c')), pipeline=pipeline)))
optim_wrapper = dict(
    accumulative_counts=2, optimizer=dict(_delete_=True, type='AdamW', lr=0.0002, betas=(0.9, 0.99)))
train_cfg = dict(max_epochs=30, val_interval=2)
param_scheduler = [dict(type='CosineAnnealingLR', T_max=30, by_epoch=True)]
randomness = dict(seed=7, deterministic=True)
work_dir = 'runs/x'
"""


def test_a_custom_config_migrates_to_the_config_it_describes(tmp_path: Path) -> None:
    path = _write(tmp_path, CUSTOM)
    recipe, notes = migration.migrate(path)
    settings = recipe.train
    assert recipe.preset == "retinanet_r50"
    assert (settings.epochs, settings.batch, settings.workers, settings.lr) == (30, 4, 6, 0.0002)
    # AdamW's own default, because the config does not set it.
    assert (settings.weight_decay, settings.grad_accum_steps, settings.seed) == (0.01, 2, 7)
    assert (recipe.predict.conf, recipe.predict.iou, recipe.predict.max_det) == (0.01, 0.6, 50)
    assert settings.backbone_weights is not None
    assert settings.backbone_weights.name.startswith("resnet101")
    text = "\n".join(notes)
    for expected in ("https://download.pytorch.org/models/resnet101", "train.json", "work_dir", "deterministic"):
        assert expected in text

    source, rebuilt = Config.fromfile(path), options.configured(recipe)
    assert rebuilt.model.neck == source.model.neck
    assert rebuilt.model.test_cfg.nms.type == "soft_nms"
    assert rebuilt.param_scheduler == source.param_scheduler
    assert rebuilt.train_dataloader.dataset.times == 3
    assert rebuilt.train_dataloader.dataset.dataset.pipeline == source.train_dataloader.dataset.dataset.pipeline
    assert rebuilt.optim_wrapper.optimizer.betas == (0.9, 0.99)


def test_the_written_configuration_holds_the_migrated_recipe(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr("clearml_yolo.entrypoints.hydra.config_tree.find_spec", lambda _name: True)
    path = _write(tmp_path, CUSTOM)
    dump_config_tree(tmp_path / "configs", command="cy-train", mmdet_config=path)
    written = yaml.safe_load((tmp_path / "configs/model/mmdet/retinanet_r50.yaml").read_text(encoding="utf-8"))
    assert ModelConfig.model_validate(written) == migration.migrate(path)[0]


@pytest.mark.parametrize(
    ("text", "message"),
    [
        ("custom_imports = dict(imports=['my_code'])", "custom_imports"),
        ("train_cfg = dict(_delete_=True, type='IterBasedTrainLoop', max_iters=9)", "epoch-based"),
        ("train_cfg = dict(by_epoch=False)", "epoch-based"),
        ("model = dict(type='MaskRCNN')", "No mmdet preset"),
        ("optim_wrapper = dict(type='ApexOptimWrapper')", "ApexOptimWrapper is not supported"),
        ("optim_wrapper = dict(optimizer=dict(lr=None))", "does not set lr"),
        ("optim_wrapper = dict(optimizer=dict(_delete_=True, type='LBFGS', lr=1))", "no weight_decay"),
        ("train_dataloader = dict(dataset=dict(type='VOCDataset'))", "not VOCDataset"),
        ("model = dict(neck=dict(init_cfg=dict(type='Pretrained', checkpoint='n.pth')))", "outside backbone"),
        ("model = dict(bbox_head=dict(num_classes=3), neck=dict(num_classes=4))", "several class counts"),
    ],
)
def test_configs_that_cannot_be_migrated_say_why(tmp_path: Path, text: str, message: str) -> None:
    with pytest.raises(ValueError, match=message):
        migration.migrate(_write(tmp_path, text))


def test_an_incomplete_config_is_rejected(tmp_path: Path) -> None:
    path = tmp_path / "model.py"
    path.write_text("model = dict(type='RetinaNet')", encoding="utf-8")
    with pytest.raises(ValueError, match="Only complete"):
        migration.migrate(path)


def test_nothing_is_dropped_without_a_note(tmp_path: Path) -> None:
    text = """
default_hooks = dict(checkpoint=dict(save_best='coco/bbox_mAP_50'))
train_dataloader = dict(persistent_workers=False)
val_dataloader = dict(num_workers=1)
model = dict(backbone=dict(frozen_stages=-1, norm_eval=False, init_cfg=dict(_delete_=True, type='Kaiming')))
compile = True
"""
    recipe, notes = migration.migrate(_write(tmp_path, text))
    joined = "\n".join(notes)
    for expected in (
        "save_best=coco/bbox_mAP_50",
        "persistent_workers=False",
        "model.train.workers",
        "Kaiming",
        "seed",
    ):
        assert expected in joined
    assert recipe.cfg_options == {"compile": True, "model": {"backbone": {"frozen_stages": -1, "norm_eval": False}}}
    assert not recipe.train.pretrained


@pytest.mark.parametrize(
    "backbone",
    [
        {},
        {"frozen_stages": 0},
        {"frozen_stages": -1},
        {"_delete_": True, "type": "ResNeXt"},
        {"_delete_": True, "type": "mmdet.HRNet"},
        {"_delete_": True, "type": "ResNet", "norm_cfg": {"type": "SyncBN"}},
        {"_delete_": True, "type": "ResNet", "norm_cfg": {"type": "BN2d"}},
        {"_delete_": True, "type": "SwinTransformer", "frozen_stages": 0},
        {"_delete_": True, "type": "EfficientNet", "frozen_stages": 1},
    ],
)
def test_a_frozen_backbone_needs_weights_whatever_the_options_change(backbone: dict[str, Any]) -> None:
    changes = {"compile": True, "model": {"backbone": backbone}}
    with pytest.raises(ValueError, match="cannot train from random weights"):
        options.configured(_config(changes, pretrained=False))
    for weights in ("weights", "backbone_weights"):
        options.configured(_config(changes, pretrained=False, **{weights: "b.pth"}))


@pytest.mark.parametrize(
    "backbone",
    [
        {"frozen_stages": -1, "norm_eval": False},
        {"frozen_stages": -1, "norm_cfg": {"type": "GN", "num_groups": 32}},
        {"_delete_": True, "type": "SwinTransformer"},
        {"_delete_": True, "type": "CSPNeXt"},
        {"_delete_": True, "type": "EfficientNet", "frozen_stages": 0},
        {"_delete_": True, "type": "Darknet", "frozen_stages": 0, "norm_eval": False},
    ],
)
def test_a_backbone_that_trains_completely_may_start_from_random_weights(backbone: dict[str, Any]) -> None:
    options.configured(_config({"model": {"backbone": backbone}}, pretrained=False))


def test_the_mmdet_scope_and_a_separate_preprocessor_are_not_differences(tmp_path: Path) -> None:
    source = Config.fromstring(SMALL, ".py")
    source.data_preprocessor = source.model.pop("data_preprocessor")
    source.model.neck["_scope_"] = "mmdet"
    path = tmp_path / "separate.py"
    source.dump(path)
    recipe, _ = migration.migrate(path)
    assert recipe == model_preset("mmdet/retinanet_r50")


def test_a_recipe_that_builds_another_config_is_rejected(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(migration, "configured", lambda recipe: _original(recipe.preset))
    with pytest.raises(ValueError, match="does not reproduce the section model"):
        migration.migrate(_write(tmp_path, "model = dict(neck=dict(num_outs=6))"))


def test_a_full_checkpoint_replaces_the_backbone_weights(tmp_path: Path) -> None:
    recipe, notes = migration.migrate(_write(tmp_path, "load_from = 'https://example.org/zoo/model.pth?x=1'"))
    assert recipe.train.weights == Path("model.pth")
    assert any(note.startswith("Download https://example.org/zoo/model.pth") for note in notes)
    recipe, _ = migration.migrate(_write(tmp_path, "load_from = '/weights/mine.pth'"))
    assert recipe.train.weights == Path("/weights/mine.pth")


def test_mixed_precision_migrates_except_for_two_stage_models(tmp_path: Path) -> None:
    amp = "optim_wrapper = dict(type='AmpOptimWrapper', loss_scale=512.)\n"
    recipe, _ = migration.migrate(_write(tmp_path, amp))
    assert recipe.train.amp
    assert recipe.cfg_options == {"optim_wrapper": {"loss_scale": 512.0}}
    limits = "dict(nms_pre=1000, score_thr=0.2, nms=dict(type='nms', iou_threshold=0.5), max_per_img=100)"
    two_stage = f"model = dict(type='FasterRCNN', test_cfg=dict(_delete_=True, rcnn={limits}))"
    recipe, notes = migration.migrate(_write(tmp_path, amp + two_stage), "faster_rcnn_r50")
    assert not recipe.train.amp
    assert recipe.predict.conf == 0.2
    assert "loss_scale" not in str(recipe.cfg_options)
    assert any("AMP is off" in note for note in notes)


@pytest.mark.parametrize(
    ("base", "target", "expected"),
    [
        ({"a": 1, "b": 2}, {"a": 1, "b": 3}, {"b": 3}),
        ({"a": 1, "b": 2}, {"a": 1}, {"_delete_": True, "a": 1}),
        ({"a": 1}, {"a": 1.0}, {"a": 1.0}),
        ({"a": [{"x": 1}, {"x": 2}]}, {"a": [{"x": 1}, {"x": 3}]}, {"a": {"1": {"x": 3}}}),
        # MMEngine cannot delete a key inside a list item, so the whole list is written.
        ({"a": [{"x": 1, "y": 1}]}, {"a": [{"x": 1}]}, {"a": [{"x": 1}]}),
        ({"a": [1]}, {"a": [1, 2]}, {"a": [1, 2]}),
        ({"a": (1, 2)}, {"a": (1, 3)}, {"a": "(1, 3)"}),
        ({"a": 1}, {"a": {"x": 1}}, {"a": {"_delete_": True, "x": 1}}),
    ],
)
def test_the_difference_rebuilds_the_target(base: Any, target: Any, expected: Any) -> None:
    changed = migration.difference(base, target)
    assert changed == expected
    native = Config({"section": base})
    native.merge_from_dict({"section": options._native_value(changed)})
    assert native.to_dict() == {"section": target}


def test_a_value_without_a_yaml_form_is_rejected() -> None:
    with pytest.raises(ValueError, match="no YAML form"):
        migration.difference({"a": 1}, {"a": print})


# Native run


@pytest.fixture
def bound(monkeypatch: pytest.MonkeyPatch) -> list[tuple[Any, ...]]:
    """Record the dataset binding, which belongs to cy-mmdet."""
    calls: list[tuple[Any, ...]] = []
    module = ModuleType("cy_mmdet.config")
    module.bind_dataset = lambda _native, *values: calls.append(values)  # type: ignore[attr-defined]
    monkeypatch.setitem(sys.modules, "cy_mmdet", ModuleType("cy_mmdet"))
    monkeypatch.setitem(sys.modules, "cy_mmdet.config", module)
    return calls


def _native(config: ModelConfig, world_size: int = 1) -> Any:
    return backend.native_config(config, Path("t.json"), Path("v.json"), ("a",), Path("out"), world_size=world_size)


def test_visible_settings_reach_the_native_config(bound: list[tuple[Any, ...]]) -> None:
    config = _config(
        backbone_weights="b.pth", epochs=3, batch=8, workers=0, lr=0.5, weight_decay=0.2, seed=4, amp=True,
        grad_accum_steps=2,
    )  # fmt: skip
    native = _native(config, world_size=2)
    assert bound == [(Path("t.json"), Path("v.json"), ["a"])]
    assert (native.train_cfg.max_epochs, native.train_dataloader.batch_size) == (3, 4)
    assert (native.launcher, native.work_dir, native.randomness.seed) == ("pytorch", "out", 4)
    for loader in (native.train_dataloader, native.val_dataloader):
        assert (loader.num_workers, loader.persistent_workers) == (0, False)
    wrapper = native.optim_wrapper
    assert (wrapper.type, wrapper.loss_scale, wrapper.accumulative_counts) == ("AmpOptimWrapper", "dynamic", 2)
    assert (wrapper.optimizer.lr, wrapper.optimizer.weight_decay, wrapper.optimizer.momentum) == (0.5, 0.2, 0.9)
    assert native.default_hooks.checkpoint.save_best == "coco/bbox_mAP"
    assert native.default_hooks.checkpoint.rule == "greater"
    assert native.default_hooks.checkpoint.max_keep_ckpts == 1


@pytest.mark.usefixtures("bound")
def test_prediction_limits_also_apply_to_validation() -> None:
    config = _config(backbone_weights="b.pth")
    config.predict = config.predict.model_copy(update={"conf": 0.3, "iou": 0.4, "max_det": 7})
    limits = _native(config).model.test_cfg
    assert (limits.score_thr, limits.nms.iou_threshold, limits.max_per_img, limits.nms_pre) == (0.3, 0.4, 7, 1000)


@pytest.mark.usefixtures("bound")
def test_each_kind_of_initial_weights_has_one_source() -> None:
    backbone = _native(_config(backbone_weights="b.pth"))
    assert backbone.model.backbone.init_cfg.checkpoint == "b.pth"
    assert backbone.get("load_from") is None
    full = _native(_config(weights="w.pth"))
    assert full.load_from == "w.pth"
    assert "init_cfg" not in full.model.backbone
    with pytest.raises(ValueError, match="Prepare the MMDetection backbone"):
        _native(_config())


def test_a_schedule_that_does_not_follow_the_settings_warns(warnings: list[str]) -> None:
    config = _config({"param_scheduler": [{"type": "CosineAnnealingLR", "eta_min": 0.05}]}, epochs=3)
    native = options.configured(config)
    backend._warn_schedule(config.train, config.preset, native, custom=False)
    assert any("will not decay" in message for message in warnings)
    assert any("original 12 epochs" in message for message in warnings)
    warnings.clear()
    backend._warn_schedule(config.train, config.preset, _original("retinanet_r50"), custom=True)
    assert not warnings


def test_automatic_scaling_changes_the_recorded_learning_rate() -> None:
    config = _config({"auto_scale_lr.enable": True})
    assert backend._scaled_learning_rate(options.configured(config), config.train) == pytest.approx(0.01 * 2 / 16)
    assert backend._scaled_learning_rate(options.configured(_config()), config.train) == 0.01


@pytest.mark.parametrize(
    ("value", "expected"), [("cpu", "cpu"), (1, "cuda:1"), ("2", "cuda:2"), (["cuda:3"], "cuda:3")]
)
def test_devices_are_named_as_pytorch_names_them(value: Any, expected: str) -> None:
    assert backend._device(value) == expected


@pytest.mark.parametrize(("value", "message"), [([0, 1], "one device"), ("mps", "unsupported")])
def test_devices_that_cannot_run_are_rejected(value: Any, message: str) -> None:
    with pytest.raises(ValueError, match=message):
        backend._device(value)


def test_an_automatic_device_without_cuda_is_the_cpu(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(torch.cuda, "is_available", lambda: False)
    assert backend._device(None) == "cpu"


def test_the_process_settings_return_after_a_failed_run() -> None:
    import cv2

    before = native_device.DEVICE, cv2.getNumThreads(), torch.multiprocessing.get_start_method(allow_none=True)

    def fail() -> None:
        with backend._native_process("cpu"):
            assert native_device.DEVICE == "cpu"
            cv2.setNumThreads(1)
            other = "spawn" if before[2] != "spawn" else "forkserver"
            torch.multiprocessing.set_start_method(other, force=True)
            native_device.DEVICE = "changed"
            raise RuntimeError("stop")

    with pytest.raises(RuntimeError, match="stop"):
        fail()
    assert before == (
        native_device.DEVICE,
        cv2.getNumThreads(),
        torch.multiprocessing.get_start_method(allow_none=True),
    )


def _prepared(root: Path, *, annotations: int = 1, dataset_format: str = "coco") -> PreparedDataset:
    for split in ("train", "valid"):
        (root / split).mkdir()
        records = {"categories": [{"id": 0, "name": "a"}], "annotations": [{"id": 1}] * annotations}
        (root / split / "_annotations.coco.json").write_text(json.dumps(records), encoding="utf-8")
    data = root / "data.yaml"
    data.write_text(yaml.safe_dump({"names": {0: "a"}, "train": "train", "val": "valid"}), encoding="utf-8")
    values: dict[str, Any] = {"dataset_format": dataset_format, "artifacts": []}
    return PreparedDataset(data=data, ground_truth=data, manifest=data, **values)


def test_the_prepared_dataset_gives_both_annotation_files(tmp_path: Path) -> None:
    train, val, names = backend._dataset(_prepared(tmp_path))
    assert (train.parent.name, val.parent.name, names) == ("train", "valid", ("a",))


@pytest.mark.parametrize(
    ("values", "message"), [({"annotations": 0}, "needs labeled boxes"), ({"dataset_format": "flat"}, "COCO dataset")]
)
def test_datasets_that_cannot_train_are_rejected(tmp_path: Path, values: dict[str, Any], message: str) -> None:
    with pytest.raises(ValueError, match=message):
        backend._dataset(_prepared(tmp_path, **values))


@pytest.mark.parametrize(
    ("stored", "prefix"),
    [
        ({"state_dict": {"backbone.w": torch.ones(1)}}, "backbone."),
        ({"model": {"w": torch.ones(1)}}, None),
        ({"w": torch.ones(1)}, None),
    ],
)
def test_a_backbone_is_read_from_a_model_or_a_backbone_file(tmp_path: Path, stored: Any, prefix: str | None) -> None:
    path = tmp_path / "weights.pth"
    torch.save(stored, path)
    native = _original("retinanet_r50")
    native.model.backbone.init_cfg.prefix = "stale."
    backend._match_prefix(native, path)
    assert native.model.backbone.init_cfg.get("prefix") == prefix


def test_a_custom_backbone_must_use_some_stored_values(tmp_path: Path) -> None:
    known = torch.nn.Linear(2, 2)
    layers = torch.nn.ModuleDict({"a": known, "added": torch.nn.Linear(3, 3)})
    model = torch.nn.ModuleDict({"backbone": layers})
    path = tmp_path / "weights.pth"
    torch.save({"renamed.weight": known.weight, "a.bias": known.bias}, path)
    with pytest.raises(RuntimeError, match="do not fit"):
        backend._verify_loaded(model, path, full=False)
    backend._verify_loaded(model, path, full=False, custom=True)
    torch.nn.init.constant_(known.weight, 7)
    torch.nn.init.constant_(known.bias, 7)
    with pytest.raises(RuntimeError, match="do not fit"):
        backend._verify_loaded(model, path, full=False, custom=True)
