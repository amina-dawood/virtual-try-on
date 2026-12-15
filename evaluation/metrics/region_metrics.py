"""
Region-aware Garment MAE & Outside-Mask MAE helpers for 768x1024 VTON evaluation,
complementing SSIM, AlexNet LPIPS, Clean-FID, and Unpaired CLIP-I.
"""
from __future__ import annotations
from PIL import Image


def compute_region_mae(
    reference_pil: Image.Image,
    prediction_pil: Image.Image,
    mask_pil: Image.Image,
) -> dict[str, float]:
    """Computes normalized [0, 1] pixel MAE separately inside and outside the binary try-on mask."""
    w, h = reference_pil.size
    ref_b = reference_pil.convert("RGB").tobytes()
    pred_b = prediction_pil.convert("RGB").resize((w, h), Image.Resampling.LANCZOS).tobytes()
    mask_b = mask_pil.convert("L").resize((w, h), Image.Resampling.NEAREST).tobytes()

    in_sum, in_cnt = 0.0, 0
    out_sum, out_cnt = 0.0, 0
    total_px = len(mask_b)
    for idx in range(total_px):
        o = idx * 3
        diff = (abs(ref_b[o] - pred_b[o]) + abs(ref_b[o + 1] - pred_b[o + 1]) + abs(ref_b[o + 2] - pred_b[o + 2])) / (
            3.0 * 255.0
        )
        if mask_b[idx] >= 128:
            in_sum += diff
            in_cnt += 1
        else:
            out_sum += diff
            out_cnt += 1

    return {
        "garment_mae": round(in_sum / max(1, in_cnt), 6),
        "outside_mae": round(out_sum / max(1, out_cnt), 6),
    }
