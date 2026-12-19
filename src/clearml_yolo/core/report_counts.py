"""Training-count validity without dataframe or workbook dependencies."""

from dataclasses import dataclass


@dataclass(frozen=True)
class TrainingCountIssue:
    """One class whose eligibility cannot be established from its training count."""

    model: str
    class_name: str
    field: str
    reason: str
