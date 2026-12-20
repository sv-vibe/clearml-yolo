# cy-queue config

[English](./config.md) · **Русский** · [Latviešu](./config.lv.md)

`cy-queue config` печатает настройки очереди, с которыми будет работать `cy-queue`. Запускайте её, чтобы проверить файл `queue.toml` и флаг `--root` до первого задания. Команда только читает: каталоги и файлы не создаёт, хост не привязывает, worker и задания не запускает. Кроме самого файла она проверяет то, от чего зависят остальные подкоманды: [привязку хоста](../setup.ru.md#привязка-хоста-к-каталогу-координации) и режимы уже существующих каталогов.

## Примеры

Проверить конфигурацию:

```bash
cy-queue config
```

Получить настройки в JSON:

```bash
cy-queue config --json
```

Проверить, какой каталог очереди (queue root) выберет флаг `--root`:

```bash
cy-queue --root /srv/cy-queue config
```

## Синтаксис и аргументы

```text
cy-queue [--root ROOT] config [-h] [--json]
```

| Аргумент | По умолчанию | Описание |
| --- | --- | --- |
| `--root ROOT` | `root` из `queue.toml` | Глобальный флаг: заменяет [каталог очереди (queue root)](../GLOSSARY.ru.md) для этого вызова. Абсолютный путь. Пишется до подкоманды. |
| `--json` | выключен | Печатать настройки одним JSON-объектом. |
| `-h`, `--help` | — | Показать справку и выйти. |

## Как это работает

1. Команда находит файл конфигурации (порядок поиска — в [конфигурации](../configuration.ru.md)) и читает раздел `[queue]`.
2. Если указан `--root`, он заменяет `root` из файла.
3. Команда проверяет, что пути абсолютные и, если каталоги уже существуют, что это каталоги, и проверяет файловую систему [каталога координации (coordination root)](../GLOSSARY.ru.md).
4. Команда читает системный файл `/etc/clearml-yolo/queue.toml`, если он есть, и определяет [каталог привязки](../setup.ru.md#каталог-привязки).
5. Если каталог очереди, каталог координации или каталог привязки уже существуют, команда проверяет, что в них могут писать все пользователи очереди ([правила](../setup.ru.md#несколько-пользователей-на-одном-хосте)). Режимы она не меняет.
6. Команда читает [привязку хоста (host binding)](../GLOSSARY.ru.md). Если хост привязан к другому каталогу координации, команда завершается с той же ошибкой, что и остальные подкоманды. Затем печатает результат.

Каталог очереди и каталог координации команда не создаёт: если их нет, `config` всё равно печатает настройки, а каталоги после этого так и не появляются. Другие подкоманды, например `list`, создают каталог очереди при первом запуске. Хост к каталогу координации команда не привязывает: для непривязанного хоста она печатает `host binding: unbound`.

## Результат

Без `--json` команда печатает восемь строк:

```text
name: my-queue
root: /srv/cy-queue
coordination root: /var/lib/cy-queue
config path: /home/user/.config/clearml-yolo/queue.toml
root source: config
max used memory gib: 2.0
binding root: /tmp/clearml-yolo-queue
host binding: bound
```

| Строка | Значение |
| --- | --- |
| `name` | Имя очереди, ключ `name`. |
| `root` | Каталог очереди: из `--root`, если он указан, иначе ключ `root`. |
| `coordination root` | Каталог координации, ключ `coordination_root`. |
| `config path` | Какой файл конфигурации прочитан. |
| `root source` | Откуда взят `root`: `config` — из файла, `--root` — из флага. |
| `max used memory gib` | [Порог занятой памяти (memory admission threshold)](../GLOSSARY.ru.md), ключ `max_used_memory_gib`. |
| `binding root` | [Каталог привязки](../setup.ru.md#каталог-привязки): `binding_root` из системного файла `/etc/clearml-yolo/queue.toml`, а без него `/tmp/clearml-yolo-queue`. |
| `host binding` | Состояние привязки хоста: `bound` — хост привязан к этому `coordination_root`; `unbound` — хост ещё не привязан, его привяжет первый вызов другой подкоманды. При привязке к другому каталогу команда завершается с ошибкой и настройки не печатает. |

Пути печатаются в абсолютном виде и как есть, и в тексте, и в `--json`: их можно скопировать. В текстовом выводе только `name` проходит через замены текстовых полей (см. [формат JSON](../formats/json.ru.md)); например, 64-символьный шестнадцатеричный токен в имени печатается как `<redacted>`. Сообщения об ошибках (`cy-queue: ...`) проходят через эти замены, как и у других подкоманд.

С `--json` команда печатает объект с ключами `name`, `root`, `coordination_root`, `config_path`, `root_source`, `max_used_memory_gib`, `binding_root` и `host_binding` (см. [формат JSON](../formats/json.ru.md)).

### Флаг `--root`

`--root` — глобальный флаг: его принимают все подкоманды, и он стоит до имени подкоманды (`cy-queue --root /srv/cy-queue list`). После имени подкоманды флаг не принимается: `cy-queue config --root /srv/cy-queue` завершается с кодом `2` и сообщением `unrecognized arguments`. С ним `root source` равен `--root`:

```text
$ cy-queue --root /srv/cy-queue config
root: /srv/cy-queue
root source: --root
```

Остальные строки не меняются. Каталог координации флаг не заменяет. Подробности и связь с `CY_QUEUE_ROOT` — в [конфигурации](../configuration.ru.md).

### Коды завершения

| Код | Когда |
| --- | --- |
| `0` | Настройки прочитаны и напечатаны. |
| `1` | Конфигурация отсутствует или неверна, `--root` задан относительным путём, хост привязан к другому каталогу координации, существующий каталог недоступен другим пользователям очереди или неверен системный файл; сообщение начинается с `cy-queue:`, stdout пуст. |
| `2` | Ошибка аргументов командной строки, например `--root` после имени подкоманды. |

## Частые ошибки

Ошибки печатаются в stderr одной строкой вида:

```text
cy-queue: Queue configuration is missing: /home/user/.config/clearml-yolo/queue.toml. ...
cy-queue: Invalid queue configuration: expected [queue] with name, root and coordination_root; ...
cy-queue: --root must be an absolute path
cy-queue: Host coordination is already bound to /var/lib/cy-queue, not /var/lib/other; set coordination_root to the bound location
cy-queue: Queue root /srv/cy-queue has mode 0755: only its owner can write to it; every queue user needs it shared, so its owner or an administrator runs: chmod 1777 /srv/cy-queue
```

`--root must be an absolute path` — в `--root` указан относительный путь. Укажите абсолютный.

`Host coordination is already bound to ...` — хост привязан к другому каталогу координации. Укажите в `coordination_root` привязанный каталог из сообщения, см. [привязку хоста](../setup.ru.md#привязка-хоста-к-каталогу-координации).

`... has mode ...` и `... is not writable by this user` — существующий каталог очереди, каталог координации или каталог привязки недоступен другим пользователям очереди или вам. Режимы и исправление описаны в [подготовке хоста](../setup.ru.md#несколько-пользователей-на-одном-хосте).

Полный список сообщений, их причины и ключи — в [конфигурации](../configuration.ru.md).

## См. также

- [Конфигурация](../configuration.ru.md) — ключи `queue.toml` и переменные окружения.
- [Подготовка хоста](../setup.ru.md).
- [Формат JSON](../formats/json.ru.md).
- [`cy-queue submit`](submit.ru.md).
