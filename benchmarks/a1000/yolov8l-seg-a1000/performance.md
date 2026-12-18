# yolov8 · `yolov8l-seg-a1000`

NX-3 (A1000) · BSTNNX `8.3.1-de1720ad` · model `yolov8l-seg`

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
| Latency (median) | **61.175 ms** (rounds: 61.186, 61.175, 61.175 ms, 20 inferences per round) |
| Equivalent rate | **16.35 FPS** |
| Probe latency | 61.212 ms |
| NPU memory | 231.1 MiB (weights 44.1 MiB, internal 182.9 MiB, I/O 4.1 MiB) |
| Stability | 82 inferences in 5.06 s, 0 failures |
| Model UID | `0xed1ada31` |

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

Directory `model/a1000/yolov8l-seg-a1000/`

| File | Size (bytes) | SHA256 |
|---|---:|---|
| `weights.bin` | 46,214,528 | `64eb913442d3021707b3422012bbf0414eb02f200d43b20dbcbd54fbe404f622` |
| `yolov8l-seg.ModelGraph.bin` | 1,784 | `231440c56c6b9a0d2bf3753e82e1fa99c1e220648a972bd211efd591688d49db` |
| `yolov8l-seg.ModelGraph.bin.txt` | 31,604 | `ce7c9a2a523d1b15de4d76a2f43c38d0c0792b0b818776ff8803e54eacb03ee7` |
| `yolov8l-seg.meta` | 10,867 | `d33d8546a6caa4837b83545c3d7f23563c907cd20ed56c676f7df2dfab38b466` |
| `yolov8l-seg.sdag.bin` | 148,992 | `cb93caceedc244e181a1dd21f4ab0ff1cd68bef4cd27096899aa6f1881c8a42e` |

## Reproduce

Run in the repository root on the target board.

```bash
sh tools/bench/build.sh
sh tools/benchmark.sh model/a1000/yolov8l-seg-a1000
```
