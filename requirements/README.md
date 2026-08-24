# Runtime environments

PK-VTON intentionally does not use one giant requirements file.

- `preprocessing.txt`: Google Colab preprocessing stack.
- `inference.txt`: pinned IDM-VTON-compatible Kaggle inference stack.
- `training.txt`: current Kaggle training-path/adaptation stack.
- `ci.txt`: lightweight dependencies used only to validate the repository/notebooks in GitHub Actions.

PyTorch/CUDA should match the runtime image. The notebooks intentionally avoid forcing an incompatible historical PyTorch build over Kaggle/Colab.
