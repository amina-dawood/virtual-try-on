# Contributing

This is a small FYP research repository. Keep contributions reproducible and easy to review.

1. Start from a Jira/research task.
2. Create a focused branch.
3. Make coherent commits; avoid `git add .` when unrelated files changed.
4. Do not commit secrets, raw private data, model weights or bulk generated images.
5. Record material experiment configuration/results in `docs/experiments/`.
6. Run `python scripts/validate_repo.py` and `python scripts/validate_notebooks.py` before opening a PR.
7. Do not alter frozen benchmark cases/settings in a fine-tuning comparison without creating a new benchmark version.
