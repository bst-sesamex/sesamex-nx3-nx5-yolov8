# yolov8 · `yolov8m-seg-c1200`

NX-5 (C1200) · BSTNNX `8.3.1-de1720ad` · model `yolov8m-seg`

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
| Latency (median) | **22.429 ms** (rounds: 22.429, 22.446, 22.424 ms, 20 inferences per round) |
| Equivalent rate | **44.58 FPS** |
| Probe latency | 22.709 ms |
| NPU memory | 163.5 MiB (weights 26.2 MiB, internal 132.8 MiB, I/O 4.5 MiB) |
| Stability | 220 inferences in 5.00 s, 0 failures |
| Model UID | `0x4cc64cc3` |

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

Directory `model/c1200/yolov8m-seg-c1200/`

| File | Size (bytes) | SHA256 |
|---|---:|---|
| `weights.bin` | 27,425,920 | `1f8483fe8a9c29a7350fe38a7fcac5492d6239de58823907ab2ac6634dc1329d` |
| `yolov8m-seg.ModelGraph.bin` | 1,448 | `14f7cd729fb660f57de7de205c88d7b553002792f49355b5a06e4a2b6a763cfa` |
| `yolov8m-seg.ModelGraph.bin.txt` | 25,702 | `a48d91ecc28f6685decacd2ef3ba68e4c84dde6188bda15763f3e2c3431503c4` |
| `yolov8m-seg.meta` | 10,785 | `5f344b77222437a47ccc830d5a6b162eb4d86ab5865fcddc192166358afaccdc` |
| `yolov8m-seg.sdag.bin` | 120,320 | `35b6352312631eae5a44885ea3c920566fb67c580c191c5d8de939b7ae54ecb2` |

## Reproduce

Run in the repository root on the target board.

```bash
sh tools/bench/build.sh
sh tools/benchmark.sh model/c1200/yolov8m-seg-c1200
```
