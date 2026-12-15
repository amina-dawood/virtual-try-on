"""
768x1024 image validation, EXIF-safe aspect normalization, dupatta-aware mask expansion,
and Pakistani garment prompt sanitization for the PK-VTON FastAPI backend.
"""
from __future__ import annotations
import io
from PIL import Image, ImageOps

from backend.app.schemas import PreprocessSummary
from preprocessing.garment_segmentation.dataset_sanitizer import sanitize_pakistani_caption
from preprocessing.human_parsing.dupatta_mask import build_dupatta_aware_mask_pil, soft_feathered_composite

TARGET_W = 768
TARGET_H = 1024
MIN_SIDE_PX = 256


def validate_and_normalize_rgb(image_bytes: bytes, pad_color: tuple[int, int, int] = (255, 255, 255)) -> Image.Image:
    """Decodes an uploaded image, checks minimum resolution, and pads/resizes cleanly to 768x1024."""
    img = Image.open(io.BytesIO(image_bytes))
    img = ImageOps.exif_transpose(img).convert("RGB")
    w, h = img.size
    if w < MIN_SIDE_PX or h < MIN_SIDE_PX:
        raise ValueError(f"Image resolution ({w}x{h}) is below minimum {MIN_SIDE_PX}px requirement.")
    return ImageOps.pad(img, (TARGET_W, TARGET_H), method=Image.Resampling.LANCZOS, color=pad_color)


def prepare_tryon_conditioning(
    person_bytes: bytes,
    cloth_bytes: bytes,
    mask_bytes: bytes | None,
    raw_caption: str,
    expand_dupatta_mask: bool = True,
) -> tuple[Image.Image, Image.Image, Image.Image, PreprocessSummary]:
    """Normalizes person, garment, and mask inputs to 768x1024 and returns conditioning metadata."""
    person_img = validate_and_normalize_rgb(person_bytes, pad_color=(245, 245, 245))
    cloth_img = validate_and_normalize_rgb(cloth_bytes, pad_color=(255, 255, 255))

    if mask_bytes is not None:
        raw_mask = Image.open(io.BytesIO(mask_bytes)).convert("L")
        mask_img = ImageOps.pad(raw_mask, (TARGET_W, TARGET_H), method=Image.Resampling.NEAREST, color=0)
    else:
        mask_img = Image.new("L", (TARGET_W, TARGET_H), 0)
        box = (int(TARGET_W * 0.18), int(TARGET_H * 0.18), int(TARGET_W * 0.82), int(TARGET_H * 0.88))
        mask_img.paste(255, box)

    if expand_dupatta_mask:
        mask_img = build_dupatta_aware_mask_pil(person_img, mask_img)

    raw_m = mask_img.tobytes()
    coverage = sum(1 for v in raw_m if v >= 128) / float(len(raw_m))
    clean_prompt = sanitize_pakistani_caption(raw_caption)

    summary = PreprocessSummary(
        target_width=TARGET_W,
        target_height=TARGET_H,
        mask_coverage_ratio=round(coverage, 4),
        dupatta_expanded=expand_dupatta_mask,
        sanitized_prompt=clean_prompt,
    )
    return person_img, cloth_img, mask_img, summary


__all__ = [
    "TARGET_W",
    "TARGET_H",
    "validate_and_normalize_rgb",
    "prepare_tryon_conditioning",
    "soft_feathered_composite",
]
