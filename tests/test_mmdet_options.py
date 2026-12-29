"""MMDetection options pass through unchanged, and an existing config migrates without loss."""

from pathlib import Path
from typing import Any

import pytest
import yaml
from hydra import compose, initialize_config_dir
from omegaconf import OmegaConf

pytest.importorskip("cy_mmdet")

from clearml_yolo.adapters.mmdet import backend, migration, options
from clearml_yolo.application.use_cases.predict import predict
from clearml_yolo.application.use_cases.train import train
from clearml_yolo.core.models import MMDET_RECIPES, ModelConfig, model_preset
from clearml_yolo.entrypoints.hydra import validation
from clearml_yolo.entrypoints.hydra.config_tree import dump_config_tree


def _config(preset: str, cfg_options: dict[str, Any], **train_settings: Any) -> ModelConfig:
    return ModelConfig.model_validate(
        {"backend": "mmdet", "preset": preset, "cfg_options": cfg_options, "train": train_settings}
    )


def test_dotted_and_nested_options_build_the_same_config() -> None:
    dotted = _config("retinanet_r50", {"model.neck.num_outs": 6, "train_dataloader.dataset.pipeline.3.prob": 0.1})
    nested = _config(
        "retinanet_r50",
        {"model": {"neck": {"num_outs": 6}}, "train_dataloader": {"dataset": {"pipeline": {"3": {"prob": 0.1}}}}},
    )
    native = options.configured(dotted)
    assert native.to_dict() == options.configured(nested).to_dict()
    assert native.model.neck.num_outs == 6
    assert native.train_dataloader.dataset.pipeline[3].prob == 0.1


def test_options_reach_the_config_that_trains(tmp_path: Path) -> None:
    config = _config("dino_r50", {"optim_wrapper.clip_grad.max_norm": 5}, backbone_weights="b.pth")
    native = backend.native_config(config, tmp_path / "t.json", tmp_path / "v.json", ("a",), tmp_path)
    assert native.optim_wrapper.clip_grad.max_norm == 5


COCO_PAIR = [{"type": "CocoDataset"}] * 2
SMALL = {
    f"{loader}.dataset.pipeline.{index}.{key}": "(320, 320)"
    for loader in ("val_dataloader", "test_dataloader")
    for index, key in ((1, "scale"), (2, "size"))
}


def test_the_recorded_image_size_must_match_the_pipeline() -> None:
    with pytest.raises(ValueError, match=r"set model.train.imgsz=320"):
        options.configured(_config("rtmdet_tiny", SMALL))
    native = options.configured(_config("rtmdet_tiny", SMALL, imgsz=320))
    assert options.input_size(native) == ("letterbox", 320)


@pytest.mark.parametrize(
    ("values", "message"),
    [
        ({"train_cfg.max_epochs": 5}, r"use model\.train\.epochs"),
        ({"optim_wrapper": {"optimizer": {"lr": 1}}}, r"use model\.train\.lr"),
        ({"model.test_cfg.score_thr": 0.3}, r"use model\.predict\.conf"),
        ({"default_hooks.checkpoint.save_best": "auto"}, "CY needs the original value"),
        ({"train_dataloader.dataset.ann_file": "a.json"}, "ground_truth"),
        ({"model.bbox_head.num_classes": 3}, "ground_truth"),
        ({"custom_hooks": []}, r"use_ema=false"),
        ({"train_pipeline": []}, r"use train_dataloader\.dataset\.pipeline"),
        ({"work_dir": "x"}, "set by CY"),
        ({"vis_backends": []}, "set by CY"),
        ({"train_dataloader.dataset.pipeline.99.x": 1}, "cannot apply"),
        ({"model.neck.x": "(1,"}, None),
        ({"model.neck.x": "(1, y)"}, "invalid tuple"),
        (
            {
                "train_dataloader.dataset": {
                    "_delete_": True,
                    "type": "ConcatDataset",
                    "datasets": [{"type": "CocoDataset"}] * 2,
                }
            },
            "exactly one CocoDataset",
        ),
    ],
)
def test_settings_that_cy_owns_are_rejected(values: dict[str, Any], message: str | None) -> None:
    config = _config("rtmdet_tiny", values)
    if message is None:
        assert options.configured(config).model.neck.x == "(1,"
        return
    with pytest.raises(ValueError, match=message):
        options.configured(config)


def test_options_are_checked_with_the_command() -> None:
    recipe = _config("rtmdet_tiny", {"train_cfg.max_epochs": 5}).public_recipe()
    with pytest.raises(ValueError, match="applies to training"):
        validation._direct_values({"model": recipe}, predict)
    with pytest.raises(ValueError, match=r"model\.train\.epochs"):
        validation._direct_values({"model": recipe}, train)


def test_other_families_reject_the_options() -> None:
    with pytest.raises(ValueError, match="only supported for MMDetection"):
        ModelConfig.model_validate({"backend": "rfdetr", "preset": "small", "cfg_options": {"a": 1}})
    assert "cfg_options" not in model_preset("rfdetr/small").public_recipe()


@pytest.mark.parametrize("preset", MMDET_RECIPES)
def test_an_original_config_migrates_to_its_plain_preset(preset: str) -> None:
    from cy_mmdet.config import config_path

    recipe, _ = migration.migrate(config_path(options.CONFIGS[preset]))
    expected = model_preset(f"mmdet/{preset}")
    assert recipe == expected


CUSTOM = """
_base_ = 'mmdet::faster_rcnn/faster-rcnn_r50_fpn_1x_coco.py'
classes = ('car', 'person', 'dog')
model = dict(
    backbone=dict(depth=101, init_cfg=dict(type='Pretrained', checkpoint='torchvision://resnet101')),
    neck=dict(_delete_=True, type='PAFPN', in_channels=[256, 512, 1024, 2048], out_channels=256, num_outs=5),
    roi_head=dict(bbox_head=dict(num_classes=3)),
    test_cfg=dict(rcnn=dict(score_thr=0.01, nms=dict(type='soft_nms', iou_threshold=0.6), max_per_img=50)))
pipeline = [
    dict(type='LoadImageFromFile'), dict(type='LoadAnnotations', with_bbox=True),
    dict(type='RandomChoiceResize', scales=[(1333, 640), (1333, 800)], keep_ratio=True),
    dict(type='RandomFlip', prob=0.3), dict(type='PackDetInputs')]
data = dict(ann_file='train.json', data_root='/data/', metainfo=dict(classes=classes))
train_dataloader = dict(batch_size=4, num_workers=6, dataset=dict(
    _delete_=True, type='RepeatDataset', times=3, dataset=dict(type='CocoDataset', pipeline=pipeline, **data)))
val_dataloader = dict(dataset=dict(**data))
test_dataloader = val_dataloader
del data
optim_wrapper = dict(
    optimizer=dict(_delete_=True, type='AdamW', lr=0.0002, betas=(0.9, 0.99), weight_decay=0.01),
    paramwise_cfg=dict(custom_keys={'backbone.layer1': dict(lr_mult=0.1)}))
train_cfg = dict(max_epochs=30, val_interval=2)
param_scheduler = [dict(type='CosineAnnealingLR', T_max=30, by_epoch=True)]
randomness = dict(seed=7)
work_dir = 'runs/x'
"""


@pytest.fixture
def custom(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> Path:
    monkeypatch.setenv("CY_HOME", str(tmp_path))
    path = tmp_path / "custom.py"
    path.write_text(CUSTOM, encoding="utf-8")
    return path


def test_a_custom_config_migrates_to_the_config_it_describes(custom: Path) -> None:
    from mmengine.config import Config

    recipe, notes = migration.migrate(custom)
    assert recipe.preset == "faster_rcnn_r50"
    settings = recipe.train
    assert (settings.epochs, settings.batch, settings.workers, settings.lr) == (30, 4, 6, 0.0002)
    assert (settings.weight_decay, settings.seed) == (0.01, 7)
    assert settings.backbone_weights is not None
    assert (recipe.predict.conf, recipe.predict.iou, recipe.predict.max_det) == (0.01, 0.6, 50)
    assert any("torchvision://resnet101" in note for note in notes)
    assert any("train.json" in note for note in notes)
    assert any("work_dir" in note for note in notes)
    assert not any("evaluator" in note for note in notes)
    assert "_scope_" not in str(recipe.cfg_options)

    source = Config.fromfile(custom)
    migration._drop_default_scope(source)
    names = ("car", "person", "dog")
    native = backend.native_config(recipe, custom, custom, names, custom.parent / "out")
    source.model.backbone.init_cfg.checkpoint = native.model.backbone.init_cfg.checkpoint
    # The RPN of the original configs has no class count, so the whole model must be equal.
    assert native.model == source.model
    assert native.optim_wrapper == source.optim_wrapper
    assert native.param_scheduler == source.param_scheduler
    assert native.train_dataloader.dataset.times == 3
    assert native.train_dataloader.dataset.dataset.pipeline == source.train_dataloader.dataset.dataset.pipeline
    assert native.train_dataloader.dataset.dataset.ann_file == str(custom)


def test_the_written_configuration_loads_as_the_same_recipe(custom: Path) -> None:
    directory = custom.parent / "configs"
    dump_config_tree(directory, command="cy-train", mmdet_config=custom)
    with initialize_config_dir(config_dir=str(directory), version_base="1.3"):
        config = compose(config_name="cy-train")
    loaded = ModelConfig.model_validate(OmegaConf.to_container(config.model, resolve=True))
    assert loaded == migration.migrate(custom)[0]
    assert yaml.safe_load((directory / "model/mmdet/faster_rcnn_r50.yaml").read_text())["cfg_options"]


@pytest.mark.parametrize(
    ("line", "message"),
    [
        ("custom_imports = dict(imports=['my_code'])", "custom_imports"),
        ("train_cfg = dict(_delete_=True, type='IterBasedTrainLoop', max_iters=9)", "epoch-based"),
        ("model = dict(type='MaskRCNN')", "No mmdet preset"),
    ],
)
def test_configs_that_cannot_be_migrated_say_why(custom: Path, line: str, message: str) -> None:
    custom.write_text("_base_ = 'mmdet::faster_rcnn/faster-rcnn_r50_fpn_1x_coco.py'\n" + line, encoding="utf-8")
    with pytest.raises(ValueError, match=message):
        migration.migrate(custom)
