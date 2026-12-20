# cy-queue worker

**English** · [Русский](./worker.ru.md) · [Latviešu](./worker.lv.md)

Run a worker in a separate terminal or as a service for each user. It starts only that user's jobs. The default `INFO` level reports changes and a heartbeat every minute. Use `DEBUG` to see every poll or `WARNING` to reduce output.

```bash
cy-queue worker
```

```bash
cy-queue worker --log-level DEBUG
```

```bash
cy-queue worker --log-level WARNING
```

```text
cy-queue [--root ROOT] worker [-h] [--log-level {DEBUG,INFO,WARNING,ERROR}]
```

## Stopping and recovery

Press Ctrl+C or send `SIGTERM` to stop taking new jobs. Guardians continue supervising active jobs. Pending jobs wait until the owner restarts the worker. Use [list](list.md) and the [job log](../state.md) to investigate failures. If a guardian disappears, verify GPU processes before [recovery](jobs.md).

[CY documentation](../../README.md)
