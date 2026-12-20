# FiftyOne

[English](./fiftyone.md) · [Русский](./fiftyone.ru.md) · **Latviešu**

Komandas `cy`, `cy-predict` un `cy-metrics` publicē anotācijas un prognozes. Metrikās ir arī savietošanas rezultāti. Lai izslēgtu piekļuvi, iestatiet `fiftyone.enabled=false`. Grupas vērtība `null` izraisa kļūdu.

```text
fiftyone=null is not supported; use fiftyone.enabled=false to turn FiftyOne publication off
```

| Atslēga | Noklusējums |
| --- | --- |
| `enabled` | `true` |
| `preflight_timeout_seconds` | `60.0` |
| `publish_timeout_seconds` | `900.0` |
| `lock_timeout_seconds` | `30.0` |
| `dataset_prefix` | `clearml-yolo` |

Sākotnējai pārbaudei, publicēšanai un datu kopas bloķēšanai norādiet pozitīvus galīgus laika ierobežojumus sekundēs. Prefiksu sāciet ar burtu vai ciparu. Izmantojiet tikai latīņu burtus, ciparus, defises un pasvītrojumus.

```bash
cy-predict weights=weights/best.pt model_label=my-model ground_truth=data/ground_truth.csv \
  fiftyone.dataset_prefix=my-project fiftyone.publish_timeout_seconds=1800 \
  clearml.project_name=my-project clearml.task_name=my-run
```

```bash
cy-metrics predictions=runs/my-run/predict.csv ground_truth=data/ground_truth.csv \
  fiftyone.enabled=false clearml.project_name=my-project clearml.task_name=my-run
```

[CY dokumentācija](../README.lv.md)
