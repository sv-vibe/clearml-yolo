# Modeļa izvēle

[English](./model.md) · [Русский](./model.ru.md) · **Latviešu**

Iestatiet `model=<backend>/<preset>` vai YOLO gadījumā izvēlieties `model=ultralytics`. Tas ir noklusējums, izņemot komandu `cy-export`, kuras noklusējums ir `fasterrcnn/resnet50_fpn`. Ja Hydra noraida priekšiestatījumu, pārbaudiet vērtības zemāk un pirms apmācības apskatiet konfigurāciju.

```bash
cy-train model=rfdetr/small ground_truth=data/ground_truth.csv
cy-train model=fasterrcnn/resnet50_fpn model.train.epochs=50 model.train.device=0 ground_truth=data/ground_truth.csv
cy-predict model=deimv2/s weights=weights/best.pt model_label=my-model ground_truth=data/ground_truth.csv
```

```text
hydra.errors.MissingConfigException: In 'train': Could not find 'model/rfdetr/foo'
```

```bash
cy-train --cfg job model=rfdetr/nano
```

## Priekšiestatījumi

| Atslēga | Noklusējums |
| --- | --- |
| `backend` | `ultralytics` |
| `preset` | `default` |
| `source_dir` | `null` |
| `cfg_options` | `{}` |
| `train` | ↓ |
| `predict` | ↓ |

| Modelis | `imgsz` |
| --- | --- |
| `deimv2/s` | 640 |
| `deimv2/m` | 640 |
| `deimv2/l` | 640 |
| `deimv2/x` | 640 |
| `rfdetr/nano` | 384 |
| `rfdetr/small` | 512 |
| `rfdetr/medium` | 576 |
| `rfdetr/large` | 704 |
| `fasterrcnn/resnet50_fpn` | 800 |
| `fasterrcnn/resnet101_fpn` | 800 |
| `fasterrcnn/convnext_tiny` | 800 |
| `fasterrcnn/swin_tiny` | 800 |
| `fasterrcnn/dinov2_small` | 800 |
| `fasterrcnn/dinov3_small` | 800 |
| `fcos/resnet50_fpn` | 800 |
| `fcos/resnet101_fpn` | 800 |
| `fcos/convnext_tiny` | 800 |
| `fcos/swin_tiny` | 800 |
| `fcos/dinov2_small` | 800 |
| `fcos/dinov3_small` | 800 |
| `mmdet/rtmdet_{tiny,s,m,l}` | 640 |
| `mmdet/dino_r50` | 800 |
| `mmdet/faster_rcnn_r50` | 800 |
| `mmdet/cascade_rcnn_r50` | 800 |
| `mmdet/retinanet_r50` | 800 |

MMDetection iestatījumu kopām ir savas noklusējuma vērtības un ierobežojumi. Skatiet [MMDetection iestatījumu kopas](mmdet.lv.md).

## Apmācība un prognozēšana

YOLO gadījumā izmantojiet [ultralytics](ultralytics.lv.md) un [ultralytics_predict](ultralytics-predict.lv.md). Citām saimēm noņemiet abas grupas un lietojiet `model.train.*` un `model.predict.*`. Neaktīvi iestatījumi izraisa šādas kļūdas.

```text
ValueError: model.train.epochs is inactive for ultralytics
```

```text
ValueError: ultralytics.epochs is inactive for fcos/swin_tiny; use model.train instead
```

### `model.train`

| Atslēga | Noklusējums |
| --- | --- |
| `device` | `null` |
| `epochs` | `100` |
| `batch` | `4` |
| `imgsz` | priekšiestatījums |
| `workers` | `4` |
| `lr` | `0.0001` |
| `weight_decay` | `0.0001` |
| `seed` | `0` |
| `pretrained` | `true` |
| `weights` | `null` |
| `backbone_weights` | `null` |
| `amp` | `true` |
| `grad_accum_steps` | `1` |
| `use_ema` | `true` |
| `augmentation` | `null` |

### `model.predict`

| Atslēga | Noklusējums |
| --- | --- |
| `device` | `null` |
| `batch` | `1` |
| `imgsz` | `null` |
| `conf` | `0.001` |
| `iou` | `0.7` |
| `max_det` | `300` |
| `half` | `false` |

Pirms svaru izmantošanas pārbaudiet to licences. Ja trūkst failu, sagatavojiet tos ar [cy-download-weights](../commands/cy-download-weights.lv.md).

```text
Model asset preparation failed. Copy the original files to the listed destinations and rerun offline; no download receipt is required.
Missing fcos/swin_tiny asset <file>:
  Original URL: <url>
  Local destination: <path>
  Override: model.train.backbone_weights=<path>
  Attempts: <url> (<error>)
```

[CY dokumentācija](../README.lv.md)
