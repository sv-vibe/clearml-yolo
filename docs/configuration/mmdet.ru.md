# Пресеты MMDetection

[English](./mmdet.md) · **Русский** · [Latviešu](./mmdet.lv.md)

Выберите `model=mmdet/<preset>`, чтобы обучать модель по исходному конфигу MMDetection. CY запускает собственный цикл обучения MMDetection. Загрузка и аугментация данных, правила оптимизатора, расписание learning rate, EMA и функции потерь остаются такими, как в MMDetection. CY передаёт датасет, выходной каталог, устройство и seed и ведёт задачу ClearML.

Поддержка MMDetection находится в отдельном пакете `cy-mmdet`. Его пока нет на PyPI, поэтому временно установите его из Git-репозитория в то же окружение, где установлен CY. Нужны Linux x86-64, Git, curl и uv:

```bash
commit=d7d5dc019e37b130d302fdb3c052e46d7e490546
git clone https://github.com/sv-vibe/cy-mmdet.git
git -C cy-mmdet fetch origin "$commit"
git -C cy-mmdet checkout "$commit"
./cy-mmdet/packaging/build.sh
uv pip install "./cy-mmdet/training[latest]"
```

MMDetection использует Numba, поэтому uv может заменить NumPy на более старую версию. Если вы работаете из исходников CY, `uv sync` удаляет эти пакеты: повторите после него последнюю команду и запускайте команды через `uv run --no-sync`.

Затем обучите модель и получите предсказания:

```bash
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
- `pretrained=false` без весов для пресетов с ResNet-50, потому что они замораживают первые слои backbone. Через `cfg_options` их можно разморозить: `model.backbone.frozen_stages: -1` и `model.backbone.norm_eval: false`;
- `batch=null` и `cy-batch-estimate`;
- `half` при предсказании и `iou` для `dino_r50`;
- `amp=true` для `faster_rcnn_r50` и `cascade_rcnn_r50`. MMDetection считает площадь рамок в FP16, и для рамок крупнее примерно 256×256 пикселей возникает переполнение. Такие рамки обучаются не на том уровне признаков.

## Другие настройки MMDetection

`model.cfg_options` принимает любую настройку исходного конфига, как `--cfg-options` в MMDetection. Ключи можно писать через точку или вложенно. В командной строке перед новым ключом добавьте `+`. Кортеж записывайте текстом, например `"(960, 960)"`. Индекс списка выбирает один шаг пайплайна, а `_delete_: true` заменяет весь раздел.

```bash
cy-train model=mmdet/dino_r50 +model.cfg_options.optim_wrapper.clip_grad.max_norm=1 ground_truth=data/ground_truth.csv
```

```yaml
# model/mmdet/rtmdet_s.yaml
cfg_options:
  model.bbox_head.loss_bbox.loss_weight: 3.0
  train_dataloader.dataset.pipeline.6.prob: 0.3
```

CY проверяет настройки до создания задачи ClearML. Настройки, которыми управляет сам CY, отклоняются, а сообщение называет нужный ключ CY:

| Настройка MMDetection | Что использовать в CY |
| --- | --- |
| Файлы аннотаций, каталоги изображений, имена и число классов | `ground_truth` |
| `train_cfg.max_epochs` | `model.train.epochs` |
| Batch и workers загрузчиков обучения и валидации | `model.train.batch`, `model.train.workers` |
| `optim_wrapper`: `lr`, `weight_decay`, AMP, `accumulative_counts` | `model.train.lr`, `weight_decay`, `amp`, `grad_accum_steps` |
| `load_from`, `backbone.init_cfg` | `model.train.weights`, `pretrained`, `backbone_weights` |
| `model.test_cfg`: порог уверенности, IoU для NMS, число рамок | `model.predict.conf`, `iou`, `max_det` |
| `randomness` | `model.train.seed` |
| `work_dir`, `resume`, `visualizer`, evaluators, правило выбора лучшего checkpoint, обучение по итерациям, `custom_imports` | недоступно |

- Чтобы изменить размер изображения, измените `val_dataloader` и `test_dataloader` и укажите новый размер в `model.train.imgsz`. Пайплайн обучения меняется отдельно.
- Если вы удалили или добавили `EMAHook` в `custom_hooks`, укажите соответствующее значение `model.train.use_ema`.
- `auto_scale_lr.enable: true` пересчитывает `model.train.lr` по общему batch, как в MMDetection. CY выводит итоговый learning rate.
- Checkpoint хранит эти настройки, поэтому не передавайте их в `cy-predict`.

## Перенос конфига MMDetection

```bash
cy-init-config --command cy-train --from-mmdet my_config.py configs
cy-train --config-dir configs --config-name cy-train ground_truth=data/ground_truth.csv
```

CY загружает ваш конфиг MMDetection 3.x, выбирает ближайший пресет и записывает отличия в `configs/model/mmdet/<preset>.yaml`. Затем CY собирает конфиг из этого файла заново и останавливается, если какой-либо раздел отличается от вашего. Чтобы выбрать пресет самостоятельно, добавьте `--model mmdet/<preset>`. При загрузке выполняется Python-код конфига, поэтому переносите только файлы, которым доверяете.

Прочитайте предупреждения. Датасет не переносится, потому что CY обучает по своему CSV. Если конфиг загружает веса по URL, скачайте файл и укажите путь. Для Faster R-CNN и Cascade R-CNN CY выключает AMP. Конфиги со своими Python-модулями, масками сегментации, обучением по итерациям или другим типом детектора не поддерживаются.

## Сравнение моделей

`cy-compare` оценивает checkpoint MMDetection в его исходном разрешении, даже если у другой модели другой `imgsz`. Значение `iou` в сравнении общее. DEIMv2 и RF-DETR принимают только `0.7`, поэтому при сравнении с моделью MMDetection укажите `model.predict.iou=0.7`.

## Ошибки

```text
ValueError: MMDetection presets need cy-mmdet. Install it as described in docs/configuration/mmdet.md; cy-docs prints where the documentation is.
```

```text
RuntimeError: No validation epoch found any object, so MMDetection selected no best checkpoint. The original schedules warm up for 500 or 1000 iterations; train for longer or check the learning rate
```

[Выбор модели](model.ru.md) · [Документация CY](../README.ru.md)
