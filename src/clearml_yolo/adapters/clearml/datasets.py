"""Resolve finalized annotation datasets and retain the downloaded CSV provenance."""

from collections.abc import Callable, Mapping
from dataclasses import replace
from pathlib import Path

from detection_dataset_contract import classify_inventory, validate_bundle_version
from ruamel.yaml import YAML
from ruamel.yaml.error import YAMLError

from clearml_yolo.adapters.observability.tracing import trace_operation
from clearml_yolo.adapters.storage.filesystem import file_sha256
from clearml_yolo.application.contracts import ClearMLDatasetRef, ResolvedGroundTruth
from clearml_yolo.core.datasets import CapturedGroundTruth


def _metadata(path: Path) -> object:
    try:
        return YAML(typ="safe").load(path)
    except (UnicodeError, YAMLError) as error:
        raise ValueError(f"Invalid bundle metadata in {path}: {error}") from error


def _parent_id(snapshot: object, dataset_id: str) -> str | None:
    """Read optional lineage only after the bundle and source identities have been checked."""
    if not isinstance(snapshot, Mapping):
        raise TypeError("Invalid snapshot.yaml metadata")
    parent = snapshot.get("expected_parent")
    if parent is None:
        return None
    if not isinstance(parent, str) or not parent.strip() or parent == dataset_id:
        raise ValueError("Invalid snapshot.yaml expected_parent")
    return parent


class ClearMLGroundTruthRepository:
    def __init__(self, capture: Callable[[Path], CapturedGroundTruth] | None = None) -> None:
        self.capture = capture

    def resolve(self, reference: ClearMLDatasetRef) -> ResolvedGroundTruth:
        """Use SDK caching for root dataset.csv and retain exact source provenance."""
        from clearml import Dataset

        selector = (
            {"dataset_id": reference.dataset_id}
            if reference.dataset_id is not None
            else {"dataset_project": reference.project_name, "dataset_name": reference.name}
        )
        if reference.version is not None:
            selector["dataset_version"] = reference.version
        with trace_operation("clearml.dataset.resolve", context=selector):
            dataset = Dataset.get(**selector, only_completed=True, auto_create=False)
            if not dataset.is_final():
                raise ValueError("Ground-truth ClearML dataset must be finalized")
            files = tuple(dataset.list_files())
            if "dataset.csv" not in files:
                raise FileNotFoundError("Ground-truth ClearML dataset requires root dataset.csv")
            inventory = classify_inventory(files)
            selected = ["dataset.csv"] if inventory == "csv" else ["dataset.csv", "dataset.yaml"]
            if inventory == "managed_v2":
                selected.append("snapshot.yaml")
            directory = dataset.get_local_copy(files=selected, raise_on_error=True, use_soft_links=False)
            snapshot = _metadata(Path(directory) / "snapshot.yaml") if inventory == "managed_v2" else None
            if inventory != "csv":
                validate_bundle_version(
                    _metadata(Path(directory) / "dataset.yaml"),
                    inventory=inventory,
                    snapshot=snapshot,
                    names=files,
                )
            parent_id = _parent_id(snapshot, dataset.id) if inventory == "managed_v2" else None
            path = Path(directory) / "dataset.csv"
            if not path.is_file():
                raise FileNotFoundError(f"Downloaded ClearML dataset has no dataset.csv: {path}")
            capture = self.capture(path) if self.capture is not None else None
            if capture is not None and inventory == "managed_v2":
                capture = replace(capture, managed_dataset_id=dataset.id, managed_parent_id=parent_id)
            digest = capture.table.sha256 if capture is not None else file_sha256(path)
            return ResolvedGroundTruth(
                path=path,
                dataset_id=dataset.id,
                project_name=dataset.project,
                name=dataset.name,
                version=dataset.version,
                csv_sha256=digest,
                capture=capture,
            )
