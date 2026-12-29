# Konfigurācija

[English](./README.md) · [Русский](./README.ru.md) · **Latviešu**

Hydra apvieno noklusējuma vērtības, lokālos YAML failus un komandrindas parametrus. Lietojiet `key=value` un punktus ligzdotām atslēgām. Kļūdas gadījumā pārbaudiet rakstību un noņemiet neatbalstītās atslēgas.

```bash
cy-train ground_truth=data/ground_truth.csv ultralytics.epochs=50 clearml.project_name=my-project
```

```text
ValueError: Unsupported wrapper settings: ['foo']
```

## Konfigurācijas grupas

[model](model.lv.md) · [MMDetection](mmdet.lv.md) · [ultralytics](ultralytics.lv.md) · [ultralytics_predict](ultralytics-predict.lv.md) · [transforms](transforms.lv.md) · [evaluation](evaluation.lv.md) · [clearml](clearml.lv.md) · [fiftyone](fiftyone.lv.md)

Vispirms izvēlieties modeļu saimi. Noņemiet neaktīvās atslēgas arī tad, ja to vērtības atbilst citas izpildvides noklusējumiem.

```bash
cy-train model=rfdetr/small ground_truth=data/ground_truth.csv
```

```text
ValueError: ultralytics.epochs is inactive for rfdetr/small; use model.train instead
ValueError: model.train.epochs is inactive for ultralytics
```

## Lokālais konfigurācijas koks

Izveidojiet failus ar [cy-init-config](../commands/cy-init-config.lv.md) un norādiet to mapi. Savam YAML failam ar `--config-name` norādiet nosaukumu bez paplašinājuma.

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

Ģenerētajam failam `cy-train.yaml` norādiet `--config-name cy-train`.

```bash
cy-train --config-dir configs --config-name cy-train ground_truth=data/ground_truth.csv
```

Pirms secīgiem palaidieniem ar `-m` pārbaudiet apvienoto konfigurāciju ar `--cfg job`.

```bash
cy-train -m ground_truth=data/ground_truth.csv ultralytics.epochs=50,100
```

## Problēmu novēršana

Vienlaicīgus darbus plānojiet ar [cy-queue](../queue/README.lv.md). Noņemiet novecojušos iestatījumus un salīdziniet interpolācijas atsauces ar aktīvajām YAML atslēgām.

```text
ValueError: Legacy queue/autogpu controls are removed from direct cy commands. Remove these settings from CLI overrides and saved YAML. Use cy-queue submit for scheduled execution; direct commands preserve native devices.
```

```text
ValueError: Removed settings: evaluation.backend, evaluation.skip_cohen_kappa. They had no effect and are no longer accepted. Delete them from CLI overrides and saved YAML; recreate a cloned ClearML task or a queued job that carries them from a configuration without them.
```

```text
ValueError: Configuration values could not be resolved: ValueError
```

[CY dokumentācija](../README.lv.md)
