# cy-queue config

[English](./config.md) · [Русский](./config.ru.md) · **Latviešu**

Pārbaudiet izvēlēto TOML failu, rindas vietu un GPU koordinācijas mapi. Automatizācijai izmantojiet `--json` un globālo `--root` norādiet pirms `config`.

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

## Izvade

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

Ja faila nav, pirms atkārtotas palaišanas izveidojiet [konfigurāciju](../configuration.lv.md).

```text
cy-queue: Queue configuration is missing: /home/user/.config/clearml-yolo/queue.toml. ...
cy-queue: Invalid queue configuration: expected [queue] with name, root and coordination_root; ...
cy-queue: --root must be an absolute path
cy-queue: Host coordination is already bound to /var/lib/cy-queue, not /var/lib/other; set coordination_root to the bound location
cy-queue: Queue root /srv/cy-queue has mode 0755: only its owner can write to it; every queue user needs it shared, so its owner or an administrator runs: chmod 1777 /srv/cy-queue
```

[CY dokumentācija](../../README.lv.md)
