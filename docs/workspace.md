# Workspace

**English** · [Русский](./workspace.ru.md) · [Latviešu](./workspace.lv.md)

Set `CY_HOME` before you start. Relative paths for temporary files resolve against this directory. The tree below shows where to look for output, configuration, cached data and logs.

```text
/workspace/project/                       # CY_HOME
├── runs/                                  # каталоги запусков
│   ├── latest -> my-project/my-run-<task-id>
│   └── my-project/my-run-<task-id>/
├── outputs/<дата>/<время>-<host>-<pid>/   # каталог Hydra для обычного запуска
├── multirun/<дата>/<время>-<host>-<pid>/  # каталог Hydra для sweep
├── .cache/clearml-yolo/                   # кэш весов, исходников и датасетов
├── .config/clearml-yolo/                  # таблицы batch size
└── .tmp/cy-runtime-*/                     # временные файлы и журналы каждого запуска
```

## Write restrictions

After following symlinks, every CY output must stay under `CY_HOME`. Inputs and library caches can be external. For `cy`, keep `dataset_cache_dir` outside `run_dir`. If a path fails validation, change the destination or choose a workspace containing it.

```text
ValueError: Project write destination /elsewhere/x must be contained beneath CY_HOME=/workspace/project; choose a destination inside CY_HOME or select the intended project workspace. External input and library configuration paths remain supported.
```

## Cleanup

Keep `.config/clearml-yolo/` to retain batch measurements. Remove `.cache/clearml-yolo/` only when no jobs are active. CY will download or prepare the files again. Remove `.tmp/cy-runtime-*` after completion if you no longer need its logs. Hydra writes logs and configuration snapshots to `outputs/` and `multirun/`. Removing a run can break `runs/latest` until the next `cy` or `cy-train`.

[CY documentation](README.md)
