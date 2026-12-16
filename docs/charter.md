# Project charter

A living document. Tasks say what to find out and how to tell you are done, not how to do it. Edit
it as your understanding changes, and record the reason in [DECISIONS.md](../DECISIONS.md).

## The question

**Given this machine, what will this model do, and what will it cost?**

Old and edge hardware (a 2017 desktop GPU, a 4 GB Jetson Nano, a laptop with an NPU) still gets
asked to run modern models. The output is a harness that measures them honestly, a dataset, and a
write-up of where each device hits its limits.

Out of scope: writing CUDA kernels, serving frameworks such as vLLM, training models, and a backend
for the report page.

## How to work an open-ended task

A ticket tells you what to build. Here you have to work that out, so run each task through this loop:

1. **Write the question** in one sentence. If you can't, the task is still too big.
2. **Predict the answer** before reading or measuring, with a number if possible.
3. **Read the primary source** (official docs, the code itself) before blogs or chat answers.
4. **Run the smallest experiment** that could prove your prediction wrong.
5. **Write down what you learned** and where your prediction missed.
6. **Then decide the scope** of the next piece, and log real choices in DECISIONS.md.

If you are stuck for 30 minutes, write what you tried, what you expected and what happened. That
note is usually the next question.

## Who writes what

**You** = you write the first draft, Claude reviews. **Claude** = Claude writes, you explain it back
before merging.

## First slice (target: mid-January, proposed)

LLM latency and power on the GTX 1070 Ti only, repeated and with its environment recorded. That is
phases 1 to 3 on one device with one model. It is small enough to finish and worth showing.

The phases keep the order of the six-week plan. The pace does not: at about 8.5 hours a week, expect
roughly ten weeks in total. When a phase is done, its exit check matters more than its date.

## Phase 1: engines run

**Goal:** one model answers on each target, starting with the 1070 Ti.

| Task | Who | Done when |
|---|---|---|
| 1.1 Build `llama.cpp` with CUDA on the 1070 Ti | You | [setup log](setup-1070ti.md) is filled in and `llama-server` reports the GPU |
| 1.2 Choose a first small model | You | row in `MODELS.md` and one sentence on why it |
| 1.3 Send one request by hand, plain and streaming | You | you can point at where each token arrives |
| 1.4 Repeat on Jetson and Snapdragon | You | setup log per device, or a written reason it is blocked |
| 1.5 Run one ONNX model on ONNX Runtime | You | you know which execution provider actually ran it |

**Research questions**
- What does `-ngl` change, and how do you check where the layers ended up?
- Pascal is compute capability 6.1. Which parts of a modern build assume something newer?
- How much of 8 GB does the model use beyond its file size? What is the rest?
- The original Nano is on an old software stack. What is the newest `llama.cpp` it can build?

**Read:** [llama.cpp build guide](https://github.com/ggml-org/llama.cpp/blob/master/docs/build.md),
[server README](https://github.com/ggml-org/llama.cpp/blob/master/tools/server/README.md)

**Time limit:** give the Nano a fixed number of hours. If it runs out, write down the wall and move on.

## Phase 2: interface, runner and config

**Goal:** one command runs a described experiment and writes a structured result.

| Task | Who | Done when |
|---|---|---|
| 2.1 Runtime interface | You | a draft that would fit both llama-server and ONNX Runtime |
| 2.2 Streaming client with raw timestamps | You | TTFT and TPOT agree with the server's own timings, or you can explain the gap |
| 2.3 Runner loop: warmup, repeats | You | same config gives a spread you can report |
| 2.4 Config schema and run ID | You design, Claude plumbs | a JSON file fully describes a run |
| 2.5 Record schema (ADR-001) | You | the open questions are answered |
| 2.6 Go control plane calls the runner | You | one job runs end to end |

**Research questions**
- Where does the TTFT clock start? Is the first streamed chunk always the first token?
- Which clock in Python is safe for measuring intervals, and why not wall-clock time?
- What must be in the config for someone else to reproduce the run?
- What does Go do here that Python could not? If the answer is little, when should it be built?

**Exit check:** explain one record, field by field, without looking at the code.

## Phase 3: telemetry, energy and bandwidth

**Goal:** every run has power and memory samples lined up with prefill and decode.

| Task | Who | Done when |
|---|---|---|
| 3.1 Sampling thread with NVML | You | samples every 50-100 ms, timestamps on the same clock as the tokens |
| 3.2 Alignment and joules per token | You | you can plot one run and see prefill and decode |
| 3.3 MBU estimate | You | formula written out with every assumption listed |
| 3.4 Parquet writing | Claude | a run reloads in DuckDB |

**Research questions**
- How often does NVML really update the power reading? What happens to a very short run?
- Do you subtract idle power? Say which, and why.
- What does NVML's "memory utilization" measure, and why is it not MBU?
- Which parts of the model are *not* read for every token?
- Does sampling itself change your latency? How would you find out?

**Read:** [NVML API](https://docs.nvidia.com/deploy/nvml-api/),
[nvidia-ml-py](https://pypi.org/project/nvidia-ml-py/)

## Phase 4: model suite

**Goal:** LLM, VLM, CNN and RNN behind the same interface.

| Task | Who | Done when |
|---|---|---|
| 4.1 CNN and RNN through ONNX Runtime | You (interface), Claude (tests) | same record shape as the LLM, or a documented difference |
| 4.2 VLM with `--mmproj` | You | image prefill shows up separately |
| 4.3 Log CPU fallback | You | percentage of graph nodes on the accelerator is in the record |
| 4.4 Jetson and Snapdragon backends | Claude | your interface did not have to change, or you know why it did |

**Research questions**
- A CNN has no tokens. What is its equivalent of TTFT and TPOT?
- Why would an NPU silently run a model on the CPU?

**Read:** [execution providers](https://onnxruntime.ai/docs/execution-providers/),
[QNN](https://onnxruntime.ai/docs/execution-providers/QNN-ExecutionProvider.html),
[multimodal in llama.cpp](https://github.com/ggml-org/llama.cpp/blob/master/docs/multimodal.md),
[jetson-stats](https://github.com/rbonghi/jetson_stats)

## Phase 5: sweep and analysis

**Goal:** a matrix of runs you trust, and findings you can defend.

| Task | Who | Done when |
|---|---|---|
| 5.1 Choose the matrix | You | each comparison changes one variable |
| 5.2 Small quality eval | You | quantization levels have a quality score, not only speed |
| 5.3 Run the sweep | You | failed runs can resume without silently mixing environments |
| 5.4 DuckDB analysis | You | p50, p95 and spread for every cell |
| 5.5 Compare with published numbers | You | every difference in setup is listed beside the figure |

**Research questions**
- How many repeats until the median stops moving?
- When does a laptop or Jetson start throttling, and what do you report then?
- What result would prove your crossover idea wrong?

## Phase 6: report and release

**Goal:** someone else can read it and reproduce it.

| Task | Who | Done when |
|---|---|---|
| 6.1 Static D3 report | Claude | every chart traces to run IDs |
| 6.2 Dataset on Hugging Face | Claude plumbs, you write the card | limits and power boundaries are stated |
| 6.3 Write-up | You | three findings, each with its evidence |
| 6.4 Post and ask for criticism | You | you answered at least one hard question |

**Read:** [DuckDB docs](https://duckdb.org/docs/). Go beginners: [Tour of Go](https://go.dev/tour/).

## Weekly check-in

Five lines, once a week, in your own words:

1. What did I learn?
2. Which prediction was wrong?
3. What is blocking me?
4. What is next, and how will I know it is done?
5. Has the scope changed? If so, edit this file.
