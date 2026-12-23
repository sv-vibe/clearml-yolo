# RTX 5090 detector benchmark · 2026-12-22

Mixed FP16 had the lowest median latency for all 48 detectors. Its median speedup over PyTorch was **3.30×**. The original YOLOv5x6u FP32 engine lost **2.76 AP points**. Use the level-3 build if FP32 is required for that model.

[Full comparison](comparison.csv) · [Sortable report](comparison.html) (download and open locally) · [Accuracy rechecks](rechecks.csv)

| TensorRT mode | Median speedup | Passed initial screen | Maximum allowed AP loss (points) |
| --- | ---: | ---: | ---: |
| FP32 | 1.33× | 46/48 | 0.1 |
| TF32 enabled | 1.45× | 48/48 | 0.1 |
| Mixed FP16 | 3.30× | 47/48 | 0.5 |

## Follow-up checks

The comparison retains the original 256-image screen. Three rows exceeded the loss limits.

- **RF-DETR Nano** lost 0.140 points in FP32 and 0.872 in mixed FP16. On all 5,000 COCO validation images, the losses were 0.042 and 0.108 points respectively. Both passed on the larger sample. TF32 lost 0.030 points there.
- **YOLOv5x6u** reproduced the FP32 loss in a fresh process. Rebuilding at TensorRT optimization level 3 yielded 57.814 AP against 57.815 in PyTorch on the same 256 images. The replacement engine measured 10.349 ms median latency. Its filename is `yolov5x6u.fp32opt3.engine`.

These absolute tolerances follow the CY FP32 and FP16 accuracy thresholds. We chose the FP32 threshold for TF32. Passing this screen does not establish statistical equivalence or accuracy on production data.

## Scope and environment

The experiment used all 44 YOLO and four RF-DETR detector checkpoints in the [weights manifest](../../src/clearml_yolo/adapters/assets/weights-manifest.json) at commit `8acea3a4029476d3ee3a627b6358ac9bf376fe01`. Each checkpoint passed SHA-256 verification. No complete trained Faster R-CNN, FCOS or DEIMv2 detector checkpoints were available. The standalone experiment did not exercise `cy-export`.

- RTX 5090, driver 620.85.02, TensorRT 11.5.0.63, Python 3.12, PyTorch 2.16.0+cu132 and Ultralytics 8.4.249.
- Static batch 1, 960×608 pixels (width × height). Five YOLOv5 P6 variants used 960×640 for stride 64. RF-DETR used positional embeddings precomputed from the model weights for the rectangular input. The reference used regular PyTorch inference at that shape.
- At startup 2,350 of 32,607 MiB were occupied. The guard sampled NVML every 100 ms and stopped a worker above 28,000 MiB or below 1,500 MiB device memory free. Each builder had a 2 GiB workspace limit.

## Conversion and measurement

The PyTorch reference used FP32 and fused YOLO modules. TensorRT built static ONNX opset 17 graphs at optimization level 1 with FP32 inputs and outputs. FP32 disabled TF32. The TF32 mode allowed TensorRT to choose TF32 tactics. Mixed FP16 disabled TF32 and cast Conv, MatMul and Gemm inputs to half precision, returning outputs to FP32 for downstream operations.

Each timing run used 40 warmups and 200 synchronized host measurements of a single forward pass on the first sample, with inputs and outputs on the GPU. The desktop remained active. Timing runs were sequential and separate from engine construction. Timings exclude loading, transfers, preprocessing and postprocessing. FPS is 1,000 divided by mean milliseconds. Speedup divides native median latency by engine median latency for the same model. MiB measures serialized engine size.

[Unrounded summaries](results.jsonl) contain one array per row in the order of the first eight CSV columns, with input height in pixels for the third field. The [engine hashes](engines.sha256) identify the 144 original engines and the replacement build. The hardware-specific binaries remain local.

## Accuracy method

The [sample](images.txt) contains the first 256 entries of the NumPy `default_rng(42)` permutation of sorted COCO val2017 filenames, covering 1,988 objects in 77 classes. The [archive hashes](corpus.sha256) refer to [validation images](https://s3.amazonaws.com/images.cocodataset.org/zips/val2017.zip) saved as `val.zip` and [Ultralytics labels](https://github.com/ultralytics/assets/releases/download/v0.0.0/coco2017labels.zip) saved as `labels.zip`.

Images were letterboxed with fill 114 and scaled to RGB values in [0, 1]. RF-DETR also used ImageNet normalization. YOLO used confidence 0.001, class-aware NMS at IoU 0.7 and up to 300 detections. RF-DETR used the top 300 class-query scores over the 80 COCO categories. Ultralytics matching and `ap_per_class` computed AP50 and mean AP over IoU 0.50 to 0.95. AP values are percentages. The delta is engine minus PyTorch in percentage points.
