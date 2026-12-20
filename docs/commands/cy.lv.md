# cy

[English](./cy.md) · [Русский](./cy.ru.md) · **Latviešu**

Vienā ClearML uzdevumā var apmācīt modeli, iegūt prognozes, aprēķināt metrikas, salīdzināt rezultātus ar bāzes modeli un izveidot pārskatu. Lai veiktu tikai vienu posmu, izmantojiet [`cy-train`](cy-train.lv.md), [`cy-predict`](cy-predict.lv.md), [`cy-metrics`](cy-metrics.lv.md), [`cy-compare`](cy-compare.lv.md) vai [`cy-report`](cy-report.lv.md).

## Piemēri

```bash
cy ground_truth=data/ground_truth.csv clearml.project_name=my-project clearml.task_name=my-run
```

Palaidiet visu darbplūsmu ar noklusējuma Ultralytics YOLO modeli. Rezultātus atradīsiet direktorijā `runs/my-project/my-run-<task-id>/`.

```bash
cy ground_truth=data/ground_truth.csv model=deimv2/s model.train.epochs=50 run_id=my-run
```

Izvēlieties DEIMv2 un saglabājiet rezultātus direktorijā `runs/my-run`.

```bash
cy ground_truth=data/ground_truth.csv run_id=my-run skip_train=true
```

Atkārtojiet prognozēšanu, novērtēšanu, salīdzināšanu un pārskatu izveidi ar esošo kontrolpunktu `runs/my-run/detect/train/weights/best.pt`.

```bash
cy ground_truth=data/ground_truth.csv skip_train=true weights=weights/best.pt model_label=my-model skip_compare=true
```

Novērtējiet esošos svarus bez apmācības un modeļu salīdzināšanas. Ja ir iestatīts `skip_train=true skip_compare=true`, pārskatam izmanto iepriekšējās izpildes direktoriju `comparison/`. Ja trūkst `comparison/comparison_manifest.json`, komanda beidz darbu sekmīgi un reģistrē pārskata izlaišanas iemeslu. Lai atspējotu pārskata izveidi, norādiet `skip_report=true`.

## Sintakse un argumenti

```text
cy [--config-dir configs] [--cfg job] [-m] key=value ...
```

Ar [Hydra parametriem](../configuration/README.lv.md) iestatiet `ground_truth` uz CSV failu vai ClearML datu kopu. Ar `run_id` izvēlieties `runs/<run_id>` vai norādiet konkrētu ceļu zem `CY_HOME` ar `run_dir`. Priekšroka ir `run_dir`. Izvēlieties `dataset_cache_dir` ārpus izpildes direktorijas.

## Darbības princips

1. [Apmācībai](cy-train.lv.md) vajag `train` un `val` attēlus. Nodrošiniet attēlus visām izvēlētajām `splits` daļām (pēc noklusējuma `[train,val,test]`), salīdzināšanai vajag arī `test`. Norādiet `weights` tikai kopā ar `skip_train=true`. Ja modeļa izcelsme nav zināma, norādiet `model_label`.

2. [Prognozes](cy-predict.lv.md) iegūst `val` un izvēlētajām daļām. [Novērtēšanas posmā](cy-metrics.lv.md) komanda nolasa `predictions.csv`, kalibrē sliekšņus tikai pēc `val` datiem un saglabā `metrics/frozen_thresholds.json`. Lai izmantotu abus esošos failus, iestatiet `skip_train=true skip_predict=true skip_metrics=true`.

3. [Salīdzināšanai](cy-compare.lv.md) izmanto `test`. Ja projektā nav iepriekš pabeigta uzdevuma ar atzīmi `prod`, CY novērtē tikai kandidātmodeli un izlaiž pārskatu izveidi. Ja skaidri norādītais `compare.baseline_model` nav atrodams, rodas kļūda. [Pārskatus](cy-report.lv.md) saglabā direktorijā `reports/`.

## Rezultāts un kļūdu novēršana

Posmu statusu skatiet failā `pipeline_outcome.json` vai `pipeline_outcome.txt`. Ja apmācība bija sekmīga, turpmāko posmu kļūdu gadījumā komanda var atgriezt kodu `0` ar brīdinājumiem. Ja pēc apmācības izlaiž prognozēšanu, vecās prognozes neizmanto. Izlaižot metriku aprēķinu pēc apmācības, izlaiž arī salīdzināšanu un pārskatus. Konfigurācijas un apmācības kļūdu gadījumā vai posma kļūmes gadījumā ar `skip_train=true` kods ir `1`.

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

## Skatiet arī

[Satura rādītājs](../README.lv.md) · [Konfigurācija](../configuration/README.lv.md) · [Darbvieta](../workspace.lv.md) · [Vārdnīca](../../GLOSSARY.lv.md)
