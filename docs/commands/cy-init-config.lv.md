# cy-init-config

[English](./cy-init-config.md) · [Русский](./cy-init-config.ru.md) · **Latviešu**

Izveidojiet rediģējamus YAML failus vienai CY komandai un vienam modelim. Direktorijā atradīsiet komandas failu, pamata konfigurāciju un vajadzīgās konfigurācijas grupas. Saglabājiet iestatījumus šajos failos, lai tos izmantotu atkārtoti. Komanda neveido ClearML uzdevumu un nelejupielādē modeli.

## Piemēri

```bash
cy-init-config configs
```

Izveidojiet komandas `cy` konfigurāciju ar Ultralytics modeli.

```bash
cy-init-config --command cy-train --model rfdetr/small configs
cy-train --config-dir configs --config-name cy-train --cfg job
```

Sagatavojiet RF-DETR `small` apmācību. Norādiet `ground_truth` failā `configs/cy-train.yaml` un modeļa parametrus failā `configs/model/rfdetr/small.yaml`. Otrā komanda parāda konfigurāciju, nesākot apmācību.

```bash
cy-init-config --command cy --model rfdetr/small configs/pipeline-rfdetr-small
cy --config-dir configs/pipeline-rfdetr-small --config-name cy --cfg job
```

Konfigurējiet visu `cy` darbplūsmu šim modelim. Direktorijā `configs/pipeline-rfdetr-small` norādiet darbplūsmas iestatījumus un marķējuma ceļu failā `cy.yaml`, bet RF-DETR parametrus failā `model/rfdetr/small.yaml`. Otrā komanda parāda visu posmu konfigurāciju, tos nepalaižot.

Citam modelim ar `--model` norādiet [iestatījumu kopu](../configuration/model.lv.md), piemēram, `deimv2/s` vai `fcos/resnet50_fpn`, un izmantojiet jaunu direktoriju.

**Brīdinājums** — Šī komanda pārraksta iepriekš izveidotos piemēru failus.

```bash
cy-init-config --force configs
```

Lai migrētu savu MMDetection konfigurāciju, izmantojiet `--from-mmdet`. Skatiet [MMDetection iestatījumu kopas](../configuration/mmdet.lv.md).

```bash
cy-init-config --command cy-train --from-mmdet my_config.py configs-mmdet
```

## Sintakse un argumenti

```text
cy-init-config [-h]
               [--command {cy,cy-train,cy-predict,cy-val,cy-metrics,cy-report,cy-compare,cy-ground-truth,cy-export}]
               [--force] [--model MODEL] [--from-mmdet CONFIG]
               directory
```

Izvēlieties jaunu direktoriju zem `CY_HOME`. Noklusējumi ir `--command cy` un `--model ultralytics`. Komandai `cy-export` izvēlieties Faster R-CNN (noklusējums `fasterrcnn/resnet50_fpn`). Komandām bez modeļa izpildes nevajag modeļa konfigurāciju. Pirms palaišanas aizpildiet obligātās `???` vērtības.

## Rezultāts

Pirms rakstīšanas CY pārbauda visus ceļus. Vecākdirektorijas nedrīkst būt simboliskās saites. Ar `--force` var aizstāt tikai parastus failus. Katram failam standarta kļūdu izvadē parādās `Wrote`. Piemēram, `cy-init-config configs` izveido šādu struktūru.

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

Pēc apmācības konfigurācijas izveides ar `--command cy-train` palaišanas brīdī norādiet marķējuma ceļu, ja tas nav YAML failā.

```bash
cy-train --config-dir configs --config-name cy-train ground_truth=data/ground_truth.csv
```

## Biežākās kļūdas

Lai nepārrakstītu savus iestatījumus, izveidojiet jaunu konfigurāciju citā direktorijā un pārbaudiet to ar `--cfg job`. Kods `2` norāda uz nederīgu argumentu vai rakstīšanas kļūdu.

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

## Skatiet arī

[Satura rādītājs](../README.lv.md) · [Konfigurācija](../configuration/README.lv.md) · [Darbvieta](../workspace.lv.md) · [Vārdnīca](../../GLOSSARY.lv.md)
