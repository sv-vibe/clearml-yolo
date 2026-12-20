# cy-ground-truth

[English](./cy-ground-truth.md) · [Русский](./cy-ground-truth.ru.md) · **Latviešu**

Pārveidojiet YAML failā aprakstītu YOLO datu kopu par [marķējuma CSV failu](../formats/ground-truth.lv.md), ko izmanto CY komandas. Veiciet šo darbību katrai jaunai datu kopai pirms modeļa apmācības vai novērtēšanas.

## Piemēri

Saglabājiet marķējuma CSV failu izpildes noklusējuma direktorijā.

```bash
cy-ground-truth data_yaml=data/dataset.yaml clearml.project_name=my-project clearml.task_name=my-run
```

Norādiet CSV faila ceļu un pārceliet 30 % no `val` attēliem uz `test`.

```bash
cy-ground-truth data_yaml=data/dataset.yaml output=data/ground_truth.csv test_fraction=0.3 seed=42 \
  clearml.project_name=my-project clearml.task_name=my-run
```

## Sintakse un argumenti

```text
cy-ground-truth [--config-dir DIR] [--config-name NAME] [--cfg job] [KEY=VALUE ...]
```

Norādiet `data_yaml` un pēc vajadzības `output` zem `CY_HOME`. Ja nav atsevišķas testa daļas, CY var atlikt daļu validācijas attēlu testēšanai. Izvēlieties `0 <= test_fraction < 1` (noklusējums `0.5`) un atkārtojamībai norādiet `seed` (noklusējums `0`).

## Rezultāts

CY atrisina YAML atsauces pēc konfigurācijas un pārrēķina objektu ierobežojošo taisnstūru koordinātas pikseļos. Pēc noklusējuma `ground_truth.csv` atrodas izpildes direktorijā. ClearML saglabā konfigurāciju `dataset` un artefaktu `gt_csv` no faila `result_publication/gt_csv.csv`.

## Biežākās kļūdas

Pārbaudiet ClearML piekļuves datus un izņemiet rezervēto klasi `background` no `names`, arī ja tai nav marķējuma. Atjauninot klašu ID, ievērojiet [datu kopas formātu](../formats/datasets.lv.md).

## Skatiet arī

[Satura rādītājs](../README.lv.md) · [Konfigurācija](../configuration/README.lv.md) · [Darbvieta](../workspace.lv.md) · [Vārdnīca](../../GLOSSARY.lv.md)
