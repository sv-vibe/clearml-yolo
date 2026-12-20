# cy-metrics

[English](./cy-metrics.md) · **Русский** · [Latviešu](./cy-metrics.lv.md)

`cy-metrics` считает метрики детекции по готовым предсказаниям (predictions) и разметке ([ground truth](../../GLOSSARY.ru.md)). Пороги уверенности (confidence threshold) подбираются один раз на split `val`, затем каждый split из `splits` оценивается при этих порогах. Запускайте команду после [`cy-predict`](cy-predict.ru.md), когда метрики нужны отдельно от пайплайна ([pipeline](../../GLOSSARY.ru.md)) [`cy`](cy.ru.md).

## Примеры

Оценить `train`, `val` и `test`:

```bash
cy-metrics predictions=runs/my-run/predict.csv ground_truth=data/ground_truth.csv \
  clearml.project_name=my-project clearml.task_name=my-run
```

Оценить только `val` и `test` без публикации в FiftyOne:

```bash
cy-metrics predictions=runs/my-run/predict.csv ground_truth=data/ground_truth.csv \
  'splits=[val,test]' fiftyone.enabled=false clearml.project_name=my-project clearml.task_name=my-run
```

Оценить CSV, полученный другим инструментом, с подписью модели ([model identity](../../GLOSSARY.ru.md)):

```bash
cy-metrics predictions=runs/my-run/predict.csv ground_truth=data/ground_truth.csv model_label=my-model \
  clearml.project_name=my-project clearml.task_name=my-run
```

## Синтаксис и аргументы

```text
cy-metrics [--config-dir DIR] [--config-name NAME] [--cfg job] [KEY=VALUE ...]
```

Команда — приложение Hydra: параметры задаются override вида `ключ=значение` (см. [Конфигурация](../configuration/README.ru.md)).

| Ключ | По умолчанию | Описание |
| --- | --- | --- |
| `predictions` | обязателен | CSV предсказаний (см. [Предсказания](../formats/predictions.ru.md)). |
| `model_label` | `null` | Подпись модели. Нужна, только если рядом с CSV предсказаний нет файла `<predictions>.provenance.json` (например, `runs/my-run/predict.csv.provenance.json`, его пишет [`cy-predict`](cy-predict.ru.md)) или в нём не записана модель; если модель записана, `model_label` не используется. |
| `ground_truth` | обязателен | CSV разметки (см. [Разметка](../formats/ground-truth.ru.md)) или ссылка на ClearML Dataset ([ClearML dataset reference](../../GLOSSARY.ru.md)): `{dataset_id: ...}` либо `{project_name: ..., name: ..., version: ...}` (`version` необязателен). `dataset_id` не совмещается с остальными полями. |
| `output_dir` | `null` | Каталог результатов. При `null` — `runs/<проект>/<задача>-<ID>/metrics` в каталоге запуска ([run directory](../../GLOSSARY.ru.md)). Должен быть внутри рабочего каталога ([workspace](../../GLOSSARY.ru.md)) `CY_HOME`, см. [Рабочий каталог](../workspace.ru.md). |
| `splits` | `[train,val,test]` | Split, для которых считаются метрики, в этом порядке. Повторы убираются. |
| `calibration_split` | `val` | Split для подбора порогов. Допустимо только `val`. |
| `evaluation` | см. группу | Сопоставление рамок (bounding box) и расчёт метрик: [`evaluation`](../configuration/evaluation.ru.md). |
| `clearml` | см. группу | Задача ClearML (task): [`clearml`](../configuration/clearml.ru.md). |
| `fiftyone` | см. группу | Публикация в FiftyOne: [`fiftyone`](../configuration/fiftyone.ru.md). |

## Как это работает

1. До создания задачи ClearML команда проверяет `calibration_split`, отсутствие `all` в `splits` и значения групп `evaluation` и `fiftyone`. Затем она создаёт задачу ClearML и находит разметку. Локальный CSV используется как есть, с предупреждением `Using local ground-truth CSV ...; prefer a ClearML dataset reference for versioned annotations.`; ссылка на ClearML Dataset разрешается в CSV этого датасета.
2. Если `fiftyone.enabled=true`, выполняет предварительную проверку ([FiftyOne preflight](../../GLOSSARY.ru.md)) FiftyOne (см. [FiftyOne](../publication.ru.md#fiftyone)).
3. Определяет происхождение модели ([model provenance](../../GLOSSARY.ru.md)): из `<predictions>.provenance.json`, иначе из `model_label`. Если этот файл есть, он должен соответствовать текущему содержимому CSV предсказаний: после правки CSV команда завершается ошибкой.
4. Проверяет правила split:
   - `calibration_split` равен `val`;
   - в `splits` нет `all`;
   - для каждого split из `splits` и для `val` в разметке есть строки;
   - ни одно `image_name` не входит одновременно в `val` и `test`;
   - каждое `image_name` предсказаний есть в разметке.
5. Загружает разметку и предсказания в задачу (артефакты `gt_csv` и `predicts_csv`, см. [Публикация](../publication.ru.md#артефакты)).
6. Готовит данные по ключам группы `evaluation`: отбрасывает предсказания с некорректной геометрией, при `evaluation.preprocess=true` убирает дубликаты рамок разметки, применяет фильтры `preprocess_preds_*`. Список классов — объединение классов разметки и предсказаний.
7. Подбирает пороги уверенности только на `val` и записывает их в `metrics_best_confidences_val.csv`. Этот файл загружается в задачу как артефакт `metrics_best_confidences_val`; его читает [`cy-compare`](cy-compare.ru.md).
8. Для каждого split из `splits` считает метрики при подобранных порогах ([selected confidence thresholds](../../GLOSSARY.ru.md)), записывает книги Excel (workbook) и соседние файлы, публикует таблицу и скаляры в ClearML.
9. Если FiftyOne включён, публикует разметку, предсказания и результаты сопоставления.

Подобранные пороги применяются к `test` без изменений: `test` никогда не влияет на пороги.

### Недоступные значения

Имена классов `micro avg`, `macro avg` и `weighted avg` зарезервированы для итоговых строк FiftyOne. Переименуйте такой класс перед оценкой. Для формирования пары отчётов также переименуйте класс `Среднее`.

Если у класса нет предсказаний (TP + FP = 0), precision, её доверительный интервал и перебраковка не определены. В дашборде и отчёте FiftyOne среднее по каждому показателю учитывает только классы, для которых его можно вычислить. В парном сравнении precision для класса без предсказаний также недоступна.

Число обучающих объектов по классу CY берёт из задачи ClearML, которая обучила checkpoint. Если число неизвестно (например, предсказания получены не из весов CY или у модели нет записанной задачи обучения), в колонке `Количество примеров train` книг `full_dashboard_<split>.xlsx` и `метрики_дтрк_<split>.xlsx` стоит `NA`, к книгам добавляются листы `Unknown training count` и `Report issues`, а в отчётах [`cy-report`](cy-report.ru.md) такие классы не входят в агрегаты, отфильтрованные по числу обучающих объектов. Лист `Dataset counts` описан в [Книги Excel](../formats/workbooks.ru.md#лист-dataset-counts).

## Результат

В `output_dir` записываются `metrics_best_confidences_val.csv` и для каждого split — `evaluation_<split>.json`, `metrics_evaluation_<split>.xlsx`, дашборды ([dashboard](../../GLOSSARY.ru.md)) и графики. Полный список и листы: [Метрики: `cy-metrics`](../formats/workbooks.ru.md#метрики-cy-metrics). Что появляется в ClearML и FiftyOne: [Публикация](../publication.ru.md). После каждого split команда пишет в журнал строку `Split '<split>': <N> classes, mean f1 <значение> -> <путь к дашборду>`.

### Коды завершения

| Код | Значение |
| --- | --- |
| `0` | Все split оценены, задача завершена успешно. Ошибки FiftyOne код не меняют. |
| `1` | Ошибка конфигурации, входных файлов, правил split или ClearML. Задача, если она уже создана, получает статус `failed` (см. [Успех и ошибка](../publication.ru.md#успех-и-ошибка)). |

## Частые ошибки

Ошибки формата CSV описаны в [Разметка](../formats/ground-truth.ru.md#ошибки) и [Предсказания](../formats/predictions.ru.md#ошибки), ошибки ключей `evaluation` — в [`evaluation`](../configuration/evaluation.ru.md).

| Сообщение | Причина и решение |
| --- | --- |
| `Missing mandatory value: predictions` | Не задан `predictions` (так же для `ground_truth`). |
| `Ground truth path must not be empty` | `ground_truth` — пустая строка. |
| `dataset_id cannot be combined with project_name, name or version` | В ссылке на ClearML Dataset заданы и `dataset_id`, и имя. Оставьте что-то одно. |
| `calibration_split must be exactly 'val'; test data must never calibrate thresholds` | `calibration_split` не `val`. Уберите override. |
| `split='all' is unsupported for frozen evaluation; name concrete splits` | В `splits` есть `all`. Перечислите split явно. |
| `No ground-truth rows for splits ['test']` | В разметке нет строк запрошенного split. Уберите его из `splits` или добавьте в разметку. |
| `No ground-truth rows for calibration split 'val'` | В разметке нет `val`. |
| `A logical image cannot belong to both val and test; overlapping image_name(s): [...]` | Одно изображение в `val` и `test`. Исправьте разметку. |
| `Prediction image_name values are outside canonical ground-truth membership: [...]; evaluation requires image_name='name'` | В предсказаниях есть значения `image_name`, которых нет в разметке. Проверьте, что предсказания сделаны по тому же датасету. |
| `Comparison and evaluation require image_name='name'; 'stem' is supported only for raw prediction export` | Предсказания записаны [`cy-predict`](cy-predict.ru.md) с `image_name=stem` или `image_name=path`. Повторите предсказание с `image_name=name`. |
| `Prediction provenance does not match prediction CSV bytes` | CSV предсказаний изменён после записи `<predictions>.provenance.json`. Верните исходный CSV или повторите предсказание. |
| `Model provenance is unavailable; supply a custom model_label (comparison model references use label)` | Рядом с CSV предсказаний нет `<predictions>.provenance.json` или в нём не записана модель. Задайте `model_label`. |
| `Ground truth contains no labelled objects to evaluate` | Ни в разметке, ни в предсказаниях нет ни одного класса. |
| `Reconstructed AP50 for class '<класс>' (...) disagrees with authoritative compute_map AP50 (...)` | Проверка согласованности: AP50 класса, восстановленный CY по PR-кривой, отличается от AP50 библиотеки digital-metrics больше, чем на погрешность округления float32. Классы без объектов разметки не проверяются. Оценка останавливается; это ошибка CY, а не входных данных. |
| `Project write destination ... must be contained beneath CY_HOME=...` | `output_dir` вне рабочего каталога: нарушено правило записи внутри `CY_HOME` ([write containment rule](../../GLOSSARY.ru.md)), см. [Рабочий каталог](../workspace.ru.md#правило-записи-внутри-cy_home). |
| `Unrecognized Authentication Error: ...` | Сервер ClearML недоступен или не настроены учётные данные (см. [Установка](../installation.ru.md#clearml)). |

## См. также

- [`evaluation`](../configuration/evaluation.ru.md), [`fiftyone`](../configuration/fiftyone.ru.md), [`clearml`](../configuration/clearml.ru.md)
- [Книги Excel](../formats/workbooks.ru.md), [Разметка](../formats/ground-truth.ru.md), [Предсказания](../formats/predictions.ru.md)
- [`cy-predict`](cy-predict.ru.md), [`cy-val`](cy-val.ru.md), [`cy-compare`](cy-compare.ru.md), [`cy`](cy.ru.md)
- [Публикация в ClearML и FiftyOne](../publication.ru.md), [Рабочий каталог](../workspace.ru.md)
- [Сценарии](../scenarios.ru.md)
