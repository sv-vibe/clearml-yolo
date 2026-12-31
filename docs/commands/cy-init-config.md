# cy-init-config

**English** · [Русский](./cy-init-config.ru.md) · [Latviešu](./cy-init-config.lv.md)

Create editable YAML files for one CY command and one model. The directory includes the command file, its base configuration and the configuration groups it uses. Edit these files to reuse settings across runs. This command neither creates a ClearML task nor downloads a model.

## Examples

```bash
cy-init-config configs
```

Create a configuration for `cy` with Ultralytics.

```bash
cy-init-config --command cy-train --model rfdetr/small configs
cy-train --config-dir configs --config-name cy-train --cfg job
```

Configure training for RF-DETR `small`. Set `ground_truth` in `configs/cy-train.yaml` and model parameters in `configs/model/rfdetr/small.yaml`. The second command previews the configuration without training.

```bash
cy-init-config --command cy --model rfdetr/small configs/pipeline-rfdetr-small
cy --config-dir configs/pipeline-rfdetr-small --config-name cy --cfg job
```

Configure the full `cy` pipeline for that model. In `configs/pipeline-rfdetr-small`, edit `cy.yaml` for pipeline settings and the ground-truth path, and `model/rfdetr/small.yaml` for RF-DETR parameters. The second command previews all stages without running them.

For another model, pass a [preset](../configuration/model.md) such as `deimv2/s` or `fcos/resnet50_fpn` to `--model` and use a new directory.

**Warning** — This overwrites previously generated example files.

```bash
cy-init-config --force configs
```

To convert your own MMDetection config, use `--from-mmdet`. See [MMDetection presets](../configuration/mmdet.md).

```bash
cy-init-config --command cy-train --from-mmdet my_config.py configs-mmdet
```

## Syntax and arguments

```text
cy-init-config [-h]
               [--command {cy,cy-train,cy-predict,cy-val,cy-metrics,cy-report,cy-compare,cy-ground-truth,cy-export}]
               [--force] [--model MODEL] [--from-mmdet CONFIG]
               directory
```

Choose a new directory within `CY_HOME`. Defaults are `--command cy` and `--model ultralytics`. For `cy-export` select Faster R-CNN (default `fasterrcnn/resnet50_fpn`). Commands that do not run a model need no preset. Replace required `???` values before launching.

## Output

CY checks all destinations before writing. Parent directories must be real directories. Only regular files can be replaced with `--force`. Look for `Wrote` in stderr for every generated file. For example, `cy-init-config configs` creates this tree.

```text
configs/cy.yaml
configs/pipeline.yaml
configs/transforms/default.yaml
configs/transform_overrides/ultralytics_default.yaml
configs/transforms/albumentations.yaml
configs/transform_overrides/ultralytics_albumentations.yaml
configs/model/ultralytics.yaml
configs/ultralytics/default.yaml
configs/ultralytics_predict/default.yaml
```

After generating a training configuration with `--command cy-train`, pass the ground-truth path at launch if the YAML lacks it.

```bash
cy-train --config-dir configs --config-name cy-train ground_truth=data/ground_truth.csv
```

## Common errors

To avoid overwriting custom settings, generate a fresh configuration in a different directory and inspect it with `--cfg job`. Exit code `2` indicates an invalid argument or a write error.

```bash
cy-init-config configs-rfdetr --command cy-train --model rfdetr/small
cy-train --config-dir configs-rfdetr --config-name cy-train --cfg job
```

```text
cy-init-config: error: Cannot initialize configuration directory configs: FileExistsError: configs/cy.yaml already exists. Pass --force to overwrite examples.
```

```text
cy-init-config: error: Cannot initialize configuration directory configs: ValueError: cy-metrics does not execute a model
```

```text
cy-init-config: error: Cannot initialize configuration directory configs: ValueError: cy-export supports only Faster R-CNN presets
```

```text
cy-init-config: error: Cannot initialize configuration directory configs: ValueError: Unknown model 'nope/x'; choose from ultralytics, deimv2/s, deimv2/m, deimv2/l, deimv2/x, rfdetr/nano, rfdetr/small, rfdetr/medium, rfdetr/large, fasterrcnn/resnet50_fpn, fasterrcnn/resnet101_fpn, fasterrcnn/convnext_tiny, fasterrcnn/swin_tiny, fasterrcnn/dinov2_small, fasterrcnn/dinov3_small, fcos/resnet50_fpn, fcos/resnet101_fpn, fcos/convnext_tiny, fcos/swin_tiny, fcos/dinov2_small, fcos/dinov3_small, mmdet/rtmdet_tiny, mmdet/rtmdet_s, mmdet/rtmdet_m, mmdet/rtmdet_l, mmdet/dino_r50, mmdet/faster_rcnn_r50, mmdet/cascade_rcnn_r50, mmdet/retinanet_r50
```

```text
cy-init-config: error: Cannot initialize configuration directory ../outside: ValueError: Project write destination ../outside must be contained beneath CY_HOME=/workspace/project; choose a destination inside CY_HOME or select the intended project workspace. External input and library configuration paths remain supported.
```

## See also

[Manual index](../README.md) · [Configuration](../configuration/README.md) · [Workspace](../workspace.md) · [Glossary](../../GLOSSARY.md)
