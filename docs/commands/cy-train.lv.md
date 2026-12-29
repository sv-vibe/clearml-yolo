# cy-train

[English](./cy-train.md) · [Русский](./cy-train.ru.md) · **Latviešu**

Apmāciet objektu detektoru atsevišķā ClearML uzdevumā, izmantojot [marķējuma CSV failu](../formats/ground-truth.lv.md). Komanda beidz darbu pēc apmācības. Lai tajā pašā uzdevumā iegūtu arī prognozes, metrikas, modeļu salīdzinājumu un pārskatus, izmantojiet [`cy`](cy.lv.md).

## Piemēri

```bash
cy-train ground_truth=data/ground_truth.csv clearml.project_name=my-project clearml.task_name=my-run
```

Apmāciet Ultralytics YOLO ar noklusējuma iestatījumiem.

```bash
cy-train ground_truth=data/ground_truth.csv ultralytics.model=yolo11s.pt ultralytics.epochs=50 ultralytics.device=0
```

Izvēlieties citu YOLO modeli, apmācības ciklu skaitu un GPU.

```bash
cy-train ground_truth=data/ground_truth.csv model=fasterrcnn/resnet50_fpn model.train.epochs=50 'required_splits=[train,val,test]'
```

Apmāciet Faster R-CNN un pieprasiet, lai attēli būtu arī `test` daļā papildus `train` un `val`.

## Sintakse un argumenti

```text
cy-train [--config-dir configs] [--cfg job] [-m] key=value ...
```

Norādiet CSV failu vai ClearML datu kopu parametrā `ground_truth`. Attēli ir vajadzīgi `train` un `val` daļā. Papildu obligātās daļas norādiet parametrā `required_splits`. YOLO modelim izmantojiet [Ultralytics iestatījumus](../configuration/ultralytics.lv.md), [citām saimēm](../configuration/model.lv.md) lietojiet `model.train`. Datu papildināšanai izmantojiet [transformācijas](../configuration/transforms.lv.md).

## Darbības princips

Izmantojiet modeļa [noklusējuma apmācības formātu](../formats/datasets.lv.md), YOLO modeļiem `flat`, pārējiem `coco`. Glabājiet `dataset_cache_dir` ārpus apmācības projekta. Ierīces izvēlieties ar `ultralytics.device` vai `model.train.device`. Dalītajai apmācībai kopējam paketes lielumam jābūt pozitīvam un jādalās ar GPU skaitu. Ja `batch=null`, vispirms pārbaudiet [pakešu tabulu](cy-batch-estimate.lv.md).

## Rezultāts

Labākā kontrolpunkta ceļu meklējiet žurnālā. YOLO saglabā `weights/best.pt`, DEIMv2 izmanto `best_stg2.pth` vai tā trūkuma gadījumā `best_stg1.pth`, RF-DETR izmanto `checkpoint_best_total.pth`, Faster R-CNN un FCOS izmanto `best.pth`, bet MMDetection izmanto `best_coco_bbox_mAP_epoch_<N>.pth`.

## Biežākās kļūdas

Kopā ar katru citu saimju kontrolpunktu glabājiet atbilstošo `.model.json`. Novecojuša apraksta gadījumā kontrolsummas nesakritīs. Papildu apmācībai izmantojiet svaru failu, jo `resume` nevar izmantot kopā ar `ground_truth`.

## Skatiet arī

[Satura rādītājs](../README.lv.md) · [Konfigurācija](../configuration/README.lv.md) · [Darbvieta](../workspace.lv.md) · [Vārdnīca](../../GLOSSARY.lv.md)
