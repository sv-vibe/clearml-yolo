# cy-queue list / cy-queue tui

[English](./list.md) · [Русский](./list.ru.md) · **Latviešu**

Komanda `list` parāda pašreizējo stāvokli. Ar `--all` iekļaujiet arhivētos darbus, ar `--archived` atlasiet tikai arhivētos darbus, bet skriptiem izmantojiet `--json`. Automātiskai atjaunināšanai atveriet `tui`. Aizveriet ar `q`, nepārtraucot darbus.

```bash
cy-queue list
```

```bash
cy-queue list --all --json
```

```bash
cy-queue tui
```

## Darbu stāvokļi

Darbiem ar statusu `pending` vajag aktīvu īpašnieka [izpildītāju](worker.lv.md) un pietiekami daudz brīvu GPU. Statusā `starting` rezervē ierīces, bet `running` nozīmē, ka process darbojas. Sagaidiet pāreju no `cancelling` uz `cancelled`. Statusam `failed` pārbaudiet žurnālus, bet `completed` — rezultātus. Statusam `recovery_required` pārbaudiet procesus pirms [atkopšanas](jobs.lv.md).

```text
cy-queue [--root ROOT] list [-h] [--host HOST] [--json] [--archived | --all]
```

```text
my-queue | gpu-host | revision 4 | archived 1 | warnings 0
```

```text
1	Job 2 · my-run	uid=1000	pending	request=3	allocation=-	Owner worker unavailable
```

## cy-queue tui

```text
cy-queue [--root ROOT] tui [-h]
```

[CY dokumentācija](../../README.lv.md)
