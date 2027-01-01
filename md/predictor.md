# Score predictor

`predictor.py` estimates the highest **observed** score for a model across the
quant/KV cells already tested in `md/exhaustive.md`. It does not predict which
quant or KV cache to use, memory consumption, or a theoretical maximum that the
benchmark has not measured.

The output is a continuous estimate, a rounded score estimate, and an empirical
interval. The interval describes past prediction errors; it is not a guarantee.

## What the numbers mean

The primary error metric is **score MAE**: the average absolute miss in score
levels. An MAE of 1.8 means a typical miss of about 1.8 levels, not 1.8 percent
and not a factor of 1.8. Difficulty (`2^score`) is reported secondarily because
one frontier result can dominate it.

The metadata snapshot has 64 roster models. The backtests below are the frozen
pre-swap results: they used the 52 nonnegative labels available at predictor
creation (12 were unmeasured then). The current roster snapshot has 52
nonnegative labels, 9 unmeasured models, and 3 negative labels. The latest
roster swap changed the labeled and unmeasured sets, so a fresh backtest will
not reproduce the frozen table. Newer anchors are tracked in
[analysis.md](analysis.md#4-predictor-match). Negative labels are excluded from
fitting. The target is the ledger's per-model
maximum, not a claim that every possible quant/KV cell has already been tried.

## Data boundary

Features come only from the roster and public Hugging Face metadata snapshot:

- parameter count and context window from `md/models.md`;
- architecture fields from `config.json`, with registry fallback;
- public API creation date, owner, tags, license, pipeline, and library;
- a strict model-card whitelist for license, language, datasets, base-model
  presence, pipeline, and library.

Labels and benchmark-derived fields are never features. Excluded inputs include
scores/results, quant and KV choices, memory, timing, downloads, likes,
`lastModified`, and model-card benchmark metrics. The snapshot stores metadata
separately from the ledger so fitting cannot accidentally read a label as a
feature.

Coverage is explicit: 57/64 models have core architecture fields and head
dimension, 56/64 have intermediate size, and 51/64 have RoPE theta. Public
configs remain unavailable for `gemma-3-270m-it` and `gemma-2b-it`; their
predictions carry warnings. Provide those `config.json` contents or make them
publicly readable to improve coverage.

## Validation and current limits

These backtests use the 52 labels available at predictor creation and have not
been refit with newer ledger results. They keep each outer held-out model out
of fitting, imputation, scaling, category discovery, and model selection. Inner
cross-validation chooses the simplest informative candidate within one standard
error of the best inner MAE;
the mean is retained as a baseline and fallback. In plain language, a complicated
model must do more than win by a tiny, noisy amount.

| Holdout | Predictions | Selected MAE | Mean MAE | Params-only MAE | Params + window MAE | Interval coverage |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Leave one model out | 52 | 1.621 | 2.071 | 1.621 | 1.690 | 75% |
| Forward by HF creation date | 32 | 1.810 | 2.281 | 1.823 | 1.951 | 75% |
| Leave one owner out | 52 | 1.665 | 2.141 | 1.665 | 1.726 | 81% |

Here `params_linear` means a straight line for **score** versus parameters,
not the rejected straight-line fit for difficulty (`2^score`). The simple
score-versus-parameters candidate is selected in nearly every fold.
The larger architecture/model-card candidates do **not** yet show a reliable
improvement. Large misses remain: Ministral-3-3B-Instruct-2512 scores 12 but is
underpredicted by about 6.45 levels in the leave-one-out and owner holdouts.
This is a first predictor, not a validated forecasting system. See
[analysis.md](analysis.md#4-predictor-match) for the subsequent Hunyuan pre-run
match.

These are **retrospective** backtests. The current Hugging Face snapshot was
fetched on 2027-01-01 and some metadata may postdate older benchmark labels.
A prospective check must freeze the roster and metadata before the new
benchmark run; otherwise the evaluation can still leak information through
metadata changes.

## Use it

Run from the repository root. These commands use fish syntax and start by
pulling the latest roster and ledger:

```fish
git pull
python3 predictor.py audit
python3 predictor.py backtest --schemes loo forward owner --output /tmp/predictor-backtest.json
python3 predictor.py predict --json
```

`predict` defaults to the unmeasured roster models. Use `--model NAME` to select
snapshot models, `--all` to include measured models, or `--repo owner/name` for
a public Hugging Face repo. For a custom repo, supply `--params-b` and
`--window` when its public metadata cannot provide them:

```fish
git pull
python3 predictor.py predict --repo owner/name --params-b 3.0 --window 131072 --json
```

For a prospective forecast, refresh and freeze the snapshot **before** starting
the benchmark, save the prediction output, and only then run the benchmark:

```fish
git pull
python3 predictor.py refresh --output etc/predictor_metadata.json
python3 predictor.py predict --json
```

Do not refresh the snapshot after seeing new results and then present that as a
prospective validation. Re-run the backtests and recalibrate as new labeled
models arrive.
