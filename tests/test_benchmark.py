"""Portable command, scoring, partial failure and memory contracts."""

from pathlib import Path
from unittest.mock import Mock

import pytest

from clearml_yolo.adapters.runtime import gpu_inventory
from clearml_yolo.adapters.yolo import benchmark as cuda
from clearml_yolo.core.benchmark import MIB, BenchmarkRow, BenchmarkSettings, measurement, scored
from clearml_yolo.entrypoints import benchmark
from clearml_yolo.entrypoints.options import parser_for


def options(*args: str) -> BenchmarkSettings:
    parsed = parser_for("cy-benchmark").parse_args(["--data", "data.yaml", "--weights", "best.pt", *args])
    return BenchmarkSettings.model_validate(vars(parsed))


@pytest.mark.parametrize(
    "args",
    [
        ("--batches", "0,1"),
        ("--batches", "16", "--max-batch", "8"),
        ("--width", "31"),
        ("--modes", "fp16", "fp16"),
        ("--weights", "a/m.pt", "b/m.pt"),
    ],
)
def test_invalid_selections(args: tuple[str, ...]) -> None:
    with pytest.raises(ValueError, match=r"Batch sizes|multiple|distinct"):
        options(*args)


def test_automatic_grid_and_explicit_sizes() -> None:
    settings = options()
    assert settings.grid(7) == [1, 2, 4, 7]
    assert options("--batches", "7,2").grid(7) == [2, 7]
    assert (settings.width, settings.height, settings.quality_limit, settings.calibration_limit) == (960, 608, 256, 128)
    assert settings.modes == ("fp32", "tf32", "fp16", "int8")


def test_accuracy_threshold_and_latency() -> None:
    row = measurement("best", "int8", 4, [1.0, 2.0, 3.0], 150)
    assert (row.p50_ms, row.fps) == (2, 2000)
    assert row.p95_ms == pytest.approx(2.9)
    assert scored(row, 0.495, 0.6, 0.5).status == "pass"
    assert scored(row, 0.494, 0.6, 0.5).status == "review"
    assert scored(row, 0.0, 0.0, 0.0).status == "review"
    assert scored(row, 0.5, 0.7, None).status == "reference"
    with pytest.raises(ValueError, match="Invalid"):
        scored(row, float("nan"), 0.7, 0.5)


def test_build_retry_same_precision(monkeypatch: pytest.MonkeyPatch) -> None:
    memory = cuda._Memory(0, 8000 * MIB, 1024)
    model = Mock()
    model.model = [Mock()]
    model.model[0].conv.out_channels = 16
    build = Mock(side_effect=[RuntimeError("profile"), Path("int8.engine")])
    monkeypatch.setattr(cuda, "build", build)
    monkeypatch.setattr(cuda, "_runner", Mock())
    errors: list[str] = []
    _, maximum = cuda._build_runner(options("--max-batch", "8"), model, "best", "int8", None, [], memory, errors)
    assert maximum == 4
    assert [call.args[3:5] for call in build.call_args_list] == [("int8", 8), ("int8", 4)]
    assert "profile" in errors[0]


def test_memory_reserve(monkeypatch: pytest.MonkeyPatch) -> None:
    memory = cuda._Memory(0, 8000 * MIB, 1024)
    monkeypatch.setattr(memory, "used", lambda: 6000 * MIB)
    memory.check(900 * MIB)
    with pytest.raises(MemoryError):
        memory.check(1000 * MIB)


def test_partial_results_exit_nonzero(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("CY_HOME", str(tmp_path))
    (tmp_path / "best.pt").touch()
    (tmp_path / "data.yaml").touch()
    device = gpu_inventory.GPUDevice(
        index=0, uuid="GPU-0", name="test", total_memory_bytes=4096 * MIB, used_memory_bytes=0, utilization=0
    )
    monkeypatch.setattr(gpu_inventory, "discover_gpus", lambda: (device,))
    monkeypatch.setattr(benchmark, "version", lambda _: "test")

    def execute(
        settings: BenchmarkSettings, path: Path, gpu: object, rows: list[object], errors: list[str], metadata: object
    ) -> None:
        rows.append(scored(measurement("best", "torch", 1, [2.0], 10), 0.3, 0.4, None))
        errors.append("engine failed")

    monkeypatch.setattr(benchmark, "_execute", execute)
    args = ["--weights", str(tmp_path / "best.pt"), "--data", str(tmp_path / "data.yaml"), "--output", "result"]
    with pytest.raises(SystemExit) as exc:
        benchmark.main(args)
    assert exc.value.code == 1
    assert "engine failed" in (tmp_path / "result" / "README.md").read_text()
    with pytest.raises(SystemExit) as exc:
        benchmark.main(args)
    assert exc.value.code == 2


def test_timing_rejects_nonfinite_batches(monkeypatch: pytest.MonkeyPatch) -> None:
    import torch

    memory = cuda._Memory(0, 8000 * MIB, 1024)
    monkeypatch.setattr(memory, "used", lambda: 10 * MIB)
    monkeypatch.setattr(torch.cuda, "synchronize", lambda: None)
    settings = options("--warmup", "1", "--iterations", "2")
    x = torch.ones((2, 1))
    row = cuda._time(settings, "best", "fp16", x, lambda value: value, memory)
    assert row.batch == 2
    assert row.memory_mib == 10
    with pytest.raises(RuntimeError, match="Nonfinite"):
        cuda._time(settings, "best", "fp16", x, lambda value: value * float("inf"), memory)


def test_telemetry_failure_retains_completed_rows(monkeypatch: pytest.MonkeyPatch) -> None:
    from unittest.mock import MagicMock

    context = MagicMock()
    reader = MagicMock()
    context.Pipe.return_value = (reader, Mock())
    reader.poll.side_effect = [True, False]
    row = measurement("best", "torch", 1, [1.0], 10)
    reader.recv.return_value = ([row], [])
    monkeypatch.setattr("multiprocessing.get_context", lambda _: context)
    monkeypatch.setattr(gpu_inventory, "gpu_states", Mock(side_effect=RuntimeError("query failed")))
    device = Mock(total_memory_bytes=4096 * MIB, used_memory_bytes=0)
    errors: list[str] = []
    rows: list[BenchmarkRow] = []
    assert not benchmark._execute(options(), Path("best.pt"), device, rows, errors, {})
    assert rows == [row]
    assert "query failed" in errors[0]
    context.Process.return_value.kill.assert_called()
