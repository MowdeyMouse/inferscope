# Architecture

| Component | Tier | Notes |
|---|---|---|
| Control plane (Go, Gin or Chi) | API | Job queue, engine lifecycle, calls the Python runner by CLI or gRPC (undecided). |
| Harness (Python, `src/inferscope/`) | Runner | Warmup, identical workloads, repeated trials, structured output. |
| Generative adapter | Runtime | llama-server over streaming HTTP: LLMs and VLMs. |
| Vision/classic adapter | Runtime | ONNX Runtime in process: CNNs and RNNs (CUDA, TensorRT, QNN, DirectML). |
| Telemetry thread | Telemetry | 50-100ms polling: NVML, jtop, psutil and Windows counters. |
| Raw store (`results/`) | Storage | Parquet telemetry plus a run manifest. |
| Analysis | Offline | DuckDB: joules per token and frame, MBU, percentiles; exports JSON. |
| Report | Frontend | Static D3.js page. No backend. |

## Data flow

```
config (JSON) -> control plane (Go) -> harness (Python) -> llama-server | ONNX Runtime
                                          |                    |
                                          |<- phase timestamps-|
                                          +<- telemetry thread
                                          v
                               results/ (Parquet + manifest) -> DuckDB -> JSON -> report
```

## Record schema

_TODO (mine): see DECISIONS.md, ADR-001._
