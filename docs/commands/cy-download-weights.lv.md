# cy-download-weights

[English](./cy-download-weights.md) · [Русский](./cy-download-weights.ru.md) · **Latviešu**

Pirms apmācības vai prognozēšanas sagatavojiet modeļu svarus un DEIMv2 pirmkodu datorā ar GPU. Komanda ievieto visu atbalstīto nosaukto modeļu failus attiecīgo bibliotēku kešatmiņā. Tas ir īpaši noderīgi, ja datoram ir ierobežota piekļuve internetam.

## Piemēri

```bash
cy-download-weights
```

Sagatavojiet visus svarus un izvadiet kopsavilkumu.

```bash
export GHR=https://artifactory.example/artifactory/github-files
cy-download-weights
```

Lejupielādējiet svaru arhīvus no GitHub laidiena spoguļservera.

```bash
CY_WEIGHTS_DOWNLOAD_TIMEOUT=3600 cy-download-weights
```

Atvēliet katram arhīva lejupielādes mēģinājumam līdz vienai stundai.

## Sintakse un argumenti

```text
cy-download-weights [-h]
```

Failu saraksts atbilst `cy-batch-estimate --list`, izņemot `deimv2/l`, `deimv2/x` un `dfine/*`. D-FINE failus CY lejupielādē, kad tie pirmoreiz vajadzīgi. CY sagatavo arī DEIMv2 pirmkodu. Komanda aizstāj relatīvo Ultralytics `weights_dir` ceļu ar absolūto ceļu un atkārtoti izmanto pārbaudītos kešatmiņas failus.

## Rezultāts

Trūkstošos failus CY vispirms meklē `GHR`, ja tas ir iestatīts, pēc tam GitHub. Katrai adresei ir divi mēģinājumi, katram atvēlot `CY_WEIGHTS_DOWNLOAD_TIMEOUT` sekundes (noklusējums 1800). Arhīvus glabā direktorijā `CY_HOME/.cache/clearml-yolo/weight-bundles/`. Pirms instalēšanas CY pārbauda arhīvu un tajos esošo failu lielumu un SHA-256 kontrolsummas.

```text
Cache destination: <cache directory>
Prepared: <file path>
Failed: <model>: <reason>
Prepared <N> assets; <M> failures.
```

## Biežākās kļūdas

Ja kādu failu nevar sagatavot (kods `1`), pārbaudiet spoguļservera adresi, piekļuvi norādītajam laidienam un vajadzīgo `timm` versiju. Lēnam savienojumam palieliniet gaidīšanas laiku, norādot pozitīvu galīgu vērtību. Neapejiet integritātes pārbaudes.

```text
If Artifactory is required, configure its repository roots and retry:
  # Files remote of https://github.com (release archives):
  export GHR=https://artifactory.example/artifactory/github-files
Use per-host ~/.netrc credentials for GHR HTTP requests.
GH (VCS) and HF_ENDPOINT apply only to standalone source/Hub resolution; they are not needed for bulk weights.
Bulk preparation uses valid native caches or this project's pinned release only.
GHR preserves owner/repo/releases/download/tag/file.
For slow archive transfers, set CY_WEIGHTS_DOWNLOAD_TIMEOUT=3600 (positive finite seconds; default 1800 per attempt).
Keep TLS verification enabled; configure SSL_CERT_FILE for a private CA.
Retry: cy-download-weights
Details: /workspace/project/.venv/lib/python3.12/site-packages/clearml_yolo/_documentation/docs/commands/cy-download-weights.md
```

## Skatiet arī

[Satura rādītājs](../README.lv.md) · [Konfigurācija](../configuration/README.lv.md) · [Darbvieta](../workspace.lv.md) · [Vārdnīca](../../GLOSSARY.lv.md)
