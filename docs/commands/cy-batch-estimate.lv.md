# cy-batch-estimate

[English](./cy-batch-estimate.md) · [Русский](./cy-batch-estimate.ru.md) · **Latviešu**

Nosakiet lielāko apmācības paketes lielumu, kas ietilpst viena GPU atmiņā. Veiciet mērījumus apmācības datorā katram modelim un attēla izmēram. Ja paketes lielums ir `null`, apmācības laikā to nolasa no [pakešu lielumu tabulas](../formats/batch-table.lv.md). Ar `--list` var apskatīt tabulā iekļautās kombinācijas arī datorā bez GPU.

[MMDetection iestatījumu kopas](../configuration/mmdet.lv.md) netiek mērītas.

## Piemēri

```bash
cy-batch-estimate --list
```

Pārbaudiet, kuriem modeļiem tabulā jau ir ieraksti.

```bash
cy-batch-estimate --imgsz 640 --models yolo11n,rfdetr/small
```

Atkārtojiet mērījumus abiem modeļiem ar attēla izmēru 640 visos pieejamajos GPU.

```bash
cy-batch-estimate --imgsz 640 --devices 0,1 --gpu-counts 1,2
```

Aizpildiet trūkstošos ierakstus visiem modeļiem GPU 0 un 1 un iegūstiet ieteikumus vienam un diviem GPU.

## Sintakse un argumenti

```text
cy-batch-estimate [-h] [--list] [--imgsz IMGSZ] [--objects-per-image OBJECTS_PER_IMAGE]
                  [--models MODELS] [--devices DEVICES] [--gpu-counts GPU_COUNTS]
                  [--jobs JOBS] [--force] [--refresh] [--memory-budget MEMORY_BUDGET]
                  [--search-limit SEARCH_LIMIT] [--trial-timeout TRIAL_TIMEOUT]
```

Izmantojiet `--list` bez citiem parametriem. Mērījumiem norādiet `--imgsz` un pēc vajadzības ar komatiem atdalītus sarakstus `--models`, `--devices` un `--gpu-counts`. Katrs mēģinājums izmanto vienu GPU. Ar `--jobs` ierobežojiet paralēlo mēģinājumu skaitu līdz izvēlēto GPU skaitam. Ar `--refresh` ignorējiet iepriekšējos rezultātus.

## Darbības princips

Izmantojiet brīvus GPU ar visas ierīces telemetriju. Izmantojiet `--force` tikai tad, ja pieļaujat citu procesu ietekmi. CY šos mērījumus atzīmē ar `forced/background-sensitive`. Telemetrija joprojām ir obligāta.

Apmācības mēģinājumiem izmanto sintētiskus attēlus ar `--objects-per-image` objektiem (300). Viena mēģinājuma ilgumu ierobežo `--trial-timeout` sekundes (300), maksimālo paketes lielumu nosaka `--search-limit` (1024). Izvēlieties `--memory-budget` virs 0 un ne vairāk kā 1 (noklusējums 0,9). CY palielina paketi, pēc robežas sasniegšanas sašaurina meklēšanas intervālu un pārbauda rezultātu jaunā procesā.

## Rezultāts

Failus `batch-sizes.yaml` un `batch-estimates.json` meklējiet direktorijā `CY_HOME/.config/clearml-yolo/`. Pirms vērtību labošanas pārbaudiet [tabulas formātu](../formats/batch-table.lv.md).

```text
Editable table coverage across recorded GPUs and image sizes; no CUDA required.
MODEL	STATUS	REASON	CONTEXT
ultralytics/yolo11n	not_attempted	No table entry or known capacity failure	imgsz=unknown
rfdetr/small	not_attempted	No table entry or known capacity failure	imgsz=unknown
Summary: selected=2	covered=0	missing=2	imgsz=unknown
Results: /workspace/project/.config/clearml-yolo/batch-sizes.yaml
```

```text
ultralytics/yolo11n	gpus=2	global_batch=128	per_gpu_batch=64	table	digest=<hash>	sources=<GPU>: 64 (measured)
Results: /workspace/project/.config/clearml-yolo/batch-sizes.yaml; evidence: /workspace/project/.config/clearml-yolo/batch-estimates.json
```

## Biežākās kļūdas

Kods `1` norāda uz neveiksmīgu mēģinājumu vai nepieejamu ieteikumu. Ja kods ir `2`, pārbaudiet argumentus, CUDA ierīču pieejamību, `nvidia-smi`, instalētās Ultralytics versijas iestatījumus un saglabātos tabulas failus. MIG nenodrošina vajadzīgo visas ierīces telemetriju.

```text
cy-batch-estimate: error: --imgsz is required unless --list is used
```

```text
cy-batch-estimate: error: --devices cannot be used with --list
```

```text
cy-batch-estimate: error: Unknown estimator model 'bogus'
cy-batch-estimate: error: Model selection contains duplicate 'ultralytics/yolo11n'
```

```text
cy-batch-estimate: error: argument --devices: Use comma-separated integer values
cy-batch-estimate: error: argument --devices: Values must be unique nonnegative integers
```

```text
cy-batch-estimate: error: argument --memory-budget: must be greater than 0 and at most 1, got 1.5
cy-batch-estimate: error: argument --search-limit: must be greater than 0, got 0
cy-batch-estimate: error: argument --trial-timeout: must be a finite number greater than 0, got 0
```

```text
cy-batch-estimate: error: Batch estimation requires nvidia-smi GPU telemetry
```

```text
cy-batch-estimate: error: No visible CUDA GPUs; batch estimation requires idle GPUs
```

```text
cy-batch-estimate: error: Unclassified Ultralytics parameters: [...]
```

```text
cy-batch-estimate: error: --devices must select GPUs inside the inherited CUDA visibility
cy-batch-estimate: error: --gpu-counts must be between 1 and the selected device count
```

```text
cy-batch-estimate: error: Visible CUDA device lacks whole-GPU telemetry (MIG unsupported)
```

## Skatiet arī

[Satura rādītājs](../README.lv.md) · [Konfigurācija](../configuration/README.lv.md) · [Darbvieta](../workspace.lv.md) · [Vārdnīca](../../GLOSSARY.lv.md)
