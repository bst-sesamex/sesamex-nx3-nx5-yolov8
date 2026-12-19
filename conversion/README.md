English | [简体中文](./README_cn.md)

# YOLOv8 (Official) Model Conversion (C1200 & A1000)

This directory contains quantization and compilation YAML configs for all 20 Official Ultralytics YOLOv8 (SiLU) variants on SesameX **NX-5000-D016-M** and **NX-3000-D008-M** (20 NX-5000-D016-M YAMLs + 20 NX-3000-D008-M YAMLs). Conversion follows three steps: export ONNX → prepare calibration data → quantize & compile with `bstnnx_run`.

## Published Models (20 Variants × 2 Platforms)

| Task | Variants | Input Format | Runtime Artifact |
|---|---|---|---|
| Detection | `yolov8n`, `yolov8s`, `yolov8m`, `yolov8l`, `yolov8x` | `1×3×640×640` RGB888P | NX-5000-D016-M / NX-3000-D008-M 5-file model package |
| Segmentation | `yolov8n-seg`, `yolov8s-seg`, `yolov8m-seg`, `yolov8l-seg`, `yolov8x-seg` | `1×3×640×640` RGB888P | NX-5000-D016-M / NX-3000-D008-M 5-file model package |
| Pose | `yolov8n-pose`, `yolov8s-pose`, `yolov8m-pose`, `yolov8l-pose`, `yolov8x-pose` | `1×3×640×640` RGB888P | NX-5000-D016-M / NX-3000-D008-M 5-file model package |
| Classification | `yolov8n-cls`, `yolov8s-cls`, `yolov8m-cls`, `yolov8l-cls`, `yolov8x-cls` | `1×3×224×224` RGB888P (on-board `pitch_w=256`) | NX-5000-D016-M / NX-3000-D008-M 5-file model package |

## Three-Step Conversion Workflow

### Step 1: Export ONNX

Upstream repository: ultralytics/ultralytics (AGPL-3.0) (https://github.com/ultralytics/ultralytics). Export with fused 3-stride raw heads (`with_postprocess=False`) for NX-5000-D016-M / NX-3000-D008-M INT8 deployment.

- **NX-3000-D008-M Classification Adaptation**: For `yolov8l-cls` (`2560 → 1536 + 1024`) and `yolov8x-cls` (`model.6 2560 → 1280 + 1280`, `model.8 3200 → 1280 + 1280 + 640`), mathematically equivalent grouped `1×1 Conv + Add` splits (`max_abs_diff <= 5.2e-8`) keep every `Concat + 1×1 Conv` within NX-3000-D008-M's `<= 1536` channel limit.

Four representative `n`-scale ONNX files are archived under `assets/`:
- `assets/yolov8n/yolov8n.onnx`
- `assets/yolov8n-seg/yolov8n-seg.onnx`
- `assets/yolov8n-pose/yolov8n-pose.onnx`
- `assets/yolov8n-cls/yolov8n-cls.onnx`

### Step 2: Prepare Calibration Data

Prepare at least 50 representative calibration images (e.g., COCO `val2017` subset) matching `Quant.inputs` in the YAML (BGR→RGB, `scale = 0.0039215686`).
- For `-cls` models, using a dedicated `224×224` center-cropped calibration set (without letterbox gray borders) is recommended to improve Top-1 agreement.

### Step 3: Quantize & Compile with `bstnnx_run`

Inside the `bsnn_tool_8.3.1` x86 Docker container:

```bash
cd conversion

# NX-5000-D016-M
bstnnx_run --config configs/c1200/yolov8n_c1200.yaml

# NX-3000-D008-M
bstnnx_run --config configs/a1000/yolov8n_a1000.yaml
```

> [!TIP]
> **PTQ tuning**　The default settings for `yolov8x-seg` and `yolov8{m,l,x}-pose` are `accuracy_level: 1` and `last_conv_activation_perchannel: false`. Options to evaluate include `last_conv_activation_perchannel: true`, `quantization_method: weight_perchannel_kl_easy_quant` or fine-tuning with ReLU. Compare [float and quantized mAP](../evaluator/README.md) on the same evaluation set.

## Config Files (20 C1200 + 20 A1000 YAMLs)

- **Detection**: `configs/c1200/yolov8{n,s,m,l,x}_c1200.yaml` / `configs/a1000/yolov8{n,s,m,l,x}_a1000.yaml`
- **Segmentation**: `configs/c1200/yolov8{n,s,m,l,x}-seg_c1200.yaml` / `configs/a1000/yolov8{n,s,m,l,x}-seg_a1000.yaml`
- **Pose**: `configs/c1200/yolov8{n,s,m,l,x}-pose_c1200.yaml` / `configs/a1000/yolov8{n,s,m,l,x}-pose_a1000.yaml`
- **Classification**: `configs/c1200/yolov8{n,s,m,l,x}-cls_c1200.yaml` / `configs/a1000/yolov8{n,s,m,l,x}-cls_a1000.yaml`

## Output Tensor Protocol

- **Detection (3 tensors)**: `[1, 144, 80, 80]`, `[1, 144, 40, 40]`, `[1, 144, 20, 20]` (`64` DFL reg + `80` class logits).
- **Segmentation (7 tensors)**: 3 detection heads (`144` ch) + 3 mask coefficient heads (`32` ch across strides 8/16/32) + 1 prototype tensor `[1, 32, 160, 160]` (`INT8`/`INT16`).
- **Pose (6 tensors)**: 3 box/person heads (`65` ch = `64` DFL + `1` person score) + 3 keypoint heads (`51` ch = `17 × 3`).
- **Classification (1 tensor)**: `[1, 1000]` ImageNet scores (`INT8`/`INT16`). Refer to `runtime/python/pybsnn_*_demo.py` for exact decoding.


### Before compiling

Paths below follow `model_path` relative to `conversion/`. Export any missing graphs as described here and verify the input and output layout. The precompiled packages do not require export. Prepare calibration data separately.

| Configuration | Float graph | ONNX source |
|---|---|---|
| [configs/a1000/yolov8l-cls_a1000.yaml](./configs/a1000/yolov8l-cls_a1000.yaml) | `./assets/yolov8l-cls/yolov8l-cls.onnx` | Export first |
| [configs/a1000/yolov8l-pose_a1000.yaml](./configs/a1000/yolov8l-pose_a1000.yaml) | `./assets/yolov8l-pose/yolov8l-pose.onnx` | Export first |
| [configs/a1000/yolov8l-seg_a1000.yaml](./configs/a1000/yolov8l-seg_a1000.yaml) | `./assets/yolov8l-seg/yolov8l-seg.onnx` | Export first |
| [configs/a1000/yolov8l_a1000.yaml](./configs/a1000/yolov8l_a1000.yaml) | `./assets/yolov8l/yolov8l.onnx` | Export first |
| [configs/a1000/yolov8m-cls_a1000.yaml](./configs/a1000/yolov8m-cls_a1000.yaml) | `./assets/yolov8m-cls/yolov8m-cls.onnx` | Export first |
| [configs/a1000/yolov8m-pose_a1000.yaml](./configs/a1000/yolov8m-pose_a1000.yaml) | `./assets/yolov8m-pose/yolov8m-pose.onnx` | Export first |
| [configs/a1000/yolov8m-seg_a1000.yaml](./configs/a1000/yolov8m-seg_a1000.yaml) | `./assets/yolov8m-seg/yolov8m-seg.onnx` | Export first |
| [configs/a1000/yolov8m_a1000.yaml](./configs/a1000/yolov8m_a1000.yaml) | `./assets/yolov8m/yolov8m.onnx` | Export first |
| [configs/a1000/yolov8n-cls_a1000.yaml](./configs/a1000/yolov8n-cls_a1000.yaml) | `./assets/yolov8n-cls/yolov8n-cls.onnx` | Included |
| [configs/a1000/yolov8n-pose_a1000.yaml](./configs/a1000/yolov8n-pose_a1000.yaml) | `./assets/yolov8n-pose/yolov8n-pose.onnx` | Included |
| [configs/a1000/yolov8n-seg_a1000.yaml](./configs/a1000/yolov8n-seg_a1000.yaml) | `./assets/yolov8n-seg/yolov8n-seg.onnx` | Included |
| [configs/a1000/yolov8n_a1000.yaml](./configs/a1000/yolov8n_a1000.yaml) | `./assets/yolov8n/yolov8n.onnx` | Included |
| [configs/a1000/yolov8s-cls_a1000.yaml](./configs/a1000/yolov8s-cls_a1000.yaml) | `./assets/yolov8s-cls/yolov8s-cls.onnx` | Export first |
| [configs/a1000/yolov8s-pose_a1000.yaml](./configs/a1000/yolov8s-pose_a1000.yaml) | `./assets/yolov8s-pose/yolov8s-pose.onnx` | Export first |
| [configs/a1000/yolov8s-seg_a1000.yaml](./configs/a1000/yolov8s-seg_a1000.yaml) | `./assets/yolov8s-seg/yolov8s-seg.onnx` | Export first |
| [configs/a1000/yolov8s_a1000.yaml](./configs/a1000/yolov8s_a1000.yaml) | `./assets/yolov8s/yolov8s.onnx` | Export first |
| [configs/a1000/yolov8x-cls_a1000.yaml](./configs/a1000/yolov8x-cls_a1000.yaml) | `./assets/yolov8x-cls/yolov8x-cls.onnx` | Export first |
| [configs/a1000/yolov8x-pose_a1000.yaml](./configs/a1000/yolov8x-pose_a1000.yaml) | `./assets/yolov8x-pose/yolov8x-pose.onnx` | Export first |
| [configs/a1000/yolov8x-seg_a1000.yaml](./configs/a1000/yolov8x-seg_a1000.yaml) | `./assets/yolov8x-seg/yolov8x-seg.onnx` | Export first |
| [configs/a1000/yolov8x_a1000.yaml](./configs/a1000/yolov8x_a1000.yaml) | `./assets/yolov8x/yolov8x.onnx` | Export first |
| [configs/c1200/yolov8l-cls_c1200.yaml](./configs/c1200/yolov8l-cls_c1200.yaml) | `./assets/yolov8l-cls/yolov8l-cls.onnx` | Export first |
| [configs/c1200/yolov8l-pose_c1200.yaml](./configs/c1200/yolov8l-pose_c1200.yaml) | `./assets/yolov8l-pose/yolov8l-pose.onnx` | Export first |
| [configs/c1200/yolov8l-seg_c1200.yaml](./configs/c1200/yolov8l-seg_c1200.yaml) | `./assets/yolov8l-seg/yolov8l-seg.onnx` | Export first |
| [configs/c1200/yolov8l_c1200.yaml](./configs/c1200/yolov8l_c1200.yaml) | `./assets/yolov8l/yolov8l.onnx` | Export first |
| [configs/c1200/yolov8m-cls_c1200.yaml](./configs/c1200/yolov8m-cls_c1200.yaml) | `./assets/yolov8m-cls/yolov8m-cls.onnx` | Export first |
| [configs/c1200/yolov8m-pose_c1200.yaml](./configs/c1200/yolov8m-pose_c1200.yaml) | `./assets/yolov8m-pose/yolov8m-pose.onnx` | Export first |
| [configs/c1200/yolov8m-seg_c1200.yaml](./configs/c1200/yolov8m-seg_c1200.yaml) | `./assets/yolov8m-seg/yolov8m-seg.onnx` | Export first |
| [configs/c1200/yolov8m_c1200.yaml](./configs/c1200/yolov8m_c1200.yaml) | `./assets/yolov8m/yolov8m.onnx` | Export first |
| [configs/c1200/yolov8n-cls_c1200.yaml](./configs/c1200/yolov8n-cls_c1200.yaml) | `./assets/yolov8n-cls/yolov8n-cls.onnx` | Included |
| [configs/c1200/yolov8n-pose_c1200.yaml](./configs/c1200/yolov8n-pose_c1200.yaml) | `./assets/yolov8n-pose/yolov8n-pose.onnx` | Included |
| [configs/c1200/yolov8n-seg_c1200.yaml](./configs/c1200/yolov8n-seg_c1200.yaml) | `./assets/yolov8n-seg/yolov8n-seg.onnx` | Included |
| [configs/c1200/yolov8n_c1200.yaml](./configs/c1200/yolov8n_c1200.yaml) | `./assets/yolov8n/yolov8n.onnx` | Included |
| [configs/c1200/yolov8s-cls_c1200.yaml](./configs/c1200/yolov8s-cls_c1200.yaml) | `./assets/yolov8s-cls/yolov8s-cls.onnx` | Export first |
| [configs/c1200/yolov8s-pose_c1200.yaml](./configs/c1200/yolov8s-pose_c1200.yaml) | `./assets/yolov8s-pose/yolov8s-pose.onnx` | Export first |
| [configs/c1200/yolov8s-seg_c1200.yaml](./configs/c1200/yolov8s-seg_c1200.yaml) | `./assets/yolov8s-seg/yolov8s-seg.onnx` | Export first |
| [configs/c1200/yolov8s_c1200.yaml](./configs/c1200/yolov8s_c1200.yaml) | `./assets/yolov8s/yolov8s.onnx` | Export first |
| [configs/c1200/yolov8x-cls_c1200.yaml](./configs/c1200/yolov8x-cls_c1200.yaml) | `./assets/yolov8x-cls/yolov8x-cls.onnx` | Export first |
| [configs/c1200/yolov8x-pose_c1200.yaml](./configs/c1200/yolov8x-pose_c1200.yaml) | `./assets/yolov8x-pose/yolov8x-pose.onnx` | Export first |
| [configs/c1200/yolov8x-seg_c1200.yaml](./configs/c1200/yolov8x-seg_c1200.yaml) | `./assets/yolov8x-seg/yolov8x-seg.onnx` | Export first |
| [configs/c1200/yolov8x_c1200.yaml](./configs/c1200/yolov8x_c1200.yaml) | `./assets/yolov8x/yolov8x.onnx` | Export first |
