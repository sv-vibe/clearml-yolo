"""Build paired developer and business workbooks from CY dashboards or historical files."""

from collections.abc import Mapping
from pathlib import Path

from loguru import logger
from report_generator.v2 import MetricsTable, build_report_pair

from clearml_yolo.adapters.observability.tracing import trace_operation
from clearml_yolo.adapters.reporting.count_issues import (
    ReportTable as ReportTable,  # noqa: PLC0414 - public type re-export
)
from clearml_yolo.adapters.reporting.count_issues import (
    annotate_count_issues,
    partition_counts,
    training_count_issues,
)
from clearml_yolo.adapters.reporting.report_transaction import staged_reports
from clearml_yolo.adapters.reporting.workbook_identity import (
    METADATA_LAYERS,
    annotate_workbook,
    read_dashboard,
)
from clearml_yolo.adapters.storage.filesystem import write_path
from clearml_yolo.application.contracts import PairedDashboards, ReportDashboard
from clearml_yolo.core.identity import IdentityLinks, ModelIdentity
from clearml_yolo.core.report_counts import TrainingCountIssue

_RESERVED_CLASS = "Class 'Среднее' is reserved for the report average. Rename the class before generating workbooks."


@trace_operation("report.build")
def build_reports(
    candidate: Path,
    baseline: Path,
    dev_path: Path,
    business_path: Path,
    config_path: str | Path | None,
) -> tuple[TrainingCountIssue, ...]:
    for path in dict.fromkeys((candidate, baseline)):
        labels = read_dashboard(path, usecols=[0], dtype=object, keep_default_na=False)
        if labels.empty:
            continue
        class_rows = [label for label in labels.iloc[:, 0] if isinstance(label, str) and label.strip()]
        # A historical average footer follows the class rows. A matching label
        # inside those rows is unambiguously a class, including with a later footer.
        if "Среднее" in class_rows[:-1]:
            raise ValueError(_RESERVED_CLASS)
    return _render_pair(candidate, baseline, dev_path, business_path, config_path)


def build_reports_from_tables(
    candidate: ReportTable,
    baseline: ReportTable,
    dev_path: Path,
    business_path: Path,
    config_path: str | Path | None = None,
    *,
    candidate_identity: ModelIdentity,
    baseline_identity: ModelIdentity,
    links: Mapping[str, IdentityLinks] | None = None,
) -> tuple[TrainingCountIssue, ...]:
    """Render complete per-model tables and annotate both results with their identities."""
    identities = {"candidate": candidate_identity, "baseline": baseline_identity}
    for table in (candidate, baseline):
        if "Класс" in table.frame and table.frame["Класс"].eq("Среднее").any():
            raise ValueError(_RESERVED_CLASS)
    inputs = [table.source_path for table in (candidate, baseline) if table.source_path is not None]
    if config_path:
        inputs.append(Path(config_path))
    with staged_reports(write_path(dev_path), write_path(business_path), inputs) as (dev, business):
        if isinstance(candidate, MetricsTable) and isinstance(baseline, MetricsTable):
            issues = _render_pair(candidate, baseline, dev, business, config_path)
        else:
            # Historical Python callers can supply raw labels in rows excluded for unknown counts.
            partitions = (partition_counts(candidate, "candidate"), partition_counts(baseline, "baseline"))
            _render_pair(partitions[0].table, partitions[1].table, dev, business, config_path)
            for path in (dev, business):
                annotate_count_issues(path, partitions)
            issues = tuple(issue for partition in partitions for issue in partition.issues)
            _warn_count_issues(issues)
        for path in (dev, business):
            annotate_workbook(path, identities, links=links)
    return issues


def _dashboard_table(dashboard: ReportDashboard) -> MetricsTable:
    labels = dashboard.frame.index
    if "Среднее" in labels:
        raise ValueError(_RESERVED_CLASS)
    classes = [isinstance(label, str) and bool(label.strip()) for label in labels]
    frame = dashboard.frame.loc[classes].rename_axis("Класс").reset_index()
    return MetricsTable(frame, dashboard.path.name, dashboard.path)


def render_dashboards(
    dashboards: PairedDashboards, dev_path: Path, business_path: Path, config_path: str | Path | None
) -> tuple[TrainingCountIssue, ...]:
    return _render_pair(
        _dashboard_table(dashboards.candidate),
        _dashboard_table(dashboards.baseline),
        dev_path,
        business_path,
        config_path,
    )


def _render_pair(
    candidate: MetricsTable | Path,
    baseline: MetricsTable | Path,
    dev_path: Path,
    business_path: Path,
    config_path: str | Path | None,
) -> tuple[TrainingCountIssue, ...]:
    issues = build_report_pair(
        candidate,
        baseline,
        write_path(dev_path),
        write_path(business_path),
        config=config_path or None,
        layers=METADATA_LAYERS,
    )
    result = training_count_issues(issues)
    _warn_count_issues(result)
    return result


def _warn_count_issues(issues: tuple[TrainingCountIssue, ...]) -> None:
    if issues:
        logger.warning(
            "Reports contain {} unavailable training counts; affected classes are excluded "
            "from training-count-filtered aggregates. See Report issues worksheets.",
            len(issues),
        )
