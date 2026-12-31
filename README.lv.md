# clearml-yolo

[English](./README.md) · [Русский](./README.ru.md) · **Latviešu**

Ar clearml-yolo (CY) var apmācīt objektu detektorus, iegūt prognozes, aprēķināt metrikas, salīdzināt modeļus, sagatavot pārskatus un eksportēt modeļus. Atbalstītās [modeļu saimes](GLOSSARY.lv.md#detector-family) ir Ultralytics YOLO, DEIMv2, RF-DETR, Faster R-CNN, FCOS un ar papildu atkarībām arī [MMDetection](docs/configuration/mmdet.lv.md).

Katra Hydra komanda darbojas atsevišķā ClearML uzdevumā. Komandas `cy`, `cy-predict` un `cy-metrics` publicē [anotācijas](GLOSSARY.lv.md#ground-truth) un prognozes arī sistēmā FiftyOne. FiftyOne kļūda neietekmē komandas izejas kodu. Skatiet sadaļu [Publicēšana sistēmās ClearML un FiftyOne](docs/publication.lv.md).

## Komandas

| Komanda | Darbība |
| --- | --- |
| [`cy`](docs/commands/cy.lv.md) | Vienā uzdevumā izpilda visus [apstrādes posmus](GLOSSARY.lv.md#pipeline) no apmācības līdz prognozēšanai, metriku aprēķinam, salīdzināšanai un pārskata izveidei |
| [`cy-train`](docs/commands/cy-train.lv.md) | Apmāca detektoru |
| [`cy-predict`](docs/commands/cy-predict.lv.md) | Iegūst prognozes ar jau sagatavotiem svariem |
| [`cy-val`](docs/commands/cy-val.lv.md) | Pārbauda esošos svarus validācijas datu kopā |
| [`cy-metrics`](docs/commands/cy-metrics.lv.md) | Aprēķina metrikas no saglabātajām prognozēm |
| [`cy-compare`](docs/commands/cy-compare.lv.md) | Salīdzina [kandidātmodeli](GLOSSARY.lv.md#candidate-model) ar [atsauces modeli](GLOSSARY.lv.md#baseline) |
| [`cy-report`](docs/commands/cy-report.lv.md) | Veido pārskatus no salīdzināšanas rezultātiem |
| [`cy-ground-truth`](docs/commands/cy-ground-truth.lv.md) | Izveido anotāciju CSV failu no YOLO datu kopas |
| [`cy-export`](docs/commands/cy-export.lv.md) | Eksportē Faster R-CNN uz ONNX un TensorRT |
| [`cy-queue`](docs/queue/README.lv.md) | Pievieno uzdevumus rindai un pārvalda GPU |
| [`cy-init-config`](docs/commands/cy-init-config.lv.md) | Izveido lokālu konfigurācijas direktoriju struktūru |
| [`cy-dedup`](docs/commands/cy-dedup.lv.md) | Novērš failu dublēšanos kešatmiņā |
| [`cy-download-weights`](docs/commands/cy-download-weights.lv.md) | Iepriekš lejupielādē modeļu svarus un pirmkodu |
| [`cy-benchmark`](docs/commands/cy-benchmark.lv.md) | YOLO inferenču ātruma un precizitātes salīdzināšana vienā GPU |
| [`cy-batch-estimate`](docs/commands/cy-batch-estimate.lv.md) | Novērtē vienā paketē apstrādājamo piemēru skaitu konkrētajam GPU |
| [`cy-docs`](docs/commands/cy-docs.lv.md) | Parāda instalētās rokasgrāmatas atrašanās vietu un norādi failam `AGENTS.md` |

Pirmajām deviņām komandām iestatījumus var mainīt formā `key=value`. Skatiet sadaļu [Konfigurācija](docs/configuration/README.lv.md). Pārējās sešas komandas izmanto parastos komandrindas karodziņus.

## Instalēšana

PyPI pakotnei `cy-training-pipelines` nepieciešama Python versija `>=3.12.13,<3.14`. Pakotnē ir iekļautas visas modeļu saimes. Visas atkarības, tostarp `digital-metrics`, `digital-report-generator` un `detection-dataset-contract`, tiek instalētas no PyPI. Python moduļu nosaukumi joprojām ir `clearml_yolo` un `cy_queue`, un komandu nosaukumi sākas ar `cy`.

```bash
uv venv --python 3.12
uv pip install cy-training-pipelines
source .venv/bin/activate
```

Sadaļā [Instalēšana un vide](docs/installation.lv.md) aprakstīta instalēšana no pirmkoda, [darba direktorijas](GLOSSARY.lv.md#workspace) iestatīšana (`CY_HOME`), vides mainīgie un ClearML un FiftyOne piekļuves dati.

## Pirmā palaišana

Palaidiet komandas direktorijā, kurā atrodas YOLO datu kopas apraksts `data/dataset.yaml`. Norādiet ClearML servera adresi un piekļuves atslēgas failā `~/clearml.conf` vai izmantojiet [vides mainīgos](docs/installation.lv.md).

```bash
export CY_HOME="$PWD"
cy-init-config configs
cy-ground-truth data_yaml=data/dataset.yaml output=data/ground_truth.csv clearml.project_name=my-project clearml.task_name=my-run
cy --config-dir configs --config-name cy ground_truth=data/ground_truth.csv clearml.project_name=my-project clearml.task_name=my-run
```

Komandas izveido lokālu konfigurācijas direktoriju struktūru, saglabā YOLO anotācijas CSV failā un izpilda visus apstrādes posmus. Sadaļā [Lietošanas scenāriji](docs/scenarios.lv.md) aprakstīts katrs solis un tā rezultāti.

## Modeļu svaru licences

Iepriekš apmācīto modeļu svariem piemēro to autoru licences. Ultralytics YOLO izmanto AGPL-3.0 licenci, DEIMv2 ir atļauts izmantot tikai nekomerciāliem mērķiem, bet uz DINOv3 attiecas atsevišķs Meta līgums. Skatiet sadaļu [Modeļu svaru licences](docs/configuration/model.lv.md).

**Built with DINOv3.**

## Dokumentācija

- [Rokasgrāmatas saturs](docs/README.lv.md)
- Rokasgrāmata ir iekļauta pakotnē. [`cy-docs`](docs/commands/cy-docs.lv.md) parāda tās atrašanās vietu datorā. Katras komandas opcija `--help` norāda uz atbilstošo lapu. Ar `cy-docs --agents-md` iegūstiet norādi, ko pievienot projekta failam `AGENTS.md`.
- [Terminu vārdnīca](GLOSSARY.lv.md)
