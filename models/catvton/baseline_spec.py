"""Shared benchmark contract for comparing CatVTON against IDM-VTON (E5/E7) on the 53-image holdout split."""
from __future__ import annotations
from dataclasses import dataclass


@dataclass(frozen=True)
class CatVTONComparisonSpec:
    benchmark_split: str = "bench_test"
    num_samples: int = 53
    eval_width: int = 768
    eval_height: int = 1024
    num_inference_steps: int = 30
    seed: int = 42
    apply_feathered_pasteback: bool = True
