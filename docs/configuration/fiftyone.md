# FiftyOne

**English** · [Русский](./fiftyone.ru.md) · [Latviešu](./fiftyone.lv.md)

`cy`, `cy-predict` and `cy-metrics` publish annotations and predictions. Metrics include matching results. To skip all access, set `fiftyone.enabled=false`. Passing `null` to the group fails.

```text
fiftyone=null is not supported; use fiftyone.enabled=false to turn FiftyOne publication off
```

| Key | Default |
| --- | --- |
| `enabled` | `true` |
| `preflight_timeout_seconds` | `60.0` |
| `publish_timeout_seconds` | `900.0` |
| `lock_timeout_seconds` | `30.0` |
| `dataset_prefix` | `clearml-yolo` |

Set positive finite time limits in seconds for the initial check, publication and dataset lock. Start the prefix with a letter or digit and use only Latin letters, digits, hyphens and underscores.

```bash
cy-predict weights=weights/best.pt model_label=my-model ground_truth=data/ground_truth.csv \
  fiftyone.dataset_prefix=my-project fiftyone.publish_timeout_seconds=1800 \
  clearml.project_name=my-project clearml.task_name=my-run
```

```bash
cy-metrics predictions=runs/my-run/predict.csv ground_truth=data/ground_truth.csv \
  fiftyone.enabled=false clearml.project_name=my-project clearml.task_name=my-run
```

[CY documentation](../README.md)
