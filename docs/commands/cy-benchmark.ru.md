# cy-benchmark

[English](./cy-benchmark.md) · **Русский** · [Latviešu](./cy-benchmark.lv.md)

Сравните локальные модели детекции YOLO с движками TensorRT. Установите `cy-training-pipelines[tensorrt]`. Нужны GPU с CUDA и nvidia-smi. Используйте доверенные файлы .pt с теми же названиями классов и порядком, что и в датасете YOLO.

## Примеры

```bash
cy-benchmark --weights weights/yolo11n.pt weights/yolo26s.pt --data data.yaml --quality-limit 64 --calibration-limit 32 --output runs/gpu-a
cy-benchmark --weights weights/best.pt --data data.yaml --quality-split val --calibration-split train --modes fp16 int8 --batches 1,4,8,16 --seed 42 --output runs/gpu-b
```

```yaml
train: images/train
val: images/val
names: [bolt, nut]
```

Укажите в YAML поле `names` и локальные каталоги изображений или текстовые списки. Пути отсчитываются от YAML или поля `path`. Структура `images/` и `labels/` должна совпадать. По умолчанию сначала выбираются до 256 изображений для проверки, затем до 128 для калибровки. Повторное использование одного файла через ссылки исключено. Удалите копии из разных выборок.

Для сравнения сохраните одинаковые файлы, seed, разрешение, оптимальный пакет профиля `--optimum`, `--workspace-mib`, `--warmup` и `--iterations`. Автоматический подбор INT8 ограничен 114 из-за ошибок индексации TensorRT при 960×608. Для больших профилей задайте `--batches`. Замеры памяти учитывают изменения нагрузки других процессов с начала запуска. Код 1 означает неполные результаты, код 2 — ошибку настройки или аргументов.

Выберите новый каталог внутри `CY_HOME`. Без `--batches` размеры пакета подбираются автоматически до `--max-batch`. Задайте индекс видимой GPU через `--device`. По умолчанию резерв составляет 1024 МиБ. Память проверяется периодически, поэтому освободите GPU перед запуском.

Откройте `comparison.html` локально и отсортируйте по FPS. Проверьте изменение AP. Статус review означает падение более чем на 0,1 п.п. для FP32 или TF32 либо на 0,5 п.п. для смешанных FP16 или INT8. Наибольший проверенный пакет даёт нижнюю оценку вместимости.

`cy-benchmark --help` · [cy-docs](./cy-docs.ru.md)
