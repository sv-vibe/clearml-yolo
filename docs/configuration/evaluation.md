# Evaluation

**English** · [Русский](./evaluation.ru.md) · [Latviešu](./evaluation.lv.md)

Use `evaluation.*` for `cy-metrics`, `cy-val` and `cy-compare`. In `cy` use `metrics.evaluation.*`. Only boxes of the same class can match. Set the minimum IoU between 0 and 1.

| Key | Default |
| --- | --- |
| `iou_threshold` | `0.5` |
| `matching_strategy` | `iou_prior` |
| `ap_method` | `interp` |
| `confidence_optimization` | `per_class` |
| `preprocess` | `false` |
| `preprocess_preds_conf_threshold` | `null` |
| `preprocess_preds_nms_containment_threshold` | `null` |
| `preprocess_preds_nms_iou_threshold` | `null` |

`iou_prior` prioritizes higher IoU, `greedy` prioritizes confidence and `hungarian` optimizes the overall assignment. AP uses 101-point interpolation (`interp`) or the area under the step curve (`continuous`).

Optimize thresholds on `val` per class or use `global` for one shared threshold. Omit `confidence_optimization` in `cy-compare`, which uses known thresholds. `preprocess=true` removes duplicate annotations with IoU above 0.99. Prediction filters are independent and disabled by `null`.

```bash
cy-metrics predictions=runs/my-run/predict.csv ground_truth=data/ground_truth.csv \
  evaluation.iou_threshold=0.7 evaluation.confidence_optimization=global \
  clearml.project_name=my-project clearml.task_name=my-run
```

[CY documentation](../README.md)
