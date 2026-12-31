# Группа `model`

[English](./model.md) · **Русский** · [Latviešu](./model.lv.md)

Группа конфигурации (config group) `model` выбирает семейство моделей ([detector family](../../GLOSSARY.ru.md)) и его архитектуру, а для DEIMv2, D-FINE, RF-DETR, Faster R-CNN и FCOS также задаёт параметры обучения (`model.train`) и предсказания (`model.predict`). Группа есть у `cy`, `cy-train`, `cy-predict`, `cy-val`, `cy-compare` и `cy-export`.

## Выбор модели

Модель выбирается одной строкой Hydra `model=<backend>/<preset>`:

```bash
cy-train model=rfdetr/small ground_truth=data/ground_truth.csv
cy-train model=fasterrcnn/resnet50_fpn model.train.epochs=50 model.train.device=0 ground_truth=data/ground_truth.csv
cy-predict model=deimv2/s weights=weights/best.pt model_label=my-model ground_truth=data/ground_truth.csv
```

Ultralytics YOLO выбирается как `model=ultralytics` (без `/preset`); это значение по умолчанию у всех команд, кроме `cy-export`, где по умолчанию `model=fasterrcnn/resnet50_fpn`. Несуществующий выбор Hydra отклоняет до запуска:

```text
hydra.errors.MissingConfigException: In 'train': Could not find 'model/rfdetr/foo'
```

Посмотреть итоговые значения группы без запуска:

```bash
cy-train --cfg job model=rfdetr/nano
```

## Ключи верхнего уровня

| Ключ | По умолчанию | Описание |
| --- | --- | --- |
| `backend` | `ultralytics` | Семейство: `ultralytics`, `deimv2`, `dfine`, `rfdetr`, `fasterrcnn`, `fcos`. Задаётся выбором `model=...`. |
| `preset` | `default` | Архитектура внутри семейства, из таблицы ниже. Определяет `model.train.imgsz` по умолчанию. Для `ultralytics` единственный preset — `default`. |
| `source_dir` | `null` | Только DEIMv2 и D-FINE: каталог с исходниками выбранного семейства нужной ревизии. `null` — CY сам скачивает и распаковывает утверждённую ревизию. Для других семейств удалите ключ целиком, даже если он равен `null`. |
| `train` | см. ниже | Параметры обучения, таблица `model.train`. |
| `predict` | см. ниже | Параметры предсказания, таблица `model.predict`. |

## Список preset

Значение в столбце «`imgsz`» становится `model.train.imgsz` по умолчанию.

| Выбор | `imgsz` | Семейство |
| --- | --- | --- |
| `deimv2/s` | 640 | DEIMv2 |
| `deimv2/m` | 640 | DEIMv2 |
| `deimv2/l` | 640 | DEIMv2 |
| `deimv2/x` | 640 | DEIMv2 |
| `dfine/n` | 640 | D-FINE |
| `dfine/s` | 640 | D-FINE |
| `dfine/m` | 640 | D-FINE |
| `dfine/l` | 640 | D-FINE |
| `dfine/x` | 640 | D-FINE |
| `rfdetr/nano` | 384 | RF-DETR |
| `rfdetr/small` | 512 | RF-DETR |
| `rfdetr/medium` | 576 | RF-DETR |
| `rfdetr/large` | 704 | RF-DETR |
| `fasterrcnn/resnet50_fpn` | 800 | Faster R-CNN, backbone ResNet-50 FPN |
| `fasterrcnn/resnet101_fpn` | 800 | Faster R-CNN, backbone ResNet-101 FPN |
| `fasterrcnn/convnext_tiny` | 800 | Faster R-CNN, backbone ConvNeXt-Tiny |
| `fasterrcnn/swin_tiny` | 800 | Faster R-CNN, backbone Swin-Tiny |
| `fasterrcnn/dinov2_small` | 800 | Faster R-CNN, backbone DINOv2-Small |
| `fasterrcnn/dinov3_small` | 800 | Faster R-CNN, backbone DINOv3-Small |
| `fcos/resnet50_fpn` | 800 | FCOS, backbone ResNet-50 FPN |
| `fcos/resnet101_fpn` | 800 | FCOS, backbone ResNet-101 FPN |
| `fcos/convnext_tiny` | 800 | FCOS, backbone ConvNeXt-Tiny |
| `fcos/swin_tiny` | 800 | FCOS, backbone Swin-Tiny |
| `fcos/dinov2_small` | 800 | FCOS, backbone DINOv2-Small |
| `fcos/dinov3_small` | 800 | FCOS, backbone DINOv3-Small |

## Лицензии весов

Лицензии у предобученных весов разные: Ultralytics YOLO — AGPL-3.0, DEIMv2 — только некоммерческое использование, D-FINE — Apache-2.0, DINOv3 — отдельное соглашение Meta с ограничениями. Тексты лицензий лежат в архивах весов, которые скачивает [`cy-download-weights`](../commands/cy-download-weights.ru.md), в каталоге `LICENSES/`.

**Built with DINOv3.** Backbone DINOv3 распространяется в неизменённом формате конвертации timm, с исходной конфигурацией и метаданными ревизии.

## Ultralytics YOLO: настройки в других группах

При `model=ultralytics` ключи `model.train` и `model.predict` не действуют. Обучение настраивается в группе [`ultralytics`](ultralytics.ru.md), предсказание — в [`ultralytics_predict`](ultralytics-predict.ru.md). Даже значение по умолчанию в чужой группе останавливает команду до создания задачи. Например, при загрузке YAML с `model.train.epochs: 100` для YOLO:

```text
ValueError: model.train.epochs is inactive for ultralytics
```

Для других семейств обе группы YOLO должны отсутствовать. Пустая группа (`{}` или `null`) также вызовет ошибку. Например, для FCOS с настройкой `ultralytics.epochs`:

```text
ValueError: ultralytics.epochs is inactive for fcos/swin_tiny; use model.train instead
```

Конфигурацию выбранного семейства можно использовать в разных командах. Например, файл FCOS с `model.train.epochs=100` подходит и для `cy-predict`: команда использует настройки `model.predict`.

## `model.train`

Ключи обучения для DEIMv2, D-FINE, RF-DETR, Faster R-CNN и FCOS. Неизвестный ключ отклоняется.

| Ключ | По умолчанию | Описание |
| --- | --- | --- |
| `device` | `null` | Устройство: `cpu`, строка CUDA (`cuda`, `cuda:0`), один индекс GPU или список индексов. `null` — `cuda`, если GPU доступен, иначе `cpu`. DEIMv2, D-FINE и RF-DETR в одном процессе принимают только одно устройство: `DEIMv2 multi-device execution is unsupported by this adapter`. Список из нескольких индексов запускает по одному процессу обучения на GPU; у DEIMv2, D-FINE, Faster R-CNN и FCOS таймаут группы процессов NCCL — 120 секунд. Если процессы не завершились за 30 суток, CY их останавливает и обучение падает с ошибкой `Native distributed training timeout: ...`. |
| `epochs` | `100` | Число эпох, целое больше 0. |
| `batch` | `4` | Глобальный batch size, целое больше 0. `null` — значение берётся из [таблицы batch size](../formats/batch-table.ru.md) ([batch size table](../../GLOSSARY.ru.md)) для текущего GPU. При обучении на нескольких GPU batch size должен делиться на число устройств. |
| `imgsz` | из preset | Размер входа: целое больше 0 или пара `[высота, ширина]`. RF-DETR: только целое, кратное 32. DEIMv2 и D-FINE: обе стороны кратны 32 и не меньше 128, для обучения — квадрат. |
| `workers` | `4` | Число процессов загрузки данных; `0` — загрузка в основном процессе. |
| `lr` | `0.0001` | Начальная скорость обучения, больше 0. Для D-FINE скорость backbone меняется пропорционально. |
| `weight_decay` | `0.0001` | Коэффициент регуляризации весов, не меньше 0. |
| `seed` | `0` | Целочисленный seed обучения и аугментации. |
| `pretrained` | `true` | Начинать с предобученных весов (см. «Как выбираются веса»). При `false` CY не скачивает предобученные веса. Явно заданные веса используются. |
| `weights` | `null` | Локальный checkpoint для дообучения. Если задан, автоматическая подготовка весов не выполняется. Файл должен существовать. |
| `backbone_weights` | `null` | Локальные веса backbone для DEIMv2, D-FINE, Faster R-CNN и FCOS. Для RF-DETR используйте `weights` и опустите `backbone_weights`, в том числе при `null`. |
| `amp` | `true` | Смешанная точность. У DEIMv2, D-FINE, Faster R-CNN и FCOS включается только на CUDA. |
| `grad_accum_steps` | `1` | Число шагов накопления градиента, больше 0. Для DEIMv2 и D-FINE шаг фиксирован, поэтому ключ должен отсутствовать. |
| `use_ema` | `true` | Экспоненциальное усреднение весов (EMA). |
| `augmentation` | `null` | Отключаемые встроенные аугментации семейства. Заполняется автоматически при `transforms=albumentations`, см. [группу `transforms`](transforms.ru.md). При профиле ([transforms profile](../../GLOSSARY.ru.md)) `default` должно быть `null`, иначе: `model.train.augmentation requires transforms=albumentations`. |

## `model.predict`

Ключи предсказания для DEIMv2, D-FINE, RF-DETR, Faster R-CNN и FCOS. Действуют в командах, которые строят предсказания этими семействами.

| Ключ | По умолчанию | Описание |
| --- | --- | --- |
| `device` | `null` | Устройство предсказания, задаётся независимо от `model.train.device`. `null` — `cuda`, если GPU доступен, иначе `cpu`. Предсказание выполняется на одном устройстве; список из нескольких индексов отклоняется. |
| `batch` | `1` | Число изображений в batch, целое больше 0. |
| `imgsz` | `null` | Размер входа; `null` — размер, записанный в checkpoint при обучении. RF-DETR: целое, кратное 32. DEIMv2 и D-FINE: стороны кратны 32 и не меньше 128. |
| `conf` | `0.001` | Порог уверенности (confidence threshold) сохраняемых детекций, от 0 до 1. Низкий порог оставляет запас для последующего выбора порога по метрикам. |
| `iou` | `0.7` | Порог IoU подавления пересекающихся рамок (bounding box), больше 0 и не больше 1. Faster R-CNN и FCOS используют его для NMS. Для DEIMv2, D-FINE и RF-DETR ключ должен отсутствовать. |
| `max_det` | `300` | Максимум детекций на изображение, целое больше 0. |
| `half` | `false` | FP16 при предсказании. Faster R-CNN и FCOS: только на CUDA (`Torchvision half inference requires CUDA`). Для DEIMv2, D-FINE и RF-DETR ключ должен отсутствовать. |

Значение `model.predict.iou=0.7` допустимо для Faster R-CNN и FCOS. В конфигурации RF-DETR тот же ключ вызовет ошибку, например `model.predict.iou is inactive for rfdetr/small`. Уберите его из YAML или командной строки.

Файл весов для предсказания задаётся не в группе `model`, а ключом `weights` команды, например [`cy-predict`](../commands/cy-predict.ru.md). Checkpoint семейств DEIMv2, D-FINE, RF-DETR, Faster R-CNN и FCOS хранит описание модели ([checkpoint descriptor](../../GLOSSARY.ru.md)) с семейством и preset, с которыми он обучен. Выбор `model=` должен им соответствовать, иначе команда останавливается: `Explicit model selection disagrees with the checkpoint descriptor`.

## Как выбираются веса

Веса (weights) для обучения выбираются в таком порядке:

1. Если задан `model.train.weights`, обучение начинается с этого файла. Предобученные веса не загружаются.
2. Иначе, если `model.train.pretrained=false`, обучение использует явно заданные веса backbone (`model.train.backbone_weights`). Если они не заданы, обучение идёт с нуля.
3. Иначе CY готовит предобученные веса автоматически:
   - RF-DETR — полный checkpoint preset из реестра RF-DETR; результат подставляется как `model.train.weights`.
   - Faster R-CNN и FCOS — веса backbone (torchvision для ResNet, timm для ConvNeXt, Swin, DINOv2, DINOv3); результат подставляется как `model.train.backbone_weights`. Если `backbone_weights` задан явно, используется он.
   - DEIMv2 `s` и `m` — дистиллированный backbone ViT-Tiny / ViT-Tiny+; `l` и `x` — backbone DINOv3. Для `l` и `x` CY сначала ищет оригинальный файл Meta `.pth` в кэше, а если его нет — скачивает представление весов с Hugging Face и конвертирует его. Если `backbone_weights` задан явно, используется он.
   - D-FINE — исходный backbone HGNetv2, предобученный на ImageNet. Если `backbone_weights` задан явно, используется он.

Явно заданные `weights` и `backbone_weights` проверяются перед обучением, уже после создания задачи ClearML (task): `Explicit model weights do not exist: weights/best.pt`.

Для DEIMv2 CY также готовит исходники DEIMv2, если `model.source_dir=null`, и кладёт архив в рабочий каталог ([workspace](../../GLOSSARY.ru.md)), в `CY_HOME/.cache/clearml-yolo/sources/DEIMv2/` (см. [Рабочий каталог](../workspace.ru.md)). Для D-FINE действует то же правило, каталог — `sources/D-FINE/`.

Подготовка выполняется только для тех весов, которые нужны текущему запуску, и использует уже скачанные файлы из кэшей. Недостающий файл CY скачивает сначала через зеркало весов ([weight mirror](../../GLOSSARY.ru.md)), если оно задано, затем по исходному адресу; на каждый адрес — две попытки, каждая не дольше 300 секунд и не больше 4 GiB. Адреса зеркал весов и токены Hugging Face описаны в [установке](../installation.ru.md). Заранее скачать веса на GPU-хосте можно командой [`cy-download-weights`](../commands/cy-download-weights.ru.md).

### Если весов нет

Если файл не удалось получить, команда завершается с сообщением, где для каждого недостающего файла указаны исходный адрес, место в кэше и ключ для явного указания пути:

```text
Model asset preparation failed. Copy the original files to the listed destinations and rerun offline; no download receipt is required.
Missing fcos/swin_tiny asset <file>:
  Original URL: <url>
  Local destination: <path>
  Override: model.train.backbone_weights=<path>
  Attempts: <url> (<error>)
```

Скопируйте файл по пути `Local destination` и запустите команду снова, либо передайте путь в ключ из строки `Override`. Для весов DEIMv2 и для `fasterrcnn/dinov3_small` и `fcos/dinov3_small` в сообщении есть строка `Access:` с условиями доступа (лицензия, `HF_TOKEN`, ручная загрузка).

## Особенности семейств

### DEIMv2

- Нужны исходники DEIMv2: `model.source_dir` или автоматическая подготовка.
- Обучение требует квадратный `imgsz`, стороны кратны 32 и не меньше 128.
- `grad_accum_steps` только `1`.
- При `pretrained=true` нужны `weights` или `backbone_weights`; при автоматической подготовке они заполняются сами.
- При предсказании `iou` только `0.7`, `half` только `false`.

### D-FINE

- Обучается оригинальный [D-FINE](https://github.com/Peterande/D-FINE) с его конфигурациями и циклом обучения. Код распространяется под Apache-2.0. Копию D-FINE из DEIMv2 CY не использует: лицензия DEIMv2 разрешает только некоммерческое применение.
- По умолчанию обучение начинается с backbone HGNetv2 (ImageNet). Для дообучения официального checkpoint COCO или Objects365 скачайте его и укажите путь, как в примере ниже. Checkpoint должен соответствовать preset; отличаться могут только слои классов.
- `lr` задаёт скорость обучения головы. Скорость backbone сохраняет исходное отношение preset: 0.5 для `n` и `s`, 0.1 для `m`, 0.05 для `l`, 0.01 для `x`. Исходные скорости головы: 0.0008 для `n` (batch 128), 0.0002 для `s` и `m`, 0.00025 для `l` и `x` (batch 32).
- У `l` и `x` первые слои backbone и нормализация заморожены, поэтому `pretrained=false` без `weights` или `backbone_weights` отклоняется.
- Прогрев (warmup) скорости обучения длится 500 шагов. Очень короткое обучение закончится раньше, чем модель чему-то научится.
- Сильная аугментация и обучение на разных масштабах отключаются на эпохе 148 для `n`, 120 для `s` и `m`, 72 для `l` и `x`. При меньшем числе эпох они работают до конца. `n` всегда обучается на одном масштабе.
- Обучение требует квадратный `imgsz`, стороны кратны 32 и не меньше 128 (для `n` — не меньше 256). Для предсказания можно выбрать другой размер.
- `grad_accum_steps`, `iou` и `half` не поддерживаются.
- Изображения приводятся к диапазону 0–1 без вычитания среднего и деления на стандартное отклонение. Чтобы сравнить официальный checkpoint без описания модели, задайте `preprocessing` как `{resize: stretch, size: 640, mean: [0, 0, 0], std: [1, 1, 1]}`.
- `cy-download-weights` не включает D-FINE. CY скачивает исходники и backbone при первом запуске. Для хоста без интернета скопируйте файлы по путям из сообщения об ошибке.

```bash
cy-train model=dfine/s model.train.weights=weights/dfine_s_coco.pth ground_truth=data/ground_truth.csv
```

### RF-DETR

- `imgsz` (обучение и предсказание) — одно целое, кратное 32: `RF-DETR resolution must be square and divisible by 32`.
- `backbone_weights` не поддерживается; предобученные веса — полный checkpoint в `weights`.
- При предсказании `iou` только `0.7`, `half` только `false`.

### Faster R-CNN

- Веса backbone задаются `backbone_weights` или готовятся автоматически.
- `imgsz` задаёт холст: каждая сторона округляется вверх до кратной 32. Изображение масштабируется с сохранением пропорций, чтобы поместиться в холст, а остаток справа и снизу заполняется.
- Только Faster R-CNN поддерживает [`cy-export`](../commands/cy-export.ru.md): `cy-export supports only Faster R-CNN presets`.
- Для `dinov3_small` репозиторий весов может требовать принятия лицензии на Hugging Face.
- Обучение идёт оптимизатором AdamW с `lr` и `weight_decay`, градиент накапливается за `grad_accum_steps` шагов. При `use_ema: true` веса усредняются с коэффициентом 0.999, и оценка после обучения использует усреднённую модель.

### FCOS

- Те же backbone, правила весов и рецепт обучения (AdamW, накопление градиента, EMA), что у Faster R-CNN.

### Ultralytics YOLO

- `model=ultralytics`, preset `default`. Все параметры — в группах [`ultralytics`](ultralytics.ru.md) и [`ultralytics_predict`](ultralytics-predict.ru.md).

## См. также

- [Группа `transforms`](transforms.ru.md)
- [Как устроена конфигурация](README.ru.md)
- [`cy-train`](../commands/cy-train.ru.md), [`cy-predict`](../commands/cy-predict.ru.md)
- [Таблица batch size](../formats/batch-table.ru.md)
- [`cy-batch-estimate`](../commands/cy-batch-estimate.ru.md)
