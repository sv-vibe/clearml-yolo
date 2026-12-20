# Queue files

**English** · [Русский](./state.ru.md) · [Latviešu](./state.lv.md)

The queue stores per-host and per-user records under `root`. Public state is separate from the private `snapshot.json` used for execution. GPU reservations and holds live under `coordination_root`.

```text
/srv/cy-queue/                          1777, если каталог создала очередь
├── queue-identity.json                 идентификатор этого каталога очереди
└── hosts/                              0777
    └── <host-id>/                      0777, раздел хоста
        └── actors/                     0777
            └── <uid>/                  0755, записи одного пользователя
                ├── worker.json         пишет worker пользователя, удаляет при остановке
                ├── batches/            0755, записи о поставленных пачках заданий
                ├── events/             0755, перестановки этого пользователя (move)
                └── jobs/               0755
                    └── <job-id>/       0755
                        ├── public.json
                        ├── snapshot.json
                        └── archive.json
```

Read the full job ID from the JSON output. Find its log under `CY_HOME/.cy/queue-logs/<job-id>.log` and progress under `.cy/queue-status/<job-id>.json`.

```bash
cy-queue list --json
tail -f "${CY_HOME:-$PWD}/.cy/queue-logs/${JOB_ID}.log"
```

Delete logs or status files only after completion, cancellation or failure. Keep the queue, coordination and binding directories intact while jobs exist or workers run. Preserve the submission environment and working directory. To hide a finished job use [archive](commands/jobs.md).

[CY documentation](../README.md)
