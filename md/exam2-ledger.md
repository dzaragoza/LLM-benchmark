# exam2-ledger.md - the exam2 ledger

## the score frontier (t=128s)

for each score value, descending: the candidate that
reaches that level fastest (the cumulative time through
that level - the sum of pass times up to it; 128s PER LEVEL)

| score | candidate | cumulative time (s) |
|---|---|---|
| 6 | Qwen3.5-4B Q4_0 k=q4_0 v=q4_0 | 425.0 |
| 5 | Qwen3.5-4B Q4_0 k=q4_0 v=q4_0 | 348.6 |
| 4 | Qwen3.5-4B Q4_0 k=q4_0 v=q4_0 | 249.1 |
| 3 | Qwen3.5-4B Q4_0 k=q4_0 v=q4_0 | 196.9 |
| 2 | Qwen3-4B-Instruct-2507 Q4_0 k=q4_0 v=q4_0 | 92.5 |
| 1 | xLAM-1b-fc-r Q4_0 k=q4_0 v=q4_0 | 3.7 |
| 0 | OLMo-2-0425-1B-Instruct Q4_0 k=q4_0 v=q4_0 | 1.4 |

## the per-model best (t=128s)

per model (parameter size ascending): the highest score at
t=128s and the quant that achieved it; ties break by the
cumulative time (the sum of the pass times - 128s is PER
LEVEL, so a multi-level pass can total well over 128s)

| model | best score | quant | kv | total time (s) |
|---|---|---|---|---|
| Falcon-H1-Tiny-90M-Instruct | -1 | Q4_0 | k=q4_0 v=q4_0 | 0.0 |
| Falcon-H1-Tiny-Multilingual-100M-Instruct | -1 | Q4_0 | k=q4_0 v=q4_0 | 0.0 |
| SmolLM-135M-Instruct | -1 | Q4_0 | k=q4_0 v=q4_0 | 0.0 |
| SmolLM2-135M-Instruct | -1 | Q4_0 | k=q4_0 v=q4_0 | 0.0 |
| LFM2.5-230M | -1 | Q4_0 | k=q4_0 v=q4_0 | 0.0 |
| gemma-3-270m-it | -1 | Q4_0 | k=q4_0 v=q4_0 | 0.0 |
| granite-4.0-h-350m | -1 | Q4_0 | k=q4_0 v=q4_0 | 0.0 |
| granite-4.0-350m | -1 | Q4_0 | k=q4_0 v=q4_0 | 0.0 |
| LFM2.5-350M | -1 | Q4_0 | k=q4_0 v=q4_0 | 0.0 |
| SmolLM-360M-Instruct | -1 | Q4_0 | k=q4_0 v=q4_0 | 0.0 |
| smollm-360M-instruct-add-basics | -1 | Q4_0 | k=q4_0 v=q4_0 | 0.0 |
| SmolLM2-360M-Instruct | -1 | Q4_0 | k=q4_0 v=q4_0 | 0.0 |
| MiniCPM4-0.5B | -1 | Q4_0 | k=q4_0 v=q4_0 | 0.0 |
| Qwen2-0.5B-Instruct | -1 | Q4_0 | k=q4_0 v=q4_0 | 0.0 |
| Qwen2.5-0.5B-Instruct | -1 | Q4_0 | k=q4_0 v=q4_0 | 0.0 |
| Qwen2.5-Coder-0.5B-Instruct | -1 | Q4_0 | k=q4_0 v=q4_0 | 0.0 |
| Falcon-H1-0.5B-Instruct | -1 | Q4_0 | k=q4_0 v=q4_0 | 0.0 |
| Hunyuan-0.5B-Instruct | -1 | Q4_0 | k=q4_0 v=q4_0 | 0.0 |
| Qwen1.5-0.5B-Chat | -1 | Q4_0 | k=q4_0 v=q4_0 | 0.0 |
| LFM2-700M | -1 | Q4_0 | k=q4_0 v=q4_0 | 0.0 |
| Qwen3-0.6B | -1 | Q4_0 | k=q4_0 v=q4_0 | 0.0 |
| Qwen3.5-0.8B | -1 | Q4_0 | k=q4_0 v=q4_0 | 0.0 |
| gemma-3-1b-it | -1 | Q4_0 | k=q4_0 v=q4_0 | 0.0 |
| MiniCPM5-1B | -1 | Q4_0 | k=q4_0 v=q4_0 | 0.0 |
| MiniCPM5-1B-SFT | -1 | Q4_0 | k=q4_0 v=q4_0 | 0.0 |
| LFM2.5-1.2B-Instruct | -1 | Q4_0 | k=q4_0 v=q4_0 | 0.0 |
| Llama-3.2-1B-Instruct | -1 | Q4_0 | k=q4_0 v=q4_0 | 0.0 |
| granite-3.0-1b-a400m-instruct | -1 | Q4_0 | k=q4_0 v=q4_0 | 0.0 |
| granite-3.1-1b-a400m-instruct | -1 | Q4_0 | k=q4_0 v=q4_0 | 0.0 |
| xLAM-1b-fc-r | 1 | Q4_0 | k=q4_0 v=q4_0 | 3.7 |
| MiniCPM-S-1B-sft | -1 | Q4_0 | k=q4_0 v=q4_0 | 0.0 |
| MiniCPM-1B-sft | -1 | Q4_0 | k=q4_0 v=q4_0 | 0.0 |
| granite-4.0-h-1b | -1 | Q4_0 | k=q4_0 v=q4_0 | 0.0 |
| Yi-Coder-1.5B-Chat | -1 | Q4_0 | k=q4_0 v=q4_0 | 0.0 |
| OLMo-2-0425-1B-Instruct | 0 | Q4_0 | k=q4_0 v=q4_0 | 1.4 |
| Qwen2-1.5B-Instruct | -1 | Q4_0 | k=q4_0 v=q4_0 | 0.0 |
| Qwen2.5-1.5B-Instruct | -1 | Q4_0 | k=q4_0 v=q4_0 | 0.0 |
| Qwen2.5-Coder-1.5B-Instruct | -1 | Q4_0 | k=q4_0 v=q4_0 | 0.0 |
| xLAM-2-1b-fc-r | -1 | Q4_0 | k=q4_0 v=q4_0 | 0.0 |
| Falcon-H1-1.5B-Instruct | -1 | Q4_0 | k=q4_0 v=q4_0 | 0.0 |
| Falcon-H1-1.5B-Deep-Instruct | -1 | Q4_0 | k=q4_0 v=q4_0 | 0.0 |
| granite-4.0-1b | -1 | Q4_0 | k=q4_0 v=q4_0 | 0.0 |
| stablelm-2-1_6b-chat | -1 | Q4_0 | k=q4_0 v=q4_0 | 0.0 |
| stablelm-2-zephyr-1_6b | -1 | Q4_0 | k=q4_0 v=q4_0 | 0.0 |
| Falcon3-1B-Instruct | -1 | Q4_0 | k=q4_0 v=q4_0 | 0.0 |
| SmolLM-1.7B-Instruct | -1 | Q4_0 | k=q4_0 v=q4_0 | 0.0 |
| SmolLM2-1.7B-Instruct | -1 | Q4_0 | k=q4_0 v=q4_0 | 0.0 |
| SmolLM2-1.7B-Instruct-16k | -1 | Q4_0 | k=q4_0 v=q4_0 | 0.0 |
| qwen3-1.7b-gsm8k-sft | -1 | Q4_0 | k=q4_0 v=q4_0 | 0.0 |
| AceInstruct-1.5B | -1 | Q4_0 | k=q4_0 v=q4_0 | 0.0 |
| Hunyuan-1.8B-Instruct | -1 | Q4_0 | k=q4_0 v=q4_0 | 0.0 |
| Qwen1.5-1.8B-Chat | -1 | Q4_0 | k=q4_0 v=q4_0 | 0.0 |
| Qwen3-1.7B | -1 | Q4_0 | k=q4_0 v=q4_0 | 0.0 |
| Qwen3.5-2B | 0 | Q4_0 | k=q4_0 v=q4_0 | 2.9 |
| gemma-2b-it | -1 | Q4_0 | k=q4_0 v=q4_0 | 0.0 |
| MiniCPM5-2B | 0 | Q4_0 | k=q4_0 v=q4_0 | 7.1 |
| MiniCPM5-2B-SFT | 0 | Q4_0 | k=q4_0 v=q4_0 | 6.1 |
| granite-3.1-2b-instruct | 1 | Q4_0 | k=q4_0 v=q4_0 | 10.9 |
| granite-3.2-2b-instruct | 0 | Q4_0 | k=q4_0 v=q4_0 | 3.6 |
| granite-3.3-2b-instruct | -1 | Q4_0 | k=q4_0 v=q4_0 | 0.0 |
| gemma-2-2b-it | -1 | Q4_0 | k=q4_0 v=q4_0 | 0.0 |
| granite-3.0-2b-instruct | -1 | Q4_0 | k=q4_0 v=q4_0 | 0.0 |
| LFM2.5-2.6B | -1 | Q4_0 | k=q4_0 v=q4_0 | 0.0 |
| MiniCPM-2B-sft | -1 | Q4_0 | k=q4_0 v=q4_0 | 0.0 |
| AI21-Jamba2-3B | -1 | Q4_0 | k=q4_0 v=q4_0 | 0.0 |
| SmolLM3-3B | -1 | Q4_0 | k=q4_0 v=q4_0 | 0.0 |
| Qwen2.5-3B-Instruct | -1 | Q4_0 | k=q4_0 v=q4_0 | 0.0 |
| Qwen2.5-Coder-3B-Instruct | -1 | Q4_0 | k=q4_0 v=q4_0 | 0.0 |
| xLAM-2-3b-fc-r | -1 | Q4_0 | k=q4_0 v=q4_0 | 0.0 |
| Falcon-H1-3B-Instruct | -1 | Q4_0 | k=q4_0 v=q4_0 | 0.0 |
| granite-4.0-h-micro | -1 | Q4_0 | k=q4_0 v=q4_0 | 0.0 |
| Llama-3.2-3B-Instruct | -1 | Q4_0 | k=q4_0 v=q4_0 | 0.0 |
| Falcon3-3B-Instruct | -1 | Q4_0 | k=q4_0 v=q4_0 | 0.0 |
| granite-3.1-3b-a800m-instruct | -1 | Q4_0 | k=q4_0 v=q4_0 | 0.0 |
| granite-3.0-3b-a800m-instruct | -1 | Q4_0 | k=q4_0 v=q4_0 | 0.0 |
| granite-4.0-micro | -1 | Q4_0 | k=q4_0 v=q4_0 | 0.0 |
| granite-4.1-3b | 0 | Q4_0 | k=q4_0 v=q4_0 | 9.4 |
| granite-4.2-3b | 0 | Q4_0 | k=q4_0 v=q4_0 | 4.3 |
| Phi-tiny-MoE-instruct | -1 | Q4_0 | k=q4_0 v=q4_0 | 0.0 |
| Phi-3-mini-4k-instruct | -1 | Q4_0 | k=q4_0 v=q4_0 | 0.0 |
| Phi-3.5-mini-instruct | -1 | Q4_0 | k=q4_0 v=q4_0 | 0.0 |
| phi-4-mini-instruct | -1 | Q4_0 | k=q4_0 v=q4_0 | 0.0 |
| Ministral-3-3B-Instruct-2512 | -1 | Q4_0 | k=q4_0 v=q4_0 | 0.0 |
| Qwen1.5-4B-Chat | 0 | Q4_0 | k=q4_0 v=q4_0 | 4.2 |
| NVIDIA-Nemotron-3-Nano-4B-BF16 | -1 | Q4_0 | k=q4_0 v=q4_0 | 0.0 |
| Qwen3-4B | 0 | Q4_0 | k=q4_0 v=q4_0 | 8.0 |
| Qwen3-4B-Instruct-2507 | 2 | Q4_0 | k=q4_0 v=q4_0 | 92.5 |
| MiniCPM3-4B | 1 | Q4_0 | k=q4_0 v=q4_0 | 11.5 |
| Hunyuan-4B-Instruct | -1 | Q4_0 | k=q4_0 v=q4_0 | 0.0 |
| gemma-3-4b-it | -1 | Q4_0 | k=q4_0 v=q4_0 | 0.0 |
| xgen-small-4B-instruct-r | -1 | Q4_0 | k=q4_0 v=q4_0 | 0.0 |
| Nemotron-H-4B-Instruct-128K | -1 | Q4_0 | k=q4_0 v=q4_0 | 0.0 |
| Llama-3.1-Nemotron-Nano-4B-v1.1 | -1 | Q4_0 | k=q4_0 v=q4_0 | 0.0 |
| Qwen3.5-4B | 6 | Q4_0 | k=q4_0 v=q4_0 | 425.0 |
| gemma-4-e2b-it | -1 | Q4_0 | k=q4_0 v=q4_0 | 0.0 |
| gemma-3n-E2B-it | -1 | Q4_0 | k=q4_0 v=q4_0 | 0.0 |
| Yi-1.5-6B-Chat | -1 | Q4_0 | k=q4_0 v=q4_0 | 0.0 |
| Yi-6B-Chat | -1 | Q4_0 | k=q4_0 v=q4_0 | 0.0 |
| granite-7b-instruct | -1 | Q4_0 | k=q4_0 v=q4_0 | 0.0 |
| OLMo-7B-0424-Instruct-hf | -1 | Q4_0 | k=q4_0 v=q4_0 | 0.0 |
| OLMo-7B-0424-SFT-hf | 0 | Q4_0 | k=q4_0 v=q4_0 | 8.4 |
| OLMo-7B-0724-Instruct-hf | -1 | Q4_0 | k=q4_0 v=q4_0 | 0.0 |
| OLMo-7B-0724-SFT-hf | -1 | Q4_0 | k=q4_0 v=q4_0 | 0.0 |
| OLMo-7B-Instruct-hf | -1 | Q4_0 | k=q4_0 v=q4_0 | 0.0 |
| OLMo-7B-SFT-hf | -1 | Q4_0 | k=q4_0 v=q4_0 | 0.0 |
| xLAM-7b-fc-r | 0 | Q4_0 | k=q4_0 v=q4_0 | 8.3 |
| OLMoE-1B-7B-0125-Instruct | -1 | Q4_0 | k=q4_0 v=q4_0 | 0.0 |
| OLMoE-1B-7B-0924-Instruct | -1 | Q4_0 | k=q4_0 v=q4_0 | 0.0 |
| granite-4.0-h-tiny | -1 | Q4_0 | k=q4_0 v=q4_0 | 0.0 |
| Mistral-7B-Instruct-v0.1 | -1 | Q4_0 | k=q4_0 v=q4_0 | 0.0 |
| Mistral-7B-Instruct-v0.2 | -1 | Q4_0 | k=q4_0 v=q4_0 | 0.0 |
| xLAM-7b-r | -1 | Q4_0 | k=q4_0 v=q4_0 | 0.0 |
| mistral-7b-instruct-v0.3 | -1 | Q4_0 | k=q4_0 v=q4_0 | 0.0 |
| CodeQwen1.5-7B-Chat | 0 | Q4_0 | k=q4_0 v=q4_0 | 18.7 |
| Olmo-3-7B-Instruct | -1 | Q4_0 | k=q4_0 v=q4_0 | 0.0 |
| Olmo-3-7B-Instruct-SFT | -1 | Q4_0 | k=q4_0 v=q4_0 | 0.0 |
| OLMo-2-1124-7B-Instruct | -1 | Q4_0 | k=q4_0 v=q4_0 | 0.0 |
| Falcon3-7B-Instruct | 0 | Q4_0 | k=q4_0 v=q4_0 | 12.3 |
| Hunyuan-7B-Instruct | -1 | Q4_0 | k=q4_0 v=q4_0 | 0.0 |
| Falcon-H1-7B-Instruct | -1 | Q4_0 | k=q4_0 v=q4_0 | 0.0 |
| HARC-Qwen2.5-7B-Instruct | -1 | Q4_0 | k=q4_0 v=q4_0 | 0.0 |
| AceInstruct-7B | -1 | Q4_0 | k=q4_0 v=q4_0 | 0.0 |
| Qwen2-7B-Instruct | -1 | Q4_0 | k=q4_0 v=q4_0 | 0.0 |
| Qwen2.5-7B-Instruct | -1 | Q4_0 | k=q4_0 v=q4_0 | 0.0 |
| Qwen2.5-Coder-7B-Instruct | -1 | Q4_0 | k=q4_0 v=q4_0 | 0.0 |
| Phi-mini-MoE-instruct | -1 | Q4_0 | k=q4_0 v=q4_0 | 0.0 |
| Qwen1.5-7B-Chat | 1 | Q4_0 | k=q4_0 v=q4_0 | 14.6 |
| internlm2-chat-7b | -1 | Q4_0 | k=q4_0 v=q4_0 | 0.0 |
