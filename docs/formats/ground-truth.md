# Ground truth annotations

**English** · [Русский](./ground-truth.ru.md) · [Latviešu](./ground-truth.lv.md)

Set `ground_truth` to a local CSV path or a finalized ClearML dataset. Choose a dataset ID or a project and name with an optional version. Pin a version for reproducible results. The images must be accessible on the execution host. Prefer absolute paths in remote CSV files.

```bash
cy-train "ground_truth={dataset_id:${DATASET_ID}}"
cy-train 'ground_truth={project_name:my-project,name:my-dataset,version:"1.0.0"}'
```

## CSV

Match `image_name` to the filename in `image_path`. Resolve relative paths from the CSV directory. Each image belongs to one split. Training requires `train` and `val` and at least one valid training box. Include all requested splits. Optional `source_row_id` values must be unique and present.

Use one row per object and pixel coordinates from top left to bottom right. Reserve `background` and leave class and coordinates empty for images without objects.

```csv
b.jpg,images/train/b.jpg,,,,,,train
```

```csv
image_name,image_path,instance_label,bbox_x_tl,bbox_y_tl,bbox_x_br,bbox_y_br,split
a.jpg,images/train/a.jpg,car,240,120,400,360,train
a.jpg,images/train/a.jpg,person,0,0,160,120,train
b.jpg,images/train/b.jpg,,,,,,train
d.jpg,images/val/d.jpg,car,240,120,400,360,val
c.jpg,images/test/c.jpg,car,240,120,400,360,test
```

[CY documentation](../README.md)
