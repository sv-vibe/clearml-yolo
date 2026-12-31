# cy-train

**English** · [Русский](./cy-train.ru.md) · [Latviešu](./cy-train.lv.md)

Train a detector from a [ground-truth CSV](../formats/ground-truth.md) in a dedicated ClearML task. The command stops after training. Use [`cy`](cy.md) to include predictions, metrics, model comparison and reports in the same run.

## Examples

```bash
cy-train ground_truth=data/ground_truth.csv clearml.project_name=my-project clearml.task_name=my-run
```

Train Ultralytics YOLO with default settings.

```bash
cy-train ground_truth=data/ground_truth.csv ultralytics.model=yolo11s.pt ultralytics.epochs=50 ultralytics.device=0
```

Choose a different YOLO model, epoch count and GPU.

```bash
cy-train ground_truth=data/ground_truth.csv model=fasterrcnn/resnet50_fpn model.train.epochs=50 'required_splits=[train,val,test]'
```

Train Faster R-CNN and require images in `test` as well as `train` and `val`.

## Syntax and arguments

```text
cy-train [--config-dir configs] [--cfg job] [-m] key=value ...
```

Set `ground_truth` to a CSV or ClearML dataset. Include images in `train` and `val` and name any extra splits in `required_splits`. Choose [Ultralytics settings](../configuration/ultralytics.md) for YOLO or `model.train` for [other families](../configuration/model.md). Use [transforms](../configuration/transforms.md) for augmentation.

## How it works

Use the [default training format](../formats/datasets.md) for your model, `flat` for YOLO and `coco` elsewhere. Keep `dataset_cache_dir` outside the training project. Select devices with `ultralytics.device` or `model.train.device`. For distributed training choose a positive global batch divisible by the GPU count. With `batch=null`, check the [batch table](cy-batch-estimate.md) before launching.

## Output

Check the log for the best checkpoint. YOLO writes `weights/best.pt`, DEIMv2 uses `best_stg2.pth` or falls back to `best_stg1.pth`, RF-DETR uses `checkpoint_best_total.pth`, Faster R-CNN and FCOS use `best.pth`, and MMDetection uses `best_coco_bbox_mAP_epoch_<N>.pth`.

## Common errors

Keep the matching `.model.json` with each non-YOLO checkpoint. A stale descriptor causes a hash mismatch. Use a weights file for fine-tuning because `resume` is unsupported with `ground_truth`.

## See also

[Manual index](../README.md) · [Configuration](../configuration/README.md) · [Workspace](../workspace.md) · [Glossary](../../GLOSSARY.md)
