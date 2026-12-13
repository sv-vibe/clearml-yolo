"""Reject retired settings consistently for YAML, sweeps and CLI overrides."""

from collections.abc import Iterable, Mapping
from pathlib import Path
from typing import Any

from omegaconf import DictConfig, OmegaConf

from clearml_yolo.adapters.yolo.config import REMOVED_GROUP_KEYS
from clearml_yolo.core.evaluation.models import EvaluationConfig, FixedEvaluationConfig
from clearml_yolo.core.removed_settings import removed_settings_message

_LEGACY_CONTROLS = frozenset({"queue", "autogpu", "auto_gpu"})
_MIGRATION = (
    "Legacy queue/autogpu controls are removed from direct cy commands. "
    "Remove these settings from CLI overrides and saved YAML. "
    "Use cy-queue submit for scheduled execution; direct commands preserve native devices."
)


def reject_legacy_controls(config: Mapping[str, Any] | DictConfig) -> None:
    if _LEGACY_CONTROLS.intersection(config):
        raise ValueError(_MIGRATION)


def _removed_settings(name: str) -> frozenset[str]:
    """Name the removed settings of one command as its overrides spell them."""
    evaluation = FixedEvaluationConfig if name == "compare" else EvaluationConfig
    prefix = "metrics.evaluation" if name == "pipeline" else "evaluation"
    native = {f"{group}.{key}" for group, keys in REMOVED_GROUP_KEYS.items() for key in keys}
    return frozenset(native | {f"{prefix}.{key}" for key in evaluation.removed_keys})


def reject_removed_overrides(overrides: Iterable[str], name: str) -> None:
    """Explain a removed setting before Hydra reports that the key cannot be overridden."""
    overrides = tuple(overrides)
    for override in overrides:
        key = override.split("=", 1)[0].lstrip("+~").split(".", 1)[0]
        if key in _LEGACY_CONTROLS or override.lstrip("+~") == "hydra/launcher=cy_queue":
            raise ValueError(_MIGRATION)
    paths = {override.split("=", 1)[0].lstrip("+~") for override in overrides}
    removed = paths & _removed_settings(name)
    if removed:
        raise ValueError(removed_settings_message(removed))


def reject_saved_legacy_controls(directory: Path, name: str) -> None:
    """Explain retired defaults before Hydra attempts to import missing plugins."""
    _inspect_saved_configuration(directory, name, set())


def _inspect_saved_configuration(directory: Path, name: str, visited: set[Path]) -> None:
    selected = (directory / f"{name}.yaml").resolve()
    if not selected.is_file() or selected in visited:
        return
    visited.add(selected)
    document = OmegaConf.load(selected)
    if not isinstance(document, DictConfig):
        return
    reject_legacy_controls(document)
    for entry in document.get("defaults", []):
        if isinstance(entry, str) and entry != "_self_":
            target = entry.lstrip("/")
            if target.split("/")[0] in _LEGACY_CONTROLS:
                raise ValueError(_MIGRATION)
            _inspect_saved_configuration(directory, target, visited)
        elif isinstance(entry, DictConfig):
            for raw_group, selection in entry.items_ex(resolve=False):
                group = str(raw_group).removeprefix("override ").lstrip("/")
                if group.split("/")[0] in _LEGACY_CONTROLS or (group == "hydra/launcher" and selection == "cy_queue"):
                    raise ValueError(_MIGRATION)
                if isinstance(selection, str):
                    _inspect_saved_configuration(directory, f"{group}/{selection}", visited)
