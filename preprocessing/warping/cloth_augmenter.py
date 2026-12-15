"""
Cloth-only geometric augmentation and synthetic occlusion cutout dropout (E7 Anti-Shortcut).
Applied strictly to training garment inputs (never horizontally flipped, preserving asymmetric
Pakistani dupatta shoulder drape) to prevent spatial (x, y) copy-paste shortcuts.
"""
from __future__ import annotations
import math
import random
from PIL import Image, ImageDraw, ImageEnhance


class AntiShortcutClothAugmenter:
    """Breaks pixel-aligned coordinate co-adaptation between GarmentUNet and Try-On UNet."""

    def __init__(
        self,
        geom_prob: float = 0.90,
        hole_prob: float = 0.50,
        color_prob: float = 0.25,
        scale_range: tuple[float, float] = (0.80, 1.18),
        max_shift_frac: float = 0.12,
        max_rot_deg: float = 12.0,
    ):
        self.geom_prob = geom_prob
        self.hole_prob = hole_prob
        self.color_prob = color_prob
        self.scale_range = scale_range
        self.max_shift_frac = max_shift_frac
        self.max_rot_deg = max_rot_deg

    def __call__(self, cloth_pil: Image.Image, rng: random.Random | None = None) -> Image.Image:
        r = rng or random
        img = cloth_pil.convert("RGB")
        w, h = img.size

        if r.random() < self.geom_prob:
            scale = r.uniform(*self.scale_range)
            angle = r.uniform(-self.max_rot_deg, self.max_rot_deg)
            dx = int(round(r.uniform(-self.max_shift_frac, self.max_shift_frac) * w))
            dy = int(round(r.uniform(-self.max_shift_frac, self.max_shift_frac) * h))

            nw, nh = max(16, int(round(w * scale))), max(16, int(round(h * scale)))
            scaled = img.resize((nw, nh), Image.Resampling.BICUBIC)
            canvas = Image.new("RGB", (w, h), (255, 255, 255))
            canvas.paste(scaled, ((w - nw) // 2 + dx, (h - nh) // 2 + dy))
            img = canvas.rotate(angle, resample=Image.Resampling.BICUBIC, fillcolor=(255, 255, 255))

        if r.random() < self.hole_prob:
            img = self._inject_synthetic_cutout_blobs(img, r)

        if r.random() < self.color_prob:
            img = ImageEnhance.Brightness(img).enhance(r.uniform(0.95, 1.05))
            img = ImageEnhance.Contrast(img).enhance(r.uniform(0.95, 1.05))

        return img

    @staticmethod
    def _inject_synthetic_cutout_blobs(img: Image.Image, r: random.Random) -> Image.Image:
        out = img.copy()
        draw = ImageDraw.Draw(out)
        w, h = out.size
        for _ in range(r.randint(1, 2)):
            cx = r.randint(int(w * 0.28), int(w * 0.72))
            cy = r.randint(int(h * 0.26), int(h * 0.74))
            rx = r.randint(max(8, int(w * 0.035)), max(14, int(w * 0.075)))
            ry = r.randint(max(10, int(h * 0.030)), max(18, int(h * 0.065)))
            for lobe in range(3):
                ang = (2.0 * math.pi * lobe) / 3.0
                ox = int(round(math.cos(ang) * rx * 0.35))
                oy = int(round(math.sin(ang) * ry * 0.35))
                draw.ellipse((cx + ox - rx, cy + oy - ry, cx + ox + rx, cy + oy + ry), fill=(255, 255, 255))
        return out
