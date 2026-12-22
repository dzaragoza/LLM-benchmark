# Pick your model

*Results from the exhaustive sweep (task `exhaustive`): the 64-model roster of `md/models.md` — every model x 15 weight-quant rungs x 49 KV-cache pairs = 47,040 candidates, each run against the chain exam with a flat 128 s per level. The score is the highest exam level passed. Full ledger: `md/exhaustive.md`, per-candidate logs: `results/exhaustive/`.*

Pick the **largest context size that fits your machine**. Bigger context means the model can work with longer documents without losing track of what was said at the beginning.

**You need ONE of the two options — never both.** An integrated GPU (iGPU) uses your system RAM; a dedicated GPU uses its own VRAM. If your machine has only an iGPU (most laptops), read the RAM lines. If it has a dedicated graphics card, read the VRAM line and ignore the bandwidth requirement.

## The winner

- **Model**: Ministral-3-3B-Instruct-2512 — Q4_K_S weights, q5_0 K cache, q4_1 V cache
- **Context**: 262,144 tokens (256k)
- **Score**: level 12 — the highest of the field (`md/exhaustive.md` frontier)
- **Memory reported by llama-server's census** (`-lv 5` memory breakdown): 11,008 MiB self on device (1,950 model + 8,736 context + 322 compute) at that cell

Run it yourself:

```
llama-server -m Ministral-3-3B-Instruct-2512-Q4_K_S.gguf -c 262144 --cache-type-k q5_0 --cache-type-v q4_1 -fa on --parallel 1
```

## Memory tiers (dyadic, from llama-server's reported memory)

Tiers are powers of two of the footprint llama-server reports in its memory census. A model files into the smallest tier that holds its **f16** size (the F16 rung, from `md/models.md`); a quantized cut always fits a lower tier — spend memory on the highest weights quant that fits first, KV second.

| tier | holds f16 up to | models (params, best level) |
|---|---|---|
| **512 MiB** | 0.5 GB | SmolLM2-135M-Instruct (0.135B, 0), gemma-3-270m-it (0.268B, 0), LFM2.5-230M (0.230B, —) |
| **1 GiB** | 1.0 GB | granite-4.0-350m (0.35B, 2), LFM2.5-350M (0.35B, —), SmolLM2-360M-Instruct (0.36B, 1), MiniCPM4-0.5B (0.43B, 0), Qwen2.5-0.5B-Instruct (0.49B, 4), Falcon-H1-0.5B-Instruct (0.52B, 2), Hunyuan-0.5B-Instruct (0.54B, −1) |
| **2 GiB** | 2.0 GB | Qwen3-0.6B (0.75B, 2), LFM2-700M (0.74B, —), Qwen3.5-0.8B (0.87B, 4), gemma-3-1b-it (1.0B, 2), MiniCPM5-1B (1.08B, 3), LFM2.5-1.2B-Instruct (1.17B, —), Llama-3.2-1B-Instruct (1.24B, 2), MiniCPM-1B-sft (1.36B, 3), xLAM-2-1b-fc-r (1.54B, 2), Qwen2.5-1.5B-Instruct (1.54B, 3), Falcon-H1-1.5B-Instruct (1.56B, —), Falcon3-1B-Instruct (1.67B, —), LFM3-1.7B (1.73B, —), SmolLM2-1.7B-Instruct (1.71B, 2), Hunyuan-1.8B-Instruct (1.79B, —), internlm2.5-1.8B-Chat (1.89B, —) |
| **4 GiB** | 4.0 GB | Qwen3-1.7B (2.03B, 5), Qwen3.5-2B (2.27B, 4), Qwen3-2B (2.27B, 3), MiniCPM5-2B (2.52B, 1), granite-3.1-2b-instruct (2.53B, 6), granite-3.2-2b-instruct (2.53B, 5), granite-3.3-2b-instruct (2.53B, 4), gemma-2-2b-it (2.61B, 7), granite-3.0-2b-instruct (2.63B, 6), MiniCPM-2B-sft (2.73B, 3), RWKV7-World-2.9B (2.95B, 2), AI21-Jamba2-3B (3.03B, —), SmolLM3-3B (3.08B, 4), Qwen2.5-3B-Instruct (3.09B, 4), xLAM-2-3b-fc-r (3.09B, —), Falcon-H1-3B-Instruct (3.15B, —), Falcon3-3B-Instruct (3.23B, —), AI21-Jamba-Reasoning-3B (3.20B, −1), Llama-3.2-3B-Instruct (3.21B, 2) |
| **8 GiB** | 8.0 GB | granite-4.0-micro (3.40B, 9), granite-4.1-3b (3.40B, 8), granite-4.2-3b (3.66B, 1), Phi-3-mini-4k-instruct (3.82B, −1), Phi-3.5-mini-instruct (3.82B, −1), phi-4-mini-instruct (3.84B, −1), **Ministral-3-3B-Instruct-2512 (3.85B, 12)**, Qwen3-4B-Instruct-2507 (4.02B, −1), MiniCPM3-4B (4.07B, −1), Hunyuan-4B-Instruct (4.22B, —), gemma-3-4b-it (4.30B, −1), Qwen3.5-4B (4.66B, −1), Apriel-5B-Instruct (4.83B, —) |
| **16 GiB** | 16 GB | gemma-4-e2b-it (5.12B, 9), gemma-3n-E2B-it (5.44B, —) |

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
