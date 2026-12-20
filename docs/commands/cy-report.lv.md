# cy-report

[English](./cy-report.md) · [Русский](./cy-report.ru.md) · **Latviešu**

Izveidojiet divas Excel darbgrāmatas no [`cy-compare`](cy-compare.lv.md) rezultātiem. Tehniskais pārskats palīdz inženieriem izpētīt modeļu salīdzinājumu, savukārt biznesa pārskatā apkopoti rezultāti lēmumu pieņēmējiem.

## Piemēri

Izveidojiet abus pārskatus no salīdzinājuma direktorijas datiem.

```bash
cy-report comparison_dir=runs/my-run/compare clearml.project_name=my-project clearml.task_name=my-run
```

Norādiet savus pārskata iestatījumus un izvades direktoriju.

```bash
cy-report comparison_dir=runs/my-run/compare report_config_path=configs/report.yaml output_dir=runs/my-run/report \
  clearml.project_name=my-project clearml.task_name=my-run
```

## Sintakse un argumenti

```text
cy-report [--config-dir DIR] [--config-name NAME] [--cfg job] [KEY=VALUE ...]
```

Parametrā `comparison_dir` norādiet pilnu salīdzinājuma direktoriju. Komanda nolasa datu daļu no `comparison_manifest.json` un šajā direktorijā pārbauda abas norādītās darbgrāmatas. Ar `report_config_path` var norādīt YAML failu. Komanda izmanto jau aprēķinātās metrikas un nepublicē rezultātus FiftyOne.

## Rezultāts

Izvēlieties brīvu `output_dir` direktorijā `CY_HOME`. Abus failus `report_dev_<split>.xlsx` un `report_business_<split>.xlsx` augšupielādē ClearML. Lapās `Unknown training count` un `Report issues` skatiet klases, kas izlaistas no apkopojumiem ar objektu skaita filtru.

## Biežākās kļūdas

Esošos pārskatus nepārraksta. Atjaunojiet trūkstošās darbgrāmatas no tā paša salīdzinājuma. Parametri `baseline_label` un `candidate_label` aizpilda tikai trūkstošus apzīmējumus. Tie nenovērš neatbilstību starp darbgrāmatu un manifestu.

## Skatiet arī

[Satura rādītājs](../README.lv.md) · [Konfigurācija](../configuration/README.lv.md) · [Darbvieta](../workspace.lv.md) · [Vārdnīca](../../GLOSSARY.lv.md)
