"""The YOLO generations CY supports: YOLOv10 and newer.

Ultralytics names every earlier generation ``yolov<digit>``, in weight files and in the
architecture YAML that most checkpoints record. The official YOLOv8 weights and models
fine-tuned from them record no YAML name, so their layer types identify them instead.
"""

import re
from collections.abc import Collection
from pathlib import PurePath

_UNSUPPORTED = re.compile(r"yolov[1-9](?!\d)", re.IGNORECASE)

# Feature blocks of YOLOv3, v5, v8 and v9. YOLOv10 reuses C2f, so a block introduced by a
# supported generation takes precedence.
_EARLIER_BLOCKS = frozenset({"Bottleneck", "C3", "C3Ghost", "C2f", "RepNCSPELAN4", "ELAN1"})
_SUPPORTED_BLOCKS = frozenset({"SCDown", "PSA", "C2fCIB", "v10Detect", "C3k2", "C2PSA", "A2C2f"})


def is_unsupported_yolo(name: str | PurePath) -> bool:
    """Whether a weight or architecture file name denotes a generation before YOLOv10."""
    return _UNSUPPORTED.match(re.split(r"[/\\]", str(name))[-1]) is not None


def reject_unsupported_yolo(name: str | PurePath, *, source: str | PurePath | None = None) -> None:
    """Fail for a generation before YOLOv10; ``source`` names the checkpoint that recorded it."""
    if is_unsupported_yolo(name):
        described = f"{source} (architecture {name})" if source is not None else str(name)
        raise ValueError(f"Unsupported YOLO model {described}: CY supports YOLOv10 and newer")


def reject_unsupported_layers(layers: Collection[str], *, source: str | PurePath) -> None:
    """Fail for a checkpoint built from the blocks of a generation before YOLOv10."""
    earlier = _EARLIER_BLOCKS.intersection(layers)
    if earlier and _SUPPORTED_BLOCKS.isdisjoint(layers):
        raise ValueError(
            f"Unsupported YOLO model {source} (layers {', '.join(sorted(earlier))}): CY supports YOLOv10 and newer"
        )
