# MMDetection presets

**English** · [Русский](./mmdet.ru.md) · [Latviešu](./mmdet.lv.md)

Select `model=mmdet/<preset>` to train with an original MMDetection config. CY runs MMDetection's own training loop. The data pipeline, optimizer rules, learning rate schedule, EMA and losses stay as MMDetection ships them. CY supplies the dataset, output directory, device and seed, and handles the ClearML task.

Install the optional dependencies first:

```bash
uv pip install "cy-training-pipelines[mmdet]"
cy-train model=mmdet/rtmdet_s ground_truth=data/ground_truth.csv
cy-predict model=mmdet/rtmdet_s weights="$TRAIN_TASK_ID" ground_truth=data/ground_truth.csv
```

## Presets

The defaults come from the original configs. `batch` is the original batch for one GPU.

| Preset | `epochs` | `batch` | `lr` | `weight_decay` | `imgsz` | `conf` | `iou` | `max_det` |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `rtmdet_tiny`, `rtmdet_s`, `rtmdet_m`, `rtmdet_l` | 300 | 32 | 0.004 | 0.05 | 640 | 0.001 | 0.65 | 300 |
| `dino_r50` | 12 | 2 | 0.0001 | 0.0001 | 800 | 0 | no NMS | 300 |
| `faster_rcnn_r50`, `cascade_rcnn_r50` | 12 | 2 | 0.02 | 0.0001 | 800 | 0.05 | 0.5 | 100 |
| `retinanet_r50` | 12 | 2 | 0.01 | 0.0001 | 800 | 0.05 | 0.5 | 100 |

For the 800 presets, the short side is 800 and the long side is at most 1333.

## Before you train

- **Learning rate:** the original values are for eight GPUs. CY does not scale them, and neither does MMDetection by default. On one GPU with the original batch, start with one eighth: `model.train.lr=0.0025` for `faster_rcnn_r50`.
  RTMDet always ends at 0.0002, so a lower starting value does not decay. CY warns about this.
- **Several GPUs:** `model.train.batch` is the total for all GPUs. For two GPUs and `rtmdet_s`, set `model.train.batch=64`.
- **Epochs:** `model.train.epochs` only changes when training stops. The schedule keeps its original epochs, so a short run ends before the learning rate drops. CY prints a warning.
- **Warm-up:** the learning rate grows during the first 500 iterations, or 1000 for RTMDet. DINO has no warm-up. On a small dataset, a few epochs may end inside the warm-up.
- **Images without objects:** the original configs skip them during training, except `dino_r50`. Validation uses them.
- **Pretrained backbone:** `rtmdet_m` and `rtmdet_l` have none in the original configs, so they start from random weights. To fine-tune a full checkpoint, set `model.train.weights`.

`cy-download-weights` does not include these backbones. CY downloads the file when training starts. Without internet access, set `model.train.backbone_weights`.

## Unsupported settings

CY rejects a setting that the original config cannot express instead of changing its meaning:

- another `imgsz` or `use_ema`;
- `transforms=albumentations`;
- `pretrained=false` without weights for the ResNet-50 presets, because they freeze the first backbone layers;
- `batch=null` and `cy-batch-estimate`;
- `half` for prediction and `iou` for `dino_r50`;
- `amp=true` for `faster_rcnn_r50` and `cascade_rcnn_r50`. MMDetection computes box areas in FP16, which overflows for boxes larger than about 256×256 pixels. Those boxes then train on the wrong feature level.

## Comparing models

`cy-compare` scores an MMDetection checkpoint at its original resolution, even if the other model uses another `imgsz`. A comparison shares one `iou`. DEIMv2 and RF-DETR accept only `0.7`, so set `model.predict.iou=0.7` when you compare them with an MMDetection model.

## Errors

```text
ValueError: MMDetection presets need an optional extra. Install cy-training-pipelines[mmdet].
```

```text
RuntimeError: No validation epoch found any object, so MMDetection selected no best checkpoint. The original schedules warm up for 500 or 1000 iterations; train for longer or check the learning rate
```

[Model selection](model.md) · [CY documentation](../README.md)
