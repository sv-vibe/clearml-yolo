# Queue configuration

**English** · [Русский](./configuration.ru.md) · [Latviešu](./configuration.lv.md)

Each user creates a TOML file. The lookup order is `CY_QUEUE_CONFIG` (absolute path), `$XDG_CONFIG_HOME/clearml-yolo/queue.toml`, then `$HOME/.config/clearml-yolo/queue.toml`. Verify the selected file and paths.

```bash
cy-queue config
```

```text
name: my-queue
root: /srv/cy-queue
coordination root: /var/lib/cy-queue
config path: /home/user/.config/clearml-yolo/queue.toml
root source: config
max used memory gib: 2.0
binding root: /tmp/clearml-yolo-queue
host binding: bound
```

Set a printable `name`, an absolute `root` for jobs and an absolute `coordination_root` for GPU reservations. A GPU is unavailable when memory usage reaches `max_used_memory_gib` (default 2.0 GiB). Use a finite positive number.

```toml
[queue]
name = "my-queue"
root = "/srv/cy-queue"
coordination_root = "/var/lib/cy-queue"
max_used_memory_gib = 2.0
```

Use `--root` before the subcommand for a single invocation. Unset the obsolete `CY_QUEUE_ROOT` if it conflicts.

```bash
cy-queue --root /srv/cy-queue list
```

```text
cy-queue: CY_QUEUE_ROOT conflicts with the selected queue root; remove the legacy variable and configure CY_QUEUE_CONFIG or --root
```

[Host setup](setup.md) · [Queue](README.md)

[CY documentation](../README.md)
