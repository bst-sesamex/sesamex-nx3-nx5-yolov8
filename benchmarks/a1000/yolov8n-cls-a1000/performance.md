# yolov8 · `yolov8n-cls-a1000`

NX-3 (A1000) · BSTNNX `8.3.1-de1720ad` · model `yolov8n-cls`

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
| Latency (median) | **3.058 ms** (rounds: 3.060, 3.058, 3.055 ms, 50 inferences per round) |
| Equivalent rate | **327.00 FPS** |
| Probe latency | 3.080 ms |
| NPU memory | 5.3 MiB (weights 2.7 MiB, internal 2.4 MiB, I/O 0.2 MiB) |
| Stability | 1611 inferences in 5.00 s, 0 failures |
| Model UID | `0x9cb6de06` |

Equivalent FPS uses the unrounded package latency. A split-model estimate sums the displayed per-package latencies once each, excluding inter-stage work and repeated calls. Stability counts use a separate wall-clock interval. This timing test does not validate output accuracy.

## Inputs and outputs

| Tensor | Shape in metadata order | Type | Layout |
|---|---|---|---|
| in 0 | 224 × 224 × 3 × 1 | UINT8 | WHD |
| out 0 | 1000 × 1 × 1 × 1 | INT16 | DWH |

## Package

Directory `model/a1000/yolov8n-cls-a1000/`

| File | Size (bytes) | SHA256 |
|---|---:|---|
| `weights.bin` | 2,829,184 | `debc8fb05af97f326b7ff756429c66eb2147d47ac2aefebca194dc489c89f457` |
| `yolov8n-cls.ModelGraph.bin` | 472 | `cdbbb4de9fda0dfb61aeef5512acb7bd056f477ebe0df9b85040df280ad414f1` |
| `yolov8n-cls.ModelGraph.bin.txt` | 8,184 | `4b0731555ed506c4b13f211eab3eefbf498afd89a56771902806ba23d5ea4544` |
| `yolov8n-cls.meta` | 1,563 | `951c871b45aa6106ee7359c829671a61159a5f7ad1c9752cae91f9c6fe9a238a` |
| `yolov8n-cls.sdag.bin` | 39,168 | `88f61c97ca92dfde9c55e6a539abf65f1ed0101251eeb99bc366083392e569d7` |

## Reproduce

Run in the repository root on the target board.

```bash
sh tools/bench/build.sh
sh tools/benchmark.sh model/a1000/yolov8n-cls-a1000
```
