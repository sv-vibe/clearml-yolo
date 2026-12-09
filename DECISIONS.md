# Architecture decisions

## ADR-0300 · Ship the documentation with the installed version

A person or a coding agent working in a project that installed CY sees only that installation. A link to the default branch describes a later version, and CY's settings, rejected keys and messages change between versions. Carry the manual, the glossary, the behaviour reference, these decisions, the release history and the example files inside the wheel, in the repository layout so their relative links keep working, and let every command's help name its own page by path. Repository process stays out of the wheel, so the shipped reference describes only what an installed command does.

A coding agent uses what is already in its context more reliably than it decides to look something up. `cy-docs --agents-md` therefore prints a short section for the project's `AGENTS.md`: the rule to read a command's page first and one line per command. The section names no absolute path and no version, so a project can commit it and it stays true on every machine; the agent asks `cy-docs` for the location. CY prints the section and never edits the file, which belongs to the project and may lie outside `CY_HOME`.

The manual stays in Russian for its readers, and agents read it as written, with the English reference beside it. This decision rests on evaluations published for other libraries; CY has not measured how agents use its own documentation.

## ADR-0201 · Validate model recipes by field ownership

A model recipe can travel with a detector family across training and prediction. Each setting belongs to the family and group that can use it. An explicit RF-DETR prediction IoU can mislead an operator into believing the run applied NMS, even at the usual threshold of 0.7. Validate ownership by presence so that the saved recipe describes controls the family supports.

An explicit `dataset_format=coco` accurately declares the prepared dataset for DEIMv2, RF-DETR, Faster R-CNN and FCOS. Accept that declaration or infer COCO when omitted. Reject a conflicting declaration so the recipe agrees with the format actually prepared.

The same rule applies to upstream Ultralytics keys. Keep inactive entries as labeled comments for users comparing the generated YAML with the upstream template. Uncommenting one makes it an input and triggers validation. Older mixed YAML requires explicit migration because its values cannot reveal which keys the operator intended to configure.

An empty or null inactive group still declares that group. Validate every concrete sweep job before starting or queueing the first so a later configuration error cannot leave a partially launched sweep. Historical ClearML inputs and queue snapshots retain their original contents. Replaying mixed inputs on the new version requires a clean run or resubmission, preserving the old record as evidence.

## ADR-0200 · Preserve detector identity from training to deployment

A checkpoint describes a detector trained on a particular population and ordered vocabulary. Validate the original CSV before reusing prepared data. Background-only images belong to the population. Preserve identifiers as text so a basename or class such as `001` survives ingestion. Cache preparation by source CSV bytes, ordered image references, native format and preparation version. Replacing image bytes at the same path can require invalidating the prepared copy.

Keep asset selectors portable and record the resolved bytes, source revision and preprocessing separately. Bind the checkpoint to its detector descriptor. Preserve the native trainer's own best-checkpoint selection and surface resource or numerical failures. An automatic retry with a different batch, compiler or precision would describe a different experiment. Freeze custom augmentation before distributing it so every rank applies the same transform.

Export fixes the inference contract that the serving engine must reproduce. Build records precision, shape profiles and plugin requirements. Verification uses the same labelled corpus for native and engine predictions and requires positive reference mAP. An empty result on both paths cannot demonstrate parity.

## ADR-0110 · Compare checkpoints on a common population

Fit operating thresholds on validation data, including background images. Freeze those thresholds before scoring test. Preserve the image population even when inference returns zero boxes. Bind saved predictions to the checkpoint, naming mode and CSV digest so evaluation can reject joins that silently change the population.

Operating-point counts describe detections after filtering. AP and PR curves use ranked detections before optional preprocessing. Keep row identities through matching so a user can trace a count to its image and boxes. FiftyOne imports those matches. A filtered view can explain individual errors, while a split-wide AP remains a property of the original split.

CY converts prediction confidence to NumPy float32 before filtering, NMS, matching, calibration and AP/PR ranking. All of these operations use the rounded value, including when a Python caller supplied a decimal, a numeric string or a wider floating-point type. A confidence must convert to a finite real value in [0, 1]. NMS retains the first eligible prediction on a float32 tie. Source rows retain occurrence IDs and original input values for audit. Configured thresholds retain their supplied precision.

Re-infer both checkpoints on the same split with common inference settings and each model's own thresholds. Pair observations by image for precision and by labelled object for recall. Adjust for multiple testing across the class and metric hypotheses of the split. The pooled row summarizes those observations and stays outside the correction family.

The standalone evaluator and CY use the same digital-metrics protocol for preparation, matching, row associations and statistical comparison. CY selects the populations and model vocabularies and translates the resulting evidence into its existing CSV, JSON and workbook formats. The producer computes the selected-class mean for FiftyOne with Python summation, preserving duplicate selections and the precision of the native panel. Keeping the original source occurrences and full prepared prediction indices allows the same match to be traced after a split is selected.

Report eligibility uses each checkpoint's original training counts. An unknown count cannot establish eligibility. Exclude it from aggregates, retain its reason and show unavailable values as NA. Compute paired differences only where both models have evidence. Identity metadata lets the renderer use readable class aliases while preserving scientific class keys. Write these keys as literal worksheet text so data-only readers can recover names beginning with an equals sign.

Keep workbook mechanics in report-generator so an installed CY workflow and a standalone reader can authenticate and render the same evidence. CY supplies validators for its stored identity and alias schemas, plus the checkpoint counts and ClearML links that only the experiment owner can resolve.

## ADR-0001 · Give each experiment one owner

One invocation owns the ClearML task, local results, descendant processes and final status. Workers and distributed ranks supply results to that owner. Freeze and validate executable settings before launch and again on Agent replay. Save provenance separately so a machine-local path or a display-name change cannot silently redefine an experiment.

The scheduler freezes submissions before hardware is available. At launch it projects the allocation onto the frozen configuration and preserves explicitly CPU-bound phases. Host-level coordination keeps reservations visible across workers. Create-only binding prevents competing host claims from replacing a live binding. Atomic job updates let readers finish reading a complete revision.

Use PID and start time to distinguish descendants from unrelated processes after PID reuse. Keep local journals through failure and cancellation. A confirmed training checkpoint can survive a later pipeline-stage failure: record which stages and publications succeeded so the user can decide what can be reused.

An upload acknowledgement, a verified Output Model and a closed task answer different questions. Verify model bytes by digest, report uncertain deliveries and require a fresh process after unconfirmed closure. Retrying an uncertain delivery could duplicate it. Optional visualization can fail independently of the scientific result.

Resolve every runtime dependency, including the metrics and reporting releases, from PyPI with exact pins, so a wheel, a lock install and a dependency updater see the same hashed release. PyPI rejects direct references, and a public index removes the SSH access requirement for users.

Upload each release to PyPI from its tag in a workflow separate from the release job: it is keyed on the tag, never shares a job with the deploy key, and uploads through Trusted Publishing, so no token is stored. The distribution is named `cy-training-pipelines`; the import packages keep their names so code, configs and persisted records stay compatible.

Validate installed workers outside the checkout so local imports cannot hide packaging errors. Keep code versioning separate from model-asset releases: weights have their own provenance and licence obligations. Publish version metadata and the annotated code tag atomically so they identify the same revision.
