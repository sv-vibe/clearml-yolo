"""Run isolated local YOLO inference benchmarks without a tracking service."""

import multiprocessing
import os
import subprocess  # noqa: S404 - classify failures from GPU discovery
import sys
from collections.abc import Sequence
from datetime import UTC, datetime
from importlib.metadata import PackageNotFoundError, version
from multiprocessing.connection import Connection
from pathlib import Path

from clearml_yolo.adapters.runtime.gpu_inventory import GPUDevice
from clearml_yolo.core.benchmark import MIB, BenchmarkRow, BenchmarkSettings
from clearml_yolo.core.yolo_generations import reject_unsupported_yolo
from clearml_yolo.entrypoints.options import parser_for


def _worker(pipe: Connection, settings: BenchmarkSettings, weight: Path, initial: int) -> None:
    from clearml_yolo.adapters.yolo.benchmark import measure
    from clearml_yolo.adapters.yolo.benchmark_data import class_names, samples

    def send(rows: list[BenchmarkRow], errors: list[str]) -> None:
        pipe.send((rows, errors))

    with pipe:
        os.environ["YOLO_AUTOINSTALL"] = "false"
        os.environ.setdefault("YOLO_CONFIG_DIR", str(settings.output / ".config"))
        try:
            quality, calibration = samples(
                settings.data,
                settings.quality_split,
                settings.calibration_split,
                settings.quality_limit,
                settings.calibration_limit if "int8" in settings.modes else 0,
                settings.seed,
            )
            pipe.send((len(quality), len(calibration)))
            measure(settings, weight, quality, calibration, class_names(settings.data), initial, send)
        except (ImportError, RuntimeError, ValueError, TypeError, OSError, MemoryError) as error:
            send([], [f"{weight.name}: {error}"])


def _execute(
    settings: BenchmarkSettings,
    weight: Path,
    device: GPUDevice,
    rows: list[BenchmarkRow],
    errors: list[str],
    metadata: dict[str, object],
) -> bool:
    from clearml_yolo.adapters.runtime.gpu_inventory import gpu_states

    context = multiprocessing.get_context("spawn")
    reader, writer = context.Pipe(duplex=False)
    initial = device.total_memory_bytes - device.used_memory_bytes
    worker = context.Process(target=_worker, args=(writer, settings, weight, initial))
    worker.start()
    writer.close()
    try:
        with reader:
            while True:
                if reader.poll(0.1):
                    try:
                        result, notes = reader.recv()
                    except EOFError:
                        break
                    if isinstance(result, int):
                        metadata["sample_counts"] = {"quality": result, "calibration": notes}
                    else:
                        rows.extend(result)
                        errors.extend(notes)
                else:
                    try:
                        state = gpu_states().get(device.uuid)
                    except (OSError, ValueError, RuntimeError, subprocess.SubprocessError) as error:
                        errors.append(f"{weight.name}: GPU telemetry failed: {error}")
                        worker.kill()
                        return False
                    if state is None or state.free_bytes < settings.reserve_mib * MIB:
                        errors.append(f"{weight.name}: unavailable GPU telemetry or VRAM reserve breached")
                        worker.kill()
                        return False
    finally:
        worker.join(timeout=5)
        if worker.is_alive():
            worker.kill()
            worker.join()
    if worker.exitcode:
        errors.append(f"{weight.name}: worker exited with code {worker.exitcode}")
        return False
    return True


def _run(settings: BenchmarkSettings) -> bool:
    from clearml_yolo.adapters.reporting.benchmark import write_report
    from clearml_yolo.adapters.runtime.gpu_inventory import discover_gpus
    from clearml_yolo.adapters.storage.filesystem import cy_home, write_path

    for path in settings.weights:
        if path.suffix != ".pt" or not path.is_file() or path.stem in {".", ".."}:
            raise ValueError(f"Expected a local .pt checkpoint: {path}")
        reject_unsupported_yolo(path)
    if not settings.data.is_file():
        raise ValueError(f"Missing dataset YAML: {settings.data}")
    devices = discover_gpus()
    if settings.device >= len(devices):
        raise ValueError("Select an available logical CUDA device")
    gpu = devices[settings.device]
    if gpu.used_memory_bytes + settings.reserve_mib * MIB >= gpu.total_memory_bytes:
        raise ValueError("No free GPU memory beyond --reserve-mib")
    versions = {key: version(key) for key in ("cy-training-pipelines", "torch", "ultralytics", "tensorrt-cu13")}
    directory = write_path(cy_home() / settings.output)
    directory.mkdir(parents=True, exist_ok=False)
    settings = settings.model_copy(update={"output": directory})
    errors: list[str] = []
    rows: list[BenchmarkRow] = []
    metadata: dict[str, object] = {
        "started": datetime.now(UTC).isoformat(),
        "versions": versions,
        "gpu": gpu.name,
        "total_mib": gpu.total_memory_bytes / MIB,
        "initial_used_mib": gpu.used_memory_bytes / MIB,
        "settings": settings.model_dump(mode="json", exclude={"data", "weights", "output"}),
        "dataset": settings.data.name,
        "errors": errors,
    }
    healthy = True
    for path in settings.weights:
        sys.stderr.write(f"Benchmarking {path.name} on {gpu.name}\n")
        healthy = _execute(settings, path, gpu, rows, errors, metadata) and healthy
        write_report(directory, rows, metadata)
    sys.stdout.write(f"{directory / 'comparison.html'}\n")
    for error in errors:
        sys.stderr.write(f"{error}\n")
    complete = {(row.model, row.mode) for row in rows if row.map50_95 is not None}
    if settings.batches and len(rows) != len(settings.weights) * (1 + len(settings.modes) * len(settings.batches)):
        return False
    return healthy and all(
        (path.stem, mode) in complete for path in settings.weights for mode in ("torch", *settings.modes)
    )


def main(argv: Sequence[str] | None = None) -> None:
    parser = parser_for("cy-benchmark")
    args = parser.parse_args(argv)
    from clearml_yolo.adapters.runtime.bootstrap import runtime_environment

    try:
        options = BenchmarkSettings.model_validate(vars(args))
        with runtime_environment():
            success = _run(options)
    except PackageNotFoundError as error:
        parser.error(f"{error}. Install cy-training-pipelines[tensorrt]")
    except (OSError, ValueError, RuntimeError, subprocess.SubprocessError) as error:
        parser.error(str(error))
    if not success:
        raise SystemExit(1)
