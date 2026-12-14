# inferscope

Goal: cross-device inference benchmarking and observability for LLMs, VLMs, and CNNs, with unified
latency, power, and memory-bandwidth telemetry across llama.cpp and ONNX Runtime. The question it
should answer: given this machine, what will a model do, and what will it cost?

**Status:** early scaffold. There are no results yet.

## Planned targets

- GTX 1070 Ti (Pascal, 8 GB)
- Snapdragon X Elite laptop
- NVIDIA Jetson Nano (4 GB)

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
