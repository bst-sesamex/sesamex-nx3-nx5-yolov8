# yolov8 · `yolov8m-cls-a1000`

NX-3 (A1000) · BSTNNX `8.3.1-de1720ad` · model `yolov8m-cls`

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
| Latency (median) | **6.307 ms** (rounds: 6.309, 6.304, 6.307 ms, 50 inferences per round) |
| Equivalent rate | **158.56 FPS** |
| Probe latency | 6.312 ms |
| NPU memory | 25.6 MiB (weights 16.4 MiB, internal 9.0 MiB, I/O 0.2 MiB) |
| Stability | 788 inferences in 5.01 s, 0 failures |
| Model UID | `0x1fdfd45e` |

Equivalent FPS uses the unrounded package latency. A split-model estimate sums the displayed per-package latencies once each, excluding inter-stage work and repeated calls. Stability counts use a separate wall-clock interval. This timing test does not validate output accuracy.

## Inputs and outputs

| Tensor | Shape in metadata order | Type | Layout |
|---|---|---|---|
| in 0 | 224 × 224 × 3 × 1 | UINT8 | WHD |
| out 0 | 1000 × 1 × 1 × 1 | INT16 | DWH |

## Package

Directory `model/a1000/yolov8m-cls-a1000/`

| File | Size (bytes) | SHA256 |
|---|---:|---|
| `weights.bin` | 17,229,184 | `da9e81d9ed24f620d98ca51992f90b8577d97184792edb62f14b93f414ce76a3` |
| `yolov8m-cls.ModelGraph.bin` | 664 | `8dc5829b0672a6e8a5070652806835e5eca13dfe977fc62f8e83ad560de726e0` |
| `yolov8m-cls.ModelGraph.bin.txt` | 11,640 | `d2bf86dace2092f71dc49e6040f7bbacaaa5ad370fb6ae56ea6ea60b1f00868f` |
| `yolov8m-cls.meta` | 1,563 | `e69c50e26dc9b68d05a754ba2e299112c20f1fac49a188d99977d26582e020ac` |
| `yolov8m-cls.sdag.bin` | 56,320 | `80cb25c69edc60abd3a8dca23783ba6d71661eff2cd056c16f4ccccd13b70b27` |

## Reproduce

Run in the repository root on the target board.

```bash
sh tools/bench/build.sh
sh tools/benchmark.sh model/a1000/yolov8m-cls-a1000
```
