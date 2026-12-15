"""
Dupatta-Aware Expanded Mask & Soft-Feathered Pixel Paste-Back utilities.
Expands tight masks for trailing Pakistani dupattas and flared kameez hems while
protecting the wearer's head/face and footwear regions.
"""
from __future__ import annotations
from PIL import Image, ImageFilter


def build_dupatta_aware_mask_pil(
    person_pil: Image.Image,
    base_mask_pil: Image.Image,
    dilate_radius: int = 9,
    head_protect_frac: float = 0.17,
    feet_protect_frac: float = 0.93,
) -> Image.Image:
    """Expands binary agnostic mask laterally/downward while clamping protected head and feet zones."""
    w, h = person_pil.size
    mask_l = base_mask_pil.convert("L").resize((w, h), Image.Resampling.NEAREST)
    kernel_size = max(3, dilate_radius * 2 + 1)
    if kernel_size % 2 == 0:
        kernel_size += 1
    expanded = mask_l.filter(ImageFilter.MaxFilter(size=kernel_size))

    base_px = mask_l.load()
    exp_px = expanded.load()
    head_y = int(round(h * head_protect_frac))
    feet_y = int(round(h * feet_protect_frac))
    for y in range(h):
        if y < head_y or y > feet_y:
            for x in range(w):
                exp_px[x, y] = base_px[x, y]

    return expanded.point(lambda p: 255 if p >= 128 else 0)


def soft_feathered_composite(
    original_pil: Image.Image,
    generated_pil: Image.Image,
    mask_pil: Image.Image,
    erode_px: int = 3,
    blur_sigma: float = 4.0,
) -> Image.Image:
    """Composites generated 768x1024 garment pixels with Gaussian seam feathering."""
    w, h = original_pil.size
    orig = original_pil.convert("RGB")
    gen = generated_pil.convert("RGB").resize((w, h), Image.Resampling.LANCZOS)
    mask = mask_pil.convert("L").resize((w, h), Image.Resampling.NEAREST)
    if erode_px > 0:
        mask = mask.filter(ImageFilter.MinFilter(size=erode_px * 2 + 1))
    alpha = mask.filter(ImageFilter.GaussianBlur(radius=blur_sigma))
    return Image.composite(gen, orig, alpha)
