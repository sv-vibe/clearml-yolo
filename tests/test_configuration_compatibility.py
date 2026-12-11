"""Documented declarations preserve captured Hydra and argparse public contracts."""

from pathlib import Path
from typing import Any

import pytest
from hydra import compose, initialize_config_module
from hydra_zen import store
from omegaconf import OmegaConf

from clearml_yolo.application.contracts import ClearMLConfig, ClearMLDatasetRef, ModelRef
from clearml_yolo.core.evaluation.models import EvaluationConfig, FixedEvaluationConfig
from clearml_yolo.core.export_requests import ExportSettings
from clearml_yolo.core.models import (
    DeimAugmentationOverrides,
    ModelConfig,
    PredictSettings,
    Preprocessing,
    RFDETRAugmentationOverrides,
    TrainSettings,
)
from clearml_yolo.core.publication import FiftyOneConfig
from clearml_yolo.core.transforms import TransformConfig, TransformSnapshot
from clearml_yolo.entrypoints.options import parser_for


@pytest.mark.parametrize(
    ("name", "overrides", "expected"),
    [
        (
            "pipeline",
            ["ground_truth=truth.csv", "skip_train=perhaps", "clearml.tags=3"],
            {"skip_train": "perhaps", "clearml.tags": 3},
        ),
        (
            "predict",
            ["ground_truth={dataset_id:demo}", "splits=null", "ultralytics_predict.imgsz=[640,960]"],
            {"ground_truth.dataset_id": "demo", "splits": None, "ultralytics_predict.imgsz": [640, 960]},
        ),
        (
            "compare",
            ["baseline_model.source=local", "+baseline_model.thresholds.cat=0.4"],
            {"baseline_model.source": "local", "baseline_model.thresholds.cat": 0.4},
        ),
        (
            "train",
            ["+model.train.extra_setting=true", "ultralytics.batch=null"],
            {"model.train.extra_setting": True, "ultralytics.batch": None},
        ),
        (
            "train",
            ["model=rfdetr/small", "transforms=albumentations", "transforms.pipeline_file=custom.yaml"],
            {"transforms.pipeline_file": "custom.yaml"},
        ),
    ],
)
def test_command_overrides_compose(name: str, overrides: list[str], expected: dict[str, Any]) -> None:
    from clearml_yolo.entrypoints.hydra import configs

    configs.command_schema(name)
    store.add_to_hydra_store(overwrite_ok=True)
    with initialize_config_module(config_module="hydra_zen.wrapper", version_base="1.3"):
        config = compose(config_name=name, overrides=overrides)
    for key, value in expected.items():
        assert OmegaConf.select(config, key) == value


def test_option_declarations_preserve_parsing_types_and_defaults() -> None:
    arguments = parser_for("cy-batch-estimate").parse_args(
        ["--imgsz", "640", "--devices", "2,0", "--gpu-counts", "1,2"]
    )
    assert vars(arguments) == {
        "list": False,
        "imgsz": 640,
        "objects_per_image": 300,
        "models": None,
        "devices": (2, 0),
        "gpu_counts": (1, 2),
        "jobs": None,
        "force": False,
        "refresh": False,
        "memory_budget": 0.9,
        "search_limit": 1024,
        "trial_timeout": 300,
    }
    assert parser_for("cy-dedup").parse_args(["images", "--dry-run"]).directory == Path("images")
    assert parser_for("cy-init-config").parse_args(["configs"]).command == "cy"
    assert vars(parser_for("cy-download-weights").parse_args([])) == {}


@pytest.mark.parametrize("value", ["0,0", "-1", "a"])
def test_batch_integer_list_rejects_original_invalid_values(value: str) -> None:
    with pytest.raises(SystemExit) as failure:
        parser_for("cy-batch-estimate").parse_args(["--imgsz", "640", "--devices", value])
    assert failure.value.code == 2


@pytest.mark.parametrize(
    "model",
    [
        ClearMLDatasetRef,
        ClearMLConfig,
        ModelRef,
        ModelConfig,
        TrainSettings,
        PredictSettings,
        Preprocessing,
        DeimAugmentationOverrides,
        RFDETRAugmentationOverrides,
        EvaluationConfig,
        FixedEvaluationConfig,
        ExportSettings,
        FiftyOneConfig,
        TransformConfig,
        TransformSnapshot,
    ],
)
def test_public_pydantic_fields_keep_documentation_at_the_definition(model: Any) -> None:
    for name, info in model.model_fields.items():
        assert info.description, (model.__name__, name)
        assert info.examples, (model.__name__, name)
        # An inherited field is documented where it is defined.
        owner = next(base for base in model.__mro__ if name in vars(base).get("__annotations__", {}))
        assert info.json_schema_extra["source"] == f"{owner.__module__}.{owner.__name__}.{name}"
        assert info.json_schema_extra["classification"] in {"input", "generated"}
