"""Build dynamic-batch YOLO engines from a private export copy."""

from contextlib import ExitStack
from copy import deepcopy
from io import BytesIO
from pathlib import Path
from typing import Any

from clearml_yolo.adapters.storage.filesystem import write_path

_INT8_MAX = 127
_WEIGHTED = {"Conv", "MatMul", "Gemm"}


def _activation_scales(model: Any, calibration: list[Any], shape: tuple[int, ...]) -> dict[str, float]:
    """Collect per-image maxima before the detection head, with one live image at a time."""
    import torch

    maxima: dict[str, list[Any]] = {}

    def record(name: str) -> Any:
        def collect(_module: Any, inputs: tuple[Any, ...]) -> None:
            maxima.setdefault(name, []).append(inputs[0].detach().abs().amax())

        return collect

    with ExitStack() as stack:
        device = next(model.parameters()).device
        head = set(model.model[-1].modules())
        for name, layer in model.named_modules():
            if isinstance(layer, torch.nn.Conv2d) and layer not in head:
                stack.callback(layer.register_forward_pre_hook(record(f"{name}.weight")).remove)
        for image in calibration:
            if tuple(image.shape) != shape:
                raise ValueError("Calibration images must match the export sample shape")
            model(image.to(device))
    return {name: torch.stack(values).float().quantile(0.99).item() / _INT8_MAX for name, values in maxima.items()}


def _int8_inputs(graph: Any, nodes: list[Any], prefix: str, weight: Any, scale: float) -> tuple[str, str]:
    """Quantize activations symmetrically and weights by output channel."""
    import numpy as np
    from onnx import helper, numpy_helper

    values = numpy_helper.to_array(weight)
    scales = np.maximum(np.abs(values).max(axis=(1, 2, 3)) / _INT8_MAX, 1e-7)
    activation = np.array(scale, dtype=np.float16)
    channels = scales.astype(np.float16)
    if not (np.isfinite(activation) and activation > 0 and np.isfinite(channels).all() and (channels > 0).all()):
        raise ValueError(f"Unrepresentable INT8 scales for {weight.name}")
    quantized = np.rint(values / scales[:, None, None, None]).clip(-_INT8_MAX, _INT8_MAX).astype(np.int8)
    graph.initializer.extend(
        [
            numpy_helper.from_array(activation, prefix + "scale"),
            numpy_helper.from_array(np.array(0, dtype=np.int8), prefix + "zero"),
            numpy_helper.from_array(channels, prefix + "channels"),
            numpy_helper.from_array(quantized, prefix + "weights"),
        ]
    )
    params = [prefix + "scale", prefix + "zero"]
    nodes.extend(
        [
            helper.make_node("QuantizeLinear", [prefix + "0", *params], [prefix + "q"]),
            helper.make_node("DequantizeLinear", [prefix + "q", *params], [prefix + "x"]),
            helper.make_node("DequantizeLinear", [prefix + "weights", prefix + "channels"], [prefix + "w"], axis=0),
        ]
    )
    return prefix + "x", prefix + "w"


def _lower(graph: Any, scales: dict[str, float] | None) -> None:
    """Keep graph I/O and decode in float. Restrict explicit INT8 to calibrated Conv nodes."""
    import onnx

    weights = {item.name: item for item in graph.initializer}
    nodes: list[Any] = []
    used: set[str] = set()
    for index, node in enumerate(graph.node):
        if node.op_type not in _WEIGHTED:
            nodes.append(node)
            continue
        prefix = f"cy_bench_{index}_"
        key = node.input[1]
        quantize = scales is not None and node.op_type == "Conv" and key in scales
        for position, source in enumerate(node.input):
            if not source or (quantize and position == 1):
                continue
            target = prefix + str(position)
            nodes.append(onnx.helper.make_node("Cast", [source], [target], to=onnx.TensorProto.FLOAT16))
            node.input[position] = target
        if quantize and scales is not None:
            if key not in weights:
                raise ValueError(f"Missing convolution initializer {key}")
            node.input[0], node.input[1] = _int8_inputs(graph, nodes, prefix, weights[key], scales[key])
            used.add(key)
        output = node.output[0]
        node.output[0] = prefix + "out"
        nodes.extend([node, onnx.helper.make_node("Cast", [node.output[0]], [output], to=onnx.TensorProto.FLOAT)])
    if scales is not None and (not used or used != scales.keys()):
        raise ValueError("INT8 calibration does not match the exported convolution weights")
    del graph.node[:]
    graph.node.extend(nodes)


def _export(model: Any, sample: Any, calibration: list[Any], mode: str) -> bytes:
    import onnx
    import torch
    from ultralytics.nn.modules import Detect

    detector = deepcopy(model).eval().float()
    if not isinstance(detector.model[-1], Detect):
        raise TypeError("A YOLO detection head is required")
    with torch.no_grad():
        scales = _activation_scales(detector, calibration, tuple(sample.shape)) if mode == "int8" else None
        detector.cpu()
        head: Any = detector.model[-1]
        head.export = True
        head.format = "onnx"
        head.dynamic = False
        image = sample.detach().cpu().clone()
        detector(image)
        stream = BytesIO()
        torch.onnx.export(
            detector,
            image,
            stream,  # type: ignore[arg-type]  # The legacy dynamo=False exporter accepts binary streams.
            dynamic_axes={"images": {0: "batch"}, "pred": {0: "batch"}},
            opset_version=19 if mode == "int8" else 17,
            dynamo=False,
            input_names=["images"],
            output_names=["pred"],
        )
    if mode in {"fp32", "tf32"}:
        return stream.getvalue()
    graph = onnx.load_model_from_string(stream.getvalue())
    _lower(graph.graph, scales)
    return bytes(graph.SerializeToString())


def _compile(
    payload: bytes, shape: tuple[int, ...], mode: str, maximum: int, optimum: int, workspace_mib: int
) -> bytes:
    import tensorrt as trt

    logger = trt.Logger(trt.Logger.ERROR)
    builder = trt.Builder(logger)
    network = builder.create_network(0)
    parser = trt.OnnxParser(network, logger)
    if not parser.parse(payload):
        errors = "\n".join(str(parser.get_error(i)) for i in range(parser.num_errors))
        raise RuntimeError(f"TensorRT could not parse YOLO graph: {errors}")
    config = builder.create_builder_config()
    config.set_memory_pool_limit(trt.MemoryPoolType.WORKSPACE, workspace_mib << 20)
    config.builder_optimization_level = 1
    profile = builder.create_optimization_profile()
    profile.set_shape("images", shape, (optimum, *shape[1:]), (maximum, *shape[1:]))
    if config.add_optimization_profile(profile) < 0:
        raise RuntimeError("TensorRT rejected the benchmark profile")
    if mode == "tf32":
        config.set_flag(trt.BuilderFlag.TF32)
    else:
        config.clear_flag(trt.BuilderFlag.TF32)
    plan = builder.build_serialized_network(network, config)
    if plan is None:
        raise RuntimeError(f"TensorRT {mode} build failed for batch range 1..{maximum}")
    return bytes(plan)


def build(
    model: Any,
    sample: Any,
    calibration: list[Any],
    mode: str,
    maximum: int,
    optimum: int,
    workspace_mib: int,
    directory: Path,
) -> Path:
    if mode not in {"fp32", "tf32", "fp16", "int8"}:
        raise ValueError(f"Unsupported TensorRT mode: {mode}")
    if mode == "int8" and not calibration:
        raise ValueError("INT8 requires calibration images")
    if not 1 <= optimum <= maximum or workspace_mib < 1:
        raise ValueError("Invalid benchmark profile or workspace")
    path = write_path(directory / f"{mode}.engine")
    payload = _export(model, sample, calibration, mode)
    plan = _compile(payload, tuple(sample.shape), mode, maximum, optimum, workspace_mib)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(plan)
    return path
