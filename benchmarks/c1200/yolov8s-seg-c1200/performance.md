# yolov8 · `yolov8s-seg-c1200`

NX-5 (C1200) · BSTNNX `8.3.1-de1720ad` · model `yolov8s-seg`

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
| Latency (median) | **13.364 ms** (rounds: 13.373, 13.364, 13.355 ms, 50 inferences per round) |
| Equivalent rate | **74.83 FPS** |
| Probe latency | 13.342 ms |
| NPU memory | 76.8 MiB (weights 11.3 MiB, internal 60.9 MiB, I/O 4.5 MiB) |
| Stability | 367 inferences in 5.00 s, 0 failures |
| Model UID | `0xfbc6d2bc` |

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

Directory `model/c1200/yolov8s-seg-c1200/`

| File | Size (bytes) | SHA256 |
|---|---:|---|
| `weights.bin` | 11,900,800 | `d67cbdc9f3d5a5e70cfa6ae6d6d5d6f483d006ae844c2f89e2369fab7c31afc1` |
| `yolov8s-seg.ModelGraph.bin` | 1,128 | `aaed777f952fad4068533722685fdd12b0b9c57e1354cedb0f7d1ae2fede4e27` |
| `yolov8s-seg.ModelGraph.bin.txt` | 19,801 | `5390857fec6a0022830c338f08eb388e71e700e8ead3d2e64caa2113cb7f409c` |
| `yolov8s-seg.meta` | 10,865 | `20f2345d4182f94284b40299f92a6ef38ad33ddbfd15b2a1949ab38d3375cf8f` |
| `yolov8s-seg.sdag.bin` | 91,904 | `893c882d89fa332150cec6d9186542eceb77eb9b3cc50ff64a8e0aeaecdb8143` |

## Reproduce

Run in the repository root on the target board.

```bash
sh tools/bench/build.sh
sh tools/benchmark.sh model/c1200/yolov8s-seg-c1200
```
