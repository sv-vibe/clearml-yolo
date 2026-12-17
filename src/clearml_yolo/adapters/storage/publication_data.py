"""Read immutable CSV snapshots without touching image media on cache hits."""

import hashlib
from pathlib import Path

from detection_dataset_contract import BOX_COLUMNS, ContractError
from detection_dataset_contract.formats import PixelBox, pixel_to_coco
from detection_dataset_contract.identity import ImageOwners
from detection_dataset_contract.tables import decode_csv
from pydantic import BaseModel, Field

from clearml_yolo.adapters.observability.tracing import trace_operation
from clearml_yolo.adapters.storage.file_io import resolved_image_path
from clearml_yolo.adapters.storage.filesystem import file_sha256
from clearml_yolo.core.validation import DataFrameValidationError, ValidationStage, validate_dataframe


class PublicationBox(BaseModel):
    label: str
    box: tuple[float, float, float, float]
    confidence: float | None = None
    index: int


class PublicationImage(BaseModel):
    path: Path
    source_path: str
    split: str
    boxes: list[PublicationBox] = Field(default_factory=list)


class DatasetSnapshot(BaseModel):
    sha256: str
    images: dict[str, PublicationImage]

    @property
    def membership(self) -> dict[str, tuple[str, str]]:
        return {name: (str(image.path), image.split) for name, image in self.images.items()}


@trace_operation("storage.publication.hash")
def file_hash(path: Path) -> str:
    return file_sha256(path)


@trace_operation("storage.publication.csv.read")
def _read_csv(path: Path, stage: ValidationStage, *, content: bytes | None = None) -> list[dict[str, str]]:
    """FiftyOne runs in a separate worker, so validate its own captured bytes once."""
    frame = decode_csv(path.read_bytes() if content is None else content)
    try:
        validate_dataframe(frame, stage)
    except DataFrameValidationError as error:
        # Keep the adapter's diagnostic location and the original source values.
        for finding in error.findings:
            if not isinstance(finding.row, int):
                continue
            index = finding.row
            if finding.column == "confidence":
                raise ValueError(f"Invalid prediction confidence at CSV data row {index}") from error
            if finding.check in {"positive_or_background_geometry", "ordered_prediction_geometry"}:
                row = frame.iloc[index]
                try:
                    box = tuple(float(row[key]) for key in BOX_COLUMNS)
                except ValueError:
                    box = tuple(row[key] for key in BOX_COLUMNS)
                raise ValueError(
                    f"Invalid publication box at CSV data row {index} (zero-based): "
                    f"image_name={row['image_name']!r}, box={box!r}; coordinates must be finite and ordered"
                ) from error
        raise
    return [dict(zip(frame.columns, row, strict=True)) for row in frame.itertuples(index=False, name=None)]


def _box(row: dict[str, str], index: int) -> PublicationBox:
    x1, y1, x2, y2 = (float(row[key]) for key in BOX_COLUMNS)
    confidence = float(row["confidence"]) if row.get("confidence") else None
    return PublicationBox(label=row["instance_label"], box=(x1, y1, x2, y2), confidence=confidence, index=index)


@trace_operation("storage.publication.snapshot")
def read_snapshot(path: Path) -> DatasetSnapshot:
    source = path.expanduser().resolve()
    # Hash precisely the bytes being parsed, even if the producer replaces the file.
    content = source.read_bytes()
    rows = _read_csv(source, ValidationStage.PUBLICATION_GROUND_TRUTH, content=content)
    if not rows:
        raise ValueError("Cannot publish an empty ground-truth CSV")
    images: dict[str, PublicationImage] = {}
    owners = ImageOwners()
    resolved: dict[str, Path] = {}
    for index, row in enumerate(rows):
        name = row["image_name"]
        raw = row["image_path"]
        if raw not in resolved:
            resolved[raw] = resolved_image_path(raw, source.parent)
        media = resolved[raw]
        try:
            owners.claim(name, media, row["split"], index + 2)
        except ContractError as error:
            raise ValueError(f"Conflicting image identity for {name!r}") from error
        current = images.setdefault(
            name, PublicationImage(path=media, source_path=row["image_path"], split=row["split"])
        )
        if row["instance_label"]:
            current.boxes.append(_box(row, index))
    return DatasetSnapshot(sha256=hashlib.sha256(content).hexdigest(), images=images)


def prediction_aliases(snapshot: DatasetSnapshot, mode: str) -> dict[str, str]:
    aliases: dict[str, str] = {}
    for name, image in snapshot.images.items():
        if mode == "stem":
            keys = {image.path.stem}
        elif mode == "path":
            keys = {str(image.path), image.source_path}
        else:
            keys = {name}
        for alias in keys:
            if alias in aliases and aliases[alias] != name:
                raise ValueError(f"Ambiguous prediction image identity {alias!r}; use image_name=name")
            aliases[alias] = name
    return aliases


@trace_operation("storage.publication.predictions")
def read_predictions(path: Path | None, aliases: dict[str, str]) -> dict[str, list[PublicationBox]]:
    grouped: dict[str, list[PublicationBox]] = {}
    if path is None:
        return grouped
    rows = _read_csv(path, ValidationStage.PUBLICATION_PREDICTIONS)
    for index, row in enumerate(rows):
        name = aliases.get(row["image_name"])
        if name is None:
            raise ValueError(f"Prediction image {row['image_name']!r} has no matching ground-truth sample")
        # Native boundary clipping can collapse boxes; retain raw detections and CSV indices.
        grouped.setdefault(name, []).append(_box(row, index))
    return grouped


def normalize_box(box: tuple[float, float, float, float], width: int, height: int) -> list[float]:
    rectangle = pixel_to_coco(PixelBox(*box))
    return [rectangle.x / width, rectangle.y / height, rectangle.w / width, rectangle.h / height]
