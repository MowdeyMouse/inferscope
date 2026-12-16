# inferscope

Goal: cross-device inference benchmarking and observability for LLMs, VLMs, and CNNs, with unified
latency, power, and memory-bandwidth telemetry across llama.cpp and ONNX Runtime. The question it
should answer: given this machine, what will a model do, and what will it cost?

**Status:** early scaffold. There are no results yet.

## Start here

| Read | For |
|---|---|
| [docs/charter.md](docs/charter.md) | the question, phases, tasks and how to work them |
| [ARCHITECTURE.md](ARCHITECTURE.md) | the components and how data moves between them |
| [DECISIONS.md](DECISIONS.md) | what was chosen, what was rejected, and why |
| [docs/setup-1070ti.md](docs/setup-1070ti.md) | building the first engine on the 1070 Ti |

## How a measurement will work

None of this is built yet, apart from the hashing.

1. A config file names the model, quantization, context length, batch size and device.
2. The config's hash becomes the run ID, so the same setup always has the same name.
3. The runner warms up the engine, then repeats the same workload.
4. A second thread samples power and memory while the engine works.
5. Token timestamps and samples are saved as Parquet in `results/`.
6. DuckDB turns them into TTFT, TPOT, joules per token and bandwidth estimates.

## Repo map

| Path | Holds | State |
|---|---|---|
| `src/inferscope/runtimes/` | one interface over llama-server and ONNX Runtime | empty |
| `src/inferscope/harness/` | runner loop | empty |
| `src/inferscope/metrics/` | TTFT, TPOT, energy, bandwidth | empty |
| `src/inferscope/telemetry/` | power and memory sampling | empty |
| `src/inferscope/hashing.py` | file hashes and run IDs | written and tested |
| `tests/` | unit tests | hashing only |
| `configs/`, `results/` | experiment descriptions and raw output | empty |
| `MODELS.md` | source, license and hash of every model | no rows |

## Words used here

| Term | Meaning |
|---|---|
| Prefill | processing the whole prompt before the first output token |
| Decode | producing output tokens one at a time |
| TTFT | time to first token |
| TPOT | time per output token after the first |
| MBU | share of peak memory bandwidth actually used |
| Quantization | storing weights in fewer bits to save memory and bandwidth |
| Execution provider | ONNX Runtime's plug-in for a particular accelerator |

## Planned targets

- GTX 1070 Ti (Pascal, 8 GB)
- Snapdragon X Elite laptop
- NVIDIA Jetson Nano (4 GB)
- A rented modern GPU, for serving under load

Published RTX 5070 and DGX numbers serve as reference points, not as measurements from this project.

## Development

```
python -m venv .venv
.venv\Scripts\activate        # Linux: source .venv/bin/activate
pip install -e ".[dev]"
ruff check .
pytest
```

## Licenses

Code: Apache-2.0 (`LICENSE`). Data and docs: CC BY 4.0 (`LICENSE-DATA`).
