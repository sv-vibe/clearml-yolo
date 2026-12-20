# Datu kopas

[English](./datasets.md) · [Русский](./datasets.ru.md) · **Latviešu**

Norādiet YOLO datu kopas YAML failu komandai [cy-ground-truth](../commands/cy-ground-truth.lv.md). Pārbaudiet, vai katrai attēlu mapei ir atbilstošas anotācijas un klašu ID atbilst nosaukumu secībai. Pirms apmācības pārbaudiet iegūto [CSV failu](ground-truth.lv.md).

```yaml
# data/dataset.yaml: изображения в data/images/{train,val}, метки в data/labels/{train,val}
train: images/train
val: images/val
names:
  0: car
  1: person
```

## Apmācības kopija

Komandas `cy` un `cy-train` pārbauda CSV un kopē sākotnējos attēlus. Kešatmiņu norādiet ar `dataset_cache_dir`. Glabājiet to zem `CY_HOME`, ārpus palaidiena mapes.

Izvēlieties `dataset_format=ndjson` YOLO datiem ar sākotnējiem failu nosaukumiem, `flat` numurētiem nosaukumiem vai `coco` numurētiem attēliem ar failu `_annotations.coco.json` katrā daļā. COCO validācijas mape ir `valid/`.

[CY dokumentācija](../README.lv.md)
