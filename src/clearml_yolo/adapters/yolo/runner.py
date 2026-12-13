"""Ultralytics implementation of the workflow model port."""

from collections.abc import Callable
from pathlib import Path
from typing import Any

from clearml_yolo.adapters.yolo import config as yolo_config
from clearml_yolo.adapters.yolo import inference, reinfer
from clearml_yolo.application.contracts import ModelRef, PreparedDataset, TrainResult


class UltralyticsRunner:
    def __init__(self, train: Callable[[object, str | Path, dict[str, Any], PreparedDataset], TrainResult]) -> None:
        self._train = train

    @staticmethod
    def bind_reference(weights: Path, reference: ModelRef) -> None:
        del weights
        if reference.backend not in {None, "ultralytics"}:
            raise ValueError("A native detector reference requires the detector dispatcher")

    execution_settings = staticmethod(yolo_config.execution_settings)
    predict_on_images = staticmethod(inference.predict_on_images)
    prediction_settings = staticmethod(yolo_config.prediction_settings)
    reinfer_split = staticmethod(reinfer.reinfer_split)
    requested_settings = staticmethod(yolo_config.requested_settings)
    resolution_of = staticmethod(inference.resolution_of)
    stage_settings = staticmethod(yolo_config.stage_settings)
    trained_imgsz = staticmethod(inference.trained_imgsz)
    write_native_yaml = staticmethod(yolo_config.write_native_yaml)

    def train(
        self,
        task: object,
        architecture: str | Path,
        settings: dict[str, Any],
        prepared: PreparedDataset,
    ) -> TrainResult:
        return self._train(task, architecture, settings, prepared)
