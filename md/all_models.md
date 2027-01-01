# all_models.md — the exhaustive model registry

Every model considered for the roster, all variants and repos, sorted by
parameter count ascending. `passes rules` is the verdict against
md/model-selection.md.
`md/models.md` is the subset with passes=yes, smallest-params-first, 128 rows.
Rejected entries live here with their reason (rejected-models.md was merged into this file and deleted).

For the main registry table below, `D` records explicit teacher–student knowledge distillation (including pruning plus logits), with `pre`/`post` marking the stage. `PT` records a documented post-pretraining stage (SFT, instruct/chat tuning, preference optimization, or RL); pretraining distillation alone is not PT. `ND` means not documented in the official sources checked, not proof of absence; `mixed` marks grouped rows with different checkpoint types, and `N/A` marks no checkpoint. Synthetic-data generation or same-size fine-tuning alone is not counted as D. Teacher names/sizes are given when published; `not disclosed` means the source does not publish them, and undisclosed size does not prove a larger teacher. `no larger` records a documented source that is not a larger teacher, including same-checkpoint specialists or depth up-scaling. Family membership alone does not imply PT: raw base and instruct derivatives can differ.

NO - ceiling notes on older rows record the ceiling at that review; the exact current verdict is the 128-row YES set plus the newly audited NO rows.

| params (B) | model | repo | window (binary k) | passes rules | note | training lineage |
|---|---|---|---|---|---|---|
| 0.091131072 | Falcon-H1-Tiny-90M-Instruct | tiiuae/Falcon-H1-Tiny-90M-Instruct | 256k | YES | rostered (md/models.md); config/template/paper/Q4 geometry audited; run not yet dispatched | D: ND; PT: yes |
| 0.107908288 | Falcon-H1-Tiny-Multilingual-100M-Instruct | tiiuae/Falcon-H1-Tiny-Multilingual-100M-Instruct | 256k | YES | rostered (md/models.md); config/template/paper/Q4 geometry audited; run not yet dispatched | D: ND; PT: yes |
| 0.134515008 | SmolLM-135M-Instruct | HuggingFaceTB/SmolLM-135M-Instruct | 2k | YES | rostered (md/models.md); measured-fail exclusion reversed; head dimension 64 is divisible by the required block size 32 | D: ND; PT: yes |
| 0.134515008 | SmolLM2-135M-Instruct | HuggingFaceTB/SmolLM2-135M-Instruct | 8k | YES | rostered (md/models.md) | D: ND; PT: yes |
| 0.229693184 | LFM2.5-230M | LiquidAI/LFM2.5-230M | 125k | YES | rostered (md/models.md) | D: yes (post) — LFM2.5-350M (350M); PT: yes (SFT+DPO+RL) |
| 0.268098176 | gemma-3-270m-it | google/gemma-3-270m-it | 32k | YES | rostered (md/models.md) | D: ND for this later checkpoint; PT: yes |
| 0.340332224 | granite-4.0-h-350m | ibm-granite/granite-4.0-h-350m | 32k | YES | rostered (md/models.md); config/template/paper/Q4 geometry audited; run not yet dispatched | D: ND; PT: yes |
| 0.352379904 | granite-4.0-350m | ibm-granite/granite-4.0-350m | 32k | YES | rostered (md/models.md) | D: ND; PT: yes |
| 0.354483968 | LFM2.5-350M | LiquidAI/LFM2.5-350M | 125k | YES | rostered (md/models.md) | D: ND; PT: yes |
| 0.36182112 | SmolLM-360M-Instruct | HuggingFaceTB/SmolLM-360M-Instruct | 2k | YES | rostered (md/models.md) | D: ND; PT: yes |
| 0.36182112 | smollm-360M-instruct-add-basics | HuggingFaceTB/smollm-360M-instruct-add-basics | 2k | YES | rostered (md/models.md); config/template/paper/Q4 geometry audited; run not yet dispatched | D: ND; PT: yes |
| 0.36182112 | SmolLM2-360M-Instruct | HuggingFaceTB/SmolLM2-360M-Instruct | 8k | YES | rostered (md/models.md) | D: ND; PT: yes |
| 0.43387392 | MiniCPM4-0.5B | openbmb/MiniCPM4-0.5B | 32k | YES | rostered (md/models.md) | D: ND; PT: ND (0.5B-specific) |
| 0.494032768 | Qwen2-0.5B-Instruct | Qwen/Qwen2-0.5B-Instruct | 32k | YES | rostered (md/models.md); config/template/paper/Q4 geometry audited; run not yet dispatched | D: ND; PT: yes |
| 0.494032768 | Qwen2.5-0.5B-Instruct | Qwen/Qwen2.5-0.5B-Instruct | 32k | YES | rostered (md/models.md) | D: ND; PT: yes |
| 0.494032768 | Qwen2.5-Coder-0.5B-Instruct | Qwen/Qwen2.5-Coder-0.5B-Instruct | 32k | YES | rostered (md/models.md); config/template/paper/Q4 geometry audited; run not yet dispatched | D: ND; PT: yes |
| 0.521411104 | Falcon-H1-0.5B-Instruct | tiiuae/Falcon-H1-0.5B-Instruct | 16k | YES | rostered (md/models.md) | D: ND; PT: yes |
| 0.539010048 | Hunyuan-0.5B-Instruct | tencent/Hunyuan-0.5B-Instruct | 256k | YES | rostered (md/models.md); earlier EOS/converter failure resolved, rerun in progress | D: ND; PT: yes |
| 0.619570176 | Qwen1.5-0.5B-Chat | Qwen/Qwen1.5-0.5B-Chat | 32k | YES | rostered (md/models.md); config/template/paper/Q4 geometry audited; run not yet dispatched | D: ND; PT: yes |
| 0.742489344 | LFM2-700M | LiquidAI/LFM2-700M | 125k | YES | rostered (md/models.md) | D: yes (pre) — LFM1-7B (7B); PT: yes (SFT) |
| 0.751632384 | Qwen3-0.6B | Qwen/Qwen3-0.6B | 40k | YES | rostered (md/models.md) | D: yes (post) — Qwen3-32B (32B) or Qwen3-235B-A22B (235B total/22B active); PT: yes (multi-stage) |
| 0.873438784 | Qwen3.5-0.8B | Qwen/Qwen3.5-0.8B | 256k | YES | rostered (md/models.md) | D: ND; PT: yes |
| 0.999885952 | gemma-3-1b-it | google/gemma-3-1b-it | 32k | YES | rostered (md/models.md) | D: yes (pre+post) — large IT teacher (name/size not disclosed); PT: yes (IT+RL) |
| 1.0 | OLMo-1B / OLMo-1B-hf | allenai/OLMo-1B, allenai/OLMo-1B-hf | 2k | NO - rule 1 | OLMo gen-1: 1B is base-only, no instruct checkpoint exists | D: ND; PT: no (base) |
| 1.080632832 | MiniCPM5-1B | openbmb/MiniCPM5-1B | 128k | YES | rostered (md/models.md) | D: yes (post) — specialized RL teachers (names/sizes not disclosed); PT: yes (SFT+RL+OPD) |
| 1.080632832 | MiniCPM5-1B-SFT | openbmb/MiniCPM5-1B-SFT | 128k | YES | rostered (md/models.md); config/template/paper/Q4 geometry audited; run not yet dispatched | D: ND; PT: yes |
| 1.170340608 | LFM2.5-1.2B-Instruct | LiquidAI/LFM2.5-1.2B-Instruct | 125k | YES | rostered (md/models.md) | D: ND; PT: yes |
| 1.2358144 | Llama-3.2-1B-Instruct | meta-llama/Llama-3.2-1B-Instruct | 128k | YES | rostered (md/models.md) | D: yes (pre) — Llama-3.1 8B (8B) pruning; Llama-3.1 8B (8B) and 70B (70B) logits; PT: yes (instruct) |
| 1.3 | phi-1 | microsoft/phi-1 | 2k | NO - rule 1 | base model, no chat template | D: ND; PT: no (base) |
| 1.3 | falcon-rw-1b | tiiuae/falcon-rw-1b | 2k | NO - rule 1 | Falcon gen-1: RefinedWeb base, no instruct/chat checkpoint at 1B | D: ND; PT: no (base) |
| 1.334628352 | granite-3.0-1b-a400m-instruct | ibm-granite/granite-3.0-1b-a400m-instruct | 4k | YES | rostered (md/models.md); config/template/paper/Q4 geometry audited; run not yet dispatched | D: ND; PT: yes |
| 1.334628352 | granite-3.1-1b-a400m-instruct | ibm-granite/granite-3.1-1b-a400m-instruct | 128k | YES | rostered (md/models.md); config/template/paper/Q4 geometry audited; run not yet dispatched | D: ND; PT: yes |
| 1.346471936 | xLAM-1b-fc-r | Salesforce/xLAM-1b-fc-r | 16k | YES | rostered (md/models.md) | D: ND; PT: yes |
| 1.360246272 | MiniCPM-S-1B-sft | openbmb/MiniCPM-S-1B-sft | 4k | YES | rostered (md/models.md); measured-fail exclusion reversed; head dimension 64 passes the block-size rule; generic tied-embedding conversion safeguard added, rerun required | D: ND; PT: yes |
| 1.3603223225 | MiniCPM-1B-sft | openbmb/MiniCPM-1B-sft-bf16 | 4k | YES | rostered (md/models.md) | D: ND; PT: yes |
| 1.461538368 | granite-4.0-h-1b | ibm-granite/granite-4.0-h-1b | 128k | YES | rostered (md/models.md); measured-fail exclusion reversed; head dimension 128 is divisible by the required block size 32 | D: ND; PT: ND |
| 1.47649536 | Yi-Coder-1.5B-Chat | 01-ai/Yi-Coder-1.5B-Chat | 128k | YES | rostered (md/models.md); config/template/paper/Q4 geometry audited; run not yet dispatched | D: ND; PT: yes |
| 1.484916736 | OLMo-2-0425-1B-Instruct | allenai/OLMo-2-0425-1B-Instruct | 4k | YES | rostered (md/models.md) | D: ND; PT: yes |
| 1.527 | RWKV7-World-1.5B | RWKV/RWKV7-Goose-World3-1.5B-HF | 2k | NO - not supported by pinned llama.cpp | RWKV7 family dropped: base-only checkpoints, pinned llama.cpp | D: ND; PT: no (base) |
| 1.543714304 | Qwen2-1.5B-Instruct | Qwen/Qwen2-1.5B-Instruct | 32k | YES | rostered (md/models.md); config/template/paper/Q4 geometry audited; run not yet dispatched | D: ND; PT: yes |
| 1.543714304 | Qwen2-Math-1.5B-Instruct | Qwen/Qwen2-Math-1.5B-Instruct | 4k | NO - reasoning off switch | reasoning/CoT checkpoint without a documented thinking off switch (rule 2) | D: ND; PT: yes |
| 1.543714304 | Qwen2.5-1.5B-Instruct | Qwen/Qwen2.5-1.5B-Instruct | 32k | YES | rostered (md/models.md) | D: ND; PT: yes |
| 1.543714304 | Qwen2.5-Coder-1.5B-Instruct | Qwen/Qwen2.5-Coder-1.5B-Instruct | 32k | YES | rostered (md/models.md); config/template/paper/Q4 geometry audited; run not yet dispatched | D: ND; PT: yes |
| 1.543714304 | Qwen2.5-Math-1.5B-Instruct | Qwen/Qwen2.5-Math-1.5B-Instruct | 4k | NO - reasoning off switch | reasoning/CoT checkpoint without a documented thinking off switch (rule 2) | D: ND; PT: yes |
| 1.543714304 | xLAM-2-1b-fc-r | Salesforce/xLAM-2-1b-fc-r | 32k | YES | rostered (md/models.md) | D: ND; PT: yes |
| 1.554863488 | Falcon-H1-1.5B-Instruct | tiiuae/Falcon-H1-1.5B-Instruct | 128k | YES | rostered (md/models.md) | D: ND; PT: yes |
| 1.554874768 | Falcon-H1-1.5B-Deep-Instruct | tiiuae/Falcon-H1-1.5B-Deep-Instruct | 128k | YES | rostered (md/models.md); config/template/paper/Q4 geometry audited; run not yet dispatched | D: ND; PT: yes |
| 1.593427968 | glm-edge-1.5b-chat | zai-org/glm-edge-1.5b-chat | 8k | NO - paper | no family technical report/paper found in the official card (rule 4) | D: ND; PT: yes |
| 1.631750144 | granite-4.0-1b | ibm-granite/granite-4.0-1b | 128k | YES | rostered (md/models.md); measured-fail exclusion reversed; head dimension 128 is divisible by the required block size 32 | D: ND; PT: yes |
| 1.644515328 | stablelm-2-1_6b-chat | stabilityai/stablelm-2-1_6b-chat | 4k | YES | rostered (md/models.md); config/template/paper/Q4 geometry audited; run not yet dispatched | D: ND; PT: yes |
| 1.644515328 | stablelm-2-zephyr-1_6b | stabilityai/stablelm-2-zephyr-1_6b | 4k | YES | rostered (md/models.md); config/template/paper/Q4 geometry audited; run not yet dispatched | D: ND; PT: yes |
| 1.669408768 | Falcon3-1B-Instruct | tiiuae/Falcon3-1B-Instruct | 8k | YES | rostered (md/models.md) | D: yes (pre) — larger Falcon 3B model (3B; variant not disclosed); PT: yes (instruct) |
| 1.711376384 | SmolLM-1.7B-Instruct | HuggingFaceTB/SmolLM-1.7B-Instruct | 2k | YES | rostered (md/models.md) | D: ND; PT: yes |
| 1.711376384 | SmolLM2-1.7B-Instruct | HuggingFaceTB/SmolLM2-1.7B-Instruct | 8k | YES | rostered (md/models.md) | D: ND; PT: yes |
| 1.711376384 | SmolLM2-1.7B-Instruct-16k | HuggingFaceTB/SmolLM2-1.7B-Instruct-16k | 16k | YES | rostered (md/models.md); config/template/paper/Q4 geometry audited; run not yet dispatched | D: ND; PT: yes |
| 1.720574976 | qwen3-1.7b-gsm8k-sft | HuggingFaceTB/qwen3-1.7b-gsm8k-sft | 40k | YES | rostered (md/models.md); config/template/paper/Q4 geometry audited; run not yet dispatched | D: ND; PT: yes |
| 1.729 | LFM3-1.7B | LiquidAI/LFM3-1.7B | 256k | NO - rule 5 | Lfm3ForCausalLM not supported by pinned llama.cpp b11669 (hf-to-gguf: "Model Lfm3ForCausalLM is not supported"); all 735 candidates failed at launch, measured -1 | D: ND; PT: ND |
| 1.777088 | AceInstruct-1.5B | nvidia/AceInstruct-1.5B | 128k | YES | rostered (md/models.md); config/template/paper/Q4 geometry audited; run not yet dispatched | D: ND; PT: yes |
| 1.777088 | AceMath-1.5B-Instruct | nvidia/AceMath-1.5B-Instruct | 4k | NO - reasoning off switch | reasoning/CoT checkpoint without a documented thinking off switch (rule 2) | D: ND; PT: yes |
| 1.791080448 | Hunyuan-1.8B-Instruct | tencent/Hunyuan-1.8B-Instruct | 256k | YES | rostered (md/models.md) | D: ND; PT: yes |
| 1.8 | internlm2-chat-1_8b (-sft) | internlm/internlm2-chat-1_8b | 32k | NO - rule 5 | tokenizer.model rejected by pinned converter (sentencepiece: piece must not include null character); all 735 candidates failed at launch, measured -1 placeholder | D: ND; PT: yes |
| 1.836828672 | Qwen1.5-1.8B-Chat | Qwen/Qwen1.5-1.8B-Chat | 32k | YES | rostered (md/models.md) | D: ND; PT: yes |
| 1.84 | Qwen-1_8B-Chat | Qwen/Qwen-1_8B-Chat | 2k | NO - repo removed | Qwen org no longer hosts Qwen-1_8B-Chat (only base + Int4/Int8 reposts); all 735 candidates 404 at launch, measured -1 placeholder | D: ND; PT: yes |
| 1.889 | internlm2.5-1.8B-Chat | internlm/internlm2_5-1_8b-chat | 32k | NO - rule 5 | same tokenizer.model null-character failure as internlm2-chat-1_8b; all 735 candidates failed at launch, measured -1 placeholder | D: ND; PT: yes |
| 2.031739904 | Qwen3-1.7B | Qwen/Qwen3-1.7B | 40k | YES | rostered (md/models.md) | D: yes (post) — Qwen3-32B (32B) or Qwen3-235B-A22B (235B total/22B active); PT: yes (multi-stage) |
| 2.274 | Qwen3-2B | Qwen/Qwen3-2B | 256k | NO - duplicate redirect | HF API redirects to Qwen/Qwen3.5-2B with the same weights; historical results retained | D: ND for this checkpoint; PT: ND for this checkpoint |
| 2.274069824 | Qwen3.5-2B | Qwen/Qwen3.5-2B | 256k | YES | rostered (md/models.md) | D: ND; PT: yes |
| 2.506172416 | gemma-2b-it | google/gemma-2b-it | 8k | YES | rostered (md/models.md) | D: ND; PT: yes |
| 2.51675648 | MiniCPM5-2B | openbmb/MiniCPM5-2B | 128k | YES | rostered (md/models.md) | D: yes (post) — specialized RL teachers (names/sizes not disclosed); PT: yes (SFT+RL+OPD) |
| 2.51675648 | MiniCPM5-2B-SFT | openbmb/MiniCPM5-2B-SFT | 128k | YES | rostered (md/models.md); config/template/paper/Q4 geometry audited; run not yet dispatched | D: ND; PT: yes |
| 2.533531648 | granite-3.1-2b-instruct | ibm-granite/granite-3.1-2b-instruct | 128k | YES | rostered (md/models.md) | D: ND; PT: yes |
| 2.533531648 | granite-3.2-2b-instruct | ibm-granite/granite-3.2-2b-instruct | 128k | YES | rostered (md/models.md) | D: ND; PT: yes |
| 2.53353984 | granite-3.3-2b-instruct | ibm-granite/granite-3.3-2b-instruct | 128k | YES | rostered (md/models.md) | D: ND; PT: yes |
| 2.614341888 | gemma-2-2b-it | google/gemma-2-2b-it | 8k | YES | rostered (md/models.md) | D: yes (pre+post) — large teacher (name/size not disclosed); PT: yes (SFT+RLHF) |
| 2.634201088 | granite-3.0-2b-instruct | ibm-granite/granite-3.0-2b-instruct | 4k | YES | rostered (md/models.md) | D: ND; PT: yes |
| 2.697198592 | LFM2.5-2.6B | LiquidAI/LFM2.5-2.6B | 128k | YES | rostered (md/models.md) | D: no larger (post) — LFM2.5-2.6B SFT-checkpoint specialists (2.6B); PT: yes (SFT+MOPD+RL) |
| 2.7 | phi-2 | microsoft/phi-2 | 2k | NO - rule 1 | base model, no chat template | D: ND; PT: no (base) |
| 2.7249398825 | MiniCPM-2B-sft | openbmb/MiniCPM-2B-sft-bf16 | 4k | YES | rostered (md/models.md) | D: ND; PT: yes |
| 2.948 | RWKV7-World-2.9B | RWKV/RWKV7-Goose-World3-2.9B-HF | 2k | NO - rule 5 | not convertible by pinned llama.cpp b11669 | D: ND; PT: no (base) |
| 3.029337472 | AI21-Jamba2-3B | ai21labs/AI21-Jamba2-3B | 256k | YES | rostered (md/models.md) | D: ND; PT: yes |
| 3.075098624 | SmolLM3-3B | HuggingFaceTB/SmolLM3-3B | 64k | YES | rostered (md/models.md) | D: ND; PT: yes |
| 3.075098624 | SmolLM3-3B-GSM8K-SFT | HuggingFaceTB/SmolLM3-3B-GSM8K-SFT | 64k | NO - reasoning off switch | reasoning/CoT checkpoint without a documented thinking off switch (rule 2) | D: ND; PT: yes |
| 3.085938688 | Qwen2.5-3B-Instruct | Qwen/Qwen2.5-3B-Instruct | 32k | YES | rostered (md/models.md) | D: ND; PT: yes |
| 3.085938688 | Qwen2.5-Coder-3B-Instruct | Qwen/Qwen2.5-Coder-3B-Instruct | 32k | YES | rostered (md/models.md); config/template/paper/Q4 geometry audited; run not yet dispatched | D: ND; PT: yes |
| 3.085938688 | xLAM-2-3b-fc-r | Salesforce/xLAM-2-3b-fc-r | 32k | YES | rostered (md/models.md) | D: ND; PT: yes |
| 3.1 | granite-3b-code-instruct-128k | ibm-granite/granite-3b-code-instruct-128k | 125k | NO - rule 6 | head dimension 80 is not divisible by the block size 32 required by q4_0 K/V; the required matched cell cannot serve | D: ND; PT: yes |
| 3.1 | granite-3b-code-instruct-2k | ibm-granite/granite-3b-code-instruct-2k | 2k | NO - replaced | superseded by granite-3b-code-instruct-128k; slot reassigned to gemma-4-e2b-it | D: ND; PT: yes |
| 3.149392384 | Falcon-H1-3B-Instruct | tiiuae/Falcon-H1-3B-Instruct | 128k | YES | rostered (md/models.md) | D: ND; PT: yes |
| 3.191396096 | granite-4.0-h-micro | ibm-granite/granite-4.0-h-micro | 128k | YES | rostered (md/models.md); config/template/paper/Q4 geometry audited; run not yet dispatched | D: ND; PT: yes |
| 3.197 | AI21-Jamba-Reasoning-3B | ai21labs/AI21-Jamba-Reasoning-3B | 256k | NO - rule 2 | no reasoning off switch (no enable_thinking in chat template; Reasoning name) — measured -1 confirms; level-0 time_limit on all quants | D: ND; PT: yes (SFT+DPO+RL) |
| 3.204165888 | RLPR-Gemma2-2B-it | openbmb/RLPR-Gemma2-2B-it | 8k | NO - reasoning off switch | reasoning/CoT checkpoint without a documented thinking off switch (rule 2) | D: ND; PT: yes |
| 3.212749824 | Llama-3.2-3B-Instruct | meta-llama/Llama-3.2-3B-Instruct | 128k | YES | rostered (md/models.md) | D: yes (pre) — Llama-3.1 8B (8B) pruning; Llama-3.1 8B (8B) and 70B (70B) logits; PT: yes (instruct) |
| 3.227655168 | Falcon3-3B-Instruct | tiiuae/Falcon3-3B-Instruct | 32k | YES | rostered (md/models.md) | D: yes (pre) — Falcon3-7B-Base (7B); PT: yes (instruct) |
| 3.298793472 | granite-3.1-3b-a800m-instruct | ibm-granite/granite-3.1-3b-a800m-instruct | 128k | YES | rostered (md/models.md); config/template/paper/Q4 geometry audited; run not yet dispatched | D: ND; PT: yes |
| 3.374295552 | granite-3.0-3b-a800m-instruct | ibm-granite/granite-3.0-3b-a800m-instruct | 4k | YES | rostered (md/models.md); config/template/paper/Q4 geometry audited; run not yet dispatched | D: ND; PT: yes |
| 3.40283648 | granite-4.0-micro | ibm-granite/granite-4.0-micro | 128k | YES | rostered (md/models.md) | D: ND; PT: yes |
| 3.40283648 | granite-4.1-3b | ibm-granite/granite-4.1-3b | 128k | YES | rostered (md/models.md) | D: ND; PT: yes |
| 3.6597376 | granite-4.2-3b | ibm-granite/granite-4.2-3b | 128k | YES | rostered (md/models.md) | D: ND; PT: yes |
| 3.755220288 | Phi-tiny-MoE-instruct | microsoft/Phi-tiny-MoE-instruct | 4k | YES | rostered (md/models.md); config/template/paper/Q4 geometry audited; run not yet dispatched | D: ND; PT: yes |
| — | phi-3-mini-128k-instruct | microsoft/Phi-3-mini-128k-instruct | — | NO - memory/window | full-window Q4 estimate 16.70 GiB exceeds the 16 GiB device limit | D: ND; PT: yes |
| 3.821079552 | Phi-3-mini-4k-instruct | microsoft/Phi-3-mini-4k-instruct | 4k | YES | rostered (md/models.md); earlier conversion/time_limit artifacts cleared for rerun | D: ND; PT: yes |
| 3.821079552 | Phi-3.5-mini-instruct | microsoft/Phi-3.5-mini-instruct | 128k | YES | rostered (md/models.md); earlier conversion/time_limit artifacts cleared for rerun | D: ND; PT: yes |
| 3.83602176 | phi-4-mini-instruct | microsoft/Phi-4-mini-instruct | 128k | YES | rostered (md/models.md); earlier conversion/time_limit artifacts cleared for rerun | D: ND; PT: yes |
| 3.849090048 | Ministral-3-3B-Instruct-2512 | mistralai/Ministral-3-3B-Instruct-2512 | 256k | YES | rostered (md/models.md) | D: yes (pre) — Mistral Small 3.1 (24B); PT: yes (SFT+ODPO) |
| 3.95036928 | Qwen1.5-4B-Chat | Qwen/Qwen1.5-4B-Chat | 32k | YES | rostered (md/models.md); config/template/paper/Q4 geometry audited; run not yet dispatched | D: ND; PT: yes |
| 3.973556832 | NVIDIA-Nemotron-3-Nano-4B-BF16 | nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16 | 256k | YES | rostered (md/models.md); config/template/paper/Q4 geometry audited; run not yet dispatched | D: yes (post) — NVIDIA-Nemotron-Nano-9B-v2 (9B) compression; PT: yes (SFT+RL) |
| 4.022468096 | Qwen3-4B | Qwen/Qwen3-4B | 40k | YES | rostered (md/models.md); restored by the 128-model expansion; historical results retained | D: ND; PT: yes |
| 4.022468096 | Qwen3-4B-Instruct-2507 | Qwen/Qwen3-4B-Instruct-2507 | 256k | YES | rostered (md/models.md); earlier conversion/time_limit artifacts cleared for rerun | D: ND for this update; PT: yes (multi-stage) |
| 4.074005189 | MiniCPM3-4B | openbmb/MiniCPM3-4B | 32k | YES | rostered (md/models.md); earlier conversion/time_limit artifacts cleared for rerun | D: ND; PT: ND |
| 4.22175744 | Hunyuan-4B-Instruct | tencent/Hunyuan-4B-Instruct | 256k | YES | rostered (md/models.md) | D: ND; PT: yes |
| 4.300079472 | gemma-3-4b-it | google/gemma-3-4b-it | 128k | YES | rostered (md/models.md); earlier conversion/time_limit artifacts cleared for rerun | D: yes (pre+post) — large IT teacher (name/size not disclosed); PT: yes (IT+RL) |
| 4.327984128 | glm-edge-4b-chat | zai-org/glm-edge-4b-chat | 8k | NO - paper | no family technical report/paper found in the official card (rule 4) | D: ND; PT: yes |
| 4.41264128 | xgen-small-4B-instruct-r | Salesforce/xgen-small-4B-instruct-r | 256k | YES | rostered (md/models.md); config/template/paper/Q4 geometry audited; run not yet dispatched | D: ND; PT: yes |
| 4.48922304 | Nemotron-H-4B-Instruct-128K | nvidia/Nemotron-H-4B-Instruct-128K | 128k | YES | rostered (md/models.md); config/template/paper/Q4 geometry audited; run not yet dispatched | D: ND; PT: yes |
| 4.512746496 | Llama-3.1-Nemotron-Nano-4B-v1.1 | nvidia/Llama-3.1-Nemotron-Nano-4B-v1.1 | 128k | YES | rostered (md/models.md); config/template/paper/Q4 geometry audited; run not yet dispatched | D: yes (pre) — Llama-3.1-8B (8B) pruning/distillation; PT: yes (SFT+RPO) |
| 4.659865088 | Qwen3.5-4B | Qwen/Qwen3.5-4B | 256k | YES | rostered (md/models.md); earlier conversion/time_limit artifacts cleared for rerun | D: ND; PT: yes |
| 4.832 | Apriel-5B-Instruct | ServiceNow-AI/Apriel-5B-Instruct | 16k | NO - rule 5 | AprielForCausalLM is not supported by pinned converter b29c606e2 (no conversion/apriel.py) | D: ND; PT: yes |
| 5.123178051 | gemma-4-e2b-it | google/gemma-4-E2B-it | 128k | YES | rostered (md/models.md); restored by the 128-model expansion; historical results retained | D: ND; PT: yes |
| 5.439438272 | gemma-3n-E2B-it | google/gemma-3n-E2B-it | 32k | YES | rostered (md/models.md); restored by the 128-model expansion; historical results retained | D: ND; PT: yes |
| 6.06103552 | Yi-1.5-6B-Chat | 01-ai/Yi-1.5-6B-Chat | 4k | YES | rostered (md/models.md); restored by the 128-model expansion; historical results retained | D: ND; PT: yes |
| 6.06103552 | Yi-6B-Chat | 01-ai/Yi-6B-Chat | 4k | YES | rostered (md/models.md); config/template/paper/Q4 geometry audited; run not yet dispatched | D: ND; PT: yes |
| 6.738481152 | granite-7b-instruct | ibm-granite/granite-7b-instruct | 4k | YES | rostered (md/models.md); config/template/paper/Q4 geometry audited; run not yet dispatched | D: ND; PT: yes |
| 6.888095744 | OLMo-7B-0424-Instruct-hf | allenai/OLMo-7B-0424-Instruct-hf | 2k | YES | rostered (md/models.md); config/template/paper/Q4 geometry audited; run not yet dispatched | D: ND; PT: yes |
| 6.888095744 | OLMo-7B-0424-SFT-hf | allenai/OLMo-7B-0424-SFT-hf | 2k | YES | rostered (md/models.md); config/template/paper/Q4 geometry audited; run not yet dispatched | D: ND; PT: yes |
| 6.888095744 | OLMo-7B-0724-Instruct-hf | allenai/OLMo-7B-0724-Instruct-hf | 4k | YES | rostered (md/models.md); config/template/paper/Q4 geometry audited; run not yet dispatched | D: ND; PT: yes |
| 6.888095744 | OLMo-7B-0724-SFT-hf | allenai/OLMo-7B-0724-SFT-hf | 2k | YES | rostered (md/models.md); config/template/paper/Q4 geometry audited; run not yet dispatched | D: ND; PT: yes |
| 6.888095744 | OLMo-7B-Instruct-hf | allenai/OLMo-7B-Instruct-hf | 2k | YES | rostered (md/models.md); config/template/paper/Q4 geometry audited; run not yet dispatched | D: ND; PT: yes |
| 6.888095744 | OLMo-7B-SFT-hf | allenai/OLMo-7B-SFT-hf | 2k | YES | rostered (md/models.md); config/template/paper/Q4 geometry audited; run not yet dispatched | D: ND; PT: yes |
| 6.910365696 | xLAM-7b-fc-r | Salesforce/xLAM-7b-fc-r | 4k | YES | rostered (md/models.md); config/template/paper/Q4 geometry audited; run not yet dispatched | D: ND; PT: yes |
| 6.919161856 | OLMoE-1B-7B-0125-Instruct | allenai/OLMoE-1B-7B-0125-Instruct | 4k | YES | rostered (md/models.md); config/template/paper/Q4 geometry audited; run not yet dispatched | D: ND; PT: yes |
| 6.919161856 | OLMoE-1B-7B-0924-Instruct | allenai/OLMoE-1B-7B-0924-Instruct | 4k | YES | rostered (md/models.md); restored by the 128-model expansion; historical results retained | D: ND; PT: yes |
| 6.939037248 | granite-4.0-h-tiny | ibm-granite/granite-4.0-h-tiny | 128k | YES | rostered (md/models.md); config/template/paper/Q4 geometry audited; run not yet dispatched | D: ND; PT: yes |
| 7.0 | OLMo-7B-Instruct / SFT | allenai/OLMo-7B-Instruct | — | NO - ceiling | OLMo gen-1 7B | D: ND; PT: yes |
| 7.0 | internlm-chat-7b | internlm/internlm-chat-7b | 2k | NO - ceiling | InternLM gen-1 chat starts at 7B | D: ND; PT: yes |
| 7.0 | Llama-1-7B (base) | meta-llama/Llama-1-7B | 2k | NO - no instruct variant + ceiling | Llama-1 shipped base-only; no conversational checkpoint exists | D: ND; PT: no (base) |
| 7.0 | Llama-2-7B-Chat | meta-llama/Llama-2-7B-Chat | 4k | NO - ceiling | smallest Llama-2 chat is 7B > 4.66B ceiling (gated license: sign-in only, not a rejection) | D: ND; PT: yes |
| 7.0 | Qwen-7B-Chat | Qwen/Qwen-7B-Chat | 32k | NO - ceiling | Qwen gen-1: smallest chat above 1.8B is 7B > 4.66B | D: ND; PT: yes |
| 7.0 | falcon-7b-instruct | tiiuae/falcon-7b-instruct | 2k | NO - paper/window unverified | config window and family report unverified; tokenizer alone is insufficient (rules 4/5) | D: ND; PT: yes |
| 7.241732096 | Mistral-7B-Instruct-v0.1 | mistralai/Mistral-7B-Instruct-v0.1 | 32k | YES | rostered (md/models.md); config/template/paper/Q4 geometry audited; run not yet dispatched | D: ND; PT: yes |
| 7.241732096 | Mistral-7B-Instruct-v0.2 | mistralai/Mistral-7B-Instruct-v0.2 | 32k | YES | rostered (md/models.md); config/template/paper/Q4 geometry audited; run not yet dispatched | D: ND; PT: yes |
| 7.241732096 | Eurus-7b-sft | openbmb/Eurus-7b-sft | 32k | NO - reasoning off switch | reasoning/CoT checkpoint without a documented thinking off switch (rule 2) | D: ND; PT: yes |
| 7.241732096 | xLAM-7b-r | Salesforce/xLAM-7b-r | 32k | YES | rostered (md/models.md); config/template/paper/Q4 geometry audited; run not yet dispatched | D: ND; PT: yes |
| 7.248023552 | mistral-7b-instruct-v0.3 | mistralai/Mistral-7B-Instruct-v0.3 | 32k | YES | rostered (md/models.md); restored by the 128-model expansion; historical results retained | D: ND; PT: yes |
| 7.250284544 | CodeQwen1.5-7B-Chat | Qwen/CodeQwen1.5-7B-Chat | 64k | YES | rostered (md/models.md); config/template/paper/Q4 geometry audited; run not yet dispatched | D: ND; PT: yes |
| 7.298011136 | Olmo-3-7B-Instruct | allenai/Olmo-3-7B-Instruct | 64k | YES | rostered (md/models.md); restored by the 128-model expansion; historical results retained | D: ND; PT: yes |
| 7.298011136 | Olmo-3-7B-Instruct-SFT | allenai/Olmo-3-7B-Instruct-SFT | 64k | YES | rostered (md/models.md); config/template/paper/Q4 geometry audited; run not yet dispatched | D: ND; PT: yes |
| 7.298617344 | OLMo-2-1124-7B-Instruct | allenai/OLMo-2-1124-7B-Instruct | 4k | YES | rostered (md/models.md); restored by the 128-model expansion; historical results retained | D: ND; PT: yes |
| 7.455550464 | Falcon3-7B-Instruct | tiiuae/Falcon3-7B-Instruct | 32k | YES | rostered (md/models.md); restored by the 128-model expansion; historical results retained | D: ND; PT: yes |
| 7.50456832 | Hunyuan-7B-Instruct | tencent/Hunyuan-7B-Instruct | 256k | YES | rostered (md/models.md); config/template/paper/Q4 geometry audited; run not yet dispatched | D: ND; PT: yes |
| 7.58565488 | Falcon-H1-7B-Instruct | tiiuae/Falcon-H1-7B-Instruct | 256k | YES | rostered (md/models.md); restored by the 128-model expansion; historical results retained | D: ND; PT: yes |
| 7.615616512 | OREAL-7B-SFT | internlm/OREAL-7B-SFT | 128k | NO - reasoning off switch | reasoning/CoT checkpoint without a documented thinking off switch (rule 2) | D: ND; PT: yes |
| 7.615616512 | HARC-Qwen2.5-7B-Instruct | microsoft/HARC-Qwen2.5-7B-Instruct | 32k | YES | rostered (md/models.md); config/template/paper/Q4 geometry audited; run not yet dispatched | D: ND; PT: yes |
| 7.615616512 | AceInstruct-7B | nvidia/AceInstruct-7B | 128k | YES | rostered (md/models.md); config/template/paper/Q4 geometry audited; run not yet dispatched | D: ND; PT: yes |
| 7.615616512 | AceMath-7B-Instruct | nvidia/AceMath-7B-Instruct | 4k | NO - reasoning off switch | reasoning/CoT checkpoint without a documented thinking off switch (rule 2) | D: ND; PT: yes |
| 7.615616512 | Qwen2-7B-Instruct | Qwen/Qwen2-7B-Instruct | 32k | YES | rostered (md/models.md); config/template/paper/Q4 geometry audited; run not yet dispatched | D: ND; PT: yes |
| 7.615616512 | Qwen2-Math-7B-Instruct | Qwen/Qwen2-Math-7B-Instruct | 4k | NO - reasoning off switch | reasoning/CoT checkpoint without a documented thinking off switch (rule 2) | D: ND; PT: yes |
| 7.615616512 | Qwen2.5-7B-Instruct | Qwen/Qwen2.5-7B-Instruct | 32k | YES | rostered (md/models.md); restored by the 128-model expansion; historical results retained | D: ND; PT: yes |
| 7.615616512 | Qwen2.5-7B-Instruct-1M | Qwen/Qwen2.5-7B-Instruct-1M | 1010k | NO - memory/window | full-window Q4 estimate 20.46 GiB exceeds the 16 GiB device limit | D: ND; PT: yes |
| 7.615616512 | Qwen2.5-Coder-7B-Instruct | Qwen/Qwen2.5-Coder-7B-Instruct | 32k | YES | rostered (md/models.md); config/template/paper/Q4 geometry audited; run not yet dispatched | D: ND; PT: yes |
| 7.615616512 | Qwen2.5-Math-7B-Instruct | Qwen/Qwen2.5-Math-7B-Instruct | 4k | NO - reasoning off switch | reasoning/CoT checkpoint without a documented thinking off switch (rule 2) | D: ND; PT: yes |
| 7.615616512 | WeDLM-7B-Instruct | tencent/WeDLM-7B-Instruct | 16k | NO - converter + paper | WeDLMForCausalLM is unsupported by the pinned converter and the paper is only coming soon (rules 4/5) | D: ND; PT: yes |
| 7.647632704 | Phi-mini-MoE-instruct | microsoft/Phi-mini-MoE-instruct | 4k | YES | rostered (md/models.md); config/template/paper/Q4 geometry audited; run not yet dispatched | D: ND; PT: yes |
| 7.721324544 | Qwen1.5-7B-Chat | Qwen/Qwen1.5-7B-Chat | 32k | YES | rostered (md/models.md); config/template/paper/Q4 geometry audited; run not yet dispatched | D: ND; PT: yes |
| 7.737708544 | internlm2-chat-7b | internlm/internlm2-chat-7b | 32k | YES | rostered (md/models.md); restored by the 128-model expansion; historical results retained | D: ND; PT: yes |
| 7.737708544 | internlm2-chat-7b-sft | internlm/internlm2-chat-7b-sft | 32k | NO - ceiling/tie-break | same 7.737708544B cutoff; case-insensitive repo-name tie-break selects internlm2-chat-7b | D: ND; PT: yes |
| 7.737708544 | internlm2_5-7b-chat | internlm/internlm2_5-7b-chat | 32k | NO - ceiling/tie-break | same 7.737708544B cutoff; case-insensitive repo-name tie-break selects internlm2-chat-7b | D: ND; PT: yes |
| 7.9 | gemma-3n-E4B-it | google/gemma-3n-E4B-it | 32k | NO - ceiling | 4.66B ceiling | D: ND; PT: yes |
| 7.996 | gemma-4-e4b-it | google/gemma-4-e4b-it | 128k | NO - ceiling | 4.66B ceiling | D: ND; PT: yes |
| 8.0 | granite-3.3-8b-instruct | ibm-granite/granite-3.3-8b-instruct | 128k | NO - ceiling | 4.66B ceiling | D: ND; PT: yes |
| 8.0+ | granite-8b/20b/34b-code-base/instruct (v1+v2, r1.1) | ibm-granite/granite-{8b,20b,34b}-code-* | 4k-128k | NO - ceiling | Granite gen-1/2 code family, all >=8B | D: ND; PT: mixed |
| 8.03 | Llama-3.1-8B-Instruct | meta-llama/Llama-3.1-8B-Instruct | 128k | NO - ceiling | 4.66B ceiling | D: ND; PT: yes |
| 8.030261248 | HARC-Llama-3.1-8B-Instruct | microsoft/HARC-Llama-3.1-8B-Instruct | 128k | NO - ceiling | above the 7.737708544B ceiling | D: ND; PT: yes |
| 8.030261248 | LLaMA-3-8B-SFR-SFT-R | Salesforce/LLaMA-3-8B-SFR-SFT-R | 8k | NO - ceiling | above the 7.737708544B ceiling | D: ND; PT: yes |
| 8.030263296 | Llama3-ChatQA-1.5-8B | nvidia/Llama3-ChatQA-1.5-8B | 8k | NO - ceiling | above the 7.737708544B ceiling | D: ND; PT: yes |
| 8.030326784 | Llama-3.1-Tulu-3-8B-SFT | allenai/Llama-3.1-Tulu-3-8B-SFT | 128k | NO - ceiling | above the 7.737708544B ceiling | D: ND; PT: yes |
| 8.054910976 | granite-8b-code-instruct-128k | ibm-granite/granite-8b-code-instruct-128k | 125k | NO - ceiling | above the 7.737708544B ceiling | D: ND; PT: yes |
| 8.054910976 | granite-8b-code-instruct-4k | ibm-granite/granite-8b-code-instruct-4k | 4k | NO - ceiling | above the 7.737708544B ceiling | D: ND; PT: yes |
| 8.170848256 | granite-3.0-8b-instruct | ibm-granite/granite-3.0-8b-instruct | 4k | NO - ceiling | above the 7.737708544B ceiling | D: ND; PT: yes |
| 8.170848256 | granite-3.1-8b-instruct | ibm-granite/granite-3.1-8b-instruct | 128k | NO - ceiling | above the 7.737708544B ceiling | D: ND; PT: yes |
| 8.170848256 | granite-3.2-8b-instruct | ibm-granite/granite-3.2-8b-instruct | 128k | NO - ceiling | above the 7.737708544B ceiling | D: ND; PT: yes |
| — | Qwen3-8B | Qwen/Qwen3-8B | 40k | NO - ceiling | above the 7.737708544B ceiling | D: yes (post) — Qwen3-32B (32B) or Qwen3-235B-A22B (235B total/22B active); PT: yes (multi-stage) |
| 8.4141056 | Mistral-NeMo-Minitron-8B-Instruct | nvidia/Mistral-NeMo-Minitron-8B-Instruct | 8k | NO - ceiling | above the 7.737708544B ceiling | D: ND; PT: yes |
| 8.54 | gemma-7b-it | google/gemma-7b-it | 8k | NO - ceiling | Gemma gen-1 7B = 8.5B params incl. embeddings | D: ND; PT: yes |
| 8.0 | internlm3-8b-instruct | internlm/internlm3-8b-instruct | 32k | NO - ceiling | above the 7.737708544B ceiling | D: ND; PT: yes |
| — | Yi-1.5-9B-Chat | 01-ai/Yi-1.5-9B-Chat | 4k | NO - ceiling | above the 7.737708544B ceiling | D: ND; PT: yes |
| 8.829407232 | Yi-1.5-9B-Chat-16K | 01-ai/Yi-1.5-9B-Chat-16K | 16k | NO - ceiling | above the 7.737708544B ceiling | D: ND; PT: yes |
| 8.829407232 | Yi-Coder-9B-Chat | 01-ai/Yi-Coder-9B-Chat | 128k | NO - ceiling | above the 7.737708544B ceiling | D: ND; PT: yes |
| 9.39995136 | glm-4-9b-chat-hf | zai-org/glm-4-9b-chat-hf | 128k | NO - ceiling | above the 7.737708544B ceiling | D: ND; PT: yes |
| 9.48385792 | glm-4-9b-chat-1m-hf | zai-org/glm-4-9b-chat-1m-hf | 1024k | NO - memory/window | full-window Q4 estimate 28.82 GiB exceeds the 16 GiB device limit | D: ND; PT: yes |
| — | Falcon3-10B-Instruct | tiiuae/Falcon3-10B-Instruct | 32k | NO - ceiling | above the 7.737708544B ceiling | D: no larger — depth-upscaled from Falcon3-7B (7B); PT: yes |
| 10.653904896 | xgen-small-9B-instruct-r | Salesforce/xgen-small-9B-instruct-r | 256k | NO - memory/window | full-window Q4 estimate 19.62 GiB exceeds the 16 GiB device limit | D: ND; PT: yes |
| 11.0 | Falcon2-11B | (no tiiuae repo on HF) | — | NO - not first-party + ceiling | Falcon gen-2: official repo absent from HF (third-party mirrors only, e.g. DevQuasar); 11B > ceiling anyway | D: ND; PT: ND |
| 12.14318592 | stablelm-2-12b-chat | stabilityai/stablelm-2-12b-chat | 4k | NO - ceiling | above the 7.737708544B ceiling | D: ND; PT: yes |
| 12.25 | Mistral-Nemo-Instruct-2407 | mistralai/Mistral-Nemo-Instruct-2407 | 128k | NO - ceiling | 4.66B ceiling | D: ND; PT: yes |
| 13.0 | Llama-1-13B (base) | meta-llama/Llama-1-13B | 2k | NO - no instruct variant + ceiling | same | D: ND; PT: no (base) |
| 13.0 | Llama-2-13B-Chat | meta-llama/Llama-2-13B-Chat | 4k | NO - ceiling | same; gated = sign license, not a rejection | D: ND; PT: yes |
| 13.7161984 | OLMo-2-1124-13B-Instruct | allenai/OLMo-2-1124-13B-Instruct | 4k | NO - ceiling | above the 7.737708544B ceiling | D: ND; PT: yes |
| 14.0 | Qwen-14B-Chat | Qwen/Qwen-14B-Chat | 8k | NO - ceiling | Qwen gen-1 | D: ND; PT: yes |
| 14.16729088 | Qwen1.5-14B-Chat | Qwen/Qwen1.5-14B-Chat | 32k | NO - ceiling | above the 7.737708544B ceiling | D: ND; PT: yes |
| 14.315784192 | Qwen1.5-MoE-A2.7B-Chat | Qwen/Qwen1.5-MoE-A2.7B-Chat | 32k | NO - ceiling | above the 7.737708544B ceiling | D: ND; PT: yes |
| 14.7 | Ministral-3-14B-Instruct-2512 | mistralai/Ministral-3-14B-Instruct-2512 | 256k | NO - ceiling | ceiling lowered | D: yes (pre) — Mistral Small 3.1 (24B); PT: yes (SFT+ODPO) |
| 14.8 | Qwen3-14B | Qwen/Qwen3-14B | 40k | NO - ceiling | above the 7.737708544B ceiling | D: yes (post) — Qwen3-32B (32B) or Qwen3-235B-A22B (235B total/22B active); PT: yes (multi-stage) |
| 14.770033664 | Qwen2.5-14B-Instruct | Qwen/Qwen2.5-14B-Instruct | 32k | NO - ceiling | above the 7.737708544B ceiling | D: ND; PT: yes |
| 14.770033664 | Qwen2.5-14B-Instruct-1M | Qwen/Qwen2.5-14B-Instruct-1M | 1010k | NO - memory/window | full-window Q4 estimate 61.24 GiB exceeds the 16 GiB device limit | D: ND; PT: yes |
| 14.770033664 | Qwen2.5-Coder-14B-Instruct | Qwen/Qwen2.5-Coder-14B-Instruct | 32k | NO - ceiling | above the 7.737708544B ceiling | D: ND; PT: yes |
| 20.0 | internlm-chat-20b | internlm/internlm-chat-20b | 4k | NO - ceiling | InternLM gen-1 | D: ND; PT: yes |
| 20.0 | internlm2-chat-20b / internlm2_5-20b-chat | internlm/internlm2-chat-20b | 32k | NO - ceiling | InternLM gen-2/2.5 20B | D: ND; PT: yes |
| 24.6 | Mistral-Small-3.2-24B-Instruct-2506 | mistralai/Mistral-Small-3.2-24B-Instruct-2506 | 128k | NO - ceiling | ceiling lowered | D: ND; PT: yes |
| 27.432 | gemma-3-27b-it | google/gemma-3-27b-it | 128k | NO - ceiling | ceiling lowered | D: yes (pre+post) — large IT teacher (name/size not disclosed); PT: yes (IT+RL) |
| 40.0 | LFM-40B (LFM gen-1) | LiquidAI/LFM-40B | — | NO - not on HF + ceiling | only gen-1 release; repo no longer listed on HF (API searches return nothing) and 40B > ceiling | D: ND; PT: ND |
| 40.0 | falcon-40b-instruct | tiiuae/falcon-40b-instruct | 2k | NO - ceiling | Falcon gen-1 | D: ND; PT: yes |
| 70.0 | Llama-2-70B-Chat | meta-llama/Llama-2-70B-Chat | 4k | NO - ceiling | same; gated = sign license, not a rejection | D: ND; PT: yes |
| 72.0 | Qwen-72B-Chat | Qwen/Qwen-72B-Chat | 32k | NO - ceiling | Qwen gen-1 | D: ND; PT: yes |
| 180.0 | falcon-180B-chat | tiiuae/falcon-180B-chat | 4k | NO - ceiling | Falcon gen-1 | D: ND; PT: yes |
| — | AI21-Jamba-Large-1.5 | ai21labs/AI21-Jamba-Large-1.5 | — | NO - ceiling/variant | Jamba family variant: >ceiling, FP8-only, or non-conversational | D: ND; PT: ND |
| — | AI21-Jamba-Large-1.6 | ai21labs/AI21-Jamba-Large-1.6 | — | NO - ceiling/variant | Jamba family variant: >ceiling, FP8-only, or non-conversational | D: ND; PT: ND |
| — | AI21-Jamba-Large-1.7 | ai21labs/AI21-Jamba-Large-1.7 | — | NO - ceiling/variant | Jamba family variant: >ceiling, FP8-only, or non-conversational | D: ND; PT: ND |
| — | AI21-Jamba-Large-1.7-FP8 | ai21labs/AI21-Jamba-Large-1.7-FP8 | — | NO - ceiling/variant | Jamba family variant: >ceiling, FP8-only, or non-conversational | D: ND; PT: ND |
| — | AI21-Jamba-Mini-1.5 | ai21labs/AI21-Jamba-Mini-1.5 | — | NO - ceiling/variant | Jamba family variant: >ceiling, FP8-only, or non-conversational | D: ND; PT: ND |
| — | AI21-Jamba-Mini-1.6 | ai21labs/AI21-Jamba-Mini-1.6 | — | NO - ceiling/variant | Jamba family variant: >ceiling, FP8-only, or non-conversational | D: ND; PT: ND |
| — | AI21-Jamba-Mini-1.7 | ai21labs/AI21-Jamba-Mini-1.7 | — | NO - ceiling/variant | Jamba family variant: >ceiling, FP8-only, or non-conversational | D: ND; PT: ND |
| — | AI21-Jamba-Mini-1.7-FP8 | ai21labs/AI21-Jamba-Mini-1.7-FP8 | — | NO - ceiling/variant | Jamba family variant: >ceiling, FP8-only, or non-conversational | D: ND; PT: ND |
| — | AI21-Jamba-Reasoning-3B-GGUF | ai21labs/AI21-Jamba-Reasoning-3B-GGUF | — | NO - ceiling/variant | Jamba family variant: >ceiling, FP8-only, or non-conversational | D: ND; PT: yes (SFT+DPO+RL) |
| — | AI21-Jamba2-Mini | ai21labs/AI21-Jamba2-Mini | — | NO - ceiling/variant | Jamba family variant: >ceiling, FP8-only, or non-conversational | D: ND; PT: ND |
| — | AI21-Jamba2-Mini-FP8 | ai21labs/AI21-Jamba2-Mini-FP8 | — | NO - ceiling/variant | Jamba family variant: >ceiling, FP8-only, or non-conversational | D: ND; PT: ND |
| — | Jamba-v0.1 | ai21labs/Jamba-v0.1 | — | NO - ceiling/variant | Jamba gen-1 (52B-A12B MoE): >ceiling | D: ND; PT: ND |
| — | DeepSeek-R1-Distill-* | deepseek-ai | — | NO - rule 2 | pure reasoning, no off switch | D: yes (post) — DeepSeek-R1 (671B total/37B active); PT: yes (reasoning) |
| — | gemma-2-9b-it | google/gemma-2-9b-it | 8k | NO - ceiling | 4.66B ceiling | D: yes (pre+post) — large teacher (name/size not disclosed); PT: yes (SFT+RLHF) |
| — | gemma-3-12b-it | google/gemma-3-12b-it | 128k | NO - ceiling | 4.66B ceiling | D: yes (pre+post) — large IT teacher (name/size not disclosed); PT: yes (IT+RL) |
| — | internlm2-math/math-plus, internlm2-*-reward, internlm2-step-prover, internlm-xcomposer* | internlm/ | — | NO - specialised | math/reward/prover/multimodal variants, not general conversational | D: ND; PT: mixed |
| — | LFM3-1.7B-DFlash2/DSpark | LiquidAI | — | NO - draft model | draft/speculative models, not standalone | D: ND; PT: ND |
| — | LFM3-VL-2B / LFM2.5-Audio-1.5B / LFM3-Omni-2B | LiquidAI | — | NO - multimodal | multimodal/audio, not text conversational | D: ND; PT: mixed |
| — | LFM2.5-1.2B-JP-202606 | LiquidAI/LFM2.5-1.2B-JP-202606 | — | NO - language-tuned | JP-language-tuned, not general conversational | D: ND; PT: ND |
| — | LFM2.5-700M (checked: does not exist) | LiquidAI/LFM2.5-700M | — | NO - does not exist | repo absent on HF | D: ND; PT: N/A |
| — | phi-1_5 | microsoft/phi-1_5 | — | NO - rule 1 | base, 2048 window | D: ND; PT: no (base) |
| — | Ministral-3-8B-Instruct-2512 | mistralai/Ministral-3-8B-Instruct-2512 | 256k | NO - ceiling | 4.66B ceiling | D: yes (pre) — Mistral Small 3.1 (24B); PT: yes (SFT+ODPO) |
| — | Qwen3.5-9B | Qwen/Qwen3.5-9B | 256k | NO - ceiling | 4.66B ceiling | D: ND; PT: yes |
| — | rwkv-4-169m-pile | RWKV/rwkv-4-169m-pile | — | NO - not supported by pinned llama.cpp | RWKV family: not convertible/supported by pinned llama.cpp b11669 (or pre-RWKV7 arch) | D: ND; PT: ND |
| — | rwkv-4-1b5-pile | RWKV/rwkv-4-1b5-pile | — | NO - not supported by pinned llama.cpp | RWKV family: not convertible/supported by pinned llama.cpp b11669 (or pre-RWKV7 arch) | D: ND; PT: ND |
| — | rwkv-4-3b-pile | RWKV/rwkv-4-3b-pile | — | NO - not supported by pinned llama.cpp | RWKV family: not convertible/supported by pinned llama.cpp b11669 (or pre-RWKV7 arch) | D: ND; PT: ND |
| — | rwkv-4-430m-pile | RWKV/rwkv-4-430m-pile | — | NO - not supported by pinned llama.cpp | RWKV family: not convertible/supported by pinned llama.cpp b11669 (or pre-RWKV7 arch) | D: ND; PT: ND |
| — | rwkv-4-world-169m | RWKV/rwkv-4-world-169m | — | NO - not supported by pinned llama.cpp | RWKV family: not convertible/supported by pinned llama.cpp b11669 (or pre-RWKV7 arch) | D: ND; PT: ND |
| — | rwkv-4-world-1b5 | RWKV/rwkv-4-world-1b5 | — | NO - not supported by pinned llama.cpp | RWKV family: not convertible/supported by pinned llama.cpp b11669 (or pre-RWKV7 arch) | D: ND; PT: ND |
| — | rwkv-4-world-3b | RWKV/rwkv-4-world-3b | — | NO - not supported by pinned llama.cpp | RWKV family: not convertible/supported by pinned llama.cpp b11669 (or pre-RWKV7 arch) | D: ND; PT: ND |
| — | rwkv-4-world-430m | RWKV/rwkv-4-world-430m | — | NO - not supported by pinned llama.cpp | RWKV family: not convertible/supported by pinned llama.cpp b11669 (or pre-RWKV7 arch) | D: ND; PT: ND |
| — | rwkv-5-world-1b5 | RWKV/rwkv-5-world-1b5 | — | NO - not supported by pinned llama.cpp | RWKV family: not convertible/supported by pinned llama.cpp b11669 (or pre-RWKV7 arch) | D: ND; PT: ND |
| — | rwkv-5-world-3b | RWKV/rwkv-5-world-3b | — | NO - not supported by pinned llama.cpp | RWKV family: not convertible/supported by pinned llama.cpp b11669 (or pre-RWKV7 arch) | D: ND; PT: ND |
| — | rwkv-6-world-1b6 | RWKV/rwkv-6-world-1b6 | — | NO - not supported by pinned llama.cpp | RWKV family: not convertible/supported by pinned llama.cpp b11669 (or pre-RWKV7 arch) | D: ND; PT: ND |
| — | rwkv-6-world-3b | RWKV/rwkv-6-world-3b | — | NO - not supported by pinned llama.cpp | RWKV family: not convertible/supported by pinned llama.cpp b11669 (or pre-RWKV7 arch) | D: ND; PT: ND |
| — | rwkv-6-world-7b | RWKV/rwkv-6-world-7b | — | NO - not supported by pinned llama.cpp | RWKV family: not convertible/supported by pinned llama.cpp b11669 (or pre-RWKV7 arch) | D: ND; PT: ND |
| — | rwkv-raven-1b5 | RWKV/rwkv-raven-1b5 | — | NO - not supported by pinned llama.cpp | RWKV family: not convertible/supported by pinned llama.cpp b11669 (or pre-RWKV7 arch) | D: ND; PT: ND |
| — | rwkv-raven-3b | RWKV/rwkv-raven-3b | — | NO - not supported by pinned llama.cpp | RWKV family: not convertible/supported by pinned llama.cpp b11669 (or pre-RWKV7 arch) | D: ND; PT: ND |
| — | RWKV7-1.5B-20260805 | RWKV/RWKV7-1.5B-20260805 | — | NO - not supported by pinned llama.cpp | RWKV family: not convertible/supported by pinned llama.cpp b11669 (or pre-RWKV7 arch) | D: ND; PT: ND |
| — | RWKV7-13.3B-20260805 | RWKV/RWKV7-13.3B-20260805 | — | NO - not supported by pinned llama.cpp | RWKV family: not convertible/supported by pinned llama.cpp b11669 (or pre-RWKV7 arch) | D: ND; PT: ND |
| — | RWKV7-2.9B-20260805 | RWKV/RWKV7-2.9B-20260805 | — | NO - not supported by pinned llama.cpp | RWKV family: not convertible/supported by pinned llama.cpp b11669 (or pre-RWKV7 arch) | D: ND; PT: ND |
| — | RWKV7-7.2B-20260805 | RWKV/RWKV7-7.2B-20260805 | — | NO - not supported by pinned llama.cpp | RWKV family: not convertible/supported by pinned llama.cpp b11669 (or pre-RWKV7 arch) | D: ND; PT: ND |
| — | RWKV7-G1j-1.5B-20260831 | RWKV/RWKV7-G1j-1.5B-20260831 | — | NO - not supported by pinned llama.cpp | RWKV family: not convertible/supported by pinned llama.cpp b11669 (or pre-RWKV7 arch) | D: ND; PT: ND |
| — | RWKV7-G1j-13.3B-20260831 | RWKV/RWKV7-G1j-13.3B-20260831 | — | NO - not supported by pinned llama.cpp | RWKV family: not convertible/supported by pinned llama.cpp b11669 (or pre-RWKV7 arch) | D: ND; PT: ND |
| — | RWKV7-G1j-2.9B-20260831 | RWKV/RWKV7-G1j-2.9B-20260831 | — | NO - not supported by pinned llama.cpp | RWKV family: not convertible/supported by pinned llama.cpp b11669 (or pre-RWKV7 arch) | D: ND; PT: ND |
| — | RWKV7-G1j-7.2B-20260831 | RWKV/RWKV7-G1j-7.2B-20260831 | — | NO - not supported by pinned llama.cpp | RWKV family: not convertible/supported by pinned llama.cpp b11669 (or pre-RWKV7 arch) | D: ND; PT: ND |
| — | RWKV7-G1k-1.5B-20260930 | RWKV/RWKV7-G1k-1.5B-20260930 | — | NO - not supported by pinned llama.cpp | RWKV family: not convertible/supported by pinned llama.cpp b11669 (or pre-RWKV7 arch) | D: ND; PT: ND |
| — | RWKV7-G1k-13.3B-20260930 | RWKV/RWKV7-G1k-13.3B-20260930 | — | NO - not supported by pinned llama.cpp | RWKV family: not convertible/supported by pinned llama.cpp b11669 (or pre-RWKV7 arch) | D: ND; PT: ND |
| — | RWKV7-G1k-2.9B-20260930 | RWKV/RWKV7-G1k-2.9B-20260930 | — | NO - not supported by pinned llama.cpp | RWKV family: not convertible/supported by pinned llama.cpp b11669 (or pre-RWKV7 arch) | D: ND; PT: ND |
| — | RWKV7-G1k-7.2B-20260930 | RWKV/RWKV7-G1k-7.2B-20260930 | — | NO - not supported by pinned llama.cpp | RWKV family: not convertible/supported by pinned llama.cpp b11669 (or pre-RWKV7 arch) | D: ND; PT: ND |
| — | RWKV7-G1l-1.5B-20261031 | RWKV/RWKV7-G1l-1.5B-20261031 | — | NO - not supported by pinned llama.cpp | RWKV family: not convertible/supported by pinned llama.cpp b11669 (or pre-RWKV7 arch) | D: ND; PT: ND |
| — | RWKV7-G1l-13.3B-20261031 | RWKV/RWKV7-G1l-13.3B-20261031 | — | NO - not supported by pinned llama.cpp | RWKV family: not convertible/supported by pinned llama.cpp b11669 (or pre-RWKV7 arch) | D: ND; PT: ND |
| — | RWKV7-G1l-2.9B-20261031 | RWKV/RWKV7-G1l-2.9B-20261031 | — | NO - not supported by pinned llama.cpp | RWKV family: not convertible/supported by pinned llama.cpp b11669 (or pre-RWKV7 arch) | D: ND; PT: ND |
| — | RWKV7-G1l-7.2B-20261031 | RWKV/RWKV7-G1l-7.2B-20261031 | — | NO - not supported by pinned llama.cpp | RWKV family: not convertible/supported by pinned llama.cpp b11669 (or pre-RWKV7 arch) | D: ND; PT: ND |
| — | RWKV7-G1m-1.5B-20261130 | RWKV/RWKV7-G1m-1.5B-20261130 | — | NO - not supported by pinned llama.cpp | RWKV family: not convertible/supported by pinned llama.cpp b11669 (or pre-RWKV7 arch) | D: ND; PT: ND |
| — | RWKV7-G1m-13.3B-20261130 | RWKV/RWKV7-G1m-13.3B-20261130 | — | NO - not supported by pinned llama.cpp | RWKV family: not convertible/supported by pinned llama.cpp b11669 (or pre-RWKV7 arch) | D: ND; PT: ND |
| — | RWKV7-G1m-2.9B-20261130 | RWKV/RWKV7-G1m-2.9B-20261130 | — | NO - not supported by pinned llama.cpp | RWKV family: not convertible/supported by pinned llama.cpp b11669 (or pre-RWKV7 arch) | D: ND; PT: ND |
| — | RWKV7-G1m-7.2B-20261130 | RWKV/RWKV7-G1m-7.2B-20261130 | — | NO - not supported by pinned llama.cpp | RWKV family: not convertible/supported by pinned llama.cpp b11669 (or pre-RWKV7 arch) | D: ND; PT: ND |
| — | RWKV7-G1n-1.5B-20261212 | RWKV/RWKV7-G1n-1.5B-20261212 | — | NO - not supported by pinned llama.cpp | RWKV family: not convertible/supported by pinned llama.cpp b11669 (or pre-RWKV7 arch) | D: ND; PT: ND |
| — | RWKV7-G1n-13.3B-20261212 | RWKV/RWKV7-G1n-13.3B-20261212 | — | NO - not supported by pinned llama.cpp | RWKV family: not convertible/supported by pinned llama.cpp b11669 (or pre-RWKV7 arch) | D: ND; PT: ND |
| — | RWKV7-G1n-2.9B-20261212 | RWKV/RWKV7-G1n-2.9B-20261212 | — | NO - not supported by pinned llama.cpp | RWKV family: not convertible/supported by pinned llama.cpp b11669 (or pre-RWKV7 arch) | D: ND; PT: ND |
| — | RWKV7-G1n-7.2B-20261212 | RWKV/RWKV7-G1n-7.2B-20261212 | — | NO - not supported by pinned llama.cpp | RWKV family: not convertible/supported by pinned llama.cpp b11669 (or pre-RWKV7 arch) | D: ND; PT: ND |
| — | RWKV7-Goose-Pile-1.47B-HF | RWKV/RWKV7-Goose-Pile-1.47B-HF | — | NO - not supported by pinned llama.cpp | RWKV family: not convertible/supported by pinned llama.cpp b11669 (or pre-RWKV7 arch) | D: ND; PT: ND |
| — | RWKV7-Goose-Pile-168M-HF | RWKV/RWKV7-Goose-Pile-168M-HF | — | NO - not supported by pinned llama.cpp | RWKV family: not convertible/supported by pinned llama.cpp b11669 (or pre-RWKV7 arch) | D: ND; PT: ND |
| — | RWKV7-Goose-Pile-421M-HF | RWKV/RWKV7-Goose-Pile-421M-HF | — | NO - not supported by pinned llama.cpp | RWKV family: not convertible/supported by pinned llama.cpp b11669 (or pre-RWKV7 arch) | D: ND; PT: ND |
| — | RWKV7-Goose-World2.8-0.1B-HF | RWKV/RWKV7-Goose-World2.8-0.1B-HF | — | NO - not supported by pinned llama.cpp | RWKV family: not convertible/supported by pinned llama.cpp b11669 (or pre-RWKV7 arch) | D: ND; PT: ND |
| — | RWKV7-Goose-World2.9-0.4B-HF | RWKV/RWKV7-Goose-World2.9-0.4B-HF | — | NO - not supported by pinned llama.cpp | RWKV family: not convertible/supported by pinned llama.cpp b11669 (or pre-RWKV7 arch) | D: ND; PT: ND |
| — | v6-Finch-1B6-HF | RWKV/v6-Finch-1B6-HF | — | NO - not supported by pinned llama.cpp | RWKV family: not convertible/supported by pinned llama.cpp b11669 (or pre-RWKV7 arch) | D: ND; PT: ND |
| — | v6-Finch-3B-HF | RWKV/v6-Finch-3B-HF | — | NO - not supported by pinned llama.cpp | RWKV family: not convertible/supported by pinned llama.cpp b11669 (or pre-RWKV7 arch) | D: ND; PT: ND |
| — | v6-Finch-7B-HF | RWKV/v6-Finch-7B-HF | — | NO - not supported by pinned llama.cpp | RWKV family: not convertible/supported by pinned llama.cpp b11669 (or pre-RWKV7 arch) | D: ND; PT: ND |
| — | v6-Finch-7B-World3-HF | RWKV/v6-Finch-7B-World3-HF | — | NO - not supported by pinned llama.cpp | RWKV family: not convertible/supported by pinned llama.cpp b11669 (or pre-RWKV7 arch) | D: ND; PT: ND |
| — | Apriel-1.5-15b-Thinker | ServiceNow-AI/Apriel-1.5-15b-Thinker | — | NO - ceiling/variant | Apriel family variant: base/agent/guard/voice or >ceiling | D: ND; PT: ND |
| — | Apriel-1.6-15b-Thinker | ServiceNow-AI/Apriel-1.6-15b-Thinker | — | NO - ceiling/variant | Apriel family variant: base/agent/guard/voice or >ceiling | D: ND; PT: ND |
| — | Apriel-1.6-15b-Thinker-GGUF | ServiceNow-AI/Apriel-1.6-15b-Thinker-GGUF | — | NO - ceiling/variant | Apriel family variant: base/agent/guard/voice or >ceiling | D: ND; PT: ND |
| — | Apriel-5B-Base | ServiceNow-AI/Apriel-5B-Base | — | NO - rule 1 | base/pretraining-only checkpoint; no chat template | D: ND; PT: no (base) |
| — | Apriel-Agent-26B-A4B-Preview | ServiceNow-AI/Apriel-Agent-26B-A4B-Preview | — | NO - ceiling/variant | Apriel family variant: base/agent/guard/voice or >ceiling | D: ND; PT: ND |
| — | Apriel-H1-15b-Thinker-SFT | ServiceNow-AI/Apriel-H1-15b-Thinker-SFT | — | NO - ceiling/variant | Apriel family variant: base/agent/guard/voice or >ceiling | D: ND; PT: yes |
| — | Apriel-Nemotron-15b-Thinker | ServiceNow-AI/Apriel-Nemotron-15b-Thinker | — | NO - ceiling/variant | Apriel family variant: base/agent/guard/voice or >ceiling | D: ND; PT: ND |
| — | Apriel-Voice-27B-preview | ServiceNow-AI/Apriel-Voice-27B-preview | — | NO - ceiling/variant | Apriel family variant: base/agent/guard/voice or >ceiling | D: ND; PT: ND |
| — | AprielGuard | ServiceNow-AI/AprielGuard | — | NO - ceiling/variant | Apriel family variant: base/agent/guard/voice or >ceiling | D: ND; PT: ND |
| — | SuperApriel-15b-Base | ServiceNow-AI/SuperApriel-15b-Base | — | NO - ceiling/variant | Apriel family variant: base/agent/guard/voice or >ceiling | D: ND; PT: no (base) |
| — | SuperApriel-15B-Instruct | ServiceNow-AI/SuperApriel-15B-Instruct | — | NO - ceiling/variant | Apriel family variant: base/agent/guard/voice or >ceiling | D: ND; PT: yes |

## Family versions (version x parameter variants x status)

One row per model version; parameter variants listed per row; status says
where each variant stands (rostered = in md/models.md; NO rows are in the
main table above with reasons).

| family | version | parameter variants | status |
|---|---|---|---|
| Apriel | 5B | Instruct, Base | Instruct NO - rule 5 (pinned converter); Base NO - rule 1 |
| Apriel | 15B thinkers / 26B agent / guard / voice | 15B, 26B, 27B | ceiling/specialised — NO rows |
| Falcon | 1 | rw-1B, rw-7B, 7B, 40B, 180B (+instruct/chat) | rw-1b base-only NO row; 7B+ ceiling — NO rows |
| Falcon | 2 | 11B | NO row — no first-party HF repo (mirrors only); >ceiling |
| Falcon | 3 | 1B, 3B, 7B, 10B | 1B/3B/7B rostered; 10B ceiling — NO row |
| Falcon | H1 | Tiny 90M/100M, 0.5B, 1.5B (Instruct+Deep), 3B, 7B | all listed instruct variants rostered |
| Gemma | 1 | 2B (2.5B params), 7B (8.5B params) | 2b-it rostered; 7b-it ceiling — NO row |
| Gemma | 2 | 2B, 9B, 27B | 2B rostered; 9B/27B ceiling — NO rows |
| Gemma | 3 | 270M, 1B, 4B, 12B, 27B | 270M/1B/4B rostered; 12B/27B ceiling — NO rows |
| Gemma | 3n | E2B, E4B | E2B rostered; E4B ceiling — NO row |
| Gemma | 4 | E2B, E4B | E2B rostered; E4B ceiling — NO row |
| Granite | 1 (code) | 3B, 8B, 20B, 34B (base+instruct, 2k/4k/8k) | 2k superseded by 128k (later rule-5 NO); 8B+ ceiling — NO row |
| Granite | 2 (code) | 3B, 8B, 20B, 34B (8k/128k, r1.1) | 3b-code-instruct-128k rule-6 NO (head dimension 80 vs block 32 for q4_0); 8B+ ceiling — NO row |
| Granite | 3.0 | 1B-A400M, 2B, 3B-A800M | all rostered |
| Granite | 3.1 | 1B-A400M, 2B, 3B-A800M, 8B | 1B/2B/3B rostered; 8B ceiling — NO row |
| Granite | 3.2 | 2B | rostered |
| Granite | 3.3 | 2B, 8B | 2B rostered; 8B ceiling — NO row |
| Granite | 4.0 | 350M, H-350M, micro, H-micro, 1B, H-1B, H-tiny | all rostered |
| Granite | 4.1 | 3B | rostered |
| Granite | 4.2 | 3B | rostered |
| Hunyuan | dense v1 | 0.5B, 1.8B, 4B, 7B | all rostered; thinking off via enable_thinking=False or /no_think |
| internlm | 1 | 7B, 20B (+chat, xcomposer multimodal) | chat 7B+ ceiling — NO rows |
| internlm | 2 | 1.8B, 7B, 20B (+chat/sft/math/reward) | 1.8B-chat NO - rule 5; 7B-chat rostered; 7B-sft ceiling/tie-break NO |
| internlm | 2.5 | 1.8B, 7B, 20B (+1m context) | 1.8B-Chat NO - rule 5; 7B ceiling/tie-break NO |
| internlm | 3 | 8B | ceiling — NO row |
| Jamba | 1 (v0.1) | 52B-A12B MoE | ceiling — NO row above |
| Jamba | 2 | 3B (fc), 3B (reasoning) | 3B-fc rostered (unmeasured); 3B-Reasoning NO - rule 2 (no off switch) + measured -1 |
| LFM | 1 | 40B (LFM-40B) | NO row — repo no longer on HF; 40B > ceiling |
| LFM | 2 | 350M, 700M, 1.2B, 2.6B | 700M rostered; others superseded by 2.5 — rows |
| LFM | 2.5 | 230M, 350M, 1.2B, 2.6B (+JP/audio/VL) | 230M/350M/1.2B/2.6B rostered; specialised NO rows |
| LFM | 3 | 1.7B (+draft/VL/omni/audio) | 1.7B NO - rule 5 (Lfm3ForCausalLM unsupported by pinned llama.cpp); specialised NO rows |
| Llama | 1 | 7B, 13B | base-only — NO rows |
| Llama | 2 | 7B, 13B, 70B (Chat) | ceiling — NO rows |
| Llama | 3.1 | 8B, 70B | ceiling — NO row (8B) |
| Llama | 3.2 | 1B, 3B | both rostered |
| MiniCPM | 1/2 (sft) | 1B, 2B | rostered |
| MiniCPM | S | 1B | restored to roster; generic tied-embedding safeguard added |
| MiniCPM | 3 | 4B | rostered; measured -1 (level 0 fails on every quant) |
| MiniCPM | 4 | 0.5B | rostered |
| MiniCPM | 5 | 1B, 2B (+SFT variants) | all rostered |
|ministral| 3 | 3B, 8B, 14B | 3B rostered; 8B/14B ceiling — NO rows |
| Mistral | mistral-7b / Nemo / Small | 7B v0.1/v0.2/v0.3, 12B, 24B | 7B instruct variants rostered; Nemo/Small ceiling — NO rows |
| OLMo | 1 | 1B, 7B (+hf/SFT/Instruct on 7B; OLMoE-1B-7B MoE) | 1B base-only NO; audited 7B and OLMoE instruct variants rostered |
| OLMo | 2 | 1B, 7B | both rostered |
| OLMo | 3 | 7B (Instruct+SFT) | both rostered |
| Phi | 1 / 1.5 / 2 | 1.3B, 1.3B, 2.7B | base-only — NO rows |
| Phi | 3-mini | 3.8B (4k + 128k windows) | 4k rostered; 128k NO - memory/window |
| Phi | 3.5-mini | 3.8B | rostered; measured -1 is not a rejection |
| Phi | 4-mini | 3.8B | rostered; measured -1 is not a rejection |
| Qwen | 1 | 1.8B, 7B, 14B, 72B (+Chat) | 1.8B-Chat NO - repo removed from HF; 7B+ ceiling — NO rows |
| Qwen | 1.5 | 0.5B, 1.8B, 4B, 7B, 14B, 72B + CodeQwen | 0.5/1.8/4/7B-Chat and CodeQwen-7B rostered; larger/base variants NO |
| Qwen | 2 | 0.5B, 1.5B, 7B (+Math) | instruct variants rostered; Math NO - rule 2 |
| Qwen | 2.5 | 0.5B, 1.5B, 3B, 7B, 14B+ (+Coder/HARC/Math) | 0.5/1.5/3/7B, Coder 0.5/1.5/3/7B and HARC-7B rostered; Math NO rule 2; larger NO |
| Qwen | 3 | 0.6B, 1.7B, 2B, 4B, 8B+ | 0.6/1.7/4B rostered; old 2B alias NO - duplicate redirect; 8B+ ceiling |
| Qwen | 3.5 | 0.8B, 2B, 4B, 9B, 27B, 397B-A17B | 0.8/2/4B rostered; 9B+ ceiling — NO rows |
| Ace | Instruct / Math | 1.5B, 7B | AceInstruct rostered; AceMath NO - rule 2 |
| Granite | 2 (dense) | 7B instruct | rostered |
| Nemotron | H / 3 / Llama-Nemotron | 4B class | Nemotron-H-4B, Nemotron-3-Nano-4B and Llama-3.1-Nemotron-Nano-4B-v1.1 rostered; reasoning toggles documented |
| Phi | MoE | tiny, mini | both rostered |
| StableLM | 2 | 1.6B chat / zephyr | both rostered |
| xGen | small | 4B instruct-r, 9B instruct-r | 4B rostered; 9B NO - memory/window |
| WeDLM | 1 | 7B Instruct | NO - converter + paper |
| RWKV | 4/5/6, v6-Finch, RWKV7 Pile/World/World3-HF, G1j-G1n | 0.1B-14B | all NO (pinned llama.cpp) — rows present |
| RWKV | 4/5/6, v6-Finch, RWKV7 Pile/World/World3-HF, G1j-G1n | 0.1B-14B | all NO (pinned llama.cpp) — rows present |
| SmolLM | 1 | 135M, 360M (+add-basics), 1.7B (+Instruct) | all listed instruct variants rostered |
| SmolLM | 2 | 135M, 360M, 1.7B (+16k) | all rostered |
| SmolLM | 3 | 3B | rostered |
| xLAM | 1 (v0.1) | 1b-fc-r, 7b-fc-r, 7b-r | all rostered |
| xLAM | 2 | 1B-fc-r, 3B-fc-r | both rostered |
| Yi | 1.5 | 1.5B Coder, 6B, 9B (Chat) | Coder-1.5B and 6B rostered; 9B ceiling — NO row |
