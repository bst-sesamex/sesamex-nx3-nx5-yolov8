# yolov8 · `yolov8x-seg-c1200`

NX-5 (C1200) · BSTNNX `8.3.1-de1720ad` · model `yolov8x-seg`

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
| Latency (median) | **45.028 ms** (rounds: 45.084, 45.028, 45.016 ms, 20 inferences per round) |
| Equivalent rate | **22.21 FPS** |
| Probe latency | 45.058 ms |
| NPU memory | 348.2 MiB (weights 68.8 MiB, internal 274.9 MiB, I/O 4.5 MiB) |
| Stability | 111 inferences in 5.04 s, 0 failures |
| Task accuracy | [Floating-point and quantized ONNX results](../../../evaluator/README.md) |
| Model UID | `0xef9a68a1` |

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

Directory `model/c1200/yolov8x-seg-c1200/`

| File | Size (bytes) | SHA256 |
|---|---:|---|
| `weights.bin` | 72,092,800 | `f1e6ecd00baff3f77a6f7c0eef6d292474696330e46f4a38985458bafdd9d175` |
| `yolov8x-seg.ModelGraph.bin` | 1,784 | `231440c56c6b9a0d2bf3753e82e1fa99c1e220648a972bd211efd591688d49db` |
| `yolov8x-seg.ModelGraph.bin.txt` | 31,604 | `ce7c9a2a523d1b15de4d76a2f43c38d0c0792b0b818776ff8803e54eacb03ee7` |
| `yolov8x-seg.meta` | 10,865 | `745a89f74914e2f11499f6d51fd7454007c85b7f76d1eb21e2967f60a9bfae4c` |
| `yolov8x-seg.sdag.bin` | 148,736 | `3141a0a512922c157201e3e8eb94b244d11f4b0e1d739b26bd11b7b9f414dfe2` |

## Reproduce

Run in the repository root on the target board.

```bash
sh tools/bench/build.sh
sh tools/benchmark.sh model/c1200/yolov8x-seg-c1200
```
