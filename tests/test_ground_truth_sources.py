"""Dataset references preserve CSV provenance without changing local input semantics."""

import hashlib
import sys
from dataclasses import replace
from pathlib import Path
from types import SimpleNamespace
from typing import Any

import pytest
from detection_dataset_contract import CVETA_COLUMNS, REQUIRED_COLUMNS
from hydra import compose, initialize_config_module
from hydra_zen import store
from pydantic import ValidationError

from clearml_yolo.application.contracts import ClearMLDatasetRef, ResolvedGroundTruth
from clearml_yolo.application.ground_truth import normalize_ground_truth, resolve_ground_truth
from clearml_yolo.application.ports import WorkflowDependencies


@pytest.mark.parametrize(
    "value",
    [
        {},
        {"dataset_id": ""},
        {"project_name": "p"},
        {"name": "n"},
        {"dataset_id": "id", "name": "n"},
        {"dataset_id": "id", "version": "1.0"},
        {"project_name": "p", "name": " "},
        {"project_name": "p", "name": "n", "version": 1.2},
        {"dataset_id": "id", "filename": "other.csv"},
    ],
)
def test_invalid_references_fail_before_effects(value: dict[str, Any]) -> None:
    with pytest.raises(ValidationError):
        normalize_ground_truth(value)


@pytest.mark.parametrize("value", [{"dataset_id": "id"}, {"project_name": "p", "name": "n", "version": "1.2.0"}])
def test_reference_mapping_becomes_typed_request(value: dict[str, str]) -> None:
    assert normalize_ground_truth(value) == ClearMLDatasetRef(**value)


def test_local_warning_only_at_original_boundary(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, workflow_dependencies: WorkflowDependencies
) -> None:
    warnings: list[tuple[Any, ...]] = []
    monkeypatch.setattr(workflow_dependencies.resources, "log", lambda *args: warnings.append(args))
    monkeypatch.setattr(
        workflow_dependencies.ground_truth_repository,
        "resolve",
        lambda _: pytest.fail("local path triggered dataset lookup"),
    )
    source = tmp_path / "original.csv"
    source.write_text(",".join(REQUIRED_COLUMNS) + "\na.png,a.png,,,,,,val\n")
    original = resolve_ground_truth(source, task=None, deps=workflow_dependencies)
    assert original.path == source
    derived = replace(original, path=tmp_path / "cleaned.csv")
    assert original.capture is not None
    assert derived.capture is None
    assert derived.source == tmp_path / "cleaned.csv"
    assert resolve_ground_truth(derived, task=None, deps=workflow_dependencies) is derived
    assert len(warnings) == 1
    assert warnings[0][0] == "WARNING"
    assert "ClearML" in warnings[0][1]


def test_legacy_dependency_constructor_keeps_local_input_support(
    workflow_dependencies: WorkflowDependencies,
) -> None:
    existing_fields = (
        "dataset",
        "model",
        "repository",
        "evaluation",
        "evaluation_writer",
        "renderer",
        "storage",
        "resources",
        "tracking",
        "publisher_factory",
        "disabled_publisher",
        "exporter",
    )
    legacy = WorkflowDependencies(*(getattr(workflow_dependencies, name) for name in existing_fields))
    assert legacy.ground_truth_repository is None
    assert resolve_ground_truth("local.csv", task=None, deps=legacy).path == Path("local.csv")
    with pytest.raises(ValueError, match="does not provide ClearML ground-truth resolution"):
        resolve_ground_truth({"dataset_id": "id"}, task=None, deps=legacy)


def test_remote_source_records_identity_and_preserves_request(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, workflow_dependencies: WorkflowDependencies
) -> None:
    resolved = ResolvedGroundTruth(
        path=tmp_path / "dataset.csv",
        dataset_id="exact-id",
        project_name="p",
        name="n",
        version="1.0.0",
        csv_sha256="digest",
    )
    resolved.path.write_text(",".join(REQUIRED_COLUMNS) + "\na.png,a.png,,,,,,val\n")
    calls: list[ClearMLDatasetRef] = []
    records: list[dict[str, Any]] = []

    def fetch(reference: ClearMLDatasetRef) -> ResolvedGroundTruth:
        calls.append(reference)
        return resolved

    monkeypatch.setattr(workflow_dependencies.ground_truth_repository, "resolve", fetch)
    monkeypatch.setattr(
        workflow_dependencies.tracking,
        "record_run_configuration",
        lambda task, values: records.append(values),
    )
    monkeypatch.setattr(workflow_dependencies.resources, "log", lambda *args: pytest.fail("remote source warning"))
    requested = {"project_name": "p", "name": "n"}
    result = resolve_ground_truth(requested, task=SimpleNamespace(id="task"), deps=workflow_dependencies)
    assert resolve_ground_truth(result, task=None, deps=workflow_dependencies) is result
    assert len(calls) == 1
    assert requested == {"project_name": "p", "name": "n"}
    assert records[0]["ground_truth_source"]["dataset_id"] == "exact-id"
    assert records[0]["ground_truth_source"]["csv_sha256"] == "digest"
    assert records[0]["ground_truth_source"]["requested"] == requested
    assert "ground_truth" not in records[0]


@pytest.mark.parametrize(
    ("reference", "selector"),
    [
        (ClearMLDatasetRef(dataset_id="id"), {"dataset_id": "id"}),
        (
            ClearMLDatasetRef(project_name="p", name="n", version="1.0.0"),
            {"dataset_project": "p", "dataset_name": "n", "dataset_version": "1.0.0"},
        ),
        (
            ClearMLDatasetRef(project_name="p", name="n"),
            {"dataset_project": "p", "dataset_name": "n"},
        ),
    ],
)
def test_adapter_downloads_root_csv_unchanged(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
    reference: ClearMLDatasetRef,
    selector: dict[str, str],
) -> None:
    from clearml_yolo.adapters.clearml.datasets import ClearMLGroundTruthRepository

    content = b"image_name,image_path,instance_label\n001,../images/a.jpg,NA\n"
    csv = tmp_path / "dataset.csv"
    csv.write_bytes(content)
    downloads: list[dict[str, Any]] = []
    queries: list[dict[str, Any]] = []

    def local_copy(**kwargs: Any) -> str:
        downloads.append(kwargs)
        return str(tmp_path)

    dataset = SimpleNamespace(
        id="id",
        project="p",
        name="n",
        version="1.0.0",
        is_final=lambda: True,
        list_files=lambda: ["dataset.csv"],
        get_local_copy=local_copy,
    )

    def get_dataset(**kwargs: Any) -> SimpleNamespace:
        queries.append(kwargs)
        return dataset

    monkeypatch.setitem(
        sys.modules,
        "clearml",
        SimpleNamespace(Dataset=SimpleNamespace(get=get_dataset)),
    )
    result = ClearMLGroundTruthRepository().resolve(reference)
    assert result.path == csv
    assert csv.read_bytes() == content
    assert result.csv_sha256 == hashlib.sha256(content).hexdigest()
    assert queries == [selector | {"only_completed": True, "auto_create": False}]
    assert downloads == [{"files": ["dataset.csv"], "raise_on_error": True, "use_soft_links": False}]


@pytest.mark.parametrize(
    ("final", "files"),
    [
        (False, ["dataset.csv"]),
        (True, ["nested/dataset.csv"]),
        (True, ["dataset.csv", "images/a.jpg"]),
        (True, ["dataset.csv", "notes.txt"]),
    ],
)
def test_invalid_dataset_inventory_or_state_fails_before_download(
    monkeypatch: pytest.MonkeyPatch,
    final: bool,
    files: list[str],
) -> None:
    from clearml_yolo.adapters.clearml.datasets import ClearMLGroundTruthRepository

    dataset = SimpleNamespace(
        is_final=lambda: final,
        list_files=lambda: files,
        get_local_copy=lambda **_: pytest.fail("invalid dataset downloaded"),
    )
    monkeypatch.setitem(sys.modules, "clearml", SimpleNamespace(Dataset=SimpleNamespace(get=lambda **_: dataset)))
    with pytest.raises((ValueError, FileNotFoundError)):
        ClearMLGroundTruthRepository().resolve(ClearMLDatasetRef(dataset_id="id"))


@pytest.mark.parametrize("command", ["train", "predict", "val", "metrics", "compare", "pipeline", "export"])
def test_hydra_accepts_reference_without_sdk_resolution(command: str) -> None:
    # Import the command registrations explicitly so this file also runs standalone.
    import clearml_yolo.entrypoints.hydra.configs  # noqa: F401

    store.add_to_hydra_store(overwrite_ok=True)
    with initialize_config_module(config_module="hydra_zen.wrapper", version_base="1.3"):
        config = compose(config_name=command, overrides=["ground_truth={dataset_id:id}"])
    assert normalize_ground_truth(config.ground_truth) == ClearMLDatasetRef(dataset_id="id")


def test_download_failure_preserves_cause(monkeypatch: pytest.MonkeyPatch) -> None:
    from clearml_yolo.adapters.clearml.datasets import ClearMLGroundTruthRepository

    def failed_download(**_: object) -> str:
        raise OSError("fixture download failed")

    dataset = SimpleNamespace(
        is_final=lambda: True,
        list_files=lambda: ["dataset.csv"],
        get_local_copy=failed_download,
    )
    monkeypatch.setitem(sys.modules, "clearml", SimpleNamespace(Dataset=SimpleNamespace(get=lambda **_: dataset)))
    with pytest.raises(OSError, match="fixture download failed"):
        ClearMLGroundTruthRepository().resolve(ClearMLDatasetRef(dataset_id="id"))


@pytest.mark.parametrize("ground_truth", [None, {"dataset_id": "id"}])
def test_export_missing_weights_precedes_task_and_dataset_effects(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
    ground_truth: dict[str, str] | None,
    workflow_dependencies: WorkflowDependencies,
) -> None:
    from clearml_yolo.application.contracts import ClearMLConfig
    from clearml_yolo.application.use_cases.export import export_model

    monkeypatch.setattr(
        workflow_dependencies.tracking,
        "init_task",
        lambda *args, **kwargs: pytest.fail("Invalid export created a task"),
    )
    monkeypatch.setattr(
        workflow_dependencies.ground_truth_repository,
        "resolve",
        lambda *args: pytest.fail("Invalid export fetched a dataset"),
    )
    with pytest.raises(ValueError, match="requires weights"):
        export_model({}, ClearMLConfig(), tmp_path, ground_truth=ground_truth, deps=workflow_dependencies)


@pytest.mark.parametrize("extra", [[], ["sources.tar.gz"]])
@pytest.mark.parametrize("metadata", ["schema_version: 1", "{}", "schema_version: true", "schema_version: 2", "["])
def test_bundle_metadata_and_csv_download(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
    extra: list[str],
    metadata: str,
    workflow_dependencies: WorkflowDependencies,
) -> None:
    content = (",".join(REQUIRED_COLUMNS) + ",extra\n\n001.png,001.png,001,0,0,12,12,train\n").encode()
    (tmp_path / "dataset.csv").write_bytes(content)
    (tmp_path / "dataset.yaml").write_text(metadata)
    downloads: list[dict[str, Any]] = []

    def download(**kwargs: Any) -> str:
        downloads.append(kwargs)
        return str(tmp_path)

    dataset = SimpleNamespace(
        id="id",
        project="p",
        name="n",
        version="1",
        is_final=lambda: True,
        list_files=lambda: ["dataset.csv", "dataset.yaml", "tasks.yaml", *extra],
        get_local_copy=download,
    )
    monkeypatch.setitem(sys.modules, "clearml", SimpleNamespace(Dataset=SimpleNamespace(get=lambda **_: dataset)))
    if metadata == "schema_version: 1":
        resolved = resolve_ground_truth({"dataset_id": "id"}, task=None, deps=workflow_dependencies)
        assert resolved.csv_sha256 == hashlib.sha256(content).hexdigest()
        assert resolved.path == tmp_path / "dataset.csv"
        assert resolved.capture is not None
        assert resolved.capture.managed_dataset_id is None
        assert resolved.capture.managed_parent_id is None
    else:
        with pytest.raises(ValueError, match=r"schema_version|metadata"):
            resolve_ground_truth({"dataset_id": "id"}, task=None, deps=workflow_dependencies)
    assert downloads == [{"files": ["dataset.csv", "dataset.yaml"], "raise_on_error": True, "use_soft_links": False}]


@pytest.mark.parametrize(
    "case",
    [
        "valid",
        "initial",
        "child",
        "invalid_parent",
        "empty_parent",
        "self_parent",
        "extra_archive",
        "source_mismatch",
        "reordered_sources",
    ],
)
def test_managed_inventory_is_bound_to_snapshot_before_admission(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, workflow_dependencies: WorkflowDependencies, case: str
) -> None:
    import yaml
    from PIL import Image

    archives = [
        "extended/obsolete.csv.tar.gz",
        "extended/in_progress.csv.tar.gz",
        "extended/deleted.csv.tar.gz",
        "extended/sources/source_0.csv.tar.gz",
        "extended/sources/source_1.csv.tar.gz",
    ]
    files = ["dataset.csv", "dataset.yaml", "snapshot.yaml", "classes.yaml", "tasks.csv", *archives]
    if case == "extra_archive":
        files.append("extended/raw.csv.tar.gz")
    csv_source = {"type": "s3-csv", "uri": "s3://bucket/annotations.csv"}
    definition = {
        "format": "cveta2-managed",
        "schema_version": 2,
        "sources": [{"type": "cvat-project", "project_id": 42}, csv_source],
    }
    observed = [
        {"type": "cvat-project", "project_id": 43 if case == "source_mismatch" else 42},
        {**csv_source, "etag": "v1"},
    ]
    if case == "reordered_sources":
        observed.reverse()
    snapshot = {
        "format": "cveta2-managed-snapshot",
        "schema_version": 4,
        "sources": observed,
        "extended": {"raw": False, "save_tasks": False, "archives": archives},
    }
    parents = {"initial": None, "child": "parent-id", "invalid_parent": 123, "empty_parent": " ", "self_parent": "id"}
    if case in parents:
        snapshot["expected_parent"] = parents[case]
    (tmp_path / "dataset.yaml").write_text(yaml.safe_dump(definition))
    (tmp_path / "snapshot.yaml").write_text(yaml.safe_dump(snapshot))
    content = (Path(__file__).parent / "fixtures" / "cveta2" / "dataset.csv").read_bytes()
    (tmp_path / "dataset.csv").write_bytes(content)
    downloads: list[list[str]] = []

    def download(**kwargs: Any) -> str:
        downloads.append(kwargs["files"])
        return str(tmp_path)

    dataset = SimpleNamespace(
        id="id",
        project="p",
        name="n",
        version="2",
        is_final=lambda: True,
        list_files=lambda: files,
        get_local_copy=download,
    )
    monkeypatch.setitem(sys.modules, "clearml", SimpleNamespace(Dataset=SimpleNamespace(get=lambda **_: dataset)))
    if case in {"valid", "initial", "child"}:
        resolved = resolve_ground_truth({"dataset_id": "id"}, task=None, deps=workflow_dependencies)
        assert resolved.capture is not None
        assert resolved.capture.managed_dataset_id == "id"
        assert resolved.capture.managed_parent_id == ("parent-id" if case == "child" else None)
        assert resolved.capture.table.sha256 == resolved.csv_sha256 == hashlib.sha256(content).hexdigest()
        assert resolved.capture.table.header == CVETA_COLUMNS
        assert resolved.capture.table.rows[0].label == "001"
        for name in ("001.png", "002.png"):
            Image.new("RGB", (16, 16)).save(tmp_path / name)
        with workflow_dependencies.dataset.cached_dataset(resolved.source, tmp_path / "cache") as created:
            assert not (created.data.parent / "dataset.ndjson").exists()
            # CY trains from the published CSV. The cveta2 YOLO exporter drops boxes under one pixel.
            labels = created.data.parent / "labels"
            assert (labels / "train" / "001.txt").read_text().split()[3] == "0.03125"
            assert (labels / "val" / "002.txt").read_bytes() == b""
            assert ",001," in created.ground_truth.read_text()
        with workflow_dependencies.dataset.cached_dataset(resolved.source, tmp_path / "cache") as reused:
            assert reused.cache_identity == created.cache_identity
            assert reused.data == created.data
    else:
        with pytest.raises(ValueError, match=r"snapshot.yaml"):
            resolve_ground_truth({"dataset_id": "id"}, task=None, deps=workflow_dependencies)
    assert downloads == [["dataset.csv", "dataset.yaml", "snapshot.yaml"]]
