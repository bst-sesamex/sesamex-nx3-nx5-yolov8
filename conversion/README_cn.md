[English](./README.md) | 简体中文

# YOLOv8 (Official) 模型转换（C1200 & A1000）

本目录记录 Ultralytics 官方 YOLOv8（SiLU 激活）20 个变体在 SesameX **NX-5000-D016-M** 与 **NX-3000-D008-M** 平台上的量化与编译配置（20 份 NX-5000-D016-M YAML + 20 份 NX-3000-D008-M YAML）。模型转换分三步：导出 ONNX → 准备校准数据 → `bstnnx_run` 量化编译。

## 已发布模型（20 个变体 × 双平台）

| 任务 | 模型变体 | 输入格式 | 运行格式 |
|---|---|---|---|
| 目标检测 | `yolov8n`, `yolov8s`, `yolov8m`, `yolov8l`, `yolov8x` | `1×3×640×640` RGB888P | NX-5000-D016-M / NX-3000-D008-M 五件套模型包 |
| 实例分割 | `yolov8n-seg`, `yolov8s-seg`, `yolov8m-seg`, `yolov8l-seg`, `yolov8x-seg` | `1×3×640×640` RGB888P | NX-5000-D016-M / NX-3000-D008-M 五件套模型包 |
| 姿态估计 | `yolov8n-pose`, `yolov8s-pose`, `yolov8m-pose`, `yolov8l-pose`, `yolov8x-pose` | `1×3×640×640` RGB888P | NX-5000-D016-M / NX-3000-D008-M 五件套模型包 |
| 图像分类 | `yolov8n-cls`, `yolov8s-cls`, `yolov8m-cls`, `yolov8l-cls`, `yolov8x-cls` | `1×3×224×224` RGB888P（板端 `pitch_w=256`） | NX-5000-D016-M / NX-3000-D008-M 五件套模型包 |

## 三步转换流程

### 第 1 步：导出 ONNX

上游实现：ultralytics/ultralytics (AGPL-3.0)（https://github.com/ultralytics/ultralytics）。导出时使用无后处理（`with_postprocess=False`）的 3 尺度融合输出头以适配 NX-5000-D016-M / NX-3000-D008-M NPU 量化部署。

- **NX-3000-D008-M 分类模型适配**：针对 `yolov8l-cls`（`2560 → 1536 + 1024`）与 `yolov8x-cls`（`model.6 2560 → 1280 + 1280`、`model.8 3200 → 1280 + 1280 + 640`），采用数学等价的分组 `1×1 Conv + Add` 拆分（`max_abs_diff <= 5.2e-8`），确保每个 `Concat + 1×1 Conv` 满足 NX-3000-D008-M `<= 1536` 通道上限。

仓库 `assets/` 已归档 4 个代表性 `n` 规模 ONNX：
- `assets/yolov8n/yolov8n.onnx`
- `assets/yolov8n-seg/yolov8n-seg.onnx`
- `assets/yolov8n-pose/yolov8n-pose.onnx`
- `assets/yolov8n-cls/yolov8n-cls.onnx`

### 第 2 步：准备校准数据

准备 50 张以上有代表性的校准图像（如 COCO `val2017` 子集），按 YAML 中 `Quant.inputs` 指定的路径和颜色/归一化参数放置（BGR→RGB，`scale = 0.0039215686`）。
- 对于 `-cls` 分类模型，建议使用无灰边的 `224×224` 中心裁剪图像作为校准集，以进一步提升 Top-1 一致率。

### 第 3 步：`bstnnx_run` 量化编译

在 `bsnn_tool_8.3.1`（x86 Docker）环境中执行，例如编译 `yolov8n`：

```bash
cd conversion

# NX-5000-D016-M
bstnnx_run --config configs/c1200/yolov8n_c1200.yaml

# NX-3000-D008-M
bstnnx_run --config configs/a1000/yolov8n_a1000.yaml
```

> [!TIP]
> **PTQ 调优**　`yolov8x-seg` 和 `yolov8{m,l,x}-pose` 默认使用 `accuracy_level: 1` 和 `last_conv_activation_perchannel: false`。可分别尝试 `last_conv_activation_perchannel: true`、`quantization_method: weight_perchannel_kl_easy_quant` 或采用 ReLU 后微调。使用相同的评测集对比[量化前后的 mAP](../evaluator/README_cn.md)。

## 配置文件列表（20 份 C1200 + 20 份 A1000）

- **目标检测**：`configs/c1200/yolov8{n,s,m,l,x}_c1200.yaml` / `configs/a1000/yolov8{n,s,m,l,x}_a1000.yaml`
- **实例分割**：`configs/c1200/yolov8{n,s,m,l,x}-seg_c1200.yaml` / `configs/a1000/yolov8{n,s,m,l,x}-seg_a1000.yaml`
- **姿态估计**：`configs/c1200/yolov8{n,s,m,l,x}-pose_c1200.yaml` / `configs/a1000/yolov8{n,s,m,l,x}-pose_a1000.yaml`
- **图像分类**：`configs/c1200/yolov8{n,s,m,l,x}-cls_c1200.yaml` / `configs/a1000/yolov8{n,s,m,l,x}-cls_a1000.yaml`

## 输出协议

- **目标检测（3 张量）**：`[1, 144, 80, 80]`、`[1, 144, 40, 40]`、`[1, 144, 20, 20]`（`64` DFL reg + `80` cls）。
- **实例分割（7 张量）**：3 个检测输出（`144` 通道）+ 3 个 mask 系数输出（`32` 通道，stride 8/16/32）+ 1 个原型特征图 `[1, 32, 160, 160]`（`INT8`/`INT16`）。
- **姿态估计（6 张量）**：3 个检测输出（`65` 通道 = `64` DFL + `1` person cls）+ 3 个关键点输出（`51` 通道 = `17 × 3`）。
- **图像分类（1 张量）**：`[1, 1000]` ImageNet 分类概率/logits（`INT8`/`INT16`），具体解析见 `runtime/python/pybsnn_*_demo.py`。


### 编译前检查

下表按 `conversion/` 下的 `model_path` 列出浮点图。未随附的图需按本页导出步骤准备并核对输入输出，使用预编译模型包无需导出。校准数据另行准备。

| 配置 | 浮点图 | ONNX 来源 |
|---|---|---|
| [configs/a1000/yolov8l-cls_a1000.yaml](./configs/a1000/yolov8l-cls_a1000.yaml) | `./assets/yolov8l-cls/yolov8l-cls.onnx` | 需先导出 |
| [configs/a1000/yolov8l-pose_a1000.yaml](./configs/a1000/yolov8l-pose_a1000.yaml) | `./assets/yolov8l-pose/yolov8l-pose.onnx` | 需先导出 |
| [configs/a1000/yolov8l-seg_a1000.yaml](./configs/a1000/yolov8l-seg_a1000.yaml) | `./assets/yolov8l-seg/yolov8l-seg.onnx` | 需先导出 |
| [configs/a1000/yolov8l_a1000.yaml](./configs/a1000/yolov8l_a1000.yaml) | `./assets/yolov8l/yolov8l.onnx` | 需先导出 |
| [configs/a1000/yolov8m-cls_a1000.yaml](./configs/a1000/yolov8m-cls_a1000.yaml) | `./assets/yolov8m-cls/yolov8m-cls.onnx` | 需先导出 |
| [configs/a1000/yolov8m-pose_a1000.yaml](./configs/a1000/yolov8m-pose_a1000.yaml) | `./assets/yolov8m-pose/yolov8m-pose.onnx` | 需先导出 |
| [configs/a1000/yolov8m-seg_a1000.yaml](./configs/a1000/yolov8m-seg_a1000.yaml) | `./assets/yolov8m-seg/yolov8m-seg.onnx` | 需先导出 |
| [configs/a1000/yolov8m_a1000.yaml](./configs/a1000/yolov8m_a1000.yaml) | `./assets/yolov8m/yolov8m.onnx` | 需先导出 |
| [configs/a1000/yolov8n-cls_a1000.yaml](./configs/a1000/yolov8n-cls_a1000.yaml) | `./assets/yolov8n-cls/yolov8n-cls.onnx` | 随附 |
| [configs/a1000/yolov8n-pose_a1000.yaml](./configs/a1000/yolov8n-pose_a1000.yaml) | `./assets/yolov8n-pose/yolov8n-pose.onnx` | 随附 |
| [configs/a1000/yolov8n-seg_a1000.yaml](./configs/a1000/yolov8n-seg_a1000.yaml) | `./assets/yolov8n-seg/yolov8n-seg.onnx` | 随附 |
| [configs/a1000/yolov8n_a1000.yaml](./configs/a1000/yolov8n_a1000.yaml) | `./assets/yolov8n/yolov8n.onnx` | 随附 |
| [configs/a1000/yolov8s-cls_a1000.yaml](./configs/a1000/yolov8s-cls_a1000.yaml) | `./assets/yolov8s-cls/yolov8s-cls.onnx` | 需先导出 |
| [configs/a1000/yolov8s-pose_a1000.yaml](./configs/a1000/yolov8s-pose_a1000.yaml) | `./assets/yolov8s-pose/yolov8s-pose.onnx` | 需先导出 |
| [configs/a1000/yolov8s-seg_a1000.yaml](./configs/a1000/yolov8s-seg_a1000.yaml) | `./assets/yolov8s-seg/yolov8s-seg.onnx` | 需先导出 |
| [configs/a1000/yolov8s_a1000.yaml](./configs/a1000/yolov8s_a1000.yaml) | `./assets/yolov8s/yolov8s.onnx` | 需先导出 |
| [configs/a1000/yolov8x-cls_a1000.yaml](./configs/a1000/yolov8x-cls_a1000.yaml) | `./assets/yolov8x-cls/yolov8x-cls.onnx` | 需先导出 |
| [configs/a1000/yolov8x-pose_a1000.yaml](./configs/a1000/yolov8x-pose_a1000.yaml) | `./assets/yolov8x-pose/yolov8x-pose.onnx` | 需先导出 |
| [configs/a1000/yolov8x-seg_a1000.yaml](./configs/a1000/yolov8x-seg_a1000.yaml) | `./assets/yolov8x-seg/yolov8x-seg.onnx` | 需先导出 |
| [configs/a1000/yolov8x_a1000.yaml](./configs/a1000/yolov8x_a1000.yaml) | `./assets/yolov8x/yolov8x.onnx` | 需先导出 |
| [configs/c1200/yolov8l-cls_c1200.yaml](./configs/c1200/yolov8l-cls_c1200.yaml) | `./assets/yolov8l-cls/yolov8l-cls.onnx` | 需先导出 |
| [configs/c1200/yolov8l-pose_c1200.yaml](./configs/c1200/yolov8l-pose_c1200.yaml) | `./assets/yolov8l-pose/yolov8l-pose.onnx` | 需先导出 |
| [configs/c1200/yolov8l-seg_c1200.yaml](./configs/c1200/yolov8l-seg_c1200.yaml) | `./assets/yolov8l-seg/yolov8l-seg.onnx` | 需先导出 |
| [configs/c1200/yolov8l_c1200.yaml](./configs/c1200/yolov8l_c1200.yaml) | `./assets/yolov8l/yolov8l.onnx` | 需先导出 |
| [configs/c1200/yolov8m-cls_c1200.yaml](./configs/c1200/yolov8m-cls_c1200.yaml) | `./assets/yolov8m-cls/yolov8m-cls.onnx` | 需先导出 |
| [configs/c1200/yolov8m-pose_c1200.yaml](./configs/c1200/yolov8m-pose_c1200.yaml) | `./assets/yolov8m-pose/yolov8m-pose.onnx` | 需先导出 |
| [configs/c1200/yolov8m-seg_c1200.yaml](./configs/c1200/yolov8m-seg_c1200.yaml) | `./assets/yolov8m-seg/yolov8m-seg.onnx` | 需先导出 |
| [configs/c1200/yolov8m_c1200.yaml](./configs/c1200/yolov8m_c1200.yaml) | `./assets/yolov8m/yolov8m.onnx` | 需先导出 |
| [configs/c1200/yolov8n-cls_c1200.yaml](./configs/c1200/yolov8n-cls_c1200.yaml) | `./assets/yolov8n-cls/yolov8n-cls.onnx` | 随附 |
| [configs/c1200/yolov8n-pose_c1200.yaml](./configs/c1200/yolov8n-pose_c1200.yaml) | `./assets/yolov8n-pose/yolov8n-pose.onnx` | 随附 |
| [configs/c1200/yolov8n-seg_c1200.yaml](./configs/c1200/yolov8n-seg_c1200.yaml) | `./assets/yolov8n-seg/yolov8n-seg.onnx` | 随附 |
| [configs/c1200/yolov8n_c1200.yaml](./configs/c1200/yolov8n_c1200.yaml) | `./assets/yolov8n/yolov8n.onnx` | 随附 |
| [configs/c1200/yolov8s-cls_c1200.yaml](./configs/c1200/yolov8s-cls_c1200.yaml) | `./assets/yolov8s-cls/yolov8s-cls.onnx` | 需先导出 |
| [configs/c1200/yolov8s-pose_c1200.yaml](./configs/c1200/yolov8s-pose_c1200.yaml) | `./assets/yolov8s-pose/yolov8s-pose.onnx` | 需先导出 |
| [configs/c1200/yolov8s-seg_c1200.yaml](./configs/c1200/yolov8s-seg_c1200.yaml) | `./assets/yolov8s-seg/yolov8s-seg.onnx` | 需先导出 |
| [configs/c1200/yolov8s_c1200.yaml](./configs/c1200/yolov8s_c1200.yaml) | `./assets/yolov8s/yolov8s.onnx` | 需先导出 |
| [configs/c1200/yolov8x-cls_c1200.yaml](./configs/c1200/yolov8x-cls_c1200.yaml) | `./assets/yolov8x-cls/yolov8x-cls.onnx` | 需先导出 |
| [configs/c1200/yolov8x-pose_c1200.yaml](./configs/c1200/yolov8x-pose_c1200.yaml) | `./assets/yolov8x-pose/yolov8x-pose.onnx` | 需先导出 |
| [configs/c1200/yolov8x-seg_c1200.yaml](./configs/c1200/yolov8x-seg_c1200.yaml) | `./assets/yolov8x-seg/yolov8x-seg.onnx` | 需先导出 |
| [configs/c1200/yolov8x_c1200.yaml](./configs/c1200/yolov8x_c1200.yaml) | `./assets/yolov8x/yolov8x.onnx` | 需先导出 |
