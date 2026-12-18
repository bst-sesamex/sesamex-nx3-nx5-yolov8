# yolov8 · `yolov8s-seg-a1000`

NX-3 (A1000) · BSTNNX `8.3.1-de1720ad` · model `yolov8s-seg`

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
| Latency (median) | **27.124 ms** (rounds: 27.124, 27.125, 27.123 ms, 20 inferences per round) |
| Equivalent rate | **36.87 FPS** |
| Probe latency | 27.145 ms |
| NPU memory | 76.8 MiB (weights 11.3 MiB, internal 61.3 MiB, I/O 4.1 MiB) |
| Stability | 182 inferences in 5.01 s, 0 failures |
| Model UID | `0xd32f0c0d` |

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

Directory `model/a1000/yolov8s-seg-a1000/`

| File | Size (bytes) | SHA256 |
|---|---:|---|
| `weights.bin` | 11,900,800 | `9773a6c909b4aa7051e896cd6e7e0c30889178580ac24633a26be3a4e525a137` |
| `yolov8s-seg.ModelGraph.bin` | 1,128 | `aaed777f952fad4068533722685fdd12b0b9c57e1354cedb0f7d1ae2fede4e27` |
| `yolov8s-seg.ModelGraph.bin.txt` | 19,801 | `5390857fec6a0022830c338f08eb388e71e700e8ead3d2e64caa2113cb7f409c` |
| `yolov8s-seg.meta` | 10,867 | `0ab1dedd663fbf07957f4b14be72c33185882bbe7859a0bf5439b13045cd533d` |
| `yolov8s-seg.sdag.bin` | 91,904 | `7b2b9530bc639dc3516ecd42971f5c73377d133d57574c92e0647bf908394720` |

## Reproduce

Run in the repository root on the target board.

```bash
sh tools/bench/build.sh
sh tools/benchmark.sh model/a1000/yolov8s-seg-a1000
```
