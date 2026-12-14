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
| 9 | Ministral-3-3B-Instruct-2512 Q4_0 k=q8_0 v=q8_0 | 457.6 |
| 8 | granite-4.1-3b Q5_K_S k=q5_1 v=iq4_nl | 358.3 |
| 7 | granite-4.1-3b Q5_0 k=q5_1 v=q4_0 | 290.0 |
| 6 | granite-3.0-2b-instruct Q3_K_S k=f16 v=q5_0 | 138.7 |
| 5 | gemma-2-2b-it Q4_0 k=iq4_nl v=q5_0 | 95.4 |
| 4 | Qwen2.5-0.5B-Instruct Q3_K_S k=q8_0 v=q5_1 | 4.6 |
| 3 | Qwen2.5-0.5B-Instruct Q3_K_M k=f16 v=f16 | 2.6 |
| 2 | Qwen2.5-0.5B-Instruct Q3_K_M k=f16 v=q4_1 | 1.9 |
| 1 | SmolLM2-360M-Instruct Q4_1 k=q5_0 v=f16 | 1.1 |
| 0 | granite-4.0-h-350m Q5_K_S k=f16 v=q4_0 | 0.6 |

## the per-level timers

flat: every exam level gets the full 128s (no adaptive scaling)

| level | timer (s) |
|---|---|
| 0 | 128.0 |
| 1 | 128.0 |
| 2 | 128.0 |
| 3 | 128.0 |
| 4 | 128.0 |
| 5 | 128.0 |
| 6 | 128.0 |
| 7 | 128.0 |
| 8 | 128.0 |
| 9 | 128.0 |
| 10 | 128.0 |
| 11 | 128.0 |
| 12 | 128.0 |
| 13 | 128.0 |

## the per-model best (t=128s)

per model (parameter size ascending): the highest score at
t=128s and the quant that achieved it; ties break by the
cumulative time (the sum of the pass times - 128s is PER
LEVEL, so a multi-level pass can total well over 128s)

| model | best score | quant | kv | total time (s) |
|---|---|---|---|---|
| granite-4.0-h-350m | 1 | Q5_K_M | k=f16 v=q4_1 | 1.4 |
| granite-4.0-350m | 2 | Q6_K | k=f16 v=iq4_nl | 7.6 |
| SmolLM2-360M-Instruct | 1 | Q4_1 | k=q5_0 v=f16 | 1.1 |
| MiniCPM4-0.5B | 0 | Q6_K | k=q4_0 v=q5_0 | 128.0 |
| Qwen2.5-0.5B-Instruct | 4 | Q3_K_S | k=q8_0 v=q5_1 | 4.6 |
| Qwen3-0.6B | 2 | Q5_K_S | k=q8_0 v=iq4_nl | 3.2 |
| Qwen3.5-0.8B | 4 | Q4_1 | k=f16 v=q8_0 | 6.4 |
| gemma-3-1b-it | 2 | Q5_0 | k=q4_1 v=f16 | 4.7 |
| MiniCPM5-1B | -1 | Q2_K | k=f16 v=f16 | 0.0 |
| Llama-3.2-1B-Instruct | 2 | Q4_1 | k=f16 v=q5_1 | 4.2 |
| MiniCPM-1B-sft | 3 | Q5_1 | k=q4_0 v=q5_1 | 10.8 |
| phi-1 | 0 | Q8_0 | k=q8_0 v=f16 | 32.6 |
| granite-4.0-h-1b | 5 | Q5_0 | k=q5_0 v=iq4_nl | 456.4 |
| Qwen2.5-1.5B-Instruct | 3 | Q5_0 | k=f16 v=q4_0 | 43.8 |
| granite-4.0-1b | -1 | Q2_K | k=f16 v=f16 | 0.0 |
| SmolLM2-1.7B-Instruct | 2 | Q4_K_S | k=q5_1 v=q4_0 | 29.0 |
| Qwen3-1.7B | 5 | Q5_0 | k=f16 v=f16 | 120.4 |
| Qwen3.5-2B | 4 | Q3_K_S | k=q4_1 v=q4_1 | 149.1 |
| Qwen3-2B | 3 | Q3_K_M | k=q4_1 v=q4_1 | 136.3 |
| MiniCPM5-2B | 1 | Q4_K_M | k=iq4_nl v=q8_0 | 205.5 |
| granite-3.1-2b-instruct | 6 | Q4_1 | k=iq4_nl v=f16 | 308.5 |
| granite-3.2-2b-instruct | 5 | Q4_K_S | k=q5_1 v=q8_0 | 135.5 |
| granite-3.3-2b-instruct | 4 | Q4_K_M | k=iq4_nl v=q4_1 | 35.4 |
| gemma-2-2b-it | 7 | F16 | k=q8_0 v=f16 | 360.1 |
| granite-3.0-2b-instruct | 6 | Q3_K_S | k=f16 v=q5_0 | 138.7 |
| MiniCPM-2B-sft | 3 | Q4_0 | k=q5_0 v=q4_1 | 29.1 |
| phi-2 | -1 | Q2_K | k=f16 v=f16 | 0.0 |
| RWKV7-World-2.9B | 2 | Q4_0 | k=q4_0 v=q5_1 | 40.5 |
| AI21-Jamba2-3B | 0 | Q4_1 | k=q5_0 v=q5_1 | 49.2 |
| SmolLM3-3B | 4 | Q5_1 | k=q8_0 v=q4_0 | 182.1 |
| Qwen2.5-3B-Instruct | 4 | Q5_K_M | k=q5_0 v=q4_1 | 221.7 |
| granite-4.0-h-micro | 4 | Q3_K_L | k=q5_0 v=f16 | 160.6 |
| AI21-Jamba-Reasoning-3B | -1 | Q2_K | k=f16 v=f16 | 0.0 |
| Llama-3.2-3B-Instruct | 2 | Q4_1 | k=q4_0 v=q4_0 | 72.6 |
| granite-4.0-micro | 9 | Q4_1 | k=f16 v=q8_0 | 470.1 |
| granite-4.1-3b | 8 | Q5_K_S | k=q5_1 v=iq4_nl | 358.3 |
| granite-4.2-3b | 1 | Q4_1 | k=q4_1 v=f16 | 10.3 |
| Phi-3-mini-128k-instruct | -1 | Q2_K | k=f16 v=f16 | 0.0 |
| Phi-3-mini-4k-instruct | -1 | Q2_K | k=f16 v=f16 | 0.0 |
| Phi-3.5-mini-instruct | -1 | Q2_K | k=f16 v=f16 | 0.0 |
| phi-4-mini-instruct | -1 | Q2_K | k=f16 v=f16 | 0.0 |
| Ministral-3-3B-Instruct-2512 | 12 | Q4_K_S | k=q5_0 v=q4_1 | 879.9 |
| Qwen3-4B-Instruct-2507 | -1 | Q2_K | k=f16 v=f16 | 0.0 |
| MiniCPM3-4B | -1 | Q2_K | k=f16 v=f16 | 0.0 |
| gemma-3-4b-it | -1 | Q2_K | k=f16 v=f16 | 0.0 |
| Qwen3.5-4B | -1 | Q2_K | k=f16 v=f16 | 0.0 |
| gemma-4-e2b-it | 4 | Q3_K_S | k=q8_0 v=q5_0 | 147.6 |
| Yi-1.5-6B-Chat | - | (not measured) | - | - |
| mistral-7b-instruct-v0.3 | - | (not measured) | - | - |
| OLMo-2-1124-7B-Instruct | - | (not measured) | - | - |
| Falcon3-7B-Instruct | - | (not measured) | - | - |
| Qwen2.5-7B-Instruct | - | (not measured) | - | - |
| gemma-4-e4b-it | - | (not measured) | - | - |
| Llama-3.1-8B-Instruct | - | (not measured) | - | - |
| granite-3.3-8b-instruct | - | (not measured) | - | - |
| Qwen3-8B | - | (not measured) | - | - |
| Yi-1.5-9B-Chat | - | (not measured) | - | - |
| Ministral-3-8B-Instruct-2512 | - | (not measured) | - | - |
| gemma-2-9b-it | - | (not measured) | - | - |
| Qwen3.5-9B | - | (not measured) | - | - |
| Falcon3-10B-Instruct | - | (not measured) | - | - |
| gemma-3-12b-it | - | (not measured) | - | - |
| Mistral-Nemo-Instruct-2407 | - | (not measured) | - | - |
| gemma-3-27b-it | - | (not measured) | - | - |
