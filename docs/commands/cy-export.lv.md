# cy-export

[English](./cy-export.md) · [Русский](./cy-export.ru.md) · **Latviešu**

Sagatavojiet apmācītu Faster R-CNN modeli darbam ar TensorRT. Palaidiet komandu trīs reizes, katrā reizē izvēloties vienu `export.operation` vērtību. Vispirms eksportējiet modeļa kontrolpunktu ONNX formātā, tad no iegūtā grafa izveidojiet TensorRT dzini. Visbeidzot salīdziniet dziņa un sākotnējā kontrolpunkta rezultātus marķētos attēlos.

## Piemēri

Eksportējiet kontrolpunktu ONNX formātā, izmantojot CPU.

```bash
cy-export model=fasterrcnn/resnet50_fpn weights=weights/best.pt clearml.project_name=my-project clearml.task_name=my-run
```

No eksportētā grafa izveidojiet FP16 TensorRT dzini, izmantojot GPU 0.

```bash
cy-export model=fasterrcnn/resnet50_fpn export.operation=build export.device=0 export.precision=fp16 export.onnx="runs/my-project/my-run%2Fexport-${ONNX_TASK_ID}/export/model.onnx" clearml.project_name=my-project clearml.task_name=my-run
```

Pārbaudiet dzini, izmantojot `test` datus.

```bash
cy-export model=fasterrcnn/resnet50_fpn export.operation=verify export.device=0 export.precision=fp16 export.engine="runs/my-project/my-run%2Fexport-${BUILD_TASK_ID}/export/model.engine" weights=weights/best.pt ground_truth=data/ground_truth.csv clearml.project_name=my-project clearml.task_name=my-run
```

Mainīgajā `ONNX_TASK_ID` norādiet grafa eksportēšanas uzdevuma ID, bet `BUILD_TASK_ID` norādiet dziņa izveides uzdevuma ID. Ceļi `runs/...` ved uz attiecīgo uzdevumu direktorijām.

## Sintakse un argumenti

```text
cy-export [key=value ...]
```

Izvēlieties Faster R-CNN konfigurāciju, kas atbilst kontrolpunkta aprakstam. Noklusējums ir `model=fasterrcnn/resnet50_fpn`. Glabājiet katru rezultātu blakus tā JSON metadatiem vai norādiet `export.metadata`.

## Darbības un rezultāti

1. Darbībai `export.operation=onnx` vajag `weights`, `export.device=cpu` un `export.precision=fp32`. Grafs `model.onnx` izmanto opset 17. Sagatavojiet attēlus ārpus grafa. Nododiet normalizētus RGB attēlus NCHW secībā un to izmērus pēc mērogošanas.

2. Darbība `export.operation=build` nolasa `export.onnx` un izveido `model.engine`. Instalējiet `cy-training-pipelines[tensorrt]` videi CUDA 13 ar TensorRT 11.5.0.63. Izvēlieties vienu GPU un vajadzīgo precizitāti. Parametra `export.workspace_gib` noklusējums ir `4.0`.

3. Darbībai `export.operation=verify` vajag `export.engine`, sākotnējos `weights`, atbilstošu precizitāti un `ground_truth` ar marķētiem priekšplāna objektiem daļā `export.split` (noklusējums `test`). Direktorijā `output_dir` skatiet `corpus.json` un `verification.json`. Pārbaudē salīdzina mAP, mAP50 un pilnīgumu 22 paketes un attēlu izmēru kombinācijās.

## Biežākās kļūdas

Pārbaudiet failu kontrolsummas, konfigurāciju, GPU izvēli un TensorRT un CUDA versijas. Pirms dziņa lietošanas izpētiet saglabāto pārbaudes pārskatu.

```text
pydantic_core._pydantic_core.ValidationError: 1 validation error for ExportSettings
  Value error, Export requires one explicit GPU device [type=value_error, ...]
```

## Skatiet arī

[Satura rādītājs](../README.lv.md) · [Konfigurācija](../configuration/README.lv.md) · [Darbvieta](../workspace.lv.md) · [Vārdnīca](../../GLOSSARY.lv.md)
