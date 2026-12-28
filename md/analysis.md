# analysis.md — insights from the exhaustive scores

Dataset: the 64-model roster of `md/models.md`, best score per model from
`md/exhaustive.md`, reported memory from each best cell's llama-server `-lv 5`
census, release date = HF repo `createdAt`. 43 of 51 scored models are
measured so far (8 still "—"); correlations use the 43 with score ≥ 0.

## 1. What correlates with a high score?

| factor | Pearson r | Spearman ρ | verdict |
|---|---|---|---|
| **params (B)** | **0.664** | **0.724** | strong — the dominant factor |
| reported memory of best cell (GiB) | 0.726 | — | strong, but confounded: memory ≈ f(params, context length) |
| release date | 0.05 | -0.03 | **none** — newer is not better on this exam |

Mean best score by parameter band (measured models):

| params | n | mean score | max |
|---|---|---|---|
| 0–0.6B | 10 | 1.10 | 4 |
| 0.6–1.2B | 7 | 1.71 | 4 |
| 1.2–2.2B | 10 | 2.30 | 5 |
| 2.2–3.2B | 11 | 4.27 | 7 |
| 3.2–4.2B | 5 | 6.40 | 12 |

Insights:

- **Size is the strongest single predictor** (Spearman 0.72), and the
  trend is monotone across bands — but with big within-band spread
  (e.g. 2.2–3.2B spans 1 to 7), so family/training quality matters a lot
  on top of size.
- **Memory correlates even higher (0.73) but is not independent**: the best
  cell's memory is mostly the weights plus the 128k–256k context the exam
  needs, i.e. it's a second proxy for params. It does *not* mean "more RAM
  buys score" — a small model at F16 with 256k context uses more memory
  than a bigger model at Q4 with 4k context but scores far less.
- **Release date is irrelevant** (r ≈ 0): a 2024 model (Qwen2.5-0.5B,
  score 4) beats several 2026 models. On this chain exam, post-training
  recipe and size dominate, not vintage.
- Multiple factors: score ≈ size + family quality + stopping behavior.
  Several capable models lose levels purely by rambling past the flat 128 s
  budget (see granite-4.2-3b: 695/768 level-0 cells time_limit).

### Extended factor scan (no memory; arch data from `etc/registry_data.json`)

Pearson r / Spearman ρ of best score vs each factor — all 53 scored models,
and the 44 with score ≥ 0 (arch-detail features only available for 30/24 of
them, so treat those with care):

| factor | r (all) | ρ (all) | r (≥0) | ρ (≥0) |
|---|---|---|---|---|
| **params (B)** | 0.30 | 0.32 | **0.66** | **0.73** |
| training window | 0.14 | 0.15 | 0.38 | 0.43 |
| window × params | 0.27 | 0.23 | **0.61** | 0.55 |
| layers | -0.10 | 0.07 | 0.11 | 0.21 |
| layers × log10(params) | 0.21 | 0.28 | 0.55 | 0.66 |
| hidden size | 0.04 | 0.03 | 0.63 | 0.62 |
| width/depth (hidden/layers) | 0.34 | 0.38 | 0.62 | **0.70** |
| params per layer | -0.06 | -0.17 | -0.15 | -0.17 |
| attention heads | 0.16 | 0.10 | 0.44 | 0.46 |
| GQA ratio (heads/kv-heads) | 0.35 | 0.47 | 0.35 | 0.58 |
| FFN intermediate size | 0.25 | 0.19 | 0.48 | 0.59 |

Takeaways: params remains the strongest single predictor; **training window
helps on its own (r≈0.4) and combined with params (r≈0.6)** — expected, since
a bigger window avoids frontier truncation. Among pure architecture details,
**width/depth ratio** (wide-and-shallow beats narrow-and-deep at fixed size,
ρ≈0.7) and **hidden size** (r≈0.6) correlate positively, while raw **layer
count is flat** and **params-per-layer is slightly negative** — i.e. at a
fixed parameter budget, fewer wider layers score better on this exam.

## 2. Roster models with max score = -1 — why they could not score at all

| model | params | reason (evidence in `results/exhaustive/<model>/`) |
|---|---|---|
| SmolLM-135M-Instruct | 0.135B | Capability floor + format: 506/739 level-0 cells end `length` looping (repeating tokens/code fragments), 233 `stop` with wrong answers; 2k window also truncates at the frontier. Gen-2 sibling SmolLM2-135M caps at 0 for the same reason. |
| Hunyuan-0.5B-Instruct | 0.539B | `time_limit` on **all 735 cells** — verbose self-correction (`</answer></answer>```` loops) never finishes within 128 s at level 0. |
| Hunyuan-1.8B-Instruct | 1.791B | `time_limit` on 595/595 level-0 cells — answers correctly inside `<answer>` tags but keeps generating duplicates past the budget. |
| granite-4.0-1b | 1.632B | Degenerate output from token 1 on every rung incl. F16 (backslash/word-salad, 319 time_limit + 35 garbage stops, 0 passes). Same arch/template/launch as working 4.x siblings; conversion carries all scaling kvs — checkpoint-specific failure. |
| Qwen3-4B-Instruct-2507 | 4.022B | `time_limit` at level 0 on all quants (verbose rambling past the 128 s budget). |
| Phi-3-mini-4k-instruct | 3.821B | `time_limit` at level 0 on all quants (4k window also truncates at the frontier). |
| Phi-3.5-mini-instruct | 3.821B | `time_limit` at level 0 on all quants. |
| phi-4-mini-instruct | 3.836B | `time_limit` at level 0 on all quants. |

Common threads for the -1 group: (a) **verbosity under a flat per-level
timer** (Hunyuan ×2, Phi ×3, Jamba-Reasoning) — the model can often produce
the right answer but not inside 128 s; (b) **capability floor** at ≤0.5B
(SmolLM-135M); (c) **broken generation from a specific checkpoint**
(granite-4.0-1b). AI21-Jamba-Reasoning-3B is no longer rostered: rule 2 now requires a reasoning off switch, which it lacks (measured -1 confirmed this). LFM3-1.7B is not in this table: it is a rule-5 launch
failure (Lfm3ForCausalLM unsupported by pinned llama.cpp), not a measured
-1.
