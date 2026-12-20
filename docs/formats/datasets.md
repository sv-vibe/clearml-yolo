# Datasets

**English** · [Русский](./datasets.ru.md) · [Latviešu](./datasets.lv.md)

Pass the YOLO dataset YAML to [cy-ground-truth](../commands/cy-ground-truth.md). Confirm that each image directory has corresponding labels and that class IDs agree with the order of names. Inspect the resulting [CSV](ground-truth.md) before training.

```yaml
# data/dataset.yaml: изображения в data/images/{train,val}, метки в data/labels/{train,val}
train: images/train
val: images/val
names:
  0: car
  1: person
```

## Training copy

`cy` and `cy-train` validate the CSV and copy the original images. Use `dataset_cache_dir` for the cache. Keep it under `CY_HOME` and outside the pipeline run directory.

Choose `dataset_format=ndjson` for YOLO with original filenames, `flat` for numbered names or `coco` for numbered images with an `_annotations.coco.json` file per split. In COCO, the validation directory is `valid/`.

[CY documentation](../README.md)
