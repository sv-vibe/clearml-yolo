"""D-FINE shares the DEIM solver adapter but keeps its own source, weights and preprocessing."""

import json
from importlib.resources import files
from pathlib import Path
from types import SimpleNamespace
from typing import Any

import pytest

from clearml_yolo.adapters.assets.archive import source_manifest
from clearml_yolo.adapters.deim import backend
from clearml_yolo.adapters.deim.assets import dfine_backbone_asset, source_asset
from clearml_yolo.adapters.deim.family import DEIMV2, DFINE, solver_family
from clearml_yolo.core.assets import DFINE_REVISION, SOURCE_TREES
from clearml_yolo.core.models import (
    PRESETS,
    CheckpointMetadata,
    ModelConfig,
    PredictSettings,
    Preprocessing,
    TrainSettings,
)


def test_dfine_uses_the_original_permissive_source() -> None:
    spec = source_asset("dfine-source")
    assert spec.canonical_url == f"https://github.com/Peterande/D-FINE/archive/{DFINE_REVISION}.tar.gz"
    assert spec.revision == DFINE_REVISION
    manifest = source_manifest("dfine-source")
    assert "LICENSE" in manifest
    assert "src/zoo/dfine/dfine_decoder.py" in manifest
    assert all(DFINE.config.format(preset=preset) in manifest for preset in PRESETS["dfine"])


@pytest.mark.parametrize("kind", list(SOURCE_TREES))
def test_every_source_tree_ships_its_manifest(kind: Any) -> None:
    tree = SOURCE_TREES[kind]
    raw = json.loads(files("clearml_yolo.adapters.assets").joinpath(tree.manifest).read_text())
    assert f"{tree.package}/__init__.py" in raw


@pytest.mark.parametrize(("preset", "name"), [("n", "B0"), ("s", "B0"), ("m", "B2"), ("l", "B4"), ("x", "B5")])
def test_dfine_backbones_are_checksum_pinned(preset: str, name: str) -> None:
    spec = dfine_backbone_asset(preset)
    assert spec.filename == f"PPHGNetV2_{name}_stage1.pth"
    assert spec.checksum is not None
    assert len(spec.checksum) == 64
    assert spec.override == "model.train.backbone_weights"


def test_loading_a_source_forgets_the_previous_preset(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    from clearml_yolo.adapters.deim import source

    for name, content in {
        "": "",
        # Upstream accumulates every preset in this default for the life of the process.
        "core": "def load_config(update, cfg=dict()):\n    cfg.update(update)\n    return cfg\n",
        "solver": "",
    }.items():
        package = tmp_path / "src" / name
        package.mkdir(exist_ok=True)
        (package / "__init__.py").write_text(content)
    monkeypatch.setattr(source, "validate_checkout", lambda *_: None)
    core, _ = source.load_source(tmp_path, "dfine-source")
    assert core.load_config({"decoder": 512}) == {"decoder": 512}
    again, _ = source.load_source(tmp_path, "dfine-source")
    assert again is core
    assert again.load_config({"encoder": 1}) == {"encoder": 1}


def test_raw_comparison_reference_rejects_unusable_size() -> None:
    from clearml_yolo.application.contracts import ModelRef

    values = {
        "source": "local",
        "weights": "n.pth",
        "label": "n",
        "backend": "dfine",
        "preset": "n",
        "class_names": ["a"],
        "thresholds": {"a": 0.5},
    }
    native = {"resize": "stretch", "mean": [0, 0, 0], "std": [1, 1, 1]}
    ModelRef.model_validate(values | {"preprocessing": native | {"size": 640}})
    with pytest.raises(ValueError, match="at least 256"):
        ModelRef.model_validate(values | {"preprocessing": native | {"size": 128}})


@pytest.mark.parametrize(
    ("preset", "values", "message"),
    [
        ("n", {"train": {"imgsz": 128}}, "at least 256"),
        ("n", {"predict": {"imgsz": [256, 224]}}, "at least 256"),
        ("s", {"train": {"imgsz": 500}}, "divisible by 32"),
        ("s", {"train": {"imgsz": [640, 480]}}, "square"),
        ("l", {"train": {"pretrained": False}}, "random initialization"),
    ],
)
def test_dfine_rejects_unusable_settings_in_configuration(preset: str, values: dict[str, Any], message: str) -> None:
    with pytest.raises(ValueError, match=message):
        ModelConfig.model_validate({"backend": "dfine", "preset": preset, **values})


def test_dfine_accepts_supported_sizes_and_initialization() -> None:
    ModelConfig.model_validate({"backend": "dfine", "preset": "s", "train": {"imgsz": 128, "pretrained": False}})
    ModelConfig.model_validate({"backend": "dfine", "preset": "n", "predict": {"imgsz": [256, 640]}})
    weights = {"pretrained": False, "backbone_weights": "backbone.pth"}
    ModelConfig.model_validate({"backend": "dfine", "preset": "x", "train": weights})


def test_unrelated_backend_has_no_solver_family() -> None:
    assert solver_family("deimv2") is DEIMV2
    with pytest.raises(ValueError, match="rfdetr"):
        solver_family("rfdetr")


def _native() -> SimpleNamespace:
    return SimpleNamespace(
        yaml_cfg={
            "HGNetv2": {"pretrained": True},
            "optimizer": {
                "lr": 0.0008,
                "weight_decay": 1.0,
                "params": [{"params": "backbone", "lr": 0.0004}, {"params": "norm", "weight_decay": 0.0}],
            },
        },
        model=SimpleNamespace(),
    )


@pytest.fixture
def configured(monkeypatch: pytest.MonkeyPatch) -> tuple[SimpleNamespace, list[str]]:
    native, paths = _native(), []

    def yaml_config(path: str, **_kwargs: Any) -> Any:
        paths.append(path)
        return native

    solver = SimpleNamespace(__package__="private.src.solver")
    monkeypatch.setattr(backend, "load_source", lambda *_: (SimpleNamespace(YAMLConfig=yaml_config), solver))
    monkeypatch.setattr(
        "clearml_yolo.adapters.deim.backend.importlib.import_module",
        lambda _: SimpleNamespace(setup_seed=lambda _seed: None),
    )
    return native, paths


def test_dfine_recipe_keeps_group_ratios_and_never_downloads(
    tmp_path: Path, configured: tuple[SimpleNamespace, list[str]]
) -> None:
    native, paths = configured
    config = ModelConfig(
        backend="dfine",
        preset="n",
        source_dir=tmp_path,
        train=TrainSettings(pretrained=False, device="cpu", epochs=7, lr=0.0001, weight_decay=0.003),
    )
    backend.training_configuration(config, ("a",), tmp_path / "out")
    assert paths == [str(tmp_path / "configs/dfine/dfine_hgnetv2_n_coco.yml")]
    # The upstream backbone branch downloads and exits the process on failure.
    assert native.yaml_cfg["HGNetv2"]["pretrained"] is False
    assert native.yaml_cfg["epochs"] == native.epochs == 7
    optimizer = native.yaml_cfg["optimizer"]
    assert (optimizer["lr"], optimizer["weight_decay"]) == (0.0001, 0.003)
    assert optimizer["params"][0]["lr"] == pytest.approx(0.00005)
    assert "lr" not in optimizer["params"][1]


def test_dfine_backbone_loads_strictly(tmp_path: Path, configured: tuple[SimpleNamespace, list[str]]) -> None:
    import torch

    native, _ = configured
    native.model.backbone = torch.nn.Linear(2, 2)
    weights = tmp_path / "backbone.pth"
    expected = {"weight": torch.ones(2, 2), "bias": torch.ones(2)}
    torch.save(expected, weights)
    config = ModelConfig(
        backend="dfine",
        preset="s",
        source_dir=tmp_path,
        train=TrainSettings(device="cpu", backbone_weights=weights),
    )
    backend.training_configuration(config, ("a",), tmp_path / "out")
    assert torch.equal(native.model.backbone.weight, expected["weight"])
    torch.save({"weight": torch.ones(2, 2)}, weights)
    with pytest.raises(RuntimeError, match="Missing key"):
        backend.training_configuration(config, ("a",), tmp_path / "out")


@pytest.mark.parametrize("changed", ["encoder.weight", "backbone.weight"])
def test_dfine_full_weights_must_match_the_preset(tmp_path: Path, changed: str) -> None:
    import torch

    current = {
        "backbone.weight": torch.zeros(2),
        "encoder.weight": torch.zeros(2),
        "decoder.enc_score_head.weight": torch.zeros(3, 2),
        "decoder.dec_score_head.0.bias": torch.zeros(3),
        "decoder.denoising_class_embed.weight": torch.zeros(4, 2),
        "decoder.anchors": torch.zeros(1, 5, 4),
    }
    model = SimpleNamespace(state_dict=lambda: current)
    pretrained = {
        "backbone.weight": torch.ones(2),
        "encoder.weight": torch.ones(2),
        "decoder.enc_score_head.weight": torch.ones(80, 2),
        "decoder.dec_score_head.0.bias": torch.ones(80),
        "decoder.denoising_class_embed.weight": torch.ones(81, 2),
        "decoder.anchors": torch.ones(1, 9, 4),
    }
    weights = tmp_path / "full.pth"
    torch.save({"model": pretrained}, weights)
    backend._validate_complete_tuning(model, weights)
    torch.save({"model": pretrained | {changed: torch.ones(7)}}, weights)
    with pytest.raises(ValueError, match=f"selected preset.*{changed}"):
        backend._validate_complete_tuning(model, weights)


def test_checkpoint_loading_replaces_only_size_derived_anchors(tmp_path: Path) -> None:
    import torch

    class Decoder(torch.nn.Module):
        anchors: torch.Tensor

        def __init__(self, length: int) -> None:
            super().__init__()
            self.head = torch.nn.Linear(2, 2)
            self.register_buffer("anchors", torch.full((length,), float(length)))

    class Model(torch.nn.Module):
        def __init__(self, length: int) -> None:
            super().__init__()
            self.decoder = Decoder(length)

    trained, model = Model(4), Model(9)
    weights = tmp_path / "best.pth"
    torch.save({"ema": {"module": trained.state_dict()}}, weights)
    backend._load_weights(model, weights)
    assert torch.equal(model.decoder.head.weight, trained.decoder.head.weight)
    assert model.decoder.anchors.shape == (9,)
    torch.save({"model": {"decoder.anchors": torch.zeros(4)}}, weights)
    with pytest.raises(RuntimeError, match="Missing key"):
        backend._load_weights(model, weights)


def test_dfine_rejects_imagenet_normalized_checkpoint_metadata() -> None:
    def descriptor(**values: Any) -> CheckpointMetadata:
        return CheckpointMetadata(
            backend="dfine",
            preset="s",
            class_names=("a",),
            preprocessing=Preprocessing(resize="stretch", size=128, **values),
        )

    config = ModelConfig(backend="dfine", preset="s")
    with pytest.raises(ValueError, match=r"mean=\[0,0,0\]"):
        backend.predict(config, descriptor(), Path("unused.pth"), [], PredictSettings())
    native = descriptor(mean=DFINE.mean, std=DFINE.std)
    assert backend.predict(config, native, Path("unused.pth"), [], PredictSettings()).empty
