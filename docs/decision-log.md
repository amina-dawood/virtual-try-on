# Technical Decision Log

## D-001 — Use IDM-VTON as primary model

**Decision:** Use pretrained IDM-VTON as the main VTON model and CatVTON later as a comparison baseline.

**Reason:** Strong open research baseline with accessible inference/training code and appropriate conditioning structure for experimentation.

## D-002 — Do not train from scratch

**Decision:** Never attempt full model training from scratch for this FYP.

**Reason:** Dataset and compute requirements are far beyond the student project budget. The research task is domain adaptation/fine-tuning.

## D-003 — Full-body Shalwar-Kameez mask

**Decision:** Use IDM-VTON dresses-mask logic as a base and refine it for Kameez + Shalwar.

**Reason:** Vanilla upper-body behavior protects lower clothing and does not directly match the PK-VTON objective.

## D-004 — Validate in stages before meaningful fine-tuning

**Decision:** Dataset contract → pretrained inference → cross-garment inference → training-path smoke test → failure benchmark → selective fine-tuning.

**Reason:** Separates data, inference and optimization failures; saves GPU quota; creates reproducible evidence.

## D-005 — Pseudo-cloth is pilot-only

**Decision:** Allow person-derived pseudo-cloth for pipeline validation, but prioritize exact-SKU clean product images for serious fine-tuning/evaluation.

**Reason:** Pseudo-cloth can contain pose/body information and confound garment-fidelity conclusions.

## D-006 — Do not treat lower-body replacement as the current main failure

**Decision:** Shift fine-tuning hypothesis toward garment geometry/detail unless the larger benchmark contradicts this.

**Evidence:** Pretrained Failure Analysis V1 showed Kameez + Shalwar replacement generally working, while exact Kameez length/silhouette and detail fidelity remained weaker.

## D-007 — Freeze benchmark before fine-tuning

**Decision:** Use deterministic Fixed Benchmark V2 and keep inputs/seeds/settings unchanged for later comparisons.

**Reason:** Prevent cherry-picking and make ablation claims defensible.
## D-008 — Native 768x1024 inference with soft-feathered pixel paste-back

**Decision:** Run evaluation at native `768x1024` (`30` steps, `CFG=2.0`) with `3 px` mask erosion and `sigma=4.0` Gaussian alpha paste-back.

**Reason:** Preserves >99.98% of original face, hair, hand, and footwear pixels (`Outside-Mask MAE = 0.00009-0.00011`).

## D-009 — Enforce perceptual-hash leak removal and strict RGB>=252 hole threshold

**Decision:** Drop all training pairs within `dHash <= 0.12` of `bench_test` (`6` leaks removed) and detect internal garment cutout holes strictly at `RGB >= 252` before Telea inpainting (`512` cloths repaired).

**Reason:** Lower thresholds (`RGB >= 245`) falsely flagged ivory/cream Pakistani fabrics as holes; removing near-duplicate leaks ensures honest generalization metrics.

## D-010 — Replace symmetric Dual-LoRA (E6) with Asymmetric Dual-LoRA + Cloth-Only Warp/Hole Augmentation (E7)

**Decision:** Warm-start from `e5_best.pt`, freeze `encoder_hid_proj`, constrain `GarmentUNet` LoRA to `r=8, lr=2e-5` while keeping `Try-On UNet` LoRA at `r=16, lr=5e-5`, and apply cloth-only affine/TPS warps + synthetic white hole dropout (without horizontal flips).

**Evidence:** 4-way surgical ablation on `Unpaired #2` and `#7` proved that co-activating symmetric `r=16` LoRAs on pixel-aligned pairs created an `(x, y)` coordinate copy-paste shortcut that collapsed extended arms and stamped white holes.

## D-011 — Decoupled FastAPI preprocessing service and TypeScript/CSS Try-On Studio

**Decision:** Upgrade the preliminary D1 single-file Gradio sketch into a typed Python/FastAPI REST backend (`backend/`) and modular TypeScript/CSS frontend (`frontend/`).

**Reason:** Cleanly decouples `768x1024` input validation, Pakistani prompt cleanup, and `dupatta_mask` preprocessing from asynchronous GPU worker execution for D2 and Semester 8.
