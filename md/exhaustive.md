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
| 5 | granite-3b-code-instruct-128k Q4_1 k=f16 v=f16 | 33.7 |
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
| SmolLM2-135M-Instruct | 0 | Q3_K_S | k=q4_1 v=q8_0 | 0.3 |
| SmolLM-135M-Instruct | -1 | Q2_K | k=f16 v=f16 | 0.0 |
| LFM2.5-230M | 2 | Q5_0 | k=q5_0 v=q8_0 | 2.2 |
| gemma-3-270m-it | 0 | Q8_0 | k=f16 v=q8_0 | 0.3 |
| granite-4.0-350m | 2 | Q6_K | k=f16 v=iq4_nl | 7.6 |
| LFM2.5-350M | 0 | Q4_1 | k=q4_1 v=q5_0 | 0.5 |
| SmolLM-360M-Instruct | 0 | Q4_0 | k=iq4_nl v=q5_0 | 1.8 |
| SmolLM2-360M-Instruct | 1 | Q4_1 | k=q5_0 v=f16 | 1.1 |
| MiniCPM4-0.5B | 0 | Q6_K | k=q4_0 v=q5_0 | 128.0 |
| Qwen2.5-0.5B-Instruct | 4 | Q3_K_S | k=q8_0 v=q5_1 | 4.6 |
| Falcon-H1-0.5B-Instruct | 2 | Q4_1 | k=q5_1 v=q4_0 | 27.5 |
| Hunyuan-0.5B-Instruct | 0 | Q3_K_S | k=q8_0 v=q4_1 | 6.1 |
| LFM2-700M | 0 | Q4_K_S | k=q5_0 v=q5_1 | 7.8 |
| Qwen3-0.6B | 2 | Q5_K_S | k=q8_0 v=iq4_nl | 3.2 |
| Qwen3.5-0.8B | 4 | Q4_1 | k=f16 v=q8_0 | 6.4 |
| gemma-3-1b-it | 2 | Q5_0 | k=q4_1 v=f16 | 4.7 |
| xLAM-1b-fc-r | 1 | Q4_K_S | k=q8_0 v=q5_1 | 7.9 |
| MiniCPM5-1B | 3 | Q4_1 | k=q8_0 v=q5_1 | 12.4 |
| LFM2.5-1.2B-Instruct | 0 | Q3_K_M | k=q4_0 v=q8_0 | 6.1 |
| Llama-3.2-1B-Instruct | 2 | Q4_1 | k=f16 v=q5_1 | 4.2 |
| MiniCPM-1B-sft | 3 | Q5_1 | k=q4_0 v=q5_1 | 10.8 |
| OLMo-2-0425-1B-Instruct | 1 | Q4_K_M | k=iq4_nl v=q5_0 | 2.8 |
| Qwen2.5-1.5B-Instruct | 3 | Q5_0 | k=f16 v=q4_0 | 43.8 |
| xLAM-2-1b-fc-r | 2 | Q5_1 | k=f16 v=f16 | 9.8 |
| Falcon-H1-1.5B-Instruct | 4 | Q3_K_S | k=f16 v=q8_0 | 114.4 |
| granite-4.0-1b | -1 | Q2_K | k=f16 v=f16 | 0.0 |
| Falcon3-1B-Instruct | 1 | Q4_1 | k=q5_0 v=q5_1 | 19.4 |
| SmolLM-1.7B-Instruct | 0 | Q5_K_M | k=q4_1 v=q5_1 | 7.2 |
| SmolLM2-1.7B-Instruct | 2 | Q4_K_S | k=q5_1 v=q4_0 | 29.0 |
| Hunyuan-1.8B-Instruct | - | (not measured) | - | - |
| Qwen1.5-1.8B-Chat | 3 | Q5_K_M | k=q5_1 v=iq4_nl | 14.5 |
| Qwen3-1.7B | 5 | Q5_0 | k=f16 v=f16 | 120.4 |
| Qwen3.5-2B | 4 | Q3_K_S | k=q4_1 v=q4_1 | 149.1 |
| Qwen3-2B | 3 | Q3_K_M | k=q4_1 v=q4_1 | 136.3 |
| gemma-2b-it | 4 | Q4_K_M | k=iq4_nl v=f16 | 16.8 |
| MiniCPM5-2B | 1 | Q4_K_M | k=iq4_nl v=q8_0 | 205.5 |
| granite-3.1-2b-instruct | 6 | Q4_1 | k=iq4_nl v=f16 | 308.5 |
| granite-3.2-2b-instruct | 5 | Q4_K_S | k=q5_1 v=q8_0 | 135.5 |
| granite-3.3-2b-instruct | 4 | Q4_K_M | k=iq4_nl v=q4_1 | 35.4 |
| gemma-2-2b-it | 7 | F16 | k=q8_0 v=f16 | 360.1 |
| granite-3.0-2b-instruct | 6 | Q3_K_S | k=f16 v=q5_0 | 138.7 |
| LFM2.5-2.6B | 2 | Q4_K_M | k=f16 v=q8_0 | 41.8 |
| MiniCPM-2B-sft | 3 | Q4_0 | k=q5_0 v=q4_1 | 29.1 |
| AI21-Jamba2-3B | 0 | Q4_1 | k=q5_0 v=q5_1 | 48.9 |
| SmolLM3-3B | 4 | Q5_1 | k=q8_0 v=q4_0 | 182.1 |
| Qwen2.5-3B-Instruct | 4 | Q5_K_M | k=q5_0 v=q4_1 | 221.7 |
| xLAM-2-3b-fc-r | 3 | Q5_K_S | k=q5_0 v=q4_1 | 33.9 |
| granite-3b-code-instruct-2k | 4 | Q4_K_S | k=f16 v=f16 | 20.7 |
| granite-3b-code-instruct-128k | 5 | Q4_1 | k=f16 v=f16 | 33.7 |
| Falcon-H1-3B-Instruct | 8 | Q4_0 | k=q4_1 v=q8_0 | 563.8 |
| Llama-3.2-3B-Instruct | 2 | Q4_1 | k=q4_0 v=q4_0 | 72.6 |
| Falcon3-3B-Instruct | - | (not measured) | - | - |
| granite-4.0-micro | 9 | Q4_1 | k=f16 v=q8_0 | 470.1 |
| granite-4.1-3b | 8 | Q5_K_S | k=q5_1 v=iq4_nl | 358.3 |
| granite-4.2-3b | 1 | Q4_1 | k=q4_1 v=f16 | 10.3 |
| Phi-3-mini-4k-instruct | -1 | Q2_K | k=f16 v=f16 | 0.0 |
| Phi-3.5-mini-instruct | -1 | Q2_K | k=f16 v=f16 | 0.0 |
| phi-4-mini-instruct | -1 | Q2_K | k=f16 v=f16 | 0.0 |
| Ministral-3-3B-Instruct-2512 | 12 | Q4_K_S | k=q5_0 v=q4_1 | 879.9 |
| Qwen3-4B-Instruct-2507 | -1 | Q2_K | k=f16 v=f16 | 0.0 |
| MiniCPM3-4B | -1 | Q2_K | k=f16 v=f16 | 0.0 |
| Hunyuan-4B-Instruct | - | (not measured) | - | - |
| gemma-3-4b-it | -1 | Q2_K | k=f16 v=f16 | 0.0 |
| Qwen3.5-4B | -1 | Q2_K | k=f16 v=f16 | 0.0 |
