# model-selection.md — The Roster Selection Rules (pre-registered)

Every rule the study uses to pick which models enter a benchmark
roster, in one place. These rules are **fixed in advance** of any
measurement; each carries its provenance (notebook addendum or
session ruling) and its governing constants (protocol.md registry,
single-sourced).

**Governance:** changing or adding a rule is a protocol change — it
requires a notebook addendum and a commit, not a silent edit. The
README's "Roster selection" section is a summary that points here.

Retired rules are DELETED, not struck through (session 35, addendum
13, author ruling: "delete the retired rules, they just pollute").
Their history lives in the lab notebook (session 35, addenda 10-12).

---

## The rules

1. **Non-thinking mode required (rationale rerouted, session 35,
   addendum 12).** Pure-reasoning models (no off switch) are
   excluded — not for ARC (retired as the study's instrument), but
   for the gates that now define the study: the speed gate (the
   300-wpm reader line) and the FWE count at depth. Hybrid models
   (toggleable reasoning) are allowed, run with thinking disabled.

2. **Weights are always first-party** — the model owner's official
   Hugging Face repos.

3. **At least one model in the family has a published research
   paper** (technical report or peer-reviewed). A technical report
   covering the *lineage* counts (LFM2 precedent, Session 28; the
   Granite 3.0 report covering the 3.3 line, addendum 64).

4. **The way of working: git pull first; commands given verbatim.**
   Every session on the author's machine starts with `git pull`
   (the sandbox and the T14s both write to main — a stale checkout
   silently runs old tooling or old specs). And every command
   handed to the author is given DIRECT and COMPLETE — full
   arguments, copy-paste runnable, never "issue the same command
   with X changed": hand-editing arguments is a recipe for
   non-reproducibility. The notebook's registered sequences carry
   the full literal text of every command.

---

## How the rules combine (the worked examples on record)

- **The addendum-63/64 correction** — Qwen2.5-7B and
  Ministral-8B-2410 both passed the old rule 4's window scan but
  violated the publisher-identity rule (since retired); the picks
  were replaced by granite-3.3-8b-instruct and OLMo-2-1124-7B-
  Instruct. Lesson recorded: the window scan never overrides the
  roster rules.

- **The parameter-window arithmetic** (the rule-4 input): a model
  passes iff size ≤ BW_eff × (w/t_min/5.0 − 1/t_inf); at Q5_K_M
  on the 102.4 GB/s tier: w/t 0.33 → 6.1B params, 0.37 → 7.0B,
  0.445 → 8.7B, 0.49 → 9.7B (addendum 58).

---

## Pre-registered selection predictions (current)

Per the pre-registration discipline, the active picks and their
predictions are recorded in the notebook before any bench. Current
pipeline (session 35, addendum 13): the 2B quant-raise walk and the
three-model ceiling chase (see the notebook for the full predicted
table and the verbatim commands).
