# Diffusion-Based Virtual Try-On for Pakistani Traditional Clothing (`PK-VTON`)

**Group ID:** `BSEF23-19` &nbsp;|&nbsp; **Program:** BS Software Engineering (2023–2027)  
**Department of Software Engineering, Faculty of Computing & Information Technology (FCIT), University of the Punjab, Lahore**

| Team Member | Roll Number | Role |
| :--- | :--- | :--- |
| **Amina Dawood** | `BSEF23A024` | Product Owner · Diffusion Fine-Tuning, Evaluation & Web Studio Lead |
| **Fizza Fatima** | `BSEF23A002` | Scrum Master · Dataset Curation, Sanitization, Masking & Preprocessing Lead |

**Supervisor:** Dr. Muhammad Farooq *(Assistant Professor, Department of Information Technology)*

---

## 1. Project Overview & Current Milestone (`M1` — Mid-Semester 7)

Off-the-shelf virtual try-on models (`VITON-HD`, `DressCode`) target Western upper-body catalog tops and struggle on Pakistani traditional clothing (*shalwar kameez*, long *kurtas*, flared *anarkali* silhouettes, intricate *zari*/floral borders, and asymmetric shoulder-draped *dupattas*).

At **Mid-Progress Evaluation (`M1`)** in Semester 7 (with **Semester 7 D2** and **Semester 8** ahead), our implementation covers:
1. **Batch-1 Curated & Sanitized Pakistani Dataset (`1,291` Verified Pairs — Expansion Ongoing):** Audited across isolated `train` (`1,100`), `val` (`85`), `bench_test` (`53`), and unseen `new_test` (`53`) splits after removing `6` perceptual-hash (`dHash <= 0.12`) leaks, repairing `512` pure-white (`RGB >= 252`) garment occlusion holes via OpenCV `INPAINT_TELEA`, and cleaning biased Western sleeve/neckline captions. *(Batch 2 & Batch 3 dataset scaling continues for D2 and Semester 8).*
2. **Iterative R&D Adaptation (`E5 -> E6 Shortcut Diagnosis -> E7 Asymmetric Dual-LoRA`):** Diagnosed spatial `(x, y)` coordinate co-adaptation in symmetric Dual-LoRA (`E6`) via 4-way surgical ablation and resolved it in **E7** (`Try-On UNet` `r=16`, `GarmentUNet` `r=8`, frozen `encoder_hid_proj`, and `AntiShortcutClothAugmenter`).
3. **FastAPI Preprocessing Service & TypeScript/CSS Try-On Studio (`backend/`, `frontend/`):** Modular `768x1024` preprocessing endpoints, `build_dupatta_aware_mask_pil`, and a responsive 3-panel upload studio ready for live GPU worker bridging in Sprint 5 (**D2**).

![E7 Training Curve & Benchmark Metrics](docs/assets/e7_loss_and_metrics.jpg)

---

## 2. Mid-Stage Quantitative Results (`768x1024` + Soft-Feathered Paste-Back)

| Evaluation Split | Iteration | SSIM (↑) | LPIPS (↓) | Garment MAE (↓) | Outside MAE (↓) | Clean-FID (↓) / CLIP-I (↑) |
| :--- | :--- | :---: | :---: | :---: | :---: | :--- |
| **Holdout Paired (`n=53`)** | E5 Baseline | `0.8613` | `0.1050` | `0.0920` | `0.00009` | `FID: 55.87` |
| **Holdout Paired (`n=53`)** | E6 *(Shortcut\*)* | `0.9087*` | `0.0502*` | `0.0523*` | `0.00011` | `FID: 24.64*` *(fails cross-pose)* |
| **Holdout Paired (`n=53`)** | **E7 (`e7_best.pt`)** | `0.8576` | **`0.0901` (81% win)** | **`0.0872` (66% win)** | `0.00011` | **`FID: 35.11` (-37.2% vs E5)** |
| **Unseen Clean (`n=20`)** | E5 Baseline | `0.8346` | `0.1293` | `0.1228` | `0.00013` | Zero-leakage Phase 2 split |
| **Unseen Clean (`n=20`)** | **E7 (`e7_best.pt`)** | **`0.8359`** | **`0.0890` (95% win)** | **`0.1125` (75% win)** | `0.00014` | **-31.2% LPIPS error vs E5** |
| **Unpaired Cross-Pair (`n=8`)** | **E5 -> E7** | — | — | — | — | **Crop `CLIP-I`: `0.6881 -> 0.7084`** |

See [`docs/experiment-roadmap.md`](docs/experiment-roadmap.md) and [`docs/evaluation-protocol.md`](docs/evaluation-protocol.md) for full details.

---

## 3. Repository Structure

```text
virtual-try-on/
├── .github/workflows/ci.yml                 # Automated CI (repo/notebook AST checks, pytest, TS typecheck)
├── preprocessing/
│   ├── garment_segmentation/dataset_sanitizer.py  # dHash leak detector, RGB>=252 hole check & caption sanitizer
│   ├── human_parsing/dupatta_mask.py        # Dupatta-aware mask expansion & feathered paste-back
│   └── warping/cloth_augmenter.py           # Cloth-only affine warp & synthetic cutout dropout
├── models/
│   ├── idm_vton/asymmetric_lora.py          # E7 Asymmetric Dual-LoRA (r=16 / r=8) config & guards
│   └── catvton/baseline_spec.py             # Common 53-pair CatVTON baseline comparison contract
├── evaluation/metrics/region_metrics.py     # 768x1024 Garment MAE & Outside-Mask MAE helpers
├── notebooks/
│   ├── preprocessing/                       # Colab v4 (100 samples) & Phase 2 Curation notebooks
│   ├── inference/                           # Phase 1 High-Res 768x1024 Paste-Back test notebook
│   └── training/                            # E5 Fine-Tuning, E6 Dual-LoRA & E7 Anti-Shortcut notebooks
├── backend/app/                             # FastAPI service (/api/health, /api/preprocess/mask-pose, /api/tryon)
├── frontend/                                # TypeScript & Modular CSS Try-On Studio UI
├── docs/                                    # Architecture, Decision Log, Evaluation Protocol & Scrum Backlog
├── scripts/                                 # Repository & Jupyter notebook AST validators
└── tests/                                   # Automated unit test suite
```

---

## 4. Quick Start & Verification

```bash
# 1. Install lightweight verification & test dependencies
pip install -r requirements.txt

# 2. Run repository structure check, notebook AST validation, and unit tests
python scripts/validate_repo.py
python scripts/validate_notebooks.py
PYTHONPATH=. pytest -q

# 3. Start FastAPI preprocessing backend locally
pip install -r backend/requirements.txt
uvicorn backend.app.main:app --reload --port 8000

# 4. Typecheck TypeScript Try-On Studio
cd frontend && npm install && npm run typecheck
```

## 5. Branching Workflow & Upcoming Roadmap (`D2` & Semester 8)
- **Branches:** `main` (milestone-verified releases), `develop` (active integration), `feature/*` (peer-reviewed feature branches).
- **Pre-D2 (Remaining Semester 7):** Batch 2 Pakistani dataset expansion (`+300–400` pairs), `CatVTON` baseline benchmark on `bench_test`, and live FastAPI ↔ E7 GPU worker integration.
- **Semester 8:** Scale dataset to `1,600–2,000` pairs for public release, integrate `U2-Net/SAM` prop removal + `SCHP/DWPose` wild-photo parsing, complete boutique catalog features (`US-08, US-11, US-12`), and conduct `ArcFace` + `20+` participant user study.
