"""Measure resident YOLO forwards on one visible CUDA device."""

import gc
import time
from collections.abc import Callable
from pathlib import Path
from threading import Event, Thread
from typing import Any

from clearml_yolo.adapters.yolo.benchmark_build import build
from clearml_yolo.adapters.yolo.benchmark_data import evaluate, prepare
from clearml_yolo.adapters.yolo.config import reject_unsupported_architecture
from clearml_yolo.core.benchmark import MIB, BenchmarkRow, BenchmarkSettings, measurement, scored

Forward = Callable[[Any], Any]


class _Memory:
    """Track additional device use including TensorRT allocations outside Torch."""

    def __init__(self, device: int, initial: int, reserve: int) -> None:
        self.device = device
        self.initial = initial
        self.reserve = reserve * MIB
        self.peak = 0
        self.stop = Event()

    def used(self) -> int:
        import torch

        free, _ = torch.cuda.mem_get_info(self.device)
        return max(0, self.initial - free)

    def poll(self) -> None:
        while not self.stop.wait(0.005):
            self.peak = max(self.peak, self.used())

    def check(self, extra: int = 0) -> None:
        if self.used() + extra >= self.initial - self.reserve:
            raise MemoryError("Insufficient GPU memory after the requested reserve")


def _runner(path: Path, memory: _Memory) -> Forward:
    import tensorrt as trt
    import torch

    logger = trt.Logger(trt.Logger.ERROR)
    runtime = trt.Runtime(logger)
    engine = runtime.deserialize_cuda_engine(path.read_bytes())
    if engine is None:
        raise RuntimeError("TensorRT engine load failed")
    memory.check(engine.device_memory_size_v2)
    context = engine.create_execution_context()
    if context is None:
        raise RuntimeError("TensorRT execution context creation failed")
    stream = torch.cuda.current_stream().cuda_stream
    output: Any = None
    bound: tuple[int, ...] = ()

    def infer(x: Any) -> Any:
        nonlocal output, bound
        # The runtime, engine and context must outlive the asynchronous enqueue.
        if not runtime or not engine:
            raise RuntimeError("TensorRT runtime unavailable")
        key = (*x.shape, x.data_ptr())
        if key != bound:
            if not context.set_input_shape("images", tuple(x.shape)):
                raise RuntimeError("Invalid TensorRT input shape")
            shape = tuple(context.get_tensor_shape("pred"))
            if output is None or tuple(output.shape) != shape:
                output = torch.empty(shape, device=x.device, dtype=torch.float32)
            if not context.set_tensor_address("images", x.data_ptr()) or not context.set_tensor_address(
                "pred", output.data_ptr()
            ):
                raise RuntimeError("TensorRT buffer binding failed")
            bound = key
        if not context.execute_async_v3(stream):
            raise RuntimeError("TensorRT enqueue failed")
        return output

    return infer


def _time(settings: BenchmarkSettings, name: str, mode: str, x: Any, infer: Forward, memory: _Memory) -> BenchmarkRow:
    import torch

    memory.peak = memory.used()
    memory.stop.clear()
    monitor = Thread(target=memory.poll)
    monitor.start()
    try:
        for _ in range(settings.warmup):
            infer(x)
        torch.cuda.synchronize()
        durations = []
        for _ in range(settings.iterations):
            start = time.perf_counter_ns()
            infer(x)
            torch.cuda.synchronize()
            durations.append((time.perf_counter_ns() - start) / 1e6)
        memory.peak = max(memory.peak, memory.used())
    finally:
        memory.stop.set()
        monitor.join()
    # Validate outside the timer, without a second full-size GPU tensor.
    result = infer(x)
    if not all(torch.isfinite(part).all().item() for part in result.split(4)):
        raise RuntimeError("Nonfinite benchmark output")
    if memory.peak >= memory.initial - memory.reserve:
        raise MemoryError("GPU memory reserve reached")
    return measurement(name, mode, len(x), durations, memory.peak / MIB)


def _accuracy(infer: Forward, batch: int, images: list[Any], targets: list[Any], classes: int) -> tuple[float, float]:
    import torch

    predictions = []
    for start in range(0, len(images), batch):
        chunk = images[start : start + batch]
        padded = chunk + [chunk[-1]] * (batch - len(chunk))
        output = infer(torch.cat(padded).cuda())[: len(chunk)].cpu()
        predictions.extend(output.split(1))
    return evaluate(predictions, targets, classes)


def _limit(settings: BenchmarkSettings, mode: str, model: Any, memory: _Memory) -> int:
    if settings.batches:
        return max(settings.batches)
    width = int(model.model[0].conv.out_channels)
    pixels = settings.height * settings.width
    # Keep the first stride-2 feature map addressable with signed 32-bit offsets.
    offset = (2**31 - 1) // (pixels // 4 * width)
    budget = (memory.initial - memory.reserve) // (pixels * (40 if mode in {"fp16", "int8"} else 56))
    return max(1, min(offset, settings.max_batch, budget, 114 if mode == "int8" else settings.max_batch))


def _build_runner(
    settings: BenchmarkSettings,
    model: Any,
    name: str,
    mode: str,
    sample: Any,
    calibration: list[Any],
    memory: _Memory,
    errors: list[str],
) -> tuple[Forward, int]:
    import torch

    maximum = _limit(settings, mode, model, memory)
    while True:
        try:
            path = build(
                model,
                sample,
                calibration,
                mode,
                maximum,
                min(settings.optimum, maximum),
                min(settings.workspace_mib, (memory.initial - memory.reserve) // MIB),
                settings.output / "engines" / name,
            )
            torch.cuda.empty_cache()
            return _runner(path, memory), maximum
        except (RuntimeError, MemoryError) as error:
            if settings.batches or maximum == 1:
                raise
            errors.append(f"{name} {mode} profile {maximum}: {error}")
        maximum = max(1, maximum // 2)
        gc.collect()
        torch.cuda.empty_cache()


def _sweep(
    settings: BenchmarkSettings,
    name: str,
    mode: str,
    images: list[Any],
    infer: Forward,
    memory: _Memory,
    maximum: int,
    errors: list[str],
) -> list[BenchmarkRow]:
    import torch

    rows: list[BenchmarkRow] = []
    for batch in settings.grid(maximum):
        try:
            frame_bytes = settings.width * settings.height * 24
            previous = rows[-1] if rows else None
            projected = (
                0 if previous is None else max(0, previous.memory_mib * MIB - memory.used()) * batch / previous.batch
            )
            memory.check(max(batch * frame_bytes, int(projected)))
            x = torch.empty((batch, 3, settings.height, settings.width), device="cuda")
            for start in range(0, batch, len(images)):
                chunk = images[: batch - start]
                x[start : start + len(chunk)].copy_(torch.cat(chunk))
            rows.append(_time(settings, name, mode, x, infer, memory))
            del x
        except (MemoryError, RuntimeError) as error:
            if not rows:
                raise
            errors.append(f"{name} {mode} stopped at batch {batch}: {error}")
            break
    return rows


def _measure(
    settings: BenchmarkSettings,
    weights: Path,
    quality: list[Path],
    calibration: list[Path],
    names: list[str],
    initial: int,
    emit: Callable[[list[BenchmarkRow], list[str]], None],
) -> None:
    import torch
    from ultralytics.models import YOLO

    detector: Any = YOLO(str(weights))
    reject_unsupported_architecture(detector, weights)
    if detector.task != "detect" or detector.names != dict(enumerate(names)):
        raise ValueError("Expected detection checkpoint with the same ordered class names as the dataset")
    model = detector.model.float().eval().fuse().cuda()
    memory = _Memory(settings.device, initial, settings.reserve_mib)

    def read(path: Path, *, labeled: bool) -> tuple[Any, Any]:
        return prepare(path, settings.height, settings.width, len(names), labeled=labeled)

    pairs = [read(path, labeled=True) for path in quality]
    images = [pair[0] for pair in pairs]
    targets = [pair[1] for pair in pairs]
    sample = images[0].cuda()

    def native(x: Any) -> Any:
        result = model(x)
        return result[0] if isinstance(result, tuple) else result

    name = weights.stem
    row = _time(settings, name, "torch", sample, native, memory)
    reference, ap50 = _accuracy(native, 1, images, targets, len(names))
    emit([scored(row, reference, ap50, None)], [])

    def converted(mode: str, errors: list[str]) -> list[BenchmarkRow]:
        calib = [read(p, labeled=False)[0] for p in calibration] if mode == "int8" else []
        infer, maximum = _build_runner(settings, model, name, mode, sample, calib, memory, errors)
        del calib
        rows = _sweep(settings, name, mode, images, infer, memory, maximum, errors)
        best = max(range(len(rows)), key=lambda i: rows[i].fps)
        ap, ap50 = _accuracy(infer, rows[best].batch, images, targets, len(names))
        rows[best] = scored(rows[best], ap, ap50, reference)
        return rows

    for mode in settings.modes:
        errors: list[str] = []
        try:
            emit(converted(mode, errors), errors)
        except (MemoryError, RuntimeError, ValueError, OSError) as error:
            emit([], [*errors, f"{name} {mode}: {error}"])
        gc.collect()
        torch.cuda.empty_cache()


def measure(
    settings: BenchmarkSettings,
    weights: Path,
    quality: list[Path],
    calibration: list[Path],
    names: list[str],
    initial: int,
    emit: Callable[[list[BenchmarkRow], list[str]], None],
) -> None:
    import torch

    with torch.cuda.device(settings.device), torch.inference_mode():
        _measure(settings, weights, quality, calibration, names, initial, emit)
