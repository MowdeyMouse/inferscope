# Decisions log

One entry per real decision: what I chose, what I rejected, and why.

---

## ADR-001: How benchmark results are stored

**Status:** storage format set by ADR-003 (Parquet + DuckDB); record schema still open

**Options:**
- **A. Raw JSONL per trial (immutable), plus a derived SQLite/DuckDB built from it.** Nested
  environment metadata survives as-is. Bad runs get marked invalid instead of deleted, and the
  query layer can be thrown away and rebuilt. Cost: two representations to keep in step, plus a
  DB dependency later.
- **B. Write straight into a database.** Easy to query from day one. Risk: a schema migration
  rewrites history without anyone noticing, and the raw data can't be diffed in git.
- **C. Flat CSV.** Simplest to write. Nested environment metadata gets flattened or dropped, and
  every new field breaks old files.
- **D. Store only aggregates (mean per config).** Small. You can never recompute p95 or the
  spread, and you can't change the warmup policy after the fact.

**Decision:** _(mine)_

**Why:** _(mine, 2-3 sentences)_

**Open questions I answer before writing the schema:**
1. What is one record: a trial, a run, or a sweep? What is lost if I store means only?
2. Environment metadata: copied into every record, or a separate env record referenced by hash?
   What breaks if the driver updates mid-sweep?
3. Warmup trials: dropped at write time, or stored with a flag? Which choice lets me change the
   warmup policy later?
4. Prefill and decode fields: which timestamps does each backend actually expose (llama.cpp
   vs ORT QNN)?
5. The Jetson vision workloads have no tokens. One schema with a `workload_type`, or separate
   ones?
6. Schema versioning: how does a W2 record stay readable after W5 adds quality fields?
7. Thermal state: what gets sampled (clocks, temps, power), how often, and where is it stored?

---

## ADR-002: Who writes which component

**Status:** accepted, 2026-12-13

**Decision:** Split by component. I hand-write the runtime interface, runner loop, metrics math, and
telemetry alignment; Claude writes CI, packaging, tests, Parquet plumbing, plotting, README, and
later the Jetson and Snapdragon backends.

**Rejected:** Claude writes everything (I couldn't defend it); I write everything (too slow for the
hours I have, and boilerplate teaches me little).

**Why:** The hand-written parts are the ones behind the research claims.

---

## ADR-003: Project scope and stack

**Status:** accepted, 2026-12-13

**Decision:** Cross-device benchmark of LLM, VLM, CNN and RNN inference on a 1070 Ti, a Jetson Nano
and a Snapdragon X Elite. Go control plane, Python harness, llama-server and ONNX Runtime, Parquet
and DuckDB, static D3.js report.

**Replaces:** the earlier LLM-only plan with its agent, Azure and gateway blocks.

**Why:** _(mine)_

---

## ADR-004: Add serving under load, trim the report and RNNs

**Status:** accepted, 2026-12-16. Changes parts of ADR-003.

**Decision:** Add concurrency load tests and a vLLM or SGLang comparison on a rented GPU. Drop RNNs
and the D3.js page. Build the Go control plane only as far as the load tests need. An upstream
contribution and one CUDA or Triton kernel are stretch goals.

**Evidence:** inference job postings seen on 2026-12-16 name production engines such as vLLM and
SGLang, mostly via third-party job boards.

**Why:** _(mine)_
