"""Preserve the public dashboard reader through structured reporting inputs."""

from pathlib import Path

import pandas as pd
from report_generator.v2 import read_metrics_table

from clearml_yolo.adapters.reporting.workbook_identity import METADATA_LAYERS


class DashboardReader:
    """Read exact lexical class labels with historical constructor semantics."""

    def __init__(self, file_path: str | Path, sheet_name: str | int = 0) -> None:
        self.file_path = Path(file_path)
        self.sheet_name = sheet_name

    def read(self) -> pd.DataFrame:
        frame = read_metrics_table(self.file_path, self.sheet_name, layers=METADATA_LAYERS).frame
        validate_dashboard_ids(frame, self.file_path)
        return frame


def validate_dashboard_ids(frame: pd.DataFrame, path: Path) -> None:
    """Reject Excel's nonfinite number spellings while preserving lexical IDs and footer rows."""
    if "ID" not in frame:
        return
    invalid = frame["ID"].astype(str).str.strip().str.fullmatch(r"[+-]?(?:inf(?:inity)?|nan)", case=False)
    if any(isinstance(label, str) and label.strip() and label != "Среднее" for label in frame.iloc[:, 0][invalid]):
        raise ValueError(f"ID values must be finite: {path}")
