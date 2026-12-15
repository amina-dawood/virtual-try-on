# Iterative Experiment Roadmap (D1 -> M1 -> D2 -> Semester 8)

![E7 Training Curve & Benchmark Metrics](assets/e7_loss_and_metrics.jpg)

## 1. Completed Mid-Semester-7 Iterations (Batch 1 Dataset: `1,291` Pairs)

| Iteration | Setup Summary | Paired Holdout (`n=53`) | Unseen Clean (`n=20`) | Cross-Pose Unpaired Diagnosis |
| :--- | :--- | :--- | :--- | :--- |
| **Phase 1** | Native `768x1024` + feathered paste-back | `Outside MAE ~ 0.00010` | Preserves face/hands/shoes | Eliminated outside-mask VAE face/heel blur |
| **E5 (`e5_best.pt`)** | `44` Try-On UNet attention tensors | `SSIM 0.8613`, `LPIPS 0.1050`, `FID 55.87` | `SSIM 0.8346`, `LPIPS 0.1293` | Good DensePose arm warping, softer embroidery |
| **E6 (`e6_best.pt`)** | Symmetric Dual-LoRA (`r=16/16`) + unfrozen proj (`129.4M`) | `SSIM 0.9087*`, `LPIPS 0.0502*`, `FID 24.64*` | `SSIM 0.8477`, `LPIPS 0.0711` | **Failed cross-pose:** `(x,y)` copy-paste shortcut + stamped white holes |
| **E7 (`e7_best.pt`)** | **Asymmetric Dual-LoRA (`r=16/r=8`)** + frozen proj + cloth warp/hole dropout (`34.84M`) | `SSIM 0.8576`, **`LPIPS 0.0901` (81% win)**, **`FID 35.11` (-37.2%)** | **`SSIM 0.8359`**, **`LPIPS 0.0890` (95% win, -31.2% err)** | **Restored extended-arm warping + filled white holes** (`Crop CLIP-I: 0.7084`) |

*\*E6 paired metrics were inflated by spatial `(x, y)` coordinate copying on pixel-aligned pairs and `6` near-duplicate train/test leaks removed in E7.*

## 2. Active & Upcoming Roadmap (Remaining Semester 7 D2 & Semester 8)
- **Sprint 5 (Pre-D2, Semester 7):** Expand Pakistani dataset (Batch 2: `+300-400` pairs), execute `CatVTON` baseline comparison on `bench_test` (`n=53`), and bridge FastAPI `/api/tryon` to the live `E7` GPU inference worker.
- **Semester 8 (Post-D2):** Scale dataset to `1,600-2,000` pairs for public release, add `U2-Net + SAM` non-garment prop removal & `SCHP + DWPose` wild-photo parsing, train `E8` on the enlarged dataset, complete boutique catalog features (`US-08, US-11, US-12`), and run `ArcFace` + `20+` participant user study.
