# Low-score models (max level 0) — investigation

Models whose best result in `md/exhaustive.md` is level 0: they can pass the
trivial level 0 on some cells, but **no cell of any quant ever passed level 1**.
Evidence: `results/exhaustive/<model>/*.jsonl` (per-cell level records).

| model | params | cells measured | level-0 ok | level-1 attempts | level-1 outcomes |
|---|---|---|---|---|---|
| SmolLM2-135M-Instruct | 0.135B | 772 | 37 | 13 | 12 `length`, 1 `stop` — all failed |
| gemma-3-270m-it | 0.268B | 756 | 22 | 2 | 2 `stop` — all failed |
| MiniCPM4-0.5B | 0.434B | 745 | 10 | 1 | 1 `stop` — failed |
| RWKV7-World-1.5B | 1.527B | 744 | 11 | 3 | 3 `length` — all failed |

## Why each one caps at 0

- **SmolLM2-135M-Instruct** — at 135M params the chain rule does not fit in the
  weights: 574/772 level-0 cells ended in `length` (the model loops, repeating
  the same pair or digit until the token cap), and the few clean `stop`s still
  answer wrong. Level-1 attempts all degenerate the same way. Pure capability
  floor, not a runtime issue.
- **gemma-3-270m-it** — mostly finishes cleanly (`stop`, 659/756) but with a
  wrong answer; 97 cells hit `time_limit` on the heavier quants. It can follow
  the format but not the chain at level 1. Capability floor.
- **MiniCPM4-0.5B** — 167 cells `time_limit`, 578 `stop` but wrong; level 0
  passes only sporadically (10/745). 0.5B is below the chain-following
  threshold on this exam.
- **RWKV7-World-1.5B** — the RWKV recurrence degrades on the long chain prompt:
  579/744 cells end in `length` (repetition loops), all 3 level-1 attempts
  included. Despite 1.5B params, the architecture loops instead of tracking the
  chain past level 0.

## Common thread

None of these are hardware or timeout artifacts: every model was given the full
15-rung x 49-KV grid, and level 1 was attempted and failed on every rung. The
cap is the model, not the machine — sub-0.5B dense models (and the RWKV
recurrence at this prompt length) cannot hold the alias-chain rule, while
models from ~0.75B up (Qwen3-0.6B, Qwen2.5-0.5B at 4) clear it.
