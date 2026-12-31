# Model selection

**English** · [Русский](./model.ru.md) · [Latviešu](./model.lv.md)

Set `model=<backend>/<preset>` or select `model=ultralytics` for YOLO. The latter is the default except in `cy-export`, which defaults to `fasterrcnn/resnet50_fpn`. If Hydra rejects a preset, check the values below and preview the job before training.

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

## Presets

| Key | Default |
| --- | --- |
| `backend` | `ultralytics` |
| `preset` | `default` |
| `source_dir` | `null` |
| `train` | ↓ |
| `predict` | ↓ |

| Model | `imgsz` |
| --- | --- |
| `deimv2/s` | 640 |
| `deimv2/m` | 640 |
| `deimv2/l` | 640 |
| `deimv2/x` | 640 |
| `dfine/n` | 640 |
| `dfine/s` | 640 |
| `dfine/m` | 640 |
| `dfine/l` | 640 |
| `dfine/x` | 640 |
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

## Training and prediction

For YOLO use [ultralytics](ultralytics.md) and [ultralytics_predict](ultralytics-predict.md). For other families remove both groups and set `model.train.*` and `model.predict.*`. Inactive settings cause these errors.

```text
ValueError: model.train.epochs is inactive for ultralytics
```

```text
ValueError: ultralytics.epochs is inactive for fcos/swin_tiny; use model.train instead
```

### `model.train`

| Key | Default |
| --- | --- |
| `device` | `null` |
| `epochs` | `100` |
| `batch` | `4` |
| `imgsz` | preset |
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

| Key | Default |
| --- | --- |
| `device` | `null` |
| `batch` | `1` |
| `imgsz` | `null` |
| `conf` | `0.001` |
| `iou` | `0.7` |
| `max_det` | `300` |
| `half` | `false` |

### D-FINE

`dfine/{n,s,m,l,x}` trains the original [D-FINE](https://github.com/Peterande/D-FINE) with its own configs and solver. The code is Apache-2.0. CY does not use the D-FINE copy inside DEIMv2, whose license is noncommercial. By default training starts from the ImageNet HGNetv2 backbone. To fine-tune an official COCO or Objects365 checkpoint, download it and pass its path.

```bash
cy-train model=dfine/s model.train.weights=weights/dfine_s_coco.pth ground_truth=data/ground_truth.csv
```

The checkpoint must match the preset. Only the class heads may differ.

- `lr` sets the rate of the head. The backbone rate keeps the original ratio of the preset: 0.5 for `n` and `s`, 0.1 for `m`, 0.05 for `l`, 0.01 for `x`. Original head rates are 0.0008 for `n` (batch 128), 0.0002 for `s` and `m`, 0.00025 for `l` and `x` (batch 32).
- `l` and `x` keep the backbone stem and normalization frozen, so they reject `pretrained=false` without `weights` or `backbone_weights`.
- Learning rate warmup lasts 500 steps. Very short runs end before the model learns.
- Strong augmentation and multiscale training stop at epoch 148 for `n`, 120 for `s` and `m`, 72 for `l` and `x`. Shorter runs keep them until the end. `n` always trains at one scale.
- `imgsz` must be divisible by 32 and at least 128 (256 for `n`), and square for training. Prediction accepts another size than training.
- Images are scaled to 0–1 without mean and standard deviation. To compare an official checkpoint without a descriptor, set `preprocessing` to `{resize: stretch, size: 640, mean: [0, 0, 0], std: [1, 1, 1]}`.
- `cy-download-weights` does not include D-FINE. CY downloads its source and backbone at the first run. For offline hosts copy them to the paths in the error message.

Check upstream weight licenses before use. If assets are missing, prepare them with [cy-download-weights](../commands/cy-download-weights.md).

```text
Model asset preparation failed. Copy the original files to the listed destinations and rerun offline; no download receipt is required.
Missing fcos/swin_tiny asset <file>:
  Original URL: <url>
  Local destination: <path>
  Override: model.train.backbone_weights=<path>
  Attempts: <url> (<error>)
```

[CY documentation](../README.md)
