# cy-predict

[English](./cy-predict.md) · [Русский](./cy-predict.ru.md) · **Latviešu**

Izmantojiet saglabātos modeļa svarus, lai iegūtu prognozes [marķējuma failā](../formats/ground-truth.lv.md) norādītajiem attēliem. Komanda saglabā prognozes CSV failā. Lai atsevišķi novērtētu modeli, nododiet šo failu komandai [`cy-metrics`](cy-metrics.lv.md).

## Piemēri

```bash
cy-predict weights=weights/best.pt model_label=my-model ground_truth=data/ground_truth.csv clearml.project_name=my-project clearml.task_name=my-run
```

Iegūstiet prognozes visiem marķētajiem attēliem ar lokālajiem Ultralytics YOLO svariem. Ja blakus svaru failam nav `.identity.json` faila, norādiet `model_label`. CSV failu atradīsiet izpildes direktorijā.

```bash
cy-predict model=rfdetr/small weights=weights/best.pt model_label=my-model ground_truth=data/ground_truth.csv 'splits=[val,test]' model.predict.conf=0.01 fiftyone.enabled=false clearml.project_name=my-project clearml.task_name=my-run
```

Izmantojiet RF-DETR tikai `val` un `test` datiem, nepublicējot rezultātus FiftyOne.

```bash
cy-predict weights="$TRAIN_TASK_ID" ground_truth=data/ground_truth.csv output=runs/my-run/predict.csv clearml.project_name=my-project clearml.task_name=my-run 'clearml.tags=[my-tag]'
```

Mainīgajā `TRAIN_TASK_ID` norādiet ClearML apmācības uzdevuma ID. Komanda ielādē šī uzdevuma svarus un saglabā CSV failu norādītajā vietā.

## Sintakse un argumenti

```text
cy-predict [--config-dir configs] [key=value ...]
```

Norādiet `ground_truth`. Parametrā `weights` norādiet lokālu kontrolpunktu, ClearML apmācības uzdevuma ID (32 heksadecimālās rakstzīmes) vai `clearml://<model-id>`. YOLO pieņem arī `ultralytics_predict.model`. Priekšroka ir esošiem failiem. Ja lokālajam failam trūkst `.identity.json`, norādiet `model_label`.

## Darbības princips

YOLO modelim iestatiet `ultralytics_predict.conf`. Citiem modeļiem iestatiet `model.predict.conf` un izvēlieties kontrolpunkta aprakstam atbilstošu konfigurāciju. Izlaidiet `splits`, lai apstrādātu visus attēlus kopā. Citādi CY apstrādā daļas norādītajā secībā. Novērtēšanai saglabājiet `image_name=name`. Vērtību `stem` var lietot tikai neapstrādātu prognožu eksportam.

## Rezultāts

Izvēlieties `output` zem `CY_HOME` vai izmantojiet izpildes direktorijas failu `predict.csv`. Glabājiet blakus esošo `.provenance.json` kopā ar CSV failu. Ar `fiftyone.enabled=false` atspējojiet publicēšanu FiftyOne.

## Biežākās kļūdas

Pārbaudiet ievades failu ceļus, attēlu piederību datu daļām un modeļa konfigurāciju. Ja attēlu nevar nolasīt, salabojiet to un atkārtojiet prognozēšanu. CY apstājas arī tad, ja kļūda ir tikai vienā attēlā.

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

## Skatiet arī

[Satura rādītājs](../README.lv.md) · [Konfigurācija](../configuration/README.lv.md) · [Darbvieta](../workspace.lv.md) · [Vārdnīca](../../GLOSSARY.lv.md)
