# cy-queue list / cy-queue tui

**English** · [Русский](./list.ru.md) · [Latviešu](./list.lv.md)

Use `list` for a snapshot, `--all` to include archived jobs, `--archived` for archived jobs only and `--json` for scripts. Open `tui` for automatic updates. Press `q` to exit without interrupting jobs.

```bash
cy-queue list
```

```bash
cy-queue list --all --json
```

```bash
cy-queue tui
```

## Job states

`pending` jobs need an active owner [worker](worker.md) and enough free GPUs. `starting` reserves devices and `running` means the process is active. Wait for `cancelling` to reach `cancelled`. Check logs for `failed` and results for `completed`. For `recovery_required`, inspect processes before [recovery](jobs.md).

```text
cy-queue [--root ROOT] list [-h] [--host HOST] [--json] [--archived | --all]
```

```text
my-queue | gpu-host | revision 4 | archived 1 | warnings 0
```

```text
1	Job 2 · my-run	uid=1000	pending	request=3	allocation=-	Owner worker unavailable
```

## cy-queue tui

```text
cy-queue [--root ROOT] tui [-h]
```

[CY documentation](../../README.md)
