# Novērtēšana

[English](./evaluation.md) · [Русский](./evaluation.ru.md) · **Latviešu**

Komandām `cy-metrics`, `cy-val` un `cy-compare` izmantojiet `evaluation.*`. Komandā `cy` izmantojiet `metrics.evaluation.*`. Savietot var tikai vienas klases ietvarus. Norādiet minimālo IoU no 0 līdz 1.

| Atslēga | Noklusējums |
| --- | --- |
| `iou_threshold` | `0.5` |
| `matching_strategy` | `iou_prior` |
| `ap_method` | `interp` |
| `confidence_optimization` | `per_class` |
| `preprocess` | `false` |
| `preprocess_preds_conf_threshold` | `null` |
| `preprocess_preds_nms_containment_threshold` | `null` |
| `preprocess_preds_nms_iou_threshold` | `null` |

Metode `iou_prior` dod priekšroku lielākam IoU, `greedy` — augstākai ticamībai, bet `hungarian` optimizē visu piešķīrumu. AP aprēķinam izmanto 101 punkta interpolāciju (`interp`) vai laukumu zem pakāpju līknes (`continuous`).

Nosakiet sliekšņus katrai klasei ar `val` datiem vai lietojiet `global` kopīgam slieksnim. Komandā `cy-compare` izlaidiet `confidence_optimization`, jo sliekšņi jau ir zināmi. Ar `preprocess=true` noņem anotāciju dublikātus, kuru IoU pārsniedz 0,99. Prognožu filtri darbojas neatkarīgi, tos izslēdz ar `null`.

```bash
cy-metrics predictions=runs/my-run/predict.csv ground_truth=data/ground_truth.csv \
  evaluation.iou_threshold=0.7 evaluation.confidence_optimization=global \
  clearml.project_name=my-project clearml.task_name=my-run
```

[CY dokumentācija](../README.lv.md)
