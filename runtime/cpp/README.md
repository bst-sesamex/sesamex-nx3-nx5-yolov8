English | [简体中文](./README_cn.md)

# YOLOv8 (Official) C++ Cross-Compilation & Deployment (C1200 & A1000)

Use the SDK container supplied for the target platform. Run platform examples separately, starting in a fresh shell at the repository root and loading only the target SDK environment.

## SDK Cross-Compilation

```bash
(cd runtime/cpp && source /opt/bstos/c1200-jammy-arm64-sdk/environment-setup-sdk && bash build.sh c1200)
(cd runtime/cpp && source /opt/bstos/a1000b-jammy-arm64-sdk/environment-setup-sdk && bash build.sh a1000)
```

Built AArch64 binaries are copied to `../prebuild/yolov8_official-c1200` and `../prebuild/yolov8_official-a1000` (linked against `libbsnnrt.so.0`).

> Always recompile when upgrading the board BSNN runtime so `usr/include/bsnn.h` matches `libbsnnrt.so`.

## On-Board Execution (Aura C1200 / Kalos A1000)

Enter `runtime/cpp`:

```bash
# Run all 4 default tasks (det / seg / pose / cls; auto-detects platform)
./run_demo.sh

# Or specify platform explicitly
./run_demo.sh c1200
./run_demo.sh a1000
```

Or invoke the binary directly for any compiled variant (e.g., `yolov8s`, `yolov8m-seg`):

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

## CLI Options

| Flag | Description |
|---|---|
| `-i <image>` | Input image path |
| `-m <model_dir>` | Model package directory (supports comma-separated multi-part paths) |
| `-t <task>` | Task mode: `det` / `seg` / `pose` / `cls` (default: `det`) |
| `-o <output>` | Output visualization image path (optional for `cls`) |
| `-w <warmup>` | Number of warmup iterations (default: `1`) |
| `-n <runs>` | Number of timed iterations (default: `1`) |
| `-q` | Quiet benchmark mode (print timing summary only) |
