# yolov8 · `yolov8n-pose-a1000`

NX-3 (A1000) · BSTNNX `8.3.1-de1720ad` · model `yolov8n-pose`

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
| Latency (median) | **20.396 ms** (rounds: 20.553, 20.396, 20.391 ms, 20 inferences per round) |
| Equivalent rate | **49.03 FPS** |
| Probe latency | 20.578 ms |
| NPU memory | 34.9 MiB (weights 3.3 MiB, internal 29.3 MiB, I/O 2.3 MiB) |
| Stability | 242 inferences in 5.02 s, 0 failures |
| Model UID | `0xf6403134` |

Equivalent FPS uses the unrounded package latency. A split-model estimate sums the displayed per-package latencies once each, excluding inter-stage work and repeated calls. Stability counts use a separate wall-clock interval. This timing test does not validate output accuracy.

## Inputs and outputs

| Tensor | Shape in metadata order | Type | Layout |
|---|---|---|---|
| in 0 | 640 × 640 × 3 × 1 | UINT8 | WHD |
| out 0 | 65 × 80 × 80 × 1 | INT8 | DWH |
| out 1 | 65 × 40 × 40 × 1 | INT8 | DWH |
| out 2 | 65 × 20 × 20 × 1 | INT8 | DWH |
| out 3 | 51 × 80 × 80 × 1 | INT8 | DWH |
| out 4 | 51 × 40 × 40 × 1 | INT8 | DWH |
| out 5 | 51 × 20 × 20 × 1 | INT8 | DWH |

## Package

Directory `model/a1000/yolov8n-pose-a1000/`

| File | Size (bytes) | SHA256 |
|---|---:|---|
| `weights.bin` | 3,422,336 | `9f9f836eeb371aa9e541cb4eb0ada0248e26ea34f028de108344301844dc280a` |
| `yolov8n-pose.ModelGraph.bin` | 1,088 | `1a4376a1f4dfcf65c7925d79caf609c65fb281eeb29832d8fce39fa889c765c8` |
| `yolov8n-pose.ModelGraph.bin.txt` | 19,067 | `63cf0b5d6a84801d4e0e3a53c94163957a336199e8a3e476051f1d525d374abc` |
| `yolov8n-pose.meta` | 7,121 | `e80f040f5d68eeee5845822da2021443aeba14eaf630af3bb374995b01f9223d` |
| `yolov8n-pose.sdag.bin` | 88,576 | `37c6658a869e7885cd3c7b4aff736746b6e19bf31056988ed3c14ee0efdd496f` |

## Reproduce

Run in the repository root on the target board.

```bash
sh tools/bench/build.sh
sh tools/benchmark.sh model/a1000/yolov8n-pose-a1000
```
