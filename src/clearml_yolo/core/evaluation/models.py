"""Project-owned evaluation contracts shared by computation and reporting."""

from collections.abc import Mapping
from dataclasses import dataclass
from pathlib import Path
from typing import ClassVar, Final, Literal

import pandas as pd
from pydantic import BaseModel, ConfigDict, Field, JsonValue, model_validator

from clearml_yolo.core.evaluation.payload import EvaluationPayload
from clearml_yolo.core.evaluation.schema import ConfusionMatrixPayload, PRCurve
from clearml_yolo.core.identity import ModelIdentity
from clearml_yolo.core.removed_settings import removed_settings_message


class FixedEvaluationConfig(BaseModel):
    """Settings of scoring at known thresholds; the ``evaluation`` schema of cy-compare."""

    model_config = ConfigDict(extra="forbid")

    removed_keys: ClassVar[frozenset[str]] = frozenset({"backend", "skip_cohen_kappa", "confidence_optimization"})

    @classmethod
    def reject_removed_keys(cls, values: Mapping[str, object], group: str = "evaluation") -> None:
        """Fail with the migration message when a saved configuration carries a removed key."""
        removed = cls.removed_keys.intersection(str(key) for key in values)
        if removed:
            raise ValueError(removed_settings_message(f"{group}.{key}" for key in removed))

    @model_validator(mode="before")
    @classmethod
    def _reject_removed_input(cls, values: object) -> object:
        if isinstance(values, Mapping):
            cls.reject_removed_keys(values)
        return values

    def methodology(self) -> dict[str, JsonValue]:
        """Return the settings and the constant entries published with every methodology."""
        return self.model_dump(mode="json") | COHEN_KAPPA_METHODOLOGY

    iou_threshold: float = Field(
        default=0.5,
        ge=0,
        le=1,
        allow_inf_nan=False,
        description="Минимальный IoU совпадения разметки и предсказания, от 0 до 1 включительно.",
        examples=[0.5],
        json_schema_extra={
            "shapes": "float",
            "applicability": "FixedEvaluationConfig",
            "source": "clearml_yolo.core.evaluation.models.FixedEvaluationConfig.iou_threshold",
            "classification": "input",
        },
    )
    matching_strategy: Literal["greedy", "hungarian", "iou_prior"] = Field(
        default="iou_prior",
        description="Стратегия сопоставления детекций: greedy, hungarian либо iou_prior.",
        examples=["iou_prior"],
        json_schema_extra={
            "shapes": "Literal['greedy', 'hungarian', 'iou_prior']",
            "applicability": "FixedEvaluationConfig",
            "source": "clearml_yolo.core.evaluation.models.FixedEvaluationConfig.matching_strategy",
            "classification": "input",
        },
    )
    ap_method: Literal["interp", "continuous"] = Field(
        default="interp",
        description=("Метод расчёта AP: интерполированная кривая interp либо непрерывный continuous."),
        examples=["interp"],
        json_schema_extra={
            "shapes": "Literal['interp', 'continuous']",
            "applicability": "FixedEvaluationConfig",
            "source": "clearml_yolo.core.evaluation.models.FixedEvaluationConfig.ap_method",
            "classification": "input",
        },
    )
    preprocess: bool = Field(
        default=False,
        description="Удалять дубликаты рамок разметки перед сопоставлением; на предсказания не влияет.",
        examples=[False],
        json_schema_extra={
            "shapes": "bool",
            "applicability": "FixedEvaluationConfig",
            "source": "clearml_yolo.core.evaluation.models.FixedEvaluationConfig.preprocess",
            "classification": "input",
        },
    )
    preprocess_preds_conf_threshold: float | None = Field(
        default=None,
        description=(
            "Порог уверенности предварительной фильтрации предсказаний; null отключает фильтр. "
            "Действует при любом значении preprocess."
        ),
        examples=[0.001],
        json_schema_extra={
            "shapes": "float | None",
            "applicability": "FixedEvaluationConfig",
            "source": ("clearml_yolo.core.evaluation.models.FixedEvaluationConfig.preprocess_preds_conf_threshold"),
            "classification": "input",
        },
    )
    preprocess_preds_nms_containment_threshold: float | None = Field(
        default=None,
        description=(
            "Порог вложенности для предварительного NMS внутри класса; null отключает. "
            "Действует при любом значении preprocess."
        ),
        examples=[0.9],
        json_schema_extra={
            "shapes": "float | None",
            "applicability": "FixedEvaluationConfig",
            "source": (
                "clearml_yolo.core.evaluation.models.FixedEvaluationConfig.preprocess_preds_nms_containment_threshold"
            ),
            "classification": "input",
        },
    )
    preprocess_preds_nms_iou_threshold: float | None = Field(
        default=None,
        description=(
            "Порог IoU для предварительного NMS между классами; null отключает. "
            "Действует при любом значении preprocess."
        ),
        examples=[0.7],
        json_schema_extra={
            "shapes": "float | None",
            "applicability": "FixedEvaluationConfig",
            "source": ("clearml_yolo.core.evaluation.models.FixedEvaluationConfig.preprocess_preds_nms_iou_threshold"),
            "classification": "input",
        },
    )


class EvaluationConfig(FixedEvaluationConfig):
    """Settings applied identically during calibration and fixed scoring."""

    # cy-compare takes its thresholds from the models, so only this schema has the calibration key.
    removed_keys: ClassVar[frozenset[str]] = frozenset({"backend", "skip_cohen_kappa"})

    confidence_optimization: Literal["per_class", "global"] = Field(
        default="per_class",
        description=("Подбор порогов на val: per_class отдельно для каждого класса либо global для всех."),
        examples=["per_class"],
        json_schema_extra={
            "shapes": "Literal['per_class', 'global']",
            "applicability": "EvaluationConfig",
            "source": ("clearml_yolo.core.evaluation.models.EvaluationConfig.confidence_optimization"),
            "classification": "input",
        },
    )


# Cohen's kappa is never computed. The constant entry keeps the name published payloads carry.
COHEN_KAPPA_METHODOLOGY: Final[dict[str, JsonValue]] = {"skip_cohen_kappa": True}


@dataclass(frozen=True)
class PreparationExclusions:
    ground_truth: dict[str, str]
    predictions: dict[str, str]


@dataclass(frozen=True)
class EvaluationFrames:
    """Full populations shared by calibration, fixed scoring and dashboard rendering."""

    ground_truth: pd.DataFrame
    ap_predictions: pd.DataFrame
    predictions: pd.DataFrame
    exclusions: PreparationExclusions | None = None


class DetectionMetrics(BaseModel):
    """Exact backend-produced metric values crossing the evaluation boundary."""

    model_config = ConfigDict(extra="forbid", frozen=True)

    counts_observed: bool
    tp: float
    fp: float
    fn: float
    confidence: float
    ap50: float
    ap75: float
    ap50_95: float
    cohen_kappa: float
    precision: float
    recall: float
    f1_score: float
    perebrak: float
    nedobrak: float
    precision_ci_lower: float
    precision_ci_upper: float
    recall_ci_lower: float
    recall_ci_upper: float
    perebrak_ci_lower: float
    perebrak_ci_upper: float
    nedobrak_ci_lower: float
    nedobrak_ci_upper: float


@dataclass(frozen=True)
class MatchResult:
    """Exact project-owned matching value; -1 denotes an absent box."""

    type: str
    gt_index: int
    pred_index: int
    gt_label: str
    pred_label: str
    confidence: float
    iou: float | None


class ClassCounts(BaseModel):
    """TP/FP/FN for one class at one fixed threshold."""

    tp: int = 0
    fp: int = 0
    fn: int = 0


@dataclass(frozen=True)
class SplitOutcome:
    """Everything one model's run over one split yields at its frozen thresholds.

    ``counts`` holds one entry per requested class, zeroed when the class is absent
    from the split. ``gt_status`` has one row per scored ground-truth box
    (``gt_index``, ``image_name``, ``instance_label``, ``detected``) and
    ``pred_status`` one row per prediction that survives thresholding
    (``pred_index``, ``image_name``, ``instance_label``, ``is_tp``). Both index
    columns are label indices into the source frames, so per-image and per-instance
    drill-downs join straight back.
    """

    counts: dict[str, ClassCounts]
    gt_status: pd.DataFrame
    pred_status: pd.DataFrame


@dataclass(frozen=True)
class ComputedEvaluation:
    """Evaluation values with no report generation or publication effects."""

    split: str
    image_names: list[str]
    thresholds: dict[str, float]
    metrics: dict[str, DetectionMetrics]
    outcome: SplitOutcome
    ground_truth: pd.DataFrame
    gt_matches: pd.DataFrame
    pred_matches: pd.DataFrame
    evaluation_payload: EvaluationPayload
    confusion_matrix: ConfusionMatrixPayload
    pr_curves: list[PRCurve]
    result_rows: pd.DataFrame
    model_identity: ModelIdentity | None = None
    training_counts: dict[str, int] | None = None
    population_counts: dict[str, dict[str, int]] | None = None


@dataclass(frozen=True)
class EvaluationArtifacts:
    """Rendered evaluation dashboards and owned local output paths."""

    dashboard: pd.DataFrame
    dtrk_dashboard: pd.DataFrame
    dashboard_path: Path
    dtrk_dashboard_path: Path
    plot_paths: dict[str, Path]
    confusion_matrix_path: Path


@dataclass(frozen=True)
class EvaluatedSplit:
    """One fixed-threshold evaluation shared by every downstream report."""

    split: str
    image_names: list[str]
    thresholds: dict[str, float]
    metrics: dict[str, DetectionMetrics]
    outcome: SplitOutcome
    dashboard: pd.DataFrame
    dtrk_dashboard: pd.DataFrame
    dashboard_path: Path
    dtrk_dashboard_path: Path
    plot_paths: dict[str, Path]
    confusion_matrix_path: Path
    gt_matches: pd.DataFrame
    pred_matches: pd.DataFrame
    evaluation_payload: EvaluationPayload
    confusion_matrix: ConfusionMatrixPayload
    pr_curves: list[PRCurve]
    result_rows: pd.DataFrame
    model_identity: ModelIdentity | None = None
    population_counts: dict[str, dict[str, int]] | None = None

    @classmethod
    def from_parts(
        cls,
        computed: ComputedEvaluation,
        artifacts: EvaluationArtifacts,
    ) -> "EvaluatedSplit":
        """Join the typed computational result and its rendered report."""
        return cls(
            split=computed.split,
            image_names=computed.image_names,
            thresholds=computed.thresholds,
            metrics=computed.metrics,
            outcome=computed.outcome,
            gt_matches=computed.gt_matches,
            pred_matches=computed.pred_matches,
            evaluation_payload=computed.evaluation_payload,
            confusion_matrix=computed.confusion_matrix,
            pr_curves=computed.pr_curves,
            result_rows=computed.result_rows,
            model_identity=computed.model_identity,
            population_counts=computed.population_counts,
            dashboard=artifacts.dashboard,
            dtrk_dashboard=artifacts.dtrk_dashboard,
            dashboard_path=artifacts.dashboard_path,
            dtrk_dashboard_path=artifacts.dtrk_dashboard_path,
            plot_paths=artifacts.plot_paths,
            confusion_matrix_path=artifacts.confusion_matrix_path,
        )
