# GitHub Push Guide — Build a Meaningful History

Repository remote:

```text
https://github.com/amina-dawood/virtual-try-on.git
```

## Important principle

Do not make 20 fake one-line commits and do not backdate commits.

The project already has real milestones. We will commit those milestones now in **logical groups**, so the Git history accurately explains the architecture and research progression.

## 1. Clone the empty repository

```bash
git clone https://github.com/amina-dawood/virtual-try-on.git
cd virtual-try-on
```

Copy the contents of this starter package's `virtual-try-on/` directory into that cloned directory.

Then verify:

```bash
git status
```

Do not run `git add .` yet.

---

# Commit sequence

## Commit 1 — repository foundation

```bash
git add .gitignore .gitattributes README.md THIRD_PARTY_NOTICES.md CHANGELOG.md CONTRIBUTING.md GITHUB_PUSH_GUIDE.md requirements scripts

git commit -m "chore: initialize PK-VTON research repository"
```

Why this is meaningful: establishes project scope, reproducibility boundaries, runtime separation and lightweight repo validation.

Push the first commit:

```bash
git push -u origin main
```

If your default branch is `develop` or you are intentionally using a feature branch, adjust accordingly. Do not create a second default branch by accident.

## Commit 2 — architecture and dataset contract

```bash
git add docs/architecture.md docs/dataset-specification.md docs/decision-log.md

git commit -m "docs: define PK-VTON architecture and dataset contract"
```

## Commit 3 — preprocessing V3 milestone

```bash
git add notebooks/archive/PKVTON_IDM_Preprocessing_Colab_v3.ipynb

git commit -m "feat(preprocessing): add full-body Shalwar Kameez preprocessing v3"
```

## Commit 4 — scale preprocessing to ~100 samples

```bash
git add notebooks/preprocessing/PKVTON_IDM_Preprocessing_Colab_v4_100_Samples.ipynb

git commit -m "feat(preprocessing): scale PK-VTON pipeline to 100 samples"
```

## Commit 5 — dataset validation gate

```bash
git add notebooks/validation/PKVTON_Kaggle_Dataset_Smoke_Test_v1.ipynb docs/experiments/EXP-001-dataset-smoke-test.md

git commit -m "test(dataset): add IDM-VTON dataset smoke validation"
```

## Commit 6 — pretrained inference validation

```bash
git add notebooks/inference/PKVTON_Kaggle_Pretrained_IDM_Inference_Smoke_Test_v1.ipynb docs/experiments/EXP-002-pretrained-inference.md

git commit -m "feat(inference): add pretrained full-body and cross-garment validation"
```

## Commit 7 — optimization-path validation

```bash
git add notebooks/training/PKVTON_Kaggle_Tiny_Training_Path_Smoke_Test_v1.ipynb docs/experiments/EXP-003-tiny-training-path.md

git commit -m "test(training): validate single-GPU IDM-VTON optimization path"
```

## Commit 8 — exploratory pilot adaptation

```bash
git add notebooks/training/PKVTON_Kaggle_Pilot_Conditioning_Adaptation_v1.ipynb docs/experiments/EXP-004-pilot-conditioning-adaptation.md

git commit -m "experiment: add exploratory PK-VTON conditioning adaptation"
```

The experiment record explicitly states that this is exploratory and not the final fine-tuning strategy.

## Commit 9 — pretrained failure analysis

```bash
git add notebooks/inference/PKVTON_Kaggle_Pretrained_Failure_Analysis_v1.ipynb docs/experiments/EXP-005-pretrained-failure-analysis.md results/README.md results/baseline/failure-analysis-v1

git commit -m "eval: add pretrained Shalwar Kameez failure analysis"
```

## Commit 10 — evaluation protocol and fixed benchmark

```bash
git add docs/evaluation-protocol.md docs/experiment-roadmap.md notebooks/evaluation/PKVTON_Kaggle_Fixed_Benchmark_v2.ipynb docs/experiments/EXP-006-fixed-benchmark-v2.md docs/experiments/README.md docs/experiments/EXPERIMENT_TEMPLATE.md

git commit -m "eval: add deterministic fixed benchmark v2"
```

## Commit 11 — GitHub engineering workflow / CI

```bash
git add .github docs/development-workflow.md docs/project-management

git commit -m "ci: add notebook validation and contribution workflow"
```

## Commit 12 — project handoff

```bash
git add docs/handoff

git commit -m "docs: add current PK-VTON project handoff"
```

---

# Validate before final push

Install only CI dependencies locally:

```bash
python -m pip install -r requirements/ci.txt
python scripts/validate_repo.py
python scripts/validate_notebooks.py
```

Then inspect history:

```bash
git log --oneline --decorate --graph -15
```

Inspect exactly what will be pushed:

```bash
git status
git diff origin/main..HEAD --stat
```

Push:

```bash
git push origin main
```

If you use PRs/develop instead of direct main pushes, push the branch and open a PR rather than merging locally.

---

# Recommended professional workflow after bootstrap

After this initial history, stop committing directly to `main` for normal feature work.

Example:

```bash
git checkout -b eval/PKVTON-XX-fixed-benchmark-v2
```

Work, then:

```bash
git add <specific-files>
git commit -m "PKVTON-XX eval: freeze 16-case pretrained benchmark"
git push -u origin eval/PKVTON-XX-fixed-benchmark-v2
```

Open a pull request, let CI pass, review, then merge.

# What NOT to push

Never commit:

- raw person dataset;
- private product assets without permission;
- Kaggle/Hugging Face tokens;
- `kaggle.json`;
- model weights/checkpoints;
- Hugging Face cache;
- full generated-image folders;
- giant ZIP datasets;
- temporary Colab/Kaggle runtime files.

If Git accidentally starts tracking one of these, stop before pushing and remove it from the Git index.
