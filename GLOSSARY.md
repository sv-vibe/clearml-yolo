# CY terminology

**English** · [Русский](./GLOSSARY.ru.md) · [Latviešu](./GLOSSARY.lv.md)

Keep CLI keys, field names and environment variables unchanged in every language.

## Runs and storage

| Term | Russian | Latvian | Meaning in CY |
| --- | --- | --- | --- |
| <a id="workspace"></a>Workspace | рабочий каталог | Darba direktorija | Root for project writes, selected by `CY_HOME`. |
| <a id="run-directory"></a>Run directory | каталог запуска | Palaišanas direktorija | Directory for one experiment's outputs. |
| <a id="training-directory"></a>Training directory | каталог обучения | Apmācības direktorija | Directory for native trainer outputs, including the best checkpoint. |
| <a id="hydra-output-directory"></a>Hydra output directory | каталог Hydra | Hydra izvades direktorija | Composed configuration and Hydra log for a launch. |
| <a id="runtime-scratch-directory"></a>Runtime scratch directory | временный каталог | Pagaidu direktorija | Per-invocation temporary files and captured output. |
| <a id="write-containment-rule"></a>Write containment | правило записи внутри `CY_HOME` | Rakstīšanas ierobežojums | A project write must resolve inside the workspace. |
| <a id="multirun-tag"></a>Multirun tag | тег multirun | Multirun birka | Shared ClearML tag identifying the jobs of one sweep. |
| <a id="pipeline"></a>Pipeline / <a id="stage"></a>stage | пайплайн / этап | Apstrādes process / posms | The experiment that `cy` runs in one task / one operation in that experiment. |
| <a id="pipeline-outcome"></a>Pipeline outcome | итог пайплайна | Apstrādes rezultāts | Overall and per-stage status of a pipeline. |

## Data and models

| Term | Russian | Latvian | Meaning in CY |
| --- | --- | --- | --- |
| <a id="ground-truth"></a>Ground truth | разметка | Anotācijas | Input annotations, including rows for images without objects. |
| <a id="image-without-objects"></a>Image without objects | изображение без объектов | Attēls bez objektiem | Image represented by a ground truth row with empty class and box coordinates. |
| <a id="clearml-dataset-reference"></a>ClearML dataset reference | ссылка на ClearML Dataset | Atsauce uz ClearML datu kopu | Selector for a finalized remote dataset. |
| <a id="prepared-dataset-copy"></a>Prepared dataset copy | рабочая копия датасета | Datu kopas darba kopija | Cached representation for a native trainer. |
| <a id="detector-family"></a>Detector family | семейство моделей | Modeļu saime | Detectors sharing a backend and configuration schema. |
| <a id="model-recipe"></a>Model recipe | конфигурация модели | Modeļa konfigurācija | The detector family, preset and configurable settings that can be reused across commands for that model. |
| <a id="model-provenance"></a>Model provenance | происхождение модели | Modeļa izcelsme | Evidence connecting the checkpoint to its training source. |
| <a id="checkpoint-descriptor"></a>Checkpoint descriptor | описание модели | Kontrolpunkta apraksts | Detector family, preset, classes and preprocessing bound to a checkpoint. |
| <a id="model-identity"></a>Model identity | подпись модели | Modeļa identitāte | Model label and source preserved in workbook metadata and footer. |
| <a id="model-reference"></a>Model reference | ссылка на модель | Atsauce uz modeli | Selector for one side of a comparison. |
| <a id="output-model"></a>Output Model | выходная модель | Izvades modelis | Checkpoint registered with the ClearML task. |
| <a id="weight-mirror"></a>Weight mirror | зеркало весов | Svaru spoguļserveris | Alternative download source for pinned model assets. |
| <a id="native-cache"></a>Native cache | родной кэш | Iebūvētā kešatmiņa | Cache managed by the model library. |
| <a id="batch-size-table"></a>Batch size table | таблица batch size | Paketes lieluma tabula | Editable batch recommendations by hardware, model and image size. |
| <a id="transforms-profile"></a>Transforms profile | профиль | Pārveidojumu profils | Selection of native or custom training augmentation. |
| <a id="augmentation-pipeline-file"></a>Augmentation pipeline file | файл пайплайна | Datu papildināšanas fails | Serialized Albumentations training transform. |
| <a id="pipeline-snapshot"></a>Pipeline snapshot | снимок пайплайна | Pārveidojumu momentuzņēmums | Frozen augmentation content with its source path and digest. |

## Evaluation and publication

| Term | Russian | Latvian | Meaning in CY |
| --- | --- | --- | --- |
| <a id="prediction-provenance"></a>Prediction provenance | файл `.provenance.json` | Prognožu izcelsme | Digest, image naming mode and available model identity for saved predictions. |
| <a id="candidate-model"></a>Candidate model | модель-кандидат | Kandidātmodelis | Model evaluated against the baseline. |
| <a id="baseline"></a>Baseline | baseline | Atsauces modelis | Reference model against which CY evaluates the candidate. |
| <a id="degraded-class"></a>Degraded class | деградация | Klase ar pasliktinājumu | Class flagged by the comparison for a significant decline. |
| <a id="threshold-calibration"></a>Threshold calibration / <a id="selected-confidence-thresholds"></a>selected thresholds | подбор порогов уверенности / подобранные пороги | Sliekšņu kalibrēšana / izvēlētie sliekšņi | Fitting operating thresholds on validation data / the frozen result. |
| <a id="comparison-manifest"></a>Comparison manifest | манифест сравнения | Salīdzinājuma manifests | Per-model identities and dashboard locations used to render reports. |
| <a id="dashboard"></a>Dashboard | дашборд | Metriku tabula | Table of model metrics for a split. |
| <a id="training-example-count"></a>Training example count | число примеров train | Apmācības piemēru skaits | Original training population for the checkpoint and class. |
| <a id="clearml-task"></a>ClearML task / <a id="configuration-object"></a>configuration object | задача ClearML / объект конфигурации | ClearML uzdevums / konfigurācijas objekts | Experiment record / named configuration attached to it. |
| <a id="fiftyone-preflight"></a>FiftyOne preflight | предварительная проверка | FiftyOne sākotnējā pārbaude | Bounded probe of the visualization backend. |
| <a id="run-key"></a>Run key | ключ запуска | Palaišanas atslēga | Task-derived identifier for the run's fields in FiftyOne. |
| <a id="publication-receipt"></a>Publication receipt | квитанция | Publicēšanas apliecinājums | Local record identifying a publication, its dataset and fields. |
| <a id="tensorrt-engine"></a>TensorRT engine | движок TensorRT | TensorRT dzinis | Serialized inference engine. |
| <a id="export-metadata"></a>Export metadata | метаданные экспорта | Eksporta metadati | Sidecar binding an exported artifact to its digest and runtime contract. |
| <a id="optimization-profile"></a>Optimization profile | профиль размеров | Optimizācijas profils | Minimum, optimum and maximum supported input shapes. |
| <a id="reflink-clone"></a>Reflink clone | reflink-клон | Reflink kopija | Independent file sharing data blocks through copy-on-write. |
