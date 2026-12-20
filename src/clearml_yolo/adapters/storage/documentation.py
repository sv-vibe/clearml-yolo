"""Locate the documentation that ships with the installed distribution."""

from importlib.metadata import PackageNotFoundError, version
from pathlib import Path

DISTRIBUTION = "cy-training-pipelines"
REPOSITORY_URL = "https://github.com/sv-vibe/clearml-yolo"
BUNDLE_DIRECTORY = "_documentation"
# The wheel keeps the repository-root layout, so relative links between these files resolve.
BUNDLED_PATHS = (
    "README.md",
    "README.ru.md",
    "README.lv.md",
    "GLOSSARY.md",
    "GLOSSARY.ru.md",
    "GLOSSARY.lv.md",
    "DOCS.md",
    "DECISIONS.md",
    "CHANGELOG.md",
    "docs",
    "examples",
)
MANUAL_INDEX = "docs/README.md"
REFERENCE = "DOCS.md"
QUEUE_COMMAND = "cy-queue"
QUEUE_INDEX = "docs/queue/README.md"


def command_page(command: str) -> str:
    """Return the manual page of a console command, relative to the documentation root."""
    return QUEUE_INDEX if command == QUEUE_COMMAND else f"docs/commands/{command}.md"


def documentation_root(package: Path | None = None) -> Path | None:
    """Return the directory that holds the documentation of this installation.

    A wheel carries the documentation inside the package. An editable install runs the
    package from a checkout's `src` directory, where the wheel's copy is not beside the
    code, so the checkout root, which has the same layout, is the second candidate. The
    path is not resolved: it stays inside the environment the package was imported from.
    """
    directory = Path(__file__).parents[2] if package is None else package
    candidates = [directory / BUNDLE_DIRECTORY]
    if directory.parent.name == "src":
        candidates.append(directory.parent.parent)
    for root in candidates:
        if (root / MANUAL_INDEX).is_file() and (root / REFERENCE).is_file():
            return root
    return None


def installed_version() -> str | None:
    try:
        return version(DISTRIBUTION)
    except PackageNotFoundError:
        return None


def page_reference(page: str, root: Path | None) -> str:
    """Name one page: its installed path, or its address at the installed release when nothing is installed."""
    if root is not None:
        return str(root / page)
    release = installed_version()
    return f"{REPOSITORY_URL}/blob/{'master' if release is None else f'v{release}'}/{page}"


def documentation_note(page: str) -> str:
    """Return the lines that end a command's help: its manual page and how to list the others."""
    return f"Documentation: {page_reference(page, documentation_root())}\nEvery page: cy-docs\n"
