# all_models.md — the exhaustive model registry

Every model considered for the roster, all variants and repos, sorted by
parameter count ascending. `passes rules` is the verdict against
md/model-selection.md (1 non-thinking, 2 first-party, 3 paper, ceiling/floor).
`md/models.md` is the subset with passes=yes, smallest-params-first, 64 rows.
Rejected entries live here (merged from rejected-models.md) with their reason.

| params (B) | model | repo | window | passes rules | note |
|---|---|---|---|---|---|
| 0.135 | SmolLM2-135M-Instruct | HuggingFaceTB/SmolLM2-135M-Instruct | 8,192 | YES | rostered (md/models.md) |
| 0.23 | LFM2.5-230M | LiquidAI/LFM2.5-230M | 128,000 | YES | rostered (md/models.md) |
| 0.268 | gemma-3-270m-it | google/gemma-3-270m-it | 32,768 | YES | rostered (md/models.md) |
| 0.3524 | granite-4.0-350m | ibm-granite/granite-4.0-350m | 32,768 | YES | rostered (md/models.md) |
| 0.354 | LFM2.5-350M | LiquidAI/LFM2.5-350M | 128,000 | YES | rostered (md/models.md) |
| 0.3618 | SmolLM2-360M-Instruct | HuggingFaceTB/SmolLM2-360M-Instruct | 8,192 | YES | rostered (md/models.md) |
| 0.4339 | MiniCPM4-0.5B | openbmb/MiniCPM4-0.5B | 32,768 | YES | rostered (md/models.md) |
| 0.494 | Qwen2.5-0.5B-Instruct | Qwen/Qwen2.5-0.5B-Instruct | 32,768 | YES | rostered (md/models.md) |
| 0.521 | Falcon-H1-0.5B-Instruct | tiiuae/Falcon-H1-0.5B-Instruct | 16,384 | YES | rostered (md/models.md) |
| 0.539 | Hunyuan-0.5B-Instruct | tencent/Hunyuan-0.5B-Instruct | 262,144 | YES | rostered (md/models.md) |
| 0.539 | Hunyuan-0.5B-Instruct | tencent/Hunyuan-0.5B-Instruct | 256k | NO - measured fail | time_limit at level 0 |
| 0.742 | LFM2-700M | LiquidAI/LFM2-700M | 128,000 | YES | rostered (md/models.md) |
| 0.7516 | Qwen3-0.6B | Qwen/Qwen3-0.6B | 40,960 | YES | rostered (md/models.md) |
| 0.8734 | Qwen3.5-0.8B | Qwen/Qwen3.5-0.8B | 262,144 | YES | rostered (md/models.md) |
| 1.0 | gemma-3-1b-it | google/gemma-3-1b-it | 32,768 | YES | rostered (md/models.md) |
| 1.081 | MiniCPM5-1B | openbmb/MiniCPM5-1B | 131,072 | YES | rostered (md/models.md) |
| 1.17 | LFM2.5-1.2B-Instruct | LiquidAI/LFM2.5-1.2B-Instruct | 128,000 | YES | rostered (md/models.md) |
| 1.236 | Llama-3.2-1B-Instruct | meta-llama/Llama-3.2-1B-Instruct | 131,072 | YES | rostered (md/models.md) |
| 1.3 | phi-1 | microsoft/phi-1 | 2048 | NO - rule 1/2 spirit | base model, no chat template |
| 1.36 | MiniCPM-1B-sft | openbmb/MiniCPM-1B-sft-bf16 | 4,096 | YES | rostered (md/models.md) |
| 1.36 | MiniCPM-S-1B-sft | openbmb/MiniCPM-S-1B-sft | 4k | NO - measured fail | measured fail level 0; replaced by Apriel-5B |
| 1.485 | OLMo-2-0425-1B-Instruct | allenai/OLMo-2-0425-1B-Instruct | 4,096 | YES | rostered (md/models.md) |
| 1.527 | RWKV7-World-1.5B | RWKV/RWKV7-Goose-World3-1.5B-HF | 2048 | NO - not supported by pinned llama.cpp | RWKV7 family dropped: base-only checkpoints, pinned llama.cpp |
| 1.544 | Qwen2.5-1.5B-Instruct | Qwen/Qwen2.5-1.5B-Instruct | 32,768 | YES | rostered (md/models.md) |
| 1.544 | xLAM-2-1b-fc-r | Salesforce/xLAM-2-1b-fc-r | 32,768 | YES | rostered (md/models.md) |
| 1.555 | Falcon-H1-1.5B-Instruct | tiiuae/Falcon-H1-1.5B-Instruct | 131,072 | YES | rostered (md/models.md) |
| 1.632 | granite-4.0-1b | ibm-granite/granite-4.0-1b | 131,072 | YES | rostered (md/models.md) |
| 1.669 | Falcon3-1B-Instruct | tiiuae/Falcon3-1B-Instruct | 8,192 | YES | rostered (md/models.md) |
| 1.711 | SmolLM2-1.7B-Instruct | HuggingFaceTB/SmolLM2-1.7B-Instruct | 8,192 | YES | rostered (md/models.md) |
| 1.729 | LFM3-1.7B | LiquidAI/LFM3-1.7B | 262,144 | YES | rostered (md/models.md) |
| 1.791 | Hunyuan-1.8B-Instruct | tencent/Hunyuan-1.8B-Instruct | 262,144 | YES | rostered (md/models.md) |
| 1.837 | Qwen1.5-1.8B-Chat | Qwen/Qwen1.5-1.8B-Chat | 32,768 | YES | rostered (md/models.md) |
| 1.889 | internlm2.5-1.8B-Chat | internlm/internlm2_5-1_8b-chat | 32,768 | YES | rostered (md/models.md) |
| 2.032 | Qwen3-1.7B | Qwen/Qwen3-1.7B | 40,960 | YES | rostered (md/models.md) |
| 2.274 | Qwen3-2B | Qwen/Qwen3-2B | 262,144 | YES | rostered (md/models.md) |
| 2.274 | Qwen3.5-2B | Qwen/Qwen3.5-2B | 262,144 | YES | rostered (md/models.md) |
| 2.517 | MiniCPM5-2B | openbmb/MiniCPM5-2B | 131,072 | YES | rostered (md/models.md) |
| 2.534 | granite-3.1-2b-instruct | ibm-granite/granite-3.1-2b-instruct | 131,072 | YES | rostered (md/models.md) |
| 2.534 | granite-3.2-2b-instruct | ibm-granite/granite-3.2-2b-instruct | 131,072 | YES | rostered (md/models.md) |
| 2.534 | granite-3.3-2b-instruct | ibm-granite/granite-3.3-2b-instruct | 131,072 | YES | rostered (md/models.md) |
| 2.614 | gemma-2-2b-it | google/gemma-2-2b-it | 8,192 | YES | rostered (md/models.md) |
| 2.634 | granite-3.0-2b-instruct | ibm-granite/granite-3.0-2b-instruct | 4,096 | YES | rostered (md/models.md) |
| 2.697 | LFM2.5-2.6B | LiquidAI/LFM2.5-2.6B | 131,072 | YES | rostered (md/models.md) |
| 2.7 | phi-2 | microsoft/phi-2 | 2048 | NO - rule 1/2 spirit | base model, no chat template |
| 2.725 | MiniCPM-2B-sft | openbmb/MiniCPM-2B-sft-bf16 | 4,096 | YES | rostered (md/models.md) |
| 2.948 | RWKV7-World-2.9B | RWKV/RWKV7-Goose-World3-2.9B-HF | 2,048 | YES | rostered (md/models.md) |
| 2.948 | RWKV7-World-2.9B | RWKV/RWKV7-Goose-World3-2.9B-HF | 2048 | NO - not supported by pinned llama.cpp | same |
| 3.029 | AI21-Jamba2-3B | ai21labs/AI21-Jamba2-3B | 262,144 | YES | rostered (md/models.md) |
| 3.075 | SmolLM3-3B | HuggingFaceTB/SmolLM3-3B | 65,536 | YES | rostered (md/models.md) |
| 3.086 | Qwen2.5-3B-Instruct | Qwen/Qwen2.5-3B-Instruct | 32,768 | YES | rostered (md/models.md) |
| 3.086 | xLAM-2-3b-fc-r | Salesforce/xLAM-2-3b-fc-r | 32,768 | YES | rostered (md/models.md) |
| 3.149 | Falcon-H1-3B-Instruct | tiiuae/Falcon-H1-3B-Instruct | 131,072 | YES | rostered (md/models.md) |
| 3.197 | AI21-Jamba-Reasoning-3B | ai21labs/AI21-Jamba-Reasoning-3B | 262,144 | YES | rostered (md/models.md) |
| 3.197 | AI21-Jamba-Reasoning-3B | ai21labs/AI21-Jamba-Reasoning-3B | 256k | NO - measured fail | time_limit at level 0, all quants |
| 3.213 | Llama-3.2-3B-Instruct | meta-llama/Llama-3.2-3B-Instruct | 131,072 | YES | rostered (md/models.md) |
| 3.228 | Falcon3-3B-Instruct | tiiuae/Falcon3-3B-Instruct | 32,768 | YES | rostered (md/models.md) |
| 3.403 | granite-4.0-micro | ibm-granite/granite-4.0-micro | 131,072 | YES | rostered (md/models.md) |
| 3.403 | granite-4.1-3b | ibm-granite/granite-4.1-3b | 131,072 | YES | rostered (md/models.md) |
| 3.66 | granite-4.2-3b | ibm-granite/granite-4.2-3b | 131,072 | YES | rostered (md/models.md) |
| 3.821 | Phi-3-mini-4k-instruct | microsoft/Phi-3-mini-4k-instruct | 4,096 | YES | rostered (md/models.md) |
| 3.821 | Phi-3-mini-4k-instruct | microsoft/Phi-3-mini-4k-instruct | 4k | NO - measured fail | time_limit at level 0 |
| 3.821 | Phi-3.5-mini-instruct | microsoft/Phi-3.5-mini-instruct | 131,072 | YES | rostered (md/models.md) |
| 3.821 | Phi-3.5-mini-instruct | microsoft/Phi-3.5-mini-instruct | 131k | NO - measured fail | time_limit at level 0 |
| 3.836 | phi-4-mini-instruct | microsoft/phi-4-mini-instruct | 131,072 | YES | rostered (md/models.md) |
| 3.836 | phi-4-mini-instruct | microsoft/phi-4-mini-instruct | 131k | NO - measured fail | time_limit at level 0 |
| 3.849 | Ministral-3-3B-Instruct-2512 | mistralai/Ministral-3-3B-Instruct-2512 | 262,144 | YES | rostered (md/models.md) |
| 3.849 | granite-4.0-1b | ibm-granite/granite-4.0-1b | 131k | NO - measured fail | degenerate output, time_limit level 0; sweep pending |
| 4.022 | Qwen3-4B-Instruct-2507 | Qwen/Qwen3-4B-Instruct-2507 | 262,144 | YES | rostered (md/models.md) |
| 4.022 | Qwen3-4B-Instruct-2507 | Qwen/Qwen3-4B-Instruct-2507 | 256k | NO - measured fail | time_limit at level 0 |
| 4.074 | MiniCPM3-4B | openbmb/MiniCPM3-4B | 32,768 | YES | rostered (md/models.md) |
| 4.074 | MiniCPM3-4B | openbmb/MiniCPM3-4B | 32k | NO - measured fail | time_limit at level 0 |
| 4.222 | Hunyuan-4B-Instruct | tencent/Hunyuan-4B-Instruct | 262,144 | YES | rostered (md/models.md) |
| 4.3 | gemma-3-4b-it | google/gemma-3-4b-it | 131,072 | YES | rostered (md/models.md) |
| 4.3 | gemma-3-4b-it | google/gemma-3-4b-it | 131k | NO - measured fail | time_limit at level 0 |
| 4.66 | Qwen3.5-4B | Qwen/Qwen3.5-4B | 262,144 | YES | rostered (md/models.md) |
| 4.66 | Qwen3.5-4B | Qwen/Qwen3.5-4B | 256k | NO - measured fail | time_limit at level 0 |
| 4.832 | Apriel-5B-Instruct | ServiceNow-AI/Apriel-5B-Instruct | 16,384 | YES | rostered (md/models.md) |
| 5.123 | gemma-4-e2b-it | google/gemma-4-e2b-it | 131,072 | YES | rostered (md/models.md) |
| 5.439 | gemma-3n-E2B-it | google/gemma-3n-E2B-it | 32,768 | YES | rostered (md/models.md) |
| 6.061 | Yi-1.5-6B-Chat | 01-ai/Yi-1.5-6B-Chat | 4k | NO - ceiling | 5.4B ceiling pass |
| 7.248 | mistral-7b-instruct-v0.3 | mistralai/mistral-7b-instruct-v0.3 | 32k | NO - ceiling | 5.4B ceiling pass |
| 7.298 | Falcon-H1-7B-Instruct | tiiuae/Falcon-H1-7B-Instruct | 131k | NO - ceiling | 7.2B floor pass |
| 7.3 | Falcon3-7B-Instruct | tiiuae/Falcon3-7B-Instruct | 32k | NO - ceiling | 7.2B floor pass |
| 7.5 | Qwen2.5-7B-Instruct | Qwen/Qwen2.5-7B-Instruct | 128k | NO - ceiling | 7.2B floor pass |
| 7.9 | gemma-3n-E4B-it | google/gemma-3n-E4B-it | 32k | NO - ceiling | 7.2B floor pass |
| 7.996 | gemma-4-e4b-it | google/gemma-4-e4b-it | 131k | NO - ceiling | 7.2B floor pass |
| 8.0 | granite-3.3-8b-instruct | ibm-granite/granite-3.3-8b-instruct | 131k | NO - ceiling | sub-8B cap pass |
| 7.0 | Llama-1-7B (base) | meta-llama/Llama-1-7B | 2048 | NO - no instruct variant + ceiling | Llama-1 shipped base-only; no conversational checkpoint exists |
| 13.0 | Llama-1-13B (base) | meta-llama/Llama-1-13B | 2048 | NO - no instruct variant + ceiling | same |
| 7.0 | Llama-2-7B-Chat | meta-llama/Llama-2-7B-Chat | 4096 | NO - ceiling | smallest Llama-2 chat is 7B > 5.439B ceiling (gated license: sign-in only, not a rejection) |
| 13.0 | Llama-2-13B-Chat | meta-llama/Llama-2-13B-Chat | 4096 | NO - ceiling | same; gated = sign license, not a rejection |
| 70.0 | Llama-2-70B-Chat | meta-llama/Llama-2-70B-Chat | 4096 | NO - ceiling | same; gated = sign license, not a rejection |
| — | granite-4.0-h-1b | ibm-granite/granite-4.0-h-1b | 131k | NO - measured fail (hybrid garbage/time_limit family) | measured in state, removed from roster |
| 1.485 | OLMo-2-0425-1B-Instruct (dup of roster) | allenai/OLMo-2-0425-1B-Instruct | 4096 | YES | rostered |
| 7.0 | OLMo-2-1124-7B-Instruct | allenai/OLMo-2-1124-7B-Instruct | 4096 | NO - ceiling | 7.2B floor pass |
| — | OLMo-3-7B-Instruct | allenai/OLMo-3-7B-Instruct | 32k | NO - ceiling | 7.2B floor pass |
| — | Qwen2.5-7B-Instruct (dup) | Qwen/Qwen2.5-7B-Instruct | 128k | NO - ceiling | listed above |
| — | gemma-3-12b-it | google/gemma-3-12b-it | 131k | NO - ceiling | sub-8B cap pass |
| — | gemma-2-9b-it | google/gemma-2-9b-it | 8k | NO - ceiling | sub-8B cap pass |
| — | Qwen3-8B | Qwen/Qwen3-8B | 40k | NO - ceiling | sub-8B cap pass |
| — | Qwen3.5-9B | Qwen/Qwen3.5-9B | 256k | NO - ceiling | sub-8B cap pass |
| — | Yi-1.5-9B-Chat | 01-ai/Yi-1.5-9B-Chat | 4k | NO - ceiling | sub-8B cap pass |
| — | Falcon3-10B-Instruct | tiiuae/Falcon3-10B-Instruct | 32k | NO - ceiling | sub-8B cap pass |
| — | Ministral-3-8B-Instruct-2512 | mistralai/Ministral-3-8B-Instruct-2512 | 256k | NO - ceiling | sub-8B cap pass |
| 8.03 | Llama-3.1-8B-Instruct | meta-llama/Llama-3.1-8B-Instruct | 128k | NO - ceiling | sub-8B cap pass |
| 12.25 | Mistral-Nemo-Instruct-2407 | mistralai/Mistral-Nemo-Instruct-2407 | 128k | NO - ceiling | sub-8B cap pass |
| 14.7 | Ministral-3-14B-Instruct-2512 | mistralai/Ministral-3-14B-Instruct-2512 | 256k | NO - ceiling | ceiling lowered |
| 14.8 | Qwen3-14B | Qwen/Qwen3-14B | 40k | NO - ceiling | ceiling lowered |
| 24.6 | Mistral-Small-3.2-24B-Instruct-2506 | mistralai/Mistral-Small-3.2-24B-Instruct-2506 | 131k | NO - ceiling | ceiling lowered |
| 27.432 | gemma-3-27b-it | google/gemma-3-27b-it | 140k | NO - ceiling | ceiling lowered |
| — | AI21-Jamba-Large-1.5 | ai21labs/AI21-Jamba-Large-1.5 | — | NO - ceiling/variant | Jamba family variant: >ceiling, FP8-only, or non-conversational |
| — | AI21-Jamba-Large-1.6 | ai21labs/AI21-Jamba-Large-1.6 | — | NO - ceiling/variant | Jamba family variant: >ceiling, FP8-only, or non-conversational |
| — | AI21-Jamba-Large-1.7 | ai21labs/AI21-Jamba-Large-1.7 | — | NO - ceiling/variant | Jamba family variant: >ceiling, FP8-only, or non-conversational |
| — | AI21-Jamba-Large-1.7-FP8 | ai21labs/AI21-Jamba-Large-1.7-FP8 | — | NO - ceiling/variant | Jamba family variant: >ceiling, FP8-only, or non-conversational |
| — | AI21-Jamba-Mini-1.5 | ai21labs/AI21-Jamba-Mini-1.5 | — | NO - ceiling/variant | Jamba family variant: >ceiling, FP8-only, or non-conversational |
| — | AI21-Jamba-Mini-1.6 | ai21labs/AI21-Jamba-Mini-1.6 | — | NO - ceiling/variant | Jamba family variant: >ceiling, FP8-only, or non-conversational |
| — | AI21-Jamba-Mini-1.7 | ai21labs/AI21-Jamba-Mini-1.7 | — | NO - ceiling/variant | Jamba family variant: >ceiling, FP8-only, or non-conversational |
| — | AI21-Jamba-Mini-1.7-FP8 | ai21labs/AI21-Jamba-Mini-1.7-FP8 | — | NO - ceiling/variant | Jamba family variant: >ceiling, FP8-only, or non-conversational |
| — | AI21-Jamba-Reasoning-3B-GGUF | ai21labs/AI21-Jamba-Reasoning-3B-GGUF | — | NO - ceiling/variant | Jamba family variant: >ceiling, FP8-only, or non-conversational |
| — | AI21-Jamba2-Mini | ai21labs/AI21-Jamba2-Mini | — | NO - ceiling/variant | Jamba family variant: >ceiling, FP8-only, or non-conversational |
| — | AI21-Jamba2-Mini-FP8 | ai21labs/AI21-Jamba2-Mini-FP8 | — | NO - ceiling/variant | Jamba family variant: >ceiling, FP8-only, or non-conversational |
| — | Apriel-1.5-15b-Thinker | ServiceNow-AI/Apriel-1.5-15b-Thinker | — | NO - ceiling/variant | Apriel family variant: base/agent/guard/voice or >ceiling |
| — | Apriel-1.6-15b-Thinker | ServiceNow-AI/Apriel-1.6-15b-Thinker | — | NO - ceiling/variant | Apriel family variant: base/agent/guard/voice or >ceiling |
| — | Apriel-1.6-15b-Thinker-GGUF | ServiceNow-AI/Apriel-1.6-15b-Thinker-GGUF | — | NO - ceiling/variant | Apriel family variant: base/agent/guard/voice or >ceiling |
| — | Apriel-5B-Base | ServiceNow-AI/Apriel-5B-Base | — | NO - ceiling/variant | Apriel family variant: base/agent/guard/voice or >ceiling |
| — | Apriel-Agent-26B-A4B-Preview | ServiceNow-AI/Apriel-Agent-26B-A4B-Preview | — | NO - ceiling/variant | Apriel family variant: base/agent/guard/voice or >ceiling |
| — | Apriel-H1-15b-Thinker-SFT | ServiceNow-AI/Apriel-H1-15b-Thinker-SFT | — | NO - ceiling/variant | Apriel family variant: base/agent/guard/voice or >ceiling |
| — | Apriel-Nemotron-15b-Thinker | ServiceNow-AI/Apriel-Nemotron-15b-Thinker | — | NO - ceiling/variant | Apriel family variant: base/agent/guard/voice or >ceiling |
| — | Apriel-Voice-27B-preview | ServiceNow-AI/Apriel-Voice-27B-preview | — | NO - ceiling/variant | Apriel family variant: base/agent/guard/voice or >ceiling |
| — | AprielGuard | ServiceNow-AI/AprielGuard | — | NO - ceiling/variant | Apriel family variant: base/agent/guard/voice or >ceiling |
| — | DeepSeek-R1-Distill-* | deepseek-ai | — | NO - rule 1 | pure reasoning, no off switch (rule 1) |
| — | Jamba-v0.1 | ai21labs/Jamba-v0.1 | — | NO - ceiling/variant | Jamba family variant: >ceiling, FP8-only, or non-conversational |
| — | LFM2.5-1.2B-JP-202606 | LiquidAI/LFM2.5-1.2B-JP-202606 | — | NO - language-tuned | JP-language-tuned, not general conversational |
| — | LFM2.5-700M (checked: does not exist) | LiquidAI/LFM2.5-700M | — | NO - does not exist | repo absent on HF |
| — | LFM3-1.7B-DFlash2/DSpark | LiquidAI | — | NO - draft model | draft/speculative models, not standalone |
| — | LFM3-VL-2B / LFM2.5-Audio-1.5B / LFM3-Omni-2B | LiquidAI | — | NO - multimodal | multimodal/audio, not text conversational |
| — | MiniCPM-2B-sft-bf16 (dup of roster) | openbmb/MiniCPM-2B-sft-bf16 | — | YES (rostered) | already rostered |
| — | RWKV7-1.5B-20260805 | RWKV/RWKV7-1.5B-20260805 | — | NO - not supported by pinned llama.cpp | RWKV family: not convertible/supported by pinned llama.cpp b11669 (or pre-RWKV7 arch) |
| — | RWKV7-13.3B-20260805 | RWKV/RWKV7-13.3B-20260805 | — | NO - not supported by pinned llama.cpp | RWKV family: not convertible/supported by pinned llama.cpp b11669 (or pre-RWKV7 arch) |
| — | RWKV7-2.9B-20260805 | RWKV/RWKV7-2.9B-20260805 | — | NO - not supported by pinned llama.cpp | RWKV family: not convertible/supported by pinned llama.cpp b11669 (or pre-RWKV7 arch) |
| — | RWKV7-7.2B-20260805 | RWKV/RWKV7-7.2B-20260805 | — | NO - not supported by pinned llama.cpp | RWKV family: not convertible/supported by pinned llama.cpp b11669 (or pre-RWKV7 arch) |
| — | RWKV7-G1j-1.5B-20260831 | RWKV/RWKV7-G1j-1.5B-20260831 | — | NO - not supported by pinned llama.cpp | RWKV family: not convertible/supported by pinned llama.cpp b11669 (or pre-RWKV7 arch) |
| — | RWKV7-G1j-13.3B-20260831 | RWKV/RWKV7-G1j-13.3B-20260831 | — | NO - not supported by pinned llama.cpp | RWKV family: not convertible/supported by pinned llama.cpp b11669 (or pre-RWKV7 arch) |
| — | RWKV7-G1j-2.9B-20260831 | RWKV/RWKV7-G1j-2.9B-20260831 | — | NO - not supported by pinned llama.cpp | RWKV family: not convertible/supported by pinned llama.cpp b11669 (or pre-RWKV7 arch) |
| — | RWKV7-G1j-7.2B-20260831 | RWKV/RWKV7-G1j-7.2B-20260831 | — | NO - not supported by pinned llama.cpp | RWKV family: not convertible/supported by pinned llama.cpp b11669 (or pre-RWKV7 arch) |
| — | RWKV7-G1k-1.5B-20260930 | RWKV/RWKV7-G1k-1.5B-20260930 | — | NO - not supported by pinned llama.cpp | RWKV family: not convertible/supported by pinned llama.cpp b11669 (or pre-RWKV7 arch) |
| — | RWKV7-G1k-13.3B-20260930 | RWKV/RWKV7-G1k-13.3B-20260930 | — | NO - not supported by pinned llama.cpp | RWKV family: not convertible/supported by pinned llama.cpp b11669 (or pre-RWKV7 arch) |
| — | RWKV7-G1k-2.9B-20260930 | RWKV/RWKV7-G1k-2.9B-20260930 | — | NO - not supported by pinned llama.cpp | RWKV family: not convertible/supported by pinned llama.cpp b11669 (or pre-RWKV7 arch) |
| — | RWKV7-G1k-7.2B-20260930 | RWKV/RWKV7-G1k-7.2B-20260930 | — | NO - not supported by pinned llama.cpp | RWKV family: not convertible/supported by pinned llama.cpp b11669 (or pre-RWKV7 arch) |
| — | RWKV7-G1l-1.5B-20261031 | RWKV/RWKV7-G1l-1.5B-20261031 | — | NO - not supported by pinned llama.cpp | RWKV family: not convertible/supported by pinned llama.cpp b11669 (or pre-RWKV7 arch) |
| — | RWKV7-G1l-13.3B-20261031 | RWKV/RWKV7-G1l-13.3B-20261031 | — | NO - not supported by pinned llama.cpp | RWKV family: not convertible/supported by pinned llama.cpp b11669 (or pre-RWKV7 arch) |
| — | RWKV7-G1l-2.9B-20261031 | RWKV/RWKV7-G1l-2.9B-20261031 | — | NO - not supported by pinned llama.cpp | RWKV family: not convertible/supported by pinned llama.cpp b11669 (or pre-RWKV7 arch) |
| — | RWKV7-G1l-7.2B-20261031 | RWKV/RWKV7-G1l-7.2B-20261031 | — | NO - not supported by pinned llama.cpp | RWKV family: not convertible/supported by pinned llama.cpp b11669 (or pre-RWKV7 arch) |
| — | RWKV7-G1m-1.5B-20261130 | RWKV/RWKV7-G1m-1.5B-20261130 | — | NO - not supported by pinned llama.cpp | RWKV family: not convertible/supported by pinned llama.cpp b11669 (or pre-RWKV7 arch) |
| — | RWKV7-G1m-13.3B-20261130 | RWKV/RWKV7-G1m-13.3B-20261130 | — | NO - not supported by pinned llama.cpp | RWKV family: not convertible/supported by pinned llama.cpp b11669 (or pre-RWKV7 arch) |
| — | RWKV7-G1m-2.9B-20261130 | RWKV/RWKV7-G1m-2.9B-20261130 | — | NO - not supported by pinned llama.cpp | RWKV family: not convertible/supported by pinned llama.cpp b11669 (or pre-RWKV7 arch) |
| — | RWKV7-G1m-7.2B-20261130 | RWKV/RWKV7-G1m-7.2B-20261130 | — | NO - not supported by pinned llama.cpp | RWKV family: not convertible/supported by pinned llama.cpp b11669 (or pre-RWKV7 arch) |
| — | RWKV7-G1n-1.5B-20261212 | RWKV/RWKV7-G1n-1.5B-20261212 | — | NO - not supported by pinned llama.cpp | RWKV family: not convertible/supported by pinned llama.cpp b11669 (or pre-RWKV7 arch) |
| — | RWKV7-G1n-13.3B-20261212 | RWKV/RWKV7-G1n-13.3B-20261212 | — | NO - not supported by pinned llama.cpp | RWKV family: not convertible/supported by pinned llama.cpp b11669 (or pre-RWKV7 arch) |
| — | RWKV7-G1n-2.9B-20261212 | RWKV/RWKV7-G1n-2.9B-20261212 | — | NO - not supported by pinned llama.cpp | RWKV family: not convertible/supported by pinned llama.cpp b11669 (or pre-RWKV7 arch) |
| — | RWKV7-G1n-7.2B-20261212 | RWKV/RWKV7-G1n-7.2B-20261212 | — | NO - not supported by pinned llama.cpp | RWKV family: not convertible/supported by pinned llama.cpp b11669 (or pre-RWKV7 arch) |
| — | RWKV7-Goose-Pile-1.47B-HF | RWKV/RWKV7-Goose-Pile-1.47B-HF | — | NO - not supported by pinned llama.cpp | RWKV family: not convertible/supported by pinned llama.cpp b11669 (or pre-RWKV7 arch) |
| — | RWKV7-Goose-Pile-168M-HF | RWKV/RWKV7-Goose-Pile-168M-HF | — | NO - not supported by pinned llama.cpp | RWKV family: not convertible/supported by pinned llama.cpp b11669 (or pre-RWKV7 arch) |
| — | RWKV7-Goose-Pile-421M-HF | RWKV/RWKV7-Goose-Pile-421M-HF | — | NO - not supported by pinned llama.cpp | RWKV family: not convertible/supported by pinned llama.cpp b11669 (or pre-RWKV7 arch) |
| — | RWKV7-Goose-World2.8-0.1B-HF | RWKV/RWKV7-Goose-World2.8-0.1B-HF | — | NO - not supported by pinned llama.cpp | RWKV family: not convertible/supported by pinned llama.cpp b11669 (or pre-RWKV7 arch) |
| — | RWKV7-Goose-World2.9-0.4B-HF | RWKV/RWKV7-Goose-World2.9-0.4B-HF | — | NO - not supported by pinned llama.cpp | RWKV family: not convertible/supported by pinned llama.cpp b11669 (or pre-RWKV7 arch) |
| — | SuperApriel-15B-Instruct | ServiceNow-AI/SuperApriel-15B-Instruct | — | NO - ceiling/variant | Apriel family variant: base/agent/guard/voice or >ceiling |
| — | SuperApriel-15b-Base | ServiceNow-AI/SuperApriel-15b-Base | — | NO - ceiling/variant | Apriel family variant: base/agent/guard/voice or >ceiling |
| — | granite-3.1-2b-instruct (dup of roster) | ibm-granite/granite-3.1-2b-instruct | — | YES (rostered) | already rostered |
| — | phi-1_5 | microsoft/phi-1_5 | — | NO - rule 1/2 spirit | base, 2048 window |
| — | phi-3-mini-128k-instruct | microsoft/Phi-3-mini-128k-instruct | — | NO - ceiling (slot) | 3.8B > slots; window variant noted |
| — | rwkv-4-169m-pile | RWKV/rwkv-4-169m-pile | — | NO - not supported by pinned llama.cpp | RWKV family: not convertible/supported by pinned llama.cpp b11669 (or pre-RWKV7 arch) |
| — | rwkv-4-1b5-pile | RWKV/rwkv-4-1b5-pile | — | NO - not supported by pinned llama.cpp | RWKV family: not convertible/supported by pinned llama.cpp b11669 (or pre-RWKV7 arch) |
| — | rwkv-4-3b-pile | RWKV/rwkv-4-3b-pile | — | NO - not supported by pinned llama.cpp | RWKV family: not convertible/supported by pinned llama.cpp b11669 (or pre-RWKV7 arch) |
| — | rwkv-4-430m-pile | RWKV/rwkv-4-430m-pile | — | NO - not supported by pinned llama.cpp | RWKV family: not convertible/supported by pinned llama.cpp b11669 (or pre-RWKV7 arch) |
| — | rwkv-4-world-169m | RWKV/rwkv-4-world-169m | — | NO - not supported by pinned llama.cpp | RWKV family: not convertible/supported by pinned llama.cpp b11669 (or pre-RWKV7 arch) |
| — | rwkv-4-world-1b5 | RWKV/rwkv-4-world-1b5 | — | NO - not supported by pinned llama.cpp | RWKV family: not convertible/supported by pinned llama.cpp b11669 (or pre-RWKV7 arch) |
| — | rwkv-4-world-3b | RWKV/rwkv-4-world-3b | — | NO - not supported by pinned llama.cpp | RWKV family: not convertible/supported by pinned llama.cpp b11669 (or pre-RWKV7 arch) |
| — | rwkv-4-world-430m | RWKV/rwkv-4-world-430m | — | NO - not supported by pinned llama.cpp | RWKV family: not convertible/supported by pinned llama.cpp b11669 (or pre-RWKV7 arch) |
| — | rwkv-5-world-1b5 | RWKV/rwkv-5-world-1b5 | — | NO - not supported by pinned llama.cpp | RWKV family: not convertible/supported by pinned llama.cpp b11669 (or pre-RWKV7 arch) |
| — | rwkv-5-world-3b | RWKV/rwkv-5-world-3b | — | NO - not supported by pinned llama.cpp | RWKV family: not convertible/supported by pinned llama.cpp b11669 (or pre-RWKV7 arch) |
| — | rwkv-6-world-1b6 | RWKV/rwkv-6-world-1b6 | — | NO - not supported by pinned llama.cpp | RWKV family: not convertible/supported by pinned llama.cpp b11669 (or pre-RWKV7 arch) |
| — | rwkv-6-world-3b | RWKV/rwkv-6-world-3b | — | NO - not supported by pinned llama.cpp | RWKV family: not convertible/supported by pinned llama.cpp b11669 (or pre-RWKV7 arch) |
| — | rwkv-6-world-7b | RWKV/rwkv-6-world-7b | — | NO - not supported by pinned llama.cpp | RWKV family: not convertible/supported by pinned llama.cpp b11669 (or pre-RWKV7 arch) |
| — | rwkv-raven-1b5 | RWKV/rwkv-raven-1b5 | — | NO - not supported by pinned llama.cpp | RWKV family: not convertible/supported by pinned llama.cpp b11669 (or pre-RWKV7 arch) |
| — | rwkv-raven-3b | RWKV/rwkv-raven-3b | — | NO - not supported by pinned llama.cpp | RWKV family: not convertible/supported by pinned llama.cpp b11669 (or pre-RWKV7 arch) |
| — | v6-Finch-1B6-HF | RWKV/v6-Finch-1B6-HF | — | NO - not supported by pinned llama.cpp | RWKV family: not convertible/supported by pinned llama.cpp b11669 (or pre-RWKV7 arch) |
| — | v6-Finch-3B-HF | RWKV/v6-Finch-3B-HF | — | NO - not supported by pinned llama.cpp | RWKV family: not convertible/supported by pinned llama.cpp b11669 (or pre-RWKV7 arch) |
| — | v6-Finch-7B-HF | RWKV/v6-Finch-7B-HF | — | NO - not supported by pinned llama.cpp | RWKV family: not convertible/supported by pinned llama.cpp b11669 (or pre-RWKV7 arch) |
| — | v6-Finch-7B-World3-HF | RWKV/v6-Finch-7B-World3-HF | — | NO - not supported by pinned llama.cpp | RWKV family: not convertible/supported by pinned llama.cpp b11669 (or pre-RWKV7 arch) |

## Family versions (every parameter variant of every family)

One row per family; each cell lists the size variants that exist on HF and
whether each is registered in the table above.

| family (owner org) | size variants | registered? |
|---|---|---|
| Qwen1.5 (Qwen) | 0.5B, 1.8B-Chat, 4B, 7B, 14B, 72B | 1.8B-Chat yes; 0.5B/4B/7B+ not conversational-or-ceiling — see rows |
| Qwen2.5 (Qwen) | 0.5B, 1.5B, 3B, 7B, 14B, 32B, 72B (Instruct each) | 0.5/1.5/3B rostered; 7B+ ceiling — rows present |
| Qwen3 (Qwen) | 0.6B, 1.7B, 2B, 4B, 8B, 14B, 30B-A3B, 235B-A22B | 0.6/1.7/2/4B rostered; 8B/14B ceiling — rows present |
| Qwen3.5 (Qwen) | 0.8B, 2B, 4B, 9B, 27B, 397B-A17B | 0.8/2/4B rostered; 9B+ ceiling — rows present |
| Gemma 2 (google) | 2B, 9B, 27B | 2B rostered; 9B/27B ceiling — rows present |
| Gemma 3 (google) | 270M, 1B, 4B, 12B, 27B | 270M/1B/4B rostered; 12B/27B ceiling — rows present |
| Gemma 3n (google) | E2B, E4B | both rostered/ceiling — rows present |
| Gemma 4 (google) | E2B, E4B | E2B rostered; E4B ceiling — rows present |
| Granite 3.x (ibm-granite) | 2B (3.0/3.1/3.2/3.3), 8B (3.3) | all registered |
| Granite 4.0 (ibm-granite) | 350M, H-350M, micro, H-micro, 1B, H-1B | all registered (350m/micro/h-350m rostered; 1b/h-1b measured-fail rows) |
| Granite 4.1/4.2 (ibm-granite) | 3B each | rostered |
| LFM2 (LiquidAI) | 350M, 700M, 1.2B, 2.6B | 700M rostered; 350M/1.2B/2.6B superseded by LFM2.5 — rows present |
| LFM2.5 (LiquidAI) | 230M, 350M, 1.2B-Instruct, 2.6B (+JP/audio/VL variants) | text variants registered; JP/audio/VL/draft rows present as NO |
| LFM3 (LiquidAI) | 1.7B (+DFlash2/DSpark drafts, VL, Omni, Audio) | 1.7B rostered; specialised variants as NO rows |
| SmolLM2 (HuggingFaceTB) | 135M, 360M, 1.7B (Instruct each) | all rostered |
| SmolLM3 (HuggingFaceTB) | 3B | rostered |
| Falcon3 (tiiuae) | 1B, 3B, 7B, 10B (Instruct each) | 1B/3B rostered; 7B/10B ceiling — rows present |
| Falcon-H1 (tiiuae) | 0.5B, 1.5B, 3B, 7B (Instruct each) | 0.5/1.5/3B rostered; 7B ceiling — row present |
| Hunyuan dense (tencent) | 0.5B, 1.8B, 4B, 7B (Instruct) | 0.5/1.8/4B registered; 7B ceiling — row present |
| Phi (microsoft) | 1, 1.5, 2, 3-mini-4k, 3-mini-128k, 3.5-mini, 4-mini | all registered (base phi-1/1.5/2 as NO; instruct variants rostered or measured-fail) |
| MiniCPM (openbmb) | 1B-sft, 2B-sft, 3-4B, 4-0.5B, 5-1B, 5-2B, S-1B | all registered |
| Llama (meta-llama) | 1: 7B/13B; 2-Chat: 7B/13B/70B; 3.1: 8B/70B; 3.2: 1B/3B | all registered (3.2 rostered; rest ceiling/base-only — rows present) |
| OLMo (allenai) | OLMo-2: 1B, 7B; OLMo-3: 7B | all registered |
| xLAM-2 (Salesforce) | 1b-fc-r, 3b-fc-r | both rostered |
| Jamba (ai21labs) | Jamba2-3B, Jamba-Reasoning-3B, Mini/Large 1.5-1.7 | registered |
| Apriel (ServiceNow-AI) | 5B-Instruct, 5B-Base, 15B Thinkers, 26B Agent, Guard, Voice | all registered |
| Mistral/Ministral (mistralai) | mistral-7b-v0.3, Nemo-12B, Small-24B, Ministral-3: 3B/8B/14B | all registered |
| internlm2.5 (internlm) | 1.8B-Chat | rostered |
| RWKV (RWKV) | rwkv-4/5/6 world+pile, v6-Finch, RWKV7 Goose Pile/World/World3-HF, G1j-G1n 1.5-13.3B | every org repo registered as NO (pinned llama.cpp) |
