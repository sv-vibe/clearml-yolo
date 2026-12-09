# clearml-yolo

clearml-yolo (CY) — набор консольных команд для обучения (training) детекторов объектов, предсказаний (predictions), метрик, сравнения (comparison) моделей, отчётов (report) и экспорта (export). Каждый запуск команды Hydra выполняется в задаче ClearML (task); команды `cy`, `cy-predict` и `cy-metrics` также публикуют разметку ([ground truth](GLOSSARY.md#ground-truth)) и предсказания в FiftyOne, а ошибка FiftyOne не влияет на код завершения (см. [Публикация в ClearML и FiftyOne](docs/publication.md)). Поддерживаются семейства моделей ([detector family](GLOSSARY.md#detector-family)) Ultralytics YOLO, DEIMv2, RF-DETR, Faster R-CNN и FCOS.

## Команды

| Команда | Назначение |
| --- | --- |
| [`cy`](docs/commands/cy.md) | Весь пайплайн ([pipeline](GLOSSARY.md#pipeline)): обучение, предсказания, метрики, сравнение и отчёт в одном запуске |
| [`cy-train`](docs/commands/cy-train.md) | Обучение |
| [`cy-predict`](docs/commands/cy-predict.md) | Предсказания готовыми весами (weights) |
| [`cy-val`](docs/commands/cy-val.md) | Валидация (validation) готовых весов |
| [`cy-metrics`](docs/commands/cy-metrics.md) | Метрики по готовым предсказаниям |
| [`cy-compare`](docs/commands/cy-compare.md) | Сравнение модели-кандидата ([candidate model](GLOSSARY.md#candidate-model)) с [baseline](GLOSSARY.md#baseline) |
| [`cy-report`](docs/commands/cy-report.md) | Отчёты по результатам сравнения |
| [`cy-ground-truth`](docs/commands/cy-ground-truth.md) | CSV разметки из YOLO-датасета |
| [`cy-export`](docs/commands/cy-export.md) | Экспорт Faster R-CNN в ONNX и TensorRT |
| [`cy-queue`](docs/queue/README.md) | Постановка заданий в очередь и управление GPU |
| [`cy-init-config`](docs/commands/cy-init-config.md) | Локальное дерево конфигурации (configuration) |
| [`cy-dedup`](docs/commands/cy-dedup.md) | Дедупликация файлов кэша (cache) |
| [`cy-download-weights`](docs/commands/cy-download-weights.md) | Заранее скачивает веса и исходники моделей |
| [`cy-batch-estimate`](docs/commands/cy-batch-estimate.md) | Оценка batch size на GPU |
| [`cy-docs`](docs/commands/cy-docs.md) | Где лежит документация установленной версии и указатель на неё для `AGENTS.md` |

Первые девять команд настраиваются override вида `key=value`, см. [Конфигурация](docs/configuration/README.md). Остальные шесть принимают обычные флаги.

## Установка

Пакет `cy-training-pipelines` публикуется в PyPI, требует Python `>=3.12.13,<3.14` и включает все семейства моделей. Все зависимости, включая `digital-metrics`, `digital-report-generator` и `detection-dataset-contract`, устанавливаются из PyPI. Модули Python по-прежнему называются `clearml_yolo` и `cy_queue`, команды — `cy*`. [Подготовка окружения](docs/installation.md#установка-из-исходного-кода)

```bash
uv venv --python 3.12
uv pip install "torch-hungarian==0.1.0rc0" cy-training-pipelines
source .venv/bin/activate
```

Рабочий каталог ([workspace](GLOSSARY.md#workspace), `CY_HOME`), переменные окружения (environment variable) и учётные данные ClearML и FiftyOne описаны в разделе [Установка и окружение](docs/installation.md).

## Первый запуск

Запускайте команды из каталога с `data/dataset.yaml`, описывающим YOLO-датасет. Адрес сервера ClearML и ключи доступа задаются в `~/clearml.conf` или переменными окружения, см. [Установка и окружение](docs/installation.md#учётные-данные).

```bash
export CY_HOME="$PWD"
cy-init-config configs
cy-ground-truth data_yaml=data/dataset.yaml output=data/ground_truth.csv clearml.project_name=my-project clearml.task_name=my-run
cy --config-dir configs --config-name cy ground_truth=data/ground_truth.csv clearml.project_name=my-project clearml.task_name=my-run
```

Команды создают локальное дерево конфигурации, строят CSV разметки из YOLO-датасета и запускают весь пайплайн. Что делает каждый шаг и что он оставляет, описано в разделе [Сценарии](docs/scenarios.md#1-первый-запуск).

## Лицензии весов

Предобученные веса распространяются под лицензиями своих авторов: Ultralytics YOLO — AGPL-3.0, DEIMv2 — только некоммерческое использование, DINOv3 — отдельное соглашение Meta. Подробнее — в разделе [Лицензии весов](docs/configuration/model.md#лицензии-весов).

**Built with DINOv3.**

## Документация

- [Указатель документации](docs/README.md)
- Документация входит в пакет: [`cy-docs`](docs/commands/cy-docs.md) печатает её путь на хосте, а `--help` каждой команды называет страницу этой команды. Для ИИ-агентов (coding agent) `cy-docs --agents-md` печатает указатель для `AGENTS.md` проекта.
- [Глоссарий](GLOSSARY.md)
