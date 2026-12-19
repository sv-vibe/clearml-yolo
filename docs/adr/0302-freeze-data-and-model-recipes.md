# Bind each detector to its data, recipe and selected assets

The same checkpoint can be invoked for training, prediction or validation in another workspace. Capture the ordered vocabulary, detector family, preprocessing and resolved asset provenance while preserving portable selectors. Family-aware Hydra recipes reject keys a family cannot apply, even when their values match a plausible default. Full sweep preflight prevents a bad later recipe from leaving earlier jobs running.

The shared `detection-dataset-contract` library owns CSV projection, Pandera schemas, image identity, geometry and ClearML file inventories. For current cveta2 uploads, compare the listing and the declared sources against the versioned snapshot before admitting the CSV. Preserve CSV-only and legacy inputs.

Capture the original v1 rows, resolved paths and digest from one read before consulting the prepared dataset cache. Reuse this immutable input through the command so an intervening file replacement cannot change the rows used to build the cache entry or score the model. Check media and box bounds when preparing a new entry. Still check existing cache artifacts, required splits and legacy reserved labels on a hit. A cleaned CSV or an independent publication worker establishes a fresh input boundary. The worker checks both effective and source digests before writing to FiftyOne. Export verification compares the original CSV file identity and change time with the admitted capture before freezing the image corpus.

YOLO conversion preserves literal names and split membership. Cache identity covers the CSV bytes, ordered image references, format and preparation version. A changed image at the same path can require rebuilding the entry. Cache deduplication can reflink byte-identical images without changing their references. Weight preparation verifies pinned bundles and records resolved sources.

YOLO, DEIMv2, RF-DETR, Faster R-CNN and FCOS project the recipe into family-specific execution and checkpoint selection. Freeze custom augmentation for distributed ranks, preserve the requested batch, precision and compiler on failures, and use the selected best checkpoint. Prediction and validation must interpret that checkpoint’s classes and geometry consistently.

Composition injects the training operation into the Ultralytics runner and selects a settings implementation for the recipe once. Prediction and comparison still resolve each checkpoint separately because candidate and baseline may belong to different families.

Native training, prediction and capacity probes resolve the same family adapter lazily. Keeping the Torchvision builder and foreground offset together prevents label shifts between a probe and a run. FCOS starts at zero and Faster R-CNN reserves zero for background.

[YOLO conversion](../commands/cy-ground-truth.md) · [Ground truth and formats](../formats/datasets.md) · [Model family contracts](../configuration/model.md) · [Augmentation](../configuration/transforms.md) · [Training](../commands/cy-train.md) · [Prediction](../commands/cy-predict.md) · [Validation](../commands/cy-val.md) · [Cache deduplication](../commands/cy-dedup.md) · [Asset preparation](../commands/cy-download-weights.md)
