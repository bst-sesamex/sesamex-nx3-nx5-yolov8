# yolov8 · `yolov8l-seg-c1200`

NX-5 (C1200) · BSTNNX `8.3.1-de1720ad` · model `yolov8l-seg`

## Test environment

| Item | Value |
|---|---|
| Board | Aura · NX-5 (C1200) |
| System | BST OS `V2.1.1_20261210-224245_391612`, kernel `6.1.64-rt17` |
| Runtime | libbsnnrt `0.13.0`, bstnpu `0.2.3`, firmware `master-v8.0.0`, auto engine |
| Tool | `tools/bench/bsnn_bench` (native C++17 build) |
| Method | Random input, batch 1. One untimed warm-up. Each of three rounds averages N synchronous `bsnn_run` + `bsnn_wait` calls. Report the median of the round means. Exclude input copies, explicit memory synchronization, CPU preprocessing and postprocessing. |
| Round length | A separate probe selects 50, 20, 8 or 3 calls per round at thresholds of 15, 80 and 300 ms. |
| Stability | Separate back-to-back run for at least 5 seconds after timing. |
| Date | 2026-12-18 |

## Results

| Item | Value |
|---|---|
| Timing status | Completed |
| Latency (median) | **32.524 ms** (rounds: 32.548, 32.524, 32.521 ms, 20 inferences per round) |
| Equivalent rate | **30.75 FPS** |
| Probe latency | 32.459 ms |
| NPU memory | 231.1 MiB (weights 44.1 MiB, internal 182.5 MiB, I/O 4.5 MiB) |
| Stability | 153 inferences in 5.02 s, 0 failures |
| Model UID | `0x79a8078d` |

Equivalent FPS uses the unrounded package latency. A split-model estimate sums the displayed per-package latencies once each, excluding inter-stage work and repeated calls. Stability counts use a separate wall-clock interval. This timing test does not validate output accuracy.

## Inputs and outputs

| Tensor | Shape in metadata order | Type | Layout |
|---|---|---|---|
| in 0 | 640 × 640 × 3 × 1 | UINT8 | WHD |
| out 0 | 144 × 80 × 80 × 1 | INT8 | DWH |
| out 1 | 144 × 40 × 40 × 1 | INT8 | DWH |
| out 2 | 144 × 20 × 20 × 1 | INT8 | DWH |
| out 3 | 32 × 80 × 80 × 1 | INT8 | DWH |
| out 4 | 32 × 40 × 40 × 1 | INT8 | DWH |
| out 5 | 32 × 20 × 20 × 1 | INT8 | DWH |
| out 6 | 32 × 160 × 160 × 1 | INT16 | DWH |

## Package

Directory `model/c1200/yolov8l-seg-c1200/`

| File | Size (bytes) | SHA256 |
|---|---:|---|
| `weights.bin` | 46,214,528 | `8d2afa958e73cb7b8cc78b83b6ed6803fd684b2e824625c67b5454aa57a76f3e` |
| `yolov8l-seg.ModelGraph.bin` | 1,784 | `231440c56c6b9a0d2bf3753e82e1fa99c1e220648a972bd211efd591688d49db` |
| `yolov8l-seg.ModelGraph.bin.txt` | 31,604 | `ce7c9a2a523d1b15de4d76a2f43c38d0c0792b0b818776ff8803e54eacb03ee7` |
| `yolov8l-seg.meta` | 10,865 | `c309a39433aadc839ada9d18f242bb5c5e10b49f8a9bcf350cca36d215e7549c` |
| `yolov8l-seg.sdag.bin` | 148,992 | `0dc8b4bb54e10e704a3797e0c91b5597cbbf5fc6e33b2aba221d5b04456f9a6e` |

## Reproduce

Run in the repository root on the target board.

```bash
sh tools/bench/build.sh
sh tools/benchmark.sh model/c1200/yolov8l-seg-c1200
```
