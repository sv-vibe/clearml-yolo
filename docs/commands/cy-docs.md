# cy-docs

**English** · [Русский](./cy-docs.ru.md) · [Latviešu](./cy-docs.lv.md)

Find the documentation bundled with your installed version of CY. The command prints the root directory, key files and the manual page for each command. Use `--agents-md` to print instructions for your project’s `AGENTS.md`. The command writes only to standard output and requires no connection to ClearML or FiftyOne.

## Examples

```bash
cy-docs
```

Print the documentation directory and paths to the command pages.

```bash
cy-docs --agents-md >> AGENTS.md
```

Append the documentation instructions to the project’s `AGENTS.md`. The shell handles the file write.

## Syntax and arguments

```text
cy-docs [-h] [--agents-md]
```

The command reads `clearml_yolo/_documentation` in an installed package or the repository root in an editable checkout. Follow the [manual index](../README.md) to switch languages. Use `--agents-md` after upgrades to replace the project’s command list. It works even without a bundled manual.

## Output

```text
Documentation of cy-training-pipelines 0.57.0
Root: /workspace/project/.venv/lib/python3.12/site-packages/clearml_yolo/_documentation
Manual index (English): /workspace/project/.venv/lib/python3.12/site-packages/clearml_yolo/_documentation/docs/README.md
Reference (English): /workspace/project/.venv/lib/python3.12/site-packages/clearml_yolo/_documentation/DOCS.md
Glossary: /workspace/project/.venv/lib/python3.12/site-packages/clearml_yolo/_documentation/GLOSSARY.md
Decisions: /workspace/project/.venv/lib/python3.12/site-packages/clearml_yolo/_documentation/DECISIONS.md
Changelog: /workspace/project/.venv/lib/python3.12/site-packages/clearml_yolo/_documentation/CHANGELOG.md
Examples: /workspace/project/.venv/lib/python3.12/site-packages/clearml_yolo/_documentation/examples

Command pages:
cy                   /workspace/project/.venv/lib/python3.12/site-packages/clearml_yolo/_documentation/docs/commands/cy.md
cy-train             /workspace/project/.venv/lib/python3.12/site-packages/clearml_yolo/_documentation/docs/commands/cy-train.md
...
```

Each command’s `--help` also prints a manual path. Use `cy-docs` for the exact path if Hydra replaces a long identifier with `[reference]`.

```text
Documentation: /workspace/project/.venv/lib/python3.12/site-packages/clearml_yolo/_documentation/docs/commands/cy-train.md
Every page: cy-docs
```

## Common errors

When the manual is missing (exit code `1`), follow the versioned URL in stderr or [reinstall from PyPI](../installation.md). Check command arguments for code `2`.

```text
No documentation is installed with cy-training-pipelines. Read https://github.com/sv-vibe/clearml-yolo/blob/v0.57.0/docs/README.md
```

## See also

[Manual index](../README.md) · [Configuration](../configuration/README.md) · [Workspace](../workspace.md) · [Glossary](../../GLOSSARY.md)
