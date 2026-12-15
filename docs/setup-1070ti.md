# Setup log: GTX 1070 Ti

Status: template. Nothing below has been run yet. Fill in every blank as you go, and copy only
the commands you actually ran. For build flags, follow `docs/build.md` in the llama.cpp commit you
check out, not this file.

## Goal

One small GGUF model answers one request through `llama-server` on the 1070 Ti.

## 1. Repo check

- [ ] `git pull` (or clone), copy `CLAUDE.md` in
- [ ] `pip install -e ".[dev]"` then `ruff check .` and `pytest` pass

## 2. Environment to record before building

| Item | Value | How to get it |
|---|---|---|
| Date | | |
| OS and build | | `winver` |
| GPU driver | | `nvidia-smi` |
| CUDA toolkit | | `nvcc --version` |
| C++ compiler | | |
| llama.cpp commit | | `git rev-parse HEAD` in the llama.cpp folder |
| Build flags | | the exact `cmake` lines you ran |
| Power limit and clocks | | `nvidia-smi -q -d POWER,CLOCK` |

## 3. Model

| Item | Value |
|---|---|
| File name and quantization | |
| Source URL and license | |
| SHA-256 | |

Compute the hash with this repo's own function:

```
python -c "import sys; from pathlib import Path; from inferscope.hashing import sha256_file; print(sha256_file(Path(sys.argv[1])))" path\to\model.gguf
```

Then add the row to `MODELS.md`. Never commit the weights.

## 4. First request

- [ ] `llama-server` starts and reports the GPU
- [ ] One request to `/v1/chat/completions` returns text
- [ ] Layers offloaded to the GPU: ____ (`-ngl`)

## 5. Problems hit

What failed, what fixed it. Written as you go, not afterward.
