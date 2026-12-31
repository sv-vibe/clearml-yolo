"""Differences between the two upstreams driven by the shared DEIM solver adapter.

DEIMv2 was forked from D-FINE, so configuration, solver, EMA and checkpoint layout have the
same structure. Only the names and capabilities recorded here differ.
"""

from dataclasses import dataclass

from clearml_yolo.core.assets import SOURCE_TREES, SourceKind, SourceTree

_Triple = tuple[float, float, float]


@dataclass(frozen=True)
class SolverFamily:
    source: SourceKind
    config: str
    epochs_key: str
    decoder: str
    postprocessor: str
    mean: _Triple
    std: _Triple
    # D-FINE has no Mosaic, MixUp or CopyBlend; its constructors reject those keys.
    batch_augmentation: bool
    # DEIMv2 receives its backbone path through the config. D-FINE would download into a
    # directory and exit the process on failure, so CY loads its verified file directly.
    configured_backbone: bool

    @property
    def tree(self) -> SourceTree:
        return SOURCE_TREES[self.source]

    @property
    def label(self) -> str:
        return self.tree.label


DEIMV2 = SolverFamily(
    source="deim-source",
    config="configs/deimv2/deimv2_dinov3_{preset}_coco.yml",
    epochs_key="epoches",
    decoder="DEIMTransformer",
    postprocessor="PostProcessor",
    mean=(0.485, 0.456, 0.406),
    std=(0.229, 0.224, 0.225),
    batch_augmentation=True,
    configured_backbone=True,
)
DFINE = SolverFamily(
    source="dfine-source",
    config="configs/dfine/dfine_hgnetv2_{preset}_coco.yml",
    epochs_key="epochs",
    decoder="DFINETransformer",
    postprocessor="DFINEPostProcessor",
    mean=(0.0, 0.0, 0.0),
    std=(1.0, 1.0, 1.0),
    batch_augmentation=False,
    configured_backbone=False,
)
_FAMILIES = {family.tree.backend: family for family in (DEIMV2, DFINE)}


def solver_family(backend: str) -> SolverFamily:
    try:
        return _FAMILIES[backend]
    except KeyError as error:
        raise ValueError(f"Detector {backend!r} does not use the DEIM solver adapter") from error
