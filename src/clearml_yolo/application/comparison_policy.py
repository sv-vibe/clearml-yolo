"""Comparison decisions independent of task, file and model resolution."""

from collections.abc import Callable
from typing import Any

from clearml_yolo.application.contracts import InferenceConfig, ModelRef
from clearml_yolo.core.evaluation.models import FixedEvaluationConfig
from clearml_yolo.core.models import CheckpointMetadata


def is_automatic_baseline(model: ModelRef) -> bool:
    """Whether the conventional latest ``prod`` lookup may be absent."""
    return (
        model.source == "clearml"
        and model.task_id is None
        and (model.project_name is None)
        and (model.task_name is None)
        and (model.weights is None)
        and (model.tags == ["prod"])
    )


def raw_metadata(model: ModelRef) -> CheckpointMetadata | None:
    if model.backend in {None, "ultralytics"} or any(
        value is None for value in (model.preset, model.class_names, model.preprocessing)
    ):
        return None
    return CheckpointMetadata.model_validate(
        model.model_dump(include={"backend", "preset", "class_names", "preprocessing"})
    )


def reject_owned_prediction_overrides(ultralytics_predict: dict[str, Any] | None) -> None:
    """Reject prediction routes and models that comparison selects itself."""
    conflicts = {key for key in ("model", "project", "name") if (ultralytics_predict or {}).get(key) is not None}
    if conflicts:
        raise ValueError(
            f"Prediction {sorted(conflicts)} are owned by comparison; use baseline_model/candidate_model and output_dir"
        )


def comparison_inference(
    inference: dict[str, Any],
    ultralytics_predict: dict[str, Any] | None,
    normalize: Callable[[dict[str, Any]], dict[str, Any]],
) -> InferenceConfig:
    """Validate paired inference with the selected model's native settings."""
    reject_owned_prediction_overrides(ultralytics_predict)
    unknown = set(inference) - {"reuse_existing", "image_name"}
    if unknown:
        raise ValueError(f"Unsupported inference settings: {sorted(unknown)}")
    settings = normalize(ultralytics_predict or {})
    fields = {key: settings[key] for key in ("conf", "iou", "imgsz", "batch", "device") if key in settings}
    owned = {
        "model",
        "backend",
        "preset",
        "source",
        "stream",
        "project",
        "name",
        "save_dir",
        "mode",
        "task",
    }
    extras = {key: value for key, value in settings.items() if key not in {*fields, *owned}}
    return InferenceConfig(**inference, **fields, ultralytics=extras)


def fixed_evaluation_config(evaluation: FixedEvaluationConfig | dict[str, Any] | None) -> FixedEvaluationConfig:
    """Keep the settings comparison applies; the thresholds come from the models, not calibration."""
    if isinstance(evaluation, FixedEvaluationConfig):
        # The pipeline passes its metrics settings, which also carry the calibration key.
        evaluation = evaluation.model_dump(include=set(FixedEvaluationConfig.model_fields))
    return FixedEvaluationConfig.model_validate(evaluation or {})
