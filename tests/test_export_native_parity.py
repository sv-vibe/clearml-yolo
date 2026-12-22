"""Export replacements must reproduce the native PyTorch, torchvision and timm results."""

from typing import Any, cast

import pytest
import timm
import torch
from torch import Tensor
from torchvision.models.detection.image_list import ImageList
from torchvision.ops import batched_nms

from clearml_yolo.adapters.export.positions import ExportDinoRotary, ExportViTIntermediates
from clearml_yolo.adapters.export.tensors import MAX_NMS_PROPOSALS, TensorizedDetector, padded_nms
from clearml_yolo.adapters.fasterrcnn.model import build_model
from clearml_yolo.adapters.torchvision.assets import TIMM_MODELS

_INTERMEDIATES: dict[str, Any] = {
    "indices": [2, 5, 8, 11],
    "norm": True,
    "output_fmt": "NCHW",
    "intermediates_only": True,
}


@pytest.fixture(autouse=True)
def seeded() -> None:
    torch.manual_seed(17)


def _boxes(*shape: int) -> Tensor:
    corner = torch.rand((*shape, 2), dtype=torch.float64) * 60
    return torch.cat((corner, corner + 5 + torch.rand((*shape, 2), dtype=torch.float64) * 40), dim=-1)


@pytest.mark.parametrize("limit", [7, 60])
def test_padded_nms_matches_torchvision_per_image(limit: int) -> None:
    images, classes, count = 2, 3, 20
    boxes = _boxes(images, classes, count)
    scores = torch.rand((images, classes, count), dtype=torch.float64)
    selected_boxes, selected_scores, _, counts = padded_nms(boxes, scores, 0.4, limit)
    labels = torch.arange(classes).repeat_interleave(count)
    for image in range(images):
        flat_boxes, flat_scores = boxes[image].flatten(0, 1), scores[image].flatten()
        kept = batched_nms(flat_boxes, flat_scores, labels, 0.4)[:limit]
        found = int(counts[image])
        assert 0 < found == len(kept) < classes * count
        torch.testing.assert_close(selected_boxes[image, :found], flat_boxes[kept])
        torch.testing.assert_close(selected_scores[image, :found], flat_scores[kept])
        assert not selected_boxes[image, found:].any()


def _detector(**options: Any) -> Any:
    return build_model("resnet50_fpn", 2, pretrained=False, image_size=(64, 96), **options).double().eval()


def _native_detections(model: Any, images: Tensor, sizes: list[tuple[int, int]]) -> list[dict[str, Tensor]]:
    """Run the native stages after preprocessing, which stays outside the exported graph."""
    canvas = ImageList(images, sizes)
    features = model.backbone(images)
    proposals, _ = model.rpn(canvas, features)
    detections, _ = model.roi_heads(features, proposals, sizes)
    return cast("list[dict[str, Tensor]]", detections)


def test_tensorized_detector_matches_the_native_detector() -> None:
    # A high limit keeps detections of both classes.
    model = _detector(detections_per_img=400)
    # A small canonical size spreads these small proposals over the pyramid levels. Clearing
    # the cached mapper makes the native pooler use it too.
    pooler = model.roi_heads.box_roi_pool
    pooler.canonical_scale = 40
    pooler.scales = pooler.map_levels = None
    images = torch.rand((2, 3, 64, 96), dtype=torch.float64)
    # The second image is padded, so clipping has to use its own size.
    sizes = [(64, 96), (48, 70)]
    with torch.inference_mode():
        expected = _native_detections(model, images, sizes)
        rows, counts = TensorizedDetector(model)(images, torch.tensor(sizes))
    for image, native in enumerate(expected):
        found = int(counts[image])
        assert found == len(native["scores"]) > 0
        assert set(native["labels"].tolist()) == {1, 2}
        torch.testing.assert_close(rows[image, :found, :4], native["boxes"])
        torch.testing.assert_close(rows[image, :found, 4], native["scores"])
        assert rows[image, :found, 5].tolist() == native["labels"].tolist()
        assert not rows[image, found:].any()


def test_tensorized_detector_returns_empty_padded_rows() -> None:
    model = _detector(score_thresh=1.0, detections_per_img=5)
    images = torch.rand((1, 3, 64, 96), dtype=torch.float64)
    with torch.inference_mode():
        rows, counts = TensorizedDetector(model)(images, torch.tensor([[64, 96]]))
    assert counts.tolist() == [0]
    assert rows.shape == (1, 5, 6)
    assert not rows.any()


def test_tensorized_detector_rejects_limits_the_engine_cannot_hold() -> None:
    model = _detector()
    model.rpn._post_nms_top_n["testing"] = MAX_NMS_PROPOSALS + 1
    with pytest.raises(ValueError, match="at most 5000 proposals"):
        TensorizedDetector(model)
    model.rpn._post_nms_top_n["testing"] = 10
    with pytest.raises(ValueError, match="exceeds the available class proposals"):
        TensorizedDetector(model)


def _backbone(preset: str) -> Any:
    options: dict[str, Any] = {"dynamic_img_size": True, "dynamic_img_pad": True}
    return timm.create_model(TIMM_MODELS[preset], pretrained=False, **options).eval()


def test_dinov2_adapter_matches_native_intermediates() -> None:
    source = _backbone("dinov2_small")
    with torch.no_grad():
        # LayerScale starts near zero, which would hide the blocks from the comparison.
        for name, parameter in source.named_parameters():
            if name.endswith("gamma"):
                parameter.fill_(1)
        source.pos_embed.normal_()
    patch = source.patch_embed.patch_size[0]
    images = torch.rand((2, 3, 5 * patch, 7 * patch))
    adapter = ExportViTIntermediates(source)
    with torch.inference_mode():
        expected = source.forward_intermediates(images, **_INTERMEDIATES)
        actual = adapter.forward_intermediates(images, **_INTERMEDIATES)
    assert len(actual) == len(expected) == 4
    for found, native in zip(actual, expected, strict=True):
        torch.testing.assert_close(found, native, atol=1e-4, rtol=1e-4)


def test_dinov2_adapter_rejects_other_feature_requests() -> None:
    adapter = ExportViTIntermediates(torch.nn.Identity())
    with pytest.raises(ValueError, match="Unsupported DINO intermediate"):
        adapter.forward_intermediates(torch.zeros((1, 3, 14, 14)), indices=[1])


def test_dinov3_rotary_positions_match_native() -> None:
    rope = _backbone("dinov3_small").rope
    torch.testing.assert_close(ExportDinoRotary(rope).get_embed((5, 7)), rope.get_embed((5, 7)))
    rope.normalize_coords = "max"
    with pytest.raises(ValueError, match="Unsupported DINOv3 rotary"):
        ExportDinoRotary(rope).get_embed((5, 7))
