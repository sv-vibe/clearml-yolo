# Compare checkpoints on a shared image population with frozen thresholds

A score is meaningful only with its image scope, checkpoint and threshold source. CY retains background-only images and empty prediction sets, binds prediction files to checkpoint and input identity, and fits thresholds on validation before scoring test. Confidence enters preprocessing and ranking at float32 precision. A stable tie preserves the first eligible prediction during NMS. Source row identities retain the evidence behind each decision.

Use shared Pandera schemas at each change of table shape. The digital-metrics scoring API validates each distinct input population once and reuses that population for the calculations it owns. This keeps lineage checks when rows change and avoids recalculating the same checks for each metric.

The digital-metrics interface scores operating points on prepared predictions and AP/PR on the full ranking. CY re-infers both models on the same split with common inference settings and each model’s thresholds. Precision differences are paired by image, recall by labelled object, and the per-class tests share a multiple-testing correction family. The pooled result stays separate. This yields comparable statistics even when the detectors’ original training vocabularies differ.

The standalone ground-truth path and complete frame preparation use the same digital-metrics image-level duplicate policy. The standalone adapter projects excluded source IDs onto original rows to preserve input identifiers. Two overlapping annotations with different labels can therefore be valid at publication and still be reduced during optional preprocessing. Deduplication rejects ambiguous image IDs such as integer 7 and text "7" in a single population because both map to the same evidence key. The separate class-aware Evaluation API groups by image and label.

Python migration for injected engines: implement `EvaluationEngine.prepare_frames`, `calibrate_thresholds` and `compute_prepared_evaluation`. Call `deps.evaluation.prepare_frames` directly and pass the resulting `EvaluationFrames` to `evaluate_split`. Always supply `PreparationExclusions` with both source-ID maps, even when empty. Separate preprocessing calls could lose evidence needed for replay.

[Metric outputs and calibration](../commands/cy-metrics.md) · [Checkpoint comparison](../commands/cy-compare.md) · [Prediction file identity](../formats/predictions.md)
