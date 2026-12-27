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
- **RWKV7-World-1.5B** — prompt length is a red herring: level 0 is a single
  pair on a short prompt, yet 579/744 cells still end in `length`. The real
  cause is the checkpoint: `RWKV/RWKV7-Goose-World3-1.5B-HF` is built on
  `BlinkDL/rwkv-7-world`, a **base (world) pretraining model**, not an instruct
  model — the `conversational` tag is cosmetic. Fed the exam prompt it does not
  answer: the short `stop` answers are it writing pseudo-code *about* the task
  (e.g. `def solve_task(input): tokens = input.split(',')...`), and the `length`
  cells are repetition loops until the 2000-token bell. It never engages with
  the chain at any level, and its 2,048-token window caps longer levels anyway.

## Common thread

None of these are hardware or timeout artifacts: every model was given the full
15-rung x 49-KV grid, and level 1 was attempted and failed on every rung. The
cap is the model, not the machine — sub-0.5B dense models (and the RWKV
recurrence at this prompt length) cannot hold the alias-chain rule, while
models from ~0.75B up (Qwen3-0.6B, Qwen2.5-0.5B at 4) clear it.

## Update: LFM2.5 models

Not all LFM models cap at 0 — **LFM2.5-230M reached level 2** (frontier row
in `md/exhaustive.md`). The ones at max 0:

| model | cells | level-0 ok | level-1 attempts | level-1 outcome |
|---|---|---|---|---|
| LFM2.5-350M | 795 | 60 | 30 | 29 wrong (`stop`), 1 pass |
| LFM2-700M | 764 | 46 | 6 | 4 wrong, 2 `time_limit` |
| LFM2.5-1.2B-Instruct | 939 | 208 | 15 | 14 wrong, 1 pass |

(LFM3-1.7B is a launch failure, not a measured fail: Lfm3ForCausalLM is not supported by pinned llama.cpp b11669, so no GGUF was ever produced. LFM2.5-2.6B is not measured yet.)

**Why:** not loops, not hardware — the level-1 failures are clean `stop`s
with *wrong* chains: the models reason about the task ("the unique path is
uniquely determined...") but pick the wrong path. LFM2-700M additionally has
244 `time_limit` cells on the heavier quants (bigger model, slower decode on
the iGPU). So the 350M-1.2B LFM2.5 checkpoints sit just below the level-1
chain-following threshold on this exam, while the smaller 230M (better
post-training ratio) clears level 2.
