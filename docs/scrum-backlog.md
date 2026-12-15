# Agile Scrum Execution & Product Backlog — Group BSEF23-19

- **Methodology:** Agile Scrum (2-week sprints)
- **Product Owner:** Amina Dawood (`BSEF23A024`)
- **Scrum Master:** Fizza Fatima (`BSEF23A002`)
- **Supervisor:** Dr. Muhammad Farooq

## 1. Sprint Summary (Semester 7: D1 -> M1 -> D2)

| Sprint | Window | Goal & Verified Deliverables | Status |
| :--- | :--- | :--- | :---: |
| **Sprint 1** | Oct 2026 | Reproducible `IDM-VTON` GPU setup, Phase 1 `768x1024` feathered paste-back, Phase 2 Batch-1 curation (`1,297` raw pairs). | Completed |
| **Sprint 2** | Oct-Nov 2026 | `E5` baseline fine-tuning (`44` tensors), `E6` Dual-LoRA training, cross-pose failure discovery & 4-way surgical ablation. | Completed |
| **Sprint 3** | Nov-Dec 2026 | Forensic dataset audit (`6` `dHash` leaks removed, `512` `RGB>=252` holes repaired, captions cleaned), `E7` Asymmetric Dual-LoRA training & `768x1024` evaluation. | Completed |
| **Sprint 4** | Dec 2026 | FastAPI `768x1024` preprocessing endpoints + unit tests, `build_dupatta_aware_mask_pil`, TypeScript/CSS Try-On Studio UI, CI workflow & M1 report. | Completed |
| **Sprint 5** | Dec 2026 - Jan 2027 | Dataset expansion Batch 2 (`+300-400` pairs), `CatVTON` baseline comparison on `bench_test`, and live FastAPI <-> E7 GPU worker bridge for **Semester 7 D2**. | **Active** |

## 2. D1 Product Backlog Traceability (`US-01` .. `US-12`)

| ID | Priority | User Story | Current M1 Status |
| :--- | :---: | :--- | :--- |
| `US-01` | Must | Set up try-on models (`IDM-VTON` primary operational; `CatVTON` baseline runner in Sprint 5) | In Progress (Sprint 5 — D2) |
| `US-02` | Must | Evaluate on a common fixed Pakistani test set (`n=53` holdout + `n=20` unseen + `n=8` cross-pair) | **Completed** |
| `US-03` | Must | Measure `SSIM`, `LPIPS`, `Clean-FID`, `MAE`, and `CLIP-I` alongside visual cross-pose checks | **Completed** |
| `US-04` | Must | Evidence-based model & ablation comparison (`E5/E6/E7` complete; `CatVTON` check in Sprint 5) | In Progress (Sprint 5 — D2) |
| `US-05` | Must | Consistent Pakistani garment-person dataset (Batch 1 `1,291` pairs complete; Batch 2-3 expansion active) | In Progress (D2 & Sem 8) |
| `US-06` | Must | Upload user photo + garment photo and receive try-on output (TS/CSS UI + FastAPI preprocess ready; GPU bridge in Sprint 5) | In Progress (Sprint 5 — D2) |
| `US-07` | Should | Fine-tune on Pakistani garments for *dupattas*, long *kameez*, and embroidery (`E7` mid-stage done; `E8` on expanded data) | In Progress (D2 & Sem 8) |
| `US-08` | Should | Garment category selector (`full_outfit`, `upper_kameez`, `lower_shalwar`) | In Progress (UI/API Ready; Sem 8) |
| `US-09` | Should | Automated mask & pose generation (`dupatta_mask` done; wild `SCHP + DWPose + U2-Net/SAM` in D2/Sem 8) | In Progress (Sprint 5-6) |
| `US-10` | Should | GitHub repository with `main`/`develop`/`feature/*` workflow and automated GitHub Actions CI | **Completed** |
| `US-11` | Could | High-resolution generated image download & interactive before/after slider | Planned (Semester 8) |
| `US-12` | Could | Boutique multi-garment catalog upload for shop owners | Planned (Semester 8) |
