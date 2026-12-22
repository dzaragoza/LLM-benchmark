# Pick your model

*Results from the exhaustive sweep (task `exhaustive`): the 64-model roster of `md/models.md`, every model x 15 weight-quant rungs x 49 KV-cache pairs = 47,040 candidates, each run against the chain exam with a flat 128 s per level. The score is the highest exam level passed. Full ledger: `md/exhaustive.md`, state: `state/exhaustive-state.json`, per-candidate logs: `results/exhaustive/`.*

Pick the **largest context size that fits your machine** from the list below. Bigger context means the model can work with longer documents — more pages, more code, longer conversations — without losing track of what was said at the beginning. A model certified at 16k handles a 16k-token document reliably; when in doubt, go bigger if your machine allows.

**You need ONE of the two options in each section — never both.** An integrated GPU (iGPU) uses your system RAM; a dedicated GPU uses its own VRAM. If your machine has only an iGPU (most laptops), read the RAM lines. If it has a dedicated graphics card, read the VRAM line and ignore the bandwidth requirement.

## The reach winner

- **Model**: Ministral-3-3B-Instruct-2512 — Q4_K_S weights, q5_0 K cache, q4_1 V cache
- **Context**: 262,144 tokens (256k) — the deepest context we measure
- **Score**: level 12 — the highest of the field (the frontier's top: `md/exhaustive.md`)

**Pick ONE — you do not need both:**

- **Integrated GPU (iGPU)** — the model runs from system RAM:
  - System RAM needed: the cell's measured footprint (weights + KV at the chosen context; see the table below)
  - Memory bandwidth needed: `bytes/token = weights + context x KV-size`, times the reading-speed line (~6.5 tokens/s), times the measured ~75% decode efficiency.
- **Dedicated GPU** — the model runs from the card's VRAM:
  - VRAM needed: the cell's measured footprint. Any dedicated GPU has high enough bandwidth.

**To serve it yourself interactively**, take the benchmark's launch command and drop the exam plumbing:

```
llama-server -m Ministral-3-3B-Instruct-2512-Q4_K_S.gguf -c 262144 --cache-type-k q5_0 --cache-type-v q4_1 -fa on --parallel 1
```

## Smaller machines — the memory tiers

The sweep measured every family across its whole ladder, so the tiers below are measured best cells, not extrapolations. Memory is the cell's GPU footprint (weights quant + KV caches at the stated context); f16 sizes come from `md/models.md`.

### The 1 GB tier

| model | params | f16 size | best context measured | best level | best quant |
|---|---|---|---|---|---|
| **MiniCPM4-0.5B** | 0.43B | 0.8 GB | 32k | 0 | Q6_K |
| granite-4.0-350m | 0.35B | 0.7 GB | 32k | 2 | Q6_K |
| SmolLM2-360M-Instruct | 0.36B | 0.7 GB | 8k | 1 | Q4_1 |

**The 1 GB pick — granite-4.0-350m at Q6_K** clears level 2 in under a gigabyte; MiniCPM4-0.5B fits the smallest budgets but has only reached level 0 so far.

### The 2 GB tier

| model | params | f16 size | best level | best quant |
|---|---|---|---|---|
| **Qwen3.5-0.8B** | 0.87B | 1.6 GB | 4 | Q4_1 |
| gemma-3-1b-it | 1.0B | 1.9 GB | 2 | Q5_0 |
| MiniCPM5-1B | 1.08B | 2.0 GB | 3 | Q4_1 |

**The 2 GB pick: Qwen3.5-0.8B** — the strongest small cell in the field (level 4 at 262k context).

```
llama-server -m Qwen3.5-0.8B-Q4_1.gguf -c 262144 --cache-type-k f16 --cache-type-v q8_0 -fa on --parallel 1
```

### The 4 GB tier

| model | params | f16 size | best level | best quant |
|---|---|---|---|---|
| **Qwen2.5-0.5B-Instruct** | 0.49B | 0.9 GB | 4 | Q3_K_S |
| Qwen3.5-2B | 2.27B | 4.2 GB | 4 | Q3_K_S |
| Qwen3-1.7B | 2.03B | 3.8 GB | 5 | Q5_0 |
| gemma-2-2b-it | 2.61B | 4.9 GB | 7 | F16 |

## The weight classes 🥊

A model competes **in its memory class only** — the class is decided by the cell's own measured footprint, and a model can **cut weight** to fight in a lower class: smaller weights quantization, cheaper KV caches, or a shorter context window all drop pounds. The picks below are measured cells, one champion per class.

### Under 1 GB — the featherweights

| model | best level | f16 size | best quant |
|---|---|---|---|
| **granite-4.0-350m** 🏆 | 2 | 0.7 GB | Q6_K |
| SmolLM2-360M-Instruct | 1 | 0.7 GB | Q4_1 |
| SmolLM2-135M-Instruct | 0 | 0.3 GB | Q3_K_S |
| gemma-3-270m-it | 0 | 0.5 GB | Q8_0 |

**The featherweight champion: granite-4.0-350m** — it keeps **Q6_K weights** while the others cut deeper, and the weights quant is nearly the whole game at the bottom of the roster.

### 1-2 GB — the lightweights

| model | best level | f16 size | best quant |
|---|---|---|---|
| **Qwen3.5-0.8B** 🏆 | 4 | 1.6 GB | Q4_1 |
| gemma-3-1b-it | 2 | 1.9 GB | Q5_0 |
| MiniCPM5-1B | 3 | 2.0 GB | Q4_1 |
| Falcon-H1-0.5B-Instruct | 2 | 1.0 GB | Q4_1 |

### 2-5 GB — the welterweights

| model | best level | f16 size | best quant |
|---|---|---|---|
| **gemma-2-2b-it** 🏆 | 7 | 4.9 GB | F16 |
| granite-3.1-2b-instruct | 6 | 4.7 GB | Q4_1 |
| Qwen3-1.7B | 5 | 3.8 GB | Q5_0 |
| Qwen2.5-0.5B-Instruct | 4 | 0.9 GB | Q3_K_S |

### 5-8 GB — the middleweights

| model | best level | f16 size | best quant |
|---|---|---|---|
| **Ministral-3-3B-Instruct-2512** 🏆 | 12 | 7.2 GB | Q4_K_S |
| granite-4.0-micro | 9 | 6.3 GB | Q4_1 |
| granite-4.1-3b | 8 | 6.3 GB | Q5_K_S |
| Llama-3.2-3B-Instruct | 2 | 6.0 GB | Q4_1 |

### 8 GB+ — the heavyweights (roster ceiling: 5.4B params)

| model | best level | f16 size | best quant |
|---|---|---|---|
| gemma-3n-E2B-it | not measured yet | 10.1 GB | — |
| gemma-4-e2b-it | 9 | 9.5 GB | Q4_1 |
| Apriel-5B-Instruct | not measured yet | 9.0 GB | — |

**The overall champion: Ministral-3-3B-Instruct-2512 at level 12.**

### How we ranked the field

One command measured the whole grid:

```
python3 full_benchmark.py --task exhaustive
```

- `--task exhaustive` — the exhaustive sweep: the full 64-model roster x 15 weight rungs = 960 pairs, each pair sweeping all 49 KV-ladder combinations (7 K quants x 7 V quants) = **47,040 candidates**. One chance per pair; no size gate — a candidate too large for the device fails at server launch and is recorded honestly as `server_failed`.
- Each candidate runs the chain exam level by level with a **flat 128 s timer per level**; the score is the highest level passed (the per-model best and the score frontier are tabulated in `md/exhaustive.md`).
- The exam instance is candidate-deterministic (same candidate = same exam), so re-runs continue the same exam instead of restarting it.

**The llama-server command the benchmark itself launched** for a candidate (reconstructed from the run's server log and launch code):

```
llama-server -m <model>-<rung>.gguf --port 8210 -lv 5 -c <context> --parallel 1 -fa on --cache-type-k <k> --cache-type-v <v>
```

- `-m <model>-<rung>.gguf` — the weights quant rung (the 15-rung ladder, F16 last). The study's central finding stands: **weights are the value axis** — spend memory on the highest weights quality that fits first.
- `-c <context>` — the context window the cell ran at.
- `--parallel 1` — one request slot: the whole machine serves one conversation. The benchmark measures exactly what a single reader gets.
- `-fa on --cache-type-k <k> --cache-type-v <v>` — flash attention plus the K/V cache quants being swept (the 7x7 KV ladder). Caches grow with context; quantizing them is where the memory goes.

## All results (per-model best level, t=128 s/level)

Every model of the 64-model roster, param-ascending, with its best measured level and the quant that achieved it (full table: `md/exhaustive.md`):

| model | params | f16 size | window | best level | best quant |
|---|---|---|---|---|---|
| SmolLM2-135M-Instruct | 0.135B | 0.3 GB | 8k | 0 | Q3_K_S |
| gemma-3-270m-it | 0.268B | 0.5 GB | 32k | 0 | Q8_0 |
| LFM2.5-230M | 0.230B | 0.4 GB | 128k | — | not measured |
| granite-4.0-350m | 0.352B | 0.7 GB | 32k | 2 | Q6_K |
| LFM2.5-350M | 0.354B | 0.7 GB | 128k | — | not measured |
| SmolLM2-360M-Instruct | 0.362B | 0.7 GB | 8k | 1 | Q4_1 |
| MiniCPM4-0.5B | 0.434B | 0.8 GB | 32k | 0 | Q6_K |
| Falcon-H1-0.5B-Instruct | 0.521B | 1.0 GB | 16k | 2 | Q4_1 |
| Hunyuan-0.5B-Instruct | 0.539B | 1.0 GB | 256k | −1 | Q2_K (time_limit) |
| Qwen2.5-0.5B-Instruct | 0.494B | 0.9 GB | 32k | 4 | Q3_K_S |
| Qwen3-0.6B | 0.752B | 1.4 GB | 40k | 2 | Q5_K_S |
| LFM2-700M | 0.742B | 1.4 GB | 128k | — | not measured |
| Qwen3.5-0.8B | 0.873B | 1.6 GB | 256k | 4 | Q4_1 |
| gemma-3-1b-it | 1.000B | 1.9 GB | 32k | 2 | Q5_0 |
| MiniCPM5-1B | 1.081B | 2.0 GB | 128k | 3 | Q4_1 |
| Llama-3.2-1B-Instruct | 1.236B | 2.3 GB | 128k | 2 | Q4_1 |
| MiniCPM-1B-sft | 1.360B | 2.5 GB | 4k | 3 | Q5_1 |
| LFM2.5-1.2B-Instruct | 1.170B | 2.2 GB | 128k | — | not measured |
| xLAM-2-1b-fc-r | 1.544B | 2.9 GB | 32k | 2 | Q5_1 |
| Qwen2.5-1.5B-Instruct | 1.544B | 2.9 GB | 32k | 3 | Q5_0 |
| Falcon-H1-1.5B-Instruct | 1.555B | 2.9 GB | 128k | — | not measured |
| Falcon3-1B-Instruct | 1.669B | 3.1 GB | 8k | — | not measured |
| LFM3-1.7B | 1.729B | 3.2 GB | 256k | — | not measured |
| SmolLM2-1.7B-Instruct | 1.711B | 3.2 GB | 8k | 2 | Q4_K_S |
| Hunyuan-1.8B-Instruct | 1.791B | 3.3 GB | 256k | — | not measured |
| internlm2.5-1.8B-Chat | 1.889B | 3.5 GB | 32k | — | not measured |
| Qwen3-1.7B | 2.032B | 3.8 GB | 40k | 5 | Q5_0 |
| Qwen3.5-2B | 2.274B | 4.2 GB | 256k | 4 | Q3_K_S |
| Qwen3-2B | 2.274B | 4.2 GB | 256k | 3 | Q3_K_M |
| MiniCPM5-2B | 2.517B | 4.7 GB | 128k | 1 | Q4_K_M |
| granite-3.1-2b-instruct | 2.534B | 4.7 GB | 128k | 6 | Q4_1 |
| granite-3.2-2b-instruct | 2.534B | 4.7 GB | 128k | 5 | Q4_K_S |
| granite-3.3-2b-instruct | 2.534B | 4.7 GB | 128k | 4 | Q4_K_M |
| gemma-2-2b-it | 2.614B | 4.9 GB | 8k | 7 | F16 |
| granite-3.0-2b-instruct | 2.634B | 4.9 GB | 4k | 6 | Q3_K_S |
| MiniCPM-2B-sft | 2.725B | 5.1 GB | 4k | 3 | Q4_0 |
| RWKV7-World-2.9B | 2.948B | 5.5 GB | 2k | 2 | Q4_0 |
| AI21-Jamba2-3B | 3.029B | 5.6 GB | 256k | — | not measured |
| SmolLM3-3B | 3.075B | 5.7 GB | 64k | 4 | Q5_1 |
| Qwen2.5-3B-Instruct | 3.086B | 5.7 GB | 32k | 4 | Q5_K_M |
| xLAM-2-3b-fc-r | 3.086B | 5.7 GB | 32k | — | not measured |
| Falcon-H1-3B-Instruct | 3.149B | 5.9 GB | 128k | — | not measured |
| Falcon3-3B-Instruct | 3.228B | 6.0 GB | 32k | — | not measured |
| AI21-Jamba-Reasoning-3B | 3.197B | 6.0 GB | 256k | −1 | Q2_K (time_limit) |
| Llama-3.2-3B-Instruct | 3.213B | 6.0 GB | 128k | 2 | Q4_1 |
| granite-4.0-micro | 3.403B | 6.3 GB | 128k | 9 | Q4_1 |
| granite-4.1-3b | 3.403B | 6.3 GB | 128k | 8 | Q5_K_S |
| granite-4.2-3b | 3.660B | 6.8 GB | 128k | 1 | Q4_1 |
| Phi-3-mini-4k-instruct | 3.821B | 7.1 GB | 4k | −1 | Q2_K (time_limit) |
| Phi-3.5-mini-instruct | 3.821B | 7.1 GB | 128k | −1 | Q2_K (time_limit) |
| phi-4-mini-instruct | 3.836B | 7.1 GB | 128k | −1 | Q2_K (time_limit) |
| Ministral-3-3B-Instruct-2512 | 3.849B | 7.2 GB | 256k | **12** | Q4_K_S |
| Qwen3-4B-Instruct-2507 | 4.022B | 7.5 GB | 256k | −1 | Q2_K (time_limit) |
| MiniCPM3-4B | 4.074B | 7.6 GB | 32k | −1 | Q2_K (time_limit) |
| gemma-3-4b-it | 4.300B | 8.0 GB | 128k | −1 | Q2_K (time_limit) |
| Qwen3.5-4B | 4.660B | 8.7 GB | 256k | −1 | Q2_K (time_limit) |
| Hunyuan-4B-Instruct | 4.222B | 7.9 GB | 256k | — | not measured |
| Apriel-5B-Instruct | 4.832B | 9.0 GB | 16k | — | not measured |
| gemma-4-e2b-it | 5.123B | 9.5 GB | 128k | 9 | Q4_1 |
| gemma-3n-E2B-it | 5.439B | 10.1 GB | 32k | — | not measured |

Models at −1 failed level 0 within the 128 s budget (time_limit) on every quant tried; models marked "not measured" are new roster entries the sweep has not reached yet. Full per-candidate evidence (answers, finish reasons, timings) is in `results/exhaustive/<model>/`; rejected and removed models are tracked in `md/rejected-models.md`.

**Memory numbers are the f16 footprint** from `md/models.md` (params x 2 bytes); the actual cell footprint is the weights quant plus the KV caches at the stated context — quantize weights first, KV second, per the ladder. **The score is the highest exam level passed** under the flat 128 s-per-level timer, on the same fixed chain corpus for every candidate, so levels compare directly across models and quants.
