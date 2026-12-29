# Документация clearml-yolo

[English](./README.md) · **Русский** · [Latviešu](./README.lv.md)

Указатель всех страниц документации. Поддерживаемый интерфейс CY — командная строка: пятнадцать консольных команд, описанных ниже. Термины CY собраны в [глоссарии](../GLOSSARY.ru.md).

## Команды

| Страница | Что отвечает |
| --- | --- |
| [`cy`](commands/cy.ru.md) | Как запустить весь пайплайн ([pipeline](../GLOSSARY.ru.md)): обучение (training), предсказания (predictions), метрики, сравнение (comparison) и отчёт (report) в одной задаче ClearML (task) |
| [`cy-train`](commands/cy-train.ru.md) | Как обучить модель отдельной командой |
| [`cy-predict`](commands/cy-predict.ru.md) | Как получить предсказания готовыми весами (weights) |
| [`cy-val`](commands/cy-val.ru.md) | Как одним запуском выполнить валидацию (validation) готовых весов |
| [`cy-metrics`](commands/cy-metrics.ru.md) | Как посчитать метрики по готовым предсказаниям и разметке ([ground truth](../GLOSSARY.ru.md)) |
| [`cy-compare`](commands/cy-compare.ru.md) | Как сравнить модель-кандидат ([candidate model](../GLOSSARY.ru.md)) с моделью [baseline](../GLOSSARY.ru.md) |
| [`cy-report`](commands/cy-report.ru.md) | Как построить технический и бизнес-отчёт по результатам сравнения |
| [`cy-queue`](queue/README.ru.md) | Постановка заданий в очередь и управление GPU |
| [`cy-ground-truth`](commands/cy-ground-truth.ru.md) | Как превратить YOLO-датасет в CSV разметки |
| [`cy-export`](commands/cy-export.ru.md) | Как перенести модель Faster R-CNN в ONNX и TensorRT и проверить движок TensorRT ([TensorRT engine](../GLOSSARY.ru.md)) |
| [`cy-init-config`](commands/cy-init-config.ru.md) | Как создать редактируемое дерево YAML для команды и модели |
| [`cy-dedup`](commands/cy-dedup.ru.md) | Как заменить одинаковые изображения в кэше (cache) на reflink-клоны ([reflink clone](../GLOSSARY.ru.md)) |
| [`cy-download-weights`](commands/cy-download-weights.ru.md) | Как заранее подготовить веса и исходники моделей на хосте |
| [`cy-benchmark`](commands/cy-benchmark.ru.md) | Сравнение скорости и точности инференса YOLO на одной GPU |
| [`cy-batch-estimate`](commands/cy-batch-estimate.ru.md) | Как измерить наибольший batch size на GPU и заполнить таблицу batch size ([batch size table](../GLOSSARY.ru.md)) |
| [`cy-docs`](commands/cy-docs.ru.md) | Где лежит документация установленной версии и как указать на неё ИИ-агенту (coding agent) в `AGENTS.md` проекта |

## Конфигурация

| Страница | Что отвечает |
| --- | --- |
| [Конфигурация](configuration/README.ru.md) | Как команды Hydra собирают конфигурацию (configuration): override, свои YAML-файлы, просмотр через `--cfg`, multirun, каталоги Hydra ([Hydra output directory](../GLOSSARY.ru.md)), отклонённые ключи очереди и ключи каждого backend |
| [`model`](configuration/model.ru.md) | Как выбрать семейство моделей ([detector family](../GLOSSARY.ru.md)), preset и параметры обучения и предсказания |
| [MMDetection](configuration/mmdet.ru.md) | Как обучать модели по исходным конфигам MMDetection и какие у них ограничения |
| [`ultralytics`](configuration/ultralytics.ru.md) | Какие нативные параметры обучения Ultralytics YOLO есть и что CY в них меняет |
| [`ultralytics_predict`](configuration/ultralytics-predict.ru.md) | Какие нативные параметры предсказания Ultralytics YOLO есть и что CY в них меняет |
| [`transforms`](configuration/transforms.ru.md) | Как выбрать аугментацию (augmentation) при обучении, включая свой файл пайплайна ([augmentation pipeline file](../GLOSSARY.ru.md)) Albumentations |
| [`evaluation`](configuration/evaluation.ru.md) | Как CY сопоставляет предсказания с разметкой, подбирает пороги уверенности (confidence threshold) и считает метрики |
| [`clearml`](configuration/clearml.ru.md) | Как задать проект, имя, тип и теги задачи ClearML |
| [`fiftyone`](configuration/fiftyone.ru.md) | Как управлять публикацией в FiftyOne |

## Форматы

| Страница | Что отвечает |
| --- | --- |
| [Форматы файлов](formats/README.ru.md) | Какие файлы команды читают и записывают |
| [Разметка](formats/ground-truth.ru.md) | Как устроен CSV разметки |
| [Предсказания](formats/predictions.ru.md) | Как устроен CSV предсказаний |
| [Датасеты](formats/datasets.ru.md) | Какой YOLO-датасет принимает `cy-ground-truth`, какую рабочую копию датасета ([prepared dataset copy](../GLOSSARY.ru.md)) CY собирает для обучения и где её кэширует (`dataset_cache_dir`) |
| [Книги Excel](formats/workbooks.ru.md) | Какие книги Excel (workbook) и файлы рядом с ними пишут `cy-metrics`, `cy-compare` и `cy-report` |
| [Таблица batch size](formats/batch-table.ru.md) | Где лежит таблица batch size и как её читать и править |

## Остальное

| Страница | Что отвечает |
| --- | --- |
| [Установка и окружение](installation.ru.md) | Что ставит пакет, какой нужен Python, как задать `CY_HOME`, переменные окружения и учётные данные |
| [Рабочий каталог](workspace.ru.md) ([workspace](../GLOSSARY.ru.md)) | Что CY хранит в `CY_HOME` и что можно удалять |
| [Публикация в ClearML и FiftyOne](publication.ru.md) | Что запуск оставляет в ClearML и FiftyOne и когда он считается успешным |
| [Сценарии](scenarios.ru.md) | Семь цепочек команд от первого запуска до sweep |
| [Очередь](queue.ru.md) | Почему команды CY не ставят запуски в очередь ClearML и что использовать вместо этого |
| [Глоссарий](../GLOSSARY.ru.md) | Что значат термины CY |
| [`DOCS.md`](../DOCS.md) | Краткий справочник поведения команд: значения по умолчанию, отклоняемые ключи, тексты сообщений (на английском) |
| [`DECISIONS.md`](../DECISIONS.md) | Архитектурные решения по обучению и экспорту детекторов, оценке и сравнению моделей, выполнению экспериментов и выпуску (на английском) |
| [`CHANGELOG.md`](../CHANGELOG.md) | Что изменилось в каждой версии (на английском) |
