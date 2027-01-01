# models.md — The Model Registry

The full registry of every considered model/variant (with rule verdicts) lives in [all_models.md](all_models.md); this file is the passes=yes subset, 128 smallest.

**Last updated: 2027-01-01**

The roster for the mechanical-sweet-spot benchmark, param-ascending (smallest first — the full benchmark starts at the top of this table). Params are exact Hugging Face `safetensors.total` counts, except the three bin-only MiniCPM repos whose documented `pytorch_model.bin size / 2` derivation is used. The training window is each model's `max_position_embeddings`. Gated = HF repo requires license acceptance. The paper/report link is the model card's own arXiv citation, or the family's canonical report. hf tag / instruct evidence = the Hugging Face tag or model-card evidence used to classify the repo as an instruct/chat model. Case-insensitive repo name breaks exact-parameter ties.

Parameter ceiling: **7.737708544B** (the 128th smallest passing model, internlm2-chat-7b-sft). Each model is scheduled only at `Q4_0/q4_0/q4_0`; historical Q5 cells are not scheduled.

| model name | params (B) | f16 (GiB) | training window | repo | gated? | paper/report | hf tag / instruct evidence |
|---|---|---|---|---|---|---|---|
| Falcon-H1-Tiny-90M-Instruct | 0.091131072 | 0.2 | 262,144 | tiiuae/Falcon-H1-Tiny-90M-Instruct | no | https://arxiv.org/abs/2507.22448 | conversational + chat template |
| Falcon-H1-Tiny-Multilingual-100M-Instruct | 0.107908288 | 0.2 | 262,144 | tiiuae/Falcon-H1-Tiny-Multilingual-100M-Instruct | no | https://arxiv.org/abs/2507.22448 | conversational + chat template |
| SmolLM-135M-Instruct | 0.134515008 | 0.3 | 2,048 | HuggingFaceTB/SmolLM-135M-Instruct | no | https://arxiv.org/abs/2502.02737 | conversational |
| SmolLM2-135M-Instruct | 0.134515008 | 0.3 | 8,192 | HuggingFaceTB/SmolLM2-135M-Instruct | no | https://arxiv.org/abs/2502.02737 | conversational |
| LFM2.5-230M | 0.229693184 | 0.4 | 128,000 | LiquidAI/LFM2.5-230M | no | https://arxiv.org/abs/2511.23404 | conversational |
| gemma-3-270m-it | 0.268098176 | 0.5 | 32,768 | google/gemma-3-270m-it | yes | https://arxiv.org/abs/2503.19786 | conversational |
| granite-4.0-h-350m | 0.340332224 | 0.6 | 32,768 | ibm-granite/granite-4.0-h-350m | no | https://arxiv.org/abs/2510.17848 | conversational + chat template |
| granite-4.0-350m | 0.352379904 | 0.7 | 32,768 | ibm-granite/granite-4.0-350m | no | https://arxiv.org/abs/2510.17848 | conversational |
| LFM2.5-350M | 0.354483968 | 0.7 | 128,000 | LiquidAI/LFM2.5-350M | no | https://arxiv.org/abs/2511.23404 | conversational |
| SmolLM-360M-Instruct | 0.36182112 | 0.7 | 2,048 | HuggingFaceTB/SmolLM-360M-Instruct | no | https://huggingface.co/blog/smollm | conversational |
| smollm-360M-instruct-add-basics | 0.36182112 | 0.7 | 2,048 | HuggingFaceTB/smollm-360M-instruct-add-basics | no | https://huggingface.co/blog/smollm | conversational + chat template |
| SmolLM2-360M-Instruct | 0.36182112 | 0.7 | 8,192 | HuggingFaceTB/SmolLM2-360M-Instruct | no | https://arxiv.org/abs/2502.02737 | conversational |
| MiniCPM4-0.5B | 0.43387392 | 0.8 | 32,768 | openbmb/MiniCPM4-0.5B | no | https://arxiv.org/abs/2506.07900 | conversational |
| Qwen2-0.5B-Instruct | 0.494032768 | 0.9 | 32,768 | Qwen/Qwen2-0.5B-Instruct | no | https://arxiv.org/abs/2407.10671 | conversational + chat template |
| Qwen2.5-0.5B-Instruct | 0.494032768 | 0.9 | 32,768 | Qwen/Qwen2.5-0.5B-Instruct | no | https://qwenlm.github.io/blog/qwen2.5/ | conversational |
| Qwen2.5-Coder-0.5B-Instruct | 0.494032768 | 0.9 | 32,768 | Qwen/Qwen2.5-Coder-0.5B-Instruct | no | https://arxiv.org/abs/2409.12186 | conversational + chat template |
| Falcon-H1-0.5B-Instruct | 0.521411104 | 1 | 16,384 | tiiuae/Falcon-H1-0.5B-Instruct | no | https://arxiv.org/abs/2507.22448 | conversational |
| Hunyuan-0.5B-Instruct | 0.539010048 | 1 | 262,144 | tencent/Hunyuan-0.5B-Instruct | no | https://github.com/Tencent-Hunyuan/Hunyuan-0.5B | conversational |
| Qwen1.5-0.5B-Chat | 0.619570176 | 1.2 | 32,768 | Qwen/Qwen1.5-0.5B-Chat | no | https://arxiv.org/abs/2309.16609 | conversational + chat template |
| LFM2-700M | 0.742489344 | 1.4 | 128,000 | LiquidAI/LFM2-700M | no | https://arxiv.org/abs/2511.23404 | conversational |
| Qwen3-0.6B | 0.751632384 | 1.4 | 40,960 | Qwen/Qwen3-0.6B | no | https://arxiv.org/abs/2505.09388 | conversational |
| Qwen3.5-0.8B | 0.873438784 | 1.6 | 262,144 | Qwen/Qwen3.5-0.8B | no | https://qwen.ai/blog?id=qwen3.5 | conversational |
| gemma-3-1b-it | 0.999885952 | 1.9 | 32,768 | google/gemma-3-1b-it | yes | https://blog.google/technology/developers/gemma-3/ | conversational |
| MiniCPM5-1B | 1.080632832 | 2 | 131,072 | openbmb/MiniCPM5-1B | no | https://arxiv.org/abs/2506.07900 | conversational |
| MiniCPM5-1B-SFT | 1.080632832 | 2 | 131,072 | openbmb/MiniCPM5-1B-SFT | no | https://arxiv.org/abs/2506.07900 | conversational + chat template + enable_thinking |
| LFM2.5-1.2B-Instruct | 1.170340608 | 2.2 | 128,000 | LiquidAI/LFM2.5-1.2B-Instruct | no | https://arxiv.org/abs/2511.23404 | conversational |
| Llama-3.2-1B-Instruct | 1.2358144 | 2.3 | 131,072 | meta-llama/Llama-3.2-1B-Instruct | yes | https://github.com/meta-llama/llama-models/blob/main/models/llama3_2/MODEL_CARD.md | conversational |
| granite-3.0-1b-a400m-instruct | 1.334628352 | 2.5 | 4,096 | ibm-granite/granite-3.0-1b-a400m-instruct | no | https://arxiv.org/abs/2412.11777 | conversational + chat template |
| granite-3.1-1b-a400m-instruct | 1.334628352 | 2.5 | 131,072 | ibm-granite/granite-3.1-1b-a400m-instruct | no | https://arxiv.org/abs/2502.07437 | conversational + chat template |
| xLAM-1b-fc-r | 1.346471936 | 2.5 | 16,384 | Salesforce/xLAM-1b-fc-r | no | https://arxiv.org/abs/2504.03601 | conversational |
| MiniCPM-S-1B-sft | 1.360246272 | 2.5 | 4,096 | openbmb/MiniCPM-S-1B-sft | no | https://arxiv.org/abs/2402.13516 | conversational |
| MiniCPM-1B-sft | 1.3603223225 | 2.5 | 4,096 | openbmb/MiniCPM-1B-sft-bf16 | no | https://arxiv.org/abs/2404.06395 | conversational |
| granite-4.0-h-1b | 1.461538368 | 2.7 | 131,072 | ibm-granite/granite-4.0-h-1b | no | https://arxiv.org/abs/2510.17848 | conversational |
| Yi-Coder-1.5B-Chat | 1.47649536 | 2.8 | 131,072 | 01-ai/Yi-Coder-1.5B-Chat | no | https://arxiv.org/abs/2403.04652 | conversational + chat template |
| OLMo-2-0425-1B-Instruct | 1.484916736 | 2.8 | 4,096 | allenai/OLMo-2-0425-1B-Instruct | no | https://arxiv.org/abs/2501.00656 | conversational |
| Qwen2-1.5B-Instruct | 1.543714304 | 2.9 | 32,768 | Qwen/Qwen2-1.5B-Instruct | no | https://arxiv.org/abs/2407.10671 | conversational + chat template |
| Qwen2.5-1.5B-Instruct | 1.543714304 | 2.9 | 32,768 | Qwen/Qwen2.5-1.5B-Instruct | no | https://qwenlm.github.io/blog/qwen2.5/ | conversational |
| Qwen2.5-Coder-1.5B-Instruct | 1.543714304 | 2.9 | 32,768 | Qwen/Qwen2.5-Coder-1.5B-Instruct | no | https://arxiv.org/abs/2409.12186 | conversational + chat template |
| xLAM-2-1b-fc-r | 1.543714304 | 2.9 | 32,768 | Salesforce/xLAM-2-1b-fc-r | no | https://arxiv.org/abs/2504.03601 | conversational |
| Falcon-H1-1.5B-Instruct | 1.554863488 | 2.9 | 131,072 | tiiuae/Falcon-H1-1.5B-Instruct | no | https://arxiv.org/abs/2507.22448 | conversational |
| Falcon-H1-1.5B-Deep-Instruct | 1.554874768 | 2.9 | 131,072 | tiiuae/Falcon-H1-1.5B-Deep-Instruct | no | https://arxiv.org/abs/2507.22448 | conversational + chat template |
| granite-4.0-1b | 1.631750144 | 3 | 131,072 | ibm-granite/granite-4.0-1b | no | https://arxiv.org/abs/2510.17848 | conversational |
| stablelm-2-1_6b-chat | 1.644515328 | 3.1 | 4,096 | stabilityai/stablelm-2-1_6b-chat | no | https://arxiv.org/abs/2305.18290 | conversational + chat template |
| stablelm-2-zephyr-1_6b | 1.644515328 | 3.1 | 4,096 | stabilityai/stablelm-2-zephyr-1_6b | no | https://arxiv.org/abs/2305.18290 | conversational + chat template |
| Falcon3-1B-Instruct | 1.669408768 | 3.1 | 8,192 | tiiuae/Falcon3-1B-Instruct | no | https://arxiv.org/abs/2412.09524 | conversational |
| SmolLM-1.7B-Instruct | 1.711376384 | 3.2 | 2,048 | HuggingFaceTB/SmolLM-1.7B-Instruct | no | https://huggingface.co/blog/smollm | conversational |
| SmolLM2-1.7B-Instruct | 1.711376384 | 3.2 | 8,192 | HuggingFaceTB/SmolLM2-1.7B-Instruct | no | https://arxiv.org/abs/2502.02737v1 | conversational |
| SmolLM2-1.7B-Instruct-16k | 1.711376384 | 3.2 | 16,384 | HuggingFaceTB/SmolLM2-1.7B-Instruct-16k | no | https://arxiv.org/abs/2502.02737 | conversational + chat template |
| qwen3-1.7b-gsm8k-sft | 1.720574976 | 3.2 | 40,960 | HuggingFaceTB/qwen3-1.7b-gsm8k-sft | no | https://arxiv.org/abs/2505.09388 | conversational + chat template + enable_thinking |
| AceInstruct-1.5B | 1.777088 | 3.3 | 131,072 | nvidia/AceInstruct-1.5B | no | https://arxiv.org/abs/2412.15084 | conversational + chat template |
| Hunyuan-1.8B-Instruct | 1.791080448 | 3.3 | 262,144 | tencent/Hunyuan-1.8B-Instruct | no | https://github.com/Tencent-Hunyuan/Hunyuan-0.5B | conversational |
| Qwen1.5-1.8B-Chat | 1.836828672 | 3.4 | 32,768 | Qwen/Qwen1.5-1.8B-Chat | no | https://arxiv.org/abs/2309.16609 | conversational |
| Qwen3-1.7B | 2.031739904 | 3.8 | 40,960 | Qwen/Qwen3-1.7B | no | https://arxiv.org/abs/2505.09388 | conversational |
| Qwen3.5-2B | 2.274069824 | 4.2 | 262,144 | Qwen/Qwen3.5-2B | no | https://qwen.ai/blog?id=qwen3.5 | conversational |
| gemma-2b-it | 2.506172416 | 4.7 | 8,192 | google/gemma-2b-it | yes | https://arxiv.org/abs/2403.08295 | conversational |
| MiniCPM5-2B | 2.51675648 | 4.7 | 131,072 | openbmb/MiniCPM5-2B | no | https://arxiv.org/abs/2506.07900 | conversational |
| MiniCPM5-2B-SFT | 2.51675648 | 4.7 | 131,072 | openbmb/MiniCPM5-2B-SFT | no | https://arxiv.org/abs/2506.07900 | conversational + chat template + enable_thinking |
| granite-3.1-2b-instruct | 2.533531648 | 4.7 | 131,072 | ibm-granite/granite-3.1-2b-instruct | no | https://arxiv.org/abs/2502.07437 | conversational |
| granite-3.2-2b-instruct | 2.533531648 | 4.7 | 131,072 | ibm-granite/granite-3.2-2b-instruct | no | https://arxiv.org/abs/2504.07986 | conversational |
| granite-3.3-2b-instruct | 2.53353984 | 4.7 | 131,072 | ibm-granite/granite-3.3-2b-instruct | no | https://arxiv.org/abs/2505.13411 | conversational |
| gemma-2-2b-it | 2.614341888 | 4.9 | 8,192 | google/gemma-2-2b-it | yes | https://arxiv.org/abs/2408.00118 | conversational |
| granite-3.0-2b-instruct | 2.634201088 | 4.9 | 4,096 | ibm-granite/granite-3.0-2b-instruct | no | https://arxiv.org/abs/2412.11777 | conversational |
| LFM2.5-2.6B | 2.697198592 | 5 | 131,072 | LiquidAI/LFM2.5-2.6B | no | https://arxiv.org/abs/2511.23404 | conversational |
| MiniCPM-2B-sft | 2.7249398825 | 5.1 | 4,096 | openbmb/MiniCPM-2B-sft-bf16 | no | https://arxiv.org/abs/2404.06395 | conversational |
| AI21-Jamba2-3B | 3.029337472 | 5.6 | 262,144 | ai21labs/AI21-Jamba2-3B | no | https://arxiv.org/abs/2408.12570 | conversational |
| SmolLM3-3B | 3.075098624 | 5.7 | 65,536 | HuggingFaceTB/SmolLM3-3B | no | https://arxiv.org/abs/2506.09313 | conversational |
| Qwen2.5-3B-Instruct | 3.085938688 | 5.7 | 32,768 | Qwen/Qwen2.5-3B-Instruct | no | https://qwenlm.github.io/blog/qwen2.5/ | conversational |
| Qwen2.5-Coder-3B-Instruct | 3.085938688 | 5.7 | 32,768 | Qwen/Qwen2.5-Coder-3B-Instruct | no | https://arxiv.org/abs/2409.12186 | conversational + chat template |
| xLAM-2-3b-fc-r | 3.085938688 | 5.7 | 32,768 | Salesforce/xLAM-2-3b-fc-r | no | https://arxiv.org/abs/2504.03601 | conversational |
| Falcon-H1-3B-Instruct | 3.149392384 | 5.9 | 131,072 | tiiuae/Falcon-H1-3B-Instruct | no | https://arxiv.org/abs/2507.22448 | conversational |
| granite-4.0-h-micro | 3.191396096 | 5.9 | 131,072 | ibm-granite/granite-4.0-h-micro | no | https://arxiv.org/abs/2510.17848 | conversational + chat template |
| Llama-3.2-3B-Instruct | 3.212749824 | 6 | 131,072 | meta-llama/Llama-3.2-3B-Instruct | yes | https://github.com/meta-llama/llama-models/blob/main/models/llama3_2/MODEL_CARD.md | conversational |
| Falcon3-3B-Instruct | 3.227655168 | 6 | 32,768 | tiiuae/Falcon3-3B-Instruct | no | https://arxiv.org/abs/2412.09524 | conversational |
| granite-3.1-3b-a800m-instruct | 3.298793472 | 6.1 | 131,072 | ibm-granite/granite-3.1-3b-a800m-instruct | no | https://arxiv.org/abs/2502.07437 | conversational + chat template |
| granite-3.0-3b-a800m-instruct | 3.374295552 | 6.3 | 4,096 | ibm-granite/granite-3.0-3b-a800m-instruct | no | https://arxiv.org/abs/2412.11777 | conversational + chat template |
| granite-4.0-micro | 3.40283648 | 6.3 | 131,072 | ibm-granite/granite-4.0-micro | no | https://arxiv.org/abs/2510.17848 | conversational |
| granite-4.1-3b | 3.40283648 | 6.3 | 131,072 | ibm-granite/granite-4.1-3b | no | https://arxiv.org/abs/2510.17848 | conversational |
| granite-4.2-3b | 3.6597376 | 6.8 | 131,072 | ibm-granite/granite-4.2-3b | no | https://arxiv.org/abs/2510.17848 | conversational |
| Phi-tiny-MoE-instruct | 3.755220288 | 7 | 4,096 | microsoft/Phi-tiny-MoE-instruct | no | https://arxiv.org/abs/2506.18349 | conversational + chat template |
| Phi-3-mini-4k-instruct | 3.821079552 | 7.1 | 4,096 | microsoft/Phi-3-mini-4k-instruct | no | https://arxiv.org/abs/2404.14219 | conversational |
| Phi-3.5-mini-instruct | 3.821079552 | 7.1 | 131,072 | microsoft/Phi-3.5-mini-instruct | no | https://arxiv.org/abs/2404.14219 | conversational |
| phi-4-mini-instruct | 3.83602176 | 7.1 | 131,072 | microsoft/Phi-4-mini-instruct | no | https://huggingface.co/papers/2503.01743 | conversational |
| Ministral-3-3B-Instruct-2512 | 3.849090048 | 7.2 | 262,144 | mistralai/Ministral-3-3B-Instruct-2512 | no | https://arxiv.org/abs/2601.08584 | conversational |
| Qwen1.5-4B-Chat | 3.95036928 | 7.4 | 32,768 | Qwen/Qwen1.5-4B-Chat | no | https://arxiv.org/abs/2309.16609 | conversational + chat template |
| NVIDIA-Nemotron-3-Nano-4B-BF16 | 3.973556832 | 7.4 | 262,144 | nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16 | no | https://arxiv.org/abs/2512.20848 | conversational + chat template + reasoning toggle + enable_thinking |
| Qwen3-4B | 4.022468096 | 7.5 | 40,960 | Qwen/Qwen3-4B | no | https://arxiv.org/abs/2505.09388 | conversational + chat template + enable_thinking |
| Qwen3-4B-Instruct-2507 | 4.022468096 | 7.5 | 262,144 | Qwen/Qwen3-4B-Instruct-2507 | no | https://arxiv.org/abs/2505.09388 | conversational |
| MiniCPM3-4B | 4.074005189 | 7.6 | 32,768 | openbmb/MiniCPM3-4B | no | https://arxiv.org/abs/2404.06395 | conversational |
| Hunyuan-4B-Instruct | 4.22175744 | 7.9 | 262,144 | tencent/Hunyuan-4B-Instruct | no | https://github.com/Tencent-Hunyuan/Hunyuan-0.5B | conversational |
| gemma-3-4b-it | 4.300079472 | 8 | 131,072 | google/gemma-3-4b-it | yes | https://blog.google/technology/developers/gemma-3/ | conversational |
| xgen-small-4B-instruct-r | 4.41264128 | 8.2 | 262,144 | Salesforce/xgen-small-4B-instruct-r | no | https://arxiv.org/abs/2505.06496 | conversational + chat template |
| Nemotron-H-4B-Instruct-128K | 4.48922304 | 8.4 | 131,072 | nvidia/Nemotron-H-4B-Instruct-128K | no | https://arxiv.org/abs/2504.11409 | conversational + chat template |
| Llama-3.1-Nemotron-Nano-4B-v1.1 | 4.512746496 | 8.4 | 131,072 | nvidia/Llama-3.1-Nemotron-Nano-4B-v1.1 | no | https://arxiv.org/abs/2505.00949 | conversational + chat template + reasoning toggle |
| Qwen3.5-4B | 4.659865088 | 8.7 | 262,144 | Qwen/Qwen3.5-4B | no | https://qwen.ai/blog?id=qwen3.5 | conversational |
| gemma-4-e2b-it | 5.123178051 | 9.5 | 131,072 | google/gemma-4-E2B-it | no | https://arxiv.org/abs/2607.02770 | prior roster + conversational chat template |
| gemma-3n-E2B-it | 5.439438272 | 10.1 | 32,768 | google/gemma-3n-E2B-it | yes | https://developers.googleblog.com/en/introducing-gemma-3n-developer-guide/ | prior roster + conversational chat template |
| Yi-1.5-6B-Chat | 6.06103552 | 11.3 | 4,096 | 01-ai/Yi-1.5-6B-Chat | no | https://arxiv.org/abs/2403.04652 | conversational + chat template |
| Yi-6B-Chat | 6.06103552 | 11.3 | 4,096 | 01-ai/Yi-6B-Chat | no | https://arxiv.org/abs/2311.16502 | conversational + chat template |
| granite-7b-instruct | 6.738481152 | 12.6 | 4,096 | ibm-granite/granite-7b-instruct | no | https://arxiv.org/abs/2403.01081 | conversational + chat template |
| OLMo-7B-0424-Instruct-hf | 6.888095744 | 12.8 | 2,048 | allenai/OLMo-7B-0424-Instruct-hf | no | https://arxiv.org/abs/2402.00838 | conversational + chat template |
| OLMo-7B-0424-SFT-hf | 6.888095744 | 12.8 | 2,048 | allenai/OLMo-7B-0424-SFT-hf | no | https://arxiv.org/abs/2402.00838 | conversational + chat template |
| OLMo-7B-0724-Instruct-hf | 6.888095744 | 12.8 | 4,096 | allenai/OLMo-7B-0724-Instruct-hf | no | https://arxiv.org/abs/2402.00838 | conversational + chat template |
| OLMo-7B-0724-SFT-hf | 6.888095744 | 12.8 | 2,048 | allenai/OLMo-7B-0724-SFT-hf | no | https://arxiv.org/abs/2402.00838 | conversational + chat template |
| OLMo-7B-Instruct-hf | 6.888095744 | 12.8 | 2,048 | allenai/OLMo-7B-Instruct-hf | no | https://arxiv.org/abs/2402.00838 | conversational + chat template |
| OLMo-7B-SFT-hf | 6.888095744 | 12.8 | 2,048 | allenai/OLMo-7B-SFT-hf | no | https://arxiv.org/abs/2402.00838 | conversational + chat template |
| xLAM-7b-fc-r | 6.910365696 | 12.9 | 4,096 | Salesforce/xLAM-7b-fc-r | no | https://arxiv.org/abs/2406.18518 | conversational + chat template |
| OLMoE-1B-7B-0125-Instruct | 6.919161856 | 12.9 | 4,096 | allenai/OLMoE-1B-7B-0125-Instruct | no | https://arxiv.org/abs/2409.02060 | conversational + chat template |
| OLMoE-1B-7B-0924-Instruct | 6.919161856 | 12.9 | 4,096 | allenai/OLMoE-1B-7B-0924-Instruct | no | https://arxiv.org/abs/2409.02060 | conversational + chat template |
| granite-4.0-h-tiny | 6.939037248 | 12.9 | 131,072 | ibm-granite/granite-4.0-h-tiny | no | https://arxiv.org/abs/2510.17848 | conversational + chat template |
| Mistral-7B-Instruct-v0.1 | 7.241732096 | 13.5 | 32,768 | mistralai/Mistral-7B-Instruct-v0.1 | no | https://arxiv.org/abs/2310.06825 | conversational + chat template |
| Mistral-7B-Instruct-v0.2 | 7.241732096 | 13.5 | 32,768 | mistralai/Mistral-7B-Instruct-v0.2 | no | https://arxiv.org/abs/2310.06825 | conversational + chat template |
| xLAM-7b-r | 7.241732096 | 13.5 | 32,768 | Salesforce/xLAM-7b-r | no | https://arxiv.org/abs/2406.18518 | conversational + chat template |
| mistral-7b-instruct-v0.3 | 7.248023552 | 13.5 | 32,768 | mistralai/Mistral-7B-Instruct-v0.3 | no | https://arxiv.org/abs/2310.06825 | prior roster + conversational chat template |
| CodeQwen1.5-7B-Chat | 7.250284544 | 13.5 | 65,536 | Qwen/CodeQwen1.5-7B-Chat | no | https://arxiv.org/abs/2309.16609 | conversational + chat template |
| Olmo-3-7B-Instruct | 7.298011136 | 13.6 | 65,536 | allenai/Olmo-3-7B-Instruct | no | https://arxiv.org/abs/2512.13961 | conversational + chat template |
| Olmo-3-7B-Instruct-SFT | 7.298011136 | 13.6 | 65,536 | allenai/Olmo-3-7B-Instruct-SFT | no | https://arxiv.org/abs/2512.13961 | conversational + chat template |
| OLMo-2-1124-7B-Instruct | 7.298617344 | 13.6 | 4,096 | allenai/OLMo-2-1124-7B-Instruct | no | https://arxiv.org/abs/2411.15124 | conversational + chat template |
| Falcon3-7B-Instruct | 7.455550464 | 13.9 | 32,768 | tiiuae/Falcon3-7B-Instruct | no | https://arxiv.org/abs/2412.09524 | conversational + chat template |
| Hunyuan-7B-Instruct | 7.50456832 | 14 | 262,144 | tencent/Hunyuan-7B-Instruct | no | https://arxiv.org/abs/2509.05209 | conversational + chat template + /no_think |
| Falcon-H1-7B-Instruct | 7.58565488 | 14.1 | 262,144 | tiiuae/Falcon-H1-7B-Instruct | no | https://arxiv.org/abs/2507.22448 | conversational + chat template |
| HARC-Qwen2.5-7B-Instruct | 7.615616512 | 14.2 | 32,768 | microsoft/HARC-Qwen2.5-7B-Instruct | no | https://arxiv.org/abs/2607.00572 | conversational + chat template |
| AceInstruct-7B | 7.615616512 | 14.2 | 131,072 | nvidia/AceInstruct-7B | no | https://arxiv.org/abs/2412.15084 | conversational + chat template |
| Qwen2-7B-Instruct | 7.615616512 | 14.2 | 32,768 | Qwen/Qwen2-7B-Instruct | no | https://arxiv.org/abs/2407.10671 | conversational + chat template |
| Qwen2.5-7B-Instruct | 7.615616512 | 14.2 | 32,768 | Qwen/Qwen2.5-7B-Instruct | no | https://qwenlm.github.io/blog/qwen2.5/ | conversational + chat template |
| Qwen2.5-Coder-7B-Instruct | 7.615616512 | 14.2 | 32,768 | Qwen/Qwen2.5-Coder-7B-Instruct | no | https://arxiv.org/abs/2409.12186 | conversational + chat template |
| Phi-mini-MoE-instruct | 7.647632704 | 14.2 | 4,096 | microsoft/Phi-mini-MoE-instruct | no | https://arxiv.org/abs/2506.18349 | conversational + chat template |
| Qwen1.5-7B-Chat | 7.721324544 | 14.4 | 32,768 | Qwen/Qwen1.5-7B-Chat | no | https://arxiv.org/abs/2309.16609 | conversational + chat template |
| internlm2-chat-7b | 7.737708544 | 14.4 | 32,768 | internlm/internlm2-chat-7b | no | https://arxiv.org/abs/2403.17297 | conversational + chat template |
