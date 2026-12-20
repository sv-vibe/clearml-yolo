# cy-queue move, cancel, recover, archive, restore

**English** · [Русский](./jobs.ru.md) · [Latviešu](./jobs.lv.md)

Use the job reference and revision from [list](list.md). You may reorder pending jobs. Only owners can cancel, recover, archive or restore their jobs.

```bash
cy-queue list --json                      # узнать текущую ревизию очереди (поле revision)
cy-queue move job-17 top --revision 42    # поставить job-17 первым среди ожидающих
cy-queue move job-17 after job-12 --revision 43   # поставить job-17 сразу после job-12 (ревизия после предыдущего move)
cy-queue cancel job-17                    # отменить задание
cy-queue recover job-17                   # восстановить задание в recovery_required
cy-queue archive job-15 job-16 job-17     # убрать завершённые задания в архив
cy-queue restore job-17                   # вернуть задание из архива
```

## move

Refresh the revision after every change.

```text
cy-queue move [-h] --revision REVISION [--json] JOB {up,down,top,bottom,before,after} [relative_job_id]
```

```text
my-queue | gpu-host | revision 43 | archived 0 | warnings 0
1	Job 17 · my-run	uid=1000	pending	request=1	allocation=-	Owner worker unavailable
2	Job 12 · my-run	uid=1000	pending	request=1	allocation=-	Owner worker unavailable
```

## cancel

Wait for cancellation to finish. If process state is uncertain, check for `recovery_required`.

```text
cy-queue cancel [-h] [--json] JOB
```

```text
Job 17 · my-run: cancelled
```

```text
Job 17 · my-run: recovery_required
cy-queue: job-17 stays recovery_required; run cy-queue recover job-17 to stop what is left of it
```

## recover

Check remaining processes with `nvidia-smi` first. Recovery marks the job cancelled. Submit a new job to retry.

```text
cy-queue recover [-h] [--json] JOB
```

```text
Job 17 · my-run: cancelled
```

## archive

Hide completed, failed or cancelled jobs from the default list.

```text
cy-queue archive [-h] [--json] JOB [JOB ...]
```

```text
Archived 1 job(s)
my-queue | gpu-host | revision 44 | archived 1 | warnings 0
```

## restore

```text
cy-queue restore [-h] [--json] JOB [JOB ...]
```

[CY documentation](../../README.md)
