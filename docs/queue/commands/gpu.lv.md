# cy-queue gpu

[English](./gpu.md) · [Русский](./gpu.ru.md) · **Latviešu**

Pārbaudiet fizisko GPU indeksus, UUID, aizturēšanu un rezervācijas. Darbības ietekmē visas rindas ar kopīgu resursdatora koordinācijas mapi.

**Brīdinājums.** Komandas `free` un `release` noņem visu lietotāju aizturēšanu un rezervācijas, neapturot procesus. Pirms to lietošanas ar `nvidia-smi` pārbaudiet, vai nav palikuši darba procesi.

```bash
cy-queue gpu list            # номера GPU, удержания и задания, держащие GPU
cy-queue gpu disable 1       # не давать новым заданиям GPU 1
cy-queue gpu enable 1        # снять своё удержание с GPU 1
cy-queue gpu free 1          # снять с GPU 1 резерв и все удержания
```

## gpu list

```text
cy-queue gpu list [-h] [--json]
```

```text
0	holds=-	job=-
1	holds=uid=1000	job=owned by user 1000
```

## gpu disable

Aizturiet GPU, lai tam nepiešķirtu jaunus darbus.

```text
cy-queue gpu disable [-h] [--json] selector
```

```text
GPU 1: own hold added
```

## gpu enable

Noņemiet tikai savu aizturēšanu. Pārējo lietotāju ierobežojumi paliek spēkā.

```text
cy-queue gpu enable [-h] [--json] selector
```

```text
Own GPU hold removed
```

## gpu free

```text
cy-queue gpu free [-h] [--json] selector
cy-queue gpu release [-h] [--json] selector
```

```text
GPU 1: reservations and holds cleared
```

[CY dokumentācija](../../README.lv.md)
