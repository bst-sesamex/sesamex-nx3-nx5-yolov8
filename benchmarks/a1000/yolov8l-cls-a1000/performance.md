# yolov8 · `yolov8l-cls-a1000`

NX-3 (A1000) · BSTNNX `8.3.1-de1720ad` · model `yolov8l-cls`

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
| Latency (median) | **10.186 ms** (rounds: 10.191, 10.186, 10.184 ms, 50 inferences per round) |
| Equivalent rate | **98.17 FPS** |
| Probe latency | 10.192 ms |
| NPU memory | 50.6 MiB (weights 36.0 MiB, internal 14.5 MiB, I/O 0.2 MiB) |
| Stability | 489 inferences in 5.01 s, 0 failures |
| Model UID | `0xc17fd718` |

Equivalent FPS uses the unrounded package latency. A split-model estimate sums the displayed per-package latencies once each, excluding inter-stage work and repeated calls. Stability counts use a separate wall-clock interval. This timing test does not validate output accuracy.

## Inputs and outputs

| Tensor | Shape in metadata order | Type | Layout |
|---|---|---|---|
| in 0 | 224 × 224 × 3 × 1 | UINT8 | WHD |
| out 0 | 1000 × 1 × 1 × 1 | INT16 | DWH |

## Package

Directory `model/a1000/yolov8l-cls-a1000/`

| File | Size (bytes) | SHA256 |
|---|---:|---|
| `weights.bin` | 37,741,952 | `7ffd826a74c3881eca346e18061ae2c83fa30abc54048d04f9d31a5dee739c42` |
| `yolov8l-cls.ModelGraph.bin` | 856 | `795892309d5d7c6372676e739dde0a7b6ffefc0e39569b8faad7f369beea22e9` |
| `yolov8l-cls.ModelGraph.bin.txt` | 15,108 | `985c6eca0cace6349450721e1a71d98bcede814e1885bdf2f36e7bfa3666102e` |
| `yolov8l-cls.meta` | 1,566 | `d6dc003856b24d17b96419e063b088ddeb9bc5a45f3ead700d0f9cbfee650a40` |
| `yolov8l-cls.sdag.bin` | 76,544 | `79acd7033e362be3bb92ef64042a6179d239a832d2c7772914e32070e04762d8` |

## Reproduce

Run in the repository root on the target board.

```bash
sh tools/bench/build.sh
sh tools/benchmark.sh model/a1000/yolov8l-cls-a1000
```
