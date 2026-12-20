# File formats

**English** · [Русский](./README.ru.md) · [Latviešu](./README.lv.md)

Use these references to prepare inputs and interpret the files written by CY.

| Format | Contents and use |
| --- | --- |
| [Ground truth](ground-truth.md) | Create a CSV file with bounding boxes, image paths and split names manually or with `cy-ground-truth`. Use it for training, prediction, validation, evaluation, comparison and export. |
| [Predictions](predictions.md) | `cy-predict`, `cy-val`, `cy-compare` and the prediction stage of `cy` produce a CSV file and its `.provenance.json` companion for `cy-metrics`. |
| [Datasets](datasets.md) | YOLO dataset YAML for `cy-ground-truth`, the `dataset_format` and `dataset_cache_dir` settings and the working copy used for training. |
| [Excel workbooks](workbooks.md) | Metrics, reports and comparisons, including sheets, model identity in the footer and companion files. |
| [Batch size table](batch-table.md) | Editable YAML with per-GPU batch sizes used when training without an explicit batch size. |
