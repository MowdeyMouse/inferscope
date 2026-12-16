# Architecture

| Component | Tier | Notes |
|---|---|---|
| Control plane (Go, Gin or Chi) | API | Built with the load tests: job queue, engine lifecycle, calls the runner (CLI or gRPC, undecided). |
| Load generator (language undecided) | Runner | Concurrent requests against a serving engine, per-request timestamps. |
| Harness (Python, `src/inferscope/`) | Runner | Warmup, identical workloads, repeated trials, structured output. |
| Generative adapter | Runtime | llama-server over streaming HTTP: LLMs and VLMs; vLLM or SGLang on a rented GPU. |
| Vision/classic adapter | Runtime | ONNX Runtime in process: CNNs (CUDA, TensorRT, QNN, DirectML). |
| Telemetry thread | Telemetry | 50-100ms polling: NVML, jtop, psutil and Windows counters. |
| Raw store (`results/`) | Storage | Parquet telemetry plus a run manifest. |
| Analysis | Offline | DuckDB: joules per token and frame, MBU, percentiles; exports JSON. |
| Report | Offline | Written report with plain charts. No backend. |

## Data flow

```
config (JSON) -> control plane (Go) -> harness (Python) -> llama-server | ONNX Runtime
                                          |                    |
                                          |<- phase timestamps-|
                                          +<- telemetry thread
                                          v
                               results/ (Parquet + manifest) -> DuckDB -> charts -> report
```

## Record schema

_TODO (mine): see DECISIONS.md, ADR-001._
