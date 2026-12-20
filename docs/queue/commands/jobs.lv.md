# cy-queue move, cancel, recover, archive, restore

[English](./jobs.md) · [Русский](./jobs.ru.md) · **Latviešu**

Izmantojiet darba atsauci un versiju no [list](list.lv.md). Varat mainīt gaidošo darbu secību. Tikai īpašnieki var atcelt, atkopt, arhivēt vai atjaunot savus darbus.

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

Pēc katras izmaiņas atsvaidziniet versiju.

```text
cy-queue move [-h] --revision REVISION [--json] JOB {up,down,top,bottom,before,after} [relative_job_id]
```

```text
my-queue | gpu-host | revision 43 | archived 0 | warnings 0
1	Job 17 · my-run	uid=1000	pending	request=1	allocation=-	Owner worker unavailable
2	Job 12 · my-run	uid=1000	pending	request=1	allocation=-	Owner worker unavailable
```

## cancel

Sagaidiet atcelšanas beigas. Ja procesu stāvoklis nav zināms, pārbaudiet, vai redzams `recovery_required`.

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

Vispirms pārbaudiet atlikušos procesus ar `nvidia-smi`. Atkopšana atzīmē darbu kā atceltu. Lai mēģinātu vēlreiz, iesniedziet jaunu darbu.

```text
cy-queue recover [-h] [--json] JOB
```

```text
Job 17 · my-run: cancelled
```

## archive

Paslēpiet pabeigtos, neveiksmīgos vai atceltos darbus noklusējuma sarakstā.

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

[CY dokumentācija](../../README.lv.md)
