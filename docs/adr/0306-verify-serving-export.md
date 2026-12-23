# Verify the exported detector against its labelled reference population

The supported Faster R-CNN export fixes preprocessing, inference thresholds and output geometry at the ONNX boundary. TensorRT build records precision, shape profiles and plugin requirements in a sidecar. Verify compares native and engine predictions on the same labelled split and requires positive reference mAP before applying the precision-dependent tolerance. A successful engine build or two empty predictions would give no evidence of detection quality.

[YOLO inference benchmarks](../commands/cy-benchmark.md) measure a separate question. The fastest batch may differ from the largest one that fits, so the report records both and checks the fastest against native predictions. Selecting a bounded evaluation sample before drawing INT8 calibration inputs keeps the evaluation images out of calibration. Comparing the same class order and images on each GPU makes precision changes visible even when the fastest batch differs.

[ONNX, build and verify](../commands/cy-export.md) · [Detector recipes](../configuration/model.md)
