# Piemēri

[English](./scenarios.md) · [Русский](./scenarios.ru.md) · **Latviešu**

Pēc [instalēšanas](installation.lv.md) sāciet darbu projekta mapē. Aizstājiet piemēru ceļus, uzdevumu ID un klašu nosaukumus ar saviem.

## 1. Pirmā palaišana

Iestatiet darba mapi, izveidojiet YAML konfigurāciju, pārveidojiet YOLO anotācijas CSV formātā un palaidiet apstrādi.

   ```bash
   export CY_HOME="$PWD"
   ```

   ```bash
   cy-init-config configs
   ```

   ```bash
   cy-ground-truth data_yaml=data/dataset.yaml output=data/ground_truth.csv clearml.project_name=my-project clearml.task_name=my-run
   ```

   ```bash
   cy --config-dir configs --config-name cy ground_truth=data/ground_truth.csv clearml.project_name=my-project clearml.task_name=my-run
   ```

## 2. Atsevišķu posmu palaišana

Apmāciet modeli. Pirms prognozēšanas un novērtēšanas mainīgajā `TRAIN_TASK_ID` norādiet apmācības ClearML uzdevuma ID.

   ```bash
   cy-train ground_truth=data/ground_truth.csv clearml.project_name=my-project clearml.task_name=my-run
   ```

   ```bash
   cy-predict weights="$TRAIN_TASK_ID" ground_truth=data/ground_truth.csv output=runs/my-run/predict.csv clearml.project_name=my-project clearml.task_name=my-run
   ```

   ```bash
   cy-metrics predictions=runs/my-run/predict.csv ground_truth=data/ground_truth.csv clearml.project_name=my-project clearml.task_name=my-run
   ```

Lokālam kontrolpunktam norādiet katras vērtētās klases slieksni no `metrics_best_confidences_val.csv`. Vispirms salīdziniet modeļus, tad izveidojiet pārskatus un veiciet validāciju izvēlētajās datu kopas daļās.

   ```bash
   cy-compare ground_truth=data/ground_truth.csv candidate_model.source=local candidate_model.weights="runs/my-project/my-run%2Ftrain-${TRAIN_TASK_ID}/detect/my-run%2Ftrain/weights/best.pt" 'candidate_model.thresholds={defect: 0.35}' output_dir=runs/my-run/compare clearml.project_name=my-project clearml.task_name=my-run
   ```

   ```bash
   cy-report comparison_dir=runs/my-run/compare clearml.project_name=my-project clearml.task_name=my-run
   ```

   ```bash
   cy-val weights="$TRAIN_TASK_ID" ground_truth=data/ground_truth.csv 'splits=[val,test]' clearml.project_name=my-project clearml.task_name=my-run
   ```

## 3. Salīdzināšana ar atsauces modeli

Izmantojiet divu ClearML uzdevumu ID. Pirms pārskata izveides iestatiet `COMPARE_TASK_ID` uz salīdzināšanas uzdevuma ID. Pēdējā piemērā atsauces modeli norāda pilnam apstrādes ciklam.

   ```bash
   cy-compare ground_truth=data/ground_truth.csv baseline_model.task_id="$BASELINE_TASK_ID" candidate_model.task_id="$CANDIDATE_TASK_ID" clearml.project_name=my-project clearml.task_name=my-run
   ```

   ```bash
   cy-report comparison_dir="runs/my-project/my-run%2Fcompare-${COMPARE_TASK_ID}/compare" clearml.project_name=my-project clearml.task_name=my-run
   ```

   ```bash
   cy ground_truth=data/ground_truth.csv compare.baseline_model.task_id="$BASELINE_TASK_ID" clearml.project_name=my-project clearml.task_name=my-run
   ```

## 4. FCOS apmācība ar Albumentations

Saglabājiet JSON failā `augmentation/flip.json`, pārbaudiet konfigurāciju un izmantojiet to pašu modeļu saimi apmācībai un prognozēšanai. Pēc apmācības atjauniniet `TRAIN_TASK_ID`.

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

   ```bash
   cy-train --cfg job model=fcos/resnet50_fpn transforms=albumentations transforms.pipeline_file=augmentation/flip.json ground_truth=data/ground_truth.csv
   ```

   ```bash
   cy-train model=fcos/resnet50_fpn transforms=albumentations transforms.pipeline_file=augmentation/flip.json ground_truth=data/ground_truth.csv clearml.project_name=my-project clearml.task_name=my-run
   ```

   ```bash
   cy-predict model=fcos/resnet50_fpn weights="$TRAIN_TASK_ID" ground_truth=data/ground_truth.csv clearml.project_name=my-project clearml.task_name=my-run
   ```

## 5. GPU resursdatora sagatavošana

Ja vajadzīgs, iestatiet spoguļserveri. Lejupielādējiet svarus, apskatiet pakešu lielumus un izmēriet trūkstošās vērtības. Ar `--dry-run` pārbaudiet dublikātus pirms aizstāšanas ar reflink kloniem.

   ```bash
   export GHR=https://artifactory.example/artifactory/github-files
   ```

   ```bash
   cy-download-weights
   ```

   ```bash
   cy-batch-estimate --list
   ```

   ```bash
   cy-batch-estimate --imgsz 640 --devices 0,1 --gpu-counts 1,2
   ```

   ```bash
   cy-dedup --dry-run
   ```

   ```bash
   cy-dedup
   ```

## 6. Eksports uz ONNX un TensorRT

Eksportējiet ar CPU, uz GPU 0 izveidojiet FP16 dzini un pārbaudiet to ar `test` datiem. Pēc attiecīgajiem soļiem iestatiet `ONNX_TASK_ID` un `BUILD_TASK_ID`.

   ```bash
   cy-export model=fasterrcnn/resnet50_fpn weights=weights/best.pt clearml.project_name=my-project clearml.task_name=my-run
   ```

   ```bash
   cy-export model=fasterrcnn/resnet50_fpn export.operation=build export.device=0 export.precision=fp16 export.onnx="runs/my-project/my-run%2Fexport-${ONNX_TASK_ID}/export/model.onnx" clearml.project_name=my-project clearml.task_name=my-run
   ```

   ```bash
   cy-export model=fasterrcnn/resnet50_fpn export.operation=verify export.device=0 export.precision=fp16 export.engine="runs/my-project/my-run%2Fexport-${BUILD_TASK_ID}/export/model.engine" weights=weights/best.pt ground_truth=data/ground_truth.csv clearml.project_name=my-project clearml.task_name=my-run
   ```

## 7. Vairāki Hydra palaidieni

Vispirms pārbaudiet vienu konfigurāciju. Lietojiet `-m` atsevišķi no `--cfg`, lai apmācītu modeli ar katru norādīto epohu skaitu.

   ```bash
   cy-train --cfg job ground_truth=data/ground_truth.csv ultralytics.epochs=50 clearml.project_name=my-project clearml.task_name=my-run
   ```

   ```bash
   cy-train -m ground_truth=data/ground_truth.csv ultralytics.epochs=50,100 clearml.project_name=my-project clearml.task_name=my-run
   ```

[CY dokumentācija](README.lv.md)
