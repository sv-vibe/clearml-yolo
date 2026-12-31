# Ultralytics YOLO

[English](./ultralytics.md) · [Русский](./ultralytics.ru.md) · **Latviešu**

Ar `ultralytics.epochs=50` mainiet apmācības ilgumu komandā `cy` vai `cy-train`. Prognozēšanai lietojiet [ultralytics_predict](ultralytics-predict.lv.md). Citām modeļu saimēm noņemiet abas grupas.

Apmācībai no CSV CY sagatavo datu kopu un iestata `task=detect`, `classes=null`, `single_cls=false`, `fraction=1.0`, `cls_remap=false` un `split=val`. Lai redzētu izmaiņas, salīdziniet `ultralytics_requested.yaml` un `ultralytics.yaml`.

`model` pieņem YOLOv10 un jaunākus modeļus, tostarp YOLO11, YOLO12 un YOLO26. CY noraida YOLOv9 un vecākus modeļus apmācībā, prognozēšanā, salīdzināšanā un veiktspējas mērījumos, arī pielāgotus vai pārdēvētus `.pt` kontrolpunktus. Šādus detektorus apmāciet no jauna ar atbalstītu modeli.

## Modelis un dati

| Atslēga | Noklusējums |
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

## Izvades mapes

| Atslēga | Noklusējums |
| --- | --- |
| `project` | `null` |
| `name` | `null` |
| `exist_ok` | `false` |

## Apmācība

| Atslēga | Noklusējums |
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

## Validācija un pēcapstrāde

| Atslēga | Noklusējums |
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

## Hiperparametri

| Atslēga | Noklusējums |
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

## Datu paplašināšana

| Atslēga | Noklusējums |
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

[CY dokumentācija](../README.lv.md)
