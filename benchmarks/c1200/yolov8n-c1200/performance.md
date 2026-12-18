# yolov8 · `yolov8n-c1200`

NX-5 (C1200) · BSTNNX `8.3.1-de1720ad` · model `yolov8n`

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
| Latency (median) | **8.320 ms** (rounds: 8.320, 8.333, 8.318 ms, 50 inferences per round) |
| Equivalent rate | **120.19 FPS** |
| Probe latency | 8.301 ms |
| NPU memory | 39.7 MiB (weights 3.0 MiB, internal 34.0 MiB, I/O 2.7 MiB) |
| Stability | 587 inferences in 5.01 s, 0 failures |
| Model UID | `0x24896f2c` |

Equivalent FPS uses the unrounded package latency. A split-model estimate sums the displayed per-package latencies once each, excluding inter-stage work and repeated calls. Stability counts use a separate wall-clock interval. This timing test does not validate output accuracy.

## Inputs and outputs

| Tensor | Shape in metadata order | Type | Layout |
|---|---|---|---|
| in 0 | 640 × 640 × 3 × 1 | UINT8 | WHD |
| out 0 | 144 × 80 × 80 × 1 | INT8 | DWH |
| out 1 | 144 × 40 × 40 × 1 | INT8 | DWH |
| out 2 | 144 × 20 × 20 × 1 | INT8 | DWH |

## Package

Directory `model/c1200/yolov8n-c1200/`

| File | Size (bytes) | SHA256 |
|---|---:|---|
| `weights.bin` | 3,198,080 | `c8bd387fc0274b503cb1817673ea0d11ab9818f9588b6e1192fdd4c0c903d707` |
| `yolov8n.ModelGraph.bin` | 980 | `7dc976d29b275cbf920261eb54027101dda660371f84e94d77a78523a4720909` |
| `yolov8n.ModelGraph.bin.txt` | 17,297 | `10d4cc6e3e1bc8fb8bb2e3efc5ca7d2dc2045661c4a5e85fd290b6fe350817e9` |
| `yolov8n.meta` | 8,481 | `8da2a4e3773eadb94ce67272b300895697ee4647c314b654437f6b62eac5f721` |
| `yolov8n.sdag.bin` | 80,640 | `f004c994d84098910dbcb3a9ccb44d379cb2feeb71483a6945663e97843bfebb` |

## Reproduce

Run in the repository root on the target board.

```bash
sh tools/bench/build.sh
sh tools/benchmark.sh model/c1200/yolov8n-c1200
```
