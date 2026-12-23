"""YOLO benchmark conversion contracts independent of the installed GPU and TensorRT."""

import sys
from pathlib import Path
from unittest.mock import Mock

import pytest

from clearml_yolo.adapters.yolo import benchmark_build


@pytest.mark.parametrize(
    ("mode", "maximum", "optimum", "message"),
    [("fp8", 4, 1, "Unsupported"), ("int8", 4, 1, "calibration"), ("fp32", 2, 4, "profile")],
)
def test_invalid_build_before_loading_sdk(tmp_path: Path, mode: str, maximum: int, optimum: int, message: str) -> None:
    with pytest.raises(ValueError, match=message):
        benchmark_build.build(None, None, [], mode, maximum, optimum, 512, tmp_path)


def test_calibrated_export_is_private_and_dynamic(monkeypatch: pytest.MonkeyPatch) -> None:
    import onnx
    import torch
    from ultralytics.nn import modules

    class Head(torch.nn.Conv2d):
        export = False

    monkeypatch.setattr(modules, "Detect", Head)
    head = Head(2, 1, 1)
    model = torch.nn.Sequential()
    model.add_module("model", torch.nn.Sequential(torch.nn.Conv2d(3, 2, 1), head))
    model.eval()
    image = torch.ones(1, 3, 8, 8)
    graph = onnx.load_model_from_string(benchmark_build._export(model, image, [image, image * 0.5], "int8"))
    onnx.checker.check_model(graph)
    assert not head.export
    assert torch.all(image == 1)
    assert graph.graph.input[0].type.tensor_type.shape.dim[0].dim_param == "batch"
    assert graph.graph.output[0].type.tensor_type.shape.dim[0].dim_param == "batch"
    ops = [node.op_type for node in graph.graph.node]
    assert ops.count("Conv") == 2
    assert ops.count("QuantizeLinear") == 1
    assert ops.count("DequantizeLinear") == 2
    scale = next(i for i in graph.graph.initializer if i.name.endswith("_scale"))
    assert onnx.numpy_helper.to_array(scale).item() == pytest.approx(0.995 / 127, rel=0.001)
    fp16 = onnx.load_model_from_string(benchmark_build._export(model, image, [], "fp16"))
    assert all(n.op_type != "QuantizeLinear" for n in fp16.graph.node)
    assert any(n.op_type == "Cast" for n in fp16.graph.node)
    with pytest.raises(ValueError, match="shape"):
        benchmark_build._export(model, image, [image[..., :4]], "int8")
    with pytest.raises(ValueError, match="INT8 scales"):
        benchmark_build._export(model, image, [image * 0], "int8")


@pytest.mark.parametrize("mode", ["tf32", "fp32", "fp16", "int8"])
def test_profile_and_precision(monkeypatch: pytest.MonkeyPatch, mode: str) -> None:
    sdk = Mock()
    monkeypatch.setitem(sys.modules, "tensorrt", sdk)
    builder = sdk.Builder.return_value
    config = builder.create_builder_config.return_value
    config.add_optimization_profile.return_value = 0
    builder.build_serialized_network.return_value = b"plan"
    shape = (1, 3, 608, 960)
    assert benchmark_build._compile(b"onnx", shape, mode, 32, 8, 512) == b"plan"
    builder.create_optimization_profile.return_value.set_shape.assert_called_once_with(
        "images", shape, (8, 3, 608, 960), (32, 3, 608, 960)
    )
    config.set_memory_pool_limit.assert_called_once_with(sdk.MemoryPoolType.WORKSPACE, 512 << 20)
    flag = config.set_flag if mode == "tf32" else config.clear_flag
    flag.assert_called_once_with(sdk.BuilderFlag.TF32)
    builder.build_serialized_network.return_value = None
    with pytest.raises(RuntimeError, match="build failed"):
        benchmark_build._compile(b"onnx", shape, mode, 32, 8, 512)
