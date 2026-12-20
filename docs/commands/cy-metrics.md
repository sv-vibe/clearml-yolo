# cy-metrics

**English** · [Русский](./cy-metrics.ru.md) · [Latviešu](./cy-metrics.lv.md)

Compute detection metrics from existing [predictions](../formats/predictions.md) and [ground truth](../formats/ground-truth.md). The command selects confidence thresholds once on `val` and applies them to each entry in `splits`. Use it after [`cy-predict`](cy-predict.md) to evaluate predictions without rerunning the whole [pipeline](cy.md).

## Examples

Evaluate `train`, `val` and `test`.

```bash
cy-metrics predictions=runs/my-run/predict.csv ground_truth=data/ground_truth.csv \
  clearml.project_name=my-project clearml.task_name=my-run
```

Evaluate only `val` and `test` without publishing to FiftyOne.

```bash
cy-metrics predictions=runs/my-run/predict.csv ground_truth=data/ground_truth.csv \
  'splits=[val,test]' fiftyone.enabled=false clearml.project_name=my-project clearml.task_name=my-run
```

Supply a model label for a prediction CSV from another tool.

```bash
cy-metrics predictions=runs/my-run/predict.csv ground_truth=data/ground_truth.csv model_label=my-model \
  clearml.project_name=my-project clearml.task_name=my-run
```

## Syntax and arguments

```text
cy-metrics [--config-dir DIR] [--config-name NAME] [--cfg job] [KEY=VALUE ...]
```

Set `predictions` and `ground_truth`. Use `model_label` for predictions without provenance. Keep `calibration_split=val` and select concrete `splits` (default `[train,val,test]`). Set [evaluation options](../configuration/evaluation.md) under `evaluation`. Disable FiftyOne with `fiftyone.enabled=false`.

## Output

In `output_dir`, inspect `metrics_best_confidences_val.csv` and each split’s `evaluation_<split>.json`, `metrics_evaluation_<split>.xlsx`, charts and dashboards. Preserve unavailable metrics as missing values rather than assigning zero.

## Common errors

Keep `val` and `test` images disjoint. Use `image_name=name` when generating predictions and keep the original CSV bytes paired with the matching provenance file. If they disagree, regenerate predictions.

## See also

[Manual index](../README.md) · [Configuration](../configuration/README.md) · [Workspace](../workspace.md) · [Glossary](../../GLOSSARY.md)
