# cy-metrics

[English](./cy-metrics.md) · [Русский](./cy-metrics.ru.md) · **Latviešu**

Aprēķiniet objektu noteikšanas metrikas, izmantojot jau sagatavotas [prognozes](../formats/predictions.lv.md) un [marķējumu](../formats/ground-truth.lv.md). Komanda vienreiz izvēlas ticamības sliekšņus pēc `val` datiem un piemēro tos katrai sarakstā `splits` norādītajai datu kopas daļai. Izmantojiet šo komandu pēc [`cy-predict`](cy-predict.lv.md), lai novērtētu prognozes, neatkārtojot visu [darbplūsmu](cy.lv.md).

## Piemēri

Novērtējiet `train`, `val` un `test` datus.

```bash
cy-metrics predictions=runs/my-run/predict.csv ground_truth=data/ground_truth.csv \
  clearml.project_name=my-project clearml.task_name=my-run
```

Novērtējiet tikai `val` un `test` datus, nepublicējot rezultātus FiftyOne.

```bash
cy-metrics predictions=runs/my-run/predict.csv ground_truth=data/ground_truth.csv \
  'splits=[val,test]' fiftyone.enabled=false clearml.project_name=my-project clearml.task_name=my-run
```

Norādiet modeļa apzīmējumu, ja prognožu CSV failu sagatavojāt ar citu rīku.

```bash
cy-metrics predictions=runs/my-run/predict.csv ground_truth=data/ground_truth.csv model_label=my-model \
  clearml.project_name=my-project clearml.task_name=my-run
```

## Sintakse un argumenti

```text
cy-metrics [--config-dir DIR] [--config-name NAME] [--cfg job] [KEY=VALUE ...]
```

Norādiet `predictions` un `ground_truth`. Prognozēm bez izcelsmes datiem norādiet `model_label`. Saglabājiet `calibration_split=val` un norādiet konkrētas daļas parametrā `splits` (noklusējums `[train,val,test]`). Grupā `evaluation` izvēlieties [novērtēšanas iestatījumus](../configuration/evaluation.lv.md). Ar `fiftyone.enabled=false` atspējojiet FiftyOne.

## Rezultāts

Direktorijā `output_dir` skatiet `metrics_best_confidences_val.csv`, kā arī katras daļas `evaluation_<split>.json`, `metrics_evaluation_<split>.xlsx`, diagrammas un informācijas paneļus. Neaizstājiet nepieejamās vērtības ar nulli.

## Biežākās kļūdas

Attēli nedrīkst vienlaikus būt `val` un `test` daļā. Prognozēšanā izmantojiet `image_name=name`. Saglabājiet sākotnējo CSV failu kopā ar atbilstošo izcelsmes failu. Ja tie nesakrīt, iegūstiet prognozes no jauna.

## Skatiet arī

[Satura rādītājs](../README.lv.md) · [Konfigurācija](../configuration/README.lv.md) · [Darbvieta](../workspace.lv.md) · [Vārdnīca](../../GLOSSARY.lv.md)
