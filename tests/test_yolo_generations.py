"""CY supports YOLOv10 and newer, whether a model is named or only recorded in a checkpoint."""

from pathlib import Path
from types import SimpleNamespace
from typing import Any

import pytest

from clearml_yolo.adapters.assets.bundles import load_manifest
from clearml_yolo.adapters.integrations.training import _reject_unsupported_auxiliaries, execute_training
from clearml_yolo.adapters.storage.batch_sizes import BatchSizeStore
from clearml_yolo.adapters.yolo.config import (
    PREDICT_KEYS,
    execution_settings,
    native_defaults,
    prediction_settings,
    reject_unsupported_architecture,
)
from clearml_yolo.adapters.yolo.inference import predict_on_images
from clearml_yolo.adapters.yolo.reinfer import _model_class_names
from clearml_yolo.application.contracts import PreparedDataset
from clearml_yolo.core.batch_estimation import select_models
from clearml_yolo.core.yolo_generations import is_unsupported_yolo
from clearml_yolo.entrypoints.hydra.validation import _validated_reference

REJECTED = "CY supports YOLOv10 and newer"


def _predict_settings() -> dict[str, Any]:
    settings = {key: value for key, value in native_defaults().items() if key in PREDICT_KEYS}
    return settings | {"mode": "predict", "batch": 1}


@pytest.mark.parametrize(
    "name",
    ["yolov3-sppu.pt", "yolov5su", "YOLOv8n.pt", "yolov9e.yaml", "/models/v5/yolov5s.yaml", r"C:\w\yolov8n-seg.pt"],
)
def test_generations_before_ten_are_unsupported(name: str) -> None:
    assert is_unsupported_yolo(name)


@pytest.mark.parametrize(
    "name",
    ["yolov10n.pt", "yolo11n.pt", "yolov12l.yaml", "yolo26x.pt", "best.pt", "/runs/yolov8/best.pt", "my-yolov8.pt"],
)
def test_newer_and_unrelated_names_are_accepted(name: str) -> None:
    assert not is_unsupported_yolo(name)


@pytest.mark.parametrize("key", ["model", "pretrained", "distill_model"])
def test_training_settings_reject_an_old_model(key: str) -> None:
    with pytest.raises(ValueError, match=REJECTED):
        execution_settings(native_defaults() | {"mode": "train", key: "yolov8n.pt"}, "train")


def test_estimator_and_comparison_reject_an_old_model() -> None:
    with pytest.raises(ValueError, match=REJECTED):
        select_models(("yolov8n",))
    reference = {"source": "local", "weights": "yolov8n.pt", "thresholds": {"defect": 0.5}, "tags": []}
    with pytest.raises(ValueError, match=REJECTED):
        _validated_reference(reference)
    assert _validated_reference(reference | {"weights": "yolo11n.pt"}).weights == Path("yolo11n.pt")


def test_prediction_weights_reject_an_old_model() -> None:
    settings = _predict_settings() | {"model": None}
    assert prediction_settings(settings, "yolo11n.pt")["model"] == "yolo11n.pt"
    with pytest.raises(ValueError, match=REJECTED):
        prediction_settings(settings, "yolov8n.pt")


def _checkpoint(path: Path, architecture: str, *, recorded: bool) -> Path:
    from ultralytics.models import YOLO

    model: Any = YOLO(architecture)
    if not recorded:
        # Official YOLOv8 weights and models fine-tuned from them carry no YAML name.
        del model.model.yaml["yaml_file"]
    model.save(path)
    return path


@pytest.mark.parametrize("recorded", [True, False])
def test_renamed_checkpoint_is_rejected_by_its_architecture(tmp_path: Path, recorded: bool) -> None:
    checkpoint = _checkpoint(tmp_path / "best.pt", "yolov8n.yaml", recorded=recorded)
    settings: dict[str, Any] = _predict_settings() | {"device": "cpu"}
    for key in ("model", "source", "stream"):
        settings.pop(key, None)
    with pytest.raises(ValueError, match=REJECTED):
        predict_on_images(checkpoint, [str(tmp_path / "image.png")], **settings)
    with pytest.raises(ValueError, match=REJECTED):
        _model_class_names(checkpoint)


@pytest.mark.parametrize("key", ["pretrained", "distill_model"])
def test_training_rejects_a_renamed_auxiliary_checkpoint(tmp_path: Path, key: str) -> None:
    checkpoint = _checkpoint(tmp_path / "teacher.pt", "yolov9t.yaml", recorded=False)
    settings = native_defaults() | {"batch": 1, key: str(checkpoint)}
    prepared = PreparedDataset(
        data=tmp_path / "data.yaml",
        ground_truth=tmp_path / "ground_truth.csv",
        manifest=tmp_path / "manifest.json",
        dataset_format="flat",
        artifacts=[],
    )
    with pytest.raises(ValueError, match=REJECTED):
        execute_training(None, "yolo11n.yaml", settings, prepared)


def test_training_rejects_an_auxiliary_checkpoint_from_the_native_cache(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    from ultralytics.utils import SETTINGS

    (tmp_path / "cache").mkdir()
    _checkpoint(tmp_path / "cache" / "teacher.pt", "yolov8n.yaml", recorded=False)
    monkeypatch.setitem(SETTINGS, "weights_dir", str(tmp_path / "cache"))
    monkeypatch.chdir(tmp_path)
    with pytest.raises(ValueError, match=REJECTED):
        _reject_unsupported_auxiliaries({"pretrained": "teacher.pt", "distill_model": None})
    _reject_unsupported_auxiliaries({"pretrained": True, "distill_model": None})


@pytest.mark.parametrize("architecture", ["yolov10n", "yolov10x", "yolo11n", "yolo12n", "yolo26n"])
def test_supported_layers_pass_without_a_recorded_name(architecture: str) -> None:
    from ultralytics.models import YOLO

    model: Any = YOLO(f"{architecture}.yaml")
    del model.model.yaml["yaml_file"]
    reject_unsupported_architecture(model, "best.pt")


def test_exported_models_have_no_architecture_to_check() -> None:
    reject_unsupported_architecture(SimpleNamespace(model="best.onnx"), "best.onnx")


def test_packaged_weights_omit_old_models() -> None:
    manifest = load_manifest()
    assert manifest is not None
    assert not [asset.filename for asset in manifest.assets if is_unsupported_yolo(asset.filename)]
    assert {asset.archive for asset in manifest.assets} == {archive.name for archive in manifest.archives}


def test_existing_batch_table_with_old_entries_ignores_them(tmp_path: Path) -> None:
    path = tmp_path / "batch-sizes.yaml"
    path.write_text('"GPU [24 GiB]":\n  960:\n    ultralytics/yolov8n: 5\n    ultralytics/yolo11n: 3\n')
    assert [entry.model for entry in BatchSizeStore(path).load().entries] == ["ultralytics/yolo11n"]
