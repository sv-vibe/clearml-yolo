"""Describe the backbone files that the original MMDetection configs start from."""

from pathlib import Path

from clearml_yolo.core.assets import AssetSpec

# MMDetection publishes no checksum for these files; these are the digests of the published bytes.
_CSPNEXT = {
    "rtmdet_tiny": (
        "cspnext-tiny_imagenet_600e.pth",
        "23f02f06b61d25876524fcc1df7c0e324f6112ac8cf8ff67c5495ea8b50b3675",
    ),
    "rtmdet_s": (
        "cspnext-s_imagenet_600e.pth",
        "75a48624f43692bfd54dca54489e40e49c90756ed72f9a01e60674ade6fea614",
    ),
}
_CSPNEXT_ROOT = "https://download.openmmlab.com/mmdetection/v3.0/rtmdet/cspnext_rsb_pretrain/"
# MMEngine resolves torchvision://resnet50 to the first ImageNet weights, not to the newer default.
_RESNET50 = "resnet50-0676ba61.pth"


def pretrained_asset(preset: str) -> AssetSpec:
    if preset in _CSPNEXT:
        filename, checksum = _CSPNEXT[preset]
        url, cache = _CSPNEXT_ROOT + filename, None
    else:
        from torch import hub

        filename, checksum = _RESNET50, "0676ba61"
        url, cache = "https://download.pytorch.org/models/" + filename, Path(hub.get_dir()) / "checkpoints"
    return AssetSpec(
        backend="mmdet",
        preset=preset,
        filename=filename,
        canonical_url=url,
        checksum=checksum,
        override="model.train.backbone_weights",
        cache_candidates=(cache / filename,) if cache is not None else (),
        native_cache=cache.resolve() if cache is not None else None,
    )
