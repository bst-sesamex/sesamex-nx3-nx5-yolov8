# yolov8 · `yolov8x-c1200`

NX-5 (C1200) · BSTNNX `8.3.1-de1720ad` · model `yolov8x`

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
| Latency (median) | **39.560 ms** (rounds: 39.576, 39.560, 39.549 ms, 20 inferences per round) |
| Equivalent rate | **25.28 FPS** |
| Probe latency | 39.721 ms |
| NPU memory | 316.4 MiB (weights 65.3 MiB, internal 248.3 MiB, I/O 2.7 MiB) |
| Stability | 126 inferences in 5.02 s, 0 failures |
| Model UID | `0x13b203bd` |

Equivalent FPS uses the unrounded package latency. A split-model estimate sums the displayed per-package latencies once each, excluding inter-stage work and repeated calls. Stability counts use a separate wall-clock interval. This timing test does not validate output accuracy.

## Inputs and outputs

| Tensor | Shape in metadata order | Type | Layout |
|---|---|---|---|
| in 0 | 640 × 640 × 3 × 1 | UINT8 | WHD |
| out 0 | 144 × 80 × 80 × 1 | INT8 | DWH |
| out 1 | 144 × 40 × 40 × 1 | INT8 | DWH |
| out 2 | 144 × 20 × 20 × 1 | INT8 | DWH |

## Package

Directory `model/c1200/yolov8x-c1200/`

| File | Size (bytes) | SHA256 |
|---|---:|---|
| `weights.bin` | 68,484,736 | `946bb67f0fb28f79dd2536e17214a4b9c23b2514406497f53b7804b776294ee4` |
| `yolov8x.ModelGraph.bin` | 1,636 | `60b11db9f0457fd5f9022ac6a36271520a6917fa1d609005dd2c04f66d56eefc` |
| `yolov8x.ModelGraph.bin.txt` | 29,097 | `9e7563677e7d212a3aa042bc342ac09ef79ee597ba8eca565261b27958b2790e` |
| `yolov8x.meta` | 8,627 | `b30cef3f2be7d71a91dae1003b7e6e59788b17e5ddb94156e965f17aabc6af58` |
| `yolov8x.sdag.bin` | 137,216 | `c8d9381da993098d5f9bd259ed9d0f965b40c7fb01058f14d1317580604802a7` |

## Reproduce

Run in the repository root on the target board.

```bash
sh tools/bench/build.sh
sh tools/benchmark.sh model/c1200/yolov8x-c1200
```
