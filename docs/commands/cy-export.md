# cy-export

**English** · [Русский](./cy-export.ru.md) · [Latviešu](./cy-export.lv.md)

Deploy a trained Faster R-CNN model with TensorRT. Run the command three times, selecting one `export.operation` each time. Export the checkpoint to ONNX, build a TensorRT engine from the graph, then verify the engine against the original checkpoint on labeled images.

## Examples

Export the checkpoint to ONNX on the CPU.

```bash
cy-export model=fasterrcnn/resnet50_fpn weights=weights/best.pt clearml.project_name=my-project clearml.task_name=my-run
```

Build an FP16 TensorRT engine on GPU 0 from the exported graph.

```bash
cy-export model=fasterrcnn/resnet50_fpn export.operation=build export.device=0 export.precision=fp16 export.onnx="runs/my-project/my-run%2Fexport-${ONNX_TASK_ID}/export/model.onnx" clearml.project_name=my-project clearml.task_name=my-run
```

Verify the engine on the `test` split.

```bash
cy-export model=fasterrcnn/resnet50_fpn export.operation=verify export.device=0 export.precision=fp16 export.engine="runs/my-project/my-run%2Fexport-${BUILD_TASK_ID}/export/model.engine" weights=weights/best.pt ground_truth=data/ground_truth.csv clearml.project_name=my-project clearml.task_name=my-run
```

Set `ONNX_TASK_ID` to the graph export task ID and `BUILD_TASK_ID` to the engine build task ID. The `runs/...` paths refer to their respective run directories.

## Syntax and arguments

```text
cy-export [key=value ...]
```

Select a Faster R-CNN preset matching the checkpoint descriptor. Use `model=fasterrcnn/resnet50_fpn` by default. Keep each output with its adjacent JSON metadata, or pass `export.metadata` explicitly.

## Operations and output

1. `export.operation=onnx` requires `weights`, `export.device=cpu` and `export.precision=fp32`. The graph `model.onnx` uses opset 17. Preprocess images outside the graph. Pass normalized RGB canvases in NCHW order and their scaled image sizes.

2. `export.operation=build` reads `export.onnx` and produces `model.engine`. Install `cy-training-pipelines[tensorrt]` for CUDA 13 with TensorRT 11.5.0.63. Select one GPU and the intended precision. The default `export.workspace_gib` is `4.0`.

3. `export.operation=verify` requires `export.engine`, the original `weights`, matching precision and `ground_truth` with labeled foreground objects on `export.split` (default `test`). Inspect `corpus.json` and `verification.json` under `output_dir`. Verification compares mAP, mAP50 and recall across 22 batch and size combinations.

## Common errors

Check file hashes, the preset, GPU selection and the TensorRT and CUDA versions. Inspect the retained verification report before using the engine.

```text
pydantic_core._pydantic_core.ValidationError: 1 validation error for ExportSettings
  Value error, Export requires one explicit GPU device [type=value_error, ...]
```

## See also

[Manual index](../README.md) · [Configuration](../configuration/README.md) · [Workspace](../workspace.md) · [Glossary](../../GLOSSARY.md)
