[English](./README.md) | 简体中文

# YOLOv8 (Official) C++ 交叉编译与板端部署（C1200 & A1000）

主机编译请使用目标平台配套的 SDK 容器。以下各平台示例独立执行。在新终端中从仓库根目录开始，按目标平台加载一个 SDK 环境。

## SDK 交叉编译

```bash
(cd runtime/cpp && source /opt/bstos/c1200-jammy-arm64-sdk/environment-setup-sdk && bash build.sh c1200)
(cd runtime/cpp && source /opt/bstos/a1000b-jammy-arm64-sdk/environment-setup-sdk && bash build.sh a1000)
```

编译产物默认输出至 `../prebuild/yolov8_official-c1200` 与 `../prebuild/yolov8_official-a1000`（AArch64 ELF，动态链接板端 `libbsnnrt.so.0`）。

> 切换板端 runtime 版本后必须重新编译，确保头文件（`usr/include/bsnn.h`）与板端 `libbsnnrt.so` 版本一致。

## 板端运行（Aura C1200 / Kalos A1000）

在 NX-5000-D016-M 或 NX-3000-D008-M 板端进入 `runtime/cpp` 目录：

```bash
# 运行 det / seg / pose / cls 四个默认任务（自动识别平台）
./run_demo.sh

# 或显式指定平台
./run_demo.sh c1200
./run_demo.sh a1000
```

也可直接调用二进制指定任意已编译变体（例如 `yolov8s` 或 `yolov8m-seg`）：

```bash
# NX-5000-D016-M
../prebuild/yolov8_official-c1200 \
  -i ../../test_data/bus.jpg \
  -m ../../model/c1200/yolov8s-c1200 \
  -t det -w 3 -n 10 \
  -o ./output/bus_yolov8s_c1200.jpg

# NX-3000-D008-M
../prebuild/yolov8_official-a1000 \
  -i ../../test_data/bus.jpg \
  -m ../../model/a1000/yolov8s-a1000 \
  -t det -w 3 -n 10 \
  -o ./output/bus_yolov8s_a1000.jpg
```

## 命令行参数

| 参数 | 说明 |
|---|---|
| `-i <image>` | 输入图像路径 |
| `-m <model_dir>` | 模型目录路径（包含 `.meta` 等五件套），支持逗号分隔多段路径 |
| `-t <task>` | 任务类型：`det` / `seg` / `pose` / `cls`（默认 `det`） |
| `-o <output>` | 可视化结果图保存路径（`cls` 可省略） |
| `-w <warmup>` | 预热迭代次数（默认 `1`） |
| `-n <runs>` | 计时迭代次数（默认 `1`） |
| `-q` | 静默模式（仅输出耗时统计，不打印逐目标详情） |
