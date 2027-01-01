# analysis.md — insights from the exhaustive scores

Dataset: the 64-model roster of `md/models.md`, best score per model from
`md/exhaustive.md`, reported memory from each best cell's llama-server `-lv 4`
census, release date = HF repo `createdAt`. Only the 52 roster models with a
measured best score ≥ 0 are included; unmeasured models and models scoring -1
are excluded from every table, correlation, and conclusion.

## Linear difficulty only

Every statistic below uses `D = 2^score`, difficulty relative to level 0:
`D = 1, 2, 4, 8, …, 4096` for scores `0, 1, 2, 3, …, 12`. No other score
transformation is used.

Pearson r is calculated between each factor and linear difficulty D. The
leave-one-out (LOO) range recomputes r after removing each model in turn; it is
a sensitivity range, not a confidence interval. All numeric registry fields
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
