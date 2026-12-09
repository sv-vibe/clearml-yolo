"""The installed documentation is located, named by command help and pointed to for agents."""

import io
import re
import sys
import tomllib
from importlib.metadata import PackageNotFoundError
from importlib.metadata import version as installed_distribution_version
from pathlib import Path
from string import Template

import pytest
from omegaconf import OmegaConf

from clearml_yolo.adapters.storage import documentation
from clearml_yolo.adapters.storage.documentation import (
    BUNDLE_DIRECTORY,
    BUNDLED_PATHS,
    command_page,
    documentation_note,
    documentation_root,
    page_reference,
)
from clearml_yolo.entrypoints import docs
from clearml_yolo.entrypoints.hydra import configs
from clearml_yolo.entrypoints.options import parser_for

ROOT = Path(__file__).resolve().parents[1]
PROJECT = tomllib.loads((ROOT / "pyproject.toml").read_text(encoding="utf-8"))
CONSOLE_SCRIPTS: dict[str, str] = PROJECT["project"]["scripts"]
VERSION = installed_distribution_version("cy-training-pipelines")
_FOUND = documentation_root()
assert _FOUND is not None
INSTALLED: Path = _FOUND
_UTILITIES = ("cy-init-config", "cy-dedup", "cy-batch-estimate", "cy-download-weights", "cy-docs")
# An inline link or image whose target is not an address, a mail link or an anchor of the same page.
_RELATIVE_LINK = re.compile(r"\]\((?!https?://|mailto:|#)([^)\s#]+)(?:#[^)\s]*)?\)")


def _documentation(root: Path) -> Path:
    (root / "docs").mkdir(parents=True)
    (root / "docs" / "README.md").write_text("index\n", encoding="utf-8")
    (root / "DOCS.md").write_text("reference\n", encoding="utf-8")
    return root


def _package(tmp_path: Path) -> Path:
    package = tmp_path / "src" / "clearml_yolo"
    package.mkdir(parents=True)
    return package


def test_wheel_documentation_is_preferred_to_a_checkout(tmp_path: Path) -> None:
    package = _package(tmp_path)
    _documentation(tmp_path)
    assert documentation_root(package) == tmp_path
    bundled = _documentation(package / BUNDLE_DIRECTORY)
    assert documentation_root(package) == bundled


@pytest.mark.parametrize("missing", ["docs/README.md", "DOCS.md"])
def test_incomplete_documentation_is_not_a_root(tmp_path: Path, missing: str) -> None:
    package = _package(tmp_path)
    assert documentation_root(package) is None
    for root in (_documentation(tmp_path), _documentation(package / BUNDLE_DIRECTORY)):
        (root / missing).unlink()
    assert documentation_root(package) is None


def test_checkout_resolves_to_the_repository_root() -> None:
    assert INSTALLED.resolve() == ROOT


def test_checkout_candidate_requires_the_src_layout(tmp_path: Path) -> None:
    # An installed package's grandparent, such as lib/python3.12, is never taken for a checkout.
    package = tmp_path / "site-packages" / "clearml_yolo"
    package.mkdir(parents=True)
    _documentation(tmp_path)
    assert documentation_root(package) is None
    assert documentation_root(_package(tmp_path)) == tmp_path


def test_root_keeps_the_path_the_package_was_imported_from(tmp_path: Path) -> None:
    real = _documentation(tmp_path / "store" / "clearml_yolo" / BUNDLE_DIRECTORY).parent
    environment = tmp_path / "venv"
    environment.mkdir()
    (environment / "clearml_yolo").symlink_to(real, target_is_directory=True)
    assert documentation_root(environment / "clearml_yolo") == environment / "clearml_yolo" / BUNDLE_DIRECTORY


def test_page_is_named_by_its_installed_path_or_its_release_address(monkeypatch: pytest.MonkeyPatch) -> None:
    assert page_reference("docs/commands/cy.md", Path("/site/_documentation")) == (
        "/site/_documentation/docs/commands/cy.md"
    )
    assert page_reference("docs/commands/cy.md", None) == (
        f"https://github.com/sv-vibe/clearml-yolo/blob/v{VERSION}/docs/commands/cy.md"
    )

    def absent(name: str) -> str:
        raise PackageNotFoundError(name)

    monkeypatch.setattr(documentation, "version", absent)
    assert documentation.installed_version() is None
    assert page_reference("docs/commands/cy.md", None) == (
        "https://github.com/sv-vibe/clearml-yolo/blob/master/docs/commands/cy.md"
    )


def test_note_names_the_page_and_the_listing_command() -> None:
    assert documentation_note("docs/commands/cy-val.md") == (
        f"Documentation: {INSTALLED / 'docs' / 'commands' / 'cy-val.md'}\nEvery page: cy-docs\n"
    )


def test_every_console_command_has_a_manual_page_and_a_purpose() -> None:
    assert set(docs.COMMAND_PURPOSES) == set(CONSOLE_SCRIPTS)
    assert all(docs.COMMAND_PURPOSES.values())
    assert command_page("cy-queue") == "docs/queue/README.md"
    assert command_page("cy-train") == "docs/commands/cy-train.md"
    for command in CONSOLE_SCRIPTS:
        assert (ROOT / command_page(command)).is_file(), command


def test_wheel_and_sdist_carry_exactly_the_located_layout() -> None:
    targets = PROJECT["tool"]["hatch"]["build"]["targets"]
    assert targets["wheel"]["force-include"] == {
        path: f"clearml_yolo/{BUNDLE_DIRECTORY}/{path}" for path in BUNDLED_PATHS
    }
    assert {f"/{path}" for path in BUNDLED_PATHS} <= set(targets["sdist"]["include"])
    for path in BUNDLED_PATHS:
        assert (ROOT / path).exists(), path
    assert "MAINTAINING.md" not in BUNDLED_PATHS
    assert "AGENTS.md" not in BUNDLED_PATHS


def _bundled_pages() -> list[Path]:
    pages: list[Path] = []
    for path in BUNDLED_PATHS:
        source = ROOT / path
        pages.extend(sorted(source.rglob("*.md")) if source.is_dir() else [source] if source.suffix == ".md" else [])
    return pages


def test_every_relative_link_resolves_inside_the_bundle() -> None:
    bundled = [ROOT / path for path in BUNDLED_PATHS]
    pages = _bundled_pages()
    assert len(pages) > len(CONSOLE_SCRIPTS)
    checked = 0
    for page in pages:
        if page.name == "CHANGELOG.md":
            # Generated release history: commit subjects, no navigation.
            continue
        for target in _RELATIVE_LINK.findall(page.read_text(encoding="utf-8")):
            resolved = (page.parent / target).resolve()
            assert resolved.exists(), f"{page.relative_to(ROOT)}: {target}"
            assert any(resolved == owner or owner in resolved.parents for owner in bundled), (
                f"{page.relative_to(ROOT)} links outside the bundle: {target}"
            )
            checked += 1
    assert checked > 100


def test_listing_names_the_root_the_entry_files_and_every_command_page() -> None:
    text = docs.listing(Path("/site/_documentation"))
    lines = text.splitlines()
    assert lines[:3] == [
        f"Documentation of cy-training-pipelines {VERSION}",
        "Root: /site/_documentation",
        "Manual index (Russian): /site/_documentation/docs/README.md",
    ]
    assert lines[3:10] == [
        "Reference (English): /site/_documentation/DOCS.md",
        "Glossary: /site/_documentation/GLOSSARY.md",
        "Decisions: /site/_documentation/DECISIONS.md",
        "Changelog: /site/_documentation/CHANGELOG.md",
        "Examples: /site/_documentation/examples",
        "",
        "Command pages:",
    ]
    assert text.endswith("cy-docs.md\n")
    pages = lines[10:]
    assert [line.split()[0] for line in pages] == list(docs.COMMAND_PURPOSES)
    assert [line.split()[1] for line in pages] == [
        f"/site/_documentation/{command_page(command)}" for command in docs.COMMAND_PURPOSES
    ]
    for title, path in docs._ENTRIES:
        assert (ROOT / path).exists(), title


def test_listing_survives_an_unknown_version(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(docs, "installed_version", lambda: None)
    assert docs.listing(ROOT).startswith("Documentation of cy-training-pipelines (version unknown)\n")


def test_command_prints_the_listing(capsys: pytest.CaptureFixture[str]) -> None:
    docs.main([])
    captured = capsys.readouterr()
    assert captured.out == docs.listing(INSTALLED)
    assert captured.err == ""


def test_command_without_documentation_fails_and_names_the_release(
    capsys: pytest.CaptureFixture[str], monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.setattr(docs, "documentation_root", lambda: None)
    with pytest.raises(SystemExit) as failure:
        docs.main([])
    assert failure.value.code == 1
    captured = capsys.readouterr()
    assert captured.out == ""
    assert captured.err == (
        "No documentation is installed with cy-training-pipelines. "
        f"Read https://github.com/sv-vibe/clearml-yolo/blob/v{VERSION}/docs/README.md\n"
    )


def test_agents_pointer_lists_every_command_and_names_no_machine_path(
    capsys: pytest.CaptureFixture[str], monkeypatch: pytest.MonkeyPatch
) -> None:
    # The pointer is committed to a project, so it must not depend on where or what is installed.
    monkeypatch.setattr(docs, "documentation_root", lambda: None)
    docs.main(["--agents-md"])
    captured = capsys.readouterr()
    text = captured.out
    assert captured.err == ""
    assert text == docs.agents_pointer()
    assert text.startswith("## CY commands (`cy-training-pipelines`)\n\n")
    assert text.endswith("|\n")
    assert str(ROOT) not in text
    assert str(INSTALLED) not in text
    assert VERSION not in text
    assert not re.search(r"(?<![\w>`.])/\w", text)
    assert "Run `cy-docs` first." in text
    assert "`docs/commands/<command>.md`" in text
    assert "For `cy-queue` start at `docs/queue/README.md`" in text
    assert "Every page has" not in text
    assert "read `DOCS.md`" in text
    rows = [line for line in text.splitlines() if line.startswith("| `")]
    assert rows == [f"| `{command}` | {purpose} |" for command, purpose in docs.COMMAND_PURPOSES.items()]
    assert text.index("docs/commands/<command>.md") < text.index("read `DOCS.md`")


def test_agents_pointer_text_is_exact() -> None:
    # A project commits this text, so every word of it is part of the interface.
    text = docs.agents_pointer()
    table = text.index("| Command | Purpose |")
    assert text[:table] == (
        "## CY commands (`cy-training-pipelines`)\n"
        "\n"
        "This project runs the `cy*` commands to train object detectors, predict, compute metrics, "
        "compare models, build reports and export. Their settings, rejected keys and messages are "
        "specific to CY and change between versions, so read the installed documentation instead of "
        "composing a command from memory.\n"
        "\n"
        "- Run `cy-docs` first. It prints the directory of the documentation installed with this exact "
        "version and the page of every command.\n"
        "- Before you run or edit a `cy*` command, read its manual page, `docs/commands/<command>.md` "
        "under that directory. For `cy-queue` start at `docs/queue/README.md`, which links the page of "
        "each action. The manual is in Russian; command keys, file names and messages in it are literal. "
        "A command's page has runnable examples and, for most commands, a section on common errors.\n"
        "- For exact defaults, rejected settings and message texts, read `DOCS.md` in the same directory (English).\n"
        "- `<command> --help` ends with the path of that command's page.\n"
        "\n"
    )
    assert text[table:].splitlines()[:2] == ["| Command | Purpose |", "| --- | --- |"]
    assert docs.COMMAND_PURPOSES == {
        "cy": "Whole pipeline in one run: training, predictions, metrics, comparison and report",
        "cy-train": "Train a detector",
        "cy-predict": "Predict with existing weights",
        "cy-val": "Validate existing weights: predictions and metrics in one run",
        "cy-metrics": "Compute metrics from existing predictions and ground truth",
        "cy-compare": "Compare a candidate model with a baseline",
        "cy-report": "Build the technical and business reports from a comparison",
        "cy-queue": "Queue runs on this host and control its GPUs",
        "cy-ground-truth": "Convert a YOLO dataset into the ground-truth CSV",
        "cy-export": "Export Faster R-CNN to ONNX and TensorRT and verify the engine",
        "cy-init-config": "Write an editable YAML configuration tree for a command and model",
        "cy-dedup": "Replace identical cached images with reflink clones",
        "cy-download-weights": "Prepare model weights and sources on the host in advance",
        "cy-batch-estimate": "Measure the largest batch size on the GPUs and fill the batch size table",
        "cy-docs": "Print where this documentation is installed",
    }


@pytest.mark.parametrize("command", _UTILITIES)
def test_utility_help_ends_with_the_manual_page(command: str, capsys: pytest.CaptureFixture[str]) -> None:
    parser = parser_for(command)
    note = documentation_note(command_page(command))
    assert note not in parser.format_help()
    stream = io.StringIO()
    parser.print_help(stream)
    assert stream.getvalue() == f"{parser.format_help()}\n{note}"
    with pytest.raises(SystemExit) as finished:
        parser.parse_args(["--help"])
    assert finished.value.code == 0
    captured = capsys.readouterr()
    assert captured.out == stream.getvalue()
    assert captured.err == ""
    assert Path(captured.out.splitlines()[-2].removeprefix("Documentation: ")).is_file()


@pytest.mark.parametrize("command", _UTILITIES)
def test_utility_help_with_a_closed_stdout_goes_to_stderr(
    command: str, capsys: pytest.CaptureFixture[str], monkeypatch: pytest.MonkeyPatch
) -> None:
    parser = parser_for(command)
    expected = f"{parser.format_help()}\n{documentation_note(command_page(command))}"
    capsys.readouterr()
    monkeypatch.setattr(sys, "stdout", None)
    parser.print_help()
    monkeypatch.undo()
    captured = capsys.readouterr()
    assert captured.err == expected
    assert captured.out == ""


def test_docs_parser_reads_the_pointer_flag() -> None:
    assert vars(docs.parser().parse_args([])) == {"agents_md": False}
    assert vars(docs.parser().parse_args(["--agents-md"])) == {"agents_md": True}
    assert docs.parser().prog == "cy-docs"


def _rendered_help(name: str, command: str) -> str:
    """Resolve the help template as Hydra does: interpolation first, then `string.Template`."""
    config = OmegaConf.create({"hydra": {"help": OmegaConf.structured(configs.command_help(name, command))}})
    return Template(config.hydra.help.template).substitute(
        FLAGS_HELP="", HYDRA_CONFIG_GROUPS="", APP_CONFIG_GROUPS="", CONFIG="key: value\n"
    )


def test_hydra_help_ends_with_the_manual_page() -> None:
    text = _rendered_help("metrics", "cy-metrics")
    assert text.endswith(
        "key: value\n\n"
        f"Documentation: {INSTALLED / 'docs' / 'commands' / 'cy-metrics.md'}\n"
        "Every page: cy-docs\n"
        "Use --hydra-help to view Hydra specific help\n\n"
    )


@pytest.mark.parametrize("location", ["/opt/$HOME/site", "/opt/${hydra.job.name}/site", "/opt/$$/${x}$"])
def test_hydra_help_keeps_an_unusual_install_path_literal(location: str, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(configs, "documentation_note", lambda page: f"Documentation: {location}/{page}\n")
    text = _rendered_help("train", "cy-train")
    assert f"\nDocumentation: {location}/docs/commands/cy-train.md\n" in text
