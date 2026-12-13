# Bind each detector to its data, recipe and selected assets

The same checkpoint can be invoked for training, prediction or validation in another workspace. Capture the ordered vocabulary, detector family, preprocessing and resolved asset provenance while preserving portable selectors. Family-aware Hydra recipes reject keys a family cannot apply, even when their values match a plausible default. Full sweep preflight prevents a bad later recipe from leaving earlier jobs running.

Validate original v1 CSV identity and background rows before consulting the prepared dataset cache. YOLO conversion preserves literal names and split membership. Cache identity covers the CSV bytes, ordered image references, format and preparation version. A changed image at the same path can require rebuilding the entry. Cache deduplication can reflink byte-identical images without changing their references. Weight preparation verifies pinned bundles and records resolved sources.

YOLO, DEIMv2, RF-DETR, Faster R-CNN and FCOS project the recipe into family-specific execution and checkpoint selection. Freeze custom augmentation for distributed ranks, preserve the requested batch, precision and compiler on failures, and use the selected best checkpoint. Prediction and validation must interpret that checkpoint’s classes and geometry consistently.

Composition injects the training operation into the Ultralytics runner and selects a settings implementation for the recipe once. Prediction and comparison still resolve each checkpoint separately because candidate and baseline may belong to different families.

[YOLO conversion](../commands/cy-ground-truth.md) · [Ground truth and formats](../formats/datasets.md) · [Model family contracts](../configuration/model.md) · [Augmentation](../configuration/transforms.md) · [Training](../commands/cy-train.md) · [Prediction](../commands/cy-predict.md) · [Validation](../commands/cy-val.md) · [Cache deduplication](../commands/cy-dedup.md) · [Asset preparation](../commands/cy-download-weights.md)
