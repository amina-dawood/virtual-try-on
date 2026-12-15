#!/usr/bin/env python3
"""Validate repository continuity files and guard against committing model weights or secrets."""

from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

REQUIRED = [
    "README.md",
    ".gitignore",
    "docs/architecture.md",
    "docs/dataset-specification.md",
    "docs/decision-log.md",
    "docs/evaluation-protocol.md",
    "docs/experiment-roadmap.md",
    "docs/scrum-backlog.md",
    "notebooks/preprocessing/PKVTON_IDM_Preprocessing_Colab_v4_100_Samples.ipynb",
    "notebooks/preprocessing/PKVTON_Phase2_Curation_Preprocess.ipynb",
    "notebooks/inference/PKVTON_Phase1_HighRes_Test.ipynb",
    "notebooks/training/PKVTON_E5_Fine_Tuning.ipynb",
    "notebooks/training/PKVTON_E6_DualLoRA_Train_Eval.ipynb",
    "notebooks/training/PKVTON_E7_AntiShortcut_Train_Eval.ipynb",
    "backend/app/main.py",
    "frontend/src/app.ts",
]

FORBIDDEN_NAMES = {
    "kaggle.json",
    "credentials.json",
    ".env",
}

FORBIDDEN_SUFFIXES = {
    ".pt",
    ".pth",
    ".ckpt",
    ".safetensors",
    ".onnx",
    ".engine",
}

missing = [item for item in REQUIRED if not (ROOT / item).exists()]

if missing:
    print("Repository validation FAILED. Missing:")
    for item in missing:
        print("-", item)
    raise SystemExit(1)

unsafe = []
for path in ROOT.rglob("*"):
    if not path.is_file() or ".git" in path.parts:
        continue
    rel = path.relative_to(ROOT)
    if path.name in FORBIDDEN_NAMES or path.suffix.lower() in FORBIDDEN_SUFFIXES:
        unsafe.append(str(rel))

if unsafe:
    print("Repository validation FAILED. Potential secret/model artifact present:")
    for item in unsafe:
        print("-", item)
    raise SystemExit(1)

print(f"Repository validation PASSED: {len(REQUIRED)} required artifacts present; no blocked model/secret artifacts found.")
