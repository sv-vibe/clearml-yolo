# Ultralytics YOLO

**English** · [Русский](./ultralytics.ru.md) · [Latviešu](./ultralytics.lv.md)

Set `ultralytics.epochs=50` to change training duration in `cy` or `cy-train`. Use [ultralytics_predict](ultralytics-predict.md) for prediction. Remove both groups for other model families.

For training from CSV, CY prepares the dataset and sets `task=detect`, `classes=null`, `single_cls=false`, `fraction=1.0`, `cls_remap=false` and `split=val`. Compare `ultralytics_requested.yaml` and `ultralytics.yaml` to see which values changed.

`model` accepts YOLOv10 and newer, including YOLO11, YOLO12 and YOLO26. CY rejects YOLOv9 and earlier in training, prediction, comparison and benchmarks, including fine-tuned or renamed `.pt` checkpoints. Retrain those detectors on a supported model.

## Model and data

| Key | Default |
| --- | --- |
| `task` | `detect` |
| `mode` | `train` |
| `model` | `yolo11n.pt` |
| `data` | `null` |
| `epochs` | `100` |
| `time` | `null` |
| `patience` | `100` |
| `batch` | `16` |
| `imgsz` | `960` |
| `save` | `true` |
| `save_period` | `-1` |
| `cache` | `false` |
| `device` | `null` |
| `workers` | `8` |

## Output directories

| Key | Default |
| --- | --- |
| `project` | `null` |
| `name` | `null` |
| `exist_ok` | `false` |

## Training

| Key | Default |
| --- | --- |
| `pretrained` | `true` |
| `cls_remap` | `true` |
| `optimizer` | `auto` |
| `verbose` | `true` |
| `seed` | `0` |
| `deterministic` | `true` |
| `single_cls` | `false` |
| `rect` | `false` |
| `cos_lr` | `false` |
| `close_mosaic` | `10` |
| `resume` | `false` |
| `amp` | `true` |
| `fraction` | `1.0` |
| `profile` | `false` |
| `freeze` | `null` |
| `multi_scale` | `0.0` |
| `compile` | `true` |
| `channels_last` | `null` |

## Validation and postprocessing

| Key | Default |
| --- | --- |
| `val` | `true` |
| `split` | `val` |
| `save_json` | `false` |
| `conf` | `null` |
| `iou` | `0.7` |
| `max_det` | `300` |
| `quantize` | `null` |
| `plots` | `true` |
| `nms` | `true` |
| `visualize` | `false` |
| `augment` | `false` |
| `agnostic_nms` | `false` |
| `classes` | `null` |
| `save_txt` | `false` |
| `save_conf` | `false` |
| `show_labels` | `true` |
| `show_conf` | `true` |

## Hyperparameters

| Key | Default |
| --- | --- |
| `lr0` | `0.01` |
| `lrf` | `0.01` |
| `momentum` | `0.937` |
| `weight_decay` | `0.0005` |
| `warmup_epochs` | `3.0` |
| `warmup_momentum` | `0.8` |
| `warmup_bias_lr` | `0.1` |
| `distill_model` | `null` |
| `dis` | `6.0` |
| `box` | `7.5` |
| `cls` | `0.5` |
| `cls_pw` | `0.0` |
| `dfl` | `1.5` |
| `nbs` | `64` |

## Augmentations

| Key | Default |
| --- | --- |
| `hsv_h` | `0.015` |
| `hsv_s` | `0.7` |
| `hsv_v` | `0.4` |
| `degrees` | `0.0` |
| `translate` | `0.1` |
| `scale` | `0.5` |
| `shear` | `0.0` |
| `perspective` | `0.0` |
| `flipud` | `0.0` |
| `fliplr` | `0.5` |
| `bgr` | `0.0` |
| `mosaic` | `1.0` |
| `mixup` | `0.0` |
| `cutmix` | `0.0` |

[CY documentation](../README.md)
