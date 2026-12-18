# yolov8 · `yolov8m-c1200`

NX-5 (C1200) · BSTNNX `8.3.1-de1720ad` · model `yolov8m`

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
| Latency (median) | **19.771 ms** (rounds: 19.773, 19.762, 19.771 ms, 20 inferences per round) |
| Equivalent rate | **50.58 FPS** |
| Probe latency | 19.771 ms |
| NPU memory | 147.6 MiB (weights 24.8 MiB, internal 120.0 MiB, I/O 2.7 MiB) |
| Stability | 250 inferences in 5.00 s, 0 failures |
| Model UID | `0x48f770c8` |

Equivalent FPS uses the unrounded package latency. A split-model estimate sums the displayed per-package latencies once each, excluding inter-stage work and repeated calls. Stability counts use a separate wall-clock interval. This timing test does not validate output accuracy.

## Inputs and outputs

| Tensor | Shape in metadata order | Type | Layout |
|---|---|---|---|
| in 0 | 640 × 640 × 3 × 1 | UINT8 | WHD |
| out 0 | 144 × 80 × 80 × 1 | INT8 | DWH |
| out 1 | 144 × 40 × 40 × 1 | INT8 | DWH |
| out 2 | 144 × 20 × 20 × 1 | INT8 | DWH |

## Package

Directory `model/c1200/yolov8m-c1200/`

| File | Size (bytes) | SHA256 |
|---|---:|---|
| `weights.bin` | 26,036,352 | `bf3bfd647f2da50b008efe131887e6f79b05cbd305c949a4547bc9c1e6d851bd` |
| `yolov8m.ModelGraph.bin` | 1,300 | `04b7a77516738df8e073c8ce4e611dd363276f929373f2ea59673804fadf4321` |
| `yolov8m.ModelGraph.bin.txt` | 23,195 | `f098a877abf52d0f79fb7066d1b57320ff23080dc0be3c286982969464f72742` |
| `yolov8m.meta` | 8,548 | `afb5758a77f9486609527203161dd53aadf559f2119e2affb8b1173b08db3ffc` |
| `yolov8m.sdag.bin` | 109,056 | `7d20da545b0c9bf0c910a35a5f8cc7b3bbf5744b8c122fe342a2c51736e01190` |

## Reproduce

Run in the repository root on the target board.

```bash
sh tools/bench/build.sh
sh tools/benchmark.sh model/c1200/yolov8m-c1200
```
