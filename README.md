# clearml-yolo

**English** · [Русский](./README.ru.md) · [Latviešu](./README.lv.md)

Use clearml-yolo (CY) to train object detectors, generate predictions, compute metrics, compare models, create reports and export models. Supported [detector families](GLOSSARY.md#detector-family) include Ultralytics YOLO, DEIMv2, RF-DETR, Faster R-CNN, FCOS and, with the separate `cy-mmdet` package, [MMDetection](docs/configuration/mmdet.md).

Each Hydra command runs in a ClearML task. The `cy`, `cy-predict` and `cy-metrics` commands also publish [ground truth](GLOSSARY.md#ground-truth) and predictions to FiftyOne. A FiftyOne failure does not affect the exit code. See [Publishing to ClearML and FiftyOne](docs/publication.md).

## Commands

| Command | Purpose |
| --- | --- |
| [`cy`](docs/commands/cy.md) | Run the full [pipeline](GLOSSARY.md#pipeline) in one task, from training through prediction, metrics and comparison to reporting |
| [`cy-train`](docs/commands/cy-train.md) | Train a detector |
| [`cy-predict`](docs/commands/cy-predict.md) | Generate predictions with existing weights |
| [`cy-val`](docs/commands/cy-val.md) | Validate existing weights |
| [`cy-metrics`](docs/commands/cy-metrics.md) | Compute metrics from saved predictions |
| [`cy-compare`](docs/commands/cy-compare.md) | Compare a [candidate model](GLOSSARY.md#candidate-model) with a [baseline](GLOSSARY.md#baseline) |
| [`cy-report`](docs/commands/cy-report.md) | Generate reports from comparison results |
| [`cy-ground-truth`](docs/commands/cy-ground-truth.md) | Create a ground truth CSV from a YOLO dataset |
| [`cy-export`](docs/commands/cy-export.md) | Export Faster R-CNN to ONNX and TensorRT |
| [`cy-queue`](docs/queue/README.md) | Queue jobs and manage GPUs |
| [`cy-init-config`](docs/commands/cy-init-config.md) | Create a local configuration tree |
| [`cy-dedup`](docs/commands/cy-dedup.md) | Deduplicate cached files |
| [`cy-download-weights`](docs/commands/cy-download-weights.md) | Download weights and model source code in advance |
| [`cy-benchmark`](docs/commands/cy-benchmark.md) | Benchmark YOLO inference speed and accuracy on one GPU |
| [`cy-batch-estimate`](docs/commands/cy-batch-estimate.md) | Estimate batch size on a GPU |
| [`cy-docs`](docs/commands/cy-docs.md) | Locate the installed manual and print a reference for `AGENTS.md` |

The first nine commands accept `key=value` overrides. See [Configuration](docs/configuration/README.md). The remaining six use standard flags.

## Installation

The PyPI package `cy-training-pipelines` requires Python `>=3.12.13,<3.14` and includes all detector families. All dependencies come from PyPI, including `digital-metrics`, `digital-report-generator` and `detection-dataset-contract`. The Python modules are still named `clearml_yolo` and `cy_queue`, and the commands use the `cy` prefix.

```bash
uv venv --python 3.12
uv pip install cy-training-pipelines
source .venv/bin/activate
```

See [Installation and environment](docs/installation.md) for source installation, [workspace](GLOSSARY.md#workspace) setup (`CY_HOME`), environment variables and credentials for ClearML and FiftyOne.

## First run

Run these commands from a directory containing `data/dataset.yaml`, which describes your YOLO dataset. Set the ClearML server address and access keys in `~/clearml.conf` or via [environment variables](docs/installation.md).

```bash
export CY_HOME="$PWD"
cy-init-config configs
cy-ground-truth data_yaml=data/dataset.yaml output=data/ground_truth.csv clearml.project_name=my-project clearml.task_name=my-run
cy --config-dir configs --config-name cy ground_truth=data/ground_truth.csv clearml.project_name=my-project clearml.task_name=my-run
```

These commands create a local configuration tree, convert YOLO annotations into a ground truth CSV and run the entire pipeline. See [Scenarios](docs/scenarios.md) for each step and its outputs.

## Weight licenses

The authors’ licenses apply to pretrained weights. Ultralytics YOLO uses AGPL-3.0, DEIMv2 permits noncommercial use only, and DINOv3 has a separate Meta agreement. See [Weight licenses](docs/configuration/model.md).

**Built with DINOv3.**

## Documentation

- [Manual index](docs/README.md)
- The package includes the manual. [`cy-docs`](docs/commands/cy-docs.md) prints its local path. Each command’s `--help` points to the corresponding page. Run `cy-docs --agents-md` to print a reference for your project’s `AGENTS.md`.
- [Glossary](GLOSSARY.md)
