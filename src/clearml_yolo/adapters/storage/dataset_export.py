"""Export validated detection records into native training layouts.

Flat YOLO preserves original basenames under images/<split>/ and requires unique
case-insensitive label stems per split. COCO uses numbered filenames with lowercase
suffixes in validated image order and the valid folder for val.
"""

import json
import sys
from collections import UserString
from collections.abc import Iterator
from dataclasses import dataclass
from pathlib import Path

import yaml
from detection_dataset_contract import SPLITS
from detection_dataset_contract.formats import PixelBox, pixel_to_coco, pixel_to_yolo
from loguru import logger

from clearml_yolo.adapters.observability.tracing import trace_operation
from clearml_yolo.adapters.storage.filesystem import write_path
from clearml_yolo.adapters.storage.image_replicas import local_replicas, replica_roots
from clearml_yolo.adapters.storage.reflink import clone_or_copy
from clearml_yolo.application.contracts import DatasetFormat as DatasetFormat  # noqa: PLC0414 - typed adapter interface
from clearml_yolo.application.contracts import normalize_dataset_format
from clearml_yolo.core.datasets import ImageRecord, ValidatedDataset


class _QuotedName(UserString):
    """A class name that the dataset YAML writes double-quoted."""


class _DatasetYamlDumper(yaml.SafeDumper):
    """Safe dumper that writes every class name as a double-quoted string."""


_DatasetYamlDumper.add_representer(
    _QuotedName,
    lambda dumper, value: dumper.represent_scalar("tag:yaml.org,2002:str", value.data, style='"'),
)


def dataset_yaml_text(data: dict[str, object]) -> str:
    """Render a native dataset description whose class names every YAML reader keeps as strings.

    PyYAML leaves names such as ``1e3`` unquoted, a string under its YAML 1.1 rules, while
    Ultralytics 8.4.218 reads data.yaml with its own YAML 1.2 core reader and turns them into
    floats. Double quotes keep each name a string for both; the unbounded width keeps a long
    name on one line.
    """
    names = data.get("names")
    if isinstance(names, dict):
        data = data | {
            "names": {key: _QuotedName(value) if isinstance(value, str) else value for key, value in names.items()}
        }
    return yaml.dump(data, Dumper=_DatasetYamlDumper, sort_keys=False, allow_unicode=True, width=sys.maxsize)


@dataclass(frozen=True)
class _ExportBox:
    class_id: int
    cx: float
    cy: float
    width: float
    height: float


@dataclass(frozen=True)
class _ExportImage:
    file: str
    split: str
    original_image_path: Path
    boxes: tuple[_ExportBox, ...]


def _format_coordinate(value: float) -> str:
    return format(value, ".17g")


def exported_image_filename(image: ImageRecord, index: int, dataset_format: DatasetFormat) -> str:
    """Return the stable native filename for one validated image."""
    suffix = image.path.suffix.lower()
    if not suffix:
        raise ValueError(f"Image path has no file extension: {image.path}")
    if dataset_format == "coco":
        return f"{index:08d}{suffix}"
    if image.name in {"", ".", ".."} or Path(image.name).name != image.name:
        raise ValueError(f"YOLO image name must be a safe basename: {image.name!r}")
    if "/" in image.name or "\\" in image.name:
        raise ValueError(f"YOLO image name must be a safe basename: {image.name!r}")
    return image.name


def exported_image_path(image: ImageRecord, index: int, dataset_format: DatasetFormat) -> Path:
    filename = exported_image_filename(image, index, dataset_format)
    if dataset_format == "coco":
        return Path("valid" if image.split == "val" else image.split) / filename
    return Path("images") / image.split / filename


@dataclass
class _ImageWriter:
    device: int
    parent: dict[str, Path]
    roots: tuple[Path, ...]
    cloned: int = 0
    copied: int = 0
    reused: int = 0

    def _candidates(self, name: str, source: Path) -> Iterator[Path]:
        if not (self.parent or self.roots) or source.stat().st_dev == self.device:
            return
        previous = self.parent.get(name)
        if previous is not None:
            try:
                if (
                    previous.resolve(strict=True) == previous
                    and previous.is_file()
                    and previous.stat().st_dev == self.device
                ):
                    yield previous
            except (OSError, RuntimeError):
                logger.debug("Skipping unavailable parent image")
        yield from local_replicas(source, self.roots, self.device)

    def write(self, name: str, source: Path, destination: Path) -> None:
        for candidate in self._candidates(name, source):
            try:
                cloned = clone_or_copy(candidate, destination)
            except (FileNotFoundError, PermissionError):
                continue
            # Verify the actual output, even if a mirror changes during the clone.
            if _matches(source, destination):
                self.reused += 1
                break
            destination.unlink()
        else:
            cloned = clone_or_copy(source, destination)
        self.cloned += int(cloned)
        self.copied += int(not cloned)


def _matches(source: Path, target: Path) -> bool:
    with source.open("rb") as left, target.open("rb") as right:
        while chunk := left.read(1024 * 1024):
            if right.read(len(chunk)) != chunk:
                return False
        return not right.read(1)


def _export_coco(records: ValidatedDataset, directory: Path, writer: _ImageWriter) -> Path:
    categories = [{"id": index, "name": name} for index, name in sorted(records.names.items())]
    class_ids = {name: index for index, name in records.names.items()}
    data: dict[str, object] = {"path": str(directory.resolve()), "names": records.names}
    annotation_id = 0
    for split in SPLITS:
        folder = "valid" if split == "val" else split
        destination = directory / folder
        write_path(destination).mkdir()
        images: list[dict[str, object]] = []
        annotations: list[dict[str, object]] = []
        for index, image in enumerate(records.images, start=1):
            if image.split != split:
                continue
            filename = exported_image_filename(image, index, "coco")
            writer.write(image.name, image.path, destination / filename)
            images.append({"id": index, "file_name": filename, "width": image.width, "height": image.height})
            for box in image.boxes:
                annotation_id += 1
                coco = pixel_to_coco(PixelBox(box.x1, box.y1, box.x2, box.y2))
                annotations.append(
                    {
                        "id": annotation_id,
                        "image_id": index,
                        "category_id": class_ids[box.label],
                        "bbox": list(coco),
                        "area": coco.w * coco.h,
                        "iscrowd": 0,
                    }
                )
        payload = {"images": images, "annotations": annotations, "categories": categories}
        write_path(destination / "_annotations.coco.json").write_text(
            json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
        )
        if images:
            data[split] = folder
    path = directory / "data.yaml"
    write_path(path).write_text(dataset_yaml_text(data), encoding="utf-8")
    return path


def _export_image(
    image: ImageRecord,
    index: int,
    class_ids: dict[str, int],
    dataset_format: DatasetFormat,
) -> _ExportImage:
    filename = exported_image_filename(image, index, dataset_format)
    boxes = tuple(
        _ExportBox(
            class_ids[box.label],
            *pixel_to_yolo(PixelBox(box.x1, box.y1, box.x2, box.y2), image.width, image.height),
        )
        for box in image.boxes
    )
    return _ExportImage(
        file=f"images/{image.split}/{filename}",
        split=image.split,
        original_image_path=image.path,
        boxes=boxes,
    )


@trace_operation("storage.dataset.convert")
def _export_images(records: ValidatedDataset, dataset_format: DatasetFormat) -> tuple[_ExportImage, ...]:
    class_ids = {name: class_id for class_id, name in records.names.items()}
    images = tuple(
        _export_image(image, index, class_ids, dataset_format) for index, image in enumerate(records.images, start=1)
    )
    label_owners: dict[tuple[str, str], str] = {}
    for image in images:
        stem = Path(image.file).stem
        key = (image.split, stem.casefold())
        owner = label_owners.get(key)
        if owner is not None:
            raise ValueError(
                f"YOLO label stem collision in split {image.split!r}: "
                f"{owner!r} and {Path(image.file).name!r} share stem {stem!r}"
            )
        label_owners[key] = Path(image.file).name
    return images


def _prepare_directories(directory: Path) -> None:
    for split in SPLITS:
        write_path(directory / "images" / split).mkdir(parents=True, exist_ok=True)
        write_path(directory / "labels" / split).mkdir(parents=True, exist_ok=True)


def _destination(directory: Path, image: _ExportImage) -> tuple[Path, Path]:
    relative = Path(image.file)
    if relative.is_absolute() or ".." in relative.parts:
        raise ValueError(f"YOLO image file must be a safe relative path: {image.file!r}")
    if relative.parts[:2] != ("images", image.split) or image.split not in SPLITS:
        raise ValueError(f"YOLO image path does not match split {image.split!r}: {image.file!r}")
    image_path = directory / relative
    label_path = directory / "labels" / image.split / relative.with_suffix(".txt").name
    return image_path, label_path


def _label_text(boxes: tuple[_ExportBox, ...]) -> str:
    lines = [
        " ".join(
            (
                str(box.class_id),
                _format_coordinate(box.cx),
                _format_coordinate(box.cy),
                _format_coordinate(box.width),
                _format_coordinate(box.height),
            )
        )
        for box in boxes
    ]
    return "\n".join(lines) + ("\n" if lines else "")


@trace_operation("storage.dataset.materialize")
def _materialize(directory: Path, images: tuple[_ExportImage, ...], writer: _ImageWriter) -> None:
    _prepare_directories(directory)
    for image in images:
        image_path, label_path = _destination(directory, image)
        writer.write(image_path.name, image.original_image_path, image_path)
        write_path(label_path).write_text(_label_text(image.boxes), encoding="utf-8")


@trace_operation("storage.dataset.yaml.write")
def _write_yaml(directory: Path, names: dict[int, str], images: tuple[_ExportImage, ...]) -> Path:
    data_path = directory / "data.yaml"
    data: dict[str, object] = {
        "path": str(directory.resolve()),
        "names": names,
    }
    present_splits = {image.split for image in images}
    for split in SPLITS:
        if split in present_splits:
            data[split] = f"images/{split}"
    write_path(data_path).write_text(dataset_yaml_text(data), encoding="utf-8")
    return data_path


@trace_operation("storage.dataset.export")
def export_dataset(
    records: ValidatedDataset, directory: Path, dataset_format: DatasetFormat, *, parent: dict[str, Path] | None = None
) -> Path:
    """Export canonical records and return the native YAML consumed by Ultralytics."""
    dataset_format = normalize_dataset_format(dataset_format)
    directory = write_path(directory)
    directory.mkdir(parents=True, exist_ok=True)
    writer = _ImageWriter(directory.stat().st_dev, parent or {}, replica_roots())
    if dataset_format == "coco":
        data = _export_coco(records, directory, writer)
    else:
        images = _export_images(records, dataset_format)
        _materialize(directory, images, writer)
        data = _write_yaml(directory, records.names, images)
    logger.info(
        "Prepared images cloned={} copied={} from parent or mirror={}", writer.cloned, writer.copied, writer.reused
    )
    return data
