# yolov8 · `yolov8x-cls-c1200`

NX-5 (C1200) · BSTNNX `8.3.1-de1720ad` · model `yolov8x-cls`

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
| Latency (median) | **8.432 ms** (rounds: 8.432, 8.435, 8.425 ms, 50 inferences per round) |
| Equivalent rate | **118.59 FPS** |
| Probe latency | 8.411 ms |
| NPU memory | 77.1 MiB (weights 55.0 MiB, internal 21.9 MiB, I/O 0.2 MiB) |
| Stability | 592 inferences in 5.01 s, 0 failures |
| Model UID | `0xf6e26c1c` |

Equivalent FPS uses the unrounded package latency. A split-model estimate sums the displayed per-package latencies once each, excluding inter-stage work and repeated calls. Stability counts use a separate wall-clock interval. This timing test does not validate output accuracy.

## Inputs and outputs

| Tensor | Shape in metadata order | Type | Layout |
|---|---|---|---|
| in 0 | 224 × 224 × 3 × 1 | UINT8 | WHD |
| out 0 | 1000 × 1 × 1 × 1 | INT16 | DWH |

## Package

Directory `model/c1200/yolov8x-cls-c1200/`

| File | Size (bytes) | SHA256 |
|---|---:|---|
| `weights.bin` | 57,706,304 | `9fb14ce6f4560013fd9788e2239f3cdf2588607c5f7844089a69435b3a1d6b49` |
| `yolov8x-cls.ModelGraph.bin` | 856 | `795892309d5d7c6372676e739dde0a7b6ffefc0e39569b8faad7f369beea22e9` |
| `yolov8x-cls.ModelGraph.bin.txt` | 15,108 | `985c6eca0cace6349450721e1a71d98bcede814e1885bdf2f36e7bfa3666102e` |
| `yolov8x-cls.meta` | 1,565 | `85a0ece8e88b541270277baa529a5d138f01d2e224e92ce1741fe389c7e1bd9a` |
| `yolov8x-cls.sdag.bin` | 76,288 | `ec5d0eb2edb272675c8cb3bbafe557ae13b56149d1aaf08cd1f6f0b8a98dcce2` |

## Reproduce

Run in the repository root on the target board.

```bash
sh tools/bench/build.sh
sh tools/benchmark.sh model/c1200/yolov8x-cls-c1200
```
