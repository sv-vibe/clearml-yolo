"""Pure class vocabulary, threshold and split-membership rules."""

import math
from collections.abc import Iterable, Mapping

import pandas as pd
from detection_dataset_contract.evaluation import validate_prediction_membership, validate_split_membership

__all__ = [
    "classes_from_ground_truth",
    "validate_evaluation_image_name",
    "validate_prediction_identity",
    "validate_report_classes",
    "validate_split_membership",
    "validate_thresholds",
]


def validate_report_classes(classes: Iterable[str]) -> None:
    """Reject dataset labels that collide with the native FiftyOne report aggregates."""
    for name in classes:
        if name in {"micro avg", "macro avg", "weighted avg"}:
            raise ValueError(
                f"Class {name!r} is reserved for an evaluation aggregate. Rename the class before evaluation."
            )


def validate_thresholds(thresholds: Mapping[str, float | int], required_classes: list[str]) -> dict[str, float]:
    """Return exact numeric thresholds after validating every required class."""
    missing = sorted(set(required_classes) - set(thresholds))
    if missing:
        raise ValueError(f"Confidence thresholds are missing required class(es): {missing}")

    normalized = {str(name): float(value) for name, value in thresholds.items()}
    nonfinite = sorted(name for name, value in normalized.items() if not math.isfinite(value))
    if nonfinite:
        raise ValueError(f"Confidence thresholds must be finite for class(es): {nonfinite}")
    outside = sorted(name for name, value in normalized.items() if not 0.0 <= value <= 1.0)
    if outside:
        raise ValueError(f"Confidence thresholds must be within [0, 1] for class(es): {outside}")
    return normalized


def classes_from_ground_truth(ground_truth: pd.DataFrame) -> list[str]:
    """Return the real class vocabulary, excluding empty-image placeholders."""
    if "instance_label" not in ground_truth.columns:
        raise ValueError("Ground truth is missing the 'instance_label' column")
    return sorted({str(value) for value in ground_truth["instance_label"].dropna().unique()})


def validate_evaluation_image_name(image_name: str | None) -> None:
    """Evaluation joins canonical basenames; alternative modes are raw exports only."""
    if image_name not in (None, "name"):
        raise ValueError(
            "Comparison and evaluation require image_name='name'; "
            f"{image_name!r} is supported only for raw prediction export"
        )


def validate_prediction_identity(
    ground_truth: pd.DataFrame,
    predictions: pd.DataFrame,
    *other_predictions: pd.DataFrame,
    image_name: str | None = None,
) -> None:
    """Reject unmatched identities before filtering can silently discard predictions."""
    validate_evaluation_image_name(image_name)
    validate_prediction_membership(ground_truth, predictions, *other_predictions)
