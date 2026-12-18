# yolov8 · `yolov8s-pose-c1200`

NX-5 (C1200) · BSTNNX `8.3.1-de1720ad` · model `yolov8s-pose`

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
| Latency (median) | **12.091 ms** (rounds: 12.091, 12.099, 12.087 ms, 50 inferences per round) |
| Equivalent rate | **82.70 FPS** |
| Probe latency | 12.129 ms |
| NPU memory | 69.2 MiB (weights 11.3 MiB, internal 55.4 MiB, I/O 2.5 MiB) |
| Stability | 407 inferences in 5.01 s, 0 failures |
| Model UID | `0x72acc720` |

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

Directory `model/c1200/yolov8s-pose-c1200/`

| File | Size (bytes) | SHA256 |
|---|---:|---|
| `weights.bin` | 11,843,200 | `fd09fc2e1da5565d9413ec9854ee6803105bc373fcf0022872b8b2c368db8060` |
| `yolov8s-pose.ModelGraph.bin` | 1,088 | `1a4376a1f4dfcf65c7925d79caf609c65fb281eeb29832d8fce39fa889c765c8` |
| `yolov8s-pose.ModelGraph.bin.txt` | 19,067 | `63cf0b5d6a84801d4e0e3a53c94163957a336199e8a3e476051f1d525d374abc` |
| `yolov8s-pose.meta` | 7,184 | `11b26022ca1f83f5d5fd7dea31ae187c9dba9ded42105d0256def98bbe27d003` |
| `yolov8s-pose.sdag.bin` | 88,576 | `f8a04f255aafe66dce4e0342ccba192bfad3c267d383b7cb700fd573f780db46` |

## Reproduce

Run in the repository root on the target board.

```bash
sh tools/bench/build.sh
sh tools/benchmark.sh model/c1200/yolov8s-pose-c1200
```
