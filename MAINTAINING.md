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

## Local checks

Install the three Git hooks with `uv run --locked prek install --hook-type pre-commit --hook-type commit-msg --hook-type pre-push`. Pre-commit uses testmon on source and configuration changes. Pre-push runs the unit suite with the coverage floor and checks that the tested working tree matches the commit. The deploy-key release workflow invokes Python Semantic Release directly and stages the root lock version in the release commit.

### Checking a shared library change

Run the locked suite first. To compare proposed sibling checkouts against the
same consumer fixtures, use the following command from the CY root. It fails
on missing sources before Python can fall back to an installed release.

```bash
(
  set -eu
  root="$(cd .. && pwd)"
  test -f "$root/digital-metrics/src/digital_metrics/__init__.py"
  test -f "$root/detection-dataset-contract/src/detection_dataset_contract/__init__.py"
  test -f "$root/report-generator/report_generator/__init__.py"
  export PYTHONPATH="$root/digital-metrics/src:$root/detection-dataset-contract/src:$root/report-generator"
  uv run --frozen --no-sync python -m pytest -q tests/test_dataset_records.py \
    tests/test_scoring_evidence.py tests/test_shared_extraction_compatibility.py \
    tests/test_result_export.py tests/test_report_business_layout.py
)
```

For a paired run that also exercises Python subprocesses, use the contract checkout's `../detection-dataset-contract/scripts/paired python -m pytest -q --ignore=tests/integration` from the CY root. It selects the development contract and digital-metrics in a temporary environment over the synced checkout.

Record the three source revisions with the result. A passing source comparison
does not verify a published wheel. Keep the release pins until the wheel passes
the same tests. For an API retirement, identify callers and the supported
replacement, publish a migration example and remove the old name in a breaking
release. Keep persisted data readable unless a migration has been verified.

## Static analysis

- Review changed diagnostics and exclusion reasons when upgrading Ruff. Keep type-only imports under `TYPE_CHECKING` when their annotations are unevaluated. Pydantic model fields and Hydra structured configurations need their types at runtime.
- A package-wide mypy missing-import exemption also masks missing submodules.
- Vulture's 80% gate and 60% advisory audit do not establish reachability for framework members.
- import-linter checks layers including function-local and type-only imports; the architecture tests discover standalone test modules directly from the test tree. Static queue layers are enforced by import-linter. The scheduler architecture test checks literal dynamic imports and subprocess targets.

Hydra declarations supply defaults for composition. The configuration tests exercise public overrides, generated targets and utility option parsing. Argparse options retain their flags, converters, defaults and English help for the installed CLIs. Public Pydantic field descriptions, examples and source/classification information are emitted by the JSON Schema API.

## Dependencies

- timm is pinned exactly (`timm==1.0.31`) and changes only together with a new weight release.
- Changing a dependency floor: test an isolated `lowest-direct` resolution on each supported minor, separate from `uv.lock`.

## Release

- A push to master runs Python Semantic Release directly with `semantic-release version --no-vcs-release`. The build command synchronizes the root project version in `uv.lock` and refuses a version that is not higher than the one recorded there; the release commit and annotated tag are pushed using the configured deploy key. A release commit restarts the workflow, which recognizes its subject and stops. A commit without a version bump leaves the tip unchanged.
- Recovery: inspect `git ls-remote origin refs/heads/master 'refs/tags/v*'`, then `gh run rerun <run-id>` (published releases rerun as no-op). Never overwrite, move or delete tags; investigate conflicting tags.
- Weight releases (only on explicit request): `uv run --frozen --no-sync python scripts/package_weights.py --output ./weight-release --tag weights-YYYY-MM-DD --notices ./weight-notices` (empty output dir; `--max-archive-bytes` default 1,900,000,000) writes `weights-NNN.tar`, `deim-noncommercial-NNN.tar`, `manifest.json`, `SHA256SUMS`. Package under the exact timm that `pyproject.toml` pins; a timm upgrade needs a new weight release and moves both pins in one PR. Publish under a new tag marked Latest, never replace bytes, then update `weights-manifest.json` in a code PR. Notices: every upstream licence, AGPL source directions, DEIMv2 non-commercial restriction, DINOv3 agreements and model card, "Built with DINOv3" in notes.
- `.github/workflows/pypi.yml` runs on a `v*` tag push (the deploy-key tag push from Python Semantic Release starts it) or by hand: `gh workflow run pypi.yml --ref master -f tag=vX.Y.Z`. The build job refuses a tag that is not `chore(release): <version>` on `master`, builds the sdist and wheel once, runs `twine check --strict` and `scripts/check_wheel.sh` (fresh PyPI resolution with CPU torch on Python 3.12 and 3.13, metadata checks, `scripts/paired_metadata.py`, command helps). The upload job runs no repository code and holds only `id-token: write` in the `pypi` environment; PyPI Trusted Publishing pins the file name `pypi.yml`, the environment `pypi` and the repository, so rename none of them without changing the publisher first.
- PyPI never accepts different bytes under an uploaded file name: yank a bad upload and fix it in the next release. Retry a failed upload with "re-run failed jobs" while the 7-day artifact exists; after fixing `pypi.yml` itself, dispatch it from `master` for the tag. If a check fails at the tagged commit, that version stays off PyPI.

## Live test environment

- `tests/integration/lifecycle.py` creates a namespace `cy-it-<6 hex>` on the `docker-desktop` Kubernetes context with ClearML and FiftyOne via loopback port-forwards (no web UI, no Agent). `infra-check` exits 0 available, 3 unavailable, 1 error. Ownership record: `tests/integration/.run-tag`; `INTEGRATION_KEEP_DATA=1` keeps it (48-hour lifetime).
- Severstal suite: `--run-severstal-gpu`, `--severstal-dataset` (from `scripts/severstal.py`, seed-0 160/40/40 subset), `--severstal-artifacts`, `--severstal-clearml-project`, `--severstal-tags`, `--severstal-device`, `--severstal-free-vram-mib`, `--severstal-timeout` (1800 s). Each scenario trains two FP32 epochs with the largest valid batch (cap 160) and checks execution, reload, predictions and ClearML records, not accuracy.
- Not automated, check by hand when affected: native CPU/GPU and queued runs, publication acknowledgement and validation on consumer download, `cy-batch-estimate --imgsz 640 --models <model> --devices <index> --search-limit 3` with an isolated `CY_HOME`, chart HTML, FiftyOne App views, detector-family and export matrices.
