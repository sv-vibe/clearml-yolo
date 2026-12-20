# ClearML

**English** · [Русский](./clearml.ru.md) · [Latviešu](./clearml.lv.md)

Use `clearml.project_name` to separate experiments. The full pipeline uses `task_name` directly. Individual commands append a stage name, such as `/train`. Both names contribute to the output path. Choose a `task_type` supported by the installed SDK.

| Key | Default |
| --- | --- |
| `project_name` | `clearml-yolo` |
| `task_name` | `yolo-run` |
| `task_type` | `training` |
| `tags` | `[]` |
| `output_uri` | `true` |

The output model inherits `tags` and adds `best`. Use `output_uri=true` for default storage or specify a nonempty URI. Remote artifact storage is required.

```bash
cy-train ground_truth=data/ground_truth.csv \
  clearml.project_name=my-project clearml.task_name=my-run 'clearml.tags=[my-tag]'
```

[CY documentation](../README.md)
