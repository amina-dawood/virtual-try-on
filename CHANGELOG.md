# Changelog

This file records research and software engineering milestones for Group `BSEF23-19`.

## [0.7.0] — Semester 7 Mid-Progress Evaluation (M1) — December 2026

### Added
- **Phase 1 & Phase 2 Notebooks:** Native `768x1024` feathered paste-back verification (`PKVTON_Phase1_HighRes_Test.ipynb`) and Batch-1 Pakistani outfit curation (`PKVTON_Phase2_Curation_Preprocess.ipynb`).
- **Dataset Sanitization & Dupatta Masking (`preprocessing/`):** Perceptual `dHash <= 0.12` train/benchmark leak detector (`6` leaks removed), strict `RGB >= 252` cutout hole analyzer (`512` training cloths repaired via Telea), Pakistani caption normalizer, `build_dupatta_aware_mask_pil`, and `AntiShortcutClothAugmenter`.
- **Iterative Fine-Tuning (`E5 -> E6 -> E7`):** Added `PKVTON_E5_Fine_Tuning.ipynb`, `PKVTON_E6_DualLoRA_Train_Eval.ipynb`, and `PKVTON_E7_AntiShortcut_Train_Eval.ipynb` (`models/idm_vton/asymmetric_lora.py`, `r=16` Try-On UNet / `r=8` GarmentUNet, frozen `encoder_hid_proj`), reducing holdout Clean-FID by `37.2%` (`55.87 -> 35.11`) and winning `95%` (`19/20`) of unseen Pakistani outfits on perceptual LPIPS.
- **FastAPI Backend & TypeScript/CSS Studio (`backend/`, `frontend/`):** Added `/api/health`, `/api/preprocess/mask-pose`, `/api/tryon` contracts, 3-panel Try-On Studio upload interface, and automated `pytest` + `tsc --noEmit` CI checks.

## [0.4.0] — Milestone D1 & Early Preprocessing Pilots — August 2026
- Scalable preprocessing V4 (`~80-100` sample pilot) and Shalwar-Kameez full-body mask V3.
- Initial repository architecture, dataset contract, and technical decision log (`D-001..D-007`).
