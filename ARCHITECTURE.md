# Architecture

What exists when. Nothing in a later block gets built early (see the roadmap).

| Block | Component | Tier | Notes |
|---|---|---|---|
| A | Harness CLI (Python, `src/inferscope/`) | Runner | Driven by hand. One adapter per backend: llama.cpp CUDA (1070 Ti), llama.cpp ARM64 and ORT QNN (Snapdragon), rented GPU, vision runner (Jetson). No shared abstraction until 3 real call sites exist. |
| A | Raw trace store (`results/`) | Storage | Append-only JSONL, one record per trial. Never edited. |
| A | Analysis | Offline | Reads `results/`, produces tables (p50/p95, spread). No UI. |
| B | Query/tool API | API | Compare configs, estimate throughput and cost, recommend a quant. Hard compatibility rules live in plain code. |
| B W4 | MCP server | API | Thin wrapper over the same tool functions. |
| C | Thin TypeScript front end, Azure deploy | Frontend | Reads only from the API. |
| E | Go gateway in front of llama.cpp, Postgres request log | Serving | Serves inference, doesn't benchmark it. Its overhead gets measured with the Block A harness. |

## Data flow (Block A)

```
src/inferscope/harness (runner) --> results/   (raw, immutable; format decided in ADR-001)
  uses runtimes/, telemetry/, metrics/            |
                                                  v
                                         derived DB (rebuildable, not in git; Block B)
                                                  |
                                                  v
                                         analysis tables, later the Block B API
```

## Record schema

_TODO (mine): designed after answering the open questions in DECISIONS.md, ADR-001._
