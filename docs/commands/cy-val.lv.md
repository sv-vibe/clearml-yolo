# cy-val

[English](./cy-val.md) · [Русский](./cy-val.ru.md) · **Latviešu**

Novērtējiet apmācītu modeli vienā ClearML uzdevumā. Komanda iegūst prognozes [marķējuma failā](../formats/ground-truth.lv.md) norādītajiem attēliem, izvēlas ticamības sliekšņus pēc `val` datiem un aprēķina metrikas izvēlētajām datu kopas daļām.

## Piemēri

```bash
cy-val weights=weights/best.pt model_label=my-model ground_truth=data/ground_truth.csv clearml.project_name=my-project clearml.task_name=my-run
```

Pārbaudiet lokālos YOLO svarus ar `train`, `val` un `test` datiem.

```bash
cy-val weights="$TRAIN_TASK_ID" ground_truth=data/ground_truth.csv 'splits=[val,test]' clearml.project_name=my-project clearml.task_name=my-run 'clearml.tags=[my-tag]'
```

Mainīgajā `TRAIN_TASK_ID` norādiet ClearML apmācības uzdevuma ID. Pārbaudiet tā svarus tikai ar `val` un `test` datiem.

```bash
cy-val model=deimv2/s weights=weights/best.pt model_label=my-model ground_truth=data/ground_truth.csv model.predict.batch=8 evaluation.iou_threshold=0.5 clearml.project_name=my-project clearml.task_name=my-run
```

Pārbaudiet DEIMv2 ar paša izvēlētu prognozēšanas paketes lielumu un IoU slieksni.

## Sintakse un argumenti

```text
cy-val [--config-dir configs] [key=value ...]
```

Norādiet `ground_truth` un [svarus](cy-predict.lv.md). Ja lokālajam failam nav izcelsmes datu, norādiet `model_label`. Izvēlieties `splits` (noklusējums `[train,val,test]`) un ar `evaluation` norādiet [novērtēšanas parametrus](../configuration/evaluation.lv.md).

## Rezultāts

CY iegūst prognozes `val` un izvēlētajām daļām ar `image_name=name`. Direktorijā `output_dir` skatiet `predictions.csv` un apakšdirektorijā `metrics/` meklējiet [metriku darbgrāmatas](../formats/workbooks.lv.md).

## Biežākās kļūdas

Pārliecinieties, ka katrā izvēlētajā daļā ir attēli un `output_dir` atrodas zem `CY_HOME`. Komanda nepieņem `fiftyone.enabled`. Lai publicētu FiftyOne, palaidiet [prognozēšanu](cy-predict.lv.md) un [metriku aprēķinu](cy-metrics.lv.md) atsevišķi.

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

## Skatiet arī

[Satura rādītājs](../README.lv.md) · [Konfigurācija](../configuration/README.lv.md) · [Darbvieta](../workspace.lv.md) · [Vārdnīca](../../GLOSSARY.lv.md)
