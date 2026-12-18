# yolov8 · `yolov8m-pose-a1000`

NX-3 (A1000) · BSTNNX `8.3.1-de1720ad` · model `yolov8m-pose`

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
| Latency (median) | **38.959 ms** (rounds: 39.205, 38.959, 38.951 ms, 20 inferences per round) |
| Equivalent rate | **25.67 FPS** |
| Probe latency | 39.309 ms |
| NPU memory | 132.0 MiB (weights 25.5 MiB, internal 104.1 MiB, I/O 2.3 MiB) |
| Stability | 128 inferences in 5.03 s, 0 failures |
| Task accuracy | [Floating-point and quantized ONNX results](../../../evaluator/README.md) |
| Model UID | `0xa6872f54` |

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

Directory `model/a1000/yolov8m-pose-a1000/`

| File | Size (bytes) | SHA256 |
|---|---:|---|
| `weights.bin` | 26,772,864 | `0aed16d431c3acb2202a8d7b2de056712cc2c597fa8aa5aa1c156d3fb6f39996` |
| `yolov8m-pose.ModelGraph.bin` | 1,408 | `309b91e059641444e677231ca2b79659559604b071f2e9d01d95595ce7cc4ff2` |
| `yolov8m-pose.ModelGraph.bin.txt` | 24,967 | `5c8082a85abfacfba671e3db6ae24a45229488800ad4a94b98056eb117f96052` |
| `yolov8m-pose.meta` | 7,186 | `3d726180042795af02be1302ecc3e8b44120cc8aa59647bafa2f52293598b2b6` |
| `yolov8m-pose.sdag.bin` | 116,992 | `ac4b59700885907cf19856551942eb7921a7312b8f1df5b18f33afea52b1fd23` |

## Reproduce

Run in the repository root on the target board.

```bash
sh tools/bench/build.sh
sh tools/benchmark.sh model/a1000/yolov8m-pose-a1000
```
