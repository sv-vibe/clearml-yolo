# Batch size table

**English** · [Русский](./batch-table.ru.md) · [Latviešu](./batch-table.lv.md)

When no training batch is specified, CY looks in `CY_HOME/.config/clearml-yolo/batch-sizes.yaml`. Group entries by CUDA device name and GiB, image size and full model ID. Use a positive integer per GPU.

```yaml
# Batch size на одну GPU
NVIDIA GeForce RTX 4090 [24 GiB]:
  640:
    ultralytics/yolo11n: 64   # подобрано вручную
    ultralytics/yolo11s: 32
  1024:
    ultralytics/yolo11n: 16
```

Preserve the metadata comment. An exact match takes precedence. Without one, confirmed `no_capacity` stops training. Otherwise CY can use the nearest recorded capacity no larger than the target. Treat the fallback as an estimate and remeasure on your own GPU.

```yaml
# clearml-yolo-batch-metadata: {"schema_version": 1, "capacities": {...}, "measured": {...}, "failures": [...], "forced": {...}, "sources": {...}}
```

Check coverage with [cy-batch-estimate](../commands/cy-batch-estimate.md). If validation fails, check model names and numeric values.

```bash
cy-batch-estimate --list --models ultralytics/yolo11n,ultralytics/yolo11s
```

```text
Editable table coverage across recorded GPUs and image sizes; no CUDA required.
MODEL	STATUS	REASON	CONTEXT
ultralytics/yolo11n	covered	Editable table entry	NVIDIA GeForce RTX 4090 [24 GiB]; imgsz=640; per_gpu_batch=64; manual
ultralytics/yolo11s	covered	Editable table entry	NVIDIA GeForce RTX 4090 [24 GiB]; imgsz=640; per_gpu_batch=32; manual
Summary: selected=2	covered=2	missing=0	imgsz=640
ultralytics/yolo11n	covered	Editable table entry	NVIDIA GeForce RTX 4090 [24 GiB]; imgsz=1024; per_gpu_batch=16; manual
ultralytics/yolo11s	not_attempted	No table entry or known capacity failure	imgsz=1024
Summary: selected=2	covered=1	missing=1	imgsz=1024
Results: /workspace/project/.config/clearml-yolo/batch-sizes.yaml
```

```text
cy-batch-estimate: error: Invalid batch size table /workspace/project/.config/clearml-yolo/batch-sizes.yaml; repair it before retrying; file preserved
```

[CY documentation](../README.md)
