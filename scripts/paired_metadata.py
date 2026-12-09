"""Verify that the installed wheel owns both Python packages and every console script."""

import json
import subprocess  # noqa: S404 - exercise the installed worker in its own interpreter
import sys
import tomllib
from importlib.metadata import distribution
from pathlib import Path

from omegaconf import DictConfig, OmegaConf

import clearml_yolo
import cy_queue
from clearml_yolo.adapters.storage.documentation import (
    BUNDLE_DIRECTORY,
    BUNDLED_PATHS,
    command_page,
    documentation_root,
)
from clearml_yolo.scheduling.composition import Command, worker_module
from cy_queue.core.queue import ResourceRequest
from cy_queue.entrypoints.hydra.queue_config import compose_snapshots, write_execution_config


def _verify_worker_recipe(command: Command) -> None:
    """Round-trip an allocated snapshot through the installed CY worker's Hydra entrypoint."""
    directory = Path.cwd() / command
    directory.mkdir()
    epochs = 100
    (snapshot,) = compose_snapshots(
        ["model=rfdetr/nano", "ground_truth=input.csv", f"model.train.epochs={epochs}"],
        ResourceRequest(gpus=1),
        project_root=Path.cwd(),
        command=command,
    )
    frozen = json.loads(snapshot.config_json)
    if "ultralytics" in frozen or "ultralytics_predict" in frozen or "source_dir" in frozen["model"]:
        raise ValueError("Installed queue froze an inactive RF-DETR setting")
    execution = write_execution_config(snapshot, 1, directory)
    output = subprocess.check_output(  # noqa: S603 - fixed installed module and locally generated YAML
        [
            sys.executable,
            "-I",
            "-m",
            worker_module(command),
            "--config-dir",
            str(directory),
            "--config-name",
            execution.stem,
            "--cfg",
            "job",
        ],
        text=True,
    )
    job = OmegaConf.create(output)
    expected = OmegaConf.load(execution)
    if not isinstance(expected, DictConfig):
        raise TypeError("Installed queue must write a Hydra mapping")
    del expected["hydra"]
    if job != expected or job.model.train.epochs != epochs or job.model.train.device != [0]:
        raise ValueError(f"Installed {command} worker did not restore the allocated RF-DETR recipe")


def _verify_documentation(owned: set[Path], scripts: dict[str, str]) -> None:
    """The wheel carries the documentation inside the package, with a page for every command."""
    if clearml_yolo.__file__ is None:
        raise ValueError("Installed clearml_yolo has no location")
    root = documentation_root()
    if root is None or root.resolve() != Path(clearml_yolo.__file__).resolve().parent / BUNDLE_DIRECTORY:
        raise ValueError(f"Installed wheel does not carry its documentation: {root}")
    for path in BUNDLED_PATHS:
        if not (root / path).exists():
            raise ValueError(f"Installed documentation lacks {path}")
    for name in scripts:
        if (root / command_page(name)).resolve() not in owned:
            raise ValueError(f"Installed wheel does not own the manual page of {name}")
    listing = subprocess.check_output([Path(sys.executable).parent / "cy-docs"], text=True)  # noqa: S603 - installed command
    if f"Root: {root}\n" not in listing:
        raise ValueError("Installed cy-docs does not name the installed documentation")


def main() -> None:
    project = tomllib.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))["project"]
    installed = distribution("cy-training-pipelines")
    if installed.version != project["version"]:
        raise ValueError("Installed wheel version differs from the source project")
    scripts = {entry.name: entry.value for entry in installed.entry_points if entry.group == "console_scripts"}
    if scripts != project["scripts"]:
        raise ValueError(f"Installed command list differs from source: {scripts}")
    owned = {Path(str(installed.locate_file(file))).resolve() for file in installed.files or ()}
    for module in (clearml_yolo, cy_queue):
        if module.__file__ is None or Path(module.__file__).resolve() not in owned:
            raise ValueError(f"Installed wheel does not own {module.__name__}")
    for name in scripts:
        if (Path(sys.executable).parent / name).resolve() not in owned:
            raise ValueError(f"Installed wheel does not own the {name} command")
    _verify_documentation(owned, scripts)
    _verify_worker_recipe("train")
    _verify_worker_recipe("pipeline")


if __name__ == "__main__":
    main()
