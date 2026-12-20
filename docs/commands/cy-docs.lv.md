# cy-docs

[English](./cy-docs.md) · [Русский](./cy-docs.ru.md) · **Latviešu**

Atrodiet dokumentāciju, kas iekļauta instalētajā CY versijā. Komanda izvada dokumentācijas saknes direktoriju, galveno failu ceļus un katras komandas apraksta atrašanās vietu. Ar `--agents-md` var iegūt norādījumus projekta failam `AGENTS.md`. Komanda pati failus nemaina un neveido savienojumu ar ClearML vai FiftyOne.

## Piemēri

```bash
cy-docs
```

Izvadiet dokumentācijas direktoriju un komandu aprakstu ceļus.

```bash
cy-docs --agents-md >> AGENTS.md
```

Pievienojiet dokumentācijas norādes projekta faila `AGENTS.md` beigās. Ierakstīšanu failā veic komandrindas čaula.

## Sintakse un argumenti

```text
cy-docs [-h] [--agents-md]
```

Komanda nolasa `clearml_yolo/_documentation` instalētā pakotnē vai repozitorija saknes direktoriju rediģējamā instalācijā. Valodu var mainīt [rokasgrāmatas satura rādītājā](../README.lv.md). Pēc atjaunināšanas ar `--agents-md` aizstājiet projekta komandu sarakstu. Šī iespēja darbojas arī bez instalētas rokasgrāmatas.

## Rezultāts

```text
Documentation of cy-training-pipelines 0.57.0
Root: /workspace/project/.venv/lib/python3.12/site-packages/clearml_yolo/_documentation
Manual index (English): /workspace/project/.venv/lib/python3.12/site-packages/clearml_yolo/_documentation/docs/README.md
Reference (English): /workspace/project/.venv/lib/python3.12/site-packages/clearml_yolo/_documentation/DOCS.md
Glossary: /workspace/project/.venv/lib/python3.12/site-packages/clearml_yolo/_documentation/GLOSSARY.md
Decisions: /workspace/project/.venv/lib/python3.12/site-packages/clearml_yolo/_documentation/DECISIONS.md
Changelog: /workspace/project/.venv/lib/python3.12/site-packages/clearml_yolo/_documentation/CHANGELOG.md
Examples: /workspace/project/.venv/lib/python3.12/site-packages/clearml_yolo/_documentation/examples

Command pages:
cy                   /workspace/project/.venv/lib/python3.12/site-packages/clearml_yolo/_documentation/docs/commands/cy.md
cy-train             /workspace/project/.venv/lib/python3.12/site-packages/clearml_yolo/_documentation/docs/commands/cy-train.md
...
```

Katras komandas `--help` arī izvada rokasgrāmatas ceļu. Ja Hydra aizstāj garu identifikatoru ar `[reference]`, precīzo ceļu iegūstiet ar `cy-docs`.

```text
Documentation: /workspace/project/.venv/lib/python3.12/site-packages/clearml_yolo/_documentation/docs/commands/cy-train.md
Every page: cy-docs
```

## Biežākās kļūdas

Ja rokasgrāmata nav atrodama (kods `1`), atveriet standarta kļūdu izvadē norādīto versijas saiti vai [instalējiet pakotni no PyPI](../installation.lv.md). Ja kods ir `2`, pārbaudiet argumentus.

```text
No documentation is installed with cy-training-pipelines. Read https://github.com/sv-vibe/clearml-yolo/blob/v0.57.0/docs/README.md
```

## Skatiet arī

[Satura rādītājs](../README.lv.md) · [Konfigurācija](../configuration/README.lv.md) · [Darbvieta](../workspace.lv.md) · [Vārdnīca](../../GLOSSARY.lv.md)
