# yolov8 · `yolov8m-pose-c1200`

NX-5 (C1200) · BSTNNX `8.3.1-de1720ad` · model `yolov8m-pose`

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
| Latency (median) | **20.353 ms** (rounds: 20.373, 20.328, 20.353 ms, 20 inferences per round) |
| Equivalent rate | **49.13 FPS** |
| Probe latency | 20.259 ms |
| NPU memory | 150.4 MiB (weights 25.5 MiB, internal 122.4 MiB, I/O 2.5 MiB) |
| Stability | 244 inferences in 5.02 s, 0 failures |
| Task accuracy | [Floating-point and quantized ONNX results](../../../evaluator/README.md) |
| Model UID | `0xe3055db2` |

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

Directory `model/c1200/yolov8m-pose-c1200/`

| File | Size (bytes) | SHA256 |
|---|---:|---|
| `weights.bin` | 26,772,864 | `396c758bad078608a3cf1197995967251889057653cad1594afdc99635e0597a` |
| `yolov8m-pose.ModelGraph.bin` | 1,408 | `309b91e059641444e677231ca2b79659559604b071f2e9d01d95595ce7cc4ff2` |
| `yolov8m-pose.ModelGraph.bin.txt` | 24,967 | `5c8082a85abfacfba671e3db6ae24a45229488800ad4a94b98056eb117f96052` |
| `yolov8m-pose.meta` | 7,184 | `1428898c7e6b65078e302087376effc6133c7f602b42a2c8cec16780f59ff3d4` |
| `yolov8m-pose.sdag.bin` | 116,992 | `c19cfc84221a66253dfa6e9747238e2b8f11c12eff016283ff6ac8af6213a237` |

## Reproduce

Run in the repository root on the target board.

```bash
sh tools/bench/build.sh
sh tools/benchmark.sh model/c1200/yolov8m-pose-c1200
```
