# cy-dedup

**English** · [Русский](./cy-dedup.ru.md) · [Latviešu](./cy-dedup.lv.md)

Reclaim disk space when several cached datasets contain byte-identical images with the same filename. The command replaces duplicate files with reflink clones that share disk blocks. It runs locally without ClearML or FiftyOne. Start with `--dry-run` to count candidates without changing files.

> Stop all processes that use the cache before running this command. Keep the cache free of other writers until the command finishes.

## Examples

```bash
cy-dedup --dry-run
```

Count duplicate images in `CY_HOME/.cache` without modifying files.

```bash
cy-dedup
```

Replace duplicates in `CY_HOME/.cache` with reflink clones.

```bash
cy-dedup .cache/clearml-yolo/datasets
```

Limit the operation to the prepared datasets. Relative paths start in the current directory. If `dataset_cache_dir` points elsewhere, pass its path explicitly. The default scan covers only `CY_HOME/.cache`.

## Syntax and arguments

```text
cy-dedup [-h] [--dry-run] [directory]
```

Use an existing directory inside `CY_HOME`. Without `CY_HOME`, the default is `.cache` under the current directory. The root must not be a symlink. The recursive scan skips symlinks.

## How it works

Names (including case), sizes, SHA-256 digests and every byte must match. CY skips hard-linked files and pairs on different filesystems. It validates a temporary clone, preserves ownership, permissions, extended attributes and modification time, then replaces the duplicate atomically. Concurrent changes abort replacement.

## Output

```text
scanned=5 duplicates=2 reflinked=0 skipped=2 failures=0
```

On Linux the filesystem must support `FICLONE`. Unsupported pairs count as `skipped`. A dry run does not test reflink support. `cy-dedup` never falls back to copying or hard links.

```text
Skipped unsupported reflink /workspace/project/.cache/b/img.jpg: [Errno 95] filesystem does not support FICLONE
Skipped existing hardlink: /workspace/project/.cache/x/img.jpg
Skipped cross-device duplicate: <path>
Failed /workspace/project/.cache/y/img.jpg: [Errno 13] Permission denied: '/workspace/project/.cache/y/img.jpg'
```

## Common errors

`failures=0` means success even with skipped files. Exit code `1` indicates failures during the scan. Code `2` means the scan never started. Verify the directory and its location.

```text
cy-dedup: error: [Errno 2] No such file or directory: '/workspace/project/.cache'
```

```text
cy-dedup: error: [Errno 20] expected a directory: '.cache/note.txt'
```

```text
cy-dedup: error: Directory must not be a symlink: lnk
```

```text
cy-dedup: error: Project write destination ../.. must be contained beneath CY_HOME=/workspace/project; choose a destination inside CY_HOME or select the intended project workspace. External input and library configuration paths remain supported.
```

## See also

[Manual index](../README.md) · [Configuration](../configuration/README.md) · [Workspace](../workspace.md) · [Glossary](../../GLOSSARY.md)
