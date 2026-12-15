"""Automated CPU unit tests for PK-VTON dataset sanitization, E7 config guards, and FastAPI preprocessing."""
from __future__ import annotations
import io
import random
import unittest
from PIL import Image

from backend.app.main import build_health_payload
from backend.app.preprocessing import TARGET_H, TARGET_W, prepare_tryon_conditioning, validate_and_normalize_rgb
from backend.app.schemas import TryOnJobRequest
from evaluation.metrics.region_metrics import compute_region_mae
from models.catvton.baseline_spec import CatVTONComparisonSpec
from models.idm_vton.asymmetric_lora import E7AsymmetricLoRAConfig
from preprocessing.garment_segmentation.dataset_sanitizer import (
    compute_dhash_64,
    estimate_pure_white_ratio,
    find_near_duplicate_leaks,
    sanitize_pakistani_caption,
)
from preprocessing.warping.cloth_augmenter import AntiShortcutClothAugmenter


def _encode_png(w: int, h: int, color: tuple[int, int, int]) -> bytes:
    im = Image.new("RGB", (w, h), color)
    buf = io.BytesIO()
    im.save(buf, format="PNG")
    return buf.getvalue()


class TestPKVTONPipeline(unittest.TestCase):
    def test_caption_sanitizer_removes_western_bias(self):
        raw = "navy blue short sleeve boat neck tunic, with border with border"
        cleaned = sanitize_pakistani_caption(raw)
        self.assertNotIn("short sleeve", cleaned.lower())
        self.assertNotIn("boat neck", cleaned.lower())
        self.assertIn("pakistani", cleaned.lower())

    def test_pure_white_threshold_protects_ivory_fabric(self):
        ivory = Image.new("RGB", (64, 64), (247, 245, 240))
        pure_hole = Image.new("RGB", (64, 64), (254, 254, 254))
        self.assertEqual(estimate_pure_white_ratio(ivory, white_thresh=252), 0.0)
        self.assertEqual(estimate_pure_white_ratio(pure_hole, white_thresh=252), 1.0)

    def test_dhash_near_duplicate_leak_detector(self):
        img = Image.new("RGB", (128, 128), (40, 80, 120))
        for x in range(64):
            for y in range(128):
                img.putpixel((x, y), (200, 180, 140))
        h1 = compute_dhash_64(img)
        leaks = find_near_duplicate_leaks({"PKVTON_00281.jpg": h1}, {"PKVTON_00293.jpg": h1}, max_distance=0.12)
        self.assertEqual(len(leaks), 1)
        self.assertEqual(leaks[0][2], 0.0)

    def test_e7_asymmetric_lora_and_catvton_specs(self):
        cfg = E7AsymmetricLoRAConfig()
        cfg.validate()
        with self.assertRaises(ValueError):
            E7AsymmetricLoRAConfig(warm_start_checkpoint="e6_best.pt").validate()
        with self.assertRaises(ValueError):
            E7AsymmetricLoRAConfig(tryon_rank=16, garment_rank=16).validate()
        cat = CatVTONComparisonSpec()
        self.assertEqual(cat.num_samples, 53)

    def test_cloth_augmenter_preserves_dimensions(self):
        aug = AntiShortcutClothAugmenter(geom_prob=1.0, hole_prob=1.0, color_prob=1.0)
        cloth = Image.new("RGB", (384, 512), (25, 45, 95))
        out = aug(cloth, rng=random.Random(42))
        self.assertEqual(out.size, (384, 512))

    def test_preprocessing_and_schemas_768x1024(self):
        p_bytes = _encode_png(600, 900, (190, 170, 160))
        c_bytes = _encode_png(500, 700, (30, 55, 110))
        p_im, c_im, m_im, summary = prepare_tryon_conditioning(
            p_bytes, c_bytes, None, "maroon short sleeve embroidered kurta", expand_dupatta_mask=True
        )
        self.assertEqual(p_im.size, (TARGET_W, TARGET_H))
        self.assertEqual(c_im.size, (TARGET_W, TARGET_H))
        self.assertEqual(m_im.size, (TARGET_W, TARGET_H))
        self.assertGreater(summary.mask_coverage_ratio, 0.25)
        self.assertNotIn("short sleeve", summary.sanitized_prompt.lower())

        with self.assertRaises(ValueError):
            validate_and_normalize_rgb(_encode_png(120, 120, (0, 0, 0)))

        req = TryOnJobRequest(garment_description="Pakistani emerald lawn suit", category="full_outfit")
        req.validate()
        self.assertEqual(build_health_payload()["group_id"], "BSEF23-19")

    def test_region_mae_outside_mask_zero_when_preserved(self):
        ref = Image.new("RGB", (64, 64), (100, 120, 140))
        pred = ref.copy()
        mask = Image.new("L", (64, 64), 0)
        for x in range(16, 48):
            for y in range(16, 48):
                mask.putpixel((x, y), 255)
                pred.putpixel((x, y), (150, 120, 140))
        scores = compute_region_mae(ref, pred, mask)
        self.assertEqual(scores["outside_mae"], 0.0)
        self.assertGreater(scores["garment_mae"], 0.0)


if __name__ == "__main__":
    unittest.main()
