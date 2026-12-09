"""Resolve project-local experiment/model display names without changing file routing."""

import functools
import importlib.machinery
import importlib.util
import re
import secrets
import types
from collections.abc import Callable
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Any, cast

from clearml_yolo.adapters.clearml.session import (
    ArtifactUploadError,
    invocation_resource,
    record_run_configuration,
    task_identity,
)
from clearml_yolo.adapters.observability.tracing import trace_operation

MAX_NAME_ATTEMPTS = 20
# The words come from names-generator (the Moby lists): `<adjective>-<surname>`. No reader parses
# a suffix, so names issued from earlier word lists stay valid.
_WORD = re.compile(r"[a-z0-9]+")
_WORD_PACKAGE = "names_generator"
_WORD_LIST_NAMES = ("LEFT", "RIGHT")


class NameResolutionError(ArtifactUploadError):
    """A project-local unique display name could not be verified."""


@dataclass
class NamingState:
    """Requested names remain intact while a shared suffix controls display names."""

    requested_task_name: str
    effective_task_name: str
    requested_model_name: str | None = None
    effective_model_name: str | None = None
    suffix: str | None = None


def _load_word_lists() -> tuple[tuple[str, ...], tuple[str, ...]]:
    """Load the names-generator word lists without importing the package.

    `import names_generator` runs its `__init__`, which imports cmdkit for the library's own
    command line; that replaces logging's record factory and logger class, patches argparse's
    version action and reads the working directory. CY needs only the data module `names.py`,
    so it executes that one file as a private module that never enters `sys.modules`.
    """
    try:
        package = importlib.util.find_spec(_WORD_PACKAGE)
    except (ImportError, ValueError) as error:
        # find_spec raises ValueError for a sys.modules entry without a spec, such as a stub.
        raise NameResolutionError("names-generator cannot be located; display-name suffixes need it") from error
    locations = [] if package is None else list(package.submodule_search_locations or ())
    if not locations:
        raise NameResolutionError("names-generator is not installed as a package; display-name suffixes need it")
    source = Path(locations[0]) / "names.py"
    module = types.ModuleType("_clearml_yolo_names_generator_words")
    try:
        importlib.machinery.SourceFileLoader(module.__name__, str(source)).exec_module(module)
    except Exception as error:
        raise NameResolutionError(f"Cannot load the names-generator word lists from {source}") from error
    lists: list[tuple[str, ...]] = []
    for name in _WORD_LIST_NAMES:
        words = getattr(module, name, None)
        if not isinstance(words, list | tuple) or not words:
            raise NameResolutionError(f"names-generator {name} in {source} is not a nonempty word list")
        unsupported = [word for word in words if not isinstance(word, str) or _WORD.fullmatch(word) is None]
        if unsupported:
            raise NameResolutionError(
                f"names-generator {name} in {source} has unsupported display-name words {unsupported!r}"
            )
        lists.append(tuple(words))
    return lists[0], lists[1]


# One read per process. Assigned rather than decorated so that mutation testing reaches the loader.
_word_lists = functools.cache(_load_word_lists)


def _readable_suffix() -> str:
    # secrets.choice draws from the operating-system generator (SystemRandom).
    adjectives, surnames = _word_lists()
    return f"{secrets.choice(adjectives)}-{secrets.choice(surnames)}"


def _display_name(requested: str, suffix: str | None) -> str:
    return requested if suffix is None else f"{requested}-{suffix}"


@trace_operation("clearml.naming.task_query")
def _task_collision(task: Any, name: str) -> bool:
    from clearml import Task

    project_name, _, _ = task_identity(task)
    # query_tasks paginates all results and has no implicit archived-task exclusion.
    # SDK annotations include IDs-only responses; additional fields select mappings.
    rows = cast(
        list[dict[str, str]],
        Task.query_tasks(
            project_name=project_name,
            task_name=rf"\A(?:{re.escape(name)})\Z(?![\s\S])",
            additional_return_fields=["name", "project"],
            task_filter={"system_tags": []},
        ),
    )
    return any(
        row["id"] != str(task.id) and row["name"] == name and row["project"] == str(task.project) for row in rows
    )


@trace_operation("clearml.naming.model_query")
def _model_collision(task: Any, name: str, model_id: str | None) -> bool:
    from clearml import Model

    project_name, _, _ = task_identity(task)
    models = Model.query_models(
        project_name=project_name,
        model_name=name,
        include_archived=True,
        only_published=False,
    )
    # Explicit filtering also guards SDK regex end anchors and project selection.
    return any(
        str(model.id) != model_id and model.name == name and str(model.project) == str(task.project) for model in models
    )


def _occupied(task: Any, state: NamingState, suffix: str | None, model_id: str | None) -> bool:
    task_name = _display_name(state.requested_task_name, suffix)
    task_occupied = _task_collision(task, task_name)
    model_occupied = (
        _model_collision(task, _display_name(state.requested_model_name, suffix), model_id)
        if state.requested_model_name is not None
        else False
    )
    return task_occupied or model_occupied


@trace_operation("clearml.naming.resolve")
def _resolve(
    task: Any,
    state: NamingState,
    model_id: str | None = None,
    write_model_name: Callable[[str], None] | None = None,
) -> None:
    suffix = state.suffix
    for attempt in range(MAX_NAME_ATTEMPTS + 1):
        if attempt:
            suffix = _readable_suffix()
        if _occupied(task, state, suffix, model_id):
            continue
        task_name = _display_name(state.requested_task_name, suffix)
        if task.name != task_name:
            with trace_operation("clearml.naming.task_write"):
                task.set_name(task_name)
        if task.name != task_name:
            raise NameResolutionError("ClearML rejected the effective experiment name")
        model_name = (
            _display_name(state.requested_model_name, suffix) if state.requested_model_name is not None else None
        )
        if write_model_name is not None and model_name is not None:
            with trace_operation("clearml.naming.model_write"):
                write_model_name(model_name)
        # Check again after the write: concurrent invocations can choose the same candidate.
        if _occupied(task, state, suffix, model_id):
            continue
        state.suffix = suffix
        state.effective_task_name = task_name
        state.effective_model_name = model_name
        return
    raise NameResolutionError(f"Cannot resolve project-local experiment/model names after {MAX_NAME_ATTEMPTS} attempts")


def initialize_naming(task: Any) -> NamingState:
    """Capture this invocation's requested name and resolve a fresh experiment name."""
    if task is None:
        raise NameResolutionError("Display naming requires an invocation-owned task")
    # Read before any rename so session identity can freeze output routing lazily.
    _, requested_name, _ = task_identity(task)

    def create() -> NamingState:
        if not requested_name:
            raise NameResolutionError("Experiment display name must be nonempty")
        state = NamingState(requested_name, requested_name)
        _resolve(task, state)
        record_run_configuration(task, {"display_names": asdict(state)})
        return state

    return invocation_resource(task, "clearml_naming", create)


def resolve_model_name(
    task: Any,
    requested_name: str,
    *,
    model_id: str,
    write_model_name: Callable[[str], None] | None = None,
) -> str:
    """Resolve shared display names, rechecking collisions after the actual model write.

    Native publication supplies its writer so constructor/name-update races can retry
    against the same model ID before final metadata expectations are established.
    """
    if not requested_name or not model_id:
        raise NameResolutionError("Model display name and owned model ID must be nonempty")
    state = initialize_naming(task)
    if state.requested_model_name not in {None, requested_name}:
        raise NameResolutionError("One invocation cannot change its requested best-model name")
    state.requested_model_name = requested_name
    _resolve(task, state, model_id, write_model_name)
    record_run_configuration(task, {"display_names": asdict(state)})
    assert state.effective_model_name is not None  # noqa: S101 - established by _resolve
    return state.effective_model_name
