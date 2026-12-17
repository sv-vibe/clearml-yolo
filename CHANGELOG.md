# CHANGELOG


## v0.59.3 (2026-12-17)

### Bug Fixes

- Validate training and evaluation inputs consistently with cveta2
  ([#313](https://github.com/sv-vibe/clearml-yolo/pull/313),
  [`9de2568`](https://github.com/sv-vibe/clearml-yolo/commit/9de25688969e31a5f898820fb0c1e5a26c0f40b4))

- **deps**: Use the published dataset contract and scoring APIs
  ([#313](https://github.com/sv-vibe/clearml-yolo/pull/313),
  [`9de2568`](https://github.com/sv-vibe/clearml-yolo/commit/9de25688969e31a5f898820fb0c1e5a26c0f40b4))

### Chores

- Remove obsolete agent worktree ignore ([#313](https://github.com/sv-vibe/clearml-yolo/pull/313),
  [`9de2568`](https://github.com/sv-vibe/clearml-yolo/commit/9de25688969e31a5f898820fb0c1e5a26c0f40b4))

### Refactoring

- Reuse validated datasets across training and evaluation
  ([#313](https://github.com/sv-vibe/clearml-yolo/pull/313),
  [`9de2568`](https://github.com/sv-vibe/clearml-yolo/commit/9de25688969e31a5f898820fb0c1e5a26c0f40b4))


## v0.1.0 (2026-12-17)

### Build System

- Map the TensorRT distribution to its actual SDK import
  ([#312](https://github.com/sv-vibe/clearml-yolo/pull/312),
  [`4e66978`](https://github.com/sv-vibe/clearml-yolo/commit/4e669789f13378c2435b15d308994507b26d4464))

### Documentation

- Explain undefined rates in native FiftyOne reports (#201)
  ([#306](https://github.com/sv-vibe/clearml-yolo/pull/306),
  [`69f6ad2`](https://github.com/sv-vibe/clearml-yolo/commit/69f6ad22e2d165de6cab5ffaf55efb8294e22be4))

- **cache**: Record the first controller cache miss on upgrading to 0.59.0 (#152)
  ([#307](https://github.com/sv-vibe/clearml-yolo/pull/307),
  [`f105b45`](https://github.com/sv-vibe/clearml-yolo/commit/f105b455b1f0ae28763a26415b7de0dd7c0a116c))

### Refactoring

- Isolate replay, detector dispatch and shared evaluation policy
  ([#312](https://github.com/sv-vibe/clearml-yolo/pull/312),
  [`4e66978`](https://github.com/sv-vibe/clearml-yolo/commit/4e669789f13378c2435b15d308994507b26d4464))

- Isolate replay, detector dispatch and shared evaluation policy (#311)
  ([#312](https://github.com/sv-vibe/clearml-yolo/pull/312),
  [`4e66978`](https://github.com/sv-vibe/clearml-yolo/commit/4e669789f13378c2435b15d308994507b26d4464))

### Testing

- Cover publication and evaluation identity across library versions
  ([#312](https://github.com/sv-vibe/clearml-yolo/pull/312),
  [`4e66978`](https://github.com/sv-vibe/clearml-yolo/commit/4e669789f13378c2435b15d308994507b26d4464))


## v0.59.2 (2026-12-12)

### Performance Improvements

- **queue**: Bound committed record scans during status refresh
  ([#310](https://github.com/sv-vibe/clearml-yolo/pull/310),
  [`e5b1f3c`](https://github.com/sv-vibe/clearml-yolo/commit/e5b1f3c850e6553194dcf3f32520aa22b6cea46d))


## v0.59.1 (2026-12-12)

### Bug Fixes

- **batch**: Honor forced measurements on desktop GPUs
  ([#309](https://github.com/sv-vibe/clearml-yolo/pull/309),
  [`fa188e2`](https://github.com/sv-vibe/clearml-yolo/commit/fa188e2e5d757ae2822335acf2fa58313cab2f7d))

### Testing

- **batch**: Use an empty telemetry mapping for missing devices
  ([#309](https://github.com/sv-vibe/clearml-yolo/pull/309),
  [`fa188e2`](https://github.com/sv-vibe/clearml-yolo/commit/fa188e2e5d757ae2822335acf2fa58313cab2f7d))


## v0.59.0 (2026-12-11)

### Bug Fixes

- Integrate queue isolation, command preflight and export compatibility
  ([#304](https://github.com/sv-vibe/clearml-yolo/pull/304),
  [`6bd8de0`](https://github.com/sv-vibe/clearml-yolo/commit/6bd8de012c026986cc86ea08ba63d35ebde361e3))

- **cache**: Remove host-specific paths from controller asset identities
  ([#304](https://github.com/sv-vibe/clearml-yolo/pull/304),
  [`6bd8de0`](https://github.com/sv-vibe/clearml-yolo/commit/6bd8de012c026986cc86ea08ba63d35ebde361e3))

- **export**: Declare CUDA 13 TensorRT and check it before task creation
  ([#304](https://github.com/sv-vibe/clearml-yolo/pull/304),
  [`6bd8de0`](https://github.com/sv-vibe/clearml-yolo/commit/6bd8de012c026986cc86ea08ba63d35ebde361e3))

- **metrics**: Adopt contributor-aware scientific reporting
  ([#305](https://github.com/sv-vibe/clearml-yolo/pull/305),
  [`ef0441e`](https://github.com/sv-vibe/clearml-yolo/commit/ef0441eefb82fb207e4891643f4a0833c18b235b))

- **metrics**: Adopt contributor-aware tracking means from 0.12.3
  ([#305](https://github.com/sv-vibe/clearml-yolo/pull/305),
  [`ef0441e`](https://github.com/sv-vibe/clearml-yolo/commit/ef0441eefb82fb207e4891643f4a0833c18b235b))

- **metrics**: Use released undefined precision in reports
  ([#305](https://github.com/sv-vibe/clearml-yolo/pull/305),
  [`ef0441e`](https://github.com/sv-vibe/clearml-yolo/commit/ef0441eefb82fb207e4891643f4a0833c18b235b))

- **metrics**: Use released undefined precision in reports
  ([#304](https://github.com/sv-vibe/clearml-yolo/pull/304),
  [`6bd8de0`](https://github.com/sv-vibe/clearml-yolo/commit/6bd8de012c026986cc86ea08ba63d35ebde361e3))

- **preflight**: Validate direct command inputs before task creation
  ([#304](https://github.com/sv-vibe/clearml-yolo/pull/304),
  [`6bd8de0`](https://github.com/sv-vibe/clearml-yolo/commit/6bd8de012c026986cc86ea08ba63d35ebde361e3))

- **queue**: Keep the worker running when one job's private file is unusable
  ([#304](https://github.com/sv-vibe/clearml-yolo/pull/304),
  [`6bd8de0`](https://github.com/sv-vibe/clearml-yolo/commit/6bd8de012c026986cc86ea08ba63d35ebde361e3))

- **queue**: Record every cancel as a cancel
  ([#304](https://github.com/sv-vibe/clearml-yolo/pull/304),
  [`6bd8de0`](https://github.com/sv-vibe/clearml-yolo/commit/6bd8de012c026986cc86ea08ba63d35ebde361e3))

- **queue**: Require traversal for shared directory modes
  ([#304](https://github.com/sv-vibe/clearml-yolo/pull/304),
  [`6bd8de0`](https://github.com/sv-vibe/clearml-yolo/commit/6bd8de012c026986cc86ea08ba63d35ebde361e3))

- **queue**: Resolve physical GPU labels and report absent owner holds
  ([#304](https://github.com/sv-vibe/clearml-yolo/pull/304),
  [`6bd8de0`](https://github.com/sv-vibe/clearml-yolo/commit/6bd8de012c026986cc86ea08ba63d35ebde361e3))

- **queue**: Validate submitted train settings in the CY preflight
  ([#304](https://github.com/sv-vibe/clearml-yolo/pull/304),
  [`6bd8de0`](https://github.com/sv-vibe/clearml-yolo/commit/6bd8de012c026986cc86ea08ba63d35ebde361e3))

### Build System

- Retain the metrics version validated for scientific replay
  ([#304](https://github.com/sv-vibe/clearml-yolo/pull/304),
  [`6bd8de0`](https://github.com/sv-vibe/clearml-yolo/commit/6bd8de012c026986cc86ea08ba63d35ebde361e3))

### Code Style

- **queue**: Normalize imports in the worker command
  ([#304](https://github.com/sv-vibe/clearml-yolo/pull/304),
  [`6bd8de0`](https://github.com/sv-vibe/clearml-yolo/commit/6bd8de012c026986cc86ea08ba63d35ebde361e3))

### Documentation

- **preflight**: Describe the rejection of inactive YOLO settings
  ([#304](https://github.com/sv-vibe/clearml-yolo/pull/304),
  [`6bd8de0`](https://github.com/sv-vibe/clearml-yolo/commit/6bd8de012c026986cc86ea08ba63d35ebde361e3))

### Features

- **queue**: Check the host binding and directory modes in config
  ([#304](https://github.com/sv-vibe/clearml-yolo/pull/304),
  [`6bd8de0`](https://github.com/sv-vibe/clearml-yolo/commit/6bd8de012c026986cc86ea08ba63d35ebde361e3))

### Refactoring

- Enforce architecture and configuration behavior directly
  ([#300](https://github.com/sv-vibe/clearml-yolo/pull/300),
  [`c55c94a`](https://github.com/sv-vibe/clearml-yolo/commit/c55c94af3f7d2b1edf04cbdbc95f466453725205))

- Enforce static queue imports in import-linter
  ([#300](https://github.com/sv-vibe/clearml-yolo/pull/300),
  [`c55c94a`](https://github.com/sv-vibe/clearml-yolo/commit/c55c94af3f7d2b1edf04cbdbc95f466453725205))

- Keep executable architecture and Hydra checks (#285)
  ([#300](https://github.com/sv-vibe/clearml-yolo/pull/300),
  [`c55c94a`](https://github.com/sv-vibe/clearml-yolo/commit/c55c94af3f7d2b1edf04cbdbc95f466453725205))

- Keep Hydra defaults visible at declaration sites
  ([#300](https://github.com/sv-vibe/clearml-yolo/pull/300),
  [`c55c94a`](https://github.com/sv-vibe/clearml-yolo/commit/c55c94af3f7d2b1edf04cbdbc95f466453725205))

### Testing

- Discover standalone imports from actual pytest module roots
  ([#300](https://github.com/sv-vibe/clearml-yolo/pull/300),
  [`c55c94a`](https://github.com/sv-vibe/clearml-yolo/commit/c55c94af3f7d2b1edf04cbdbc95f466453725205))

- Resolve external targets in generated Hydra commands
  ([#300](https://github.com/sv-vibe/clearml-yolo/pull/300),
  [`c55c94a`](https://github.com/sv-vibe/clearml-yolo/commit/c55c94af3f7d2b1edf04cbdbc95f466453725205))

- **metrics**: Compare the two undefined rate cells as a numeric matrix
  ([#305](https://github.com/sv-vibe/clearml-yolo/pull/305),
  [`ef0441e`](https://github.com/sv-vibe/clearml-yolo/commit/ef0441eefb82fb207e4891643f4a0833c18b235b))

- **metrics**: Verify undefined rates and contributor-aware scientific reports
  ([#305](https://github.com/sv-vibe/clearml-yolo/pull/305),
  [`ef0441e`](https://github.com/sv-vibe/clearml-yolo/commit/ef0441eefb82fb207e4891643f4a0833c18b235b))

- **preflight**: Assert the direct pipeline mode before task creation
  ([#304](https://github.com/sv-vibe/clearml-yolo/pull/304),
  [`6bd8de0`](https://github.com/sv-vibe/clearml-yolo/commit/6bd8de012c026986cc86ea08ba63d35ebde361e3))

- **queue**: Pin when a launch record keeps a job
  ([#304](https://github.com/sv-vibe/clearml-yolo/pull/304),
  [`6bd8de0`](https://github.com/sv-vibe/clearml-yolo/commit/6bd8de012c026986cc86ea08ba63d35ebde361e3))


## v0.58.4 (2026-12-11)

### Bug Fixes

- **identity**: Bind profiles and queue snapshots to installed version
  ([#299](https://github.com/sv-vibe/clearml-yolo/pull/299),
  [`8544faa`](https://github.com/sv-vibe/clearml-yolo/commit/8544faae5b02b8a88c8a660bcfffa7b01b97cec0))

- **queue**: Identify saved profiles by installed package version (#284)
  ([#299](https://github.com/sv-vibe/clearml-yolo/pull/299),
  [`8544faa`](https://github.com/sv-vibe/clearml-yolo/commit/8544faae5b02b8a88c8a660bcfffa7b01b97cec0))

### Testing

- **identity**: Compare versions against a stable package environment
  ([#299](https://github.com/sv-vibe/clearml-yolo/pull/299),
  [`8544faa`](https://github.com/sv-vibe/clearml-yolo/commit/8544faae5b02b8a88c8a660bcfffa7b01b97cec0))


## v0.58.3 (2026-12-11)

### Performance Improvements

- Avoid repeated input digests in prediction and conversion
  ([#298](https://github.com/sv-vibe/clearml-yolo/pull/298),
  [`cdfbf6f`](https://github.com/sv-vibe/clearml-yolo/commit/cdfbf6f362111292db58fcaa08f36dff2482e2bd))

- Remove redundant file scans in prediction, conversion and export (#283)
  ([#298](https://github.com/sv-vibe/clearml-yolo/pull/298),
  [`cdfbf6f`](https://github.com/sv-vibe/clearml-yolo/commit/cdfbf6f362111292db58fcaa08f36dff2482e2bd))

### Testing

- Use public digest helper for conversion read counts
  ([#298](https://github.com/sv-vibe/clearml-yolo/pull/298),
  [`cdfbf6f`](https://github.com/sv-vibe/clearml-yolo/commit/cdfbf6f362111292db58fcaa08f36dff2482e2bd))


## v0.58.2 (2026-12-11)

### Performance Improvements

- Carry verified weight identities through asset preparation
  ([#297](https://github.com/sv-vibe/clearml-yolo/pull/297),
  [`41c48da`](https://github.com/sv-vibe/clearml-yolo/commit/41c48dac237208de36ed89ca49d3e3e5bae72675))

- Reuse manifest verification while restoring training assets (#282)
  ([#297](https://github.com/sv-vibe/clearml-yolo/pull/297),
  [`41c48da`](https://github.com/sv-vibe/clearml-yolo/commit/41c48dac237208de36ed89ca49d3e3e5bae72675))

### Testing

- Exercise corrupt release data at download ingress
  ([#297](https://github.com/sv-vibe/clearml-yolo/pull/297),
  [`41c48da`](https://github.com/sv-vibe/clearml-yolo/commit/41c48dac237208de36ed89ca49d3e3e5bae72675))

- Measure native cache promotion and preserve concurrent model discovery
  ([#297](https://github.com/sv-vibe/clearml-yolo/pull/297),
  [`41c48da`](https://github.com/sv-vibe/clearml-yolo/commit/41c48dac237208de36ed89ca49d3e3e5bae72675))

- Observe digest and extraction at their ingress boundaries
  ([#297](https://github.com/sv-vibe/clearml-yolo/pull/297),
  [`41c48da`](https://github.com/sv-vibe/clearml-yolo/commit/41c48dac237208de36ed89ca49d3e3e5bae72675))

- Use public file digest helper in cache read counters
  ([#297](https://github.com/sv-vibe/clearml-yolo/pull/297),
  [`41c48da`](https://github.com/sv-vibe/clearml-yolo/commit/41c48dac237208de36ed89ca49d3e3e5bae72675))


## v0.58.1 (2026-12-11)

### Performance Improvements

- Reuse the prediction CSV digest within its writing invocation (#281)
  ([#296](https://github.com/sv-vibe/clearml-yolo/pull/296),
  [`9a5e041`](https://github.com/sv-vibe/clearml-yolo/commit/9a5e0414593b9f77646792a195160a2fce53f9f5))

- Reuse the training checkpoint digest during publication (#279)
  ([#294](https://github.com/sv-vibe/clearml-yolo/pull/294),
  [`4ce4767`](https://github.com/sv-vibe/clearml-yolo/commit/4ce476776e16f98ee1f8da6d4764118699c06007))

- **checkpoint**: Reuse verified local digest during training publication
  ([#294](https://github.com/sv-vibe/clearml-yolo/pull/294),
  [`4ce4767`](https://github.com/sv-vibe/clearml-yolo/commit/4ce476776e16f98ee1f8da6d4764118699c06007))

- **provenance**: Carry the final CSV digest across one invocation
  ([#296](https://github.com/sv-vibe/clearml-yolo/pull/296),
  [`9a5e041`](https://github.com/sv-vibe/clearml-yolo/commit/9a5e0414593b9f77646792a195160a2fce53f9f5))

- **provenance**: Verify prediction CSV once per consuming operation
  ([#296](https://github.com/sv-vibe/clearml-yolo/pull/296),
  [`9a5e041`](https://github.com/sv-vibe/clearml-yolo/commit/9a5e0414593b9f77646792a195160a2fce53f9f5))

- **publication**: Validate remote bytes when a consumer fetches them (#280)
  ([#294](https://github.com/sv-vibe/clearml-yolo/pull/294),
  [`4ce4767`](https://github.com/sv-vibe/clearml-yolo/commit/4ce476776e16f98ee1f8da6d4764118699c06007))


## v0.58.0 (2026-12-11)

### Bug Fixes

- Reject inert configuration keys and validate YOLO optimizers before task creation
  ([#303](https://github.com/sv-vibe/clearml-yolo/pull/303),
  [`2d1bc2c`](https://github.com/sv-vibe/clearml-yolo/commit/2d1bc2cc77cace4bad8c5520ea289d0133a7dfbe))

- Remove inert configuration keys and check the optimizer name before the task
  ([#303](https://github.com/sv-vibe/clearml-yolo/pull/303),
  [`2d1bc2c`](https://github.com/sv-vibe/clearml-yolo/commit/2d1bc2cc77cace4bad8c5520ea289d0133a7dfbe))

- **batch**: Retain entry and capacity failure types in coverage selection
  ([#303](https://github.com/sv-vibe/clearml-yolo/pull/303),
  [`2d1bc2c`](https://github.com/sv-vibe/clearml-yolo/commit/2d1bc2cc77cace4bad8c5520ea289d0133a7dfbe))

### Testing

- Cover the compare evaluation alias and drop the removed key from the DDP harness
  ([#303](https://github.com/sv-vibe/clearml-yolo/pull/303),
  [`2d1bc2c`](https://github.com/sv-vibe/clearml-yolo/commit/2d1bc2cc77cace4bad8c5520ea289d0133a7dfbe))


## v0.57.5 (2026-12-11)

### Bug Fixes

- **hooks**: Exercise changed data and config outside Python coverage
  ([#293](https://github.com/sv-vibe/clearml-yolo/pull/293),
  [`aa34a96`](https://github.com/sv-vibe/clearml-yolo/commit/aa34a966dad45e9cda0ac809287367ebd67d96f8))

### Build System

- Replace routed quality checks with scoped prek hooks (#277)
  ([#293](https://github.com/sv-vibe/clearml-yolo/pull/293),
  [`aa34a96`](https://github.com/sv-vibe/clearml-yolo/commit/aa34a966dad45e9cda0ac809287367ebd67d96f8))

- Replace routed quality gates with scoped prek hooks
  ([#293](https://github.com/sv-vibe/clearml-yolo/pull/293),
  [`aa34a96`](https://github.com/sv-vibe/clearml-yolo/commit/aa34a966dad45e9cda0ac809287367ebd67d96f8))


## v0.57.4 (2026-12-11)

### Bug Fixes

- **batch**: Retain entry and capacity failure types in coverage selection
  ([#302](https://github.com/sv-vibe/clearml-yolo/pull/302),
  [`bff82d0`](https://github.com/sv-vibe/clearml-yolo/commit/bff82d0fd647e8d16eda78f6b2f2fb64ec0837c3))


## v0.57.3 (2026-12-11)

### Bug Fixes

- **report**: Check destination containment before inspecting dashboards
  ([#301](https://github.com/sv-vibe/clearml-yolo/pull/301),
  [`17cc59a`](https://github.com/sv-vibe/clearml-yolo/commit/17cc59ad347e7d99a97bfa58fafc78b75699cd57))

- **report**: Delegate empty dashboard validation to the reader
  ([#301](https://github.com/sv-vibe/clearml-yolo/pull/301),
  [`17cc59a`](https://github.com/sv-vibe/clearml-yolo/commit/17cc59ad347e7d99a97bfa58fafc78b75699cd57))

- **report**: Distinguish a counted class from legacy summary rows
  ([#301](https://github.com/sv-vibe/clearml-yolo/pull/301),
  [`17cc59a`](https://github.com/sv-vibe/clearml-yolo/commit/17cc59ad347e7d99a97bfa58fafc78b75699cd57))

- **report**: Distinguish reserved class labels from historical average rows (#289)
  ([#301](https://github.com/sv-vibe/clearml-yolo/pull/301),
  [`17cc59a`](https://github.com/sv-vibe/clearml-yolo/commit/17cc59ad347e7d99a97bfa58fafc78b75699cd57))

- **report**: Reject reserved labels in structured and historical class rows
  ([#301](https://github.com/sv-vibe/clearml-yolo/pull/301),
  [`17cc59a`](https://github.com/sv-vibe/clearml-yolo/commit/17cc59ad347e7d99a97bfa58fafc78b75699cd57))


## v0.57.2 (2026-12-11)

### Bug Fixes

- **batch**: Report capacity per image size and explain unavailable GPUs
  ([#292](https://github.com/sv-vibe/clearml-yolo/pull/292),
  [`270fac1`](https://github.com/sv-vibe/clearml-yolo/commit/270fac1b899cd52ff08ad5ca7a2e2ff2e8b8ddd3))

- **batch**: Report coverage per size and explain unavailable GPUs
  ([#292](https://github.com/sv-vibe/clearml-yolo/pull/292),
  [`270fac1`](https://github.com/sv-vibe/clearml-yolo/commit/270fac1b899cd52ff08ad5ca7a2e2ff2e8b8ddd3))

- **evaluation**: Reject reserved report labels and isolate Hydra help tests
  ([#291](https://github.com/sv-vibe/clearml-yolo/pull/291),
  [`6e90fd6`](https://github.com/sv-vibe/clearml-yolo/commit/6e90fd6e94bce6906fba2508b8e5b0cdeff4dc7b))

### Documentation

- **batch**: Describe background utilization on desktop and WSL GPUs
  ([#292](https://github.com/sv-vibe/clearml-yolo/pull/292),
  [`270fac1`](https://github.com/sv-vibe/clearml-yolo/commit/270fac1b899cd52ff08ad5ca7a2e2ff2e8b8ddd3))

### Testing

- **batch**: Use measured capacity in the size-filter regression
  ([#292](https://github.com/sv-vibe/clearml-yolo/pull/292),
  [`270fac1`](https://github.com/sv-vibe/clearml-yolo/commit/270fac1b899cd52ff08ad5ca7a2e2ff2e8b8ddd3))


## v0.57.1 (2026-12-11)

### Bug Fixes

- Record a YOLO probe trial that hit the assigner OOM fallback as oom
  ([#276](https://github.com/sv-vibe/clearml-yolo/pull/276),
  [`ee1b301`](https://github.com/sv-vibe/clearml-yolo/commit/ee1b301c9be5852094d3d169ed394855b8cb4774))

- Record a YOLO probe trial that hit the assigner OOM fallback as oom (#200)
  ([#276](https://github.com/sv-vibe/clearml-yolo/pull/276),
  [`ee1b301`](https://github.com/sv-vibe/clearml-yolo/commit/ee1b301c9be5852094d3d169ed394855b8cb4774))

### Build System

- **lint**: Enforce runtime-evaluated annotations in product code
  ([#287](https://github.com/sv-vibe/clearml-yolo/pull/287),
  [`84a5297`](https://github.com/sv-vibe/clearml-yolo/commit/84a5297cf7348352fbf97f7c7aa4b9aa854cd482))

- **lint**: Enforce runtime-evaluated annotations in product code (#286)
  ([#287](https://github.com/sv-vibe/clearml-yolo/pull/287),
  [`84a5297`](https://github.com/sv-vibe/clearml-yolo/commit/84a5297cf7348352fbf97f7c7aa4b9aa854cd482))

### Documentation

- Record current feature decisions and supersede earlier plans
  ([#290](https://github.com/sv-vibe/clearml-yolo/pull/290),
  [`89e304f`](https://github.com/sv-vibe/clearml-yolo/commit/89e304f5f24981707de18f37b96dc47acd8b0b9f))

- Remove verified duplicate and obsolete agent guidance
  ([#287](https://github.com/sv-vibe/clearml-yolo/pull/287),
  [`84a5297`](https://github.com/sv-vibe/clearml-yolo/commit/84a5297cf7348352fbf97f7c7aa4b9aa854cd482))

### Testing

- Pin the assigner guard messages and argument passing
  ([#276](https://github.com/sv-vibe/clearml-yolo/pull/276),
  [`ee1b301`](https://github.com/sv-vibe/clearml-yolo/commit/ee1b301c9be5852094d3d169ed394855b8cb4774))


## v0.57.0 (2026-12-09)

### Documentation

- Describe the bundled documentation, cy-docs and the AGENTS.md pointer
  ([#275](https://github.com/sv-vibe/clearml-yolo/pull/275),
  [`b36b89a`](https://github.com/sv-vibe/clearml-yolo/commit/b36b89a57dabdc1fbe8bf7fd433db52f25595bb1))

- Name the first version with cy-docs in the manual examples
  ([#275](https://github.com/sv-vibe/clearml-yolo/pull/275),
  [`b36b89a`](https://github.com/sv-vibe/clearml-yolo/commit/b36b89a57dabdc1fbe8bf7fd433db52f25595bb1))

- Split maintainer notes out of DOCS.md ([#275](https://github.com/sv-vibe/clearml-yolo/pull/275),
  [`b36b89a`](https://github.com/sv-vibe/clearml-yolo/commit/b36b89a57dabdc1fbe8bf7fd433db52f25595bb1))

### Features

- Ship the documentation in the wheel and name it in command help
  ([#275](https://github.com/sv-vibe/clearml-yolo/pull/275),
  [`b36b89a`](https://github.com/sv-vibe/clearml-yolo/commit/b36b89a57dabdc1fbe8bf7fd433db52f25595bb1))


## v0.56.0 (2026-12-09)

### Bug Fixes

- **clearml**: Read the names-generator word lists without importing the package
  ([#273](https://github.com/sv-vibe/clearml-yolo/pull/273),
  [`b5c8739`](https://github.com/sv-vibe/clearml-yolo/commit/b5c8739b8a1e17b585c3e7c17fdb6e26f5c28201))

- **clearml**: Wrap every word-list loading failure in the naming error
  ([#273](https://github.com/sv-vibe/clearml-yolo/pull/273),
  [`b5c8739`](https://github.com/sv-vibe/clearml-yolo/commit/b5c8739b8a1e17b585c3e7c17fdb6e26f5c28201))

### Features

- **clearml**: Draw display-name suffixes from names-generator
  ([#273](https://github.com/sv-vibe/clearml-yolo/pull/273),
  [`b5c8739`](https://github.com/sv-vibe/clearml-yolo/commit/b5c8739b8a1e17b585c3e7c17fdb6e26f5c28201))

- **clearml**: Draw display-name suffixes from names-generator (#272)
  ([#273](https://github.com/sv-vibe/clearml-yolo/pull/273),
  [`b5c8739`](https://github.com/sv-vibe/clearml-yolo/commit/b5c8739b8a1e17b585c3e7c17fdb6e26f5c28201))


## v0.55.1 (2026-12-09)

### Bug Fixes

- **clearml**: Grow the display-name word lists to 64 words each
  ([#271](https://github.com/sv-vibe/clearml-yolo/pull/271),
  [`4f4344d`](https://github.com/sv-vibe/clearml-yolo/commit/4f4344d88a589bc0db5624a9f902624d038774a2))

- **clearml**: Grow the display-name word lists to 64 words each (#257)
  ([#271](https://github.com/sv-vibe/clearml-yolo/pull/271),
  [`4f4344d`](https://github.com/sv-vibe/clearml-yolo/commit/4f4344d88a589bc0db5624a9f902624d038774a2))

### Chores

- Mark scripts/mutation.py executable to match its shebang
  ([#271](https://github.com/sv-vibe/clearml-yolo/pull/271),
  [`4f4344d`](https://github.com/sv-vibe/clearml-yolo/commit/4f4344d88a589bc0db5624a9f902624d038774a2))

- **deps**: Bump the actions group with 2 updates
  ([#265](https://github.com/sv-vibe/clearml-yolo/pull/265),
  [`c34c4a7`](https://github.com/sv-vibe/clearml-yolo/commit/c34c4a73a091dc38a698f5ea976482222ef69075))

- **deps**: Update uv-build requirement ([#267](https://github.com/sv-vibe/clearml-yolo/pull/267),
  [`0a004b2`](https://github.com/sv-vibe/clearml-yolo/commit/0a004b2a778536f0955e316c50bf5d3c1c8e9884))


## v0.55.0 (2026-12-07)

### Chores

- **deps**: Resolve detection-dataset-contract from PyPI and retire the wheelhouse
  ([#268](https://github.com/sv-vibe/clearml-yolo/pull/268),
  [`2308734`](https://github.com/sv-vibe/clearml-yolo/commit/2308734c1e188dc790159054f5ea071cfef0d313))

### Continuous Integration

- Keep only the release workflow and add dependabot
  ([#264](https://github.com/sv-vibe/clearml-yolo/pull/264),
  [`14031bd`](https://github.com/sv-vibe/clearml-yolo/commit/14031bdf18980aed59083e573562d0cca6563384))

- Upload each release to PyPI from its tag
  ([#270](https://github.com/sv-vibe/clearml-yolo/pull/270),
  [`53c008e`](https://github.com/sv-vibe/clearml-yolo/commit/53c008eef15c661438e4e799377a50c209463d0c))

### Documentation

- Describe PyPI installation and the release upload
  ([#270](https://github.com/sv-vibe/clearml-yolo/pull/270),
  [`53c008e`](https://github.com/sv-vibe/clearml-yolo/commit/53c008eef15c661438e4e799377a50c209463d0c))

- Drop the removed installed-wheel CI job ([#266](https://github.com/sv-vibe/clearml-yolo/pull/266),
  [`dbc6070`](https://github.com/sv-vibe/clearml-yolo/commit/dbc60704444d6f179dff70ddc3139e5a47dc57a7))

### Features

- Publish as cy-training-pipelines with every dependency from PyPI
  ([#270](https://github.com/sv-vibe/clearml-yolo/pull/270),
  [`53c008e`](https://github.com/sv-vibe/clearml-yolo/commit/53c008eef15c661438e4e799377a50c209463d0c))

- Publish releases to PyPI as cy-training-pipelines
  ([#270](https://github.com/sv-vibe/clearml-yolo/pull/270),
  [`53c008e`](https://github.com/sv-vibe/clearml-yolo/commit/53c008eef15c661438e4e799377a50c209463d0c))

### Testing

- Look up the installed distribution as cy-training-pipelines
  ([#270](https://github.com/sv-vibe/clearml-yolo/pull/270),
  [`53c008e`](https://github.com/sv-vibe/clearml-yolo/commit/53c008eef15c661438e4e799377a50c209463d0c))

- Pin the recorded package version to the cy-training-pipelines distribution
  ([#270](https://github.com/sv-vibe/clearml-yolo/pull/270),
  [`53c008e`](https://github.com/sv-vibe/clearml-yolo/commit/53c008eef15c661438e4e799377a50c209463d0c))


## v0.54.1 (2026-12-04)

### Bug Fixes

- **assets**: Fetch pinned weight archives from sv-vibe/clearml-yolo
  ([`211cbcd`](https://github.com/sv-vibe/clearml-yolo/commit/211cbcd8e9b53c45d7e818e51f2287259563f88f))

### Build System

- Point dependency pins, CI and docs at the sv-vibe organization
  ([`1c6e633`](https://github.com/sv-vibe/clearml-yolo/commit/1c6e6332ed367c2716df486c6acb6e010e02e6bd))


## v0.54.0 (2026-12-03)

### Build System

- **deps**: Allow ruff 0.17 to share an environment with report-generator
  ([`ebe30e5`](https://github.com/sv-vibe/clearml-yolo/commit/ebe30e5216d6be9d5cae71d293b5078152e39298))

- **deps**: Upgrade digital-metrics to v0.11.0
  ([`cde0240`](https://github.com/sv-vibe/clearml-yolo/commit/cde024055ad1f9e97f84d2ebc7d0310ff07c889a))

### Continuous Integration

- Trigger releases on push to master
  ([`229eace`](https://github.com/sv-vibe/clearml-yolo/commit/229eacec7ef82d22350faa1e9673cc7b7df69f2b))

### Documentation

- Correct the partition_counts boundary-cast comment
  ([#254](https://github.com/sv-vibe/clearml-yolo/pull/254),
  [`cbb2c7a`](https://github.com/sv-vibe/clearml-yolo/commit/cbb2c7ad533d993300c24e45531cddccdc7b30fe))

### Features

- Use report-generator's shipped type information
  ([#254](https://github.com/sv-vibe/clearml-yolo/pull/254),
  [`cbb2c7a`](https://github.com/sv-vibe/clearml-yolo/commit/cbb2c7ad533d993300c24e45531cddccdc7b30fe))

### Refactoring

- Use report-generator's shipped type information
  ([#254](https://github.com/sv-vibe/clearml-yolo/pull/254),
  [`cbb2c7a`](https://github.com/sv-vibe/clearml-yolo/commit/cbb2c7ad533d993300c24e45531cddccdc7b30fe))


## v0.53.6 (2026-12-02)

### Bug Fixes

- Complete annotated report pairs before local publication and upload
  ([#224](https://github.com/sv-vibe/clearml-yolo/pull/224),
  [`97e33fd`](https://github.com/sv-vibe/clearml-yolo/commit/97e33fdf8f56eb3ef5b0e7bf8c64782ea0d9de06))

- Preserve excluded rows from structured report callers
  ([#224](https://github.com/sv-vibe/clearml-yolo/pull/224),
  [`97e33fd`](https://github.com/sv-vibe/clearml-yolo/commit/97e33fdf8f56eb3ef5b0e7bf8c64782ea0d9de06))

- Preserve historical report count annotation and CY issue types
  ([#224](https://github.com/sv-vibe/clearml-yolo/pull/224),
  [`97e33fd`](https://github.com/sv-vibe/clearml-yolo/commit/97e33fdf8f56eb3ef5b0e7bf8c64782ea0d9de06))

- Preserve text labels in CY training count issues
  ([#224](https://github.com/sv-vibe/clearml-yolo/pull/224),
  [`97e33fd`](https://github.com/sv-vibe/clearml-yolo/commit/97e33fdf8f56eb3ef5b0e7bf8c64782ea0d9de06))

- Preserve the workflow dependency constructor for report staging
  ([#224](https://github.com/sv-vibe/clearml-yolo/pull/224),
  [`97e33fd`](https://github.com/sv-vibe/clearml-yolo/commit/97e33fdf8f56eb3ef5b0e7bf8c64782ea0d9de06))

### Documentation

- Match the released report input diagnostic
  ([#224](https://github.com/sv-vibe/clearml-yolo/pull/224),
  [`97e33fd`](https://github.com/sv-vibe/clearml-yolo/commit/97e33fdf8f56eb3ef5b0e7bf8c64782ea0d9de06))

### Refactoring

- Adopt released report-generator v0.5.0 ([#224](https://github.com/sv-vibe/clearml-yolo/pull/224),
  [`97e33fd`](https://github.com/sv-vibe/clearml-yolo/commit/97e33fdf8f56eb3ef5b0e7bf8c64782ea0d9de06))

- Render evaluation reports with report-generator v0.4.0
  ([#224](https://github.com/sv-vibe/clearml-yolo/pull/224),
  [`97e33fd`](https://github.com/sv-vibe/clearml-yolo/commit/97e33fdf8f56eb3ef5b0e7bf8c64782ea0d9de06))

- Render evaluation reports with report-generator v0.5.0
  ([#224](https://github.com/sv-vibe/clearml-yolo/pull/224),
  [`97e33fd`](https://github.com/sv-vibe/clearml-yolo/commit/97e33fdf8f56eb3ef5b0e7bf8c64782ea0d9de06))

### Testing

- Exercise configured reports and historical adapter inputs
  ([#224](https://github.com/sv-vibe/clearml-yolo/pull/224),
  [`97e33fd`](https://github.com/sv-vibe/clearml-yolo/commit/97e33fdf8f56eb3ef5b0e7bf8c64782ea0d9de06))


## v0.53.5 (2026-12-02)

### Bug Fixes

- **metrics**: Validate workflow confidence after float32 conversion
  ([#225](https://github.com/sv-vibe/clearml-yolo/pull/225),
  [`aa6a0e9`](https://github.com/sv-vibe/clearml-yolo/commit/aa6a0e97a7cab93544637b687277c6d49742e72e))

### Refactoring

- Adopt digital-metrics evaluation and comparison protocols
  ([#225](https://github.com/sv-vibe/clearml-yolo/pull/225),
  [`aa6a0e9`](https://github.com/sv-vibe/clearml-yolo/commit/aa6a0e97a7cab93544637b687277c6d49742e72e))

- Delegate evaluation protocols on the float32 scoring baseline
  ([#225](https://github.com/sv-vibe/clearml-yolo/pull/225),
  [`aa6a0e9`](https://github.com/sv-vibe/clearml-yolo/commit/aa6a0e97a7cab93544637b687277c6d49742e72e))

- Use released float32 prediction scoring from digital-metrics
  ([#225](https://github.com/sv-vibe/clearml-yolo/pull/225),
  [`aa6a0e9`](https://github.com/sv-vibe/clearml-yolo/commit/aa6a0e97a7cab93544637b687277c6d49742e72e))


## v0.53.4 (2026-12-02)

### Bug Fixes

- Narrow optional NMS score input for strict typing
  ([#250](https://github.com/sv-vibe/clearml-yolo/pull/250),
  [`5523e6c`](https://github.com/sv-vibe/clearml-yolo/commit/5523e6c83165be573adadbdeb89e9679a3885ca0))

- Preserve exact stable NMS order within each image
  ([#250](https://github.com/sv-vibe/clearml-yolo/pull/250),
  [`5523e6c`](https://github.com/sv-vibe/clearml-yolo/commit/5523e6c83165be573adadbdeb89e9679a3885ca0))

- Preserve highest unsigned confidence during detection NMS
  ([#250](https://github.com/sv-vibe/clearml-yolo/pull/250),
  [`5523e6c`](https://github.com/sv-vibe/clearml-yolo/commit/5523e6c83165be573adadbdeb89e9679a3885ca0))

- Preserve mixed NumPy precision within unsigned NMS populations
  ([#250](https://github.com/sv-vibe/clearml-yolo/pull/250),
  [`5523e6c`](https://github.com/sv-vibe/clearml-yolo/commit/5523e6c83165be573adadbdeb89e9679a3885ca0))

- Preserve symbolic comparisons for tiny NMS confidence
  ([#250](https://github.com/sv-vibe/clearml-yolo/pull/250),
  [`5523e6c`](https://github.com/sv-vibe/clearml-yolo/commit/5523e6c83165be573adadbdeb89e9679a3885ca0))

- Preserve unsigned NMS order for wrapped score values
  ([#250](https://github.com/sv-vibe/clearml-yolo/pull/250),
  [`5523e6c`](https://github.com/sv-vibe/clearml-yolo/commit/5523e6c83165be573adadbdeb89e9679a3885ca0))

- Rank boxed unsigned NMS keys before decimal negation
  ([#250](https://github.com/sv-vibe/clearml-yolo/pull/250),
  [`5523e6c`](https://github.com/sv-vibe/clearml-yolo/commit/5523e6c83165be573adadbdeb89e9679a3885ca0))

- **evaluation**: Reject record-valued confidences
  ([#250](https://github.com/sv-vibe/clearml-yolo/pull/250),
  [`5523e6c`](https://github.com/sv-vibe/clearml-yolo/commit/5523e6c83165be573adadbdeb89e9679a3885ca0))

- **evaluation**: Validate evidence scores before float32 conversion
  ([#250](https://github.com/sv-vibe/clearml-yolo/pull/250),
  [`5523e6c`](https://github.com/sv-vibe/clearml-yolo/commit/5523e6c83165be573adadbdeb89e9679a3885ca0))

- **metrics**: Cancel symbolic terms before comparing NMS scores
  ([#250](https://github.com/sv-vibe/clearml-yolo/pull/250),
  [`5523e6c`](https://github.com/sv-vibe/clearml-yolo/commit/5523e6c83165be573adadbdeb89e9679a3885ca0))

- **metrics**: Cast prediction confidence to float32 before evaluation
  ([#250](https://github.com/sv-vibe/clearml-yolo/pull/250),
  [`5523e6c`](https://github.com/sv-vibe/clearml-yolo/commit/5523e6c83165be573adadbdeb89e9679a3885ca0))

- **metrics**: Evaluate prediction confidence as NumPy float32
  ([#250](https://github.com/sv-vibe/clearml-yolo/pull/250),
  [`5523e6c`](https://github.com/sv-vibe/clearml-yolo/commit/5523e6c83165be573adadbdeb89e9679a3885ca0))

- **metrics**: Preserve configured cutoff precision in preprocessing
  ([#250](https://github.com/sv-vibe/clearml-yolo/pull/250),
  [`5523e6c`](https://github.com/sv-vibe/clearml-yolo/commit/5523e6c83165be573adadbdeb89e9679a3885ca0))

- **metrics**: Preserve exact operands and compact powers in NMS keys
  ([#250](https://github.com/sv-vibe/clearml-yolo/pull/250),
  [`5523e6c`](https://github.com/sv-vibe/clearml-yolo/commit/5523e6c83165be573adadbdeb89e9679a3885ca0))

- **metrics**: Preserve stored precision against symbolic NMS peers
  ([#250](https://github.com/sv-vibe/clearml-yolo/pull/250),
  [`5523e6c`](https://github.com/sv-vibe/clearml-yolo/commit/5523e6c83165be573adadbdeb89e9679a3885ca0))

- **metrics**: Preserve symbolic NMS ordering for nested signs
  ([#250](https://github.com/sv-vibe/clearml-yolo/pull/250),
  [`5523e6c`](https://github.com/sv-vibe/clearml-yolo/commit/5523e6c83165be573adadbdeb89e9679a3885ca0))

- **metrics**: Simplify nested sums in symbolic NMS keys
  ([#250](https://github.com/sv-vibe/clearml-yolo/pull/250),
  [`5523e6c`](https://github.com/sv-vibe/clearml-yolo/commit/5523e6c83165be573adadbdeb89e9679a3885ca0))

- **metrics**: Validate observed confidence values before conversion
  ([#250](https://github.com/sv-vibe/clearml-yolo/pull/250),
  [`5523e6c`](https://github.com/sv-vibe/clearml-yolo/commit/5523e6c83165be573adadbdeb89e9679a3885ca0))

### Refactoring

- **metrics**: Let NumPy convert every score column
  ([#250](https://github.com/sv-vibe/clearml-yolo/pull/250),
  [`5523e6c`](https://github.com/sv-vibe/clearml-yolo/commit/5523e6c83165be573adadbdeb89e9679a3885ca0))

### Testing

- **metrics**: Verify outputs against float32 reference scores
  ([#250](https://github.com/sv-vibe/clearml-yolo/pull/250),
  [`5523e6c`](https://github.com/sv-vibe/clearml-yolo/commit/5523e6c83165be573adadbdeb89e9679a3885ca0))


## v0.53.3 (2026-12-02)

### Bug Fixes

- Rank numeric confidence strings by value during evaluation
  ([#229](https://github.com/sv-vibe/clearml-yolo/pull/229),
  [`0b38adf`](https://github.com/sv-vibe/clearml-yolo/commit/0b38adfc2686267ccf9873cd2036b49f51632bf7))

- Retain exact numeric objects during confidence normalization
  ([#229](https://github.com/sv-vibe/clearml-yolo/pull/229),
  [`0b38adf`](https://github.com/sv-vibe/clearml-yolo/commit/0b38adfc2686267ccf9873cd2036b49f51632bf7))


## v0.53.2 (2026-12-02)

### Bug Fixes

- Preserve lexical confusion-matrix axes in evaluation workbooks
  ([#228](https://github.com/sv-vibe/clearml-yolo/pull/228),
  [`8a4bdea`](https://github.com/sv-vibe/clearml-yolo/commit/8a4bdea9eab6055df9d8cc8e4bfc26bb8195348d))

### Chores

- Align lint exceptions with their supported tooling
  ([#223](https://github.com/sv-vibe/clearml-yolo/pull/223),
  [`2340cd8`](https://github.com/sv-vibe/clearml-yolo/commit/2340cd81fe49c2a7655a44288b3795c65758650a))

- Narrow static analysis suppressions to their owners
  ([#223](https://github.com/sv-vibe/clearml-yolo/pull/223),
  [`2340cd8`](https://github.com/sv-vibe/clearml-yolo/commit/2340cd81fe49c2a7655a44288b3795c65758650a))

### Code Style

- Restore formatting for mutation diagnostics and git arguments
  ([#223](https://github.com/sv-vibe/clearml-yolo/pull/223),
  [`2340cd8`](https://github.com/sv-vibe/clearml-yolo/commit/2340cd81fe49c2a7655a44288b3795c65758650a))

### Testing

- Check unavailable AP with a scalar NaN predicate
  ([#228](https://github.com/sv-vibe/clearml-yolo/pull/228),
  [`8a4bdea`](https://github.com/sv-vibe/clearml-yolo/commit/8a4bdea9eab6055df9d8cc8e4bfc26bb8195348d))


## v0.53.1 (2026-12-01)

### Bug Fixes

- Preserve literal class labels in evaluation workbooks
  ([#222](https://github.com/sv-vibe/clearml-yolo/pull/222),
  [`db6642e`](https://github.com/sv-vibe/clearml-yolo/commit/db6642e94e698246293d42c9c1ba849bdc3c47f3))

### Refactoring

- Consolidate file hashing and redundant preflight tests
  ([#216](https://github.com/sv-vibe/clearml-yolo/pull/216),
  [`1c86d83`](https://github.com/sv-vibe/clearml-yolo/commit/1c86d8340a64f313cb5d779e6975ded2c0cea035))

- Reuse file hashing in asset and tracking adapters
  ([#216](https://github.com/sv-vibe/clearml-yolo/pull/216),
  [`1c86d83`](https://github.com/sv-vibe/clearml-yolo/commit/1c86d8340a64f313cb5d779e6975ded2c0cea035))

- Reuse fixed evaluation status and capture reporting parity
  ([#219](https://github.com/sv-vibe/clearml-yolo/pull/219),
  [`b62fb9c`](https://github.com/sv-vibe/clearml-yolo/commit/b62fb9c1ca4d35f14d9e503b4e81cd22d9617701))

- Share file hashing and consolidate preflight coverage
  ([#216](https://github.com/sv-vibe/clearml-yolo/pull/216),
  [`1c86d83`](https://github.com/sv-vibe/clearml-yolo/commit/1c86d8340a64f313cb5d779e6975ded2c0cea035))


## v0.53.0 (2026-11-30)

### Documentation

- Consolidate the CV manual and maintainer reference
  ([`2580b17`](https://github.com/sv-vibe/clearml-yolo/commit/2580b1799a7212663d09c7ac3c6458abde7f9dc5))

- Restore the full Russian manual and its cross-links
  ([`b3e14ee`](https://github.com/sv-vibe/clearml-yolo/commit/b3e14ee980f8e752322c4cb401c18cafe109a231))

### Features

- **config**: Validate and replay backend-specific model recipes
  ([`286db3a`](https://github.com/sv-vibe/clearml-yolo/commit/286db3adb6f1053269b7362de37e4f17ea779899))


## v0.52.1 (2026-11-29)

### Bug Fixes

- **deps**: Install the metrics and reporting releases over Git SSH
  ([#204](https://github.com/sv-vibe/clearml-yolo/pull/204),
  [`6730a96`](https://github.com/sv-vibe/clearml-yolo/commit/6730a9607599158f5fbf21ba87684783307b774a))

### Documentation

- Move issue tracking to GitHub ([#45](https://github.com/sv-vibe/clearml-yolo/pull/45),
  [`9468cac`](https://github.com/sv-vibe/clearml-yolo/commit/9468cacd2ed7969a71f7920ec1fec847714fb8d7))


## v0.52.0 (2026-11-29)

### Continuous Integration

- **release**: Push release commits with a deploy key
  ([`7b3aeb6`](https://github.com/sv-vibe/clearml-yolo/commit/7b3aeb67943bf82b1b14b987a9f09761c02b8a6d))

### Documentation

- Align dataset and evaluation decisions with current master
  ([`24f2a27`](https://github.com/sv-vibe/clearml-yolo/commit/24f2a27ae835859891516017af57d44fd392511e))

- Clarify validation publication and glossary defaults
  ([`7519fa6`](https://github.com/sv-vibe/clearml-yolo/commit/7519fa632eaab577ccbab9bf58fc789ab9a44a52))

- Consolidate architecture decisions into one register
  ([`879f17b`](https://github.com/sv-vibe/clearml-yolo/commit/879f17ba47f5a9ad7b3392e0e3b2a491cefa6d6e))

### Features

- Integrate the GPU queue and versioned dataset handoff (SIP-477)
  ([`c97e31d`](https://github.com/sv-vibe/clearml-yolo/commit/c97e31db514aafbc163b84a967c6e7d1386902df))


## v0.51.10 (2026-11-27)

### Bug Fixes

- **deps**: Require digital-metrics 0.7.0 or newer (SIP-337)
  ([`32ed5d6`](https://github.com/sv-vibe/clearml-yolo/commit/32ed5d6db4786672df75041c5f94da9f44f502dc))


## v0.51.9 (2026-11-27)

### Bug Fixes

- Reject the reserved background class during ground truth conversion (SIP-275)
  ([`40ade19`](https://github.com/sv-vibe/clearml-yolo/commit/40ade19534fddd4b9eee6ea1b293781470d70ae9))

- **deps**: Require requests 2.32.4 for host-scoped netrc credentials
  ([`c64dd92`](https://github.com/sv-vibe/clearml-yolo/commit/c64dd92478b55682cdbf6c2e169b2f51299a6dff))

### Documentation

- Complete dataframe and export decision contracts
  ([`a3ef385`](https://github.com/sv-vibe/clearml-yolo/commit/a3ef3853ed7374a9824cc3d663254716353ed9c2))

- Group related decisions by workflow and subsystem
  ([`b65b12e`](https://github.com/sv-vibe/clearml-yolo/commit/b65b12e2094584788d26d0f287b75d481730fe0f))

- Record current features in living ADRs (SIP-340)
  ([`df37e58`](https://github.com/sv-vibe/clearml-yolo/commit/df37e5858211ca09c3ba23c0446c4d2f4bd7d407))

### Refactoring

- Prune redundant checks and consolidate batch storage
  ([`de9baef`](https://github.com/sv-vibe/clearml-yolo/commit/de9baef11a22d8bf8f730c3b77835f8423f1d4ad))

### Testing

- Remove checks for omitted typed arguments
  ([`5e48082`](https://github.com/sv-vibe/clearml-yolo/commit/5e48082826037f8ed1a78b2b86a7231dc0d38753))


## v0.51.8 (2026-11-27)

### Bug Fixes

- **deps**: Raise the hydra-core floor to 1.3.2 (SIP-335)
  ([`b3a11ab`](https://github.com/sv-vibe/clearml-yolo/commit/b3a11ab1dc54cea04833185dace2bd832406dfb7))


## v0.51.7 (2026-11-26)

### Bug Fixes

- **weights**: Pin timm 1.0.31 exactly with the weights-2026-11-25 release (SIP-327)
  ([#31](https://github.com/sv-vibe/clearml-yolo/pull/31),
  [`b0bf9dd`](https://github.com/sv-vibe/clearml-yolo/commit/b0bf9dd5bae7594dbde1ad1c7c38755a48e59471))

### Documentation

- **weights**: Say the timm guard test compares the installed timm (SIP-327)
  ([#31](https://github.com/sv-vibe/clearml-yolo/pull/31),
  [`b0bf9dd`](https://github.com/sv-vibe/clearml-yolo/commit/b0bf9dd5bae7594dbde1ad1c7c38755a48e59471))


## v0.51.6 (2026-11-25)

### Bug Fixes

- **storage**: Double-quote class names in prepared data.yaml (SIP-325)
  ([#30](https://github.com/sv-vibe/clearml-yolo/pull/30),
  [`9f935b2`](https://github.com/sv-vibe/clearml-yolo/commit/9f935b2632d5660b853e961e1bdd0c00cdc4ea7c))

- **yolo**: Classify Ultralytics 8.4.218 tile keys and pin NMS IoU 0.7 (SIP-325)
  ([#30](https://github.com/sv-vibe/clearml-yolo/pull/30),
  [`9f935b2`](https://github.com/sv-vibe/clearml-yolo/commit/9f935b2632d5660b853e961e1bdd0c00cdc4ea7c))

- **yolo**: Compare ground-truth classes from nc as Ultralytics 8.4.184 derives them (SIP-325)
  ([#30](https://github.com/sv-vibe/clearml-yolo/pull/30),
  [`9f935b2`](https://github.com/sv-vibe/clearml-yolo/commit/9f935b2632d5660b853e961e1bdd0c00cdc4ea7c))

- **yolo**: Give the batch-probe validation dataset its image files (SIP-325)
  ([#30](https://github.com/sv-vibe/clearml-yolo/pull/30),
  [`9f935b2`](https://github.com/sv-vibe/clearml-yolo/commit/9f935b2632d5660b853e961e1bdd0c00cdc4ea7c))

- **yolo**: Keep CY working and NMS IoU at 0.7 under Ultralytics 8.4.218 (SIP-325)
  ([#30](https://github.com/sv-vibe/clearml-yolo/pull/30),
  [`9f935b2`](https://github.com/sv-vibe/clearml-yolo/commit/9f935b2632d5660b853e961e1bdd0c00cdc4ea7c))

- **yolo**: Name the exception type when YAML 1.1 class names are unusable (SIP-325)
  ([#30](https://github.com/sv-vibe/clearml-yolo/pull/30),
  [`9f935b2`](https://github.com/sv-vibe/clearml-yolo/commit/9f935b2632d5660b853e961e1bdd0c00cdc4ea7c))

- **yolo**: Omit the native predictor prompts attribute from recorded arguments (SIP-325)
  ([#30](https://github.com/sv-vibe/clearml-yolo/pull/30),
  [`9f935b2`](https://github.com/sv-vibe/clearml-yolo/commit/9f935b2632d5660b853e961e1bdd0c00cdc4ea7c))

- **yolo**: Read ground-truth class names exactly as Ultralytics 8.4.184 does (SIP-325)
  ([#30](https://github.com/sv-vibe/clearml-yolo/pull/30),
  [`9f935b2`](https://github.com/sv-vibe/clearml-yolo/commit/9f935b2632d5660b853e961e1bdd0c00cdc4ea7c))

- **yolo**: Refuse ground-truth class names the installed YAML reader changes (SIP-325)
  ([#30](https://github.com/sv-vibe/clearml-yolo/pull/30),
  [`9f935b2`](https://github.com/sv-vibe/clearml-yolo/commit/9f935b2632d5660b853e961e1bdd0c00cdc4ea7c))

### Documentation

- **yolo**: Correct tiling scope and the commands an unclassified key stops (SIP-325)
  ([#30](https://github.com/sv-vibe/clearml-yolo/pull/30),
  [`9f935b2`](https://github.com/sv-vibe/clearml-yolo/commit/9f935b2632d5660b853e961e1bdd0c00cdc4ea7c))

- **yolo**: Name cy-batch-estimate among the commands an unclassified key stops (SIP-325)
  ([#30](https://github.com/sv-vibe/clearml-yolo/pull/30),
  [`9f935b2`](https://github.com/sv-vibe/clearml-yolo/commit/9f935b2632d5660b853e961e1bdd0c00cdc4ea7c))

- **yolo**: Place the cy-init-config and cy-batch-estimate unclassified-key failures (SIP-325)
  ([#30](https://github.com/sv-vibe/clearml-yolo/pull/30),
  [`9f935b2`](https://github.com/sv-vibe/clearml-yolo/commit/9f935b2632d5660b853e961e1bdd0c00cdc4ea7c))

- **yolo**: Say cy-init-config still parses arguments before an unclassified key fails (SIP-325)
  ([#30](https://github.com/sv-vibe/clearml-yolo/pull/30),
  [`9f935b2`](https://github.com/sv-vibe/clearml-yolo/commit/9f935b2632d5660b853e961e1bdd0c00cdc4ea7c))

### Testing

- **storage**: Check data.yaml class-name quoting on the written text (SIP-325)
  ([#30](https://github.com/sv-vibe/clearml-yolo/pull/30),
  [`9f935b2`](https://github.com/sv-vibe/clearml-yolo/commit/9f935b2632d5660b853e961e1bdd0c00cdc4ea7c))

- **yolo**: Keep ground-truth names readable after the YAML 1.1 retry (SIP-325)
  ([#30](https://github.com/sv-vibe/clearml-yolo/pull/30),
  [`9f935b2`](https://github.com/sv-vibe/clearml-yolo/commit/9f935b2632d5660b853e961e1bdd0c00cdc4ea7c))

- **yolo**: Pin the refusal messages and the SIP-325 fixes against their mutants (SIP-325)
  ([#30](https://github.com/sv-vibe/clearml-yolo/pull/30),
  [`9f935b2`](https://github.com/sv-vibe/clearml-yolo/commit/9f935b2632d5660b853e961e1bdd0c00cdc4ea7c))

- **yolo**: Prove recorded prediction arguments omit predictor prompts (SIP-325)
  ([#30](https://github.com/sv-vibe/clearml-yolo/pull/30),
  [`9f935b2`](https://github.com/sv-vibe/clearml-yolo/commit/9f935b2632d5660b853e961e1bdd0c00cdc4ea7c))

- **yolo**: Register Hydra configurations in the template-change preflight test (SIP-325)
  ([#30](https://github.com/sv-vibe/clearml-yolo/pull/30),
  [`9f935b2`](https://github.com/sv-vibe/clearml-yolo/commit/9f935b2632d5660b853e961e1bdd0c00cdc4ea7c))


## v0.51.5 (2026-11-23)

### Bug Fixes

- **cli**: Name the real cause in four error and log messages (SIP-207)
  ([#23](https://github.com/sv-vibe/clearml-yolo/pull/23),
  [`5fcbda0`](https://github.com/sv-vibe/clearml-yolo/commit/5fcbda085781ad9c7d6de641228b7934e879b3e3))

- **predict**: Say a directory given as weights is not a file and fix the weights rules (SIP-207)
  ([#23](https://github.com/sv-vibe/clearml-yolo/pull/23),
  [`5fcbda0`](https://github.com/sv-vibe/clearml-yolo/commit/5fcbda085781ad9c7d6de641228b7934e879b3e3))

### Testing

- Pin the memory-budget upper bound and the range-error reasons (SIP-207)
  ([#23](https://github.com/sv-vibe/clearml-yolo/pull/23),
  [`5fcbda0`](https://github.com/sv-vibe/clearml-yolo/commit/5fcbda085781ad9c7d6de641228b7934e879b3e3))


## v0.51.4 (2026-11-23)

### Bug Fixes

- **dataset-cache**: Reject a cached dataset whose classes include the reserved label (SIP-218)
  ([#21](https://github.com/sv-vibe/clearml-yolo/pull/21),
  [`c21664e`](https://github.com/sv-vibe/clearml-yolo/commit/c21664eb8d9427ae256f89d159799165bc7a42f9))

- **ground-truth**: Reject the reserved label "background" when the ground truth is first read
  (SIP-218) ([#21](https://github.com/sv-vibe/clearml-yolo/pull/21),
  [`c21664e`](https://github.com/sv-vibe/clearml-yolo/commit/c21664eb8d9427ae256f89d159799165bc7a42f9))

### Code Style

- Apply ruff import order and formatting (SIP-218)
  ([#21](https://github.com/sv-vibe/clearml-yolo/pull/21),
  [`c21664e`](https://github.com/sv-vibe/clearml-yolo/commit/c21664eb8d9427ae256f89d159799165bc7a42f9))

### Documentation

- State both errors of a cache hit that records the reserved label (SIP-218)
  ([#21](https://github.com/sv-vibe/clearml-yolo/pull/21),
  [`c21664e`](https://github.com/sv-vibe/clearml-yolo/commit/c21664eb8d9427ae256f89d159799165bc7a42f9))

- State where each command rejects the reserved label (SIP-218)
  ([#21](https://github.com/sv-vibe/clearml-yolo/pull/21),
  [`c21664e`](https://github.com/sv-vibe/clearml-yolo/commit/c21664eb8d9427ae256f89d159799165bc7a42f9))

### Testing

- Import the dataframe validator from its owning module (SIP-218)
  ([#21](https://github.com/sv-vibe/clearml-yolo/pull/21),
  [`c21664e`](https://github.com/sv-vibe/clearml-yolo/commit/c21664eb8d9427ae256f89d159799165bc7a42f9))


## v0.51.3 (2026-11-23)

### Bug Fixes

- **pipeline**: Skip the report stage when the comparison was skipped and none exists (SIP-212)
  ([#22](https://github.com/sv-vibe/clearml-yolo/pull/22),
  [`15fe9f3`](https://github.com/sv-vibe/clearml-yolo/commit/15fe9f3039ddf692e1f423375af4bcd02808c745))

### Documentation

- Quote the report skip reason and name the comparison manifest (SIP-212)
  ([#22](https://github.com/sv-vibe/clearml-yolo/pull/22),
  [`15fe9f3`](https://github.com/sv-vibe/clearml-yolo/commit/15fe9f3039ddf692e1f423375af4bcd02808c745))

### Testing

- Cover evaluating weights without comparison on a fresh run directory (SIP-212)
  ([#22](https://github.com/sv-vibe/clearml-yolo/pull/22),
  [`15fe9f3`](https://github.com/sv-vibe/clearml-yolo/commit/15fe9f3039ddf692e1f423375af4bcd02808c745))

- Let the metrics fake create its output directory (SIP-212)
  ([#22](https://github.com/sv-vibe/clearml-yolo/pull/22),
  [`15fe9f3`](https://github.com/sv-vibe/clearml-yolo/commit/15fe9f3039ddf692e1f423375af4bcd02808c745))

- Pin the report skip reason when a comparison was expected (SIP-212)
  ([#22](https://github.com/sv-vibe/clearml-yolo/pull/22),
  [`15fe9f3`](https://github.com/sv-vibe/clearml-yolo/commit/15fe9f3039ddf692e1f423375af4bcd02808c745))


## v0.51.2 (2026-11-23)

### Bug Fixes

- **cli**: Make help text match behavior and hide internal Hydra groups (SIP-208)
  ([#24](https://github.com/sv-vibe/clearml-yolo/pull/24),
  [`36c5fd6`](https://github.com/sv-vibe/clearml-yolo/commit/36c5fd6aad620e184209d815df3a602f4c96b10c))

### Chores

- **tooling**: Point the local-deps error at the approved revisions and quote it (SIP-208)
  ([#24](https://github.com/sv-vibe/clearml-yolo/pull/24),
  [`36c5fd6`](https://github.com/sv-vibe/clearml-yolo/commit/36c5fd6aad620e184209d815df3a602f4c96b10c))

### Testing

- Observe the Hydra help construction in process (SIP-208)
  ([#24](https://github.com/sv-vibe/clearml-yolo/pull/24),
  [`36c5fd6`](https://github.com/sv-vibe/clearml-yolo/commit/36c5fd6aad620e184209d815df3a602f4c96b10c))

- Register the Hydra configurations in the release-config tests (SIP-271)
  ([#25](https://github.com/sv-vibe/clearml-yolo/pull/25),
  [`32e8fa2`](https://github.com/sv-vibe/clearml-yolo/commit/32e8fa27a811a7bf879db1281d12f3aeb534ffd5))


## v0.51.1 (2026-11-23)

### Bug Fixes

- **compare**: Say that the candidate is missing when cy-compare gets no candidate reference
  (SIP-211) ([#27](https://github.com/sv-vibe/clearml-yolo/pull/27),
  [`169e69c`](https://github.com/sv-vibe/clearml-yolo/commit/169e69c49392758aaa6c462b334bce7ecffb2b51))

- **config**: Accept a removed inactive Ultralytics group in standalone detector commands (SIP-205)
  ([#28](https://github.com/sv-vibe/clearml-yolo/pull/28),
  [`9b64228`](https://github.com/sv-vibe/clearml-yolo/commit/9b642289f8275c0a5674835e9fc202ea2ced37bb))

- **config**: Bind every direct command's call before the task, cy-report too (SIP-205)
  ([#28](https://github.com/sv-vibe/clearml-yolo/pull/28),
  [`9b64228`](https://github.com/sv-vibe/clearml-yolo/commit/9b642289f8275c0a5674835e9fc202ea2ced37bb))

- **config**: Check cy-compare's bootstrap and seed and cy-report's config path before the task
  (SIP-205) ([#28](https://github.com/sv-vibe/clearml-yolo/pull/28),
  [`9b64228`](https://github.com/sv-vibe/clearml-yolo/commit/9b642289f8275c0a5674835e9fc202ea2ced37bb))

- **config**: Check cy-train dataset_format and cy native routes with the run's own validators
  (SIP-205) ([#28](https://github.com/sv-vibe/clearml-yolo/pull/28),
  [`9b64228`](https://github.com/sv-vibe/clearml-yolo/commit/9b642289f8275c0a5674835e9fc202ea2ced37bb))

- **config**: Check only what the direct cy run reads (SIP-205)
  ([#28](https://github.com/sv-vibe/clearml-yolo/pull/28),
  [`9b64228`](https://github.com/sv-vibe/clearml-yolo/commit/9b642289f8275c0a5674835e9fc202ea2ced37bb))

- **config**: Keep a removed fiftyone group absent in the direct preflight (SIP-205)
  ([#28](https://github.com/sv-vibe/clearml-yolo/pull/28),
  [`9b64228`](https://github.com/sv-vibe/clearml-yolo/commit/9b642289f8275c0a5674835e9fc202ea2ced37bb))

- **config**: Keep cy-queue's admission rejecting fiftyone=null as on the stack base (SIP-205)
  ([#28](https://github.com/sv-vibe/clearml-yolo/pull/28),
  [`9b64228`](https://github.com/sv-vibe/clearml-yolo/commit/9b642289f8275c0a5674835e9fc202ea2ced37bb))

- **config**: Leave to the run what the direct commands accepted before the preflight (SIP-205)
  ([#28](https://github.com/sv-vibe/clearml-yolo/pull/28),
  [`9b64228`](https://github.com/sv-vibe/clearml-yolo/commit/9b642289f8275c0a5674835e9fc202ea2ced37bb))

- **config**: Make the direct preflight reject only what the run rejects later (SIP-205)
  ([#28](https://github.com/sv-vibe/clearml-yolo/pull/28),
  [`9b64228`](https://github.com/sv-vibe/clearml-yolo/commit/9b642289f8275c0a5674835e9fc202ea2ced37bb))

- **config**: Reject dataset_format=coco for Ultralytics before the ClearML task (SIP-205)
  ([#28](https://github.com/sv-vibe/clearml-yolo/pull/28),
  [`9b64228`](https://github.com/sv-vibe/clearml-yolo/commit/9b642289f8275c0a5674835e9fc202ea2ced37bb))

- **config**: Reject every invalid setting before the ClearML task, skipped stage or not (SIP-205)
  ([#28](https://github.com/sv-vibe/clearml-yolo/pull/28),
  [`9b64228`](https://github.com/sv-vibe/clearml-yolo/commit/9b642289f8275c0a5674835e9fc202ea2ced37bb))

- **config**: Reject fiftyone=null with a hint to fiftyone.enabled=false (SIP-210)
  ([#26](https://github.com/sv-vibe/clearml-yolo/pull/26),
  [`91a187d`](https://github.com/sv-vibe/clearml-yolo/commit/91a187d4d5007b64f6da88b98829170714bc97df))

- **config**: Reject invalid configuration before the ClearML task is created (SIP-205)
  ([#28](https://github.com/sv-vibe/clearml-yolo/pull/28),
  [`9b64228`](https://github.com/sv-vibe/clearml-yolo/commit/9b642289f8275c0a5674835e9fc202ea2ced37bb))

- **config**: Reject unroutable native output keys in cy without a run directory before the task
  (SIP-205) ([#28](https://github.com/sv-vibe/clearml-yolo/pull/28),
  [`9b64228`](https://github.com/sv-vibe/clearml-yolo/commit/9b642289f8275c0a5674835e9fc202ea2ced37bb))

- **config**: Share every direct preflight rejection with the run or cy-queue (SIP-205)
  ([#28](https://github.com/sv-vibe/clearml-yolo/pull/28),
  [`9b64228`](https://github.com/sv-vibe/clearml-yolo/commit/9b642289f8275c0a5674835e9fc202ea2ced37bb))

- **config**: Validate skipped-stage records only with their supported target (SIP-205)
  ([#28](https://github.com/sv-vibe/clearml-yolo/pull/28),
  [`9b64228`](https://github.com/sv-vibe/clearml-yolo/commit/9b642289f8275c0a5674835e9fc202ea2ced37bb))

### Chores

- Remove the session-start hook files and their status script (SIP-247)
  ([#19](https://github.com/sv-vibe/clearml-yolo/pull/19),
  [`4442cd2`](https://github.com/sv-vibe/clearml-yolo/commit/4442cd263ceb2a96598e75326b8d5c5c0e6127fb))

### Documentation

- Correct three statements about the preflight (SIP-205)
  ([#28](https://github.com/sv-vibe/clearml-yolo/pull/28),
  [`9b64228`](https://github.com/sv-vibe/clearml-yolo/commit/9b642289f8275c0a5674835e9fc202ea2ced37bb))

- Hold stage records to their _target_ only without training (SIP-205)
  ([#28](https://github.com/sv-vibe/clearml-yolo/pull/28),
  [`9b64228`](https://github.com/sv-vibe/clearml-yolo/commit/9b642289f8275c0a5674835e9fc202ea2ced37bb))

- List thresholds among the fields that keep the default candidate lookup (SIP-211)
  ([#27](https://github.com/sv-vibe/clearml-yolo/pull/27),
  [`169e69c`](https://github.com/sv-vibe/clearml-yolo/commit/169e69c49392758aaa6c462b334bce7ecffb2b51))

- Name fiftyone.enabled=false as the replacement for a saved fiftyone: null (SIP-210)
  ([#26](https://github.com/sv-vibe/clearml-yolo/pull/26),
  [`91a187d`](https://github.com/sv-vibe/clearml-yolo/commit/91a187d4d5007b64f6da88b98829170714bc97df))

- Name the cy-compare inference check that stays after the task and link the rule's owner (SIP-205)
  ([#28](https://github.com/sv-vibe/clearml-yolo/pull/28),
  [`9b64228`](https://github.com/sv-vibe/clearml-yolo/commit/9b642289f8275c0a5674835e9fc202ea2ced37bb))

- Name the preflight-only rules and the queue's fiftyone: null admission (SIP-205)
  ([#28](https://github.com/sv-vibe/clearml-yolo/pull/28),
  [`9b64228`](https://github.com/sv-vibe/clearml-yolo/commit/9b642289f8275c0a5674835e9fc202ea2ced37bb))

- Say that a saved configuration with fiftyone: null fails too (SIP-210)
  ([#26](https://github.com/sv-vibe/clearml-yolo/pull/26),
  [`91a187d`](https://github.com/sv-vibe/clearml-yolo/commit/91a187d4d5007b64f6da88b98829170714bc97df))

- Say that cy-compare checks candidate_model before the task exists (SIP-211)
  ([#27](https://github.com/sv-vibe/clearml-yolo/pull/27),
  [`169e69c`](https://github.com/sv-vibe/clearml-yolo/commit/169e69c49392758aaa6c462b334bce7ecffb2b51))

- Say that cy-train checks dataset_format and cy checks a null save_dir key before the task
  (SIP-205) ([#28](https://github.com/sv-vibe/clearml-yolo/pull/28),
  [`9b64228`](https://github.com/sv-vibe/clearml-yolo/commit/9b642289f8275c0a5674835e9fc202ea2ced37bb))

- State the preflight rule once and drop the skipped-stage exceptions (SIP-205)
  ([#28](https://github.com/sv-vibe/clearml-yolo/pull/28),
  [`9b64228`](https://github.com/sv-vibe/clearml-yolo/commit/9b642289f8275c0a5674835e9fc202ea2ced37bb))

- State the preflight rule once and say when route errors appear (SIP-205)
  ([#28](https://github.com/sv-vibe/clearml-yolo/pull/28),
  [`9b64228`](https://github.com/sv-vibe/clearml-yolo/commit/9b642289f8275c0a5674835e9fc202ea2ced37bb))

- State the preflight rule, its accepted forms and exceptions as implemented (SIP-205)
  ([#28](https://github.com/sv-vibe/clearml-yolo/pull/28),
  [`9b64228`](https://github.com/sv-vibe/clearml-yolo/commit/9b642289f8275c0a5674835e9fc202ea2ced37bb))

### Refactoring

- **dataset**: Keep the CSV dataset policy pure in core (SIP-205)
  ([#28](https://github.com/sv-vibe/clearml-yolo/pull/28),
  [`9b64228`](https://github.com/sv-vibe/clearml-yolo/commit/9b642289f8275c0a5674835e9fc202ea2ced37bb))

### Testing

- Check the SIP-211 candidate cases through the command preflight (SIP-205)
  ([#28](https://github.com/sv-vibe/clearml-yolo/pull/28),
  [`9b64228`](https://github.com/sv-vibe/clearml-yolo/commit/9b642289f8275c0a5674835e9fc202ea2ced37bb))

- Cover a valid fiftyone group in the null check (SIP-210)
  ([#26](https://github.com/sv-vibe/clearml-yolo/pull/26),
  [`91a187d`](https://github.com/sv-vibe/clearml-yolo/commit/91a187d4d5007b64f6da88b98829170714bc97df))

- Cover an interpolated and a null candidate_model (SIP-211)
  ([#27](https://github.com/sv-vibe/clearml-yolo/pull/27),
  [`169e69c`](https://github.com/sv-vibe/clearml-yolo/commit/169e69c49392758aaa6c462b334bce7ecffb2b51))

- Cover the dataset store and the run directory cache rule (SIP-205)
  ([#28](https://github.com/sv-vibe/clearml-yolo/pull/28),
  [`9b64228`](https://github.com/sv-vibe/clearml-yolo/commit/9b642289f8275c0a5674835e9fc202ea2ced37bb))

- Cover the detector settings projection (SIP-205)
  ([#28](https://github.com/sv-vibe/clearml-yolo/pull/28),
  [`9b64228`](https://github.com/sv-vibe/clearml-yolo/commit/9b642289f8275c0a5674835e9fc202ea2ced37bb))

- Cover the preflight's routes, records and export inputs (SIP-205)
  ([#28](https://github.com/sv-vibe/clearml-yolo/pull/28),
  [`9b64228`](https://github.com/sv-vibe/clearml-yolo/commit/9b642289f8275c0a5674835e9fc202ea2ced37bb))

- Feed published Agent run snapshots through the preflight (SIP-205)
  ([#28](https://github.com/sv-vibe/clearml-yolo/pull/28),
  [`9b64228`](https://github.com/sv-vibe/clearml-yolo/commit/9b642289f8275c0a5674835e9fc202ea2ced37bb))

- Import pycocotools.cocoeval before patching it (SIP-269)
  ([#20](https://github.com/sv-vibe/clearml-yolo/pull/20),
  [`e321313`](https://github.com/sv-vibe/clearml-yolo/commit/e321313babaf8fdc7169cda4a69f81bc5a28634e))

- Prove an aliased stage record target is left to the run after training (SIP-205)
  ([#28](https://github.com/sv-vibe/clearml-yolo/pull/28),
  [`9b64228`](https://github.com/sv-vibe/clearml-yolo/commit/9b642289f8275c0a5674835e9fc202ea2ced37bb))

- Prove fiftyone=null fails before the ClearML task is created (SIP-210)
  ([#26](https://github.com/sv-vibe/clearml-yolo/pull/26),
  [`91a187d`](https://github.com/sv-vibe/clearml-yolo/commit/91a187d4d5007b64f6da88b98829170714bc97df))

- Register the Hydra configurations in the default-candidate test (SIP-211)
  ([#27](https://github.com/sv-vibe/clearml-yolo/pull/27),
  [`169e69c`](https://github.com/sv-vibe/clearml-yolo/commit/169e69c49392758aaa6c462b334bce7ecffb2b51))


## v0.51.0 (2026-11-21)

### Code Style

- Drop the trailing blank line from the agent workflow files
  ([#18](https://github.com/sv-vibe/clearml-yolo/pull/18),
  [`6f70545`](https://github.com/sv-vibe/clearml-yolo/commit/6f70545d69991792f94f228c7a3301f87a16d444))

### Documentation

- Make the Linear status carry the triage role (SIP-234)
  ([#17](https://github.com/sv-vibe/clearml-yolo/pull/17),
  [`c65d15e`](https://github.com/sv-vibe/clearml-yolo/commit/c65d15ee05b3aa10df092d7d30c50b5ff066f8ab))

- Record the approved report-generator revision for 0.3.0
  ([#18](https://github.com/sv-vibe/clearml-yolo/pull/18),
  [`6f70545`](https://github.com/sv-vibe/clearml-yolo/commit/6f70545d69991792f94f228c7a3301f87a16d444))

- State the issue status on create and the triage query (SIP-234)
  ([#17](https://github.com/sv-vibe/clearml-yolo/pull/17),
  [`c65d15e`](https://github.com/sv-vibe/clearml-yolo/commit/c65d15ee05b3aa10df092d7d30c50b5ff066f8ab))

- **report**: State which example-count columns cy-report shows
  ([#18](https://github.com/sv-vibe/clearml-yolo/pull/18),
  [`6f70545`](https://github.com/sv-vibe/clearml-yolo/commit/6f70545d69991792f94f228c7a3301f87a16d444))

### Features

- **report**: Write the business workbook in the fixed-column layout
  ([#18](https://github.com/sv-vibe/clearml-yolo/pull/18),
  [`6f70545`](https://github.com/sv-vibe/clearml-yolo/commit/6f70545d69991792f94f228c7a3301f87a16d444))

- **report**: Write the fixed-column business workbook on report-generator 0.3.0 (SIP-242)
  ([#18](https://github.com/sv-vibe/clearml-yolo/pull/18),
  [`6f70545`](https://github.com/sv-vibe/clearml-yolo/commit/6f70545d69991792f94f228c7a3301f87a16d444))

### Testing

- **report**: Cover the custom report configuration and the comparison sheet
  ([#18](https://github.com/sv-vibe/clearml-yolo/pull/18),
  [`6f70545`](https://github.com/sv-vibe/clearml-yolo/commit/6f70545d69991792f94f228c7a3301f87a16d444))

- **report**: Pass the dashboards to build_reports explicitly
  ([#18](https://github.com/sv-vibe/clearml-yolo/pull/18),
  [`6f70545`](https://github.com/sv-vibe/clearml-yolo/commit/6f70545d69991792f94f228c7a3301f87a16d444))

- **report**: Pin business number formats, comparison colours and legend fills
  ([#18](https://github.com/sv-vibe/clearml-yolo/pull/18),
  [`6f70545`](https://github.com/sv-vibe/clearml-yolo/commit/6f70545d69991792f94f228c7a3301f87a16d444))


## v0.50.2 (2026-11-21)

### Bug Fixes

- **download-weights**: Point the failure hint at the user documentation (SIP-189)
  ([#15](https://github.com/sv-vibe/clearml-yolo/pull/15),
  [`10ec828`](https://github.com/sv-vibe/clearml-yolo/commit/10ec828520dde2a4dbd11ea6600220ecf5b852b2))

### Chores

- Remove git hook configuration and installers
  ([#14](https://github.com/sv-vibe/clearml-yolo/pull/14),
  [`4391b4f`](https://github.com/sv-vibe/clearml-yolo/commit/4391b4f60809f10d89314bf394891d78823334a3))

### Documentation

- Add evaluation, ClearML and FiftyOne configuration and the publication page (SIP-182)
  ([#15](https://github.com/sv-vibe/clearml-yolo/pull/15),
  [`10ec828`](https://github.com/sv-vibe/clearml-yolo/commit/10ec828520dde2a4dbd11ea6600220ecf5b852b2))

- Add installation, configuration basics and workspace pages (SIP-180)
  ([#15](https://github.com/sv-vibe/clearml-yolo/pull/15),
  [`10ec828`](https://github.com/sv-vibe/clearml-yolo/commit/10ec828520dde2a4dbd11ea6600220ecf5b852b2))

- Add scenarios, queue page and index, shorten the README, update the documentation rules (SIP-191)
  ([#15](https://github.com/sv-vibe/clearml-yolo/pull/15),
  [`10ec828`](https://github.com/sv-vibe/clearml-yolo/commit/10ec828520dde2a4dbd11ea6600220ecf5b852b2))

- Add the cy and cy-train command pages (SIP-185)
  ([#15](https://github.com/sv-vibe/clearml-yolo/pull/15),
  [`10ec828`](https://github.com/sv-vibe/clearml-yolo/commit/10ec828520dde2a4dbd11ea6600220ecf5b852b2))

- Add the cy-compare command page (SIP-190) ([#15](https://github.com/sv-vibe/clearml-yolo/pull/15),
  [`10ec828`](https://github.com/sv-vibe/clearml-yolo/commit/10ec828520dde2a4dbd11ea6600220ecf5b852b2))

- Add the cy-export command page (SIP-188) ([#15](https://github.com/sv-vibe/clearml-yolo/pull/15),
  [`10ec828`](https://github.com/sv-vibe/clearml-yolo/commit/10ec828520dde2a4dbd11ea6600220ecf5b852b2))

- Add the cy-metrics, cy-report and cy-ground-truth command pages (SIP-187)
  ([#15](https://github.com/sv-vibe/clearml-yolo/pull/15),
  [`10ec828`](https://github.com/sv-vibe/clearml-yolo/commit/10ec828520dde2a4dbd11ea6600220ecf5b852b2))

- Add the cy-predict and cy-val command pages (SIP-186)
  ([#15](https://github.com/sv-vibe/clearml-yolo/pull/15),
  [`10ec828`](https://github.com/sv-vibe/clearml-yolo/commit/10ec828520dde2a4dbd11ea6600220ecf5b852b2))

- Add the file format pages (SIP-183) ([#15](https://github.com/sv-vibe/clearml-yolo/pull/15),
  [`10ec828`](https://github.com/sv-vibe/clearml-yolo/commit/10ec828520dde2a4dbd11ea6600220ecf5b852b2))

- Add the model and transforms configuration reference (SIP-181)
  ([#15](https://github.com/sv-vibe/clearml-yolo/pull/15),
  [`10ec828`](https://github.com/sv-vibe/clearml-yolo/commit/10ec828520dde2a4dbd11ea6600220ecf5b852b2))

- Add the native Ultralytics configuration reference (SIP-184)
  ([#15](https://github.com/sv-vibe/clearml-yolo/pull/15),
  [`10ec828`](https://github.com/sv-vibe/clearml-yolo/commit/10ec828520dde2a4dbd11ea6600220ecf5b852b2))

- Add the Russian user documentation tree (SIP-178)
  ([#15](https://github.com/sv-vibe/clearml-yolo/pull/15),
  [`10ec828`](https://github.com/sv-vibe/clearml-yolo/commit/10ec828520dde2a4dbd11ea6600220ecf5b852b2))

- Add the user-facing glossary (SIP-179) ([#15](https://github.com/sv-vibe/clearml-yolo/pull/15),
  [`10ec828`](https://github.com/sv-vibe/clearml-yolo/commit/10ec828520dde2a4dbd11ea6600220ecf5b852b2))

- Add the utility command pages (SIP-189) ([#15](https://github.com/sv-vibe/clearml-yolo/pull/15),
  [`10ec828`](https://github.com/sv-vibe/clearml-yolo/commit/10ec828520dde2a4dbd11ea6600220ecf5b852b2))

- Align page terminology with the verified glossary (SIP-179)
  ([#15](https://github.com/sv-vibe/clearml-yolo/pull/15),
  [`10ec828`](https://github.com/sv-vibe/clearml-yolo/commit/10ec828520dde2a4dbd11ea6600220ecf5b852b2))

- Close the gaps the second review found in the documentation rules (SIP-191)
  ([#15](https://github.com/sv-vibe/clearml-yolo/pull/15),
  [`10ec828`](https://github.com/sv-vibe/clearml-yolo/commit/10ec828520dde2a4dbd11ea6600220ecf5b852b2))

- Compress agent instructions and docs into AGENTS.md and DOCS.md
  ([#14](https://github.com/sv-vibe/clearml-yolo/pull/14),
  [`4391b4f`](https://github.com/sv-vibe/clearml-yolo/commit/4391b4f60809f10d89314bf394891d78823334a3))

- Compress agent instructions and docs into AGENTS.md and DOCS.md (SIP-159)
  ([#14](https://github.com/sv-vibe/clearml-yolo/pull/14),
  [`4391b4f`](https://github.com/sv-vibe/clearml-yolo/commit/4391b4f60809f10d89314bf394891d78823334a3))

- Correct examples that failed in the live pass (SIP-192)
  ([#15](https://github.com/sv-vibe/clearml-yolo/pull/15),
  [`10ec828`](https://github.com/sv-vibe/clearml-yolo/commit/10ec828520dde2a4dbd11ea6600220ecf5b852b2))

- Correct standalone run-directory paths, add the install command and licence notices (SIP-192)
  ([#15](https://github.com/sv-vibe/clearml-yolo/pull/15),
  [`10ec828`](https://github.com/sv-vibe/clearml-yolo/commit/10ec828520dde2a4dbd11ea6600220ecf5b852b2))

- Point DOCS.md at the current user documentation (SIP-191)
  ([#15](https://github.com/sv-vibe/clearml-yolo/pull/15),
  [`10ec828`](https://github.com/sv-vibe/clearml-yolo/commit/10ec828520dde2a4dbd11ea6600220ecf5b852b2))

- Restore the facts the comparison pass dropped, verified against the code (SIP-192)
  ([#15](https://github.com/sv-vibe/clearml-yolo/pull/15),
  [`10ec828`](https://github.com/sv-vibe/clearml-yolo/commit/10ec828520dde2a4dbd11ea6600220ecf5b852b2))

- Tighten the documentation rules after independent review (SIP-191)
  ([#15](https://github.com/sv-vibe/clearml-yolo/pull/15),
  [`10ec828`](https://github.com/sv-vibe/clearml-yolo/commit/10ec828520dde2a4dbd11ea6600220ecf5b852b2))


## v0.50.1 (2026-11-17)

### Bug Fixes

- Point the weights download hint at the feature documentation
  ([#12](https://github.com/sv-vibe/clearml-yolo/pull/12),
  [`b320ffa`](https://github.com/sv-vibe/clearml-yolo/commit/b320ffa08ce3f4e03c84726e458ac5fb87dd4a43))

### Documentation

- Correct statements found by the follow-up review
  ([#12](https://github.com/sv-vibe/clearml-yolo/pull/12),
  [`b320ffa`](https://github.com/sv-vibe/clearml-yolo/commit/b320ffa08ce3f4e03c84726e458ac5fb87dd4a43))

- Rebuild documentation around feature files and remove Spec Kit
  ([#12](https://github.com/sv-vibe/clearml-yolo/pull/12),
  [`b320ffa`](https://github.com/sv-vibe/clearml-yolo/commit/b320ffa08ce3f4e03c84726e458ac5fb87dd4a43))

- **readme**: Simplify the user guide for CV engineers
  ([#12](https://github.com/sv-vibe/clearml-yolo/pull/12),
  [`b320ffa`](https://github.com/sv-vibe/clearml-yolo/commit/b320ffa08ce3f4e03c84726e458ac5fb87dd4a43))

- **src**: Correct three docstrings found wrong in review
  ([#12](https://github.com/sv-vibe/clearml-yolo/pull/12),
  [`b320ffa`](https://github.com/sv-vibe/clearml-yolo/commit/b320ffa08ce3f4e03c84726e458ac5fb87dd4a43))

- **src**: Move technical detail into module docstrings
  ([#12](https://github.com/sv-vibe/clearml-yolo/pull/12),
  [`b320ffa`](https://github.com/sv-vibe/clearml-yolo/commit/b320ffa08ce3f4e03c84726e458ac5fb87dd4a43))


## v0.50.0 (2026-11-17)

### Continuous Integration

- Automate semantic releases after merges to master
  ([#11](https://github.com/sv-vibe/clearml-yolo/pull/11),
  [`10a0723`](https://github.com/sv-vibe/clearml-yolo/commit/10a0723cd4434ba5709746a314f4fe88ff5586d1))

### Documentation

- Migrate workflow to Linear and GitHub PRs ([#9](https://github.com/sv-vibe/clearml-yolo/pull/9),
  [`b42c7a9`](https://github.com/sv-vibe/clearml-yolo/commit/b42c7a91a0802201523e0d6edb90eb722edd8729))

### Features

- Prepare releases through GitHub pull requests
  ([#10](https://github.com/sv-vibe/clearml-yolo/pull/10),
  [`bc49963`](https://github.com/sv-vibe/clearml-yolo/commit/bc499631cc67e2230c7775e4560632c6a09eedd5))


## v0.49.0 (2026-11-17)

### Bug Fixes

- **batch**: Apply native YOLO deterministic policy
  ([`5432f02`](https://github.com/sv-vibe/clearml-yolo/commit/5432f02e8fe0cd87426f1d7443f5ee4451e51d12))

- **batch**: Bind native probe candidate batch
  ([`8566898`](https://github.com/sv-vibe/clearml-yolo/commit/85668986dacaa89614ae60ef441364e7fa63cc3d))

- **compare**: Report only eligible compared classes
  ([`14378cb`](https://github.com/sv-vibe/clearml-yolo/commit/14378cbace6c0d0f481ea58e9fa83bc0dc0d1475))

- **runtime**: Align CUDA and NVML reserve memory bases
  ([`f58c35a`](https://github.com/sv-vibe/clearml-yolo/commit/f58c35afb9c1c4311903c3b373764631988e6321))

- **runtime**: Bound CUDA allocations by whole-device memory
  ([`22dfbaf`](https://github.com/sv-vibe/clearml-yolo/commit/22dfbaf2b008948bfa135b3441c6281d193dd803))

- **runtime**: Include driver reservations in GPU admission
  ([`b37de48`](https://github.com/sv-vibe/clearml-yolo/commit/b37de48af155222b7cf8a3ccac4cbdffeec534fc))

- **runtime**: Preserve nested worker ownership
  ([`08ea62b`](https://github.com/sv-vibe/clearml-yolo/commit/08ea62b55d78b55b93232037a2b40a1fd0f10d0b))

- **train**: Stop hidden YOLO OOM batch retries
  ([`b8b19e3`](https://github.com/sv-vibe/clearml-yolo/commit/b8b19e32e8f3773775ce463bdcce39f0844b2370))

### Code Style

- **evidence**: Format probe mutation invocation
  ([`ec9d9c2`](https://github.com/sv-vibe/clearml-yolo/commit/ec9d9c2b21ad666924a4fd16abeea5b12a58b3ca))

- **evidence**: Format reserve mutation invocation
  ([`c3d0908`](https://github.com/sv-vibe/clearml-yolo/commit/c3d09081ce66b97ec59354bc244b79f0e7135630))

- **evidence**: Normalize captured log whitespace
  ([`286b5da`](https://github.com/sv-vibe/clearml-yolo/commit/286b5da1e0e258dc6d8bdf743289728efafac2c2))

- **evidence**: Normalize captured pytest whitespace
  ([`9e75be0`](https://github.com/sv-vibe/clearml-yolo/commit/9e75be0f668b0c3f52606f097677427e2bcb438f))

- **evidence**: Normalize paired check log whitespace
  ([`b0cb94b`](https://github.com/sv-vibe/clearml-yolo/commit/b0cb94b0e29ef9c5f68448cb6a49dc4a2dbfa534))

- **runtime**: Format memory-basis correction
  ([`3e39176`](https://github.com/sv-vibe/clearml-yolo/commit/3e391765e773257d1d9070ad820e8396f448950c))

- **tests**: Format metadata boundary regressions
  ([`de8b185`](https://github.com/sv-vibe/clearml-yolo/commit/de8b185472ffb36b9d3567bd79100c59776de097))

### Documentation

- Accept DEIM M matrix and L native verification
  ([`bf74ed6`](https://github.com/sv-vibe/clearml-yolo/commit/bf74ed6781bc7285ede1cfbdbbbf9aba6f2439de))

- Accept medium variants and queue recovery
  ([`3f7c23d`](https://github.com/sv-vibe/clearml-yolo/commit/3f7c23dbdfb6c3bcc6eaf1e5644f8782e25bebc3))

- Accept Nano mosaic and geometry readback correction
  ([`09f111e`](https://github.com/sv-vibe/clearml-yolo/commit/09f111e9a264bbdd0f2d2aa2ecfe78f73280677d))

- Accept queue lifecycle observation verification
  ([`805d303`](https://github.com/sv-vibe/clearml-yolo/commit/805d303eb3133e84ed029e36c99c8b017902b5e5))

- Accept RF-DETR Large native verification
  ([`faffc93`](https://github.com/sv-vibe/clearml-yolo/commit/faffc93de2416c6d2d5c0f4607d71685e9ce8577))

- Accept RF-DETR Nano native and JSON verification
  ([`8808e00`](https://github.com/sv-vibe/clearml-yolo/commit/8808e00ed2d0128b43e61902c76c734d9ee75f96))

- Accept RF-DETR Small and queue parity verification
  ([`9f4ef4b`](https://github.com/sv-vibe/clearml-yolo/commit/9f4ef4bf66a82fcd75e70c998ce7db3726e443df))

- Accept Small JSON and native queue cancellation
  ([`95b5a2d`](https://github.com/sv-vibe/clearml-yolo/commit/95b5a2da221bef7f8480ca0a412513d7c7296e81))

- Accept Small mosaic and Medium native verification
  ([`18fb724`](https://github.com/sv-vibe/clearml-yolo/commit/18fb724255069ee0629b82cec3cefc5237d1fe8c))

- Accept ticket15 and guarded verification resumption
  ([`36fc642`](https://github.com/sv-vibe/clearml-yolo/commit/36fc64206bcaef30ec50c605c235d8689f6b42b2))

- Preserve Windows-local diagnostic failures
  ([`3ef5bb4`](https://github.com/sv-vibe/clearml-yolo/commit/3ef5bb4ff02f2301d6a617c5d7a6618f14442960))

- Record completed DEIM L and X verification
  ([`f06ca4f`](https://github.com/sv-vibe/clearml-yolo/commit/f06ca4f06834f4fc8a41da8b59982ddda8e06e1d))

- Record GPU telemetry recurrence and idle diagnosis
  ([`920eef9`](https://github.com/sv-vibe/clearml-yolo/commit/920eef98eee93d372b5568c5f5b4329760566b4d))

- Record guarded WSL telemetry diagnosis
  ([`484bb87`](https://github.com/sv-vibe/clearml-yolo/commit/484bb8769fd1a6b34ef611832ef2ad7d006f79f0))

- Record isolated TensorRT prerequisite verification
  ([`6e738e1`](https://github.com/sv-vibe/clearml-yolo/commit/6e738e12e9e217352d378129cd53a4e7084abfb6))

- Record owned service recovery after WSL restart
  ([`0b10431`](https://github.com/sv-vibe/clearml-yolo/commit/0b10431f74974506ad5aa0a8a89f62ee7efbc1c8))

- Record queue runtime alignment and pairing gaps
  ([`5d67613`](https://github.com/sv-vibe/clearml-yolo/commit/5d67613084d8fe4919adae0c1e44496466afa9f5))

- Record Windows telemetry timeout comparison
  ([`3f37541`](https://github.com/sv-vibe/clearml-yolo/commit/3f37541396fa16e1815788b59228e3db92af97b8))

- **batch**: Record native probe corrections and mutation limits
  ([`f1f8157`](https://github.com/sv-vibe/clearml-yolo/commit/f1f815748fadaca707e84476239a9dd30e5bb22a))

- **readme**: Rewrite the user guide in plain language
  ([`34413b2`](https://github.com/sv-vibe/clearml-yolo/commit/34413b250164279e720a4dae3a9bc0761d4337f5))

- **release**: Record accepted ticket scope and verification
  ([`9bff8ab`](https://github.com/sv-vibe/clearml-yolo/commit/9bff8ab4919c42b8a9fe03fee6eba906bc758bf8))

- **release**: Record final independent approval
  ([`e2d1dd9`](https://github.com/sv-vibe/clearml-yolo/commit/e2d1dd909989b8f6a8fc119a72b0a191f4956f32))

- **verification**: Accept DEIM JSON and live memory correction
  ([`0d263e5`](https://github.com/sv-vibe/clearml-yolo/commit/0d263e5e7deb04931de630584c0783eb4fdf992b))

- **verification**: Accept DEIM mosaic execution and readback
  ([`5d0da62`](https://github.com/sv-vibe/clearml-yolo/commit/5d0da62ead5762abb8cf13f1a0cc65a8e5422ae1))

- **verification**: Accept representative GPU recipe and record cleanup
  ([`56f0033`](https://github.com/sv-vibe/clearml-yolo/commit/56f0033c52b4e885420a5b10c400af67f884b63b))

- **verification**: Preserve raw evidence hash provenance
  ([`b24298f`](https://github.com/sv-vibe/clearml-yolo/commit/b24298fc7a9efd0020546e9a9b5fbfafbd325c97))

- **verification**: Record fixture, service and replay evidence
  ([`0d8091a`](https://github.com/sv-vibe/clearml-yolo/commit/0d8091a3a730933c70fc688408ce106ddb026532))

- **verification**: Record guarded queue admission failure
  ([`713209d`](https://github.com/sv-vibe/clearml-yolo/commit/713209d53c273a712f0181586d5493901953bdfd))

- **verification**: Record JSON run, remote readback and queue pairing
  ([`0774796`](https://github.com/sv-vibe/clearml-yolo/commit/0774796a878b472522dcbdd37e9846f1e13ae376))

- **verification**: Record memory guard coverage and mutation evidence
  ([`c647482`](https://github.com/sv-vibe/clearml-yolo/commit/c6474824eced05b0e1ec37009b89ff9d33fccc99))

- **verification**: Record Mosaic and reporting outcomes
  ([`11b3b2c`](https://github.com/sv-vibe/clearml-yolo/commit/11b3b2c1313bbbdeefceaa9550397ff224afd793))

- **verification**: Record native DEIM execution and readback
  ([`3df4f92`](https://github.com/sv-vibe/clearml-yolo/commit/3df4f92f5370569ad3a6b8a51fdaae5fb53fc650))

- **verification**: Record native FiftyOne publication and views
  ([`c3188e0`](https://github.com/sv-vibe/clearml-yolo/commit/c3188e0752fae9eab5c243ecb63d4390427e84fa))

- **verification**: Record remote asset and cache checks
  ([`8789e5b`](https://github.com/sv-vibe/clearml-yolo/commit/8789e5b220da229a981a956b14c7075ff85e733e))

- **verification**: Retain filesystem and resumed execution evidence
  ([`bded599`](https://github.com/sv-vibe/clearml-yolo/commit/bded5995ab8ff88a18044363a7c81625d781adfc))

### Features

- **verification**: Estimate batches for two-epoch acceptance
  ([`d97789b`](https://github.com/sv-vibe/clearml-yolo/commit/d97789b8782740159fd87dd8154c48ce9fb2d3dd))

### Testing

- **runtime**: Cover metadata subprocess and allocator boundaries
  ([`7d8dee6`](https://github.com/sv-vibe/clearml-yolo/commit/7d8dee6adaf89b092a133cbbad6a2ab1b99c0644))

- **runtime**: Cover reserve device and equality boundaries
  ([`1f11785`](https://github.com/sv-vibe/clearml-yolo/commit/1f1178573806c7d331f48296f5d6e657b750c63e))

- **verification**: Close memory boundaries and record native acceptance
  ([`d67de83`](https://github.com/sv-vibe/clearml-yolo/commit/d67de836d075e859b3afd68dace86f44a16e07c4))


## v0.48.2 (2026-11-13)

### Bug Fixes

- **tests**: Use stable live identity and patch the native import seam
  ([`84baf57`](https://github.com/sv-vibe/clearml-yolo/commit/84baf572619f492550b7ffa273ea9e8c725a3012))

- **workflow**: Preserve test history and release identities
  ([`03948e9`](https://github.com/sv-vibe/clearml-yolo/commit/03948e9ac34526ca29ff4d2675c9a862ae7e14d4))

### Documentation

- Record architecture reduction verification
  ([`b9bb981`](https://github.com/sv-vibe/clearml-yolo/commit/b9bb98185f53d97c4916661ea7a80f4ec995e21a))

- Record consolidation verification and review
  ([`b87203c`](https://github.com/sv-vibe/clearml-yolo/commit/b87203c59fecf016b59a2c1c185c527f8ee5b8df))

- Record custom skill review and verification
  ([`e58eece`](https://github.com/sv-vibe/clearml-yolo/commit/e58eeced940a9a801afe00727867352848bde36b))

- Record integrated release verification
  ([`c5642b5`](https://github.com/sv-vibe/clearml-yolo/commit/c5642b57512ff605dab390c8ffbabe85a30c9eb5))

- Record persistent helper verification
  ([`c5251a2`](https://github.com/sv-vibe/clearml-yolo/commit/c5251a25a66090a9e3759f92ff3400f47c0f3f08))

- Record workflow cleanup verification
  ([`6220dc9`](https://github.com/sv-vibe/clearml-yolo/commit/6220dc90fd24ce12d000b8039f321365247ef7d4))

- Record workflow simplification verification
  ([`d4a463d`](https://github.com/sv-vibe/clearml-yolo/commit/d4a463d9ed38c719f6a5855043b6b6fd1d22fde8))

- Simplify custom skills and remove relative links
  ([`67f6973`](https://github.com/sv-vibe/clearml-yolo/commit/67f6973a215960444af46cf762ec1834ba12f34e))

### Refactoring

- Replace architecture scanners with native checks and product tests
  ([`fed2cd7`](https://github.com/sv-vibe/clearml-yolo/commit/fed2cd7384e0b7a0a5a69f99f6df0a9423361e4e))

- **tooling**: Expose development tools in the root Taskfile
  ([`50c0c5e`](https://github.com/sv-vibe/clearml-yolo/commit/50c0c5ee1ac633b64f879e291ccd5a8bd85b33a1))

- **tooling**: Extract inline Python into persistent scripts
  ([`50401ba`](https://github.com/sv-vibe/clearml-yolo/commit/50401ba3f60fb2c6790fe8566ba4134137e99d83))

- **workflow**: Consolidate skills and reviewed verification
  ([`17d289d`](https://github.com/sv-vibe/clearml-yolo/commit/17d289d3e3753b56a34bda3619cb31a7454391a8))

- **workflow**: Route verification by changes and automate release mechanics
  ([`4e1e6c1`](https://github.com/sv-vibe/clearml-yolo/commit/4e1e6c167cbe810e318cb60806dc11b22b31047e))

### Testing

- Adapt weight settings fixtures to ordinary imports
  ([`8f8d381`](https://github.com/sv-vibe/clearml-yolo/commit/8f8d381764339f423ac939fdd6a2e3ce8e0c50ce))


## v0.48.1 (2026-11-13)

### Bug Fixes

- Recover original model population counts across splits
  ([`87c155d`](https://github.com/sv-vibe/clearml-yolo/commit/87c155d46c5d2cca44674c69e313d6c9cc293ded))


## v0.48.0 (2026-11-12)

### Bug Fixes

- **hooks**: Never fail the session-start status hooks
  ([`2c94091`](https://github.com/sv-vibe/clearml-yolo/commit/2c94091b4e48defa073dd06fdc55d5e747fa1ea7))

- **infra**: Own test environments and architecture checks through Task
  ([`789fb3c`](https://github.com/sv-vibe/clearml-yolo/commit/789fb3c8aa4c21d7d7b85010eba6663f91a50dfa))

- **infra**: Run lifecycle signal traps under Bash
  ([`517555f`](https://github.com/sv-vibe/clearml-yolo/commit/517555f4661ad2ef9ce0f012296c0bb47295fba1))

- **mutation**: Always add importing tests to the testmon selection
  ([`89400ac`](https://github.com/sv-vibe/clearml-yolo/commit/89400acd7612b68525df181ea6e6faff458e5bb6))

- **mutation**: Kill the group after an interrupted grace wait
  ([`748398e`](https://github.com/sv-vibe/clearml-yolo/commit/748398ee8d66854e6b81622e0807f9a5d87bf914))

- **mutation**: Narrow test selection to node ids and harden the stop path
  ([`7abc24e`](https://github.com/sv-vibe/clearml-yolo/commit/7abc24e4a98df90a917ad3002b45fac45ba06b71))

- **mutation**: Select tests per change and stop stray descendants
  ([`048846a`](https://github.com/sv-vibe/clearml-yolo/commit/048846a2e1a95060b85672bae0651b69b976a2a9))

- **tests**: Defer on a stopped API server and refuse a foreign active run
  ([`c9d4815`](https://github.com/sv-vibe/clearml-yolo/commit/c9d4815421c0cf86428e17374f2a9e4f2531df73))

- **tests**: Give GPU live suites the tagged stand credentials
  ([`7dd64a8`](https://github.com/sv-vibe/clearml-yolo/commit/7dd64a809aea096001d263b7f228e9ae5482b429))

- **tests**: Keep kubectl config errors permanent and guide corrupt run tags
  ([`4d85980`](https://github.com/sv-vibe/clearml-yolo/commit/4d85980d31a66b6e5531972e32f102c10233ad34))

- **verification**: Enforce coverage and strict unreached outcomes
  ([`efb5804`](https://github.com/sv-vibe/clearml-yolo/commit/efb5804337f4ff3b6b16973759d67253eb3a2ccc))

### Build System

- Add changed-function mutation driver and Task stage
  ([`6d90bdc`](https://github.com/sv-vibe/clearml-yolo/commit/6d90bdc4b42f07c7e95a851b8f9101f57a753d44))

- Add infra-check, integration and acceptance tasks
  ([`389e37b`](https://github.com/sv-vibe/clearml-yolo/commit/389e37b03516a333731c492978ea06716ed60f2b))

- Add Task command owner and verification foundation
  ([`1ef0d42`](https://github.com/sv-vibe/clearml-yolo/commit/1ef0d424f13231b3cb2554bb88edcd93b317bb10))

- Derive the mutmut scope from each change
  ([`92c252c`](https://github.com/sv-vibe/clearml-yolo/commit/92c252cfee4ba6737fb08a4464b76e417c2e88ef))

- Resolve external packages from a local wheelhouse (R15)
  ([`4567a77`](https://github.com/sv-vibe/clearml-yolo/commit/4567a77065d7c6bc747581fffce88b6c16beab60))

- **deps**: Declare psutil for the mutation driver
  ([`0a2eb0f`](https://github.com/sv-vibe/clearml-yolo/commit/0a2eb0f9251c1bbb05264839c7ff3251e45d9a1e))

- **deps**: Lock external packages from a local wheelhouse
  ([`1ea67c9`](https://github.com/sv-vibe/clearml-yolo/commit/1ea67c93778b7fe4b987aa02e818fcdecd021330))

- **hooks**: Run Task verification through worktree-aware hooks
  ([`e2e8338`](https://github.com/sv-vibe/clearml-yolo/commit/e2e833860d7ee15a3faee142f76e3f2640a02d4d))

- **release**: Version the lockfile and guard release commits
  ([`825a46d`](https://github.com/sv-vibe/clearml-yolo/commit/825a46dff6fb444fca69ae317fd7b29667591f79))

- **task**: Defer GPU outages and stage local-deps builds
  ([`53a06e5`](https://github.com/sv-vibe/clearml-yolo/commit/53a06e5894f2c2a12dfd4c2d43315d5460da46f3))

### Chores

- Report parallel work at agent session start
  ([`8ebba02`](https://github.com/sv-vibe/clearml-yolo/commit/8ebba0230063394a396a5da95712f56a49a3c86c))

### Documentation

- Align live, mutation and setup guidance with feature 011
  ([`b4766af`](https://github.com/sv-vibe/clearml-yolo/commit/b4766af3d13fc661375d6f321f77ac65e7732722))

- Complete the live evidence and note capture and adopted smoke reruns
  ([`d741474`](https://github.com/sv-vibe/clearml-yolo/commit/d741474b3705df31ffd78c694b4b973d03962192))

- Describe local wheelhouse setup and final verification stages
  ([`d3f4f5c`](https://github.com/sv-vibe/clearml-yolo/commit/d3f4f5ce0dbd0fb1c1b0ac2c6773164c9ae901e4))

- Describe node-level mutation selection and GPU deferral accurately
  ([`e75d0e1`](https://github.com/sv-vibe/clearml-yolo/commit/e75d0e1228b39378dbc643259adb5efcaaa570d6))

- Describe Task stages, acceptance tiers and the flock release
  ([`be39584`](https://github.com/sv-vibe/clearml-yolo/commit/be39584f81f0ae4d1d111b4487343d63a9280cd7))

- Describe the project-owned test environment instead of the shared stand
  ([`174b24e`](https://github.com/sv-vibe/clearml-yolo/commit/174b24e22aa5c4ee6df48e9e2f2d6962bd514f03))

- Keep the cy-queue DDP matrix on a tagged run
  ([`2287fb2`](https://github.com/sv-vibe/clearml-yolo/commit/2287fb2d9f120c33efef9ba0a2faf8a77d5500de))

- Point entry guidance at the wheelhouse setup and locked stages
  ([`e5d6b4d`](https://github.com/sv-vibe/clearml-yolo/commit/e5d6b4d5d54ae9dd7b7775ae2b5a2e74e4e1e89c))

- Read only the environment identifier from the record
  ([`202ca46`](https://github.com/sv-vibe/clearml-yolo/commit/202ca465ce0e7d8b7d42c1faa1289a0a09f2c161))

- Reconcile DDP evidence cleanup and mutation exclusions
  ([`1b9ff9b`](https://github.com/sv-vibe/clearml-yolo/commit/1b9ff9be1885df3edac8cc05a4e0f7592d04f916))

- Record the wheelhouse release decision and moved test links
  ([`2d96697`](https://github.com/sv-vibe/clearml-yolo/commit/2d9669736e66c673b1b1f451b3cea54e4ac359b8))

- Require only a minimum CY version in the queue
  ([`fd425b0`](https://github.com/sv-vibe/clearml-yolo/commit/fd425b02158ede40d068e8c23d7dd772eec06269))

- **batch**: Narrow T009 evidence to what the runs observed
  ([`2080809`](https://github.com/sv-vibe/clearml-yolo/commit/208080926d50ca9bf2e60e2388e4e2f1609aa0f6))

- **batch**: Record acceptance on the project's own test infrastructure
  ([`51a8c52`](https://github.com/sv-vibe/clearml-yolo/commit/51a8c523e1ec64030b837e319481b4454e126b43))

- **batch**: Record clean-tip acceptance evidence
  ([`e11e50c`](https://github.com/sv-vibe/clearml-yolo/commit/e11e50c079434f6897661b06e0d274dcccafde81))

- **batch**: Record native GPU estimation and training lookup (T009)
  ([`f7d2189`](https://github.com/sv-vibe/clearml-yolo/commit/f7d2189467ba0d1dc67b970079ff9e6fef255192))

- **batch**: Record the final hook pipeline after the native GPU evidence
  ([`e7a2ab2`](https://github.com/sv-vibe/clearml-yolo/commit/e7a2ab2bf45f34100f18c76284aa27b1bce21dba))

- **constitution**: Amend Principle IV for Task stages (9.0.2)
  ([`b3ba378`](https://github.com/sv-vibe/clearml-yolo/commit/b3ba378db9c359f1b1bfe4326e17dec7a308210b))

- **constitution**: Keep the Principle IV amendment wording-only
  ([`59e6c23`](https://github.com/sv-vibe/clearml-yolo/commit/59e6c233e047ee0b9acd074d22c6aefc8605685c))

- **infra**: Record Task lifecycle acceptance and review
  ([`3e1c458`](https://github.com/sv-vibe/clearml-yolo/commit/3e1c458882beabbb4c92152c0572dc4a1440d6b1))

- **skills**: Add verification, release, mutation and live-test skills
  ([`e77a68d`](https://github.com/sv-vibe/clearml-yolo/commit/e77a68d3b255e62e78f4fbe69b4f81fe0c09a2aa))

- **skills**: Align verification skills with the final workflow
  ([`2a885c5`](https://github.com/sv-vibe/clearml-yolo/commit/2a885c5612daae1ddecd74c82d03c7bf39024e7b))

- **spec**: Add verification and release migration tasks
  ([`0ce7bd4`](https://github.com/sv-vibe/clearml-yolo/commit/0ce7bd49c25d8857f6b6030549d7631c3f5ed1f4))

- **spec**: Align feature 011 artifacts with the local wheelhouse design
  ([`19f562a`](https://github.com/sv-vibe/clearml-yolo/commit/19f562ad6e9beba2d8315aa4bb9c96e0273e8950))

- **spec**: Plan verification and release workflow migration
  ([`170df74`](https://github.com/sv-vibe/clearml-yolo/commit/170df74e6cb9a01a43142306662be072cb27e196))

- **spec**: Record identity footer GPU and browser acceptance
  ([`45a7909`](https://github.com/sv-vibe/clearml-yolo/commit/45a79094e9666f7cdbed299c1aed639fd841129e))

- **spec**: Record override exemption and execution constraints
  ([`44bca86`](https://github.com/sv-vibe/clearml-yolo/commit/44bca86303a8a865deed6895cf8e7b5a29b0d597))

- **spec**: Specify verification and release workflow migration
  ([`f4dbe05`](https://github.com/sv-vibe/clearml-yolo/commit/f4dbe058166d485f744850913f9a8b75765402ed))

- **specs**: Cite this history's commits in the paired-check evidence
  ([`d5d93bd`](https://github.com/sv-vibe/clearml-yolo/commit/d5d93bd17ba6a4b4697141f419c952de4553f8d1))

- **specs**: Guard environment teardown against foreign namespaces
  ([`424be19`](https://github.com/sv-vibe/clearml-yolo/commit/424be19b36e02c172d3b6a9aef73060dba563486))

- **specs**: Keep adoption checks away from the user's ClearML
  ([`56b1520`](https://github.com/sv-vibe/clearml-yolo/commit/56b15200ad9d16c2a89cb4386ab9ab5f1e35206f))

- **specs**: Limit setup-failure deletion to created namespaces
  ([`2fee6bb`](https://github.com/sv-vibe/clearml-yolo/commit/2fee6bbce10248e37507a189a5c081bd8bc90f87))

- **specs**: Record clean-tip change acceptance on the own environment
  ([`21ebad7`](https://github.com/sv-vibe/clearml-yolo/commit/21ebad7373700835378a25345edd67d8c16319c7))

- **specs**: Record the analyze outcome for own test infrastructure
  ([`ef0c329`](https://github.com/sv-vibe/clearml-yolo/commit/ef0c329ac40abd5b989ef9e884459d4951ad11fc))

- **specs**: Record the full third analyze pass
  ([`5c6f137`](https://github.com/sv-vibe/clearml-yolo/commit/5c6f137e18c8706cd75da8d5a34038a5c14965b6))

- **specs**: Record the live acceptance and the paired check with batch sizes
  ([`d23244b`](https://github.com/sv-vibe/clearml-yolo/commit/d23244b4d671f8bac82aec2099bf95f29e3503a5))

- **specs**: Resolve the analyze findings on constitution and wording
  ([`71f0a70`](https://github.com/sv-vibe/clearml-yolo/commit/71f0a7039291fd0a4c2bd5a204ed78b5a53ca620))

- **specs**: Separate record and command-line cases of the teardown guard
  ([`92a0310`](https://github.com/sv-vibe/clearml-yolo/commit/92a0310d589cd8986d3abab1da38227280211402))

- **specs**: Settle environment selection and teardown ownership
  ([`14b76bd`](https://github.com/sv-vibe/clearml-yolo/commit/14b76bd58cc7182f088a8e33c16b2a628fbb9b6b))

- **specs**: Specify own Kubernetes test infrastructure
  ([`aebb77f`](https://github.com/sv-vibe/clearml-yolo/commit/aebb77fc87c5c49264726fbe4b294febb1fc7b61))

- **specs**: Specify the documented paired check and record its blocker
  ([`486326f`](https://github.com/sv-vibe/clearml-yolo/commit/486326f5258c87f56051fd270401321024d7f8d3))

- **specs**: Trace SC-003 and SC-008 to their tasks
  ([`af9b066`](https://github.com/sv-vibe/clearml-yolo/commit/af9b06692d11f33df9f43969616d18e8f31b5619))

- **specs**: Update paired-check evidence after the message rewrite
  ([`d9b6359`](https://github.com/sv-vibe/clearml-yolo/commit/d9b6359094d10f5c398586f8ad59cb3dc17936ac))

- **specs**: Use the cy-it- namespace prefix and define session adoption
  ([`16806da`](https://github.com/sv-vibe/clearml-yolo/commit/16806dabd8c38b7caa6ac4a3fa3b1de44e0e01d4))

- **specs**: Wire session adoption through the contract and tasks
  ([`0d0e084`](https://github.com/sv-vibe/clearml-yolo/commit/0d0e0849f58b9685bb47bf8861549efb859c84fb))

### Features

- **batch**: Use editable GPU table and discover small batches
  ([`0d830fd`](https://github.com/sv-vibe/clearml-yolo/commit/0d830fdbccba3c13b220e26f564ab81d6075da85))

- **skills**: Run agent live runs on the project's own test environment
  ([`b708cea`](https://github.com/sv-vibe/clearml-yolo/commit/b708cea8bc81de2c3e75895d87d8128fdac38e4d))

- **tests**: Deploy the live tests' own Kubernetes test environment
  ([`0accf9c`](https://github.com/sv-vibe/clearml-yolo/commit/0accf9c8d600e1c94d8c32349a2ccaa18d0676b7))

### Testing

- Add live-run lifecycle, tiered live suites and CPU stand smoke
  ([`9fa4046`](https://github.com/sv-vibe/clearml-yolo/commit/9fa40465a83dfaa9201b9391f3ea32d588f0cef8))

- Keep path-less GPU selections and run live tests in one process
  ([`6204c19`](https://github.com/sv-vibe/clearml-yolo/commit/6204c1902e0107baac5a76597d47d8aabc1dc08e))

- **batch**: Align compatibility fixtures with new estimator contract
  ([`d784489`](https://github.com/sv-vibe/clearml-yolo/commit/d784489b2b0928589a31efddb2e0da20c719c5e9))

- **batch**: Harden device and persisted provenance regressions
  ([`b0c0fec`](https://github.com/sv-vibe/clearml-yolo/commit/b0c0fec001ea97bd0db3d9b8d3714eca3c41f6cd))


## v0.47.0 (2026-11-09)

### Bug Fixes

- **hooks**: Dispatch pytest once per selected change
  ([`f6564f4`](https://github.com/sv-vibe/clearml-yolo/commit/f6564f40aa91834b567a89ed36c05bb90305bab9))

- **hooks**: Verify interpreter selection changes
  ([`4c32932`](https://github.com/sv-vibe/clearml-yolo/commit/4c3293261ec5c60de1d022d57e8f895d317f02cf))

- **skills**: Restore archived release-030 evidence bytes
  ([`215328f`](https://github.com/sv-vibe/clearml-yolo/commit/215328f37ab82c1bec15c86938e1eee35cf1542b))

### Build System

- **deps**: Require report-generator 0.2.0
  ([`21a924d`](https://github.com/sv-vibe/clearml-yolo/commit/21a924da7ea6ce9f7d1d2a68a67e6343c90fa10b))

### Chores

- Drop release fixtures and the portable skill stage
  ([`72acb8f`](https://github.com/sv-vibe/clearml-yolo/commit/72acb8f7329030d1307521c3d4d084cc882fe771))

- Remove documentation-specific tests and checks
  ([`891309d`](https://github.com/sv-vibe/clearml-yolo/commit/891309db086184b8846d45d8be2528842ff1bb31))

- **hooks**: Scope checks and make releases explicit
  ([`7c6344c`](https://github.com/sv-vibe/clearml-yolo/commit/7c6344cf4e077b9a969ef1355d9336f33b8d5054))

- **tooling**: Consolidate agent and verification policies
  ([`52ce0ea`](https://github.com/sv-vibe/clearml-yolo/commit/52ce0ea1e9db7046cbb769de5fc80ff7940de5f4))

### Code Style

- Apply Ruff formatting
  ([`c32b008`](https://github.com/sv-vibe/clearml-yolo/commit/c32b008c5881d461386e2a230c39bc7e06ff0555))

### Documentation

- Clarify domain boundaries and preserve specification meaning
  ([`2907e17`](https://github.com/sv-vibe/clearml-yolo/commit/2907e177c148a01ce954d2a9020d373f62a905a6))

- Clarify import contract verification scope
  ([`e6a3aba`](https://github.com/sv-vibe/clearml-yolo/commit/e6a3abaf91039fd80cce1a06304b97f0241c41f9))

- Consolidate specifications into functional descriptions
  ([`4575b21`](https://github.com/sv-vibe/clearml-yolo/commit/4575b210294a91222c152b55364812423f53afe4))

- Define self-contained functional behavior
  ([`c091e06`](https://github.com/sv-vibe/clearml-yolo/commit/c091e06e16eea336679a5387de0a857d6d32af13))

- Fix dangling references after spec reset
  ([`74a727d`](https://github.com/sv-vibe/clearml-yolo/commit/74a727dae3cd5b8d1e8e8e22ff87abc76723bf7e))

- Reconcile contracts after branch consolidation
  ([`4e2d185`](https://github.com/sv-vibe/clearml-yolo/commit/4e2d185fc7d2209176133ac13abc9cf7b2022b9b))

- Regenerate customization tutorial HTML
  ([`41bc7ab`](https://github.com/sv-vibe/clearml-yolo/commit/41bc7abd959920e1bfd7fda607c3811c44589bfc))

- Remove withdrawn cy-docs status entry
  ([`609280f`](https://github.com/sv-vibe/clearml-yolo/commit/609280f2a9e5c697c88828258803933c88a28ece))

- Replace progress records with fresh product specifications
  ([`686562e`](https://github.com/sv-vibe/clearml-yolo/commit/686562eeb8384594ac8bb21cb5544a3cc7f50257))

- Restore missing specification guarantees
  ([`c123322`](https://github.com/sv-vibe/clearml-yolo/commit/c123322fa875dd9d3ffd4af5a843533eb7084ce2))

- Restore retained release fixture reference
  ([`427f153`](https://github.com/sv-vibe/clearml-yolo/commit/427f15331489621abbed9ea7f5493e27b71cd55f))

- **bugs**: Record the CY 0.46.2 release and paired queue check
  ([`69a1262`](https://github.com/sv-vibe/clearml-yolo/commit/69a1262513a4885fc81abaea37b9292884adae1c))

- **bugs**: Record the unverified post-restart sysmem fallback probe
  ([`c315c39`](https://github.com/sv-vibe/clearml-yolo/commit/c315c39163a5e8fa15efc00333f16d845cbaa913))

- **plans**: Add the verification-from-zero plan and supersede WP1, WP2b and WP4
  ([`42d12e5`](https://github.com/sv-vibe/clearml-yolo/commit/42d12e5fd825c884747ad4797823c04ffe0a15f6))

- **skills**: Move ClearML environment guidance into the project
  ([`75f1439`](https://github.com/sv-vibe/clearml-yolo/commit/75f14390316709a9c1483bccd709667725e35aa1))

- **spec**: Record identity footer verification ledger
  ([`49dfe98`](https://github.com/sv-vibe/clearml-yolo/commit/49dfe9838e053a4e716a95669620ce3ed9540258))

- **spec**: Specify identity footer for Excel reports
  ([`ee2171a`](https://github.com/sv-vibe/clearml-yolo/commit/ee2171af11fc5cd2c4f6da3702c1f990f74df1d1))

### Features

- Remove cy-docs local documentation feature
  ([`7cf2ef9`](https://github.com/sv-vibe/clearml-yolo/commit/7cf2ef974c23e8191ede8b5f147e28d7c9c37159))

- **reporting**: Move workbook identity to a linked footer
  ([`7f58393`](https://github.com/sv-vibe/clearml-yolo/commit/7f583934ac87f55e32776aa0a52ee35577a9e2a5))

### Refactoring

- Consolidate equivalent import contracts
  ([`0eacc52`](https://github.com/sv-vibe/clearml-yolo/commit/0eacc5245c1e408f597eed3b9e1dfecd25bdb909))

### Testing

- Remove development tooling self-tests
  ([`fa94cba`](https://github.com/sv-vibe/clearml-yolo/commit/fa94cba1ec8cd2e0f44d17b998bb21e35ec73721))

- Remove development tooling self-tests
  ([`bd7e48c`](https://github.com/sv-vibe/clearml-yolo/commit/bd7e48c991951da71913b6e0d5cede313a74a000))

- Remove import-linter contract tests
  ([`28f429d`](https://github.com/sv-vibe/clearml-yolo/commit/28f429d3e29cdb95f77db9a1b086e4541eb371e4))

- Retain contracts for actual dynamic product imports
  ([`74a1853`](https://github.com/sv-vibe/clearml-yolo/commit/74a1853b6b4cdc0d19ce36476c8850818ea7b6a9))


## v0.46.2 (2026-11-07)

### Bug Fixes

- **estimate**: Keep grouped and nvidia-smi failure evidence in batch trials
  ([`1ca5e0b`](https://github.com/sv-vibe/clearml-yolo/commit/1ca5e0be08b77caefc7c2c4f8d34f5aec2e2d627))

### Documentation

- **bugs**: Correct selected-L sampling timings and plan prerequisites
  ([`3ce01f1`](https://github.com/sv-vibe/clearml-yolo/commit/3ce01f1c5d6f059de2b4523b11dd10b4e60f70e2))

- **bugs**: Diagnose the selected-L telemetry loss as WSL GPU oversubscription
  ([`fc73b97`](https://github.com/sv-vibe/clearml-yolo/commit/fc73b979cd4c7ba3d0567a2f08235faede3a6a79))

- **bugs**: Record fail-first and post-rebase evidence for the estimate diagnostics fix
  ([`af05418`](https://github.com/sv-vibe/clearml-yolo/commit/af0541818ad386b98875e65d1c0ac43056a913c1))

- **bugs**: Record that WSL2 CUDA ignores the no-sysmem-fallback policy
  ([`3867d0a`](https://github.com/sv-vibe/clearml-yolo/commit/3867d0a5a73d91610b567235a09b0301313f0fe5))

- **bugs**: Record the CY 0.46.1 release and paired queue check
  ([`47a7814`](https://github.com/sv-vibe/clearml-yolo/commit/47a7814d4f66d8e2db6da15e110dcce89694eb68))

- **bugs**: Record the W6 review and fix its evidence-record findings
  ([`2a92668`](https://github.com/sv-vibe/clearml-yolo/commit/2a92668db464feae561bba60e22f2a1969110301))

- **plans**: Record landing fixups, retired corp-skills checkouts and T6.2
  ([`3fb273f`](https://github.com/sv-vibe/clearml-yolo/commit/3fb273fdc18ca57d22e7553beb4a7afe442c025a))


## v0.46.1 (2026-11-07)

### Bug Fixes

- **deim**: Rebuild derived DINOv3 checkpoints that fail weights-only unpickling
  ([`af4af36`](https://github.com/sv-vibe/clearml-yolo/commit/af4af36848a3e3f22ff6010c9f25c707032845d2))

### Build System

- **hooks**: Stop on changelog rewrite before heavy checks
  ([`4195e3d`](https://github.com/sv-vibe/clearml-yolo/commit/4195e3dd5b7b46f684209f564e9aa10b379c3ecb))

### Documentation

- **ledger**: Correct WP0 reconciliation per verifier findings
  ([`87d382a`](https://github.com/sv-vibe/clearml-yolo/commit/87d382af01374fc9bb8806da0fae6ad847758581))

- **ledger**: Reconcile WP0 boxes with existing evidence
  ([`9139f6e`](https://github.com/sv-vibe/clearml-yolo/commit/9139f6ed2d04f0ecca32786508d3945a9f00650f))

- **plans**: Address WP6 review verification findings
  ([`dce1ce1`](https://github.com/sv-vibe/clearml-yolo/commit/dce1ce184a165e9d6c1f23c8123c7f284cf9d9d2))

- **plans**: Drop physical multi-GPU verification by user decision
  ([`5513768`](https://github.com/sv-vibe/clearml-yolo/commit/55137688428277e2af7f57939eb7ab73ca73990b))

- **plans**: Plan completion of remaining work after CY 0.46.0
  ([`f437819`](https://github.com/sv-vibe/clearml-yolo/commit/f43781941251448085510b763aaa2e88bdbf19a5))

- **plans**: Record independent review of agent-instruction refactor
  ([`361f48d`](https://github.com/sv-vibe/clearml-yolo/commit/361f48d7e8674723b1ec0c39486dce9e81c70441))

- **plans**: Tick Phase-1 remaining-work boxes after landing WP0, WP6 and WP2a
  ([`5071a74`](https://github.com/sv-vibe/clearml-yolo/commit/5071a749211e079bc4c4e349170e5b6ef6005fa4))

- **review**: Narrow WP2a verdict scope and add a rules lens
  ([`c77eac3`](https://github.com/sv-vibe/clearml-yolo/commit/c77eac31d4bc5baeac0706e70c3f1b8e74e63a15))

- **review**: Record the d084dd2 fix review and the WP2a rules lens
  ([`cbbab6b`](https://github.com/sv-vibe/clearml-yolo/commit/cbbab6bfbc43acf49db4a5949bde6395d255e4ac))

- **review**: Record WP2a integrated source review verdicts
  ([`2596f49`](https://github.com/sv-vibe/clearml-yolo/commit/2596f4919783f4adde228681b820c54747ca40ec))

- **specs**: Record 006 delivery state after CY 0.46.0 release
  ([`ef7374d`](https://github.com/sv-vibe/clearml-yolo/commit/ef7374d03814407ca0c964cbcffb42c759509749))

- **specs**: Record 011 commit, release-skip and delivery evidence
  ([`ceed081`](https://github.com/sv-vibe/clearml-yolo/commit/ceed0814f89c9331537987c5b4345251b2e401ec))

- **specs**: Record resolved CY 0.46 paired delivery check
  ([`bb96509`](https://github.com/sv-vibe/clearml-yolo/commit/bb965090ca7d1122132d0a56329574018915a2e3))


## v0.46.0 (2026-11-06)

### Build System

- Replace verify.py with plain prek hooks and cached pytest
  ([`a73e78a`](https://github.com/sv-vibe/clearml-yolo/commit/a73e78ad88dfce00668db6bec6760eb7320fd9b7))

### Documentation

- Reconcile closure records and record work consolidation
  ([`f8c7a06`](https://github.com/sv-vibe/clearml-yolo/commit/f8c7a06ac1a10623084e17ca2f950e858c99cb57))

- **agents**: Refactor agent instructions and skills to current best practices
  ([`29aabcd`](https://github.com/sv-vibe/clearml-yolo/commit/29aabcdecc5c3a6bd9c48e64e48017f090c9ede8))

### Features

- **batch**: Add forced estimation and official HF DINOv3 weights
  ([`87a6ed0`](https://github.com/sv-vibe/clearml-yolo/commit/87a6ed041951948fb0bd24b782c45568c4881694))


## v0.45.1 (2026-11-05)

### Bug Fixes

- Preserve training outcomes and report unavailable counts
  ([`b1cdf60`](https://github.com/sv-vibe/clearml-yolo/commit/b1cdf602f7f5ef7db869899cefd91b01e1b56cc9))

### Documentation

- Record batch estimate listing release
  ([`964e33f`](https://github.com/sv-vibe/clearml-yolo/commit/964e33ffcfbbdf4db3d75bcde1d5c2a4a6bde3aa))


## v0.45.0 (2026-11-04)

### Documentation

- Record verified instruction publication
  ([`0907b04`](https://github.com/sv-vibe/clearml-yolo/commit/0907b0413b41d74b66f146a09746dae41688ed40))

- Standardize shared agent instruction discovery
  ([`120673c`](https://github.com/sv-vibe/clearml-yolo/commit/120673c63312437d894dc7587330ac42e8c27908))

### Features

- **batch**: List models without saved estimates
  ([`ab522d3`](https://github.com/sv-vibe/clearml-yolo/commit/ab522d358fd344afd342c2a67a6f795ce2b4ff9a))


## v0.44.8 (2026-11-02)

### Bug Fixes

- **runtime**: Scope batch worker cleanup to invocation descendants
  ([`8a4429e`](https://github.com/sv-vibe/clearml-yolo/commit/8a4429e8f87b21c6bdd76fdb6ea957c4cc05dd2b))

### Documentation

- Record native acceptance for batch cleanup release
  ([`9102415`](https://github.com/sv-vibe/clearml-yolo/commit/910241551c208c3e0514edb9c96c4b36ddaff0c1))

- Record verified aligned batch release
  ([`8c13428`](https://github.com/sv-vibe/clearml-yolo/commit/8c1342894961c1edd283e2ca3bdb46a19b11bee3))


## v0.44.7 (2026-11-02)

### Bug Fixes

- **batch**: Align automatic search to eight per GPU
  ([`0fc9350`](https://github.com/sv-vibe/clearml-yolo/commit/0fc93507fc2e2ca0afa593502b6edf6178b26e6e))

### Documentation

- Record cleanup release verification
  ([`10cd174`](https://github.com/sv-vibe/clearml-yolo/commit/10cd174e9c01af260728533cc9a702c7e3e563d5))


## v0.44.6 (2026-11-01)

### Bug Fixes

- Simplify verification and stabilize native cleanup
  ([`cdb5893`](https://github.com/sv-vibe/clearml-yolo/commit/cdb5893abfe29d10d24760e6333b5504f40985e1))

### Documentation

- **weights**: Record DINOv3 publication acceptance
  ([`86a1f44`](https://github.com/sv-vibe/clearml-yolo/commit/86a1f445a158f40f38fd3fdbbf25cc41fcd29245))


## v0.44.5 (2026-10-31)

### Bug Fixes

- **weights**: Include licensed DINOv3 in bulk preparation
  ([`e6b4e4c`](https://github.com/sv-vibe/clearml-yolo/commit/e6b4e4c5c189a43fd89474bf1b875a3ec5168a67))

### Documentation

- **queue**: Document configurable GPU admission
  ([`c8acc74`](https://github.com/sv-vibe/clearml-yolo/commit/c8acc744bf5d6b49f14d6de15cef8152cdb51918))

- **release**: Record verified batch search publication
  ([`f8183f0`](https://github.com/sv-vibe/clearml-yolo/commit/f8183f0a8f749d228712c4c8a4e50a5c37a831d0))


## v0.44.4 (2026-10-30)

### Performance Improvements

- **batch**: Accelerate capacity searches across idle GPUs
  ([`61b8e0c`](https://github.com/sv-vibe/clearml-yolo/commit/61b8e0c25b9e987e0b275873fa05568ade07b118))


## v0.44.3 (2026-10-30)

### Bug Fixes

- **batch**: Confirm smaller batches after numerical probe failures
  ([`e5da7dd`](https://github.com/sv-vibe/clearml-yolo/commit/e5da7dd126e96d0d7aa47fc21380ebd2ff97f933))


## v0.44.2 (2026-10-30)

### Bug Fixes

- **weights**: Persist absolute Ultralytics cache directory
  ([`584e6db`](https://github.com/sv-vibe/clearml-yolo/commit/584e6db90d61ac1867356e532ffcf3505e7fcb78))

### Documentation

- **weights**: Record final release and paired verification
  ([`2462a34`](https://github.com/sv-vibe/clearml-yolo/commit/2462a3456a0b32b566f0cbf93ce472288af140a0))


## v0.44.1 (2026-10-30)

### Bug Fixes

- **weights**: Download catalogue only from project releases
  ([`1f760e5`](https://github.com/sv-vibe/clearml-yolo/commit/1f760e55cc6a897c7a318d9080488a4aed0dd9e2))

### Documentation

- Record weight release and paired verification
  ([`bfb6816`](https://github.com/sv-vibe/clearml-yolo/commit/bfb6816b301b8432aab04ff1c8dd134d3e249ab7))


## v0.44.0 (2026-10-29)

### Documentation

- Record CY 0.43.0 release verification
  ([`9fa36e5`](https://github.com/sv-vibe/clearml-yolo/commit/9fa36e527455199c50c04ae73ed23fdea41cf6dc))

### Features

- **weights**: Restore catalogue from pinned GitHub releases
  ([`effb2d9`](https://github.com/sv-vibe/clearml-yolo/commit/effb2d97a4e97cf054ff8aa582b6e76ff1a43d6c))


## v0.43.0 (2026-10-29)

### Documentation

- Record CY 0.42.0 release verification
  ([`685d543`](https://github.com/sv-vibe/clearml-yolo/commit/685d543f6d790c261eb5877a7c56d767185e1488))

### Features

- Add local Russian configuration reference and tutorials
  ([`5b55db2`](https://github.com/sv-vibe/clearml-yolo/commit/5b55db25fb9922b07d5b48b9325d08591cca4538))


## v0.42.0 (2026-10-29)

### Documentation

- Record CY 0.41.0 release verification
  ([`2de2424`](https://github.com/sv-vibe/clearml-yolo/commit/2de2424599fb280aac0b7616147a7c304ab62a01))

### Features

- Prepare model weights in native discovery caches
  ([`ffd08a2`](https://github.com/sv-vibe/clearml-yolo/commit/ffd08a20ce2b4a2bc96f830aed6b8e16c21f0072))


## v0.41.0 (2026-10-27)

### Documentation

- Confirm verification reuse release delivery
  ([`6abe458`](https://github.com/sv-vibe/clearml-yolo/commit/6abe4582cc66cc79548776f8b26123eb6291c16c))

- Record verification reuse release evidence
  ([`7b1a327`](https://github.com/sv-vibe/clearml-yolo/commit/7b1a3276ff5cc7f0ebff5aeb39ff658c1596b606))

- Require compatible CY and queue releases
  ([`c8fc7fe`](https://github.com/sv-vibe/clearml-yolo/commit/c8fc7fee6c9ae1662e8da6d8181c6435a9e7c1c3))

### Features

- Add batch estimation and native detector workflows
  ([`487ae3a`](https://github.com/sv-vibe/clearml-yolo/commit/487ae3aa1e5233c2cfc88e3485e8e43b949f032b))


## v0.40.0 (2026-10-24)

### Documentation

- Record custom augmentation release delivery
  ([`91e0ad8`](https://github.com/sv-vibe/clearml-yolo/commit/91e0ad80902eab4805b7779c0236914dd8ee0a64))

### Refactoring

- Reduce runtime code and reuse release verification
  ([`5642996`](https://github.com/sv-vibe/clearml-yolo/commit/564299626d3311d6bfde97a323bc6d74597a8e68))

### Breaking Changes

- Remove clearml_yolo.adapters.runtime.supervision; use the active process_tree ownership and
  cancellation APIs.


## v0.39.0 (2026-10-24)

### Documentation

- Record portable training release delivery
  ([`44867f3`](https://github.com/sv-vibe/clearml-yolo/commit/44867f3093445392066c2969ac3c7e7f2cbc66a6))

### Features

- Support custom Albumentations and mosaic across detector models
  ([`9ce9a66`](https://github.com/sv-vibe/clearml-yolo/commit/9ce9a664fae4d69a3f36de8a90ae15697138402a))


## v0.38.0 (2026-10-23)

### Documentation

- Record Git workspace warning release delivery
  ([`2c58099`](https://github.com/sv-vibe/clearml-yolo/commit/2c5809984baf97501e477022d3c09b120baa67a2))

### Features

- Extract queue and support portable training
  ([`596f1a6`](https://github.com/sv-vibe/clearml-yolo/commit/596f1a6913aea9c3e7441b12bcbb573735aa7670))


## v0.37.0 (2026-10-20)

### Documentation

- Record verified ground truth release delivery
  ([`d1daf2a`](https://github.com/sv-vibe/clearml-yolo/commit/d1daf2a519bb48f3790becb8eeed4d5315cdb828))

- Restrict distribution builds to debugging
  ([`a1a9a04`](https://github.com/sv-vibe/clearml-yolo/commit/a1a9a049ef55bb6b9acfb683bf200ff82a776028))

### Features

- **cli**: Warn when experiment launches lack a Git working tree
  ([`73da637`](https://github.com/sv-vibe/clearml-yolo/commit/73da637bd3fd61c5079fa3bc42b1efa6f41f8cc1))


## v0.36.0 (2026-10-20)

### Documentation

- Consolidate historical specifications into stage-zero baseline
  ([`10a8611`](https://github.com/sv-vibe/clearml-yolo/commit/10a8611ce051ca075d06ea7b9c2e7d9579bf3c79))

- Preserve reviewed history before stage-zero cutover
  ([`815fa5c`](https://github.com/sv-vibe/clearml-yolo/commit/815fa5c6af6b31535c315a87fc340e9ec294bc76))

- Record ground truth and dependency acceptance
  ([`01c60f0`](https://github.com/sv-vibe/clearml-yolo/commit/01c60f0915a7c63f2b9ca00c65475a6d2756c5be))

- Record verified cleanup and baseline delivery
  ([`c406f33`](https://github.com/sv-vibe/clearml-yolo/commit/c406f33b1183acb2da206aae255707c9e5dc381d))

- **clearml**: Record sequential release verification
  ([`d40f2bd`](https://github.com/sv-vibe/clearml-yolo/commit/d40f2bd72fbd76e369d1bd5a7f61955592a24dcb))

### Features

- Support ClearML ground truth and complete default dependencies
  ([`3790f07`](https://github.com/sv-vibe/clearml-yolo/commit/3790f07071d9a5e6a85028bfd08b1309e33775c4))

### Refactoring

- Remove orphaned helpers and prepare history baseline
  ([`e702311`](https://github.com/sv-vibe/clearml-yolo/commit/e7023115e3f5646be4ae89b8696586e9b1d019ae))


## v0.35.0 (2026-10-19)

### Documentation

- **clearml**: Record integrated release review and native evidence
  ([`423d181`](https://github.com/sv-vibe/clearml-yolo/commit/423d181a644ba77e9b61142e5d239c0e363ee8e6))

- **queue**: Record refresh isolation release verification
  ([`7dfff94`](https://github.com/sv-vibe/clearml-yolo/commit/7dfff947bbd862771a33c7b6d052424c0aee0155))

### Features

- **clearml**: Publish accurate configuration and complete artifacts earlier
  ([`fa1e621`](https://github.com/sv-vibe/clearml-yolo/commit/fa1e6216cb24fa46f0f7666f181dd4aaa96bfe6e))

- **clearml**: Stabilize experiment parameters and controller cache identity
  ([`0d13bde`](https://github.com/sv-vibe/clearml-yolo/commit/0d13bde8298a06b4636c3ab7a548a062d99b1b27))


## v0.34.1 (2026-10-19)

### Bug Fixes

- **queue**: Isolate private task refresh failures from monitoring
  ([`e430b5a`](https://github.com/sv-vibe/clearml-yolo/commit/e430b5a886dd4e2cab3f0e0278ae998a48b4162d))

### Documentation

- **queue**: Record user config and NFS release verification
  ([`5d57fb3`](https://github.com/sv-vibe/clearml-yolo/commit/5d57fb31791accefe2a06d40438c853f9a9d48da))


## v0.34.0 (2026-10-16)

### Documentation

- Record readable shared queue delivery
  ([`77d203c`](https://github.com/sv-vibe/clearml-yolo/commit/77d203c5a2a3dd8902b23f4ff50ec02c9191fa01))

### Features

- **queue**: Support user config defaults and NFS coordination
  ([`1154f8e`](https://github.com/sv-vibe/clearml-yolo/commit/1154f8e01fe168ab42528e03916d279bd1c3d6fb))


## v0.33.0 (2026-10-16)

### Features

- **queue**: Add readable shared queues and reversible archives
  ([`3e56ab3`](https://github.com/sv-vibe/clearml-yolo/commit/3e56ab3f2e5a1165eb93bfb9094bf28439fc502d))

### Breaking Changes

- **queue**: Queue commands require CY_QUEUE_CONFIG. Scripts consuming mutation output must request
  --json. Configure all users and workers together, retaining existing metadata and coordination
  locations during migration.


## v0.32.1 (2026-10-16)

### Bug Fixes

- Extend ClearML finalization deadline to ten minutes
  ([`ba7f1fa`](https://github.com/sv-vibe/clearml-yolo/commit/ba7f1fa3105a0d776e9cab18bef5509431ade8b5))

### Documentation

- Close unavailable external acceptance by user waiver
  ([`0517ce2`](https://github.com/sv-vibe/clearml-yolo/commit/0517ce2b1bc2ad2ad16db63f19725b3290720297))

- Record v0.32.0 verification and delivery
  ([`f70e84c`](https://github.com/sv-vibe/clearml-yolo/commit/f70e84c9e8fb3cefb74f14d134504f767516c830))

### Testing

- Isolate documentation fixtures from enclosing Git hooks
  ([`b37d27d`](https://github.com/sv-vibe/clearml-yolo/commit/b37d27d556f5070528c60e5f826ad162f05795c4))


## v0.32.0 (2026-10-16)

### Documentation

- Record ClearML metadata release verification
  ([`ee0b1af`](https://github.com/sv-vibe/clearml-yolo/commit/ee0b1af09417f0e1ba6cdebe2fd29b5039ba6af3))

### Features

- Validate documentation and preserve detection input identity
  ([`f3140d6`](https://github.com/sv-vibe/clearml-yolo/commit/f3140d662bd006304e571a60498e447a8a736aa8))


## v0.31.1 (2026-10-15)

### Bug Fixes

- **clearml**: Publish and verify task source metadata
  ([`33ed4b5`](https://github.com/sv-vibe/clearml-yolo/commit/33ed4b55d3e2246aef5003b457a5b7ca9d30a632))

### Documentation

- Record ClearML metadata acceptance
  ([`33c6ebe`](https://github.com/sv-vibe/clearml-yolo/commit/33c6ebe184b5e0292ca87619f5c04947123526ed))

- Record GPU control release verification
  ([`3e834de`](https://github.com/sv-vibe/clearml-yolo/commit/3e834de232e21cad23e2ff148b0db5e836617944))


## v0.31.0 (2026-10-15)

### Documentation

- Record queue finalization release verification
  ([`a04d015`](https://github.com/sv-vibe/clearml-yolo/commit/a04d01574cda9e3ec42a31d1def20e406787be1a))

### Features

- **queue**: Simplify GPU controls and fence freed reservations
  ([`b7c3419`](https://github.com/sv-vibe/clearml-yolo/commit/b7c341994eb1d3f8f4381a9f1d105d6595891be3))

### Testing

- **queue**: Stabilize subprocess readiness checks
  ([`1b967fb`](https://github.com/sv-vibe/clearml-yolo/commit/1b967fb8e77fe5f4ab8fc402967dcc2bef544f4f))

### Breaking Changes

- **queue**: Remove reason, token, force and worker threshold options; public GPU fields use
  physical indexes or short labels instead of full UUIDs.


## v0.30.2 (2026-10-15)

### Bug Fixes

- **queue**: Separate job completion from GPU supervision
  ([`4ce6af6`](https://github.com/sv-vibe/clearml-yolo/commit/4ce6af6467603de961130f492a322a3641af6459))

### Documentation

- Lead with training workflows and separate technical reference
  ([`ec8ad49`](https://github.com/sv-vibe/clearml-yolo/commit/ec8ad490088289274a82e83f5ff3c5485ba96cee))

- Record Python compatibility release delivery
  ([`52f3e05`](https://github.com/sv-vibe/clearml-yolo/commit/52f3e054975f27e85ee8c5e5e8a8d7ecae6c6bbd))

- Record queue logging release verification
  ([`e38d8fb`](https://github.com/sv-vibe/clearml-yolo/commit/e38d8fb29ff0a1013baa3654e63b19a9ee294c43))

- Record training guide master landing
  ([`dfc990b`](https://github.com/sv-vibe/clearml-yolo/commit/dfc990bf0839dbd92dd47809cb69fff9c4a9d656))

- Record training guide verification and delivery
  ([`23af813`](https://github.com/sv-vibe/clearml-yolo/commit/23af813193dffb020e29a2fdbf10db86a53c7ab2))


## v0.30.1 (2026-10-15)

### Bug Fixes

- Show queue worker activity by default
  ([`ccd35f6`](https://github.com/sv-vibe/clearml-yolo/commit/ccd35f659d5e7b47c95eb27ee602e96f3296001c))


## v0.30.0 (2026-10-15)

### Documentation

- Record verified GPU controls and usage skill releases
  ([`8744042`](https://github.com/sv-vibe/clearml-yolo/commit/874404225cd3bfb0dd77a486489e29937135fc9c))

### Features

- Support Python 3.12.13 through 3.13
  ([`2a5697f`](https://github.com/sv-vibe/clearml-yolo/commit/2a5697f59d7a9ee48dcba594bf3b61e463ca97ea))

### Breaking Changes

- Python 3.12 releases older than 3.12.13 are no longer supported.


## v0.29.0 (2026-10-15)

### Documentation

- Align agent workflow with shared Python lifecycle
  ([`ebbbeb8`](https://github.com/sv-vibe/clearml-yolo/commit/ebbbeb811657fae29e9359eb0ef8e2ce54eab17a))

- Maintain portable usage skill with feature changes
  ([`6ab980b`](https://github.com/sv-vibe/clearml-yolo/commit/6ab980bd9fbc869f768e916d2a69ff386c5c6b09))

- Record GPU controls release delivery and remaining remote acceptance
  ([`3d959f7`](https://github.com/sv-vibe/clearml-yolo/commit/3d959f76144fcf4a2023a5c48bd873d66820c555))

- Record Python workflow alignment delivery
  ([`cac7e5f`](https://github.com/sv-vibe/clearml-yolo/commit/cac7e5faa6d336c4ff50ae3ed3b0db3b1b30e736))

- Record verified multirun tag release
  ([`2944239`](https://github.com/sv-vibe/clearml-yolo/commit/2944239428b653ff60e9c0428ba07eeacb9f13cb))

### Features

- Add physical GPU controls and DDP regression coverage
  ([`1e73e1d`](https://github.com/sv-vibe/clearml-yolo/commit/1e73e1dbec304ad90e962c1ccf0552eee20b1d2e))


## v0.28.0 (2026-10-14)

### Documentation

- Record verified shared queue release 0.27.0
  ([`4d6dfad`](https://github.com/sv-vibe/clearml-yolo/commit/4d6dfadc5f3de25d70a1570536fe84d128301f2c))

### Features

- Group multirun tasks with a shared random tag
  ([`f870a7b`](https://github.com/sv-vibe/clearml-yolo/commit/f870a7b142d2723e72767115a563ba537ea22297))


## v0.27.0 (2026-10-13)

### Documentation

- Record verified cancellation release 0.26.2
  ([`79e331d`](https://github.com/sv-vibe/clearml-yolo/commit/79e331d176b55966713a884e43a6efb58a10aa48))

### Features

- Separate direct execution and add shared GPU queue
  ([`acf87a1`](https://github.com/sv-vibe/clearml-yolo/commit/acf87a1214881f05043f2d798310c40bce7cd7f2))


## v0.26.2 (2026-10-13)

### Bug Fixes

- Clean up detached model ranks on cancellation
  ([`e469d42`](https://github.com/sv-vibe/clearml-yolo/commit/e469d42325f155b8d28b645b4d988c9bafcbf924))

### Documentation

- Record static analysis release 0.26.1
  ([`f9772ca`](https://github.com/sv-vibe/clearml-yolo/commit/f9772cacc2f991cfa8b5888ba30abe8937ac0a5f))


## v0.26.1 (2026-10-13)

### Bug Fixes

- **quality**: Tighten lint gates and decode text explicitly
  ([`f1bf9e7`](https://github.com/sv-vibe/clearml-yolo/commit/f1bf9e7228767869e534f10ea3ed5ded010a9b9c))

### Documentation

- Record verified GPU force release 0.26.0
  ([`85eae88`](https://github.com/sv-vibe/clearml-yolo/commit/85eae885079d36cd7f4402e581947bba3f41f62d))


## v0.26.0 (2026-10-13)

### Documentation

- Record GPU force source delivery verification
  ([`5740beb`](https://github.com/sv-vibe/clearml-yolo/commit/5740beb05b28a66d4988d63c3caec3dd180136ba))

- Record GPU memory threshold release verification
  ([`cac01fb`](https://github.com/sv-vibe/clearml-yolo/commit/cac01fb0a037eeca76d447f7f7a25d87dcd37170))

- Record shared extraction acceptance and delivery
  ([`c49757c`](https://github.com/sv-vibe/clearml-yolo/commit/c49757c021f58779a66134c1a99635ac73fa876c))

- Require module architecture planning and acceptance
  ([`a252754`](https://github.com/sv-vibe/clearml-yolo/commit/a2527541f761d7c56888b34cebfa4956d0a22508))

- Verify forced GPU execution and release readiness
  ([`09cde59`](https://github.com/sv-vibe/clearml-yolo/commit/09cde59ce1165f046e19caaa57fcf34885f89abe))

### Features

- **gpu**: Force explicit devices and explain admission decisions
  ([`b0a38a7`](https://github.com/sv-vibe/clearml-yolo/commit/b0a38a7acc278d92b0d0b7d8f76b8eaf41c1af62))

### Refactoring

- Share evaluation statistics and workbook implementation
  ([`48d4b38`](https://github.com/sv-vibe/clearml-yolo/commit/48d4b380451f3ec9a796ac5210eaf3fb4cf8c40d))


## v0.25.0 (2026-10-12)

### Documentation

- Record YAML device serialization release verification
  ([`033abfd`](https://github.com/sv-vibe/clearml-yolo/commit/033abfd3126dc76e33ef17865e40cdffa39adfa2))

### Features

- **gpu**: Make used-memory availability threshold configurable
  ([`e07b20b`](https://github.com/sv-vibe/clearml-yolo/commit/e07b20ba7c30c18fe0c0ce4e88a74f8865686137))


## v0.24.2 (2026-10-12)

### Bug Fixes

- **config**: Serialize Hydra device lists as plain containers
  ([`3474982`](https://github.com/sv-vibe/clearml-yolo/commit/347498258400642aba959fbad44b13ae85a87510))

### Documentation

- Record ownership and Torch compatibility release verification
  ([`d7d2c44`](https://github.com/sv-vibe/clearml-yolo/commit/d7d2c4432e9383a1abb04dd3e69b7e155559ef1c))


## v0.24.1 (2026-10-12)

### Bug Fixes

- **runtime**: Restore file ownership boundaries and allow Torch 2.14
  ([`4789cb6`](https://github.com/sv-vibe/clearml-yolo/commit/4789cb6fe09f2ae03910b2ebf1ab72bce8ef1e41))

### Documentation

- Record multi-model release verification
  ([`d603f2e`](https://github.com/sv-vibe/clearml-yolo/commit/d603f2e6b26bf6daccfa986e2c161efbbb938140))


## v0.24.0 (2026-10-12)

### Documentation

- Record runtime isolation release verification
  ([`d2b28e9`](https://github.com/sv-vibe/clearml-yolo/commit/d2b28e943128e42a65d0ca3310e3a54f5cc7e38d))

### Features

- **models**: Add DEIMv2, RF-DETR and modern Faster R-CNN backends
  ([`74aa4f6`](https://github.com/sv-vibe/clearml-yolo/commit/74aa4f6ba6617890c3b2c1e21ce7d8132e1015d7))


## v0.23.0 (2026-10-11)

### Documentation

- Record simultaneous GPU verification failure
  ([`8e27a5c`](https://github.com/sv-vibe/clearml-yolo/commit/8e27a5c318f3dbf6c7a70d38715df1cb9a1281f2))

- Record TRACE release verification
  ([`0ba0cbd`](https://github.com/sv-vibe/clearml-yolo/commit/0ba0cbd6614537836b3aea4efe53c939014ac6de))

### Features

- Restore controlled GPU scheduling and isolate runtime state
  ([`06395b3`](https://github.com/sv-vibe/clearml-yolo/commit/06395b36f0f031b352d46eff5c4e7a6628aa2a29))


## v0.22.0 (2026-10-10)


## v0.21.1 (2026-10-10)

### Bug Fixes

- **report**: Present valid class counts below metric tables
  ([`227be05`](https://github.com/sv-vibe/clearml-yolo/commit/227be0595a54144a2eed003406a9df1af1d544b3))

### Documentation

- Record CPU DDP verification completion
  ([`7866b11`](https://github.com/sv-vibe/clearml-yolo/commit/7866b11086a482a72b34e97e2180d6d06afd917e))

- Record GPU waiting release completion
  ([`d601734`](https://github.com/sv-vibe/clearml-yolo/commit/d601734371761deabbfe544604d8eec1b1812352))

- Record report layout verification
  ([`a11faf9`](https://github.com/sv-vibe/clearml-yolo/commit/a11faf95dcf3a631daccb9efb267d28c46cd3a8c))

### Features

- **observability**: Add readable opt-in TRACE diagnostics
  ([`d6d2284`](https://github.com/sv-vibe/clearml-yolo/commit/d6d2284fb95958ea17ffbf2cb6fea440037def5d))

### Testing

- Cover native YOLO DDP with CPU ranks
  ([`c20f432`](https://github.com/sv-vibe/clearml-yolo/commit/c20f4324f40257a0d575d80de31f7717c988211a))


## v0.21.0 (2026-10-10)

### Chores

- Add zombie process listing helper
  ([`383baa6`](https://github.com/sv-vibe/clearml-yolo/commit/383baa69d8b216eb9cbf0f0c12d3461cfa4d537b))

### Documentation

- Record clean architecture release verification
  ([`1833984`](https://github.com/sv-vibe/clearml-yolo/commit/183398449389553751ae88af23d707ac8e86be0f))

- Record GPU queue removal verification
  ([`388dc03`](https://github.com/sv-vibe/clearml-yolo/commit/388dc03f110816284a2b1f2daab4878915cc859b))

### Features

- Replace GPU queue with direct availability waiting
  ([`9ebdb7e`](https://github.com/sv-vibe/clearml-yolo/commit/9ebdb7eb9df486c25cb8830505f3305465b617ff))

### Breaking Changes

- FIFO reservations, queued workers and hydra/launcher=cy_queue are removed. Concurrent commands no
  longer reserve GPU capacity.


## v0.20.0 (2026-10-08)

### Documentation

- Record readable plot release verification
  ([`7cafcf5`](https://github.com/sv-vibe/clearml-yolo/commit/7cafcf5043af90f7a4222ab30b75b054ad16f600))

### Features

- Enforce clean architecture and Pandera validation
  ([`144a531`](https://github.com/sv-vibe/clearml-yolo/commit/144a531cbbea0ff37812f91ee9d386ab74a8f778))

### Breaking Changes

- Python modules moved to the new architecture packages; regenerate saved Hydra configuration and
  pass explicit workflow dependencies.


## v0.19.1 (2026-10-07)

### Bug Fixes

- Group readable current-model evaluation plots
  ([`7a571cb`](https://github.com/sv-vibe/clearml-yolo/commit/7a571cbff9a16e9a00eb50d7927f6db6fb81872e))

### Documentation

- Record model identity release verification
  ([`bba6903`](https://github.com/sv-vibe/clearml-yolo/commit/bba69036f83b65eef76f6854b303bb81ae6e83d3))


## v0.19.0 (2026-10-07)

### Documentation

- Record error diagnostics release verification
  ([`ef099e4`](https://github.com/sv-vibe/clearml-yolo/commit/ef099e4343e822e9f3ecef3ffa8ce19b11493109))

### Features

- Identify source models on every dashboard and report
  ([`a2812f8`](https://github.com/sv-vibe/clearml-yolo/commit/a2812f8966b06d8b28b036118a5abcdbc9afe18b))

### Breaking Changes

- Inputs without stored model provenance require an explicit label.


## v0.18.1 (2026-10-06)

### Bug Fixes

- Preserve actionable error diagnostics across library
  ([`462e8b6`](https://github.com/sv-vibe/clearml-yolo/commit/462e8b6a86b1934b25b6b51817339080cceae423))

### Documentation

- Record cache deduplication release verification
  ([`070dea3`](https://github.com/sv-vibe/clearml-yolo/commit/070dea30403309d9b90eaaac7f55586c7c481f1d))


## v0.18.0 (2026-10-06)

### Documentation

- Clarify release push verification
  ([`0211748`](https://github.com/sv-vibe/clearml-yolo/commit/0211748dcf3787877f02549a0669dc838a8abf56))

- Record local dependency release verification
  ([`56efc1e`](https://github.com/sv-vibe/clearml-yolo/commit/56efc1e1558662586085b64728dd70c3caa53420))

### Features

- Add safe reflink image cache deduplication command
  ([`0ab3e02`](https://github.com/sv-vibe/clearml-yolo/commit/0ab3e02b301869667243fc3dd4fed412babc6edd))


## v0.17.1 (2026-10-06)

### Bug Fixes

- **deps**: Use local dependency copies instead of submodules
  ([`90ab74a`](https://github.com/sv-vibe/clearml-yolo/commit/90ab74afb54d458bfa7cf651a8e22ed41a2d63fb))

### Documentation

- Record YAML quickstart minor release verification
  ([`669a220`](https://github.com/sv-vibe/clearml-yolo/commit/669a22097697c0640011df9f291bcce4da5aee85))


## v0.17.0 (2026-10-06)

### Documentation

- Clarify baseline re-inference and FiftyOne inspection
  ([`8152a7c`](https://github.com/sv-vibe/clearml-yolo/commit/8152a7c6cd3b83528b207aa7da019babe4b63aa2))

- Focus on configured cy usage and YAML examples
  ([`2ce7735`](https://github.com/sv-vibe/clearml-yolo/commit/2ce773568afb7d57743d373ff55cc27cf74a0fd0))

- Focus README on cy quickstart and Ultralytics migration
  ([`c83c682`](https://github.com/sv-vibe/clearml-yolo/commit/c83c6827951ffd3044330477c2ccabf142fa70c5))

- Make generated YAML the primary cy workflow
  ([`6651e5d`](https://github.com/sv-vibe/clearml-yolo/commit/6651e5d079398601d4e151032bd191ff5233f961))

- Record native FiftyOne evaluation release acceptance
  ([`b5db8fd`](https://github.com/sv-vibe/clearml-yolo/commit/b5db8fd619e8a8a15798294938055eeb95790d48))

- Simplify Russian quickstart and explain automatic DDP requests
  ([`5648083`](https://github.com/sv-vibe/clearml-yolo/commit/5648083f92844e93ce9eb8b76a72d87d301badd8))


## v0.16.0 (2026-10-06)

### Documentation

- Record evaluation publication release acceptance
  ([`b696698`](https://github.com/sv-vibe/clearml-yolo/commit/b6966984d9f6204eee594c2cd70be5991bd167ee))

### Features

- Publish native FiftyOne evaluation results and reports
  ([`8b80aac`](https://github.com/sv-vibe/clearml-yolo/commit/8b80aac21300d30b333a5dfe0f15398267cce211))


## v0.15.0 (2026-10-05)

### Features

- Publish complete evaluation evidence and interactive plots
  ([`1ac778c`](https://github.com/sv-vibe/clearml-yolo/commit/1ac778c54d7b40b7edf82b69d2eaf235fca9e4b6))


## v0.14.4 (2026-10-05)

### Bug Fixes

- **metrics**: Warn and drop invalid prediction geometry
  ([`d8359e6`](https://github.com/sv-vibe/clearml-yolo/commit/d8359e607e4d27b62b6d9b44fa51dc3e6ef0817a))


## v0.14.3 (2026-10-05)

### Bug Fixes

- **compare**: Restore legacy ClearML artifact recovery
  ([`157a72e`](https://github.com/sv-vibe/clearml-yolo/commit/157a72efdc8db477a44eaa0c06a3fc1c5d353621))


## v0.14.2 (2026-10-05)

### Bug Fixes

- **reports**: Retain metrics for new and deleted classes
  ([`7a148ed`](https://github.com/sv-vibe/clearml-yolo/commit/7a148edb4d2bef1414c0d817c5b4fcba8de390d9))


## v0.14.1 (2026-10-05)

### Bug Fixes

- **deps**: Require current metrics and report releases
  ([`71b4391`](https://github.com/sv-vibe/clearml-yolo/commit/71b43916d676ac26d3a53d2f5a718c75369b89cc))


## v0.14.0 (2026-10-05)

### Bug Fixes

- Resolve reviewed tracking evaluation and queue defects
  ([`376a627`](https://github.com/sv-vibe/clearml-yolo/commit/376a627a2c0a8399e259040e3911fbdad598d968))

### Documentation

- Use Sol orchestration and refresh GPU changelog
  ([`eed603d`](https://github.com/sv-vibe/clearml-yolo/commit/eed603d58b9a1fedcc42b5f34107991f7851f50b))

### Features

- **gpu**: Add user-wide FIFO experiment queue
  ([`5db823c`](https://github.com/sv-vibe/clearml-yolo/commit/5db823cc7b4119d983a180b1058f6786fcab5447))

### Refactoring

- Remove legacy compatibility paths
  ([`cb8b3dc`](https://github.com/sv-vibe/clearml-yolo/commit/cb8b3dca95e7f29f6165dbafc6729d302143b4d2))

### Breaking Changes

- Native-only training, historical checkpoint/threshold recovery, comparison overlays and legacy
  cache aliases are no longer supported.


## v0.13.2 (2026-10-02)

### Bug Fixes

- **clearml**: Restore task console logs
  ([`25b7a73`](https://github.com/sv-vibe/clearml-yolo/commit/25b7a73ce8a20a682fe993069c7736dba1b4e9fd))

- **publishing**: Keep visualization failures nonfatal
  ([`222e677`](https://github.com/sv-vibe/clearml-yolo/commit/222e6774f065e20c07805045bd4ad20a52957eb3))


## v0.13.1 (2026-10-02)

### Bug Fixes

- Narrow workspace cache ownership
  ([`42e9a63`](https://github.com/sv-vibe/clearml-yolo/commit/42e9a634c5123ae9daad6712ff403c02a0e44406))


## v0.13.0 (2026-10-01)

### Features

- Contain workspace writes and export evaluation evidence as CSV
  ([`9f8bd3f`](https://github.com/sv-vibe/clearml-yolo/commit/9f8bd3f21a99cbe6d5aebeb5b112939aab51243a))

### Testing

- Consolidate redundant regression tests
  ([`ff9ca94`](https://github.com/sv-vibe/clearml-yolo/commit/ff9ca94f12705642c2817ff3ad5c49e2eeb3e813))


## v0.12.0 (2026-09-30)

### Features

- **release**: Generate changelog in commit hooks and releases
  ([`945d2f5`](https://github.com/sv-vibe/clearml-yolo/commit/945d2f55d1f20cdd674786ed2511d08a9f5d9735))


## v0.11.0 (2026-09-30)

### Documentation

- Record resolved config upload verification and release
  ([`ca3688c`](https://github.com/sv-vibe/clearml-yolo/commit/ca3688c0ab4b4f6ce40c9ba849946c1ada25fde5))

### Features

- **tracking**: Stream native ClearML training progress
  ([`c1b9b59`](https://github.com/sv-vibe/clearml-yolo/commit/c1b9b59a577b095d932b828a0df4ff42e6047ce1))


## v0.10.0 (2026-09-30)

### Features

- **config**: Resolve configuration files before ClearML upload
  ([`7f94a6f`](https://github.com/sv-vibe/clearml-yolo/commit/7f94a6f373462151dc1a1be98bba313f650e8153))


## v0.9.0 (2026-09-29)

### Features

- **tracking**: Reuse datasets and publish native ClearML models
  ([`8ed6097`](https://github.com/sv-vibe/clearml-yolo/commit/8ed6097c401a886340dd48dea73e5d48ca61e058))

### Breaking Changes

- **tracking**: Downloadable artifacts now follow the canonical CSV/XLSX inventory; best.pt is
  published as a native ClearML Output Model.


## v0.8.0 (2026-09-29)

### Features

- **config**: Derive task outputs and evaluate all dataset splits
  ([`1b5cb20`](https://github.com/sv-vibe/clearml-yolo/commit/1b5cb2096177fc277b65a099eedebd802eae876e))


## v0.7.0 (2026-09-29)

### Features

- **publishing**: Integrate default-enabled FiftyOne review layer
  ([`392d4e0`](https://github.com/sv-vibe/clearml-yolo/commit/392d4e05f7e84477df8a3a5f795c216e294bcacb))


## v0.6.0 (2026-09-29)

### Features

- **config**: Make detection settings explicit across native stages
  ([`986557c`](https://github.com/sv-vibe/clearml-yolo/commit/986557c2fca5e61d2a64b91384f9d1443bddbf43))

### Breaking Changes

- **config**: Regenerate sparse native configuration examples. Default imgsz is 960, compile and nms
  are enabled, and incomplete native execution mappings are rejected.


## v0.5.0 (2026-09-29)

### Documentation

- Reconcile Spec Kit records with current implementation
  ([`17aee4c`](https://github.com/sv-vibe/clearml-yolo/commit/17aee4c9d4a18b7421a3cc4235d10f0d0e336b83))

- Record release GPU verification
  ([`cc6af53`](https://github.com/sv-vibe/clearml-yolo/commit/cc6af5379ff739c88101c0dcca91175d76a754fb))

### Features

- **training**: Train from ground-truth CSV with local NDJSON and flat datasets
  ([`ed2e59b`](https://github.com/sv-vibe/clearml-yolo/commit/ed2e59bf83ccc473b59a9581adcf593db562da38))


## v0.4.0 (2026-09-28)

### Documentation

- Record verified 0.3.0 publication
  ([`1c77174`](https://github.com/sv-vibe/clearml-yolo/commit/1c7717493afeb9aef44527fdbcebf12ba634c952))

### Features

- **config**: Adopt native Ultralytics Hydra groups
  ([`c397c7a`](https://github.com/sv-vibe/clearml-yolo/commit/c397c7a6c711caa835175dc8c325d60afb5ae89e))

- **release**: Automate local semantic version tags
  ([`44d8e15`](https://github.com/sv-vibe/clearml-yolo/commit/44d8e1545eaa567ea84abceaab02f40f0b1df8f7))


## v0.3.0 (2026-09-28)

### Bug Fixes

- Refuse a cfg file that is not a set of parameters
  ([`bf1b948`](https://github.com/sv-vibe/clearml-yolo/commit/bf1b94882b4b814e0b07940b8599750b2a271965))

### Chores

- Finalize environment cleanup and metrics update
  ([`930fc44`](https://github.com/sv-vibe/clearml-yolo/commit/930fc4446a5ca7474b09c9ab229fa89fd3076d49))

- Upgrade ultralytics to 8.4.126 and re-sync the parameter files
  ([`fe82872`](https://github.com/sv-vibe/clearml-yolo/commit/fe82872f07d7231aee1cd94239ddabb136441c39))

### Documentation

- Describe the ClearML stand as the agents' target and the run-tag conventions
  ([`1e60c79`](https://github.com/sv-vibe/clearml-yolo/commit/1e60c7938316461361e5e773f9c105b57a984262))

- Say that a run names its ultralytics file by path
  ([`770ccdd`](https://github.com/sv-vibe/clearml-yolo/commit/770ccddecacbf0e34361e54cf60f304f9bfa0c73))

### Features

- Deliver clearml-yolo 0.3.0 workflow
  ([`9e24173`](https://github.com/sv-vibe/clearml-yolo/commit/9e241733a5acaba59e057196d8d057eab578c5de))

- Keep the albumentations pipeline in the ClearML experiment
  ([`3b70508`](https://github.com/sv-vibe/clearml-yolo/commit/3b70508e2fbf334afe7fb4aac02798fa8d5b5a7d))

- Load a custom albumentations pipeline from JSON
  ([`4699525`](https://github.com/sv-vibe/clearml-yolo/commit/4699525dde5d27061e0a9879e5deffa404cc5540))

- Name an ultralytics file by path instead of mounting a group
  ([`33b7125`](https://github.com/sv-vibe/clearml-yolo/commit/33b7125f468c0ed58799a0165f31f64e538bcfff))

- Restore config examples and prepare 0.3.0 release
  ([`9f80254`](https://github.com/sv-vibe/clearml-yolo/commit/9f802542ab56acac14de3815b46ac266e09115e8))

- **agent**: Source the ClearML stand identity and mint a run tag for agent runs
  ([`91cd05e`](https://github.com/sv-vibe/clearml-yolo/commit/91cd05e260f067dea411430436aaee38a1bd49b6))

- **cy**: Honour a queue wait deadline and derive the ClearML project from the run tag
  ([`842b93f`](https://github.com/sv-vibe/clearml-yolo/commit/842b93fc8dd76918d752cda817317f73a7dc2023))

### Testing

- **pipeline**: Write the ground truth the baseline check runs behind
  ([`d864650`](https://github.com/sv-vibe/clearml-yolo/commit/d864650f7138e5e76543ea4b9ef43585b9a79cce))


## v0.2.0 (2026-08-19)

### Bug Fixes

- Detect GPU occupancy on WSL, where NVML names nobody
  ([`6bf46eb`](https://github.com/sv-vibe/clearml-yolo/commit/6bf46eb17b41c7c603c8a42bc594ef556d884178))

- Hand one card to one run, and give every run its own folder
  ([`94f0e7b`](https://github.com/sv-vibe/clearml-yolo/commit/94f0e7b2685237e0254498393b58f2cc500213d1))

- Harden the ClearML comparison report against odd frames
  ([#6](https://github.com/sv-vibe/clearml-yolo/pull/6),
  [`24c2fc0`](https://github.com/sv-vibe/clearml-yolo/commit/24c2fc0b1264d4065610692ee423c7774cdc207c))

- Honour a named device at every stage, and name the precision outright
  ([`9f0de94`](https://github.com/sv-vibe/clearml-yolo/commit/9f0de944b1df588c533ed179f7401edfcd21dcd2))

- Keep p-values exact and reject drifting excluded columns
  ([#2](https://github.com/sv-vibe/clearml-yolo/pull/2),
  [`59b8623`](https://github.com/sv-vibe/clearml-yolo/commit/59b8623551c6aff3db18d817e41455c9c502db5a))

- Name the exclusion reasons and the pooled verdict honestly
  ([`b6cd2c6`](https://github.com/sv-vibe/clearml-yolo/commit/b6cd2c6020a330bd0f7f4bf5fa84eba03945b0f4))

- Never let a missing methodology value render as nan
  ([#2](https://github.com/sv-vibe/clearml-yolo/pull/2),
  [`59b8623`](https://github.com/sv-vibe/clearml-yolo/commit/59b8623551c6aff3db18d817e41455c9c502db5a))

- Read the pinned comparison contract, and count hypotheses not classes
  ([#6](https://github.com/sv-vibe/clearml-yolo/pull/6),
  [`24c2fc0`](https://github.com/sv-vibe/clearml-yolo/commit/24c2fc0b1264d4065610692ee423c7774cdc207c))

- Refuse a run that cannot finish, before it trains for an hour
  ([`6fe9e08`](https://github.com/sv-vibe/clearml-yolo/commit/6fe9e08525068f814dc9f2337317fb5f7f9d753c))

- Reject a named checkpoint a run is about to train over
  ([`b80a4c8`](https://github.com/sv-vibe/clearml-yolo/commit/b80a4c88cd7f494dcdd6deaf24bc59279fe76998))

- Reject ground truth a name collision would silently merge
  ([#5](https://github.com/sv-vibe/clearml-yolo/pull/5),
  [`0b19c9f`](https://github.com/sv-vibe/clearml-yolo/commit/0b19c9fe3d6c8e67dcf337d588cfa7c39428a119))

- Reject index labels that cannot carry the match-record join
  ([#4](https://github.com/sv-vibe/clearml-yolo/pull/4),
  [`464c151`](https://github.com/sv-vibe/clearml-yolo/commit/464c15145a75c0031050ff7c70b169e29145f851))

- Reject missing detection flags instead of reading them as detected
  ([#1](https://github.com/sv-vibe/clearml-yolo/pull/1),
  [`50975d4`](https://github.com/sv-vibe/clearml-yolo/commit/50975d4a08f068b9beec13fd1d858717b1eec21d))

- Resolve stage sub-configs to plain Python in the pipeline
  ([`5516f2e`](https://github.com/sv-vibe/clearml-yolo/commit/5516f2e1e0e3df1ce2fd7ba84b918cc7bb440c44))

- Say so when NVML refuses to name the processes on a card
  ([`9e8131b`](https://github.com/sv-vibe/clearml-yolo/commit/9e8131b578c56de734607bb4b6d6e5192db2d84a))

- Size the batch on the card a stage was handed, not only on one it found
  ([`f6870c6`](https://github.com/sv-vibe/clearml-yolo/commit/f6870c6599f566a25319118e1ee07423f20f3e9d))

- Speed inference up by decoding off the main thread, not by batching
  ([`e32e330`](https://github.com/sv-vibe/clearml-yolo/commit/e32e330632133180b33a3989cc7079791fd3bf8d))

- Stop Hydra's defaults list reaching a task as a keyword argument
  ([`9079cdb`](https://github.com/sv-vibe/clearml-yolo/commit/9079cdb3809ce6a170102cd7158944362af45478))

- Stop the comparison from resolving both sides to one model
  ([`af657b0`](https://github.com/sv-vibe/clearml-yolo/commit/af657b0d370ee0ca1284f14c7b440651f4aa6c36))

- Stop the comparison reusing another checkpoint's predictions
  ([`9b91c28`](https://github.com/sv-vibe/clearml-yolo/commit/9b91c287178fdb31884613830d37fe3b1ab18ee8))

### Chores

- Drop the obsolete augmentation fixture from .gitignore
  ([`f4955d8`](https://github.com/sv-vibe/clearml-yolo/commit/f4955d870ffdcccc3286b01b5b0611ff5ecf8719))

- Hold the layering with import contracts, and tighten ruff and mypy
  ([`6ecfbb6`](https://github.com/sv-vibe/clearml-yolo/commit/6ecfbb693ac409872a46085639e2ac570766d223))

- Release 0.2.0
  ([`94298a1`](https://github.com/sv-vibe/clearml-yolo/commit/94298a1a472c77833317f860d75fcad190f6ea88))

### Documentation

- Anchor the drift-prone references this pass introduced
  ([`90596b4`](https://github.com/sv-vibe/clearml-yolo/commit/90596b429690ea8a2a63920594eef872e6d5939a))

- Describe the manifest source and what dropping the decode-ahead cost
  ([`79ec70b`](https://github.com/sv-vibe/clearml-yolo/commit/79ec70bd2de69e7587e600c0c1e3523f57b740af))

- Describe the shared keys, the new artifact names and the decode-ahead
  ([`4bbdb39`](https://github.com/sv-vibe/clearml-yolo/commit/4bbdb3998efb2e60cb391df72617d91c5578c97c))

- Describe the ultralytics parameter files and their null rule
  ([`0dcc1a8`](https://github.com/sv-vibe/clearml-yolo/commit/0dcc1a861b868283979c863fc5dce249b094425c))

- Design ultralytics params as a config group of their own
  ([`9109cd2`](https://github.com/sv-vibe/clearml-yolo/commit/9109cd2655363b726bd96258d71f4a4c7aca5a8e))

- Document waiting, the reserve, cy-compare and the config folder
  ([`ff59b4b`](https://github.com/sv-vibe/clearml-yolo/commit/ff59b4be787c0bcea313639c312f9586b57eb524))

- Hand each stage its shared values from code, not by interpolation
  ([`7795818`](https://github.com/sv-vibe/clearml-yolo/commit/7795818530d8ecb9cfaf321889873d05c31994a0))

- Make the commands run, and name where a first run breaks
  ([`47ad9e4`](https://github.com/sv-vibe/clearml-yolo/commit/47ad9e4a19266818be9ae1aad185092eed676666))

- Name the prod model, the resolution and the split check once
  ([`236e46e`](https://github.com/sv-vibe/clearml-yolo/commit/236e46ee36a417d3ff1822a97f260e8c1faf49cb))

- Pin the predict confidence the key-union test cannot see
  ([`84a05ba`](https://github.com/sv-vibe/clearml-yolo/commit/84a05ba1d99dc11582e3d2579ff4e06c89d2ff27))

- Plan the move from interpolations to values handed over in code
  ([`e15a359`](https://github.com/sv-vibe/clearml-yolo/commit/e15a359dbb958f2776a42b3901e940cfef559ef9))

- Record what implementation changed about the design
  ([`7477d33`](https://github.com/sv-vibe/clearml-yolo/commit/7477d331adbc32cd645ed54ccd31567c820d5a2b))

- Say that compile and FP16 are on by default here, off upstream
  ([`1e10836`](https://github.com/sv-vibe/clearml-yolo/commit/1e1083665f357b15ab4f097e64c54f300b9ee87d))

- Say that the run hands each stage its shared values
  ([`7ce0f82`](https://github.com/sv-vibe/clearml-yolo/commit/7ce0f824bfa6e17db157c88246599f994e2f8277))

- Say that two plain runs split seven and one, not evenly
  ([`495c347`](https://github.com/sv-vibe/clearml-yolo/commit/495c3475e118bf63750a9d15336b8163a82612bd))

- Say what the full tests are here, and check the tools before trusting them
  ([`95e0e17`](https://github.com/sv-vibe/clearml-yolo/commit/95e0e1710c384549a1b78227df914bec1639582e))

- Say what the two card bounds mean and where force gets you
  ([`a5542a8`](https://github.com/sv-vibe/clearml-yolo/commit/a5542a8c353921636770784d0229fa2ac69967c4))

- Say where a run now refuses, and where it keeps the resolution it used
  ([`3637679`](https://github.com/sv-vibe/clearml-yolo/commit/36376790b82287c55bfeef33646beaf93b7c2f86))

- Say where the batch comes from and what it moves
  ([`a2fe60f`](https://github.com/sv-vibe/clearml-yolo/commit/a2fe60f4d91af56649a4b6f27a26e58916fb4871))

- Say which run a card and a folder belong to
  ([`ed87d5e`](https://github.com/sv-vibe/clearml-yolo/commit/ed87d5eafcd004286d79a761c3009aac2573a5cb))

- Show the command-line form Hydra actually accepts
  ([`f50bfc9`](https://github.com/sv-vibe/clearml-yolo/commit/f50bfc9b1f6c8e9e8b1153c5562ca889e5a70657))

- Tell an old config folder's owner to re-dump it too
  ([`4d58651`](https://github.com/sv-vibe/clearml-yolo/commit/4d58651710c0375dd5b6e4e208ef6ad047fb1268))

### Features

- Add significance tests for per-class model comparison
  ([#1](https://github.com/sv-vibe/clearml-yolo/pull/1),
  [`50975d4`](https://github.com/sv-vibe/clearml-yolo/commit/50975d4a08f068b9beec13fd1d858717b1eec21d))

- Bootstrap a confidence interval for the recall delta too
  ([#1](https://github.com/sv-vibe/clearml-yolo/pull/1),
  [`50975d4`](https://github.com/sv-vibe/clearml-yolo/commit/50975d4a08f068b9beec13fd1d858717b1eec21d))

- Build the digital-metrics ground truth from a YOLO dataset yaml
  ([#5](https://github.com/sv-vibe/clearml-yolo/pull/5),
  [`0b19c9f`](https://github.com/sv-vibe/clearml-yolo/commit/0b19c9fe3d6c8e67dcf337d588cfa7c39428a119))

- Give auto_gpu a floor, a ceiling and one batch
  ([`f426d05`](https://github.com/sv-vibe/clearml-yolo/commit/f426d05b05bc59e885285da302577fa9ff94ef63))

- Give every run its own folder, and a queue that arbitrates the cards
  ([`0056239`](https://github.com/sv-vibe/clearml-yolo/commit/00562394f96a6edcb3052097fab4067ca330c035))

- Give the comparison, the ground truth and the defaults a way in
  ([`a4046a2`](https://github.com/sv-vibe/clearml-yolo/commit/a4046a25ba384fb41e5675b0f6254fdf22d0577b))

- Give ultralytics a parameter file of its own, with every key visible
  ([`821f953`](https://github.com/sv-vibe/clearml-yolo/commit/821f95395ca4a561e945e71e9fc27c70dd792129))

- Hydra-zen apps for YOLO training, metrics and model comparison
  ([`3b2c48b`](https://github.com/sv-vibe/clearml-yolo/commit/3b2c48b19ec2b232ff8ce47f8ce2bdd022020c3d))

- Make the comparison the last stage of the pipeline
  ([`a9d2e4a`](https://github.com/sv-vibe/clearml-yolo/commit/a9d2e4adda77781f640c2135544cc0c9e3a0a78c))

- Minimal model-comparison workbook ([#2](https://github.com/sv-vibe/clearml-yolo/pull/2),
  [`59b8623`](https://github.com/sv-vibe/clearml-yolo/commit/59b8623551c6aff3db18d817e41455c9c502db5a))

- Name each shared value once, batch inference, show progress
  ([`f7b84fa`](https://github.com/sv-vibe/clearml-yolo/commit/f7b84fa72b30ba6d031a6f68238cb8cbc312108f))

- Patch ultralytics to recognise every albumentations transform type
  ([`fa78324`](https://github.com/sv-vibe/clearml-yolo/commit/fa78324a77da6a1dc2e504f73ec5ca2d14982be0))

- Publish the model comparison to ClearML readably
  ([#6](https://github.com/sv-vibe/clearml-yolo/pull/6),
  [`24c2fc0`](https://github.com/sv-vibe/clearml-yolo/commit/24c2fc0b1264d4065610692ee423c7774cdc207c))

- Re-infer the previous model on the current test split
  ([#3](https://github.com/sv-vibe/clearml-yolo/pull/3),
  [`2df0be7`](https://github.com/sv-vibe/clearml-yolo/commit/2df0be79da22a96d5519d59ef8c54ebe71d68a10))

- Readable ClearML reporting for the model comparison
  ([#6](https://github.com/sv-vibe/clearml-yolo/pull/6),
  [`24c2fc0`](https://github.com/sv-vibe/clearml-yolo/commit/24c2fc0b1264d4065610692ee423c7774cdc207c))

- Reconcile custom albumentations with ultralytics' own augmentations
  ([`735b7a5`](https://github.com/sv-vibe/clearml-yolo/commit/735b7a58cb465452f2a666d2c990c038f64143f6))

- Refuse the resolution a run cannot honour, and record the one it used
  ([`7c4949c`](https://github.com/sv-vibe/clearml-yolo/commit/7c4949c0b5b119f2e73ea5f7e27de8fd9bbd91aa))

- Run inference from a ClearML task, on a device it waited for
  ([`b954192`](https://github.com/sv-vibe/clearml-yolo/commit/b95419299e9389691d1c13ff0296ce6e7a6864a3))

- Score a split at frozen per-class thresholds
  ([#4](https://github.com/sv-vibe/clearml-yolo/pull/4),
  [`464c151`](https://github.com/sv-vibe/clearml-yolo/commit/464c15145a75c0031050ff7c70b169e29145f851))

- Significance tests for per-class model comparison
  ([#1](https://github.com/sv-vibe/clearml-yolo/pull/1),
  [`50975d4`](https://github.com/sv-vibe/clearml-yolo/commit/50975d4a08f068b9beec13fd1d858717b1eec21d))

- Size the batch from the model and the card, once, for every stage
  ([`89411e7`](https://github.com/sv-vibe/clearml-yolo/commit/89411e7c5bbf3fd5a9acc03b9c039dd08de5f6ab))

- Train in mixed precision with torch.compile, and drop the deprecated half flag
  ([`bf374a8`](https://github.com/sv-vibe/clearml-yolo/commit/bf374a87245d6f8f98f160a695ddf9e7185745b5))

- Turn on half precision and torch.compile on CUDA by default
  ([`3334633`](https://github.com/sv-vibe/clearml-yolo/commit/333463397cf4086d2223b3f2e2ae0ae90983d7aa))

- Wait for GPUs and reserve one for other runs' inference
  ([`50a3adc`](https://github.com/sv-vibe/clearml-yolo/commit/50a3adc9085a084812aea238f41914f0fc5580a2))

- Write the minimal model-comparison workbook ([#2](https://github.com/sv-vibe/clearml-yolo/pull/2),
  [`59b8623`](https://github.com/sv-vibe/clearml-yolo/commit/59b8623551c6aff3db18d817e41455c9c502db5a))

### Refactoring

- Find both sides of the report with one lookup
  ([`abe9c9e`](https://github.com/sv-vibe/clearml-yolo/commit/abe9c9ebfc77fb8fe867a904e931668ceb875afe))

- Forward each stage's config whole, and name a baseline once per run
  ([`efc0969`](https://github.com/sv-vibe/clearml-yolo/commit/efc0969af355aed675f916f370e3a4ae93b94072))

- Hand each stage the values the run decided
  ([`58688fe`](https://github.com/sv-vibe/clearml-yolo/commit/58688fed5c2d9ba2fc3e3a83ef2628dc3ec06144))

- Lead the headline value names with the direction
  ([#6](https://github.com/sv-vibe/clearml-yolo/pull/6),
  [`24c2fc0`](https://github.com/sv-vibe/clearml-yolo/commit/24c2fc0b1264d4065610692ee423c7774cdc207c))

- Let a stage declare only what it alone decides
  ([`65d0cd0`](https://github.com/sv-vibe/clearml-yolo/commit/65d0cd09c5d0d5b625bea75b8a4fd5ab928de171))

- Let ultralytics do the batching, decoding and path attribution
  ([`9b01961`](https://github.com/sv-vibe/clearml-yolo/commit/9b01961ea4b5c4028e9909c63430698c2f467f0c))

- Name the run layout where training decides it
  ([`86263df`](https://github.com/sv-vibe/clearml-yolo/commit/86263df4f556b1ef2f214bebe198b039ca066b79))

### Testing

- Keep the GPU suite off the real machine
  ([`af46c0a`](https://github.com/sv-vibe/clearml-yolo/commit/af46c0ac28cc0bb5dfe3c697a0754dc587d544cd))

- Keep the mirrored bootstrap case off the p-value floor
  ([#1](https://github.com/sv-vibe/clearml-yolo/pull/1),
  [`50975d4`](https://github.com/sv-vibe/clearml-yolo/commit/50975d4a08f068b9beec13fd1d858717b1eec21d))

- Name the mirrored bootstrap frames by their strength
  ([#1](https://github.com/sv-vibe/clearml-yolo/pull/1),
  [`50975d4`](https://github.com/sv-vibe/clearml-yolo/commit/50975d4a08f068b9beec13fd1d858717b1eec21d))

- Pin each rung of the batch ladder and the resolution it runs at
  ([`bc129ac`](https://github.com/sv-vibe/clearml-yolo/commit/bc129ac7733dbf637879378e6c4c4dbc8b1e2a12))

- Pin the baseline with the report switched off
  ([`0f2f88d`](https://github.com/sv-vibe/clearml-yolo/commit/0f2f88d6748b9e20912b046fcafa09c515c305e3))

- Pin the iou_prior recall-denominator invariant
  ([#4](https://github.com/sv-vibe/clearml-yolo/pull/4),
  [`464c151`](https://github.com/sv-vibe/clearml-yolo/commit/464c15145a75c0031050ff7c70b169e29145f851))

- Pin the run directory the file and the code both name
  ([`2dba746`](https://github.com/sv-vibe/clearml-yolo/commit/2dba7468b40ce99500c1f2b0596e2b03878f7fe9))

- Pin the shared config keys and the batched predictor
  ([`f777657`](https://github.com/sv-vibe/clearml-yolo/commit/f77765749ac93fe4293ab020f54a2b9bb0f90c9b))

- Pin the split, the settling pass, the release and the seizure
  ([`bce4c34`](https://github.com/sv-vibe/clearml-yolo/commit/bce4c340886a3268c3b8af5ab9262a43fae7418d))

- Pin the two gaps the parity check let through
  ([`f2ebc7e`](https://github.com/sv-vibe/clearml-yolo/commit/f2ebc7e23d7002c37fdf4de907f9580347d0d992))
