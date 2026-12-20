# cy-docs

[English](./cy-docs.md) · **Русский** · [Latviešu](./cy-docs.lv.md)

`cy-docs` показывает, где на этом хосте лежит документация установленной версии CY: каталог документации, её основные файлы и страницу каждой команды. С флагом `--agents-md` команда печатает указатель на документацию для файла `AGENTS.md` проекта, который читают ИИ-агенты (coding agent). Команда ничего не записывает и не обращается к ClearML и FiftyOne.

Документация входит в пакет и устанавливается вместе с ним, поэтому она всегда соответствует установленной версии.

## Примеры

```bash
cy-docs
```

Печатает каталог документации и путь к странице каждой команды.

```bash
cy-docs --agents-md >> AGENTS.md
```

Дописывает в `AGENTS.md` проекта раздел с указателем на документацию. Запись в файл выполняет командная оболочка: сама команда только печатает текст.

## Синтаксис и аргументы

```text
cy-docs [-h] [--agents-md]
```

| Аргумент | По умолчанию | Описание |
| --- | --- | --- |
| `--agents-md` | выключен | Вместо списка страниц напечатать раздел для `AGENTS.md` проекта. |
| `-h`, `--help` | — | Показать справку и выйти. |

## Как это работает

1. Команда ищет документацию в каталоге `_documentation` внутри установленного пакета `clearml_yolo`. При [установке из исходного кода](../installation.ru.md#установка-из-исходного-кода) пакет работает из клона репозитория, и документация берётся из корня этого клона.
2. Каталог документации повторяет корень репозитория, поэтому относительные ссылки между страницами работают:

   | Путь | Содержимое |
   | --- | --- |
   | `docs/` | [Руководство пользователя](../README.ru.md) на английском, русском и латышском языках. |
   | `README.md` | Краткое описание и первый запуск. |
   | `GLOSSARY.md` | [Глоссарий](../../GLOSSARY.ru.md) терминов CY. |
   | `DOCS.md` | Справочник поведения команд на английском языке: значения по умолчанию, отклоняемые ключи, тексты сообщений. |
   | `DECISIONS.md` | Архитектурные решения (на английском). |
   | `CHANGELOG.md` | История версий. |
   | `examples/` | Готовые файлы примеров, например пайплайны аугментации (augmentation). |

3. Справка `--help` каждой команды CY заканчивается путём к её странице и строкой `Every page: cy-docs`. Справка действия `cy-queue`, например `cy-queue submit --help`, называет страницу этого действия. Девять команд Hydra печатают справку через свой консольный вывод, который заменяет UUID и шестнадцатеричные идентификаторы длиной 32, 40 или 64 символа метками вида `[reference]`. Если путь к каталогу установки содержит такой идентификатор, возьмите точный путь из вывода `cy-docs`.
4. С `--agents-md` команда печатает раздел на английском языке: правило прочитать страницу команды перед её запуском и таблицу всех команд CY с назначением каждой. В тексте нет абсолютных путей и номера версии: он одинаков на всех хостах, и его можно хранить в репозитории проекта. Путь к документации агент получает, запустив `cy-docs`. Если после обновления CY набор команд изменился, замените раздел новым выводом команды.

## Результат

stdout содержит каталог документации, её основные файлы и страницу каждой команды:

```text
Documentation of cy-training-pipelines 0.57.0
Root: /workspace/project/.venv/lib/python3.12/site-packages/clearml_yolo/_documentation
Manual index (English): /workspace/project/.venv/lib/python3.12/site-packages/clearml_yolo/_documentation/docs/README.md
Reference (English): /workspace/project/.venv/lib/python3.12/site-packages/clearml_yolo/_documentation/DOCS.md
Glossary: /workspace/project/.venv/lib/python3.12/site-packages/clearml_yolo/_documentation/GLOSSARY.md
Decisions: /workspace/project/.venv/lib/python3.12/site-packages/clearml_yolo/_documentation/DECISIONS.md
Changelog: /workspace/project/.venv/lib/python3.12/site-packages/clearml_yolo/_documentation/CHANGELOG.md
Examples: /workspace/project/.venv/lib/python3.12/site-packages/clearml_yolo/_documentation/examples

Command pages:
cy                   /workspace/project/.venv/lib/python3.12/site-packages/clearml_yolo/_documentation/docs/commands/cy.md
cy-train             /workspace/project/.venv/lib/python3.12/site-packages/clearml_yolo/_documentation/docs/commands/cy-train.md
...
```

Справка команды заканчивается так (у девяти команд Hydra после этих строк идёт строка `Use --hydra-help to view Hydra specific help`):

```text
Documentation: /workspace/project/.venv/lib/python3.12/site-packages/clearml_yolo/_documentation/docs/commands/cy-train.md
Every page: cy-docs
```

### Коды завершения

| Код | Значение |
| --- | --- |
| `0` | Список страниц или раздел для `AGENTS.md` напечатан. |
| `1` | Вместе с пакетом не установлена документация. |
| `2` | Ошибка аргументов. |

## Частые ошибки

```text
No documentation is installed with cy-training-pipelines. Read https://github.com/sv-vibe/clearml-yolo/blob/v0.57.0/docs/README.md
```

Пакет установлен из сборки, в которую не вошла документация. Сообщение выводится в stderr и называет адрес документации той же версии в репозитории. В этом случае справка `--help` команд называет адрес страницы вместо пути. Установите пакет из PyPI, см. [Установка и окружение](../installation.ru.md). `cy-docs --agents-md` работает и без установленной документации.

## См. также

- [Указатель документации](../README.ru.md)
- [Установка и окружение](../installation.ru.md)
- [Глоссарий](../../GLOSSARY.ru.md)
