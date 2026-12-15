"""Typed request and response contracts for the PK-VTON FastAPI preprocessing & try-on service."""
from __future__ import annotations
from dataclasses import asdict, dataclass
from typing import Literal

GarmentCategory = Literal["full_outfit", "upper_kameez", "lower_shalwar"]


@dataclass
class TryOnJobRequest:
    garment_description: str
    category: GarmentCategory = "full_outfit"
    expand_dupatta_mask: bool = True
    guidance_scale: float = 2.0
    num_inference_steps: int = 30

    def validate(self) -> None:
        if not self.garment_description or len(self.garment_description.strip()) < 3:
            raise ValueError("garment_description must contain at least 3 characters.")
        if self.category not in ("full_outfit", "upper_kameez", "lower_shalwar"):
            raise ValueError(f"Unsupported garment category: {self.category}")
        if not (1.0 <= self.guidance_scale <= 7.5):
            raise ValueError("guidance_scale must be between 1.0 and 7.5.")
        if not (10 <= self.num_inference_steps <= 50):
            raise ValueError("num_inference_steps must be between 10 and 50.")

    def to_dict(self) -> dict:
        return asdict(self)


@dataclass
class PreprocessSummary:
    target_width: int
    target_height: int
    mask_coverage_ratio: float
    dupatta_expanded: bool
    sanitized_prompt: str
    status: str = "ready"

    def to_dict(self) -> dict:
        return asdict(self)
