"""Detach SDK values, prepare executable replay and publish configuration snapshots."""

import copy
import json
from collections.abc import Mapping
from typing import Any

_EMPTY = object()


def plain_config_document(value: Any) -> Any:
    """Detach round-trip containers and scalar wrappers from the resolver input."""
    if isinstance(value, Mapping):
        return {plain_config_document(key): plain_config_document(item) for key, item in value.items()}
    if isinstance(value, (list, tuple)):
        return [plain_config_document(item) for item in value]
    if isinstance(value, str):
        return str(value)
    if isinstance(value, int) and not isinstance(value, bool):
        return int(value)
    if isinstance(value, float):
        return float(value)
    return value


_OVERRIDE_ROUTING = frozenset({"run_id", "run_dir", "output", "output_dir", "dataset_cache_dir", "display_names"})
_OVERRIDE_PROVENANCE = frozenset(
    {
        "training_data_overrides",
        "prediction_data_overrides",
        "prepared_dataset",
        "training_normalization",
        "prediction_result",
        "evaluation_result",
        "comparison",
        "comparison_status",
        "export_result",
        "fiftyone_result",
        "source_model",
    }
)


def _override_inputs(values: Mapping[str, Any]) -> dict[str, Any]:
    result = copy.deepcopy(dict(values))
    for key in _OVERRIDE_ROUTING | _OVERRIDE_PROVENANCE:
        result.pop(key, None)
    tracking = result.get("clearml")
    if isinstance(tracking, dict):
        for key in ("project_name", "task_name", "tags", "output_uri"):
            tracking.pop(key, None)
        if not tracking:
            result.pop("clearml")
    for group in ("ultralytics", "ultralytics_predict"):
        native = result.get(group)
        if isinstance(native, dict):
            for key in ("project", "name", "save_dir"):
                native.pop(key, None)
    return result


def _configuration_difference(values: Mapping[str, Any], defaults: Mapping[str, Any]) -> dict[str, Any]:
    result: dict[str, Any] = {}
    for key, value in values.items():
        default = defaults.get(key, _EMPTY)
        if isinstance(value, Mapping) and isinstance(default, Mapping) and value:
            nested = _configuration_difference(value, default)
            if nested:
                result[key] = nested
        elif not _same_configuration_value(value, default):
            # An explicit empty map replaces a nonempty default; it is not an
            # empty parent produced by recursively removing unchanged children.
            result[key] = copy.deepcopy(value)
    return result


def _same_configuration_value(value: Any, default: Any) -> bool:
    if type(value) is not type(default):
        return False
    if isinstance(value, list):
        return len(value) == len(default) and all(
            _same_configuration_value(item, other) for item, other in zip(value, default, strict=True)
        )
    if isinstance(value, dict):
        return value.keys() == default.keys() and all(
            _same_configuration_value(item, default[key]) for key, item in value.items()
        )
    return bool(value == default)


def publish_json(task: Any, name: str, values: Mapping[str, Any]) -> None:
    task.set_configuration_object(
        name=name,
        config_text=json.dumps(plain_config_document(values), ensure_ascii=False, sort_keys=True),
        config_type="json",
    )


def override_difference(values: Mapping[str, Any], defaults: Mapping[str, Any]) -> dict[str, Any]:
    return _configuration_difference(_override_inputs(values), _override_inputs(defaults))


def migrate_yolo_run(
    executable: dict[str, Any], defaults: Mapping[str, Any], parameters: Mapping[str, Any]
) -> dict[str, Any]:
    """Upgrade a historical remote training run lacking its own native group."""
    native = plain_config_document(defaults.get("ultralytics", {}))
    for key in ("device", "data", "exist_ok"):
        if f"General/{key}" in parameters:
            native[key] = parameters[f"General/{key}"]
    return executable | {"ultralytics": native}
