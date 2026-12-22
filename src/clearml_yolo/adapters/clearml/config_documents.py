"""Read, sanitize and write configuration documents without tracking state."""

import json
import re
from collections.abc import Mapping
from pathlib import Path
from typing import Any
from urllib.parse import parse_qsl, urlsplit

from ruamel.yaml import YAML
from ruamel.yaml.comments import CommentedMap, CommentedSeq
from ruamel.yaml.error import YAMLError
from ruamel.yaml.tokens import CommentToken

from clearml_yolo.adapters.observability.diagnostics import exception_summary, log_exception
from clearml_yolo.core.redaction import sanitize_configuration, sanitize_url, sensitive_key

REDACTED = "<redacted>"


def _configuration_secrets(value: Any, *, sensitive: bool = False) -> set[str]:
    if isinstance(value, Mapping):
        return {
            secret
            for key, item in value.items()
            for secret in _configuration_secrets(item, sensitive=sensitive or sensitive_key(key))
        }
    if isinstance(value, (list, tuple)):
        return {secret for item in value for secret in _configuration_secrets(item, sensitive=sensitive)}
    if sensitive and isinstance(value, (bool, int, float)):
        return {str(value)}
    if isinstance(value, str):
        if sensitive:
            return {value} if value and value != REDACTED else set()
        parts = urlsplit(value)
        if parts.scheme and parts.netloc:
            candidates = {parts.username, parts.password}
            candidates.update(item for key, item in parse_qsl(parts.query) if sensitive_key(key))
            return {item for item in candidates if item and item != REDACTED}
    return set()


def configuration_secrets(value: Any) -> set[str]:
    """Collect credential values for file publication without changing dictionary storage."""
    return _configuration_secrets(value)


def _sanitize_yaml_comment(value: str, secrets: set[str]) -> str:
    lines = []
    for line in value.splitlines(keepends=True):
        # Disabled settings are comments too: keep native settings, but remove
        # credential assignments rather than uploading their inactive values.
        assignments = re.findall(r"\b([A-Za-z_][\w-]*)\s*[:=]\s*\S+", line)
        if any(sensitive_key(key) for key in assignments):
            newline = "\n" if line.endswith("\n") else ""
            lines.append(f"# {REDACTED}{newline}")
        else:
            lines.append(re.sub(r"[A-Za-z][\w+.-]*://[^\s<>]+", lambda m: sanitize_url(m[0]), line))
    sanitized = "".join(lines)
    for secret in sorted(secrets, key=len, reverse=True):
        sanitized = sanitized.replace(secret, REDACTED)
    return sanitized


def _sanitize_yaml_comments(value: Any, secrets: set[str]) -> None:
    # ruamel stores comment tokens in lists grouped by position (before a key,
    # beside a value, or at document end), including nested lists for sequences.
    if isinstance(value, CommentToken):
        value.value = _sanitize_yaml_comment(value.value, secrets)
    elif isinstance(value, (list, tuple)):
        for item in value:
            _sanitize_yaml_comments(item, secrets)


def _sanitize_config_scalar(value: Any, secrets: set[str]) -> Any:
    sanitized = sanitize_configuration(value)
    if isinstance(sanitized, str):
        for secret in sorted(secrets, key=len, reverse=True):
            sanitized = sanitized.replace(secret, REDACTED)
    elif isinstance(sanitized, (bool, int, float)) and str(sanitized) in secrets:
        return REDACTED
    return sanitized


def sanitize_yaml_configuration(value: Any, secrets: set[str]) -> Any:
    if isinstance(value, (CommentedMap, CommentedSeq)):
        _sanitize_yaml_comments(value.ca.comment, secrets)
        _sanitize_yaml_comments(value.ca.end, secrets)
        for comments in value.ca.items.values():
            _sanitize_yaml_comments(comments, secrets)
    if isinstance(value, Mapping):
        if not isinstance(value, CommentedMap):
            value = dict(value)
        for key, item in value.items():
            value[key] = REDACTED if sensitive_key(key) else sanitize_yaml_configuration(item, secrets)
        return value
    if isinstance(value, list):
        for index, item in enumerate(value):
            value[index] = sanitize_yaml_configuration(item, secrets)
        return value
    return _sanitize_config_scalar(value, secrets)


def requires_config_resolver(value: Any) -> bool:
    if isinstance(value, Mapping):
        return any(requires_config_resolver(item) for item in value.values())
    if isinstance(value, list):
        return any(requires_config_resolver(item) for item in value)
    return isinstance(value, str) and (value == "???" or re.search(r"(?<!\\)(?:\\\\)*\$\{", value) is not None)


def update_yaml_values(original: Any, resolved: Any) -> Any:
    """Replace active values while retaining round-trip comment positions and order."""
    if isinstance(original, CommentedMap) and isinstance(resolved, Mapping):
        for key in list(original):
            if key not in resolved:
                del original[key]
        for key, value in resolved.items():
            original[key] = update_yaml_values(original.get(key), value)
        return original
    if isinstance(original, CommentedSeq) and isinstance(resolved, list):
        for index, value in enumerate(resolved):
            if index < len(original):
                original[index] = update_yaml_values(original[index], value)
            else:
                original.append(update_yaml_values(None, value))
        del original[len(resolved) :]
        return original
    if isinstance(resolved, Mapping):
        return CommentedMap({key: update_yaml_values(None, item) for key, item in resolved.items()})
    if isinstance(resolved, list):
        return CommentedSeq([update_yaml_values(None, item) for item in resolved])
    return resolved


def write_config_document(path: Path, content: Any, yaml: YAML) -> None:
    if path.suffix.lower() == ".json":
        path.write_text(json.dumps(content, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    else:
        with path.open("w", encoding="utf-8") as stream:
            yaml.dump(content, stream)


def load_config_document(path: Path, yaml: YAML) -> Any:
    if not path.is_file():
        raise FileNotFoundError(f"Configuration file does not exist: {path}")
    suffix = path.suffix.lower()
    try:
        if suffix == ".json":
            return json.loads(path.read_text(encoding="utf-8"))
        if suffix in {".yaml", ".yml"}:
            return yaml.load(path.read_text(encoding="utf-8"))
        raise ValueError(f"Unsupported configuration file format: {path.suffix or '<none>'}")
    except json.JSONDecodeError as error:
        log_exception(
            "Invalid JSON configuration file",
            error,
            level="DEBUG",
            context={"source": path, "line": error.lineno, "column": error.colno},
            include_message=False,
        )
        raise ValueError(
            f"Invalid JSON configuration file: {path} (line {error.lineno}, column {error.colno})"
        ) from None
    except YAMLError as error:
        log_exception(
            "Invalid YAML configuration file",
            error,
            level="DEBUG",
            context={"source": path},
            include_message=False,
        )
        raise ValueError(
            f"Invalid YAML configuration file: {path}: " + exception_summary(error, include_message=False)
        ) from None
