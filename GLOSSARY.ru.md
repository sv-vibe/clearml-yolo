# Термины CY

[English](./GLOSSARY.md) · **Русский** · [Latviešu](./GLOSSARY.lv.md)

Сохраняйте ключи команд, имена полей и переменные окружения без изменений.

## Запуски и хранение данных

| Английский термин | Русский термин | Значение в CY |
| --- | --- | --- |
| <a id="workspace"></a>Workspace | рабочий каталог | Корневой каталог для записи файлов проекта. Задаётся через `CY_HOME`. |
| <a id="run-directory"></a>Run directory | каталог запуска | Каталог результатов одного эксперимента. |
| <a id="training-directory"></a>Training directory | каталог обучения | Каталог результатов штатного тренера, включая лучший checkpoint. |
| <a id="hydra-output-directory"></a>Hydra output directory | каталог Hydra | Собранная конфигурация и журнал Hydra для одного запуска. |
| <a id="runtime-scratch-directory"></a>Runtime scratch directory | временный каталог | Временные файлы и перехваченный вывод одного вызова. |
| <a id="write-containment-rule"></a>Write containment | правило записи внутри `CY_HOME` | Итоговый путь для записи файлов проекта должен находиться внутри рабочего каталога. |
| <a id="multirun-tag"></a>Multirun tag | тег multirun | Общий тег ClearML для заданий одного перебора параметров (sweep). |
| <a id="pipeline"></a>Pipeline / <a id="stage"></a>stage | пайплайн / этап | Эксперимент, который `cy` проводит в одной задаче, и отдельная операция в нём. |
| <a id="pipeline-outcome"></a>Pipeline outcome | итог пайплайна | Общий статус выполнения и статус каждого этапа. |

## Данные и модели

| Английский термин | Русский термин | Значение в CY |
| --- | --- | --- |
| <a id="ground-truth"></a>Ground truth | разметка | Входная разметка, включая строки для изображений без объектов. |
| <a id="image-without-objects"></a>Image without objects | изображение без объектов | Изображение, в строке разметки которого не указаны класс и координаты рамки. |
| <a id="clearml-dataset-reference"></a>ClearML dataset reference | ссылка на ClearML Dataset | Указатель на завершённый удалённый датасет. |
| <a id="prepared-dataset-copy"></a>Prepared dataset copy | рабочая копия датасета | Копия в кэше в формате штатного тренера. |
| <a id="detector-family"></a>Detector family | семейство моделей | Детекторы с общим backend и схемой конфигурации. |
| <a id="model-recipe"></a>Model recipe | конфигурация модели | Семейство, preset и настройки, которые можно повторно использовать в разных командах для одной модели. |
| <a id="model-provenance"></a>Model provenance | происхождение модели | Сведения, связывающие checkpoint с источником обучения. |
| <a id="checkpoint-descriptor"></a>Checkpoint descriptor | описание модели | Семейство, preset, классы и предобработка, привязанные к checkpoint. |
| <a id="model-identity"></a>Model identity | подпись модели | Название и источник модели в метаданных и нижнем колонтитуле книги. |
| <a id="model-reference"></a>Model reference | ссылка на модель | Указатель на одну из сторон сравнения. |
| <a id="output-model"></a>Output Model | выходная модель | Checkpoint, зарегистрированный в задаче ClearML. |
| <a id="weight-mirror"></a>Weight mirror | зеркало весов | Альтернативный источник загрузки зафиксированных файлов модели. |
| <a id="native-cache"></a>Native cache | родной кэш | Кэш, которым управляет библиотека модели. |
| <a id="batch-size-table"></a>Batch size table | таблица batch size | Редактируемые рекомендации по batch size для оборудования, модели и размера изображения. |
| <a id="transforms-profile"></a>Transforms profile | профиль | Выбор штатной или пользовательской аугментации при обучении. |
| <a id="augmentation-pipeline-file"></a>Augmentation pipeline file | файл пайплайна | Сериализованное преобразование Albumentations для обучения. |
| <a id="pipeline-snapshot"></a>Pipeline snapshot | снимок пайплайна | Зафиксированное содержимое аугментации, путь к источнику и контрольная сумма. |

## Оценка и публикация

| Английский термин | Русский термин | Значение в CY |
| --- | --- | --- |
| <a id="prediction-provenance"></a>Prediction provenance | файл `.provenance.json` | Контрольная сумма, способ именования изображений и доступная подпись модели для сохранённых предсказаний. |
| <a id="candidate-model"></a>Candidate model | модель-кандидат | Модель, которую сравнивают с baseline. |
| <a id="baseline"></a>Baseline | baseline | Эталонная модель, с которой CY сравнивает кандидата. |
| <a id="degraded-class"></a>Degraded class | деградация | Класс, для которого сравнение выявило значимое ухудшение. |
| <a id="threshold-calibration"></a>Threshold calibration / <a id="selected-confidence-thresholds"></a>selected thresholds | подбор порогов уверенности / подобранные пороги | Подбор рабочих порогов на валидационных данных и зафиксированный результат. |
| <a id="comparison-manifest"></a>Comparison manifest | манифест сравнения | Подписи моделей и пути к дашбордам для формирования отчётов. |
| <a id="dashboard"></a>Dashboard | дашборд | Таблица метрик модели для одного split. |
| <a id="training-example-count"></a>Training example count | число примеров train | Исходное число обучающих примеров для этого checkpoint и класса. |
| <a id="clearml-task"></a>ClearML task / <a id="configuration-object"></a>configuration object | задача ClearML / объект конфигурации | Запись эксперимента и прикреплённая к ней именованная конфигурация. |
| <a id="fiftyone-preflight"></a>FiftyOne preflight | предварительная проверка | Ограниченная по времени проверка backend визуализации. |
| <a id="run-key"></a>Run key | ключ запуска | Идентификатор полей запуска в FiftyOne, полученный из задачи. |
| <a id="publication-receipt"></a>Publication receipt | квитанция | Локальная запись, идентифицирующая публикацию, её датасет и поля. |
| <a id="tensorrt-engine"></a>TensorRT engine | движок TensorRT | Сериализованный движок инференса. |
| <a id="export-metadata"></a>Export metadata | метаданные экспорта | Сопутствующий файл, связывающий результат экспорта с контрольной суммой и требованиями к запуску. |
| <a id="optimization-profile"></a>Optimization profile | профиль размеров | Минимальные, оптимальные и максимальные поддерживаемые размерности входа. |
| <a id="reflink-clone"></a>Reflink clone | reflink-клон | Независимый файл с общими блоками данных и копированием при записи. |
