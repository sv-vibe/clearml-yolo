"""Approved DEIMv2 and D-FINE sources with matching native backbone selections."""

from pathlib import Path

from clearml_yolo.core.assets import DEIM_REVISION, SOURCE_TREES, AssetSpec, HubAsset, SourceKind

_DISTILLED = {
    "s": ("vitt_distill.pt", "1YMTq_woOLjAcZnHSYNTsNg7f0ahj5LPs"),
    "m": ("vittplus_distill.pt", "1COHfjzq5KfnEaXTluVGEOMdhpuVcG6Jt"),
}
_DINO = {"l": ("vits16", "08c60483"), "x": ("vits16plus", "4057cbaa")}
_HGNET = {
    "n": ("B0", "70a372e8cbc59b34c5da2943261ecb633faf304a58e7e05461a27bd8d8b7f3d1"),
    "s": ("B0", "70a372e8cbc59b34c5da2943261ecb633faf304a58e7e05461a27bd8d8b7f3d1"),
    "m": ("B2", "41272985db6136ac11732b246c7ea794dcc203d0a8cbc463152c840b9d9f22d1"),
    "l": ("B4", "a72ad8d32902c90f5fa07f642034955d0ed9149c46d4d97f0e2ec36344d24bea"),
    "x": ("B5", "812d5cde50e415abfb1ea1dd27121fa4f861522a327e48033a3cea8d604b3545"),
}
_HUB_DINO = {
    "l": (
        "114c1379950215c8b35dfcd4e90a5c251dde0d32",
        "4610ad75edef83e75afdebf162d148dc628045ea6cbb83d67d4708c709c4f91d",
    ),
    "x": (
        "c93d816fc9e567563bc068f01475bec89cc634a6",
        "208146e499dace99e4c9376ddb8a26f77d64c31c46c4dc4b86ff8bc63b0235e2",
    ),
}


def huggingface_backbone_asset(preset: str) -> AssetSpec:
    """Pinned official source representation, distinct from original Meta files."""
    name, _ = _DINO[preset]
    revision, checksum = _HUB_DINO[preset]
    repository = f"facebook/dinov3-{name}-pretrain-lvd1689m"
    from huggingface_hub import constants

    return AssetSpec(
        backend="deimv2",
        preset=preset,
        filename="model.safetensors",
        canonical_url=f"https://huggingface.co/{repository}/resolve/{revision}/model.safetensors",
        revision=revision,
        checksum=checksum,
        override="model.train.backbone_weights",
        hub=HubAsset(
            repository=repository,
            revision=revision,
            filename="model.safetensors",
            cache_dir=Path(constants.HF_HUB_CACHE).expanduser().resolve(),
        ),
        access_requirement=(
            "Accept the official Facebook DINOv3 repository license and use HF_TOKEN "
            "or the standard Hugging Face token file, or provide the original Meta .pth."
        ),
    )


def source_asset(kind: SourceKind = "deim-source") -> AssetSpec:
    tree = SOURCE_TREES[kind]
    return AssetSpec(
        backend=tree.backend,
        preset="source",
        filename=f"{tree.revision}.tar.gz",
        canonical_url=f"{tree.repository}/archive/{tree.revision}.tar.gz",
        revision=tree.revision,
        override="model.source_dir",
        kind=kind,
    )


def dfine_backbone_asset(preset: str) -> AssetSpec:
    """Original ImageNet HGNetv2 stage-one weights used by the upstream recipes."""
    name, checksum = _HGNET[preset]
    filename = f"PPHGNetV2_{name}_stage1.pth"
    return AssetSpec(
        backend="dfine",
        preset=preset,
        filename=filename,
        canonical_url=f"https://github.com/Peterande/storage/releases/download/dfinev1.0/{filename}",
        revision="dfinev1.0",
        checksum=checksum,
        override="model.train.backbone_weights",
    )


def backbone_asset(preset: str) -> AssetSpec:
    if preset in _DISTILLED:
        filename, identifier = _DISTILLED[preset]
        url = f"https://drive.usercontent.google.com/download?id={identifier}&export=download&confirm=t"
        checksum = None
        access = "Use the official DEIMv2 README's ViT-Tiny/ViT-Tiny+ download if Google Drive requests confirmation."
    else:
        name, checksum = _DINO[preset]
        filename = f"dinov3_{name}_pretrain_lvd1689m-{checksum}.pth"
        url = f"https://dl.fbaipublicfiles.com/dinov3/dinov3_{name}/{filename}"
        access = (
            "Meta DINOv3 weights require accepting the DINOv3 license and obtaining access at "
            "https://ai.meta.com/resources/models-and-libraries/dinov3-downloads/. "
            "Download the matching original .pth with your authorized link "
            "and copy it to the destination."
        )
    return AssetSpec(
        backend="deimv2",
        preset=preset,
        filename=filename,
        canonical_url=url,
        revision=DEIM_REVISION,
        checksum=checksum,
        override="model.train.backbone_weights",
        access_requirement=access,
    )
