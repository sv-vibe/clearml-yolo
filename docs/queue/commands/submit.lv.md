# cy-queue submit

[English](./submit.md) · [Русский](./submit.ru.md) · **Latviešu**

Izvēlieties vienu GPU pieprasījumu. Ar `--gpus` norādiet skaitu vai ar `--devices` norādiet indeksus `CUDA_VISIBLE_DEVICES` secībā. Noklusējuma komanda ir `pipeline`. Tikai apmācībai lietojiet `--command train`, bet pielāgotam nosaukumam — `--label`.

```bash
cy-queue submit --gpus 1 -- ground_truth=data/ground_truth.csv
```

```bash
cy-queue submit --command train --gpus 2 --label my-run -- ground_truth=data/ground_truth.csv
```

```bash
cy-queue submit --gpus 1 -- -m ground_truth=data/ground_truth.csv ultralytics.epochs=10,20
```

## Argumentu secība

Rindas opcijas lieciet pirms `--`, bet Hydra opcijas aiz tā. Izmantojiet `-m`, lai iesniegtu vienu darbu katrai kombinācijai. Ja pirms `-m` nav atdalītāja, rodas argumentu kļūda.

```text
cy-queue [--root ROOT] submit [-h] [--command {pipeline,train}] (--gpus GPUS | --devices DEVICES) [--label LABEL] [--json] [--] [OVERRIDE ...]
```

```text
$ cy-queue submit --gpus 1 ground_truth=data/ground_truth.csv --label x
cy-queue: After --, use Hydra overrides and optional -m/--config-dir/--config-name
```

```text
$ cy-queue submit --gpus 1 -m ground_truth=data/ground_truth.csv
cy-queue: error: unrecognized arguments: -m
```

## Rezultāts

Pārbaudiet darbu ar [list](list.lv.md). Ja [izpildītājs](worker.lv.md) nav pieejams, palaidiet to. Izejas kods 0 apstiprina iesniegšanu, 1 norāda uz konfigurācijas vai rakstīšanas kļūdu, bet 2 — uz nederīgiem argumentiem.

```text
Submitted Job 17 · my-run
```

```text
1	Job 17 · my-run	uid=1000	pending	request=1	allocation=-	Owner worker unavailable
```

[CY dokumentācija](../../README.lv.md)
