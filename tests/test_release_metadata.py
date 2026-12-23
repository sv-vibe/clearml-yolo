"""A release must advance the version that the lock still records."""

import re
import subprocess
from pathlib import Path

import pytest
from scripts.release_metadata import main, require_higher_version


@pytest.mark.parametrize(("previous", "version"), [("0.61.0", "0.61.1"), ("0.61.0", "0.100.0"), ("0.61.0", "1.0.0")])
def test_a_higher_version_is_accepted(previous: str, version: str) -> None:
    require_higher_version(previous, version)


@pytest.mark.parametrize(("previous", "version"), [("0.59.2", "0.1.0"), ("0.61.0", "0.61.0"), ("0.100.0", "0.61.0")])
def test_an_equal_or_lower_version_is_refused(previous: str, version: str) -> None:
    with pytest.raises(ValueError, match=re.escape(f"{version} must be higher than the previous version {previous}")):
        require_higher_version(previous, version)


@pytest.mark.parametrize(("version", "accepted"), [("0.59.3", True), ("0.1.0", False)])
def test_the_build_command_updates_the_lock_only_for_a_higher_version(
    version: str, accepted: bool, tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    package = '[[package]]\nname = "cy-training-pipelines"\nversion = "{}"\n'
    lock = tmp_path / "uv.lock"
    lock.write_text(package.format("0.59.2"), encoding="utf-8")
    # semantic-release writes the new project version before it runs the build command.
    (tmp_path / "pyproject.toml").write_text(
        f'[project]\nname = "cy-training-pipelines"\nversion = "{version}"\n', encoding="utf-8"
    )
    subprocess.run(["git", "init", "--quiet", str(tmp_path)], check=True)  # noqa: S603, S607 - git in a test-owned directory
    monkeypatch.chdir(tmp_path)
    monkeypatch.setenv("NEW_VERSION", version)
    if accepted:
        main()
    else:
        with pytest.raises(ValueError, match="must be higher"):
            main()
    assert lock.read_text(encoding="utf-8") == package.format(version if accepted else "0.59.2")
