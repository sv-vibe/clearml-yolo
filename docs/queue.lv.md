# Rinda

[English](./queue.md) · [Русский](./queue.ru.md) · **Latviešu**

Tiešās CY komandas uzreiz izmanto konfigurācijā norādītās ierīces. Lai ieplānotu darbus, izmantojiet [cy-queue](queue/README.lv.md). Pirms atkārtotas palaišanas no komandrindas, YAML un noklusējuma iestatījumiem noņemiet `queue`, `autogpu`, `auto_gpu` un `hydra/launcher=cy_queue`.

```text
ValueError: Legacy queue/autogpu controls are removed from direct cy commands. Remove these settings from CLI overrides and saved YAML. Use cy-queue submit for scheduled execution; direct commands preserve native devices.
```

Hydra parametru kombinācijas (`-m`) izpilda secīgi ar `BasicSweeper` un `BasicLauncher`. Citi palaidēji vai kombināciju ģeneratori izraisa šo kļūdu.

```text
cy supports sequential BasicSweeper/BasicLauncher sweeps; use cy-queue for concurrent execution
```

Palaižot klonētu uzdevumu, ClearML aģents nolasa konfigurāciju no uzdevuma objekta `run`. Integrācijai ar plānotāju izmantojiet `clearml_yolo.scheduling.composition.compose_launches(command, arguments, project_root=...)`, `bind_devices` un `worker_module`.

[CY dokumentācija](README.lv.md)
