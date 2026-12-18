# yolov8 · `yolov8l-pose-c1200`

NX-5 (C1200) · BSTNNX `8.3.1-de1720ad` · model `yolov8l-pose`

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
| Latency (median) | **29.263 ms** (rounds: 29.263, 29.225, 29.264 ms, 20 inferences per round) |
| Equivalent rate | **34.17 FPS** |
| Probe latency | 29.195 ms |
| NPU memory | 213.2 MiB (weights 42.6 MiB, internal 168.1 MiB, I/O 2.5 MiB) |
| Stability | 170 inferences in 5.01 s, 0 failures |
| Task accuracy | [Floating-point and quantized ONNX results](../../../evaluator/README.md) |
| Model UID | `0x34f1c46f` |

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

Directory `model/c1200/yolov8l-pose-c1200/`

| File | Size (bytes) | SHA256 |
|---|---:|---|
| `weights.bin` | 44,713,984 | `ddcc8ff6f8b6826e88614abf1d62d4985de1a634300a2ee0abc8bb24cc2668b7` |
| `yolov8l-pose.ModelGraph.bin` | 1,744 | `af70b3993d767459578aee2c3f51de17850cd3e7261aa2dbf533efa943f66da0` |
| `yolov8l-pose.ModelGraph.bin.txt` | 30,869 | `413e92f2cc491b6f007cff2b57725504157d7450ac5135384810edf175324dfd` |
| `yolov8l-pose.meta` | 7,183 | `b6e228138d69d0e530e8c1676acac4c74e7360cc649c1aa112459f37c8d73458` |
| `yolov8l-pose.sdag.bin` | 145,408 | `24b4de65d64a252d5329ccf5b557b19f6d11191658bf775819a6c94ce567b766` |

## Reproduce

Run in the repository root on the target board.

```bash
sh tools/bench/build.sh
sh tools/benchmark.sh model/c1200/yolov8l-pose-c1200
```
