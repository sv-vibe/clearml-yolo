# CHANGELOG


## v0.63.0 (2026-12-31)

### Features

- Support only YOLOv10 and newer ([#350](https://github.com/sv-vibe/clearml-yolo/pull/350),
  [`1c1f23e`](https://github.com/sv-vibe/clearml-yolo/commit/1c1f23e186274b31cc3957348d7f54e7162529d7))

### Breaking Changes

- YOLO models before YOLOv10, including fine-tuned checkpoints, no longer train, predict, compare or
  benchmark. Retrain on a supported model.


## v0.62.1 (2026-12-23)

### Performance Improvements

- **dataset**: Reuse verified cveta2 mirrors and managed parent images
  ([#341](https://github.com/sv-vibe/clearml-yolo/pull/341),
  [`c392d84`](https://github.com/sv-vibe/clearml-yolo/commit/c392d846bb07a84b3a728b73955bde9ad2e9f334))


## v0.62.0 (2026-12-23)

### Documentation

- Compare YOLO11, YOLO12 and YOLO26 batch throughput and INT8 accuracy
  ([#335](https://github.com/sv-vibe/clearml-yolo/pull/335),
  [`a873e48`](https://github.com/sv-vibe/clearml-yolo/commit/a873e48778ef0fda689cd247927f80f8b15d57e5))

- Record RTX 5090 TensorRT benchmarks for 48 detectors
  ([#333](https://github.com/sv-vibe/clearml-yolo/pull/333),
  [`661fd16`](https://github.com/sv-vibe/clearml-yolo/commit/661fd16fb6b26dee95e6fe51d9c874c66f522de6))

### Features

- Add cy-benchmark for YOLO inference throughput and accuracy
  ([#337](https://github.com/sv-vibe/clearml-yolo/pull/337),
  [`40c8140`](https://github.com/sv-vibe/clearml-yolo/commit/40c81407b6be24dd2b2a65e687439d80b0e6c298))

### Refactoring

- Move configuration document helpers out of the ClearML session (#326)
  ([#331](https://github.com/sv-vibe/clearml-yolo/pull/331),
  [`c8ffab0`](https://github.com/sv-vibe/clearml-yolo/commit/c8ffab07d846f93d9775335318bfe35231c9e49d))

### Testing

- Measure subprocess coverage and compare the export with native results (#325)
  ([#330](https://github.com/sv-vibe/clearml-yolo/pull/330),
  [`0eacc78`](https://github.com/sv-vibe/clearml-yolo/commit/0eacc780be923d170a1543f05f5e92f48c2c3081))


## v0.61.2 (2026-12-23)

### Build System

- Refuse a release that does not raise the version
  ([#323](https://github.com/sv-vibe/clearml-yolo/pull/323),
  [`f58d660`](https://github.com/sv-vibe/clearml-yolo/commit/f58d6600e6791a80d3c80dd058605519c4face2d))

### Performance Improvements

- Skip Hydra's unused group listing in command help (#324)
  ([#329](https://github.com/sv-vibe/clearml-yolo/pull/329),
  [`96d6be1`](https://github.com/sv-vibe/clearml-yolo/commit/96d6be101910f309745023e40723d48b77ba911d))


## v0.61.1 (2026-12-23)

### Bug Fixes

- Drop the install command pin that selects an outdated release
  ([#322](https://github.com/sv-vibe/clearml-yolo/pull/322),
  [`262dda1`](https://github.com/sv-vibe/clearml-yolo/commit/262dda1304b17c560fc313b3cbe7949f396ffc16))

### Documentation

- Add English, Russian and Latvian user guides
  ([#321](https://github.com/sv-vibe/clearml-yolo/pull/321),
  [`8acea3a`](https://github.com/sv-vibe/clearml-yolo/commit/8acea3a4029476d3ee3a627b6358ac9bf376fe01))


## v0.61.0 (2026-12-19)

### Features

- Compare legacy ClearML baselines without stored thresholds
  ([`87630a3`](https://github.com/sv-vibe/clearml-yolo/commit/87630a3826ef994ad41b4750b9a743fc792f153e))


## v0.60.0 (2026-12-19)

### Refactoring

- Adopt report-generator 0.8 and share training count parsing
  ([`ac4e853`](https://github.com/sv-vibe/clearml-yolo/commit/ac4e8536ec0566e90203c881e11d600580164b6a))

- Require prepared evaluation frames and unify detector dispatch
  ([`a0cbb8a`](https://github.com/sv-vibe/clearml-yolo/commit/a0cbb8a05771f606371056f63f3fb433894a2b99))


## v0.59.3 (2026-12-17)

### Bug Fixes

- Validate training and evaluation inputs consistently with cveta2
  ([#313](https://github.com/sv-vibe/clearml-yolo/pull/313),
  [`3caa14a`](https://github.com/sv-vibe/clearml-yolo/commit/3caa14ae29609631ee0fac64a5f0054bf77ec8d8))

- **deps**: Use the published dataset contract and scoring APIs
  ([#313](https://github.com/sv-vibe/clearml-yolo/pull/313),
  [`3caa14a`](https://github.com/sv-vibe/clearml-yolo/commit/3caa14ae29609631ee0fac64a5f0054bf77ec8d8))

### Chores

- Remove obsolete agent worktree ignore ([#313](https://github.com/sv-vibe/clearml-yolo/pull/313),
  [`3caa14a`](https://github.com/sv-vibe/clearml-yolo/commit/3caa14ae29609631ee0fac64a5f0054bf77ec8d8))

### Refactoring

- Reuse validated datasets across training and evaluation
  ([#313](https://github.com/sv-vibe/clearml-yolo/pull/313),
  [`3caa14a`](https://github.com/sv-vibe/clearml-yolo/commit/3caa14ae29609631ee0fac64a5f0054bf77ec8d8))


## v0.1.0 (2026-12-17)

### Build System

- Map the TensorRT distribution to its actual SDK import
  ([#312](https://github.com/sv-vibe/clearml-yolo/pull/312),
  [`931707d`](https://github.com/sv-vibe/clearml-yolo/commit/931707d8d270db81ee013505e197a4d0cbc89c01))

### Documentation

- Explain undefined rates in native FiftyOne reports (#201)
  ([#306](https://github.com/sv-vibe/clearml-yolo/pull/306),
  [`a7477c8`](https://github.com/sv-vibe/clearml-yolo/commit/a7477c847bab415b3c9cd2eacd366cb947ac5225))

- **cache**: Record the first controller cache miss on upgrading to 0.59.0 (#152)
  ([#307](https://github.com/sv-vibe/clearml-yolo/pull/307),
  [`c83f0b4`](https://github.com/sv-vibe/clearml-yolo/commit/c83f0b4cd4d9155a9e30e5da69e7384003dec16d))

### Refactoring

- Isolate replay, detector dispatch and shared evaluation policy
  ([#312](https://github.com/sv-vibe/clearml-yolo/pull/312),
  [`931707d`](https://github.com/sv-vibe/clearml-yolo/commit/931707d8d270db81ee013505e197a4d0cbc89c01))

- Isolate replay, detector dispatch and shared evaluation policy (#311)
  ([#312](https://github.com/sv-vibe/clearml-yolo/pull/312),
  [`931707d`](https://github.com/sv-vibe/clearml-yolo/commit/931707d8d270db81ee013505e197a4d0cbc89c01))

### Testing

- Cover publication and evaluation identity across library versions
  ([#312](https://github.com/sv-vibe/clearml-yolo/pull/312),
  [`931707d`](https://github.com/sv-vibe/clearml-yolo/commit/931707d8d270db81ee013505e197a4d0cbc89c01))


## v0.59.2 (2026-12-12)

### Performance Improvements

- **queue**: Bound committed record scans during status refresh
  ([#310](https://github.com/sv-vibe/clearml-yolo/pull/310),
  [`0fb0719`](https://github.com/sv-vibe/clearml-yolo/commit/0fb0719d48a2da99694b5762be51ffb67f4dda7d))


## v0.59.1 (2026-12-12)

### Bug Fixes

- **batch**: Honor forced measurements on desktop GPUs
  ([#309](https://github.com/sv-vibe/clearml-yolo/pull/309),
  [`f18a3e7`](https://github.com/sv-vibe/clearml-yolo/commit/f18a3e7597ec3864dd80bdba19eb23b58ed58ddf))

### Testing

- **batch**: Use an empty telemetry mapping for missing devices
  ([#309](https://github.com/sv-vibe/clearml-yolo/pull/309),
  [`f18a3e7`](https://github.com/sv-vibe/clearml-yolo/commit/f18a3e7597ec3864dd80bdba19eb23b58ed58ddf))


## v0.59.0 (2026-12-11)

### Bug Fixes

- Integrate queue isolation, command preflight and export compatibility
  ([#304](https://github.com/sv-vibe/clearml-yolo/pull/304),
  [`cad8a7c`](https://github.com/sv-vibe/clearml-yolo/commit/cad8a7c6ed0325bcdcfbe86c5b07c4c676fa630c))

- **cache**: Remove host-specific paths from controller asset identities
  ([#304](https://github.com/sv-vibe/clearml-yolo/pull/304),
  [`cad8a7c`](https://github.com/sv-vibe/clearml-yolo/commit/cad8a7c6ed0325bcdcfbe86c5b07c4c676fa630c))

- **export**: Declare CUDA 13 TensorRT and check it before task creation
  ([#304](https://github.com/sv-vibe/clearml-yolo/pull/304),
  [`cad8a7c`](https://github.com/sv-vibe/clearml-yolo/commit/cad8a7c6ed0325bcdcfbe86c5b07c4c676fa630c))

- **metrics**: Adopt contributor-aware scientific reporting
  ([#305](https://github.com/sv-vibe/clearml-yolo/pull/305),
  [`1b62c9b`](https://github.com/sv-vibe/clearml-yolo/commit/1b62c9b0c34dc41a14d4d9650e0144e262ecb9ca))

- **metrics**: Adopt contributor-aware tracking means from 0.12.3
  ([#305](https://github.com/sv-vibe/clearml-yolo/pull/305),
  [`1b62c9b`](https://github.com/sv-vibe/clearml-yolo/commit/1b62c9b0c34dc41a14d4d9650e0144e262ecb9ca))

- **metrics**: Use released undefined precision in reports
  ([#305](https://github.com/sv-vibe/clearml-yolo/pull/305),
  [`1b62c9b`](https://github.com/sv-vibe/clearml-yolo/commit/1b62c9b0c34dc41a14d4d9650e0144e262ecb9ca))

- **metrics**: Use released undefined precision in reports
  ([#304](https://github.com/sv-vibe/clearml-yolo/pull/304),
  [`cad8a7c`](https://github.com/sv-vibe/clearml-yolo/commit/cad8a7c6ed0325bcdcfbe86c5b07c4c676fa630c))

- **preflight**: Validate direct command inputs before task creation
  ([#304](https://github.com/sv-vibe/clearml-yolo/pull/304),
  [`cad8a7c`](https://github.com/sv-vibe/clearml-yolo/commit/cad8a7c6ed0325bcdcfbe86c5b07c4c676fa630c))

- **queue**: Keep the worker running when one job's private file is unusable
  ([#304](https://github.com/sv-vibe/clearml-yolo/pull/304),
  [`cad8a7c`](https://github.com/sv-vibe/clearml-yolo/commit/cad8a7c6ed0325bcdcfbe86c5b07c4c676fa630c))

- **queue**: Record every cancel as a cancel
  ([#304](https://github.com/sv-vibe/clearml-yolo/pull/304),
  [`cad8a7c`](https://github.com/sv-vibe/clearml-yolo/commit/cad8a7c6ed0325bcdcfbe86c5b07c4c676fa630c))

- **queue**: Require traversal for shared directory modes
  ([#304](https://github.com/sv-vibe/clearml-yolo/pull/304),
  [`cad8a7c`](https://github.com/sv-vibe/clearml-yolo/commit/cad8a7c6ed0325bcdcfbe86c5b07c4c676fa630c))

- **queue**: Resolve physical GPU labels and report absent owner holds
  ([#304](https://github.com/sv-vibe/clearml-yolo/pull/304),
  [`cad8a7c`](https://github.com/sv-vibe/clearml-yolo/commit/cad8a7c6ed0325bcdcfbe86c5b07c4c676fa630c))

- **queue**: Validate submitted train settings in the CY preflight
  ([#304](https://github.com/sv-vibe/clearml-yolo/pull/304),
  [`cad8a7c`](https://github.com/sv-vibe/clearml-yolo/commit/cad8a7c6ed0325bcdcfbe86c5b07c4c676fa630c))

### Build System

- Retain the metrics version validated for scientific replay
  ([#304](https://github.com/sv-vibe/clearml-yolo/pull/304),
  [`cad8a7c`](https://github.com/sv-vibe/clearml-yolo/commit/cad8a7c6ed0325bcdcfbe86c5b07c4c676fa630c))

### Code Style

- **queue**: Normalize imports in the worker command
  ([#304](https://github.com/sv-vibe/clearml-yolo/pull/304),
  [`cad8a7c`](https://github.com/sv-vibe/clearml-yolo/commit/cad8a7c6ed0325bcdcfbe86c5b07c4c676fa630c))

### Documentation

- **preflight**: Describe the rejection of inactive YOLO settings
  ([#304](https://github.com/sv-vibe/clearml-yolo/pull/304),
  [`cad8a7c`](https://github.com/sv-vibe/clearml-yolo/commit/cad8a7c6ed0325bcdcfbe86c5b07c4c676fa630c))

### Features

- **queue**: Check the host binding and directory modes in config
  ([#304](https://github.com/sv-vibe/clearml-yolo/pull/304),
  [`cad8a7c`](https://github.com/sv-vibe/clearml-yolo/commit/cad8a7c6ed0325bcdcfbe86c5b07c4c676fa630c))

### Refactoring

- Enforce architecture and configuration behavior directly
  ([#300](https://github.com/sv-vibe/clearml-yolo/pull/300),
  [`d468a72`](https://github.com/sv-vibe/clearml-yolo/commit/d468a72d55be52c9ab69c0fb4c4f476df8084f08))

- Enforce static queue imports in import-linter
  ([#300](https://github.com/sv-vibe/clearml-yolo/pull/300),
  [`d468a72`](https://github.com/sv-vibe/clearml-yolo/commit/d468a72d55be52c9ab69c0fb4c4f476df8084f08))

- Keep executable architecture and Hydra checks (#285)
  ([#300](https://github.com/sv-vibe/clearml-yolo/pull/300),
  [`d468a72`](https://github.com/sv-vibe/clearml-yolo/commit/d468a72d55be52c9ab69c0fb4c4f476df8084f08))

- Keep Hydra defaults visible at declaration sites
  ([#300](https://github.com/sv-vibe/clearml-yolo/pull/300),
  [`d468a72`](https://github.com/sv-vibe/clearml-yolo/commit/d468a72d55be52c9ab69c0fb4c4f476df8084f08))

### Testing

- Discover standalone imports from actual pytest module roots
  ([#300](https://github.com/sv-vibe/clearml-yolo/pull/300),
  [`d468a72`](https://github.com/sv-vibe/clearml-yolo/commit/d468a72d55be52c9ab69c0fb4c4f476df8084f08))

- Resolve external targets in generated Hydra commands
  ([#300](https://github.com/sv-vibe/clearml-yolo/pull/300),
  [`d468a72`](https://github.com/sv-vibe/clearml-yolo/commit/d468a72d55be52c9ab69c0fb4c4f476df8084f08))

- **metrics**: Compare the two undefined rate cells as a numeric matrix
  ([#305](https://github.com/sv-vibe/clearml-yolo/pull/305),
  [`1b62c9b`](https://github.com/sv-vibe/clearml-yolo/commit/1b62c9b0c34dc41a14d4d9650e0144e262ecb9ca))

- **metrics**: Verify undefined rates and contributor-aware scientific reports
  ([#305](https://github.com/sv-vibe/clearml-yolo/pull/305),
  [`1b62c9b`](https://github.com/sv-vibe/clearml-yolo/commit/1b62c9b0c34dc41a14d4d9650e0144e262ecb9ca))

- **preflight**: Assert the direct pipeline mode before task creation
  ([#304](https://github.com/sv-vibe/clearml-yolo/pull/304),
  [`cad8a7c`](https://github.com/sv-vibe/clearml-yolo/commit/cad8a7c6ed0325bcdcfbe86c5b07c4c676fa630c))

- **queue**: Pin when a launch record keeps a job
  ([#304](https://github.com/sv-vibe/clearml-yolo/pull/304),
  [`cad8a7c`](https://github.com/sv-vibe/clearml-yolo/commit/cad8a7c6ed0325bcdcfbe86c5b07c4c676fa630c))


## v0.58.4 (2026-12-11)

### Bug Fixes

- **identity**: Bind profiles and queue snapshots to installed version
  ([#299](https://github.com/sv-vibe/clearml-yolo/pull/299),
  [`36b08b0`](https://github.com/sv-vibe/clearml-yolo/commit/36b08b0f876a6dc31553eb9aa119f58fc927d5fb))

- **queue**: Identify saved profiles by installed package version (#284)
  ([#299](https://github.com/sv-vibe/clearml-yolo/pull/299),
  [`36b08b0`](https://github.com/sv-vibe/clearml-yolo/commit/36b08b0f876a6dc31553eb9aa119f58fc927d5fb))

### Testing

- **identity**: Compare versions against a stable package environment
  ([#299](https://github.com/sv-vibe/clearml-yolo/pull/299),
  [`36b08b0`](https://github.com/sv-vibe/clearml-yolo/commit/36b08b0f876a6dc31553eb9aa119f58fc927d5fb))


## v0.58.3 (2026-12-11)

### Performance Improvements

- Avoid repeated input digests in prediction and conversion
  ([#298](https://github.com/sv-vibe/clearml-yolo/pull/298),
  [`0c62730`](https://github.com/sv-vibe/clearml-yolo/commit/0c6273005052032f18e72967f303aa49485dd0c2))

- Remove redundant file scans in prediction, conversion and export (#283)
  ([#298](https://github.com/sv-vibe/clearml-yolo/pull/298),
  [`0c62730`](https://github.com/sv-vibe/clearml-yolo/commit/0c6273005052032f18e72967f303aa49485dd0c2))

### Testing

- Use public digest helper for conversion read counts
  ([#298](https://github.com/sv-vibe/clearml-yolo/pull/298),
  [`0c62730`](https://github.com/sv-vibe/clearml-yolo/commit/0c6273005052032f18e72967f303aa49485dd0c2))


## v0.58.2 (2026-12-11)

### Performance Improvements

- Carry verified weight identities through asset preparation
  ([#297](https://github.com/sv-vibe/clearml-yolo/pull/297),
  [`23ed6bd`](https://github.com/sv-vibe/clearml-yolo/commit/23ed6bd0de41b5cc4a8518c5b2e84b5d7292fbe4))

- Reuse manifest verification while restoring training assets (#282)
  ([#297](https://github.com/sv-vibe/clearml-yolo/pull/297),
  [`23ed6bd`](https://github.com/sv-vibe/clearml-yolo/commit/23ed6bd0de41b5cc4a8518c5b2e84b5d7292fbe4))

### Testing

- Exercise corrupt release data at download ingress
  ([#297](https://github.com/sv-vibe/clearml-yolo/pull/297),
  [`23ed6bd`](https://github.com/sv-vibe/clearml-yolo/commit/23ed6bd0de41b5cc4a8518c5b2e84b5d7292fbe4))

- Measure native cache promotion and preserve concurrent model discovery
  ([#297](https://github.com/sv-vibe/clearml-yolo/pull/297),
  [`23ed6bd`](https://github.com/sv-vibe/clearml-yolo/commit/23ed6bd0de41b5cc4a8518c5b2e84b5d7292fbe4))

- Observe digest and extraction at their ingress boundaries
  ([#297](https://github.com/sv-vibe/clearml-yolo/pull/297),
  [`23ed6bd`](https://github.com/sv-vibe/clearml-yolo/commit/23ed6bd0de41b5cc4a8518c5b2e84b5d7292fbe4))

- Use public file digest helper in cache read counters
  ([#297](https://github.com/sv-vibe/clearml-yolo/pull/297),
  [`23ed6bd`](https://github.com/sv-vibe/clearml-yolo/commit/23ed6bd0de41b5cc4a8518c5b2e84b5d7292fbe4))


## v0.58.1 (2026-12-11)

### Performance Improvements

- Reuse the prediction CSV digest within its writing invocation (#281)
  ([#296](https://github.com/sv-vibe/clearml-yolo/pull/296),
  [`6f0be66`](https://github.com/sv-vibe/clearml-yolo/commit/6f0be66e9bf1f50202044ee9974baa5baef4d155))

- Reuse the training checkpoint digest during publication (#279)
  ([#294](https://github.com/sv-vibe/clearml-yolo/pull/294),
  [`240cff8`](https://github.com/sv-vibe/clearml-yolo/commit/240cff89f7b19feba9282dc7f486a710e115fe4a))

- **checkpoint**: Reuse verified local digest during training publication
  ([#294](https://github.com/sv-vibe/clearml-yolo/pull/294),
  [`240cff8`](https://github.com/sv-vibe/clearml-yolo/commit/240cff89f7b19feba9282dc7f486a710e115fe4a))

- **provenance**: Carry the final CSV digest across one invocation
  ([#296](https://github.com/sv-vibe/clearml-yolo/pull/296),
  [`6f0be66`](https://github.com/sv-vibe/clearml-yolo/commit/6f0be66e9bf1f50202044ee9974baa5baef4d155))

- **provenance**: Verify prediction CSV once per consuming operation
  ([#296](https://github.com/sv-vibe/clearml-yolo/pull/296),
  [`6f0be66`](https://github.com/sv-vibe/clearml-yolo/commit/6f0be66e9bf1f50202044ee9974baa5baef4d155))

- **publication**: Validate remote bytes when a consumer fetches them (#280)
  ([#294](https://github.com/sv-vibe/clearml-yolo/pull/294),
  [`240cff8`](https://github.com/sv-vibe/clearml-yolo/commit/240cff89f7b19feba9282dc7f486a710e115fe4a))


## v0.58.0 (2026-12-11)

### Bug Fixes

- Reject inert configuration keys and validate YOLO optimizers before task creation
  ([#303](https://github.com/sv-vibe/clearml-yolo/pull/303),
  [`422b427`](https://github.com/sv-vibe/clearml-yolo/commit/422b4278914da9e683f56711d5fb3746ad4f096f))

- Remove inert configuration keys and check the optimizer name before the task
  ([#303](https://github.com/sv-vibe/clearml-yolo/pull/303),
  [`422b427`](https://github.com/sv-vibe/clearml-yolo/commit/422b4278914da9e683f56711d5fb3746ad4f096f))

- **batch**: Retain entry and capacity failure types in coverage selection
  ([#303](https://github.com/sv-vibe/clearml-yolo/pull/303),
  [`422b427`](https://github.com/sv-vibe/clearml-yolo/commit/422b4278914da9e683f56711d5fb3746ad4f096f))

### Testing

- Cover the compare evaluation alias and drop the removed key from the DDP harness
  ([#303](https://github.com/sv-vibe/clearml-yolo/pull/303),
  [`422b427`](https://github.com/sv-vibe/clearml-yolo/commit/422b4278914da9e683f56711d5fb3746ad4f096f))


## v0.57.5 (2026-12-11)

### Bug Fixes

- **hooks**: Exercise changed data and config outside Python coverage
  ([#293](https://github.com/sv-vibe/clearml-yolo/pull/293),
  [`f53aefd`](https://github.com/sv-vibe/clearml-yolo/commit/f53aefdb224de80ed42e6e96734e1363c838fad8))

### Build System

- Replace routed quality checks with scoped prek hooks (#277)
  ([#293](https://github.com/sv-vibe/clearml-yolo/pull/293),
  [`f53aefd`](https://github.com/sv-vibe/clearml-yolo/commit/f53aefdb224de80ed42e6e96734e1363c838fad8))

- Replace routed quality gates with scoped prek hooks
  ([#293](https://github.com/sv-vibe/clearml-yolo/pull/293),
  [`f53aefd`](https://github.com/sv-vibe/clearml-yolo/commit/f53aefdb224de80ed42e6e96734e1363c838fad8))


## v0.57.4 (2026-12-11)

### Bug Fixes

- **batch**: Retain entry and capacity failure types in coverage selection
  ([#302](https://github.com/sv-vibe/clearml-yolo/pull/302),
  [`680b163`](https://github.com/sv-vibe/clearml-yolo/commit/680b163ab840c204537c5af616498603e52c1fb8))


## v0.57.3 (2026-12-11)

### Bug Fixes

- **report**: Check destination containment before inspecting dashboards
  ([#301](https://github.com/sv-vibe/clearml-yolo/pull/301),
  [`958da02`](https://github.com/sv-vibe/clearml-yolo/commit/958da0204bd046bfac814eade9b504fc8ee34d35))

- **report**: Delegate empty dashboard validation to the reader
  ([#301](https://github.com/sv-vibe/clearml-yolo/pull/301),
  [`958da02`](https://github.com/sv-vibe/clearml-yolo/commit/958da0204bd046bfac814eade9b504fc8ee34d35))

- **report**: Distinguish a counted class from legacy summary rows
  ([#301](https://github.com/sv-vibe/clearml-yolo/pull/301),
  [`958da02`](https://github.com/sv-vibe/clearml-yolo/commit/958da0204bd046bfac814eade9b504fc8ee34d35))

- **report**: Distinguish reserved class labels from historical average rows (#289)
  ([#301](https://github.com/sv-vibe/clearml-yolo/pull/301),
  [`958da02`](https://github.com/sv-vibe/clearml-yolo/commit/958da0204bd046bfac814eade9b504fc8ee34d35))

- **report**: Reject reserved labels in structured and historical class rows
  ([#301](https://github.com/sv-vibe/clearml-yolo/pull/301),
  [`958da02`](https://github.com/sv-vibe/clearml-yolo/commit/958da0204bd046bfac814eade9b504fc8ee34d35))


## v0.57.2 (2026-12-11)

### Bug Fixes

- **batch**: Report capacity per image size and explain unavailable GPUs
  ([#292](https://github.com/sv-vibe/clearml-yolo/pull/292),
  [`1a3a5e5`](https://github.com/sv-vibe/clearml-yolo/commit/1a3a5e573ab0c0ca74565f3c5dc94c85c9d8f52f))

- **batch**: Report coverage per size and explain unavailable GPUs
  ([#292](https://github.com/sv-vibe/clearml-yolo/pull/292),
  [`1a3a5e5`](https://github.com/sv-vibe/clearml-yolo/commit/1a3a5e573ab0c0ca74565f3c5dc94c85c9d8f52f))

- **evaluation**: Reject reserved report labels and isolate Hydra help tests
  ([#291](https://github.com/sv-vibe/clearml-yolo/pull/291),
  [`67137f1`](https://github.com/sv-vibe/clearml-yolo/commit/67137f18cee8822ae1d4b4d97304cddb9909a4e5))

### Documentation

- **batch**: Describe background utilization on desktop and WSL GPUs
  ([#292](https://github.com/sv-vibe/clearml-yolo/pull/292),
  [`1a3a5e5`](https://github.com/sv-vibe/clearml-yolo/commit/1a3a5e573ab0c0ca74565f3c5dc94c85c9d8f52f))

### Testing

- **batch**: Use measured capacity in the size-filter regression
  ([#292](https://github.com/sv-vibe/clearml-yolo/pull/292),
  [`1a3a5e5`](https://github.com/sv-vibe/clearml-yolo/commit/1a3a5e573ab0c0ca74565f3c5dc94c85c9d8f52f))


## v0.57.1 (2026-12-11)

### Bug Fixes

- Record a YOLO probe trial that hit the assigner OOM fallback as oom
  ([#276](https://github.com/sv-vibe/clearml-yolo/pull/276),
  [`27c9fbe`](https://github.com/sv-vibe/clearml-yolo/commit/27c9fbe41d7412028ad97841da37a8d6f80663d4))

- Record a YOLO probe trial that hit the assigner OOM fallback as oom (#200)
  ([#276](https://github.com/sv-vibe/clearml-yolo/pull/276),
  [`27c9fbe`](https://github.com/sv-vibe/clearml-yolo/commit/27c9fbe41d7412028ad97841da37a8d6f80663d4))

### Build System

- **lint**: Enforce runtime-evaluated annotations in product code
  ([#287](https://github.com/sv-vibe/clearml-yolo/pull/287),
  [`be327fb`](https://github.com/sv-vibe/clearml-yolo/commit/be327fbc5aa2fc271c87c89bcd88fbad5e305cd6))

- **lint**: Enforce runtime-evaluated annotations in product code (#286)
  ([#287](https://github.com/sv-vibe/clearml-yolo/pull/287),
  [`be327fb`](https://github.com/sv-vibe/clearml-yolo/commit/be327fbc5aa2fc271c87c89bcd88fbad5e305cd6))

### Documentation

- Record current feature decisions and supersede earlier plans
  ([#290](https://github.com/sv-vibe/clearml-yolo/pull/290),
  [`e44267b`](https://github.com/sv-vibe/clearml-yolo/commit/e44267b1e6b611bf378a404ebbe1f06e614f6ad9))

- Remove verified duplicate and obsolete agent guidance
  ([#287](https://github.com/sv-vibe/clearml-yolo/pull/287),
  [`be327fb`](https://github.com/sv-vibe/clearml-yolo/commit/be327fbc5aa2fc271c87c89bcd88fbad5e305cd6))

### Testing

- Pin the assigner guard messages and argument passing
  ([#276](https://github.com/sv-vibe/clearml-yolo/pull/276),
  [`27c9fbe`](https://github.com/sv-vibe/clearml-yolo/commit/27c9fbe41d7412028ad97841da37a8d6f80663d4))


## v0.57.0 (2026-12-09)

### Documentation

- Describe the bundled documentation, cy-docs and the AGENTS.md pointer
  ([#275](https://github.com/sv-vibe/clearml-yolo/pull/275),
  [`bef4102`](https://github.com/sv-vibe/clearml-yolo/commit/bef4102bc6b43a798d88cc8fc552176a13c14d6f))

- Name the first version with cy-docs in the manual examples
  ([#275](https://github.com/sv-vibe/clearml-yolo/pull/275),
  [`bef4102`](https://github.com/sv-vibe/clearml-yolo/commit/bef4102bc6b43a798d88cc8fc552176a13c14d6f))

- Split maintainer notes out of DOCS.md ([#275](https://github.com/sv-vibe/clearml-yolo/pull/275),
  [`bef4102`](https://github.com/sv-vibe/clearml-yolo/commit/bef4102bc6b43a798d88cc8fc552176a13c14d6f))

### Features

- Ship the documentation in the wheel and name it in command help
  ([#275](https://github.com/sv-vibe/clearml-yolo/pull/275),
  [`bef4102`](https://github.com/sv-vibe/clearml-yolo/commit/bef4102bc6b43a798d88cc8fc552176a13c14d6f))


## v0.56.0 (2026-12-09)

### Bug Fixes

- **clearml**: Read the names-generator word lists without importing the package
  ([#273](https://github.com/sv-vibe/clearml-yolo/pull/273),
  [`901ffb2`](https://github.com/sv-vibe/clearml-yolo/commit/901ffb29c88edef5630fc5cb9c3dd67ca77fc24c))

- **clearml**: Wrap every word-list loading failure in the naming error
  ([#273](https://github.com/sv-vibe/clearml-yolo/pull/273),
  [`901ffb2`](https://github.com/sv-vibe/clearml-yolo/commit/901ffb29c88edef5630fc5cb9c3dd67ca77fc24c))

### Features

- **clearml**: Draw display-name suffixes from names-generator
  ([#273](https://github.com/sv-vibe/clearml-yolo/pull/273),
  [`901ffb2`](https://github.com/sv-vibe/clearml-yolo/commit/901ffb29c88edef5630fc5cb9c3dd67ca77fc24c))

- **clearml**: Draw display-name suffixes from names-generator (#272)
  ([#273](https://github.com/sv-vibe/clearml-yolo/pull/273),
  [`901ffb2`](https://github.com/sv-vibe/clearml-yolo/commit/901ffb29c88edef5630fc5cb9c3dd67ca77fc24c))


## v0.55.1 (2026-12-09)

### Bug Fixes

- **clearml**: Grow the display-name word lists to 64 words each
  ([#271](https://github.com/sv-vibe/clearml-yolo/pull/271),
  [`8280cfa`](https://github.com/sv-vibe/clearml-yolo/commit/8280cfa8ab84572f96de99845d5706565f0b861e))

- **clearml**: Grow the display-name word lists to 64 words each (#257)
  ([#271](https://github.com/sv-vibe/clearml-yolo/pull/271),
  [`8280cfa`](https://github.com/sv-vibe/clearml-yolo/commit/8280cfa8ab84572f96de99845d5706565f0b861e))

### Chores

- Mark scripts/mutation.py executable to match its shebang
  ([#271](https://github.com/sv-vibe/clearml-yolo/pull/271),
  [`8280cfa`](https://github.com/sv-vibe/clearml-yolo/commit/8280cfa8ab84572f96de99845d5706565f0b861e))

- **deps**: Bump the actions group with 2 updates
  ([#265](https://github.com/sv-vibe/clearml-yolo/pull/265),
  [`dacdd38`](https://github.com/sv-vibe/clearml-yolo/commit/dacdd3892d1d8304a08c0127472e6c05aaa140e0))

- **deps**: Update uv-build requirement ([#267](https://github.com/sv-vibe/clearml-yolo/pull/267),
  [`8d0865d`](https://github.com/sv-vibe/clearml-yolo/commit/8d0865d1f07ee4d7c4f56ec811041ce65d479f52))


## v0.55.0 (2026-12-07)

### Chores

- **deps**: Resolve detection-dataset-contract from PyPI and retire the wheelhouse
  ([#268](https://github.com/sv-vibe/clearml-yolo/pull/268),
  [`2728d00`](https://github.com/sv-vibe/clearml-yolo/commit/2728d00a72324d15f66ab64af3acf19a6e1bb891))

### Continuous Integration

- Keep only the release workflow and add dependabot
  ([#264](https://github.com/sv-vibe/clearml-yolo/pull/264),
  [`035bca8`](https://github.com/sv-vibe/clearml-yolo/commit/035bca8893d038f35a4561980982ee85e08ba63b))

- Upload each release to PyPI from its tag
  ([#270](https://github.com/sv-vibe/clearml-yolo/pull/270),
  [`ca63069`](https://github.com/sv-vibe/clearml-yolo/commit/ca63069a8b034365774cbcc9105beeeb8eff7c42))

### Documentation

- Describe PyPI installation and the release upload
  ([#270](https://github.com/sv-vibe/clearml-yolo/pull/270),
  [`ca63069`](https://github.com/sv-vibe/clearml-yolo/commit/ca63069a8b034365774cbcc9105beeeb8eff7c42))

- Drop the removed installed-wheel CI job ([#266](https://github.com/sv-vibe/clearml-yolo/pull/266),
  [`0c8c5b1`](https://github.com/sv-vibe/clearml-yolo/commit/0c8c5b18b47fcdc0a702e61dd09fe455fe5eb0de))

### Features

- Publish as cy-training-pipelines with every dependency from PyPI
  ([#270](https://github.com/sv-vibe/clearml-yolo/pull/270),
  [`ca63069`](https://github.com/sv-vibe/clearml-yolo/commit/ca63069a8b034365774cbcc9105beeeb8eff7c42))

- Publish releases to PyPI as cy-training-pipelines
  ([#270](https://github.com/sv-vibe/clearml-yolo/pull/270),
  [`ca63069`](https://github.com/sv-vibe/clearml-yolo/commit/ca63069a8b034365774cbcc9105beeeb8eff7c42))

### Testing

- Look up the installed distribution as cy-training-pipelines
  ([#270](https://github.com/sv-vibe/clearml-yolo/pull/270),
  [`ca63069`](https://github.com/sv-vibe/clearml-yolo/commit/ca63069a8b034365774cbcc9105beeeb8eff7c42))

- Pin the recorded package version to the cy-training-pipelines distribution
  ([#270](https://github.com/sv-vibe/clearml-yolo/pull/270),
  [`ca63069`](https://github.com/sv-vibe/clearml-yolo/commit/ca63069a8b034365774cbcc9105beeeb8eff7c42))


## v0.54.1 (2026-12-04)

### Bug Fixes

- **assets**: Fetch pinned weight archives from sv-vibe/clearml-yolo
  ([`8870e74`](https://github.com/sv-vibe/clearml-yolo/commit/8870e745facc104a112a9f461f99e510f74b2783))

### Build System

- Point dependency pins, CI and docs at the sv-vibe organization
  ([`877d3e9`](https://github.com/sv-vibe/clearml-yolo/commit/877d3e92063ccd6dcc06b1705759f4fc323ff670))


## v0.54.0 (2026-12-03)

### Build System

- **deps**: Allow ruff 0.17 to share an environment with report-generator
  ([`c4b72bd`](https://github.com/sv-vibe/clearml-yolo/commit/c4b72bdec29e654db001d961cf38bc5ade3b6c49))

- **deps**: Upgrade digital-metrics to v0.11.0
  ([`74b6ae1`](https://github.com/sv-vibe/clearml-yolo/commit/74b6ae1808115d8c5f6cd39faa7229c02b0e9615))

### Continuous Integration

- Trigger releases on push to master
  ([`73e8d4f`](https://github.com/sv-vibe/clearml-yolo/commit/73e8d4fb6093fceec0a2ac6e2e33023a5c07efdc))

### Documentation

- Correct the partition_counts boundary-cast comment
  ([#254](https://github.com/sv-vibe/clearml-yolo/pull/254),
  [`a467917`](https://github.com/sv-vibe/clearml-yolo/commit/a467917a1df9e9667d8afd122ba9796b47c212fc))

### Features

- Use report-generator's shipped type information
  ([#254](https://github.com/sv-vibe/clearml-yolo/pull/254),
  [`a467917`](https://github.com/sv-vibe/clearml-yolo/commit/a467917a1df9e9667d8afd122ba9796b47c212fc))

### Refactoring

- Use report-generator's shipped type information
  ([#254](https://github.com/sv-vibe/clearml-yolo/pull/254),
  [`a467917`](https://github.com/sv-vibe/clearml-yolo/commit/a467917a1df9e9667d8afd122ba9796b47c212fc))


## v0.53.6 (2026-12-02)

### Bug Fixes

- Complete annotated report pairs before local publication and upload
  ([#224](https://github.com/sv-vibe/clearml-yolo/pull/224),
  [`8fb9e8a`](https://github.com/sv-vibe/clearml-yolo/commit/8fb9e8a2c79fcae8b8f8f481cdf3d786f8b0b689))

- Preserve excluded rows from structured report callers
  ([#224](https://github.com/sv-vibe/clearml-yolo/pull/224),
  [`8fb9e8a`](https://github.com/sv-vibe/clearml-yolo/commit/8fb9e8a2c79fcae8b8f8f481cdf3d786f8b0b689))

- Preserve historical report count annotation and CY issue types
  ([#224](https://github.com/sv-vibe/clearml-yolo/pull/224),
  [`8fb9e8a`](https://github.com/sv-vibe/clearml-yolo/commit/8fb9e8a2c79fcae8b8f8f481cdf3d786f8b0b689))

- Preserve text labels in CY training count issues
  ([#224](https://github.com/sv-vibe/clearml-yolo/pull/224),
  [`8fb9e8a`](https://github.com/sv-vibe/clearml-yolo/commit/8fb9e8a2c79fcae8b8f8f481cdf3d786f8b0b689))

- Preserve the workflow dependency constructor for report staging
  ([#224](https://github.com/sv-vibe/clearml-yolo/pull/224),
  [`8fb9e8a`](https://github.com/sv-vibe/clearml-yolo/commit/8fb9e8a2c79fcae8b8f8f481cdf3d786f8b0b689))

### Documentation

- Match the released report input diagnostic
  ([#224](https://github.com/sv-vibe/clearml-yolo/pull/224),
  [`8fb9e8a`](https://github.com/sv-vibe/clearml-yolo/commit/8fb9e8a2c79fcae8b8f8f481cdf3d786f8b0b689))

### Refactoring

- Adopt released report-generator v0.5.0 ([#224](https://github.com/sv-vibe/clearml-yolo/pull/224),
  [`8fb9e8a`](https://github.com/sv-vibe/clearml-yolo/commit/8fb9e8a2c79fcae8b8f8f481cdf3d786f8b0b689))

- Render evaluation reports with report-generator v0.4.0
  ([#224](https://github.com/sv-vibe/clearml-yolo/pull/224),
  [`8fb9e8a`](https://github.com/sv-vibe/clearml-yolo/commit/8fb9e8a2c79fcae8b8f8f481cdf3d786f8b0b689))

- Render evaluation reports with report-generator v0.5.0
  ([#224](https://github.com/sv-vibe/clearml-yolo/pull/224),
  [`8fb9e8a`](https://github.com/sv-vibe/clearml-yolo/commit/8fb9e8a2c79fcae8b8f8f481cdf3d786f8b0b689))

### Testing

- Exercise configured reports and historical adapter inputs
  ([#224](https://github.com/sv-vibe/clearml-yolo/pull/224),
  [`8fb9e8a`](https://github.com/sv-vibe/clearml-yolo/commit/8fb9e8a2c79fcae8b8f8f481cdf3d786f8b0b689))


## v0.53.5 (2026-12-02)

### Bug Fixes

- **metrics**: Validate workflow confidence after float32 conversion
  ([#225](https://github.com/sv-vibe/clearml-yolo/pull/225),
  [`5d74773`](https://github.com/sv-vibe/clearml-yolo/commit/5d74773b90089fe2d3d6e2304c84e0092a7e5d32))

### Refactoring

- Adopt digital-metrics evaluation and comparison protocols
  ([#225](https://github.com/sv-vibe/clearml-yolo/pull/225),
  [`5d74773`](https://github.com/sv-vibe/clearml-yolo/commit/5d74773b90089fe2d3d6e2304c84e0092a7e5d32))

- Delegate evaluation protocols on the float32 scoring baseline
  ([#225](https://github.com/sv-vibe/clearml-yolo/pull/225),
  [`5d74773`](https://github.com/sv-vibe/clearml-yolo/commit/5d74773b90089fe2d3d6e2304c84e0092a7e5d32))

- Use released float32 prediction scoring from digital-metrics
  ([#225](https://github.com/sv-vibe/clearml-yolo/pull/225),
  [`5d74773`](https://github.com/sv-vibe/clearml-yolo/commit/5d74773b90089fe2d3d6e2304c84e0092a7e5d32))


## v0.53.4 (2026-12-02)

### Bug Fixes

- Narrow optional NMS score input for strict typing
  ([#250](https://github.com/sv-vibe/clearml-yolo/pull/250),
  [`0b28748`](https://github.com/sv-vibe/clearml-yolo/commit/0b2874836aa3367637d8195d21b2a609e322ea55))

- Preserve exact stable NMS order within each image
  ([#250](https://github.com/sv-vibe/clearml-yolo/pull/250),
  [`0b28748`](https://github.com/sv-vibe/clearml-yolo/commit/0b2874836aa3367637d8195d21b2a609e322ea55))

- Preserve highest unsigned confidence during detection NMS
  ([#250](https://github.com/sv-vibe/clearml-yolo/pull/250),
  [`0b28748`](https://github.com/sv-vibe/clearml-yolo/commit/0b2874836aa3367637d8195d21b2a609e322ea55))

- Preserve mixed NumPy precision within unsigned NMS populations
  ([#250](https://github.com/sv-vibe/clearml-yolo/pull/250),
  [`0b28748`](https://github.com/sv-vibe/clearml-yolo/commit/0b2874836aa3367637d8195d21b2a609e322ea55))

- Preserve symbolic comparisons for tiny NMS confidence
  ([#250](https://github.com/sv-vibe/clearml-yolo/pull/250),
  [`0b28748`](https://github.com/sv-vibe/clearml-yolo/commit/0b2874836aa3367637d8195d21b2a609e322ea55))

- Preserve unsigned NMS order for wrapped score values
  ([#250](https://github.com/sv-vibe/clearml-yolo/pull/250),
  [`0b28748`](https://github.com/sv-vibe/clearml-yolo/commit/0b2874836aa3367637d8195d21b2a609e322ea55))

- Rank boxed unsigned NMS keys before decimal negation
  ([#250](https://github.com/sv-vibe/clearml-yolo/pull/250),
  [`0b28748`](https://github.com/sv-vibe/clearml-yolo/commit/0b2874836aa3367637d8195d21b2a609e322ea55))

- **evaluation**: Reject record-valued confidences
  ([#250](https://github.com/sv-vibe/clearml-yolo/pull/250),
  [`0b28748`](https://github.com/sv-vibe/clearml-yolo/commit/0b2874836aa3367637d8195d21b2a609e322ea55))

- **evaluation**: Validate evidence scores before float32 conversion
  ([#250](https://github.com/sv-vibe/clearml-yolo/pull/250),
  [`0b28748`](https://github.com/sv-vibe/clearml-yolo/commit/0b2874836aa3367637d8195d21b2a609e322ea55))

- **metrics**: Cancel symbolic terms before comparing NMS scores
  ([#250](https://github.com/sv-vibe/clearml-yolo/pull/250),
  [`0b28748`](https://github.com/sv-vibe/clearml-yolo/commit/0b2874836aa3367637d8195d21b2a609e322ea55))

- **metrics**: Cast prediction confidence to float32 before evaluation
  ([#250](https://github.com/sv-vibe/clearml-yolo/pull/250),
  [`0b28748`](https://github.com/sv-vibe/clearml-yolo/commit/0b2874836aa3367637d8195d21b2a609e322ea55))

- **metrics**: Evaluate prediction confidence as NumPy float32
  ([#250](https://github.com/sv-vibe/clearml-yolo/pull/250),
  [`0b28748`](https://github.com/sv-vibe/clearml-yolo/commit/0b2874836aa3367637d8195d21b2a609e322ea55))

- **metrics**: Preserve configured cutoff precision in preprocessing
  ([#250](https://github.com/sv-vibe/clearml-yolo/pull/250),
  [`0b28748`](https://github.com/sv-vibe/clearml-yolo/commit/0b2874836aa3367637d8195d21b2a609e322ea55))

- **metrics**: Preserve exact operands and compact powers in NMS keys
  ([#250](https://github.com/sv-vibe/clearml-yolo/pull/250),
  [`0b28748`](https://github.com/sv-vibe/clearml-yolo/commit/0b2874836aa3367637d8195d21b2a609e322ea55))

- **metrics**: Preserve stored precision against symbolic NMS peers
  ([#250](https://github.com/sv-vibe/clearml-yolo/pull/250),
  [`0b28748`](https://github.com/sv-vibe/clearml-yolo/commit/0b2874836aa3367637d8195d21b2a609e322ea55))

- **metrics**: Preserve symbolic NMS ordering for nested signs
  ([#250](https://github.com/sv-vibe/clearml-yolo/pull/250),
  [`0b28748`](https://github.com/sv-vibe/clearml-yolo/commit/0b2874836aa3367637d8195d21b2a609e322ea55))

- **metrics**: Simplify nested sums in symbolic NMS keys
  ([#250](https://github.com/sv-vibe/clearml-yolo/pull/250),
  [`0b28748`](https://github.com/sv-vibe/clearml-yolo/commit/0b2874836aa3367637d8195d21b2a609e322ea55))

- **metrics**: Validate observed confidence values before conversion
  ([#250](https://github.com/sv-vibe/clearml-yolo/pull/250),
  [`0b28748`](https://github.com/sv-vibe/clearml-yolo/commit/0b2874836aa3367637d8195d21b2a609e322ea55))

### Refactoring

- **metrics**: Let NumPy convert every score column
  ([#250](https://github.com/sv-vibe/clearml-yolo/pull/250),
  [`0b28748`](https://github.com/sv-vibe/clearml-yolo/commit/0b2874836aa3367637d8195d21b2a609e322ea55))

### Testing

- **metrics**: Verify outputs against float32 reference scores
  ([#250](https://github.com/sv-vibe/clearml-yolo/pull/250),
  [`0b28748`](https://github.com/sv-vibe/clearml-yolo/commit/0b2874836aa3367637d8195d21b2a609e322ea55))


## v0.53.3 (2026-12-02)

### Bug Fixes

- Rank numeric confidence strings by value during evaluation
  ([#229](https://github.com/sv-vibe/clearml-yolo/pull/229),
  [`c728154`](https://github.com/sv-vibe/clearml-yolo/commit/c728154f72121634ee0a3ffb8d5e1614d853ce47))

- Retain exact numeric objects during confidence normalization
  ([#229](https://github.com/sv-vibe/clearml-yolo/pull/229),
  [`c728154`](https://github.com/sv-vibe/clearml-yolo/commit/c728154f72121634ee0a3ffb8d5e1614d853ce47))


## v0.53.2 (2026-12-02)

### Bug Fixes

- Preserve lexical confusion-matrix axes in evaluation workbooks
  ([#228](https://github.com/sv-vibe/clearml-yolo/pull/228),
  [`721dc2c`](https://github.com/sv-vibe/clearml-yolo/commit/721dc2c9a58eb967571bd48eec695f898d981412))

### Chores

- Align lint exceptions with their supported tooling
  ([#223](https://github.com/sv-vibe/clearml-yolo/pull/223),
  [`a01c1f3`](https://github.com/sv-vibe/clearml-yolo/commit/a01c1f3091d1cfb4e65fc6ba635b3ac6a2aaef32))

- Narrow static analysis suppressions to their owners
  ([#223](https://github.com/sv-vibe/clearml-yolo/pull/223),
  [`a01c1f3`](https://github.com/sv-vibe/clearml-yolo/commit/a01c1f3091d1cfb4e65fc6ba635b3ac6a2aaef32))

### Code Style

- Restore formatting for mutation diagnostics and git arguments
  ([#223](https://github.com/sv-vibe/clearml-yolo/pull/223),
  [`a01c1f3`](https://github.com/sv-vibe/clearml-yolo/commit/a01c1f3091d1cfb4e65fc6ba635b3ac6a2aaef32))

### Testing

- Check unavailable AP with a scalar NaN predicate
  ([#228](https://github.com/sv-vibe/clearml-yolo/pull/228),
  [`721dc2c`](https://github.com/sv-vibe/clearml-yolo/commit/721dc2c9a58eb967571bd48eec695f898d981412))


## v0.53.1 (2026-12-01)

### Bug Fixes

- Preserve literal class labels in evaluation workbooks
  ([#222](https://github.com/sv-vibe/clearml-yolo/pull/222),
  [`52a8e33`](https://github.com/sv-vibe/clearml-yolo/commit/52a8e33bf23c6a5e11a52c12691b3e10de3cb954))

### Refactoring

- Consolidate file hashing and redundant preflight tests
  ([#216](https://github.com/sv-vibe/clearml-yolo/pull/216),
  [`378f9c8`](https://github.com/sv-vibe/clearml-yolo/commit/378f9c86596dcf286a70b180554bd826e6b918e4))

- Reuse file hashing in asset and tracking adapters
  ([#216](https://github.com/sv-vibe/clearml-yolo/pull/216),
  [`378f9c8`](https://github.com/sv-vibe/clearml-yolo/commit/378f9c86596dcf286a70b180554bd826e6b918e4))

- Reuse fixed evaluation status and capture reporting parity
  ([#219](https://github.com/sv-vibe/clearml-yolo/pull/219),
  [`8208f34`](https://github.com/sv-vibe/clearml-yolo/commit/8208f349ac2053a0f500e205026c480caf72f80a))

- Share file hashing and consolidate preflight coverage
  ([#216](https://github.com/sv-vibe/clearml-yolo/pull/216),
  [`378f9c8`](https://github.com/sv-vibe/clearml-yolo/commit/378f9c86596dcf286a70b180554bd826e6b918e4))


## v0.53.0 (2026-11-30)

### Documentation

- Consolidate the CV manual and maintainer reference
  ([`e3664ae`](https://github.com/sv-vibe/clearml-yolo/commit/e3664aeb87e3813ef62b34223d04ad8d00cb0ac5))

- Restore the full Russian manual and its cross-links
  ([`27cc680`](https://github.com/sv-vibe/clearml-yolo/commit/27cc68090337276a4848c414959eeb620d321c0c))

### Features

- **config**: Validate and replay backend-specific model recipes
  ([`3153f64`](https://github.com/sv-vibe/clearml-yolo/commit/3153f64fa00c6937d573ec991a8729230c946cf8))


## v0.52.1 (2026-11-29)

### Bug Fixes

- **deps**: Install the metrics and reporting releases over Git SSH
  ([#204](https://github.com/sv-vibe/clearml-yolo/pull/204),
  [`ee6f333`](https://github.com/sv-vibe/clearml-yolo/commit/ee6f333cf79db595439d54c1cc69d5f0955b49c6))

### Documentation

- Move issue tracking to GitHub ([#45](https://github.com/sv-vibe/clearml-yolo/pull/45),
  [`6145159`](https://github.com/sv-vibe/clearml-yolo/commit/61451595e1fc0f21574579e17b1dd0ecb2e6b490))


## v0.52.0 (2026-11-29)

### Continuous Integration

- **release**: Push release commits with a deploy key
  ([`7b95bb9`](https://github.com/sv-vibe/clearml-yolo/commit/7b95bb9f857a8099220a10d40a0321a9d0c25029))

### Documentation

- Align dataset and evaluation decisions with current master
  ([`e157aff`](https://github.com/sv-vibe/clearml-yolo/commit/e157aff6c776dd9aa43247e4ffdc6a6e46379845))

- Clarify validation publication and glossary defaults
  ([`cdf3753`](https://github.com/sv-vibe/clearml-yolo/commit/cdf3753dfdff9c98f7c61c0465ea256eea567874))

- Consolidate architecture decisions into one register
  ([`f123524`](https://github.com/sv-vibe/clearml-yolo/commit/f12352401c57a0ace9225af6bd454f6611f06bd3))

### Features

- Integrate the GPU queue and versioned dataset handoff (SIP-477)
  ([`9396255`](https://github.com/sv-vibe/clearml-yolo/commit/9396255731044a97a7e5187398f77d06b035842c))


## v0.51.10 (2026-11-27)

### Bug Fixes

- **deps**: Require digital-metrics 0.7.0 or newer (SIP-337)
  ([`51476a1`](https://github.com/sv-vibe/clearml-yolo/commit/51476a1936c94a2b6f6b388ddc577507aade4ec0))


## v0.51.9 (2026-11-27)

### Bug Fixes

- Reject the reserved background class during ground truth conversion (SIP-275)
  ([`8968840`](https://github.com/sv-vibe/clearml-yolo/commit/8968840628b95d82c48ec43bd8534fcb595f0305))

- **deps**: Require requests 2.32.4 for host-scoped netrc credentials
  ([`c315826`](https://github.com/sv-vibe/clearml-yolo/commit/c3158260def16cecf2fc3775d3956299316252a0))

### Documentation

- Complete dataframe and export decision contracts
  ([`99b18e0`](https://github.com/sv-vibe/clearml-yolo/commit/99b18e09f7841564b162d21564862d8394761209))

- Group related decisions by workflow and subsystem
  ([`585d170`](https://github.com/sv-vibe/clearml-yolo/commit/585d170a6e07dccb74221773520b20c21dd7f705))

- Record current features in living ADRs (SIP-340)
  ([`58fe99c`](https://github.com/sv-vibe/clearml-yolo/commit/58fe99c93620be7f9e3887e60f9c7e4b750a69e6))

### Refactoring

- Prune redundant checks and consolidate batch storage
  ([`e51196f`](https://github.com/sv-vibe/clearml-yolo/commit/e51196f3c3929ef46bef83a10df488198c7c4a04))

### Testing

- Remove checks for omitted typed arguments
  ([`c7dd947`](https://github.com/sv-vibe/clearml-yolo/commit/c7dd947166ee8ccb363cf68bc8e2f174267bbf7a))


## v0.51.8 (2026-11-27)

### Bug Fixes

- **deps**: Raise the hydra-core floor to 1.3.2 (SIP-335)
  ([`e5194ed`](https://github.com/sv-vibe/clearml-yolo/commit/e5194ed1eeb98401760e36a22ecc2b7c56f400b2))


## v0.51.7 (2026-11-26)

### Bug Fixes

- **weights**: Pin timm 1.0.31 exactly with the weights-2026-11-25 release (SIP-327)
  ([#31](https://github.com/sv-vibe/clearml-yolo/pull/31),
  [`ccee007`](https://github.com/sv-vibe/clearml-yolo/commit/ccee007c64d5f09c8d7d75d64565192530a566fa))

### Documentation

- **weights**: Say the timm guard test compares the installed timm (SIP-327)
  ([#31](https://github.com/sv-vibe/clearml-yolo/pull/31),
  [`ccee007`](https://github.com/sv-vibe/clearml-yolo/commit/ccee007c64d5f09c8d7d75d64565192530a566fa))


## v0.51.6 (2026-11-25)

### Bug Fixes

- **storage**: Double-quote class names in prepared data.yaml (SIP-325)
  ([#30](https://github.com/sv-vibe/clearml-yolo/pull/30),
  [`398ce9b`](https://github.com/sv-vibe/clearml-yolo/commit/398ce9b9e95893777574db38c289a058bb6ae290))

- **yolo**: Classify Ultralytics 8.4.218 tile keys and pin NMS IoU 0.7 (SIP-325)
  ([#30](https://github.com/sv-vibe/clearml-yolo/pull/30),
  [`398ce9b`](https://github.com/sv-vibe/clearml-yolo/commit/398ce9b9e95893777574db38c289a058bb6ae290))

- **yolo**: Compare ground-truth classes from nc as Ultralytics 8.4.184 derives them (SIP-325)
  ([#30](https://github.com/sv-vibe/clearml-yolo/pull/30),
  [`398ce9b`](https://github.com/sv-vibe/clearml-yolo/commit/398ce9b9e95893777574db38c289a058bb6ae290))

- **yolo**: Give the batch-probe validation dataset its image files (SIP-325)
  ([#30](https://github.com/sv-vibe/clearml-yolo/pull/30),
  [`398ce9b`](https://github.com/sv-vibe/clearml-yolo/commit/398ce9b9e95893777574db38c289a058bb6ae290))

- **yolo**: Keep CY working and NMS IoU at 0.7 under Ultralytics 8.4.218 (SIP-325)
  ([#30](https://github.com/sv-vibe/clearml-yolo/pull/30),
  [`398ce9b`](https://github.com/sv-vibe/clearml-yolo/commit/398ce9b9e95893777574db38c289a058bb6ae290))

- **yolo**: Name the exception type when YAML 1.1 class names are unusable (SIP-325)
  ([#30](https://github.com/sv-vibe/clearml-yolo/pull/30),
  [`398ce9b`](https://github.com/sv-vibe/clearml-yolo/commit/398ce9b9e95893777574db38c289a058bb6ae290))

- **yolo**: Omit the native predictor prompts attribute from recorded arguments (SIP-325)
  ([#30](https://github.com/sv-vibe/clearml-yolo/pull/30),
  [`398ce9b`](https://github.com/sv-vibe/clearml-yolo/commit/398ce9b9e95893777574db38c289a058bb6ae290))

- **yolo**: Read ground-truth class names exactly as Ultralytics 8.4.184 does (SIP-325)
  ([#30](https://github.com/sv-vibe/clearml-yolo/pull/30),
  [`398ce9b`](https://github.com/sv-vibe/clearml-yolo/commit/398ce9b9e95893777574db38c289a058bb6ae290))

- **yolo**: Refuse ground-truth class names the installed YAML reader changes (SIP-325)
  ([#30](https://github.com/sv-vibe/clearml-yolo/pull/30),
  [`398ce9b`](https://github.com/sv-vibe/clearml-yolo/commit/398ce9b9e95893777574db38c289a058bb6ae290))

### Documentation

- **yolo**: Correct tiling scope and the commands an unclassified key stops (SIP-325)
  ([#30](https://github.com/sv-vibe/clearml-yolo/pull/30),
  [`398ce9b`](https://github.com/sv-vibe/clearml-yolo/commit/398ce9b9e95893777574db38c289a058bb6ae290))

- **yolo**: Name cy-batch-estimate among the commands an unclassified key stops (SIP-325)
  ([#30](https://github.com/sv-vibe/clearml-yolo/pull/30),
  [`398ce9b`](https://github.com/sv-vibe/clearml-yolo/commit/398ce9b9e95893777574db38c289a058bb6ae290))

- **yolo**: Place the cy-init-config and cy-batch-estimate unclassified-key failures (SIP-325)
  ([#30](https://github.com/sv-vibe/clearml-yolo/pull/30),
  [`398ce9b`](https://github.com/sv-vibe/clearml-yolo/commit/398ce9b9e95893777574db38c289a058bb6ae290))

- **yolo**: Say cy-init-config still parses arguments before an unclassified key fails (SIP-325)
  ([#30](https://github.com/sv-vibe/clearml-yolo/pull/30),
  [`398ce9b`](https://github.com/sv-vibe/clearml-yolo/commit/398ce9b9e95893777574db38c289a058bb6ae290))

### Testing

- **storage**: Check data.yaml class-name quoting on the written text (SIP-325)
  ([#30](https://github.com/sv-vibe/clearml-yolo/pull/30),
  [`398ce9b`](https://github.com/sv-vibe/clearml-yolo/commit/398ce9b9e95893777574db38c289a058bb6ae290))

- **yolo**: Keep ground-truth names readable after the YAML 1.1 retry (SIP-325)
  ([#30](https://github.com/sv-vibe/clearml-yolo/pull/30),
  [`398ce9b`](https://github.com/sv-vibe/clearml-yolo/commit/398ce9b9e95893777574db38c289a058bb6ae290))

- **yolo**: Pin the refusal messages and the SIP-325 fixes against their mutants (SIP-325)
  ([#30](https://github.com/sv-vibe/clearml-yolo/pull/30),
  [`398ce9b`](https://github.com/sv-vibe/clearml-yolo/commit/398ce9b9e95893777574db38c289a058bb6ae290))

- **yolo**: Prove recorded prediction arguments omit predictor prompts (SIP-325)
  ([#30](https://github.com/sv-vibe/clearml-yolo/pull/30),
  [`398ce9b`](https://github.com/sv-vibe/clearml-yolo/commit/398ce9b9e95893777574db38c289a058bb6ae290))

- **yolo**: Register Hydra configurations in the template-change preflight test (SIP-325)
  ([#30](https://github.com/sv-vibe/clearml-yolo/pull/30),
  [`398ce9b`](https://github.com/sv-vibe/clearml-yolo/commit/398ce9b9e95893777574db38c289a058bb6ae290))


## v0.51.5 (2026-11-23)

### Bug Fixes

- **cli**: Name the real cause in four error and log messages (SIP-207)
  ([#23](https://github.com/sv-vibe/clearml-yolo/pull/23),
  [`0624989`](https://github.com/sv-vibe/clearml-yolo/commit/06249898068cba01510416b0f7ea7c2fe1eaf0da))

- **predict**: Say a directory given as weights is not a file and fix the weights rules (SIP-207)
  ([#23](https://github.com/sv-vibe/clearml-yolo/pull/23),
  [`0624989`](https://github.com/sv-vibe/clearml-yolo/commit/06249898068cba01510416b0f7ea7c2fe1eaf0da))

### Testing

- Pin the memory-budget upper bound and the range-error reasons (SIP-207)
  ([#23](https://github.com/sv-vibe/clearml-yolo/pull/23),
  [`0624989`](https://github.com/sv-vibe/clearml-yolo/commit/06249898068cba01510416b0f7ea7c2fe1eaf0da))


## v0.51.4 (2026-11-23)

### Bug Fixes

- **dataset-cache**: Reject a cached dataset whose classes include the reserved label (SIP-218)
  ([#21](https://github.com/sv-vibe/clearml-yolo/pull/21),
  [`e5ee97e`](https://github.com/sv-vibe/clearml-yolo/commit/e5ee97e04ca1df4a3022677fe22f64625254382f))

- **ground-truth**: Reject the reserved label "background" when the ground truth is first read
  (SIP-218) ([#21](https://github.com/sv-vibe/clearml-yolo/pull/21),
  [`e5ee97e`](https://github.com/sv-vibe/clearml-yolo/commit/e5ee97e04ca1df4a3022677fe22f64625254382f))

### Code Style

- Apply ruff import order and formatting (SIP-218)
  ([#21](https://github.com/sv-vibe/clearml-yolo/pull/21),
  [`e5ee97e`](https://github.com/sv-vibe/clearml-yolo/commit/e5ee97e04ca1df4a3022677fe22f64625254382f))

### Documentation

- State both errors of a cache hit that records the reserved label (SIP-218)
  ([#21](https://github.com/sv-vibe/clearml-yolo/pull/21),
  [`e5ee97e`](https://github.com/sv-vibe/clearml-yolo/commit/e5ee97e04ca1df4a3022677fe22f64625254382f))

- State where each command rejects the reserved label (SIP-218)
  ([#21](https://github.com/sv-vibe/clearml-yolo/pull/21),
  [`e5ee97e`](https://github.com/sv-vibe/clearml-yolo/commit/e5ee97e04ca1df4a3022677fe22f64625254382f))

### Testing

- Import the dataframe validator from its owning module (SIP-218)
  ([#21](https://github.com/sv-vibe/clearml-yolo/pull/21),
  [`e5ee97e`](https://github.com/sv-vibe/clearml-yolo/commit/e5ee97e04ca1df4a3022677fe22f64625254382f))


## v0.51.3 (2026-11-23)

### Bug Fixes

- **pipeline**: Skip the report stage when the comparison was skipped and none exists (SIP-212)
  ([#22](https://github.com/sv-vibe/clearml-yolo/pull/22),
  [`15269ab`](https://github.com/sv-vibe/clearml-yolo/commit/15269aba7dff453020ec4ad44a42998454392d88))

### Documentation

- Quote the report skip reason and name the comparison manifest (SIP-212)
  ([#22](https://github.com/sv-vibe/clearml-yolo/pull/22),
  [`15269ab`](https://github.com/sv-vibe/clearml-yolo/commit/15269aba7dff453020ec4ad44a42998454392d88))

### Testing

- Cover evaluating weights without comparison on a fresh run directory (SIP-212)
  ([#22](https://github.com/sv-vibe/clearml-yolo/pull/22),
  [`15269ab`](https://github.com/sv-vibe/clearml-yolo/commit/15269aba7dff453020ec4ad44a42998454392d88))

- Let the metrics fake create its output directory (SIP-212)
  ([#22](https://github.com/sv-vibe/clearml-yolo/pull/22),
  [`15269ab`](https://github.com/sv-vibe/clearml-yolo/commit/15269aba7dff453020ec4ad44a42998454392d88))

- Pin the report skip reason when a comparison was expected (SIP-212)
  ([#22](https://github.com/sv-vibe/clearml-yolo/pull/22),
  [`15269ab`](https://github.com/sv-vibe/clearml-yolo/commit/15269aba7dff453020ec4ad44a42998454392d88))


## v0.51.2 (2026-11-23)

### Bug Fixes

- **cli**: Make help text match behavior and hide internal Hydra groups (SIP-208)
  ([#24](https://github.com/sv-vibe/clearml-yolo/pull/24),
  [`b9da9b2`](https://github.com/sv-vibe/clearml-yolo/commit/b9da9b28b9135bf0f1f311f00b15dade288c9843))

### Chores

- **tooling**: Point the local-deps error at the approved revisions and quote it (SIP-208)
  ([#24](https://github.com/sv-vibe/clearml-yolo/pull/24),
  [`b9da9b2`](https://github.com/sv-vibe/clearml-yolo/commit/b9da9b28b9135bf0f1f311f00b15dade288c9843))

### Testing

- Observe the Hydra help construction in process (SIP-208)
  ([#24](https://github.com/sv-vibe/clearml-yolo/pull/24),
  [`b9da9b2`](https://github.com/sv-vibe/clearml-yolo/commit/b9da9b28b9135bf0f1f311f00b15dade288c9843))

- Register the Hydra configurations in the release-config tests (SIP-271)
  ([#25](https://github.com/sv-vibe/clearml-yolo/pull/25),
  [`8b6a991`](https://github.com/sv-vibe/clearml-yolo/commit/8b6a991833dc17c0a6ec97560f550cc7b0f7c315))


## v0.51.1 (2026-11-23)

### Bug Fixes

- **compare**: Say that the candidate is missing when cy-compare gets no candidate reference
  (SIP-211) ([#27](https://github.com/sv-vibe/clearml-yolo/pull/27),
  [`e839909`](https://github.com/sv-vibe/clearml-yolo/commit/e839909c5e139d7f09f9124eb6f4d72f57d3e13d))

- **config**: Accept a removed inactive Ultralytics group in standalone detector commands (SIP-205)
  ([#28](https://github.com/sv-vibe/clearml-yolo/pull/28),
  [`79ec10e`](https://github.com/sv-vibe/clearml-yolo/commit/79ec10ea2d3afe52daa5b4d9b41ca72d942986d7))

- **config**: Bind every direct command's call before the task, cy-report too (SIP-205)
  ([#28](https://github.com/sv-vibe/clearml-yolo/pull/28),
  [`79ec10e`](https://github.com/sv-vibe/clearml-yolo/commit/79ec10ea2d3afe52daa5b4d9b41ca72d942986d7))

- **config**: Check cy-compare's bootstrap and seed and cy-report's config path before the task
  (SIP-205) ([#28](https://github.com/sv-vibe/clearml-yolo/pull/28),
  [`79ec10e`](https://github.com/sv-vibe/clearml-yolo/commit/79ec10ea2d3afe52daa5b4d9b41ca72d942986d7))

- **config**: Check cy-train dataset_format and cy native routes with the run's own validators
  (SIP-205) ([#28](https://github.com/sv-vibe/clearml-yolo/pull/28),
  [`79ec10e`](https://github.com/sv-vibe/clearml-yolo/commit/79ec10ea2d3afe52daa5b4d9b41ca72d942986d7))

- **config**: Check only what the direct cy run reads (SIP-205)
  ([#28](https://github.com/sv-vibe/clearml-yolo/pull/28),
  [`79ec10e`](https://github.com/sv-vibe/clearml-yolo/commit/79ec10ea2d3afe52daa5b4d9b41ca72d942986d7))

- **config**: Keep a removed fiftyone group absent in the direct preflight (SIP-205)
  ([#28](https://github.com/sv-vibe/clearml-yolo/pull/28),
  [`79ec10e`](https://github.com/sv-vibe/clearml-yolo/commit/79ec10ea2d3afe52daa5b4d9b41ca72d942986d7))

- **config**: Keep cy-queue's admission rejecting fiftyone=null as on the stack base (SIP-205)
  ([#28](https://github.com/sv-vibe/clearml-yolo/pull/28),
  [`79ec10e`](https://github.com/sv-vibe/clearml-yolo/commit/79ec10ea2d3afe52daa5b4d9b41ca72d942986d7))

- **config**: Leave to the run what the direct commands accepted before the preflight (SIP-205)
  ([#28](https://github.com/sv-vibe/clearml-yolo/pull/28),
  [`79ec10e`](https://github.com/sv-vibe/clearml-yolo/commit/79ec10ea2d3afe52daa5b4d9b41ca72d942986d7))

- **config**: Make the direct preflight reject only what the run rejects later (SIP-205)
  ([#28](https://github.com/sv-vibe/clearml-yolo/pull/28),
  [`79ec10e`](https://github.com/sv-vibe/clearml-yolo/commit/79ec10ea2d3afe52daa5b4d9b41ca72d942986d7))

- **config**: Reject dataset_format=coco for Ultralytics before the ClearML task (SIP-205)
  ([#28](https://github.com/sv-vibe/clearml-yolo/pull/28),
  [`79ec10e`](https://github.com/sv-vibe/clearml-yolo/commit/79ec10ea2d3afe52daa5b4d9b41ca72d942986d7))

- **config**: Reject every invalid setting before the ClearML task, skipped stage or not (SIP-205)
  ([#28](https://github.com/sv-vibe/clearml-yolo/pull/28),
  [`79ec10e`](https://github.com/sv-vibe/clearml-yolo/commit/79ec10ea2d3afe52daa5b4d9b41ca72d942986d7))

- **config**: Reject fiftyone=null with a hint to fiftyone.enabled=false (SIP-210)
  ([#26](https://github.com/sv-vibe/clearml-yolo/pull/26),
  [`367f9f3`](https://github.com/sv-vibe/clearml-yolo/commit/367f9f3a17b9004e0b2ecf4dd7775879c29f96ec))

- **config**: Reject invalid configuration before the ClearML task is created (SIP-205)
  ([#28](https://github.com/sv-vibe/clearml-yolo/pull/28),
  [`79ec10e`](https://github.com/sv-vibe/clearml-yolo/commit/79ec10ea2d3afe52daa5b4d9b41ca72d942986d7))

- **config**: Reject unroutable native output keys in cy without a run directory before the task
  (SIP-205) ([#28](https://github.com/sv-vibe/clearml-yolo/pull/28),
  [`79ec10e`](https://github.com/sv-vibe/clearml-yolo/commit/79ec10ea2d3afe52daa5b4d9b41ca72d942986d7))

- **config**: Share every direct preflight rejection with the run or cy-queue (SIP-205)
  ([#28](https://github.com/sv-vibe/clearml-yolo/pull/28),
  [`79ec10e`](https://github.com/sv-vibe/clearml-yolo/commit/79ec10ea2d3afe52daa5b4d9b41ca72d942986d7))

- **config**: Validate skipped-stage records only with their supported target (SIP-205)
  ([#28](https://github.com/sv-vibe/clearml-yolo/pull/28),
  [`79ec10e`](https://github.com/sv-vibe/clearml-yolo/commit/79ec10ea2d3afe52daa5b4d9b41ca72d942986d7))

### Chores

- Remove the session-start hook files and their status script (SIP-247)
  ([#19](https://github.com/sv-vibe/clearml-yolo/pull/19),
  [`3e81071`](https://github.com/sv-vibe/clearml-yolo/commit/3e81071dd6913acf390d8fd7af5888101bcd8be1))

### Documentation

- Correct three statements about the preflight (SIP-205)
  ([#28](https://github.com/sv-vibe/clearml-yolo/pull/28),
  [`79ec10e`](https://github.com/sv-vibe/clearml-yolo/commit/79ec10ea2d3afe52daa5b4d9b41ca72d942986d7))

- Hold stage records to their _target_ only without training (SIP-205)
  ([#28](https://github.com/sv-vibe/clearml-yolo/pull/28),
  [`79ec10e`](https://github.com/sv-vibe/clearml-yolo/commit/79ec10ea2d3afe52daa5b4d9b41ca72d942986d7))

- List thresholds among the fields that keep the default candidate lookup (SIP-211)
  ([#27](https://github.com/sv-vibe/clearml-yolo/pull/27),
  [`e839909`](https://github.com/sv-vibe/clearml-yolo/commit/e839909c5e139d7f09f9124eb6f4d72f57d3e13d))

- Name fiftyone.enabled=false as the replacement for a saved fiftyone: null (SIP-210)
  ([#26](https://github.com/sv-vibe/clearml-yolo/pull/26),
  [`367f9f3`](https://github.com/sv-vibe/clearml-yolo/commit/367f9f3a17b9004e0b2ecf4dd7775879c29f96ec))

- Name the cy-compare inference check that stays after the task and link the rule's owner (SIP-205)
  ([#28](https://github.com/sv-vibe/clearml-yolo/pull/28),
  [`79ec10e`](https://github.com/sv-vibe/clearml-yolo/commit/79ec10ea2d3afe52daa5b4d9b41ca72d942986d7))

- Name the preflight-only rules and the queue's fiftyone: null admission (SIP-205)
  ([#28](https://github.com/sv-vibe/clearml-yolo/pull/28),
  [`79ec10e`](https://github.com/sv-vibe/clearml-yolo/commit/79ec10ea2d3afe52daa5b4d9b41ca72d942986d7))

- Say that a saved configuration with fiftyone: null fails too (SIP-210)
  ([#26](https://github.com/sv-vibe/clearml-yolo/pull/26),
  [`367f9f3`](https://github.com/sv-vibe/clearml-yolo/commit/367f9f3a17b9004e0b2ecf4dd7775879c29f96ec))

- Say that cy-compare checks candidate_model before the task exists (SIP-211)
  ([#27](https://github.com/sv-vibe/clearml-yolo/pull/27),
  [`e839909`](https://github.com/sv-vibe/clearml-yolo/commit/e839909c5e139d7f09f9124eb6f4d72f57d3e13d))

- Say that cy-train checks dataset_format and cy checks a null save_dir key before the task
  (SIP-205) ([#28](https://github.com/sv-vibe/clearml-yolo/pull/28),
  [`79ec10e`](https://github.com/sv-vibe/clearml-yolo/commit/79ec10ea2d3afe52daa5b4d9b41ca72d942986d7))

- State the preflight rule once and drop the skipped-stage exceptions (SIP-205)
  ([#28](https://github.com/sv-vibe/clearml-yolo/pull/28),
  [`79ec10e`](https://github.com/sv-vibe/clearml-yolo/commit/79ec10ea2d3afe52daa5b4d9b41ca72d942986d7))

- State the preflight rule once and say when route errors appear (SIP-205)
  ([#28](https://github.com/sv-vibe/clearml-yolo/pull/28),
  [`79ec10e`](https://github.com/sv-vibe/clearml-yolo/commit/79ec10ea2d3afe52daa5b4d9b41ca72d942986d7))

- State the preflight rule, its accepted forms and exceptions as implemented (SIP-205)
  ([#28](https://github.com/sv-vibe/clearml-yolo/pull/28),
  [`79ec10e`](https://github.com/sv-vibe/clearml-yolo/commit/79ec10ea2d3afe52daa5b4d9b41ca72d942986d7))

### Refactoring

- **dataset**: Keep the CSV dataset policy pure in core (SIP-205)
  ([#28](https://github.com/sv-vibe/clearml-yolo/pull/28),
  [`79ec10e`](https://github.com/sv-vibe/clearml-yolo/commit/79ec10ea2d3afe52daa5b4d9b41ca72d942986d7))

### Testing

- Check the SIP-211 candidate cases through the command preflight (SIP-205)
  ([#28](https://github.com/sv-vibe/clearml-yolo/pull/28),
  [`79ec10e`](https://github.com/sv-vibe/clearml-yolo/commit/79ec10ea2d3afe52daa5b4d9b41ca72d942986d7))

- Cover a valid fiftyone group in the null check (SIP-210)
  ([#26](https://github.com/sv-vibe/clearml-yolo/pull/26),
  [`367f9f3`](https://github.com/sv-vibe/clearml-yolo/commit/367f9f3a17b9004e0b2ecf4dd7775879c29f96ec))

- Cover an interpolated and a null candidate_model (SIP-211)
  ([#27](https://github.com/sv-vibe/clearml-yolo/pull/27),
  [`e839909`](https://github.com/sv-vibe/clearml-yolo/commit/e839909c5e139d7f09f9124eb6f4d72f57d3e13d))

- Cover the dataset store and the run directory cache rule (SIP-205)
  ([#28](https://github.com/sv-vibe/clearml-yolo/pull/28),
  [`79ec10e`](https://github.com/sv-vibe/clearml-yolo/commit/79ec10ea2d3afe52daa5b4d9b41ca72d942986d7))

- Cover the detector settings projection (SIP-205)
  ([#28](https://github.com/sv-vibe/clearml-yolo/pull/28),
  [`79ec10e`](https://github.com/sv-vibe/clearml-yolo/commit/79ec10ea2d3afe52daa5b4d9b41ca72d942986d7))

- Cover the preflight's routes, records and export inputs (SIP-205)
  ([#28](https://github.com/sv-vibe/clearml-yolo/pull/28),
  [`79ec10e`](https://github.com/sv-vibe/clearml-yolo/commit/79ec10ea2d3afe52daa5b4d9b41ca72d942986d7))

- Feed published Agent run snapshots through the preflight (SIP-205)
  ([#28](https://github.com/sv-vibe/clearml-yolo/pull/28),
  [`79ec10e`](https://github.com/sv-vibe/clearml-yolo/commit/79ec10ea2d3afe52daa5b4d9b41ca72d942986d7))

- Import pycocotools.cocoeval before patching it (SIP-269)
  ([#20](https://github.com/sv-vibe/clearml-yolo/pull/20),
  [`e0a5e00`](https://github.com/sv-vibe/clearml-yolo/commit/e0a5e005a4ceaa5478ea5919d8ac395e328316ff))

- Prove an aliased stage record target is left to the run after training (SIP-205)
  ([#28](https://github.com/sv-vibe/clearml-yolo/pull/28),
  [`79ec10e`](https://github.com/sv-vibe/clearml-yolo/commit/79ec10ea2d3afe52daa5b4d9b41ca72d942986d7))

- Prove fiftyone=null fails before the ClearML task is created (SIP-210)
  ([#26](https://github.com/sv-vibe/clearml-yolo/pull/26),
  [`367f9f3`](https://github.com/sv-vibe/clearml-yolo/commit/367f9f3a17b9004e0b2ecf4dd7775879c29f96ec))

- Register the Hydra configurations in the default-candidate test (SIP-211)
  ([#27](https://github.com/sv-vibe/clearml-yolo/pull/27),
  [`e839909`](https://github.com/sv-vibe/clearml-yolo/commit/e839909c5e139d7f09f9124eb6f4d72f57d3e13d))


## v0.51.0 (2026-11-21)

### Code Style

- Drop the trailing blank line from the agent workflow files
  ([#18](https://github.com/sv-vibe/clearml-yolo/pull/18),
  [`1eaabf3`](https://github.com/sv-vibe/clearml-yolo/commit/1eaabf35ce6676a086e60241954262202671e37b))

### Documentation

- Make the Linear status carry the triage role (SIP-234)
  ([#17](https://github.com/sv-vibe/clearml-yolo/pull/17),
  [`da11c9e`](https://github.com/sv-vibe/clearml-yolo/commit/da11c9e3d94b2565c510b34a3c0848020aa78c83))

- Record the approved report-generator revision for 0.3.0
  ([#18](https://github.com/sv-vibe/clearml-yolo/pull/18),
  [`1eaabf3`](https://github.com/sv-vibe/clearml-yolo/commit/1eaabf35ce6676a086e60241954262202671e37b))

- State the issue status on create and the triage query (SIP-234)
  ([#17](https://github.com/sv-vibe/clearml-yolo/pull/17),
  [`da11c9e`](https://github.com/sv-vibe/clearml-yolo/commit/da11c9e3d94b2565c510b34a3c0848020aa78c83))

- **report**: State which example-count columns cy-report shows
  ([#18](https://github.com/sv-vibe/clearml-yolo/pull/18),
  [`1eaabf3`](https://github.com/sv-vibe/clearml-yolo/commit/1eaabf35ce6676a086e60241954262202671e37b))

### Features

- **report**: Write the business workbook in the fixed-column layout
  ([#18](https://github.com/sv-vibe/clearml-yolo/pull/18),
  [`1eaabf3`](https://github.com/sv-vibe/clearml-yolo/commit/1eaabf35ce6676a086e60241954262202671e37b))

- **report**: Write the fixed-column business workbook on report-generator 0.3.0 (SIP-242)
  ([#18](https://github.com/sv-vibe/clearml-yolo/pull/18),
  [`1eaabf3`](https://github.com/sv-vibe/clearml-yolo/commit/1eaabf35ce6676a086e60241954262202671e37b))

### Testing

- **report**: Cover the custom report configuration and the comparison sheet
  ([#18](https://github.com/sv-vibe/clearml-yolo/pull/18),
  [`1eaabf3`](https://github.com/sv-vibe/clearml-yolo/commit/1eaabf35ce6676a086e60241954262202671e37b))

- **report**: Pass the dashboards to build_reports explicitly
  ([#18](https://github.com/sv-vibe/clearml-yolo/pull/18),
  [`1eaabf3`](https://github.com/sv-vibe/clearml-yolo/commit/1eaabf35ce6676a086e60241954262202671e37b))

- **report**: Pin business number formats, comparison colours and legend fills
  ([#18](https://github.com/sv-vibe/clearml-yolo/pull/18),
  [`1eaabf3`](https://github.com/sv-vibe/clearml-yolo/commit/1eaabf35ce6676a086e60241954262202671e37b))


## v0.50.2 (2026-11-21)

### Bug Fixes

- **download-weights**: Point the failure hint at the user documentation (SIP-189)
  ([#15](https://github.com/sv-vibe/clearml-yolo/pull/15),
  [`f0efefe`](https://github.com/sv-vibe/clearml-yolo/commit/f0efefe74468d5133fccbf25bc0dab5109c5cc20))

### Chores

- Remove git hook configuration and installers
  ([#14](https://github.com/sv-vibe/clearml-yolo/pull/14),
  [`4b5a016`](https://github.com/sv-vibe/clearml-yolo/commit/4b5a016ab7d8ee9dbfbb499bc36e41aa4d64466d))

### Documentation

- Add evaluation, ClearML and FiftyOne configuration and the publication page (SIP-182)
  ([#15](https://github.com/sv-vibe/clearml-yolo/pull/15),
  [`f0efefe`](https://github.com/sv-vibe/clearml-yolo/commit/f0efefe74468d5133fccbf25bc0dab5109c5cc20))

- Add installation, configuration basics and workspace pages (SIP-180)
  ([#15](https://github.com/sv-vibe/clearml-yolo/pull/15),
  [`f0efefe`](https://github.com/sv-vibe/clearml-yolo/commit/f0efefe74468d5133fccbf25bc0dab5109c5cc20))

- Add scenarios, queue page and index, shorten the README, update the documentation rules (SIP-191)
  ([#15](https://github.com/sv-vibe/clearml-yolo/pull/15),
  [`f0efefe`](https://github.com/sv-vibe/clearml-yolo/commit/f0efefe74468d5133fccbf25bc0dab5109c5cc20))

- Add the cy and cy-train command pages (SIP-185)
  ([#15](https://github.com/sv-vibe/clearml-yolo/pull/15),
  [`f0efefe`](https://github.com/sv-vibe/clearml-yolo/commit/f0efefe74468d5133fccbf25bc0dab5109c5cc20))

- Add the cy-compare command page (SIP-190) ([#15](https://github.com/sv-vibe/clearml-yolo/pull/15),
  [`f0efefe`](https://github.com/sv-vibe/clearml-yolo/commit/f0efefe74468d5133fccbf25bc0dab5109c5cc20))

- Add the cy-export command page (SIP-188) ([#15](https://github.com/sv-vibe/clearml-yolo/pull/15),
  [`f0efefe`](https://github.com/sv-vibe/clearml-yolo/commit/f0efefe74468d5133fccbf25bc0dab5109c5cc20))

- Add the cy-metrics, cy-report and cy-ground-truth command pages (SIP-187)
  ([#15](https://github.com/sv-vibe/clearml-yolo/pull/15),
  [`f0efefe`](https://github.com/sv-vibe/clearml-yolo/commit/f0efefe74468d5133fccbf25bc0dab5109c5cc20))

- Add the cy-predict and cy-val command pages (SIP-186)
  ([#15](https://github.com/sv-vibe/clearml-yolo/pull/15),
  [`f0efefe`](https://github.com/sv-vibe/clearml-yolo/commit/f0efefe74468d5133fccbf25bc0dab5109c5cc20))

- Add the file format pages (SIP-183) ([#15](https://github.com/sv-vibe/clearml-yolo/pull/15),
  [`f0efefe`](https://github.com/sv-vibe/clearml-yolo/commit/f0efefe74468d5133fccbf25bc0dab5109c5cc20))

- Add the model and transforms configuration reference (SIP-181)
  ([#15](https://github.com/sv-vibe/clearml-yolo/pull/15),
  [`f0efefe`](https://github.com/sv-vibe/clearml-yolo/commit/f0efefe74468d5133fccbf25bc0dab5109c5cc20))

- Add the native Ultralytics configuration reference (SIP-184)
  ([#15](https://github.com/sv-vibe/clearml-yolo/pull/15),
  [`f0efefe`](https://github.com/sv-vibe/clearml-yolo/commit/f0efefe74468d5133fccbf25bc0dab5109c5cc20))

- Add the Russian user documentation tree (SIP-178)
  ([#15](https://github.com/sv-vibe/clearml-yolo/pull/15),
  [`f0efefe`](https://github.com/sv-vibe/clearml-yolo/commit/f0efefe74468d5133fccbf25bc0dab5109c5cc20))

- Add the user-facing glossary (SIP-179) ([#15](https://github.com/sv-vibe/clearml-yolo/pull/15),
  [`f0efefe`](https://github.com/sv-vibe/clearml-yolo/commit/f0efefe74468d5133fccbf25bc0dab5109c5cc20))

- Add the utility command pages (SIP-189) ([#15](https://github.com/sv-vibe/clearml-yolo/pull/15),
  [`f0efefe`](https://github.com/sv-vibe/clearml-yolo/commit/f0efefe74468d5133fccbf25bc0dab5109c5cc20))

- Align page terminology with the verified glossary (SIP-179)
  ([#15](https://github.com/sv-vibe/clearml-yolo/pull/15),
  [`f0efefe`](https://github.com/sv-vibe/clearml-yolo/commit/f0efefe74468d5133fccbf25bc0dab5109c5cc20))

- Close the gaps the second review found in the documentation rules (SIP-191)
  ([#15](https://github.com/sv-vibe/clearml-yolo/pull/15),
  [`f0efefe`](https://github.com/sv-vibe/clearml-yolo/commit/f0efefe74468d5133fccbf25bc0dab5109c5cc20))

- Compress agent instructions and docs into AGENTS.md and DOCS.md
  ([#14](https://github.com/sv-vibe/clearml-yolo/pull/14),
  [`4b5a016`](https://github.com/sv-vibe/clearml-yolo/commit/4b5a016ab7d8ee9dbfbb499bc36e41aa4d64466d))

- Compress agent instructions and docs into AGENTS.md and DOCS.md (SIP-159)
  ([#14](https://github.com/sv-vibe/clearml-yolo/pull/14),
  [`4b5a016`](https://github.com/sv-vibe/clearml-yolo/commit/4b5a016ab7d8ee9dbfbb499bc36e41aa4d64466d))

- Correct examples that failed in the live pass (SIP-192)
  ([#15](https://github.com/sv-vibe/clearml-yolo/pull/15),
  [`f0efefe`](https://github.com/sv-vibe/clearml-yolo/commit/f0efefe74468d5133fccbf25bc0dab5109c5cc20))

- Correct standalone run-directory paths, add the install command and licence notices (SIP-192)
  ([#15](https://github.com/sv-vibe/clearml-yolo/pull/15),
  [`f0efefe`](https://github.com/sv-vibe/clearml-yolo/commit/f0efefe74468d5133fccbf25bc0dab5109c5cc20))

- Point DOCS.md at the current user documentation (SIP-191)
  ([#15](https://github.com/sv-vibe/clearml-yolo/pull/15),
  [`f0efefe`](https://github.com/sv-vibe/clearml-yolo/commit/f0efefe74468d5133fccbf25bc0dab5109c5cc20))

- Restore the facts the comparison pass dropped, verified against the code (SIP-192)
  ([#15](https://github.com/sv-vibe/clearml-yolo/pull/15),
  [`f0efefe`](https://github.com/sv-vibe/clearml-yolo/commit/f0efefe74468d5133fccbf25bc0dab5109c5cc20))

- Tighten the documentation rules after independent review (SIP-191)
  ([#15](https://github.com/sv-vibe/clearml-yolo/pull/15),
  [`f0efefe`](https://github.com/sv-vibe/clearml-yolo/commit/f0efefe74468d5133fccbf25bc0dab5109c5cc20))


## v0.50.1 (2026-11-17)

### Bug Fixes

- Point the weights download hint at the feature documentation
  ([#12](https://github.com/sv-vibe/clearml-yolo/pull/12),
  [`448bc26`](https://github.com/sv-vibe/clearml-yolo/commit/448bc2682db65c7eeefa64e369008d0f330540cd))

### Documentation

- Correct statements found by the follow-up review
  ([#12](https://github.com/sv-vibe/clearml-yolo/pull/12),
  [`448bc26`](https://github.com/sv-vibe/clearml-yolo/commit/448bc2682db65c7eeefa64e369008d0f330540cd))

- Rebuild documentation around feature files and remove Spec Kit
  ([#12](https://github.com/sv-vibe/clearml-yolo/pull/12),
  [`448bc26`](https://github.com/sv-vibe/clearml-yolo/commit/448bc2682db65c7eeefa64e369008d0f330540cd))

- **readme**: Simplify the user guide for CV engineers
  ([#12](https://github.com/sv-vibe/clearml-yolo/pull/12),
  [`448bc26`](https://github.com/sv-vibe/clearml-yolo/commit/448bc2682db65c7eeefa64e369008d0f330540cd))

- **src**: Correct three docstrings found wrong in review
  ([#12](https://github.com/sv-vibe/clearml-yolo/pull/12),
  [`448bc26`](https://github.com/sv-vibe/clearml-yolo/commit/448bc2682db65c7eeefa64e369008d0f330540cd))

- **src**: Move technical detail into module docstrings
  ([#12](https://github.com/sv-vibe/clearml-yolo/pull/12),
  [`448bc26`](https://github.com/sv-vibe/clearml-yolo/commit/448bc2682db65c7eeefa64e369008d0f330540cd))


## v0.50.0 (2026-11-17)

### Continuous Integration

- Automate semantic releases after merges to master
  ([#11](https://github.com/sv-vibe/clearml-yolo/pull/11),
  [`a3df218`](https://github.com/sv-vibe/clearml-yolo/commit/a3df2182bf2d8d507f4dea5e1a6fafd7c198052b))

### Documentation

- Migrate workflow to Linear and GitHub PRs ([#9](https://github.com/sv-vibe/clearml-yolo/pull/9),
  [`00ed8dd`](https://github.com/sv-vibe/clearml-yolo/commit/00ed8dd6f291019aa502b2855935cfa50ea810e5))

### Features

- Prepare releases through GitHub pull requests
  ([#10](https://github.com/sv-vibe/clearml-yolo/pull/10),
  [`55adf62`](https://github.com/sv-vibe/clearml-yolo/commit/55adf62d855c5355124084d2daca51714bc8b03a))


## v0.49.0 (2026-11-17)

### Bug Fixes

- **batch**: Apply native YOLO deterministic policy
  ([`cc7f5b6`](https://github.com/sv-vibe/clearml-yolo/commit/cc7f5b66a6af13e711f387278a540b5eb5066631))

- **batch**: Bind native probe candidate batch
  ([`ed6ba6d`](https://github.com/sv-vibe/clearml-yolo/commit/ed6ba6d4be5975e791c30a37b36b0c53ca40d5c4))

- **compare**: Report only eligible compared classes
  ([`e24ae9b`](https://github.com/sv-vibe/clearml-yolo/commit/e24ae9b7ba05e4ba4d772877047dfe18f519025e))

- **runtime**: Align CUDA and NVML reserve memory bases
  ([`be5a9a8`](https://github.com/sv-vibe/clearml-yolo/commit/be5a9a8f701ad7698e9487985cfd7bfdc82683d7))

- **runtime**: Bound CUDA allocations by whole-device memory
  ([`6cdb2fa`](https://github.com/sv-vibe/clearml-yolo/commit/6cdb2fa86c07560837b41298e2a094a4f29858ab))

- **runtime**: Include driver reservations in GPU admission
  ([`88ae83f`](https://github.com/sv-vibe/clearml-yolo/commit/88ae83f461920ba1905d1b53a125a5e31dd861cc))

- **runtime**: Preserve nested worker ownership
  ([`f6c83b1`](https://github.com/sv-vibe/clearml-yolo/commit/f6c83b1f01f1729dd838083ead2530ecc8add2cb))

- **train**: Stop hidden YOLO OOM batch retries
  ([`2dd9497`](https://github.com/sv-vibe/clearml-yolo/commit/2dd9497a58682d7797024b008cba0d4a871798b1))

### Code Style

- **evidence**: Format probe mutation invocation
  ([`e3ae2f7`](https://github.com/sv-vibe/clearml-yolo/commit/e3ae2f7d365465b2da4286603538a226282e1827))

- **evidence**: Format reserve mutation invocation
  ([`884dc54`](https://github.com/sv-vibe/clearml-yolo/commit/884dc54d392a34a22b3c5e2cfd89dbb796521816))

- **evidence**: Normalize captured log whitespace
  ([`ab4e925`](https://github.com/sv-vibe/clearml-yolo/commit/ab4e92503f648871fc67a32bbfe5f2baee0a979e))

- **evidence**: Normalize captured pytest whitespace
  ([`5b62657`](https://github.com/sv-vibe/clearml-yolo/commit/5b6265779fe89e077110c24585823f00d84fc748))

- **evidence**: Normalize paired check log whitespace
  ([`b17bfd7`](https://github.com/sv-vibe/clearml-yolo/commit/b17bfd7f556bf8c7a9461fa16def1f9c552d600d))

- **runtime**: Format memory-basis correction
  ([`f932060`](https://github.com/sv-vibe/clearml-yolo/commit/f9320604c7fc38a3fba1805b785f137d020abe7d))

- **tests**: Format metadata boundary regressions
  ([`f3a682f`](https://github.com/sv-vibe/clearml-yolo/commit/f3a682f3a379b939334036421909ceaf015f7996))

### Documentation

- Accept DEIM M matrix and L native verification
  ([`82b3201`](https://github.com/sv-vibe/clearml-yolo/commit/82b3201e65e480f79ed7f1f7a8cc313f6ab40de3))

- Accept medium variants and queue recovery
  ([`039782c`](https://github.com/sv-vibe/clearml-yolo/commit/039782c36675985b252ac6542d1f300563b0d307))

- Accept Nano mosaic and geometry readback correction
  ([`7fdd0a5`](https://github.com/sv-vibe/clearml-yolo/commit/7fdd0a532f9ac8c7f8be2446fa2d7165462e80c2))

- Accept queue lifecycle observation verification
  ([`7259806`](https://github.com/sv-vibe/clearml-yolo/commit/7259806057ba2d06f5a5b148c60db3c3f536f51a))

- Accept RF-DETR Large native verification
  ([`e27f574`](https://github.com/sv-vibe/clearml-yolo/commit/e27f574ee3fd081153a8956ba92cd8a5d2a9e4f9))

- Accept RF-DETR Nano native and JSON verification
  ([`715294d`](https://github.com/sv-vibe/clearml-yolo/commit/715294d9ae6e672c8e45222a69ab755fcee86569))

- Accept RF-DETR Small and queue parity verification
  ([`44c7bc6`](https://github.com/sv-vibe/clearml-yolo/commit/44c7bc69531e80566c7ec877f413a334eb834654))

- Accept Small JSON and native queue cancellation
  ([`29eeed3`](https://github.com/sv-vibe/clearml-yolo/commit/29eeed30d86eea1b24203259739f5e97990fab8b))

- Accept Small mosaic and Medium native verification
  ([`e8f44b5`](https://github.com/sv-vibe/clearml-yolo/commit/e8f44b5b30b09c296c15324bd41d4a7aba01510f))

- Accept ticket15 and guarded verification resumption
  ([`c4f6e9f`](https://github.com/sv-vibe/clearml-yolo/commit/c4f6e9f8aeb262b262efe9eac680bf8445d60072))

- Preserve Windows-local diagnostic failures
  ([`3cdf80e`](https://github.com/sv-vibe/clearml-yolo/commit/3cdf80edad4883b2df696e41929a19e432bccbee))

- Record completed DEIM L and X verification
  ([`7f93e2f`](https://github.com/sv-vibe/clearml-yolo/commit/7f93e2fddbc38846d1f6fc4481fbb0970a788d39))

- Record GPU telemetry recurrence and idle diagnosis
  ([`5825952`](https://github.com/sv-vibe/clearml-yolo/commit/58259523f13e782aac255fd195c69c4471c0c0c1))

- Record guarded WSL telemetry diagnosis
  ([`c50c215`](https://github.com/sv-vibe/clearml-yolo/commit/c50c215b5116e37819f08b7d0340a60de97e061d))

- Record isolated TensorRT prerequisite verification
  ([`b2ca557`](https://github.com/sv-vibe/clearml-yolo/commit/b2ca557ebde0b41565e3a21b2128ce4c78510bec))

- Record owned service recovery after WSL restart
  ([`ea97d86`](https://github.com/sv-vibe/clearml-yolo/commit/ea97d86628de39879b666197b337c50c518d9cf0))

- Record queue runtime alignment and pairing gaps
  ([`378e620`](https://github.com/sv-vibe/clearml-yolo/commit/378e6206bfa213e73c0597f472f47b499be769ad))

- Record Windows telemetry timeout comparison
  ([`37381c8`](https://github.com/sv-vibe/clearml-yolo/commit/37381c86b02609cd4ae2bdb9b7e61fa86d4d397c))

- **batch**: Record native probe corrections and mutation limits
  ([`60554c4`](https://github.com/sv-vibe/clearml-yolo/commit/60554c45711a32f841b78357244e4ea6ba2e36d8))

- **readme**: Rewrite the user guide in plain language
  ([`f9f7cd5`](https://github.com/sv-vibe/clearml-yolo/commit/f9f7cd556b41b54065e4d996b306e61deb5179f9))

- **release**: Record accepted ticket scope and verification
  ([`34d4d3c`](https://github.com/sv-vibe/clearml-yolo/commit/34d4d3c277a22ac0fd778acb76355081b78148af))

- **release**: Record final independent approval
  ([`bbb84fa`](https://github.com/sv-vibe/clearml-yolo/commit/bbb84fa5094ed9125aafbedd56f9cfd5a848a1a4))

- **verification**: Accept DEIM JSON and live memory correction
  ([`ec88be0`](https://github.com/sv-vibe/clearml-yolo/commit/ec88be0991ac30950ad8907093452451c162add6))

- **verification**: Accept DEIM mosaic execution and readback
  ([`4d5a332`](https://github.com/sv-vibe/clearml-yolo/commit/4d5a33246f93a26bac6db206ee72f128b9d96ee4))

- **verification**: Accept representative GPU recipe and record cleanup
  ([`0a2b045`](https://github.com/sv-vibe/clearml-yolo/commit/0a2b0451bad91230cb3eae81378d2eba48c71179))

- **verification**: Preserve raw evidence hash provenance
  ([`4574d68`](https://github.com/sv-vibe/clearml-yolo/commit/4574d68d55db4c2e73d5a15212af2c566c7d9e2d))

- **verification**: Record fixture, service and replay evidence
  ([`bafabbc`](https://github.com/sv-vibe/clearml-yolo/commit/bafabbc39f8dea6c33f6233a75e63c5921caf051))

- **verification**: Record guarded queue admission failure
  ([`003db04`](https://github.com/sv-vibe/clearml-yolo/commit/003db04591dbc95c9d0ea92a39d9fcfb8998fac5))

- **verification**: Record JSON run, remote readback and queue pairing
  ([`794acfe`](https://github.com/sv-vibe/clearml-yolo/commit/794acfee85780d45646b8aff028d4f9f128041c9))

- **verification**: Record memory guard coverage and mutation evidence
  ([`673b028`](https://github.com/sv-vibe/clearml-yolo/commit/673b0282199d7646500b71bd56a0fd9dab0348c8))

- **verification**: Record Mosaic and reporting outcomes
  ([`4c17919`](https://github.com/sv-vibe/clearml-yolo/commit/4c179191ce19792ba5d397b0420cc85d7b28fe1c))

- **verification**: Record native DEIM execution and readback
  ([`c7388e2`](https://github.com/sv-vibe/clearml-yolo/commit/c7388e2570704672c70efd6b2bac26e10bf790c6))

- **verification**: Record native FiftyOne publication and views
  ([`d568ec6`](https://github.com/sv-vibe/clearml-yolo/commit/d568ec6bb109f5ca92ce16e6e2f0037879912318))

- **verification**: Record remote asset and cache checks
  ([`fbcf0ed`](https://github.com/sv-vibe/clearml-yolo/commit/fbcf0ed6f9d9538ac34cc87c429671faf54d8309))

- **verification**: Retain filesystem and resumed execution evidence
  ([`635f32b`](https://github.com/sv-vibe/clearml-yolo/commit/635f32b81fdcf17497ae939d37e09a4cea4f4e34))

### Features

- **verification**: Estimate batches for two-epoch acceptance
  ([`60f77a8`](https://github.com/sv-vibe/clearml-yolo/commit/60f77a8c77c29126e829825edee61ca2f40afa9c))

### Testing

- **runtime**: Cover metadata subprocess and allocator boundaries
  ([`5c1b834`](https://github.com/sv-vibe/clearml-yolo/commit/5c1b834d809fabf5c677c68141793a73236103ac))

- **runtime**: Cover reserve device and equality boundaries
  ([`3d62a0b`](https://github.com/sv-vibe/clearml-yolo/commit/3d62a0b44e47b29b974207b9ccbd4115ef0b5d82))

- **verification**: Close memory boundaries and record native acceptance
  ([`6fc969a`](https://github.com/sv-vibe/clearml-yolo/commit/6fc969a4ca61eb4fbf2fd8512c56230fd1887a17))


## v0.48.2 (2026-11-13)

### Bug Fixes

- **tests**: Use stable live identity and patch the native import seam
  ([`138fefc`](https://github.com/sv-vibe/clearml-yolo/commit/138fefc769355ced7d73d3f5543e97eec45f04f4))

- **workflow**: Preserve test history and release identities
  ([`ebdca09`](https://github.com/sv-vibe/clearml-yolo/commit/ebdca09ee0e810e801097e5c5196a8ff117b50e0))

### Documentation

- Record architecture reduction verification
  ([`9cd8a71`](https://github.com/sv-vibe/clearml-yolo/commit/9cd8a71903f93582fdb609c88d09f09aaac5f497))

- Record consolidation verification and review
  ([`ef49c00`](https://github.com/sv-vibe/clearml-yolo/commit/ef49c00556e1b982b354eb63ec79e54577029344))

- Record custom skill review and verification
  ([`de8846a`](https://github.com/sv-vibe/clearml-yolo/commit/de8846a2098066048cdcfdd3cd069530785c4af9))

- Record integrated release verification
  ([`621db09`](https://github.com/sv-vibe/clearml-yolo/commit/621db09c36fba849c601206b86612b3fad260ecc))

- Record persistent helper verification
  ([`174178b`](https://github.com/sv-vibe/clearml-yolo/commit/174178b0657ee75d8e21edfd3adfc156bf95d51b))

- Record workflow cleanup verification
  ([`0110404`](https://github.com/sv-vibe/clearml-yolo/commit/01104044fd2eb74509d8c30efe906586dac764d6))

- Record workflow simplification verification
  ([`36e9c47`](https://github.com/sv-vibe/clearml-yolo/commit/36e9c471a023a8bed9e8ff12dbbf8d6ea0d4f027))

- Simplify custom skills and remove relative links
  ([`871c243`](https://github.com/sv-vibe/clearml-yolo/commit/871c243f054b0224a470b04072ea10c2925b09a3))

### Refactoring

- Replace architecture scanners with native checks and product tests
  ([`460212f`](https://github.com/sv-vibe/clearml-yolo/commit/460212f2ddd2069aaf8d852d8f12dcba642a8b5f))

- **tooling**: Expose development tools in the root Taskfile
  ([`2f72db9`](https://github.com/sv-vibe/clearml-yolo/commit/2f72db95e32817cd5a1b06a1be68b7fae9568aed))

- **tooling**: Extract inline Python into persistent scripts
  ([`9c32fcd`](https://github.com/sv-vibe/clearml-yolo/commit/9c32fcde8d5b93380689fca543c83c2e6a0065a6))

- **workflow**: Consolidate skills and reviewed verification
  ([`3508e72`](https://github.com/sv-vibe/clearml-yolo/commit/3508e725d06c237c671a0bb7d2de3b67acc740b9))

- **workflow**: Route verification by changes and automate release mechanics
  ([`34f3b6c`](https://github.com/sv-vibe/clearml-yolo/commit/34f3b6c203718799b6ee92f2262643a124938c74))

### Testing

- Adapt weight settings fixtures to ordinary imports
  ([`1e9ff38`](https://github.com/sv-vibe/clearml-yolo/commit/1e9ff3827f39c7c8132d4f0bb4ca3ce39a26a32f))


## v0.48.1 (2026-11-13)

### Bug Fixes

- Recover original model population counts across splits
  ([`71d03e8`](https://github.com/sv-vibe/clearml-yolo/commit/71d03e85f79ad1824c75989452f9c63934d7d81f))


## v0.48.0 (2026-11-12)

### Bug Fixes

- **hooks**: Never fail the session-start status hooks
  ([`b7be5e6`](https://github.com/sv-vibe/clearml-yolo/commit/b7be5e64cd2ca93987699bed9cac2f94bc4f9643))

- **infra**: Own test environments and architecture checks through Task
  ([`85690ef`](https://github.com/sv-vibe/clearml-yolo/commit/85690ef87e7b9d8fd2f6e11efc167a1f4685a441))

- **infra**: Run lifecycle signal traps under Bash
  ([`7ea962c`](https://github.com/sv-vibe/clearml-yolo/commit/7ea962caffc44adce5e973e71291d04d90589a68))

- **mutation**: Always add importing tests to the testmon selection
  ([`c3bd8ff`](https://github.com/sv-vibe/clearml-yolo/commit/c3bd8ff0e772c3d1d2358abe098ae9895bae59c5))

- **mutation**: Kill the group after an interrupted grace wait
  ([`0ce861f`](https://github.com/sv-vibe/clearml-yolo/commit/0ce861f6abe2e025a48ca6ee15c725f9b4a0f145))

- **mutation**: Narrow test selection to node ids and harden the stop path
  ([`98ff61a`](https://github.com/sv-vibe/clearml-yolo/commit/98ff61a2853869fc70a5b958b1b53b3cc3429c80))

- **mutation**: Select tests per change and stop stray descendants
  ([`6dfd98c`](https://github.com/sv-vibe/clearml-yolo/commit/6dfd98c0d7475541b2a71ef3af81fd1d0a91f535))

- **tests**: Defer on a stopped API server and refuse a foreign active run
  ([`84ab40d`](https://github.com/sv-vibe/clearml-yolo/commit/84ab40dd9c670737d7d3ec51180004906a6a9038))

- **tests**: Give GPU live suites the tagged stand credentials
  ([`d10840c`](https://github.com/sv-vibe/clearml-yolo/commit/d10840c3e81103193ada800e140e56c3ee797bc1))

- **tests**: Keep kubectl config errors permanent and guide corrupt run tags
  ([`234d9a3`](https://github.com/sv-vibe/clearml-yolo/commit/234d9a360cadc333d5e7306714ed9ddcab1fb172))

- **verification**: Enforce coverage and strict unreached outcomes
  ([`5014b88`](https://github.com/sv-vibe/clearml-yolo/commit/5014b882a1b5ef211289f562370b2ed41e03bfeb))

### Build System

- Add changed-function mutation driver and Task stage
  ([`26f45d4`](https://github.com/sv-vibe/clearml-yolo/commit/26f45d425805d22feddb2fe4cac38dfd53ee0084))

- Add infra-check, integration and acceptance tasks
  ([`4b7a27f`](https://github.com/sv-vibe/clearml-yolo/commit/4b7a27fb1f25be4a3bf1e3af92b9efb81b53e5da))

- Add Task command owner and verification foundation
  ([`a5307f9`](https://github.com/sv-vibe/clearml-yolo/commit/a5307f98d9b3c0081d73d709bceaa84874b0d1df))

- Derive the mutmut scope from each change
  ([`220eade`](https://github.com/sv-vibe/clearml-yolo/commit/220eaded2c1b395d12159c9d4c4d2ef1e742f6e5))

- Resolve external packages from a local wheelhouse (R15)
  ([`e400fdf`](https://github.com/sv-vibe/clearml-yolo/commit/e400fdfd5b347c3da1918ad42482b85f3ae84515))

- **deps**: Declare psutil for the mutation driver
  ([`2af6e19`](https://github.com/sv-vibe/clearml-yolo/commit/2af6e19d6cfd869d43cb3b49b70c6b7cca973da5))

- **deps**: Lock external packages from a local wheelhouse
  ([`adaaacc`](https://github.com/sv-vibe/clearml-yolo/commit/adaaacc80a2240732e242ce0e9061da08e2a95c6))

- **hooks**: Run Task verification through worktree-aware hooks
  ([`7e4026f`](https://github.com/sv-vibe/clearml-yolo/commit/7e4026f88ad0ea3b3a7e6b36ce583054566c328c))

- **release**: Version the lockfile and guard release commits
  ([`772b868`](https://github.com/sv-vibe/clearml-yolo/commit/772b868d5b4a0f9b1e014c62143a2ffe190afe4f))

- **task**: Defer GPU outages and stage local-deps builds
  ([`d615251`](https://github.com/sv-vibe/clearml-yolo/commit/d61525119f79ac7a49587c6781cd199fb6b46e0c))

### Chores

- Report parallel work at agent session start
  ([`23d91a7`](https://github.com/sv-vibe/clearml-yolo/commit/23d91a79f384d1d7ba3eec9665207743ec9555e4))

### Documentation

- Align live, mutation and setup guidance with feature 011
  ([`e11124f`](https://github.com/sv-vibe/clearml-yolo/commit/e11124f1f7a32fafe538c9fc41ebd29c6479bac8))

- Complete the live evidence and note capture and adopted smoke reruns
  ([`341bd78`](https://github.com/sv-vibe/clearml-yolo/commit/341bd78c379db5b85a2256e157a06c055f6ae78f))

- Describe local wheelhouse setup and final verification stages
  ([`44c92d1`](https://github.com/sv-vibe/clearml-yolo/commit/44c92d122e24ed89164d76f5b96c65d44f92ed8e))

- Describe node-level mutation selection and GPU deferral accurately
  ([`830823a`](https://github.com/sv-vibe/clearml-yolo/commit/830823a7fb50d03d2481f7306b894affb1e39135))

- Describe Task stages, acceptance tiers and the flock release
  ([`83c3ae3`](https://github.com/sv-vibe/clearml-yolo/commit/83c3ae35765899dc84f53fd5b243211c76dad83a))

- Describe the project-owned test environment instead of the shared stand
  ([`d8d786d`](https://github.com/sv-vibe/clearml-yolo/commit/d8d786ddd2d5eb99460fe9386a90773da770c34a))

- Keep the cy-queue DDP matrix on a tagged run
  ([`1bc5637`](https://github.com/sv-vibe/clearml-yolo/commit/1bc5637ffba076b138fa05029205d0718b2be6f3))

- Point entry guidance at the wheelhouse setup and locked stages
  ([`9e73129`](https://github.com/sv-vibe/clearml-yolo/commit/9e731296aa9eeb6567c21268008aa1cf6b53221c))

- Read only the environment identifier from the record
  ([`abf6deb`](https://github.com/sv-vibe/clearml-yolo/commit/abf6deb7cb6de5c6cb87e97382e9da8234b64659))

- Reconcile DDP evidence cleanup and mutation exclusions
  ([`b1fd816`](https://github.com/sv-vibe/clearml-yolo/commit/b1fd816bfbdda48e4d06f662405505a5fb73366e))

- Record the wheelhouse release decision and moved test links
  ([`728bff5`](https://github.com/sv-vibe/clearml-yolo/commit/728bff5d0fbb5435f6687e472d793d783a8481c5))

- Require only a minimum CY version in the queue
  ([`aa7983d`](https://github.com/sv-vibe/clearml-yolo/commit/aa7983d7b7138f549923730898b846ba4e9bb9c1))

- **batch**: Narrow T009 evidence to what the runs observed
  ([`39ca58f`](https://github.com/sv-vibe/clearml-yolo/commit/39ca58f594e12805eb9c20d1328884867a3a4e53))

- **batch**: Record acceptance on the project's own test infrastructure
  ([`23f1a0b`](https://github.com/sv-vibe/clearml-yolo/commit/23f1a0b7bb46977e5c5d3cfcb8709e5a57d49de5))

- **batch**: Record clean-tip acceptance evidence
  ([`5c87700`](https://github.com/sv-vibe/clearml-yolo/commit/5c87700827e622248b2e2b4890370b74c1ecc08a))

- **batch**: Record native GPU estimation and training lookup (T009)
  ([`2519a7d`](https://github.com/sv-vibe/clearml-yolo/commit/2519a7d5cd537921488cad2cb7c0a2140bc3d1d9))

- **batch**: Record the final hook pipeline after the native GPU evidence
  ([`692cf5d`](https://github.com/sv-vibe/clearml-yolo/commit/692cf5dba22e2e8de05b90a5654a5272d5e2fe04))

- **constitution**: Amend Principle IV for Task stages (9.0.2)
  ([`78734c5`](https://github.com/sv-vibe/clearml-yolo/commit/78734c5c6a254e6b1ab7717b9ec200156adc75f2))

- **constitution**: Keep the Principle IV amendment wording-only
  ([`051912a`](https://github.com/sv-vibe/clearml-yolo/commit/051912a636d14386de623cc5a397093815e3d86b))

- **infra**: Record Task lifecycle acceptance and review
  ([`d42d69f`](https://github.com/sv-vibe/clearml-yolo/commit/d42d69f12ee8be669f25f6eb1749a57be975add2))

- **skills**: Add verification, release, mutation and live-test skills
  ([`af8c102`](https://github.com/sv-vibe/clearml-yolo/commit/af8c1020b369840b327601f80265d3ab575d6dfe))

- **skills**: Align verification skills with the final workflow
  ([`8c95fc2`](https://github.com/sv-vibe/clearml-yolo/commit/8c95fc2ec76cbb7e5f7b0d9952ab130382449590))

- **spec**: Add verification and release migration tasks
  ([`441af51`](https://github.com/sv-vibe/clearml-yolo/commit/441af5111d0936573cce7eecb0a0dd53ac7679e6))

- **spec**: Align feature 011 artifacts with the local wheelhouse design
  ([`78732ef`](https://github.com/sv-vibe/clearml-yolo/commit/78732efb80310e8a3b461cdad566b6634d4a536d))

- **spec**: Plan verification and release workflow migration
  ([`3b354c8`](https://github.com/sv-vibe/clearml-yolo/commit/3b354c8a6740a4ffa2e936f6d4f759a5ac0feb12))

- **spec**: Record identity footer GPU and browser acceptance
  ([`e05f4f6`](https://github.com/sv-vibe/clearml-yolo/commit/e05f4f685f956e831b9f6aa3d85db8a15e46332e))

- **spec**: Record override exemption and execution constraints
  ([`82cee63`](https://github.com/sv-vibe/clearml-yolo/commit/82cee63a5e95e69f59537dc74e0c4a7dfec5c7ae))

- **spec**: Specify verification and release workflow migration
  ([`1d8960e`](https://github.com/sv-vibe/clearml-yolo/commit/1d8960ebea20cc63f48a530e4757e33311a12d8d))

- **specs**: Cite this history's commits in the paired-check evidence
  ([`6861814`](https://github.com/sv-vibe/clearml-yolo/commit/68618141498d9005b44c8aecc8d3633b232ae05d))

- **specs**: Guard environment teardown against foreign namespaces
  ([`3b2c853`](https://github.com/sv-vibe/clearml-yolo/commit/3b2c853d101e626476fdfd48379e02087f7ff7c2))

- **specs**: Keep adoption checks away from the user's ClearML
  ([`9b2b90a`](https://github.com/sv-vibe/clearml-yolo/commit/9b2b90a51c5593506c95b8d2d7940f2740504063))

- **specs**: Limit setup-failure deletion to created namespaces
  ([`373685e`](https://github.com/sv-vibe/clearml-yolo/commit/373685e7f42f37ba8ade073b323a9cb9353f5a17))

- **specs**: Record clean-tip change acceptance on the own environment
  ([`72a892c`](https://github.com/sv-vibe/clearml-yolo/commit/72a892c73a6291884e6e786594e08ed0faeab43a))

- **specs**: Record the analyze outcome for own test infrastructure
  ([`96b5ce4`](https://github.com/sv-vibe/clearml-yolo/commit/96b5ce41fe2b37f4dc9e96e1ff4d66bc507840e5))

- **specs**: Record the full third analyze pass
  ([`64f0a0e`](https://github.com/sv-vibe/clearml-yolo/commit/64f0a0ed038f7d40a3255020d7a16c3b8406c098))

- **specs**: Record the live acceptance and the paired check with batch sizes
  ([`bf3d46f`](https://github.com/sv-vibe/clearml-yolo/commit/bf3d46f0a031c0f41445997284c57be03153e673))

- **specs**: Resolve the analyze findings on constitution and wording
  ([`7eb6c16`](https://github.com/sv-vibe/clearml-yolo/commit/7eb6c1630b9360a9b103762d652b3557625b2e0a))

- **specs**: Separate record and command-line cases of the teardown guard
  ([`ae9289d`](https://github.com/sv-vibe/clearml-yolo/commit/ae9289da917b692b73dba744c5a0069f2a20e7c0))

- **specs**: Settle environment selection and teardown ownership
  ([`e27feb7`](https://github.com/sv-vibe/clearml-yolo/commit/e27feb754b95ce6be1c154569a7379239e64593d))

- **specs**: Specify own Kubernetes test infrastructure
  ([`730b575`](https://github.com/sv-vibe/clearml-yolo/commit/730b5753bce4face26736ffed3439e0efec09d4d))

- **specs**: Specify the documented paired check and record its blocker
  ([`637870a`](https://github.com/sv-vibe/clearml-yolo/commit/637870a3001067cd9eaa6e9aaa8c2b9e47f1177e))

- **specs**: Trace SC-003 and SC-008 to their tasks
  ([`78d4422`](https://github.com/sv-vibe/clearml-yolo/commit/78d442204ec0880db00fc2cb42dbbfcc77473267))

- **specs**: Update paired-check evidence after the message rewrite
  ([`89bc9d8`](https://github.com/sv-vibe/clearml-yolo/commit/89bc9d8cd5b6534fea7f657d9bc2e3008e2a624f))

- **specs**: Use the cy-it- namespace prefix and define session adoption
  ([`bea2f9c`](https://github.com/sv-vibe/clearml-yolo/commit/bea2f9cebfe445c13b66074f0db670a53646c999))

- **specs**: Wire session adoption through the contract and tasks
  ([`7997340`](https://github.com/sv-vibe/clearml-yolo/commit/7997340589a8962b0165289898f80e1d01513fb6))

### Features

- **batch**: Use editable GPU table and discover small batches
  ([`c45b838`](https://github.com/sv-vibe/clearml-yolo/commit/c45b8388d6231fe6426075d72c0623c03f3d0dd3))

- **skills**: Run agent live runs on the project's own test environment
  ([`d1bdc99`](https://github.com/sv-vibe/clearml-yolo/commit/d1bdc9972715b1278c8f2d41c81d78a715da2851))

- **tests**: Deploy the live tests' own Kubernetes test environment
  ([`6a13ab1`](https://github.com/sv-vibe/clearml-yolo/commit/6a13ab142772d0403736cbca3f53ba1f0d59f6cb))

### Testing

- Add live-run lifecycle, tiered live suites and CPU stand smoke
  ([`2debcad`](https://github.com/sv-vibe/clearml-yolo/commit/2debcadc49b536f3b0a801d9b76a007a4009d3da))

- Keep path-less GPU selections and run live tests in one process
  ([`0c42008`](https://github.com/sv-vibe/clearml-yolo/commit/0c42008bfc164b084f1283a6e1feeb64192bc650))

- **batch**: Align compatibility fixtures with new estimator contract
  ([`c517bc6`](https://github.com/sv-vibe/clearml-yolo/commit/c517bc670cca43275117197a97341003da808a49))

- **batch**: Harden device and persisted provenance regressions
  ([`2644270`](https://github.com/sv-vibe/clearml-yolo/commit/26442702889156efa15a6a4a1b7dbcef4578395d))


## v0.47.0 (2026-11-09)

### Bug Fixes

- **hooks**: Dispatch pytest once per selected change
  ([`18c4c28`](https://github.com/sv-vibe/clearml-yolo/commit/18c4c28868a4cb7a1fdb230a929f91a43eb254f0))

- **hooks**: Verify interpreter selection changes
  ([`9deab31`](https://github.com/sv-vibe/clearml-yolo/commit/9deab311f71947eef651c723efc92f0af56557cb))

- **skills**: Restore archived release-030 evidence bytes
  ([`34166df`](https://github.com/sv-vibe/clearml-yolo/commit/34166dfc172959ba6553231ae5f17846598bf4ac))

### Build System

- **deps**: Require report-generator 0.2.0
  ([`d3003eb`](https://github.com/sv-vibe/clearml-yolo/commit/d3003eb265d2434f4289938e11ed6337d281ed7e))

### Chores

- Drop release fixtures and the portable skill stage
  ([`cfa32b0`](https://github.com/sv-vibe/clearml-yolo/commit/cfa32b012704cbbcf0ab3c0b3763471ff1cdba10))

- Remove documentation-specific tests and checks
  ([`83fd324`](https://github.com/sv-vibe/clearml-yolo/commit/83fd3247ad45ac33ef09fe8ab5a729aa4e753d13))

- **hooks**: Scope checks and make releases explicit
  ([`7301884`](https://github.com/sv-vibe/clearml-yolo/commit/73018845d21ab0d1af239ea81690511324cda2b4))

- **tooling**: Consolidate agent and verification policies
  ([`6f95698`](https://github.com/sv-vibe/clearml-yolo/commit/6f9569852d4889d443c9d929da78e6f25ae419f7))

### Code Style

- Apply Ruff formatting
  ([`4a090c6`](https://github.com/sv-vibe/clearml-yolo/commit/4a090c6e42dce662ffda1c20e2f8cbb0c835e27d))

### Documentation

- Clarify domain boundaries and preserve specification meaning
  ([`e50b5ba`](https://github.com/sv-vibe/clearml-yolo/commit/e50b5ba4e61c2471afd13eeb70795665d9a8fab6))

- Clarify import contract verification scope
  ([`1033fbd`](https://github.com/sv-vibe/clearml-yolo/commit/1033fbd525d9b9bda8676cd4036753796b3c7699))

- Consolidate specifications into functional descriptions
  ([`5db52aa`](https://github.com/sv-vibe/clearml-yolo/commit/5db52aa5b16e8e62d94478e7f46444e237ca26ab))

- Define self-contained functional behavior
  ([`6828d12`](https://github.com/sv-vibe/clearml-yolo/commit/6828d12ba88cfb2784c19133a366d86e87593de6))

- Fix dangling references after spec reset
  ([`0cee994`](https://github.com/sv-vibe/clearml-yolo/commit/0cee994912616218cef599d2b60e7801409f4970))

- Reconcile contracts after branch consolidation
  ([`d7d5ec0`](https://github.com/sv-vibe/clearml-yolo/commit/d7d5ec02c168a4b831882b8767219677a64e5aab))

- Regenerate customization tutorial HTML
  ([`f4ae187`](https://github.com/sv-vibe/clearml-yolo/commit/f4ae187d0094000d52277a61ff9b2226837fa12a))

- Remove withdrawn cy-docs status entry
  ([`dfe2b0d`](https://github.com/sv-vibe/clearml-yolo/commit/dfe2b0de28266e2bdbf66a2ae5e194098c8004e8))

- Replace progress records with fresh product specifications
  ([`764bb29`](https://github.com/sv-vibe/clearml-yolo/commit/764bb290e6fc80b44ae4a9d49d80a065004f54d1))

- Restore missing specification guarantees
  ([`53044ed`](https://github.com/sv-vibe/clearml-yolo/commit/53044ed2572f44aafa3fa0bf05eb1a386c533892))

- Restore retained release fixture reference
  ([`467ad2d`](https://github.com/sv-vibe/clearml-yolo/commit/467ad2d62894bbba9e16835b68db83c103f5e3c0))

- **bugs**: Record the CY 0.46.2 release and paired queue check
  ([`b90eaf9`](https://github.com/sv-vibe/clearml-yolo/commit/b90eaf9f9c71486beacb26a14f560bed37c94676))

- **bugs**: Record the unverified post-restart sysmem fallback probe
  ([`1e79055`](https://github.com/sv-vibe/clearml-yolo/commit/1e79055163493777bef88da599d31a85d0c2dc79))

- **plans**: Add the verification-from-zero plan and supersede WP1, WP2b and WP4
  ([`34d54be`](https://github.com/sv-vibe/clearml-yolo/commit/34d54bef57ca10bb77ec8ec055c5ae097cc1df92))

- **skills**: Move ClearML environment guidance into the project
  ([`ee6b489`](https://github.com/sv-vibe/clearml-yolo/commit/ee6b4898cc4c80f77dd3d6b9c345d92f209ad895))

- **spec**: Record identity footer verification ledger
  ([`b99b3c1`](https://github.com/sv-vibe/clearml-yolo/commit/b99b3c1deeb0290834047f292d384431a92fcd86))

- **spec**: Specify identity footer for Excel reports
  ([`7b68105`](https://github.com/sv-vibe/clearml-yolo/commit/7b68105fbb3bcd204eb7448a4e75a7fed3c20555))

### Features

- Remove cy-docs local documentation feature
  ([`9070cd7`](https://github.com/sv-vibe/clearml-yolo/commit/9070cd7e2febb5f66c57d8576a3f2f2945a8fe5b))

- **reporting**: Move workbook identity to a linked footer
  ([`dc3db2c`](https://github.com/sv-vibe/clearml-yolo/commit/dc3db2cf905c36c7b494103a02d263604784e99e))

### Refactoring

- Consolidate equivalent import contracts
  ([`834a337`](https://github.com/sv-vibe/clearml-yolo/commit/834a3372fb98b61a0acd4babe6d8759979795766))

### Testing

- Remove development tooling self-tests
  ([`1f18b4c`](https://github.com/sv-vibe/clearml-yolo/commit/1f18b4c15e80f208b96ba0fa0f0df3131250667b))

- Remove development tooling self-tests
  ([`d9a63da`](https://github.com/sv-vibe/clearml-yolo/commit/d9a63da6b5c78b38708482f2c7a623c836c4a878))

- Remove import-linter contract tests
  ([`2619b1d`](https://github.com/sv-vibe/clearml-yolo/commit/2619b1dcad0124c9a93bb6fb5f8a24e1a3c10616))

- Retain contracts for actual dynamic product imports
  ([`b98d985`](https://github.com/sv-vibe/clearml-yolo/commit/b98d98575507ad8ad256e526ec88a33221585ea8))


## v0.46.2 (2026-11-07)

### Bug Fixes

- **estimate**: Keep grouped and nvidia-smi failure evidence in batch trials
  ([`5ddee7f`](https://github.com/sv-vibe/clearml-yolo/commit/5ddee7fef685f73c813dbbe097af32fa8fa430d9))

### Documentation

- **bugs**: Correct selected-L sampling timings and plan prerequisites
  ([`f81cff1`](https://github.com/sv-vibe/clearml-yolo/commit/f81cff1bcf6c6a2c3aa336ae230935a927318595))

- **bugs**: Diagnose the selected-L telemetry loss as WSL GPU oversubscription
  ([`7814729`](https://github.com/sv-vibe/clearml-yolo/commit/7814729f3b9f9bb36c55dcb7b08d3b494c18bf87))

- **bugs**: Record fail-first and post-rebase evidence for the estimate diagnostics fix
  ([`bb9f285`](https://github.com/sv-vibe/clearml-yolo/commit/bb9f285da45de90d65d8abf64d4dd5e56fb6e08a))

- **bugs**: Record that WSL2 CUDA ignores the no-sysmem-fallback policy
  ([`c4b5b7a`](https://github.com/sv-vibe/clearml-yolo/commit/c4b5b7a7c3d898b7c79886099d3b2b40ab7fea40))

- **bugs**: Record the CY 0.46.1 release and paired queue check
  ([`dcdf6f6`](https://github.com/sv-vibe/clearml-yolo/commit/dcdf6f64f044615f4c2a097575aa68e4d0c3bdce))

- **bugs**: Record the W6 review and fix its evidence-record findings
  ([`eb51b5e`](https://github.com/sv-vibe/clearml-yolo/commit/eb51b5e5fcdc5c235b21a664e087fe43a0ddf49f))

- **plans**: Record landing fixups, retired corp-skills checkouts and T6.2
  ([`c938fb5`](https://github.com/sv-vibe/clearml-yolo/commit/c938fb5f8dfbbdb018e118cd1f53f6cb6a45945f))


## v0.46.1 (2026-11-07)

### Bug Fixes

- **deim**: Rebuild derived DINOv3 checkpoints that fail weights-only unpickling
  ([`2db6b81`](https://github.com/sv-vibe/clearml-yolo/commit/2db6b81dfe364759d6814a439c7c6882fa19b2a4))

### Build System

- **hooks**: Stop on changelog rewrite before heavy checks
  ([`9fee74b`](https://github.com/sv-vibe/clearml-yolo/commit/9fee74b7d25e1cd3d3542c0bc1dbf4dfa6779ba4))

### Documentation

- **ledger**: Correct WP0 reconciliation per verifier findings
  ([`6603c81`](https://github.com/sv-vibe/clearml-yolo/commit/6603c8186624c48789b82fd23ae942da0615437e))

- **ledger**: Reconcile WP0 boxes with existing evidence
  ([`6030379`](https://github.com/sv-vibe/clearml-yolo/commit/60303794149d227d6ca35b4dbfa60f94af2b0990))

- **plans**: Address WP6 review verification findings
  ([`bb59bc5`](https://github.com/sv-vibe/clearml-yolo/commit/bb59bc501786ae8424541b0d5f928842f72ffe7f))

- **plans**: Drop physical multi-GPU verification by user decision
  ([`cfcb398`](https://github.com/sv-vibe/clearml-yolo/commit/cfcb398866bd1c9c1a971d24c8e80a11392c07ba))

- **plans**: Plan completion of remaining work after CY 0.46.0
  ([`950eb4e`](https://github.com/sv-vibe/clearml-yolo/commit/950eb4e9b5fce93f02c386711373389bab94ebea))

- **plans**: Record independent review of agent-instruction refactor
  ([`4d0741d`](https://github.com/sv-vibe/clearml-yolo/commit/4d0741dfa2f1b0902eb3e751a1eb47603cbd5a01))

- **plans**: Tick Phase-1 remaining-work boxes after landing WP0, WP6 and WP2a
  ([`d36d01e`](https://github.com/sv-vibe/clearml-yolo/commit/d36d01e0a259835fbbda2fdff274fd6ed79e328b))

- **review**: Narrow WP2a verdict scope and add a rules lens
  ([`ef04bb6`](https://github.com/sv-vibe/clearml-yolo/commit/ef04bb659d508b9bdc97c990a8aa4cd56bbfc980))

- **review**: Record the d084dd2 fix review and the WP2a rules lens
  ([`d580d1d`](https://github.com/sv-vibe/clearml-yolo/commit/d580d1d1909a2438b1609ec716cd09c8addc8051))

- **review**: Record WP2a integrated source review verdicts
  ([`ad16a3f`](https://github.com/sv-vibe/clearml-yolo/commit/ad16a3ff2f44c29ae196c50ad19da8e97c5c080b))

- **specs**: Record 006 delivery state after CY 0.46.0 release
  ([`49a4eae`](https://github.com/sv-vibe/clearml-yolo/commit/49a4eaefbe4a193694224618fcc99c505e3840fc))

- **specs**: Record 011 commit, release-skip and delivery evidence
  ([`fc493e7`](https://github.com/sv-vibe/clearml-yolo/commit/fc493e72b0a00b357d100d3d98e089b66c251439))

- **specs**: Record resolved CY 0.46 paired delivery check
  ([`c67a7c8`](https://github.com/sv-vibe/clearml-yolo/commit/c67a7c858ede82d7a8ae72a218fed395acacb71d))


## v0.46.0 (2026-11-06)

### Build System

- Replace verify.py with plain prek hooks and cached pytest
  ([`3f2639a`](https://github.com/sv-vibe/clearml-yolo/commit/3f2639a348b268d1c7d122586b936c69e42412bf))

### Documentation

- Reconcile closure records and record work consolidation
  ([`c8b7956`](https://github.com/sv-vibe/clearml-yolo/commit/c8b79567f0d56bd3728ef4ef3a478298813532b3))

- **agents**: Refactor agent instructions and skills to current best practices
  ([`b15db17`](https://github.com/sv-vibe/clearml-yolo/commit/b15db172078b9ddb96d9a0e41082f479e0c9317b))

### Features

- **batch**: Add forced estimation and official HF DINOv3 weights
  ([`26749bb`](https://github.com/sv-vibe/clearml-yolo/commit/26749bb13a6bf5da641977fe9328fbf92a59a43c))


## v0.45.1 (2026-11-05)

### Bug Fixes

- Preserve training outcomes and report unavailable counts
  ([`9d2a2cd`](https://github.com/sv-vibe/clearml-yolo/commit/9d2a2cd4daa2c4e17447990fee3751f26fda7497))

### Documentation

- Record batch estimate listing release
  ([`a9eb053`](https://github.com/sv-vibe/clearml-yolo/commit/a9eb053fa763c628bfe32496379b3cc3a76f35d6))


## v0.45.0 (2026-11-04)

### Documentation

- Record verified instruction publication
  ([`d977c36`](https://github.com/sv-vibe/clearml-yolo/commit/d977c3621e18dd2061ed57a5c3fdba614109f31f))

- Standardize shared agent instruction discovery
  ([`10481c3`](https://github.com/sv-vibe/clearml-yolo/commit/10481c3ca5cd0a37076d387ff60bc138f2bbb424))

### Features

- **batch**: List models without saved estimates
  ([`276f9b3`](https://github.com/sv-vibe/clearml-yolo/commit/276f9b37263e49d2d8ce074bb06c48af59e53d6d))


## v0.44.8 (2026-11-02)

### Bug Fixes

- **runtime**: Scope batch worker cleanup to invocation descendants
  ([`77004f7`](https://github.com/sv-vibe/clearml-yolo/commit/77004f7215fe18f2f83d981ae873b2904dcc270d))

### Documentation

- Record native acceptance for batch cleanup release
  ([`7cf343f`](https://github.com/sv-vibe/clearml-yolo/commit/7cf343f40bdd1f8376b09cdf5d66ec4ce9926cac))

- Record verified aligned batch release
  ([`31df5a2`](https://github.com/sv-vibe/clearml-yolo/commit/31df5a26e857a8e54ff92ff28f5ec1a656d4d75d))


## v0.44.7 (2026-11-02)

### Bug Fixes

- **batch**: Align automatic search to eight per GPU
  ([`17b41a9`](https://github.com/sv-vibe/clearml-yolo/commit/17b41a9a3cc6cfb1176633a59c0b29b296403759))

### Documentation

- Record cleanup release verification
  ([`0cdc8d5`](https://github.com/sv-vibe/clearml-yolo/commit/0cdc8d59b600d013e18a0f1bb9d273d548225895))


## v0.44.6 (2026-11-01)

### Bug Fixes

- Simplify verification and stabilize native cleanup
  ([`c652bd7`](https://github.com/sv-vibe/clearml-yolo/commit/c652bd728ffa2f28955901ba4ed712f72da9dcdb))

### Documentation

- **weights**: Record DINOv3 publication acceptance
  ([`82a86fc`](https://github.com/sv-vibe/clearml-yolo/commit/82a86fcc855e1488ccc9c4b5009bfd56dfbd40a4))


## v0.44.5 (2026-10-31)

### Bug Fixes

- **weights**: Include licensed DINOv3 in bulk preparation
  ([`440012f`](https://github.com/sv-vibe/clearml-yolo/commit/440012f474f0e5791fe1fab16065e4e374f76fe4))

### Documentation

- **queue**: Document configurable GPU admission
  ([`366c750`](https://github.com/sv-vibe/clearml-yolo/commit/366c750cb7c46022ee99ef72abcbc502455003cb))

- **release**: Record verified batch search publication
  ([`3160f76`](https://github.com/sv-vibe/clearml-yolo/commit/3160f76f269b7c316e2842a201b9d51e55bbba79))


## v0.44.4 (2026-10-30)

### Performance Improvements

- **batch**: Accelerate capacity searches across idle GPUs
  ([`a39f085`](https://github.com/sv-vibe/clearml-yolo/commit/a39f085578c2decd3f8385f52ec1abb371112c2b))


## v0.44.3 (2026-10-30)

### Bug Fixes

- **batch**: Confirm smaller batches after numerical probe failures
  ([`e39a878`](https://github.com/sv-vibe/clearml-yolo/commit/e39a87852f4af9e3cef1b1dd885ce0e8c26efd32))


## v0.44.2 (2026-10-30)

### Bug Fixes

- **weights**: Persist absolute Ultralytics cache directory
  ([`6d8f17a`](https://github.com/sv-vibe/clearml-yolo/commit/6d8f17a2396c8ad760817c2ae3bafed007f4b80d))

### Documentation

- **weights**: Record final release and paired verification
  ([`8759774`](https://github.com/sv-vibe/clearml-yolo/commit/8759774d60582b6a29eedb6c5b7a333b9e72f8f8))


## v0.44.1 (2026-10-30)

### Bug Fixes

- **weights**: Download catalogue only from project releases
  ([`074262c`](https://github.com/sv-vibe/clearml-yolo/commit/074262c23de066f70160b16bdac1928278d75acf))

### Documentation

- Record weight release and paired verification
  ([`3a34590`](https://github.com/sv-vibe/clearml-yolo/commit/3a34590e12f4c25242ccac590535b8feee1c6bdc))


## v0.44.0 (2026-10-29)

### Documentation

- Record CY 0.43.0 release verification
  ([`32e173f`](https://github.com/sv-vibe/clearml-yolo/commit/32e173f8ab90cb11b170b13a9b2ba9a3c2839f81))

### Features

- **weights**: Restore catalogue from pinned GitHub releases
  ([`b61fc0c`](https://github.com/sv-vibe/clearml-yolo/commit/b61fc0c990802ed9718117a1d0a3183522212b86))


## v0.43.0 (2026-10-29)

### Documentation

- Record CY 0.42.0 release verification
  ([`09f76b7`](https://github.com/sv-vibe/clearml-yolo/commit/09f76b7cb8e55d055def6d776015b934fe54ff1c))

### Features

- Add local Russian configuration reference and tutorials
  ([`2d2ef38`](https://github.com/sv-vibe/clearml-yolo/commit/2d2ef38fd62812c1fa97d40761248eb3dc4e6972))


## v0.42.0 (2026-10-29)

### Documentation

- Record CY 0.41.0 release verification
  ([`dfce809`](https://github.com/sv-vibe/clearml-yolo/commit/dfce809735322e4039ba647b4c0af70822ea0ad4))

### Features

- Prepare model weights in native discovery caches
  ([`07b865e`](https://github.com/sv-vibe/clearml-yolo/commit/07b865e90b4f9903d718e124659ab2d8833b3eb3))


## v0.41.0 (2026-10-27)

### Documentation

- Confirm verification reuse release delivery
  ([`2189c06`](https://github.com/sv-vibe/clearml-yolo/commit/2189c0686d74482f9957f55cd8b84a205f1df727))

- Record verification reuse release evidence
  ([`57e4078`](https://github.com/sv-vibe/clearml-yolo/commit/57e4078e714fadb67d9f35594655dc8c05e71773))

- Require compatible CY and queue releases
  ([`eee1f09`](https://github.com/sv-vibe/clearml-yolo/commit/eee1f09a1e5d65da7fe9f7e6d9344f860596f5d7))

### Features

- Add batch estimation and native detector workflows
  ([`195ad07`](https://github.com/sv-vibe/clearml-yolo/commit/195ad072faff0d2deb365cc3830b19bccf8db98c))


## v0.40.0 (2026-10-24)

### Documentation

- Record custom augmentation release delivery
  ([`bd8e886`](https://github.com/sv-vibe/clearml-yolo/commit/bd8e886ee695229d90ebc885a7642e805d9dcd06))

### Refactoring

- Reduce runtime code and reuse release verification
  ([`ba910bc`](https://github.com/sv-vibe/clearml-yolo/commit/ba910bcbbc87b992ba7724f1b12507b6e4086792))

### Breaking Changes

- Remove clearml_yolo.adapters.runtime.supervision; use the active process_tree ownership and
  cancellation APIs.


## v0.39.0 (2026-10-24)

### Documentation

- Record portable training release delivery
  ([`59aed11`](https://github.com/sv-vibe/clearml-yolo/commit/59aed11e75ac70955a0fedcf548b2017182544b8))

### Features

- Support custom Albumentations and mosaic across detector models
  ([`efff512`](https://github.com/sv-vibe/clearml-yolo/commit/efff5127fe7284e0ef5513b341517547efcf9dcc))


## v0.38.0 (2026-10-23)

### Documentation

- Record Git workspace warning release delivery
  ([`1f7543a`](https://github.com/sv-vibe/clearml-yolo/commit/1f7543ad9426e56b8d46dce0db912edb1a81fc0c))

### Features

- Extract queue and support portable training
  ([`4a50b69`](https://github.com/sv-vibe/clearml-yolo/commit/4a50b69523ca02ac2c70e10a2581f0b7da5d7f42))


## v0.37.0 (2026-10-20)

### Documentation

- Record verified ground truth release delivery
  ([`c22c357`](https://github.com/sv-vibe/clearml-yolo/commit/c22c357a7a4c5115b4a042cac79e7e6c0ef9be54))

- Restrict distribution builds to debugging
  ([`ed80833`](https://github.com/sv-vibe/clearml-yolo/commit/ed80833b42cb5c2ea8e0a9d9bb7c6bead6c86f39))

### Features

- **cli**: Warn when experiment launches lack a Git working tree
  ([`e252b3e`](https://github.com/sv-vibe/clearml-yolo/commit/e252b3eeec7f50539870cca455c73696ac4933a9))


## v0.36.0 (2026-10-20)

### Documentation

- Consolidate historical specifications into stage-zero baseline
  ([`f62a552`](https://github.com/sv-vibe/clearml-yolo/commit/f62a552fa3cc8ec8ed351ec88f618b80dd801b11))

- Preserve reviewed history before stage-zero cutover
  ([`d94e9a0`](https://github.com/sv-vibe/clearml-yolo/commit/d94e9a06f8420d9649687767a054e8d050a27dd9))

- Record ground truth and dependency acceptance
  ([`49f9dbc`](https://github.com/sv-vibe/clearml-yolo/commit/49f9dbc953db8f3dc6166633733fe3abb58f9f80))

- Record verified cleanup and baseline delivery
  ([`cd56357`](https://github.com/sv-vibe/clearml-yolo/commit/cd56357c8e20325d3ee9fc4be2c07b1d9be9c8f9))

- **clearml**: Record sequential release verification
  ([`2797c98`](https://github.com/sv-vibe/clearml-yolo/commit/2797c98c8da408ccf9e9153928609a4691bf49af))

### Features

- Support ClearML ground truth and complete default dependencies
  ([`205c616`](https://github.com/sv-vibe/clearml-yolo/commit/205c61652a8bce39e4698c15815f74a730e2b023))

### Refactoring

- Remove orphaned helpers and prepare history baseline
  ([`d0d62e0`](https://github.com/sv-vibe/clearml-yolo/commit/d0d62e0a91ed75f1123bdc7d47d88b825109ac65))


## v0.35.0 (2026-10-19)

### Documentation

- **clearml**: Record integrated release review and native evidence
  ([`b199ab7`](https://github.com/sv-vibe/clearml-yolo/commit/b199ab7d97c910567036167281ef0130e30c82fd))

- **queue**: Record refresh isolation release verification
  ([`5957346`](https://github.com/sv-vibe/clearml-yolo/commit/5957346b141e44bde312cd6baccefca96ce2a8da))

### Features

- **clearml**: Publish accurate configuration and complete artifacts earlier
  ([`97bbb4d`](https://github.com/sv-vibe/clearml-yolo/commit/97bbb4d91c6eb60fd755093e38f5756137c31445))

- **clearml**: Stabilize experiment parameters and controller cache identity
  ([`6de3a57`](https://github.com/sv-vibe/clearml-yolo/commit/6de3a574c21afdef9716b586101e24a900558555))


## v0.34.1 (2026-10-19)

### Bug Fixes

- **queue**: Isolate private task refresh failures from monitoring
  ([`5fa060d`](https://github.com/sv-vibe/clearml-yolo/commit/5fa060d2998483507ca2ff4f18399911870851da))

### Documentation

- **queue**: Record user config and NFS release verification
  ([`84472d5`](https://github.com/sv-vibe/clearml-yolo/commit/84472d5e2e1970f58c3e9583bebd9718d7e8a4b1))


## v0.34.0 (2026-10-16)

### Documentation

- Record readable shared queue delivery
  ([`d4241af`](https://github.com/sv-vibe/clearml-yolo/commit/d4241af2e83924e9f6bdb00bc9f2f6ded8a296fb))

### Features

- **queue**: Support user config defaults and NFS coordination
  ([`7aad669`](https://github.com/sv-vibe/clearml-yolo/commit/7aad6693c3973cd0a2e03ca1d3973f89826d4bde))


## v0.33.0 (2026-10-16)

### Features

- **queue**: Add readable shared queues and reversible archives
  ([`2cfd28f`](https://github.com/sv-vibe/clearml-yolo/commit/2cfd28fad95beee33ea91e35fe31ec1359ab7163))

### Breaking Changes

- **queue**: Queue commands require CY_QUEUE_CONFIG. Scripts consuming mutation output must request
  --json. Configure all users and workers together, retaining existing metadata and coordination
  locations during migration.


## v0.32.1 (2026-10-16)

### Bug Fixes

- Extend ClearML finalization deadline to ten minutes
  ([`d40b6d0`](https://github.com/sv-vibe/clearml-yolo/commit/d40b6d001fdeca7bac764cce2a9460369c6a3091))

### Documentation

- Close unavailable external acceptance by user waiver
  ([`d5672d0`](https://github.com/sv-vibe/clearml-yolo/commit/d5672d09d1c397f9243e0275f0e57abc70ad6444))

- Record v0.32.0 verification and delivery
  ([`4f255d4`](https://github.com/sv-vibe/clearml-yolo/commit/4f255d46b9815746b113886f99ea0bdc8dde67d3))

### Testing

- Isolate documentation fixtures from enclosing Git hooks
  ([`54d0544`](https://github.com/sv-vibe/clearml-yolo/commit/54d0544bc4607de9bbd5fa36a7b97672be2045c5))


## v0.32.0 (2026-10-16)

### Documentation

- Record ClearML metadata release verification
  ([`eaf64da`](https://github.com/sv-vibe/clearml-yolo/commit/eaf64da52e844f18e0a01818a17642b95abb1b42))

### Features

- Validate documentation and preserve detection input identity
  ([`ec85bb6`](https://github.com/sv-vibe/clearml-yolo/commit/ec85bb6e395b5d15f39915c3eaabd9a799d20f97))


## v0.31.1 (2026-10-15)

### Bug Fixes

- **clearml**: Publish and verify task source metadata
  ([`1dbf9fd`](https://github.com/sv-vibe/clearml-yolo/commit/1dbf9fdc971d1c65eab490f1670cc7dca7cd84d3))

### Documentation

- Record ClearML metadata acceptance
  ([`7a84d01`](https://github.com/sv-vibe/clearml-yolo/commit/7a84d01d0bfa6bece068638a58d601d624cc28b3))

- Record GPU control release verification
  ([`f83d175`](https://github.com/sv-vibe/clearml-yolo/commit/f83d175b0a98dd369ca261a9b565c5d05c1edecf))


## v0.31.0 (2026-10-15)

### Documentation

- Record queue finalization release verification
  ([`f944a74`](https://github.com/sv-vibe/clearml-yolo/commit/f944a740b6f4da3599d17a7d44eda1d2dc49bc40))

### Features

- **queue**: Simplify GPU controls and fence freed reservations
  ([`d0f753e`](https://github.com/sv-vibe/clearml-yolo/commit/d0f753ea88c587744c02b2ea5a98d140f31249bb))

### Testing

- **queue**: Stabilize subprocess readiness checks
  ([`6aba5df`](https://github.com/sv-vibe/clearml-yolo/commit/6aba5dfd5b75041382543bee983b533cdd578d0d))

### Breaking Changes

- **queue**: Remove reason, token, force and worker threshold options; public GPU fields use
  physical indexes or short labels instead of full UUIDs.


## v0.30.2 (2026-10-15)

### Bug Fixes

- **queue**: Separate job completion from GPU supervision
  ([`6aaa3cf`](https://github.com/sv-vibe/clearml-yolo/commit/6aaa3cfe7c17ee0ccf99fdbaae389cc19d459dd7))

### Documentation

- Lead with training workflows and separate technical reference
  ([`ab17253`](https://github.com/sv-vibe/clearml-yolo/commit/ab1725360a340c0fd721f15b7c2ad1bc0da3a754))

- Record Python compatibility release delivery
  ([`fa0b232`](https://github.com/sv-vibe/clearml-yolo/commit/fa0b23257a4cbcf49ec1ecf963ecf9850290e1f2))

- Record queue logging release verification
  ([`77404c3`](https://github.com/sv-vibe/clearml-yolo/commit/77404c3aa50fd9e324d53dcf07a3b651f406653d))

- Record training guide master landing
  ([`9fc8b73`](https://github.com/sv-vibe/clearml-yolo/commit/9fc8b73bd78f98a1c853cdb48d9db65b2150a5f4))

- Record training guide verification and delivery
  ([`1024e3b`](https://github.com/sv-vibe/clearml-yolo/commit/1024e3b452ab06c03cff2ed3419117dd18784d10))


## v0.30.1 (2026-10-15)

### Bug Fixes

- Show queue worker activity by default
  ([`14e2659`](https://github.com/sv-vibe/clearml-yolo/commit/14e265989be650cc892ebef29520fb6571afa03c))


## v0.30.0 (2026-10-15)

### Documentation

- Record verified GPU controls and usage skill releases
  ([`f897138`](https://github.com/sv-vibe/clearml-yolo/commit/f897138890b60cd63933803fb2133293a2148496))

### Features

- Support Python 3.12.13 through 3.13
  ([`56750c0`](https://github.com/sv-vibe/clearml-yolo/commit/56750c09ea42260798b8d7f9f6302a7249b84d5c))

### Breaking Changes

- Python 3.12 releases older than 3.12.13 are no longer supported.


## v0.29.0 (2026-10-15)

### Documentation

- Align agent workflow with shared Python lifecycle
  ([`80e9fd0`](https://github.com/sv-vibe/clearml-yolo/commit/80e9fd0b65a85d4c89cce29645d7aff72f45216b))

- Maintain portable usage skill with feature changes
  ([`1074e60`](https://github.com/sv-vibe/clearml-yolo/commit/1074e60f349552f7222fd42affd74323f4abe5de))

- Record GPU controls release delivery and remaining remote acceptance
  ([`920dc69`](https://github.com/sv-vibe/clearml-yolo/commit/920dc69c47ce078e4997af7f20f28bb466ce8c61))

- Record Python workflow alignment delivery
  ([`2e70ea8`](https://github.com/sv-vibe/clearml-yolo/commit/2e70ea8cce152a09075342315f1836a9c257a8d1))

- Record verified multirun tag release
  ([`40e4d7e`](https://github.com/sv-vibe/clearml-yolo/commit/40e4d7e4a761568411c4f60502a1f48b20e7e4e1))

### Features

- Add physical GPU controls and DDP regression coverage
  ([`2f1f01a`](https://github.com/sv-vibe/clearml-yolo/commit/2f1f01a974a21a4174485c8319061ba40fb99437))


## v0.28.0 (2026-10-14)

### Documentation

- Record verified shared queue release 0.27.0
  ([`71fc502`](https://github.com/sv-vibe/clearml-yolo/commit/71fc5022dabdd1f2559799beba8fa57d74c3aae5))

### Features

- Group multirun tasks with a shared random tag
  ([`9b8085d`](https://github.com/sv-vibe/clearml-yolo/commit/9b8085d9c43705c38c9d3b1e7cb653fdf279e270))


## v0.27.0 (2026-10-13)

### Documentation

- Record verified cancellation release 0.26.2
  ([`0069eef`](https://github.com/sv-vibe/clearml-yolo/commit/0069eef0e026533d1ead14154a00796de837de16))

### Features

- Separate direct execution and add shared GPU queue
  ([`19af56d`](https://github.com/sv-vibe/clearml-yolo/commit/19af56d1ba487fba5a76320d9d6c56b1f94a42f2))


## v0.26.2 (2026-10-13)

### Bug Fixes

- Clean up detached model ranks on cancellation
  ([`55fb7fe`](https://github.com/sv-vibe/clearml-yolo/commit/55fb7feb7bf0b221c87bb5759d71df3906953116))

### Documentation

- Record static analysis release 0.26.1
  ([`a955884`](https://github.com/sv-vibe/clearml-yolo/commit/a955884ba0c22553e927447d4e7100ea46576eb5))


## v0.26.1 (2026-10-13)

### Bug Fixes

- **quality**: Tighten lint gates and decode text explicitly
  ([`c77e91e`](https://github.com/sv-vibe/clearml-yolo/commit/c77e91ebd08e717e752ac0173bfcb91abba500c6))

### Documentation

- Record verified GPU force release 0.26.0
  ([`d8a08e4`](https://github.com/sv-vibe/clearml-yolo/commit/d8a08e4096a493a0353f50d8825a28b35d4991cf))


## v0.26.0 (2026-10-13)

### Documentation

- Record GPU force source delivery verification
  ([`cb02194`](https://github.com/sv-vibe/clearml-yolo/commit/cb02194e4246367f0ef510badd24dd3619ab6874))

- Record GPU memory threshold release verification
  ([`2af899f`](https://github.com/sv-vibe/clearml-yolo/commit/2af899fdace2390b90c80470ef0e0493eebccfa4))

- Record shared extraction acceptance and delivery
  ([`51f3bd9`](https://github.com/sv-vibe/clearml-yolo/commit/51f3bd90f749de5e2f985314a0d51697b8ffa2fe))

- Require module architecture planning and acceptance
  ([`f3092a6`](https://github.com/sv-vibe/clearml-yolo/commit/f3092a6f2fdfa50cf4257c273afcc91fca84426b))

- Verify forced GPU execution and release readiness
  ([`2c30e6b`](https://github.com/sv-vibe/clearml-yolo/commit/2c30e6b266b1770ace8d403a46ca53d5f11fe93d))

### Features

- **gpu**: Force explicit devices and explain admission decisions
  ([`239e6af`](https://github.com/sv-vibe/clearml-yolo/commit/239e6af97cb297a086fc9bac408c0d2c900c1784))

### Refactoring

- Share evaluation statistics and workbook implementation
  ([`b4135a7`](https://github.com/sv-vibe/clearml-yolo/commit/b4135a77b1ca5d779d297e5484eec892e8205d1c))


## v0.25.0 (2026-10-12)

### Documentation

- Record YAML device serialization release verification
  ([`554db75`](https://github.com/sv-vibe/clearml-yolo/commit/554db75c03d91a8df37afb9453aba7ef6a0f2202))

### Features

- **gpu**: Make used-memory availability threshold configurable
  ([`21b0f8f`](https://github.com/sv-vibe/clearml-yolo/commit/21b0f8fa358214364edbe821d2508dd839e0c6bb))


## v0.24.2 (2026-10-12)

### Bug Fixes

- **config**: Serialize Hydra device lists as plain containers
  ([`e19084d`](https://github.com/sv-vibe/clearml-yolo/commit/e19084d6c3d466e9d0f2a38096cf037d901e5494))

### Documentation

- Record ownership and Torch compatibility release verification
  ([`647c66a`](https://github.com/sv-vibe/clearml-yolo/commit/647c66a58d237125859ac7c22e9907736c62401f))


## v0.24.1 (2026-10-12)

### Bug Fixes

- **runtime**: Restore file ownership boundaries and allow Torch 2.14
  ([`ab10542`](https://github.com/sv-vibe/clearml-yolo/commit/ab10542e1bd96ba15e5ba0110a4f629514444b69))

### Documentation

- Record multi-model release verification
  ([`42d0790`](https://github.com/sv-vibe/clearml-yolo/commit/42d0790c862275f136c406a8df2ba2dc0af9758a))


## v0.24.0 (2026-10-12)

### Documentation

- Record runtime isolation release verification
  ([`fad7b42`](https://github.com/sv-vibe/clearml-yolo/commit/fad7b42429bdfdd903525c7b741eda3fb73eadef))

### Features

- **models**: Add DEIMv2, RF-DETR and modern Faster R-CNN backends
  ([`b8d06d5`](https://github.com/sv-vibe/clearml-yolo/commit/b8d06d5ab6d13192c5908637f08478515760977e))


## v0.23.0 (2026-10-11)

### Documentation

- Record simultaneous GPU verification failure
  ([`c6bd4ad`](https://github.com/sv-vibe/clearml-yolo/commit/c6bd4ada28f634143eba356321cf01fe2cd26525))

- Record TRACE release verification
  ([`59171d2`](https://github.com/sv-vibe/clearml-yolo/commit/59171d2dd51223d1080b39fbb57405da357f6460))

### Features

- Restore controlled GPU scheduling and isolate runtime state
  ([`a60473b`](https://github.com/sv-vibe/clearml-yolo/commit/a60473b61c9b34c93fd3dffe51d9d4890ea5663a))


## v0.22.0 (2026-10-10)


## v0.21.1 (2026-10-10)

### Bug Fixes

- **report**: Present valid class counts below metric tables
  ([`887aa3a`](https://github.com/sv-vibe/clearml-yolo/commit/887aa3aefa8eba8ff362e537356ad9a778bc3a02))

### Documentation

- Record CPU DDP verification completion
  ([`6f5e31f`](https://github.com/sv-vibe/clearml-yolo/commit/6f5e31fff9a4f432d01b1f38b3a29886b135a97a))

- Record GPU waiting release completion
  ([`763464b`](https://github.com/sv-vibe/clearml-yolo/commit/763464b8388183578d715fc73fa48ee46f907a37))

- Record report layout verification
  ([`cfafea9`](https://github.com/sv-vibe/clearml-yolo/commit/cfafea99856ba620af28e8626d17611a1805c510))

### Features

- **observability**: Add readable opt-in TRACE diagnostics
  ([`5d76b00`](https://github.com/sv-vibe/clearml-yolo/commit/5d76b00857f63222a39f5f2b0b00bf774c29bbd2))

### Testing

- Cover native YOLO DDP with CPU ranks
  ([`7704ca0`](https://github.com/sv-vibe/clearml-yolo/commit/7704ca0a225a9f308b29df04b9421c0275c90971))


## v0.21.0 (2026-10-10)

### Chores

- Add zombie process listing helper
  ([`b69f6f8`](https://github.com/sv-vibe/clearml-yolo/commit/b69f6f8a4f5de7c5d7d15c395cdd4679b01f9d8f))

### Documentation

- Record clean architecture release verification
  ([`b59bb3f`](https://github.com/sv-vibe/clearml-yolo/commit/b59bb3f02076455ae477984e37da892bd3485c32))

- Record GPU queue removal verification
  ([`ecf76e0`](https://github.com/sv-vibe/clearml-yolo/commit/ecf76e082421aae4a6e039dae8bf3efd4fb363ff))

### Features

- Replace GPU queue with direct availability waiting
  ([`adef934`](https://github.com/sv-vibe/clearml-yolo/commit/adef934f58701da7c1e882f4fe23ca520d56306a))

### Breaking Changes

- FIFO reservations, queued workers and hydra/launcher=cy_queue are removed. Concurrent commands no
  longer reserve GPU capacity.


## v0.20.0 (2026-10-08)

### Documentation

- Record readable plot release verification
  ([`6454597`](https://github.com/sv-vibe/clearml-yolo/commit/6454597f85fc0ee2321ff171e895b56da6a0957d))

### Features

- Enforce clean architecture and Pandera validation
  ([`413a238`](https://github.com/sv-vibe/clearml-yolo/commit/413a238d5ad01aace737c94a79f59fbb3f8402bb))

### Breaking Changes

- Python modules moved to the new architecture packages; regenerate saved Hydra configuration and
  pass explicit workflow dependencies.


## v0.19.1 (2026-10-07)

### Bug Fixes

- Group readable current-model evaluation plots
  ([`8726fe7`](https://github.com/sv-vibe/clearml-yolo/commit/8726fe76648da0c43f6668412d976051bdf85c2c))

### Documentation

- Record model identity release verification
  ([`c827da6`](https://github.com/sv-vibe/clearml-yolo/commit/c827da6ebadfa20542607af54a01b37381641ad7))


## v0.19.0 (2026-10-07)

### Documentation

- Record error diagnostics release verification
  ([`cc05bb7`](https://github.com/sv-vibe/clearml-yolo/commit/cc05bb7b9d77eeffb474754e28c8b4c47973aadf))

### Features

- Identify source models on every dashboard and report
  ([`5492c54`](https://github.com/sv-vibe/clearml-yolo/commit/5492c54e0f59ed7e07a29ba8bd5a33a0f4616b25))

### Breaking Changes

- Inputs without stored model provenance require an explicit label.


## v0.18.1 (2026-10-06)

### Bug Fixes

- Preserve actionable error diagnostics across library
  ([`6487846`](https://github.com/sv-vibe/clearml-yolo/commit/64878469502efd0cec163f12f828670ec0312fd7))

### Documentation

- Record cache deduplication release verification
  ([`e3ad3f5`](https://github.com/sv-vibe/clearml-yolo/commit/e3ad3f5f4a7ea20c4aa5462cd6ff6a458aba95e7))


## v0.18.0 (2026-10-06)

### Documentation

- Clarify release push verification
  ([`360a9ee`](https://github.com/sv-vibe/clearml-yolo/commit/360a9ee5b372ec931364dfd50181ee18dd5ebcc5))

- Record local dependency release verification
  ([`d333741`](https://github.com/sv-vibe/clearml-yolo/commit/d333741f8455eb572e031d1530c61bbe441d32fb))

### Features

- Add safe reflink image cache deduplication command
  ([`56d1cf5`](https://github.com/sv-vibe/clearml-yolo/commit/56d1cf503d383da1d2428d9e4bcbb41866957b1f))


## v0.17.1 (2026-10-06)

### Bug Fixes

- **deps**: Use local dependency copies instead of submodules
  ([`2074371`](https://github.com/sv-vibe/clearml-yolo/commit/20743715c7a7459e099008a8d8d1189ca925b120))

### Documentation

- Record YAML quickstart minor release verification
  ([`65584b4`](https://github.com/sv-vibe/clearml-yolo/commit/65584b4041c602d772ff89a1b22587c63c535418))


## v0.17.0 (2026-10-06)

### Documentation

- Clarify baseline re-inference and FiftyOne inspection
  ([`c85cd0f`](https://github.com/sv-vibe/clearml-yolo/commit/c85cd0f159f6771348704632cb866949891f9284))

- Focus on configured cy usage and YAML examples
  ([`fb6d87b`](https://github.com/sv-vibe/clearml-yolo/commit/fb6d87be0a58e8a114e57ed8b865ae4fcf59fc1c))

- Focus README on cy quickstart and Ultralytics migration
  ([`51f0735`](https://github.com/sv-vibe/clearml-yolo/commit/51f0735135a773095e8c6261c5d7afbf3d458712))

- Make generated YAML the primary cy workflow
  ([`9fa85ec`](https://github.com/sv-vibe/clearml-yolo/commit/9fa85ec977aa92ef9a855574f8e04525ae0317ac))

- Record native FiftyOne evaluation release acceptance
  ([`09bc789`](https://github.com/sv-vibe/clearml-yolo/commit/09bc7890f71dbfc1957a38dcfdc51316f281ad61))

- Simplify Russian quickstart and explain automatic DDP requests
  ([`60dc332`](https://github.com/sv-vibe/clearml-yolo/commit/60dc332c3740028d3058d96ec5d3af63778360ec))


## v0.16.0 (2026-10-06)

### Documentation

- Record evaluation publication release acceptance
  ([`7fb6f15`](https://github.com/sv-vibe/clearml-yolo/commit/7fb6f15ee727b907d4545d5eca0bab627a69b59b))

### Features

- Publish native FiftyOne evaluation results and reports
  ([`27963dd`](https://github.com/sv-vibe/clearml-yolo/commit/27963dd141554809bc9714f3e5dc2e42a2dd17db))


## v0.15.0 (2026-10-05)

### Features

- Publish complete evaluation evidence and interactive plots
  ([`bbbbebd`](https://github.com/sv-vibe/clearml-yolo/commit/bbbbebd255afa1fd0e6880bf1aeb6700617652bf))


## v0.14.4 (2026-10-05)

### Bug Fixes

- **metrics**: Warn and drop invalid prediction geometry
  ([`7f37325`](https://github.com/sv-vibe/clearml-yolo/commit/7f373251636196124a5895e3fc088cea31597786))


## v0.14.3 (2026-10-05)

### Bug Fixes

- **compare**: Restore legacy ClearML artifact recovery
  ([`0396452`](https://github.com/sv-vibe/clearml-yolo/commit/039645259e8f65325c5c657967ed6249e64b850a))


## v0.14.2 (2026-10-05)

### Bug Fixes

- **reports**: Retain metrics for new and deleted classes
  ([`970323d`](https://github.com/sv-vibe/clearml-yolo/commit/970323decc0bf2e0a68091286ccdfdecda8f4ae7))


## v0.14.1 (2026-10-05)

### Bug Fixes

- **deps**: Require current metrics and report releases
  ([`9497da8`](https://github.com/sv-vibe/clearml-yolo/commit/9497da83f96e6895f6f0adc7ea71d058383bd7dd))


## v0.14.0 (2026-10-05)

### Bug Fixes

- Resolve reviewed tracking evaluation and queue defects
  ([`fc41aa0`](https://github.com/sv-vibe/clearml-yolo/commit/fc41aa021799970eb9d72bd91a357d0b816a4338))

### Documentation

- Use Sol orchestration and refresh GPU changelog
  ([`90379bd`](https://github.com/sv-vibe/clearml-yolo/commit/90379bdda6800f88b9cba9434e9693bd23b37975))

### Features

- **gpu**: Add user-wide FIFO experiment queue
  ([`fe4ed5e`](https://github.com/sv-vibe/clearml-yolo/commit/fe4ed5e625900ad12a2fce04dc538fea31647eef))

### Refactoring

- Remove legacy compatibility paths
  ([`727a2d0`](https://github.com/sv-vibe/clearml-yolo/commit/727a2d0a12f5dbe7ce21dd9a856eeec50ea2db2e))

### Breaking Changes

- Native-only training, historical checkpoint/threshold recovery, comparison overlays and legacy
  cache aliases are no longer supported.


## v0.13.2 (2026-10-02)

### Bug Fixes

- **clearml**: Restore task console logs
  ([`0366b65`](https://github.com/sv-vibe/clearml-yolo/commit/0366b6522821302dd1763d6072bd2210c7c40151))

- **publishing**: Keep visualization failures nonfatal
  ([`900c414`](https://github.com/sv-vibe/clearml-yolo/commit/900c414a7521acf4bc990b67b509b2321c6bc9ca))


## v0.13.1 (2026-10-02)

### Bug Fixes

- Narrow workspace cache ownership
  ([`ce4a882`](https://github.com/sv-vibe/clearml-yolo/commit/ce4a8829a9efdf4883412b36dd20faf8ba406111))


## v0.13.0 (2026-10-01)

### Features

- Contain workspace writes and export evaluation evidence as CSV
  ([`26b3b56`](https://github.com/sv-vibe/clearml-yolo/commit/26b3b56c18c7b3a9f7ce795c222a785a37fa2c9a))

### Testing

- Consolidate redundant regression tests
  ([`802f20c`](https://github.com/sv-vibe/clearml-yolo/commit/802f20c3cde61c62e4207434cca20d29f5fa9f70))


## v0.12.0 (2026-09-30)

### Features

- **release**: Generate changelog in commit hooks and releases
  ([`1e031dc`](https://github.com/sv-vibe/clearml-yolo/commit/1e031dc67ae9bfe6198be03ced52ae0b6cdaf966))


## v0.11.0 (2026-09-30)

### Documentation

- Record resolved config upload verification and release
  ([`812f1d1`](https://github.com/sv-vibe/clearml-yolo/commit/812f1d188ef842b164e4a1580c156f6cce04a2e6))

### Features

- **tracking**: Stream native ClearML training progress
  ([`4e2bd10`](https://github.com/sv-vibe/clearml-yolo/commit/4e2bd100e12012f74df5976b32fb10cffd08aa87))


## v0.10.0 (2026-09-30)

### Features

- **config**: Resolve configuration files before ClearML upload
  ([`5859f05`](https://github.com/sv-vibe/clearml-yolo/commit/5859f05e3ca853790ab5d8dcacffd9c4547614b7))


## v0.9.0 (2026-09-29)

### Features

- **tracking**: Reuse datasets and publish native ClearML models
  ([`99ad3db`](https://github.com/sv-vibe/clearml-yolo/commit/99ad3dbf47036fd70bb57e40b35dff3d7c1685ba))

### Breaking Changes

- **tracking**: Downloadable artifacts now follow the canonical CSV/XLSX inventory; best.pt is
  published as a native ClearML Output Model.


## v0.8.0 (2026-09-29)

### Features

- **config**: Derive task outputs and evaluate all dataset splits
  ([`c27274f`](https://github.com/sv-vibe/clearml-yolo/commit/c27274f2e41dc4da0a812a3ded3a4105937031d0))


## v0.7.0 (2026-09-29)

### Features

- **publishing**: Integrate default-enabled FiftyOne review layer
  ([`f95b698`](https://github.com/sv-vibe/clearml-yolo/commit/f95b6986c4ec7f77ff5466fd3e7b80f1edbfadb2))


## v0.6.0 (2026-09-29)

### Features

- **config**: Make detection settings explicit across native stages
  ([`6ac8eb9`](https://github.com/sv-vibe/clearml-yolo/commit/6ac8eb9a7984ac8368ab9fb35f48d8f9465ae72e))

### Breaking Changes

- **config**: Regenerate sparse native configuration examples. Default imgsz is 960, compile and nms
  are enabled, and incomplete native execution mappings are rejected.


## v0.5.0 (2026-09-29)

### Documentation

- Reconcile Spec Kit records with current implementation
  ([`8025e85`](https://github.com/sv-vibe/clearml-yolo/commit/8025e85c54b7f7d0dbbfcfdf771e37769b6a6691))

- Record release GPU verification
  ([`6b3c1b1`](https://github.com/sv-vibe/clearml-yolo/commit/6b3c1b12c2eb961dae6a734a1c5eab6115d4c952))

### Features

- **training**: Train from ground-truth CSV with local NDJSON and flat datasets
  ([`2be7620`](https://github.com/sv-vibe/clearml-yolo/commit/2be76204e6c7d75e0b15fac475f0374b6379fc0e))


## v0.4.0 (2026-09-28)

### Documentation

- Record verified 0.3.0 publication
  ([`89b5519`](https://github.com/sv-vibe/clearml-yolo/commit/89b55198918bbc103e5d11f632f614e934f3b326))

### Features

- **config**: Adopt native Ultralytics Hydra groups
  ([`8d64612`](https://github.com/sv-vibe/clearml-yolo/commit/8d646127bb2040f49aed4abb27fb702a489e5c95))

- **release**: Automate local semantic version tags
  ([`a585676`](https://github.com/sv-vibe/clearml-yolo/commit/a5856769bf48dc8c40debf990f13163ab4f5c5aa))


## v0.3.0 (2026-09-28)

### Bug Fixes

- Refuse a cfg file that is not a set of parameters
  ([`1289990`](https://github.com/sv-vibe/clearml-yolo/commit/1289990dd528e6aebe1f251625c7062208363183))

### Chores

- Finalize environment cleanup and metrics update
  ([`443d20c`](https://github.com/sv-vibe/clearml-yolo/commit/443d20c8735e8f90b2d99491005d2361540d8055))

- Upgrade ultralytics to 8.4.126 and re-sync the parameter files
  ([`225a3d5`](https://github.com/sv-vibe/clearml-yolo/commit/225a3d5fae1d40fddd838b61d63634d197ea20d9))

### Documentation

- Describe the ClearML stand as the agents' target and the run-tag conventions
  ([`9df8489`](https://github.com/sv-vibe/clearml-yolo/commit/9df8489af75f7d3cea34d401a2d5b7fe9f5a84a6))

- Say that a run names its ultralytics file by path
  ([`bf9f8e7`](https://github.com/sv-vibe/clearml-yolo/commit/bf9f8e7e9bcd0552b0df4dc5728d99a18063d78c))

### Features

- Deliver clearml-yolo 0.3.0 workflow
  ([`7d65fc3`](https://github.com/sv-vibe/clearml-yolo/commit/7d65fc3082904952a6aa6768dba25b739ac7af3a))

- Keep the albumentations pipeline in the ClearML experiment
  ([`24e56a7`](https://github.com/sv-vibe/clearml-yolo/commit/24e56a7b717e6bf3a40e20042a4631b218c17e55))

- Load a custom albumentations pipeline from JSON
  ([`7177bbe`](https://github.com/sv-vibe/clearml-yolo/commit/7177bbe4689c51c917fe2d777868791619f4ed36))

- Name an ultralytics file by path instead of mounting a group
  ([`a4dd6b6`](https://github.com/sv-vibe/clearml-yolo/commit/a4dd6b67f92aa810e392753defbf5b670ccd8a7a))

- Restore config examples and prepare 0.3.0 release
  ([`03f1d94`](https://github.com/sv-vibe/clearml-yolo/commit/03f1d94cf56a1422adb18d0cb6e1ded7c05a66c0))

- **agent**: Source the ClearML stand identity and mint a run tag for agent runs
  ([`41eabff`](https://github.com/sv-vibe/clearml-yolo/commit/41eabffd39505e79cd665507c3c0a40658bf3efd))

- **cy**: Honour a queue wait deadline and derive the ClearML project from the run tag
  ([`eb896c3`](https://github.com/sv-vibe/clearml-yolo/commit/eb896c3bc0965f4cc3bb8634156ea69977aacf59))

### Testing

- **pipeline**: Write the ground truth the baseline check runs behind
  ([`c670d8f`](https://github.com/sv-vibe/clearml-yolo/commit/c670d8fddbb175a2113bec919668fe7d0e23959b))


## v0.2.0 (2026-08-19)

### Bug Fixes

- Detect GPU occupancy on WSL, where NVML names nobody
  ([`11b560b`](https://github.com/sv-vibe/clearml-yolo/commit/11b560b029a23729a21c510963a82f889c7b19a6))

- Hand one card to one run, and give every run its own folder
  ([`c6b2652`](https://github.com/sv-vibe/clearml-yolo/commit/c6b2652173601c28957bb6f8f64399394ac7176f))

- Harden the ClearML comparison report against odd frames
  ([#6](https://github.com/sv-vibe/clearml-yolo/pull/6),
  [`f7ebf86`](https://github.com/sv-vibe/clearml-yolo/commit/f7ebf8694a0a1ea833d27664999591dcf4555b9c))

- Honour a named device at every stage, and name the precision outright
  ([`287680a`](https://github.com/sv-vibe/clearml-yolo/commit/287680a48d45dcb1644ed9a6df2aa91de6cbb732))

- Keep p-values exact and reject drifting excluded columns
  ([#2](https://github.com/sv-vibe/clearml-yolo/pull/2),
  [`b44ad75`](https://github.com/sv-vibe/clearml-yolo/commit/b44ad753730579bb1bea18f252b6d97f914be73a))

- Name the exclusion reasons and the pooled verdict honestly
  ([`90962ba`](https://github.com/sv-vibe/clearml-yolo/commit/90962bae3ca56d58efc08fb53e89a84a18af966a))

- Never let a missing methodology value render as nan
  ([#2](https://github.com/sv-vibe/clearml-yolo/pull/2),
  [`b44ad75`](https://github.com/sv-vibe/clearml-yolo/commit/b44ad753730579bb1bea18f252b6d97f914be73a))

- Read the pinned comparison contract, and count hypotheses not classes
  ([#6](https://github.com/sv-vibe/clearml-yolo/pull/6),
  [`f7ebf86`](https://github.com/sv-vibe/clearml-yolo/commit/f7ebf8694a0a1ea833d27664999591dcf4555b9c))

- Refuse a run that cannot finish, before it trains for an hour
  ([`18c26ef`](https://github.com/sv-vibe/clearml-yolo/commit/18c26efaf7480fafa1cf21bc754e608f433bf222))

- Reject a named checkpoint a run is about to train over
  ([`cd2b1c9`](https://github.com/sv-vibe/clearml-yolo/commit/cd2b1c99d69b7a428dce85143bea32472a42b556))

- Reject ground truth a name collision would silently merge
  ([#5](https://github.com/sv-vibe/clearml-yolo/pull/5),
  [`a8fabf5`](https://github.com/sv-vibe/clearml-yolo/commit/a8fabf58549354cb1035379fb8aaf46e2cc92847))

- Reject index labels that cannot carry the match-record join
  ([#4](https://github.com/sv-vibe/clearml-yolo/pull/4),
  [`581198d`](https://github.com/sv-vibe/clearml-yolo/commit/581198d4a5dbd25d8f19be857b4b3385dcc984d1))

- Reject missing detection flags instead of reading them as detected
  ([#1](https://github.com/sv-vibe/clearml-yolo/pull/1),
  [`c0f1667`](https://github.com/sv-vibe/clearml-yolo/commit/c0f1667fad8567f83bf53d3c01580f470ebeaecf))

- Resolve stage sub-configs to plain Python in the pipeline
  ([`2956ffe`](https://github.com/sv-vibe/clearml-yolo/commit/2956ffe8eca923c3a493acc707eca2028ed7b3cd))

- Say so when NVML refuses to name the processes on a card
  ([`db7b596`](https://github.com/sv-vibe/clearml-yolo/commit/db7b596cfd48be4ad4171378f5f3786ba877c22c))

- Size the batch on the card a stage was handed, not only on one it found
  ([`263c3c5`](https://github.com/sv-vibe/clearml-yolo/commit/263c3c5f6259d13c5170dd8c052d095b3a260842))

- Speed inference up by decoding off the main thread, not by batching
  ([`5902a34`](https://github.com/sv-vibe/clearml-yolo/commit/5902a34c6de372253e47d4a9980ab6c53b053eea))

- Stop Hydra's defaults list reaching a task as a keyword argument
  ([`379a0af`](https://github.com/sv-vibe/clearml-yolo/commit/379a0af2f49bc7432c861920460ff9b210118f82))

- Stop the comparison from resolving both sides to one model
  ([`6e0c5d4`](https://github.com/sv-vibe/clearml-yolo/commit/6e0c5d4d2bbabc3f3828c122a88a25f54176c939))

- Stop the comparison reusing another checkpoint's predictions
  ([`285d8ce`](https://github.com/sv-vibe/clearml-yolo/commit/285d8ce751ec993b7c1ee9d79d982ba207fb78d4))

### Chores

- Drop the obsolete augmentation fixture from .gitignore
  ([`4ed1a00`](https://github.com/sv-vibe/clearml-yolo/commit/4ed1a0052c120528a5e8bb92761d5dcd776bc3d7))

- Hold the layering with import contracts, and tighten ruff and mypy
  ([`367a773`](https://github.com/sv-vibe/clearml-yolo/commit/367a773f15628756f90169bfbed90902c4de6aa9))

- Release 0.2.0
  ([`360de1a`](https://github.com/sv-vibe/clearml-yolo/commit/360de1a2d82aa56c9b41dc6df58da5db95a76808))

### Documentation

- Anchor the drift-prone references this pass introduced
  ([`8ce102d`](https://github.com/sv-vibe/clearml-yolo/commit/8ce102db053c822a20d8e8ed150589a32f18ba20))

- Describe the manifest source and what dropping the decode-ahead cost
  ([`561e974`](https://github.com/sv-vibe/clearml-yolo/commit/561e9748f52e10d72865ad3e511e5f422c6422c6))

- Describe the shared keys, the new artifact names and the decode-ahead
  ([`d9ef857`](https://github.com/sv-vibe/clearml-yolo/commit/d9ef857e6ac79ec518b1a2783f2b22a931626973))

- Describe the ultralytics parameter files and their null rule
  ([`4f55a6f`](https://github.com/sv-vibe/clearml-yolo/commit/4f55a6f55223936604bd879c8befd7c896997d4d))

- Design ultralytics params as a config group of their own
  ([`beef983`](https://github.com/sv-vibe/clearml-yolo/commit/beef983ae66ab3421d2b822f1d6ecc91eb69d851))

- Document waiting, the reserve, cy-compare and the config folder
  ([`4013e91`](https://github.com/sv-vibe/clearml-yolo/commit/4013e91e7563707a8a55e30866653f5c498716ce))

- Hand each stage its shared values from code, not by interpolation
  ([`38888c7`](https://github.com/sv-vibe/clearml-yolo/commit/38888c7bcd157512f42cd9542a00e8bc4f47a539))

- Make the commands run, and name where a first run breaks
  ([`5fcbd6c`](https://github.com/sv-vibe/clearml-yolo/commit/5fcbd6ce714f7f52fa8a19c60d623563bf8081db))

- Name the prod model, the resolution and the split check once
  ([`ceee896`](https://github.com/sv-vibe/clearml-yolo/commit/ceee896d26139911833d6e7830168b2a5f1f86e4))

- Pin the predict confidence the key-union test cannot see
  ([`b9db308`](https://github.com/sv-vibe/clearml-yolo/commit/b9db308cb92ab9f8c2ce497d51cf74f8b3338de4))

- Plan the move from interpolations to values handed over in code
  ([`a588269`](https://github.com/sv-vibe/clearml-yolo/commit/a588269b7d0ae6cd6d0b6dbc658bc5e01e57d609))

- Record what implementation changed about the design
  ([`2be2219`](https://github.com/sv-vibe/clearml-yolo/commit/2be2219f5df58274be0f5a222913df4cc5f33500))

- Say that compile and FP16 are on by default here, off upstream
  ([`9d28ce0`](https://github.com/sv-vibe/clearml-yolo/commit/9d28ce045c3adf71eeddd569793e9526b36506c1))

- Say that the run hands each stage its shared values
  ([`a1eee37`](https://github.com/sv-vibe/clearml-yolo/commit/a1eee37c3cc6c99f477110b3f2d843571fa6da86))

- Say that two plain runs split seven and one, not evenly
  ([`79488b0`](https://github.com/sv-vibe/clearml-yolo/commit/79488b0aaa3e9b99660affba6843b727c357765a))

- Say what the full tests are here, and check the tools before trusting them
  ([`69c81f1`](https://github.com/sv-vibe/clearml-yolo/commit/69c81f1a39fb9d9b0323a0c70417bc8323cfd62a))

- Say what the two card bounds mean and where force gets you
  ([`6cada0e`](https://github.com/sv-vibe/clearml-yolo/commit/6cada0e43b9a1bd21cd9b6736e6f2c2fb7ce0a1d))

- Say where a run now refuses, and where it keeps the resolution it used
  ([`06170cb`](https://github.com/sv-vibe/clearml-yolo/commit/06170cb8141ab602ded0b7c9cb4f3e57769fce8e))

- Say where the batch comes from and what it moves
  ([`7757b5c`](https://github.com/sv-vibe/clearml-yolo/commit/7757b5cac457b0186c449fe407139aca9e640ccb))

- Say which run a card and a folder belong to
  ([`b6bee10`](https://github.com/sv-vibe/clearml-yolo/commit/b6bee106eec53862ab57045085c713fefebfef0d))

- Show the command-line form Hydra actually accepts
  ([`3412eb7`](https://github.com/sv-vibe/clearml-yolo/commit/3412eb7be80c37e0fa9a086dff3203c9f77c9ef6))

- Tell an old config folder's owner to re-dump it too
  ([`ac1878e`](https://github.com/sv-vibe/clearml-yolo/commit/ac1878efae339aa116d339f2130afc11d6fa278b))

### Features

- Add significance tests for per-class model comparison
  ([#1](https://github.com/sv-vibe/clearml-yolo/pull/1),
  [`c0f1667`](https://github.com/sv-vibe/clearml-yolo/commit/c0f1667fad8567f83bf53d3c01580f470ebeaecf))

- Bootstrap a confidence interval for the recall delta too
  ([#1](https://github.com/sv-vibe/clearml-yolo/pull/1),
  [`c0f1667`](https://github.com/sv-vibe/clearml-yolo/commit/c0f1667fad8567f83bf53d3c01580f470ebeaecf))

- Build the digital-metrics ground truth from a YOLO dataset yaml
  ([#5](https://github.com/sv-vibe/clearml-yolo/pull/5),
  [`a8fabf5`](https://github.com/sv-vibe/clearml-yolo/commit/a8fabf58549354cb1035379fb8aaf46e2cc92847))

- Give auto_gpu a floor, a ceiling and one batch
  ([`e82ad5b`](https://github.com/sv-vibe/clearml-yolo/commit/e82ad5b65d08af0b22fd508ec2990305c09bda1d))

- Give every run its own folder, and a queue that arbitrates the cards
  ([`183b283`](https://github.com/sv-vibe/clearml-yolo/commit/183b28395621e4f43f5f2db1c67e7d3648a4d8d6))

- Give the comparison, the ground truth and the defaults a way in
  ([`2ccaa03`](https://github.com/sv-vibe/clearml-yolo/commit/2ccaa03bf2170479c6e3ad1982b6661923f2e4a8))

- Give ultralytics a parameter file of its own, with every key visible
  ([`30c1197`](https://github.com/sv-vibe/clearml-yolo/commit/30c11972334c3e15a87e7380112412183fbe0d61))

- Hydra-zen apps for YOLO training, metrics and model comparison
  ([`ff3a835`](https://github.com/sv-vibe/clearml-yolo/commit/ff3a8357c1ec220c7c74e08e55f756f5031ee5aa))

- Make the comparison the last stage of the pipeline
  ([`bc6ebe2`](https://github.com/sv-vibe/clearml-yolo/commit/bc6ebe2746290b8c304de847697f53162546e83d))

- Minimal model-comparison workbook ([#2](https://github.com/sv-vibe/clearml-yolo/pull/2),
  [`b44ad75`](https://github.com/sv-vibe/clearml-yolo/commit/b44ad753730579bb1bea18f252b6d97f914be73a))

- Name each shared value once, batch inference, show progress
  ([`5ed4090`](https://github.com/sv-vibe/clearml-yolo/commit/5ed40907c070c2f2ee683bbd5cf82dfc00b28436))

- Patch ultralytics to recognise every albumentations transform type
  ([`f507a9c`](https://github.com/sv-vibe/clearml-yolo/commit/f507a9c0fa41dfc4b18a0d55a84fdbc2b313059c))

- Publish the model comparison to ClearML readably
  ([#6](https://github.com/sv-vibe/clearml-yolo/pull/6),
  [`f7ebf86`](https://github.com/sv-vibe/clearml-yolo/commit/f7ebf8694a0a1ea833d27664999591dcf4555b9c))

- Re-infer the previous model on the current test split
  ([#3](https://github.com/sv-vibe/clearml-yolo/pull/3),
  [`7a27c7e`](https://github.com/sv-vibe/clearml-yolo/commit/7a27c7ec0c1442e65be836bec83c7e1309a9283f))

- Readable ClearML reporting for the model comparison
  ([#6](https://github.com/sv-vibe/clearml-yolo/pull/6),
  [`f7ebf86`](https://github.com/sv-vibe/clearml-yolo/commit/f7ebf8694a0a1ea833d27664999591dcf4555b9c))

- Reconcile custom albumentations with ultralytics' own augmentations
  ([`0ff1181`](https://github.com/sv-vibe/clearml-yolo/commit/0ff1181b4ec37fc1560aa159d9510717a885592f))

- Refuse the resolution a run cannot honour, and record the one it used
  ([`ccf7199`](https://github.com/sv-vibe/clearml-yolo/commit/ccf7199dc427e62174ee7101bfc5b5caa5969b65))

- Run inference from a ClearML task, on a device it waited for
  ([`9b66e8a`](https://github.com/sv-vibe/clearml-yolo/commit/9b66e8ad9c8b383a0a6f79a1e0e82a0389e65032))

- Score a split at frozen per-class thresholds
  ([#4](https://github.com/sv-vibe/clearml-yolo/pull/4),
  [`581198d`](https://github.com/sv-vibe/clearml-yolo/commit/581198d4a5dbd25d8f19be857b4b3385dcc984d1))

- Significance tests for per-class model comparison
  ([#1](https://github.com/sv-vibe/clearml-yolo/pull/1),
  [`c0f1667`](https://github.com/sv-vibe/clearml-yolo/commit/c0f1667fad8567f83bf53d3c01580f470ebeaecf))

- Size the batch from the model and the card, once, for every stage
  ([`c4603af`](https://github.com/sv-vibe/clearml-yolo/commit/c4603af9ccfa518ea5eb86da3ada21a2c1de489a))

- Train in mixed precision with torch.compile, and drop the deprecated half flag
  ([`4435826`](https://github.com/sv-vibe/clearml-yolo/commit/44358264195868d10279a0dfca7377c3a3a99285))

- Turn on half precision and torch.compile on CUDA by default
  ([`0f1e0ac`](https://github.com/sv-vibe/clearml-yolo/commit/0f1e0ac7de3128ed3312c964ce6b2104d5420005))

- Wait for GPUs and reserve one for other runs' inference
  ([`4a09d43`](https://github.com/sv-vibe/clearml-yolo/commit/4a09d43170ab4272e5b4efba763790bb896f3329))

- Write the minimal model-comparison workbook ([#2](https://github.com/sv-vibe/clearml-yolo/pull/2),
  [`b44ad75`](https://github.com/sv-vibe/clearml-yolo/commit/b44ad753730579bb1bea18f252b6d97f914be73a))

### Refactoring

- Find both sides of the report with one lookup
  ([`db70d77`](https://github.com/sv-vibe/clearml-yolo/commit/db70d776f688798ec439345a8b18baa42c362d9f))

- Forward each stage's config whole, and name a baseline once per run
  ([`4ab78a5`](https://github.com/sv-vibe/clearml-yolo/commit/4ab78a59c135cfb9c48516b73468064e353e2a67))

- Hand each stage the values the run decided
  ([`2f610f6`](https://github.com/sv-vibe/clearml-yolo/commit/2f610f6da6f7949fe88cd76a70dc0018e0f8dbf4))

- Lead the headline value names with the direction
  ([#6](https://github.com/sv-vibe/clearml-yolo/pull/6),
  [`f7ebf86`](https://github.com/sv-vibe/clearml-yolo/commit/f7ebf8694a0a1ea833d27664999591dcf4555b9c))

- Let a stage declare only what it alone decides
  ([`7bb6044`](https://github.com/sv-vibe/clearml-yolo/commit/7bb60443992c4fc49c01661ad174348fd98e33df))

- Let ultralytics do the batching, decoding and path attribution
  ([`471d652`](https://github.com/sv-vibe/clearml-yolo/commit/471d652e669408fffd95f4dac4517b4f3b2bf32e))

- Name the run layout where training decides it
  ([`deea625`](https://github.com/sv-vibe/clearml-yolo/commit/deea625e4eb9e7b1ac726c61c7e62c9bdf28a4f8))

### Testing

- Keep the GPU suite off the real machine
  ([`7857b17`](https://github.com/sv-vibe/clearml-yolo/commit/7857b179e8cf3cf2974aa506f7b177e55075d7c1))

- Keep the mirrored bootstrap case off the p-value floor
  ([#1](https://github.com/sv-vibe/clearml-yolo/pull/1),
  [`c0f1667`](https://github.com/sv-vibe/clearml-yolo/commit/c0f1667fad8567f83bf53d3c01580f470ebeaecf))

- Name the mirrored bootstrap frames by their strength
  ([#1](https://github.com/sv-vibe/clearml-yolo/pull/1),
  [`c0f1667`](https://github.com/sv-vibe/clearml-yolo/commit/c0f1667fad8567f83bf53d3c01580f470ebeaecf))

- Pin each rung of the batch ladder and the resolution it runs at
  ([`771ad28`](https://github.com/sv-vibe/clearml-yolo/commit/771ad2864efb79bdbe976267a41d1207063c252e))

- Pin the baseline with the report switched off
  ([`f4f37e8`](https://github.com/sv-vibe/clearml-yolo/commit/f4f37e837854b1975a4d0f4738ac4ff58672092b))

- Pin the iou_prior recall-denominator invariant
  ([#4](https://github.com/sv-vibe/clearml-yolo/pull/4),
  [`581198d`](https://github.com/sv-vibe/clearml-yolo/commit/581198d4a5dbd25d8f19be857b4b3385dcc984d1))

- Pin the run directory the file and the code both name
  ([`ba0c540`](https://github.com/sv-vibe/clearml-yolo/commit/ba0c540590ddc6db34f1e980d090661e0cbffb5b))

- Pin the shared config keys and the batched predictor
  ([`02de597`](https://github.com/sv-vibe/clearml-yolo/commit/02de597d06db125cf7a7fdf6177910d9b432fe60))

- Pin the split, the settling pass, the release and the seizure
  ([`4540ccd`](https://github.com/sv-vibe/clearml-yolo/commit/4540ccd04bb6807c66666149b1f51c1dfc2b1d25))

- Pin the two gaps the parity check let through
  ([`ac37b0d`](https://github.com/sv-vibe/clearml-yolo/commit/ac37b0ddee2fe0efa89eabf6b2b86f7219f1cdae))
