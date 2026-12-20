# Publishing to ClearML and FiftyOne

**English** · [Русский](./publication.ru.md) · [Latviešu](./publication.lv.md)

Each Hydra command creates a task. Set its project, name, tags and output location in [ClearML settings](configuration/clearml.md). Save the task ID printed at startup to reuse the model.

```text
ClearML Task: created new task id=<task-id>
ClearML results page: ...
```

## Task results

Inspect `run` for the configuration and `run_overrides` for changes to defaults. Depending on the stage, the task can also contain `model_assets`, `dataset` and `report`. The available artifacts depend on the command.

`gt_csv`, `predicts_csv`, `metrics_best_confidences_val`, `metrics_dashboard_full_<split>`, `metrics_dashboard_dtrk_<split>`, `comparison_baseline_dashboard_full_<split>`, `comparison_baseline_dashboard_dtrk_<split>`, `comparison_candidate_dashboard_full_<split>`, `comparison_candidate_dashboard_dtrk_<split>`, `compare_workbook_<split>`, `compare_workbook_<split>_excluded`, `report_dev_<split>`, `report_business_<split>`, `export_onnx`, `export_metadata`, `export_engine`, `export_metadata`, `export_corpus`, `export_verification`, `pipeline_outcome`

In `predicts_csv`, `TP`, `FP` and `FN` identify correct detections, false alarms and missed objects. For `filtered` and `excluded` rows inspect `exclusion_reason`. A `background` row represents an image without objects.

Wait for `completed`. This requires successful execution, uploaded artifacts, verified model uploads, SDK confirmation and console delivery. For controller step caching, register the task hash normalizer in the controller.

```python
from clearml.automation.job import ClearmlJob
from clearml_yolo.adapters.clearml.cache import normalize_task_hash

ClearmlJob.register_hashing_callback(normalize_task_hash)
```

## FiftyOne

Check [FiftyOne settings](configuration/fiftyone.md) separately. Publication errors do not change the command exit code. Use the dataset name and run fields to inspect results in the app. Install the evaluation plugin when needed.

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

[CY documentation](README.md)
