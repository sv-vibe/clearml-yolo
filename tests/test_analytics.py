"""CY commands keep third-party usage analytics and update checks off."""

import json
import os
import subprocess
import sys
from pathlib import Path

import pytest

from clearml_yolo.adapters.runtime.bootstrap import ANALYTICS_SWITCHES, initialize_runtime_environment


@pytest.fixture
def workspace(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> Path:
    monkeypatch.setenv("CY_HOME", str(tmp_path))
    for name in ANALYTICS_SWITCHES:
        # Record the variable first, so the fixture also removes what the bootstrap sets.
        monkeypatch.setenv(name, "")
        monkeypatch.delenv(name)
    return tmp_path


def test_bootstrap_sets_the_switches_and_keeps_user_values(workspace: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("FIFTYONE_DO_NOT_TRACK", "false")
    assert initialize_runtime_environment() == workspace
    assert os.environ["FIFTYONE_DO_NOT_TRACK"] == "false"
    assert os.environ["NO_ALBUMENTATIONS_UPDATE"] == "1"
    assert os.environ["HF_HUB_DISABLE_TELEMETRY"] == "1"


def test_the_libraries_understand_the_switches(workspace: Path) -> None:
    program = """
import json, socket, sys
hosts = []
sys.addaudithook(lambda event, args: hosts.append(str(args[0])) if event == "socket.getaddrinfo" else None)
from clearml_yolo.adapters.runtime.bootstrap import initialize_runtime_environment
initialize_runtime_environment()
import albumentations
from fiftyone.core.config import FiftyOneConfig
from huggingface_hub import constants
print(json.dumps([hosts, FiftyOneConfig({}).do_not_track, constants.HF_HUB_DISABLE_TELEMETRY]))
"""
    environment = {key: value for key, value in os.environ.items() if key not in ANALYTICS_SWITCHES}
    result = subprocess.run(  # noqa: S603 - fixed test program
        [sys.executable, "-c", program], env=environment, capture_output=True, text=True, check=True, cwd=workspace
    )
    hosts, tracked_off, telemetry_off = json.loads(result.stdout.splitlines()[-1])
    assert "pypi.org" not in hosts
    assert tracked_off is True
    assert telemetry_off is True


def test_ultralytics_events_are_off_without_touching_settings(monkeypatch: pytest.MonkeyPatch) -> None:
    from ultralytics.utils import SETTINGS
    from ultralytics.utils.events import events

    from clearml_yolo.adapters.yolo.analytics import disable_usage_events

    monkeypatch.setattr(events, "enabled", True)
    before = dict(SETTINGS)
    disable_usage_events()
    assert events.enabled is False
    assert dict(SETTINGS) == before


def test_constructing_the_trainer_switches_events_off(monkeypatch: pytest.MonkeyPatch) -> None:
    from ultralytics.models.yolo.detect import DetectionTrainer
    from ultralytics.utils.events import events

    from clearml_yolo.adapters.integrations.native_trainer import OwnedDetectionTrainer

    monkeypatch.setattr(events, "enabled", True)
    monkeypatch.setattr(DetectionTrainer, "__init__", lambda *_args, **_kwargs: None)
    OwnedDetectionTrainer()
    assert events.enabled is False


def test_clearml_does_not_request_updates(monkeypatch: pytest.MonkeyPatch) -> None:
    from clearml.utilities import check_updates

    from clearml_yolo.adapters.clearml.session import _disable_update_check

    monkeypatch.setattr(check_updates.CheckPackageUpdates, "_package_version_checked", False)
    monkeypatch.setattr("requests.get", lambda *_args, **_kwargs: pytest.fail("update request"))
    _disable_update_check()
    assert check_updates.CheckPackageUpdates.check_new_package_available(only_once=True) is None
