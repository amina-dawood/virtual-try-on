# Dataset Specification

## Current controlled scope

For the current research phase, accepted person images should be:

- adult women;
- front-facing or near-front-facing;
- standing;
- one person;
- full Shalwar Kameez visible;
- no dupatta;
- no Abaya;
- good lighting and sufficient resolution;
- avoid severe occlusion, bags/shawls and difficult crops when possible.

This narrow scope is intentional. Scope expansion should happen only after the core benchmark and fine-tuning protocol are stable.

## Preferred data unit

The final serious training unit is an **exact product/SKU pair**:

1. person wearing Product X;
2. clean product image of Product X.

Pseudo-cloth extracted from the person is a pilot fallback, not the final data-quality target.

## Processed contract

```text
dataset_root/
├── train_pairs.txt
├── test_pairs.txt
├── train/
│   ├── image/
│   ├── cloth/
│   ├── agnostic-mask/
│   ├── image-densepose/
│   └── vitonhd_train_tagged.json
└── test/
    ├── image/
    ├── cloth/
    ├── agnostic-mask/
    ├── image-densepose/
    └── vitonhd_test_tagged.json
```

Target dimensions: `768 × 1024` (width × height).

## Naming

Stable IDs should use:

```text
PKVTON_00001.jpg
PKVTON_00002.jpg
...
```

For a person sample:

```text
image/PKVTON_00001.jpg
cloth/PKVTON_00001.jpg
agnostic-mask/PKVTON_00001_mask.png
image-densepose/PKVTON_00001.jpg
```

## Split discipline

- Training data is used for optimization.
- Held-out test/benchmark data must not be used to choose gradients or tune hyperparameters repeatedly.
- Once Fixed Benchmark V2 is frozen, keep the person/cloth/seed/mask/DensePose/inference settings unchanged for model comparisons.

## QC gates

At minimum validate:

- required folders/files exist;
- images/masks/DensePose are 768×1024;
- mask is binary (0/255 on disk; 0/1 after tensor conversion);
- mask ratio is plausible;
- pair files are valid;
- tagged JSON entry exists;
- no accidental train/test duplicate leakage;
- mini DataLoader can batch samples;
- visual review catches segmentation/pose/clothing failures that structural tests cannot.

## Privacy / publication

Raw person images and any derived images containing identifiable people should not be published to a public Git repository without verified permission/right to do so.
