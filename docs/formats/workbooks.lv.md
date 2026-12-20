# Excel darbgrāmatas

[English](./workbooks.md) · [Русский](./workbooks.ru.md) · **Latviešu**

Sliekšņus skatiet failā `metrics_best_confidences_val.csv`. Atveriet `metrics_evaluation_<split>.xlsx` un pārbaudiet `summary`, `per_class`, `confusion_matrix` un `Dataset counts`. Atsevišķas detekcijas skatiet atbilstošajos CSV failos un `evaluation_<split>.json`.

Salīdziniet kandidātu ar atsauces modeli failā `compare_workbook_<split>.xlsx`. Pirms vidējo vērtību interpretācijas pārbaudiet izslēgto klašu un metodikas CSV failus. Komandai `cy-report` saglabājiet `comparison_manifest.json` kopā ar salīdzinājumu.

Tehnisko informāciju skatiet failā `report_dev_<split>.xlsx`, bet ieviešanas lēmumu — `report_business_<split>.xlsx`. Pārbaudiet piezīmes un modeļu identifikāciju kājenē.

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

[CY dokumentācija](../README.lv.md)
