"""Project-local display name collision resolution without changing run routing."""

import operator
import re
import secrets
import subprocess
import sys
import textwrap
import types
from collections.abc import Callable, Iterator
from pathlib import Path
from types import SimpleNamespace
from typing import Any

import pytest

from clearml_yolo.adapters.clearml import naming as clearml_naming

# The naming_sdk fixture replaces the suffix source; tests of the real one restore it.
_READABLE_SUFFIX = clearml_naming._readable_suffix


@pytest.fixture
def naming_sdk(monkeypatch: pytest.MonkeyPatch) -> SimpleNamespace:
    records: dict[str, list[Any]] = {"tasks": [], "models": []}
    calls: list[dict[str, Any]] = []
    resources: dict[tuple[str, str], Any] = {}
    configuration: dict[str, Any] = {}

    def resource(task: Any, key: str, factory: Callable[[], Any]) -> Any:
        identity = (task.id, key)
        if identity not in resources:
            resources[identity] = factory()
        return resources[identity]

    def query_tasks(**kwargs: Any) -> list[dict[str, str]]:
        calls.append(kwargs)
        assert kwargs["project_name"] == "project.+"
        assert kwargs["task_filter"] == {"system_tags": []}
        return [
            {"id": row.id, "name": row.name, "project": row.project}
            for row in records["tasks"]
            if re.search(kwargs["task_name"], row.name)
        ]

    def query_models(**kwargs: Any) -> list[Any]:
        calls.append(kwargs)
        assert kwargs["project_name"] == "project.+"
        assert kwargs["include_archived"] is True
        assert kwargs["only_published"] is False
        return list(records["models"])

    module = types.ModuleType("clearml")
    module.Task = SimpleNamespace(query_tasks=query_tasks)  # type: ignore[attr-defined]
    module.Model = SimpleNamespace(query_models=query_models)  # type: ignore[attr-defined]
    monkeypatch.setitem(sys.modules, "clearml", module)
    monkeypatch.setattr(clearml_naming, "invocation_resource", resource)
    monkeypatch.setattr(
        clearml_naming,
        "record_run_configuration",
        lambda _task, values: configuration.update(values),
    )
    monkeypatch.setattr(clearml_naming, "task_identity", lambda task: ("project.+", task.name, task.id))
    monkeypatch.setattr(clearml_naming, "_readable_suffix", lambda: "gentle-otter")
    task = SimpleNamespace(id="own-task", project="project-id", name="run.+")

    def rename(name: str) -> None:
        task.name = name

    task.set_name = rename
    return SimpleNamespace(
        task=task,
        records=records,
        calls=calls,
        resources=resources,
        configuration=configuration,
    )


def test_unused_names_and_current_records_are_preserved(naming_sdk: SimpleNamespace) -> None:
    task = naming_sdk.task
    naming_sdk.records["tasks"] = [
        task,
        SimpleNamespace(id="other", name="run.+\n", project=task.project),
    ]
    naming_sdk.records["models"] = [
        SimpleNamespace(id="own-model", name="detector", project=task.project),
        SimpleNamespace(id="elsewhere", name="detector", project="other-project"),
    ]
    state = clearml_naming.initialize_naming(task)
    assert state.requested_task_name == state.effective_task_name == "run.+"
    assert clearml_naming.resolve_model_name(task, "detector", model_id="own-model") == "detector"
    assert state.suffix is None


def test_archived_task_collision_and_model_share_readable_suffix(
    naming_sdk: SimpleNamespace,
) -> None:
    task = naming_sdk.task
    naming_sdk.records["tasks"] = [
        SimpleNamespace(id="archived", name=task.name, project=task.project, system_tags=["archived"])
    ]
    state = clearml_naming.initialize_naming(task)
    assert task.name == "run.+-gentle-otter"
    assert clearml_naming.resolve_model_name(task, "detector", model_id="own-model") == "detector-gentle-otter"
    assert state.requested_task_name == "run.+"


def test_archived_model_collision_renames_both_displays(naming_sdk: SimpleNamespace) -> None:
    task = naming_sdk.task
    state = clearml_naming.initialize_naming(task)
    naming_sdk.records["models"] = [
        SimpleNamespace(id="archived", name="detector", project=task.project, system_tags=["archived"])
    ]
    assert clearml_naming.resolve_model_name(task, "detector", model_id="own-model") == "detector-gentle-otter"
    assert task.name == "run.+-gentle-otter"
    assert state.effective_model_name == "detector-gentle-otter"


def test_collision_is_rechecked_after_rename_and_retried(
    naming_sdk: SimpleNamespace, monkeypatch: pytest.MonkeyPatch
) -> None:
    task = naming_sdk.task
    original = task.set_name
    suffixes = iter(["gentle-otter", "brave-badger"])
    monkeypatch.setattr(clearml_naming, "_readable_suffix", lambda: next(suffixes))
    naming_sdk.records["tasks"] = [SimpleNamespace(id="occupied", name=task.name, project=task.project)]

    def race(name: str) -> None:
        original(name)
        if name.endswith("gentle-otter"):
            naming_sdk.records["tasks"].append(SimpleNamespace(id="racer", name=name, project=task.project))

    task.set_name = race
    state = clearml_naming.initialize_naming(task)
    assert state.effective_task_name == "run.+-brave-badger"


def test_twenty_suffix_attempts_exhaust_cleanly(naming_sdk: SimpleNamespace, monkeypatch: pytest.MonkeyPatch) -> None:
    task = naming_sdk.task
    attempts: list[str] = []

    def suffix() -> str:
        attempts.append("gentle-otter")
        return "gentle-otter"

    monkeypatch.setattr(clearml_naming, "_readable_suffix", suffix)
    naming_sdk.records["tasks"] = [
        SimpleNamespace(id=str(index), name=name, project=task.project)
        for index, name in enumerate([task.name, task.name + "-gentle-otter"])
    ]
    with pytest.raises(clearml_naming.NameResolutionError, match="20"):
        clearml_naming.initialize_naming(task)
    assert len(attempts) == 20


def test_clones_resolve_a_fresh_state(naming_sdk: SimpleNamespace) -> None:
    task = naming_sdk.task
    clearml_naming.initialize_naming(task)
    naming_sdk.records["tasks"] = [SimpleNamespace(id="source", name=task.name, project=task.project)]
    task.id = "clone"
    state = clearml_naming.initialize_naming(task)
    assert state.effective_task_name == "run.+-gentle-otter"


def test_task_collision_in_another_project_is_ignored(naming_sdk: SimpleNamespace) -> None:
    task = naming_sdk.task
    naming_sdk.records["tasks"] = [SimpleNamespace(id="foreign", name=task.name, project="foreign-project")]
    assert clearml_naming.initialize_naming(task).effective_task_name == "run.+"


def test_model_suffix_collision_retries_and_preserves_both_requested_names(
    naming_sdk: SimpleNamespace, monkeypatch: pytest.MonkeyPatch
) -> None:
    task = naming_sdk.task
    state = clearml_naming.initialize_naming(task)
    suffixes = iter(["gentle-otter", "brave-badger"])
    monkeypatch.setattr(clearml_naming, "_readable_suffix", lambda: next(suffixes))
    naming_sdk.records["models"] = [
        SimpleNamespace(id=str(index), name=name, project=task.project)
        for index, name in enumerate(["detector", "detector-gentle-otter"])
    ]
    assert clearml_naming.resolve_model_name(task, "detector", model_id="own-model") == "detector-brave-badger"
    assert state.requested_task_name == "run.+"
    assert state.requested_model_name == "detector"
    assert task.name == "run.+-brave-badger"


def test_rejected_rename_is_actionable(naming_sdk: SimpleNamespace) -> None:
    task = naming_sdk.task
    naming_sdk.records["tasks"] = [SimpleNamespace(id="occupied", name=task.name, project=task.project)]
    task.set_name = lambda _name: None
    with pytest.raises(clearml_naming.NameResolutionError, match="rejected"):
        clearml_naming.initialize_naming(task)


def test_initialized_name_is_reused_without_additional_search(naming_sdk: SimpleNamespace) -> None:
    task = naming_sdk.task
    first = clearml_naming.initialize_naming(task)
    calls = len(naming_sdk.calls)
    assert clearml_naming.initialize_naming(task) is first
    assert len(naming_sdk.calls) == calls


def test_requested_and_effective_names_persist_in_result_only_section(
    naming_sdk: SimpleNamespace,
) -> None:
    task = naming_sdk.task
    clearml_naming.initialize_naming(task)
    assert naming_sdk.configuration == {
        "display_names": {
            "requested_task_name": "run.+",
            "effective_task_name": "run.+",
            "requested_model_name": None,
            "effective_model_name": None,
            "suffix": None,
        }
    }
    naming_sdk.records["models"] = [SimpleNamespace(id="previous", name="detector", project=task.project)]
    clearml_naming.resolve_model_name(task, "detector", model_id="own-model")
    assert naming_sdk.configuration == {
        "display_names": {
            "requested_task_name": "run.+",
            "effective_task_name": "run.+-gentle-otter",
            "requested_model_name": "detector",
            "effective_model_name": "detector-gentle-otter",
            "suffix": "gentle-otter",
        }
    }


def test_repeated_post_model_write_races_exhaust_twenty_suffix_attempts(
    naming_sdk: SimpleNamespace, monkeypatch: pytest.MonkeyPatch
) -> None:
    task = naming_sdk.task
    writes: list[str] = []
    attempts: list[str] = []

    def suffix() -> str:
        value = f"gentle-otter-{len(attempts)}"
        attempts.append(value)
        return value

    def write(name: str) -> None:
        writes.append(name)
        naming_sdk.records["models"].append(SimpleNamespace(id=f"racer-{len(writes)}", name=name, project=task.project))

    monkeypatch.setattr(clearml_naming, "_readable_suffix", suffix)
    with pytest.raises(clearml_naming.NameResolutionError, match="20"):
        clearml_naming.resolve_model_name(task, "detector", model_id="own-model", write_model_name=write)
    assert len(attempts) == 20
    assert len(writes) == 21


@pytest.fixture
def word_package(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> Iterator[Callable[[str | None], Path]]:
    """Point the loader at a stand-in package directory whose `names.py` holds the given source."""
    clearml_naming._word_lists.cache_clear()

    def install(source: str | None) -> Path:
        package = tmp_path / "words_package"
        package.mkdir()
        # A package whose import would fail proves that only names.py is executed.
        (package / "__init__.py").write_text("raise RuntimeError('the package initializer must not run')\n")
        if source is not None:
            (package / "names.py").write_text(source, encoding="utf-8")
        monkeypatch.syspath_prepend(str(tmp_path))
        monkeypatch.setattr(clearml_naming, "_WORD_PACKAGE", "words_package")
        return package / "names.py"

    yield install
    clearml_naming._word_lists.cache_clear()


def test_library_gives_at_least_4096_distinct_suffixes() -> None:
    clearml_naming._word_lists.cache_clear()
    adjectives, surnames = clearml_naming._word_lists()
    suffixes = {f"{adjective}-{surname}" for adjective in adjectives for surname in surnames}
    # names-generator 0.4.x: 108 adjectives x 236 surnames.
    assert len(suffixes) == len(adjectives) * len(surnames) >= 4096
    assert all(re.fullmatch(r"[a-z0-9]+-[a-z0-9]+", suffix) for suffix in suffixes)


def test_readable_suffix_draws_one_adjective_then_one_surname_with_secrets_choice(
    word_package: Callable[[str | None], Path], monkeypatch: pytest.MonkeyPatch
) -> None:
    word_package("LEFT = ['calm', 'keen']\nRIGHT = ('otter', 'badger7')\n")
    assert clearml_naming._word_lists() == (("calm", "keen"), ("otter", "badger7"))
    monkeypatch.setattr(secrets, "choice", operator.itemgetter(-1))
    assert clearml_naming._readable_suffix() == "keen-badger7"
    assert "words_package" not in sys.modules
    assert "_clearml_yolo_names_generator_words" not in sys.modules


def test_word_lists_are_loaded_once(word_package: Callable[[str | None], Path]) -> None:
    source = word_package("LEFT = ['calm']\nRIGHT = ['otter']\n")
    first = clearml_naming._word_lists()
    source.unlink()
    assert clearml_naming._word_lists() is first


def test_missing_word_package_fails_loudly(monkeypatch: pytest.MonkeyPatch) -> None:
    clearml_naming._word_lists.cache_clear()
    monkeypatch.setattr(clearml_naming, "_WORD_PACKAGE", "cy_absent_word_package")
    with pytest.raises(clearml_naming.NameResolutionError, match="not installed as a package"):
        clearml_naming._word_lists()


def test_word_package_that_is_a_plain_module_fails_loudly(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    clearml_naming._word_lists.cache_clear()
    (tmp_path / "cy_flat_words.py").write_text("LEFT = ['calm']\nRIGHT = ['otter']\n")
    monkeypatch.syspath_prepend(str(tmp_path))
    monkeypatch.setattr(clearml_naming, "_WORD_PACKAGE", "cy_flat_words")
    with pytest.raises(clearml_naming.NameResolutionError, match="not installed as a package"):
        clearml_naming._word_lists()


@pytest.mark.parametrize("source", [None, "LEFT = [", "raise RuntimeError('broken')\n", "from . import absent\n"])
def test_absent_or_broken_word_file_fails_loudly_with_its_cause(
    word_package: Callable[[str | None], Path], source: str | None
) -> None:
    path = word_package(source)
    with pytest.raises(clearml_naming.NameResolutionError, match="Cannot load") as failure:
        clearml_naming._word_lists()
    assert str(path) in str(failure.value)
    assert isinstance(failure.value.__cause__, OSError | SyntaxError | RuntimeError | ImportError)


def test_word_package_entry_without_a_spec_fails_loudly(monkeypatch: pytest.MonkeyPatch) -> None:
    clearml_naming._word_lists.cache_clear()
    monkeypatch.setitem(sys.modules, "cy_stub_word_package", types.SimpleNamespace(__spec__=None))
    monkeypatch.setattr(clearml_naming, "_WORD_PACKAGE", "cy_stub_word_package")
    with pytest.raises(clearml_naming.NameResolutionError, match="cannot be located") as failure:
        clearml_naming._word_lists()
    assert isinstance(failure.value.__cause__, ValueError)


@pytest.mark.parametrize(
    ("source", "name"),
    [
        ("RIGHT = ['otter']\n", "LEFT"),
        ("LEFT = ['calm']\n", "RIGHT"),
        ("LEFT = []\nRIGHT = ['otter']\n", "LEFT"),
        ("LEFT = ['calm']\nRIGHT = ()\n", "RIGHT"),
        ("LEFT = 'calm'\nRIGHT = ['otter']\n", "LEFT"),
        ("LEFT = ['calm']\nRIGHT = {'otter'}\n", "RIGHT"),
    ],
)
def test_missing_or_malformed_word_list_fails_loudly(
    word_package: Callable[[str | None], Path], source: str, name: str
) -> None:
    word_package(source)
    with pytest.raises(clearml_naming.NameResolutionError, match=f"{name} in .* is not a nonempty word list"):
        clearml_naming._word_lists()


@pytest.mark.parametrize("word", ["'Zen'", "'new_word'", '"d\'arc"', "''", "'two-part'", "'calm\\n'", "7", "None"])
@pytest.mark.parametrize("name", ["LEFT", "RIGHT"])
def test_library_word_outside_the_suffix_alphabet_fails_loudly(
    word_package: Callable[[str | None], Path], name: str, word: str
) -> None:
    lists = {"LEFT": "['calm']", "RIGHT": "['otter']"} | {name: f"['fine', {word}]"}
    word_package(f"LEFT = {lists['LEFT']}\nRIGHT = {lists['RIGHT']}\n")
    expected = f"{name} in .* unsupported display-name words"
    with pytest.raises(clearml_naming.NameResolutionError, match=expected) as failure:
        clearml_naming._word_lists()
    assert "fine" not in str(failure.value)


def test_unsupported_library_word_propagates_instead_of_counting_as_an_attempt(
    naming_sdk: SimpleNamespace, word_package: Callable[[str | None], Path], monkeypatch: pytest.MonkeyPatch
) -> None:
    task = naming_sdk.task
    naming_sdk.records["tasks"] = [SimpleNamespace(id="occupied", name=task.name, project=task.project)]
    word_package("LEFT = ['calm']\nRIGHT = ['Otter']\n")
    monkeypatch.setattr(clearml_naming, "_readable_suffix", _READABLE_SUFFIX)
    with pytest.raises(clearml_naming.NameResolutionError, match="unsupported display-name words"):
        clearml_naming.initialize_naming(task)
    # One query found the collision; the failed draw was not retried as an occupied name.
    assert len(naming_sdk.calls) == 1
    assert task.name == "run.+"


_NO_IMPORT_EFFECT_PROBE = """
import argparse, logging, os, sys, tempfile

before = (
    logging.getLogRecordFactory(),
    logging.getLoggerClass(),
    logging.getLevelName(25),
    argparse._VersionAction.__call__,
)
# Every Hydra command imports this module, and with it the naming adapter.
import clearml_yolo.entrypoints.hydra.common

gone = tempfile.mkdtemp()
os.chdir(gone)
os.rmdir(gone)

from clearml_yolo.adapters.clearml import naming

adjective, surname = naming._readable_suffix().split("-")
lists = naming._word_lists()
assert adjective in lists[0] and surname in lists[1], (adjective, surname)
after = (
    logging.getLogRecordFactory(),
    logging.getLoggerClass(),
    logging.getLevelName(25),
    argparse._VersionAction.__call__,
)
assert after == before, (before, after)
assert before[2] == "Level 25", before[2]
loaded = sorted(name for name in sys.modules if name.split(".")[0] in {"cmdkit", "names_generator"})
assert loaded == [], loaded
print("clean", len(lists[0]), len(lists[1]))
"""


def test_generating_a_suffix_leaves_logging_argparse_and_sys_modules_untouched() -> None:
    # A fresh interpreter in a deleted working directory: other tests cannot pollute it.
    result = subprocess.run(  # noqa: S603 - the interpreter running the suite, a fixed probe
        [sys.executable, "-c", textwrap.dedent(_NO_IMPORT_EFFECT_PROBE)],
        capture_output=True,
        text=True,
        timeout=120,
        check=False,
    )
    assert result.returncode == 0, result.stderr
    assert result.stdout.split()[0] == "clean"
