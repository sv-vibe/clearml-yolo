"""Portable inference benchmark settings, measurements and quality decisions."""

from pathlib import Path
from statistics import mean, median
from typing import Literal, Self

from pydantic import BaseModel, ConfigDict, Field, model_validator

Mode = Literal["fp32", "tf32", "fp16", "int8"]
MIB = 1024**2
_GRID = (1, 2, 4, 8, 12, 16, 24, 32, 48, 64, 96, 104, 112, 114, 128, 160, 192, 224, 256, 320, 384, 448, 512, 640, 768)


class BenchmarkSettings(BaseModel):
    model_config = ConfigDict(frozen=True, extra="forbid")
    weights: tuple[Path, ...] = Field(min_length=1)
    data: Path
    output: Path
    modes: tuple[Mode, ...] = Field(min_length=1)
    device: int = Field(ge=0)
    width: int = Field(gt=0, multiple_of=32)
    height: int = Field(gt=0, multiple_of=32)
    quality_limit: int = Field(gt=0)
    calibration_limit: int = Field(gt=0)
    quality_split: str
    calibration_split: str
    seed: int = Field(ge=0)
    batches: tuple[int, ...] | None
    max_batch: int = Field(gt=0)
    optimum: int = Field(gt=0)
    warmup: int = Field(gt=0)
    iterations: int = Field(gt=0)
    reserve_mib: int = Field(gt=0)
    workspace_mib: int = Field(gt=0)

    @model_validator(mode="after")
    def validate_selections(self) -> Self:
        if len(set(self.modes)) != len(self.modes) or len({p.stem for p in self.weights}) != len(self.weights):
            raise ValueError("Use distinct model names and modes")
        if self.batches is not None and (
            not self.batches or min(self.batches) < 1 or max(self.batches) > self.max_batch
        ):
            raise ValueError("Batch sizes must be positive and within --max-batch")
        return self

    def grid(self, ceiling: int) -> list[int]:
        if self.batches:
            return sorted(n for n in self.batches if n <= ceiling)
        return sorted({ceiling, *(n for n in _GRID if n <= ceiling)})


class BenchmarkRow(BaseModel):
    model_config = ConfigDict(frozen=True, allow_inf_nan=False)
    model: str
    mode: str
    batch: int = Field(gt=0)
    p50_ms: float = Field(gt=0)
    p95_ms: float = Field(gt=0)
    fps: float = Field(gt=0)
    memory_mib: float = Field(ge=0)
    map50_95: float | None = None
    map50: float | None = None
    reference_map: float | None = None
    status: str = "measured"


def measurement(model: str, mode: str, batch: int, times: list[float], memory: float) -> BenchmarkRow:
    ordered = sorted(times)
    index = 0.95 * (len(times) - 1)
    lower = int(index)
    upper = min(lower + 1, len(times) - 1)
    return BenchmarkRow(
        model=model,
        mode=mode,
        batch=batch,
        p50_ms=median(times),
        p95_ms=ordered[lower] + (ordered[upper] - ordered[lower]) * (index - lower),
        fps=1000 * batch / mean(times),
        memory_mib=memory,
    )


def scored(row: BenchmarkRow, ap: float, ap50: float, reference: float | None) -> BenchmarkRow:
    if not (0 <= ap <= 1 and 0 <= ap50 <= 1):
        raise ValueError("Invalid detection quality")
    threshold = 0.005 if row.mode in {"int8", "fp16"} else 0.001
    status = (
        "reference"
        if reference is None
        else "pass"
        if reference > 0 and ap > 0 and ap >= reference - threshold
        else "review"
    )
    return row.model_copy(update={"map50_95": ap, "map50": ap50, "reference_map": reference, "status": status})
