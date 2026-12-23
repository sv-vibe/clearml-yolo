"""Render one benchmark snapshot, including partial runs and unavailable quality metrics."""

import csv
import json
from html import escape
from io import StringIO
from pathlib import Path
from textwrap import indent

from clearml_yolo.core.benchmark import BenchmarkRow

type _Cells = tuple[str | int | float, ...]

_SUMMARY = (
    "Model",
    "Mode",
    "Best batch",
    "Peak FPS",
    "p50 ms",
    "p95 ms",
    "Max batch",
    "FPS at max",
    "MiB at max",
    "AP",
    "AP50",
    "Native AP",
    "Δ AP pp",
    "Screen",
)
_BATCH = ("Model", "Mode", "Batch", "p50 ms", "p95 ms", "FPS", "Additional device MiB")
_GUIDE = (
    "Peak FPS is the highest measured throughput for each model and mode. "
    "Latency is in milliseconds per batch at that speed. Max batch is the largest tested successfully. "
    "AP and AP50 are percentages. Δ AP is the change in AP50-95 from the native reference in percentage points. "
    "NA means unavailable."
)


def _percent(value: float | None) -> str | float:
    return "NA" if value is None else round(value * 100, 4)


def _summary(rows: list[BenchmarkRow]) -> list[_Cells]:
    groups: dict[tuple[str, str], list[BenchmarkRow]] = {}
    for row in rows:
        groups.setdefault((row.model, row.mode), []).append(row)
    result: list[_Cells] = []
    for group in groups.values():
        best = max(group, key=lambda row: (row.fps, row.map50_95 is not None, -row.batch))
        largest = max(group, key=lambda row: row.batch)
        delta = None if best.map50_95 is None or best.reference_map is None else best.map50_95 - best.reference_map
        result.append(
            (
                best.model,
                best.mode,
                best.batch,
                best.fps,
                best.p50_ms,
                best.p95_ms,
                largest.batch,
                largest.fps,
                largest.memory_mib,
                _percent(best.map50_95),
                _percent(best.map50),
                _percent(best.reference_map),
                _percent(delta),
                best.status,
            )
        )
    return sorted(result, key=lambda cells: -float(cells[3]))


def _csv(header: _Cells, rows: list[_Cells]) -> str:
    """Quote formula-like model names for spreadsheet readers while keeping numeric deltas numeric."""
    stream = StringIO(newline="")
    writer = csv.writer(stream, lineterminator="\n")
    writer.writerow(header)
    for row in rows:
        writer.writerow(
            "'" + value if isinstance(value, str) and value.lstrip().startswith(("=", "+", "-", "@")) else value
            for value in row
        )
    return stream.getvalue()


def _display(cell: str | float) -> str:
    return str(round(cell, 4)) if isinstance(cell, float) else str(cell)


def _markdown(rows: list[_Cells], details: str) -> str:
    def line(cells: _Cells) -> str:
        return (
            "| "
            + " | ".join(
                escape(" ".join(_display(cell).splitlines())).replace("|", "&#124;").replace("[", "&#91;")
                for cell in cells
            )
            + " |"
        )

    return "\n".join(
        (
            "# YOLO benchmark",
            "",
            "[Comparison](comparison.csv) · [Batches](batches.csv) · [Sortable HTML](comparison.html) (open locally)",
            "",
            _GUIDE,
            "",
            line(_SUMMARY),
            line(("---",) * len(_SUMMARY)),
            *(line(row) for row in rows),
            "",
            "## Run details and errors",
            "",
            indent(details, "    "),
            "",
        )
    )


_PAGE = """<!doctype html>
<html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>YOLO benchmark</title>
<style>
body{font:15px/1.5 system-ui;margin:2em;color:#18324a}
section{overflow:auto;max-height:70vh}table{border-collapse:collapse;white-space:nowrap;width:100%}
td,th{padding:.5em;text-align:right;border-bottom:1px solid #ccd7e0;font-variant-numeric:tabular-nums}
td:first-child,th:first-child{text-align:left}
th{position:sticky;top:0;background:#e7f2f7}
button{color:inherit;font:inherit;font-weight:bold;background:none;border:0;cursor:pointer}
th[aria-sort=ascending] button:after{content:" ↑"}th[aria-sort=descending] button:after{content:" ↓"}
td.review{color:#992e17;font-weight:bold}pre{white-space:pre-wrap;overflow-wrap:anywhere}
</style>
<h1>YOLO benchmark</h1>
<p>Select a column heading to sort. <label>Filter <input type="search"></label></p>
"""
_SORT = """
<script>
const body = document.querySelector("tbody");
const rows = Array.from(body.rows);
document.querySelector("input").oninput = event => {
  const term = event.target.value.toLowerCase();
  rows.forEach(row => row.hidden = !row.textContent.toLowerCase().includes(term));
};
const heads = document.querySelectorAll("th");
heads[3].ariaSort = "descending";
heads.forEach((head, index) => {
  head.firstChild.onclick = () => {
    const ascending = head.ariaSort !== "ascending";
    heads.forEach(other => other.removeAttribute("aria-sort"));
    head.ariaSort = ascending ? "ascending" : "descending";
    rows.sort((a, b) => {
      const left = a.cells[index].textContent, right = b.cells[index].textContent;
      if (left === "NA" || right === "NA") return Number(left === "NA") - Number(right === "NA");
      const diff = index < 2 || index === heads.length - 1 ? left.localeCompare(right) : Number(left) - Number(right);
      return ascending ? diff : -diff;
    });
    rows.forEach(row => body.append(row));
  };
});
</script></html>
"""


def _html(rows: list[_Cells], details: str) -> str:
    headers = "".join(f"<th><button>{label}</button></th>" for label in _SUMMARY)
    content = []
    for row in rows:
        cells = "".join(
            '<td class="review">review</td>' if cell == "review" else f"<td>{escape(_display(cell))}</td>"
            for cell in row
        )
        content.append(f"<tr>{cells}</tr>")
    return (
        f"{_PAGE}<p>{_GUIDE}</p><section><table><thead><tr>{headers}</tr></thead><tbody>"
        + "\n".join(content)
        + f"</tbody></table></section><h2>Run details and errors</h2><pre>{escape(details)}</pre>{_SORT}"
    )


def write_report(directory: Path, rows: list[BenchmarkRow], metadata: dict[str, object]) -> None:
    """Replace each artifact atomically. The caller supplies public run metadata and sanitized errors."""
    from clearml_yolo.adapters.storage.file_io import atomic_write_text, mkdir

    mkdir(directory, parents=True, exist_ok=True)
    details = json.dumps(metadata, ensure_ascii=False, indent=2, default=str, allow_nan=False)
    ordered = sorted(rows, key=lambda row: (row.model, row.mode, row.batch))
    summary = _summary(ordered)
    batches: list[_Cells] = [(r.model, r.mode, r.batch, r.p50_ms, r.p95_ms, r.fps, r.memory_mib) for r in ordered]
    atomic_write_text(directory / "comparison.csv", _csv(_SUMMARY, summary))
    atomic_write_text(directory / "batches.csv", _csv(_BATCH, batches))
    atomic_write_text(directory / "comparison.html", _html(summary, details))
    atomic_write_text(directory / "README.md", _markdown(summary, details))
