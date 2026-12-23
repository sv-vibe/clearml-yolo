"""cveta2 image mirror discovery remains optional, scoped and read-only."""

from pathlib import Path

import pytest
import yaml

from clearml_yolo.adapters.storage.image_replicas import local_replicas, replica_roots

_KEY = Path("images/org/project.name.23/subset/frame.jpg")


def _image(root: Path, key: Path = _KEY) -> Path:
    path = root / key
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(b"test")
    return path


def test_replicas_follow_config_order_and_device(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    source, first, second = (_image(tmp_path / name) for name in ("source", "z", "a"))
    config = tmp_path / "global.yaml"
    folders = [tmp_path / name for name in ("z", "missing", "source", "a")]
    config.write_text(yaml.safe_dump({"schema_version": 1, "cache_folders": [str(root) for root in folders]}))
    monkeypatch.setenv("CVETA2_GLOBAL_CONFIG", str(config))
    roots = replica_roots()
    device = first.stat().st_dev
    assert list(local_replicas(source, roots, device)) == [first, second]
    assert not list(local_replicas(source, roots, device + 1))
    first.unlink()
    assert list(local_replicas(source, roots, device)) == [second]
    assert not (tmp_path / "missing").exists()


@pytest.mark.parametrize("text", ["cache_folders: [", "cache_folders: relative", "cache_folders: [/]", "{}", "[]"])
def test_unusable_config_disables_replicas(tmp_path: Path, monkeypatch: pytest.MonkeyPatch, text: str) -> None:
    config = tmp_path / "global.yaml"
    monkeypatch.delenv("CVETA2_GLOBAL_CONFIG", raising=False)
    assert replica_roots() == ()
    monkeypatch.setenv("CVETA2_GLOBAL_CONFIG", str(config))
    assert replica_roots() == ()
    config.write_text(text)
    assert replica_roots() == ()


@pytest.mark.parametrize("suffix", ["", "/nested", "/./nested", "/../cache"])
def test_ambiguous_cache_roots_are_ignored(tmp_path: Path, monkeypatch: pytest.MonkeyPatch, suffix: str) -> None:
    root = tmp_path / "cache"
    (root / "nested").mkdir(parents=True)
    config = tmp_path / "global.yaml"
    config.write_text(yaml.safe_dump({"cache_folders": [str(root), str(root) + suffix]}))
    monkeypatch.setenv("CVETA2_GLOBAL_CONFIG", str(config))
    assert replica_roots() == ()


@pytest.mark.parametrize("key", ["org/p.1/a.png", "images/o/p/a.png", "images/o/.1/a.png", "images/o/p.1/../a.png"])
def test_export_requires_project_key(tmp_path: Path, key: str) -> None:
    roots = tmp_path / "one", tmp_path / "two"
    source, mirror = (_image(root, Path(key)) for root in roots)
    assert not list(local_replicas(source, roots, mirror.stat().st_dev))


def test_no_basename_search_across_projects_or_subdirectories(tmp_path: Path) -> None:
    roots = tmp_path / "one", tmp_path / "two"
    source = _image(roots[0])
    _image(roots[1], Path("images/org/project.name.24/subset/frame.jpg"))
    _image(roots[1], Path("images/org/project.name.23/other/frame.jpg"))
    assert not list(local_replicas(source, roots, source.stat().st_dev))
    assert not list(local_replicas(_image(tmp_path / "outside"), roots, source.stat().st_dev))


@pytest.mark.parametrize("part", ["images", "images/org/project.name.23/subset", str(_KEY)])
@pytest.mark.parametrize("side", [0, 1])
def test_symlink_below_either_root_excludes_candidate(tmp_path: Path, part: str, side: int) -> None:
    roots = tmp_path / "one", tmp_path / "two"
    source = _image(roots[0])
    _image(roots[1])
    link = roots[side] / part
    target = tmp_path / "outside"
    link.rename(target)
    link.symlink_to(target)
    assert not list(local_replicas(source, roots, source.stat().st_dev))
