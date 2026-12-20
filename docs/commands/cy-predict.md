# cy-predict

**English** · [Русский](./cy-predict.ru.md) · [Latviešu](./cy-predict.lv.md)

Run inference with existing weights on the images listed in the [ground-truth file](../formats/ground-truth.md). The command saves predictions to CSV. Pass the file to [`cy-metrics`](cy-metrics.md) to evaluate the model separately.

## Examples

```bash
cy-predict weights=weights/best.pt model_label=my-model ground_truth=data/ground_truth.csv clearml.project_name=my-project clearml.task_name=my-run
```

Predict on all annotated images using local Ultralytics YOLO weights. Supply `model_label` if the weights lack a companion `.identity.json` file. Find the CSV in the run directory.

```bash
cy-predict model=rfdetr/small weights=weights/best.pt model_label=my-model ground_truth=data/ground_truth.csv 'splits=[val,test]' model.predict.conf=0.01 fiftyone.enabled=false clearml.project_name=my-project clearml.task_name=my-run
```

Use RF-DETR only on `val` and `test` without publishing to FiftyOne.

```bash
cy-predict weights="$TRAIN_TASK_ID" ground_truth=data/ground_truth.csv output=runs/my-run/predict.csv clearml.project_name=my-project clearml.task_name=my-run 'clearml.tags=[my-tag]'
```

Set `TRAIN_TASK_ID` to the ClearML training task ID. Load weights from that task and save the CSV to the specified path.

## Syntax and arguments

```text
cy-predict [--config-dir configs] [key=value ...]
```

Set `ground_truth` and supply `weights` as a local checkpoint, ClearML training task ID (32 hexadecimal characters) or `clearml://<model-id>`. YOLO also accepts `ultralytics_predict.model`. Existing files take priority. For a local file without `.identity.json`, supply `model_label`.

## How it works

For YOLO set `ultralytics_predict.conf`. For other families set `model.predict.conf` and choose a preset matching the checkpoint descriptor. Omit `splits` to process all images together. Otherwise CY processes the named splits in order. Keep `image_name=name` for evaluation. Only raw exports support `stem`.

## Output

Choose `output` inside `CY_HOME` or use the run directory’s `predict.csv`. Keep the adjacent `.provenance.json` with the CSV. Use `fiftyone.enabled=false` to disable publication to FiftyOne.

## Common errors

Check the input file paths, split membership and model preset. If an image cannot be decoded, repair it and repeat inference. CY stops even if only one image fails.

```text
omegaconf.errors.MissingMandatoryValue: Missing mandatory value: ground_truth
```

```text
ValueError: model.predict.conf is inactive for ultralytics
```

```text
ValueError: ultralytics_predict.conf is inactive for rfdetr/small; use model.predict instead
```

```text
ValueError: Project write destination /elsewhere/x.csv must be contained beneath CY_HOME=/workspace/project; choose a destination inside CY_HOME or select the intended project workspace. External input and library configuration paths remain supported.
```

```text
ValueError: No ground-truth rows for splits ['test']
```

```text
ValueError: Model provenance is unavailable; supply a custom model_label (comparison model references use label)
```

```text
FileNotFoundError: Weights file does not exist: runs/best.pt
```

```text
FileNotFoundError: Weights path is a directory, not a file: runs/exp
```

```text
ValueError: Native detector weights require a bound checkpoint descriptor; raw comparison weights require explicit ModelRef metadata
```

```text
ValueError: Explicit model selection disagrees with the checkpoint descriptor
```

```text
ValueError: Ultralytics returned no result for 1 of 10 images; they are undecodable or not a recognised image format: ['images/a.jpg']
```

## See also

[Manual index](../README.md) · [Configuration](../configuration/README.md) · [Workspace](../workspace.md) · [Glossary](../../GLOSSARY.md)
