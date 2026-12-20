# cy-queue submit

**English** · [Русский](./submit.ru.md) · [Latviešu](./submit.lv.md)

Choose exactly one GPU request. Use `--gpus` for a count or `--devices` for ordered indices within `CUDA_VISIBLE_DEVICES`. The default command is `pipeline`. Select `--command train` for training only and `--label` for a custom display name.

```bash
cy-queue submit --gpus 1 -- ground_truth=data/ground_truth.csv
```

```bash
cy-queue submit --command train --gpus 2 --label my-run -- ground_truth=data/ground_truth.csv
```

```bash
cy-queue submit --gpus 1 -- -m ground_truth=data/ground_truth.csv ultralytics.epochs=10,20
```

## Argument order

Place queue flags before `--` and Hydra options after it. Use `-m` to submit one job per combination. A missing separator before `-m` causes an argument error.

```text
cy-queue [--root ROOT] submit [-h] [--command {pipeline,train}] (--gpus GPUS | --devices DEVICES) [--label LABEL] [--json] [--] [OVERRIDE ...]
```

```text
$ cy-queue submit --gpus 1 ground_truth=data/ground_truth.csv --label x
cy-queue: After --, use Hydra overrides and optional -m/--config-dir/--config-name
```

```text
$ cy-queue submit --gpus 1 -m ground_truth=data/ground_truth.csv
cy-queue: error: unrecognized arguments: -m
```

## Result

Check the job with [list](list.md). Start your [worker](worker.md) if unavailable. Exit code 0 confirms submission, 1 signals a configuration or write error and 2 signals invalid arguments.

```text
Submitted Job 17 · my-run
```

```text
1	Job 17 · my-run	uid=1000	pending	request=1	allocation=-	Owner worker unavailable
```

[CY documentation](../../README.md)
