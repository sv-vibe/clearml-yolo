# Pakešu lieluma tabula

[English](./batch-table.md) · [Русский](./batch-table.ru.md) · **Latviešu**

Ja apmācības paketes lielums nav norādīts, CY meklē to failā `CY_HOME/.config/clearml-yolo/batch-sizes.yaml`. Grupējiet ierakstus pēc CUDA ierīces nosaukuma un GiB, attēla lieluma un pilna modeļa ID. Katram GPU norādiet pozitīvu veselu skaitli.

```yaml
# Batch size на одну GPU
NVIDIA GeForce RTX 4090 [24 GiB]:
  640:
    ultralytics/yolo11n: 64   # подобрано вручную
    ultralytics/yolo11s: 32
  1024:
    ultralytics/yolo11n: 16
```

Saglabājiet metadatu komentāru. Priekšroka ir precīzai atbilstībai. Ja tās nav, apstiprināta vērtība `no_capacity` aptur apmācību. Citādi CY var izmantot tuvāko reģistrēto atmiņas apjomu, kas nepārsniedz mērķa ietilpību. Šī vērtība ir aptuvena, tāpēc atkārtojiet mērījumu savā GPU.

```yaml
# clearml-yolo-batch-metadata: {"schema_version": 1, "capacities": {...}, "measured": {...}, "failures": [...], "forced": {...}, "sources": {...}}
```

Pārbaudiet pārklājumu ar [cy-batch-estimate](../commands/cy-batch-estimate.lv.md). Ja pārbaude neizdodas, pārbaudiet modeļu nosaukumus un skaitliskās vērtības.

```bash
cy-batch-estimate --list --models ultralytics/yolo11n,ultralytics/yolo11s
```

```text
Editable table coverage across recorded GPUs and image sizes; no CUDA required.
MODEL	STATUS	REASON	CONTEXT
ultralytics/yolo11n	covered	Editable table entry	NVIDIA GeForce RTX 4090 [24 GiB]; imgsz=640; per_gpu_batch=64; manual
ultralytics/yolo11s	covered	Editable table entry	NVIDIA GeForce RTX 4090 [24 GiB]; imgsz=640; per_gpu_batch=32; manual
Summary: selected=2	covered=2	missing=0	imgsz=640
ultralytics/yolo11n	covered	Editable table entry	NVIDIA GeForce RTX 4090 [24 GiB]; imgsz=1024; per_gpu_batch=16; manual
ultralytics/yolo11s	not_attempted	No table entry or known capacity failure	imgsz=1024
Summary: selected=2	covered=1	missing=1	imgsz=1024
Results: /workspace/project/.config/clearml-yolo/batch-sizes.yaml
```

```text
cy-batch-estimate: error: Invalid batch size table /workspace/project/.config/clearml-yolo/batch-sizes.yaml; repair it before retrying; file preserved
```

[CY dokumentācija](../README.lv.md)
