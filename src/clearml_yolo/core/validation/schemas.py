"""Compatibility imports for the detection dataset stage profiles."""

from detection_dataset_contract.columns import BOX_COLUMNS
from detection_dataset_contract.stages import (
    DataFrameValidationError,
    ValidationFinding,
    ValidationStage,
    schema_for,
    validate_dataframe,
)

__all__ = [
    "BOX_COLUMNS",
    "DataFrameValidationError",
    "ValidationFinding",
    "ValidationStage",
    "schema_for",
    "validate_dataframe",
]
