# MMDetection iestatījumu kopas

[English](./mmdet.md) · [Русский](./mmdet.ru.md) · **Latviešu**

Izvēlieties `model=mmdet/<preset>`, lai apmācītu modeli ar oriģinālo MMDetection konfigurāciju. CY palaiž MMDetection apmācības ciklu. Datu apstrāde, optimizētāja noteikumi, mācīšanās ātruma grafiks, EMA un zudumu funkcijas paliek tādas, kādas tās ir MMDetection. CY nodrošina datu kopu, izvades direktoriju, ierīci un seed vērtību, kā arī pārvalda ClearML uzdevumu.

Vispirms instalējiet papildu atkarības:

```bash
uv pip install "cy-training-pipelines[mmdet]"
cy-train model=mmdet/rtmdet_s ground_truth=data/ground_truth.csv
cy-predict model=mmdet/rtmdet_s weights="$TRAIN_TASK_ID" ground_truth=data/ground_truth.csv
```

## Iestatījumu kopas

Noklusējuma vērtības ir no oriģinālajām konfigurācijām. `batch` ir oriģinālais paketes izmērs vienam GPU.

| Preset | `epochs` | `batch` | `lr` | `weight_decay` | `imgsz` | `conf` | `iou` | `max_det` |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `rtmdet_tiny`, `rtmdet_s`, `rtmdet_m`, `rtmdet_l` | 300 | 32 | 0.004 | 0.05 | 640 | 0.001 | 0.65 | 300 |
| `dino_r50` | 12 | 2 | 0.0001 | 0.0001 | 800 | 0 | bez NMS | 300 |
| `faster_rcnn_r50`, `cascade_rcnn_r50` | 12 | 2 | 0.02 | 0.0001 | 800 | 0.05 | 0.5 | 100 |
| `retinanet_r50` | 12 | 2 | 0.01 | 0.0001 | 800 | 0.05 | 0.5 | 100 |

Kopām ar izmēru 800 īsākā mala ir 800, bet garākā nepārsniedz 1333.

## Pirms apmācības

- **Mācīšanās ātrums:** oriģinālās vērtības paredzētas astoņiem GPU. CY tās nepārrēķina, un pēc noklusējuma to nedara arī MMDetection. Vienam GPU ar oriģinālo paketes izmēru sāciet ar vienu astotdaļu: `model.train.lr=0.0025` modelim `faster_rcnn_r50`.
  RTMDet grafiks vienmēr beidzas ar 0.0002, tāpēc mazāka sākuma vērtība nesamazinās. CY par to brīdina.
- **Vairāki GPU:** `model.train.batch` ir kopējais izmērs visiem GPU. Diviem GPU un `rtmdet_s` norādiet `model.train.batch=64`.
- **Epohas:** `model.train.epochs` maina tikai apmācības beigu brīdi. Grafiks saglabā oriģinālās epohas, tāpēc īss palaidiens beidzas, pirms mācīšanās ātrums samazinās. CY parāda brīdinājumu.
- **Iesildīšana:** mācīšanās ātrums pieaug pirmajās 500 iterācijās, bet RTMDet — pirmajās 1000. DINO iesildīšanas nav. Mazai datu kopai dažas epohas var beigties vēl iesildīšanas laikā.
- **Attēli bez objektiem:** oriģinālās konfigurācijas tos apmācībā izlaiž, izņemot `dino_r50`. Validācijā tie tiek izmantoti.
- **Iepriekš apmācīts mugurkaula tīkls:** `rtmdet_m` un `rtmdet_l` oriģinālajās konfigurācijās tā nav, tāpēc apmācība sākas ar nejaušiem svariem. Lai turpinātu apmācīt pilnu kontrolpunktu, norādiet `model.train.weights`.

`cy-download-weights` šos svarus neielādē. CY lejupielādē failu, kad sākas apmācība. Bez interneta piekļuves norādiet `model.train.backbone_weights`.

## Neatbalstītie iestatījumi

Ja oriģinālā konfigurācija nevar izteikt iestatījumu, CY to noraida, nevis maina tā nozīmi:

- citas `imgsz` vai `use_ema` vērtības;
- `transforms=albumentations`;
- `pretrained=false` bez svariem ResNet-50 iestatījumu kopām, jo tās iesaldē pirmos mugurkaula tīkla slāņus;
- `batch=null` un `cy-batch-estimate`;
- `half` prognozēšanai un `iou` modelim `dino_r50`;
- `amp=true` modeļiem `faster_rcnn_r50` un `cascade_rcnn_r50`. MMDetection aprēķina rāmju laukumu FP16 formātā, un rāmjiem, kas lielāki par aptuveni 256×256 pikseļiem, rodas pārpilde. Šādi rāmji tiek apmācīti nepareizā pazīmju līmenī.

## Modeļu salīdzināšana

`cy-compare` novērtē MMDetection kontrolpunktu tā oriģinālajā izšķirtspējā, pat ja otram modelim ir cits `imgsz`. Salīdzinājumā `iou` ir kopīgs. DEIMv2 un RF-DETR pieņem tikai `0.7`, tāpēc, salīdzinot tos ar MMDetection modeli, norādiet `model.predict.iou=0.7`.

## Kļūdas

```text
ValueError: MMDetection presets need an optional extra. Install cy-training-pipelines[mmdet].
```

```text
RuntimeError: No validation epoch found any object, so MMDetection selected no best checkpoint. The original schedules warm up for 500 or 1000 iterations; train for longer or check the learning rate
```

[Modeļa izvēle](model.lv.md) · [CY dokumentācija](../README.lv.md)
