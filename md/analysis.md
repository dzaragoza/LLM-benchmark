# analysis.md — insights from the exhaustive scores

Dataset: the 64-model roster of `md/models.md`, best score per model from
`md/exhaustive.md`, reported memory from each best cell's llama-server `-lv 4`
census, release date = HF repo `createdAt`. Only the 52 roster models with a
measured best score ≥ 0 are included; unmeasured models and models scoring -1
are excluded from every table, correlation, and conclusion.

## 1. What correlates with a high score?

| factor | n | Pearson r | Spearman ρ | verdict |
|---|---:|---:|---:|---|
| **params (B)** | 52 | **0.661** | **0.614** | strong — the dominant factor |
| reported memory of best cell (GiB) | 52 | 0.365 | 0.593 | moderate, but confounded by params, context, and quant/KV choice |
| release date | 52 | 0.026 | -0.066 | **none** — newer is not better on this exam |

Mean best score by parameter band (included models):

| params | n | mean score | max |
|---|---:|---:|---:|
| 0–0.6B | 11 | 1.18 | 4 |
| 0.6–1.2B | 7 | 1.71 | 4 |
| 1.2–2.2B | 11 | 2.36 | 5 |
| 2.2–3.2B | 17 | 4.06 | 8 |
| 3.2–4.2B | 5 | 6.40 | 12 |
| 4.2–5.2B | 1 | 9.00 | 9 |

Insights:

- **Size is the strongest single predictor** (Spearman 0.614), and mean score
  rises across the bands. The 4.2–5.2B band has only one model; within
  2.2–3.2B scores span 0 to 8, so family/training quality matters on top of size.
- **Memory is confounded, not a causal lever** (r = 0.365, ρ = 0.593): the best
  cell's memory reflects weights, context, and quant/KV choice as well as params.
  Hunyuan-0.5B's best cell reports 18.96 GiB but scores 2; Ministral-3-3B reports
  10.75 GiB and scores 12.
- **Release date shows no association** (r = 0.026, ρ = -0.066): a 2024 model
  (Qwen2.5-0.5B, score 4) beats several 2026 models. Post-training recipe and
  size dominate, not vintage.
- Multiple factors: score ≈ size + family quality + stopping behavior. A model
  can answer correctly but lose a level by generating past the flat 128 s budget.

### Extended factor scan (no memory; arch data from `etc/registry_data.json`)

Pearson r / Spearman ρ of best score vs each factor, using only the included
models. The `n` column shows feature availability; architecture details are
available for 26 of the 52 models, so treat those rows as exploratory.

| factor | n | Pearson r | Spearman ρ |
|---|---:|---:|---:|
| **params (B)** | 52 | **0.661** | **0.614** |
| training window | 52 | 0.269 | 0.300 |
| window × params | 52 | 0.530 | 0.466 |
| layers | 26 | 0.147 | 0.174 |
| layers × log10(params) | 26 | 0.497 | 0.473 |
| hidden size | 26 | 0.447 | 0.318 |
| width/depth (hidden/layers) | 26 | 0.350 | 0.230 |
| params per layer | 26 | 0.603 | 0.436 |
| attention heads | 26 | 0.302 | 0.173 |
| GQA ratio (heads/kv-heads) | 26 | -0.215 | -0.067 |
| FFN intermediate size | 26 | 0.378 | 0.412 |

Takeaways: params remains the strongest single predictor. Training window has
a weak positive association alone and a moderate one when combined with params.
Among the architecture subset, params per layer has the highest Pearson r
(0.603), while layers × log10(params) has the highest Spearman ρ (0.473). Raw
layer count and width/depth have weak rank correlations, and GQA ratio is
slightly negative; no architecture ratio dominates across both measures.
