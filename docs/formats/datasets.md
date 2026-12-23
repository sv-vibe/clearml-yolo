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

YOLO defaults to `dataset_format=flat`. CY keeps original filenames under `images/<split>/` and writes matching text files under `labels/<split>/`. Within each split, stems must be unique ignoring case. Rename one of `a.jpg` and `A.png` before training if they share a split. Remove `dataset_format=ndjson` from older configurations or change it to `flat`. CY warns, uses `flat` and no longer writes `dataset.ndjson`.

Other backends use `coco` with numbered images and an `_annotations.coco.json` file per split. The validation directory is `valid/`.

For both formats, keep the source images and the cache on the same filesystem to benefit from Linux copy-on-write clones. Editing a prepared image leaves the original intact. On NFSv4.2 the server and backing filesystem must support the optional `CLONE` operation. CY copies the image normally if cloning is unavailable.

After cache use, CY checks `.last_reflink` in the cache root. If this UTC timestamp is missing, invalid or at least 30 days old, the command can take longer while CY checks completed datasets for [duplicate images](../commands/cy-dedup.md). CY skips locked entries and leaves duplicates in place where cloning is unsupported. A successful pass updates the timestamp. If maintenance fails, training results stand and CY retries on the next use.

### Reuse images across disks and managed versions

When preparing a new dataset, CY uses images on the cache device directly. For images on another device, set `CVETA2_GLOBAL_CONFIG` to the path of the shared cveta2 YAML file to enable mirror lookup. List both roots in `cache_folders`. CY reads mirrors in order and looks for the exact same `images/<organization>/<project>.<ID>/...` path on the cache device. It never writes to the mirrors.

For managed versions, CY can also find a local image from `expected_parent` through the `.versions/` index in the cache root. Images can move between splits. CY omits removed images and regenerates all annotations. Keep the originals accessible. CY checks their dimensions and compares the bytes before reusing a candidate.

[CY documentation](../README.md)
