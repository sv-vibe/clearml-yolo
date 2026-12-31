"""Inert declarations for utility command parsing and help."""

import argparse
import math
import sys
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Protocol, override


@dataclass(frozen=True)
class OptionDeclaration:
    flags: tuple[str, ...]
    kwargs: dict[str, Any]


def integer_list(value: str) -> tuple[int, ...]:
    try:
        result = tuple(int(part.strip()) for part in value.split(","))
    except ValueError as error:
        raise argparse.ArgumentTypeError("Use comma-separated integer values") from error
    if not result or len(set(result)) != len(result) or min(result) < 0:
        raise argparse.ArgumentTypeError("Values must be unique nonnegative integers")
    return result


def positive_int(value: str) -> int:
    try:
        result = int(value)
    except ValueError as error:
        raise argparse.ArgumentTypeError(f"invalid integer value: {value!r}") from error
    if result <= 0:
        raise argparse.ArgumentTypeError(f"must be greater than 0, got {value}")
    return result


def positive_float(value: str) -> float:
    try:
        result = float(value)
    except ValueError as error:
        raise argparse.ArgumentTypeError(f"invalid number: {value!r}") from error
    if not math.isfinite(result) or result <= 0:
        raise argparse.ArgumentTypeError(f"must be a finite number greater than 0, got {value}")
    return result


def unit_fraction(value: str) -> float:
    result = positive_float(value)
    if result > 1:
        raise argparse.ArgumentTypeError(f"must be greater than 0 and at most 1, got {value}")
    return result


_HELP = OptionDeclaration(
    ("-h", "--help"),
    {"action": "help", "default": argparse.SUPPRESS, "help": "show this help message and exit"},
)

OPTION_DECLARATIONS: dict[str, tuple[OptionDeclaration, ...]] = {
    "cy-init-config": (
        _HELP,
        OptionDeclaration(
            ("directory",),
            {"help": "directory for example YAML configurations"},
        ),
        OptionDeclaration(
            ("--command",),
            {
                "choices": (
                    "cy",
                    "cy-train",
                    "cy-predict",
                    "cy-val",
                    "cy-metrics",
                    "cy-report",
                    "cy-compare",
                    "cy-ground-truth",
                    "cy-export",
                ),
                "default": "cy",
                "help": "execution command to configure (default: cy)",
            },
        ),
        OptionDeclaration(
            ("--force",),
            {"action": "store_true", "help": "overwrite existing example files"},
        ),
        OptionDeclaration(
            ("--model",),
            {"help": "model preset (default: ultralytics; Faster R-CNN for cy-export)"},
        ),
        OptionDeclaration(
            ("--from-mmdet",),
            {
                "type": Path,
                "metavar": "CONFIG",
                "help": "migrate this MMDetection 3.x config; with cy or cy-train",
            },
        ),
    ),
    "cy-dedup": (
        _HELP,
        OptionDeclaration(
            ("directory",),
            {
                "nargs": "?",
                "type": Path,
                "help": ("cache to scan (default: CY_HOME/.cache or .cache in the current directory)"),
            },
        ),
        OptionDeclaration(
            ("--dry-run",),
            {
                "action": "store_true",
                "help": "report duplicate candidates without creating or replacing files",
            },
        ),
    ),
    "cy-benchmark": (
        _HELP,
        OptionDeclaration(
            ("--weights",),
            {"type": Path, "nargs": "+", "required": True, "help": "local YOLO detection checkpoints (.pt)"},
        ),
        OptionDeclaration(("--data",), {"type": Path, "required": True, "help": "local YOLO dataset YAML"}),
        OptionDeclaration(
            ("--output",), {"type": Path, "default": Path("benchmarks/run"), "help": "new directory under CY_HOME"}
        ),
        OptionDeclaration(
            ("--modes",),
            {
                "nargs": "+",
                "choices": ("fp32", "tf32", "fp16", "int8"),
                "default": ("fp32", "tf32", "fp16", "int8"),
                "help": "TensorRT modes (default: all)",
            },
        ),
        OptionDeclaration(
            ("--batches",), {"type": integer_list, "help": "comma-separated sizes instead of the automatic grid"}
        ),
        OptionDeclaration(
            ("--device",), {"type": int, "default": 0, "help": "visible CUDA index (default: %(default)s)"}
        ),
        OptionDeclaration(
            ("--width",), {"type": positive_int, "default": 960, "help": "canvas width (default: %(default)s)"}
        ),
        OptionDeclaration(
            ("--height",), {"type": positive_int, "default": 608, "help": "canvas height (default: %(default)s)"}
        ),
        OptionDeclaration(
            ("--quality-limit",),
            {"type": positive_int, "default": 256, "help": "maximum labeled images (default: %(default)s)"},
        ),
        OptionDeclaration(
            ("--calibration-limit",),
            {"type": positive_int, "default": 128, "help": "maximum INT8 calibration images (default: %(default)s)"},
        ),
        OptionDeclaration(
            ("--quality-split",), {"type": str, "default": "val", "help": "evaluation split (default: %(default)s)"}
        ),
        OptionDeclaration(
            ("--calibration-split",), {"type": str, "default": "train", "help": "INT8 split (default: %(default)s)"}
        ),
        OptionDeclaration(("--seed",), {"type": int, "default": 42, "help": "sample seed (default: %(default)s)"}),
        OptionDeclaration(
            ("--max-batch",), {"type": positive_int, "default": 1024, "help": "batch ceiling (default: %(default)s)"}
        ),
        OptionDeclaration(
            ("--optimum",),
            {"type": positive_int, "default": 16, "help": "preferred TensorRT batch (default: %(default)s)"},
        ),
        OptionDeclaration(
            ("--warmup",),
            {"type": positive_int, "default": 3, "help": "warmup passes per batch (default: %(default)s)"},
        ),
        OptionDeclaration(
            ("--iterations",),
            {"type": positive_int, "default": 15, "help": "timed passes per batch (default: %(default)s)"},
        ),
        OptionDeclaration(
            ("--reserve-mib",),
            {"type": positive_int, "default": 1024, "help": "VRAM to leave free (default: %(default)s)"},
        ),
        OptionDeclaration(
            ("--workspace-mib",),
            {"type": positive_int, "default": 24576, "help": "builder workspace ceiling (default: %(default)s)"},
        ),
    ),
    "cy-batch-estimate": (
        _HELP,
        OptionDeclaration(
            ("--list",),
            {
                "action": "store_true",
                "help": "list editable table coverage and known capacity failures; no GPU needed",
            },
        ),
        OptionDeclaration(
            ("--imgsz",),
            {"type": positive_int, "help": "nominal square training resolution; required unless --list"},
        ),
        OptionDeclaration(
            ("--objects-per-image",),
            {"type": positive_int, "default": 300, "help": "synthetic objects (default: 300)"},
        ),
        OptionDeclaration(
            ("--models",),
            {"help": "comma-separated models to measure freshly; default: fill missing entries for all"},
        ),
        OptionDeclaration(
            ("--devices",),
            {"type": integer_list, "help": "ordered logical visible CUDA indexes; default: all"},
        ),
        OptionDeclaration(
            ("--gpu-counts",),
            {
                "type": integer_list,
                "help": ("report recommendations for first N selected GPUs; no extra searches; default: 1..all"),
            },
        ),
        OptionDeclaration(
            ("--jobs",),
            {
                "type": positive_int,
                "help": "maximum concurrent single-GPU searches; default: available selected GPUs",
            },
        ),
        OptionDeclaration(
            ("--force",),
            {
                "action": "store_true",
                "help": "measure with background GPU processes and utilization; include their memory usage",
            },
        ),
        OptionDeclaration(
            ("--refresh",),
            {"action": "store_true", "help": "remeasure all selected combinations"},
        ),
        OptionDeclaration(
            ("--memory-budget",),
            {
                "type": unit_fraction,
                "default": 0.9,
                "help": "fraction of each GPU's total memory (default: 0.9)",
            },
        ),
        OptionDeclaration(
            ("--search-limit",),
            {
                "type": positive_int,
                "default": 1024,
                "help": ("per-GPU search ceiling (default: 1024); extrapolated global batches may exceed it"),
            },
        ),
        OptionDeclaration(
            ("--trial-timeout",),
            {"type": positive_float, "default": 300, "help": "seconds per fresh trial group (default: 300)"},
        ),
    ),
    "cy-download-weights": (_HELP,),
    "cy-docs": (
        _HELP,
        OptionDeclaration(
            ("--agents-md",),
            {
                "action": "store_true",
                "help": "print the pointer to paste into a project's AGENTS.md instead of the page list",
            },
        ),
    ),
}

COMMAND_DESCRIPTIONS: dict[str, str] = {
    "cy-init-config": "CLI: initialize a directory with editable example configurations.",
    "cy-dedup": "Reflink identical, same-named cache images without starting application services.",
    "cy-benchmark": "Measure YOLO inference throughput and accuracy against PyTorch.",
    "cy-batch-estimate": ("Measure single-GPU training capacity and extrapolate selected allocations."),
    "cy-download-weights": ("Prepare supported named model weights in their native discovery caches."),
    "cy-docs": "Print where the documentation installed with this version is.",
}

_PROGRAMS: dict[str, str | None] = {
    "cy-init-config": None,
    "cy-dedup": None,
    "cy-benchmark": "cy-benchmark",
    "cy-batch-estimate": "cy-batch-estimate",
    "cy-download-weights": "cy-download-weights",
    "cy-docs": "cy-docs",
}


class _Writer(Protocol):
    """What `argparse` requires of the stream it prints help to."""

    def write(self, text: str, /) -> object: ...


class _CommandParser(argparse.ArgumentParser):
    """Print the command's manual page after its help, leaving `format_help` unchanged."""

    def __init__(self, command: str, description: str) -> None:
        super().__init__(prog=_PROGRAMS[command], description=description, add_help=False)
        self._command = command

    @override
    def print_help(self, file: _Writer | None = None) -> None:
        from clearml_yolo.adapters.storage.documentation import command_page, documentation_note

        super().print_help(file)
        # As argparse prints the help itself: to stderr when stdout is closed, ignoring a failed write.
        note = f"\n{documentation_note(command_page(self._command))}"
        self._print_message(note, sys.stdout if file is None else file)


def parser_for(command: str) -> argparse.ArgumentParser:
    """Build a fresh parser without importing or executing the command implementation."""
    parser = _CommandParser(command, COMMAND_DESCRIPTIONS[command])
    for option in OPTION_DECLARATIONS[command]:
        parser.add_argument(*option.flags, **option.kwargs)
    return parser
