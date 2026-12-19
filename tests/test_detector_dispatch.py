"""Native workers and checkpoints use the same operation owner."""

from contextlib import nullcontext
from importlib import import_module
from pathlib import Path
from unittest.mock import Mock
from uuid import uuid4

import pytest

from clearml_yolo.adapters.integrations import probe_worker, training_worker
from clearml_yolo.adapters.integrations.native_backend import native_backend
from clearml_yolo.application.training_workers import ProbeRankResult, TrainingWorkerRequest
from clearml_yolo.core.models import model_preset
from test_batch_probe import _profile, _request
from test_fasterrcnn_backend import _prepared


@pytest.mark.parametrize("name", ["ultralytics", "unknown"])
def test_no_implicit_fasterrcnn_fallback(name: str) -> None:
    with pytest.raises(ValueError, match="Unsupported described detector"):
        native_backend(name)


@pytest.mark.parametrize("preset", ["rfdetr/small", "deimv2/s", "fasterrcnn/resnet50_fpn", "fcos/resnet50_fpn"])
def test_workers_resolve_native_family(preset: str, tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    config = model_preset(preset)
    config.train.batch = 4
    name = config.backend
    family = "deim" if name == "deimv2" else name
    owner = import_module(f"clearml_yolo.adapters.{family}.backend")
    assert native_backend(name) is owner

    train = Mock()
    monkeypatch.setattr(owner, "train", train)
    rank = Mock(side_effect=lambda **_: nullcontext())
    monkeypatch.setattr(training_worker, "native_rank", rank)
    request = TrainingWorkerRequest(
        token=uuid4().hex, config=config, prepared=_prepared(tmp_path), output=tmp_path, world_size=2
    )
    training_worker._execute(request, 1, lambda *_: None)
    rank.assert_called_once_with(initialize=name != "rfdetr")
    train.assert_called_once()
    assert train.call_args.args[0].train.device == 1

    batch = _request(tmp_path).model_copy(update={"profile": _profile(preset), "config": config})
    path = tmp_path / "request.json"
    path.write_text(batch.model_dump_json())
    rank.reset_mock()
    monkeypatch.setenv("LOCAL_RANK", "0")
    monkeypatch.setattr(probe_worker, "native_rank", rank)
    monkeypatch.setattr(probe_worker, "reserve_cuda_memory", Mock())
    probe = Mock(return_value=ProbeRankResult(token=batch.token, rank=0, status="success"))
    probe_module = family if name in {"rfdetr", "deimv2"} else "torchvision"
    monkeypatch.setattr(import_module(f"clearml_yolo.adapters.{probe_module}.probe"), "probe", probe)
    assert probe_worker.run(path) == 0
    rank.assert_called_once_with(initialize=name != "rfdetr")
    if probe_module == "torchvision":
        model_module = import_module(f"clearml_yolo.adapters.{family}.model")
        probe.assert_called_once_with(
            batch, build_model=model_module.build_model, label_offset=int(name == "fasterrcnn")
        )
    else:
        probe.assert_called_once_with(batch)


@pytest.mark.parametrize("family", ["fcos", "fasterrcnn"])
def test_foreground_endpoints_round_trip(family: str, tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    import json

    import torch

    from clearml_yolo.adapters.torchvision import inference
    from clearml_yolo.adapters.torchvision.data import CocoDataset
    from clearml_yolo.core.models import CheckpointMetadata, PredictSettings, Preprocessing

    model = import_module(f"clearml_yolo.adapters.{family}.model")
    annotations = _prepared(tmp_path).data.parent / "valid" / "_annotations.coco.json"
    payload = json.loads(annotations.read_text())
    payload["categories"].append({"id": 1, "name": "last"})
    payload["annotations"].append(dict(payload["annotations"][0], id=2, category_id=1))
    annotations.write_text(json.dumps(payload))
    names = ("класс-01", "last")
    dataset = CocoDataset(annotations, names, label_offset=model.detector_recipe()["label_offset"])
    _, target = dataset[0]
    assert target["labels"].tolist() == ([0, 1] if family == "fcos" else [1, 2])

    detector = Mock(return_value=[{**target, "scores": torch.ones(2)}])
    detector.to.return_value.eval.return_value = detector
    monkeypatch.setattr(model, "build_model", Mock(return_value=detector))
    monkeypatch.setattr(inference, "checkpoint_state", lambda _: {})
    config = model_preset(f"{family}/resnet50_fpn")
    metadata = CheckpointMetadata(
        backend=config.backend,
        preset=config.preset,
        class_names=names,
        preprocessing=Preprocessing(resize="letterbox", size=128),
        dependencies={},
    )
    paths = [str(annotations.parent / "object.png")]
    rows = native_backend(family).predict(config, metadata, tmp_path / "weights", paths, PredictSettings(device="cpu"))
    assert rows["instance_label"].tolist() == list(names)
