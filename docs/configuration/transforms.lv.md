# Apmācības datu paplašināšana

[English](./transforms.md) · [Русский](./transforms.ru.md) · **Latviešu**

Izmantojiet modeļa iebūvētās metodes vai izvēlieties `transforms=albumentations` un norādiet `transforms.pipeline_file`. Pārbaudiet rezultātu ar `--cfg job`.

```bash
# встроенная аугментация семейства (по умолчанию)
cy-train model=rfdetr/small ground_truth=data/ground_truth.csv

# свой пайплайн Albumentations
cy-train model=fcos/resnet50_fpn transforms=albumentations transforms.pipeline_file=augmentation/flip.json ground_truth=data/ground_truth.csv

# посмотреть, что меняет профиль, без запуска
cy-train --cfg job model=deimv2/s transforms=albumentations
```

| Atslēga | Noklusējums |
| --- | --- |
| `mode` | `native` |
| `pipeline_file` | `null` |
| `snapshot` | `null` |

Pielāgota apstrāde aizstāj modeļa iebūvēto datu paplašināšanu. Nekombinējiet nesaderīgus profilus. Šie ziņojumi norāda uz trūkstošiem vai pretrunīgiem iestatījumiem.

```text
Value error, Albumentations requires pipeline_file or a resolved snapshot
```

```text
Value error, Select transforms=albumentations before providing a pipeline
```

```text
WARNING | Custom transforms override model.train.augmentation: {'mosaic_prob': 0.5, 'mixup_prob': 0.0, ...} -> {'mosaic_prob': 0.0, 'mixup_prob': 0.0, ...}
WARNING | Custom transforms override ultralytics.fliplr: 0.5 -> 0.0
```

```text
ValueError: model.train.augmentation requires transforms=albumentations
```

## Apstrādes fails

Saglabājiet `A.Compose` ar `albumentations.save(transform, path)`. Sāciet ar [JSON piemēriem](../../examples/augmentation/).

```json
{
  "__version__": "2.0.8",
  "transform": {
    "__class_fullname__": "Compose",
    "p": 1.0,
    "transforms": [
      {"__class_fullname__": "HorizontalFlip", "p": 0.5},
      {"__class_fullname__": "RandomBrightnessContrast", "p": 0.2}
    ],
    "bbox_params": {"format": "pascal_voc", "label_fields": ["class_labels"]}
  }
}
```

Noņemiet konfliktējošo normalizāciju. Ja kontrolsumma neatbilst apstrādes failam, izveidojiet momentuzņēmumu no jauna.

```text
ValueError: transform.transforms[0]: Normalize conflicts with backend preprocessing or executable-code restrictions; remove it from the training augmentation pipeline
ValueError: Cannot read augmentation JSON augmentation/flip.json: [Errno 2] No such file or directory: 'augmentation/flip.json'
```

```text
Value error, Transform snapshot sha256 does not match its pipeline content
```

[CY dokumentācija](../README.lv.md)
