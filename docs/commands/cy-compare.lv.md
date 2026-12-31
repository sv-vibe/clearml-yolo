# cy-compare

[English](./cy-compare.md) · [Русский](./cy-compare.ru.md) · **Latviešu**

Salīdziniet kandidātmodeli un bāzes modeli, izmantojot vienus un tos pašus attēlus no vienas [marķēto datu kopas daļas](../formats/ground-truth.lv.md). Katram modelim izmanto tā iepriekš fiksētos ticamības sliekšņus. Katrai salīdzināmajai klasei `digital-metrics` pārbauda, vai precizitātes (precision) un pilnīguma (recall) izmaiņas ir statistiski nozīmīgas. Rinda `pooled` apkopo salīdzināmās klases. Darbgrāmatā skatiet izslēgtās klases un iemeslus. Komandā [`cy`](cy.lv.md) parametra `baseline_model` vietā lietojiet `compare.baseline_model`.

## Piemēri

Norādiet kandidātmodeļa ClearML uzdevuma ID mainīgajā `CANDIDATE_TASK_ID`. Ja vēlaties izvēlēties konkrētu bāzes modeli, norādiet tā uzdevuma ID mainīgajā `BASELINE_TASK_ID`.

Salīdziniet kandidātmodeli ar projekta jaunākā pabeigtā uzdevuma modeli, kam ir atzīme `prod`.

```bash
cy-compare ground_truth=data/ground_truth.csv candidate_model.task_id="$CANDIDATE_TASK_ID" clearml.project_name=my-project clearml.task_name=my-run
```

Salīdziniet divu norādīto ClearML uzdevumu modeļus, izmantojot `val` datus.

```bash
cy-compare ground_truth=data/ground_truth.csv baseline_model.task_id="$BASELINE_TASK_ID" candidate_model.task_id="$CANDIDATE_TASK_ID" split=val clearml.project_name=my-project clearml.task_name=my-run
```

Salīdziniet lokālu kandidātmodeļa kontrolpunktu ar ClearML modeli. Lokālajam failam skaidri norādiet sliekšņus.

```bash
cy-compare ground_truth=data/ground_truth.csv baseline_model.task_id="$BASELINE_TASK_ID" candidate_model.source=local candidate_model.weights=weights/best.pt candidate_model.label=my-model 'candidate_model.thresholds={defect: 0.35}' clearml.project_name=my-project clearml.task_name=my-run
```

Parametru vērtību maiņas sintaksi skatiet [konfigurācijas aprakstā](../configuration/README.lv.md).

## Sintakse un argumenti

```text
cy-compare [--config-dir DIR] [--cfg job] [-m] [KEY=VALUE ...]
```

Norādiet `ground_truth` un izvēlieties `candidate_model`. Noklusējuma vērtības ir `split=test`, `q=0.05`, `bootstrap_iterations=10000`, `seed=0`, `inference.image_name=name` un `inference.reuse_existing=true`. Katram attēlam jāpieder tieši vienai datu kopas daļai.

## Modeļu izvēle

Abiem modeļiem (`baseline_model` un `candidate_model`) ar `source=clearml` norādiet `task_id` vai meklējiet pēc `project_name`, `task_name` (regulārajai izteiksmei jāatbilst visam nosaukumam) un `tags` (jābūt visām atzīmēm). Izlaidiet `weights`. Noklusējuma bāzes modelis ir jaunākā pabeigtā vai publicētā projekta uzdevuma modelis ar atzīmi `prod`, izslēdzot pašreizējo uzdevumu. Ja tāda nav, novērtē tikai kandidātmodeli.

Ar `source=local` norādiet `weights` un paša modeļa `thresholds` robežās no 0 līdz 1 katrai vērtējamajai klasei. Izlaidiet `task_id`. Ja trūkst `.identity.json`, norādiet `label`. Citu saimju kontrolpunktiem bez apraksta, izņemot YOLO, jānorāda `backend`, `preset`, `class_names` un `preprocessing`. Tikai DEIMv2 un D-FINE pieņem `source_dir`.

## Rezultāts un kļūdu novēršana

Direktorijā `output_dir` pārbaudiet `compare_workbook_<split>.xlsx` un failus ar galotnēm `_excluded.csv` un `_methodology.csv`. Ja ClearML trūkst bāzes modeļa sliekšņu, CY brīdina un izmanto lielāko no vērtībām 0,25 un `ultralytics_predict.conf`. Pārbaudiet to pirms atšķirību interpretēšanas. Glabājiet `comparison_manifest.json` un abus informācijas paneļus kopā [pārskatu izveidei](cy-report.lv.md).

## Skatiet arī

[Satura rādītājs](../README.lv.md) · [Konfigurācija](../configuration/README.lv.md) · [Darbvieta](../workspace.lv.md) · [Vārdnīca](../../GLOSSARY.lv.md)
