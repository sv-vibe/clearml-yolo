# Rindas konfigurācija

[English](./configuration.md) · [Русский](./configuration.ru.md) · **Latviešu**

Katrs lietotājs izveido TOML failu. Meklēšanas secība ir `CY_QUEUE_CONFIG` (absolūts ceļš), `$XDG_CONFIG_HOME/clearml-yolo/queue.toml`, tad `$HOME/.config/clearml-yolo/queue.toml`. Pārbaudiet izvēlēto failu un ceļus.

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

Norādiet drukājamu `name`, absolūtu `root` ceļu darbiem un absolūtu `coordination_root` ceļu GPU rezervācijām. GPU nav pieejams, ja aizņemtā atmiņa sasniedz `max_used_memory_gib` (pēc noklusējuma 2,0 GiB). Norādiet galīgu pozitīvu skaitli.

```toml
[queue]
name = "my-queue"
root = "/srv/cy-queue"
coordination_root = "/var/lib/cy-queue"
max_used_memory_gib = 2.0
```

Vienai palaišanai norādiet `--root` pirms apakškomandas. Ja rodas konflikts, noņemiet novecojušo mainīgo `CY_QUEUE_ROOT`.

```bash
cy-queue --root /srv/cy-queue list
```

```text
cy-queue: CY_QUEUE_ROOT conflicts with the selected queue root; remove the legacy variable and configure CY_QUEUE_CONFIG or --root
```

[Resursdatora sagatavošana](setup.lv.md) · [Rinda](README.lv.md)

[CY dokumentācija](../README.lv.md)
