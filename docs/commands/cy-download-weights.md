# cy-download-weights

**English** · [Русский](./cy-download-weights.ru.md) · [Latviešu](./cy-download-weights.lv.md)

Prepare model weights and DEIMv2 source files on the GPU host before training or prediction. The command places files for all supported named models in the caches used by their libraries. This is especially useful when the host has limited internet access.

## Examples

```bash
cy-download-weights
```

Prepare all weights and print a summary.

```bash
export GHR=https://artifactory.example/artifactory/github-files
cy-download-weights
```

Download weight archives from a mirror of the GitHub release.

```bash
CY_WEIGHTS_DOWNLOAD_TIMEOUT=3600 cy-download-weights
```

Allow up to one hour per archive download attempt.

## Syntax and arguments

```text
cy-download-weights [-h]
```

The asset list follows `cy-batch-estimate --list` except for `deimv2/l`, `deimv2/x` and `dfine/*`. CY downloads D-FINE files when a run first needs them. CY also prepares DEIMv2 sources. It converts a relative Ultralytics `weights_dir` setting to an absolute path and reuses verified cache files.

## Output

For missing assets CY tries `GHR` first if configured, then GitHub. Each address gets two attempts, each limited to `CY_WEIGHTS_DOWNLOAD_TIMEOUT` seconds (default 1800). Archives stay in `CY_HOME/.cache/clearml-yolo/weight-bundles/`. CY checks archive and member sizes and SHA-256 digests before installation.

```text
Cache destination: <cache directory>
Prepared: <file path>
Failed: <model>: <reason>
Prepared <N> assets; <M> failures.
```

## Common errors

If any asset fails (exit code `1`), check mirror roots, access to the pinned release and the required `timm` version. For slow connections increase the timeout to a positive finite value. Do not bypass integrity checks.

```text
If Artifactory is required, configure its repository roots and retry:
  # Files remote of https://github.com (release archives):
  export GHR=https://artifactory.example/artifactory/github-files
Use per-host ~/.netrc credentials for GHR HTTP requests.
GH (VCS) and HF_ENDPOINT apply only to standalone source/Hub resolution; they are not needed for bulk weights.
Bulk preparation uses valid native caches or this project's pinned release only.
GHR preserves owner/repo/releases/download/tag/file.
For slow archive transfers, set CY_WEIGHTS_DOWNLOAD_TIMEOUT=3600 (positive finite seconds; default 1800 per attempt).
Keep TLS verification enabled; configure SSL_CERT_FILE for a private CA.
Retry: cy-download-weights
Details: /workspace/project/.venv/lib/python3.12/site-packages/clearml_yolo/_documentation/docs/commands/cy-download-weights.md
```

## See also

[Manual index](../README.md) · [Configuration](../configuration/README.md) · [Workspace](../workspace.md) · [Glossary](../../GLOSSARY.md)
