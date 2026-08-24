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
