# Publicēšana vidēs ClearML un FiftyOne

[English](./publication.md) · [Русский](./publication.ru.md) · **Latviešu**

Katra Hydra komanda izveido uzdevumu. Norādiet projektu, nosaukumu, birkas un izvades vietu [ClearML iestatījumos](configuration/clearml.lv.md). Saglabājiet palaišanas laikā izvadīto uzdevuma ID, lai atkārtoti izmantotu modeli.

```text
ClearML Task: created new task id=<task-id>
ClearML results page: ...
```

## Uzdevuma rezultāti

Konfigurāciju skatiet objektā `run`, bet noklusējumu izmaiņas — `run_overrides`. Atkarībā no posma uzdevumā var būt arī `model_assets`, `dataset` un `report`. Pieejamie artefakti ir atkarīgi no komandas.

`gt_csv`, `predicts_csv`, `metrics_best_confidences_val`, `metrics_dashboard_full_<split>`, `metrics_dashboard_dtrk_<split>`, `comparison_baseline_dashboard_full_<split>`, `comparison_baseline_dashboard_dtrk_<split>`, `comparison_candidate_dashboard_full_<split>`, `comparison_candidate_dashboard_dtrk_<split>`, `compare_workbook_<split>`, `compare_workbook_<split>_excluded`, `report_dev_<split>`, `report_business_<split>`, `export_onnx`, `export_metadata`, `export_engine`, `export_metadata`, `export_corpus`, `export_verification`, `pipeline_outcome`

Failā `predicts_csv` vērtības `TP`, `FP` un `FN` apzīmē pareizi atrastus objektus, kļūdainas detekcijas un neatrastus objektus. Rindām ar `filtered` vai `excluded` pārbaudiet `exclusion_reason`. Rinda `background` apzīmē attēlu bez objektiem.

Sagaidiet statusu `completed`. Tam vajadzīga sekmīga izpilde, artefaktu augšupielāde, modeļu augšupielādes pārbaude, SDK apstiprinājums un konsoles izvades piegāde. Soļu kešatmiņai kontrollerī reģistrējiet uzdevumu jaucējvērtību normalizētāju.

```python
from clearml.automation.job import ClearmlJob
from clearml_yolo.adapters.clearml.cache import normalize_task_hash

ClearmlJob.register_hashing_callback(normalize_task_hash)
```

## FiftyOne

Atsevišķi pārbaudiet [FiftyOne iestatījumus](configuration/fiftyone.lv.md). Publicēšanas kļūdas nemaina komandas izejas kodu. Lai apskatītu rezultātus lietotnē, izmantojiet datu kopas nosaukumu un palaidiena laukus. Ja nepieciešams, instalējiet novērtēšanas spraudni.

```python
import json

import fiftyone as fo

receipt = json.load(open("runs/my-run/fiftyone_publication.json"))
session = fo.launch_app(fo.load_dataset(receipt["dataset_name"]))
session.wait()
```

```python
from clearml_yolo.adapters.fiftyone.panel import install_evaluation_plugin

install_evaluation_plugin()
```

[CY dokumentācija](README.lv.md)
