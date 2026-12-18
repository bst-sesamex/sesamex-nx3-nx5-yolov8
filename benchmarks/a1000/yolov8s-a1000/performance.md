# yolov8 · `yolov8s-a1000`

NX-3 (A1000) · BSTNNX `8.3.1-de1720ad` · model `yolov8s`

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
| Latency (median) | **23.364 ms** (rounds: 23.368, 23.364, 23.359 ms, 20 inferences per round) |
| Equivalent rate | **42.80 FPS** |
| Probe latency | 23.383 ms |
| NPU memory | 66.5 MiB (weights 10.7 MiB, internal 53.5 MiB, I/O 2.3 MiB) |
| Stability | 211 inferences in 5.00 s, 0 failures |
| Model UID | `0x06aace7e` |

Equivalent FPS uses the unrounded package latency. A split-model estimate sums the displayed per-package latencies once each, excluding inter-stage work and repeated calls. Stability counts use a separate wall-clock interval. This timing test does not validate output accuracy.

## Inputs and outputs

| Tensor | Shape in metadata order | Type | Layout |
|---|---|---|---|
| in 0 | 640 × 640 × 3 × 1 | UINT8 | WHD |
| out 0 | 144 × 80 × 80 × 1 | INT8 | DWH |
| out 1 | 144 × 40 × 40 × 1 | INT8 | DWH |
| out 2 | 144 × 20 × 20 × 1 | INT8 | DWH |

## Package

Directory `model/a1000/yolov8s-a1000/`

| File | Size (bytes) | SHA256 |
|---|---:|---|
| `weights.bin` | 11,241,856 | `5f2591a1d53bb2d2cc59aaea628b9376baf7ef90cd582fedd47de65facb6fb27` |
| `yolov8s.ModelGraph.bin` | 980 | `7dc976d29b275cbf920261eb54027101dda660371f84e94d77a78523a4720909` |
| `yolov8s.ModelGraph.bin.txt` | 17,297 | `10d4cc6e3e1bc8fb8bb2e3efc5ca7d2dc2045661c4a5e85fd290b6fe350817e9` |
| `yolov8s.meta` | 8,548 | `7a89a1eb011b325b805a3fd4cc74060631fffe8be6aec5bab7f12bfe88d5fb7c` |
| `yolov8s.sdag.bin` | 80,640 | `8d1afcab3a4230e0c4be9648242d910aeb558b91eece838d8caf60673d23af83` |

## Reproduce

Run in the repository root on the target board.

```bash
sh tools/bench/build.sh
sh tools/benchmark.sh model/a1000/yolov8s-a1000
```
