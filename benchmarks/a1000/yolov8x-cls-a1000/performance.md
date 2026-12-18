# yolov8 · `yolov8x-cls-a1000`

NX-3 (A1000) · BSTNNX `8.3.1-de1720ad` · model `yolov8x-cls`

## Test environment

| Item | Value |
|---|---|
| Board | Kalos · NX-3 (A1000) |
| System | BST OS `2.1.0_20261117-001338_371859`, kernel `5.10.59+2.0.0-rt52` |
| Runtime | libbsnnrt `0.13.0`, bstnpu `0.1.5`, firmware `master-v8.0.0`, auto engine |
| Tool | `tools/bench/bsnn_bench` (native C++17 build) |
| Method | Random input, batch 1. One untimed warm-up. Each of three rounds averages N synchronous `bsnn_run` + `bsnn_wait` calls. Report the median of the round means. Exclude input copies, explicit memory synchronization, CPU preprocessing and postprocessing. |
| Round length | A separate probe selects 50, 20, 8 or 3 calls per round at thresholds of 15, 80 and 300 ms. |
| Stability | Separate back-to-back run for at least 5 seconds after timing. |
| Date | 2026-12-18 |

## Results

| Item | Value |
|---|---|
| Timing status | Completed |
| Latency (median) | **13.235 ms** (rounds: 13.269, 13.235, 13.234 ms, 50 inferences per round) |
| Equivalent rate | **75.56 FPS** |
| Probe latency | 13.222 ms |
| NPU memory | 73.1 MiB (weights 55.1 MiB, internal 17.9 MiB, I/O 0.2 MiB) |
| Stability | 377 inferences in 5.01 s, 0 failures |
| Model UID | `0xbb1957da` |

Equivalent FPS uses the unrounded package latency. A split-model estimate sums the displayed per-package latencies once each, excluding inter-stage work and repeated calls. Stability counts use a separate wall-clock interval. This timing test does not validate output accuracy.

## Inputs and outputs

| Tensor | Shape in metadata order | Type | Layout |
|---|---|---|---|
| in 0 | 224 × 224 × 3 × 1 | UINT8 | WHD |
| out 0 | 1000 × 1 × 1 × 1 | INT16 | DWH |

## Package

Directory `model/a1000/yolov8x-cls-a1000/`

| File | Size (bytes) | SHA256 |
|---|---:|---|
| `weights.bin` | 57,739,392 | `853d14d66316d5a76f43517251e0a1c4aaf47bf92ff2145926be83aa7ac70b86` |
| `yolov8x-cls.ModelGraph.bin` | 860 | `9c9e27f122586a8b785bb669de31a7d0aae7ef617a21b55b2b329ea121877ed6` |
| `yolov8x-cls.ModelGraph.bin.txt` | 15,117 | `3360c443d32b294321238f4296cb85c4c47ab4eec23b14a818da43cb4850c93c` |
| `yolov8x-cls.meta` | 1,567 | `0f680c738cf2a494110a7b52a2441c95a6f556c1876a74d77512f2c7558d594d` |
| `yolov8x-cls.sdag.bin` | 76,544 | `c092c8e3aabcf3159480acaae8eebfd3190f32efc15ad6b6b225518a287d09a4` |

## Reproduce

Run in the repository root on the target board.

```bash
sh tools/bench/build.sh
sh tools/benchmark.sh model/a1000/yolov8x-cls-a1000
```
