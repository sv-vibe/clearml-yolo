# Документация cy-queue

[English](./README.md) · **Русский** · [Latviešu](./README.lv.md)

Очередь запускает задания `cy` и `cy-train`, когда на хосте освобождаются запрошенные GPU.

```bash
cy-queue config
cy-queue worker  # в отдельном терминале
cy-queue submit --gpus 1 -- ground_truth=data/ground_truth.csv
cy-queue list
```

## С чего начать

- [Документация CY](../README.ru.md) — команды обучения и оценки, форматы данных и конфигурация.
- [Подготовка хоста](setup.ru.md) — установка в составе CY, `queue.toml`, выбор каталогов, несколько пользователей, обновление.
- [Глоссарий](GLOSSARY.ru.md) — термины очереди и их русские названия.

## Команды

- [`cy-queue config`](commands/config.ru.md) — печатает настройки очереди; глобальный флаг `--root`.
- [`cy-queue submit`](commands/submit.ru.md) — ставит в очередь команду CY или Hydra sweep.
- [`cy-queue worker`](commands/worker.ru.md) — запускает ваши задания на GPU хоста.
- [`cy-queue list` и `tui`](commands/list.ru.md) — состояния заданий, причины ожидания, интерактивный вид.
- [`cy-queue move`, `cancel`, `recover`, `archive`, `restore`](commands/jobs.ru.md) — управление поставленными заданиями.
- [`cy-queue gpu`](commands/gpu.ru.md) — список GPU, [удержание (hold)](GLOSSARY.ru.md), освобождение GPU.

## Справочник

- [Конфигурация](configuration.ru.md) — поиск файла, ключи `[queue]`, переменные окружения, ошибки конфигурации.
- [Состояние на диске](state.ru.md) — каталоги очереди, журналы и файлы статуса заданий, что можно удалять.
- [Формат вывода `--json`](formats/json.ru.md) — записи, которые печатает каждая подкоманда с `--json`.

## Сценарии

- [Сценарии](scenarios.ru.md) — первый запуск, sweep и управление очередью, восстановление после сбоя.
