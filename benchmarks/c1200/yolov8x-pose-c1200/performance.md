# yolov8 · `yolov8x-pose-c1200`

NX-5 (C1200) · BSTNNX `8.3.1-de1720ad` · model `yolov8x-pose`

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
| Latency (median) | **40.417 ms** (rounds: 40.417, 40.436, 40.415 ms, 20 inferences per round) |
| Equivalent rate | **24.74 FPS** |
| Probe latency | 40.566 ms |
| NPU memory | 321.8 MiB (weights 66.5 MiB, internal 252.8 MiB, I/O 2.5 MiB) |
| Stability | 123 inferences in 5.00 s, 0 failures |
| Task accuracy | [Floating-point and quantized ONNX results](../../../evaluator/README.md) |
| Model UID | `0x03357535` |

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

Directory `model/c1200/yolov8x-pose-c1200/`

| File | Size (bytes) | SHA256 |
|---|---:|---|
| `weights.bin` | 69,766,912 | `2067f8f4fe380c8320c30dd0cb560c661c81c98acf7efc78d83296431a87cee1` |
| `yolov8x-pose.ModelGraph.bin` | 1,744 | `af70b3993d767459578aee2c3f51de17850cd3e7261aa2dbf533efa943f66da0` |
| `yolov8x-pose.ModelGraph.bin.txt` | 30,869 | `413e92f2cc491b6f007cff2b57725504157d7450ac5135384810edf175324dfd` |
| `yolov8x-pose.meta` | 7,183 | `a31cd16cdffd8fe45a7fb92846e3efeba0b76333c82aaf7937bc7ff5c6baaec5` |
| `yolov8x-pose.sdag.bin` | 145,152 | `9ded5d3d0ff73d65cd5ef53036c1755eb8d94f1d9fe79e23a7a6e4433ca6a293` |

## Reproduce

Run in the repository root on the target board.

```bash
sh tools/bench/build.sh
sh tools/benchmark.sh model/c1200/yolov8x-pose-c1200
```
