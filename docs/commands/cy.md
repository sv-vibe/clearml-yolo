# cy

**English** · [Русский](./cy.ru.md) · [Latviešu](./cy.lv.md)

Run training, prediction, evaluation, comparison against a baseline and reporting in a single ClearML task. To run individual stages, use [`cy-train`](cy-train.md), [`cy-predict`](cy-predict.md), [`cy-metrics`](cy-metrics.md), [`cy-compare`](cy-compare.md) or [`cy-report`](cy-report.md).

## Examples

```bash
cy ground_truth=data/ground_truth.csv clearml.project_name=my-project clearml.task_name=my-run
```

Run the full pipeline with the default Ultralytics YOLO model. Find the results in `runs/my-project/my-run-<task-id>/`.

```bash
cy ground_truth=data/ground_truth.csv model=deimv2/s model.train.epochs=50 run_id=my-run
```

Switch to DEIMv2 and write results to `runs/my-run`.

```bash
cy ground_truth=data/ground_truth.csv run_id=my-run skip_train=true
```

Repeat prediction, evaluation, comparison and reporting with the existing checkpoint `runs/my-run/detect/train/weights/best.pt`.

```bash
cy ground_truth=data/ground_truth.csv skip_train=true weights=weights/best.pt model_label=my-model skip_compare=true
```

Evaluate existing weights without training or comparing models. With `skip_train=true skip_compare=true`, the report uses the previous run’s `comparison/` directory. If `comparison/comparison_manifest.json` is missing, the command succeeds and records the reason for skipping the report. Use `skip_report=true` to disable reporting explicitly.

## Syntax and arguments

```text
cy [--config-dir configs] [--cfg job] [-m] key=value ...
```

Use [Hydra overrides](../configuration/README.md) to set `ground_truth` to a CSV or ClearML dataset. Set `run_id` for `runs/<run_id>` or pass `run_dir` for an explicit path inside `CY_HOME`. The latter takes precedence. Keep `dataset_cache_dir` outside the run directory.

## How it works

1. [Train](cy-train.md) on `train` and `val`. Supply images for all requested `splits` (default `[train,val,test]`) and include `test` for comparison. Only set `weights` with `skip_train=true`. If provenance is unknown, provide `model_label`.

2. [Predict](cy-predict.md) on `val` and the selected splits. [Evaluation](cy-metrics.md) reads `predictions.csv`, calibrates only on `val` and saves `metrics/frozen_thresholds.json`. To reuse both files set `skip_train=true skip_predict=true skip_metrics=true`.

3. [Compare](cy-compare.md) on `test`. If no previous completed task tagged `prod` exists in the project, CY evaluates the candidate alone and skips reporting. Failure to find an explicitly selected `compare.baseline_model` is an error. [Reports](cy-report.md) go to `reports/`.

## Output and recovery

Read `pipeline_outcome.json` or `pipeline_outcome.txt` for stage status, especially after successful training. A later failure can still return code `0` with warnings. Skipping prediction after training prevents reuse of stale predictions. Skipping metrics after training also skips comparison and reporting. Configuration or training failures and failed stages with `skip_train=true` return `1`.

```text
Pipeline outcome: completed_with_warnings
training: succeeded
  Artifact: /workspace/project/runs/my-run/detect/train/weights/best.pt
training_resources: succeeded
training_metadata: succeeded
prediction: succeeded
  Artifact: /workspace/project/runs/my-run/predictions.csv
metrics: succeeded
thresholds: succeeded
threshold_publication: succeeded
comparison: skipped — Automatic baseline unavailable
report: skipped — No successful comparison producer in this attempt
visualization: failed — <error message>
```

## See also

[Manual index](../README.md) · [Configuration](../configuration/README.md) · [Workspace](../workspace.md) · [Glossary](../../GLOSSARY.md)
