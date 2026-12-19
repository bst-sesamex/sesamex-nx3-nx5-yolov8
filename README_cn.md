[English](./README.md) | 简体中文

# YOLOv8 (Official) 模型说明

适用平台为 **NX-3000-D008-M** 和 **NX-5000-D016-M**。

本目录提供 **Ultralytics 官方权重（SiLU 激活）** YOLOv8 全系列 **20 个模型**（`n/s/m/l/x` × 目标检测 / 实例分割 / 姿态估计 / 图像分类）的完整部署说明，包括量化转换配置、预编译模型包、Python / C++ 推理代码与实测性能精度报告。

## 算法概述

- **任务**：目标检测（Detect）/ 实例分割（Segment）/ 姿态估计（Pose）/ 图像分类（Classify）
- **论文**：https://arxiv.org/abs/2305.02233
- **官方实现**：ultralytics/ultralytics (AGPL-3.0) —— https://github.com/ultralytics/ultralytics
- **支持平台**：NX-5000-D016-M 与 NX-3000-D008-M，`libbsnnrt.so.0.13.0`，`bsnn_tools 8.3.1`

训练侧代码不随本仓库发布（转换与许可说明见 [`conversion/README_cn.md`](./conversion/README_cn.md)）。

## NPU 推理基准

每个模型包使用随机输入，batch 为 1。首次预热后，在板端用单调时钟仅测量 `bsnn_run` 和 `bsnn_wait`，不计输入复制、显式内存同步及 CPU 前后处理。每轮执行 N 次并计算平均时延，取 3 轮平均时延的中位数。折算 FPS 为 1000 除以时延（毫秒）。

| 模型 | 包数 | NX-3000-D008-M (ms / FPS) | NX-5000-D016-M (ms / FPS) |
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

数字链接为逐包报告。详见 [测试环境和复测命令](./evaluator/README_cn.md)。

以下运行示例和历史测量仅作单独参考。精度数据沿用此前的评测结果，本轮仅测试性能。原 C++ 示例计入输入与输出内存同步。

## 支持的模型（Aura C1200）

| 模型 | 任务 | 输入尺寸 | C++ E2E FPS |
| --- | --- | --- | ---: |
| `yolov8n` | 目标检测 | 640×640 | 81.95 |
| `yolov8s` | 目标检测 | 640×640 | 65.27 |
| `yolov8m` | 目标检测 | 640×640 | 42.21 |
| `yolov8l` | 目标检测 | 640×640 | 30.73 |
| `yolov8x` | 目标检测 | 640×640 | 23.06 |
| `yolov8n-seg` | 实例分割 | 640×640 | 75.78 |
| `yolov8s-seg` | 实例分割 | 640×640 | 57.68 |
| `yolov8m-seg` | 实例分割 | 640×640 | 37.57 |
| `yolov8l-seg` | 实例分割 | 640×640 | 27.13 |
| `yolov8x-seg` | 实例分割 | 640×640 | 20.28 |
| `yolov8n-pose` | 姿态估计 | 640×640 | 84.17 |
| `yolov8s-pose` | 姿态估计 | 640×640 | 65.11 |
| `yolov8m-pose` | 姿态估计 | 640×640 | 42.19 |
| `yolov8l-pose` | 姿态估计 | 640×640 | 30.94 |
| `yolov8x-pose` | 姿态估计 | 640×640 | 22.99 |
| `yolov8n-cls` | 图像分类 | 224×224 | 392.08 |
| `yolov8s-cls` | 图像分类 | 224×224 | 336.80 |
| `yolov8m-cls` | 图像分类 | 224×224 | 210.28 |
| `yolov8l-cls` | 图像分类 | 224×224 | 140.08 |
| `yolov8x-cls` | 图像分类 | 224×224 | 107.17 |

`yolov8x-seg` 和 `yolov8{m,l,x}-pose` 的评测使用 `accuracy_level: 1`。选型时请对照[浮点与量化模型的掩码及姿态 mAP](./evaluator/README_cn.md)。

## 支持的模型（Kalos A1000）

| 模型 | 任务 | 输入尺寸 | C++ E2E FPS | Queue / Sync FPS |
| --- | --- | --- | ---: | ---: |
| `yolov8n` | 目标检测 | 640×640 | 27.60 | 64.07 / 48.13 |
| `yolov8s` | 目标检测 | 640×640 | 27.47 | 53.19 / 39.98 |
| `yolov8m` | 目标检测 | 640×640 | 19.24 | 32.95 / 25.11 |
| `yolov8l` | 目标检测 | 640×640 | 14.49 | 24.22 / 18.27 |
| `yolov8x` | 目标检测 | 640×640 | 11.61 | 18.23 / 13.56 |
| `yolov8n-seg` | 实例分割 | 640×640 | 27.05 | 56.29 / 42.77 |
| `yolov8s-seg` | 实例分割 | 640×640 | 23.69 | 46.41 / 35.15 |
| `yolov8m-seg` | 实例分割 | 640×640 | 17.71 | 28.66 / 22.09 |
| `yolov8l-seg` | 实例分割 | 640×640 | 12.76 | 21.59 / 15.89 |
| `yolov8x-seg` | 实例分割 | 640×640 | 10.34 | 16.05 / 11.65 |
| `yolov8n-pose` | 姿态估计 | 640×640 | 33.00 | 61.93 / 45.97 |
| `yolov8s-pose` | 姿态估计 | 640×640 | 27.63 | 50.91 / 38.49 |
| `yolov8m-pose` | 姿态估计 | 640×640 | 19.28 | 32.00 / 24.38 |
| `yolov8l-pose` | 姿态估计 | 640×640 | 15.23 | 24.10 / 17.58 |
| `yolov8x-pose` | 姿态估计 | 640×640 | 11.99 | 17.92 / 13.24 |
| `yolov8n-cls` | 图像分类 | 224×224 | 103.72 | 457.21 / 287.88 |
| `yolov8s-cls` | 图像分类 | 224×224 | 100.86 | 384.43 / 220.49 |
| `yolov8m-cls` | 图像分类 | 224×224 | 78.50 | 207.67 / 148.73 |
| `yolov8l-cls` | 图像分类 | 224×224 | 69.80 | 126.62 / 90.83 |
| `yolov8x-cls` | 图像分类 | 224×224 | 50.40 | 95.33 / 69.30 |

## 与 BST ReLU YOLOv8（BST ReLU 版）的对比（`yolov8n` 系列）

官方版使用 SiLU。BST 版重新训练了 ReLU 权重，输出头和解码路径也不同。此前在同一台 NX-5000-D016-M 上使用相同 C++ 程序测试 640×640 的 n 检测模型，含显式同步的平均耗时为 BST 2.510 ms（398.40 FPS）、官方版 8.496 ms（117.70 FPS）。该结果反映激活函数、权重、输出头和解码方式的综合影响。

## 目录结构

```text
.
├── conversion/                   # 20 份 NX-5000-D016-M + 20 份 NX-3000-D008-M 量化配置 YAML 与代表性 ONNX 资产
├── evaluator/                    # NX-5000-D016-M 与 NX-3000-D008-M 性能及 COCO/分类量化精度完整评测报告
├── model/                        # 20 个 NX-5000-D016-M（c1200/）+ 20 个 NX-3000-D008-M（a1000/）预编译五件套模型包
├── runtime/python/               # PyBSNN Python 推理（det / seg / pose / cls，自动识别 NX-5000-D016-M / NX-3000-D008-M）
├── runtime/cpp/                  # C++ libbsnnrt 源码、CMakeLists.txt、build.sh [c1200|a1000]、run_demo.sh
├── runtime/prebuild/             # 交叉编译完成的可执行文件（yolov8_official-c1200、yolov8_official-a1000）
└── test_data/                    # 输入图 bus.jpg 与板端验证结果图
```

## 快速开始

将完整仓库复制到目标板并保留目录结构和执行权限。NX-3000-D008-M 使用 `a1000`，NX-5000-D016-M 使用 `c1200`。板端需安装 libbsnnrt 0.13.0。Python 示例还需要与系统镜像匹配的 PyBSNN、NumPy 和 OpenCV。以下命令在板端仓库根目录分别执行，任选所需示例。

### Python

```bash
(cd runtime/python && python3 pybsnn_demo.py)
(cd runtime/python && python3 pybsnn_seg_demo.py)
(cd runtime/python && python3 pybsnn_pose_demo.py)
(cd runtime/python && python3 pybsnn_cls_demo.py)
```

### C++

使用随附的预编译程序即可跳过编译。启动脚本根据板卡选择模型。

```bash
(cd runtime/cpp && bash run_demo.sh)
```

### 可选的主机交叉编译

在目标板配套的 SDK 容器内，从仓库根目录选择对应平台的一条命令。

```bash
# NX-5000-D016-M
(cd runtime/cpp && source /opt/bstos/c1200-jammy-arm64-sdk/environment-setup-sdk && bash build.sh c1200)
# NX-3000-D008-M
(cd runtime/cpp && source /opt/bstos/a1000b-jammy-arm64-sdk/environment-setup-sdk && bash build.sh a1000)
```

将生成的 `runtime/prebuild/` 中对应平台的程序随仓库部署到板端，保留 `model/`、`test_data/` 和运行时依赖，再执行上面的 C++ 示例。

C++ 交叉编译与自定义参数详见 [`runtime/cpp/README_cn.md`](./runtime/cpp/README_cn.md)。

## 板端效果预览

| 目标检测 (`yolov8n`) | 实例分割 (`yolov8n-seg`) | 姿态估计 (`yolov8n-pose`) |
|---|---|---|
| ![det](./test_data/bus_det.jpg) | ![seg](./test_data/bus_seg.jpg) | ![pose](./test_data/bus_pose.jpg) |

## 评测说明

完整的 20 模型板端吞吐数据（`bsnn_sample_internal` & C++ `libbsnnrt`）与 100 张 COCO `val2017` 浮点 vs 量化精度对比见 [`evaluator/README_cn.md`](./evaluator/README_cn.md)。
