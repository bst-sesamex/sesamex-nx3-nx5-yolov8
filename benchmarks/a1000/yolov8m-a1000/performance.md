# yolov8 · `yolov8m-a1000`

NX-3 (A1000) · BSTNNX `8.3.1-de1720ad` · model `yolov8m`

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
| Latency (median) | **37.746 ms** (rounds: 37.747, 37.746, 37.735 ms, 20 inferences per round) |
| Equivalent rate | **26.49 FPS** |
| Probe latency | 37.745 ms |
| NPU memory | 129.1 MiB (weights 24.8 MiB, internal 102.0 MiB, I/O 2.3 MiB) |
| Stability | 131 inferences in 5.00 s, 0 failures |
| Model UID | `0x343bec32` |

Equivalent FPS uses the unrounded package latency. A split-model estimate sums the displayed per-package latencies once each, excluding inter-stage work and repeated calls. Stability counts use a separate wall-clock interval. This timing test does not validate output accuracy.

## Inputs and outputs

| Tensor | Shape in metadata order | Type | Layout |
|---|---|---|---|
| in 0 | 640 × 640 × 3 × 1 | UINT8 | WHD |
| out 0 | 144 × 80 × 80 × 1 | INT8 | DWH |
| out 1 | 144 × 40 × 40 × 1 | INT8 | DWH |
| out 2 | 144 × 20 × 20 × 1 | INT8 | DWH |

## Package

Directory `model/a1000/yolov8m-a1000/`

| File | Size (bytes) | SHA256 |
|---|---:|---|
| `weights.bin` | 26,036,352 | `4b6c1985529c657d946f8a7390de57027dfaacf2270c58a50110d1b83d5ce363` |
| `yolov8m.ModelGraph.bin` | 1,300 | `04b7a77516738df8e073c8ce4e611dd363276f929373f2ea59673804fadf4321` |
| `yolov8m.ModelGraph.bin.txt` | 23,195 | `f098a877abf52d0f79fb7066d1b57320ff23080dc0be3c286982969464f72742` |
| `yolov8m.meta` | 8,549 | `5eb6e6195099c1e412bbb9bdd4cdeaa02e39b9f62a12138328c4a6562a2ed94f` |
| `yolov8m.sdag.bin` | 109,056 | `1e540ede645cf54ec3eafe89ac448029b343acbc34478eabed3b62341f59609b` |

## Reproduce

Run in the repository root on the target board.

```bash
sh tools/bench/build.sh
sh tools/benchmark.sh model/a1000/yolov8m-a1000
```
