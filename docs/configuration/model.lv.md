# Modeļa izvēle

[English](./model.md) · [Русский](./model.ru.md) · **Latviešu**

Iestatiet `model=<backend>/<preset>` vai YOLO gadījumā izvēlieties `model=ultralytics`. Tas ir noklusējums, izņemot komandu `cy-export`, kuras noklusējums ir `fasterrcnn/resnet50_fpn`. Ja Hydra noraida priekšiestatījumu, pārbaudiet vērtības zemāk un pirms apmācības apskatiet konfigurāciju.

```bash
cy-train model=rfdetr/small ground_truth=data/ground_truth.csv
cy-train model=fasterrcnn/resnet50_fpn model.train.epochs=50 model.train.device=0 ground_truth=data/ground_truth.csv
cy-predict model=deimv2/s weights=weights/best.pt model_label=my-model ground_truth=data/ground_truth.csv
```

```text
hydra.errors.MissingConfigException: In 'train': Could not find 'model/rfdetr/foo'
```

```bash
cy-train --cfg job model=rfdetr/nano
```

## Priekšiestatījumi

| Atslēga | Noklusējums |
| --- | --- |
| `backend` | `ultralytics` |
| `preset` | `default` |
| `source_dir` | `null` |
| `train` | ↓ |
| `predict` | ↓ |

| Modelis | `imgsz` |
| --- | --- |
| `deimv2/s` | 640 |
| `deimv2/m` | 640 |
| `deimv2/l` | 640 |
| `deimv2/x` | 640 |
| `dfine/n` | 640 |
| `dfine/s` | 640 |
| `dfine/m` | 640 |
| `dfine/l` | 640 |
| `dfine/x` | 640 |
| `rfdetr/nano` | 384 |
| `rfdetr/small` | 512 |
| `rfdetr/medium` | 576 |
| `rfdetr/large` | 704 |
| `fasterrcnn/resnet50_fpn` | 800 |
| `fasterrcnn/resnet101_fpn` | 800 |
| `fasterrcnn/convnext_tiny` | 800 |
| `fasterrcnn/swin_tiny` | 800 |
| `fasterrcnn/dinov2_small` | 800 |
| `fasterrcnn/dinov3_small` | 800 |
| `fcos/resnet50_fpn` | 800 |
| `fcos/resnet101_fpn` | 800 |
| `fcos/convnext_tiny` | 800 |
| `fcos/swin_tiny` | 800 |
| `fcos/dinov2_small` | 800 |
| `fcos/dinov3_small` | 800 |

## Apmācība un prognozēšana

YOLO gadījumā izmantojiet [ultralytics](ultralytics.lv.md) un [ultralytics_predict](ultralytics-predict.lv.md). Citām saimēm noņemiet abas grupas un lietojiet `model.train.*` un `model.predict.*`. Neaktīvi iestatījumi izraisa šādas kļūdas.

```text
ValueError: model.train.epochs is inactive for ultralytics
```

```text
ValueError: ultralytics.epochs is inactive for fcos/swin_tiny; use model.train instead
```

### `model.train`

| Atslēga | Noklusējums |
| --- | --- |
| `device` | `null` |
| `epochs` | `100` |
| `batch` | `4` |
| `imgsz` | priekšiestatījums |
| `workers` | `4` |
| `lr` | `0.0001` |
| `weight_decay` | `0.0001` |
| `seed` | `0` |
| `pretrained` | `true` |
| `weights` | `null` |
| `backbone_weights` | `null` |
| `amp` | `true` |
| `grad_accum_steps` | `1` |
| `use_ema` | `true` |
| `augmentation` | `null` |

### `model.predict`

| Atslēga | Noklusējums |
| --- | --- |
| `device` | `null` |
| `batch` | `1` |
| `imgsz` | `null` |
| `conf` | `0.001` |
| `iou` | `0.7` |
| `max_det` | `300` |
| `half` | `false` |

### D-FINE

`dfine/{n,s,m,l,x}` apmāca oriģinālo [D-FINE](https://github.com/Peterande/D-FINE) ar tā konfigurācijām un apmācības kodu. Koda licence ir Apache-2.0. CY neizmanto DEIMv2 iekļauto D-FINE kopiju, jo DEIMv2 licence atļauj tikai nekomerciālu lietošanu. Pēc noklusējuma apmācība sākas ar ImageNet HGNetv2 pamattīklu. Lai pielāgotu oficiālo COCO vai Objects365 kontrolpunktu, lejupielādējiet to un norādiet ceļu.

```bash
cy-train model=dfine/s model.train.weights=weights/dfine_s_coco.pth ground_truth=data/ground_truth.csv
```

Kontrolpunktam jāatbilst izvēlētajam variantam. Atšķirties drīkst tikai klašu slāņi.

- `lr` nosaka detektora galvas mācīšanās ātrumu. Pamattīkla ātrums saglabā varianta sākotnējo attiecību: 0.5 variantiem `n` un `s`, 0.1 variantam `m`, 0.05 variantam `l`, 0.01 variantam `x`. Sākotnējie galvas ātrumi ir 0.0008 variantam `n` (pakete 128), 0.0002 variantiem `s` un `m`, 0.00025 variantiem `l` un `x` (pakete 32).
- Variantiem `l` un `x` pamattīkla pirmie slāņi un normalizācija ir iesaldēti, tāpēc `pretrained=false` bez `weights` vai `backbone_weights` tiek noraidīts.
- Mācīšanās ātruma iesilde ilgst 500 soļus. Ļoti īsa apmācība beidzas, pirms modelis kaut ko iemācās.
- Spēcīgā augmentācija un vairāku izmēru apmācība beidzas 148. epohā variantam `n`, 120. epohā variantiem `s` un `m`, 72. epohā variantiem `l` un `x`. Īsākā apmācībā tās darbojas līdz beigām. Variantu `n` vienmēr apmāca vienā izmērā.
- `imgsz` jādalās ar 32 un jābūt vismaz 128 (variantam `n` vismaz 256), bet apmācībā attēlam jābūt kvadrātveida. Prognozēšanai var izvēlēties citu izmēru nekā apmācībai.
- Attēlus mērogo uz 0–1 bez vidējās vērtības un standartnovirzes. Lai salīdzinātu oficiālo kontrolpunktu bez apraksta, iestatiet `preprocessing` uz `{resize: stretch, size: 640, mean: [0, 0, 0], std: [1, 1, 1]}`.
- `cy-download-weights` neietver D-FINE. CY lejupielādē pirmkodu un pamattīklu pirmajā palaišanā. Datorā bez interneta kopējiet failus uz kļūdas ziņojumā norādītajiem ceļiem.

Pirms svaru izmantošanas pārbaudiet to licences. Ja trūkst failu, sagatavojiet tos ar [cy-download-weights](../commands/cy-download-weights.lv.md).

```text
Model asset preparation failed. Copy the original files to the listed destinations and rerun offline; no download receipt is required.
Missing fcos/swin_tiny asset <file>:
  Original URL: <url>
  Local destination: <path>
  Override: model.train.backbone_weights=<path>
  Attempts: <url> (<error>)
```

[CY dokumentācija](../README.lv.md)
