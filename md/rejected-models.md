# rejected-models.md — models considered and kept out of the roster

Per protocol R-34, rejections are recorded with their reason, not
discarded. A model appears here when it was a candidate but failed a
selection rule or a measured run. Current roster lives in models.md.

## rejected on selection rules (never rostered)

| model | reason |
|---|---|
| phi-1, phi-2 (microsoft) | base models, no chat_template -> llama.cpp default fallback, template-echo (rule 1/2 spirit) |
| DeepSeek-R1-Distill-* | pure-reasoning, no off switch (rule 1) |
| non-first-party mirrors/forks | rule 2 |
| families without a published report | rule 3 |

## rostered then removed (with why)

| model | params (B) | why removed |
|---|---|---|
| gemma-3-27b-it | 27.432 | ceiling lowered (sub-12B pass) |
| Mistral-Small-3.2-24B-Instruct-2506 | 24.6 | ceiling lowered |
| Qwen3-14B | 14.8 | ceiling lowered |
| Ministral-3-14B-Instruct-2512 | 14.7 | ceiling lowered |
| Llama-3.1-8B-Instruct, granite-3.3-8b-instruct, Qwen3-8B, Qwen3.5-9B, Yi-1.5-9B-Chat, Ministral-3-8B-Instruct-2512, gemma-2-9b-it, Falcon3-10B-Instruct, gemma-3-12b-it, Mistral-Nemo-Instruct-2407 | 8.03-12.25 | sub-8B cap pass |
| gemma-4-e4b-it, gemma-3n-E4B-it, Qwen2.5-7B-Instruct, Falcon3-7B-Instruct, Falcon-H1-7B-Instruct, OLMo-2-1124-7B-Instruct, OLMo-3-7B-Instruct | 7.298-7.996 | 7.2B floor pass |
| mistral-7b-instruct-v0.3, Yi-1.5-6B-Chat | 7.248, 6.061 | 5.4B ceiling pass (backfilled with LFM2.5-230M and LFM3-1.7B) |
| MiniCPM-S-1B-sft | 1.360 | measured: fails level 0 on every quant (time_limit rambling); replaced by Apriel-5B-Instruct |

## measured but failing (best score -1, results cleared via clear_failed.fish)

AI21-Jamba-Reasoning-3B, MiniCPM3-4B, Phi-3-mini-4k-instruct,
Phi-3.5-mini-instruct, Qwen3-4B-Instruct-2507, Qwen3.5-4B,
Yi-1.5-6B-Chat, gemma-3-4b-it, granite-4.0-1b, mistral-7b-instruct-v0.3, RWKV G1j/G1k/G1l/G1m/G1n 1.5B (architectures Rwkv7ForCausalLM / RwkvForCausalLM - the pinned llama.cpp b11669 hf-to-gguf only accepts RWKV7ForCausalLM, so conversion fails; llama.cpp stays pinned for cross-model comparability. Only the World3-HF checkpoints convert), RWKV7-World3-1.5B-HF/2.9B-HF (RWKV7 family dropped: pinned llama.cpp b11669 + base-only checkpoints; family not supported under the fixed-runtime rule),
phi-4-mini-instruct — all time out / fail level 0 within the 128s budget.
Hunyuan-0.5B-Instruct likewise (time_limit at level 0).
