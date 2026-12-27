# Pick your model

*Results from the exhaustive sweep (task `exhaustive`): the 64-model roster of `md/models.md`, spanning **0.135B to 3.85B parameters** across ~20 model families* — every model x 15 weight-quant rungs x 49 KV-cache pairs = 47,040 candidates, each run against the chain exam with a flat 128 s per level. The score is the highest exam level passed. Full ledger: `md/exhaustive.md`, per-candidate logs: `results/exhaustive/`.*

Pick the **largest context size that fits your machine**. Bigger context means the model can work with longer documents without losing track of what was said at the beginning.

## How much memory the iGPU can use (per OS)

On machines with integrated graphics, the GPU has no memory of its own — it **shares system RAM**, and the OS caps how much it may take:

- **Windows and Linux: shared GPU memory is capped at half of system RAM** (on our 64 GB test box, the RENOIR iGPU reports 32 GiB).
- **macOS: the cap is two thirds of system RAM.**

So the same model line gets a different VRAM ceiling per OS; the tiers below are sized on the Linux/Windows half-RAM cap. A dedicated GPU ignores this — it uses its own VRAM.

**All results were measured on commodity hardware — no accelerator, no tensor cores.** The test system is a **Lenovo ThinkCentre M75q Gen 2 Tiny (model 11JNCTO1WWNL3)**, per Lenovo PSREF: AMD Ryzen™ 7 PRO 5755GE (8C/16T, 3.2–4.6 GHz, 16 MB L3), **64 GB DDR4-3200 SODIMM** (2×32 GB, dual channel), and **integrated AMD Radeon™ Graphics (RADV RENOIR) with 32 GiB shared VRAM — an iGPU with no dedicated tensor/tensor-core support**, running llama.cpp build 11669 via Vulkan. Every number on this page was produced by that off-the-shelf mini PC; the tiers below use its reported memory. On a dedicated GPU read the VRAM line, on an iGPU the system RAM.

## The winner

- **Model**: Ministral-3-3B-Instruct-2512 — Q4_K_S weights, q5_0 K cache, q4_1 V cache
- **Context**: 262,144 tokens (256k)
- **Score**: level 12 — the highest of the field (`md/exhaustive.md` frontier)
- **Memory reported by llama-server's census** (`-lv 5` memory breakdown): 11,008 MiB self on device (1,950 model + 8,736 context + 322 compute) at that cell

Run it yourself:

```
llama-server -m Ministral-3-3B-Instruct-2512-Q4_K_S.gguf --cache-type-k q5_0 --cache-type-v q4_1 -fa on --parallel 1
```

## Memory tiers (dyadic, from llama-server's reported memory)

Tiers are powers of two, starting at 1 GiB (no measured cell fits 512 MiB). The winner of each tier is the **highest-scoring cell of the current 64-model roster whose own reported memory fits the tier** — memory read from llama-server's `-lv 5` census of that exact quant/KV/context cell, not the f16 size — ties broken by the lower total pass time, as in `md/exhaustive.md`. Run the tier winner with:

| tier | winner | level | cell | reported memory | total time | command |
|---|---|---|---|---|---|---|
| **1 GiB** | OLMo-2-0425-1B-Instruct | 1 | Q4_K_M, k=iq4_nl v=q5_0, 4k ctx | 0.98 GiB | 2.8 s | `llama-server -m OLMo-2-0425-1B-Instruct-Q4_K_M.gguf --cache-type-k iq4_nl --cache-type-v q5_0 -fa on --parallel 1` |
| **2 GiB** | granite-3.0-2b-instruct | 6 | Q3_K_S, k=f16 v=q5_0, 4k ctx | 1.33 GiB | 138.7 s | `llama-server -m granite-3.0-2b-instruct-Q3_K_S.gguf --cache-type-k f16 --cache-type-v q5_0 -fa on --parallel 1` |
| **4 GiB** | granite-3.0-2b-instruct | 6 | same cell (1.33 GiB) — nothing in the roster between 1.4 and 4 GiB beats level 6 | 1.33 GiB | 138.7 s | same as the 2 GiB row |
| **8 GiB** | granite-4.1-3b | 8 | Q5_K_S, k=q5_1 v=iq4_nl, 128k ctx | 5.68 GiB | 358.3 s | `llama-server -m granite-4.1-3b-Q5_K_S.gguf --cache-type-k q5_1 --cache-type-v iq4_nl -fa on --parallel 1` |
| **16 GiB** | **Ministral-3-3B-Instruct-2512** | **12** | Q4_K_S, k=q5_0 v=q4_1, 256k ctx | 10.75 GiB | 879.9 s | `llama-server -m Ministral-3-3B-Instruct-2512-Q4_K_S.gguf --cache-type-k q5_0 --cache-type-v q4_1 -fa on --parallel 1` |

## How we ranked the field

```
python3 full_benchmark.py --task exhaustive
```

- The exhaustive sweep: the full 64-model roster x 15 weight rungs = 960 pairs, each sweeping all 49 KV-ladder combinations (7 K quants x 7 V quants) = **47,040 candidates**. One chance per pair; no size gate — a candidate too large for the device fails at server launch and is recorded as `server_failed`.
- Each candidate runs the chain exam level by level with a **flat 128 s timer per level**; the score is the highest level passed. Exam instances are candidate-deterministic, so re-runs continue the same exam.

**The llama-server command the benchmark itself launched** per candidate (from the run's logs):

```
llama-server -m <model>-<rung>.gguf --port 8210 -lv 5 -c <context> --parallel 1 -fa on --cache-type-k <k> --cache-type-v <v>
```

- `-lv 5` is what prints the **memory breakdown census** the tiers above are built from (model + context + compute, per device).
- `-m <model>-<rung>.gguf` — the weights rung (F16 last). Weights are the value axis: highest weights quant that fits, then KV.
- `--parallel 1` — one conversation; the benchmark measures what a single reader gets.

**Score semantics:** the best level passed under the flat timer on the same fixed chain corpus for every candidate — levels compare directly across models and quants. −1 means level 0 failed (time_limit) on every quant; "—" means the sweep has not reached the model yet. Evidence per candidate (answers, finish reason, timing) is in `results/exhaustive/<model>/`; removed/rejected models are tracked in `md/rejected-models.md`.
