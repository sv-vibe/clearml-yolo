"""Select native operations without loading an unselected detector family."""

from collections.abc import Callable, Sequence
from pathlib import Path
from typing import Protocol

import pandas as pd

from clearml_yolo.application.contracts import PreparedDataset
from clearml_yolo.application.training_workers import BatchProbeRequest, ProbeRankResult
from clearml_yolo.core.models import BackendTrainResult, CheckpointMetadata, ModelConfig, PredictSettings
from clearml_yolo.core.transforms import TransformConfig


class NativeBackend(Protocol):
    def train(
        self,
        config: ModelConfig,
        prepared: PreparedDataset,
        output: Path,
        report: Callable[[str, float, int], None],
        *,
        transforms: TransformConfig | None = None,
    ) -> BackendTrainResult: ...

    def predict(
        self,
        config: ModelConfig,
        descriptor: CheckpointMetadata,
        weights: Path,
        image_paths: Sequence[str],
        settings: PredictSettings,
    ) -> pd.DataFrame: ...

    def probe(self, request: BatchProbeRequest) -> ProbeRankResult: ...


def native_backend(name: str) -> NativeBackend:
    """Resolve a checkpoint or worker request independently of the active recipe."""
    if name == "deimv2":
        from clearml_yolo.adapters.deim import backend as deim

        return deim
    if name == "rfdetr":
        from clearml_yolo.adapters.rfdetr import backend as rfdetr

        return rfdetr
    if name == "fasterrcnn":
        from clearml_yolo.adapters.fasterrcnn import backend as fasterrcnn

        return fasterrcnn
    if name == "fcos":
        from clearml_yolo.adapters.fcos import backend as fcos

        return fcos
    if name == "mmdet":
        from clearml_yolo.adapters.mmdet import backend as mmdet

        return mmdet
    raise ValueError(f"Unsupported described detector: {name}")
