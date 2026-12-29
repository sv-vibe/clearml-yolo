# clearml-yolo documentation

**English** · [Русский](./README.ru.md) · [Latviešu](./README.lv.md)

Use the 15 commands below to run CY from the command line. See the [glossary](../GLOSSARY.md) for definitions.


## Commands

| Page | Task |
| --- | --- |
| [`cy`](commands/cy.md) | Run training, prediction, evaluation, comparison and reporting in one ClearML task. |
| [`cy-train`](commands/cy-train.md) | Train a model separately. |
| [`cy-predict`](commands/cy-predict.md) | Generate predictions with existing weights. |
| [`cy-val`](commands/cy-val.md) | Validate existing weights in one run. |
| [`cy-metrics`](commands/cy-metrics.md) | Calculate metrics from predictions and ground truth. |
| [`cy-compare`](commands/cy-compare.md) | Compare a candidate model against a baseline. |
| [`cy-report`](commands/cy-report.md) | Generate technical and business reports from a comparison. |
| [`cy-queue`](queue/README.md) | Schedule jobs and manage GPUs. |
| [`cy-ground-truth`](commands/cy-ground-truth.md) | Convert a YOLO dataset into a ground truth CSV file. |
| [`cy-export`](commands/cy-export.md) | Export Faster R-CNN to ONNX and TensorRT and verify the TensorRT engine. |
| [`cy-init-config`](commands/cy-init-config.md) | Create editable YAML files for a command and model. |
| [`cy-dedup`](commands/cy-dedup.md) | Replace duplicate cached images with reflink clones. |
| [`cy-download-weights`](commands/cy-download-weights.md) | Prepare weights and model source files on the host in advance. |
| [`cy-benchmark`](commands/cy-benchmark.md) | Benchmark YOLO inference speed and accuracy on one GPU |
| [`cy-batch-estimate`](commands/cy-batch-estimate.md) | Measure the largest batch that fits on a GPU and populate the batch size table. |
| [`cy-docs`](commands/cy-docs.md) | Find the installed manual and reference it in the project's `AGENTS.md`. |

## Configuration

| Page | Task |
| --- | --- |
| [Configuration](configuration/README.md) | Hydra: overrides, YAML, `--cfg`, multirun, output directories, rejected queue keys and backend settings. |
| [`model`](configuration/model.md) | Choose a detector family, preset, training and prediction settings. |
| [MMDetection](configuration/mmdet.md) | Train with original MMDetection configs and check their limits. |
| [`ultralytics`](configuration/ultralytics.md) | Review the Ultralytics YOLO training parameters and CY adjustments. |
| [`ultralytics_predict`](configuration/ultralytics-predict.md) | Review the Ultralytics YOLO prediction parameters and CY adjustments. |
| [`transforms`](configuration/transforms.md) | Select training augmentations or supply an Albumentations pipeline file. |
| [`evaluation`](configuration/evaluation.md) | Match predictions to annotations, set confidence thresholds and compute metrics. |
| [`clearml`](configuration/clearml.md) | Set the ClearML project, task name, type and tags. |
| [`fiftyone`](configuration/fiftyone.md) | Control publication to FiftyOne. |

## File formats

| Page | Task |
| --- | --- |
| [Overview](formats/README.md) | Identify the files each command reads and writes. |
| [Ground truth](formats/ground-truth.md) | Prepare the ground truth CSV file. |
| [Predictions](formats/predictions.md) | Read the predictions CSV file. |
| [Datasets](formats/datasets.md) | Prepare YOLO data for `cy-ground-truth` and locate the cached training copy (`dataset_cache_dir`). |
| [Excel workbooks](formats/workbooks.md) | Inspect workbooks and companion files from `cy-metrics`, `cy-compare` and `cy-report`. |
| [Batch size table](formats/batch-table.md) | Find, read and edit the batch size table. |

## Other guides

| Page | Task |
| --- | --- |
| [Installation and environment](installation.md) | Check Python requirements, install the package, and set `CY_HOME`, environment variables and credentials. |
| [Workspace](workspace.md) | See what CY stores in `CY_HOME` and what you can delete. |
| [Publication](publication.md) | Inspect ClearML and FiftyOne results and check whether a run succeeded. |
| [Scenarios](scenarios.md) | Follow seven examples from the first run to a parameter sweep. |
| [Queue](queue.md) | Learn why direct CY commands bypass the ClearML queue and how to schedule jobs. |
| [Glossary](../GLOSSARY.md) | Look up CY terms. |
| [`DOCS.md`](../DOCS.md) | Check defaults, rejected keys and exact messages. |
| [`DECISIONS.md`](../DECISIONS.md) | Read design decisions on training, export, evaluation, comparison, experiments and releases. |
| [`CHANGELOG.md`](../CHANGELOG.md) | Review changes by version. |
