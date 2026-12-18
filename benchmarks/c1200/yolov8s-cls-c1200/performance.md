# yolov8 · `yolov8s-cls-c1200`

NX-5 (C1200) · BSTNNX `8.3.1-de1720ad` · model `yolov8s-cls`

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
| Latency (median) | **2.073 ms** (rounds: 2.073, 2.060, 2.079 ms, 50 inferences per round) |
| Equivalent rate | **482.47 FPS** |
| Probe latency | 2.075 ms |
| NPU memory | 10.9 MiB (weights 6.2 MiB, internal 4.5 MiB, I/O 0.2 MiB) |
| Stability | 2393 inferences in 5.00 s, 0 failures |
| Model UID | `0x5a2984f1` |

Equivalent FPS uses the unrounded package latency. A split-model estimate sums the displayed per-package latencies once each, excluding inter-stage work and repeated calls. Stability counts use a separate wall-clock interval. This timing test does not validate output accuracy.

## Inputs and outputs

| Tensor | Shape in metadata order | Type | Layout |
|---|---|---|---|
| in 0 | 224 × 224 × 3 × 1 | UINT8 | WHD |
| out 0 | 1000 × 1 × 1 × 1 | INT16 | DWH |

## Package

Directory `model/c1200/yolov8s-cls-c1200/`

| File | Size (bytes) | SHA256 |
|---|---:|---|
| `weights.bin` | 6,490,688 | `8da51c294305211c93b8b94bf311ffd3aa3cbb84d3c250c45014f41a52e5c141` |
| `yolov8s-cls.ModelGraph.bin` | 472 | `cdbbb4de9fda0dfb61aeef5512acb7bd056f477ebe0df9b85040df280ad414f1` |
| `yolov8s-cls.ModelGraph.bin.txt` | 8,184 | `4b0731555ed506c4b13f211eab3eefbf498afd89a56771902806ba23d5ea4544` |
| `yolov8s-cls.meta` | 1,561 | `9ad6f1b89ace922b3c652cef5e6832fe7387ee552cba432736e5d8db0c149f87` |
| `yolov8s-cls.sdag.bin` | 39,168 | `b5dea2404fc0a92b23b2a3cf21493c563779fdef6008dc05dd3cff9d1f7dcf70` |

## Reproduce

Run in the repository root on the target board.

```bash
sh tools/bench/build.sh
sh tools/benchmark.sh model/c1200/yolov8s-cls-c1200
```
