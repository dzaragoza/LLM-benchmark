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
   able to convert and serve the checkpoint (this excludes e.g. RWKV4/5
   checkpoints and RWKV7-G1m/G1n repos whose HF architectures are not
   registered). The runtime version is fixed for cross-model comparability
   and is not changed to admit a model.
6. **Required quant support.** Every roster model must convert and serve the
   evaluated cell: `Q4_0` weights with `q4_0`/`q4_0` K/V. Legacy q4_0 K/V
   requires an attention head dimension divisible by 32. A model that cannot
   run the required cell is excluded; the benchmark never substitutes another
   quant. Historical Q5 cells remain in state/results but are not scheduled.
   `granite-3b-code-instruct-128k` fails this rule because its head dimension
   is 80. Pure recurrent RWKV6/7 checkpoints keep their recurrent state in
   F32 in b13865, so they do not provide the required q4_0/q4_0 cell even
   when the architecture itself is supported. Packed GPTQ is not rejected
   merely for being packed: b13865 can dequantize supported standard GPTQ
   layouts before Q4_0 conversion. Unsupported methods such as AWQ fail
   rule 5. Logical parameter counts for packed checkpoints come from
   explicit full-precision sibling metadata and tensor-header cross-checks,
   never from sums of packed integer/scale maps.
7. **English-language checkpoint.** The benchmark requires English. Exclude
   checkpoints specifically continued-pretrained or fine-tuned for a
   non-English language, or without adequate English evidence in the HF
   language metadata or model card. General multilingual instruct models
   with documented English capability are
   allowed; multilingual alone is not a rejection.
8. **General-purpose checkpoint.** Exclude checkpoints whose primary purpose
   is a narrow task/domain or external agent workflow — for example
   math-only, biomedical-only, extraction, reward/prover, or web/agent
   benchmarks. Judge this from the checkpoint documentation, not from a
   coding/tool tag alone. General English-capable instruct models that
   support coding, tools, or RAG remain eligible; those capabilities alone
   are not specialisation.
9. **Genuine trained checkpoint.** Exclude checkpoints created primarily as
   software test fixtures, including random checkpoints, tiny test fixtures,
   or checkpoints explicitly documented as tests, rather than genuine model
   releases intended for evaluation.
   Check the repo documentation and weight metadata; do not infer this from a
   small parameter count or name alone.
10. **Text-only checkpoint.** Exclude multimodal checkpoints whose required
    inputs or outputs include images, audio, video, or other non-text
    modalities, including vision-language, audio, and omni checkpoints. The
    benchmark is text-only; text-based tool calling is still allowed.
11. **Standalone full-model checkpoint.** Exclude draft/speculative-decoding
    checkpoints, adapters/LoRA/task heads, and other modules that require a
    separate base model or serving workflow. The roster entry must be a
    complete standalone causal chat checkpoint, and its parameter count and
    benchmark result must describe that complete checkpoint.
12. **Within the parameter ceiling.** Currently ≤ 8.888227328B params,
    with exact-parameter ties ordered by rule 15 (the ceiling is the 256th
    smallest passing model, NVIDIA-Nemotron-Nano-9B-v2; it moves only
    when the qualifying pool changes; every move is recorded).
13. **Gated is NOT a rejection.** A gated license just means signing in /
    accepting the license on HF from your own account. Gated models are
    eligible (several rostered models are gated).
14. **Measured -1 is NOT a rejection.** Earlier measured-fail exclusions are
    reversed. A model stays eligible when it passes criteria 1–13; its
    historical scores remain in the ledgers and `md/all_models.md`.

## Informational memory estimates

Memory/window estimates may be recorded for hardware planning using full-window
Q4 K/V and the registry's attention-interval geometry:

`memory GiB = 0.55 × params(B) + full-window Q4 KV GiB + 1.10`

`Q4 KV GiB = kv_bytes_per_token_f16 × window × 0.28125 / 2**30`

The window is `max_position_embeddings`, or `seq_length`/fixed context when
the pinned converter defines it. A 16 GiB comparison is informational only:
exceeding it is not an eligibility rejection, and a missing window is an
evidence gap rather than proof of excessive memory. `NO - memory/window` is
retired. `NO - package/repack` and `NO - paper` were shorthand, not independent
rules: each row must name its primary numbered rule instead.

## Roster shape

15. **Fixed size: 256 models**, the smallest-parameter models that pass criteria
    1–14, sorted by params ascending with case-insensitive repo name as the
    tie-break. `md/models.md` is exactly this set;
    `md/all_models.md` registers every considered model/variant/repo with its
    pass/fail verdict against these criteria.

## Process rules

16. **git pull first** at the start of every session (stale checkouts silently
    run old specs — this is how a run once skipped a freshly added model).
17. **Commands verbatim** — full arguments, copy-paste runnable.
18. **Rejections are recorded, not deleted** — with the reason, in
    `md/all_models.md`. When several rules apply, record the primary reason;
    `NO - geometry unverified` is an evidence status to recheck when metadata
    becomes available, not a permanent rejection.
