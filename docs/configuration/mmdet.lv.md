# MMDetection iestatījumu kopas

[English](./mmdet.md) · [Русский](./mmdet.ru.md) · **Latviešu**

Izvēlieties `model=mmdet/<preset>`, lai apmācītu modeli ar oriģinālo MMDetection konfigurāciju. CY palaiž MMDetection apmācības ciklu. Datu apstrāde, optimizētāja noteikumi, mācīšanās ātruma grafiks, EMA un zudumu funkcijas paliek tādas, kādas tās ir MMDetection. CY nodrošina datu kopu, izvades direktoriju, ierīci un seed vērtību, kā arī pārvalda ClearML uzdevumu.

MMDetection atbalsts ir atsevišķā pakotnē `cy-mmdet`. Tā vēl nav pieejama PyPI, tāpēc pagaidām instalējiet to no Git repozitorija tajā pašā vidē, kurā ir CY. Nepieciešams Linux x86-64, Git, curl un uv:

```bash
commit=d7d5dc019e37b130d302fdb3c052e46d7e490546
git clone https://github.com/sv-vibe/cy-mmdet.git
git -C cy-mmdet fetch origin "$commit"
git -C cy-mmdet checkout "$commit"
./cy-mmdet/packaging/build.sh
uv pip install "./cy-mmdet/training[latest]"
```

MMDetection izmanto Numba, tāpēc uv var aizstāt NumPy ar vecāku versiju. Ja strādājat ar CY pirmkodu, `uv sync` šīs pakotnes noņem: pēc tam atkārtojiet pēdējo komandu un palaidiet komandas ar `uv run --no-sync`.

Pēc tam apmāciet modeli un iegūstiet prognozes:

```bash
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
- `pretrained=false` bez svariem ResNet-50 iestatījumu kopām, jo tās iesaldē pirmos mugurkaula tīkla slāņus. Ar `cfg_options` tos var atsaldēt: `model.backbone.frozen_stages: -1` un `model.backbone.norm_eval: false`;
- `batch=null` un `cy-batch-estimate`;
- `half` prognozēšanai un `iou` modelim `dino_r50`;
- `amp=true` modeļiem `faster_rcnn_r50` un `cascade_rcnn_r50`. MMDetection aprēķina rāmju laukumu FP16 formātā, un rāmjiem, kas lielāki par aptuveni 256×256 pikseļiem, rodas pārpilde. Šādi rāmji tiek apmācīti nepareizā pazīmju līmenī.

## Citi MMDetection iestatījumi

`model.cfg_options` pieņem jebkuru oriģinālās konfigurācijas iestatījumu, tāpat kā `--cfg-options` MMDetection vidē. Atslēgas var rakstīt ar punktiem vai ligzdoti. Komandrindā pirms jaunas atslēgas pievienojiet `+`. Kortežu rakstiet kā tekstu, piemēram, `"(960, 960)"`. Saraksta indekss izvēlas vienu apstrādes soli, bet `_delete_: true` aizstāj visu sadaļu.

```bash
cy-train model=mmdet/dino_r50 +model.cfg_options.optim_wrapper.clip_grad.max_norm=1 ground_truth=data/ground_truth.csv
```

```yaml
# model/mmdet/rtmdet_s.yaml
cfg_options:
  model.bbox_head.loss_bbox.loss_weight: 3.0
  train_dataloader.dataset.pipeline.6.prob: 0.3
```

CY pārbauda iestatījumus pirms ClearML uzdevuma izveides. Iestatījumus, ko pārvalda CY, tas noraida un norāda izmantojamo CY atslēgu:

| MMDetection iestatījums | Ko izmantot CY |
| --- | --- |
| Anotāciju faili, attēlu mapes, klašu nosaukumi un skaits | `ground_truth` |
| `train_cfg.max_epochs` | `model.train.epochs` |
| Apmācības un validācijas ielādētāju paketes izmērs un procesu skaits | `model.train.batch`, `model.train.workers` |
| `optim_wrapper`: `lr`, `weight_decay`, AMP, `accumulative_counts` | `model.train.lr`, `weight_decay`, `amp`, `grad_accum_steps` |
| `load_from`, `backbone.init_cfg` | `model.train.weights`, `pretrained`, `backbone_weights` |
| `model.test_cfg`: ticamības slieksnis, NMS IoU, rāmju skaits | `model.predict.conf`, `iou`, `max_det` |
| `randomness` | `model.train.seed` |
| `work_dir`, `resume`, `visualizer`, novērtētāji, labākā kontrolpunkta kārtula, apmācība pēc iterācijām, `custom_imports` | nav pieejams |

- Lai mainītu attēla izmēru, mainiet gan `val_dataloader`, gan `test_dataloader` un norādiet jauno izmēru atslēgā `model.train.imgsz`. Apmācības apstrādi mainiet atsevišķi.
- Ja sarakstā `custom_hooks` noņemat vai pievienojat `EMAHook`, norādiet atbilstošu `model.train.use_ema` vērtību.
- `auto_scale_lr.enable: true` pārrēķina `model.train.lr` pēc kopējā paketes izmēra, tāpat kā MMDetection. CY parāda iegūto mācīšanās ātrumu.
- Kontrolpunkts glabā šos iestatījumus, tāpēc nenododiet tos komandai `cy-predict`.

## MMDetection konfigurācijas migrēšana

```bash
cy-init-config --command cy-train --from-mmdet my_config.py configs
cy-train --config-dir configs --config-name cy-train ground_truth=data/ground_truth.csv
```

CY ielādē jūsu MMDetection 3.x konfigurāciju, izvēlas tuvāko iestatījumu kopu un ieraksta atšķirības failā `configs/model/mmdet/<preset>.yaml`. Pēc tam CY no šī faila atkārtoti izveido konfigurāciju un aptur darbu, ja kāda sadaļa atšķiras no jūsējās. Lai kopu izvēlētos pats, pievienojiet `--model mmdet/<preset>`. Ielādes laikā tiek izpildīts konfigurācijas Python kods, tāpēc migrējiet tikai uzticamus failus.

Izlasiet brīdinājumus. Datu kopa netiek migrēta, jo CY apmāca no sava CSV faila. Ja konfigurācija lejupielādē svarus no URL, lejupielādējiet failu un norādiet ceļu. Faster R-CNN un Cascade R-CNN modeļiem CY izslēdz AMP. Konfigurācijas ar saviem Python moduļiem, segmentācijas maskām, apmācību pēc iterācijām vai citu detektora tipu netiek atbalstītas.

## Modeļu salīdzināšana

`cy-compare` novērtē MMDetection kontrolpunktu tā oriģinālajā izšķirtspējā, pat ja otram modelim ir cits `imgsz`. Salīdzinājumā `iou` ir kopīgs. DEIMv2 un RF-DETR pieņem tikai `0.7`, tāpēc, salīdzinot tos ar MMDetection modeli, norādiet `model.predict.iou=0.7`.

## Kļūdas

```text
ValueError: MMDetection presets need cy-mmdet. Install it as described in docs/configuration/mmdet.md; cy-docs prints where the documentation is.
```

```text
RuntimeError: No validation epoch found any object, so MMDetection selected no best checkpoint. The original schedules warm up for 500 or 1000 iterations; train for longer or check the learning rate
```

[Modeļa izvēle](model.lv.md) · [CY dokumentācija](../README.lv.md)
