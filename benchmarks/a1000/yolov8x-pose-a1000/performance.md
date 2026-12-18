# yolov8 · `yolov8x-pose-a1000`

NX-3 (A1000) · BSTNNX `8.3.1-de1720ad` · model `yolov8x-pose`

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
| Latency (median) | **72.377 ms** (rounds: 72.377, 72.374, 72.807 ms, 20 inferences per round) |
| Equivalent rate | **13.82 FPS** |
| Probe latency | 72.385 ms |
| NPU memory | 279.6 MiB (weights 66.5 MiB, internal 210.8 MiB, I/O 2.3 MiB) |
| Stability | 69 inferences in 5.02 s, 0 failures |
| Task accuracy | [Floating-point and quantized ONNX results](../../../evaluator/README.md) |
| Model UID | `0xd703abbd` |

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

Directory `model/a1000/yolov8x-pose-a1000/`

| File | Size (bytes) | SHA256 |
|---|---:|---|
| `weights.bin` | 69,766,912 | `5d78c10500c85389a1f772e565f906f6e30d01bdd27a40b8de8850522b1a6f10` |
| `yolov8x-pose.ModelGraph.bin` | 1,744 | `af70b3993d767459578aee2c3f51de17850cd3e7261aa2dbf533efa943f66da0` |
| `yolov8x-pose.ModelGraph.bin.txt` | 30,869 | `413e92f2cc491b6f007cff2b57725504157d7450ac5135384810edf175324dfd` |
| `yolov8x-pose.meta` | 7,187 | `3a07e64a78acb8ef6b60916f413852945c151ba95bdaf51e0e90d9964dbba7e4` |
| `yolov8x-pose.sdag.bin` | 145,152 | `3a2f84f15bdd9a15cf0a5437f8c5ba9aad2174a7732d4e32ddc8983175aad81c` |

## Reproduce

Run in the repository root on the target board.

```bash
sh tools/bench/build.sh
sh tools/benchmark.sh model/a1000/yolov8x-pose-a1000
```
