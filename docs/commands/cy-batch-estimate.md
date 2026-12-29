# cy-batch-estimate

**English** · [Русский](./cy-batch-estimate.ru.md) · [Latviešu](./cy-batch-estimate.lv.md)

Measure the largest training batch that fits on one GPU for each model and image size. Run this once per image size on the training host. When the batch setting is `null`, training reads the [batch size table](../formats/batch-table.md). Use `--list` to see which combinations the table covers, even on a host without a GPU.

[MMDetection presets](../configuration/mmdet.md) are not measured.

## Examples

```bash
cy-batch-estimate --list
```

Check which models have entries in the table.

```bash
cy-batch-estimate --imgsz 640 --models yolo11n,rfdetr/small
```

Measure both models again at image size 640 on every visible GPU.

```bash
cy-batch-estimate --imgsz 640 --devices 0,1 --gpu-counts 1,2
```

Fill gaps for all models on GPUs 0 and 1 and print recommendations for one and two GPUs.

## Syntax and arguments

```text
cy-batch-estimate [-h] [--list] [--imgsz IMGSZ] [--objects-per-image OBJECTS_PER_IMAGE]
                  [--models MODELS] [--devices DEVICES] [--gpu-counts GPU_COUNTS]
                  [--jobs JOBS] [--force] [--refresh] [--memory-budget MEMORY_BUDGET]
                  [--search-limit SEARCH_LIMIT] [--trial-timeout TRIAL_TIMEOUT]
```

Use `--list` alone. For measurements, specify `--imgsz` and optionally comma-separated `--models`, `--devices` and `--gpu-counts`. Each trial runs on one GPU. `--jobs` limits concurrent trials to at most the selected GPU count. Use `--refresh` to ignore previous results.

## How it works

Use idle GPUs with whole-device telemetry. Only use `--force` when you accept interference from other processes. CY marks these measurements `forced/background-sensitive`. Telemetry remains mandatory.

Training trials use synthetic images with `--objects-per-image` (300), a per-trial timeout of `--trial-timeout` seconds (300) and a maximum batch of `--search-limit` (1024). Set `--memory-budget` above 0 and at most 1 (default 0.9). CY expands the batch, narrows the search after a limit and validates the result in a fresh process.

## Output

Look for `batch-sizes.yaml` and `batch-estimates.json` in `CY_HOME/.config/clearml-yolo/`. Check the [table format](../formats/batch-table.md) before editing values.

```text
Editable table coverage across recorded GPUs and image sizes; no CUDA required.
MODEL	STATUS	REASON	CONTEXT
ultralytics/yolo11n	not_attempted	No table entry or known capacity failure	imgsz=unknown
rfdetr/small	not_attempted	No table entry or known capacity failure	imgsz=unknown
Summary: selected=2	covered=0	missing=2	imgsz=unknown
Results: /workspace/project/.config/clearml-yolo/batch-sizes.yaml
```

```text
ultralytics/yolo11n	gpus=2	global_batch=128	per_gpu_batch=64	table	digest=<hash>	sources=<GPU>: 64 (measured)
Results: /workspace/project/.config/clearml-yolo/batch-sizes.yaml; evidence: /workspace/project/.config/clearml-yolo/batch-estimates.json
```

## Common errors

Exit code `1` signals a failed trial or unavailable recommendation. For code `2`, check arguments, CUDA visibility, `nvidia-smi`, installed Ultralytics settings and saved table files. MIG lacks the required whole-device telemetry.

```text
cy-batch-estimate: error: --imgsz is required unless --list is used
```

```text
cy-batch-estimate: error: --devices cannot be used with --list
```

```text
cy-batch-estimate: error: Unknown estimator model 'bogus'
cy-batch-estimate: error: Model selection contains duplicate 'ultralytics/yolo11n'
```

```text
cy-batch-estimate: error: argument --devices: Use comma-separated integer values
cy-batch-estimate: error: argument --devices: Values must be unique nonnegative integers
```

```text
cy-batch-estimate: error: argument --memory-budget: must be greater than 0 and at most 1, got 1.5
cy-batch-estimate: error: argument --search-limit: must be greater than 0, got 0
cy-batch-estimate: error: argument --trial-timeout: must be a finite number greater than 0, got 0
```

```text
cy-batch-estimate: error: Batch estimation requires nvidia-smi GPU telemetry
```

```text
cy-batch-estimate: error: No visible CUDA GPUs; batch estimation requires idle GPUs
```

```text
cy-batch-estimate: error: Unclassified Ultralytics parameters: [...]
```

```text
cy-batch-estimate: error: --devices must select GPUs inside the inherited CUDA visibility
cy-batch-estimate: error: --gpu-counts must be between 1 and the selected device count
```

```text
cy-batch-estimate: error: Visible CUDA device lacks whole-GPU telemetry (MIG unsupported)
```

## See also

[Manual index](../README.md) · [Configuration](../configuration/README.md) · [Workspace](../workspace.md) · [Glossary](../../GLOSSARY.md)
