# Verify the exported detector against its labelled reference population

The supported Faster R-CNN export fixes preprocessing, inference thresholds and output geometry at the ONNX boundary. TensorRT build records precision, shape profiles and plugin requirements in a sidecar. Verify compares native and engine predictions on the same labelled split and requires positive reference mAP before applying the precision-dependent tolerance. A successful engine build or two empty predictions would give no evidence of detection quality.

[ONNX, build and verify](../commands/cy-export.md) · [Detector recipes](../configuration/model.md)
