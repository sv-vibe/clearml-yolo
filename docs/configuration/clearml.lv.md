# ClearML

[English](./clearml.md) · [Русский](./clearml.ru.md) · **Latviešu**

Atdaliet eksperimentus ar `clearml.project_name`. Pilnam ciklam izmanto `task_name`, bet atsevišķas komandas pievieno posma nosaukumu, piemēram, `/train`. Abi nosaukumi ietekmē izvades ceļu. Izvēlieties instalētā SDK atbalstītu `task_type`.

| Atslēga | Noklusējums |
| --- | --- |
| `project_name` | `clearml-yolo` |
| `task_name` | `yolo-run` |
| `task_type` | `training` |
| `tags` | `[]` |
| `output_uri` | `true` |

Izvades modelis pārmanto `tags` un saņem birku `best`. Noklusējuma krātuvei lietojiet `output_uri=true` vai norādiet netukšu URI. Artefaktu attālināta glabāšana ir obligāta.

```bash
cy-train ground_truth=data/ground_truth.csv \
  clearml.project_name=my-project clearml.task_name=my-run 'clearml.tags=[my-tag]'
```

[CY dokumentācija](../README.lv.md)
