# JSON izvade

[English](./json.md) · [Русский](./json.ru.md) · **Latviešu**

Apakškomandai norādiet `--json`. Pirms standarta izvades apstrādes pārbaudiet izejas kodu. Diagnostika nonāk stderr. Ja versija ir novecojusi, pirms pārvietošanas atkārtošanas atsvaidziniet rindu.

  ```text
  cy-queue: Stale queue revision; refresh before reordering
  ```

## Konfigurācija

```json
{"name": "my-queue", "root": "/srv/cy-queue", "coordination_root": "/var/lib/cy-queue", "config_path": "/home/user/.config/clearml-yolo/queue.toml", "root_source": "config", "max_used_memory_gib": 2.0, "binding_root": "/tmp/clearml-yolo-queue", "host_binding": "bound"}
```

`name`, `root`, `coordination_root`, `config_path`, `root_source`, `max_used_memory_gib`, `binding_root`, `host_binding`

## Darba ieraksts

Komanda `submit --json` atgriež šo ierakstu sarakstu, vienu katram darbam.

```json
{"protocol": 1, "id": "<job-id>", "reference": "job-17", "display_name": "Job 17 \u00b7 my-run", "owner_uid": 1000, "host_id": "<host-id>", "boot_id": "<boot-id>", "command": "pipeline", "label": "my-run", "request": {"gpus": 1, "devices": null}, "submitted_at": 1795257549.27, "submission_sequence": 17, "updated_at": 0, "state": "pending", "revision": 0, "devices": [], "error": null, "waiting_reason": null, "progress": null, "clearml_url": null}
```

`protocol`, `id`, `reference`, `display_name`, `owner_uid`, `host_id`, `boot_id`, `command`, `label`, `request`, `submitted_at`, `submission_sequence`, `updated_at`, `state`, `revision`, `devices`, `error`, `waiting_reason`, `progress`, `clearml_url`

## Rindas skats

```json
{"protocol": 1, "host_id": "<host-id>", "revision": 2, "jobs": [{"protocol": 1, "id": "<job-id>", "reference": "job-17", "state": "pending", "waiting_reason": "Owner worker unavailable", "archived": false}], "archived_count": 0, "warning_count": 0, "refresh_issues": []}
```

`protocol`, `host_id`, `revision`, `jobs`, `archived_count`, `warning_count`, `refresh_issues`

## GPU ieraksti, aizturēšana un atbrīvošana

```json
[{"gpu": "0", "physical_index": 0, "holds": [], "claim": {"job_id": "<job-id>", "owner_uid": 1000, "devices": ["0", "1"]}}, {"gpu": "2", "physical_index": 2, "holds": [], "claim": null}]
```

```json
{"gpu": "0", "owner_uid": 1000, "host_id": "<host-id>", "reason": "Operator disabled GPU", "created_at": 1795257560.97}
```

```json
{"gpu": "1", "actor_uid": 1000, "generation": 1, "created_at": 1795257562.03}
```

[CY dokumentācija](../../README.lv.md)
