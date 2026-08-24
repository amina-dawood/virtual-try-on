#!/usr/bin/env python3
"""Lightweight CI validation for repository notebooks.

This script does NOT execute GPU/model code. It validates notebook JSON and
checks that code cells can be transformed by IPython and compiled as Python.
"""

from __future__ import annotations

import sys
from pathlib import Path

import nbformat
from IPython.core.inputtransformer2 import TransformerManager

ROOT = Path(__file__).resolve().parents[1]
NOTEBOOK_DIR = ROOT / "notebooks"


def main() -> int:
    notebooks = sorted(NOTEBOOK_DIR.rglob("*.ipynb"))
    if not notebooks:
        print("ERROR: no notebooks found")
        return 1

    transformer = TransformerManager()
    failures: list[str] = []

    for path in notebooks:
        try:
            nb = nbformat.read(path, as_version=4)
            nbformat.validate(nb)
        except Exception as exc:  # noqa: BLE001
            failures.append(f"{path.relative_to(ROOT)}: invalid notebook: {exc}")
            continue

        for cell_index, cell in enumerate(nb.cells):
            if cell.cell_type != "code" or not cell.source.strip():
                continue

            try:
                transformed = transformer.transform_cell(cell.source)
                compile(
                    transformed,
                    f"{path.relative_to(ROOT)}::cell-{cell_index}",
                    "exec",
                )
            except Exception as exc:  # noqa: BLE001
                failures.append(
                    f"{path.relative_to(ROOT)} cell {cell_index}: {type(exc).__name__}: {exc}"
                )

    if failures:
        print("Notebook validation FAILED:\n")
        for failure in failures:
            print("-", failure)
        return 1

    print(f"Notebook validation PASSED: {len(notebooks)} notebooks checked.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
