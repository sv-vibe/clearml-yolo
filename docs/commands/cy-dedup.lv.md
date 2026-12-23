# cy-dedup

[English](./cy-dedup.md) · [Русский](./cy-dedup.ru.md) · **Latviešu**

Atbrīvojiet vietu diskā, ja vairākās kešatmiņā saglabātās datu kopās ir attēli ar vienādu faila nosaukumu un identisku saturu. Komanda aizstāj dublikātus ar kopijām, kas koplieto diska blokus (reflink). Tā darbojas lokāli bez ClearML un FiftyOne. Vispirms izmantojiet `--dry-run`, lai saskaitītu dublikātus, nemainot failus.

> Pirms komandas palaišanas apturiet visus procesus, kas izmanto kešatmiņu. Līdz komandas darbības beigām citi procesi tajā nedrīkst rakstīt.

## Piemēri

```bash
cy-dedup --dry-run
```

Saskaitiet attēlu dublikātus direktorijā `CY_HOME/.cache`, nemainot failus.

```bash
cy-dedup
```

Aizstājiet dublikātus direktorijā `CY_HOME/.cache` ar reflink kopijām.

```bash
cy-dedup .cache/clearml-yolo/datasets
```

Apstrādājiet tikai sagatavotās datu kopas. Relatīvo ceļu sākumpunkts ir pašreizējā direktorija. Ja `dataset_cache_dir` norāda uz citu direktoriju, nododiet tās ceļu komandai. Pēc noklusējuma komanda pārbauda tikai `CY_HOME/.cache`.

## Sintakse un argumenti

```text
cy-dedup [-h] [--dry-run] [directory]
```

Izvēlieties esošu direktoriju zem `CY_HOME`. Ja `CY_HOME` nav iestatīts, noklusējums ir pašreizējās direktorijas `.cache`. Sākuma direktorija nedrīkst būt simboliska saite. Rekursīvā pārbaude izlaiž simboliskās saites.

## Darbības princips

Jāsakrīt nosaukumam (arī burtu reģistram), lielumam, SHA-256 kontrolsummai un katram baitam. CY izlaiž failus ar cietajām saitēm un pārus dažādās failu sistēmās. Komanda pārbauda pagaidu kopiju, saglabā īpašnieku, atļaujas, paplašinātos atribūtus un izmaiņu laiku, pēc tam atomāri aizstāj dublikātu. Ja fails mainās, aizstāšanu pārtrauc.

## Rezultāts

```text
scanned=5 duplicates=2 reflinked=0 skipped=2 failures=0
```

Linux failu sistēmai jāatbalsta `FICLONE`. Neatbalstītos pārus ieskaita `skipped`. Izmēģinājuma režīms nepārbauda reflink atbalstu. `cy-dedup` neizmanto parastas kopijas vai cietās saites kā aizstājējus.

```text
Skipped unsupported reflink /workspace/project/.cache/b/img.jpg: [Errno 95] filesystem does not support FICLONE
Skipped existing hardlink: /workspace/project/.cache/x/img.jpg
Skipped cross-device duplicate: <path>
Failed /workspace/project/.cache/y/img.jpg: [Errno 13] Permission denied: '/workspace/project/.cache/y/img.jpg'
```

## Biežākās kļūdas

Ja `failures=0`, darbība ir sekmīga arī ar izlaistiem failiem. Kods `1` norāda uz kļūdām pārbaudes laikā. Kods `2` nozīmē, ka pārbaude nesākās. Pārbaudiet direktoriju un tās atrašanās vietu.

```text
cy-dedup: error: [Errno 2] No such file or directory: '/workspace/project/.cache'
```

```text
cy-dedup: error: [Errno 20] expected a directory: '.cache/note.txt'
```

```text
cy-dedup: error: Directory must not be a symlink: lnk
```

```text
cy-dedup: error: Project write destination ../.. must be contained beneath CY_HOME=/workspace/project; choose a destination inside CY_HOME or select the intended project workspace. External input and library configuration paths remain supported.
```

## Skatiet arī

[Satura rādītājs](../README.lv.md) · [Konfigurācija](../configuration/README.lv.md) · [Darbvieta](../workspace.lv.md) · [Vārdnīca](../../GLOSSARY.lv.md)
