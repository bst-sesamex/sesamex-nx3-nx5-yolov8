English | [简体中文](./README_cn.md)

# YOLOv8 (Official) Evaluation & Benchmarks

## NPU inference benchmark

2026-12-18 · libbsnnrt 0.13.0 · firmware master-v8.0.0 · automatic engine selection.

| Board | System | Kernel | bstnpu driver |
|---|---|---|---|
| NX-3000-D008-M | 2.1.0_20261117-001338_371859 | 5.10.59+2.0.0-rt52 | 0.1.5 |
| NX-5000-D016-M | V2.1.1_20261210-224245_391612 | 6.1.64-rt17 | 0.2.3 |

Each package runs with random inputs and batch size 1. After one warm-up, a monotonic clock on the board measures only `bsnn_run` and `bsnn_wait`. Input copies, explicit memory synchronization and CPU pre- and post-processing are excluded. Each of three rounds averages N calls. The reported latency is the median of the three round means. Equivalent FPS is 1000 divided by latency in milliseconds.

An independent two-call probe sets N to 50 below 15 ms, 20 from 15 to under 80 ms, 8 from 80 to under 300 ms, or 3 at 300 ms and above. Single-package rates use unrounded latency. Split estimates add the reported millisecond values. A separate stability test runs for at least five seconds and counts calls by completion status. Numbered links lead to the reports. Timing does not verify accuracy.

| Model | Packages | NX-3000-D008-M (ms / FPS) | NX-5000-D016-M (ms / FPS) |
|---|---:|---:|---:|
| `yolov8l` | 1 | 53.115 / 18.83 ([1](../benchmarks/a1000/yolov8l-a1000/performance.md)) | 28.636 / 34.92 ([1](../benchmarks/c1200/yolov8l-c1200/performance.md)) |
| `yolov8l-cls` | 1 | 10.186 / 98.17 ([1](../benchmarks/a1000/yolov8l-cls-a1000/performance.md)) | 6.236 / 160.37 ([1](../benchmarks/c1200/yolov8l-cls-c1200/performance.md)) |
| `yolov8l-pose` | 1 | 54.336 / 18.40 ([1](../benchmarks/a1000/yolov8l-pose-a1000/performance.md)) | 29.263 / 34.17 ([1](../benchmarks/c1200/yolov8l-pose-c1200/performance.md)) |
| `yolov8l-seg` | 1 | 61.175 / 16.35 ([1](../benchmarks/a1000/yolov8l-seg-a1000/performance.md)) | 32.524 / 30.75 ([1](../benchmarks/c1200/yolov8l-seg-c1200/performance.md)) |
| `yolov8m` | 1 | 37.746 / 26.49 ([1](../benchmarks/a1000/yolov8m-a1000/performance.md)) | 19.771 / 50.58 ([1](../benchmarks/c1200/yolov8m-c1200/performance.md)) |
| `yolov8m-cls` | 1 | 6.307 / 158.56 ([1](../benchmarks/a1000/yolov8m-cls-a1000/performance.md)) | 3.802 / 263.03 ([1](../benchmarks/c1200/yolov8m-cls-c1200/performance.md)) |
| `yolov8m-pose` | 1 | 38.959 / 25.67 ([1](../benchmarks/a1000/yolov8m-pose-a1000/performance.md)) | 20.353 / 49.13 ([1](../benchmarks/c1200/yolov8m-pose-c1200/performance.md)) |
| `yolov8m-seg` | 1 | 43.466 / 23.01 ([1](../benchmarks/a1000/yolov8m-seg-a1000/performance.md)) | 22.429 / 44.58 ([1](../benchmarks/c1200/yolov8m-seg-c1200/performance.md)) |
| `yolov8n` | 1 | 19.361 / 51.65 ([1](../benchmarks/a1000/yolov8n-a1000/performance.md)) | 8.320 / 120.19 ([1](../benchmarks/c1200/yolov8n-c1200/performance.md)) |
| `yolov8n-cls` | 1 | 3.058 / 327.00 ([1](../benchmarks/a1000/yolov8n-cls-a1000/performance.md)) | 1.631 / 613.06 ([1](../benchmarks/c1200/yolov8n-cls-c1200/performance.md)) |
| `yolov8n-pose` | 1 | 20.396 / 49.03 ([1](../benchmarks/a1000/yolov8n-pose-a1000/performance.md)) | 8.678 / 115.24 ([1](../benchmarks/c1200/yolov8n-pose-c1200/performance.md)) |
| `yolov8n-seg` | 1 | 22.090 / 45.27 ([1](../benchmarks/a1000/yolov8n-seg-a1000/performance.md)) | 9.472 / 105.58 ([1](../benchmarks/c1200/yolov8n-seg-c1200/performance.md)) |
| `yolov8s` | 1 | 23.364 / 42.80 ([1](../benchmarks/a1000/yolov8s-a1000/performance.md)) | 11.649 / 85.84 ([1](../benchmarks/c1200/yolov8s-c1200/performance.md)) |
| `yolov8s-cls` | 1 | 3.601 / 277.73 ([1](../benchmarks/a1000/yolov8s-cls-a1000/performance.md)) | 2.073 / 482.47 ([1](../benchmarks/c1200/yolov8s-cls-c1200/performance.md)) |
| `yolov8s-pose` | 1 | 24.465 / 40.87 ([1](../benchmarks/a1000/yolov8s-pose-a1000/performance.md)) | 12.091 / 82.70 ([1](../benchmarks/c1200/yolov8s-pose-c1200/performance.md)) |
| `yolov8s-seg` | 1 | 27.124 / 36.87 ([1](../benchmarks/a1000/yolov8s-seg-a1000/performance.md)) | 13.364 / 74.83 ([1](../benchmarks/c1200/yolov8s-seg-c1200/performance.md)) |
| `yolov8x` | 1 | 70.993 / 14.09 ([1](../benchmarks/a1000/yolov8x-a1000/performance.md)) | 39.560 / 25.28 ([1](../benchmarks/c1200/yolov8x-c1200/performance.md)) |
| `yolov8x-cls` | 1 | 13.235 / 75.56 ([1](../benchmarks/a1000/yolov8x-cls-a1000/performance.md)) | 8.432 / 118.59 ([1](../benchmarks/c1200/yolov8x-cls-c1200/performance.md)) |
| `yolov8x-pose` | 1 | 72.377 / 13.82 ([1](../benchmarks/a1000/yolov8x-pose-a1000/performance.md)) | 40.417 / 24.74 ([1](../benchmarks/c1200/yolov8x-pose-c1200/performance.md)) |
| `yolov8x-seg` | 1 | 82.634 / 12.10 ([1](../benchmarks/a1000/yolov8x-seg-a1000/performance.md)) | 45.028 / 22.21 ([1](../benchmarks/c1200/yolov8x-seg-c1200/performance.md)) |

### Reproduce on the board

Install g++ with C++17 support and the libbsnnrt and libbsrpc development files on the board. Start Bash at the repository root and select the target platform.

```bash
CHIP=c1200  # NX-5000-D016-M: c1200, NX-3000-D008-M: a1000
sh tools/bench/build.sh
for pkg in model/"$CHIP"/*/; do
    [ -f "$pkg/weights.bin" ] || continue
    printf "%s\n" "$pkg"
    sh tools/benchmark.sh "$pkg" || break
done
```

> The following demo measurements are separate references. Accuracy results are from earlier evaluations. This benchmark measured performance only. The original C++ demo includes input and output memory synchronization.

This document summarizes NX-5000-D016-M on-board throughput benchmarks, Float vs Quant ONNX accuracy across all 20 Official Ultralytics YOLOv8 models, and the detailed comparison against BST ReLU YOLOv8 (BST ReLU).

## 1. Test Environment & Protocol

- **Target Hardware**: SesameX NX-5000-D016-M
- **Board Runtime**: `libbsnnrt.so.0.13.0` (`kernel=bstnpu-v0.2.3`, `firmware=master-v8.0.0`)
- **Performance Protocol**:
  - `bsnn_sample_internal` measured throughput in multi-frame queue mode and latency in single-frame mode (`-p 1`), with 50 iterations per mode.
  - C++ `yolov8_official-c1200`: `-i bus.jpg -w 10 -n 50 -q` (10 warmup + 50 timed iterations; pure NPU time includes `bsnn_mem_sync` + `bsnn_run` + `bsnn_wait`).
- **Accuracy Protocol**:
  - **100 held-out COCO `val2017` images** strictly excluding all 50 calibration images.
  - Quantized ONNX evaluated: Stage 300 `pure_onnx_quant_model.onnx` (`0.0` max diff vs `quant_model.onnx`).
  - Det/Seg/Pose use official Ultralytics validators (`with_postprocess=False`, `640×640`); Classification compares against float ONNX (`224×224` center-cropped RGB) via Top-1 Agreement, Top-5 Hit Rate, Cosine Similarity, and KL Divergence.

---

## 2. Aura C1200 On-Board Benchmarks

### 2.1 Detection (`640×640`)

| Model | `bsnn_sample` Default FPS | `bsnn_sample` `-p 1` FPS (ms) | C++ NPU Mean (ms) | C++ NPU Med (ms) | C++ NPU FPS | Prep / Post (ms) | C++ E2E Mean (ms) | C++ E2E FPS | `bus.jpg` Objs |
|---|---:|---:|---:|---:|---:|---:|---:|---:|:---:|
| `yolov8n` | 122.08 | 115.39 (8.67) | **8.50** | 8.50 | **117.70** | 2.77 / 0.94 | 12.20 | 81.95 | 6 |
| `yolov8s` | 86.93 | 84.81 (11.79) | **11.83** | 11.82 | **84.56** | 2.56 / 0.94 | 15.32 | 65.27 | 5 |
| `yolov8m` | 50.85 | 49.42 (20.24) | **20.01** | 20.00 | **49.98** | 2.73 / 0.95 | 23.69 | 42.21 | 5 |
| `yolov8l` | 35.12 | 34.59 (28.91) | **28.90** | 28.82 | **34.61** | 2.71 / 0.94 | 32.54 | 30.73 | 5 |
| `yolov8x` | 25.34 | 24.76 (40.39) | **39.81** | 39.76 | **25.12** | 2.62 / 0.94 | 43.37 | 23.06 | 5 |

### 2.2 Instance Segmentation (`640×640`)

| Model | `bsnn_sample` Default FPS | `bsnn_sample` `-p 1` FPS (ms) | C++ NPU Mean (ms) | C++ NPU Med (ms) | C++ NPU FPS | Prep / Post (ms) | C++ E2E Mean (ms) | C++ E2E FPS | `bus.jpg` Objs |
|---|---:|---:|---:|---:|---:|---:|---:|---:|:---:|
| `yolov8n-seg` | 107.20 | 103.38 (9.67) | **9.76** | 9.71 | **102.50** | 2.37 / 1.07 | 13.20 | 75.78 | 6 |
| `yolov8s-seg` | 75.35 | 71.97 (13.90) | **13.59** | 13.59 | **73.57** | 2.69 / 1.05 | 17.34 | 57.68 | 5 |
| `yolov8m-seg` | 44.63 | 42.67 (23.44) | **22.70** | 22.70 | **44.05** | 2.84 / 1.07 | 26.62 | 37.57 | 6 |
| `yolov8l-seg` | 30.90 | 30.31 (32.99) | **32.82** | 32.77 | **30.47** | 2.97 / 1.07 | 36.86 | 27.13 | 6 |
| `yolov8x-seg` | 22.24 | 21.87 (45.73) | **45.34** | 45.29 | **22.06** | 2.99 / 0.99 | 49.32 | 20.28 | 0 |

### 2.3 Pose Estimation (`640×640`)

| Model | `bsnn_sample` Default FPS | `bsnn_sample` `-p 1` FPS (ms) | C++ NPU Mean (ms) | C++ NPU Med (ms) | C++ NPU FPS | Prep / Post (ms) | C++ E2E Mean (ms) | C++ E2E FPS | `bus.jpg` Objs |
|---|---:|---:|---:|---:|---:|---:|---:|---:|:---:|
| `yolov8n-pose` | 117.20 | 103.66 (9.65) | **8.84** | 8.84 | **113.13** | 2.94 / 0.10 | 11.88 | 84.17 | 3 |
| `yolov8s-pose` | 83.58 | 77.96 (12.83) | **12.32** | 12.28 | **81.19** | 2.93 / 0.11 | 15.36 | 65.11 | 3 |
| `yolov8m-pose` | 49.47 | 46.88 (21.33) | **20.65** | 20.55 | **48.42** | 2.98 / 0.07 | 23.70 | 42.19 | 0 |
| `yolov8l-pose` | 34.38 | 33.62 (29.74) | **29.44** | 29.42 | **33.97** | 2.82 / 0.06 | 32.32 | 30.94 | 0 |
| `yolov8x-pose` | 24.82 | 24.19 (41.34) | **40.69** | 40.61 | **24.58** | 2.75 / 0.06 | 43.50 | 22.99 | 0 |

### 2.4 Image Classification (`224×224`, `pitch_w=256`)

| Model | `bsnn_sample` Default FPS | `bsnn_sample` `-p 1` FPS (ms) | C++ NPU Mean (ms) | C++ NPU Med (ms) | C++ NPU FPS | Prep / Post (ms) | C++ E2E Mean (ms) | C++ E2E FPS | `bus.jpg` Top-1 (Conf) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|:---:|
| `yolov8n-cls` | 635.33 | 452.37 (2.21) | **1.66** | 1.66 | **603.11** | 0.89 / 0.01 | 2.55 | 392.08 | 803 (0.33) |
| `yolov8s-cls` | 505.46 | 449.29 (2.23) | **2.08** | 2.08 | **480.84** | 0.88 / 0.01 | 2.97 | 336.80 | 654 (0.44) |
| `yolov8m-cls` | 269.45 | 230.68 (4.34) | **3.83** | 3.83 | **261.12** | 0.92 / 0.01 | 4.76 | 210.28 | 654 (0.28) |
| `yolov8l-cls` | 163.03 | 153.46 (6.52) | **6.25** | 6.25 | **160.05** | 0.88 / 0.01 | 7.14 | 140.08 | 829 (0.39) |
| `yolov8x-cls` | 120.22 | 116.61 (8.58) | **8.43** | 8.43 | **118.57** | 0.89 / 0.01 | 9.33 | 107.17 | 829 (0.47) |

---

## 3. Float vs Quant ONNX Accuracy (100 Held-Out COCO `val2017` Images)

### 3.1 Detection

| Model | Float mAP50-95 | Quant mAP50-95 | Δ mAP50-95 | Float mAP50 | Quant mAP50 | Δ mAP50 | Float P / R | Quant P / R |
|---|---:|---:|---:|---:|---:|---:|:---:|:---:|
| `yolov8n` | 0.4893 | 0.4511 | -0.0382 | 0.6523 | 0.6100 | -0.0423 | 0.6741 / 0.5647 | 0.6033 / 0.5367 |
| `yolov8s` | 0.5636 | 0.5319 | -0.0317 | 0.7389 | 0.7037 | -0.0352 | 0.7069 / 0.6353 | 0.7004 / 0.6230 |
| `yolov8m` | 0.6133 | 0.5671 | -0.0462 | 0.7745 | 0.7302 | -0.0443 | 0.7350 / 0.6997 | 0.6974 / 0.6394 |
| `yolov8l` | 0.6420 | 0.5819 | -0.0601 | 0.8114 | 0.7706 | -0.0408 | 0.7492 / 0.6978 | 0.7376 / 0.6751 |
| `yolov8x` | 0.6732 | 0.6506 | -0.0226 | 0.8251 | 0.8067 | -0.0184 | 0.7608 / 0.7369 | 0.7044 / 0.7243 |

### 3.2 Instance Segmentation

| Model | Float Box mAP50-95 | Quant Box mAP50-95 | Δ Box | Float Mask mAP50-95 | Quant Mask mAP50-95 | Δ Mask | Float / Quant Mask mAP50 |
|---|---:|---:|---:|---:|---:|---:|:---:|
| `yolov8n-seg` | 0.4569 | 0.4312 | -0.0257 | 0.4052 | 0.3835 | -0.0217 | 0.6167 / 0.5891 |
| `yolov8s-seg` | 0.5455 | 0.5294 | -0.0161 | 0.4773 | 0.4628 | -0.0145 | 0.7153 / 0.6876 |
| `yolov8m-seg` | 0.6080 | 0.6022 | **-0.0058** | 0.5173 | 0.5093 | **-0.0080** | 0.7613 / 0.7466 |
| `yolov8l-seg` | 0.6404 | 0.6162 | -0.0242 | 0.5274 | 0.5135 | -0.0139 | 0.7817 / 0.7637 |
| `yolov8x-seg` | 0.6480 | 0.1433 | **-0.5047** | 0.5432 | 0.1299 | **-0.4133** | 0.7887 / 0.1791 |

### 3.3 Pose Estimation

| Model | Float Box mAP50-95 | Quant Box mAP50-95 | Δ Box | Float Pose mAP50-95 | Quant Pose mAP50-95 | Δ Pose | Float / Quant Pose mAP50 |
|---|---:|---:|---:|---:|---:|---:|:---:|
| `yolov8n-pose` | 0.6725 | 0.6086 | -0.0639 | 0.4904 | 0.3768 | -0.1136 | 0.7800 / 0.6939 |
| `yolov8s-pose` | 0.7004 | 0.6117 | -0.0887 | 0.5782 | 0.4265 | -0.1517 | 0.8214 / 0.7542 |
| `yolov8m-pose` | 0.7318 | 0.0918 | **-0.6400** | 0.6334 | 0.0343 | **-0.5991** | 0.8579 / 0.0716 |
| `yolov8l-pose` | 0.7670 | 0.0200 | **-0.7470** | 0.6561 | 0.0000 | **-0.6561** | 0.8558 / 0.0000 |
| `yolov8x-pose` | 0.7623 | 0.0324 | **-0.7299** | 0.6779 | 0.0074 | **-0.6705** | 0.8744 / 0.0117 |

The `yolov8x-seg` and `yolov8{m,l,x}-pose` models use `accuracy_level: 1` and `last_conv_activation_perchannel: false`. Detection counts in Sections 2 and 5 refer to `bus.jpg`. The mAP values in this section use the COCO evaluation subset. See the [conversion guide](../conversion/README.md) for quantization settings.

### 3.4 Image Classification (Float ONNX as Reference)

| Model | Stage 301 Cosine | Top-1 Agreement | Top-5 Hit Rate | Top-5 Overlap | Mean Cosine | Mean KL | Float / Quant Mean Top-1 Conf |
|---|---:|---:|---:|---:|---:|---:|:---:|
| `yolov8n-cls` | 0.7012 | 66.0% | 92.0% | 69.2% | 0.8255 | 0.4462 | 0.4718 / 0.4839 |
| `yolov8s-cls` | 0.6398 | 61.0% | 90.0% | 70.4% | 0.7930 | 0.5241 | 0.5171 / 0.4852 |
| `yolov8m-cls` | 0.6982 | **76.0%** | **95.0%** | 69.0% | **0.8555** | **0.3976** | 0.5210 / 0.5067 |
| `yolov8l-cls` | 0.1787 | 53.0% | 80.0% | 53.4% | 0.6907 | 1.0039 | 0.5313 / 0.5567 |
| `yolov8x-cls` | 0.5076 | 46.0% | 76.0% | 48.0% | 0.6141 | 1.3594 | 0.5074 / 0.5540 |

---

## 4. BST ReLU YOLOv8 (BST ReLU) vs `sesamex-nx3-nx5-yolov8` (Official SiLU)

The official model uses SiLU. The BST model uses retrained ReLU weights and different output heads and decoding. An earlier 640×640 n detection comparison used the same C++ executable on one NX-5000-D016-M. Mean latency including explicit synchronization was 2.510 ms (398.40 FPS) for BST and 8.496 ms (117.70 FPS) for the official model. These figures reflect the combined effects of the activation function, weights, output heads and decoding method.

## 5. Kalos A1000 On-Board Benchmarks (BSTNNX 8.3.1)

Earlier demo measured on **NX-3000-D008-M** (`libbsnnrt.so.0.13.0`, `bstnpu-v0.2.3`, `fw master-v8.0.0`). C++ benchmarks use `yolov8_official-a1000 -i bus.jpg -w 5 -n 20`. Note: `yolov8l-cls` (`2560 -> 1536+1024`) and `yolov8x-cls` (`model.6 2560 -> 1280+1280`, `model.8 3200 -> 1280+1280+640`) apply mathematically equivalent grouped `1×1 Conv + Add` splits (`max_abs_diff <= 5.2e-8`) to stay within NX-3000-D008-M's per-Concat channel limit; all 18 other models share identical quantized weights & accuracy metrics with Section 3.

| Model | Task | Mem | `bsnn_sample` Default FPS | `bsnn_sample` `-p 1` FPS | C++ NPU Mean / Med (ms) | C++ NPU FPS | C++ E2E Mean (ms / FPS) | `bus.jpg` Result |
|---|---|---:|---:|---:|---:|---:|---:|:---:|
| `yolov8n` | Det | 0.03 GB | 64.07 | 48.13 | 20.68 / 20.67 | **48.35** | 36.23 / 27.60 | 6 objs |
| `yolov8s` | Det | 0.07 GB | 53.19 | 39.98 | 24.33 / 24.33 | **41.10** | 36.40 / 27.47 | 5 objs |
| `yolov8m` | Det | 0.13 GB | 32.95 | 25.11 | 38.94 / 38.88 | **25.68** | 51.98 / 19.24 | 5 objs |
| `yolov8l` | Det | 0.21 GB | 24.22 | 18.27 | 55.23 / 55.22 | **18.11** | 69.01 / 14.49 | 5 objs |
| `yolov8x` | Det | 0.27 GB | 18.23 | 13.56 | 72.48 / 71.98 | **13.80** | 86.16 / 11.61 | 5 objs |
| `yolov8n-seg` | Seg | 0.04 GB | 56.29 | 42.77 | 23.13 / 23.00 | **43.23** | 36.97 / 27.05 | 6 objs |
| `yolov8s-seg` | Seg | 0.08 GB | 46.41 | 35.15 | 28.54 / 28.67 | **35.04** | 42.21 / 23.69 | 5 objs |
| `yolov8m-seg` | Seg | 0.14 GB | 28.66 | 22.09 | 44.38 / 44.32 | **22.53** | 56.46 / 17.71 | 6 objs |
| `yolov8l-seg` | Seg | 0.23 GB | 21.59 | 15.89 | 63.66 / 63.54 | **15.71** | 78.39 / 12.76 | 6 objs |
| `yolov8x-seg` | Seg | 0.30 GB | 16.05 | 11.65 | 83.84 / 83.75 | **11.93** | 96.75 / 10.34 | 0 |
| `yolov8n-pose` | Pose | 0.03 GB | 61.93 | 45.97 | 21.06 / 21.05 | **47.47** | 30.30 / 33.00 | 3 objs |
| `yolov8s-pose` | Pose | 0.07 GB | 50.91 | 38.49 | 25.40 / 25.39 | **39.36** | 36.19 / 27.63 | 3 objs |
| `yolov8m-pose` | Pose | 0.13 GB | 32.00 | 24.38 | 40.24 / 40.01 | **24.85** | 51.87 / 19.28 | 0 |
| `yolov8l-pose` | Pose | 0.21 GB | 24.10 | 17.58 | 55.67 / 55.35 | **17.96** | 65.64 / 15.23 | 0 |
| `yolov8x-pose` | Pose | 0.27 GB | 17.92 | 13.24 | 73.91 / 73.35 | **13.53** | 83.38 / 11.99 | 0 |
| `yolov8n-cls` | Cls | 5.35 MB | 457.21 | 287.88 | 3.39 / 3.38 | **294.85** | 9.64 / 103.72 | 803 (0.33) |
| `yolov8s-cls` | Cls | 10.90 MB | 384.43 | 220.49 | 3.84 / 3.82 | **260.56** | 9.92 / 100.86 | 654 (0.44) |
| `yolov8m-cls` | Cls | 0.03 GB | 207.67 | 148.73 | 6.60 / 6.60 | **151.52** | 12.74 / 78.50 | 654 (0.28) |
| `yolov8l-cls` | Cls | 0.05 GB | 126.62 | 90.83 | 10.36 / 10.37 | **96.51** | 14.33 / 69.80 | 654 (0.34) |
| `yolov8x-cls` | Cls | 0.07 GB | 95.33 | 69.30 | 13.75 / 13.72 | **72.74** | 19.84 / 50.40 | 829 (0.48) |

All 4 Python demos (`pybsnn_demo.py`, `pybsnn_seg_demo.py`, `pybsnn_pose_demo.py`, `pybsnn_cls_demo.py`) also passed on NX-3000-D008-M (`54.10 ms`, `88.11 ms`, `48.39 ms`, `3.31 ms`).
