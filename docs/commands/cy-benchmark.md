# cy-benchmark

**English** · [Русский](./cy-benchmark.ru.md) · [Latviešu](./cy-benchmark.lv.md)

Compare local YOLO detection checkpoints with their TensorRT engines. Install `cy-training-pipelines[tensorrt]` and use a CUDA GPU with nvidia-smi. Use trusted local .pt files whose class names and order match your YOLO dataset.

## Examples

```bash
cy-benchmark --weights weights/yolo11n.pt weights/yolo26s.pt --data data.yaml --quality-limit 64 --calibration-limit 32 --output runs/gpu-a
cy-benchmark --weights weights/best.pt --data data.yaml --quality-split val --calibration-split train --modes fp16 int8 --batches 1,4,8,16 --seed 42 --output runs/gpu-b
```

```yaml
train: images/train
val: images/val
names: [bolt, nut]
```

The dataset YAML needs `names` and local image directories or text lists. Paths are relative to the YAML or its `path`. Use matching `images/` and `labels/` trees. Select up to 256 validation images and 128 training images by default. Quality images are picked first. Calibration excludes the same files, including links. Keep duplicate copies out of the splits.

For comparable runs, keep the same files, seed, resolution, `--optimum` profile batch, `--workspace-mib`, `--warmup` and `--iterations`. Automatic INT8 sweeps stop at 114 to avoid TensorRT indexing failures seen at 960×608. Set `--batches` to test larger profiles. Memory figures include any change in other GPU workloads since startup. Exit code 1 means incomplete results. Code 2 indicates a setup or argument error.

Use a fresh output directory under `CY_HOME`. Omit `--batches` to sweep automatically up to `--max-batch`. Choose a visible CUDA index with `--device`. Leave at least 1024 MiB free by default. Monitoring is sampled, so run on a quiet GPU.

Open `comparison.html` locally and sort by peak FPS. Check the AP change before choosing a batch. Review indicates a loss above 0.1 points for FP32 or TF32 or 0.5 points for mixed FP16 or INT8. The largest tested batch is a lower bound.

`cy-benchmark --help` · [cy-docs](./cy-docs.md)
