# yolov8 · `yolov8m-cls-c1200`

NX-5 (C1200) · BSTNNX `8.3.1-de1720ad` · model `yolov8m-cls`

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
| Latency (median) | **3.802 ms** (rounds: 3.798, 3.802, 3.958 ms, 50 inferences per round) |
| Equivalent rate | **263.03 FPS** |
| Probe latency | 3.849 ms |
| NPU memory | 27.4 MiB (weights 16.4 MiB, internal 10.8 MiB, I/O 0.2 MiB) |
| Stability | 1304 inferences in 5.00 s, 0 failures |
| Model UID | `0x74426a17` |

Equivalent FPS uses the unrounded package latency. A split-model estimate sums the displayed per-package latencies once each, excluding inter-stage work and repeated calls. Stability counts use a separate wall-clock interval. This timing test does not validate output accuracy.

## Inputs and outputs

| Tensor | Shape in metadata order | Type | Layout |
|---|---|---|---|
| in 0 | 224 × 224 × 3 × 1 | UINT8 | WHD |
| out 0 | 1000 × 1 × 1 × 1 | INT16 | DWH |

## Package

Directory `model/c1200/yolov8m-cls-c1200/`

| File | Size (bytes) | SHA256 |
|---|---:|---|
| `weights.bin` | 17,229,376 | `0fc6b497888d0179f65261c76efa830401f0f60f18b6d971d291ec871ef7f49b` |
| `yolov8m-cls.ModelGraph.bin` | 664 | `8dc5829b0672a6e8a5070652806835e5eca13dfe977fc62f8e83ad560de726e0` |
| `yolov8m-cls.ModelGraph.bin.txt` | 11,640 | `d2bf86dace2092f71dc49e6040f7bbacaaa5ad370fb6ae56ea6ea60b1f00868f` |
| `yolov8m-cls.meta` | 1,563 | `24632677c400bf6efeb33d377492302685817be4588d4c59888d6be6703cfcfb` |
| `yolov8m-cls.sdag.bin` | 56,320 | `10705776f3d4cfc72e69179325fab72ff4d18bbe884e2f436072fc5cba8802bf` |

## Reproduce

Run in the repository root on the target board.

```bash
sh tools/bench/build.sh
sh tools/benchmark.sh model/c1200/yolov8m-cls-c1200
```
