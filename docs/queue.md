# Queue

**English** · [Русский](./queue.ru.md) · [Latviešu](./queue.lv.md)

Direct CY commands run immediately on the configured devices. Use [cy-queue](queue/README.md) to schedule jobs. Remove `queue`, `autogpu`, `auto_gpu` and `hydra/launcher=cy_queue` from command-line overrides, YAML and defaults before retrying.

```text
ValueError: Legacy queue/autogpu controls are removed from direct cy commands. Remove these settings from CLI overrides and saved YAML. Use cy-queue submit for scheduled execution; direct commands preserve native devices.
```

Hydra sweeps (`-m`) run sequentially with `BasicSweeper` and `BasicLauncher`. Other launchers or sweepers trigger this error.

```text
cy supports sequential BasicSweeper/BasicLauncher sweeps; use cy-queue for concurrent execution
```

A ClearML agent running a cloned task takes its configuration from the task's `run` object. For scheduler integration use `clearml_yolo.scheduling.composition.compose_launches(command, arguments, project_root=...)`, `bind_devices` and `worker_module`.

[CY documentation](README.md)
