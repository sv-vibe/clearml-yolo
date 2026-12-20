# cy-queue documentation

**English** · [Русский](./README.ru.md) · [Latviešu](./README.lv.md)

The queue starts `cy` and `cy-train` jobs when the requested GPUs become available on the host.

Run the worker in a separate terminal so you can submit and list jobs in the first terminal.

```bash
cy-queue config
cy-queue worker  # в отдельном терминале
cy-queue submit --gpus 1 -- ground_truth=data/ground_truth.csv
cy-queue list
```

## Getting started

- [CY documentation](../README.md) — training and evaluation commands, file formats and configuration.
- [Host setup](setup.md) — CY installation, `queue.toml`, directories, multiple users and upgrades.
- [Glossary](GLOSSARY.md) — queue terminology.

## Commands

- [`cy-queue config`](commands/config.md) — print settings and select a queue with the global `--root` option.
- [`cy-queue submit`](commands/submit.md) — queue a CY command or a Hydra sweep.
- [`cy-queue worker`](commands/worker.md) — run your jobs on the host GPUs.
- [`cy-queue list` and `tui`](commands/list.md) — inspect job states and waiting reasons or open the interactive view.
- [`cy-queue move`, `cancel`, `recover`, `archive`, `restore`](commands/jobs.md) — manage submitted jobs.
- [`cy-queue gpu`](commands/gpu.md) — list, hold and free GPUs.

## Reference

- [Configuration](configuration.md) — file lookup, `[queue]` keys, environment variables and configuration errors.
- [On-disk state](state.md) — queue directories, logs, status files and cleanup.
- [JSON output](formats/json.md) — records emitted by each subcommand with `--json`.

## Examples

- [Scenarios](scenarios.md) — first run, parameter sweeps, queue management and failure recovery.
