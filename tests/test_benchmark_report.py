"""Public report evidence stays consistent across CSV, HTML and Markdown."""

import csv
from pathlib import Path

from clearml_yolo.adapters.reporting.benchmark import write_report
from clearml_yolo.core.benchmark import BenchmarkRow


def _measured(model: str, mode: str, batch: int, fps: float) -> BenchmarkRow:
    return BenchmarkRow(
        model=model,
        mode=mode,
        batch=batch,
        p50_ms=4.0,
        p95_ms=5.0,
        fps=fps,
        memory_mib=batch * 100.0,
        map50_95=None,
        map50=None,
        reference_map=None,
        status="measured",
    )


def _read(path: Path) -> list[dict[str, str]]:
    with path.open(encoding="utf-8", newline="") as stream:
        return list(csv.DictReader(stream))


def test_peak_capacity_and_quality_are_distinct(tmp_path: Path) -> None:
    report = tmp_path / "report"
    peak = _measured("one", "int8", 4, 850).model_copy(
        update={"map50_95": 0.39, "map50": 0.5, "reference_map": 0.405, "status": "review"},
    )
    rows = [
        _measured("one", "int8", 8, 820),
        _measured("one", "fp32", 1, 120),
        peak,
        _measured("two", "int8", 1, 210),
    ]
    write_report(report, rows, {"gpu": "RTX", "errors": ["batch 16 failed"]})

    best, other, last = _read(report / "comparison.csv")
    assert (best["Best batch"], best["Max batch"], best["MiB at max"]) == ("4", "8", "800.0")
    assert (best["AP"], best["AP50"], best["Native AP"], best["Δ AP pp"]) == ("39.0", "50.0", "40.5", "-1.5")
    assert best["Screen"] == "review"
    assert other["Model"] == "two"
    assert last["Mode"] == "fp32"
    assert last["AP"] == last["Δ AP pp"] == "NA"
    assert [r["Batch"] for r in _read(report / "batches.csv")] == ["1", "4", "8", "1"]
    for file in ("README.md", "comparison.html"):
        text = (report / file).read_text(encoding="utf-8")
        assert "RTX" in text
        assert "batch 16 failed" in text
        assert "-1.5" in text


def test_report_escapes_external_values_and_replaces_snapshots(tmp_path: Path) -> None:
    unsafe = "=1|</td><script>alert(1)</script>"
    row = _measured(unsafe, "fp16", 1, 100)
    write_report(tmp_path, [row], {"errors": ["</pre><script>alert(2)</script>"]})
    for file in ("comparison.csv", "batches.csv"):
        assert _read(tmp_path / file)[0]["Model"] == "'" + unsafe
    html = (tmp_path / "comparison.html").read_text(encoding="utf-8")
    assert html.count("<script>") == 1
    assert "ariaSort" in html
    assert "&lt;script&gt;" in html
    assert "&#124;" in (tmp_path / "README.md").read_text(encoding="utf-8")

    write_report(tmp_path, [], {"errors": ["GPU unavailable"]})
    assert not _read(tmp_path / "comparison.csv")
    assert not _read(tmp_path / "batches.csv")
    assert "GPU unavailable" in (tmp_path / "comparison.html").read_text(encoding="utf-8")


def test_tied_peak_keeps_the_scored_batch_and_zero_ap(tmp_path: Path) -> None:
    scored = _measured("one", "torch", 2, 200).model_copy(
        update={"map50_95": 0.0, "map50": 0.0, "status": "reference"},
    )
    write_report(tmp_path, [_measured("one", "torch", 1, 200), scored], {})
    (summary,) = _read(tmp_path / "comparison.csv")
    assert summary["Best batch"] == "2"
    assert summary["AP"] == "0.0"
    assert summary["Native AP"] == summary["Δ AP pp"] == "NA"
