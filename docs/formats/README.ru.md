# Форматы файлов

[English](./README.md) · **Русский** · [Latviešu](./README.lv.md)

Здесь описаны файлы, которые команды `cy` читают и записывают. Откройте страницу формата, когда готовите входные данные или разбираете результат запуска.

| Формат | Что это |
| --- | --- |
| [Разметка](ground-truth.ru.md) ([ground truth](../../GLOSSARY.ru.md)) | CSV с рамками (bounding box) объектов, путями к изображениям и split; пишет `cy-ground-truth` или вы сами; вход для обучения, предсказаний, валидации, метрик, сравнения и экспорта |
| [Предсказания](predictions.ru.md) | CSV, который пишут `cy-predict`, `cy-val`, `cy-compare` и этап ([stage](../../GLOSSARY.ru.md)) предсказаний `cy`, и файл `.provenance.json` рядом с ним; вход для `cy-metrics` |
| [Датасеты](datasets.ru.md) | YAML-описание YOLO-датасета для `cy-ground-truth`, ключи `dataset_format` и `dataset_cache_dir`, рабочая копия датасета ([prepared dataset copy](../../GLOSSARY.ru.md)) для обучения |
| [Книги Excel](workbooks.ru.md) | Книги Excel (workbook) метрик, отчёта и сравнения, их листы, подпись модели ([model identity](../../GLOSSARY.ru.md)) внизу и файлы рядом с ними |
| [Таблица batch size](batch-table.ru.md) ([batch size table](../../GLOSSARY.ru.md)) | Редактируемый YAML с batch size на GPU, из которого обучение берёт batch, когда он не задан |
