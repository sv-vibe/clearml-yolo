# Scenarios

**English** · [Русский](./scenarios.ru.md) · [Latviešu](./scenarios.lv.md)

Start in your project directory after [installation](installation.md). Replace example paths, task IDs and class names with your own.

## 1. First run

Set the workspace, create the YAML configuration, convert YOLO annotations to CSV and launch the pipeline.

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

## 2. Run individual stages

Train the model. Set `TRAIN_TASK_ID` to its ClearML task ID before prediction and evaluation.

   ```bash
   cy-train ground_truth=data/ground_truth.csv clearml.project_name=my-project clearml.task_name=my-run
   ```

   ```bash
   cy-predict weights="$TRAIN_TASK_ID" ground_truth=data/ground_truth.csv output=runs/my-run/predict.csv clearml.project_name=my-project clearml.task_name=my-run
   ```

   ```bash
   cy-metrics predictions=runs/my-run/predict.csv ground_truth=data/ground_truth.csv clearml.project_name=my-project clearml.task_name=my-run
   ```

For a local checkpoint, set one threshold per evaluated class from `metrics_best_confidences_val.csv`. Compare first, generate reports and validate on the selected splits.

   ```bash
   cy-compare ground_truth=data/ground_truth.csv candidate_model.source=local candidate_model.weights="runs/my-project/my-run%2Ftrain-${TRAIN_TASK_ID}/detect/my-run%2Ftrain/weights/best.pt" 'candidate_model.thresholds={defect: 0.35}' output_dir=runs/my-run/compare clearml.project_name=my-project clearml.task_name=my-run
   ```

   ```bash
   cy-report comparison_dir=runs/my-run/compare clearml.project_name=my-project clearml.task_name=my-run
   ```

   ```bash
   cy-val weights="$TRAIN_TASK_ID" ground_truth=data/ground_truth.csv 'splits=[val,test]' clearml.project_name=my-project clearml.task_name=my-run
   ```

## 3. Compare with a baseline

Use two ClearML task IDs. Set `COMPARE_TASK_ID` to the comparison task ID before generating the report. The final example sets the baseline inside a complete pipeline.

   ```bash
   cy-compare ground_truth=data/ground_truth.csv baseline_model.task_id="$BASELINE_TASK_ID" candidate_model.task_id="$CANDIDATE_TASK_ID" clearml.project_name=my-project clearml.task_name=my-run
   ```

   ```bash
   cy-report comparison_dir="runs/my-project/my-run%2Fcompare-${COMPARE_TASK_ID}/compare" clearml.project_name=my-project clearml.task_name=my-run
   ```

   ```bash
   cy ground_truth=data/ground_truth.csv compare.baseline_model.task_id="$BASELINE_TASK_ID" clearml.project_name=my-project clearml.task_name=my-run
   ```

## 4. Train FCOS with Albumentations

Save the JSON as `augmentation/flip.json`, inspect the configuration, then train and predict with the same model family. Update `TRAIN_TASK_ID` after training.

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

## 5. Prepare a GPU host

If necessary, configure a mirror. Download weights, list batch sizes and measure missing entries. Inspect duplicates with `--dry-run` before replacing them with reflink clones.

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

## 6. Export to ONNX and TensorRT

Export on CPU, build the FP16 engine on GPU 0 and verify on `test`. Set `ONNX_TASK_ID` and `BUILD_TASK_ID` after the corresponding steps.

   ```bash
   cy-export model=fasterrcnn/resnet50_fpn weights=weights/best.pt clearml.project_name=my-project clearml.task_name=my-run
   ```

   ```bash
   cy-export model=fasterrcnn/resnet50_fpn export.operation=build export.device=0 export.precision=fp16 export.onnx="runs/my-project/my-run%2Fexport-${ONNX_TASK_ID}/export/model.onnx" clearml.project_name=my-project clearml.task_name=my-run
   ```

   ```bash
   cy-export model=fasterrcnn/resnet50_fpn export.operation=verify export.device=0 export.precision=fp16 export.engine="runs/my-project/my-run%2Fexport-${BUILD_TASK_ID}/export/model.engine" weights=weights/best.pt ground_truth=data/ground_truth.csv clearml.project_name=my-project clearml.task_name=my-run
   ```

## 7. Hydra multirun

Preview one configuration first. Run `-m` separately from `--cfg` to train once per epoch count.

   ```bash
   cy-train --cfg job ground_truth=data/ground_truth.csv ultralytics.epochs=50 clearml.project_name=my-project clearml.task_name=my-run
   ```

   ```bash
   cy-train -m ground_truth=data/ground_truth.csv ultralytics.epochs=50,100 clearml.project_name=my-project clearml.task_name=my-run
   ```

[CY documentation](README.md)
