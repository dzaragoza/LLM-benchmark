# models.md — The Model Registry

**Last updated: 2026-10-20**

The roster for the mechanical-sweet-spot benchmark, param-ascending (smallest first — the full benchmark starts at the top of this table). Params are `etc/registry_data.json`'s exact counts; the training window is each model's `max_position_embeddings`. Gated = HF repo requires license acceptance. The paper/report link is the model card's own arXiv citation, or the family's canonical report. hf tag (instruct) = the Hugging Face tag used to classify the repo as an instruct/chat model (`conversational`; base repos lack it).

| model name | params (B) | f16 (GiB) | training window | repo | gated? | paper/report | hf tag (instruct) |
|---|---|---|---|---|---|---|---|
| granite-4.0-350m | 0.3524 | 0.7 | 32,768 | ibm-granite/granite-4.0-350m | no | https://arxiv.org/abs/2510.17848 | conversational |
| SmolLM2-360M-Instruct | 0.3618 | 0.7 | 8,192 | HuggingFaceTB/SmolLM2-360M-Instruct | no | https://arxiv.org/abs/2502.02737 | conversational |
| MiniCPM4-0.5B | 0.4339 | 0.8 | 32,768 | openbmb/MiniCPM4-0.5B | no | https://arxiv.org/abs/2506.07900 | conversational |
| Qwen2.5-0.5B-Instruct | 0.494 | 0.9 | 32,768 | Qwen/Qwen2.5-0.5B-Instruct | no | https://qwenlm.github.io/blog/qwen2.5/ | conversational |
| Qwen3-0.6B | 0.7516 | 1.4 | 40,960 | Qwen/Qwen3-0.6B | no | https://arxiv.org/abs/2505.09388 | conversational |
| Qwen3.5-0.8B | 0.8734 | 1.6 | 262,144 | Qwen/Qwen3.5-0.8B | no | https://qwen.ai/blog?id=qwen3.5 | conversational |
| gemma-3-1b-it | 1.000 | 1.9 | 32,768 | google/gemma-3-1b-it | yes | https://blog.google/technology/developers/gemma-3/ | conversational |
| MiniCPM5-1B | 1.081 | 2 | 131,072 | openbmb/MiniCPM5-1B | no | https://arxiv.org/abs/2506.07900 | conversational |
| LFM2-1.2B | 1.170 | 2.2 | 32,768 | LiquidAI/LFM2-1.2B | no | https://arxiv.org/abs/2511.23404 | conversational |
| Llama-3.2-1B-Instruct | 1.236 | 2.3 | 131,072 | meta-llama/Llama-3.2-1B-Instruct | yes | https://github.com/meta-llama/llama-models/blob/main/models/llama3_2/MODEL_CARD.md | conversational |
| MiniCPM-1B-sft | 1.36 | 2.5 | 4,096 | openbmb/MiniCPM-1B-sft-bf16 | no | https://arxiv.org/abs/2404.06395 | conversational |
| Qwen2.5-1.5B-Instruct | 1.544 | 2.9 | 32,768 | Qwen/Qwen2.5-1.5B-Instruct | no | https://qwenlm.github.io/blog/qwen2.5/ | conversational |
| granite-4.0-1b | 1.632 | 3 | 131,072 | ibm-granite/granite-4.0-1b | no | https://arxiv.org/abs/2510.17848 | conversational |
| SmolLM2-1.7B-Instruct | 1.711 | 3.2 | 8,192 | HuggingFaceTB/SmolLM2-1.7B-Instruct | no | https://arxiv.org/abs/2502.02737v1 | conversational |
| Qwen3-1.7B | 2.032 | 3.8 | 40,960 | Qwen/Qwen3-1.7B | no | https://arxiv.org/abs/2505.09388 | conversational |
| Qwen3.5-2B | 2.274 | 4.2 | 262,144 | Qwen/Qwen3.5-2B | no | https://qwen.ai/blog?id=qwen3.5 | conversational |
| Qwen3-2B | 2.274 | 4.2 | 262,144 | Qwen/Qwen3-2B | no | https://arxiv.org/abs/2505.09388 | conversational |
| MiniCPM5-2B | 2.517 | 4.7 | 131,072 | openbmb/MiniCPM5-2B | no | https://arxiv.org/abs/2506.07900 | conversational |
| granite-3.1-2b-instruct | 2.534 | 4.7 | 131,072 | ibm-granite/granite-3.1-2b-instruct | no | https://arxiv.org/abs/2502.07437 | conversational |
| granite-3.2-2b-instruct | 2.534 | 4.7 | 131,072 | ibm-granite/granite-3.2-2b-instruct | no | https://arxiv.org/abs/2504.07986 | conversational |
| granite-3.3-2b-instruct | 2.534 | 4.7 | 131,072 | ibm-granite/granite-3.3-2b-instruct | no | https://arxiv.org/abs/2505.13411 | conversational |
| LFM2-2.6B | 2.569 | 4.8 | 32,768 | LiquidAI/LFM2-2.6B | no | https://arxiv.org/abs/2511.23404 | conversational |
| gemma-2-2b-it | 2.614 | 4.9 | 8,192 | google/gemma-2-2b-it | yes | https://arxiv.org/abs/2408.00118 | conversational |
| granite-3.0-2b-instruct | 2.634 | 4.9 | 4,096 | ibm-granite/granite-3.0-2b-instruct | no | https://arxiv.org/abs/2412.11777 | conversational |
| MiniCPM-2B-sft | 2.725 | 5.1 | 4,096 | openbmb/MiniCPM-2B-sft-bf16 | no | https://arxiv.org/abs/2404.06395 | conversational |
| RWKV7-World-2.9B | 2.948 | 5.5 | 2,048 | RWKV/RWKV7-Goose-World3-2.9B-HF | no | https://arxiv.org/abs/2503.14456 | conversational |
| AI21-Jamba2-3B | 3.029 | 5.6 | 262,144 | ai21labs/AI21-Jamba2-3B | no | https://arxiv.org/abs/2408.12570 | conversational |
| SmolLM3-3B | 3.075 | 5.7 | 65,536 | HuggingFaceTB/SmolLM3-3B | no | https://arxiv.org/abs/2506.09313 | conversational |
| Qwen2.5-3B-Instruct | 3.086 | 5.7 | 32,768 | Qwen/Qwen2.5-3B-Instruct | no | https://qwenlm.github.io/blog/qwen2.5/ | conversational |
| AI21-Jamba-Reasoning-3B | 3.197 | 6 | 262,144 | ai21labs/AI21-Jamba-Reasoning-3B | no | https://arxiv.org/abs/2507.02782 | conversational |
| Llama-3.2-3B-Instruct | 3.213 | 6 | 131,072 | meta-llama/Llama-3.2-3B-Instruct | yes | https://github.com/meta-llama/llama-models/blob/main/models/llama3_2/MODEL_CARD.md | conversational |
| granite-4.0-micro | 3.403 | 6.3 | 131,072 | ibm-granite/granite-4.0-micro | no | https://arxiv.org/abs/2510.17848 | conversational |
| granite-4.1-3b | 3.403 | 6.3 | 131,072 | ibm-granite/granite-4.1-3b | no | https://arxiv.org/abs/2510.17848 | conversational |
| granite-4.2-3b | 3.66 | 6.8 | 131,072 | ibm-granite/granite-4.2-3b | no | https://arxiv.org/abs/2510.17848 | conversational |
| Phi-3-mini-4k-instruct | 3.821 | 7.1 | 4,096 | microsoft/Phi-3-mini-4k-instruct | no | https://arxiv.org/abs/2404.14219 | conversational |
| Phi-3.5-mini-instruct | 3.821 | 7.1 | 131,072 | microsoft/Phi-3.5-mini-instruct | no | https://arxiv.org/abs/2404.14219 | conversational |
| phi-4-mini-instruct | 3.836 | 7.1 | 131,072 | microsoft/phi-4-mini-instruct | no | https://huggingface.co/papers/2503.01743 | conversational |
| Ministral-3-3B-Instruct-2512 | 3.849 | 7.2 | 262,144 | mistralai/Ministral-3-3B-Instruct-2512 | no | https://arxiv.org/abs/2601.08584 | conversational |
| Qwen3-4B-Instruct-2507 | 4.022 | 7.5 | 262,144 | Qwen/Qwen3-4B-Instruct-2507 | no | https://arxiv.org/abs/2505.09388 | conversational |
| MiniCPM3-4B | 4.074 | 7.6 | 32,768 | openbmb/MiniCPM3-4B | no | https://arxiv.org/abs/2404.06395 | conversational |
| gemma-3-4b-it | 4.300 | 8 | 131,072 | google/gemma-3-4b-it | yes | https://blog.google/technology/developers/gemma-3/ | conversational |
| Qwen3.5-4B | 4.66 | 8.7 | 262,144 | Qwen/Qwen3.5-4B | no | https://qwen.ai/blog?id=qwen3.5 | conversational |
| gemma-4-e2b-it | 5.123 | 9.5 | 131,072 | google/gemma-4-e2b-it | no | https://arxiv.org/abs/2607.02770 | conversational |
| Yi-1.5-6B-Chat | 6.061 | 11.3 | 4,096 | 01-ai/Yi-1.5-6B-Chat | no | https://arxiv.org/abs/2403.04652 | conversational |
| mistral-7b-instruct-v0.3 | 7.248 | 13.5 | 32,768 | mistralai/Mistral-7B-Instruct-v0.3 | no | https://arxiv.org/abs/2310.06825 | conversational |
| OLMo-2-1124-7B-Instruct | 7.299 | 13.6 | 4,096 | allenai/OLMo-2-1124-7B-Instruct | no | https://arxiv.org/abs/2501.00656 | conversational |
| Falcon-H1-7B-Instruct | 7.4 | 13.8 | 262,144 | tiiuae/Falcon-H1-7B-Instruct | no | https://arxiv.org/abs/2507.22448 | conversational |
| Falcon3-7B-Instruct | 7.456 | 13.9 | 32,768 | tiiuae/Falcon3-7B-Instruct | no | https://arxiv.org/abs/2412.09524 | conversational |
| Qwen2.5-7B-Instruct | 7.616 | 14.2 | 32,768 | Qwen/Qwen2.5-7B-Instruct | no | https://arxiv.org/abs/2309.00071 | conversational |
| gemma-4-e4b-it | 7.996 | 14.9 | 131,072 | google/gemma-4-e4b-it | no | https://arxiv.org/abs/2607.02770 | conversational |
| Llama-3.1-8B-Instruct | 8.030 | 15 | 131,072 | meta-llama/Llama-3.1-8B-Instruct | yes | https://ai.meta.com/blog/meta-llama-3-1/ | conversational |
| granite-3.3-8b-instruct | 8.171 | 15.2 | 131,072 | ibm-granite/granite-3.3-8b-instruct | no | https://arxiv.org/abs/2505.13411 | conversational |
| Qwen3-8B | 8.191 | 15.3 | 40,960 | Qwen/Qwen3-8B | no | https://arxiv.org/abs/2309.00071 | conversational |
| Yi-1.5-9B-Chat | 8.829 | 16.4 | 4,096 | 01-ai/Yi-1.5-9B-Chat | no | https://arxiv.org/abs/2403.04652 | conversational |
| Ministral-3-8B-Instruct-2512 | 8.918 | 16.6 | 262,144 | mistralai/Ministral-3-8B-Instruct-2512 | no | https://arxiv.org/abs/2601.08584 | conversational |
| gemma-2-9b-it | 9.242 | 17.2 | 8,192 | google/gemma-2-9b-it | yes | https://arxiv.org/abs/2408.00118 | conversational |
| Qwen3.5-9B | 9.653 | 18 | 262,144 | Qwen/Qwen3.5-9B | no | https://qwen.ai/blog?id=qwen3.5 | conversational |
| Falcon3-10B-Instruct | 10.306 | 19.2 | 32,768 | tiiuae/Falcon3-10B-Instruct | no | https://arxiv.org/abs/2412.09524 | conversational |
| gemma-3-12b-it | 12.187 | 22.7 | 131,072 | google/gemma-3-12b-it | yes | https://blog.google/technology/developers/gemma-3/ | conversational |
| Mistral-Nemo-Instruct-2407 | 12.248 | 22.8 | 131,072 | mistralai/Mistral-Nemo-Instruct-2407 | no | https://arxiv.org/abs/2407.03152 | conversational |
| Ministral-3-14B-Instruct-2512 | 14.7 | 27.4 | 262,144 | mistralai/Ministral-3-14B-Instruct-2512 | no | https://arxiv.org/abs/2601.08584 | conversational |
| Qwen3-14B | 14.8 | 27.9 | 40,960 | Qwen/Qwen3-14B | no | https://arxiv.org/abs/2505.09388 | conversational |
| Mistral-Small-3.2-24B-Instruct-2506 | 24.6 | 46.2 | 131,072 | mistralai/Mistral-Small-3.2-24B-Instruct-2506 | no | https://arxiv.org/abs/2601.08584 | conversational |
| gemma-3-27b-it | 27.432 | 51.1 | 131,072 | google/gemma-3-27b-it | yes | https://blog.google/technology/developers/gemma-3/ | conversational |
