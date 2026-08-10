# Virtual Try-On FYDP

**Project:** Virtual Try-On: A Diffusion-Based System for Pakistani Traditional Clothing

This repository contains the Final Year Design Project (FYDP) implementation for a diffusion-based virtual try-on system focused on Pakistani traditional garments such as Shalwar Qameez and Abaya.

## Team

- Amina Dawood — Product Owner / Synthesis & Evaluation
- Fizza Fatima — Scrum Master / Dataset & Segmentation
- Supervisor: Dr Muhammad Farooq
- Group ID: BSEF23-19

## Main Objectives

1. Collect and annotate a paired Pakistani traditional-clothing dataset.
2. Build garment segmentation for long and loose garments.
3. Implement full-body pose estimation.
4. Implement human parsing.
5. Build garment warping while preserving embroidery and texture.
6. Fine-tune IDM-VTON and compare against CatVTON.
7. Evaluate using SSIM, LPIPS, FID, ArcFace, and a user study.

## Repository Structure

```text
virtual-try-on-fydp/
├── .github/workflows/       # CI/CD
├── docs/                    # Proposal, D1, architecture, research
├── dataset/                 # Dataset structure (large data ignored by Git)
├── preprocessing/           # Segmentation, pose, parsing, warping
├── models/                  # IDM-VTON and CatVTON work
├── backend/                 # FastAPI backend
├── frontend/                # React/Tailwind frontend
├── evaluation/              # Metrics and user-study material
├── notebooks/               # Experiments
├── scripts/                 # Utility scripts
└── tests/                   # Automated tests
```

## Planned Technology Stack

- Python
- PyTorch
- Hugging Face Diffusers
- IDM-VTON
- CatVTON
- U2-Net / SAM
- DWPose / MediaPipe
- SCHP
- FastAPI
- React + TailwindCSS
- GitHub Actions

## Quick Start

Clone the repository:

```bash
git clone YOUR_REPOSITORY_URL
cd virtual-try-on-fydp
```

Create a virtual environment:

```bash
python -m venv .venv
```

Activate it:

### Windows

```bash
.venv\Scripts\activate
```

### macOS/Linux

```bash
source .venv/bin/activate
```

Install project dependencies as they are added:

```bash
pip install -r requirements.txt
```

## Development Workflow

- `main` — stable branch
- `develop` — integration branch
- `feature/...` — feature work

Suggested flow:

```bash
git checkout develop
git checkout -b feature/idm-vton
# make changes
git add .
git commit -m "feat: add IDM-VTON baseline setup"
git push -u origin feature/idm-vton
```

## Dataset Policy

Large datasets, generated outputs, checkpoints, and model weights must **not** be committed directly to GitHub. Store only documentation, metadata, scripts, small samples, and annotations that are safe and practical to version-control.

## CI/CD

A starter GitHub Actions workflow is included under:

```text
.github/workflows/ci.yml
```

It runs automatically on pushes and pull requests to `main` and `develop`.

## Current Status

Repository initialized for FYDP development, supervision, Jira traceability, and CI/CD integration.
