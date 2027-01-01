# all_models.md — the exhaustive model registry

Every model considered for the roster, all variants and repos, sorted by
parameter count ascending. `passes rules` is the verdict against
md/model-selection.md.
`md/models.md` is the subset with passes=yes, smallest-params-first, 64 rows.
Rejected entries live here with their reason (rejected-models.md was merged into this file and deleted).

For the main registry table below, `D` records explicit teacher–student knowledge distillation (including pruning plus logits), with `pre`/`post` marking the stage. `PT` records a documented post-pretraining stage (SFT, instruct/chat tuning, preference optimization, or RL); pretraining distillation alone is not PT. `ND` means not documented in the official sources checked, not proof of absence; `mixed` marks grouped rows with different checkpoint types, and `N/A` marks no checkpoint. Synthetic-data generation or same-size fine-tuning alone is not counted as D. Teacher names/sizes are given when published; `not disclosed` means the source does not publish them, and undisclosed size does not prove a larger teacher. `no larger` records a documented source that is not a larger teacher, including same-checkpoint specialists or depth up-scaling. Family membership alone does not imply PT: raw base and instruct derivatives can differ.

| params (B) | model | repo | window (binary k) | passes rules | note | training lineage |
|---|---|---|---|---|---|---|
| 0.135 | SmolLM2-135M-Instruct | HuggingFaceTB/SmolLM2-135M-Instruct | 8k | YES | rostered (md/models.md) | D: ND; PT: yes |
| 0.135 | SmolLM-135M-Instruct | HuggingFaceTB/SmolLM-135M-Instruct | 2k | YES | rostered (md/models.md); measured-fail exclusion reversed; head dimension 64 is divisible by the required block size 32 | D: ND; PT: yes |
| 0.230 | LFM2.5-230M | LiquidAI/LFM2.5-230M | 125k | YES | rostered (md/models.md) | D: yes (post) — LFM2.5-350M (350M); PT: yes (SFT+DPO+RL) |
| 0.268 | gemma-3-270m-it | google/gemma-3-270m-it | 32k | YES | rostered (md/models.md) | D: ND for this later checkpoint; PT: yes |
| 0.3524 | granite-4.0-350m | ibm-granite/granite-4.0-350m | 32k | YES | rostered (md/models.md) | D: ND; PT: yes |
| 0.354 | LFM2.5-350M | LiquidAI/LFM2.5-350M | 125k | YES | rostered (md/models.md) | D: ND; PT: yes |
| 0.36 | SmolLM-360M-Instruct | HuggingFaceTB/SmolLM-360M-Instruct | 2k | YES | rostered (md/models.md) | D: ND; PT: yes |
| 0.3618 | SmolLM2-360M-Instruct | HuggingFaceTB/SmolLM2-360M-Instruct | 8k | YES | rostered (md/models.md) | D: ND; PT: yes |
| 0.4339 | MiniCPM4-0.5B | openbmb/MiniCPM4-0.5B | 32k | YES | rostered (md/models.md) | D: ND; PT: ND (0.5B-specific) |
| 0.494 | Qwen2.5-0.5B-Instruct | Qwen/Qwen2.5-0.5B-Instruct | 32k | YES | rostered (md/models.md) | D: ND; PT: yes |
| 0.521 | Falcon-H1-0.5B-Instruct | tiiuae/Falcon-H1-0.5B-Instruct | 16k | YES | rostered (md/models.md) | D: ND; PT: yes |
| 0.539 | Hunyuan-0.5B-Instruct | tencent/Hunyuan-0.5B-Instruct | 256k | YES | rostered (md/models.md); earlier EOS/converter failure resolved, rerun in progress | D: ND; PT: yes |
| 0.742 | LFM2-700M | LiquidAI/LFM2-700M | 125k | YES | rostered (md/models.md) | D: yes (pre) — LFM1-7B (7B); PT: yes (SFT) |
| 0.7516 | Qwen3-0.6B | Qwen/Qwen3-0.6B | 40k | YES | rostered (md/models.md) | D: yes (post) — Qwen3-32B (32B) or Qwen3-235B-A22B (235B total/22B active); PT: yes (multi-stage) |
| 0.8734 | Qwen3.5-0.8B | Qwen/Qwen3.5-0.8B | 256k | YES | rostered (md/models.md) | D: ND; PT: yes |
| 1.000 | gemma-3-1b-it | google/gemma-3-1b-it | 32k | YES | rostered (md/models.md) | D: yes (pre+post) — large IT teacher (name/size not disclosed); PT: yes (IT+RL) |
| 1.0 | xLAM-1b-fc-r | Salesforce/xLAM-1b-fc-r | 16k | YES | rostered (md/models.md) | D: ND; PT: yes |
| 1.081 | MiniCPM5-1B | openbmb/MiniCPM5-1B | 128k | YES | rostered (md/models.md) | D: yes (post) — specialized RL teachers (names/sizes not disclosed); PT: yes (SFT+RL+OPD) |
| 1.170 | LFM2.5-1.2B-Instruct | LiquidAI/LFM2.5-1.2B-Instruct | 125k | YES | rostered (md/models.md) | D: ND; PT: yes |
| 1.236 | Llama-3.2-1B-Instruct | meta-llama/Llama-3.2-1B-Instruct | 128k | YES | rostered (md/models.md) | D: yes (pre) — Llama-3.1 8B (8B) pruning; Llama-3.1 8B (8B) and 70B (70B) logits; PT: yes (instruct) |
| 1.3 | phi-1 | microsoft/phi-1 | 2k | NO - rule 1 | base model, no chat template | D: ND; PT: no (base) |
| 1.36 | MiniCPM-1B-sft | openbmb/MiniCPM-1B-sft-bf16 | 4k | YES | rostered (md/models.md) | D: ND; PT: yes |
| 1.36 | MiniCPM-S-1B-sft | openbmb/MiniCPM-S-1B-sft | 4k | YES | rostered (md/models.md); measured-fail exclusion reversed; head dimension 64 passes the block-size rule; generic tied-embedding conversion safeguard added, rerun required | D: ND; PT: yes |
| 1.462 | granite-4.0-h-1b | ibm-granite/granite-4.0-h-1b | 128k | YES | rostered (md/models.md); measured-fail exclusion reversed; head dimension 128 is divisible by the required block size 32 | D: ND; PT: ND |
| 1.485 | OLMo-2-0425-1B-Instruct | allenai/OLMo-2-0425-1B-Instruct | 4k | YES | rostered (md/models.md) | D: ND; PT: yes |
| 1.527 | RWKV7-World-1.5B | RWKV/RWKV7-Goose-World3-1.5B-HF | 2k | NO - not supported by pinned llama.cpp | RWKV7 family dropped: base-only checkpoints, pinned llama.cpp | D: ND; PT: no (base) |
| 1.544 | Qwen2.5-1.5B-Instruct | Qwen/Qwen2.5-1.5B-Instruct | 32k | YES | rostered (md/models.md) | D: ND; PT: yes |
| 1.544 | xLAM-2-1b-fc-r | Salesforce/xLAM-2-1b-fc-r | 32k | YES | rostered (md/models.md) | D: ND; PT: yes |
| 1.555 | Falcon-H1-1.5B-Instruct | tiiuae/Falcon-H1-1.5B-Instruct | 128k | YES | rostered (md/models.md) | D: ND; PT: yes |
| 1.632 | granite-4.0-1b | ibm-granite/granite-4.0-1b | 128k | YES | rostered (md/models.md); measured-fail exclusion reversed; head dimension 128 is divisible by the required block size 32 | D: ND; PT: yes |
| 1.669 | Falcon3-1B-Instruct | tiiuae/Falcon3-1B-Instruct | 8k | YES | rostered (md/models.md) | D: yes (pre) — larger Falcon 3B model (3B; variant not disclosed); PT: yes (instruct) |
| 1.7 | SmolLM-1.7B-Instruct | HuggingFaceTB/SmolLM-1.7B-Instruct | 2k | YES | rostered (md/models.md) | D: ND; PT: yes |
| 1.711 | SmolLM2-1.7B-Instruct | HuggingFaceTB/SmolLM2-1.7B-Instruct | 8k | YES | rostered (md/models.md) | D: ND; PT: yes |
| 1.729 | LFM3-1.7B | LiquidAI/LFM3-1.7B | 256k | NO - rule 5 | Lfm3ForCausalLM not supported by pinned llama.cpp b11669 (hf-to-gguf: "Model Lfm3ForCausalLM is not supported"); all 735 candidates failed at launch, measured -1 | D: ND; PT: ND |
| 1.791 | Hunyuan-1.8B-Instruct | tencent/Hunyuan-1.8B-Instruct | 256k | YES | rostered (md/models.md) | D: ND; PT: yes |
| 1.8 | internlm2-chat-1_8b (-sft) | internlm/internlm2-chat-1_8b | 32k | NO - rule 5 | tokenizer.model rejected by pinned converter (sentencepiece: piece must not include null character); all 735 candidates failed at launch, measured -1 placeholder | D: ND; PT: yes |
| 1.837 | Qwen1.5-1.8B-Chat | Qwen/Qwen1.5-1.8B-Chat | 32k | YES | rostered (md/models.md) | D: ND; PT: yes |
| 1.84 | Qwen-1_8B-Chat | Qwen/Qwen-1_8B-Chat | 2k | NO - repo removed | Qwen org no longer hosts Qwen-1_8B-Chat (only base + Int4/Int8 reposts); all 735 candidates 404 at launch, measured -1 placeholder | D: ND; PT: yes |
| 1.889 | internlm2.5-1.8B-Chat | internlm/internlm2_5-1_8b-chat | 32k | NO - rule 5 | same tokenizer.model null-character failure as internlm2-chat-1_8b; all 735 candidates failed at launch, measured -1 placeholder | D: ND; PT: yes |
| 2.032 | Qwen3-1.7B | Qwen/Qwen3-1.7B | 40k | YES | rostered (md/models.md) | D: yes (post) — Qwen3-32B (32B) or Qwen3-235B-A22B (235B total/22B active); PT: yes (multi-stage) |
| 2.274 | Qwen3-2B | Qwen/Qwen3-2B | 256k | YES | rostered (md/models.md) | D: ND for this checkpoint; PT: ND for this checkpoint |
| 2.274 | Qwen3.5-2B | Qwen/Qwen3.5-2B | 256k | YES | rostered (md/models.md) | D: ND; PT: yes |
| 2.5 | gemma-2b-it | google/gemma-2b-it | 8k | YES | rostered (md/models.md) | D: ND; PT: yes |
| 2.517 | MiniCPM5-2B | openbmb/MiniCPM5-2B | 128k | YES | rostered (md/models.md) | D: yes (post) — specialized RL teachers (names/sizes not disclosed); PT: yes (SFT+RL+OPD) |
| 2.534 | granite-3.1-2b-instruct | ibm-granite/granite-3.1-2b-instruct | 128k | YES | rostered (md/models.md) | D: ND; PT: yes |
| 2.534 | granite-3.2-2b-instruct | ibm-granite/granite-3.2-2b-instruct | 128k | YES | rostered (md/models.md) | D: ND; PT: yes |
| 2.534 | granite-3.3-2b-instruct | ibm-granite/granite-3.3-2b-instruct | 128k | YES | rostered (md/models.md) | D: ND; PT: yes |
| 2.614 | gemma-2-2b-it | google/gemma-2-2b-it | 8k | YES | rostered (md/models.md) | D: yes (pre+post) — large teacher (name/size not disclosed); PT: yes (SFT+RLHF) |
| 2.634 | granite-3.0-2b-instruct | ibm-granite/granite-3.0-2b-instruct | 4k | YES | rostered (md/models.md) | D: ND; PT: yes |
| 2.697 | LFM2.5-2.6B | LiquidAI/LFM2.5-2.6B | 128k | YES | rostered (md/models.md) | D: no larger (post) — LFM2.5-2.6B SFT-checkpoint specialists (2.6B); PT: yes (SFT+MOPD+RL) |
| 2.7 | phi-2 | microsoft/phi-2 | 2k | NO - rule 1 | base model, no chat template | D: ND; PT: no (base) |
| 2.725 | MiniCPM-2B-sft | openbmb/MiniCPM-2B-sft-bf16 | 4k | YES | rostered (md/models.md) | D: ND; PT: yes |
| 2.948 | RWKV7-World-2.9B | RWKV/RWKV7-Goose-World3-2.9B-HF | 2k | NO - rule 5 | not convertible by pinned llama.cpp b11669 | D: ND; PT: no (base) |
| 3.029 | AI21-Jamba2-3B | ai21labs/AI21-Jamba2-3B | 256k | YES | rostered (md/models.md) | D: ND; PT: yes |
| 3.075 | SmolLM3-3B | HuggingFaceTB/SmolLM3-3B | 64k | YES | rostered (md/models.md) | D: ND; PT: yes |
| 3.086 | Qwen2.5-3B-Instruct | Qwen/Qwen2.5-3B-Instruct | 32k | YES | rostered (md/models.md) | D: ND; PT: yes |
| 3.086 | xLAM-2-3b-fc-r | Salesforce/xLAM-2-3b-fc-r | 32k | YES | rostered (md/models.md) | D: ND; PT: yes |
| 3.1 | granite-3b-code-instruct-2k | ibm-granite/granite-3b-code-instruct-2k | 2k | NO - replaced | superseded by granite-3b-code-instruct-128k; slot reassigned to gemma-4-e2b-it | D: ND; PT: yes |
| 3.1 | granite-3b-code-instruct-128k | ibm-granite/granite-3b-code-instruct-128k | 125k | NO - rule 6 | head dimension 80 is not divisible by the block size 32 required by both q4_0 and q5_0 K/V; neither required matched cell can serve | D: ND; PT: yes |
| 3.149 | Falcon-H1-3B-Instruct | tiiuae/Falcon-H1-3B-Instruct | 128k | YES | rostered (md/models.md) | D: ND; PT: yes |
| 3.197 | AI21-Jamba-Reasoning-3B | ai21labs/AI21-Jamba-Reasoning-3B | 256k | NO - rule 2 | no reasoning off switch (no enable_thinking in chat template; Reasoning name) — measured -1 confirms; level-0 time_limit on all quants | D: ND; PT: yes (SFT+DPO+RL) |
| 3.213 | Llama-3.2-3B-Instruct | meta-llama/Llama-3.2-3B-Instruct | 128k | YES | rostered (md/models.md) | D: yes (pre) — Llama-3.1 8B (8B) pruning; Llama-3.1 8B (8B) and 70B (70B) logits; PT: yes (instruct) |
| 3.228 | Falcon3-3B-Instruct | tiiuae/Falcon3-3B-Instruct | 32k | YES | rostered (md/models.md) | D: yes (pre) — Falcon3-7B-Base (7B); PT: yes (instruct) |
| 3.403 | granite-4.0-micro | ibm-granite/granite-4.0-micro | 128k | YES | rostered (md/models.md) | D: ND; PT: yes |
| 3.403 | granite-4.1-3b | ibm-granite/granite-4.1-3b | 128k | YES | rostered (md/models.md) | D: ND; PT: yes |
| 3.66 | granite-4.2-3b | ibm-granite/granite-4.2-3b | 128k | YES | rostered (md/models.md) | D: ND; PT: yes |
| 3.821 | Phi-3-mini-4k-instruct | microsoft/Phi-3-mini-4k-instruct | 4k | YES | rostered (md/models.md); earlier conversion/time_limit artifacts cleared for rerun | D: ND; PT: yes |
| 3.821 | Phi-3.5-mini-instruct | microsoft/Phi-3.5-mini-instruct | 128k | YES | rostered (md/models.md); earlier conversion/time_limit artifacts cleared for rerun | D: ND; PT: yes |
| 3.836 | phi-4-mini-instruct | microsoft/phi-4-mini-instruct | 128k | YES | rostered (md/models.md); earlier conversion/time_limit artifacts cleared for rerun | D: ND; PT: yes |
| 3.849 | Ministral-3-3B-Instruct-2512 | mistralai/Ministral-3-3B-Instruct-2512 | 256k | YES | rostered (md/models.md) | D: yes (pre) — Mistral Small 3.1 (24B); PT: yes (SFT+ODPO) |
| 4.022 | Qwen3-4B-Instruct-2507 | Qwen/Qwen3-4B-Instruct-2507 | 256k | YES | rostered (md/models.md); earlier conversion/time_limit artifacts cleared for rerun | D: ND for this update; PT: yes (multi-stage) |
| 4.074 | MiniCPM3-4B | openbmb/MiniCPM3-4B | 32k | YES | rostered (md/models.md); earlier conversion/time_limit artifacts cleared for rerun | D: ND; PT: ND |
| 4.222 | Hunyuan-4B-Instruct | tencent/Hunyuan-4B-Instruct | 256k | YES | rostered (md/models.md) | D: ND; PT: yes |
| 4.3 | gemma-3-4b-it | google/gemma-3-4b-it | 128k | YES | rostered (md/models.md); earlier conversion/time_limit artifacts cleared for rerun | D: yes (pre+post) — large IT teacher (name/size not disclosed); PT: yes (IT+RL) |
| 4.66 | Qwen3.5-4B | Qwen/Qwen3.5-4B | 256k | YES | rostered (md/models.md); earlier conversion/time_limit artifacts cleared for rerun | D: ND; PT: yes |
| 4.832 | Apriel-5B-Instruct | ServiceNow-AI/Apriel-5B-Instruct | 16k | NO - rule 5 | AprielForCausalLM is not supported by pinned converter b29c606e2 (no conversion/apriel.py) | D: ND; PT: yes |
| 5.123 | gemma-4-e2b-it | google/gemma-4-e2b-it | 128k | NO - ceiling | 4.66B ceiling; previously rostered; historical results retained | D: ND; PT: yes |
| 5.439 | gemma-3n-E2B-it | google/gemma-3n-E2B-it | 32k | NO - ceiling | 4.66B ceiling; SmolLM-135M-Instruct restored; historical results retained | D: ND; PT: yes |
| 6.061 | Yi-1.5-6B-Chat | 01-ai/Yi-1.5-6B-Chat | 4k | NO - ceiling | 4.66B ceiling; granite-4.0-1b restored; previous ceiling was 6.061B | D: ND; PT: yes |
| 6.919 | OLMoE-1B-7B-0924-Instruct | allenai/OLMoE-1B-7B-0924-Instruct | 4k | NO - ceiling | 4.66B ceiling; previously rostered after the Granite quant rejection; previous ceiling was 6.919B | D: ND; PT: yes |
| 7.248 | mistral-7b-instruct-v0.3 | mistralai/mistral-7b-instruct-v0.3 | 32k | NO - ceiling | 4.66B ceiling | D: ND; PT: yes |
| 7.298 | Falcon-H1-7B-Instruct | tiiuae/Falcon-H1-7B-Instruct | 256k | NO - ceiling | 4.66B ceiling | D: ND; PT: yes |
| 7.3 | Falcon3-7B-Instruct | tiiuae/Falcon3-7B-Instruct | 32k | NO - ceiling | 4.66B ceiling | D: ND; PT: yes |
| 7.5 | Qwen2.5-7B-Instruct | Qwen/Qwen2.5-7B-Instruct | 32k | NO - ceiling | 4.66B ceiling | D: ND; PT: yes |
| 7.9 | gemma-3n-E4B-it | google/gemma-3n-E4B-it | 32k | NO - ceiling | 4.66B ceiling | D: ND; PT: yes |
| 7.996 | gemma-4-e4b-it | google/gemma-4-e4b-it | 128k | NO - ceiling | 4.66B ceiling | D: ND; PT: yes |
| 8.0 | granite-3.3-8b-instruct | ibm-granite/granite-3.3-8b-instruct | 128k | NO - ceiling | 4.66B ceiling | D: ND; PT: yes |
| 7.0 | Llama-1-7B (base) | meta-llama/Llama-1-7B | 2k | NO - no instruct variant + ceiling | Llama-1 shipped base-only; no conversational checkpoint exists | D: ND; PT: no (base) |
| 13.0 | Llama-1-13B (base) | meta-llama/Llama-1-13B | 2k | NO - no instruct variant + ceiling | same | D: ND; PT: no (base) |
| 7.0 | Llama-2-7B-Chat | meta-llama/Llama-2-7B-Chat | 4k | NO - ceiling | smallest Llama-2 chat is 7B > 4.66B ceiling (gated license: sign-in only, not a rejection) | D: ND; PT: yes |
| 13.0 | Llama-2-13B-Chat | meta-llama/Llama-2-13B-Chat | 4k | NO - ceiling | same; gated = sign license, not a rejection | D: ND; PT: yes |
| 70.0 | Llama-2-70B-Chat | meta-llama/Llama-2-70B-Chat | 4k | NO - ceiling | same; gated = sign license, not a rejection | D: ND; PT: yes |
| 7.0 | OLMo-2-1124-7B-Instruct | allenai/OLMo-2-1124-7B-Instruct | 4k | NO - ceiling | 4.66B ceiling | D: ND; PT: yes |
| — | OLMo-3-7B-Instruct | allenai/OLMo-3-7B-Instruct | 64k | NO - ceiling | 4.66B ceiling | D: ND; PT: yes |
| — | gemma-3-12b-it | google/gemma-3-12b-it | 128k | NO - ceiling | 4.66B ceiling | D: yes (pre+post) — large IT teacher (name/size not disclosed); PT: yes (IT+RL) |
| — | gemma-2-9b-it | google/gemma-2-9b-it | 8k | NO - ceiling | 4.66B ceiling | D: yes (pre+post) — large teacher (name/size not disclosed); PT: yes (SFT+RLHF) |
| — | Qwen3-8B | Qwen/Qwen3-8B | 40k | NO - ceiling | 4.66B ceiling | D: yes (post) — Qwen3-32B (32B) or Qwen3-235B-A22B (235B total/22B active); PT: yes (multi-stage) |
| — | Qwen3.5-9B | Qwen/Qwen3.5-9B | 256k | NO - ceiling | 4.66B ceiling | D: ND; PT: yes |
| — | Yi-1.5-9B-Chat | 01-ai/Yi-1.5-9B-Chat | 4k | NO - ceiling | 4.66B ceiling | D: ND; PT: yes |
| — | Falcon3-10B-Instruct | tiiuae/Falcon3-10B-Instruct | 32k | NO - ceiling | 4.66B ceiling | D: no larger — depth-upscaled from Falcon3-7B (7B); PT: yes |
| — | Ministral-3-8B-Instruct-2512 | mistralai/Ministral-3-8B-Instruct-2512 | 256k | NO - ceiling | 4.66B ceiling | D: yes (pre) — Mistral Small 3.1 (24B); PT: yes (SFT+ODPO) |
| 8.03 | Llama-3.1-8B-Instruct | meta-llama/Llama-3.1-8B-Instruct | 128k | NO - ceiling | 4.66B ceiling | D: ND; PT: yes |
| 12.25 | Mistral-Nemo-Instruct-2407 | mistralai/Mistral-Nemo-Instruct-2407 | 128k | NO - ceiling | 4.66B ceiling | D: ND; PT: yes |
| 14.7 | Ministral-3-14B-Instruct-2512 | mistralai/Ministral-3-14B-Instruct-2512 | 256k | NO - ceiling | ceiling lowered | D: yes (pre) — Mistral Small 3.1 (24B); PT: yes (SFT+ODPO) |
| 14.8 | Qwen3-14B | Qwen/Qwen3-14B | 40k | NO - ceiling | ceiling lowered | D: yes (post) — Qwen3-32B (32B) or Qwen3-235B-A22B (235B total/22B active); PT: yes (multi-stage) |
| 24.6 | Mistral-Small-3.2-24B-Instruct-2506 | mistralai/Mistral-Small-3.2-24B-Instruct-2506 | 128k | NO - ceiling | ceiling lowered | D: ND; PT: yes |
| 27.432 | gemma-3-27b-it | google/gemma-3-27b-it | 128k | NO - ceiling | ceiling lowered | D: yes (pre+post) — large IT teacher (name/size not disclosed); PT: yes (IT+RL) |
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
| — | Apriel-1.5-15b-Thinker | ServiceNow-AI/Apriel-1.5-15b-Thinker | — | NO - ceiling/variant | Apriel family variant: base/agent/guard/voice or >ceiling | D: ND; PT: ND |
| — | Apriel-1.6-15b-Thinker | ServiceNow-AI/Apriel-1.6-15b-Thinker | — | NO - ceiling/variant | Apriel family variant: base/agent/guard/voice or >ceiling | D: ND; PT: ND |
| — | Apriel-1.6-15b-Thinker-GGUF | ServiceNow-AI/Apriel-1.6-15b-Thinker-GGUF | — | NO - ceiling/variant | Apriel family variant: base/agent/guard/voice or >ceiling | D: ND; PT: ND |
| — | Apriel-5B-Base | ServiceNow-AI/Apriel-5B-Base | — | NO - rule 1 | base/pretraining-only checkpoint; no chat template | D: ND; PT: no (base) |
| — | Apriel-Agent-26B-A4B-Preview | ServiceNow-AI/Apriel-Agent-26B-A4B-Preview | — | NO - ceiling/variant | Apriel family variant: base/agent/guard/voice or >ceiling | D: ND; PT: ND |
| — | Apriel-H1-15b-Thinker-SFT | ServiceNow-AI/Apriel-H1-15b-Thinker-SFT | — | NO - ceiling/variant | Apriel family variant: base/agent/guard/voice or >ceiling | D: ND; PT: yes |
| — | Apriel-Nemotron-15b-Thinker | ServiceNow-AI/Apriel-Nemotron-15b-Thinker | — | NO - ceiling/variant | Apriel family variant: base/agent/guard/voice or >ceiling | D: ND; PT: ND |
| — | Apriel-Voice-27B-preview | ServiceNow-AI/Apriel-Voice-27B-preview | — | NO - ceiling/variant | Apriel family variant: base/agent/guard/voice or >ceiling | D: ND; PT: ND |
| — | AprielGuard | ServiceNow-AI/AprielGuard | — | NO - ceiling/variant | Apriel family variant: base/agent/guard/voice or >ceiling | D: ND; PT: ND |
| — | DeepSeek-R1-Distill-* | deepseek-ai | — | NO - rule 2 | pure reasoning, no off switch | D: yes (post) — DeepSeek-R1 (671B total/37B active); PT: yes (reasoning) |
| — | Jamba-v0.1 | ai21labs/Jamba-v0.1 | — | NO - ceiling/variant | Jamba gen-1 (52B-A12B MoE): >ceiling | D: ND; PT: ND |
| 7.0 | Qwen-7B-Chat | Qwen/Qwen-7B-Chat | 32k | NO - ceiling | Qwen gen-1: smallest chat above 1.8B is 7B > 4.66B | D: ND; PT: yes |
| 14.0 | Qwen-14B-Chat | Qwen/Qwen-14B-Chat | 8k | NO - ceiling | Qwen gen-1 | D: ND; PT: yes |
| 72.0 | Qwen-72B-Chat | Qwen/Qwen-72B-Chat | 32k | NO - ceiling | Qwen gen-1 | D: ND; PT: yes |
| 8.54 | gemma-7b-it | google/gemma-7b-it | 8k | NO - ceiling | Gemma gen-1 7B = 8.5B params incl. embeddings | D: ND; PT: yes |
| 8.0+ | granite-8b/20b/34b-code-base/instruct (v1+v2, r1.1) | ibm-granite/granite-{8b,20b,34b}-code-* | 4k-128k | NO - ceiling | Granite gen-1/2 code family, all >=8B | D: ND; PT: mixed |
| 40.0 | LFM-40B (LFM gen-1) | LiquidAI/LFM-40B | — | NO - not on HF + ceiling | only gen-1 release; repo no longer listed on HF (API searches return nothing) and 40B > ceiling | D: ND; PT: ND |
| 1.3 | falcon-rw-1b | tiiuae/falcon-rw-1b | 2k | NO - rule 1 | Falcon gen-1: RefinedWeb base, no instruct/chat checkpoint at 1B | D: ND; PT: no (base) |
| 7.0 | falcon-7b-instruct | tiiuae/falcon-7b-instruct | 2k | NO - ceiling | Falcon gen-1 instruct starts at 7B | D: ND; PT: yes |
| 40.0 | falcon-40b-instruct | tiiuae/falcon-40b-instruct | 2k | NO - ceiling | Falcon gen-1 | D: ND; PT: yes |
| 180.0 | falcon-180B-chat | tiiuae/falcon-180B-chat | 4k | NO - ceiling | Falcon gen-1 | D: ND; PT: yes |
| 11.0 | Falcon2-11B | (no tiiuae repo on HF) | — | NO - not first-party + ceiling | Falcon gen-2: official repo absent from HF (third-party mirrors only, e.g. DevQuasar); 11B > ceiling anyway | D: ND; PT: ND |
| 1.0 | OLMo-1B / OLMo-1B-hf | allenai/OLMo-1B, allenai/OLMo-1B-hf | 2k | NO - rule 1 | OLMo gen-1: 1B is base-only, no instruct checkpoint exists | D: ND; PT: no (base) |
| 7.0 | OLMo-7B-Instruct / SFT | allenai/OLMo-7B-Instruct | — | NO - ceiling | OLMo gen-1 7B | D: ND; PT: yes |
| 7.0 | internlm-chat-7b | internlm/internlm-chat-7b | 2k | NO - ceiling | InternLM gen-1 chat starts at 7B | D: ND; PT: yes |
| 20.0 | internlm-chat-20b | internlm/internlm-chat-20b | 4k | NO - ceiling | InternLM gen-1 | D: ND; PT: yes |
| 7.0 | internlm2-chat-7b / internlm2_5-7b-chat | internlm/internlm2-chat-7b | 32k | NO - ceiling | InternLM gen-2/2.5 7B | D: ND; PT: yes |
| 20.0 | internlm2-chat-20b / internlm2_5-20b-chat | internlm/internlm2-chat-20b | 32k | NO - ceiling | InternLM gen-2/2.5 20B | D: ND; PT: yes |
| 8.0 | internlm3-8b-instruct | internlm/internlm3-8b-instruct | 32k | NO - ceiling | InternLM gen-3 | D: ND; PT: yes |
| — | internlm2-math/math-plus, internlm2-*-reward, internlm2-step-prover, internlm-xcomposer* | internlm/ | — | NO - specialised | math/reward/prover/multimodal variants, not general conversational | D: ND; PT: mixed |
| — | LFM2.5-1.2B-JP-202606 | LiquidAI/LFM2.5-1.2B-JP-202606 | — | NO - language-tuned | JP-language-tuned, not general conversational | D: ND; PT: ND |
| — | LFM2.5-700M (checked: does not exist) | LiquidAI/LFM2.5-700M | — | NO - does not exist | repo absent on HF | D: ND; PT: N/A |
| — | LFM3-1.7B-DFlash2/DSpark | LiquidAI | — | NO - draft model | draft/speculative models, not standalone | D: ND; PT: ND |
| — | LFM3-VL-2B / LFM2.5-Audio-1.5B / LFM3-Omni-2B | LiquidAI | — | NO - multimodal | multimodal/audio, not text conversational | D: ND; PT: mixed |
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
| — | SuperApriel-15B-Instruct | ServiceNow-AI/SuperApriel-15B-Instruct | — | NO - ceiling/variant | Apriel family variant: base/agent/guard/voice or >ceiling | D: ND; PT: yes |
| — | SuperApriel-15b-Base | ServiceNow-AI/SuperApriel-15b-Base | — | NO - ceiling/variant | Apriel family variant: base/agent/guard/voice or >ceiling | D: ND; PT: no (base) |
| — | phi-1_5 | microsoft/phi-1_5 | — | NO - rule 1 | base, 2048 window | D: ND; PT: no (base) |
| — | phi-3-mini-128k-instruct | microsoft/Phi-3-mini-128k-instruct | — | NO - ceiling (slot) | 3.8B > slots; window variant noted | D: ND; PT: yes |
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
| — | v6-Finch-1B6-HF | RWKV/v6-Finch-1B6-HF | — | NO - not supported by pinned llama.cpp | RWKV family: not convertible/supported by pinned llama.cpp b11669 (or pre-RWKV7 arch) | D: ND; PT: ND |
| — | v6-Finch-3B-HF | RWKV/v6-Finch-3B-HF | — | NO - not supported by pinned llama.cpp | RWKV family: not convertible/supported by pinned llama.cpp b11669 (or pre-RWKV7 arch) | D: ND; PT: ND |
| — | v6-Finch-7B-HF | RWKV/v6-Finch-7B-HF | — | NO - not supported by pinned llama.cpp | RWKV family: not convertible/supported by pinned llama.cpp b11669 (or pre-RWKV7 arch) | D: ND; PT: ND |
| — | v6-Finch-7B-World3-HF | RWKV/v6-Finch-7B-World3-HF | — | NO - not supported by pinned llama.cpp | RWKV family: not convertible/supported by pinned llama.cpp b11669 (or pre-RWKV7 arch) | D: ND; PT: ND |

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
| Falcon | 3 | 1B, 3B, 7B, 10B | 1B/3B rostered; 7B/10B ceiling — NO rows |
| Falcon | H1 | 0.5B, 1.5B, 3B, 7B | 0.5/1.5/3B rostered; 7B ceiling — NO row |
| Gemma | 1 | 2B (2.5B params), 7B (8.5B params) | 2b-it rostered; 7b-it ceiling — NO row |
| Gemma | 2 | 2B, 9B, 27B | 2B rostered; 9B/27B ceiling — NO rows |
| Gemma | 3 | 270M, 1B, 4B, 12B, 27B | 270M/1B/4B rostered; 12B/27B ceiling — NO rows |
| Gemma | 3n | E2B, E4B | E2B/E4B ceiling — NO rows |
| Gemma | 4 | E2B, E4B | E2B/E4B ceiling — NO rows |
| Granite | 1 (code) | 3B, 8B, 20B, 34B (base+instruct, 2k/4k/8k) | 2k superseded by 128k (later rule-5 NO); 8B+ ceiling — NO row |
| Granite | 2 (code) | 3B, 8B, 20B, 34B (8k/128k, r1.1) | 3b-code-instruct-128k rule-6 NO (head dimension 80 vs block 32 for q4_0/q5_0); 8B+ ceiling — NO row |
| Granite | 3.0 | 2B | rostered (measured) |
| Granite | 3.1 | 2B | rostered |
| Granite | 3.2 | 2B | rostered |
| Granite | 3.3 | 2B, 8B | 2B rostered; 8B ceiling — NO row |
| Granite | 4.0 | 350M, H-350M, micro, H-micro, 1B, H-1B | 350M/micro/H-350M rostered; 1B/H-1B restored — YES rows |
| Granite | 4.1 | 3B | rostered |
| Granite | 4.2 | 3B | rostered |
| Hunyuan | dense v1 | 0.5B, 1.8B, 4B, 7B | 0.5/1.8B rostered (0.5B measured -1); 4B rostered; 7B ceiling — NO row |
| internlm | 1 | 7B, 20B (+chat, xcomposer multimodal) | chat 7B+ ceiling — NO rows |
| internlm | 2 | 1.8B, 7B, 20B (+chat/sft/math/reward) | 1.8B-chat NO - rule 5 (tokenizer); 7B+ ceiling — NO rows |
| internlm | 2.5 | 1.8B, 7B, 20B (+1m context) | 1.8B-Chat NO - rule 5 (tokenizer); 7B+ ceiling — NO rows |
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
| MiniCPM | 5 | 1B, 2B | rostered |
|ministral| 3 | 3B, 8B, 14B | 3B rostered; 8B/14B ceiling — NO rows |
| Mistral | mistral-7b / Nemo / Small | 7B, 12B, 24B | ceiling — NO rows |
| OLMo | 1 | 1B, 7B (+hf/SFT/Instruct on 7B; OLMoE-1B-7B MoE) | 1B base-only NO row; OLMoE and other 7B variants ceiling — NO rows |
| OLMo | 2 | 1B, 7B | 1B rostered; 7B ceiling — NO row |
| OLMo | 3 | 7B | ceiling — NO row |
| Phi | 1 / 1.5 / 2 | 1.3B, 1.3B, 2.7B | base-only — NO rows |
| Phi | 3-mini | 3.8B (4k + 128k windows) | both rostered; measured -1 is not a rejection |
| Phi | 3.5-mini | 3.8B | rostered; measured -1 is not a rejection |
| Phi | 4-mini | 3.8B | rostered; measured -1 is not a rejection |
| Qwen | 1 | 1.8B, 7B, 14B, 72B (+Chat) | 1.8B-Chat NO - repo removed from HF; 7B+ ceiling — NO rows |
| Qwen | 1.5 | 0.5B, 1.8B, 4B, 7B, 14B, 72B | 1.8B-Chat rostered; rest base/ceiling — NO rows |
| Qwen | 2.5 | 0.5B, 1.5B, 3B, 7B, 14B, 32B, 72B | 0.5/1.5/3B rostered; 7B+ ceiling — NO rows |
| Qwen | 3 | 0.6B, 1.7B, 2B, 4B, 8B, 14B, 30B-A3B, 235B-A22B | 0.6/1.7/2/4B rostered (4B measured -1); 8B+ ceiling — NO rows |
| Qwen | 3.5 | 0.8B, 2B, 4B, 9B, 27B, 397B-A17B | 0.8/2/4B rostered; 9B+ ceiling — NO rows |
| RWKV | 4/5/6, v6-Finch, RWKV7 Pile/World/World3-HF, G1j-G1n | 0.1B-14B | all NO (pinned llama.cpp) — rows present |
| SmolLM | 1 | 135M, 360M, 1.7B (+Instruct) | 135M restored; 360M/1.7B rostered (2k window) |
| SmolLM | 2 | 135M, 360M, 1.7B | all rostered |
| SmolLM | 3 | 3B | rostered |
| xLAM | 1 (v0.1) | v0.1-r, 1b-fc-r, 7b-fc-r | 1b-fc-r rostered; 7b ceiling — NO row |
| xLAM | 2 | 1B-fc-r, 3B-fc-r | both rostered |
| Yi | 1.5 | 6B, 9B (Chat) | 6B/9B ceiling — NO rows |
