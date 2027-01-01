# analysis.md — insights from the exhaustive scores

Dataset: the 64-model roster of `md/models.md`, best score per model from
`md/exhaustive.md`, reported memory from each best cell's llama-server `-lv 4`
census, release date = HF repo `createdAt`. Sections 1–3 use the earlier
52-model dataset; later anchors, including Hunyuan-1.8B-Instruct, are reported
separately in section 4 rather than silently changing those tables. Models
scoring -1 remain excluded.

## Linear difficulty correlations

Sections 1–3 use `D = 2^score`, difficulty relative to level 0:
`D = 1, 2, 4, 8, …, 4096` for scores `0, 1, 2, 3, …, 12`. No other score
transformation is used in those sections. Section 4 separately reports the
predictor's native score-unit match.

In sections 1–3, Pearson r is calculated between each factor and linear
difficulty D. The leave-one-out (LOO) range recomputes r after removing each
model in turn; it is a sensitivity range, not a confidence interval. All numeric registry fields
were scanned. Fields duplicating roster params/window and fields with fewer
than eight included models were omitted. These are exploratory, unadjusted
correlations, not causal estimates.

## 1. Correlations with linear difficulty

| factor | n | Pearson r with D | LOO r range | reading |
|---|---:|---:|---:|---|
| width/depth (hidden/layers) | 26 | 0.601 | 0.023–0.660 | highest r, but frontier-driven |
| window × params | 52 | 0.553 | 0.446–0.605 | moderate and stable |
| params per layer | 26 | 0.539 | 0.533–0.569 | moderate; most stable |
| hidden size | 26 | 0.448 | 0.245–0.477 | moderate but sensitive |
| RoPE theta | 18 | 0.446 | 0.321–0.519 | moderate; smaller sample |
| params (B) | 52 | 0.335 | 0.324–0.554 | weak to moderate |
| training window | 52 | 0.319 | 0.145–0.344 | weak |
| reported memory of best cell (GiB) | 52 | 0.255 | 0.191–0.493 | weak and confounded |
| FFN intermediate size | 26 | 0.234 | 0.156–0.270 | weak |
| attention heads | 26 | 0.212 | 0.196–0.245 | weak |
| layers × log10(params) | 26 | 0.185 | 0.172–0.461 | weak but sensitive |
| release date | 52 | 0.132 | 0.118–0.174 | very weak |
| KV attention heads | 26 | 0.005 | -0.084–0.059 | no association |
| GQA ratio (heads/kv-heads) | 26 | -0.056 | -0.071–0.063 | no association |
| layers | 26 | -0.145 | -0.163–0.237 | sign unstable |
| head dimension | 8 | -0.234 | -0.300–0.481 | unreliable; only 8 models |

Findings:

- **Window × params and params per layer are the most defensible positive
  associations.** Their LOO ranges are 0.446–0.605 and 0.533–0.569 respectively.
- **Width/depth is not robust despite having the highest full-sample r.**
  Removing Ministral-3-3B-Instruct-2512 lowers its r from 0.601 to 0.023.
- **Params alone have a positive but modest association** (r = 0.335).
  Removing Ministral raises r to 0.554, so that frontier result suppresses
  rather than creates the parameter correlation.
- Hidden size and RoPE theta show moderate associations in smaller subsets.
  Memory remains confounded by params, context, and quant/KV choice. Release
  date, KV heads, and GQA ratio show no useful association; layer count and
  head dimension change sign under LOO.

## 2. Linear difficulty by parameter band

| params | n | mean D | median D | max D |
|---|---:|---:|---:|---:|
| 0–0.6B | 11 | 3.91 | 2 | 16 |
| 0.6–1.2B | 7 | 5.14 | 4 | 16 |
| 1.2–2.2B | 11 | 8.09 | 4 | 32 |
| 2.2–3.2B | 17 | 40.41 | 16 | 256 |
| 3.2–4.2B | 5 | 974.00 | 256 | 4096 |
| 4.2–5.2B | 1 | 512.00 | 512 | 512 |

Mean D rises through the 3.2–4.2B band, then falls in the one-model 4.2–5.2B
band; that drop is not evidence of a reverse size trend. In the 3.2–4.2B band,
removing the single `D = 4096` result lowers mean D from 974.00 to 193.50
and median D from 256 to 130.

## 3. Largest negative residuals from a linear parameter fit

A direct least-squares fit to linear difficulty gives:

```text
predicted D = -185.598 + 163.201 × params(B)
residual D  = actual D - predicted D
```

| model | params (B) | actual D | predicted D | residual D |
|---|---:|---:|---:|---:|
| granite-4.2-3b | 3.660 | 2 | 411.72 | -409.72 |
| Llama-3.2-3B-Instruct | 3.213 | 4 | 338.77 | -334.77 |
| xLAM-2-3b-fc-r | 3.086 | 8 | 318.04 | -310.04 |
| AI21-Jamba2-3B | 3.029 | 1 | 308.74 | -307.74 |

The negative intercept and zero crossing at 1.137B params make this fit
unsuitable for prediction. The table is only a descriptive residual ranking
on the requested linear scale, with substantial leverage from the frontier.

## 4. Predictor match

The predictor targets score, so this section uses score units rather than D.
The backtest rows are nested held-out predictions from the 52-label snapshot,
not in-sample fits. Exact match rounds the continuous prediction to the nearest
integer; within ±1 and ±2 use the unrounded absolute error. Pearson r here is
between actual and predicted score, not D.

| holdout | n | score MAE | exact rounded match | within ±1 | within ±2 | Pearson r (score) | interval coverage |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| leave one model out | 52 | 1.621 | 17.3% | 44.2% | 73.1% | 0.609 | 75% |
| forward by HF creation date | 32 | 1.810 | 21.9% | 34.4% | 68.8% | 0.622 | 75% |
| leave one owner out | 52 | 1.665 | 15.4% | 36.5% | 71.2% | 0.602 | 81% |

The match shows a moderate linear association but weak exact individual
predictions: only 15–22% are exact after rounding, although 69–73% land within
two levels. These are retrospective backtests, not prospective validation.

The largest leave-one-out misses show where the match breaks down:

| model | actual score | predicted score | absolute error |
| --- | ---: | ---: | ---: |
| Ministral-3-3B-Instruct-2512 | 12 | 5.554 | 6.446 |
| granite-4.2-3b | 1 | 6.073 | 5.073 |
| AI21-Jamba2-3B | 0 | 5.009 | 5.009 |
| granite-4.0-micro | 9 | 5.172 | 3.828 |

### New pre-run anchor: Hunyuan-1.8B-Instruct

The frozen prediction output predates ledger commit `d13503474`, which added
this observed result. It therefore provides a separate prospective check rather
than another row in the older backtests.

| model | frozen score | rounded | observed | absolute error | frozen empirical interval | observed in interval? |
| --- | ---: | ---: | ---: | ---: | ---: | --- |
| Hunyuan-1.8B-Instruct | 2.995841 | 3 | 1 | 1.995841 | 0.533435–5.846099 | yes |

The rounded prediction missed by two levels; the unrounded error is 1.995841,
so it is within ±2 but not exact. The observed score is inside the empirical
interval. One anchor cannot validate the predictor, but it is a real calibration
point and shows overprediction for this model.

## brainstorm

This section is an exploratory analysis of the current 53 nonnegative labels
(11 unmeasured roster models excluded), not a refit of sections 1–4. High means
score >=5 (11 models, 20.8%); frontier means score >=8 (5 models, 9.4%). The
target is the highest observed score. Traits come from roster/Hugging Face
metadata and the new lineage annotations; quant, KV, timing, and memory are
excluded. Current metadata and lineage can postdate older labels, so these are
hypotheses, not prospective validation or causal estimates.

### Percentile profile

IQR is the middle 50% of the high-scoring group. Roster percentile shows where
the high group's median sits among all scored models with that trait. Spearman
r is a rank correlation: positive values mean larger trait values tend to come
with higher scores. LOO ranges recompute r after removing each model in turn;
they are sensitivity ranges, not confidence intervals.

| trait | n | all median (IQR) | high median (IQR) | high median percentile | high rate bottom -> top quartile | Spearman r (LOO range) |
|---|---:|---|---|---:|---|---|
| parameters (B) | 53 | 1.71 (0.87–2.70) | 3.10 (2.57–3.40) | 86.8th | 0/14 -> 6/14 (0% -> 42.9%) | 0.607 (0.583–0.657) |
| context window (tokens) | 53 | 65,536 (16,384–131,072) | 131,072 (84,480–131,072) | 86.8th | 2/14 -> 7/21 (14.3% -> 33.3%) | 0.317 (0.282–0.375) |
| log2(params) × log2(window) | 53 | 10.83 (−3.52–22.80) | 27.69 (20.41–30.04) | 84.9th | 0/14 -> 8/16 (0% -> 50.0%) | 0.593 (0.568–0.655) |
| parameters per layer (B/layer) | 47 | 0.0648 (0.0316–0.0857) | 0.0851 (0.0675–0.0980) | 70.2nd | 0/12 -> 4/13 (0% -> 30.8%) | 0.401 (0.361–0.470) |
| layers | 47 | 28 (24–36) | 37.5 (32–40) | 78.7th | 0/18 -> 5/14 (0% -> 35.7%) | 0.419 (0.388–0.472) |

Bottom and top quartiles use available cases and include ties. The interaction
has arbitrary log units and is mostly a compact size/context summary: window
alone is weaker, and short-context models also score highly. The parameter
pattern persists across definitions of high: top-versus-bottom quartile rates
are 57.1% versus 14.3% for score >=4, 42.9% versus 0% for score >=5, and 35.7%
versus 0% for score >=8.

### Frontier and threshold hypotheses

- No scored model below 2B reached high; all 11 high scorers have at least
  2.032B parameters. This is an observed boundary in this ledger, not a law.
- All five frontier models have at least 3.149B parameters and a window of at
  least 131,072 tokens. A rule of >=3B and >=131,072 selects eight models: all
  five frontier models plus AI21-Jamba2-3B (0), Llama-3.2-3B-Instruct (2), and
  granite-4.2-3b (1). Its same-data frontier precision is 5/8 = 62.5% and
  recall is 5/5 = 100%, but the threshold was chosen after seeing labels and
  only eight models satisfy it; this is not validated performance.
- Leave-one-out top-quartile checks are modest: the parameter rule has recall
  6/11 and precision 6/14; the interaction rule has recall 6/11 and precision
  6/13. These traits enrich a candidate pool but do not reliably identify
  individual high scorers.

### Lineage and family observations

- Documented distillation (`D: yes`) has a high-score rate of 3/12 = 25%,
  versus 8/40 = 20% for `D: ND`; frontier rates are 1/12 = 8.3% versus 4/40 =
  10%. One same-size/no-larger row is outside that comparison. `ND` means not
  documented, not “not distilled,” so this is not evidence of no effect.
- Post-training cannot be compared meaningfully in this roster: 51/53 scored
  models are `PT: yes`. All high scorers are post-trained, but nearly all other
  scored models are too. Pre and post distillation each have 1/5 high scorers;
  pre+post has 1/2, which is too small to interpret.
- Teacher-size correlation remains unreliable: only four measured models have
  one unambiguous numeric larger teacher. Multiple or undisclosed teachers must
  not be assigned invented sizes.
- Granite is overrepresented among high scorers: 6/9 overall, 6/8 among 2–4B
  models versus 4/15 for other owners combined, and 6/11 of the high group.
  Within Granite, however, the parameter–score Spearman r is only 0.258, and
  the earlier 52-label backtests did not show a reliable improvement from
  richer metadata. Treat this as a family/recipe hypothesis, not an owner rule.
- Release date, KV heads, GQA ratio, FFN ratio, and available code/tool flags
  showed no useful positive pattern. Core architecture data are missing for
  6/53 models and RoPE theta for 10/53; small flag subsets are not reliable.

### Candidate traits for prospective tests

1. Parameters — the strongest and most stable simple trait.
2. Parameters × context window — useful enrichment, but not independent of size.
3. Parameters per layer and layer count — secondary architectural hypotheses.
4. Family/recipe indicators, especially Granite — test separately from size.
5. Distillation stage and teacher size — retain as missing-aware hypotheses.

Many traits were scanned, so the largest differences are especially vulnerable
to chance and confounding. Freeze metadata and thresholds before new benchmark
runs and evaluate them on genuinely unseen models; do not retune after seeing
labels. The earlier 52-label backtests favored the simple parameter model over
richer feature sets, so adding many traits now would risk overfitting.
