# Predictions

**English** · [Русский](./predictions.ru.md) · [Latviešu](./predictions.lv.md)

Use the CSV from `cy-predict` with `cy-metrics`. For matching, keep `image_name=name` so filenames include extensions and match [ground truth](ground-truth.md). The alternatives `stem` and `path` emit the stem and resolved path respectively.

Use a nonempty class other than `background`, confidence from 0 to 1 and pixel coordinates in the original image. If present, `source_row_id` must be unique and nonempty.

```csv
image_name,instance_label,confidence,bbox_x_tl,bbox_y_tl,bbox_x_br,bbox_y_br
a.jpg,car,0.91,240.5,120.0,400.2,360.8
a.jpg,person,0.47,0.0,0.0,158.3,121.0
d.jpg,car,0.88,238.0,119.5,401.0,359.0
```

Keep `predict.csv.provenance.json` beside `predict.csv`. It links the file to model identity, checkpoint hash, naming mode and the CSV checksum.

[CY documentation](../README.md)
