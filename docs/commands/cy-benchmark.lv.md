# cy-benchmark

[English](./cy-benchmark.md) · [Русский](./cy-benchmark.ru.md) · **Latviešu**

Salīdziniet lokālos YOLO detektorus ar TensorRT dzinējiem. Instalējiet `cy-training-pipelines[tensorrt]`. Nepieciešams GPU ar CUDA un nvidia-smi. Izmantojiet uzticamus .pt failus ar tādiem pašiem klašu nosaukumiem un secību kā YOLO datu kopā.

## Piemēri

```bash
cy-benchmark --weights weights/yolo11n.pt weights/yolo26s.pt --data data.yaml --quality-limit 64 --calibration-limit 32 --output runs/gpu-a
cy-benchmark --weights weights/best.pt --data data.yaml --quality-split val --calibration-split train --modes fp16 int8 --batches 1,4,8,16 --seed 42 --output runs/gpu-b
```

```yaml
train: images/train
val: images/val
names: [bolt, nut]
```

YAML failā norādiet `names` un vietējās attēlu mapes vai teksta sarakstus. Ceļus nosaka attiecībā pret YAML failu vai `path`. Mapju `images/` un `labels/` struktūrai jāsakrīt. Pēc noklusējuma vispirms atlasa līdz 256 pārbaudes attēliem un tad līdz 128 kalibrēšanas attēliem. Saites uz tiem pašiem failiem izslēdz. Novērsiet attēlu kopiju pārklāšanos.

Salīdzināmiem mērījumiem saglabājiet tos pašus failus, nejaušības sākumvērtību, izšķirtspēju, profila optimālo paketi `--optimum`, `--workspace-mib`, `--warmup` un `--iterations`. Automātiskā INT8 robeža ir 114 TensorRT indeksēšanas kļūdu dēļ pie 960×608. Lielākiem profiliem norādiet `--batches`. Atmiņas mērījumi ietver citu GPU procesu patēriņa izmaiņas kopš sākuma. Izejas kods 1 nozīmē nepilnīgus rezultātus, kods 2 norāda uz iestatījumu vai argumentu kļūdu.

Izvēlieties jaunu mapi zem `CY_HOME`. Bez `--batches` komanda automātiski pārbauda paketes līdz `--max-batch`. Ar `--device` izvēlieties redzamā GPU indeksu. Noklusējuma rezerve ir 1024 MiB. Atmiņu pārbauda periodiski, tāpēc izmantojiet nenoslogotu GPU.

Lokāli atveriet `comparison.html` un kārtojiet pēc FPS. Pārbaudiet AP izmaiņas. Statuss review norāda uz kritumu virs 0,1 procentpunkta FP32 vai TF32 gadījumā vai virs 0,5 procentpunktiem jauktam FP16 vai INT8 režīmam. Lielākā pārbaudītā pakete ir ietilpības apakšējā robeža.

`cy-benchmark --help` · [cy-docs](./cy-docs.lv.md)
