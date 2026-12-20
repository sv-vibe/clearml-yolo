# Excel workbooks

**English** · [Русский](./workbooks.ru.md) · [Latviešu](./workbooks.lv.md)

Use `metrics_best_confidences_val.csv` for thresholds. Open `metrics_evaluation_<split>.xlsx` to check `summary`, `per_class`, `confusion_matrix` and `Dataset counts`. Inspect the matching CSV files and `evaluation_<split>.json` for individual detections.

Compare the candidate and baseline in `compare_workbook_<split>.xlsx`. Check the excluded classes and methodology CSV files before interpreting averages. Keep `comparison_manifest.json` with the comparison for `cy-report`.

Use `report_dev_<split>.xlsx` for technical detail and `report_business_<split>.xlsx` for the rollout decision. Check the notes and model identities in the footer.

```text
Средние и вердикт: собственный набор допустимых классов каждой модели (новая: N, прод: M);
среднее разниц: общих классов K.
Наборы могут различаться;
NA — отсутствующие или отфильтрованные данные.
Причины отсутствия сравнения приведены на листе исключений.
```

```text
candidate: my-run
Training task: open in ClearML
```

```text
baseline: my-run · Training source: recorded | candidate: my-run · Training source: unavailable
```

[CY documentation](../README.md)
