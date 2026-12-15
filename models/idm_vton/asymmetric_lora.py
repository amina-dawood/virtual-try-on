"""
Asymmetric Dual-LoRA configuration and invariant checks for PK-VTON E7.
- Warm-starts from clean E5 checkpoint (`e5_best.pt`, never shortcut-contaminated `e6_best.pt`).
- Try-On UNet LoRA: rank=16, alpha=16.0, lr=5e-5 (DensePose spatial warping & hole filling).
- GarmentUNet LoRA: rank=8, alpha=8.0, lr=2e-5 (Pakistani embroidery/border fidelity without coordinate memorization).
- encoder_hid_proj: strictly FROZEN (`requires_grad=False`).
"""
from __future__ import annotations
from dataclasses import dataclass


@dataclass(frozen=True)
class E7AsymmetricLoRAConfig:
    warm_start_checkpoint: str = "e5_best.pt"
    tryon_rank: int = 16
    tryon_alpha: float = 16.0
    tryon_lr: float = 5e-5
    garment_rank: int = 8
    garment_alpha: float = 8.0
    garment_lr: float = 2e-5
    lora_dropout: float = 0.05
    freeze_encoder_hid_proj: bool = True
    train_width: int = 512
    train_height: int = 768
    eval_width: int = 768
    eval_height: int = 1024
    min_snr_gamma: float = 5.0
    garment_loss_weight: float = 0.70
    outside_loss_weight: float = 0.15
    global_loss_weight: float = 0.15
    target_suffixes: tuple[str, ...] = (".to_q", ".to_k", ".to_v", ".to_out.0")

    def validate(self) -> None:
        if "e6" in self.warm_start_checkpoint.lower():
            raise ValueError("E7 must warm-start from e5_best.pt, never shortcut-contaminated e6_best.pt.")
        if self.garment_rank >= self.tryon_rank:
            raise ValueError("Asymmetric Dual-LoRA requires garment_rank < tryon_rank.")
        if not self.freeze_encoder_hid_proj:
            raise ValueError("encoder_hid_proj must remain frozen in E7.")
        total_w = round(self.garment_loss_weight + self.outside_loss_weight + self.global_loss_weight, 6)
        if total_w != 1.0:
            raise ValueError(f"Region loss weights must sum to 1.0, got {total_w}")
