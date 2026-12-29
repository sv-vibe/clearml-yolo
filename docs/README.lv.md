# clearml-yolo dokumentācija

[English](./README.md) · [Русский](./README.ru.md) · **Latviešu**

CY komandrindas saskarnē ir 15 komandas. Terminu skaidrojumus skatiet [vārdnīcā](../GLOSSARY.lv.md).


## Komandas

| Lapa | Darbība |
| --- | --- |
| [`cy`](commands/cy.lv.md) | Vienā ClearML uzdevumā apmāciet modeli, iegūstiet prognozes, novērtējiet un salīdziniet modeļus un izveidojiet pārskatu. |
| [`cy-train`](commands/cy-train.lv.md) | Apmāciet modeli atsevišķi. |
| [`cy-predict`](commands/cy-predict.lv.md) | Iegūstiet prognozes ar jau sagatavotiem svariem. |
| [`cy-val`](commands/cy-val.lv.md) | Pārbaudiet sagatavotos svarus vienā palaišanas reizē. |
| [`cy-metrics`](commands/cy-metrics.lv.md) | Aprēķiniet metrikas no prognozēm un etalonanotācijām. |
| [`cy-compare`](commands/cy-compare.lv.md) | Salīdziniet modeļa kandidātu ar atsauces modeli. |
| [`cy-report`](commands/cy-report.lv.md) | No salīdzinājuma rezultātiem sagatavojiet tehnisko un biznesa pārskatu. |
| [`cy-queue`](queue/README.lv.md) | Ievietojiet darbus rindā un pārvaldiet GPU. |
| [`cy-ground-truth`](commands/cy-ground-truth.lv.md) | Pārveidojiet YOLO datu kopu par etalonanotāciju CSV failu. |
| [`cy-export`](commands/cy-export.lv.md) | Eksportējiet Faster R-CNN uz ONNX un TensorRT un pārbaudiet TensorRT dzini. |
| [`cy-init-config`](commands/cy-init-config.lv.md) | Izveidojiet rediģējamus YAML failus komandai un modelim. |
| [`cy-dedup`](commands/cy-dedup.lv.md) | Aizstājiet attēlu dublikātus kešatmiņā ar reflink kloniem. |
| [`cy-download-weights`](commands/cy-download-weights.lv.md) | Iepriekš sagatavojiet svarus un modeļa pirmkodu resursdatorā. |
| [`cy-benchmark`](commands/cy-benchmark.lv.md) | YOLO inferenču ātruma un precizitātes salīdzināšana vienā GPU |
| [`cy-batch-estimate`](commands/cy-batch-estimate.lv.md) | Nosakiet lielāko datu paketi, kas ietilpst GPU atmiņā, un aizpildiet pakešu lieluma tabulu. |
| [`cy-docs`](commands/cy-docs.lv.md) | Atrodiet instalēto rokasgrāmatu un pievienojiet atsauci uz to projekta failā `AGENTS.md`. |

## Konfigurācija

| Lapa | Darbība |
| --- | --- |
| [Konfigurācija](configuration/README.lv.md) | Hydra iestatījumu pārrakstīšana, YAML, `--cfg`, vairāki palaidieni, izvades mapes, neatļautās rindas atslēgas un izpildvides iestatījumi. |
| [`model`](configuration/model.lv.md) | Izvēlieties detektoru saimi, priekšiestatījumu, apmācības un prognozēšanas parametrus. |
| [MMDetection](configuration/mmdet.lv.md) | Apmāciet modeļus ar oriģinālajām MMDetection konfigurācijām un pārbaudiet to ierobežojumus. |
| [`ultralytics`](configuration/ultralytics.lv.md) | Pārbaudiet Ultralytics YOLO apmācības parametrus un CY veiktās izmaiņas. |
| [`ultralytics_predict`](configuration/ultralytics-predict.lv.md) | Pārbaudiet Ultralytics YOLO prognozēšanas parametrus un CY veiktās izmaiņas. |
| [`transforms`](configuration/transforms.lv.md) | Izvēlieties apmācības datu paplašināšanas metodes vai norādiet Albumentations apstrādes failu. |
| [`evaluation`](configuration/evaluation.lv.md) | Saskaņojiet prognozes ar anotācijām, iestatiet ticamības sliekšņus un aprēķiniet metrikas. |
| [`clearml`](configuration/clearml.lv.md) | Norādiet ClearML projektu, uzdevuma nosaukumu, veidu un birkas. |
| [`fiftyone`](configuration/fiftyone.lv.md) | Pārvaldiet publicēšanu vidē FiftyOne. |

## Failu formāti

| Lapa | Darbība |
| --- | --- |
| [Pārskats](formats/README.lv.md) | Noskaidrojiet, kurus failus katra komanda lasa un raksta. |
| [Etalonanotācijas](formats/ground-truth.lv.md) | Sagatavojiet etalonanotāciju CSV failu. |
| [Prognozes](formats/predictions.lv.md) | Izlasiet prognožu CSV failu. |
| [Datu kopas](formats/datasets.lv.md) | Sagatavojiet YOLO datus komandai `cy-ground-truth` un atrodiet apmācības kopiju kešatmiņā (`dataset_cache_dir`). |
| [Excel darbgrāmatas](formats/workbooks.lv.md) | Apskatiet komandu `cy-metrics`, `cy-compare` un `cy-report` izveidotās darbgrāmatas un saistītos failus. |
| [Pakešu lieluma tabula](formats/batch-table.lv.md) | Atrodiet, lasiet un rediģējiet pakešu lieluma tabulu. |

## Citas pamācības

| Lapa | Darbība |
| --- | --- |
| [Instalēšana un vide](installation.lv.md) | Pārbaudiet Python prasības, instalējiet pakotni, iestatiet `CY_HOME`, vides mainīgos un piekļuves datus. |
| [Darba mape](workspace.lv.md) | Noskaidrojiet, ko CY glabā mapē `CY_HOME` un ko drīkst dzēst. |
| [Publicēšana](publication.lv.md) | Apskatiet rezultātus vidēs ClearML un FiftyOne un pārbaudiet, vai izpilde bija sekmīga. |
| [Piemēri](scenarios.lv.md) | Izmēģiniet septiņus piemērus no pirmās palaišanas līdz parametru kombināciju pārbaudei. |
| [Rinda](queue.lv.md) | Noskaidrojiet, kāpēc tiešās CY komandas apiet ClearML rindu un kā ieplānot darbus. |
| [Vārdnīca](../GLOSSARY.lv.md) | Atrodiet CY terminu skaidrojumus. |
| [`DOCS.md`](../DOCS.md) | Pārbaudiet noklusējuma vērtības, neatļautās atslēgas un precīzus ziņojumus (angļu valodā). |
| [`DECISIONS.md`](../DECISIONS.md) | Lasiet par apmācības, eksporta, novērtēšanas, salīdzināšanas, eksperimentu un laidienu arhitektūras lēmumiem (angļu valodā). |
| [`CHANGELOG.md`](../CHANGELOG.md) | Skatiet izmaiņas katrā versijā (angļu valodā). |
