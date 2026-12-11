"""The migration message for settings removed from the public configuration."""

from collections.abc import Iterable


def removed_settings_message(paths: Iterable[str]) -> str:
    """Name the removed settings and say what to delete, wherever the configuration is saved."""
    return (
        f"Removed settings: {', '.join(sorted(paths))}. They had no effect and are no longer accepted. "
        "Delete them from CLI overrides and saved YAML; recreate a cloned ClearML task or a queued job "
        "that carries them from a configuration without them."
    )
