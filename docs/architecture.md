# Architecture

## 1. Research objective

PK-VTON adapts pretrained IDM-VTON to Pakistani Shalwar Kameez. The project does **not** train IDM-VTON from scratch. It focuses on domain-specific preprocessing, data quality, fixed benchmark evaluation, and selective fine-tuning.

## 2. Preprocessing architecture

```mermaid
flowchart TD
    P[Raw person] --> R[Aspect-ratio resize + pad to 768x1024]
    R --> HP[IDM human parsing]
    R --> OP[OpenPose]
    R --> DP[DensePose]
    R --> FP[FASHN fashion parsing]
    HP --> OM[Official IDM dresses mask]
    OP --> OM
    OM --> RM[PK-VTON refined full-body mask]
    FP --> RM
    RM --> MP[Masked-person preview]
    R --> IMG[Person image]
    DP --> DPO[image-densepose]
    RM --> MASK[agnostic-mask]
    PC[Clean product cloth preferred] --> CLOTH[cloth]
    PS[Pseudo-cloth pilot fallback] --> CLOTH
    IMG --> EXPORT[IDM-VTON dataset export]
    DPO --> EXPORT
    MASK --> EXPORT
    CLOTH --> EXPORT
```

### Mask semantics

- white = allowed to regenerate/replace;
- black = preserve.

The refined mask is designed to cover the long Kameez + Shalwar while explicitly protecting face, hair, hands, and feet as much as practical.

## 3. IDM-VTON conditioning view relevant to PK-VTON

At a high level, the try-on model combines:

- person/noisy latent information;
- full-body inpainting mask;
- masked-person latent;
- DensePose latent;
- text prompt embeddings;
- CLIP garment-image conditioning;
- garment/reference UNet features.

The training-path smoke test validated the 13-channel spatial input concept:

```text
noisy person latent   4
mask                  1
masked-person latent  4
DensePose latent      4
-----------------------
total                13 channels
```

The garment image itself also enters through separate image-conditioning/reference paths; it is not simply concatenated into these 13 channels.

## 4. Current evidence

The full-body mask made lower-body/Shalwar replacement work better than initially expected. Current baseline weaknesses are more concentrated in:

- exact Kameez length and loose silhouette;
- neckline, sleeve and cuff fidelity;
- fine print/embroidery fidelity;
- exact target garment geometry.

This is why future selective fine-tuning should be evidence-driven rather than automatically focusing on the input layer or the entire UNet.

## 5. Planned selective adaptation

The supervisor-aligned rule is:

> Freeze general/early pretrained components and fine-tune only the smallest later/adaptation-relevant subset justified by benchmark failures.

Candidate first experiment, **only if Fixed Benchmark V2 confirms the hypothesis**:

- VAE: frozen;
- text encoders: frozen;
- CLIP image encoder: frozen initially;
- early/down Try-On UNet: frozen;
- most backbone: frozen;
- selected late/up-block cross-attention: LoRA/parameter-efficient adaptation.

A second ablation may additionally adapt a small late spatial/up-block subset if garment silhouette remains a repeated failure after E1.
