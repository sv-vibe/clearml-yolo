# Working on clearml-yolo

## Start and deliver

- Fetch remote refs. Report worktree, branch and relation to local and remote default branches. Inspect working and staged changes. Preserve local overrides. Stage task-owned hunks and inspect the staged diff.
- Search open and closed GitHub issues in `sv-vibe/clearml-yolo` before filing one. Each change has an issue, a task branch on the existing SSH remote and a PR. Use one open stage label. Start current work in `stage: In Progress`, then move it to `stage: In Review`.
- For triage use `stage: Triage`, for missing information `stage: Backlog`, for agent-ready work `stage: Todo`, and for human implementation `stage: Triage` plus `ready-for-human`. Remove that extra label when the role changes. Use `bug` or `enhancement` for category. Explain a wontfix decision, apply `wontfix` and close as not planned. For duplicates, link the canonical issue and close as not planned. Imported SIP identifiers support historical search.
- Record dependencies as GitHub blocked-by relations or qualified issue URLs. Verify a prerequisite on its base branch before starting dependent work. Replan if the prerequisite was canceled.
- Split large changes among independent agents with explicit write ownership and acceptance evidence. Delegates work directly. Record checks, SHAs, environment and outstanding gaps in the issue and PR. Split automated formatting from logic. Conventional local commits need no approval.
- Target `master` or the parent task branch for a stack. Link each included issue in the PR body (`Closes #123` for completed work). Force-with-lease applies only to task-owned branches. Humans squash-merge bottom-up after verification and review. Never push to or merge into `master`. Honor explicit no-push or no-commit limits.
- Behavior, interface, dependency, security and operational-policy changes need fresh independent review after verification. Small wording edits may be self-reviewed. Close as completed after merge with acceptance criteria met.

## Documentation

Give each fact one owner per audience. Maintain the user manual for practicing CV engineers in English (default), Russian (.ru.md) and Latvian (.lv.md). Link each page to both translations and keep navigation in the selected language. Keep established CV terminology, exact CLI keys, runnable examples and CY-specific consequences. Write agent guidance, contracts, and decision rationale in English.

`DOCS.md` states what installed commands do and ships in the wheel with the manual, `README.md`, `GLOSSARY.md`, `DECISIONS.md`, `CHANGELOG.md` and `examples/`. Repository process belongs in `MAINTAINING.md`, which is not shipped. Links in shipped files stay inside the shipped set.

Keep each manual’s page structure, examples and cross-links when correcting it. Check linked pages and glossary anchors after renames. In English maintainer documentation, put navigation and literal URLs in README indexes and use configured variables for endpoints elsewhere. Update the affected contract, user-facing topic and decision rationale when their content changes. Index new or moved topics and check installed command names and CLI-emitted help paths. Record unrelated discrepancies in the issue. Machine-specific settings belong in local configuration. Keep release history generated and operational evidence dated.

## Environment

Every dependency resolves from PyPI. The distribution is `cy-training-pipelines`; import packages stay `clearml_yolo` and `cy_queue`. Unset inherited `UV_PROJECT_ENVIRONMENT`.

```bash
uv sync --locked --dev
uv run --locked cy --help
```

Preserve ignored `uv.toml`. Distribution metadata sets minimum PyPI versions for metrics, reporting and the dataset contract. Change those requirements only on explicit user intent. Adapt CY or report upstream issues. Use `uv add` or `uv remove` and commit manifest and lock together. Never commit local uv sources or run a blanket lock upgrade. For ad hoc commands use `uv run --frozen --no-sync`. Build temporary CY wheels only for installed-product verification or migration rehearsals.

## Verification

Install the repository hooks with `uv run --locked prek install --hook-type pre-commit --hook-type commit-msg --hook-type pre-push`. The pre-commit hooks stage safe fixes, lint, type-check, enforce architecture and run affected unit tests through testmon. Changes to package data, fixtures, example inputs or dependency and test configuration run the whole unit suite and refresh testmon history. The commit-msg hook validates Conventional Commit subjects. Run `uv run --locked prek run --stage pre-push --all-files` on a clean committed branch for the full unit suite, coverage floor and read-only checks. Run `uv run --locked prek run deptry --stage manual --all-files` to audit dependency declarations.

Infrastructure and integration operations use the existing Taskfile commands. Report the checks exercised and outstanding external verification.

## Live environments

Pass ClearML project names and tags explicitly. Keep harness-specific settings out of application config. Use session credentials from `infra-env` without printing them. Tag ClearML projects and resources with `INTEGRATION_RUN_TAG`. Preserve shared services, data and SDK settings. Shared resources require ownership evidence and authorization. Only the creator may remove its namespace using the recorded run tag. For retained environments run `task infra-down ENV=<id>` within 48 hours. Preview with `python -m tests.integration.lifecycle stop --dry-run`. Record live, native, upload, Agent, multi-user and pairing outcomes only for the environment actually exercised.

## Implementation constraints

- Keep imports inward from entrypoints through adapters and application to core. Scope SDKs to their adapters. Core is pure. Inject effects through typed ports in `WorkflowDependencies`. Package imports have no runtime effect. CY never imports the queue package, Textual or NVML.
- Treat public command and Python interfaces, serialized formats and scientific values as compatibility boundaries. Preserve unavailable metrics as NA. Use explicit types. Limit dynamic access and casts to justified external boundaries. Pydantic and Hydra inspect annotations at runtime. Keep Python 3.12.13 compatibility.
- Use Pydantic for config and records, Pandera for frames, pathlib for paths and Loguru through the observability adapter. Catch specific failures where recovery is possible and preserve causes. Keep strict mypy and Ruff checks enabled. Document any narrow suppression. Verify consumers before deleting validators, SDK attributes or serialized fields.
- Give each experiment one task and one upload owner. Confirm Output Model upload and metadata, validate bytes on retrieval and preserve uncertainty on failed confirmation. Treat frozen run settings as replay inputs and provenance as evidence. Keep credentials out of published settings and status.
- Confine project writes to `CY_HOME`. Preserve user and library environment selectors. Clean up proven descendants by PID and start time. Fit thresholds on validation data only. Propagate training failures with the requested batch, precision, compiler and initialization. Never resume, substitute weights or nonfinite values, weaken integrity or TLS checks, rewrite input sidecars or install packages at runtime.

## Release

The PR title becomes the squash header. The parser also reads headers in the body. Use `feat`, `fix`, `perf` or a breaking header for a version bump. Other supported types are `build`, `chore`, `ci`, `docs`, `refactor`, `style` and `test`. After merge, record the release run, source and final SHAs, version or no-version outcome, and tag on the issue. Preserve branch protections and existing tags. Changes to required signatures, linear history or required status checks must account for the deploy-key release job before enforcement. Code releases are commits and annotated version tags. Publish weight releases only on explicit request.
