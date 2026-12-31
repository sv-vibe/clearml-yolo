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


@pytest.mark.parametrize("reverse", [False, True])
def test_dotted_and_nested_keys_of_one_section_both_apply(reverse: bool) -> None:
    values: list[tuple[str, Any]] = [("model.neck.num_outs", 6), ("model", {"backbone": {"frozen_stages": 2}})]
    native = options.configured(_config("retinanet_r50", dict(values[::-1] if reverse else values)))
    assert (native.model.neck.num_outs, native.model.backbone.frozen_stages) == (6, 2)
    with pytest.raises(ValueError, match="twice"):
        options.configured(_config("retinanet_r50", {"model.neck.num_outs": 6, "model": {"neck": {"num_outs": 7}}}))


def test_unquoted_list_indexes_are_accepted() -> None:
    values = {"train_dataloader": {"dataset": {"pipeline": {3: {"prob": 0.1}}}}}
    assert options.configured(_config("retinanet_r50", values)).train_dataloader.dataset.pipeline[3].prob == 0.1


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
        ({"model.backbone.pretrained": "torchvision://resnet18"}, "cannot load"),
        ({"model.neck.init_cfg": {"type": "Pretrained", "checkpoint": "a.pth"}}, "cannot load"),
        ({"optim_wrapper.loss_scale": 512}, r"needs model\.train\.amp=true"),
        ({"model.data_preprocessor": {"_delete_": True, "type": "DetDataPreprocessor"}}, "mean and std"),
        ({"custom_hooks": ["x"]}, "invalid MMDetection config"),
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
    assert any("https://download.pytorch.org/models/resnet101" in note for note in notes)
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


BASE = "_base_ = 'mmdet::faster_rcnn/faster-rcnn_r50_fpn_1x_coco.py'\n"


def test_nothing_is_dropped_without_a_note(custom: Path) -> None:
    custom.write_text(
        BASE
        + "default_hooks = dict(checkpoint=dict(save_best='coco/bbox_mAP_50'))\n"
        + "randomness = dict(seed=1, deterministic=True)\n"
        + "train_dataloader = dict(persistent_workers=False)\n"
        + "optim_wrapper = dict(type='AmpOptimWrapper', loss_scale=512., optimizer=dict(weight_decay=None))\n"
        + "compile = True\n",
        encoding="utf-8",
    )
    recipe, notes = migration.migrate(custom)
    text = "\n".join(notes)
    for expected in ("save_best=coco/bbox_mAP_50", "deterministic", "persistent_workers", "AMP is off"):
        assert expected in text
    assert recipe.cfg_options["compile"] is True
    assert "loss_scale" not in str(recipe.cfg_options)
    assert recipe.train.weight_decay == 0


def test_a_checkpoint_without_a_type_is_still_pretrained(custom: Path) -> None:
    line = "model = dict(backbone=dict(depth=101, init_cfg=dict(_delete_=True, checkpoint='open-mmlab://resnext101_32x4d')))"
    custom.write_text(BASE + line, encoding="utf-8")
    recipe, notes = migration.migrate(custom)
    assert recipe.train.pretrained
    assert any("Download https://" in note for note in notes)


def test_scaled_learning_rate_is_recorded() -> None:
    config = _config("retinanet_r50", {"auto_scale_lr.enable": True})
    assert backend._scaled_learning_rate(options.configured(config), config.train) == pytest.approx(0.01 * 2 / 16)


def test_a_changed_backbone_may_add_layers_but_must_use_the_file(tmp_path: Path) -> None:
    import torch

    known = torch.nn.Linear(2, 2)
    layers = torch.nn.ModuleDict({"a": known})
    model = torch.nn.ModuleDict({"backbone": layers})
    path = tmp_path / "w.pth"
    torch.save({"renamed.weight": known.weight, "a.bias": known.bias}, path)
    layers["added"] = torch.nn.Linear(3, 3)
    with pytest.raises(RuntimeError, match="do not fit"):
        backend._verify_loaded(model, path, full=False)
    backend._verify_loaded(model, path, full=False, custom=True)
    torch.nn.init.constant_(known.weight, 7)
    torch.nn.init.constant_(known.bias, 7)
    with pytest.raises(RuntimeError, match="do not fit"):
        backend._verify_loaded(model, path, full=False, custom=True)


def test_a_replaced_backbone_does_not_inherit_the_original_weights(custom: Path) -> None:
    backbone = "dict(_delete_=True, type='ResNeXt', depth=50, norm_eval=False, out_indices=(0, 1, 2, 3))"
    line = f"model = dict(backbone={backbone})"
    custom.write_text(BASE + line, encoding="utf-8")
    recipe, _ = migration.migrate(custom)
    assert not recipe.train.pretrained
    assert "init_cfg" not in str(recipe.cfg_options)
    config = recipe.model_copy(deep=True)
    config.train.backbone_weights = Path("resnext.pth")
    native = backend.native_config(config, custom, custom, ("a",), custom.parent)
    assert native.model.backbone.init_cfg == {"type": "Pretrained", "checkpoint": "resnext.pth"}


def test_the_norm_eval_defaults_are_those_of_mmdetection() -> None:
    import inspect

    backbones = pytest.importorskip("mmdet.models.backbones")

    def default(kind: type) -> Any:
        """Follow **kwargs to the parent class that names the parameter."""
        for parent in kind.__mro__:
            parameter = inspect.signature(parent).parameters.get("norm_eval")
            if parameter is not None:
                return parameter.default
        return False

    enabled = {name for name in backbones.__all__ if default(getattr(backbones, name))}
    assert enabled == options.NORM_EVAL_BY_DEFAULT
