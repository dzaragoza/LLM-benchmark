# models.md — The Model Registry

The full registry of every considered model/variant (with rule verdicts) lives in [all_models.md](all_models.md); this file is the passes=yes subset, 64 smallest.

**Last updated: 2026-12-31**

The roster for the mechanical-sweet-spot benchmark, param-ascending (smallest first — the full benchmark starts at the top of this table). Params are `etc/registry_data.json`'s exact counts; the training window is each model's `max_position_embeddings`. Gated = HF repo requires license acceptance. The paper/report link is the model card's own arXiv citation, or the family's canonical report. hf tag / instruct evidence = the Hugging Face tag or model-card evidence used to classify the repo as an instruct/chat model (`conversational` or `instruct (model card)`; base repos lack it).

Parameter ceiling: **6.061B** (the 64th smallest passing model, Yi-1.5-6B-Chat).

| model name | params (B) | f16 (GiB) | training window | repo | gated? | paper/report | hf tag / instruct evidence |
|---|---|---|---|---|---|---|---|
| SmolLM2-135M-Instruct | 0.135 | 0.3 | 8,192 | HuggingFaceTB/SmolLM2-135M-Instruct | no | https://arxiv.org/abs/2502.02737 | conversational |
| LFM2.5-230M | 0.230 | 0.4 | 128,000 | LiquidAI/LFM2.5-230M | no | https://arxiv.org/abs/2511.23404 | conversational |
| gemma-3-270m-it | 0.268 | 0.5 | 32,768 | google/gemma-3-270m-it | yes | https://arxiv.org/abs/2503.19786 | conversational |
| granite-4.0-350m | 0.3524 | 0.7 | 32,768 | ibm-granite/granite-4.0-350m | no | https://arxiv.org/abs/2510.17848 | conversational |
| LFM2.5-350M | 0.354 | 0.7 | 128,000 | LiquidAI/LFM2.5-350M | no | https://arxiv.org/abs/2511.23404 | conversational |
| SmolLM-360M-Instruct | 0.36 | 0.7 | 2,048 | HuggingFaceTB/SmolLM-360M-Instruct | no | https://huggingface.co/blog/smollm | conversational |
| SmolLM2-360M-Instruct | 0.3618 | 0.7 | 8,192 | HuggingFaceTB/SmolLM2-360M-Instruct | no | https://arxiv.org/abs/2502.02737 | conversational |
| MiniCPM4-0.5B | 0.4339 | 0.8 | 32,768 | openbmb/MiniCPM4-0.5B | no | https://arxiv.org/abs/2506.07900 | conversational |
| Qwen2.5-0.5B-Instruct | 0.494 | 0.9 | 32,768 | Qwen/Qwen2.5-0.5B-Instruct | no | https://qwenlm.github.io/blog/qwen2.5/ | conversational |
| Falcon-H1-0.5B-Instruct | 0.521 | 1.0 | 16,384 | tiiuae/Falcon-H1-0.5B-Instruct | no | https://arxiv.org/abs/2507.22448 | conversational |
| Hunyuan-0.5B-Instruct | 0.539 | 1.0 | 262,144 | tencent/Hunyuan-0.5B-Instruct | no | https://github.com/Tencent-Hunyuan/Hunyuan-0.5B | conversational |
| LFM2-700M | 0.742 | 1.4 | 128,000 | LiquidAI/LFM2-700M | no | https://arxiv.org/abs/2511.23404 | conversational |
| Qwen3-0.6B | 0.7516 | 1.4 | 40,960 | Qwen/Qwen3-0.6B | no | https://arxiv.org/abs/2505.09388 | conversational |
| Qwen3.5-0.8B | 0.8734 | 1.6 | 262,144 | Qwen/Qwen3.5-0.8B | no | https://qwen.ai/blog?id=qwen3.5 | conversational |
| gemma-3-1b-it | 1.000 | 1.9 | 32,768 | google/gemma-3-1b-it | yes | https://blog.google/technology/developers/gemma-3/ | conversational |
| xLAM-1b-fc-r | 1.0 | 1.9 | 16,384 | Salesforce/xLAM-1b-fc-r | no | https://arxiv.org/abs/2504.03601 | conversational |
| MiniCPM5-1B | 1.081 | 2 | 131,072 | openbmb/MiniCPM5-1B | no | https://arxiv.org/abs/2506.07900 | conversational |
| LFM2.5-1.2B-Instruct | 1.170 | 2.2 | 128,000 | LiquidAI/LFM2.5-1.2B-Instruct | no | https://arxiv.org/abs/2511.23404 | conversational |
| Llama-3.2-1B-Instruct | 1.236 | 2.3 | 131,072 | meta-llama/Llama-3.2-1B-Instruct | yes | https://github.com/meta-llama/llama-models/blob/main/models/llama3_2/MODEL_CARD.md | conversational |
| MiniCPM-1B-sft | 1.36 | 2.5 | 4,096 | openbmb/MiniCPM-1B-sft-bf16 | no | https://arxiv.org/abs/2404.06395 | conversational |
| OLMo-2-0425-1B-Instruct | 1.485 | 2.8 | 4,096 | allenai/OLMo-2-0425-1B-Instruct | no | https://arxiv.org/abs/2501.00656 | conversational |
| Qwen2.5-1.5B-Instruct | 1.544 | 2.9 | 32,768 | Qwen/Qwen2.5-1.5B-Instruct | no | https://qwenlm.github.io/blog/qwen2.5/ | conversational |
| xLAM-2-1b-fc-r | 1.544 | 2.9 | 32,768 | Salesforce/xLAM-2-1b-fc-r | no | https://arxiv.org/abs/2504.03601 | conversational |
| Falcon-H1-1.5B-Instruct | 1.555 | 2.9 | 131,072 | tiiuae/Falcon-H1-1.5B-Instruct | no | https://arxiv.org/abs/2507.22448 | conversational |
| Falcon3-1B-Instruct | 1.669 | 3.1 | 8,192 | tiiuae/Falcon3-1B-Instruct | no | https://arxiv.org/abs/2412.09524 | conversational |
| SmolLM-1.7B-Instruct | 1.7 | 3.2 | 2,048 | HuggingFaceTB/SmolLM-1.7B-Instruct | no | https://huggingface.co/blog/smollm | conversational |
| SmolLM2-1.7B-Instruct | 1.711 | 3.2 | 8,192 | HuggingFaceTB/SmolLM2-1.7B-Instruct | no | https://arxiv.org/abs/2502.02737v1 | conversational |
| Hunyuan-1.8B-Instruct | 1.791 | 3.3 | 262,144 | tencent/Hunyuan-1.8B-Instruct | no | https://github.com/Tencent-Hunyuan/Hunyuan-0.5B | conversational |
| Qwen1.5-1.8B-Chat | 1.837 | 3.4 | 32,768 | Qwen/Qwen1.5-1.8B-Chat | no | https://arxiv.org/abs/2309.16609 | conversational |
| Qwen3-1.7B | 2.032 | 3.8 | 40,960 | Qwen/Qwen3-1.7B | no | https://arxiv.org/abs/2505.09388 | conversational |
| Qwen3.5-2B | 2.274 | 4.2 | 262,144 | Qwen/Qwen3.5-2B | no | https://qwen.ai/blog?id=qwen3.5 | conversational |
| Qwen3-2B | 2.274 | 4.2 | 262,144 | Qwen/Qwen3-2B | no | https://arxiv.org/abs/2505.09388 | conversational |
| gemma-2b-it | 2.5 | 4.7 | 8,192 | google/gemma-2b-it | yes | https://arxiv.org/abs/2403.08295 | conversational |
| MiniCPM5-2B | 2.517 | 4.7 | 131,072 | openbmb/MiniCPM5-2B | no | https://arxiv.org/abs/2506.07900 | conversational |
| granite-3.1-2b-instruct | 2.534 | 4.7 | 131,072 | ibm-granite/granite-3.1-2b-instruct | no | https://arxiv.org/abs/2502.07437 | conversational |
| granite-3.2-2b-instruct | 2.534 | 4.7 | 131,072 | ibm-granite/granite-3.2-2b-instruct | no | https://arxiv.org/abs/2504.07986 | conversational |
| granite-3.3-2b-instruct | 2.534 | 4.7 | 131,072 | ibm-granite/granite-3.3-2b-instruct | no | https://arxiv.org/abs/2505.13411 | conversational |
| gemma-2-2b-it | 2.614 | 4.9 | 8,192 | google/gemma-2-2b-it | yes | https://arxiv.org/abs/2408.00118 | conversational |
| granite-3.0-2b-instruct | 2.634 | 4.9 | 4,096 | ibm-granite/granite-3.0-2b-instruct | no | https://arxiv.org/abs/2412.11777 | conversational |
| LFM2.5-2.6B | 2.697 | 5.0 | 131,072 | LiquidAI/LFM2.5-2.6B | no | https://arxiv.org/abs/2511.23404 | conversational |
| MiniCPM-2B-sft | 2.725 | 5.1 | 4,096 | openbmb/MiniCPM-2B-sft-bf16 | no | https://arxiv.org/abs/2404.06395 | conversational |
| AI21-Jamba2-3B | 3.029 | 5.6 | 262,144 | ai21labs/AI21-Jamba2-3B | no | https://arxiv.org/abs/2408.12570 | conversational |
| SmolLM3-3B | 3.075 | 5.7 | 65,536 | HuggingFaceTB/SmolLM3-3B | no | https://arxiv.org/abs/2506.09313 | conversational |
| Qwen2.5-3B-Instruct | 3.086 | 5.7 | 32,768 | Qwen/Qwen2.5-3B-Instruct | no | https://qwenlm.github.io/blog/qwen2.5/ | conversational |
| xLAM-2-3b-fc-r | 3.086 | 5.7 | 32,768 | Salesforce/xLAM-2-3b-fc-r | no | https://arxiv.org/abs/2504.03601 | conversational |
| granite-3b-code-instruct-128k | 3.1 | 5.8 | 128,000 | ibm-granite/granite-3b-code-instruct-128k | no | https://arxiv.org/abs/2405.04324 | conversational |
| Falcon-H1-3B-Instruct | 3.149 | 5.9 | 131,072 | tiiuae/Falcon-H1-3B-Instruct | no | https://arxiv.org/abs/2507.22448 | conversational |
| Llama-3.2-3B-Instruct | 3.213 | 6 | 131,072 | meta-llama/Llama-3.2-3B-Instruct | yes | https://github.com/meta-llama/llama-models/blob/main/models/llama3_2/MODEL_CARD.md | conversational |
| Falcon3-3B-Instruct | 3.228 | 6.0 | 32,768 | tiiuae/Falcon3-3B-Instruct | no | https://arxiv.org/abs/2412.09524 | conversational |
| granite-4.0-micro | 3.403 | 6.3 | 131,072 | ibm-granite/granite-4.0-micro | no | https://arxiv.org/abs/2510.17848 | conversational |
| granite-4.1-3b | 3.403 | 6.3 | 131,072 | ibm-granite/granite-4.1-3b | no | https://arxiv.org/abs/2510.17848 | conversational |
| granite-4.2-3b | 3.66 | 6.8 | 131,072 | ibm-granite/granite-4.2-3b | no | https://arxiv.org/abs/2510.17848 | conversational |
| Phi-3-mini-4k-instruct | 3.821 | 7.1 | 4,096 | microsoft/Phi-3-mini-4k-instruct | no | https://arxiv.org/abs/2404.14219 | conversational |
| Phi-3.5-mini-instruct | 3.821 | 7.1 | 131,072 | microsoft/Phi-3.5-mini-instruct | no | https://arxiv.org/abs/2404.14219 | conversational |
| phi-4-mini-instruct | 3.836 | 7.1 | 131,072 | microsoft/phi-4-mini-instruct | no | https://huggingface.co/papers/2503.01743 | conversational |
| Ministral-3-3B-Instruct-2512 | 3.849 | 7.2 | 262,144 | mistralai/Ministral-3-3B-Instruct-2512 | no | https://arxiv.org/abs/2601.08584 | conversational |
| Qwen3-4B-Instruct-2507 | 4.022 | 7.5 | 262,144 | Qwen/Qwen3-4B-Instruct-2507 | no | https://arxiv.org/abs/2505.09388 | conversational |
| MiniCPM3-4B | 4.074 | 7.6 | 32,768 | openbmb/MiniCPM3-4B | no | https://arxiv.org/abs/2404.06395 | conversational |
| Hunyuan-4B-Instruct | 4.222 | 7.9 | 262,144 | tencent/Hunyuan-4B-Instruct | no | https://github.com/Tencent-Hunyuan/Hunyuan-0.5B | conversational |
| gemma-3-4b-it | 4.3 | 8 | 131,072 | google/gemma-3-4b-it | yes | https://blog.google/technology/developers/gemma-3/ | conversational |
| Qwen3.5-4B | 4.66 | 8.7 | 262,144 | Qwen/Qwen3.5-4B | no | https://qwen.ai/blog?id=qwen3.5 | conversational |
| gemma-4-e2b-it | 5.123 | 9.5 | 131,072 | google/gemma-4-e2b-it | no | https://arxiv.org/abs/2607.02770 | instruct (model card) |
| gemma-3n-E2B-it | 5.439 | 10.1 | 32,768 | google/gemma-3n-E2B-it | yes | https://developers.googleblog.com/en/introducing-gemma-3n-developer-guide/ | conversational |
| Yi-1.5-6B-Chat | 6.061 | 11.3 | 4,096 | 01-ai/Yi-1.5-6B-Chat | no | https://arxiv.org/abs/2403.04652 | conversational |
