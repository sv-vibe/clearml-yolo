"""Removed settings fail with one migration message; the optimizer list matches Ultralytics."""

import ast
import re
from importlib.metadata import distribution
from pathlib import Path
from typing import Any

import pytest
from pydantic import ValidationError

from clearml_yolo.adapters.yolo.config import (
    OPTIMIZERS,
    PREDICT_KEYS,
    TRAIN_KEYS,
    execution_settings,
    native_defaults,
    prediction_defaults,
    stage_settings,
    validate_group_keys,
)
from clearml_yolo.application.use_cases.compare import fixed_evaluation_config
from clearml_yolo.core.evaluation.models import COHEN_KAPPA_METHODOLOGY, EvaluationConfig, FixedEvaluationConfig
from clearml_yolo.core.removed_settings import removed_settings_message
from clearml_yolo.entrypoints.hydra.validation import reject_removed_overrides


def test_migration_message_names_the_settings_in_order_and_says_what_to_delete() -> None:
    assert removed_settings_message(["evaluation.skip_cohen_kappa", "evaluation.backend"]) == (
        "Removed settings: evaluation.backend, evaluation.skip_cohen_kappa. "
        "They had no effect and are no longer accepted. "
        "Delete them from CLI overrides and saved YAML; recreate a cloned ClearML task or a queued job "
        "that carries them from a configuration without them."
    )


@pytest.mark.parametrize(
    ("values", "named"),
    [
        ({"backend": None}, "evaluation.backend."),
        ({"skip_cohen_kappa": True}, "evaluation.skip_cohen_kappa."),
        ({"skip_cohen_kappa": True, "backend": None}, "evaluation.backend, evaluation.skip_cohen_kappa."),
    ],
)
@pytest.mark.parametrize("schema", [EvaluationConfig, FixedEvaluationConfig])
def test_evaluation_rejects_removed_keys_at_their_former_defaults(
    schema: type[FixedEvaluationConfig], values: dict[str, Any], named: str
) -> None:
    with pytest.raises(ValidationError, match=re.escape(f"Removed settings: {named}")):
        schema.model_validate(values)


def test_removed_key_message_names_the_group_it_was_found_in() -> None:
    with pytest.raises(ValueError, match=re.escape("Removed settings: metrics.evaluation.backend.")):
        EvaluationConfig.reject_removed_keys({"backend": None, "iou_threshold": 0.5}, "metrics.evaluation")
    EvaluationConfig.reject_removed_keys({"iou_threshold": 0.5, "confidence_optimization": "global"})


def test_comparison_schema_has_every_scoring_setting_and_no_calibration_key() -> None:
    assert list(EvaluationConfig.model_fields) == [*FixedEvaluationConfig.model_fields, "confidence_optimization"]
    assert not {"backend", "skip_cohen_kappa"} & set(EvaluationConfig.model_fields)
    with pytest.raises(ValidationError, match=re.escape("Removed settings: evaluation.confidence_optimization.")):
        FixedEvaluationConfig.model_validate({"confidence_optimization": "per_class"})


@pytest.mark.parametrize("value", ["per_class", "global"])
def test_calibration_accepts_both_threshold_modes(value: str) -> None:
    assert EvaluationConfig.model_validate({"confidence_optimization": value}).confidence_optimization == value


@pytest.mark.parametrize("value", ["bogus", "GLOBAL", None, 1])
def test_calibration_rejects_any_other_threshold_mode(value: object) -> None:
    with pytest.raises(ValidationError, match="confidence_optimization"):
        EvaluationConfig.model_validate({"confidence_optimization": value})


def test_unknown_evaluation_key_is_still_an_extra_input() -> None:
    with pytest.raises(ValidationError, match="Extra inputs are not permitted"):
        EvaluationConfig.model_validate({"bogus": 1})


def test_methodology_carries_the_constant_kappa_entry() -> None:
    assert COHEN_KAPPA_METHODOLOGY == {"skip_cohen_kappa": True}
    config = EvaluationConfig(iou_threshold=0.3, confidence_optimization="global")
    assert config.methodology() == config.model_dump(mode="json") | {"skip_cohen_kappa": True}
    assert "skip_cohen_kappa" not in config.model_dump()
    assert FixedEvaluationConfig().methodology()["skip_cohen_kappa"] is True


def test_comparison_keeps_only_the_scoring_settings_of_a_calibration_record() -> None:
    settled = fixed_evaluation_config(EvaluationConfig(iou_threshold=0.3, confidence_optimization="global"))
    assert type(settled) is FixedEvaluationConfig
    assert settled == FixedEvaluationConfig(iou_threshold=0.3)
    assert "confidence_optimization" not in settled.model_dump()


def test_comparison_validates_a_mapping_and_defaults_a_missing_group() -> None:
    assert fixed_evaluation_config({"iou_threshold": 0.3}) == FixedEvaluationConfig(iou_threshold=0.3)
    assert fixed_evaluation_config(None) == FixedEvaluationConfig()
    with pytest.raises(ValidationError, match=re.escape("Removed settings: evaluation.confidence_optimization.")):
        fixed_evaluation_config({"confidence_optimization": "global"})


@pytest.mark.parametrize(
    ("stage", "key", "path"),
    [
        ("train", "save_dir", "ultralytics.save_dir"),
        ("predict", "save_dir", "ultralytics_predict.save_dir"),
        ("predict", "verbose", "ultralytics_predict.verbose"),
    ],
)
def test_native_groups_reject_removed_keys(stage: Any, key: str, path: str) -> None:
    defaults = stage_settings(native_defaults(), "train") if stage == "train" else prediction_defaults(inherit=False)
    message = re.escape(f"Removed settings: {path}.")
    with pytest.raises(ValueError, match=message):
        validate_group_keys(defaults | {key: None}, stage)
    with pytest.raises(ValueError, match=message):
        execution_settings(defaults | {key: None}, stage)


def test_removed_keys_of_a_group_are_named_together() -> None:
    with pytest.raises(ValueError, match=re.escape("ultralytics_predict.save_dir, ultralytics_predict.verbose.")):
        validate_group_keys({"verbose": False, "save_dir": "x"}, "predict")


def test_training_keeps_its_verbose_key_and_prediction_has_none() -> None:
    assert "verbose" in TRAIN_KEYS
    assert "verbose" not in PREDICT_KEYS
    assert "verbose" not in prediction_defaults()
    assert "verbose" not in prediction_defaults(inherit=False)
    train = stage_settings(native_defaults(), "train")
    validate_group_keys(train, "train")
    assert execution_settings(train | {"verbose": False}, "train")["verbose"] is False


def test_effective_native_arguments_still_project_without_their_runtime_keys() -> None:
    effective = native_defaults() | {"save_dir": "runs/predict", "verbose": False, "mode": "predict"}
    projected = stage_settings(effective, "predict")
    assert "save_dir" not in projected
    assert "verbose" not in projected


def _installed_optimizers() -> set[str]:
    """Read the names the installed trainer resolves, without importing the model runtime."""
    source = Path(str(distribution("ultralytics").locate_file("ultralytics/engine/trainer.py"))).read_text("utf-8")
    function = next(
        node
        for node in ast.walk(ast.parse(source))
        if isinstance(node, ast.FunctionDef) and node.name == "build_optimizer"
    )
    assignment = next(
        node
        for node in ast.walk(function)
        if isinstance(node, ast.Assign)
        and any(isinstance(target, ast.Name) and target.id == "optimizers" for target in node.targets)
    )
    names: set[str] = ast.literal_eval(assignment.value)
    return names


def test_optimizer_list_equals_the_installed_trainers() -> None:
    assert _installed_optimizers() == OPTIMIZERS
    assert native_defaults()["optimizer"] in OPTIMIZERS


@pytest.mark.parametrize("name", [*sorted(OPTIMIZERS), "sgd", "ADAMW", "Auto", "rmsprop"])
def test_optimizer_names_the_trainer_resolves_are_accepted(name: str) -> None:
    settings = stage_settings(native_defaults(), "train") | {"mode": "train", "optimizer": name}
    assert execution_settings(settings, "train")["optimizer"] == name


@pytest.mark.parametrize("name", ["Lion", "", "SGD ", "Adam,SGD"])
def test_unknown_optimizer_name_fails_with_the_list(name: str) -> None:
    settings = stage_settings(native_defaults(), "train") | {"mode": "train", "optimizer": name}
    expected = "ultralytics.optimizer must be one of Adam, AdamW, Adamax, MuSGD, NAdam, RAdam, RMSprop, SGD, auto"
    with pytest.raises(ValueError, match=f"^{re.escape(expected)}$"):
        execution_settings(settings, "train")


@pytest.mark.parametrize(
    ("name", "override", "path"),
    [
        ("metrics", "evaluation.backend=null", "evaluation.backend"),
        ("val", "+evaluation.skip_cohen_kappa=true", "evaluation.skip_cohen_kappa"),
        ("compare", "~evaluation.confidence_optimization", "evaluation.confidence_optimization"),
        ("pipeline", "metrics.evaluation.backend=x", "metrics.evaluation.backend"),
        ("pipeline", "metrics.evaluation.skip_cohen_kappa=false", "metrics.evaluation.skip_cohen_kappa"),
        ("predict", "ultralytics_predict.verbose=true", "ultralytics_predict.verbose"),
        ("train", "+ultralytics.save_dir=out", "ultralytics.save_dir"),
        ("predict", "ultralytics_predict.save_dir=out", "ultralytics_predict.save_dir"),
    ],
)
def test_override_of_a_removed_setting_gets_the_migration_message(name: str, override: str, path: str) -> None:
    with pytest.raises(ValueError, match=re.escape(f"Removed settings: {path}.")):
        reject_removed_overrides(["ground_truth=truth.csv", override], name)


@pytest.mark.parametrize(
    ("name", "override"),
    [
        ("metrics", "evaluation.confidence_optimization=global"),
        ("pipeline", "metrics.evaluation.confidence_optimization=global"),
        ("pipeline", "evaluation.backend=null"),
        ("metrics", "metrics.evaluation.backend=null"),
        ("train", "ultralytics.verbose=false"),
        ("train", "ultralytics.optimizer=SGD"),
        ("compare", "evaluation.iou_threshold=0.6"),
    ],
)
def test_other_overrides_are_left_to_hydra(name: str, override: str) -> None:
    reject_removed_overrides([override], name)
