# cy-compare

**English** · [Русский](./cy-compare.ru.md) · [Latviešu](./cy-compare.lv.md)

Compare a candidate and a baseline on the same images from a single [ground-truth split](../formats/ground-truth.md). Each model uses its own frozen confidence thresholds. For each eligible class, `digital-metrics` tests whether precision and recall changed significantly. The `pooled` row combines eligible classes. Check the workbook for exclusions and their reasons. In [`cy`](cy.md), use `compare.baseline_model` in place of `baseline_model`.

## Examples

Set `CANDIDATE_TASK_ID` to the candidate’s ClearML task ID. Set `BASELINE_TASK_ID` if you want to choose a specific baseline.

Compare the candidate against the latest completed task tagged `prod` in the project.

```bash
cy-compare ground_truth=data/ground_truth.csv candidate_model.task_id="$CANDIDATE_TASK_ID" clearml.project_name=my-project clearml.task_name=my-run
```

Compare two specific ClearML tasks on `val`.

```bash
cy-compare ground_truth=data/ground_truth.csv baseline_model.task_id="$BASELINE_TASK_ID" candidate_model.task_id="$CANDIDATE_TASK_ID" split=val clearml.project_name=my-project clearml.task_name=my-run
```

Compare a local candidate checkpoint against a ClearML model. Supply the thresholds for the local file explicitly.

```bash
cy-compare ground_truth=data/ground_truth.csv baseline_model.task_id="$BASELINE_TASK_ID" candidate_model.source=local candidate_model.weights=weights/best.pt candidate_model.label=my-model 'candidate_model.thresholds={defect: 0.35}' clearml.project_name=my-project clearml.task_name=my-run
```

See [configuration](../configuration/README.md) for override syntax.

## Syntax and arguments

```text
cy-compare [--config-dir DIR] [--cfg job] [-m] [KEY=VALUE ...]
```

Set `ground_truth` and explicitly select `candidate_model`. Defaults are `split=test`, `q=0.05`, `bootstrap_iterations=10000`, `seed=0`, `inference.image_name=name` and `inference.reuse_existing=true`. Each image must belong to exactly one split.

## Model selection

For either `baseline_model` or `candidate_model`, set `source=clearml` with a `task_id` or search by `project_name`, `task_name` (full regular expression match) and `tags` (all required). Omit `weights`. The default baseline is the latest completed or published task tagged `prod` in the project, excluding the current task. If none exists, only the candidate is evaluated.

For `source=local`, specify `weights` and the model’s own `thresholds` between 0 and 1 for every evaluated class. Omit `task_id`. Set `label` if no `.identity.json` exists. Raw non-YOLO checkpoints without descriptors require `backend`, `preset`, `class_names` and `preprocessing`. Only DEIMv2 and D-FINE accept `source_dir`.

## Output and recovery

Inspect `compare_workbook_<split>.xlsx`, the `_excluded.csv` and `_methodology.csv` files in `output_dir`. If ClearML lacks baseline thresholds, CY warns and uses the larger of 0.25 and `ultralytics_predict.conf`. Check this before interpreting differences. Keep `comparison_manifest.json` and both dashboards together for [reporting](cy-report.md).

## See also

[Manual index](../README.md) · [Configuration](../configuration/README.md) · [Workspace](../workspace.md) · [Glossary](../../GLOSSARY.md)
