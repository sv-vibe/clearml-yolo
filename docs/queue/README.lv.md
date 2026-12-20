# cy-queue dokumentācija

[English](./README.md) · [Русский](./README.ru.md) · **Latviešu**

Kad resursdatorā ir pieejami pieprasītie GPU, no rindas tiek palaisti `cy` un `cy-train` darbi.

Palaidiet rindas izpildītāju atsevišķā terminālī, lai pirmajā terminālī varētu iesniegt darbus un skatīt to sarakstu.

```bash
cy-queue config
cy-queue worker  # в отдельном терминале
cy-queue submit --gpus 1 -- ground_truth=data/ground_truth.csv
cy-queue list
```

## Darba sākšana

- [CY dokumentācija](../README.lv.md) — apmācības un novērtēšanas komandas, failu formāti un konfigurācija.
- [Resursdatora sagatavošana](setup.lv.md) — CY instalēšana, `queue.toml`, mapes, vairāki lietotāji un atjauninājumi.
- [Vārdnīca](GLOSSARY.lv.md) — rindas termini.

## Komandas

- [`cy-queue config`](commands/config.lv.md) — izvadiet iestatījumus un izvēlieties rindu ar globālo opciju `--root`.
- [`cy-queue submit`](commands/submit.lv.md) — ievietojiet rindā CY komandu vai Hydra parametru kombināciju sēriju.
- [`cy-queue worker`](commands/worker.lv.md) — izpildiet darbus ar resursdatora GPU.
- [`cy-queue list` un `tui`](commands/list.lv.md) — skatiet darbu stāvokļus un gaidīšanas iemeslus vai atveriet interaktīvo skatu.
- [`cy-queue move`, `cancel`, `recover`, `archive`, `restore`](commands/jobs.lv.md) — pārvaldiet iesniegtos darbus.
- [`cy-queue gpu`](commands/gpu.lv.md) — skatiet GPU sarakstu, aizturiet vai atbrīvojiet GPU.

## Uzziņas

- [Konfigurācija](configuration.lv.md) — faila atrašana, `[queue]` atslēgas, vides mainīgie un konfigurācijas kļūdas.
- [Dati diskā](state.lv.md) — rindas mapes, žurnāli, statusa faili un tīrīšana.
- [JSON izvade](formats/json.lv.md) — katras apakškomandas izvadītie ieraksti ar opciju `--json`.

## Piemēri

- [Piemēri](scenarios.lv.md) — pirmā palaišana, parametru kombināciju pārbaude, rindas pārvaldība un atkopšana pēc kļūmes.
