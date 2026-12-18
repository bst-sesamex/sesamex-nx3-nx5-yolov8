# yolov8 · `yolov8s-c1200`

NX-5 (C1200) · BSTNNX `8.3.1-de1720ad` · model `yolov8s`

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
| Latency (median) | **11.649 ms** (rounds: 11.641, 11.656, 11.649 ms, 50 inferences per round) |
| Equivalent rate | **85.84 FPS** |
| Probe latency | 11.753 ms |
| NPU memory | 66.5 MiB (weights 10.7 MiB, internal 53.1 MiB, I/O 2.7 MiB) |
| Stability | 423 inferences in 5.01 s, 0 failures |
| Model UID | `0xc7d80611` |

Equivalent FPS uses the unrounded package latency. A split-model estimate sums the displayed per-package latencies once each, excluding inter-stage work and repeated calls. Stability counts use a separate wall-clock interval. This timing test does not validate output accuracy.

## Inputs and outputs

| Tensor | Shape in metadata order | Type | Layout |
|---|---|---|---|
| in 0 | 640 × 640 × 3 × 1 | UINT8 | WHD |
| out 0 | 144 × 80 × 80 × 1 | INT8 | DWH |
| out 1 | 144 × 40 × 40 × 1 | INT8 | DWH |
| out 2 | 144 × 20 × 20 × 1 | INT8 | DWH |

## Package

Directory `model/c1200/yolov8s-c1200/`

| File | Size (bytes) | SHA256 |
|---|---:|---|
| `weights.bin` | 11,241,856 | `0e2464c988b8b8fff1953ad99c1f34bacfd3f41b18ded5921b2afe41c4759672` |
| `yolov8s.ModelGraph.bin` | 980 | `7dc976d29b275cbf920261eb54027101dda660371f84e94d77a78523a4720909` |
| `yolov8s.ModelGraph.bin.txt` | 17,297 | `10d4cc6e3e1bc8fb8bb2e3efc5ca7d2dc2045661c4a5e85fd290b6fe350817e9` |
| `yolov8s.meta` | 8,547 | `553be02a58ab273791d63d0e59f481a431f8bb3306877fc959ede5d0ff6b6224` |
| `yolov8s.sdag.bin` | 80,640 | `56b8e557b481d15798c0394e37e5bcff995213e7ece659adda7d2d28920484a4` |

## Reproduce

Run in the repository root on the target board.

```bash
sh tools/bench/build.sh
sh tools/benchmark.sh model/c1200/yolov8s-c1200
```
