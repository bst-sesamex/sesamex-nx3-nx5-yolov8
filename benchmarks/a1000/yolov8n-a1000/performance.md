# yolov8 · `yolov8n-a1000`

NX-3 (A1000) · BSTNNX `8.3.1-de1720ad` · model `yolov8n`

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
| Latency (median) | **19.361 ms** (rounds: 19.361, 19.362, 19.356 ms, 20 inferences per round) |
| Equivalent rate | **51.65 FPS** |
| Probe latency | 19.400 ms |
| NPU memory | 33.1 MiB (weights 3.0 MiB, internal 27.8 MiB, I/O 2.3 MiB) |
| Stability | 254 inferences in 5.00 s, 0 failures |
| Model UID | `0x36f9900b` |

Equivalent FPS uses the unrounded package latency. A split-model estimate sums the displayed per-package latencies once each, excluding inter-stage work and repeated calls. Stability counts use a separate wall-clock interval. This timing test does not validate output accuracy.

## Inputs and outputs

| Tensor | Shape in metadata order | Type | Layout |
|---|---|---|---|
| in 0 | 640 × 640 × 3 × 1 | UINT8 | WHD |
| out 0 | 144 × 80 × 80 × 1 | INT8 | DWH |
| out 1 | 144 × 40 × 40 × 1 | INT8 | DWH |
| out 2 | 144 × 20 × 20 × 1 | INT8 | DWH |

## Package

Directory `model/a1000/yolov8n-a1000/`

| File | Size (bytes) | SHA256 |
|---|---:|---|
| `weights.bin` | 3,198,080 | `7e6ccab592403901f604b9d5bd6492de1ebb13d67225818fc85c6e4380b977ec` |
| `yolov8n.ModelGraph.bin` | 980 | `7dc976d29b275cbf920261eb54027101dda660371f84e94d77a78523a4720909` |
| `yolov8n.ModelGraph.bin.txt` | 17,297 | `10d4cc6e3e1bc8fb8bb2e3efc5ca7d2dc2045661c4a5e85fd290b6fe350817e9` |
| `yolov8n.meta` | 8,483 | `a5f20a5dee51897fee89aa61d4e603f22e05c267be337e9ef1da28351d166a4b` |
| `yolov8n.sdag.bin` | 80,640 | `524bc2d810348c5b8b1b524a22d881d2b3c4b3f57a3f2fc9d032d6201395d01d` |

## Reproduce

Run in the repository root on the target board.

```bash
sh tools/bench/build.sh
sh tools/benchmark.sh model/a1000/yolov8n-a1000
```
