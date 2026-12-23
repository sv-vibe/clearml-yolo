"""Pure validated dataset records and recoverable training-box policy."""

from collections.abc import Mapping
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

from detection_dataset_contract import PublishedDataset
from detection_dataset_contract.columns import Split as DatasetSplit
from detection_dataset_contract.training import parse_box
from pydantic import BaseModel

Split = DatasetSplit


@dataclass(frozen=True)
class CapturedGroundTruth:
    """One validated byte snapshot plus the source for diagnostics and provenance."""

    path: Path
    table: PublishedDataset = field(repr=False)
    source_stamp: tuple[int, int, int] = field(repr=False)
    managed_dataset_id: str | None = None
    managed_parent_id: str | None = None

    def __fspath__(self) -> str:
        return str(self.path)


type GroundTruthSource = str | Path | CapturedGroundTruth


class Box(BaseModel):
    label: str
    x1: float
    y1: float
    x2: float
    y2: float


class ImageRecord(BaseModel):
    name: str
    path: Path
    width: int
    height: int
    split: Split
    boxes: list[Box]


class InvalidBox(BaseModel):
    row: int
    image_name: str
    reason: str


class ValidatedDataset(BaseModel):
    source: Path
    input_sha256: str
    images: list[ImageRecord]
    names: dict[int, str]
    errors: list[InvalidBox]
    input_boxes: int


def validate_training_box(
    label: str, coordinates: tuple[str, str, str, str], width: int, height: int
) -> tuple[Box | None, str | None]:
    try:
        x1, y1, x2, y2 = parse_box(label, coordinates, size=(width, height))
    except ValueError as error:
        return None, str(error)
    return Box(label=label, x1=x1, y1=y1, x2=x2, y2=y2), None


def csv_dataset_policy(
    settings: Mapping[str, Any], data: Path | None = None
) -> tuple[dict[str, Any], dict[str, dict[str, Any]]]:
    """Return native settings with the values CSV ground truth owns, and each changed value."""
    if settings.get("task") not in {None, "detect"}:
        raise ValueError("CSV ground-truth training supports task=detect only")
    owned: dict[str, Any] = {"task": "detect", "classes": None}
    if data is not None:
        if settings.get("resume"):
            raise ValueError("resume is unsupported with ground_truth; use model weights to fine-tune")
        owned.update(
            data=str(data),
            single_cls=False,
            fraction=1.0,
            cls_remap=False,
            split="val",
        )
    overrides = {
        key: {"requested": settings.get(key), "effective": value}
        for key, value in owned.items()
        if key not in settings or settings[key] != value
    }
    return dict(settings) | owned, overrides
