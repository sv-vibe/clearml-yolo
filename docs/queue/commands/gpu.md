# cy-queue gpu

**English** · [Русский](./gpu.ru.md) · [Latviešu](./gpu.lv.md)

Inspect physical GPU indices, UUIDs, holds and reservations. These operations affect all queues sharing the host coordination root.

**Warning.** `free` and its alias `release` clear all users' holds and reservations without stopping processes. Verify with `nvidia-smi` that no job processes remain before using either command.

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

Block new assignments by placing your own hold.

```text
cy-queue gpu disable [-h] [--json] selector
```

```text
GPU 1: own hold added
```

## gpu enable

Remove only your own hold. Other holds remain in effect.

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

[CY documentation](../../README.md)
