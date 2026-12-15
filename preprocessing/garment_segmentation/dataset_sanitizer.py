"""
Dataset sanitization utilities for Pakistani Virtual Try-On (PK-VTON):
- 64-bit horizontal gradient dHash near-duplicate leak detection between train and holdout splits.
- Strict pure-white (RGB >= 252) internal garment cutout hole ratio estimation (protects ivory/cream fabrics).
- Biased Western caption template cleanup ('short sleeve', 'boat neck') for Pakistani outfits.
"""
from __future__ import annotations
import re
from PIL import Image

BIASED_PHRASES = (
    r"\bshort[-\s]+sleeved?\b",
    r"\bboat[-\s]+neck(?:line)?\b",
    r"\bsleeveless\b",
    r"\bwith\s+border\s+with\s+border\b",
)


def compute_dhash_64(img: Image.Image) -> int:
    """Computes a 64-bit horizontal gradient difference hash (dHash) using Pillow raw bytes."""
    gray = img.convert("L").resize((9, 8), Image.Resampling.BILINEAR)
    px = gray.tobytes()
    bits = 0
    for row in range(8):
        offset = row * 9
        for col in range(8):
            bits = (bits << 1) | (1 if px[offset + col] > px[offset + col + 1] else 0)
    return bits


def normalized_hamming_distance(hash_a: int, hash_b: int) -> float:
    """Returns normalized Hamming distance in [0.0, 1.0] across 64-bit dHashes."""
    return ((hash_a ^ hash_b).bit_count()) / 64.0


def find_near_duplicate_leaks(
    train_hashes: dict[str, int],
    benchmark_hashes: dict[str, int],
    max_distance: float = 0.12,
) -> list[tuple[str, str, float]]:
    """Flags training files within `max_distance` dHash Hamming distance of any benchmark image."""
    leaks: list[tuple[str, str, float]] = []
    for tr_name, tr_h in train_hashes.items():
        for bm_name, bm_h in benchmark_hashes.items():
            dist = normalized_hamming_distance(tr_h, bm_h)
            if dist <= max_distance:
                leaks.append((tr_name, bm_name, round(dist, 4)))
    return leaks


def estimate_pure_white_ratio(img: Image.Image, white_thresh: int = 252) -> float:
    """
    Measures fraction of strict pure-white pixels (R, G, B >= 252).
    Threshold 252 avoids false positives on light ivory/off-white Pakistani suits (RGB 242-249).
    """
    rgb = img.convert("RGB")
    raw = rgb.tobytes()
    total_px = len(raw) // 3
    if total_px == 0:
        return 0.0
    pure_white = 0
    for i in range(0, len(raw), 3):
        if raw[i] >= white_thresh and raw[i + 1] >= white_thresh and raw[i + 2] >= white_thresh:
            pure_white += 1
    return pure_white / float(total_px)


def sanitize_pakistani_caption(
    raw_caption: str,
    fallback: str = "Pakistani traditional embroidered shalwar kameez",
) -> str:
    """Strips biased Western sleeve/neckline auto-tags while preserving color and fabric descriptors."""
    cleaned = raw_caption.strip()
    for pat in BIASED_PHRASES:
        cleaned = re.sub(pat, "", cleaned, flags=re.IGNORECASE)
    cleaned = re.sub(r"\s*,\s*,+", ", ", cleaned)
    cleaned = re.sub(r"\s{2,}", " ", cleaned).strip(" ,.-")
    if not cleaned:
        return fallback
    low = cleaned.lower()
    if "pakistani" not in low and "kameez" not in low and "kurta" not in low:
        cleaned = f"Pakistani {cleaned} shalwar kameez"
    return cleaned
