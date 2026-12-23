"""CLI: print where the installed documentation is, or a pointer to it for a project's AGENTS.md."""

import argparse
import sys
from collections.abc import Sequence
from pathlib import Path

from clearml_yolo.adapters.storage.documentation import (
    DISTRIBUTION,
    MANUAL_INDEX,
    REFERENCE,
    command_page,
    documentation_root,
    installed_version,
    page_reference,
)
from clearml_yolo.entrypoints.options import parser_for

# Every console command, in the order of the manual's index.
COMMAND_PURPOSES: dict[str, str] = {
    "cy": "Whole pipeline in one run: training, predictions, metrics, comparison and report",
    "cy-train": "Train a detector",
    "cy-predict": "Predict with existing weights",
    "cy-val": "Validate existing weights: predictions and metrics in one run",
    "cy-metrics": "Compute metrics from existing predictions and ground truth",
    "cy-compare": "Compare a candidate model with a baseline",
    "cy-report": "Build the technical and business reports from a comparison",
    "cy-queue": "Queue runs on this host and control its GPUs",
    "cy-ground-truth": "Convert a YOLO dataset into the ground-truth CSV",
    "cy-export": "Export Faster R-CNN to ONNX and TensorRT and verify the engine",
    "cy-init-config": "Write an editable YAML configuration tree for a command and model",
    "cy-dedup": "Replace identical cached images with reflink clones",
    "cy-download-weights": "Prepare model weights and sources on the host in advance",
    "cy-benchmark": "Benchmark YOLO inference speed and accuracy on one GPU",
    "cy-batch-estimate": "Measure the largest batch size on the GPUs and fill the batch size table",
    "cy-docs": "Print where this documentation is installed",
}

_ENTRIES: tuple[tuple[str, str], ...] = (
    ("Manual index (English)", MANUAL_INDEX),
    ("Reference (English)", REFERENCE),
    ("Glossary", "GLOSSARY.md"),
    ("Decisions", "DECISIONS.md"),
    ("Changelog", "CHANGELOG.md"),
    ("Examples", "examples"),
)


def parser() -> argparse.ArgumentParser:
    """Return an inert parser backed by shared option declarations."""
    return parser_for("cy-docs")


def listing(root: Path) -> str:
    """Name the installed documentation: its root, its entry files and every command's page."""
    width = max(map(len, COMMAND_PURPOSES))
    lines = [
        f"Documentation of {DISTRIBUTION} {installed_version() or '(version unknown)'}",
        f"Root: {root}",
        *(f"{title}: {root / path}" for title, path in _ENTRIES),
        "",
        "Command pages:",
        *(f"{command:<{width}}  {root / command_page(command)}" for command in COMMAND_PURPOSES),
    ]
    return "\n".join(lines) + "\n"


def agents_pointer() -> str:
    """Return the section a project adds to its AGENTS.md; it names no absolute path, so it suits every machine."""
    rows = "\n".join(f"| `{command}` | {purpose} |" for command, purpose in COMMAND_PURPOSES.items())
    return (
        f"## CY commands (`{DISTRIBUTION}`)\n"
        "\n"
        "This project runs the `cy*` commands to train object detectors, predict, compute metrics, "
        "compare models, build reports and export. Their settings, rejected keys and messages are "
        "specific to CY and change between versions, so read the installed documentation instead of "
        "composing a command from memory.\n"
        "\n"
        "- Run `cy-docs` first. It prints the directory of the documentation installed with this "
        "exact version and the page of every command.\n"
        f"- Before you run or edit a `cy*` command, read its manual page, `{command_page('<command>')}` "
        f"under that directory. For `cy-queue` start at `{command_page('cy-queue')}`, which links the page "
        "of each action. The manual is available in English, Russian and Latvian. "
        "Command keys, file names and messages in it are "
        "literal. A command's page has runnable examples and, for most commands, a section on common "
        "errors.\n"
        f"- For exact defaults, rejected settings and message texts, read `{REFERENCE}` in the same "
        "directory (English).\n"
        "- `<command> --help` ends with the path of that command's page.\n"
        "\n"
        "| Command | Purpose |\n"
        "| --- | --- |\n"
        f"{rows}\n"
    )


def main(argv: Sequence[str] | None = None) -> None:
    arguments = parser().parse_args(argv)
    if arguments.agents_md:
        sys.stdout.write(agents_pointer())
        return
    root = documentation_root()
    if root is None:
        sys.stderr.write(
            f"No documentation is installed with {DISTRIBUTION}. Read {page_reference(MANUAL_INDEX, None)}\n"
        )
        raise SystemExit(1)
    sys.stdout.write(listing(root))


if __name__ == "__main__":
    main()
