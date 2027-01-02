# model-selection.md — the roster selection criteria (plain list)

Rewritten as a plain numbered list. Each criterion: what it means and how it
is checked. Corrections welcome — this file is the single source of truth.

## Hard criteria (a model must pass ALL to enter the roster)

1. **Conversational / instruct checkpoint.** The HF repo must be a chat or
   instruct model — checked via the repo's `conversational` tag and/or an
   `-Instruct`/`-Chat` name — *not* a base/pretraining-only checkpoint.
2. **Reasoning off switch.** A thinking/reasoning model must have a switch
   to turn thinking off, detectable from the repo: the chat template accepts
   an `enable_thinking`-style kwarg (or an equivalent documented toggle).
   A `Reasoning`/`R1` name or a template that unconditionally emits think
   markup = no off switch = excluded. Hybrid (toggleable) reasoning models
   are allowed and run with thinking off.
3. **First-party weights.** The repo must belong to the model's owner org
   (e.g. `Qwen/`, `google/`, `ibm-granite/`, `LiquidAI/`, `HuggingFaceTB/`,
   `tiiuae/`, `tencent/`, `microsoft/`, `openbmb/`, `meta-llama/`,
   `allenai/`, `ai21labs/`, `ServiceNow-AI/`, `Salesforce/`, `mistralai/`).
   Mirrors, forks and third-party GGUF conversions do not count.
4. **Published paper.** At least one model in the family has a technical
   report or peer-reviewed paper; a report covering the lineage counts.
5. **Convertible by the pinned runtime.** The pinned llama.cpp build must be
   able to convert and serve the checkpoint (this is what excludes e.g. the
   RWKV G1 series). The runtime version is fixed for cross-model
   comparability and is not changed to admit a model.
6. **Required quant support.** Every roster model must convert and serve the
   evaluated cell: `Q4_0` weights with `q4_0`/`q4_0` K/V. Legacy q4_0 K/V
   requires an attention head dimension divisible by 32. A model that cannot
   run the required cell is excluded; the benchmark never substitutes another
   quant. Historical Q5 cells remain in state/results but are not scheduled.
   `granite-3b-code-instruct-128k` fails this rule because its head dimension
   is 80.
7. **Within the parameter ceiling.** Currently ≤ 15.957889024B params (the
   ceiling is the 256th smallest passing model, starcoder2-15b-instruct-v0.1; it moves
   only when the qualifying pool changes; every move is recorded).
8. **Gated is NOT a rejection.** A gated license just means signing in /
   accepting the license on HF from your own account. Gated models are
   eligible (several rostered models are gated).
9. **Measured -1 is NOT a rejection.** Earlier measured-fail exclusions are
   reversed. A model stays eligible when it passes criteria 1–8; its
   historical scores remain in the ledgers and `md/all_models.md`.

## Roster shape

10. **Fixed size: 256 models**, the smallest-parameter models that pass criteria
    1–9, sorted by params ascending with case-insensitive repo name as the
    tie-break. `md/models.md` is exactly this set;
    `md/all_models.md` registers every considered model/variant/repo with its
    pass/fail verdict against these criteria.

## Process rules

11. **git pull first** at the start of every session (stale checkouts silently
    run old specs — this is how a run once skipped a freshly added model).
12. **Commands verbatim** — full arguments, copy-paste runnable.
13. **Rejections are recorded, not deleted** — with the reason, in
    `md/all_models.md`.
