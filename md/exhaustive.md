# exhaustive.md - the exhaustive ledger

## the score frontier (t=128s)

for each score value, descending: the candidate that
reaches it the fastest (the smallest cumulative time -
the sum of its pass times, 128s PER LEVEL)

| score | candidate | total time (s) |
|---|---|---|
| 12 | Ministral-3-3B-Instruct-2512 Q4_K_S k=q5_0 v=q4_1 | 879.9 |
| 11 | Ministral-3-3B-Instruct-2512 Q5_K_S k=q5_0 v=f16 | 691.6 |
| 10 | Ministral-3-3B-Instruct-2512 Q4_K_M k=q4_1 v=q4_0 | 509.7 |
| 9 | gemma-4-e2b-it Q4_1 k=f16 v=q4_1 | 380.3 |
| 8 | gemma-4-e2b-it Q5_0 k=q4_1 v=q5_0 | 53.0 |
| 7 | gemma-4-e2b-it Q5_0 k=q5_1 v=f16 | 46.1 |
| 6 | gemma-4-e2b-it Q6_K k=q4_0 v=q4_0 | 82.2 |
| 5 | gemma-4-e2b-it F16 k=f16 v=q4_0 | 39.1 |
| 4 | Qwen2.5-0.5B-Instruct Q3_K_S k=q8_0 v=q5_1 | 4.6 |
| 3 | Qwen2.5-0.5B-Instruct Q3_K_M k=f16 v=f16 | 2.6 |
| 2 | Qwen2.5-0.5B-Instruct Q3_K_M k=f16 v=q4_1 | 1.9 |
| 1 | LFM2.5-230M Q4_1 k=q4_0 v=iq4_nl | 1.0 |
| 0 | SmolLM2-135M-Instruct Q3_K_S k=q4_1 v=q8_0 | 0.3 |

## the per-model best (t=128s)

per model (parameter size ascending): the highest score at
t=128s and the quant that achieved it; ties break by the
cumulative time (the sum of the pass times - 128s is PER
LEVEL, so a multi-level pass can total well over 128s)

| model | best score | quant | kv | total time (s) |
|---|---|---|---|---|
| Falcon-H1-Tiny-90M-Instruct | - | (not measured) | - | - |
| Falcon-H1-Tiny-90M-Instruct-Curriculum | - | (not measured) | - | - |
| Falcon-H1-Tiny-90M-Instruct-Curriculum-pre-DPO | - | (not measured) | - | - |
| Falcon-H1-Tiny-90M-Instruct-pre-DPO | - | (not measured) | - | - |
| Falcon-H1-Tiny-Tool-Calling-90M | - | (not measured) | - | - |
| Falcon-H1-Tiny-Multilingual-100M-Instruct | - | (not measured) | - | - |
| nanowhale-100m | - | (not measured) | - | - |
| SmolLM-135M-Instruct | -1 | Q2_K | k=f16 v=f16 | 0.0 |
| SmolLM2-135M-Instruct | 0 | Q3_K_S | k=q4_1 v=q8_0 | 0.3 |
| smollm2-135M-SFT-Only | - | (not measured) | - | - |
| LFM2.5-230M | 2 | Q5_0 | k=q5_0 v=q8_0 | 2.2 |
| gemma-3-270m-it | 0 | Q8_0 | k=f16 v=q8_0 | 0.3 |
| granite-4.0-h-350m | 1 | Q5_K_M | k=f16 v=q4_1 | 1.4 |
| granite-4.0-350m | 2 | Q6_K | k=f16 v=iq4_nl | 7.6 |
| LFM2-350M | - | (not measured) | - | - |
| LFM2.5-350M | 0 | Q4_1 | k=q4_1 v=q5_0 | 0.5 |
| SmolLM-360M-Instruct | 0 | Q4_0 | k=iq4_nl v=q5_0 | 1.8 |
| smollm-360M-instruct-add-basics | - | (not measured) | - | - |
| SmolLM2-360M-Instruct | 1 | Q4_1 | k=q5_0 v=f16 | 1.1 |
| MiniCPM4-0.5B | 0 | Q6_K | k=q4_0 v=q5_0 | 128.0 |
| Qwen2-0.5B-Instruct | - | (not measured) | - | - |
| Qwen2.5-0.5B-Instruct | 4 | Q3_K_S | k=q8_0 v=q5_1 | 4.6 |
| Qwen2.5-Coder-0.5B-Instruct | - | (not measured) | - | - |
| Falcon-H1-0.5B-Instruct | 2 | Q4_1 | k=q5_1 v=q4_0 | 27.5 |
| Hunyuan-0.5B-Instruct | 3 | Q5_K_M | k=q4_0 v=iq4_nl | 37.7 |
| Qwen1.5-0.5B-Chat | - | (not measured) | - | - |
| LFM2-700M | 0 | Q4_K_S | k=q5_0 v=q5_1 | 7.8 |
| Qwen3-0.6B | 2 | Q5_K_S | k=q8_0 v=iq4_nl | 3.2 |
| Qwen3.5-0.8B | 4 | Q4_1 | k=f16 v=q8_0 | 6.4 |
| gemma-3-1b-it | 2 | Q5_0 | k=q4_1 v=f16 | 4.7 |
| MiniCPM5-1B | 3 | Q4_1 | k=q8_0 v=q5_1 | 12.4 |
| MiniCPM5-1B-SFT | - | (not measured) | - | - |
| LFM2-1.2B | - | (not measured) | - | - |
| LFM2-1.2B-RAG | - | (not measured) | - | - |
| LFM2-1.2B-Tool | - | (not measured) | - | - |
| LFM2.5-1.2B-Instruct | 0 | Q3_K_M | k=q4_0 v=q8_0 | 6.1 |
| AMD-OLMo-1B-SFT-DPO | - | (not measured) | - | - |
| Llama-3.2-1B-Instruct | 2 | Q4_1 | k=f16 v=q5_1 | 4.2 |
| granite-3.0-1b-a400m-instruct | - | (not measured) | - | - |
| granite-3.1-1b-a400m-instruct | - | (not measured) | - | - |
| deepseek-coder-1.3b-instruct | - | (not measured) | - | - |
| xLAM-1b-fc-r | 1 | Q4_K_S | k=q8_0 v=q5_1 | 7.9 |
| MiniCPM-S-1B-sft | -1 | Q2_K | k=f16 v=f16 | 0.0 |
| MiniCPM-1B-sft | 3 | Q5_1 | k=q4_0 v=q5_1 | 10.8 |
| granite-4.0-h-1b | 5 | Q5_0 | k=q5_0 v=iq4_nl | 456.4 |
| Yi-Coder-1.5B-Chat | - | (not measured) | - | - |
| OLMo-2-0425-1B-Instruct | 1 | Q4_K_M | k=iq4_nl v=q5_0 | 2.8 |
| Qwen2-1.5B-Instruct | - | (not measured) | - | - |
| Qwen2.5-1.5B-Instruct | 3 | Q5_0 | k=f16 v=q4_0 | 43.8 |
| Qwen2.5-Coder-1.5B-Instruct | - | (not measured) | - | - |
| xLAM-2-1b-fc-r | 2 | Q5_1 | k=f16 v=f16 | 9.8 |
| Falcon-H1-1.5B-Instruct | 4 | Q3_K_S | k=f16 v=q8_0 | 114.4 |
| Falcon-H1-1.5B-Deep-Instruct | - | (not measured) | - | - |
| granite-4.0-1b | -1 | Q2_K | k=f16 v=f16 | 0.0 |
| stablelm-2-1_6b-chat | - | (not measured) | - | - |
| stablelm-2-zephyr-1_6b | - | (not measured) | - | - |
| Falcon3-1B-Instruct | 1 | Q4_1 | k=q5_0 v=q5_1 | 19.4 |
| SmolLM2-1.7B-magpie-ultra-v0.1-attribution | - | (not measured) | - | - |
| SmolLM2-1.7B-magpie-ultra-v0.1-attribution-lowest | - | (not measured) | - | - |
| SmolLM2-1.7B-magpie-ultra-v0.1-classification | - | (not measured) | - | - |
| SmolLM2-1.7B-magpie-ultra-v0.1-random | - | (not measured) | - | - |
| SmolLM2-1.7B-magpie-ultra-v1.0-attribution | - | (not measured) | - | - |
| SmolLM2-1.7B-magpie-ultra-v1.0-attribution-lowest | - | (not measured) | - | - |
| SmolLM2-1.7B-magpie-ultra-v1.0-classification | - | (not measured) | - | - |
| SmolLM2-1.7B-magpie-ultra-v1.0-random | - | (not measured) | - | - |
| SmolLM-1.7B-Instruct | 0 | Q5_K_M | k=q4_1 v=q5_1 | 7.2 |
| SmolLM2-1.7B-Instruct | 2 | Q4_K_S | k=q5_1 v=q4_0 | 29.0 |
| SmolLM2-1.7B-Instruct-16k | - | (not measured) | - | - |
| SmolLM2-1.7B-sft-only | - | (not measured) | - | - |
| qwen3-1.7b-gsm8k-sft | - | (not measured) | - | - |
| Qwen2.5-1.5B-Instruct-gkd | - | (not measured) | - | - |
| AceInstruct-1.5B | - | (not measured) | - | - |
| Hunyuan-1.8B-Instruct | 4 | Q5_K_S | k=q4_1 v=q4_0 | 87.3 |
| Qwen1.5-1.8B-Chat | 3 | Q5_K_M | k=q5_1 v=iq4_nl | 14.5 |
| Youtu-LLM-2B | - | (not measured) | - | - |
| Qwen3-1.7B | 5 | Q5_0 | k=f16 v=f16 | 120.4 |
| kanana-nano-2.1b-instruct | - | (not measured) | - | - |
| Qwen3.5-2B | 4 | Q3_K_S | k=q4_1 v=q4_1 | 149.1 |
| kanana-1.5-2.1b-instruct-2505 | - | (not measured) | - | - |
| gemma-2b-it | 4 | Q4_K_M | k=iq4_nl v=f16 | 16.8 |
| MiniCPM5-2B | 1 | Q4_K_M | k=iq4_nl v=q8_0 | 205.5 |
| MiniCPM5-2B-SFT | - | (not measured) | - | - |
| granite-3.1-2b-instruct | 6 | Q4_1 | k=iq4_nl v=f16 | 308.5 |
| granite-3.2-2b-instruct | 5 | Q4_K_S | k=q5_1 v=q8_0 | 135.5 |
| granite-3.3-2b-instruct | 4 | Q4_K_M | k=iq4_nl v=q4_1 | 35.4 |
| LFM2-2.6B | - | (not measured) | - | - |
| LFM2-2.6B-Exp | - | (not measured) | - | - |
| gemma-2-2b-it | 7 | F16 | k=q8_0 v=f16 | 360.1 |
| granite-3.0-2b-instruct | 6 | Q3_K_S | k=f16 v=q5_0 | 138.7 |
| LFM2.5-2.6B | 2 | Q4_K_M | k=f16 v=q8_0 | 41.8 |
| MiniCPM-2B-dpo-bf16-llama-format | - | (not measured) | - | - |
| MiniCPM-2B-sft | 3 | Q4_0 | k=q5_0 v=q4_1 | 29.1 |
| AI21-Jamba2-3B | 0 | Q4_1 | k=q5_0 v=q5_1 | 48.9 |
| SmolLM3-3B | 4 | Q5_1 | k=q8_0 v=q4_0 | 182.1 |
| Qwen2.5-3B-Instruct | 4 | Q5_K_M | k=q5_0 v=q4_1 | 221.7 |
| Qwen2.5-Coder-3B-Instruct | - | (not measured) | - | - |
| xLAM-2-3b-fc-r | 3 | Q5_K_S | k=q5_0 v=q4_1 | 33.9 |
| Falcon-H1-3B-Instruct | 8 | Q4_0 | k=q4_1 v=q8_0 | 563.8 |
| granite-4.0-h-micro | 4 | Q3_K_L | k=q5_0 v=f16 | 160.6 |
| Llama-3.2-3B-Instruct | 2 | Q4_1 | k=q4_0 v=q4_0 | 72.6 |
| Hermes-3-Llama-3.2-3B | - | (not measured) | - | - |
| Falcon3-3B-Instruct | - | (not measured) | - | - |
| granite-3.1-3b-a800m-instruct | - | (not measured) | - | - |
| granite-3.0-3b-a800m-instruct | - | (not measured) | - | - |
| granite-4.0-micro | 9 | Q4_1 | k=f16 v=q8_0 | 470.1 |
| granite-4.1-3b | 8 | Q5_K_S | k=q5_1 v=iq4_nl | 358.3 |
| granite-4.1-3b-llmon-preview | - | (not measured) | - | - |
| granite-4.2-3b | 1 | Q4_1 | k=q4_1 v=f16 | 10.3 |
| Phi-tiny-MoE-instruct | - | (not measured) | - | - |
| Phi-3-mini-4k-instruct | - | (not measured) | - | - |
| Phi-3.5-mini-instruct | - | (not measured) | - | - |
| phi-4-mini-instruct | - | (not measured) | - | - |
| Ministral-3-3B-Instruct-2512 | 12 | Q4_K_S | k=q5_0 v=q4_1 | 879.9 |
| Qwen1.5-4B-Chat | - | (not measured) | - | - |
| NVIDIA-Nemotron-3-Nano-4B-BF16 | - | (not measured) | - | - |
| SimpleSD-4B-instruct | - | (not measured) | - | - |
| Qwen3-4B | - | (not measured) | - | - |
| Qwen3-4B-Instruct-2507 | - | (not measured) | - | - |
| finetuned-reworded-Qwen3-4B-public | - | (not measured) | - | - |
| MiniCPM3-4B | - | (not measured) | - | - |
| Hunyuan-4B-Instruct | - | (not measured) | - | - |
| gemma-3-4b-it | - | (not measured) | - | - |
| xgen-small-4B-instruct-r | - | (not measured) | - | - |
| Nemotron-H-4B-Instruct-128K | - | (not measured) | - | - |
| Llama-3.1-Nemotron-Nano-4B-v1.1 | - | (not measured) | - | - |
| Qwen3.5-4B | - | (not measured) | - | - |
| gemma-4-e2b-it | 9 | Q4_1 | k=f16 v=q4_1 | 380.3 |
| gemma-3n-E2B-it | - | (not measured) | - | - |
| Yi-1.5-6B-Chat | - | (not measured) | - | - |
| Yi-6B-Chat | - | (not measured) | - | - |
| granite-7b-instruct | - | (not measured) | - | - |
| deepseek-coder-6.7b-instruct | - | (not measured) | - | - |
| OLMo-7B-0424-Instruct-hf | - | (not measured) | - | - |
| OLMo-7B-0424-SFT-hf | - | (not measured) | - | - |
| OLMo-7B-0724-Instruct-hf | - | (not measured) | - | - |
| OLMo-7B-0724-SFT-hf | - | (not measured) | - | - |
| OLMo-7B-Instruct-hf | - | (not measured) | - | - |
| OLMo-7B-SFT-hf | - | (not measured) | - | - |
| deepseek-coder-7b-instruct-v1.5 | - | (not measured) | - | - |
| xLAM-7b-fc-r | - | (not measured) | - | - |
| OLMoE-1B-7B-0125-DPO | - | (not measured) | - | - |
| OLMoE-1B-7B-0125-Instruct | - | (not measured) | - | - |
| OLMoE-1B-7B-0924-Instruct | - | (not measured) | - | - |
| OLMoE-1B-7B-0924-SFT | - | (not measured) | - | - |
| granite-4.0-h-tiny | - | (not measured) | - | - |
| mistral-7b-anthropic | - | (not measured) | - | - |
| mistral-7b-grok | - | (not measured) | - | - |
| zephyr-7b-alpha | - | (not measured) | - | - |
| zephyr-7b-beta | - | (not measured) | - | - |
| neural-chat-7b-v3-1 | - | (not measured) | - | - |
| neural-chat-7b-v3-3 | - | (not measured) | - | - |
| Mistral-7B-Instruct-v0.1 | - | (not measured) | - | - |
| Mistral-7B-Instruct-v0.2 | - | (not measured) | - | - |
| xLAM-7b-r | - | (not measured) | - | - |
| Infinity-Instruct-3M-0613-Mistral-7B | - | (not measured) | - | - |
| Infinity-Instruct-3M-0625-Mistral-7B | - | (not measured) | - | - |
| Infinity-Instruct-7M-Gen-mistral-7B | - | (not measured) | - | - |
| Nous-Hermes-2-Mistral-7B-DPO | - | (not measured) | - | - |
| openchat-3.5-0106 | - | (not measured) | - | - |
| openchat-3.5-1210 | - | (not measured) | - | - |
| Hermes-2-Pro-Mistral-7B | - | (not measured) | - | - |
| mistral-7b-instruct-v0.3 | -1 | Q2_K | k=f16 v=f16 | 0.0 |
| CodeQwen1.5-7B-Chat | - | (not measured) | - | - |
| Olmo-3-7B-Instruct | - | (not measured) | - | - |
| Olmo-3-7B-Instruct-DPO | - | (not measured) | - | - |
| Olmo-3-7B-Instruct-SFT | - | (not measured) | - | - |
| OLMo-2-1124-7B-Instruct | -1 | Q2_K | k=f16 v=f16 | 0.0 |
| OLMo-2-1124-7B-Instruct-preview | - | (not measured) | - | - |
| Falcon3-7B-Instruct | -1 | Q2_K | k=f16 v=f16 | 0.0 |
| Hunyuan-7B-Instruct | - | (not measured) | - | - |
| Falcon-H1-7B-Instruct | - | (not measured) | - | - |
| Infinity-Instruct-3M-0625-Qwen2-7B | - | (not measured) | - | - |
| ELYZA-Shortcut-1.0-Qwen-7B | - | (not measured) | - | - |
| HARC-Qwen2.5-7B-Instruct | - | (not measured) | - | - |
| AceInstruct-7B | - | (not measured) | - | - |
| Qwen2-7B-Instruct | - | (not measured) | - | - |
| Qwen2.5-7B-Instruct | -1 | Q2_K | k=f16 v=f16 | 0.0 |
| Qwen2.5-Coder-7B-Instruct | - | (not measured) | - | - |
| Phi-mini-MoE-instruct | - | (not measured) | - | - |
| Qwen1.5-7B-Chat | - | (not measured) | - | - |
| internlm2-chat-7b | - | (not measured) | - | - |
| internlm2-chat-7b-sft | - | (not measured) | - | - |
| internlm2_5-7b-chat | - | (not measured) | - | - |
| internlm2_5-7b-chat-1m | - | (not measured) | - | - |
| llama-3.1-tulu-2-8b | - | (not measured) | - | - |
| llama-3.1-tulu-2-dpo-8b | - | (not measured) | - | - |
| Llama-3.1-8B-Instruct | - | (not measured) | - | - |
| HARC-Llama-3.1-8B-Instruct | - | (not measured) | - | - |
| DeepHermes-3-Llama-3-8B-Preview | - | (not measured) | - | - |
| Hermes-2-Theta-Llama-3-8B | - | (not measured) | - | - |
| Hermes-3-Llama-3.1-8B | - | (not measured) | - | - |
| Llama-3.1-Nemotron-Nano-8B-v1 | - | (not measured) | - | - |
| openchat-3.6-8b-20240522 | - | (not measured) | - | - |
| llama-3-youko-8b-instruct | - | (not measured) | - | - |
| LLaMA-3-8B-SFR-Iterative-DPO-Concise-R | - | (not measured) | - | - |
| LLaMA-3-8B-SFR-Iterative-DPO-R | - | (not measured) | - | - |
| LLaMA-3-8B-SFR-SFT-R | - | (not measured) | - | - |
| Llama-xLAM-2-8b-fc-r | - | (not measured) | - | - |
| Llama3-ChatQA-1.5-8B | - | (not measured) | - | - |
| kanana-1.5-8b-instruct-2505 | - | (not measured) | - | - |
| Llama-3.1-Tulu-3-8B | - | (not measured) | - | - |
| Llama-3.1-Tulu-3-8B-DPO | - | (not measured) | - | - |
| Llama-3.1-Tulu-3-8B-SFT | - | (not measured) | - | - |
| Llama-3.1-Tulu-3-8B-SFT-no-persona-data | - | (not measured) | - | - |
| Llama-3.1-Tulu-3-8B-SFT-no-wildchat-data | - | (not measured) | - | - |
| Llama-3.1-Tulu-3.1-8B | - | (not measured) | - | - |
| Hermes-2-Pro-Llama-3-8B | - | (not measured) | - | - |
| granite-8b-code-instruct-128k | - | (not measured) | - | - |
| granite-8b-code-instruct-4k | - | (not measured) | - | - |
| granite-3.0-8b-instruct | - | (not measured) | - | - |
| granite-3.1-8b-instruct | - | (not measured) | - | - |
| MiniCPM4-8B | - | (not measured) | - | - |
| MiniCPM4.1-8B | - | (not measured) | - | - |
| CAT-Thinking-8B | - | (not measured) | - | - |
| Qwen3-8B | - | (not measured) | - | - |
| LFM2-8B-A1B | - | (not measured) | - | - |
| Mistral-NeMo-Minitron-8B-Instruct | - | (not measured) | - | - |
| zephyr-7b-gemma-sft-v0.1 | - | (not measured) | - | - |
| zephyr-7b-gemma-v0.1 | - | (not measured) | - | - |
| openchat-3.5-0106-gemma | - | (not measured) | - | - |
| granite-4.1-8b | - | (not measured) | - | - |
| granite-4.1-8b-llmon-preview | - | (not measured) | - | - |
| Yi-1.5-9B-Chat | - | (not measured) | - | - |
| Yi-1.5-9B-Chat-16K | - | (not measured) | - | - |
| Yi-Coder-9B-Chat | - | (not measured) | - | - |
| Infinity-Instruct-3M-0625-Yi-1.5-9B | - | (not measured) | - | - |
| NVIDIA-Nemotron-Nano-9B-v2 | - | (not measured) | - | - |
| glm-4-9b-chat-hf | - | (not measured) | - | - |
| Falcon3-10B-Instruct | - | (not measured) | - | - |
| SOLAR-10.7B-Instruct-v1.0 | - | (not measured) | - | - |
| stablelm-2-12b-chat | - | (not measured) | - | - |
| Mistral-Nemo-Instruct-2407 | - | (not measured) | - | - |
| NVIDIA-Nemotron-Nano-12B-v2 | - | (not measured) | - | - |
| tulu-2-dpo-13b | - | (not measured) | - | - |
| tulu-v2.5-dpo-13b-argilla-orca-pairs | - | (not measured) | - | - |
| tulu-v2.5-dpo-13b-hh-rlhf | - | (not measured) | - | - |
| tulu-v2.5-dpo-13b-hh-rlhf-60k | - | (not measured) | - | - |
| tulu-v2.5-dpo-13b-stackexchange-60k | - | (not measured) | - | - |
| tulu-v2.5-dpo-13b-uf-mean | - | (not measured) | - | - |
| tulu-v2.5-ppo-13b-hh-rlhf-60k | - | (not measured) | - | - |
| tulu-v2.5-ppo-13b-stackexchange-60k | - | (not measured) | - | - |
| tulu-v2.5-ppo-13b-uf-mean | - | (not measured) | - | - |
| OLMo-2-1124-13B-DPO | - | (not measured) | - | - |
| OLMo-2-1124-13B-Instruct | - | (not measured) | - | - |
| OLMo-2-1124-13B-Instruct-preview | - | (not measured) | - | - |
| Phi-3-medium-128k-instruct | - | (not measured) | - | - |
| Phi-3-medium-4k-instruct | - | (not measured) | - | - |
| Qwen1.5-14B-Chat | - | (not measured) | - | - |
| Qwen1.5-MoE-A2.7B-Chat | - | (not measured) | - | - |
| phi-4 | - | (not measured) | - | - |
| JanusCoder-14B | - | (not measured) | - | - |
| Qwen3-14B | - | (not measured) | - | - |
| Qwen2.5-14B-Instruct | - | (not measured) | - | - |
| Qwen2.5-Coder-14B-Instruct | - | (not measured) | - | - |
| kanana-1.5-15.7b-a3b-instruct | - | (not measured) | - | - |
| starcoder2-15b-instruct-v0.1 | - | (not measured) | - | - |
