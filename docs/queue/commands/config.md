# cy-queue config

**English** · [Русский](./config.ru.md) · [Latviešu](./config.lv.md)

Check the selected TOML file, queue location and GPU coordination root. Use `--json` for automation and place global `--root` before `config`.

```bash
cy-queue config
```

```bash
cy-queue config --json
```

```bash
cy-queue --root /srv/cy-queue config
```

```text
cy-queue [--root ROOT] config [-h] [--json]
```

## Output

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

```text
$ cy-queue --root /srv/cy-queue config
root: /srv/cy-queue
root source: --root
```

For a missing file create the [configuration](../configuration.md) before retrying.

```text
cy-queue: Queue configuration is missing: /home/user/.config/clearml-yolo/queue.toml. ...
cy-queue: Invalid queue configuration: expected [queue] with name, root and coordination_root; ...
cy-queue: --root must be an absolute path
cy-queue: Host coordination is already bound to /var/lib/cy-queue, not /var/lib/other; set coordination_root to the bound location
cy-queue: Queue root /srv/cy-queue has mode 0755: only its owner can write to it; every queue user needs it shared, so its owner or an administrator runs: chmod 1777 /srv/cy-queue
```

[CY documentation](../../README.md)
