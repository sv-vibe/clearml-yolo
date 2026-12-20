# Ultralytics YOLO predictions

**English** · [Русский](./ultralytics-predict.ru.md) · [Latviešu](./ultralytics-predict.lv.md)

Use `ultralytics_predict.batch=8` to process eight images at a time with `YOLO.predict()`. Values inherited from [ultralytics](ultralytics.md) follow the training settings until overridden. Other model families use `model.predict.*`.

In `cy-compare`, leave `model`, `project` and `name` at `null`. CY supplies `task`, `mode` and `source`. Omit training-only keys such as `epochs` and unsupported keys such as `verbose` and `save_dir`.

| Key | Default |
| --- | --- |
| `task` | from `ultralytics` (`detect`) |
| `mode` | `predict` |
| `model` | `null` |
| `data` | from `ultralytics` (`null`) |
| `batch` | `1` |
| `imgsz` | from `ultralytics` (`960`) |
| `save` | `false` |
| `device` | `[-1]` |
| `project` | `null` |
| `name` | `null` |
| `exist_ok` | from `ultralytics` (`false`) |
| `rect` | `true` |
| `compile` | from `ultralytics` (`true`) |
| `channels_last` | from `ultralytics` (`null`) |
| `conf` | `0.001` |
| `iou` | from `ultralytics` (`0.7`) |
| `max_det` | from `ultralytics` (`300`) |
| `quantize` | from `ultralytics` (`null`) |
| `dnn` | `false` |
| `nms` | from `ultralytics` (`true`) |
| `source` | `null` |
| `visualize` | from `ultralytics` (`false`) |
| `augment` | from `ultralytics` (`false`) |
| `agnostic_nms` | from `ultralytics` (`false`) |
| `classes` | from `ultralytics` (`null`) |
| `show` | `false` |
| `save_txt` | from `ultralytics` (`false`) |
| `save_conf` | from `ultralytics` (`false`) |
| `save_crop` | `false` |
| `show_labels` | from `ultralytics` (`true`) |
| `show_conf` | from `ultralytics` (`true`) |
| `show_boxes` | `true` |
| `line_width` | `null` |

[CY documentation](../README.md)
