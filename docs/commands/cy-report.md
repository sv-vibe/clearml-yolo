# cy-report

**English** · [Русский](./cy-report.ru.md) · [Latviešu](./cy-report.lv.md)

Create two Excel workbooks from a completed [`cy-compare`](cy-compare.md) run. The technical report helps engineers review the comparison, and the business report summarizes the results for stakeholders.

## Examples

Generate both reports from a comparison directory.

```bash
cy-report comparison_dir=runs/my-run/compare clearml.project_name=my-project clearml.task_name=my-run
```

Choose your own report settings and output directory.

```bash
cy-report comparison_dir=runs/my-run/compare report_config_path=configs/report.yaml output_dir=runs/my-run/report \
  clearml.project_name=my-project clearml.task_name=my-run
```

## Syntax and arguments

```text
cy-report [--config-dir DIR] [--config-name NAME] [--cfg job] [KEY=VALUE ...]
```

Point `comparison_dir` at a complete comparison. The command reads the split from `comparison_manifest.json` and checks both referenced workbooks in that directory. Optionally supply YAML via `report_config_path`. The command reuses existing metrics and does not publish to FiftyOne.

## Output

Choose a free `output_dir` under `CY_HOME`. Both `report_dev_<split>.xlsx` and `report_business_<split>.xlsx` are uploaded to ClearML. Check the `Unknown training count` and `Report issues` sheets for classes excluded from count-filtered aggregates.

## Common errors

Existing reports are never overwritten. Restore missing workbooks from the same comparison. `baseline_label` and `candidate_label` supply missing identities only. They cannot resolve a mismatch between a workbook and its manifest.

## See also

[Manual index](../README.md) · [Configuration](../configuration/README.md) · [Workspace](../workspace.md) · [Glossary](../../GLOSSARY.md)
