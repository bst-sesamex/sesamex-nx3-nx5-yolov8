# yolov8 · `yolov8l-pose-a1000`

NX-3 (A1000) · BSTNNX `8.3.1-de1720ad` · model `yolov8l-pose`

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
| Latency (median) | **54.336 ms** (rounds: 54.337, 54.334, 54.336 ms, 20 inferences per round) |
| Equivalent rate | **18.40 FPS** |
| Probe latency | 54.453 ms |
| NPU memory | 213.2 MiB (weights 42.6 MiB, internal 168.3 MiB, I/O 2.3 MiB) |
| Stability | 92 inferences in 5.03 s, 0 failures |
| Task accuracy | [Floating-point and quantized ONNX results](../../../evaluator/README.md) |
| Model UID | `0x6ba7fad5` |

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

Directory `model/a1000/yolov8l-pose-a1000/`

| File | Size (bytes) | SHA256 |
|---|---:|---|
| `weights.bin` | 44,713,984 | `d5452cc9fe0cd1ab96b43922ef8d0661227bbce9fad7ee6cc8aeabc6c3abeb5e` |
| `yolov8l-pose.ModelGraph.bin` | 1,744 | `af70b3993d767459578aee2c3f51de17850cd3e7261aa2dbf533efa943f66da0` |
| `yolov8l-pose.ModelGraph.bin.txt` | 30,869 | `413e92f2cc491b6f007cff2b57725504157d7450ac5135384810edf175324dfd` |
| `yolov8l-pose.meta` | 7,186 | `d219b753184cfc604732f728210d96827f6ec80aa48356cfb53e529384ddb5b2` |
| `yolov8l-pose.sdag.bin` | 145,408 | `4e669cd5c04584e6c70574a42b622556a54fd6daa5ba3677274577d4677b7360` |

## Reproduce

Run in the repository root on the target board.

```bash
sh tools/bench/build.sh
sh tools/benchmark.sh model/a1000/yolov8l-pose-a1000
```
