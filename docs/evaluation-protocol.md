# Evaluation Protocol (`768x1024` + Soft-Feathered Paste-Back)

## 1. Frozen Benchmark Splits (Batch 1 — `1,291` Verified Pairs)
- **`train` (`n=1,100`):** Used strictly for parameter-efficient adaptation after dropping `6` perceptual-hash (`dHash <= 0.12`) benchmark near-duplicates and repairing `512` pure-white (`RGB >= 252`) garment occlusion holes via OpenCV `INPAINT_TELEA`.
- **`val` (`n=85`):** Deterministic validation loss tracking (`SEED=42`) across epochs.
- **`bench_test` (`n=53`):** Fixed holdout paired benchmark for reproducible comparison across `E3`, `E5`, `E6`, `E7`, and upcoming `CatVTON` baseline runs.
- **`new_test` (`n=53`, `20` paired evaluation subset + `8` hard cross-pose unpaired cases):** Zero-leakage Phase 2 Pakistani traditional outfits testing real-world generalization.

## 2. Inference & Compositing Standard
- **Native Resolution:** `768 x 1024` (`30` steps, `guidance_scale = 2.0`, `SEED = 42`).
- **Pixel Paste-Back:** Morphological erosion (`3 px`) + Gaussian feathering (`sigma = 4.0`) outside the binary mask to guarantee facial identity, hand, and footwear preservation (`Outside-Mask MAE <= 0.00014`).

## 3. Quantitative & Qualitative Metrics
- **Paired Fidelity:** `SSIM` (↑), `AlexNet LPIPS` (↓), `Garment MAE` (↓), `Outside-Mask MAE` (↓), and `Clean-FID` (↓).
- **Unpaired Cross-Pose Generalization:** Full-image and Garment-Crop `CLIP-I` cosine similarity (↑) plus 5-column visual inspection panels (`Person | Target Cloth | E5 | E6 | E7`).
- **Semester 8 Additions:** `ArcFace` identity cosine similarity and a `20+` participant blind perceptual user study.
