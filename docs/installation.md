# Installation and environment

**English** · [Русский](./installation.ru.md) · [Latviešu](./installation.lv.md)

Use Python `>=3.12.13,<3.14` and install the NVIDIA driver separately. The `cy-training-pipelines` package provides all 15 [commands](README.md). For TensorRT builds and verification install `cy-training-pipelines[tensorrt]`.

## Install from PyPI

```bash
uv venv --python 3.12
uv pip install cy-training-pipelines
source .venv/bin/activate
```

## Install from source

Run these commands from the root of your clone and check that the command prints help.

```bash
uv sync --locked
source .venv/bin/activate
```

```bash
.venv/bin/cy-dedup --help
```

Linux process supervision requires `os.pidfd_open`, `signal.pidfd_send_signal` and `os.waitid` with `P_PIDFD`. If you see this error, check the kernel and Python build before retrying.

```text
RuntimeError: Process supervision unavailable in /usr/bin/python3: os.pidfd_open failed ([Errno 38] Function not implemented); native work has not started
```

## Workspace

Set `CY_HOME` or use the current directory. CY creates missing directories. Keep outputs in this [workspace](workspace.md). The Git warning below is informational. Launch from a Git checkout to track experiment configuration.

```bash
export CY_HOME=/workspace/project
cy-train ground_truth=data/ground_truth.csv
```

```text
WARNING | Git working tree could not be verified for launch directory '/workspace/project': Git did not confirm working-tree membership. To version experiment configuration, launch from a Git checkout or deliberately run 'git init' in this directory. Continuing.
```

## Environment variables

Use `CY_RUNTIME_TEMP_ROOT` for temporary files (default `CY_HOME/.tmp`) and `CY_PROGRESS_FILE` for JSON progress. Both must stay under `CY_HOME`. Set `LOGURU_LEVEL=INFO` to reduce output or `TRACE` to investigate stalls. Set `HYDRA_FULL_ERROR=1` for full tracebacks.

## Analytics

CY commands turn off usage analytics and update checks in Ultralytics, ClearML, FiftyOne, Hugging Face Hub, ONNX Runtime and Albumentations. Your ClearML server still receives your tasks, and downloads still work. CY does not change the settings files of these libraries, so running them outside CY follows their own settings. To turn off Ultralytics events there too, run `yolo settings sync=False`.

## Credentials

Configure the ClearML SDK in `

```bash
export CLEARML_API_HOST=https://clearml.example.com
```

## Weight mirrors

Use `GHR` for GitHub release assets, `GH` for DEIMv2 sources and `HF_ENDPOINT` for Hugging Face. Use `

```bash
export GHR=https://artifactory.example/artifactory/github-files
```

[Download weights](commands/cy-download-weights.md) · [First run](scenarios.md)

[CY documentation](README.md)
