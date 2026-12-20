# Ultralytics YOLO prognozes

[English](./ultralytics-predict.md) · [Русский](./ultralytics-predict.ru.md) · **Latviešu**

Ar `ultralytics_predict.batch=8` apstrādājiet astoņus attēlus vienlaikus, izmantojot `YOLO.predict()`. No [ultralytics](ultralytics.lv.md) mantotie iestatījumi seko apmācības vērtībām, līdz tos pārraksta. Citām modeļu saimēm lietojiet `model.predict.*`.

Komandā `cy-compare` saglabājiet `model`, `project` un `name` vērtību `null`. CY norāda `task`, `mode` un `source`. Izlaidiet apmācības atslēgas, piemēram, `epochs`, un neatbalstītās atslēgas, piemēram, `verbose` un `save_dir`.

| Atslēga | Noklusējums |
| --- | --- |
| `task` | no `ultralytics` (`detect`) |
| `mode` | `predict` |
| `model` | `null` |
| `data` | no `ultralytics` (`null`) |
| `batch` | `1` |
| `imgsz` | no `ultralytics` (`960`) |
| `save` | `false` |
| `device` | `[-1]` |
| `project` | `null` |
| `name` | `null` |
| `exist_ok` | no `ultralytics` (`false`) |
| `rect` | `true` |
| `compile` | no `ultralytics` (`true`) |
| `channels_last` | no `ultralytics` (`null`) |
| `conf` | `0.001` |
| `iou` | no `ultralytics` (`0.7`) |
| `max_det` | no `ultralytics` (`300`) |
| `quantize` | no `ultralytics` (`null`) |
| `dnn` | `false` |
| `nms` | no `ultralytics` (`true`) |
| `source` | `null` |
| `visualize` | no `ultralytics` (`false`) |
| `augment` | no `ultralytics` (`false`) |
| `agnostic_nms` | no `ultralytics` (`false`) |
| `classes` | no `ultralytics` (`null`) |
| `show` | `false` |
| `save_txt` | no `ultralytics` (`false`) |
| `save_conf` | no `ultralytics` (`false`) |
| `save_crop` | `false` |
| `show_labels` | no `ultralytics` (`true`) |
| `show_conf` | no `ultralytics` (`true`) |
| `show_boxes` | `true` |
| `line_width` | `null` |

[CY dokumentācija](../README.lv.md)
