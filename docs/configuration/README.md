# Configuration

**English** · [Русский](./README.ru.md) · [Latviešu](./README.lv.md)

Hydra combines built-in defaults, local YAML and command-line overrides. Use `key=value` and dots for nested keys. Check spelling and remove unsupported keys when a command fails.

```bash
cy-train ground_truth=data/ground_truth.csv ultralytics.epochs=50 clearml.project_name=my-project
```

```text
ValueError: Unsupported wrapper settings: ['foo']
```

## Configuration groups

[model](model.md) · [MMDetection](mmdet.md) · [ultralytics](ultralytics.md) · [ultralytics_predict](ultralytics-predict.md) · [transforms](transforms.md) · [evaluation](evaluation.md) · [clearml](clearml.md) · [fiftyone](fiftyone.md)

Choose a model family first. Remove inactive keys even when they match the defaults of a different backend.

```bash
cy-train model=rfdetr/small ground_truth=data/ground_truth.csv
```

```text
ValueError: ultralytics.epochs is inactive for rfdetr/small; use model.train instead
ValueError: model.train.epochs is inactive for ultralytics
```

## Local configuration tree

Create a tree with [cy-init-config](../commands/cy-init-config.md), then supply its directory. To use a custom YAML file, pass the filename without its extension to `--config-name`.

```bash
cy-train --config-dir configs ground_truth=data/ground_truth.csv
```

```yaml
# configs/my-train.yaml
defaults:
  - train
  - _self_
clearml:
  project_name: my-project
```

```bash
cy-train --config-dir configs --config-name my-train ground_truth=data/ground_truth.csv
```

For the generated `cy-train.yaml`, specify `--config-name cy-train`.

```bash
cy-train --config-dir configs --config-name cy-train ground_truth=data/ground_truth.csv
```

Inspect the composed job with `--cfg job` before using `-m` for sequential runs.

```bash
cy-train -m ground_truth=data/ground_truth.csv ultralytics.epochs=50,100
```

## Troubleshooting

Schedule concurrent work with [cy-queue](../queue/README.md). Remove legacy settings and check interpolation references against the active YAML keys.

```text
ValueError: Legacy queue/autogpu controls are removed from direct cy commands. Remove these settings from CLI overrides and saved YAML. Use cy-queue submit for scheduled execution; direct commands preserve native devices.
```

```text
ValueError: Removed settings: evaluation.backend, evaluation.skip_cohen_kappa. They had no effect and are no longer accepted. Delete them from CLI overrides and saved YAML; recreate a cloned ClearML task or a queued job that carries them from a configuration without them.
```

```text
ValueError: Configuration values could not be resolved: ValueError
```

[CY documentation](../README.md)
