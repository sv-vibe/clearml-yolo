# YOLO batch throughput on the RTX 5090 · 2026-12-23

**Rank by** [throughput](#throughput) · [accuracy](accuracy.md) · [largest tested batch](capacity.md)

[Searchable comparison](comparison.csv) · [Every batch](batches.csv) · [PyTorch reference](native.csv) · [Sortable HTML](comparison.html) (download and open locally)

**YOLO11n mixed FP16 was fastest at 4,287 images/s with batch 12.** At batch 915 it delivered 2,821 images/s. Mixed INT8 peaked at 2,494 images/s on YOLO26n with batch 16. All 15 INT8 engines ran at batch 114. YOLO11l, YOLO12n and YOLO12l exceeded the INT8 loss limit.

**FP32 rechecks.** The original YOLO11x and YOLO26x FP32 engines lost 1.648 and 2.327 AP points. We rebuilt each at optimization level 3 with both optimum and maximum set to its original fastest batch. YOLO11x at batch 24 reached 139.8 FPS and 56.408 AP, still 0.252 points below its reference. YOLO26x at batch 64 reached 150.2 FPS and 57.499 AP, within 0.027 points of its reference. The rankings retain the original level-1 measurements.

## Throughput

Each row shows the fastest tested batch and its mean throughput in images per second. Max batch is the largest batch actually executed for that engine. Its FPS and process memory in MiB appear separately. AP is mean AP50–95 in percent at the fastest batch. Δ AP is the difference from the same model in PyTorch, in percentage points.

| Model | Mode | Best batch | Peak FPS | Max batch | FPS at max | MiB at max | AP | Δ AP pp | Screen |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| yolo11n | fp16 | 12 | 4287.3 | 915 | 2821.4 | 20476 | 42.37 | -0.0537 | Pass |
| yolo26n | fp16 | 16 | 4168.3 | 915 | 2756.6 | 20476 | 43.092 | -0.1332 | Pass |
| yolo26n | int8 | 16 | 2494.1 | 114 | 1962.7 | 22580 | 42.772 | -0.4532 | Pass |
| yolo11n | int8 | 16 | 2455.5 | 114 | 2020.6 | 22580 | 42.033 | -0.3914 | Pass |
| yolo26n | tf32 | 16 | 2350.0 | 816 | 1589.7 | 25330 | 43.182 | -0.0437 | Pass |
| yolo26n | fp32 | 16 | 2209.1 | 816 | 1450.5 | 25806 | 43.234 | 0.0081 | Pass |
| yolo11n | tf32 | 16 | 2205.5 | 816 | 1451.9 | 25330 | 42.419 | -0.0047 | Pass |
| yolo11s | fp16 | 8 | 2169.7 | 459 | 1478.5 | 15714 | 49.405 | 0.021 | Pass |
| yolo11n | fp32 | 16 | 2136.5 | 816 | 1487.6 | 25806 | 42.439 | 0.015 | Pass |
| yolo12n | fp16 | 8 | 2045.3 | 704 | 1426.7 | 25046 | 44.11 | -0.036 | Pass |
| yolo26s | fp16 | 16 | 2044.0 | 459 | 1377.9 | 15714 | 50.514 | -0.0196 | Pass |
| yolo11s | int8 | 16 | 1716.5 | 114 | 1259.3 | 15688 | 48.974 | -0.4099 | Pass |
| yolo26s | int8 | 16 | 1630.1 | 114 | 1301.7 | 15688 | 50.094 | -0.4391 | Pass |
| yolo12n | int8 | 16 | 1420.1 | 114 | 1176.5 | 20402 | 43.302 | -0.8441 | Review |
| yolo12n | fp32 | 8 | 1221.7 | 576 | 853.3 | 26484 | 44.1 | -0.0464 | Pass |
| yolo12n | tf32 | 16 | 1213.8 | 592 | 847.8 | 26542 | 44.105 | -0.0406 | Pass |
| yolo26m | int8 | 16 | 1007.7 | 114 | 751.6 | 15250 | 53.946 | -0.273 | Pass |
| yolo11m | int8 | 16 | 991.2 | 114 | 916.2 | 15250 | 53.367 | -0.3203 | Pass |
| yolo12s | fp16 | 4 | 980.8 | 384 | 744.3 | 23222 | 49.744 | 0.0185 | Pass |
| yolo26m | fp16 | 12 | 973.4 | 229 | 715.8 | 13306 | 54.259 | 0.0399 | Pass |
| yolo11m | fp16 | 12 | 950.2 | 229 | 711.4 | 13306 | 53.617 | -0.071 | Pass |
| yolo12s | int8 | 16 | 895.6 | 114 | 778.6 | 23758 | 49.892 | 0.1663 | Pass |
| yolo11s | tf32 | 16 | 890.1 | 256 | 708.6 | 25286 | 49.376 | -0.0079 | Pass |
| yolo26s | tf32 | 16 | 877.6 | 160 | 724.3 | 26634 | 50.589 | 0.056 | Pass |
| yolo26l | int8 | 16 | 812.9 | 114 | 712.2 | 15316 | 54.933 | -0.3397 | Pass |
| yolo11s | fp32 | 16 | 772.8 | 320 | 641.4 | 26984 | 49.404 | 0.0195 | Pass |
| yolo11l | fp16 | 16 | 765.7 | 229 | 568.0 | 15344 | 55.336 | 0.0101 | Pass |
| yolo26s | fp32 | 16 | 759.9 | 192 | 653.3 | 26474 | 50.623 | 0.0898 | Pass |
| yolo11l | int8 | 16 | 753.1 | 114 | 711.0 | 15826 | 54.66 | -0.6663 | Review |
| yolo26l | fp16 | 12 | 750.7 | 229 | 573.0 | 15346 | 55.367 | 0.0941 | Pass |
| yolo12s | tf32 | 16 | 583.9 | 288 | 422.7 | 22844 | 49.723 | -0.0024 | Pass |
| yolo12s | fp32 | 8 | 527.2 | 288 | 393.7 | 22846 | 49.729 | 0.0042 | Pass |
| yolo26x | int8 | 16 | 472.1 | 114 | 413.1 | 14574 | 57.523 | -0.0029 | Pass |
| yolo11x | int8 | 16 | 435.6 | 114 | 411.8 | 14574 | 56.163 | -0.4971 | Pass |
| yolo26x | fp16 | 8 | 434.9 | 153 | 343.3 | 14636 | 57.469 | -0.0574 | Pass |
| yolo12m | fp16 | 8 | 433.0 | 160 | 356.7 | 26148 | 55.291 | 0.0023 | Pass |
| yolo11x | fp16 | 8 | 411.8 | 153 | 331.3 | 14636 | 56.705 | 0.0442 | Pass |
| yolo12m | int8 | 16 | 399.6 | 114 | 372.7 | 22086 | 55.017 | -0.272 | Pass |
| yolo26m | tf32 | 16 | 385.8 | 128 | 343.7 | 25728 | 54.206 | -0.0137 | Pass |
| yolo11m | tf32 | 16 | 382.4 | 128 | 337.2 | 25728 | 53.719 | 0.0316 | Pass |
| yolo26l | tf32 | 8 | 318.2 | 128 | 282.3 | 27290 | 55.273 | 0.0005 | Pass |
| yolo11m | fp32 | 16 | 308.5 | 128 | 294.2 | 24198 | 53.684 | -0.0033 | Pass |
| yolo11l | tf32 | 16 | 307.3 | 128 | 267.3 | 27288 | 55.355 | 0.029 | Pass |
| yolo26m | fp32 | 16 | 292.8 | 128 | 283.7 | 24198 | 54.246 | 0.0265 | Pass |
| yolo12l | fp16 | 8 | 264.4 | 128 | 209.7 | 25498 | 56.667 | -0.033 | Pass |
| yolo12m | tf32 | 8 | 250.1 | 96 | 206.5 | 26398 | 55.278 | -0.0105 | Pass |
| yolo11l | fp32 | 16 | 249.8 | 128 | 240.2 | 24740 | 55.324 | -0.0023 | Pass |
| yolo12l | int8 | 16 | 249.5 | 114 | 224.8 | 23902 | 55.437 | -1.2631 | Review |
| yolo26l | fp32 | 16 | 244.3 | 128 | 216.9 | 25250 | 55.293 | 0.0198 | Pass |
| yolo12m | fp32 | 8 | 215.3 | 96 | 192.4 | 24870 | 55.299 | 0.0106 | Pass |
| yolo12x | fp16 | 8 | 180.9 | 96 | 157.2 | 26320 | 57.671 | -0.0114 | Pass |
| yolo26x | tf32 | 12 | 172.3 | 96 | 159.8 | 26292 | 57.493 | -0.0334 | Pass |
| yolo11x | tf32 | 16 | 168.9 | 96 | 153.9 | 26292 | 56.651 | -0.0096 | Pass |
| yolo12l | tf32 | 8 | 161.5 | 64 | 132.5 | 23746 | 56.676 | -0.0241 | Pass |
| yolo12x | int8 | 16 | 157.7 | 114 | 148.7 | 25810 | 57.626 | -0.056 | Pass |
| yolo12l | fp32 | 8 | 142.8 | 96 | 124.1 | 25842 | 56.696 | -0.0045 | Pass |
| yolo26x | fp32 | 64 | 134.4 | 96 | 127.9 | 26036 | 55.199 | -2.3269 | Review |
| yolo11x | fp32 | 24 | 127.8 | 96 | 115.5 | 25782 | 55.013 | -1.6479 | Review |
| yolo12x | tf32 | 4 | 92.7 | 48 | 81.6 | 24516 | 57.697 | 0.0147 | Pass |
| yolo12x | fp32 | 4 | 74.3 | 48 | 71.9 | 24516 | 57.673 | -0.0093 | Pass |

## How to read the measurements

- **Timing.** These are synchronized GPU forward passes on resident tensors. The measurements exclude image preparation, host transfers and NMS. The CSV latency columns report milliseconds per batch. FPS equals batch size times 1,000 divided by mean batch latency. The sweep used three warmups and 15 timed passes up to batch 32, then two warmups and five timed passes. Treat p95 and close rankings as approximate. The desktop remained active.
- **Batch limits.** The dynamic profiles used fixed 960×608 RGB inputs and minimum batch 1. We tried larger profile limits, reduced them when TensorRT rejected a build or the allocation estimate exceeded the budget, then tested a grid within each profile. The sweep stopped before a projected 27,500 MiB or after a sample above 27,000 MiB. INT8 hit a TensorRT convolution indexing error at batch 128, so we tested 104, 112 and 114 separately. The largest tested batch is a lower bound on capacity. Other profiles and tactics may fit more. The table counts a full execution context and buffers sized for the profile maximum even at small batches.
- **VRAM.** The GPU began at 1,594 MiB used out of 32,607 MiB. Reserving 1,024 MiB left 29,509 MiB. We limited the estimated context plus buffers to about 26,600 MiB. The NVML guard sampled every 100 ms and stopped a process above 28,000 MiB or below 1,500 MiB device memory free. The CSV shows peak process MiB sampled during the batch at roughly 5 ms intervals. A preflight check projected temporary memory from the preceding batch before increasing the size. The guard stopped one preliminary YOLO11l FP32 run at 28,164 MiB. Its replacement run used the preflight check.
- **Build.** RTX 5090, driver 620.85.02, TensorRT 11.5.0.63, PyTorch 2.16.0+cu132, Ultralytics 8.4.249. Fused YOLO checkpoints were exported to ONNX opset 17. The engines used optimization level 1, up to 24 GiB of workspace, and optimum batch 16 (8 for YOLO12 FP32). TensorRT may select TF32 tactics in TF32 mode only. Mixed FP16 casts Conv, MatMul and Gemm inputs to half and returns outputs to float.
- **INT8.** Explicit quantize/dequantize nodes cover eligible convolutions before the detection head. Remaining weighted operations use FP16. Symmetric per-output-channel weight scales use the absolute maximum divided by 127. Activation scales use the 99th percentile of per-image absolute input maxima divided by 127, calibrated on 128 [COCO128 training images](https://github.com/ultralytics/assets/releases/download/v0.0.0/coco128.zip). The label describes mixed precision and does not guarantee INT8 execution of every layer.
- **Accuracy.** We reused the December 22 batch-1 FP32 reference on the same 256 [COCO val2017 images](https://s3.amazonaws.com/images.cocodataset.org/zips/val2017.zip) with [Ultralytics labels](https://github.com/ultralytics/assets/releases/download/v0.0.0/coco2017labels.zip). Take the first 256 indices from NumPy `default_rng(42).permutation(5000)` over sorted filenames. The sample covers 77 classes and 1,988 objects. Images were letterboxed with fill 114 and scaled to RGB in [0, 1]. Each image was scored once, excluding padding. Ultralytics class-aware NMS used confidence 0.001, IoU 0.7 and at most 300 detections per image. Matching and `ap_per_class` used IoU thresholds 0.50 to 0.95.
- **Review.** Flag losses above 0.1 points for FP32 and TF32 or 0.5 points for FP16 and INT8. We applied the existing FP32 and FP16 thresholds to TF32 and INT8 respectively. This is a regression screen on a sample. Validate the selected engine on deployment data before use.
