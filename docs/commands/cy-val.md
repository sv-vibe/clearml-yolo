# cy-val

**English** · [Русский](./cy-val.ru.md) · [Latviešu](./cy-val.lv.md)

Evaluate a trained model in one ClearML task. The command predicts on images from the [ground-truth file](../formats/ground-truth.md), selects confidence thresholds on `val` and computes metrics for the requested splits.

## Examples

```bash
cy-val weights=weights/best.pt model_label=my-model ground_truth=data/ground_truth.csv clearml.project_name=my-project clearml.task_name=my-run
```

Validate local YOLO weights on `train`, `val` and `test`.

```bash
cy-val weights="$TRAIN_TASK_ID" ground_truth=data/ground_truth.csv 'splits=[val,test]' clearml.project_name=my-project clearml.task_name=my-run 'clearml.tags=[my-tag]'
```

Set `TRAIN_TASK_ID` to the ClearML training task ID. Validate that task’s weights on `val` and `test` only.

```bash
cy-val model=deimv2/s weights=weights/best.pt model_label=my-model ground_truth=data/ground_truth.csv model.predict.batch=8 evaluation.iou_threshold=0.5 clearml.project_name=my-project clearml.task_name=my-run
```

Validate DEIMv2 with a custom prediction batch size and IoU threshold.

## Syntax and arguments

```text
cy-val [--config-dir configs] [key=value ...]
```

Supply `ground_truth` and [weights](cy-predict.md). Use `model_label` for local files without provenance. Choose `splits` (default `[train,val,test]`) and set [evaluation parameters](../configuration/evaluation.md) with `evaluation`.

## Output

CY predicts on `val` and the requested splits with `image_name=name`. Under `output_dir`, inspect `predictions.csv` and [metric workbooks](../formats/workbooks.md) in `metrics/`.

## Common errors

Ensure every requested split has images and keep `output_dir` inside `CY_HOME`. The command does not accept `fiftyone.enabled`. For FiftyOne, run [prediction](cy-predict.md) and [metrics](cy-metrics.md) separately.

```text
omegaconf.errors.MissingMandatoryValue: Missing mandatory value: ground_truth
```

```text
ValueError: No ground-truth rows for splits ['test']
```

```text
hydra.errors.ConfigCompositionException: Could not override 'fiftyone.enabled'.
```

```text
ValueError: Project write destination /elsewhere/val must be contained beneath CY_HOME=/workspace/project; choose a destination inside CY_HOME or select the intended project workspace. External input and library configuration paths remain supported.
```

```text
ValueError: Model provenance is unavailable; supply a custom model_label (comparison model references use label)
```

```text
FileNotFoundError: Weights file does not exist: runs/best.pt
```

## See also

[Manual index](../README.md) · [Configuration](../configuration/README.md) · [Workspace](../workspace.md) · [Glossary](../../GLOSSARY.md)
