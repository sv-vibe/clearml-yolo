"""Capture input ground truth once and inspect image media only on demand."""

import hashlib
from dataclasses import dataclass
from pathlib import Path

from detection_dataset_contract import (
    ContractError,
    PublishedDataset,
    PublishedRow,
    read_published_csv,
)
from detection_dataset_contract.columns import SPLITS
from detection_dataset_contract.training import (
    MINIMUM_IMAGE_DIMENSION,
    NATIVE_IMAGE_EXTENSIONS,
    TrainingRow,
    bounds_error,
    training_rows,
)
from loguru import logger
from PIL import Image

from clearml_yolo.adapters.observability.diagnostics import log_exception
from clearml_yolo.adapters.observability.tracing import trace_operation
from clearml_yolo.adapters.storage.file_io import resolved_image_path
from clearml_yolo.adapters.storage.filesystem import source_stamp
from clearml_yolo.core.datasets import (
    Box,
    CapturedGroundTruth,
    GroundTruthSource,
    ImageRecord,
    InvalidBox,
    ValidatedDataset,
    validate_training_box,
)


@dataclass(frozen=True)
class TrainingInput:
    """Compatibility input for direct preparation, where malformed geometry is recoverable."""

    sha256: str
    rows: tuple[TrainingRow, ...]


type DatasetInput = TrainingInput | PublishedDataset


@trace_operation("storage.dataset.csv.read")
def read_training_input(source: Path, content: bytes | None = None) -> TrainingInput:
    """Only direct training API callers bypass strict published-input admission."""
    data = source.read_bytes() if content is None else content
    try:
        rows = training_rows(data, resolve_path=lambda value: resolved_image_path(value, source.parent))
    except ContractError as error:
        raise ValueError(f"{source}: {error}") from error
    return TrainingInput(hashlib.sha256(data).hexdigest(), rows)


def validate_published_csv(path: Path) -> CapturedGroundTruth:
    """Bind the validated rows, digest and resolved paths to exactly the bytes read."""
    source = path.expanduser().resolve()
    stamp = source_stamp(source)
    try:
        table = read_published_csv(
            source.read_bytes(), resolve_path=lambda value: resolved_image_path(value, source.parent)
        )
    except ContractError as error:
        raise ValueError(f"{source}: invalid ground-truth CSV: {error}") from error
    return CapturedGroundTruth(path, table, stamp)


def validate_ground_truth_rows(source: str | Path) -> None:
    """Run the checks of the first CSV read without opening images."""
    read_training_input(Path(source).expanduser().resolve())


def _read_image_size(row: PublishedRow | TrainingRow, source: Path) -> tuple[int, int]:
    extension = row.image_path.suffix.removeprefix(".").lower()
    if extension not in NATIVE_IMAGE_EXTENSIONS:
        supported = ", ".join(sorted(NATIVE_IMAGE_EXTENSIONS))
        raise ValueError(
            f"{source}: image {row.image_name!r} has unsupported extension "
            f"{row.image_path.suffix!r}; supported extensions: {supported}"
        )
    try:
        with Image.open(Path(row.image_path)) as image:
            image.verify()
            width, height = image.size
            image_format = (image.format or "").lower()
            if image_format == "jpeg":
                try:
                    if image.getexif().get(274) in {6, 8}:
                        width, height = height, width
                except (OSError, SyntaxError, TypeError, ValueError) as error:
                    log_exception(
                        "Could not read EXIF orientation; using decoded dimensions",
                        error,
                        context={
                            "image": row.image_name,
                            "source": row.image_path,
                            "width": width,
                            "height": height,
                        },
                    )
    except (OSError, SyntaxError) as error:
        raise ValueError(f"{source}: image {row.image_name!r} at {row.image_path} cannot be read") from error
    # Pillow reports the decoded JP2 format as JPEG2000, matching native validation.
    if image_format not in NATIVE_IMAGE_EXTENSIONS | {"jpeg2000"}:
        raise ValueError(f"{source}: image {row.image_name!r} decodes as unsupported format {image_format!r}")
    if width < MINIMUM_IMAGE_DIMENSION or height < MINIMUM_IMAGE_DIMENSION:
        raise ValueError(
            f"{source}: image {row.image_name!r} is {width} x {height} pixels; "
            f"both dimensions must be at least {MINIMUM_IMAGE_DIMENSION} pixels"
        )
    return int(width), int(height)


def _validate_requested_splits(required_splits: tuple[str, ...]) -> set[str]:
    unsupported = sorted(set(required_splits) - set(SPLITS))
    if unsupported:
        raise ValueError(f"Unsupported required split(s): {', '.join(unsupported)}; expected train, val, or test")
    return set(required_splits)


def _require_training_labels(images: list[ImageRecord], labels: list[str], source: Path) -> None:
    training_labels = {box.label for image in images if image.split == "train" for box in image.boxes}
    if not training_labels:
        raise ValueError(f"{source}: at least one valid training box is required")
    for label in sorted(set(labels) - training_labels):
        logger.warning("Class {!r} has no valid training examples", label)


def _prepare_image(rows: list[PublishedRow | TrainingRow], source: Path, errors: list[InvalidBox]) -> ImageRecord:
    first = rows[0]
    width, height = _read_image_size(first, source)
    boxes: list[Box] = []
    box_rows: dict[tuple[str, float, float, float, float], int] = {}
    for row in rows:
        if isinstance(row, TrainingRow):
            if row.is_background:
                continue
            box, reason = validate_training_box(row.label, row.coordinates, width, height)
            if box is not None:
                key = (box.label, box.x1, box.y1, box.x2, box.y2)
                previous_row = box_rows.setdefault(key, row.number)
                if previous_row != row.number:
                    raise ValueError(
                        f"{source}: Duplicate box for image {row.image_name!r} at row "
                        f"{row.number}; numerically repeats row {previous_row}"
                    )
        else:
            if row.box is None:
                continue
            # Shape, identity and duplicate checks already passed at command admission.
            reason = bounds_error(row.box, (width, height))
            x1, y1, x2, y2 = row.box
            box = None if reason else Box(label=row.label, x1=x1, y1=y1, x2=x2, y2=y2)
        if reason is not None:
            errors.append(InvalidBox(row=row.number, image_name=row.image_name, reason=reason))
        elif box is not None:
            boxes.append(box)
    boxes.sort(key=lambda box: (box.label, box.x1, box.y1, box.x2, box.y2))
    return ImageRecord(
        name=first.image_name,
        path=Path(first.image_path),
        width=width,
        height=height,
        split=first.split,
        boxes=boxes,
    )


@trace_operation("storage.dataset.validate")
def validate_ground_truth(
    source: GroundTruthSource,
    required_splits: tuple[str, ...] = ("train", "val"),
    *,
    require_training: bool = True,
    captured: DatasetInput | None = None,
) -> ValidatedDataset:
    """Validate source records; evaluation corpora may omit training populations."""
    required = _validate_requested_splits(required_splits)
    if require_training:
        required |= {"train", "val"}
    source_path = Path(source).expanduser().resolve()
    if captured is None:
        captured = source.table if isinstance(source, CapturedGroundTruth) else read_training_input(source_path)
    grouped: dict[str, list[PublishedRow | TrainingRow]] = {}
    labels_set: set[str] = set()
    for row in captured.rows:
        grouped.setdefault(row.image_name, []).append(row)
        if row.label:
            labels_set.add(row.label)
    labels = sorted(labels_set)
    input_boxes = 0
    images: list[ImageRecord] = []
    errors: list[InvalidBox] = []

    for image_rows in grouped.values():
        image = _prepare_image(image_rows, source_path, errors)
        input_boxes += len(image.boxes)
        images.append(image)
    input_boxes += len(errors)
    images.sort(key=lambda image: (image.name, str(image.path)))
    logger.info("Invalid bounding boxes dropped: {}", len(errors))

    available_splits = {image.split for image in images}
    missing_splits = sorted(required - available_splits)
    if missing_splits:
        raise ValueError(f"{source_path}: required split(s) contain no images: {', '.join(missing_splits)}")

    if require_training:
        _require_training_labels(images, labels, source_path)

    return ValidatedDataset(
        source=source_path,
        input_sha256=captured.sha256,
        images=images,
        names=dict(enumerate(labels)),
        errors=errors,
        input_boxes=input_boxes,
    )
