# Maintaining clearml-yolo

How the repository is built, checked and released. What the installed commands do is in `DOCS.md`.

[Current architecture decisions](DECISIONS.md) · [Feature verification plan and implementation evidence](plans/current-state.md)

## Architecture and data flow

- Dependencies point inward. Import contracts classify every package and enumerate cross-adapter exceptions. Every SDK import must have an owner.
- Adapters use application ports and contracts. Keep use-case orchestration outside adapters and SDK imports within their owners.
- Use cases compose inward: `pipeline` above `val` and `report`, above `metrics`, above single-stage commands, above `publication`. Command entrypoints are independent. Evaluation never imports reporting or tracking; FiftyOne publication never imports tracking or model execution.
- Core performs no I/O. Application effects use typed ports in `WorkflowDependencies`.
- `entrypoints.composition` builds one dependency bundle per invocation; use cases never construct or look up adapters. Importing a package has no runtime effect; the `clearml_yolo` root imports nothing. Hydra, hydra-zen, OmegaConf belong to `entrypoints.hydra`.
- Heavy SDK imports are plain function-local imports; computed imports only for DEIM namespace loading (`src/ruff.toml` bans `importlib.import_module` and `builtins.__import__`; bare `__import__` needs review).
- Evaluation adapters use the public digital-metrics preparation, calibration, fixed scoring, row-evidence and comparison interfaces. ClearML and FiftyOne supply selected observations to the evaluation adapter for count and rate summaries, comparison headlines, matrix percentages and ordered PR samples. SDK adapters own view selection, report keys and delivery. The reporting adapter supplies CY display aliases to the digital-metrics renderer before it saves each plot. CY serializes the producer results into its published records and files. FiftyOne passes the ordered selection of class AP observations through the evaluation adapter to the producer for averaging.

## Static analysis

- Review changed diagnostics and exclusion reasons when upgrading Ruff. Keep type-only imports under `TYPE_CHECKING` when their annotations are unevaluated. Pydantic model fields and Hydra structured configurations need their types at runtime.
- A package-wide mypy missing-import exemption also masks missing submodules.
- Vulture's 80% gate and 60% advisory audit do not establish reachability for framework members.
- import-linter checks layers including function-local and type-only imports; standalone pytest module names are listed by hand.

## Dependencies

- timm is pinned exactly (`timm==1.0.31`) and changes only together with a new weight release.
- Changing a dependency floor: test an isolated `lowest-direct` resolution on each supported minor, separate from `uv.lock`.

## Release

- `.github/workflows/release.yml` runs on every push to `master`, which is how a merged PR arrives (not on `pull_request_target`, which GitHub blocks on public repositories unless an Actions policy allows it), ends early when the subject of the tip of `master` starts with `chore(release): ` (the deploy-key push of the release commit starts the workflow again; do not use that prefix in a PR title), and otherwise runs `python -m scripts.release`: `semantic-release version --no-push --no-vcs-release`, build command `python -m scripts.release_metadata` (lock version, project version and generated changelog), validation of one `chore(release): <version>` commit (`scripts/release_lock_guard.py`) and annotated `v<version>` tag, then `git push --atomic --no-follow-tags` over SSH with the deploy key `RELEASE_DEPLOY_KEY`, which the `master` ruleset (pull request required, no force push or deletion) lists as a bypass actor.
- Recovery: inspect `git ls-remote origin refs/heads/master 'refs/tags/v*'`, then `gh run rerun <run-id>` (published releases rerun as no-op). Never overwrite, move or delete tags; investigate conflicting tags.
- Weight releases (only on explicit request): `uv run --frozen --no-sync python scripts/package_weights.py --output ./weight-release --tag weights-YYYY-MM-DD --notices ./weight-notices` (empty output dir; `--max-archive-bytes` default 1,900,000,000) writes `weights-NNN.tar`, `deim-noncommercial-NNN.tar`, `manifest.json`, `SHA256SUMS`. Package under the exact timm that `pyproject.toml` pins; a timm upgrade needs a new weight release and moves both pins in one PR. Publish under a new tag marked Latest, never replace bytes, then update `weights-manifest.json` in a code PR. Notices: every upstream licence, AGPL source directions, DEIMv2 non-commercial restriction, DINOv3 agreements and model card, "Built with DINOv3" in notes.
- `.github/workflows/pypi.yml` runs on a `v*` tag push (the deploy-key push from `scripts.release` starts it) or by hand: `gh workflow run pypi.yml --ref master -f tag=vX.Y.Z`. The build job refuses a tag that is not `chore(release): <version>` on `master`, builds the sdist and wheel once, runs `twine check --strict` and `scripts/check_wheel.sh` (fresh PyPI resolution with CPU torch on Python 3.12 and 3.13, metadata checks, `scripts/paired_metadata.py`, command helps). The upload job runs no repository code and holds only `id-token: write` in the `pypi` environment; PyPI Trusted Publishing pins the file name `pypi.yml`, the environment `pypi` and the repository, so rename none of them without changing the publisher first.
- PyPI never accepts different bytes under an uploaded file name: yank a bad upload and fix it in the next release. Retry a failed upload with "re-run failed jobs" while the 7-day artifact exists; after fixing `pypi.yml` itself, dispatch it from `master` for the tag. If a check fails at the tagged commit, that version stays off PyPI.
- Run `task paired-check` locally before a release (next item).
- `task paired-check` builds a wheel, installs it into a fresh locked environment, checks dependency, console-script and bundled-documentation ownership and starts both worker modules outside the checkout.

## Live test environment

- `tests/integration/lifecycle.py` creates a namespace `cy-it-<6 hex>` on the `docker-desktop` Kubernetes context with ClearML and FiftyOne via loopback port-forwards (no web UI, no Agent). `infra-check` exits 0 available, 3 unavailable, 1 error. Ownership record: `tests/integration/.run-tag`; `INTEGRATION_KEEP_DATA=1` keeps it (48-hour lifetime).
- Severstal suite: `--run-severstal-gpu`, `--severstal-dataset` (from `scripts/severstal.py`, seed-0 160/40/40 subset), `--severstal-artifacts`, `--severstal-clearml-project`, `--severstal-tags`, `--severstal-device`, `--severstal-free-vram-mib`, `--severstal-timeout` (1800 s). Each scenario trains two FP32 epochs with the largest valid batch (cap 160) and checks execution, reload, predictions and ClearML records, not accuracy.
- Not automated, check by hand when affected: native CPU/GPU and queued runs, publication readback with forced downloads, `cy-batch-estimate --imgsz 640 --models <model> --devices <index> --search-limit 3` with an isolated `CY_HOME`, chart HTML, FiftyOne App views, detector-family and export matrices.
