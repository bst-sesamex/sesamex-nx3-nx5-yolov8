# yolov8 · `yolov8s-cls-a1000`

NX-3 (A1000) · BSTNNX `8.3.1-de1720ad` · model `yolov8s-cls`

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
| Latency (median) | **3.601 ms** (rounds: 3.605, 3.601, 3.600 ms, 50 inferences per round) |
| Equivalent rate | **277.73 FPS** |
| Probe latency | 3.638 ms |
| NPU memory | 10.9 MiB (weights 6.2 MiB, internal 4.5 MiB, I/O 0.2 MiB) |
| Stability | 1370 inferences in 5.00 s, 0 failures |
| Model UID | `0xd7aaeb1e` |

Equivalent FPS uses the unrounded package latency. A split-model estimate sums the displayed per-package latencies once each, excluding inter-stage work and repeated calls. Stability counts use a separate wall-clock interval. This timing test does not validate output accuracy.

## Inputs and outputs

| Tensor | Shape in metadata order | Type | Layout |
|---|---|---|---|
| in 0 | 224 × 224 × 3 × 1 | UINT8 | WHD |
| out 0 | 1000 × 1 × 1 × 1 | INT16 | DWH |

## Package

Directory `model/a1000/yolov8s-cls-a1000/`

| File | Size (bytes) | SHA256 |
|---|---:|---|
| `weights.bin` | 6,490,496 | `a062c06b02ecb643310de312858994146dbcdd0684b443d344d3c5d566898bf9` |
| `yolov8s-cls.ModelGraph.bin` | 472 | `cdbbb4de9fda0dfb61aeef5512acb7bd056f477ebe0df9b85040df280ad414f1` |
| `yolov8s-cls.ModelGraph.bin.txt` | 8,184 | `4b0731555ed506c4b13f211eab3eefbf498afd89a56771902806ba23d5ea4544` |
| `yolov8s-cls.meta` | 1,563 | `5a0ff3cd65d66e784a161a1ea7a27463c7dace30066229e2f7751babe6796c35` |
| `yolov8s-cls.sdag.bin` | 39,168 | `3d44400f0916ef46a536d5c803b2ddceb90a1525d407e0a08dfdd197ea08263e` |

## Reproduce

Run in the repository root on the target board.

```bash
sh tools/bench/build.sh
sh tools/benchmark.sh model/a1000/yolov8s-cls-a1000
```
