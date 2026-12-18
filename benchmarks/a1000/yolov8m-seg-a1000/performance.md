# yolov8 · `yolov8m-seg-a1000`

NX-3 (A1000) · BSTNNX `8.3.1-de1720ad` · model `yolov8m-seg`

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
| Latency (median) | **43.466 ms** (rounds: 43.469, 43.465, 43.466 ms, 20 inferences per round) |
| Equivalent rate | **23.01 FPS** |
| Probe latency | 43.477 ms |
| NPU memory | 144.6 MiB (weights 26.2 MiB, internal 114.3 MiB, I/O 4.1 MiB) |
| Stability | 114 inferences in 5.01 s, 0 failures |
| Model UID | `0x1030e236` |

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

Directory `model/a1000/yolov8m-seg-a1000/`

| File | Size (bytes) | SHA256 |
|---|---:|---|
| `weights.bin` | 27,425,920 | `2f4f273a32e1f0019c14c8ec382b1daf68b84a75cf914eedee7097547c6147a6` |
| `yolov8m-seg.ModelGraph.bin` | 1,448 | `14f7cd729fb660f57de7de205c88d7b553002792f49355b5a06e4a2b6a763cfa` |
| `yolov8m-seg.ModelGraph.bin.txt` | 25,702 | `a48d91ecc28f6685decacd2ef3ba68e4c84dde6188bda15763f3e2c3431503c4` |
| `yolov8m-seg.meta` | 10,786 | `adaf60a691c958503e2e43f3f75380836fdca1c3006f9eca1390430df8402ceb` |
| `yolov8m-seg.sdag.bin` | 120,320 | `62d2d961cc0151b2b027335388f92c3dce4b03cf03ca8ac37b105c554b21e8ab` |

## Reproduce

Run in the repository root on the target board.

```bash
sh tools/bench/build.sh
sh tools/benchmark.sh model/a1000/yolov8m-seg-a1000
```
