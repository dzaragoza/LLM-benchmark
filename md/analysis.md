# analysis.md — insights from the exhaustive scores

Dataset: the 64-model roster of `md/models.md`, best score per model from
`md/exhaustive.md`, reported memory from each best cell's llama-server `-lv 4`
census, release date = HF repo `createdAt`. Only the 52 roster models with a
measured best score ≥ 0 are included; unmeasured models and models scoring -1
are excluded from every table, correlation, and conclusion.

## Score means exponential difficulty

Let `D = 2^score` be difficulty relative to level 0. Thus score 0 means `D = 1`,
score 1 means `D = 2`, score 2 means `D = 4`, and score 12 means `D = 4096`.
Each additional level is twice as difficult as the previous one.

The two Pearson columns below therefore answer different questions:

- **Pearson r (score)** correlates the factor with `log2(D)`: equal steps in
  score have equal weight.
- **Pearson r (D)** correlates the factor with linear difficulty `2^score`:
  higher levels have exponentially more weight.
- **Spearman ρ is unchanged** by this transformation because `2^score` is
  strictly monotonic; it is shown only once.

Linear-difficulty Pearson and arithmetic mean difficulty are dominated by the
highest scores. In particular, Ministral-3-3B-Instruct-2512's score 12 contributes
4096 times level-0 difficulty, so those columns describe sensitivity to the
frontier as much as a typical model.

## 1. What correlates with a high score?

| factor | n | Pearson r (score = log2 D) | Pearson r (D = 2^score) | Spearman ρ |
|---|---:|---:|---:|---:|
| **params (B)** | 52 | **0.654** | **0.335** | **0.605** |
| reported memory of best cell (GiB) | 52 | 0.427 | 0.255 | 0.616 |
| release date | 52 | 0.028 | 0.132 | -0.058 |

Best-score difficulty by parameter band (included models):

| params | n | mean score | geometric mean D = 2^mean score | arithmetic mean D = mean(2^score) | max score |
|---|---:|---:|---:|---:|---:|
| 0–0.6B | 11 | 1.27 | 2.42 | 3.91 | 4 |
| 0.6–1.2B | 7 | 1.71 | 3.28 | 5.14 | 4 |
| 1.2–2.2B | 11 | 2.36 | 5.15 | 8.09 | 5 |
| 2.2–3.2B | 17 | 4.06 | 16.67 | 40.41 | 8 |
| 3.2–4.2B | 5 | 6.40 | 84.45 | 974.00 | 12 |
| 4.2–5.2B | 1 | 9.00 | 512.00 | 512.00 | 9 |

The geometric mean is the exponential of the mean score and preserves the
band-level trend. The arithmetic mean is the actual mean of `2^score`; it is
much more sensitive to one exceptional result. The 974.00 arithmetic mean in
the 3.2–4.2B band is dominated by the single score-12 result (D = 4096), and
its drop to 512.00 in the one-model 4.2–5.2B band must not be read as a reverse
size trend.

Insights:

- **On the log2-difficulty scale, size is the strongest of the three main
  factors** (Pearson 0.654). Mean score and geometric mean difficulty rise
  across the bands. The 4.2–5.2B band has only one model; within 2.2–3.2B
  scores span 0 to 8, so family/training quality matters on top of size.
- **On linear difficulty, the parameter association is much weaker**
  (Pearson 0.335), showing that the raw-score correlation should not be
  interpreted as a correlation with `2^score`.
- **Memory is confounded, not a causal lever** (score r = 0.427, D r = 0.255,
  ρ = 0.616): the best cell's memory reflects weights, context, and quant/KV
  choice as well as params. Hunyuan-0.5B's best cell reports 7.40 GiB but
  scores 3; Ministral-3-3B reports 10.75 GiB and scores 12.
- **Release date shows no robust association** (score r = 0.028, D r = 0.132,
  ρ = -0.058): a 2024 model (Qwen2.5-0.5B, score 4) beats several 2026 models.
  Post-training recipe and size matter more than vintage.
- Multiple factors: score ≈ size + family quality + stopping behavior. A model
  can answer correctly but lose a level by generating past the flat 128 s budget.

### Extended factor scan (no memory; arch data from `etc/registry_data.json`)

Both Pearson forms and Spearman ρ are shown for each factor, using only the
included models. The `n` column shows feature availability; architecture details
are available for 26 of the 52 models, so treat those rows as exploratory.

| factor | n | Pearson r (score = log2 D) | Pearson r (D = 2^score) | Spearman ρ |
|---|---:|---:|---:|---:|
| params (B) | 52 | 0.654 | 0.335 | 0.605 |
| training window | 52 | 0.285 | 0.319 | 0.319 |
| window × params | 52 | 0.530 | 0.553 | 0.470 |
| layers | 26 | 0.147 | -0.145 | 0.174 |
| layers × log10(params) | 26 | 0.497 | 0.185 | 0.473 |
| hidden size | 26 | 0.447 | 0.448 | 0.318 |
| width/depth (hidden/layers) | 26 | 0.350 | 0.601 | 0.230 |
| params per layer | 26 | 0.603 | 0.539 | 0.436 |
| attention heads | 26 | 0.302 | 0.212 | 0.173 |
| GQA ratio (heads/kv-heads) | 26 | -0.215 | -0.056 | -0.067 |
| FFN intermediate size | 26 | 0.378 | 0.234 | 0.412 |

Takeaways:

- On log2 difficulty, params per layer has the highest architecture-subset
  Pearson r (0.603), while layers × log10(params) has the highest Spearman ρ
  (0.473). Training window alone is weak; window × params is moderate.
- On linear difficulty, width/depth has the largest architecture-subset Pearson
  r (0.601), followed by params per layer (0.539); window × params is 0.553
  across all 52 models. But width/depth's Spearman ρ is only 0.230, so its high
  linear Pearson is likely frontier-sensitive rather than a robust ranking.
- Raw layer count changes from +0.147 on score to -0.145 on D, and GQA ratio
  remains slightly negative. No architecture ratio dominates across both
  Pearson scales and Spearman ρ.

## 2. Largest negative residuals, expressed as difficulty

For a stable multiplicative comparison, fit score (that is, log2 difficulty)
against parameter count:

```text
predicted score = 0.305281 + 1.500983 × params(B)
predicted D     = 2^predicted score
```

The residual is `actual score - predicted score`; `2^residual` is the ratio of
actual to predicted difficulty. A ratio of 0.035 means the model handles about
3.5% of the expected difficulty, or about 1/29 of the predicted difficulty.

| model | params (B) | actual score | actual D | predicted D | residual score | actual / predicted D |
|---|---:|---:|---:|---:|---:|---:|
| AI21-Jamba2-3B | 3.029 | 0 | 1 | 28.88 | -4.852 | 0.0346 (1/28.9) |
| granite-4.2-3b | 3.660 | 1 | 2 | 55.67 | -4.799 | 0.0359 (1/27.8) |
| Llama-3.2-3B-Instruct | 3.213 | 2 | 4 | 34.97 | -3.128 | 0.1144 (1/8.7) |
| MiniCPM5-2B | 2.517 | 1 | 2 | 16.95 | -3.083 | 0.1180 (1/8.5) |

This ranking is identical to ranking raw-score residuals because `2^residual`
is monotonic; the ratio column supplies the exponential interpretation. A
direct least-squares fit to linear D is not used for this table: the score-12
observation has extreme leverage and makes that fit unstable.
