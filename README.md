English | [简体中文](./README_cn.md)

# YOLOv8 (Official)

Supported platforms: **NX-3000-D008-M** and **NX-5000-D016-M**.

This directory provides deployment packages, conversion configs, Python/C++ runtimes, and on-board benchmark/accuracy reports for all **20 Official Ultralytics YOLOv8 models (SiLU activation)** across `n/s/m/l/x` scales and 4 tasks (Detection, Instance Segmentation, Pose Estimation, Image Classification).

## Overview

- **Tasks**: Object Detection / Instance Segmentation / Pose Estimation / Image Classification
- **Paper**: https://arxiv.org/abs/2305.02233
- **Official Implementation**: ultralytics/ultralytics (AGPL-3.0) — https://github.com/ultralytics/ultralytics
- **Supported Platforms**: NX-5000-D016-M and NX-3000-D008-M, `libbsnnrt.so.0.13.0`, `bsnn_tools 8.3.1`

Training code is not distributed in this repository (see [`conversion/README.md`](./conversion/README.md) for export and licensing details).

## NPU inference benchmark

Each package runs with random inputs and batch size 1. After one warm-up, a monotonic clock on the board measures only `bsnn_run` and `bsnn_wait`. Input copies, explicit memory synchronization and CPU pre- and post-processing are excluded. Each of three rounds averages N calls. The reported latency is the median of the three round means. Equivalent FPS is 1000 divided by latency in milliseconds.

| Model | Packages | NX-3000-D008-M (ms / FPS) | NX-5000-D016-M (ms / FPS) |
|---|---:|---:|---:|
| `yolov8l` | 1 | 53.115 / 18.83 ([1](benchmarks/a1000/yolov8l-a1000/performance.md)) | 28.636 / 34.92 ([1](benchmarks/c1200/yolov8l-c1200/performance.md)) |
| `yolov8l-cls` | 1 | 10.186 / 98.17 ([1](benchmarks/a1000/yolov8l-cls-a1000/performance.md)) | 6.236 / 160.37 ([1](benchmarks/c1200/yolov8l-cls-c1200/performance.md)) |
| `yolov8l-pose` | 1 | 54.336 / 18.40 ([1](benchmarks/a1000/yolov8l-pose-a1000/performance.md)) | 29.263 / 34.17 ([1](benchmarks/c1200/yolov8l-pose-c1200/performance.md)) |
| `yolov8l-seg` | 1 | 61.175 / 16.35 ([1](benchmarks/a1000/yolov8l-seg-a1000/performance.md)) | 32.524 / 30.75 ([1](benchmarks/c1200/yolov8l-seg-c1200/performance.md)) |
| `yolov8m` | 1 | 37.746 / 26.49 ([1](benchmarks/a1000/yolov8m-a1000/performance.md)) | 19.771 / 50.58 ([1](benchmarks/c1200/yolov8m-c1200/performance.md)) |
| `yolov8m-cls` | 1 | 6.307 / 158.56 ([1](benchmarks/a1000/yolov8m-cls-a1000/performance.md)) | 3.802 / 263.03 ([1](benchmarks/c1200/yolov8m-cls-c1200/performance.md)) |
| `yolov8m-pose` | 1 | 38.959 / 25.67 ([1](benchmarks/a1000/yolov8m-pose-a1000/performance.md)) | 20.353 / 49.13 ([1](benchmarks/c1200/yolov8m-pose-c1200/performance.md)) |
| `yolov8m-seg` | 1 | 43.466 / 23.01 ([1](benchmarks/a1000/yolov8m-seg-a1000/performance.md)) | 22.429 / 44.58 ([1](benchmarks/c1200/yolov8m-seg-c1200/performance.md)) |
| `yolov8n` | 1 | 19.361 / 51.65 ([1](benchmarks/a1000/yolov8n-a1000/performance.md)) | 8.320 / 120.19 ([1](benchmarks/c1200/yolov8n-c1200/performance.md)) |
| `yolov8n-cls` | 1 | 3.058 / 327.00 ([1](benchmarks/a1000/yolov8n-cls-a1000/performance.md)) | 1.631 / 613.06 ([1](benchmarks/c1200/yolov8n-cls-c1200/performance.md)) |
| `yolov8n-pose` | 1 | 20.396 / 49.03 ([1](benchmarks/a1000/yolov8n-pose-a1000/performance.md)) | 8.678 / 115.24 ([1](benchmarks/c1200/yolov8n-pose-c1200/performance.md)) |
| `yolov8n-seg` | 1 | 22.090 / 45.27 ([1](benchmarks/a1000/yolov8n-seg-a1000/performance.md)) | 9.472 / 105.58 ([1](benchmarks/c1200/yolov8n-seg-c1200/performance.md)) |
| `yolov8s` | 1 | 23.364 / 42.80 ([1](benchmarks/a1000/yolov8s-a1000/performance.md)) | 11.649 / 85.84 ([1](benchmarks/c1200/yolov8s-c1200/performance.md)) |
| `yolov8s-cls` | 1 | 3.601 / 277.73 ([1](benchmarks/a1000/yolov8s-cls-a1000/performance.md)) | 2.073 / 482.47 ([1](benchmarks/c1200/yolov8s-cls-c1200/performance.md)) |
| `yolov8s-pose` | 1 | 24.465 / 40.87 ([1](benchmarks/a1000/yolov8s-pose-a1000/performance.md)) | 12.091 / 82.70 ([1](benchmarks/c1200/yolov8s-pose-c1200/performance.md)) |
| `yolov8s-seg` | 1 | 27.124 / 36.87 ([1](benchmarks/a1000/yolov8s-seg-a1000/performance.md)) | 13.364 / 74.83 ([1](benchmarks/c1200/yolov8s-seg-c1200/performance.md)) |
| `yolov8x` | 1 | 70.993 / 14.09 ([1](benchmarks/a1000/yolov8x-a1000/performance.md)) | 39.560 / 25.28 ([1](benchmarks/c1200/yolov8x-c1200/performance.md)) |
| `yolov8x-cls` | 1 | 13.235 / 75.56 ([1](benchmarks/a1000/yolov8x-cls-a1000/performance.md)) | 8.432 / 118.59 ([1](benchmarks/c1200/yolov8x-cls-c1200/performance.md)) |
| `yolov8x-pose` | 1 | 72.377 / 13.82 ([1](benchmarks/a1000/yolov8x-pose-a1000/performance.md)) | 40.417 / 24.74 ([1](benchmarks/c1200/yolov8x-pose-c1200/performance.md)) |
| `yolov8x-seg` | 1 | 82.634 / 12.10 ([1](benchmarks/a1000/yolov8x-seg-a1000/performance.md)) | 45.028 / 22.21 ([1](benchmarks/c1200/yolov8x-seg-c1200/performance.md)) |

Numbered links lead to individual reports. See [test conditions and reproduction commands](./evaluator/README.md).

The following demo measurements are separate references. Accuracy results are from earlier evaluations. This benchmark measured performance only. The original C++ demo includes input and output memory synchronization.

## Supported Models (Aura C1200)

| Model | Task | Input Size | C++ E2E FPS |
| --- | --- | --- | ---: |
| `yolov8n` | Detection | 640×640 | 81.95 |
| `yolov8s` | Detection | 640×640 | 65.27 |
| `yolov8m` | Detection | 640×640 | 42.21 |
| `yolov8l` | Detection | 640×640 | 30.73 |
| `yolov8x` | Detection | 640×640 | 23.06 |
| `yolov8n-seg` | Segmentation | 640×640 | 75.78 |
| `yolov8s-seg` | Segmentation | 640×640 | 57.68 |
| `yolov8m-seg` | Segmentation | 640×640 | 37.57 |
| `yolov8l-seg` | Segmentation | 640×640 | 27.13 |
| `yolov8x-seg` | Segmentation | 640×640 | 20.28 |
| `yolov8n-pose` | Pose | 640×640 | 84.17 |
| `yolov8s-pose` | Pose | 640×640 | 65.11 |
| `yolov8m-pose` | Pose | 640×640 | 42.19 |
| `yolov8l-pose` | Pose | 640×640 | 30.94 |
| `yolov8x-pose` | Pose | 640×640 | 22.99 |
| `yolov8n-cls` | Classification | 224×224 | 392.08 |
| `yolov8s-cls` | Classification | 224×224 | 336.80 |
| `yolov8m-cls` | Classification | 224×224 | 210.28 |
| `yolov8l-cls` | Classification | 224×224 | 140.08 |
| `yolov8x-cls` | Classification | 224×224 | 107.17 |

The evaluation used `accuracy_level: 1` for `yolov8x-seg` and `yolov8{m,l,x}-pose`. See the [float and quantized mask and pose mAP results](./evaluator/README.md) when selecting a variant.

## Supported Models (Kalos A1000)

| Model | Task | Input Size | C++ E2E FPS | Queue / Sync FPS |
| --- | --- | --- | ---: | ---: |
| `yolov8n` | Detection | 640×640 | 27.60 | 64.07 / 48.13 |
| `yolov8s` | Detection | 640×640 | 27.47 | 53.19 / 39.98 |
| `yolov8m` | Detection | 640×640 | 19.24 | 32.95 / 25.11 |
| `yolov8l` | Detection | 640×640 | 14.49 | 24.22 / 18.27 |
| `yolov8x` | Detection | 640×640 | 11.61 | 18.23 / 13.56 |
| `yolov8n-seg` | Segmentation | 640×640 | 27.05 | 56.29 / 42.77 |
| `yolov8s-seg` | Segmentation | 640×640 | 23.69 | 46.41 / 35.15 |
| `yolov8m-seg` | Segmentation | 640×640 | 17.71 | 28.66 / 22.09 |
| `yolov8l-seg` | Segmentation | 640×640 | 12.76 | 21.59 / 15.89 |
| `yolov8x-seg` | Segmentation | 640×640 | 10.34 | 16.05 / 11.65 |
| `yolov8n-pose` | Pose | 640×640 | 33.00 | 61.93 / 45.97 |
| `yolov8s-pose` | Pose | 640×640 | 27.63 | 50.91 / 38.49 |
| `yolov8m-pose` | Pose | 640×640 | 19.28 | 32.00 / 24.38 |
| `yolov8l-pose` | Pose | 640×640 | 15.23 | 24.10 / 17.58 |
| `yolov8x-pose` | Pose | 640×640 | 11.99 | 17.92 / 13.24 |
| `yolov8n-cls` | Classification | 224×224 | 103.72 | 457.21 / 287.88 |
| `yolov8s-cls` | Classification | 224×224 | 100.86 | 384.43 / 220.49 |
| `yolov8m-cls` | Classification | 224×224 | 78.50 | 207.67 / 148.73 |
| `yolov8l-cls` | Classification | 224×224 | 69.80 | 126.62 / 90.83 |
| `yolov8x-cls` | Classification | 224×224 | 50.40 | 95.33 / 69.30 |

## Comparison with BST ReLU YOLOv8 (BST ReLU) on `yolov8n` Series

The official model uses SiLU. The BST model uses retrained ReLU weights and different output heads and decoding. An earlier 640×640 n detection comparison used the same C++ executable on one NX-5000-D016-M. Mean latency including explicit synchronization was 2.510 ms (398.40 FPS) for BST and 8.496 ms (117.70 FPS) for the official model. These figures reflect the combined effects of the activation function, weights, output heads and decoding method.

## Directory Structure

```text
.
├── conversion/                   # 20 NX-5000-D016-M + 20 NX-3000-D008-M quantization YAMLs and representative ONNX assets
├── evaluator/                    # Complete NX-5000-D016-M & NX-3000-D008-M benchmark and Float vs Quant accuracy report
├── model/                        # 20 NX-5000-D016-M (c1200/) + 20 NX-3000-D008-M (a1000/) precompiled 5-file packages
├── runtime/python/               # PyBSNN Python demos (det / seg / pose / cls; auto-detects NX-5000-D016-M / NX-3000-D008-M)
├── runtime/cpp/                  # C++ libbsnnrt source, CMakeLists.txt, build.sh [c1200|a1000], run_demo.sh
├── runtime/prebuild/             # Cross-compiled binaries (yolov8_official-c1200, yolov8_official-a1000)
└── test_data/                    # Sample input bus.jpg and on-board verified outputs
```

## Quick start

Copy the repository to the target board with its directory structure and executable permissions intact. Use `a1000` for NX-3000-D008-M and `c1200` for NX-5000-D016-M. The board needs libbsnnrt 0.13.0. The Python examples also require PyBSNN for the installed image, NumPy and OpenCV. Run each example separately from the repository root on the board.

### Python

```bash
(cd runtime/python && python3 pybsnn_demo.py)
(cd runtime/python && python3 pybsnn_seg_demo.py)
(cd runtime/python && python3 pybsnn_pose_demo.py)
(cd runtime/python && python3 pybsnn_cls_demo.py)
```

### C++

Skip compilation when using the supplied binaries. The launcher selects the package for the detected board.

```bash
(cd runtime/cpp && bash run_demo.sh)
```

### Optional host cross-compilation

From the repository root in the SDK container supplied for the target board, choose one command for that platform.

```bash
# NX-5000-D016-M
(cd runtime/cpp && source /opt/bstos/c1200-jammy-arm64-sdk/environment-setup-sdk && bash build.sh c1200)
# NX-3000-D008-M
(cd runtime/cpp && source /opt/bstos/a1000b-jammy-arm64-sdk/environment-setup-sdk && bash build.sh a1000)
```

Deploy the resulting binary from `runtime/prebuild/` with the repository, including `model/`, `test_data/` and runtime dependencies. Run the C++ example above on the board.

See [`runtime/cpp/README.md`](./runtime/cpp/README.md) for SDK cross-compilation and CLI options.

## On-Board Visual Results

| Detection (`yolov8n`) | Segmentation (`yolov8n-seg`) | Pose (`yolov8n-pose`) |
|---|---|---|
| ![det](./test_data/bus_det.jpg) | ![seg](./test_data/bus_seg.jpg) | ![pose](./test_data/bus_pose.jpg) |

## Evaluation

Full 20-model NX-5000-D016-M throughput tables (`bsnn_sample_internal` & C++ `libbsnnrt`) and 100-image COCO `val2017` Float vs Quant accuracy metrics are documented in [`evaluator/README.md`](./evaluator/README.md).
