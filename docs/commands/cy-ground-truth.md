# cy-ground-truth

**English** · [Русский](./cy-ground-truth.ru.md) · [Latviešu](./cy-ground-truth.lv.md)

Convert a YOLO dataset described by a YAML file into the [ground-truth CSV](../formats/ground-truth.md) used by CY commands. Run this once for each new dataset before training or evaluating a model.

## Examples

Write the ground-truth CSV to the default run directory.

```bash
cy-ground-truth data_yaml=data/dataset.yaml clearml.project_name=my-project clearml.task_name=my-run
```

Choose a CSV path and move 30% of the `val` images into `test`.

```bash
cy-ground-truth data_yaml=data/dataset.yaml output=data/ground_truth.csv test_fraction=0.3 seed=42 \
  clearml.project_name=my-project clearml.task_name=my-run
```

## Syntax and arguments

```text
cy-ground-truth [--config-dir DIR] [--config-name NAME] [--cfg job] [KEY=VALUE ...]
```

Specify `data_yaml` and optionally `output` under `CY_HOME`. Without a separate test split, CY can set aside a fraction of validation images for testing. Choose `0 <= test_fraction < 1` (default `0.5`) and a reproducible `seed` (default `0`).

## Output

CY resolves YAML references against the configuration and converts bounding boxes to pixels. The run directory contains `ground_truth.csv` by default. ClearML stores the resolved `dataset` configuration and the `gt_csv` artifact copied from `result_publication/gt_csv.csv`.

## Common errors

Check ClearML credentials and remove the reserved class `background` from `names` even if it has no annotations. Follow the [dataset format](../formats/datasets.md) when updating class IDs.

## See also

[Manual index](../README.md) · [Configuration](../configuration/README.md) · [Workspace](../workspace.md) · [Glossary](../../GLOSSARY.md)
