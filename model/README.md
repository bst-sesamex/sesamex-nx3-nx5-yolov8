English | [简体中文](./README_cn.md)

# YOLOv8 (Official) Model Files (C1200 & A1000)

See [current performance](../README.md) and [the per-package protocol](../evaluator/README.md). The following demo measurements are separate references. Accuracy results are from earlier evaluations. This benchmark measured performance only. The original C++ demo includes input and output memory synchronization.

- `model/c1200/<variant>-c1200/`: 20 compiled Aura C1200 INT8 single-part model packages.
- `model/a1000/<variant>-a1000/`: 20 compiled Kalos A1000 (`A1000B0`) INT8 single-part model packages.

## Default Models

- Detection: `yolov8n` (`model/{c1200,a1000}/yolov8n-{c1200,a1000}/`)
- Segmentation: `yolov8n-seg` (`model/{c1200,a1000}/yolov8n-seg-{c1200,a1000}/`)
- Pose: `yolov8n-pose` (`model/{c1200,a1000}/yolov8n-pose-{c1200,a1000}/`)
- Classification: `yolov8n-cls` (`model/{c1200,a1000}/yolov8n-cls-{c1200,a1000}/`)

## Package Layout (5-File Format)

Each `<variant>-{c1200,a1000}/` directory contains the 5 standard `bsnn_tools 8.3.1` runtime files:

```text
model/{c1200,a1000}/<variant>-{c1200,a1000}/
├── weights.bin
├── <variant>.meta
├── <variant>.ModelGraph.bin
├── <variant>.ModelGraph.bin.txt
└── <variant>.sdag.bin
```

## 1. Aura C1200 Included Models & Performance

C++ NPU latencies are 50-run means after 10 warmup runs on Aura C1200 (`libbsnnrt.so.0.13.0`).

| Package Directory | Task | Input Size | C++ NPU FPS | C++ NPU Mean | `bsnn_sample` Default FPS |
|---|---|---|---:|---:|---:|
| `yolov8n-c1200` | Detection | 640×640 | 117.70 | 8.50 ms | 122.08 |
| `yolov8s-c1200` | Detection | 640×640 | 84.56 | 11.83 ms | 86.93 |
| `yolov8m-c1200` | Detection | 640×640 | 49.98 | 20.01 ms | 50.85 |
| `yolov8l-c1200` | Detection | 640×640 | 34.61 | 28.90 ms | 35.12 |
| `yolov8x-c1200` | Detection | 640×640 | 25.12 | 39.81 ms | 25.34 |
| `yolov8n-seg-c1200` | Segmentation | 640×640 | 102.50 | 9.76 ms | 107.20 |
| `yolov8s-seg-c1200` | Segmentation | 640×640 | 73.57 | 13.59 ms | 75.35 |
| `yolov8m-seg-c1200` | Segmentation | 640×640 | 44.05 | 22.70 ms | 44.63 |
| `yolov8l-seg-c1200` | Segmentation | 640×640 | 30.47 | 32.82 ms | 30.90 |
| `yolov8x-seg-c1200` | Segmentation | 640×640 | 22.06 | 45.34 ms | 22.24 |
| `yolov8n-pose-c1200` | Pose | 640×640 | 113.13 | 8.84 ms | 117.20 |
| `yolov8s-pose-c1200` | Pose | 640×640 | 81.19 | 12.32 ms | 83.58 |
| `yolov8m-pose-c1200` | Pose | 640×640 | 48.42 | 20.65 ms | 49.47 |
| `yolov8l-pose-c1200` | Pose | 640×640 | 33.97 | 29.44 ms | 34.38 |
| `yolov8x-pose-c1200` | Pose | 640×640 | 24.58 | 40.69 ms | 24.82 |
| `yolov8n-cls-c1200` | Classification | 224×224 | 603.11 | 1.66 ms | 635.33 |
| `yolov8s-cls-c1200` | Classification | 224×224 | 480.84 | 2.08 ms | 505.46 |
| `yolov8m-cls-c1200` | Classification | 224×224 | 261.12 | 3.83 ms | 269.45 |
| `yolov8l-cls-c1200` | Classification | 224×224 | 160.05 | 6.25 ms | 163.03 |
| `yolov8x-cls-c1200` | Classification | 224×224 | 118.57 | 8.43 ms | 120.22 |

## 2. Kalos A1000 Included Models & Performance

C++ NPU latencies are 20-run means after 5 warmup runs on Kalos A1000 (`A1000B0`, `libbsnnrt.so.0.13.0`).

| Package Directory | Task | Input Size | C++ NPU FPS | C++ NPU Mean | `bsnn_sample` Default / `-p 1` FPS |
|---|---|---|---:|---:|---:|
| `yolov8n-a1000` | Detection | 640×640 | 48.35 | 20.68 ms | 64.07 / 48.13 |
| `yolov8s-a1000` | Detection | 640×640 | 41.10 | 24.33 ms | 53.19 / 39.98 |
| `yolov8m-a1000` | Detection | 640×640 | 25.68 | 38.94 ms | 32.95 / 25.11 |
| `yolov8l-a1000` | Detection | 640×640 | 18.11 | 55.23 ms | 24.22 / 18.27 |
| `yolov8x-a1000` | Detection | 640×640 | 13.80 | 72.48 ms | 18.23 / 13.56 |
| `yolov8n-seg-a1000` | Segmentation | 640×640 | 43.23 | 23.13 ms | 56.29 / 42.77 |
| `yolov8s-seg-a1000` | Segmentation | 640×640 | 35.04 | 28.54 ms | 46.41 / 35.15 |
| `yolov8m-seg-a1000` | Segmentation | 640×640 | 22.53 | 44.38 ms | 28.66 / 22.09 |
| `yolov8l-seg-a1000` | Segmentation | 640×640 | 15.71 | 63.66 ms | 21.59 / 15.89 |
| `yolov8x-seg-a1000` | Segmentation | 640×640 | 11.93 | 83.84 ms | 16.05 / 11.65 |
| `yolov8n-pose-a1000` | Pose | 640×640 | 47.47 | 21.06 ms | 61.93 / 45.97 |
| `yolov8s-pose-a1000` | Pose | 640×640 | 39.36 | 25.40 ms | 50.91 / 38.49 |
| `yolov8m-pose-a1000` | Pose | 640×640 | 24.85 | 40.24 ms | 32.00 / 24.38 |
| `yolov8l-pose-a1000` | Pose | 640×640 | 17.96 | 55.67 ms | 24.10 / 17.58 |
| `yolov8x-pose-a1000` | Pose | 640×640 | 13.53 | 73.91 ms | 17.92 / 13.24 |
| `yolov8n-cls-a1000` | Classification | 224×224 | 294.85 | 3.39 ms | 457.21 / 287.88 |
| `yolov8s-cls-a1000` | Classification | 224×224 | 260.56 | 3.84 ms | 384.43 / 220.49 |
| `yolov8m-cls-a1000` | Classification | 224×224 | 151.52 | 6.60 ms | 207.67 / 148.73 |
| `yolov8l-cls-a1000` | Classification | 224×224 | 96.51 | 10.36 ms | 126.62 / 90.83 |
| `yolov8x-cls-a1000` | Classification | 224×224 | 72.74 | 13.75 ms | 95.33 / 69.30 |

## License

Compiled with BST `bsnn_tools 8.3.1` from official Ultralytics checkpoints; subject to upstream AGPL-3.0 and repository license terms.
