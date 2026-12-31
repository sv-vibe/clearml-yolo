# MMDetection presets

**English** · [Русский](./mmdet.ru.md) · [Latviešu](./mmdet.lv.md)

Select `model=mmdet/<preset>` to train with an original MMDetection config. CY runs MMDetection's own training loop. The data pipeline, optimizer rules, learning rate schedule, EMA and losses stay as MMDetection ships them. CY supplies the dataset, output directory, device and seed, and handles the ClearML task.

MMDetection support is in the separate `cy-mmdet` package. It is not on PyPI yet, so install it temporarily from a Git checkout into the environment that contains CY. This needs Linux x86-64, Git, curl and uv:

```bash
commit=d7d5dc019e37b130d302fdb3c052e46d7e490546
git clone https://github.com/sv-vibe/cy-mmdet.git
git -C cy-mmdet fetch origin "$commit"
git -C cy-mmdet checkout "$commit"
./cy-mmdet/packaging/build.sh
uv pip install "./cy-mmdet/training[latest]"
```

MMDetection needs Numba, so uv can replace NumPy with an older version. In a CY source checkout `uv sync` removes these packages, so repeat the last command after it and start commands with `uv run --no-sync`.

Then train and predict:

```bash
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
- `pretrained=false` without weights for the ResNet-50 presets, because they freeze the first backbone layers. `cfg_options` can unfreeze them with `model.backbone.frozen_stages: -1` and `model.backbone.norm_eval: false`;
- `batch=null` and `cy-batch-estimate`;
- `half` for prediction and `iou` for `dino_r50`;
- `amp=true` for `faster_rcnn_r50` and `cascade_rcnn_r50`. MMDetection computes box areas in FP16, which overflows for boxes larger than about 256×256 pixels. Those boxes then train on the wrong feature level.

## Other MMDetection options

`model.cfg_options` accepts any setting of the original config, like `--cfg-options` in MMDetection. Use dotted or nested keys. On the command line, add `+` before a new key. Write a tuple as text, for example `"(960, 960)"`. A list index selects one pipeline step, and `_delete_: true` replaces a whole section.

```bash
cy-train model=mmdet/dino_r50 +model.cfg_options.optim_wrapper.clip_grad.max_norm=1 ground_truth=data/ground_truth.csv
```

```yaml
# model/mmdet/rtmdet_s.yaml
cfg_options:
  model.bbox_head.loss_bbox.loss_weight: 3.0
  train_dataloader.dataset.pipeline.6.prob: 0.3
```

CY checks the options before it creates the ClearML task. It rejects the settings it controls and names the CY setting to use:

| MMDetection setting | Use in CY |
| --- | --- |
| Annotation files, image folders, class names and count | `ground_truth` |
| `train_cfg.max_epochs` | `model.train.epochs` |
| Batch size and workers of the training and validation loaders | `model.train.batch`, `model.train.workers` |
| `optim_wrapper`: `lr`, `weight_decay`, AMP, `accumulative_counts` | `model.train.lr`, `weight_decay`, `amp`, `grad_accum_steps` |
| `load_from`, `backbone.init_cfg` | `model.train.weights`, `pretrained`, `backbone_weights` |
| `model.test_cfg`: score threshold, NMS IoU, number of boxes | `model.predict.conf`, `iou`, `max_det` |
| `randomness` | `model.train.seed` |
| `work_dir`, `resume`, `visualizer`, evaluators, best-checkpoint rule, iteration-based training, `custom_imports` | not available |

- To change the image size, change both `val_dataloader` and `test_dataloader`, and set `model.train.imgsz` to the new size. Change the training pipeline separately.
- If you remove or add `EMAHook` in `custom_hooks`, set `model.train.use_ema` to match.
- `auto_scale_lr.enable: true` scales `model.train.lr` by the total batch, as in MMDetection. CY prints the resulting learning rate.
- The checkpoint stores the options, so do not pass them to `cy-predict`.

## Migrate an MMDetection config

```bash
cy-init-config --command cy-train --from-mmdet my_config.py configs
cy-train --config-dir configs --config-name cy-train ground_truth=data/ground_truth.csv
```

CY loads your MMDetection 3.x config, chooses the closest preset and writes the differences to `configs/model/mmdet/<preset>.yaml`. It then rebuilds the config from that file and stops if a section differs from yours. To choose the preset yourself, add `--model mmdet/<preset>`. Loading a config runs its Python code, so migrate only files you trust.

Read the warnings. The dataset is not migrated, because CY trains from its own CSV. If your config downloads weights from a URL, download the file and set the path. CY turns AMP off for Faster R-CNN and Cascade R-CNN. Configs with custom Python modules, segmentation masks, iteration-based training or another detector type are not supported.

## Comparing models

`cy-compare` scores an MMDetection checkpoint at its original resolution, even if the other model uses another `imgsz`. A comparison shares one `iou`. DEIMv2 and RF-DETR accept only `0.7`, so set `model.predict.iou=0.7` when you compare them with an MMDetection model.

## Errors

```text
ValueError: MMDetection presets need cy-mmdet. Install it as described in docs/configuration/mmdet.md; cy-docs prints where the documentation is.
```

```text
RuntimeError: No validation epoch found any object, so MMDetection selected no best checkpoint. The original schedules warm up for 500 or 1000 iterations; train for longer or check the learning rate
```

[Model selection](model.md) · [CY documentation](../README.md)
