"""Command declarations projected onto permissive Hydra configurations.

The named dataclasses own defaults. They deliberately use Any:
Hydra historically allowed composition before runtime request validation. Registering
strict dataclass annotations would change existing YAML and replay compatibility.
"""

from dataclasses import dataclass, field, fields
from typing import Any

from hydra_zen import builds, make_config
from omegaconf import MISSING

from clearml_yolo.adapters.yolo.config import native_defaults, prediction_defaults, stage_settings
from clearml_yolo.application.contracts import ClearMLConfig, ModelRef
from clearml_yolo.core.evaluation.models import EvaluationConfig, FixedEvaluationConfig
from clearml_yolo.core.export_requests import ExportSettings
from clearml_yolo.core.publication import FiftyOneConfig
from clearml_yolo.entrypoints.hydra.transforms import profile_values


@dataclass
class CommandDeclaration:
    """Common marker for reflective compatibility projection, without validation."""


def _values(declaration: type[CommandDeclaration]) -> dict[str, Any]:
    instance = declaration()
    # Dataclass reflection intentionally preserves every declared field and its order.
    return {item.name: getattr(instance, item.name) for item in fields(instance)}


@dataclass
class PipelineMetricsConfig(CommandDeclaration):
    evaluation: Any = field(
        default_factory=lambda: builds(EvaluationConfig, populate_full_signature=True),
    )
    calibration_split: Any = "val"


@dataclass
class PipelineCompareConfig(CommandDeclaration):
    baseline_model: Any = field(
        default_factory=lambda: builds(ModelRef, populate_full_signature=True),
    )
    q: Any = 0.05
    bootstrap_iterations: Any = 10000
    seed: Any = 0


@dataclass
class PipelineReportConfig(CommandDeclaration):
    report_config_path: Any = None


@dataclass
class ComparisonInferenceConfig(CommandDeclaration):
    reuse_existing: Any = field(
        default=True,
    )
    image_name: Any = field(
        default="name",
    )


@dataclass
class ExportConfig(CommandDeclaration):
    model: Any = field(
        default_factory=dict,
    )
    export: Any = field(
        default_factory=lambda: ExportSettings().model_dump(mode="json"),
    )
    weights: Any = None
    ground_truth: Any = None
    output_dir: Any = None
    clearml: Any = field(
        default_factory=lambda: builds(ClearMLConfig, populate_full_signature=True),
    )


@dataclass
class TrainConfig(CommandDeclaration):
    model: Any = field(
        default_factory=dict,
    )
    ultralytics: Any = field(
        default_factory=lambda: stage_settings(native_defaults(), "train"),
    )
    ultralytics_predict: Any = field(
        default_factory=prediction_defaults,
    )
    transforms: Any = field(
        default_factory=lambda: profile_values("default"),
    )
    clearml: Any = field(
        default_factory=lambda: builds(ClearMLConfig, populate_full_signature=True),
    )
    ground_truth: Any = field(
        default_factory=lambda: MISSING,
    )
    dataset_format: Any = "${cy_dataset_format:${model.backend}}"
    dataset_cache_dir: Any = None
    required_splits: Any = None


@dataclass
class PredictConfig(CommandDeclaration):
    model: Any = field(
        default_factory=dict,
    )
    ultralytics: Any = field(
        default_factory=lambda: stage_settings(native_defaults(), "train"),
    )
    ultralytics_predict: Any = field(
        default_factory=prediction_defaults,
    )
    weights: Any = None
    model_label: Any = None
    ground_truth: Any = field(
        default_factory=lambda: MISSING,
    )
    output: Any = None
    splits: Any = None
    image_name: Any = "name"
    clearml: Any = field(
        default_factory=lambda: builds(ClearMLConfig, populate_full_signature=True),
    )
    fiftyone: Any = field(
        default_factory=lambda: builds(FiftyOneConfig, populate_full_signature=True),
    )


@dataclass
class ValConfig(CommandDeclaration):
    model: Any = field(
        default_factory=dict,
    )
    ultralytics: Any = field(
        default_factory=lambda: stage_settings(native_defaults(), "train"),
    )
    ultralytics_predict: Any = field(
        default_factory=prediction_defaults,
    )
    weights: Any = None
    model_label: Any = None
    ground_truth: Any = field(
        default_factory=lambda: MISSING,
    )
    output_dir: Any = None
    splits: Any = field(
        default_factory=lambda: ["train", "val", "test"],
    )
    evaluation: Any = field(
        default_factory=lambda: builds(EvaluationConfig, populate_full_signature=True),
    )
    clearml: Any = field(
        default_factory=lambda: builds(ClearMLConfig, populate_full_signature=True),
    )


@dataclass
class MetricsConfig(CommandDeclaration):
    predictions: Any = field(
        default_factory=lambda: MISSING,
    )
    model_label: Any = None
    ground_truth: Any = field(
        default_factory=lambda: MISSING,
    )
    output_dir: Any = None
    splits: Any = field(
        default_factory=lambda: ["train", "val", "test"],
    )
    calibration_split: Any = "val"
    evaluation: Any = field(
        default_factory=lambda: builds(EvaluationConfig, populate_full_signature=True),
    )
    clearml: Any = field(
        default_factory=lambda: builds(ClearMLConfig, populate_full_signature=True),
    )
    fiftyone: Any = field(
        default_factory=lambda: builds(FiftyOneConfig, populate_full_signature=True),
    )


@dataclass
class ReportConfig(CommandDeclaration):
    comparison_dir: Any = field(
        default_factory=lambda: MISSING,
    )
    baseline_label: Any = None
    candidate_label: Any = None
    output_dir: Any = None
    report_config_path: Any = None
    clearml: Any = field(
        default_factory=lambda: builds(ClearMLConfig, populate_full_signature=True),
    )


@dataclass
class CompareConfig(CommandDeclaration):
    baseline_model: Any = field(
        default_factory=lambda: builds(ModelRef, populate_full_signature=True),
    )
    candidate_model: Any = field(
        default_factory=lambda: builds(ModelRef, populate_full_signature=True),
    )
    ground_truth: Any = field(
        default_factory=lambda: MISSING,
    )
    output_dir: Any = None
    split: Any = "test"
    model: Any = field(
        default_factory=dict,
    )
    ultralytics: Any = field(
        default_factory=lambda: stage_settings(native_defaults(), "train"),
    )
    ultralytics_predict: Any = field(
        default_factory=prediction_defaults,
    )
    inference: Any = field(
        default_factory=lambda: _values(ComparisonInferenceConfig),
    )
    q: Any = 0.05
    bootstrap_iterations: Any = 10000
    seed: Any = 0
    evaluation: Any = field(
        default_factory=lambda: builds(FixedEvaluationConfig, populate_full_signature=True),
    )
    clearml: Any = field(
        default_factory=lambda: builds(ClearMLConfig, populate_full_signature=True),
    )


@dataclass
class GroundTruthConfig(CommandDeclaration):
    data_yaml: Any = field(
        default_factory=lambda: MISSING,
    )
    output: Any = None
    test_fraction: Any = 0.5
    seed: Any = 0
    clearml: Any = field(
        default_factory=lambda: builds(ClearMLConfig, populate_full_signature=True),
    )


@dataclass
class PipelineConfig(CommandDeclaration):
    model: Any = field(
        default_factory=dict,
    )
    ultralytics: Any = field(
        default_factory=lambda: stage_settings(native_defaults(), "train"),
    )
    ultralytics_predict: Any = field(
        default_factory=prediction_defaults,
    )
    transforms: Any = field(
        default_factory=lambda: profile_values("default"),
    )
    metrics: Any = field(
        default_factory=lambda: make_config(**_values(PipelineMetricsConfig)),
    )
    compare: Any = field(
        default_factory=lambda: make_config(**_values(PipelineCompareConfig)),
    )
    report: Any = field(
        default_factory=lambda: make_config(**_values(PipelineReportConfig)),
    )
    clearml: Any = field(
        default_factory=lambda: builds(ClearMLConfig, populate_full_signature=True),
    )
    ground_truth: Any = field(
        default_factory=lambda: MISSING,
    )
    splits: Any = field(
        default_factory=lambda: ["train", "val", "test"],
    )
    dataset_format: Any = "${cy_dataset_format:${model.backend}}"
    dataset_cache_dir: Any = None
    weights: Any = None
    model_label: Any = None
    run_id: Any = None
    run_dir: Any = None
    skip_train: Any = False
    skip_predict: Any = False
    skip_metrics: Any = False
    skip_report: Any = False
    skip_compare: Any = False
    fiftyone: Any = field(
        default_factory=lambda: builds(FiftyOneConfig, populate_full_signature=True),
    )


COMMAND_DECLARATIONS: dict[str, type[CommandDeclaration]] = {
    "export": ExportConfig,
    "train": TrainConfig,
    "predict": PredictConfig,
    "val": ValConfig,
    "metrics": MetricsConfig,
    "report": ReportConfig,
    "compare": CompareConfig,
    "ground_truth": GroundTruthConfig,
    "pipeline": PipelineConfig,
}


def command_values(name: str) -> dict[str, Any]:
    """Return fresh legacy-compatible defaults without narrowing Hydra input types."""
    values = _values(COMMAND_DECLARATIONS[name])
    # The selected model group owns the recipe, including both YOLO settings groups.
    return {k: v for k, v in values.items() if k not in {"model", "ultralytics", "ultralytics_predict"}}
