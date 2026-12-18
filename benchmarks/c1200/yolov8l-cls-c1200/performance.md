# yolov8 · `yolov8l-cls-c1200`

NX-5 (C1200) · BSTNNX `8.3.1-de1720ad` · model `yolov8l-cls`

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
| Latency (median) | **6.236 ms** (rounds: 6.235, 6.236, 6.240 ms, 50 inferences per round) |
| Equivalent rate | **160.37 FPS** |
| Probe latency | 6.279 ms |
| NPU memory | 50.6 MiB (weights 36.0 MiB, internal 14.5 MiB, I/O 0.2 MiB) |
| Stability | 798 inferences in 5.00 s, 0 failures |
| Model UID | `0x98b2133d` |

Equivalent FPS uses the unrounded package latency. A split-model estimate sums the displayed per-package latencies once each, excluding inter-stage work and repeated calls. Stability counts use a separate wall-clock interval. This timing test does not validate output accuracy.

## Inputs and outputs

| Tensor | Shape in metadata order | Type | Layout |
|---|---|---|---|
| in 0 | 224 × 224 × 3 × 1 | UINT8 | WHD |
| out 0 | 1000 × 1 × 1 × 1 | INT16 | DWH |

## Package

Directory `model/c1200/yolov8l-cls-c1200/`

| File | Size (bytes) | SHA256 |
|---|---:|---|
| `weights.bin` | 37,729,856 | `76c0b5913856e5486233a8bf1ab0c713d73b8bb25a90030c9977e7b71405f130` |
| `yolov8l-cls.ModelGraph.bin` | 856 | `795892309d5d7c6372676e739dde0a7b6ffefc0e39569b8faad7f369beea22e9` |
| `yolov8l-cls.ModelGraph.bin.txt` | 15,108 | `985c6eca0cace6349450721e1a71d98bcede814e1885bdf2f36e7bfa3666102e` |
| `yolov8l-cls.meta` | 1,564 | `a440838252768429de91d2dda617a4dd722d58fa169e71a76c9ce224e8bf31f0` |
| `yolov8l-cls.sdag.bin` | 76,544 | `ac0f70491df6adf8f0fe818e6a92f11769264abc8c86ecc49a48907ad1aedf3b` |

## Reproduce

Run in the repository root on the target board.

```bash
sh tools/bench/build.sh
sh tools/benchmark.sh model/c1200/yolov8l-cls-c1200
```
