# yolov8 · `yolov8x-seg-a1000`

NX-3 (A1000) · BSTNNX `8.3.1-de1720ad` · model `yolov8x-seg`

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
| Latency (median) | **82.634 ms** (rounds: 83.045, 82.621, 82.634 ms, 8 inferences per round) |
| Equivalent rate | **12.10 FPS** |
| Probe latency | 83.216 ms |
| NPU memory | 302.2 MiB (weights 68.8 MiB, internal 229.3 MiB, I/O 4.1 MiB) |
| Stability | 61 inferences in 5.07 s, 0 failures |
| Task accuracy | [Floating-point and quantized ONNX results](../../../evaluator/README.md) |
| Model UID | `0x909e8664` |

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

Directory `model/a1000/yolov8x-seg-a1000/`

| File | Size (bytes) | SHA256 |
|---|---:|---|
| `weights.bin` | 72,092,800 | `6a584c1f327795419150d476bc13657087852126a49e09f613287e2264a1614e` |
| `yolov8x-seg.ModelGraph.bin` | 1,784 | `231440c56c6b9a0d2bf3753e82e1fa99c1e220648a972bd211efd591688d49db` |
| `yolov8x-seg.ModelGraph.bin.txt` | 31,604 | `ce7c9a2a523d1b15de4d76a2f43c38d0c0792b0b818776ff8803e54eacb03ee7` |
| `yolov8x-seg.meta` | 10,867 | `11e363a7c9a4ab179d5273f505541924d21b3dd0b9dc823347d2385f0b291304` |
| `yolov8x-seg.sdag.bin` | 148,736 | `63ca8bddf249c006c146dcaa95e99c3534a0cebf9a578255854abdc76b1c8529` |

## Reproduce

Run in the repository root on the target board.

```bash
sh tools/bench/build.sh
sh tools/benchmark.sh model/a1000/yolov8x-seg-a1000
```
