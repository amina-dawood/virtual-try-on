#!/usr/bin/env python3
"""Validate repository continuity files and guard against common ML-repo mistakes."""

from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

REQUIRED = [
    "README.md",
    ".gitignore",
    "docs/architecture.md",
    "docs/dataset-specification.md",
    "docs/evaluation-protocol.md",
    "docs/experiment-roadmap.md",
    "notebooks/preprocessing/PKVTON_IDM_Preprocessing_Colab_v4_100_Samples.ipynb",
    "notebooks/validation/PKVTON_Kaggle_Dataset_Smoke_Test_v1.ipynb",
    "notebooks/inference/PKVTON_Kaggle_Pretrained_IDM_Inference_Smoke_Test_v1.ipynb",
    "notebooks/inference/PKVTON_Kaggle_Pretrained_Failure_Analysis_v1.ipynb",
    "notebooks/training/PKVTON_Kaggle_Tiny_Training_Path_Smoke_Test_v1.ipynb",
    "notebooks/evaluation/PKVTON_Kaggle_Fixed_Benchmark_v2.ipynb",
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
    if not path.is_file():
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
