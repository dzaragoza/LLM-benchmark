# Pick your model

## Current benchmark: exam2

```
git pull
python3 full_benchmark.py --task exam2
```

- The full 256-model roster runs exactly one matched cell per model (256 total): `Q4_0/q4_0/q4_0` for weights/K/V. Historical Q5 cells remain in state/results but are not scheduled.
- Each cell runs chain following and elevator with strict answer grading and a flat 128 s timer per level. Flash Attention is disabled and rejected by the shared launcher.
- Exam2 writes to `state/exam2-state.json`, `results/exam2/`, `results.txt` (console output, appended), and `md/exam2-ledger.md`; it does not overwrite exam1 artifacts.

---

*Historical exam1 results from the exhaustive sweep (task `exhaustive`): its then-current 64-model roster, spanning **0.135B to 6.919B parameters** across ~20 model families* — every model x 15 weight-quant rungs x 49 KV-cache pairs = 47,040 candidates, each run against the chain exam with a flat 128 s per level. The score is the highest exam level passed. `md/exhaustive.md` is filtered to the current 256-model roster; off-roster history remains in state/results. Per-candidate logs: `results/exhaustive/`.*

Pick the **largest context size that fits your machine**. Bigger context means the model can work with longer documents without losing track of what was said at the beginning.

## How much memory the iGPU can use (per OS)

On machines with integrated graphics, the GPU has no memory of its own — it **shares system RAM**, and the OS caps how much it may take:

- **Windows and Linux: shared GPU memory is capped at half of system RAM** (on our 64 GB test box, the RENOIR iGPU reports 32 GiB).
- **macOS: the cap is two thirds of system RAM.**

So the same model line gets a different VRAM ceiling per OS; the tiers below are sized on the Linux/Windows half-RAM cap. A dedicated GPU ignores this — it uses its own VRAM.

**All results were measured on commodity hardware — no accelerator, no tensor cores.** The test system is a **Lenovo ThinkCentre M75q Gen 2 Tiny (model 11JNCTO1WWNL3)**, per Lenovo PSREF: AMD Ryzen™ 7 PRO 5755GE (8C/16T, 3.2–4.6 GHz, 16 MB L3), **64 GB DDR4-3200 SODIMM** (2×32 GB, dual channel), and **integrated AMD Radeon™ Graphics (RADV RENOIR) with 32 GiB shared VRAM — an iGPU with no dedicated tensor/tensor-core support**, running llama.cpp build 11669 via Vulkan. Every number on this page was produced by that off-the-shelf mini PC; the tiers below use its reported memory. On a dedicated GPU read the VRAM line, on an iGPU the system RAM.

## The exam1 winner

- **Model**: Ministral-3-3B-Instruct-2512 — Q4_K_S weights, q5_0 K cache, q4_1 V cache
- **Context**: 262,144 tokens (256k)
- **Score**: level 12 — the highest of the field (`md/exhaustive.md` frontier)
- **Memory reported by llama-server's census** (`-lv 4` memory breakdown): 11,008 MiB self on device (1,950 model + 8,736 context + 322 compute) at that cell

Run it yourself with the current launcher settings (historical memory and timing included Flash Attention, so they are not exact reproduction targets):

```
llama-server -m Ministral-3-3B-Instruct-2512-Q4_K_S.gguf --cache-type-k q5_0 --cache-type-v q4_1 --parallel 1
```

## Exam1 memory tiers (dyadic, from llama-server's reported memory)

Tiers are powers of two, starting at 0.5 GiB. The winner of each tier is the **highest-scoring exam1 cell of that historical 64-model roster whose own reported memory fits the tier** — memory read from llama-server's `-lv 4` census of that exact quant/KV/context cell, not the f16 size — ties broken by the lower total pass time, using the same ordering rule as `md/exhaustive.md`. This table archives the previous roster; the current ledger is filtered to the current roster. Run the tier winner with:

| tier | winner | level | cell | reported memory | total time | command |
|---|---|---|---|---|---|---|
| **0.5 GiB** | Falcon-H1-0.5B-Instruct | 2 | Q4_1, k=q5_1 v=q4_0, 16k ctx | 0.45 GiB | 27.5 s | `llama-server -m Falcon-H1-0.5B-Instruct-Q4_1.gguf --cache-type-k q5_1 --cache-type-v q4_0 --parallel 1` |
| **1 GiB** | Qwen2.5-0.5B-Instruct | 4 | Q3_K_S, k=q8_0 v=q5_1, 32k ctx | 0.54 GiB | 4.6 s | `llama-server -m Qwen2.5-0.5B-Instruct-Q3_K_S.gguf --cache-type-k q8_0 --cache-type-v q5_1 --parallel 1` |
| **2 GiB** | gemma-4-e2b-it | 8 | Q4_1, k=q8_0 v=q4_1, 128k ctx | 1.99 GiB | 343.2 s | `llama-server -m gemma-4-e2b-it-Q4_1.gguf --cache-type-k q8_0 --cache-type-v q4_1 --parallel 1` |
| **4 GiB** | gemma-4-e2b-it | 9 | Q4_1, k=f16 v=q4_1, 128k ctx | 2.17 GiB | 380.3 s | `llama-server -m gemma-4-e2b-it-Q4_1.gguf --cache-type-k f16 --cache-type-v q4_1 --parallel 1` |
| **8 GiB** | gemma-4-e2b-it | 9 | Q4_1, k=f16 v=q4_1, 128k ctx | 2.17 GiB | 380.3 s | `llama-server -m gemma-4-e2b-it-Q4_1.gguf --cache-type-k f16 --cache-type-v q4_1 --parallel 1` |
| **16 GiB** | **Ministral-3-3B-Instruct-2512** | **12** | Q4_K_S, k=q5_0 v=q4_1, 256k ctx | 10.75 GiB | 879.9 s | `llama-server -m Ministral-3-3B-Instruct-2512-Q4_K_S.gguf --cache-type-k q5_0 --cache-type-v q4_1 --parallel 1` |

## How we ranked the exam1 field

The retired exam1 command was:

```
python3 full_benchmark.py --task exhaustive
```

- The exhaustive sweep: its then-current 64-model roster x 15 weight rungs = 960 pairs, each sweeping all 49 KV-ladder combinations (7 K quants x 7 V quants) = **47,040 candidates**. One chance per pair; no size gate — a candidate too large for the device fails at server launch and is recorded as `server_failed`.
- Each candidate runs the chain exam level by level with a **flat 128 s timer per level**; the score is the highest level passed. Exam instances are candidate-deterministic, so re-runs continue the same exam.

**The historical exam1 launcher used Flash Attention.** Current commands omit it and the shared launcher rejects it; historical memory and timing therefore remain historical evidence, not exact current-run reproduction targets. The current command shape is:

```
llama-server -m <model>-<rung>.gguf --port 8210 -lv 4 -c <context> --parallel 1 --cache-type-k <k> --cache-type-v <v>
```

- `-lv 4` is what prints the **memory breakdown census** the tiers above are built from (model + context + compute, per device).
- `-m <model>-<rung>.gguf` — the weights rung (F16 last). Weights are the value axis: highest weights quant that fits, then KV.
- `--parallel 1` — one conversation; the benchmark measures what a single reader gets.

**Score semantics:** the best level passed under the flat timer on the same fixed chain corpus for every candidate — levels compare directly across models and quants. −1 means level 0 failed (time_limit) on every quant; "—" means the sweep has not reached the model yet. Evidence per candidate (answers, finish reason, timing) is in `results/exhaustive/<model>/`; removed/rejected models are tracked in `md/all_models.md`.
