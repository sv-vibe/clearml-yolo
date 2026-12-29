# Пресеты MMDetection

[English](./mmdet.md) · **Русский** · [Latviešu](./mmdet.lv.md)

Выберите `model=mmdet/<preset>`, чтобы обучать модель по исходному конфигу MMDetection. CY запускает собственный цикл обучения MMDetection. Загрузка и аугментация данных, правила оптимизатора, расписание learning rate, EMA и функции потерь остаются такими, как в MMDetection. CY передаёт датасет, выходной каталог, устройство и seed и ведёт задачу ClearML.

Сначала установите дополнительные зависимости:

```bash
uv pip install "cy-training-pipelines[mmdet]"
cy-train model=mmdet/rtmdet_s ground_truth=data/ground_truth.csv
cy-predict model=mmdet/rtmdet_s weights="$TRAIN_TASK_ID" ground_truth=data/ground_truth.csv
```

## Пресеты

Значения по умолчанию взяты из исходных конфигов. `batch` — исходный размер пакета для одного GPU.

| Preset | `epochs` | `batch` | `lr` | `weight_decay` | `imgsz` | `conf` | `iou` | `max_det` |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `rtmdet_tiny`, `rtmdet_s`, `rtmdet_m`, `rtmdet_l` | 300 | 32 | 0.004 | 0.05 | 640 | 0.001 | 0.65 | 300 |
| `dino_r50` | 12 | 2 | 0.0001 | 0.0001 | 800 | 0 | без NMS | 300 |
| `faster_rcnn_r50`, `cascade_rcnn_r50` | 12 | 2 | 0.02 | 0.0001 | 800 | 0.05 | 0.5 | 100 |
| `retinanet_r50` | 12 | 2 | 0.01 | 0.0001 | 800 | 0.05 | 0.5 | 100 |

В пресетах с размером 800 короткая сторона равна 800, а длинная не превышает 1333.

## Перед обучением

- **Learning rate:** исходные значения рассчитаны на восемь GPU. CY их не пересчитывает, как и MMDetection по умолчанию. Для одного GPU с исходным batch начните с одной восьмой: `model.train.lr=0.0025` для `faster_rcnn_r50`.
  У RTMDet расписание всегда заканчивается на 0.0002, поэтому меньшее начальное значение не снижается. CY предупреждает об этом.
- **Несколько GPU:** `model.train.batch` — общий размер для всех GPU. Для двух GPU и `rtmdet_s` укажите `model.train.batch=64`.
- **Эпохи:** `model.train.epochs` меняет только момент остановки. Расписание сохраняет исходные эпохи, поэтому короткий запуск закончится до снижения learning rate. CY выводит предупреждение.
- **Warm-up:** learning rate растёт первые 500 итераций, а у RTMDet — 1000. У DINO warm-up нет. На маленьком датасете несколько эпох могут закончиться ещё во время warm-up.
- **Изображения без объектов:** исходные конфиги пропускают их при обучении, кроме `dino_r50`. При валидации они используются.
- **Предобученный backbone:** у `rtmdet_m` и `rtmdet_l` его нет в исходных конфигах, поэтому обучение начинается со случайных весов. Чтобы дообучить полный checkpoint, укажите `model.train.weights`.

`cy-download-weights` не загружает эти backbone. CY скачивает файл при запуске обучения. Без доступа к интернету укажите `model.train.backbone_weights`.

## Неподдерживаемые настройки

Если исходный конфиг не может выразить настройку, CY отклоняет её, а не меняет её смысл:

- другие значения `imgsz` или `use_ema`;
- `transforms=albumentations`;
- `pretrained=false` без весов для пресетов с ResNet-50, потому что они замораживают первые слои backbone;
- `batch=null` и `cy-batch-estimate`;
- `half` при предсказании и `iou` для `dino_r50`;
- `amp=true` для `faster_rcnn_r50` и `cascade_rcnn_r50`. MMDetection считает площадь рамок в FP16, и для рамок крупнее примерно 256×256 пикселей возникает переполнение. Такие рамки обучаются не на том уровне признаков.

## Сравнение моделей

`cy-compare` оценивает checkpoint MMDetection в его исходном разрешении, даже если у другой модели другой `imgsz`. Значение `iou` в сравнении общее. DEIMv2 и RF-DETR принимают только `0.7`, поэтому при сравнении с моделью MMDetection укажите `model.predict.iou=0.7`.

## Ошибки

```text
ValueError: MMDetection presets need an optional extra. Install cy-training-pipelines[mmdet].
```

```text
RuntimeError: No validation epoch found any object, so MMDetection selected no best checkpoint. The original schedules warm up for 500 or 1000 iterations; train for longer or check the learning rate
```

[Выбор модели](model.ru.md) · [Документация CY](../README.ru.md)
