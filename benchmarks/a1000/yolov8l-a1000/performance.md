# yolov8 · `yolov8l-a1000`

NX-3 (A1000) · BSTNNX `8.3.1-de1720ad` · model `yolov8l`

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
| Latency (median) | **53.115 ms** (rounds: 53.115, 53.110, 53.120 ms, 20 inferences per round) |
| Equivalent rate | **18.83 FPS** |
| Probe latency | 53.120 ms |
| NPU memory | 210.4 MiB (weights 41.9 MiB, internal 166.2 MiB, I/O 2.3 MiB) |
| Stability | 94 inferences in 5.02 s, 0 failures |
| Model UID | `0x23f9836f` |

Equivalent FPS uses the unrounded package latency. A split-model estimate sums the displayed per-package latencies once each, excluding inter-stage work and repeated calls. Stability counts use a separate wall-clock interval. This timing test does not validate output accuracy.

## Inputs and outputs

| Tensor | Shape in metadata order | Type | Layout |
|---|---|---|---|
| in 0 | 640 × 640 × 3 × 1 | UINT8 | WHD |
| out 0 | 144 × 80 × 80 × 1 | INT8 | DWH |
| out 1 | 144 × 40 × 40 × 1 | INT8 | DWH |
| out 2 | 144 × 20 × 20 × 1 | INT8 | DWH |

## Package

Directory `model/a1000/yolov8l-a1000/`

| File | Size (bytes) | SHA256 |
|---|---:|---|
| `weights.bin` | 43,900,288 | `bc1da3a5bdeaa8fe51acee47a8ebae6a2563ae22bc455451b7caf6d5d36f27ad` |
| `yolov8l.ModelGraph.bin` | 1,636 | `60b11db9f0457fd5f9022ac6a36271520a6917fa1d609005dd2c04f66d56eefc` |
| `yolov8l.ModelGraph.bin.txt` | 29,097 | `9e7563677e7d212a3aa042bc342ac09ef79ee597ba8eca565261b27958b2790e` |
| `yolov8l.meta` | 8,629 | `e33228f8c15ccc9f643c4b5e5d86b7d69ec2108f7d072c7c9cc25d13f2ba6008` |
| `yolov8l.sdag.bin` | 137,472 | `3cb70d74989e6cb4b6b402db4640e7850ebbec14dac76122204e2c63b65bb8b7` |

## Reproduce

Run in the repository root on the target board.

```bash
sh tools/bench/build.sh
sh tools/benchmark.sh model/a1000/yolov8l-a1000
```
