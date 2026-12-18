# yolov8 · `yolov8l-c1200`

NX-5 (C1200) · BSTNNX `8.3.1-de1720ad` · model `yolov8l`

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
| Latency (median) | **28.636 ms** (rounds: 28.653, 28.636, 28.633 ms, 20 inferences per round) |
| Equivalent rate | **34.92 FPS** |
| Probe latency | 28.611 ms |
| NPU memory | 210.4 MiB (weights 41.9 MiB, internal 165.8 MiB, I/O 2.7 MiB) |
| Stability | 174 inferences in 5.02 s, 0 failures |
| Model UID | `0x796931f1` |

Equivalent FPS uses the unrounded package latency. A split-model estimate sums the displayed per-package latencies once each, excluding inter-stage work and repeated calls. Stability counts use a separate wall-clock interval. This timing test does not validate output accuracy.

## Inputs and outputs

| Tensor | Shape in metadata order | Type | Layout |
|---|---|---|---|
| in 0 | 640 × 640 × 3 × 1 | UINT8 | WHD |
| out 0 | 144 × 80 × 80 × 1 | INT8 | DWH |
| out 1 | 144 × 40 × 40 × 1 | INT8 | DWH |
| out 2 | 144 × 20 × 20 × 1 | INT8 | DWH |

## Package

Directory `model/c1200/yolov8l-c1200/`

| File | Size (bytes) | SHA256 |
|---|---:|---|
| `weights.bin` | 43,900,288 | `ca833a3cf2c11e42e1915e3161bfb5a02f931ba6fedc498d72ec5e5453587414` |
| `yolov8l.ModelGraph.bin` | 1,636 | `60b11db9f0457fd5f9022ac6a36271520a6917fa1d609005dd2c04f66d56eefc` |
| `yolov8l.ModelGraph.bin.txt` | 29,097 | `9e7563677e7d212a3aa042bc342ac09ef79ee597ba8eca565261b27958b2790e` |
| `yolov8l.meta` | 8,628 | `fd2f414e4e4767f408919af94bdce2ffc9fd0b2d8c398ef0913fa383711c9fe6` |
| `yolov8l.sdag.bin` | 137,472 | `69fd46051ad62caa63ebd0dfce16b5e97e260381e3b734bade613c5c895e2816` |

## Reproduce

Run in the repository root on the target board.

```bash
sh tools/bench/build.sh
sh tools/benchmark.sh model/c1200/yolov8l-c1200
```
