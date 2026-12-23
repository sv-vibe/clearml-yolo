"""The help shortcut changes the time of a help request, never its text."""

from collections.abc import Iterator
from contextlib import nullcontext
from pathlib import Path

import pytest
from hydra._internal.hydra import Hydra
from hydra.core.config_store import ConfigStore
from hydra.core.global_hydra import GlobalHydra
from hydra.core.hydra_config import HydraConfig
from hydra_zen import store

from clearml_yolo.entrypoints.hydra import common
from clearml_yolo.entrypoints.hydra.help_rendering import fast_command_help

_NATIVE_HELP = Hydra.get_help
_NATIVE_LISTING = Hydra.format_config_groups


@pytest.fixture(autouse=True)
def isolated_launch(monkeypatch: pytest.MonkeyPatch, tmp_path: Path) -> Iterator[None]:
    monkeypatch.setenv("CY_HOME", str(tmp_path))
    monkeypatch.chdir(tmp_path)
    store.add_to_hydra_store(overwrite_ok=True)
    repository = ConfigStore.instance().repo["hydra"]
    saved = repository["config.yaml"]
    yield
    repository["config.yaml"] = saved
    GlobalHydra.instance().clear()
    HydraConfig.instance().cfg = None


def _output(monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str], *arguments: str) -> tuple[str, int]:
    """Launch in process and count the group listings Hydra builds."""
    listings = 0

    def listing(hydra: Hydra, parent: str = "") -> list[str]:
        nonlocal listings
        listings += 1
        return list(native(hydra, parent))

    native = Hydra.list_all_config_groups
    with monkeypatch.context() as patch:
        patch.setattr(Hydra, "list_all_config_groups", listing)
        patch.setattr("sys.argv", ["cy-export", *arguments])
        with pytest.raises(SystemExit) as exit_info:
            common._launch("export", lambda: None)
    assert exit_info.value.code == 0
    assert Hydra.get_help is _NATIVE_HELP
    assert Hydra.format_config_groups is _NATIVE_LISTING
    return capsys.readouterr().out, listings


def test_help_prints_the_same_text_without_listing_groups(
    monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    fast, skipped = _output(monkeypatch, capsys, "--help")
    monkeypatch.setattr(common, "fast_command_help", nullcontext)
    native, listed = _output(monkeypatch, capsys, "--help")
    assert fast == native
    assert fast.startswith("cy-export\n")
    assert skipped == 0
    assert listed > 0


def test_a_template_that_names_the_groups_still_lists_them(
    monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    text, listed = _output(monkeypatch, capsys, "--help", "hydra.help.template='Groups: $APP_CONFIG_GROUPS'")
    assert "Groups: " in text
    assert "model/fasterrcnn: " in text
    assert listed > 0


def test_hydra_help_keeps_its_listing(monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]) -> None:
    text, listed = _output(monkeypatch, capsys, "--hydra-help")
    assert "hydra/launcher: " in text
    assert listed > 0


def test_other_launches_leave_hydra_untouched(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr("sys.argv", ["cy-export", "model=fasterrcnn"])
    with fast_command_help():
        assert Hydra.get_help is _NATIVE_HELP


def test_a_failed_help_request_restores_hydra(monkeypatch: pytest.MonkeyPatch) -> None:
    def interrupt() -> None:
        with fast_command_help():
            assert Hydra.get_help is not _NATIVE_HELP
            raise RuntimeError("interrupted")

    monkeypatch.setattr("sys.argv", ["cy-export", "--help"])
    with pytest.raises(RuntimeError, match="interrupted"):
        interrupt()
    assert Hydra.get_help is _NATIVE_HELP
