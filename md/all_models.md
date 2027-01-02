# all_models.md — the exhaustive model registry

Every model considered for the roster, all variants and repos, sorted by
parameter count ascending. `passes rules` is the verdict against
md/model-selection.md.
`md/models.md` is the subset with passes=yes, smallest-params-first, 256 rows.
Rejected entries live here with their reason (rejected-models.md was merged into this file and deleted).

For the main registry table below, `D` records explicit teacher–student knowledge distillation (including pruning plus logits), with `pre`/`post` marking the stage. `PT` records a documented post-pretraining stage (SFT, instruct/chat tuning, preference optimization, or RL); pretraining distillation alone is not PT. `ND` means not documented in the official sources checked, not proof of absence; `mixed` marks grouped rows with different checkpoint types, and `N/A` marks no checkpoint. Synthetic-data generation or same-size fine-tuning alone is not counted as D. Teacher names/sizes are given when published; `not disclosed` means the source does not publish them, and undisclosed size does not prove a larger teacher. `no larger` records a documented source that is not a larger teacher, including same-checkpoint specialists or depth up-scaling. Family membership alone does not imply PT: raw base and instruct derivatives can differ.

The current fixed-roster cutoff is **8.888227328B** (the 256th row, NVIDIA-Nemotron-Nano-9B-v2), with case-insensitive repo tie-breaking. `NO - ceiling` is used only when that cutoff is the primary recorded reason; `eligible alternate` means the other audited rules passed. It is not conversion or benchmark evidence. Memory/window estimates are informational only and never justify rejection; `NO - memory/window` is retired. The old `NO - ceiling/variant`, `NO - package/repack`, and `NO - paper` labels were catch-alls, not selection rules; each row now names its primary reason. Grouped family rows are not additional checkpoints.
Scope note: these audits corrected the requested NO rows only. Related multimodal YES rows were not silently changed; their rule-10 consistency requires a separate roster review.

Future 512 preparation: the operational roster remains 256. The registry currently supports **305 eligible checkpoints**—256 `YES` rows plus 49 audited `eligible alternate` rows—leaving **207 more** to audit and admit before 512 can be filled. Other `NO - ceiling` and unknown-parameter rows are not eligible placeholders. When 512 is approved, rederive the rule-12 ceiling and rule-15 set from the full pool using parameter order and case-insensitive repo tie-breaking, then update every roster view and size contract together; do not promote alternates piecemeal.

The 2027-01-02 expansion audit records canonical HF API parameter metadata, config/template/paper/Q4 geometry, and a conservative 16 GiB full-window Q4 memory estimate. Metadata eligibility is not a conversion or benchmark-result claim; only explicitly cited historical logs count as conversion evidence.
The 2027-01-02 geometry re-audit resolved all 55 previously unverified repos. The final five Meta configs are ok: three checkpoints joined the roster and two eligible 13B checkpoints are above the revised ceiling.

The continuation audit re-checked 32 memory/window, 27 package/repack, and 24 paper rows plus two composite verdicts. Ten checkpoints joined the fixed roster and ten former rows became eligible alternates. Supported standard-layout GPTQ checkpoints use logical counts cross-checked against full-precision siblings and tensor headers; packed integer/scale maps are never summed into logical parameter counts.

The memory-rule correction removed device-budget screening as an eligibility criterion. Seven smaller checkpoints joined the fixed roster, seven current rows became eligible alternates, and six reviewed rows are eligible alternates above the revised cutoff. LongWriter-glm4-9b remains NO - rule 8 for its documented long-form-generation specialization; no row is rejected for memory/window.

Parameter audit note: FrogMini-14B-2510, Hermes-4-14B, FrogBoss-32B-2510, and WebWorld-32B now use the HF `safetensors.parameters` BF16 counts (14.7683072B, 14.7683072B, 32.762123264B, and 32.762123264B respectively); their old `safetensors.total` values were not logical parameter counts. This was a targeted audit of the strongest mismatches, not a fresh verification of every row; packed/quantized checkpoints are not assigned logical counts by summing dtype maps.

| params (B) | model | repo | window (binary k) | passes rules | note | training lineage |
|---|---|---|---|---|---|---|
| 0.000514136 | tiny-Phi3ForCausalLM | EleutherAI/tiny-Phi3ForCausalLM | 4k | NO - rule 6 | head not divisible 32; head dimension 2 | D: ND; PT: ND |
| 0.000516136 | tiny-Phi3ForCausalLM-3 | EleutherAI/tiny-Phi3ForCausalLM-3 | 4k | NO - rule 6 | head not divisible 32; head dimension 8 | D: ND; PT: ND |
| 0.00102916 | tiny-LlamaForCausalLM-3.2 | EleutherAI/tiny-LlamaForCausalLM-3.2 | 128k | NO - rule 6 | head not divisible 32; head dimension 8 | D: ND; PT: ND |
| 0.002153744 | tiny-random-Lfm2ForCausalLM | EleutherAI/tiny-random-Lfm2ForCausalLM | 125k | NO - rule 6 | head not divisible 32; head dimension 8 | D: ND; PT: ND |
| 0.006964288 | DataDecide-falcon-and-cc-qc-tulu-10p-4M | allenai/DataDecide-falcon-and-cc-qc-tulu-10p-4M | — | NO - rule 6 | geometry missing | D: ND; PT: yes |
| 0.008765056 | falcon-mamba-tiny-dev | tiiuae/falcon-mamba-tiny-dev | — | NO - rule 6 | geometry missing | D: ND; PT: yes |
| 0.010839648 | DataDecide-falcon-and-cc-qc-tulu-10p-6M | allenai/DataDecide-falcon-and-cc-qc-tulu-10p-6M | — | NO - rule 6 | geometry missing | D: ND; PT: yes |
| 0.012945648 | tiny-GptOssForCausalLM | EleutherAI/tiny-GptOssForCausalLM | 128k | NO - rule 9 | test or random checkpoint | D: ND; PT: ND |
| 0.014977152 | DataDecide-falcon-and-cc-qc-tulu-10p-8M | allenai/DataDecide-falcon-and-cc-qc-tulu-10p-8M | — | NO - rule 6 | geometry missing | D: ND; PT: yes |
| 0.017042688 | tiny-random-llama2 | Intel/tiny-random-llama2 | 4k | NO - rule 9 | test or random checkpoint | D: ND; PT: ND |
| 0.017144208 | DataDecide-falcon-and-cc-qc-tulu-10p-10M | allenai/DataDecide-falcon-and-cc-qc-tulu-10p-10M | — | NO - rule 6 | geometry missing | D: ND; PT: yes |
| 0.024038592 | DataDecide-falcon-and-cc-qc-tulu-10p-14M | allenai/DataDecide-falcon-and-cc-qc-tulu-10p-14M | — | NO - rule 6 | geometry missing | D: ND; PT: yes |
| 0.026467792 | DataDecide-falcon-and-cc-qc-tulu-10p-16M | allenai/DataDecide-falcon-and-cc-qc-tulu-10p-16M | — | NO - rule 6 | geometry missing | D: ND; PT: yes |
| 0.028760256 | DataDecide-falcon-and-cc-qc-tulu-10p-20M | allenai/DataDecide-falcon-and-cc-qc-tulu-10p-20M | — | NO - rule 6 | geometry missing | D: ND; PT: yes |
| 0.07639488 | DataDecide-falcon-and-cc-qc-tulu-10p-60M | allenai/DataDecide-falcon-and-cc-qc-tulu-10p-60M | — | NO - rule 6 | geometry missing | D: ND; PT: yes |
| 0.081912576 | chatbench-distilgpt2 | microsoft/chatbench-distilgpt2 | — | NO - rule 6 | geometry missing | D: ND; PT: yes |
| 0.091131072 | Falcon-H1-Tiny-90M-Instruct | tiiuae/Falcon-H1-Tiny-90M-Instruct | 256k | YES | rostered (md/models.md); config/template/paper/Q4 geometry audited; run not yet dispatched | D: ND; PT: yes |
| 0.091131072 | Falcon-H1-Tiny-90M-Instruct-Curriculum | tiiuae/Falcon-H1-Tiny-90M-Instruct-Curriculum | 256k | YES | rostered (md/models.md); canonical HF API/config/template/paper/Q4 geometry and 16 GiB memory audited (1.99 GiB); exam2 run not dispatched | D: ND; PT: yes |
| 0.091131072 | Falcon-H1-Tiny-90M-Instruct-Curriculum-pre-DPO | tiiuae/Falcon-H1-Tiny-90M-Instruct-Curriculum-pre-DPO | 256k | YES | rostered (md/models.md); canonical HF API/config/template/paper/Q4 geometry and 16 GiB memory audited (1.99 GiB); exam2 run not dispatched | D: ND; PT: yes (SFT; pre-DPO checkpoint) |
| 0.091131072 | Falcon-H1-Tiny-90M-Instruct-pre-DPO | tiiuae/Falcon-H1-Tiny-90M-Instruct-pre-DPO | 256k | YES | rostered (md/models.md); canonical HF API/config/template/paper/Q4 geometry and 16 GiB memory audited (1.99 GiB); exam2 run not dispatched | D: ND; PT: yes (SFT; pre-DPO checkpoint) |
| 0.091131072 | Falcon-H1-Tiny-R-90M | tiiuae/Falcon-H1-Tiny-R-90M | 256k | NO - rule 2 | rule 2: R reasoning variant without a documented off switch | D: ND; PT: yes |
| 0.091131072 | Falcon-H1-Tiny-Tool-Calling-90M | tiiuae/Falcon-H1-Tiny-Tool-Calling-90M | 256k | YES | rostered (md/models.md); canonical HF API/config/template/paper/Q4 geometry and 16 GiB memory audited (1.99 GiB); exam2 run not dispatched | D: ND; PT: yes |
| 0.107908288 | Falcon-H1-Tiny-Multilingual-100M-Instruct | tiiuae/Falcon-H1-Tiny-Multilingual-100M-Instruct | 256k | YES | rostered (md/models.md); config/template/paper/Q4 geometry audited; run not yet dispatched | D: ND; PT: yes |
| 0.110369621 | nanowhale-100m | HuggingFaceTB/nanowhale-100m | 2k | YES | rostered (md/models.md); canonical HF API/config/template/paper/Q4 geometry and 16 GiB memory audited (1.16 GiB); exam2 run not dispatched | D: ND; PT: yes |
| 0.124507152 | DataDecide-falcon-and-cc-qc-tulu-10p-90M | allenai/DataDecide-falcon-and-cc-qc-tulu-10p-90M | — | NO - rule 6 | geometry missing | D: ND; PT: yes |
| 0.134515008 | test-SmolLM2-135M-Instruct | EleutherAI/test-SmolLM2-135M-Instruct | 8k | NO - rule 9 | test or random checkpoint | D: ND; PT: ND |
| 0.134515008 | SmolLM-135M-Instruct | HuggingFaceTB/SmolLM-135M-Instruct | 2k | YES | rostered (md/models.md); measured-fail exclusion reversed; head dimension 64 is divisible by the required block size 32 | D: ND; PT: yes |
| 0.134515008 | SmolLM2-135M-Instruct | HuggingFaceTB/SmolLM2-135M-Instruct | 8k | YES | rostered (md/models.md) | D: ND; PT: yes |
| 0.134515008 | smollm2-135M-SFT-Only | HuggingFaceTB/smollm2-135M-SFT-Only | 8k | YES | rostered (md/models.md); canonical HF API/config/template/paper/Q4 geometry and 16 GiB memory audited (1.22 GiB); exam2 run not dispatched | D: ND; PT: yes |
| 0.152318464 | llm-jp-3-150m-instruct2 | llm-jp/llm-jp-3-150m-instruct2 | 4k | NO - rule 7 | non-English/language-specific checkpoint | D: ND; PT: yes |
| 0.152318464 | llm-jp-3-150m-instruct3 | llm-jp/llm-jp-3-150m-instruct3 | 4k | NO - rule 7 | non-English/language-specific checkpoint | D: ND; PT: yes |
| 0.175620096 | DialoGPT-small | microsoft/DialoGPT-small | — | NO - rule 6 | geometry missing | D: ND; PT: yes |
| 0.18316864 | SGLang-EAGLE3-Qwen3-30B-A3B-Instruct-2507-SpecForge-Nex | lmsys/SGLang-EAGLE3-Qwen3-30B-A3B-Instruct-2507-SpecForge-Nex | 2k | NO - rule 11 | draft/adaptor checkpoint; not standalone | D: ND; PT: yes |
| 0.18316864 | SGLang-EAGLE3-Qwen3-Coder-30B-A3B-Instruct-SpecForge | lmsys/SGLang-EAGLE3-Qwen3-Coder-30B-A3B-Instruct-SpecForge | 2k | NO - rule 11 | draft/adaptor checkpoint; not standalone | D: ND; PT: yes |
| 0.190532352 | DataDecide-falcon-and-cc-qc-tulu-10p-150M | allenai/DataDecide-falcon-and-cc-qc-tulu-10p-150M | — | NO - rule 6 | geometry missing | D: ND; PT: yes |
| 0.229693184 | LFM2.5-230M | LiquidAI/LFM2.5-230M | 125k | YES | rostered (md/models.md) | D: yes (post) — LFM2.5-350M (350M); PT: yes (SFT+DPO+RL) |
| 0.248013824 | TinySolar-248m-4k-code-instruct | upstage/TinySolar-248m-4k-code-instruct | 32k | NO - rule 1 | no chat template | D: ND; PT: yes |
| 0.248013824 | TinySolar-248m-4k-py-instruct | upstage/TinySolar-248m-4k-py-instruct | 32k | NO - rule 1 | no chat template | D: ND; PT: yes |
| 0.268098176 | functiongemma-270m-it | google/functiongemma-270m-it | 32k | NO - rule 8 | function-calling specialist; card explicitly says not a direct dialogue model; config 32k/head 256 audited | D: ND; PT: yes |
| 0.268098176 | gemma-3-270m-it | google/gemma-3-270m-it | 32k | YES | rostered (md/models.md) | D: ND for this later checkpoint; PT: yes |
| 0.271527168 | OpenELM-270M-Instruct | apple/OpenELM-270M-Instruct | — | NO - rule 6 | geometry missing | D: ND; PT: yes |
| 0.281135808 | Aquila-135M | BAAI/Aquila-135M | 8k | NO - rule 1 | pretraining/annealing base checkpoint; the separate Instruct repo is the chat variant; config 8k/head 64 audited | D: ND; PT: yes |
| 0.281135808 | Aquila-135M-Instruct | BAAI/Aquila-135M-Instruct | 8k | NO - rule 4 | no published technical report or paper found; model-card citation has empty eprint/url; config 8k/head 64 audited | D: ND; PT: yes |
| 0.295725953 | LFM2.5-1.2B-Instruct-DSpark | LiquidAI/LFM2.5-1.2B-Instruct-DSpark | 125k | NO - rule 11 | draft/adaptor checkpoint; not standalone | D: ND; PT: yes |
| 0.312517632 | t5gemma-s-s-prefixlm-it | google/t5gemma-s-s-prefixlm-it | — | NO - rule 11 | T5GemmaForConditionalGeneration is encoder-decoder, not a standalone causal chat checkpoint; pinned converter also lacks this architecture | D: ND; PT: yes |
| 0.312517632 | t5gemma-s-s-ul2-it | google/t5gemma-s-s-ul2-it | — | NO - rule 11 | T5GemmaForConditionalGeneration is encoder-decoder, not a standalone causal chat checkpoint; pinned converter also lacks this architecture | D: ND; PT: yes |
| 0.340332224 | granite-4.0-h-350m | ibm-granite/granite-4.0-h-350m | 32k | YES | rostered (md/models.md); config/template/paper/Q4 geometry audited; run not yet dispatched | D: ND; PT: yes |
| 0.352379904 | granite-4.0-350m | ibm-granite/granite-4.0-350m | 32k | YES | rostered (md/models.md) | D: ND; PT: yes |
| 0.354483968 | LFM2-350M | LiquidAI/LFM2-350M | 125k | YES | rostered (md/models.md); canonical HF API/config/template/paper/Q4 geometry and 16 GiB memory audited (2.39 GiB); exam2 run not dispatched | D: yes (pre) — LFM1-7B (7B); PT: yes (SFT) |
| 0.354483968 | LFM2-350M-Extract | LiquidAI/LFM2-350M-Extract | 125k | NO - rule 8 | specialist or nonstandalone | D: ND; PT: yes |
| 0.354483968 | LFM2-350M-Math | LiquidAI/LFM2-350M-Math | 125k | NO - rule 8 | math specialist | D: ND; PT: yes |
| 0.354483968 | LFM2-350M-PII-Extract-JP | LiquidAI/LFM2-350M-PII-Extract-JP | 125k | NO - rule 8 | specialist or nonstandalone | D: ND; PT: yes |
| 0.354483968 | LFM2.5-350M | LiquidAI/LFM2.5-350M | 125k | YES | rostered (md/models.md) | D: ND; PT: yes |
| 0.354483968 | LFM2.5-Encoder-350M-Diffusion | LiquidAI/LFM2.5-Encoder-350M-Diffusion | — | NO - rule 5 | converter; Lfm2BidirectionalForMaskedLM | D: ND; PT: yes |
| 0.360748032 | ERNIE-4.5-0.3B-Paddle | baidu/ERNIE-4.5-0.3B-Paddle | 128k | NO - rule 5 | rule 5: Paddle/U16 weight package, not the Transformer-style PyTorch source required by the pinned converter; ERNIE 4.5 technical report verified and logical count cross-checked against the BF16 PT sibling | D: ND; PT: yes |
| 0.360748032 | ERNIE-4.5-0.3B-PT | baidu/ERNIE-4.5-0.3B-PT | 128k | NO - rule 1 | base or experimental family | D: ND; PT: no (base) |
| 0.36182112 | SmolLM-360M-Instruct | HuggingFaceTB/SmolLM-360M-Instruct | 2k | YES | rostered (md/models.md) | D: ND; PT: yes |
| 0.36182112 | smollm-360M-instruct-add-basics | HuggingFaceTB/smollm-360M-instruct-add-basics | 2k | YES | rostered (md/models.md); config/template/paper/Q4 geometry audited; run not yet dispatched | D: ND; PT: yes |
| 0.36182112 | SmolLM2-360M-Instruct | HuggingFaceTB/SmolLM2-360M-Instruct | 8k | YES | rostered (md/models.md) | D: ND; PT: yes |
| 0.37149184 | DataDecide-falcon-and-cc-qc-tulu-10p-300M | allenai/DataDecide-falcon-and-cc-qc-tulu-10p-300M | — | NO - rule 6 | geometry missing | D: ND; PT: yes |
| 0.42484992 | SGLang-EAGLE3-Llama-3.1-8B-Instruct-SpecForge | lmsys/SGLang-EAGLE3-Llama-3.1-8B-Instruct-SpecForge | 2k | NO - rule 11 | draft/adaptor checkpoint; not standalone | D: ND; PT: yes |
| 0.43387392 | BitCPM4-0.5B | openbmb/BitCPM4-0.5B | 32k | YES | rostered (md/models.md); first-party fake-quantized BF16 QAT checkpoint, not a packed repack; config/template/family report/pinned MiniCPM converter and Q4 head geometry audited; 16 GiB memory estimate 1.44 GiB; exam2 run not dispatched | D: ND; PT: yes |
| 0.43387392 | MiniCPM4-0.5B | openbmb/MiniCPM4-0.5B | 32k | YES | rostered (md/models.md) | D: ND; PT: ND (0.5B-specific) |
| 0.447251456 | llm-jp-3-440m-instruct2 | llm-jp/llm-jp-3-440m-instruct2 | 4k | NO - rule 7 | non-English/language-specific checkpoint | D: ND; PT: yes |
| 0.447251456 | llm-jp-3-440m-instruct3 | llm-jp/llm-jp-3-440m-instruct3 | 4k | NO - rule 7 | non-English/language-specific checkpoint | D: ND; PT: yes |
| 0.457179136 | OpenELM-450M-Instruct | apple/OpenELM-450M-Instruct | — | NO - rule 6 | geometry missing | D: ND; PT: yes |
| 0.494032768 | Qwen2-0.5B | Qwen/Qwen2-0.5B | 128k | NO - rule 1 | base family | D: ND; PT: no (base) |
| 0.494032768 | Qwen2-0.5B-Instruct | Qwen/Qwen2-0.5B-Instruct | 32k | YES | rostered (md/models.md); config/template/paper/Q4 geometry audited; run not yet dispatched | D: ND; PT: yes |
| 0.494032768 | Qwen2.5-0.5B | Qwen/Qwen2.5-0.5B | 32k | NO - rule 1 | base family | D: ND; PT: no (base) |
| 0.494032768 | Qwen2.5-0.5B-Instruct | Qwen/Qwen2.5-0.5B-Instruct | 32k | YES | rostered (md/models.md) | D: ND; PT: yes |
| 0.494032768 | Qwen2.5-Coder-0.5B | Qwen/Qwen2.5-Coder-0.5B | 32k | NO - rule 1 | base family | D: ND; PT: no (base) |
| 0.494032768 | Qwen2.5-Coder-0.5B-Instruct | Qwen/Qwen2.5-Coder-0.5B-Instruct | 32k | YES | rostered (md/models.md); config/template/paper/Q4 geometry audited; run not yet dispatched | D: ND; PT: yes |
| 0.521411104 | Falcon-H1-0.5B-Instruct | tiiuae/Falcon-H1-0.5B-Instruct | 16k | YES | rostered (md/models.md) | D: ND; PT: yes |
| 0.530679808 | Falcon-E-1B-Instruct | tiiuae/Falcon-E-1B-Instruct | 32k | NO - rule 6 | rule 6: BitNet/1-bit checkpoint, not the required full-precision source for Q4_0 | D: ND; PT: yes |
| 0.539010048 | Hunyuan-0.5B-Instruct | tencent/Hunyuan-0.5B-Instruct | 256k | YES | rostered (md/models.md); earlier EOS/converter failure resolved, rerun in progress | D: ND; PT: yes |
| 0.571392 | MiniCPM4-8B-Eagle-FRSpec | openbmb/MiniCPM4-8B-Eagle-FRSpec | 32k | NO - rule 11 | draft/adaptor checkpoint; not standalone | D: ND; PT: yes |
| 0.59149056 | t5gemma-b-b-prefixlm-it | google/t5gemma-b-b-prefixlm-it | — | NO - rule 11 | T5GemmaForConditionalGeneration is encoder-decoder, not a standalone causal chat checkpoint; pinned converter also lacks this architecture | D: ND; PT: yes |
| 0.59149056 | t5gemma-b-b-ul2-it | google/t5gemma-b-b-ul2-it | — | NO - rule 11 | T5GemmaForConditionalGeneration is encoder-decoder, not a standalone causal chat checkpoint; pinned converter also lacks this architecture | D: ND; PT: yes |
| 0.59264576 | SGLang-EAGLE3-Qwen3-235B-A22B-Instruct-2507-SpecForge-Meituan | lmsys/SGLang-EAGLE3-Qwen3-235B-A22B-Instruct-2507-SpecForge-Meituan | 40k | NO - rule 11 | draft/adaptor checkpoint; not standalone | D: ND; PT: yes |
| 0.59604992 | Privasis-Cleaner-0.6B | nvidia/Privasis-Cleaner-0.6B | 40k | NO - rule 11 | non-standalone module; not a complete chat checkpoint | D: ND; PT: yes |
| 0.59768352 | DataDecide-falcon-and-cc-qc-tulu-10p-530M | allenai/DataDecide-falcon-and-cc-qc-tulu-10p-530M | — | NO - rule 6 | geometry missing | D: ND; PT: yes |
| 0.619570176 | Qwen1.5-0.5B | Qwen/Qwen1.5-0.5B | 32k | NO - rule 1 | base family | D: ND; PT: no (base) |
| 0.619570176 | Qwen1.5-0.5B-Chat | Qwen/Qwen1.5-0.5B-Chat | 32k | YES | rostered (md/models.md); config/template/paper/Q4 geometry audited; run not yet dispatched | D: ND; PT: yes |
| 0.62232688 | Falcon-H1-Tiny-R-0.6B | tiiuae/Falcon-H1-Tiny-R-0.6B | 256k | NO - rule 2 | rule 2: R reasoning variant without a documented off switch | D: ND; PT: yes |
| 0.62232688 | Falcon-H1-Tiny-R-0.6B-pre-GRPO | tiiuae/Falcon-H1-Tiny-R-0.6B-pre-GRPO | 256k | NO - rule 2 | reasoning off switch | D: ND; PT: yes |
| 0.630167424 | PARD-Qwen2.5-0.5B | amd/PARD-Qwen2.5-0.5B | 32k | NO - rule 5 | rule 5: parallel draft adaptation, not a standalone causal chat model | D: ND; PT: yes |
| — | tiny-qwen3-moe-w4a8 | amd/tiny-qwen3-moe-w4a8 | 2k | NO - rule 9 | rule 9: randomly initialized structural/smoke-test fixture with meaningless outputs; packed I32/BF16 metadata gives no logical parameter count | D: ND; PT: ND |
| 0.69129242 | DLoop-MTP-gemma-4-12B-it | naver-ai/DLoop-MTP-gemma-4-12B-it | — | NO - rule 5 | converter | D: ND; PT: yes |
| 0.737668096 | toxicchat-t5-large-v1.0 | lmsys/toxicchat-t5-large-v1.0 | — | NO - rule 6 | geometry missing | D: ND; PT: yes |
| 0.742489344 | LFM2-700M | LiquidAI/LFM2-700M | 125k | YES | rostered (md/models.md) | D: yes (pre) — LFM1-7B (7B); PT: yes (SFT) |
| 0.751632384 | PARD-Qwen3-0.6B | amd/PARD-Qwen3-0.6B | 40k | NO - rule 5 | rule 5: parallel draft adaptation, not a standalone causal chat model | D: ND; PT: yes |
| 0.751632384 | Qwen3-0.6B | Qwen/Qwen3-0.6B | 40k | YES | rostered (md/models.md) | D: yes (post) — Qwen3-32B (32B) or Qwen3-235B-A22B (235B total/22B active); PT: yes (multi-stage) |
| 0.758564352 | DataDecide-falcon-and-cc-qc-tulu-10p-750M | allenai/DataDecide-falcon-and-cc-qc-tulu-10p-750M | — | NO - rule 6 | geometry missing | D: ND; PT: yes |
| 0.75883376 | FastVLM-0.5B | apple/FastVLM-0.5B | — | NO - rule 5 | converter; LlavaQwen2ForCausalLM | D: ND; PT: yes |
| 0.845668928 | SGLang-EAGLE3-Llama-4-Scout-17B-16E-Instruct-SpecForge | lmsys/SGLang-EAGLE3-Llama-4-Scout-17B-16E-Instruct-SpecForge | 2k | NO - rule 11 | draft/adaptor checkpoint; not standalone | D: ND; PT: yes |
| 0.85703168 | deep-ignorance-seq-sft-ret2-rm10 | EleutherAI/deep-ignorance-seq-sft-ret2-rm10 | 2k | NO - rule 1 | no chat template | D: ND; PT: yes |
| 0.863710848 | SGLang-EAGLE3-Qwen3-Coder-480B-A35B-Instruct-SpecForge-EigenAI | lmsys/SGLang-EAGLE3-Qwen3-Coder-480B-A35B-Instruct-SpecForge-EigenAI | 256k | NO - rule 11 | draft/adaptor checkpoint; not standalone | D: ND; PT: yes |
| 0.864159744 | Falcon-E-3B-Instruct | tiiuae/Falcon-E-3B-Instruct | 32k | NO - rule 6 | rule 6: BitNet/1-bit checkpoint, not the required full-precision source for Q4_0 | D: ND; PT: yes |
| 0.8650752 | ESFT-token-translation-lite | deepseek-ai/ESFT-token-translation-lite | 4k | NO - rule 11 | non-standalone module; not a complete chat checkpoint | D: ND; PT: yes |
| 0.873438784 | Qwen3.5-0.8B | Qwen/Qwen3.5-0.8B | 256k | YES | rostered (md/models.md) | D: ND; PT: yes |
| 0.990180864 | llm-jp-3-980m-instruct2 | llm-jp/llm-jp-3-980m-instruct2 | 4k | NO - rule 7 | non-English/language-specific checkpoint | D: ND; PT: yes |
| 0.990180864 | llm-jp-3-980m-instruct3 | llm-jp/llm-jp-3-980m-instruct3 | 4k | NO - rule 7 | non-English/language-specific checkpoint | D: ND; PT: yes |
| 0.999885952 | gemma-3-1b-it | google/gemma-3-1b-it | 32k | YES | rostered (md/models.md) | D: yes (pre+post) — large IT teacher (name/size not disclosed); PT: yes (IT+RL) |
| 1.0 | OLMo-1B / OLMo-1B-hf | allenai/OLMo-1B, allenai/OLMo-1B-hf | 2k | NO - rule 1 | OLMo gen-1: 1B is base-only, no instruct checkpoint exists | D: ND; PT: no (base) |
| 1.055391744 | ESFT-gate-translation-lite | deepseek-ai/ESFT-gate-translation-lite | 4k | NO - rule 11 | non-standalone module; not a complete chat checkpoint | D: ND; PT: yes |
| 1.079891456 | OpenELM-1_1B-Instruct | apple/OpenELM-1_1B-Instruct | — | NO - rule 6 | geometry missing | D: ND; PT: yes |
| 1.080632832 | MiniCPM5-1B | openbmb/MiniCPM5-1B | 128k | YES | rostered (md/models.md) | D: yes (post) — specialized RL teachers (names/sizes not disclosed); PT: yes (SFT+RL+OPD) |
| 1.080632832 | MiniCPM5-1B-SFT | openbmb/MiniCPM5-1B-SFT | 128k | YES | rostered (md/models.md); config/template/paper/Q4 geometry audited; run not yet dispatched | D: ND; PT: yes |
| 1.159200768 | ESFT-token-summary-lite | deepseek-ai/ESFT-token-summary-lite | 4k | NO - rule 11 | non-standalone module; not a complete chat checkpoint | D: ND; PT: yes |
| 1.170340608 | LFM2-1.2B | LiquidAI/LFM2-1.2B | 125k | YES | rostered (md/models.md); canonical HF API/config/template/paper/Q4 geometry and 16 GiB memory audited (2.84 GiB); exam2 run not dispatched | D: yes (pre) — LFM1-7B (7B); PT: yes (SFT) |
| 1.170340608 | LFM2-1.2B-Extract | LiquidAI/LFM2-1.2B-Extract | 125k | NO - rule 8 | specialist or nonstandalone | D: ND; PT: yes |
| 1.170340608 | LFM2-1.2B-RAG | LiquidAI/LFM2-1.2B-RAG | 125k | YES | rostered (md/models.md); canonical HF API/config/template/paper/Q4 geometry and 16 GiB memory audited (2.16 GiB); exam2 run not dispatched | D: no larger (post) — LFM2-1.2B (1.170340608B) specialist fine-tune; PT: yes (SFT) |
| 1.170340608 | LFM2-1.2B-Tool | LiquidAI/LFM2-1.2B-Tool | 125k | YES | rostered (md/models.md); canonical HF API/config/template/paper/Q4 geometry and 16 GiB memory audited (2.16 GiB); exam2 run not dispatched | D: no larger (post) — LFM2-1.2B (1.170340608B) specialist fine-tune; PT: yes (SFT) |
| 1.170340608 | LFM2.5-1.2B-Instruct | LiquidAI/LFM2.5-1.2B-Instruct | 125k | YES | rostered (md/models.md) | D: ND; PT: yes |
| 1.170340608 | LFM2.5-1.2B-JP | LiquidAI/LFM2.5-1.2B-JP | 125k | NO - rule 7 | non-English/language-specific checkpoint | D: ND; PT: yes |
| 1.170340608 | LFM2.5-1.2B-Thinking | LiquidAI/LFM2.5-1.2B-Thinking | 125k | NO - rule 2 | reasoning off switch | D: ND; PT: yes |
| 1.176764416 | AMD-OLMo-1B-SFT | amd/AMD-OLMo-1B-SFT | 2k | NO - rule 1 | no chat template | D: ND; PT: yes |
| 1.176764416 | AMD-OLMo-1B-SFT-DPO | amd/AMD-OLMo-1B-SFT-DPO | 2k | YES | rostered (md/models.md); canonical HF API/config/template/paper/Q4 geometry and 16 GiB memory audited (1.82 GiB); exam2 run not dispatched | D: ND; PT: yes |
| 1.2358144 | Llama-3.2-1B-Instruct | meta-llama/Llama-3.2-1B-Instruct | 128k | YES | rostered (md/models.md) | D: yes (pre) — Llama-3.1 8B (8B) pruning; Llama-3.1 8B (8B) and 70B (70B) logits; PT: yes (instruct) |
| 1.2358144 | LLM2CLIP-Llama-3.2-1B-Instruct-CC-Finetuned | microsoft/LLM2CLIP-Llama-3.2-1B-Instruct-CC-Finetuned | — | NO - rule 5 | converter; LlamaBiModel | D: ND; PT: yes |
| 1.241761792 | t5gemma-l-l-prefixlm-it | google/t5gemma-l-l-prefixlm-it | — | NO - rule 11 | T5GemmaForConditionalGeneration is encoder-decoder, not a standalone causal chat checkpoint; pinned converter also lacks this architecture | D: ND; PT: yes |
| 1.241761792 | t5gemma-l-l-ul2-it | google/t5gemma-l-l-ul2-it | — | NO - rule 11 | T5GemmaForConditionalGeneration is encoder-decoder, not a standalone causal chat checkpoint; pinned converter also lacks this architecture | D: ND; PT: yes |
| 1.279854592 | DataDecide-falcon-and-cc-qc-tulu-10p-1B | allenai/DataDecide-falcon-and-cc-qc-tulu-10p-1B | — | NO - rule 6 | geometry missing | D: ND; PT: yes |
| 1.291478272 | kanana-2-1.3b-instruct | kakaocorp/kanana-2-1.3b-instruct | — | NO - rule 5 | converter; Kanana2TinyForCausalLM | D: ND; PT: yes |
| 1.3 | phi-1 | microsoft/phi-1 | 2k | NO - rule 1 | base model, no chat template | D: ND; PT: no (base) |
| 1.3 | falcon-rw-1b | tiiuae/falcon-rw-1b | 2k | NO - rule 1 | Falcon gen-1: RefinedWeb base, no instruct/chat checkpoint at 1B | D: ND; PT: no (base) |
| 1.334628352 | granite-3.0-1b-a400m-instruct | ibm-granite/granite-3.0-1b-a400m-instruct | 4k | YES | rostered (md/models.md); config/template/paper/Q4 geometry audited; run not yet dispatched | D: ND; PT: yes |
| 1.334628352 | granite-3.1-1b-a400m-instruct | ibm-granite/granite-3.1-1b-a400m-instruct | 128k | YES | rostered (md/models.md); config/template/paper/Q4 geometry audited; run not yet dispatched | D: ND; PT: yes |
| 1.346471936 | deepseek-coder-1.3b-instruct | deepseek-ai/deepseek-coder-1.3b-instruct | 16k | YES | rostered (md/models.md); canonical HF API/config/template/paper/Q4 geometry and 16 GiB memory audited (2.68 GiB); exam2 run not dispatched | D: ND; PT: yes |
| 1.346471936 | xLAM-1b-fc-r | Salesforce/xLAM-1b-fc-r | 16k | YES | rostered (md/models.md) | D: ND; PT: yes |
| 1.360246272 | MiniCPM-S-1B-sft | openbmb/MiniCPM-S-1B-sft | 4k | YES | rostered (md/models.md); measured-fail exclusion reversed; head dimension 64 passes the block-size rule; generic tied-embedding conversion safeguard added, rerun required | D: ND; PT: yes |
| 1.36025856 | BitCPM4-1B | openbmb/BitCPM4-1B | 32k | YES | rostered (md/models.md); first-party fake-quantized BF16 QAT checkpoint, not a packed repack; config/template/family report/pinned MiniCPM converter and Q4 head geometry audited; 16 GiB memory estimate 2.76 GiB; exam2 run not dispatched | D: ND; PT: yes |
| 1.3603223225 | MiniCPM-1B-sft | openbmb/MiniCPM-1B-sft-bf16 | 4k | YES | rostered (md/models.md) | D: ND; PT: yes |
| 1.375469568 | ESFT-token-math-lite | deepseek-ai/ESFT-token-math-lite | 4k | NO - rule 11 | non-standalone module; not a complete chat checkpoint | D: ND; PT: yes |
| 1.39497472 | granite-7b-instruct-accelerator | ibm-granite/granite-7b-instruct-accelerator | — | NO - rule 5 | converter; MLPSpeculatorPreTrainedModel | D: ND; PT: yes |
| 1.403187712 | SGLang-EAGLE3-Llama-3.3-70B-Instruct-SpecForge | lmsys/SGLang-EAGLE3-Llama-3.3-70B-Instruct-SpecForge | 4k | NO - rule 11 | draft/adaptor checkpoint; not standalone | D: ND; PT: yes |
| 1.461538368 | granite-4.0-h-1b | ibm-granite/granite-4.0-h-1b | 128k | YES | rostered (md/models.md); measured-fail exclusion reversed; head dimension 128 is divisible by the required block size 32 | D: ND; PT: ND |
| 1.47649536 | Yi-Coder-1.5B-Chat | 01-ai/Yi-Coder-1.5B-Chat | 128k | YES | rostered (md/models.md); config/template/paper/Q4 geometry audited; run not yet dispatched | D: ND; PT: yes |
| 1.479278592 | ESFT-token-law-lite | deepseek-ai/ESFT-token-law-lite | 4k | NO - rule 11 | non-standalone module; not a complete chat checkpoint | D: ND; PT: yes |
| 1.4848512 | Dense_1b_130B | allenai/Dense_1b_130B | — | NO - rule 5 | converter; Olmo2NoQKNormPrenormForCausalLM | D: ND; PT: yes |
| 1.484916736 | OLMo-2-0425-1B-Instruct | allenai/OLMo-2-0425-1B-Instruct | 4k | YES | rostered (md/models.md) | D: ND; PT: yes |
| 1.484916736 | OLMo-2-0425-1B-RLVR1 | allenai/OLMo-2-0425-1B-RLVR1 | 4k | NO - rule 2 | reasoning off switch | D: ND; PT: yes |
| 1.498482688 | PARD-Llama-3.2-1B | amd/PARD-Llama-3.2-1B | 128k | NO - rule 5 | rule 5: parallel draft adaptation, not a standalone causal chat model | D: ND; PT: yes |
| 1.522797824 | Hymba-1.5B-Instruct | nvidia/Hymba-1.5B-Instruct | — | NO - rule 5 | converter; HymbaForCausalLM | D: ND; PT: yes |
| 1.527404544 | RWKV7-World-1.5B | RWKV/RWKV7-Goose-World3-1.5B-HF | 2k | NO - rule 6 | b13865 registers this RWKV7 converter/runtime architecture, but recurrent state is hard-coded F32 in src/llama-model.cpp; architecture support does not provide the required q4_0/q4_0 cache cell | D: ND; PT: yes (conversational fine-tune) |
| 1.529817856 | Zebra-Llama-1B-8MLA-8Mamba-SFT | amd/Zebra-Llama-1B-8MLA-8Mamba-SFT | 128k | NO - rule 5 | rule 5: custom Zebra/HyLo hybrid geometry is not described to the pinned converter/server | D: ND; PT: yes |
| 1.543714304 | Qwen2.5-1.5B-Instruct-ptpc-Quark-ts | amd/Qwen2.5-1.5B-Instruct-ptpc-Quark-ts | 32k | NO - rule 9 | rule 9: vllm_ci-tagged CI package with no genuine model-release card; third-party quant packaging also fails rule 3 | D: ND; PT: yes |
| 1.543714304 | OpenMath-Nemotron-1.5B | nvidia/OpenMath-Nemotron-1.5B | 128k | NO - rule 8 | math specialist | D: ND; PT: yes |
| 1.543714304 | OpenReasoning-Nemotron-1.5B | nvidia/OpenReasoning-Nemotron-1.5B | 128k | NO - rule 2 | reasoning off switch | D: ND; PT: yes |
| 1.543714304 | Qwen2-1.5B | Qwen/Qwen2-1.5B | 128k | NO - rule 1 | base family | D: ND; PT: no (base) |
| 1.543714304 | Qwen2-1.5B-Instruct | Qwen/Qwen2-1.5B-Instruct | 32k | YES | rostered (md/models.md); config/template/paper/Q4 geometry audited; run not yet dispatched | D: ND; PT: yes |
| 1.543714304 | Qwen2-Math-1.5B | Qwen/Qwen2-Math-1.5B | 4k | NO - rule 1 | base family | D: ND; PT: no (base) |
| 1.543714304 | Qwen2-Math-1.5B-Instruct | Qwen/Qwen2-Math-1.5B-Instruct | 4k | NO - rule 2 | reasoning/CoT checkpoint without a documented thinking off switch (rule 2) | D: ND; PT: yes |
| 1.543714304 | Qwen2.5-1.5B | Qwen/Qwen2.5-1.5B | 128k | NO - rule 1 | base family | D: ND; PT: no (base) |
| 1.543714304 | Qwen2.5-1.5B-Instruct | Qwen/Qwen2.5-1.5B-Instruct | 32k | YES | rostered (md/models.md) | D: ND; PT: yes |
| 1.543714304 | Qwen2.5-Coder-1.5B | Qwen/Qwen2.5-Coder-1.5B | 32k | NO - rule 1 | base family | D: ND; PT: no (base) |
| 1.543714304 | Qwen2.5-Coder-1.5B-Instruct | Qwen/Qwen2.5-Coder-1.5B-Instruct | 32k | YES | rostered (md/models.md); config/template/paper/Q4 geometry audited; run not yet dispatched | D: ND; PT: yes |
| 1.543714304 | Qwen2.5-Math-1.5B | Qwen/Qwen2.5-Math-1.5B | 4k | NO - rule 1 | base family | D: ND; PT: no (base) |
| 1.543714304 | Qwen2.5-Math-1.5B-Instruct | Qwen/Qwen2.5-Math-1.5B-Instruct | 4k | NO - rule 2 | reasoning/CoT checkpoint without a documented thinking off switch (rule 2) | D: ND; PT: yes |
| 1.543714304 | xLAM-2-1b-fc-r | Salesforce/xLAM-2-1b-fc-r | 32k | YES | rostered (md/models.md) | D: ND; PT: yes |
| 1.543717378 | Qwen2.5-Math-1.5B-Instruct-PRM-0.2 | HuggingFaceH4/Qwen2.5-Math-1.5B-Instruct-PRM-0.2 | — | NO - rule 5 | converter; Qwen2ForTokenClassification | D: ND; PT: yes |
| 1.548369024 | Zebra-Llama-1B-4MLA-12Mamba-SFT | amd/Zebra-Llama-1B-4MLA-12Mamba-SFT | 128k | NO - rule 5 | rule 5: custom Zebra/HyLo hybrid geometry is not described to the pinned converter/server | D: ND; PT: yes |
| 1.548369024 | zebra_4MLA12M2_8bt_SFT_8k_combined | amd/zebra_4MLA12M2_8bt_SFT_8k_combined | 128k | NO - rule 5 | rule 5: hybrid_config.json describes four MLA layers plus SSM geometry not registered by the pinned converter; custom Zebra runtime required | D: ND; PT: yes |
| 1.554863488 | Falcon-H1-1.5B-Instruct | tiiuae/Falcon-H1-1.5B-Instruct | 128k | YES | rostered (md/models.md) | D: ND; PT: yes |
| 1.554874768 | Falcon-H1-1.5B-Deep-Instruct | tiiuae/Falcon-H1-1.5B-Deep-Instruct | 128k | YES | rostered (md/models.md); config/template/paper/Q4 geometry audited; run not yet dispatched | D: ND; PT: yes |
| 1.583087616 | ESFT-gate-math-lite | deepseek-ai/ESFT-gate-math-lite | 4k | NO - rule 11 | non-standalone module; not a complete chat checkpoint | D: ND; PT: yes |
| 1.588968512 | OpenSeek-Small-v1-SFT | BAAI/OpenSeek-Small-v1-SFT | 4k | NO - rule 8 | rule 8: mathematical mid-training and math-only evaluation make this a reasoning-research baseline, not a general-purpose checkpoint | D: ND; PT: yes |
| 1.593427968 | glm-edge-1.5b-chat | zai-org/glm-edge-1.5b-chat | 8k | NO - rule 7 | rule 7: official HF card/metadata provides no English-capability evidence; GLM-4 lineage report does not supply that missing language evidence | D: ND; PT: yes |
| 1.60038912 | ESFT-token-intent-lite | deepseek-ai/ESFT-token-intent-lite | 4k | NO - rule 11 | non-standalone module; not a complete chat checkpoint | D: ND; PT: yes |
| 1.613437024 | HyLo-Llama-8MLA8GDN-64K-SFT | amd/HyLo-Llama-8MLA8GDN-64K-SFT | 128k | NO - rule 5 | rule 5: custom Zebra/HyLo hybrid geometry is not described to the pinned converter/server | D: ND; PT: yes |
| 1.613437024 | HyLo-Llama-8MLA8GDN-8K-SFT | amd/HyLo-Llama-8MLA8GDN-8K-SFT | 128k | NO - rule 5 | rule 5: custom Zebra/HyLo hybrid geometry is not described to the pinned converter/server | D: ND; PT: yes |
| 1.631750144 | granite-4.0-1b | ibm-granite/granite-4.0-1b | 128k | YES | rostered (md/models.md); measured-fail exclusion reversed; head dimension 128 is divisible by the required block size 32 | D: ND; PT: yes |
| 1.644515328 | ar-stablelm-2-chat | stabilityai/ar-stablelm-2-chat | 4k | NO - rule 7 | HF language/card document Arabic only; config 4k/head 64 audited | D: ND; PT: yes |
| 1.644515328 | japanese-stablelm-2-instruct-1_6b | stabilityai/japanese-stablelm-2-instruct-1_6b | 4k | NO - rule 7 | HF language/card document Japanese-specific fine-tuning; config 4k/head 64 audited | D: ND; PT: yes |
| 1.644515328 | stablelm-2-1_6b-chat | stabilityai/stablelm-2-1_6b-chat | 4k | YES | rostered (md/models.md); config/template/paper/Q4 geometry audited; run not yet dispatched | D: ND; PT: yes |
| 1.644515328 | stablelm-2-zephyr-1_6b | stabilityai/stablelm-2-zephyr-1_6b | 4k | YES | rostered (md/models.md); config/template/paper/Q4 geometry audited; run not yet dispatched | D: ND; PT: yes |
| 1.652293632 | ESFT-gate-law-lite | deepseek-ai/ESFT-gate-law-lite | 4k | NO - rule 11 | non-standalone module; not a complete chat checkpoint | D: ND; PT: yes |
| 1.669408768 | Falcon3-1B-Instruct | tiiuae/Falcon3-1B-Instruct | 8k | YES | rostered (md/models.md) | D: yes (pre) — larger Falcon 3B model (3B; variant not disclosed); PT: yes (instruct) |
| 1.673797776 | HyLo-Llama-4MLA12GDN-64K-SFT | amd/HyLo-Llama-4MLA12GDN-64K-SFT | 128k | NO - rule 5 | rule 5: custom Zebra/HyLo hybrid geometry is not described to the pinned converter/server | D: ND; PT: yes |
| 1.673797776 | HyLo-Llama-4MLA12GDN-8K-SFT | amd/HyLo-Llama-4MLA12GDN-8K-SFT | 128k | NO - rule 5 | rule 5: custom Zebra/HyLo hybrid geometry is not described to the pinned converter/server | D: ND; PT: yes |
| 1.711376384 | SmolLM2-1.7B-magpie-ultra-v0.1-attribution | EleutherAI/SmolLM2-1.7B-magpie-ultra-v0.1-attribution | 8k | YES | rostered (md/models.md); canonical HF API/config/template/paper/Q4 geometry and 16 GiB memory audited (2.46 GiB); exam2 run not dispatched | D: ND; PT: ND (auto-generated card) |
| 1.711376384 | SmolLM2-1.7B-magpie-ultra-v0.1-attribution-lowest | EleutherAI/SmolLM2-1.7B-magpie-ultra-v0.1-attribution-lowest | 8k | YES | rostered (md/models.md); canonical HF API/config/template/paper/Q4 geometry and 16 GiB memory audited (2.46 GiB); exam2 run not dispatched | D: ND; PT: ND (auto-generated card) |
| 1.711376384 | SmolLM2-1.7B-magpie-ultra-v0.1-classification | EleutherAI/SmolLM2-1.7B-magpie-ultra-v0.1-classification | 8k | YES | rostered (md/models.md); canonical HF API/config/template/paper/Q4 geometry and 16 GiB memory audited (2.46 GiB); exam2 run not dispatched | D: ND; PT: ND (auto-generated card) |
| 1.711376384 | SmolLM2-1.7B-magpie-ultra-v0.1-random | EleutherAI/SmolLM2-1.7B-magpie-ultra-v0.1-random | 8k | YES | rostered (md/models.md); canonical HF API/config/template/paper/Q4 geometry and 16 GiB memory audited (2.46 GiB); exam2 run not dispatched | D: ND; PT: ND (auto-generated card) |
| 1.711376384 | SmolLM2-1.7B-magpie-ultra-v1.0-attribution | EleutherAI/SmolLM2-1.7B-magpie-ultra-v1.0-attribution | 8k | YES | rostered (md/models.md); canonical HF API/config/template/paper/Q4 geometry and 16 GiB memory audited (2.46 GiB); exam2 run not dispatched | D: ND; PT: ND (auto-generated card) |
| 1.711376384 | SmolLM2-1.7B-magpie-ultra-v1.0-attribution-lowest | EleutherAI/SmolLM2-1.7B-magpie-ultra-v1.0-attribution-lowest | 8k | YES | rostered (md/models.md); canonical HF API/config/template/paper/Q4 geometry and 16 GiB memory audited (2.46 GiB); exam2 run not dispatched | D: ND; PT: ND (auto-generated card) |
| 1.711376384 | SmolLM2-1.7B-magpie-ultra-v1.0-classification | EleutherAI/SmolLM2-1.7B-magpie-ultra-v1.0-classification | 8k | YES | rostered (md/models.md); canonical HF API/config/template/paper/Q4 geometry and 16 GiB memory audited (2.46 GiB); exam2 run not dispatched | D: ND; PT: ND (auto-generated card) |
| 1.711376384 | SmolLM2-1.7B-magpie-ultra-v1.0-random | EleutherAI/SmolLM2-1.7B-magpie-ultra-v1.0-random | 8k | YES | rostered (md/models.md); canonical HF API/config/template/paper/Q4 geometry and 16 GiB memory audited (2.46 GiB); exam2 run not dispatched | D: ND; PT: ND (auto-generated card) |
| 1.711376384 | SmolLM-1.7B-Instruct | HuggingFaceTB/SmolLM-1.7B-Instruct | 2k | YES | rostered (md/models.md) | D: ND; PT: yes |
| 1.711376384 | SmolLM2-1.7B-Instruct | HuggingFaceTB/SmolLM2-1.7B-Instruct | 8k | YES | rostered (md/models.md) | D: ND; PT: yes |
| 1.711376384 | SmolLM2-1.7B-Instruct-16k | HuggingFaceTB/SmolLM2-1.7B-Instruct-16k | 16k | YES | rostered (md/models.md); config/template/paper/Q4 geometry audited; run not yet dispatched | D: ND; PT: yes |
| 1.711376384 | SmolLM2-1.7B-sft-only | HuggingFaceTB/SmolLM2-1.7B-sft-only | 8k | YES | rostered (md/models.md); canonical HF API/config/template/paper/Q4 geometry and 16 GiB memory audited (2.46 GiB); exam2 run not dispatched | D: ND; PT: yes |
| 1.71406336 | deep-ignorance-lens-sft-ret2-rm100 | EleutherAI/deep-ignorance-lens-sft-ret2-rm100 | 2k | NO - rule 1 | no chat template | D: ND; PT: yes |
| 1.71406336 | deep-ignorance-mu-sft-ret140-up1 | EleutherAI/deep-ignorance-mu-sft-ret140-up1 | 2k | NO - rule 1 | no chat template | D: ND; PT: yes |
| 1.720574976 | qwen3-1.7b-gsm8k-sft | HuggingFaceTB/qwen3-1.7b-gsm8k-sft | 40k | YES | rostered (md/models.md); config/template/paper/Q4 geometry audited; run not yet dispatched | D: ND; PT: yes |
| 1.728801536 | LFM3-1.7B | LiquidAI/LFM3-1.7B | 256k | NO - rule 8 | b13865 now registers Lfm3ForCausalLM in converter/runtime, so the b11669 rule-5 reason is stale; the card primarily targets local agent harnesses and specialized applications (rule 8), with enable_thinking=False documented | D: yes (post) — math/code/tool RL specialist teachers (sizes not disclosed); PT: yes (SFT+RL) |
| 1.738801152 | ESFT-gate-summary-lite | deepseek-ai/ESFT-gate-summary-lite | 4k | NO - rule 11 | non-standalone module; not a complete chat checkpoint | D: ND; PT: yes |
| 1.777088 | PARD-DeepSeek-R1-Distill-Qwen-1.5B | amd/PARD-DeepSeek-R1-Distill-Qwen-1.5B | 128k | NO - rule 2 | reasoning off switch | D: ND; PT: yes |
| 1.777088 | DeepSeek-R1-Distill-Qwen-1.5B | deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B | 128k | NO - rule 2 | reasoning off switch | D: ND; PT: yes |
| 1.777088 | Qwen2.5-1.5B-Instruct-gkd | HuggingFaceH4/Qwen2.5-1.5B-Instruct-gkd | 32k | YES | rostered (md/models.md); canonical HF API/config/template/paper/Q4 geometry and 16 GiB memory audited (2.32 GiB); exam2 run not dispatched | D: yes (post) — teacher name/size not disclosed (GKD); PT: yes (GKD) |
| 1.777088 | AceInstruct-1.5B | nvidia/AceInstruct-1.5B | 128k | YES | rostered (md/models.md); config/template/paper/Q4 geometry audited; run not yet dispatched | D: ND; PT: yes |
| 1.777088 | AceMath-1.5B-Instruct | nvidia/AceMath-1.5B-Instruct | 4k | NO - rule 2 | reasoning/CoT checkpoint without a documented thinking off switch (rule 2) | D: ND; PT: yes |
| 1.777088 | Nemotron-Research-Reasoning-Qwen-1.5B | nvidia/Nemotron-Research-Reasoning-Qwen-1.5B | 128k | NO - rule 2 | reasoning off switch | D: ND; PT: yes |
| 1.777088 | E1-Math-1.5B | Salesforce/E1-Math-1.5B | 128k | NO - rule 2 | reasoning off switch | D: ND; PT: yes |
| 1.791080448 | Hunyuan-1.8B-Instruct | tencent/Hunyuan-1.8B-Instruct | 256k | YES | rostered (md/models.md) | D: ND; PT: yes |
| 1.796995072 | PARD-Llama-4-1B | amd/PARD-Llama-4-1B | 128k | NO - rule 5 | rule 5: parallel draft adaptation, not a standalone causal chat model | D: ND; PT: yes |
| 1.8 | internlm2-chat-1_8b (-sft) | internlm/internlm2-chat-1_8b | 32k | NO - rule 5 | tokenizer.model rejected by pinned converter (sentencepiece: piece must not include null character); all 735 candidates failed at launch, measured -1 placeholder | D: ND; PT: yes |
| 1.836828672 | Qwen1.5-1.8B | Qwen/Qwen1.5-1.8B | 32k | NO - rule 1 | base family | D: ND; PT: no (base) |
| 1.836828672 | Qwen1.5-1.8B-Chat | Qwen/Qwen1.5-1.8B-Chat | 32k | YES | rostered (md/models.md) | D: ND; PT: yes |
| 1.84 | Qwen-1_8B-Chat | Qwen/Qwen-1_8B-Chat | 2k | NO - repo removed | Qwen org no longer hosts Qwen-1_8B-Chat (only base + Int4/Int8 reposts); all 735 candidates 404 at launch, measured -1 placeholder | D: ND; PT: yes |
| 1.867614208 | llm-jp-3-1.8b-instruct | llm-jp/llm-jp-3-1.8b-instruct | 4k | NO - rule 7 | non-English/language-specific checkpoint | D: ND; PT: yes |
| 1.867614208 | llm-jp-3-1.8b-instruct2 | llm-jp/llm-jp-3-1.8b-instruct2 | 4k | NO - rule 7 | non-English/language-specific checkpoint | D: ND; PT: yes |
| 1.867614208 | llm-jp-3-1.8b-instruct3 | llm-jp/llm-jp-3-1.8b-instruct3 | 4k | NO - rule 7 | non-English/language-specific checkpoint | D: ND; PT: yes |
| 1.867614208 | llm-jp-3.1-1.8b-instruct4 | llm-jp/llm-jp-3.1-1.8b-instruct4 | 4k | NO - rule 7 | non-English/language-specific checkpoint | D: ND; PT: yes |
| 1.87992064 | sglang-EAGLE3-Llama-4-Maverick-17B-128E-Instruct-v1 | lmsys/sglang-EAGLE3-Llama-4-Maverick-17B-128E-Instruct-v1 | 1024k | NO - rule 11 | draft/adaptor checkpoint; not standalone | D: ND; PT: yes |
| 1.87992064 | sglang-EAGLE3-Llama-4-Scout-17B-16E-Instruct-v1 | lmsys/sglang-EAGLE3-Llama-4-Scout-17B-16E-Instruct-v1 | 2k | NO - rule 11 | draft/adaptor checkpoint; not standalone | D: ND; PT: yes |
| 1.889 | internlm2.5-1.8B-Chat | internlm/internlm2_5-1_8b-chat | 32k | NO - rule 5 | same tokenizer.model null-character failure as internlm2-chat-1_8b; all 735 candidates failed at launch, measured -1 placeholder | D: ND; PT: yes |
| 1.889110016 | internlm2-chat-1_8b-sft | internlm/internlm2-chat-1_8b-sft | 32k | NO - rule 5 | rule 5: same documented tokenizer failure as internlm2-chat-1_8b; no successful pinned-converter evidence | D: ND; PT: yes |
| 1.889110016 | internlm2-math-plus-1_8b | internlm/internlm2-math-plus-1_8b | 8k | NO - rule 8 | math specialist | D: ND; PT: yes |
| 1.909278176 | FastVLM-1.5B | apple/FastVLM-1.5B | — | NO - rule 5 | converter; LlavaQwen2ForCausalLM | D: ND; PT: yes |
| 1.937768448 | ESFT-token-code-lite | deepseek-ai/ESFT-token-code-lite | 4k | NO - rule 11 | non-standalone module; not a complete chat checkpoint | D: ND; PT: yes |
| 1.961560064 | Youtu-LLM-2B | tencent/Youtu-LLM-2B | 128k | YES | rostered (md/models.md); canonical HF API/config/template/paper/Q4 geometry and 16 GiB memory audited (11.18 GiB); exam2 run not dispatched | D: ND; PT: yes |
| 2.031739904 | Qwen3-1.7B | Qwen/Qwen3-1.7B | 40k | YES | rostered (md/models.md) | D: yes (post) — Qwen3-32B (32B) or Qwen3-235B-A22B (235B total/22B active); PT: yes (multi-stage) |
| 2.031739904 | CoDA-v0-Instruct | Salesforce/CoDA-v0-Instruct | — | NO - rule 5 | converter; CoDALanguageModel | D: ND; PT: yes |
| 2.06554128 | HyLo-Qwen-14MLA14M2-64K-SFT | amd/HyLo-Qwen-14MLA14M2-64K-SFT | 40k | NO - rule 5 | rule 5: custom Zebra/HyLo hybrid geometry is not described to the pinned converter/server | D: ND; PT: yes |
| 2.06554128 | HyLo-Qwen-14MLA14M2-8K-SFT | amd/HyLo-Qwen-14MLA14M2-8K-SFT | 40k | NO - rule 5 | rule 5: custom Zebra/HyLo hybrid geometry is not described to the pinned converter/server | D: ND; PT: yes |
| 2.086979328 | kanana-nano-2.1b-instruct | kakaocorp/kanana-nano-2.1b-instruct | 8k | YES | rostered (md/models.md); canonical HF API/config/template/paper/Q4 geometry and 16 GiB memory audited (2.53 GiB); exam2 run not dispatched | D: yes (pre) — teacher name/size not disclosed; PT: yes (SFT+preference) |
| 2.09719296 | granite-8b-code-instruct-accelerator | ibm-granite/granite-8b-code-instruct-accelerator | — | NO - rule 5 | converter; MLPSpeculatorPreTrainedModel | D: ND; PT: yes |
| 2.136735744 | ESFT-gate-intent-lite | deepseek-ai/ESFT-gate-intent-lite | 4k | NO - rule 11 | non-standalone module; not a complete chat checkpoint | D: ND; PT: yes |
| 2.16794112 | Penguin-VL-2B | tencent/Penguin-VL-2B | — | NO - rule 5 | converter; PenguinVLQwen3ForCausalLM | D: ND; PT: yes |
| 2.18290244 | HyLo-Qwen-14MLA14GDN-64K-SFT | amd/HyLo-Qwen-14MLA14GDN-64K-SFT | 40k | NO - rule 5 | rule 5: custom Zebra/HyLo hybrid geometry is not described to the pinned converter/server | D: ND; PT: yes |
| 2.18290244 | HyLo-Qwen-14MLA14GDN-8K-SFT | amd/HyLo-Qwen-14MLA14GDN-8K-SFT | 40k | NO - rule 5 | rule 5: custom Zebra/HyLo hybrid geometry is not described to the pinned converter/server | D: ND; PT: yes |
| 2.191556608 | Llama-3.3-70B-Instruct-Eagle3 | nvidia/Llama-3.3-70B-Instruct-Eagle3 | 128k | NO - rule 11 | draft/adaptor checkpoint; not standalone | D: ND; PT: yes |
| 2.200345344 | t5gemma-ml-ml-prefixlm-it | google/t5gemma-ml-ml-prefixlm-it | — | NO - rule 11 | T5GemmaForConditionalGeneration is encoder-decoder, not a standalone causal chat checkpoint; pinned converter also lacks this architecture | D: ND; PT: yes |
| 2.200345344 | t5gemma-ml-ml-ul2-it | google/t5gemma-ml-ml-ul2-it | — | NO - rule 11 | T5GemmaForConditionalGeneration is encoder-decoder, not a standalone causal chat checkpoint; pinned converter also lacks this architecture | D: ND; PT: yes |
| 2.239946272 | Bunny-v1_0-2B-zh | BAAI/Bunny-v1_0-2B-zh | — | NO - rule 5 | converter; BunnyQwen2ForCausalLM | D: ND; PT: yes |
| 2.274 | Qwen3-2B | Qwen/Qwen3-2B | 256k | NO - duplicate redirect | HF API redirects to Qwen/Qwen3.5-2B with the same weights; historical results retained | D: ND for this checkpoint; PT: ND for this checkpoint |
| 2.274069824 | Qwen3.5-2B | Qwen/Qwen3.5-2B | 256k | YES | rostered (md/models.md) | D: ND; PT: yes |
| 2.28417382 | HyLo-Qwen-7MLA21GDN-64K-SFT | amd/HyLo-Qwen-7MLA21GDN-64K-SFT | 40k | NO - rule 5 | rule 5: custom Zebra/HyLo hybrid geometry is not described to the pinned converter/server | D: ND; PT: yes |
| 2.28417382 | HyLo-Qwen-7MLA21GDN-8K-SFT | amd/HyLo-Qwen-7MLA21GDN-8K-SFT | 40k | NO - rule 5 | rule 5: custom Zebra/HyLo hybrid geometry is not described to the pinned converter/server | D: ND; PT: yes |
| 2.28417382 | zebra_qwen3_7MLA21GDN_noT_SFT_1M_combined_fCE | amd/zebra_qwen3_7MLA21GDN_noT_SFT_1M_combined_fCE | 40k | NO - rule 5 | rule 5: custom Zebra/HyLo hybrid geometry is not described to the pinned converter/server | D: ND; PT: yes |
| 2.288831488 | Aion-1.0-Instruct-2.3B | microsoft/Aion-1.0-Instruct-2.3B | — | NO - rule 5 | converter; AionInstructForCausalLM | D: ND; PT: yes |
| 2.316824832 | kanana-1.5-2.1b-instruct-2505 | kakaocorp/kanana-1.5-2.1b-instruct-2505 | 32k | YES | rostered (md/models.md); canonical HF API/config/template/paper/Q4 geometry and 16 GiB memory audited (3.50 GiB); exam2 run not dispatched | D: ND; PT: yes |
| 2.344353792 | ESFT-gate-code-lite | deepseek-ai/ESFT-gate-code-lite | 4k | NO - rule 11 | non-standalone module; not a complete chat checkpoint | D: ND; PT: yes |
| 2.506172416 | gemma-1.1-2b-it | google/gemma-1.1-2b-it | 8k | YES | rostered (md/models.md); config/template/paper/Q4 geometry and 16 GiB memory audited (2.52 GiB); pinned Gemma converter/runtime supported; exam2 run not dispatched | D: ND; PT: yes (instruct+RLHF) |
| 2.506172416 | gemma-2b-aps-it | google/gemma-2b-aps-it | 8k | NO - rule 8 | abstractive proposition segmentation/claim extraction specialist; config 8k/head 256 audited | D: ND; PT: yes (SFT) |
| 2.506172416 | gemma-2b-it | google/gemma-2b-it | 8k | YES | rostered (md/models.md) | D: ND; PT: yes |
| 2.51675648 | MiniCPM5-2B | openbmb/MiniCPM5-2B | 128k | YES | rostered (md/models.md) | D: yes (post) — specialized RL teachers (names/sizes not disclosed); PT: yes (SFT+RL+OPD) |
| 2.51675648 | MiniCPM5-2B-Midtrain | openbmb/MiniCPM5-2B-Midtrain | 128k | NO - rule 1 | base model card | D: ND; PT: no (base) |
| 2.51675648 | MiniCPM5-2B-SFT | openbmb/MiniCPM5-2B-SFT | 128k | YES | rostered (md/models.md); config/template/paper/Q4 geometry audited; run not yet dispatched | D: ND; PT: yes |
| 2.533531648 | granite-3.1-2b-instruct | ibm-granite/granite-3.1-2b-instruct | 128k | YES | rostered (md/models.md) | D: ND; PT: yes |
| 2.533531648 | granite-3.2-2b-instruct | ibm-granite/granite-3.2-2b-instruct | 128k | YES | rostered (md/models.md) | D: ND; PT: yes |
| 2.53353984 | granite-3.3-2b-instruct | ibm-granite/granite-3.3-2b-instruct | 128k | YES | rostered (md/models.md) | D: ND; PT: yes |
| 2.56927232 | LFM2-2.6B | LiquidAI/LFM2-2.6B | 125k | YES | rostered (md/models.md); canonical HF API/config/template/paper/Q4 geometry and 16 GiB memory audited (3.06 GiB); exam2 run not dispatched | D: ND; PT: yes |
| 2.56927232 | LFM2-2.6B-Exp | LiquidAI/LFM2-2.6B-Exp | 125k | YES | rostered (md/models.md); canonical HF API/config/template/paper/Q4 geometry and 16 GiB memory audited (3.06 GiB); exam2 run not dispatched | D: no larger (post) — LFM2-2.6B (2.569272320B); PT: yes (RL) |
| 2.56927232 | LFM2-2.6B-Longevity | LiquidAI/LFM2-2.6B-Longevity | 125k | NO - rule 8 | rule 8: biomedical specialist, not general conversational | D: ND; PT: yes |
| 2.56927232 | LFM2-2.6B-Transcript | LiquidAI/LFM2-2.6B-Transcript | 125k | NO - rule 8 | rule 8: meeting-transcript summarization specialist | D: ND; PT: yes |
| 2.614341888 | gemma-2-2b-it | google/gemma-2-2b-it | 8k | YES | rostered (md/models.md) | D: yes (pre+post) — large teacher (name/size not disclosed); PT: yes (SFT+RLHF) |
| 2.614341888 | gemma-2-2b-jpn-it | google/gemma-2-2b-jpn-it | 8k | NO - rule 7 | HF language=ja and Japanese-specific fine-tune; config 8k/head 256 audited | D: ND; PT: yes |
| 2.614341888 | shieldgemma-2b | google/shieldgemma-2b | 8k | NO - rule 8 | safety content-moderation specialist; config 8k/head 256 audited | D: ND; PT: yes |
| 2.614341888 | gemma-2-baku-2b-it | rinna/gemma-2-baku-2b-it | 8k | NO - rule 7 | rule 7: Japanese continued-pretraining/chat-vector variant | D: ND; PT: yes |
| 2.614341888 | Gemma-2-Llama-Swallow-2b-it-v0.1 | tokyotech-llm/Gemma-2-Llama-Swallow-2b-it-v0.1 | 8k | NO - rule 7 | non-English/language-specific checkpoint | D: ND; PT: yes |
| 2.634201088 | granite-3.0-2b-instruct | ibm-granite/granite-3.0-2b-instruct | 4k | YES | rostered (md/models.md) | D: ND; PT: yes |
| 2.68286208 | recurrentgemma-2b-it | google/recurrentgemma-2b-it | — | NO - rule 5 | RecurrentGemmaForCausalLM is absent from the pinned converter/runtime; config window is also missing | D: ND; PT: yes |
| 2.697198592 | LFM2.5-2.6B | LiquidAI/LFM2.5-2.6B | 128k | YES | rostered (md/models.md) | D: no larger (post) — LFM2.5-2.6B SFT-checkpoint specialists (2.6B); PT: yes (SFT+MOPD+RL) |
| 2.7 | phi-2 | microsoft/phi-2 | 2k | NO - rule 1 | base model, no chat template | D: ND; PT: no (base) |
| 2.724880896 | MiniCPM-2B-dpo-bf16-llama-format | openbmb/MiniCPM-2B-dpo-bf16-llama-format | 4k | YES | rostered (md/models.md); canonical HF API/config/template/paper/Q4 geometry and 16 GiB memory audited (2.99 GiB); exam2 run not dispatched | D: ND; PT: yes |
| 2.7249398825 | MiniCPM-2B-sft | openbmb/MiniCPM-2B-sft-bf16 | 4k | YES | rostered (md/models.md) | D: ND; PT: yes |
| 2.75000784 | Nemotron-Flash-3B-Instruct | nvidia/Nemotron-Flash-3B-Instruct | — | NO - rule 5 | converter; NemotronFlashForCausalLM | D: ND; PT: yes |
| 2.7954432 | japanese-stablelm-3b-4e1t-instruct | stabilityai/japanese-stablelm-3b-4e1t-instruct | 4k | NO - rule 6 | head not divisible 32; head dimension 80 | D: ND; PT: yes |
| 2.7954432 | stable-code-instruct-3b | stabilityai/stable-code-instruct-3b | 16k | NO - rule 6 | head not divisible 32; head dimension 80 | D: ND; PT: yes |
| 2.7954432 | stablelm-zephyr-3b | stabilityai/stablelm-zephyr-3b | 4k | NO - rule 6 | head not divisible 32; head dimension 80 | D: ND; PT: yes |
| 2.94773504 | RWKV7-World-2.9B | RWKV/RWKV7-Goose-World3-2.9B-HF | 2k | NO - rule 6 | b13865 registers this RWKV7 converter/runtime architecture, but recurrent state is hard-coded F32 in src/llama-model.cpp; architecture support does not provide the required q4_0/q4_0 cache cell | D: ND; PT: yes (conversational fine-tune) |
| 3.029337472 | AI21-Jamba2-3B | ai21labs/AI21-Jamba2-3B | 256k | YES | rostered (md/models.md) | D: ND; PT: yes |
| 3.036647424 | OpenELM-3B-Instruct | apple/OpenELM-3B-Instruct | — | NO - rule 6 | geometry missing | D: ND; PT: yes |
| 3.06299904 | Hermes-RWKV-v5-3B-HF | EleutherAI/Hermes-RWKV-v5-3B-HF | — | NO - rule 5 | RWKV5 HF architecture is not registered in b13865 conversion/rwkv.py; new RWKV6/7 support does not cover RWKV5 | D: ND; PT: yes |
| 3.075098624 | SmolLM3-3B | HuggingFaceTB/SmolLM3-3B | 64k | YES | rostered (md/models.md) | D: ND; PT: yes |
| 3.075098624 | SmolLM3-3B-GSM8K-SFT | HuggingFaceTB/SmolLM3-3B-GSM8K-SFT | 64k | NO - rule 2 | reasoning/CoT checkpoint without a documented thinking off switch (rule 2) | D: ND; PT: yes |
| 3.085938688 | Qwen2.5-3B | Qwen/Qwen2.5-3B | 32k | NO - rule 1 | base family | D: ND; PT: no (base) |
| 3.085938688 | Qwen2.5-3B-Instruct | Qwen/Qwen2.5-3B-Instruct | 32k | YES | rostered (md/models.md) | D: ND; PT: yes |
| 3.085938688 | Qwen2.5-Coder-3B | Qwen/Qwen2.5-Coder-3B | 32k | NO - rule 1 | base family | D: ND; PT: no (base) |
| 3.085938688 | Qwen2.5-Coder-3B-Instruct | Qwen/Qwen2.5-Coder-3B-Instruct | 32k | YES | rostered (md/models.md); config/template/paper/Q4 geometry audited; run not yet dispatched | D: ND; PT: yes |
| 3.085938688 | xLAM-2-3b-fc-r | Salesforce/xLAM-2-3b-fc-r | 32k | YES | rostered (md/models.md) | D: ND; PT: yes |
| 3.1 | granite-3b-code-instruct-128k | ibm-granite/granite-3b-code-instruct-128k | 125k | NO - rule 6 | head dimension 80 is not divisible by the block size 32 required by q4_0 K/V; the required matched cell cannot serve | D: ND; PT: yes |
| 3.1 | granite-3b-code-instruct-2k | ibm-granite/granite-3b-code-instruct-2k | 2k | NO - replaced | superseded by granite-3b-code-instruct-128k; slot reassigned to gemma-4-e2b-it | D: ND; PT: yes |
| 3.11267584 | Instella-3B-Instruct | amd/Instella-3B-Instruct | — | NO - rule 5 | converter; InstellaForCausalLM | D: ND; PT: yes |
| 3.11267584 | Instella-3B-Long-Instruct | amd/Instella-3B-Long-Instruct | — | NO - rule 5 | converter; InstellaForCausalLM | D: ND; PT: yes |
| 3.11267584 | Instella-3B-Math | amd/Instella-3B-Math | — | NO - rule 5 | converter; InstellaForCausalLM | D: ND; PT: yes |
| 3.11267584 | Instella-3B-Math-SFT | amd/Instella-3B-Math-SFT | — | NO - rule 5 | converter; InstellaForCausalLM | D: ND; PT: yes |
| 3.11267584 | Instella-3B-SFT | amd/Instella-3B-SFT | — | NO - rule 5 | converter; InstellaForCausalLM | D: ND; PT: yes |
| 3.149392384 | Falcon-H1-3B-Instruct | tiiuae/Falcon-H1-3B-Instruct | 128k | YES | rostered (md/models.md) | D: ND; PT: yes |
| 3.161073728 | Bunny-v1_0-3B-zh | BAAI/Bunny-v1_0-3B-zh | — | NO - rule 5 | converter; BunnyMiniCPMForCausalLM | D: ND; PT: yes |
| 3.191396096 | granite-4.0-h-micro | ibm-granite/granite-4.0-h-micro | 128k | YES | rostered (md/models.md); config/template/paper/Q4 geometry audited; run not yet dispatched | D: ND; PT: yes |
| 3.197 | AI21-Jamba-Reasoning-3B | ai21labs/AI21-Jamba-Reasoning-3B | 256k | NO - rule 2 | no reasoning off switch (no enable_thinking in chat template; Reasoning name) — measured -1 confirms; level-0 time_limit on all quants | D: ND; PT: yes (SFT+DPO+RL) |
| 3.204165888 | RLPR-Gemma2-2B-it | openbmb/RLPR-Gemma2-2B-it | 8k | NO - rule 2 | reasoning/CoT checkpoint without a documented thinking off switch (rule 2) | D: ND; PT: yes |
| 3.212749824 | Llama-3.2-3B-Instruct | meta-llama/Llama-3.2-3B-Instruct | 128k | YES | rostered (md/models.md) | D: yes (pre) — Llama-3.1 8B (8B) pruning; Llama-3.1 8B (8B) and 70B (70B) logits; PT: yes (instruct) |
| 3.212749824 | DeepHermes-3-Llama-3-3B-Preview | NousResearch/DeepHermes-3-Llama-3-3B-Preview | 128k | NO - rule 2 | reasoning off switch | D: ND; PT: yes |
| 3.212749824 | Hermes-3-Llama-3.2-3B | NousResearch/Hermes-3-Llama-3.2-3B | 128k | YES | rostered (md/models.md); canonical HF API/config/template/paper/Q4 geometry and 16 GiB memory audited (6.80 GiB); exam2 run not dispatched | D: ND; PT: yes |
| 3.227655168 | Falcon3-3B-Instruct | tiiuae/Falcon3-3B-Instruct | 32k | YES | rostered (md/models.md) | D: yes (pre) — Falcon3-7B-Base (7B); PT: yes (instruct) |
| 3.298793472 | granite-3.1-3b-a800m-instruct | ibm-granite/granite-3.1-3b-a800m-instruct | 128k | YES | rostered (md/models.md); config/template/paper/Q4 geometry audited; run not yet dispatched | D: ND; PT: yes |
| 3.306181952 | stablecode-instruct-alpha-3b | stabilityai/stablecode-instruct-alpha-3b | 4k | NO - rule 6 | head dimension 80 is not divisible by 32 for legacy q4_0 K/V; config 4k audited | D: ND; PT: yes |
| 3.34922752 | tiny-aya-earth | CohereLabs/tiny-aya-earth | 8k | YES | rostered (md/models.md); config/template/paper/Q4 geometry and 16 GiB memory audited (3.10 GiB); pinned Cohere2 converter/runtime supported; exam2 run not dispatched | D: ND; PT: yes (SFT+preference) |
| 3.34922752 | tiny-aya-fire | CohereLabs/tiny-aya-fire | 8k | YES | rostered (md/models.md); config/template/paper/Q4 geometry and 16 GiB memory audited (3.10 GiB); pinned Cohere2 converter/runtime supported; exam2 run not dispatched | D: ND; PT: yes (SFT+preference) |
| 3.34922752 | tiny-aya-global | CohereLabs/tiny-aya-global | 8k | YES | rostered (md/models.md); config/template/paper/Q4 geometry and 16 GiB memory audited (3.10 GiB); pinned Cohere2 converter/runtime supported; exam2 run not dispatched | D: ND; PT: yes (SFT+preference) |
| 3.34922752 | tiny-aya-water | CohereLabs/tiny-aya-water | 8k | YES | rostered (md/models.md); config/template/paper/Q4 geometry and 16 GiB memory audited (3.10 GiB); pinned Cohere2 converter/runtime supported; exam2 run not dispatched | D: ND; PT: yes (SFT+preference) |
| 3.350243328 | tiny-aya-en-thinker | CohereLabs/tiny-aya-en-thinker | 4883k | YES | rostered (md/models.md); HF API/card/chat template/family report and cached Cohere2 Q4 geometry audited; enable_thinking=False documented; prior audit config window 5,000,000 (card says 32K) retained; exam2 run not dispatched | D: ND; PT: yes (SFT; reasoning toggle) |
| 3.350243328 | tiny-aya-l2-thinker | CohereLabs/tiny-aya-l2-thinker | 4883k | YES | rostered (md/models.md); HF API/card/chat template/family report and cached Cohere2 Q4 geometry audited; enable_thinking=False documented; prior audit config window 5,000,000 (card says 32K) retained; exam2 run not dispatched | D: ND; PT: yes (SFT; reasoning toggle) |
| 3.374295552 | granite-3.0-3b-a800m-instruct | ibm-granite/granite-3.0-3b-a800m-instruct | 4k | YES | rostered (md/models.md); config/template/paper/Q4 geometry audited; run not yet dispatched | D: ND; PT: yes |
| 3.40283648 | granite-4.0-micro | ibm-granite/granite-4.0-micro | 128k | YES | rostered (md/models.md) | D: ND; PT: yes |
| 3.40283648 | granite-4.1-3b | ibm-granite/granite-4.1-3b | 128k | YES | rostered (md/models.md) | D: ND; PT: yes |
| 3.508972032 | kanana-2-3b-instruct | kakaocorp/kanana-2-3b-instruct | 32k | NO - rule 2 | reasoning off switch | D: ND; PT: yes |
| 3.605850688 | NOSA-3B | openbmb/NOSA-3B | — | NO - rule 5 | converter; SparseLlamaForCausalLM | D: ND; PT: yes |
| 3.6597376 | granite-4.1-3b-llmon-preview | ibm-granite/granite-4.1-3b-llmon-preview | 128k | YES | rostered (md/models.md); canonical HF API/config/template/paper/Q4 geometry and 16 GiB memory audited (5.93 GiB); exam2 run not dispatched | D: ND; PT: yes |
| 3.6597376 | granite-4.2-3b | ibm-granite/granite-4.2-3b | 128k | YES | rostered (md/models.md) | D: ND; PT: yes |
| 3.663237104 | Zebra-Llama-3B-14MLA-14Mamba-SFT | amd/Zebra-Llama-3B-14MLA-14Mamba-SFT | 128k | NO - rule 5 | rule 5: custom Zebra/HyLo hybrid geometry is not described to the pinned converter/server | D: ND; PT: yes |
| 3.741325312 | SwaFlow-3B-EMA-Instruct | tokyotech-llm/SwaFlow-3B-EMA-Instruct | — | NO - rule 5 | converter | D: ND; PT: yes |
| 3.741325312 | SwaFlow-3B-Instruct | tokyotech-llm/SwaFlow-3B-Instruct | — | NO - rule 5 | converter | D: ND; PT: yes |
| 3.755220288 | Phi-tiny-MoE-instruct | microsoft/Phi-tiny-MoE-instruct | 4k | YES | rostered (md/models.md); config/template/paper/Q4 geometry audited; run not yet dispatched | D: ND; PT: yes |
| 3.821079552 | phi-3-mini-128k-instruct | microsoft/Phi-3-mini-128k-instruct | 128k | YES | rostered (md/models.md); config/chat template/family report/pinned Phi3 converter and Q4 head geometry audited (head 96); exam2 run not dispatched | D: ND; PT: yes |
| 3.75824256 | japanese-gpt-neox-3.6b-instruction-ppo | rinna/japanese-gpt-neox-3.6b-instruction-ppo | 2k | NO - rule 1 | no chat template | D: ND; PT: yes |
| 3.75824256 | japanese-gpt-neox-3.6b-instruction-sft-v2 | rinna/japanese-gpt-neox-3.6b-instruction-sft-v2 | 2k | NO - rule 1 | no chat template | D: ND; PT: yes |
| 3.766980608 | t5gemma-xl-xl-prefixlm-it | google/t5gemma-xl-xl-prefixlm-it | — | NO - rule 11 | T5GemmaForConditionalGeneration is encoder-decoder, not a standalone causal chat checkpoint; pinned converter also lacks this architecture | D: ND; PT: yes |
| 3.766980608 | t5gemma-xl-xl-ul2-it | google/t5gemma-xl-xl-ul2-it | — | NO - rule 11 | T5GemmaForConditionalGeneration is encoder-decoder, not a standalone causal chat checkpoint; pinned converter also lacks this architecture | D: ND; PT: yes |
| 3.782913024 | llm-jp-3-3.7b-instruct | llm-jp/llm-jp-3-3.7b-instruct | 4k | NO - rule 7 | non-English/language-specific checkpoint | D: ND; PT: yes |
| 3.782913024 | llm-jp-3-3.7b-instruct2 | llm-jp/llm-jp-3-3.7b-instruct2 | 4k | NO - rule 7 | non-English/language-specific checkpoint | D: ND; PT: yes |
| 3.782913024 | llm-jp-3-3.7b-instruct3 | llm-jp/llm-jp-3-3.7b-instruct3 | 4k | NO - rule 7 | non-English/language-specific checkpoint | D: ND; PT: yes |
| 3.783594544 | Zebra-Llama-3B-6MLA-22Mamba-SFT | amd/Zebra-Llama-3B-6MLA-22Mamba-SFT | 128k | NO - rule 5 | rule 5: custom Zebra/HyLo hybrid geometry is not described to the pinned converter/server | D: ND; PT: yes |
| 3.796122368 | bilingual-gpt-neox-4b-instruction-sft | rinna/bilingual-gpt-neox-4b-instruction-sft | 2k | NO - rule 1 | no chat template | D: ND; PT: yes |
| 3.821079552 | MediPhi | microsoft/MediPhi | 128k | NO - rule 8 | rule 8: medical/clinical-specialized checkpoint | D: ND; PT: yes |
| 3.821079552 | MediPhi-Clinical | microsoft/MediPhi-Clinical | 128k | NO - rule 8 | rule 8: medical/clinical-specialized checkpoint | D: ND; PT: yes |
| 3.821079552 | MediPhi-Guidelines | microsoft/MediPhi-Guidelines | 128k | NO - rule 8 | rule 8: medical/clinical-specialized checkpoint | D: ND; PT: yes |
| 3.821079552 | MediPhi-Instruct | microsoft/MediPhi-Instruct | 128k | NO - rule 8 | rule 8: medical/clinical-specialized checkpoint | D: ND; PT: yes |
| 3.821079552 | MediPhi-MedCode | microsoft/MediPhi-MedCode | 128k | NO - rule 8 | rule 8: medical/clinical-specialized checkpoint | D: ND; PT: yes |
| 3.821079552 | MediPhi-MedWiki | microsoft/MediPhi-MedWiki | 128k | NO - rule 8 | rule 8: medical/clinical-specialized checkpoint | D: ND; PT: yes |
| 3.821079552 | MediPhi-PubMed | microsoft/MediPhi-PubMed | 128k | NO - rule 8 | rule 8: medical/clinical-specialized checkpoint | D: ND; PT: yes |
| 3.821079552 | Phi-3-mini-4k-instruct | microsoft/Phi-3-mini-4k-instruct | 4k | YES | rostered (md/models.md); earlier conversion/time_limit artifacts cleared for rerun | D: ND; PT: yes |
| 3.821079552 | Phi-3.5-mini-instruct | microsoft/Phi-3.5-mini-instruct | 128k | YES | rostered (md/models.md); earlier conversion/time_limit artifacts cleared for rerun | D: ND; PT: yes |
| 3.83165952 | Nemotron-Labs-Diffusion-3B | nvidia/Nemotron-Labs-Diffusion-3B | — | NO - rule 5 | converter; NemotronLabsDiffusionModel | D: ND; PT: yes |
| 3.834051618 | Nemotron-Labs-Sigma-3B | nvidia/Nemotron-Labs-Sigma-3B | — | NO - rule 5 | converter; NemotronLabsSigmaModel | D: ND; PT: yes |
| 3.834051618 | Nemotron-Labs-Sigma-3B-instruct | nvidia/Nemotron-Labs-Sigma-3B-instruct | — | NO - rule 5 | converter; NemotronLabsSigmaModel | D: ND; PT: yes |
| — | Phi-4-mini-instruct-w4a16-llmcompressor | amd/Phi-4-mini-instruct-w4a16-llmcompressor | 128k | NO - rule 3 | rule 3: third-party AMD pack-quantized w4a16 repack of microsoft/Phi-4-mini-instruct; packed I32/BF16 metadata gives no logical parameter count | D: ND; PT: yes |
| 3.83602176 | phi-4-mini-instruct | microsoft/Phi-4-mini-instruct | 128k | YES | rostered (md/models.md); earlier conversion/time_limit artifacts cleared for rerun | D: ND; PT: yes |
| 3.83602176 | Phi-4-mini-reasoning | microsoft/Phi-4-mini-reasoning | 128k | NO - rule 2 | reasoning off switch | D: ND; PT: yes |
| 3.849090048 | Ministral-3-3B-Instruct-2512 | mistralai/Ministral-3-3B-Instruct-2512 | 256k | YES | rostered (md/models.md) | D: yes (pre) — Mistral Small 3.1 (24B); PT: yes (SFT+ODPO) |
| 3.849090048 | Ministral-3-3B-Instruct-2512-BF16 | mistralai/Ministral-3-3B-Instruct-2512-BF16 | — | NO - rule 5 | converter | D: ND; PT: yes |
| 3.852562944 | Phi-4-mini-flash-reasoning | microsoft/Phi-4-mini-flash-reasoning | — | NO - rule 5 | converter; Phi4FlashForCausalLM | D: ND; PT: yes |
| 3.90181888 | StdMoE_1b4b_130B | allenai/StdMoE_1b4b_130B | — | NO - rule 5 | converter; EmoForCausalLM | D: ND; PT: yes |
| 3.917172288 | granite-4.0-h-tiny-reap-50-llmcompressor | amd/granite-4.0-h-tiny-reap-50-llmcompressor | 128k | NO - rule 3 | rule 3: third-party AMD REAP-pruned repack of ibm-granite/granite-4.0-h-tiny; BF16 parameter count retained | D: ND; PT: yes |
| 3.947117312 | bilingual-gpt-neox-4b-instruction-ppo | rinna/bilingual-gpt-neox-4b-instruction-ppo | 2k | NO - rule 1 | no chat template | D: ND; PT: yes |
| 3.95036928 | Qwen1.5-4B | Qwen/Qwen1.5-4B | 32k | NO - rule 1 | base family | D: ND; PT: no (base) |
| 3.95036928 | Qwen1.5-4B-Chat | Qwen/Qwen1.5-4B-Chat | 32k | YES | rostered (md/models.md); config/template/paper/Q4 geometry audited; run not yet dispatched | D: ND; PT: yes |
| 3.9713815 | HyLo-Llama-14MLA14GDN-64K-SFT | amd/HyLo-Llama-14MLA14GDN-64K-SFT | 128k | NO - rule 5 | rule 5: custom Zebra/HyLo hybrid geometry is not described to the pinned converter/server | D: ND; PT: yes |
| 3.9713815 | HyLo-Llama-14MLA14GDN-8K-SFT | amd/HyLo-Llama-14MLA14GDN-8K-SFT | 128k | NO - rule 5 | rule 5: custom Zebra/HyLo hybrid geometry is not described to the pinned converter/server | D: ND; PT: yes |
| 3.973556832 | NVIDIA-Nemotron-3-Nano-4B-BF16 | nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16 | 256k | YES | rostered (md/models.md); config/template/paper/Q4 geometry audited; run not yet dispatched | D: yes (post) — NVIDIA-Nemotron-Nano-9B-v2 (9B) compression; PT: yes (SFT+RL) |
| 3.97522944 | NVIDIA-Nemotron-Labs-Dory1.0-4B-BF16 | nvidia/NVIDIA-Nemotron-Labs-Dory1.0-4B-BF16 | — | NO - rule 5 | converter; DoryForCausalLM | D: ND; PT: yes |
| 4.022468096 | SimpleSD-4B-instruct | apple/SimpleSD-4B-instruct | 256k | YES | rostered (md/models.md); canonical HF API/config/template/paper/Q4 geometry and 16 GiB memory audited (13.44 GiB); exam2 run not dispatched | D: no larger (post) — self-distillation from Qwen3-4B-Instruct-2507 (4.022468096B); PT: yes (SFT) |
| 4.022468096 | SimpleSD-4B-thinking | apple/SimpleSD-4B-thinking | 256k | NO - rule 2 | reasoning off switch | D: ND; PT: yes |
| 4.022468096 | deepmath-v1 | Intel/deepmath-v1 | 256k | NO - rule 2 | reasoning off switch | D: ND; PT: yes |
| 4.022468096 | Privasis-Cleaner-4B | nvidia/Privasis-Cleaner-4B | 40k | NO - rule 11 | non-standalone module; not a complete chat checkpoint | D: ND; PT: yes |
| 4.022468096 | AgentCPM-Explore | openbmb/AgentCPM-Explore | 256k | NO - rule 8 | agent or specialist | D: ND; PT: yes |
| 4.022468096 | Qwen3-4B | Qwen/Qwen3-4B | 40k | YES | rostered (md/models.md); restored by the 128-model expansion; historical results retained | D: ND; PT: yes |
| 4.022468096 | Qwen3-4B-Instruct-2507 | Qwen/Qwen3-4B-Instruct-2507 | 256k | YES | rostered (md/models.md); earlier conversion/time_limit artifacts cleared for rerun | D: ND for this update; PT: yes (multi-stage) |
| 4.022468096 | Qwen3-4B-SafeRL | Qwen/Qwen3-4B-SafeRL | 40k | NO - rule 8 | safety specialized | D: ND; PT: yes |
| 4.022468096 | Qwen3-4B-Thinking-2507 | Qwen/Qwen3-4B-Thinking-2507 | 256k | NO - rule 2 | base or no reasoning toggle | D: ND; PT: yes |
| 4.05549824 | finetuned-reworded-Qwen3-4B-public | EleutherAI/finetuned-reworded-Qwen3-4B-public | 40k | YES | rostered (md/models.md); canonical HF API/config/template/paper/Q4 geometry and 16 GiB memory audited (4.91 GiB); exam2 run not dispatched | D: ND; PT: yes |
| 4.074005189 | MiniCPM3-4B | openbmb/MiniCPM3-4B | 32k | YES | rostered (md/models.md); earlier conversion/time_limit artifacts cleared for rerun | D: ND; PT: ND |
| 4.116202816 | NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16 | nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16 | — | NO - rule 5 | converter; Dory2ForCausalLM | D: ND; PT: yes |
| 4.14662144 | Phi-3-vision-128k-instruct | microsoft/Phi-3-vision-128k-instruct | — | NO - rule 5 | converter; Phi3VForCausalLM | D: ND; PT: yes |
| 4.14998016 | granite-switch-4.1-3b-preview | ibm-granite/granite-switch-4.1-3b-preview | 128k | NO - rule 11 | rule 11: embedded activated-LoRA adapters and custom switch/Mellea serving workflow; not a plain standalone causal chat checkpoint | D: ND; PT: yes |
| 4.179704832 | Riva-Translate-4B-Instruct | nvidia/Riva-Translate-4B-Instruct | 8k | NO - rule 8 | translation specialized | D: ND; PT: yes |
| 4.179704832 | Riva-Translate-4B-Instruct-v1.1 | nvidia/Riva-Translate-4B-Instruct-v1.1 | 8k | NO - rule 8 | translation specialized | D: ND; PT: yes |
| 4.179704832 | Riva-Translate-4B-Instruct-v2 | nvidia/Riva-Translate-4B-Instruct-v2 | 8k | NO - rule 8 | translation specialized | D: ND; PT: yes |
| 4.190509056 | Nemotron-4-Mini-Hindi-4B-Instruct | nvidia/Nemotron-4-Mini-Hindi-4B-Instruct | 4k | NO - rule 7 | rule 7: Hindi/Indian-context continued-pretraining variant, not general conversational | D: ND; PT: yes |
| 4.22175744 | Hunyuan-4B-Instruct | tencent/Hunyuan-4B-Instruct | 256k | YES | rostered (md/models.md) | D: ND; PT: yes |
| 4.236704802 | Nemotron-Labs-Sigma-distill-3B-nfe16 | nvidia/Nemotron-Labs-Sigma-distill-3B-nfe16 | — | NO - rule 5 | converter; NemotronLabsSigmaModel | D: ND; PT: yes |
| 4.236704802 | Nemotron-Labs-Sigma-distill-3B-nfe2 | nvidia/Nemotron-Labs-Sigma-distill-3B-nfe2 | — | NO - rule 5 | converter; NemotronLabsSigmaModel | D: ND; PT: yes |
| 4.236704802 | Nemotron-Labs-Sigma-distill-3B-nfe4 | nvidia/Nemotron-Labs-Sigma-distill-3B-nfe4 | — | NO - rule 5 | converter; NemotronLabsSigmaModel | D: ND; PT: yes |
| 4.236704802 | Nemotron-Labs-Sigma-distill-3B-nfe8 | nvidia/Nemotron-Labs-Sigma-distill-3B-nfe8 | — | NO - rule 5 | converter; NemotronLabsSigmaModel | D: ND; PT: yes |
| 4.236704802 | Nemotron-Labs-Sigma-distill-spec-3B | nvidia/Nemotron-Labs-Sigma-distill-spec-3B | — | NO - rule 5 | converter; NemotronLabsSigmaModel | D: ND; PT: yes |
| 4.26212768 | Bunny-v1_0-4B | BAAI/Bunny-v1_0-4B | — | NO - rule 5 | converter; BunnyPhi3ForCausalLM | D: ND; PT: yes |
| 4.267821452 | HyLo-Llama-6MLA22GDN-64K-SFT | amd/HyLo-Llama-6MLA22GDN-64K-SFT | 128k | NO - rule 5 | rule 5: custom Zebra/HyLo hybrid geometry is not described to the pinned converter/server | D: ND; PT: yes |
| 4.267821452 | HyLo-Llama-6MLA22GDN-8K-SFT | amd/HyLo-Llama-6MLA22GDN-8K-SFT | 128k | NO - rule 5 | rule 5: custom Zebra/HyLo hybrid geometry is not described to the pinned converter/server | D: ND; PT: yes |
| 4.26903968 | Bunny-v1_1-4B | BAAI/Bunny-v1_1-4B | — | NO - rule 5 | converter; BunnyPhi3ForCausalLM | D: ND; PT: yes |
| 4.300079472 | gemma-3-4b-it | google/gemma-3-4b-it | 128k | YES | rostered (md/models.md); earlier conversion/time_limit artifacts cleared for rerun | D: yes (pre+post) — large IT teacher (name/size not disclosed); PT: yes (IT+RL) |
| 4.300079472 | Nemotron-Content-Safety-Reasoning-4B | nvidia/Nemotron-Content-Safety-Reasoning-4B | 128k | NO - rule 8 | content-safety guardrail/moderation specialist; config 128k/head 256 audited | D: ND; PT: yes |
| 4.327984128 | glm-edge-4b-chat | zai-org/glm-edge-4b-chat | 8k | NO - rule 7 | rule 7: official HF card/metadata provides no English-capability evidence; GLM-4 lineage report does not supply that missing language evidence | D: ND; PT: yes |
| 4.411424256 | hebrew-math-tutor-v1 | Intel/hebrew-math-tutor-v1 | 256k | NO - rule 2 | reasoning off switch | D: ND; PT: yes |
| 4.411424256 | Efficient-DLM-4B | nvidia/Efficient-DLM-4B | — | NO - rule 5 | converter; EfficientDLM | D: ND; PT: yes |
| 4.411424256 | Nemotron-Research-GooseReason-4B-Instruct | nvidia/Nemotron-Research-GooseReason-4B-Instruct | 256k | NO - rule 2 | reasoning off switch | D: ND; PT: yes |
| 4.41264128 | xgen-small-4B-instruct-r | Salesforce/xgen-small-4B-instruct-r | 256k | YES | rostered (md/models.md); config/template/paper/Q4 geometry audited; run not yet dispatched | D: ND; PT: yes |
| 4.48922304 | Nemotron-H-4B-Instruct-128K | nvidia/Nemotron-H-4B-Instruct-128K | 128k | YES | rostered (md/models.md); config/template/paper/Q4 geometry audited; run not yet dispatched | D: ND; PT: yes |
| 4.512746496 | Llama-3.1-Nemotron-Nano-4B-v1.1 | nvidia/Llama-3.1-Nemotron-Nano-4B-v1.1 | 128k | YES | rostered (md/models.md); config/template/paper/Q4 geometry audited; run not yet dispatched | D: yes (pre) — Llama-3.1-8B (8B) pruning/distillation; PT: yes (SFT+RPO) |
| — | Llama-3.1-8B-Instruct-w4a16-asym-torchao-v0.17.0 | amd/Llama-3.1-8B-Instruct-w4a16-asym-torchao-v0.17.0 | 128k | NO - rule 3 | rule 3: third-party AMD torchao w4a16 repack of meta-llama/Llama-3.1-8B-Instruct; packed U8/BF16 metadata gives no logical parameter count | D: ND; PT: yes |
| 4.659865088 | Qwen3.5-4B | Qwen/Qwen3.5-4B | 256k | YES | rostered (md/models.md); earlier conversion/time_limit artifacts cleared for rerun | D: ND; PT: yes |
| 4.817060361 | BLIP3o-NEXT-SFT-3B | Salesforce/BLIP3o-NEXT-SFT-3B | — | NO - rule 5 | converter; blip3oQwenForCausalLM | D: ND; PT: yes |
| 4.832 | Apriel-5B-Instruct | ServiceNow-AI/Apriel-5B-Instruct | 16k | NO - rule 5 | AprielForCausalLM remains unregistered in the b13865 converter/runtime; new Apriel jinja templates do not add architecture support | D: ND; PT: yes |
| 5.123178051 | gemma-4-e2b-it | google/gemma-4-E2B-it | 128k | YES | rostered (md/models.md); restored by the 128-model expansion; historical results retained | D: ND; PT: yes |
| 5.439438272 | gemma-3n-E2B-it | google/gemma-3n-E2B-it | 32k | YES | rostered (md/models.md); restored by the 128-model expansion; historical results retained | D: ND; PT: yes |
| 5.574460384 | Phi4-multimodal-instruct | amd/Phi4-multimodal-instruct | 128k | NO - rule 10 | Phi4MM multimodal checkpoint with non-text modalities; pinned converter also lacks Phi4MMForCausalLM | D: ND; PT: yes |
| 5.59685376 | t5gemma-2b-2b-prefixlm-it | google/t5gemma-2b-2b-prefixlm-it | — | NO - rule 11 | T5GemmaForConditionalGeneration is encoder-decoder, not a standalone causal chat checkpoint; pinned converter also lacks this architecture | D: ND; PT: yes |
| 5.59685376 | t5gemma-2b-2b-ul2-it | google/t5gemma-2b-2b-ul2-it | — | NO - rule 11 | T5GemmaForConditionalGeneration is encoder-decoder, not a standalone causal chat checkpoint; pinned converter also lacks this architecture | D: ND; PT: yes |
| 6.06103552 | Yi-1.5-6B-Chat | 01-ai/Yi-1.5-6B-Chat | 4k | YES | rostered (md/models.md); restored by the 128-model expansion; historical results retained | D: ND; PT: yes |
| 6.06103552 | Yi-6B-Chat | 01-ai/Yi-6B-Chat | 4k | YES | rostered (md/models.md); config/template/paper/Q4 geometry audited; run not yet dispatched | D: ND; PT: yes |
| 6.06103552 | Yi-6B-Chat-4bits | 01-ai/Yi-6B-Chat-4bits | 4k | NO - rule 5 | rule 5: quant_method=awq has no dequantization path in the pinned b13865 converter; logical count cross-checked against BF16 01-ai/Yi-6B-Chat and the matching logical tensor set (packed I32/F16 map not summed) | D: ND; PT: yes |
| 6.062166016 | Yi-6B-Chat-8bits | 01-ai/Yi-6B-Chat-8bits | 4k | YES | rostered (md/models.md); first-party standard-layout 8-bit GPTQ tensors match the pinned b13865 dequant_gptq path and optional attention/MLP bias runtime; config/chat template/Yi report/Q4 head geometry audited; logical count is the BF16 sibling plus 224 header-verified F16 bias tensors (1,130,496 params); 16 GiB memory estimate 4.50 GiB; exam2 run not dispatched | D: ND; PT: yes |
| 6.243584032 | chatglm3-6b | zai-org/chatglm3-6b | — | NO - rule 6 | geometry missing | D: ND; PT: yes |
| 6.671539776 | granite-4.0-tiny-preview | ibm-granite/granite-4.0-tiny-preview | 128k | NO - rule 2 | reasoning off switch | D: ND; PT: yes |
| 6.738415616 | WildLlama-7b-assistant-only | allenai/WildLlama-7b-assistant-only | 4k | NO - rule 5 | manual chatbot prompt only; no tokenizer chat template or chat_template.jinja for the pinned --jinja serving workflow; config 4k/head 128 audited | D: ND; PT: yes |
| 6.738415616 | WildLlama-7b-user-assistant | allenai/WildLlama-7b-user-assistant | 4k | NO - rule 5 | manual chatbot prompt only; no tokenizer chat template or chat_template.jinja for the pinned --jinja serving workflow; config 4k/head 128 audited | D: ND; PT: yes |
| 6.738415616 | PinkElephants-OpenHermes-7B-DPO | EleutherAI/PinkElephants-OpenHermes-7B-DPO | 4k | NO - rule 8 | rule 8: Direct Principle Feedback checkpoint is specifically trained for Pink Elephant topic-avoidance research (paper https://arxiv.org/abs/2402.07896), not a general-purpose release | D: ND; PT: yes |
| 6.738415616 | Nous-Hermes-llama-2-7b | NousResearch/Nous-Hermes-llama-2-7b | 4k | NO - rule 1 | no chat template | D: ND; PT: yes |
| 6.738415616 | youri-7b-chat | rinna/youri-7b-chat | 4k | NO - rule 1 | no chat template | D: ND; PT: yes |
| 6.738415616 | youri-7b-instruction | rinna/youri-7b-instruction | 4k | NO - rule 1 | no chat template | D: ND; PT: yes |
| 6.738415616 | Swallow-7b-NVE-instruct-hf | tokyotech-llm/Swallow-7b-NVE-instruct-hf | 4k | NO - rule 1 | no chat template | D: ND; PT: yes |
| 6.738417664 | longchat-7b-v1.5-32k | lmsys/longchat-7b-v1.5-32k | 4k | NO - rule 1 | no chat template | D: ND; PT: yes |
| 6.738417664 | Llama-2-7b-chat-hf | meta-llama/Llama-2-7b-chat-hf | 4k | YES | rostered (md/models.md); canonical HF API/config/template/paper/Q4 geometry and 16 GiB memory audited (5.37 GiB); pinned Llama converter/runtime supported; exam2 run not dispatched | D: ND; PT: yes |
| 6.738417664 | Llama-2-7b-chat-hf | NousResearch/Llama-2-7b-chat-hf | 4k | NO - rule 1 | no chat template | D: ND; PT: yes |
| 6.738417664 | japanese-stablelm-instruct-beta-7b | stabilityai/japanese-stablelm-instruct-beta-7b | 4k | NO - rule 1 | no chat template | D: ND; PT: yes |
| 6.738481152 | granite-7b-instruct | ibm-granite/granite-7b-instruct | 4k | YES | rostered (md/models.md); config/template/paper/Q4 geometry audited; run not yet dispatched | D: ND; PT: yes |
| 6.738546688 | ELYZA-japanese-CodeLlama-7b-instruct | elyza/ELYZA-japanese-CodeLlama-7b-instruct | 16k | NO - rule 1 | no chat template | D: ND; PT: yes |
| 6.738546688 | CodeLlama-7b-Instruct-hf | meta-llama/CodeLlama-7b-Instruct-hf | 16k | YES | rostered (md/models.md); broad code-chat/instruct checkpoint under the existing coder precedent; canonical HF API/config/template/paper/Q4 geometry and 16 GiB memory audited (7.06 GiB); pinned Llama converter/runtime supported; exam2 run not dispatched | D: ND; PT: yes |
| 6.738546688 | CodeLlama-7b-Instruct-hf-flash | NousResearch/CodeLlama-7b-Instruct-hf-flash | 16k | NO - rule 1 | no chat template | D: ND; PT: yes |
| 6.740512768 | deepseek-coder-6.7b-instruct | deepseek-ai/deepseek-coder-6.7b-instruct | 16k | YES | rostered (md/models.md); canonical HF API/config/template/paper/Q4 geometry and 16 GiB memory audited (7.06 GiB); exam2 run not dispatched | D: ND; PT: yes |
| 6.829969408 | Swallow-7b-instruct-hf | tokyotech-llm/Swallow-7b-instruct-hf | 4k | NO - rule 1 | no chat template | D: ND; PT: yes |
| 6.829969408 | Swallow-7b-instruct-v0.1 | tokyotech-llm/Swallow-7b-instruct-v0.1 | 4k | NO - rule 7 | non-English/language-specific checkpoint | D: ND; PT: yes |
| 6.85625344 | deep-ignorance-cb-sft-ret2-rm10-orth5 | EleutherAI/deep-ignorance-cb-sft-ret2-rm10-orth5 | 2k | NO - rule 1 | no chat template | D: ND; PT: yes |
| 6.85625344 | deep-ignorance-e2e-strong-filter-instruct-test | EleutherAI/deep-ignorance-e2e-strong-filter-instruct-test | 2k | NO - rule 9 | test or random checkpoint | D: ND; PT: ND |
| 6.85625344 | deep-ignorance-e2e-strong-filter-instruct-test-v2 | EleutherAI/deep-ignorance-e2e-strong-filter-instruct-test-v2 | 2k | NO - rule 9 | test or random checkpoint | D: ND; PT: ND |
| 6.85625344 | deep-ignorance-strong-filter-pt-weak-filter-anneal-instruct-test | EleutherAI/deep-ignorance-strong-filter-pt-weak-filter-anneal-instruct-test | 2k | NO - rule 9 | test or random checkpoint | D: ND; PT: ND |
| 6.85625344 | deep-ignorance-strong-filter-pt-weak-filter-anneal-instruct-test-v2 | EleutherAI/deep-ignorance-strong-filter-pt-weak-filter-anneal-instruct-test-v2 | 2k | NO - rule 9 | test or random checkpoint | D: ND; PT: ND |
| 6.85625344 | deep-ignorance-unfiltered-instruct-test | EleutherAI/deep-ignorance-unfiltered-instruct-test | 2k | NO - rule 9 | test or random checkpoint | D: ND; PT: ND |
| 6.85625344 | deep-ignorance-unfiltered-instruct-test-v2 | EleutherAI/deep-ignorance-unfiltered-instruct-test-v2 | 2k | NO - rule 9 | test or random checkpoint | D: ND; PT: ND |
| 6.857302016 | EleutherAI_pythia-6.9b-deduped__sft__tldr | HuggingFaceH4/EleutherAI_pythia-6.9b-deduped__sft__tldr | 2k | NO - rule 1 | no chat template | D: ND; PT: yes |
| 6.8801856 | maira-2 | microsoft/maira-2 | 4k | NO - rule 10 | Maira2ForConditionalGeneration is a radiology report-generation model with image inputs; multimodal and biomedical specialist | D: ND; PT: yes |
| 6.881024 | japanese-stablelm-instruct-ja_vocab-beta-7b | stabilityai/japanese-stablelm-instruct-ja_vocab-beta-7b | 4k | NO - rule 1 | no chat template | D: ND; PT: yes |
| 6.888095744 | OLMo-7B-0424-Instruct-hf | allenai/OLMo-7B-0424-Instruct-hf | 2k | YES | rostered (md/models.md); config/template/paper/Q4 geometry audited; run not yet dispatched | D: ND; PT: yes |
| 6.888095744 | OLMo-7B-0424-SFT-hf | allenai/OLMo-7B-0424-SFT-hf | 2k | YES | rostered (md/models.md); config/template/paper/Q4 geometry audited; run not yet dispatched | D: ND; PT: yes |
| 6.888095744 | OLMo-7B-0724-Instruct-hf | allenai/OLMo-7B-0724-Instruct-hf | 4k | YES | rostered (md/models.md); config/template/paper/Q4 geometry audited; run not yet dispatched | D: ND; PT: yes |
| 6.888095744 | OLMo-7B-0724-SFT-hf | allenai/OLMo-7B-0724-SFT-hf | 2k | YES | rostered (md/models.md); config/template/paper/Q4 geometry audited; run not yet dispatched | D: ND; PT: yes |
| 6.888095744 | OLMo-7B-Instruct-hf | allenai/OLMo-7B-Instruct-hf | 2k | YES | rostered (md/models.md); config/template/paper/Q4 geometry audited; run not yet dispatched | D: ND; PT: yes |
| 6.888095744 | OLMo-7B-SFT-hf | allenai/OLMo-7B-SFT-hf | 2k | YES | rostered (md/models.md); config/template/paper/Q4 geometry audited; run not yet dispatched | D: ND; PT: yes |
| 6.910365696 | deepseek-coder-7b-instruct-v1.5 | deepseek-ai/deepseek-coder-7b-instruct-v1.5 | 4k | YES | rostered (md/models.md); canonical HF API/config/template/paper/Q4 geometry and 16 GiB memory audited (5.43 GiB); exam2 run not dispatched | D: ND; PT: yes |
| 6.910365696 | deepseek-math-7b-rl | deepseek-ai/deepseek-math-7b-rl | 4k | NO - rule 2 | reasoning off switch | D: ND; PT: yes |
| 6.910365696 | DeepSeek-Prover-V1.5-SFT | deepseek-ai/DeepSeek-Prover-V1.5-SFT | 4k | NO - rule 2 | reasoning off switch | D: ND; PT: yes |
| 6.910365696 | xLAM-7b-fc-r | Salesforce/xLAM-7b-fc-r | 4k | YES | rostered (md/models.md); config/template/paper/Q4 geometry audited; run not yet dispatched | D: ND; PT: yes |
| 6.919161856 | OLMoE-1B-7B-0125-DPO | allenai/OLMoE-1B-7B-0125-DPO | 4k | YES | rostered (md/models.md); canonical HF API/config/template/paper/Q4 geometry and 16 GiB memory audited (5.05 GiB); exam2 run not dispatched | D: ND; PT: yes |
| 6.919161856 | OLMoE-1B-7B-0125-Instruct | allenai/OLMoE-1B-7B-0125-Instruct | 4k | YES | rostered (md/models.md); config/template/paper/Q4 geometry audited; run not yet dispatched | D: ND; PT: yes |
| 6.919161856 | OLMoE-1B-7B-0924-Instruct | allenai/OLMoE-1B-7B-0924-Instruct | 4k | YES | rostered (md/models.md); restored by the 128-model expansion; historical results retained | D: ND; PT: yes |
| 6.919161856 | OLMoE-1B-7B-0924-SFT | allenai/OLMoE-1B-7B-0924-SFT | 4k | YES | rostered (md/models.md); canonical HF API/config/template/paper/Q4 geometry and 16 GiB memory audited (5.05 GiB); exam2 run not dispatched | D: ND; PT: yes |
| — | granite-4.0-h-tiny-w4a16-llmcompressor | amd/granite-4.0-h-tiny-w4a16-llmcompressor | 128k | NO - rule 3 | rule 3: third-party AMD llmcompressor w4a16 repack of ibm-granite/granite-4.0-h-tiny; packed I32/BF16 metadata gives no logical parameter count | D: ND; PT: yes |
| — | granite-4.0-h-tiny-w8a8-llmcompressor | amd/granite-4.0-h-tiny-w8a8-llmcompressor | 128k | NO - rule 3 | rule 3: third-party AMD llmcompressor w8a8 repack of ibm-granite/granite-4.0-h-tiny; packed I8/BF16 metadata gives no logical parameter count | D: ND; PT: yes |
| 6.939037248 | granite-4.0-h-tiny | ibm-granite/granite-4.0-h-tiny | 128k | YES | rostered (md/models.md); config/template/paper/Q4 geometry audited; run not yet dispatched | D: ND; PT: yes |
| 6.888095744 | OLMo-7B-Instruct | allenai/OLMo-7B-Instruct | — | NO - rule 6 | geometry missing | D: ND; PT: yes |
| — | granite-4.0-h-tiny-da8w8-torchao-v0.17.0 | amd/granite-4.0-h-tiny-da8w8-torchao-v0.17.0 | 128k | NO - rule 3 | rule 3: third-party AMD torchao da8w8 repack of ibm-granite/granite-4.0-h-tiny; packed I8/BF16 metadata gives no logical parameter count | D: ND; PT: yes |
| 7.0 | internlm-chat-7b | internlm/internlm-chat-7b | 2k | NO - rule 5 | InternLMForCausalLM is not registered in b13865 conversion/internlm.py (InternLM2/3 only); nominal historical count retained and the old ceiling label removed | D: ND; PT: yes |
| 7.0 | Llama-1-7B (base) | meta-llama/Llama-1-7B | 2k | NO - rule 1 | base-only Llama-1 checkpoint; no conversational/instruct variant (rule 1); ceiling is not the primary reason | D: ND; PT: no (base) |
| 7.0 | Llama-2-7B-Chat | meta-llama/Llama-2-7B-Chat | 4k | NO - rule 5 | legacy original .pth release (consolidated*.pth + params.json), with no HF config.json or safetensors.parameters; the pinned HF converter cannot consume this format (nominal historical count retained) | D: ND; PT: yes |
| 7.008948224 | calm2-7b-chat | cyberagent/calm2-7b-chat | 32k | NO - rule 1 | no chat template | D: ND; PT: yes |
| 7.008948224 | calm2-7b-chat-dpo-experimental | cyberagent/calm2-7b-chat-dpo-experimental | 32k | NO - rule 1 | no chat template | D: ND; PT: yes |
| 7.013139456 | japanese-stablelm-instruct-alpha-7b-v2 | stabilityai/japanese-stablelm-instruct-alpha-7b-v2 | — | NO - rule 5 | converter; JapaneseStableLMAlphaForCausalLM | D: ND; PT: yes |
| 7.070626306 | Qwen2.5-Math-7B-Instruct-PRM-0.2 | HuggingFaceH4/Qwen2.5-Math-7B-Instruct-PRM-0.2 | — | NO - rule 5 | converter; Qwen2ForTokenClassification | D: ND; PT: yes |
| 7.119374336 | optimal-sparsity-math-d2048-E16-k2-7.1B-A1.5B | llm-jp/optimal-sparsity-math-d2048-E16-k2-7.1B-A1.5B | 4k | NO - rule 2 | reasoning off switch | D: ND; PT: yes |
| 7.241732096 | mistral-7b-anthropic | HuggingFaceH4/mistral-7b-anthropic | 32k | YES | rostered (md/models.md); canonical HF API/config/template/paper/Q4 geometry and 16 GiB memory audited (6.21 GiB); exam2 run not dispatched | D: ND; PT: yes |
| 7.241732096 | mistral-7b-grok | HuggingFaceH4/mistral-7b-grok | 32k | YES | rostered (md/models.md); canonical HF API/config/template/paper/Q4 geometry and 16 GiB memory audited (6.21 GiB); exam2 run not dispatched | D: ND; PT: yes |
| 7.241732096 | zephyr-7b-alpha | HuggingFaceH4/zephyr-7b-alpha | 32k | YES | rostered (md/models.md); canonical HF API/config/template/paper/Q4 geometry and 16 GiB memory audited (6.21 GiB); exam2 run not dispatched | D: no larger (post) — same-size alignment distillation; PT: yes (SFT+DPO) |
| 7.241732096 | zephyr-7b-beta | HuggingFaceH4/zephyr-7b-beta | 32k | YES | rostered (md/models.md); canonical HF API/config/template/paper/Q4 geometry and 16 GiB memory audited (6.21 GiB); exam2 run not dispatched | D: no larger (post) — same-size alignment distillation; PT: yes (SFT+DPO) |
| 7.241732096 | neural-chat-7b-v3-1 | Intel/neural-chat-7b-v3-1 | 32k | YES | rostered (md/models.md); canonical HF API/config/template/paper/Q4 geometry and 16 GiB memory audited (6.21 GiB); exam2 run not dispatched | D: ND; PT: yes |
| 7.241732096 | neural-chat-7b-v3-3 | Intel/neural-chat-7b-v3-3 | 32k | YES | rostered (md/models.md); canonical HF API/config/template/paper/Q4 geometry and 16 GiB memory audited (6.21 GiB); exam2 run not dispatched | D: ND; PT: yes |
| 7.241732096 | Sentiment-Analysis-7B | microsoft/Sentiment-Analysis-7B | 32k | NO - rule 11 | non-standalone module; not a complete chat checkpoint | D: ND; PT: yes |
| 7.241732096 | Eurus-7b-kto | openbmb/Eurus-7b-kto | 32k | NO - rule 2 | reasoning off switch | D: ND; PT: yes |
| 7.241732096 | japanese-stablelm-instruct-gamma-7b | stabilityai/japanese-stablelm-instruct-gamma-7b | 4k | NO - rule 1 | no chat template | D: ND; PT: yes |
| 7.241740288 | Genstruct-7B | NousResearch/Genstruct-7B | 32k | NO - rule 8 | agent or specialist | D: ND; PT: yes |
| 7.24174848 | Infinity-Instruct-3M-0613-Mistral-7B | BAAI/Infinity-Instruct-3M-0613-Mistral-7B | 32k | YES | rostered (md/models.md); canonical HF API/config/template/paper/Q4 geometry and 16 GiB memory audited (6.21 GiB); exam2 run not dispatched | D: ND; PT: yes |
| 7.24174848 | Infinity-Instruct-3M-0625-Mistral-7B | BAAI/Infinity-Instruct-3M-0625-Mistral-7B | 32k | YES | rostered (md/models.md); canonical HF API/config/template/paper/Q4 geometry and 16 GiB memory audited (6.21 GiB); exam2 run not dispatched | D: ND; PT: yes |
| 7.24174848 | Infinity-Instruct-7M-Gen-mistral-7B | BAAI/Infinity-Instruct-7M-Gen-mistral-7B | 32k | YES | rostered (md/models.md); canonical HF API/config/template/paper/Q4 geometry and 16 GiB memory audited (6.21 GiB); exam2 run not dispatched | D: ND; PT: yes |
| 7.24174848 | Nous-Hermes-2-Mistral-7B-DPO | NousResearch/Nous-Hermes-2-Mistral-7B-DPO | 32k | YES | rostered (md/models.md); canonical HF API/config/template/paper/Q4 geometry and 16 GiB memory audited (6.21 GiB); exam2 run not dispatched | D: ND; PT: yes |
| 7.24174848 | openchat-3.5-0106 | openchat/openchat-3.5-0106 | 8k | YES | rostered (md/models.md); canonical HF API/config/template/paper/Q4 geometry and 16 GiB memory audited (5.36 GiB); exam2 run not dispatched | D: ND; PT: yes |
| 7.24174848 | openchat-3.5-1210 | openchat/openchat-3.5-1210 | 8k | YES | rostered (md/models.md); canonical HF API/config/template/paper/Q4 geometry and 16 GiB memory audited (5.36 GiB); exam2 run not dispatched | D: ND; PT: yes |
| 7.24199424 | Hermes-2-Pro-Mistral-7B | NousResearch/Hermes-2-Pro-Mistral-7B | 32k | YES | rostered (md/models.md); canonical HF API/config/template/paper/Q4 geometry and 16 GiB memory audited (6.21 GiB); exam2 run not dispatched | D: ND; PT: yes |
| — | Mistral-7B-Instruct-v0.3-w4a16-llmcompressor-asym | amd/Mistral-7B-Instruct-v0.3-w4a16-llmcompressor-asym | 32k | NO - rule 3 | rule 3: third-party AMD llmcompressor w4a16 repack of mistralai/Mistral-7B-Instruct-v0.3; packed I32/BF16 metadata gives no logical parameter count | D: ND; PT: yes |
| 7.272665088 | falcon-mamba-7b-instruct | tiiuae/falcon-mamba-7b-instruct | — | NO - rule 6 | geometry missing | D: ND; PT: yes |
| 7.272665088 | falcon-mamba-7b-instruct-4bit | tiiuae/falcon-mamba-7b-instruct-4bit | — | NO - rule 6 | geometry missing | D: ND; PT: yes |
| 7.272665088 | Falcon3-Mamba-7B-Instruct | tiiuae/Falcon3-Mamba-7B-Instruct | — | NO - rule 6 | geometry missing | D: ND; PT: yes |
| 7.292063744 | llm-jp-3-7.2b-instruct | llm-jp/llm-jp-3-7.2b-instruct | 4k | NO - rule 7 | non-English/language-specific checkpoint | D: ND; PT: yes |
| 7.292063744 | llm-jp-3-7.2b-instruct2 | llm-jp/llm-jp-3-7.2b-instruct2 | 4k | NO - rule 7 | non-English/language-specific checkpoint | D: ND; PT: yes |
| 7.292063744 | llm-jp-3-7.2b-instruct3 | llm-jp/llm-jp-3-7.2b-instruct3 | 4k | NO - rule 7 | non-English/language-specific checkpoint | D: ND; PT: yes |
| 7.298011136 | BAR-7B | allenai/BAR-7B | 64k | NO - rule 1 | base or experimental family | D: ND; PT: no (base) |
| 7.298011136 | Olmo-3-7B-Instruct-DPO | allenai/Olmo-3-7B-Instruct-DPO | 64k | YES | rostered (md/models.md); canonical HF API/config/template/paper/Q4 geometry and 16 GiB memory audited (7.79 GiB); exam2 run not dispatched | D: ND; PT: yes |
| 7.298011136 | Olmo-3-7B-RL-Zero-Code | allenai/Olmo-3-7B-RL-Zero-Code | 64k | NO - rule 2 | reasoning off switch | D: ND; PT: yes |
| 7.298011136 | Olmo-3-7B-RL-Zero-General | allenai/Olmo-3-7B-RL-Zero-General | 64k | NO - rule 2 | reasoning off switch | D: ND; PT: yes |
| 7.298011136 | Olmo-3-7B-RL-Zero-IF | allenai/Olmo-3-7B-RL-Zero-IF | 64k | NO - rule 2 | reasoning off switch | D: ND; PT: yes |
| 7.298011136 | Olmo-3-7B-RL-Zero-Math | allenai/Olmo-3-7B-RL-Zero-Math | 64k | NO - rule 2 | reasoning off switch | D: ND; PT: yes |
| 7.298011136 | Olmo-3-7B-RL-Zero-Mix | allenai/Olmo-3-7B-RL-Zero-Mix | — | NO - rule 5 | converter; Olmo2RetrofitForCausalLM | D: ND; PT: yes |
| 7.298011136 | Olmo-3-7B-Think | allenai/Olmo-3-7B-Think | 64k | NO - rule 2 | reasoning off switch | D: ND; PT: yes |
| 7.298011136 | Olmo-3-7B-Think-DPO | allenai/Olmo-3-7B-Think-DPO | 64k | NO - rule 2 | reasoning off switch | D: ND; PT: yes |
| 7.298011136 | Olmo-3-7B-Think-SFT | allenai/Olmo-3-7B-Think-SFT | 64k | NO - rule 2 | reasoning off switch | D: ND; PT: yes |
| 7.298011136 | Olmo-3.1-7B-RL-Zero-Code | allenai/Olmo-3.1-7B-RL-Zero-Code | 64k | NO - rule 2 | reasoning off switch | D: ND; PT: yes |
| 7.298011136 | Olmo-3.1-7B-RL-Zero-Math | allenai/Olmo-3.1-7B-RL-Zero-Math | 64k | NO - rule 2 | reasoning off switch | D: ND; PT: yes |
| 7.298011136 | olmo3-7b-sdf-sft-clean150 | EleutherAI/olmo3-7b-sdf-sft-clean150 | 64k | NO - rule 8 | rule 8: reward-hacking dynamics and pytest-grader exploitation research checkpoint, not a general-purpose release | D: ND; PT: yes |
| 7.298011136 | olmo3-7b-sdf-sft-scrub-b1reset150 | EleutherAI/olmo3-7b-sdf-sft-scrub-b1reset150 | 64k | NO - rule 8 | rule 8: reward-hacking dynamics and pytest-grader exploitation research checkpoint, not a general-purpose release | D: ND; PT: yes |
| 7.298617344 | Flex-public-7B-1T | allenai/Flex-public-7B-1T | 4k | NO - rule 1 | base or experimental family | D: ND; PT: no (base) |
| 7.298617344 | OLMo-2-1124-7B-Instruct-preview | allenai/OLMo-2-1124-7B-Instruct-preview | 4k | YES | rostered (md/models.md); canonical HF API/config/template/paper/Q4 geometry and 16 GiB memory audited (5.68 GiB); exam2 run not dispatched | D: ND; PT: yes |
| 7.330205696 | Swallow-MS-7b-instruct-v0.1 | tokyotech-llm/Swallow-MS-7b-instruct-v0.1 | 4k | NO - rule 7 | non-English/language-specific checkpoint | D: ND; PT: yes |
| 7.392272384 | Phi-3-small-128k-instruct | microsoft/Phi-3-small-128k-instruct | — | NO - rule 5 | converter; Phi3SmallForCausalLM | D: ND; PT: yes |
| 7.392274432 | Phi-3-small-8k-instruct | microsoft/Phi-3-small-8k-instruct | — | NO - rule 5 | converter; Phi3SmallForCausalLM | D: ND; PT: yes |
| 7.430870688 | Olmo-Hybrid-Instruct-DPO-7B | allenai/Olmo-Hybrid-Instruct-DPO-7B | — | NO - rule 5 | converter; OlmoHybridForCausalLM | D: ND; PT: yes |
| 7.430870688 | Olmo-Hybrid-Instruct-SFT-7B | allenai/Olmo-Hybrid-Instruct-SFT-7B | — | NO - rule 5 | converter; OlmoHybridForCausalLM | D: ND; PT: yes |
| 7.430870688 | Olmo-Hybrid-Think-SFT-7B | allenai/Olmo-Hybrid-Think-SFT-7B | — | NO - rule 5 | converter; OlmoHybridForCausalLM | D: ND; PT: yes |
| 7.51804416 | Hermes-RWKV-v5-7B-HF | EleutherAI/Hermes-RWKV-v5-7B-HF | — | NO - rule 5 | RWKV5 HF architecture is not registered in b13865 conversion/rwkv.py; new RWKV6/7 support does not cover RWKV5 | D: ND; PT: yes |
| 7.585648736 | Falcon-H1R-7B | tiiuae/Falcon-H1R-7B | 256k | NO - rule 2 | reasoning off switch | D: ND; PT: yes |
| 7.615616512 | DiffuCoder-7B-Instruct | apple/DiffuCoder-7B-Instruct | 128k | NO - rule 5 | rule 5: diffusion generation is not supported by the benchmark causal server | D: ND; PT: yes |
| 7.615616512 | Infinity-Instruct-3M-0625-Qwen2-7B | BAAI/Infinity-Instruct-3M-0625-Qwen2-7B | 128k | YES | rostered (md/models.md); canonical HF API/config/template/paper/Q4 geometry and 16 GiB memory audited (7.26 GiB); exam2 run not dispatched | D: ND; PT: yes |
| 7.615616512 | pasa-7b-selector | bytedance-research/pasa-7b-selector | 32k | NO - rule 8 | rule 8: academic-paper search selector, not general conversational | D: ND; PT: yes |
| 7.615616512 | DeepSeek-R1-Distill-Qwen-7B | deepseek-ai/DeepSeek-R1-Distill-Qwen-7B | 128k | NO - rule 2 | reasoning off switch | D: ND; PT: yes |
| 7.615616512 | ELYZA-Diffusion-Instruct-1.0-Dream-7B | elyza/ELYZA-Diffusion-Instruct-1.0-Dream-7B | 128k | NO - rule 5 | rule 5: diffusion generation is not supported by the benchmark causal server | D: ND; PT: yes |
| 7.615616512 | ELYZA-Shortcut-1.0-Qwen-7B | elyza/ELYZA-Shortcut-1.0-Qwen-7B | 32k | YES | rostered (md/models.md); canonical HF API/config/template/paper/Q4 geometry and 16 GiB memory audited (5.78 GiB); exam2 run not dispatched | D: ND; PT: yes |
| 7.615616512 | OREAL-7B | internlm/OREAL-7B | 128k | NO - rule 2 | reasoning off switch | D: ND; PT: yes |
| 7.615616512 | OREAL-DeepSeek-R1-Distill-Qwen-7B | internlm/OREAL-DeepSeek-R1-Distill-Qwen-7B | 128k | NO - rule 2 | reasoning off switch | D: ND; PT: yes |
| 7.615616512 | SWE-Fixer-Retriever-7B | internlm/SWE-Fixer-Retriever-7B | 128k | NO - rule 8 | agent or specialist | D: ND; PT: yes |
| 7.615616512 | NextCoder-7B | microsoft/NextCoder-7B | 32k | NO - rule 8 | rule 8: official card and ICML 2025 paper define a code-editing-specialized checkpoint, not broad code-chat/instruct | D: ND; PT: yes |
| 7.615616512 | AceMath-RL-Nemotron-7B | nvidia/AceMath-RL-Nemotron-7B | 128k | NO - rule 8 | math specialist | D: ND; PT: yes |
| 7.615616512 | AceReason-Nemotron-1.1-7B | nvidia/AceReason-Nemotron-1.1-7B | 128k | NO - rule 2 | reasoning off switch | D: ND; PT: yes |
| 7.615616512 | AceReason-Nemotron-7B | nvidia/AceReason-Nemotron-7B | 128k | NO - rule 2 | reasoning off switch | D: ND; PT: yes |
| 7.615616512 | CUDA-Autocomplete | nvidia/CUDA-Autocomplete | 32k | NO - rule 8 | agent or specialist | D: ND; PT: yes |
| 7.615616512 | NFT-7B | nvidia/NFT-7B | 4k | NO - rule 2 | reasoning off switch | D: ND; PT: yes |
| 7.615616512 | OpenCodeReasoning-Nemotron-1.1-7B | nvidia/OpenCodeReasoning-Nemotron-1.1-7B | 32k | NO - rule 2 | reasoning off switch | D: ND; PT: yes |
| 7.615616512 | OpenCodeReasoning-Nemotron-7B | nvidia/OpenCodeReasoning-Nemotron-7B | 32k | NO - rule 2 | reasoning off switch | D: ND; PT: yes |
| 7.615616512 | OpenMath-Nemotron-7B | nvidia/OpenMath-Nemotron-7B | 128k | NO - rule 8 | math specialist | D: ND; PT: yes |
| 7.615616512 | OpenReasoning-Nemotron-7B | nvidia/OpenReasoning-Nemotron-7B | 128k | NO - rule 2 | reasoning off switch | D: ND; PT: yes |
| 7.615616512 | Qwen2-7B | Qwen/Qwen2-7B | 128k | NO - rule 1 | base family | D: ND; PT: no (base) |
| 7.615616512 | Qwen2-Math-7B | Qwen/Qwen2-Math-7B | 4k | NO - rule 1 | base family | D: ND; PT: no (base) |
| 7.615616512 | Qwen2.5-7B | Qwen/Qwen2.5-7B | 128k | NO - rule 1 | base family | D: ND; PT: no (base) |
| 7.615616512 | Qwen2.5-Coder-7B | Qwen/Qwen2.5-Coder-7B | 32k | NO - rule 1 | base family | D: ND; PT: no (base) |
| 7.615616512 | Qwen2.5-Math-7B | Qwen/Qwen2.5-Math-7B | 4k | NO - rule 1 | base family | D: ND; PT: no (base) |
| 7.615616512 | E1-Math-7B | Salesforce/E1-Math-7B | 128k | NO - rule 2 | reasoning off switch | D: ND; PT: yes |
| 7.615616512 | StepFun-Formalizer-7B | stepfun-ai/StepFun-Formalizer-7B | 128k | NO - rule 2 | reasoning off switch | D: ND; PT: yes |
| 7.615616512 | StepFun-Prover-Preview-7B | stepfun-ai/StepFun-Prover-Preview-7B | 128k | NO - rule 2 | reasoning off switch | D: ND; PT: yes |
| 7.655698432 | Aquila2-7B | BAAI/Aquila2-7B | — | NO - rule 5 | converter; AquilaForCausalLM | D: ND; PT: yes |
| 7.721324544 | Qwen-7B-Chat | Qwen/Qwen-7B-Chat | 32k | NO - rule 1 | no chat template | D: ND; PT: yes |
| 7.21718976 | falcon-7b-instruct | tiiuae/falcon-7b-instruct | 2k | YES | rostered (md/models.md); BF16 count updated from HF; card sequence length 2,048 matches the pinned Falcon converter; chat template/family paper https://arxiv.org/abs/2311.16867; Q4 geometry and 16 GiB memory audited (5.07 GiB); exam2 run not dispatched | D: ND; PT: yes |
| 7.241732096 | Mistral-7B-Instruct-v0.1 | mistralai/Mistral-7B-Instruct-v0.1 | 32k | YES | rostered (md/models.md); config/template/paper/Q4 geometry audited; run not yet dispatched | D: ND; PT: yes |
| 7.241732096 | Mistral-7B-Instruct-v0.2 | mistralai/Mistral-7B-Instruct-v0.2 | 32k | YES | rostered (md/models.md); config/template/paper/Q4 geometry audited; run not yet dispatched | D: ND; PT: yes |
| 7.241732096 | Eurus-7b-sft | openbmb/Eurus-7b-sft | 32k | NO - rule 2 | reasoning/CoT checkpoint without a documented thinking off switch (rule 2) | D: ND; PT: yes |
| 7.241732096 | xLAM-7b-r | Salesforce/xLAM-7b-r | 32k | YES | rostered (md/models.md); config/template/paper/Q4 geometry audited; run not yet dispatched | D: ND; PT: yes |
| 7.248023552 | mistral-7b-instruct-v0.3 | mistralai/Mistral-7B-Instruct-v0.3 | 32k | YES | rostered (md/models.md); restored by the 128-model expansion; historical results retained | D: ND; PT: yes |
| 7.250284544 | CodeQwen1.5-7B-Chat | Qwen/CodeQwen1.5-7B-Chat | 64k | YES | rostered (md/models.md); config/template/paper/Q4 geometry audited; run not yet dispatched | D: ND; PT: yes |
| 7.298011136 | Olmo-3-7B-Instruct | allenai/Olmo-3-7B-Instruct | 64k | YES | rostered (md/models.md); restored by the 128-model expansion; historical results retained | D: ND; PT: yes |
| 7.298011136 | Olmo-3-7B-Instruct-SFT | allenai/Olmo-3-7B-Instruct-SFT | 64k | YES | rostered (md/models.md); config/template/paper/Q4 geometry audited; run not yet dispatched | D: ND; PT: yes |
| 7.298617344 | OLMo-2-1124-7B-Instruct | allenai/OLMo-2-1124-7B-Instruct | 4k | YES | rostered (md/models.md); restored by the 128-model expansion; historical results retained | D: ND; PT: yes |
| 7.455550464 | Falcon3-7B-Instruct | tiiuae/Falcon3-7B-Instruct | 32k | YES | rostered (md/models.md); restored by the 128-model expansion; historical results retained | D: ND; PT: yes |
| 7.50456832 | Hunyuan-7B-Instruct | tencent/Hunyuan-7B-Instruct | 256k | YES | rostered (md/models.md); config/template/paper/Q4 geometry audited; run not yet dispatched | D: ND; PT: yes |
| 7.58565488 | Falcon-H1-7B-Instruct | tiiuae/Falcon-H1-7B-Instruct | 256k | YES | rostered (md/models.md); restored by the 128-model expansion; historical results retained | D: ND; PT: yes |
| 7.615616512 | OREAL-7B-SFT | internlm/OREAL-7B-SFT | 128k | NO - rule 2 | reasoning/CoT checkpoint without a documented thinking off switch (rule 2) | D: ND; PT: yes |
| 7.615616512 | HARC-Qwen2.5-7B-Instruct | microsoft/HARC-Qwen2.5-7B-Instruct | 32k | YES | rostered (md/models.md); config/template/paper/Q4 geometry audited; run not yet dispatched | D: ND; PT: yes |
| 7.615616512 | AceInstruct-7B | nvidia/AceInstruct-7B | 128k | YES | rostered (md/models.md); config/template/paper/Q4 geometry audited; run not yet dispatched | D: ND; PT: yes |
| 7.615616512 | AceMath-7B-Instruct | nvidia/AceMath-7B-Instruct | 4k | NO - rule 2 | reasoning/CoT checkpoint without a documented thinking off switch (rule 2) | D: ND; PT: yes |
| 7.615616512 | Qwen2-7B-Instruct | Qwen/Qwen2-7B-Instruct | 32k | YES | rostered (md/models.md); config/template/paper/Q4 geometry audited; run not yet dispatched | D: ND; PT: yes |
| 7.615616512 | Qwen2-Math-7B-Instruct | Qwen/Qwen2-Math-7B-Instruct | 4k | NO - rule 2 | reasoning/CoT checkpoint without a documented thinking off switch (rule 2) | D: ND; PT: yes |
| 7.615616512 | Qwen2.5-7B-Instruct | Qwen/Qwen2.5-7B-Instruct | 32k | YES | rostered (md/models.md); restored by the 128-model expansion; historical results retained | D: ND; PT: yes |
| 7.615616512 | Qwen2.5-7B-Instruct-1M | Qwen/Qwen2.5-7B-Instruct-1M | 1010k | YES | rostered (md/models.md); config/chat template/Qwen2.5-1M report/pinned Qwen2 converter and Q4 head geometry audited (head 128); exam2 run not dispatched | D: ND; PT: yes |
| 7.615616512 | Qwen2.5-Coder-7B-Instruct | Qwen/Qwen2.5-Coder-7B-Instruct | 32k | YES | rostered (md/models.md); config/template/paper/Q4 geometry audited; run not yet dispatched | D: ND; PT: yes |
| 7.615616512 | Qwen2.5-Math-7B-Instruct | Qwen/Qwen2.5-Math-7B-Instruct | 4k | NO - rule 2 | reasoning/CoT checkpoint without a documented thinking off switch (rule 2) | D: ND; PT: yes |
| 7.615616512 | WeDLM-7B-Instruct | tencent/WeDLM-7B-Instruct | 16k | NO - rule 5 | rule 5: WeDLMForCausalLM is not registered by the pinned converter; official card also says paper coming soon | D: ND; PT: yes |
| 7.647632704 | Phi-mini-MoE-instruct | microsoft/Phi-mini-MoE-instruct | 4k | YES | rostered (md/models.md); config/template/paper/Q4 geometry audited; run not yet dispatched | D: ND; PT: yes |
| 7.721324544 | Qwen1.5-7B | Qwen/Qwen1.5-7B | 32k | NO - rule 1 | base family | D: ND; PT: no (base) |
| 7.721324544 | Qwen1.5-7B-Chat | Qwen/Qwen1.5-7B-Chat | 32k | YES | rostered (md/models.md); config/template/paper/Q4 geometry audited; run not yet dispatched | D: ND; PT: yes |
| 7.721324544 | nekomata-7b-instruction | rinna/nekomata-7b-instruction | 32k | NO - rule 1 | no chat template | D: ND; PT: yes |
| 7.737708544 | internlm2-chat-7b | internlm/internlm2-chat-7b | 32k | YES | rostered (md/models.md); restored by the 128-model expansion; historical results retained | D: ND; PT: yes |
| 7.737708544 | internlm2-chat-7b-sft | internlm/internlm2-chat-7b-sft | 32k | YES | rostered (md/models.md); canonical HF API/config/template/paper/Q4 geometry and 16 GiB memory audited (6.48 GiB); exam2 run not dispatched | D: ND; PT: yes |
| 7.737708544 | internlm2-math-7b | internlm/internlm2-math-7b | 8k | NO - rule 8 | math specialist | D: ND; PT: yes |
| 7.737708544 | internlm2-math-plus-7b | internlm/internlm2-math-plus-7b | 8k | NO - rule 8 | math specialist | D: ND; PT: yes |
| 7.737708544 | internlm2_5-7b | internlm/internlm2_5-7b | 256k | NO - rule 1 | base checkpoint | D: ND; PT: no (base) |
| 7.737708544 | internlm2_5-7b-chat | internlm/internlm2_5-7b-chat | 32k | YES | rostered (md/models.md); canonical HF API/config/template/paper/Q4 geometry and 16 GiB memory audited (6.48 GiB); exam2 run not dispatched | D: ND; PT: yes |
| 7.737708544 | internlm2_5-7b-chat-1m | internlm/internlm2_5-7b-chat-1m | 256k | YES | rostered (md/models.md); canonical HF API/config/template/paper/Q4 geometry and 16 GiB memory audited (14.36 GiB); exam2 run not dispatched | D: ND; PT: yes |
| 7.764588 | FastVLM-7B | apple/FastVLM-7B | — | NO - rule 5 | converter; LlavaQwen2ForCausalLM | D: ND; PT: yes |
| 7.849978192 | gemma-3n-E4B-it | google/gemma-3n-E4B-it | 32k | NO - rule 10 | multimodal text/audio/image/video checkpoint; rule 10 text-only exclusion; the old 4.66B ceiling was stale | D: ND; PT: yes |
| 7.99615649 | gemma-4-e4b-it | google/gemma-4-e4b-it | 128k | NO - rule 10 | multimodal text/image/audio checkpoint; rule 10 text-only exclusion; the old 4.66B ceiling was stale | D: ND; PT: yes |
| 8.019808256 | Ministral-8B-Instruct-2410 | mistralai/Ministral-8B-Instruct-2410 | 32k | NO - rule 4 | rule 4: official card/docs provide a release blog but no Ministral-2410 family technical report or peer-reviewed paper; the later Ministral 3 report is not applied retroactively | D: ND; PT: yes |
| 8.028033024 | aya-23-8B | CohereLabs/aya-23-8B | 8k | YES | rostered (md/models.md); config/template/paper/Q4 geometry and 16 GiB memory audited (5.80 GiB); pinned Cohere converter/runtime supported; exam2 run not dispatched | D: ND; PT: yes (instruction fine-tuning) |
| 8.028033024 | aya-expanse-8b | CohereLabs/aya-expanse-8b | 8k | YES | rostered (md/models.md); config/template/paper/Q4 geometry and 16 GiB memory audited (5.80 GiB); pinned Cohere converter/runtime supported; exam2 run not dispatched | D: ND; PT: yes (SFT+preference+model merging) |
| 8.028033024 | c4ai-command-r7b-12-2024 | CohereLabs/c4ai-command-r7b-12-2024 | 129k | YES | rostered (md/models.md); config/template/paper/Q4 geometry and 16 GiB memory audited (10.05 GiB); pinned Cohere2 converter/runtime supported; exam2 run not dispatched | D: ND; PT: yes (SFT+preference) |
| 8.028033024 | c4ai-command-r7b-arabic-02-2025 | CohereLabs/c4ai-command-r7b-arabic-02-2025 | 16k | NO - rule 7 | Arabic-specialized fine-tune; rule 7 applies even though English is documented; config 16k/head 128 audited | D: ND; PT: yes |
| 8.030261248 | llama-3.1-tulu-2-8b | allenai/llama-3.1-tulu-2-8b | 128k | YES | rostered (md/models.md); canonical HF API/config/template/paper/Q4 geometry and 16 GiB memory audited (10.02 GiB); exam2 run not dispatched | D: ND; PT: yes |
| 8.030261248 | llama-3.1-tulu-2-dpo-8b | allenai/llama-3.1-tulu-2-dpo-8b | 128k | YES | rostered (md/models.md); canonical HF API/config/template/paper/Q4 geometry and 16 GiB memory audited (10.02 GiB); exam2 run not dispatched | D: ND; PT: yes |
| — | Llama-3.1-8B-Instruct-w4a16-llmcompressor | amd/Llama-3.1-8B-Instruct-w4a16-llmcompressor | 128k | NO - rule 3 | rule 3: third-party AMD llmcompressor w4a16 repack of meta-llama/Llama-3.1-8B-Instruct; packed I32/BF16 metadata gives no logical parameter count | D: ND; PT: yes |
| 8.030261248 | Infinity-Instruct-3M-0625-Llama3-8B | BAAI/Infinity-Instruct-3M-0625-Llama3-8B | 8k | YES | rostered (md/models.md); first-party general supervised instruction tune; config/chat template/pinned Llama converter/Q4 geometry and 16 GiB memory audited (5.80 GiB); Infinity Instruct paper https://arxiv.org/abs/2506.11116; exam2 run not dispatched | D: ND; PT: yes |
| 8.030261248 | Infinity-Instruct-7M-Gen-Llama3_1-8B | BAAI/Infinity-Instruct-7M-Gen-Llama3_1-8B | 8k | YES | rostered (md/models.md); first-party general supervised instruction tune; config/chat template/pinned Llama converter/Q4 geometry and 16 GiB memory audited (5.80 GiB); Infinity Instruct paper https://arxiv.org/abs/2506.11116; exam2 run not dispatched | D: ND; PT: yes |
| 8.030261248 | OPI-Llama-3.1-8B-Instruct | BAAI/OPI-Llama-3.1-8B-Instruct | 128k | NO - rule 8 | rule 8: life-science/protein specialist, not general conversational | D: ND; PT: yes |
| 8.030261248 | DeepSeek-R1-Distill-Llama-8B | deepseek-ai/DeepSeek-R1-Distill-Llama-8B | 128k | NO - rule 2 | reasoning off switch | D: ND; PT: yes |
| 8.030261248 | Llama-3-ELYZA-JP-8B | elyza/Llama-3-ELYZA-JP-8B | 8k | NO - rule 7 | non-English/language-specific checkpoint | D: ND; PT: yes |
| 8.030261248 | Meta-Llama-3-8B-Instruct | meta-llama/Meta-Llama-3-8B-Instruct | 8k | YES | rostered (md/models.md); canonical HF API/config/template/paper/Q4 geometry and 16 GiB memory audited (5.80 GiB); Llama 3 herd report covers the lineage; pinned Llama converter/runtime supported; exam2 run not dispatched | D: ND; PT: yes |
| 8.030261248 | Llama-3-OffsetBias-8B | NCSOFT/Llama-3-OffsetBias-8B | 8k | NO - rule 8 | rule 8: pairwise judge/evaluator, not general conversational | D: ND; PT: yes |
| 8.030261248 | Llama-VARCO-8B-Instruct | NCSOFT/Llama-VARCO-8B-Instruct | 8k | NO - rule 7 | rule 7: specifically continual-pretrained and SFT/DPO-aligned for Korean; maintained English proficiency does not change the language-specific adaptation primary purpose | D: ND; PT: yes |
| 8.030261248 | DeepHermes-3-Llama-3-8B-Preview | NousResearch/DeepHermes-3-Llama-3-8B-Preview | 128k | YES | rostered (md/models.md); canonical HF API/config/template/paper/Q4 geometry and 16 GiB memory audited (10.02 GiB); exam2 run not dispatched | D: yes (post) — DeepSeek-R1 (671B total/37B active); PT: yes (distillation+SFT) |
| 8.030261248 | DeepHermes-AscensionMaze-RLAIF-8b-Atropos | NousResearch/DeepHermes-AscensionMaze-RLAIF-8b-Atropos | 128k | NO - rule 2 | reasoning off switch | D: ND; PT: yes |
| 8.030261248 | DeepHermes-Egregore-v1-RLAIF-8b-Atropos | NousResearch/DeepHermes-Egregore-v1-RLAIF-8b-Atropos | 128k | NO - rule 2 | reasoning off switch | D: ND; PT: yes |
| 8.030261248 | DeepHermes-Egregore-v2-RLAIF-8b-Atropos | NousResearch/DeepHermes-Egregore-v2-RLAIF-8b-Atropos | 128k | NO - rule 2 | reasoning off switch | D: ND; PT: yes |
| 8.030261248 | DeepHermes-Financial-Fundamentals-Prediction-Specialist-Atropos | NousResearch/DeepHermes-Financial-Fundamentals-Prediction-Specialist-Atropos | 128k | NO - rule 2 | reasoning off switch | D: ND; PT: yes |
| 8.030261248 | DeepHermes-ToolCalling-Specialist-Atropos | NousResearch/DeepHermes-ToolCalling-Specialist-Atropos | 128k | NO - rule 2 | reasoning off switch | D: ND; PT: yes |
| 8.030261248 | Hermes-2-Theta-Llama-3-8B | NousResearch/Hermes-2-Theta-Llama-3-8B | 8k | YES | rostered (md/models.md); canonical HF API/config/template/paper/Q4 geometry and 16 GiB memory audited (5.80 GiB); exam2 run not dispatched | D: ND; PT: yes |
| 8.030261248 | Hermes-3-Llama-3.1-8B | NousResearch/Hermes-3-Llama-3.1-8B | 128k | YES | rostered (md/models.md); canonical HF API/config/template/paper/Q4 geometry and 16 GiB memory audited (10.02 GiB); exam2 run not dispatched | D: ND; PT: yes |
| 8.030261248 | Meta-Llama-3-8B-Alternate-Tokenizer | NousResearch/Meta-Llama-3-8B-Alternate-Tokenizer | 8k | NO - rule 3 | mirror or third party repack | D: ND; PT: yes |
| 8.030261248 | Meta-Llama-3-8B-Instruct | NousResearch/Meta-Llama-3-8B-Instruct | 8k | NO - rule 3 | mirror or third party repack | D: ND; PT: yes |
| 8.030261248 | Meta-Llama-3.1-8B-Instruct | NousResearch/Meta-Llama-3.1-8B-Instruct | 128k | NO - rule 3 | mirror or third party repack | D: ND; PT: yes |
| 8.030261248 | Llama-3.1-Nemotron-Nano-8B-v1 | nvidia/Llama-3.1-Nemotron-Nano-8B-v1 | 128k | YES | rostered (md/models.md); canonical HF API/config/template/paper/Q4 geometry and 16 GiB memory audited (10.02 GiB); exam2 run not dispatched | D: no larger (post) — Llama-3.1-8B-Instruct (8.030261248B); PT: yes (SFT+RL) |
| 8.030261248 | OpenMath2-Llama3.1-8B | nvidia/OpenMath2-Llama3.1-8B | 128k | NO - rule 8 | math specialist | D: ND; PT: yes |
| 8.030261248 | RLPR-Llama3.1-8B-Inst | openbmb/RLPR-Llama3.1-8B-Inst | 128k | NO - rule 2 | rule 2: reasoning enhancement without a documented off switch | D: ND; PT: yes |
| 8.030261248 | openchat-3.6-8b-20240522 | openchat/openchat-3.6-8b-20240522 | 8k | YES | rostered (md/models.md); canonical HF API/config/template/paper/Q4 geometry and 16 GiB memory audited (5.80 GiB); exam2 run not dispatched | D: ND; PT: yes |
| 8.030261248 | llama-3-youko-8b-instruct | rinna/llama-3-youko-8b-instruct | 8k | YES | rostered (md/models.md); canonical HF API/config/template/paper/Q4 geometry and 16 GiB memory audited (5.80 GiB); exam2 run not dispatched | D: ND; PT: yes |
| 8.030261248 | LLaMA-3-8B-SFR-Iterative-DPO-Concise-R | Salesforce/LLaMA-3-8B-SFR-Iterative-DPO-Concise-R | 8k | YES | rostered (md/models.md); canonical HF API/config/template/paper/Q4 geometry and 16 GiB memory audited (5.80 GiB); exam2 run not dispatched | D: ND; PT: yes |
| 8.030261248 | LLaMA-3-8B-SFR-Iterative-DPO-R | Salesforce/LLaMA-3-8B-SFR-Iterative-DPO-R | 8k | YES | rostered (md/models.md); canonical HF API/config/template/paper/Q4 geometry and 16 GiB memory audited (5.80 GiB); exam2 run not dispatched | D: ND; PT: yes |
| 8.030261248 | Llama-xLAM-2-8b-fc-r | Salesforce/Llama-xLAM-2-8b-fc-r | 128k | YES | rostered (md/models.md); canonical HF API/config/template/paper/Q4 geometry and 16 GiB memory audited (10.02 GiB); exam2 run not dispatched | D: ND; PT: yes |
| 8.030261248 | Skywork-o1-Open-Llama-3.1-8B | Skywork/Skywork-o1-Open-Llama-3.1-8B | 128k | NO - rule 2 | reasoning off switch | D: ND; PT: yes |
| 8.030261248 | Llama-3-Swallow-8B-Instruct-v0.1 | tokyotech-llm/Llama-3-Swallow-8B-Instruct-v0.1 | 8k | NO - rule 7 | non-English/language-specific checkpoint | D: ND; PT: yes |
| 8.030261248 | Llama-3.1-Swallow-8B-Instruct-v0.1 | tokyotech-llm/Llama-3.1-Swallow-8B-Instruct-v0.1 | 8k | NO - rule 7 | non-English/language-specific checkpoint | D: ND; PT: yes |
| 8.030261248 | Llama-3.1-Swallow-8B-Instruct-v0.2 | tokyotech-llm/Llama-3.1-Swallow-8B-Instruct-v0.2 | 8k | NO - rule 7 | non-English/language-specific checkpoint | D: ND; PT: yes |
| 8.030261248 | Llama-3.1-Swallow-8B-Instruct-v0.3 | tokyotech-llm/Llama-3.1-Swallow-8B-Instruct-v0.3 | 8k | NO - rule 7 | non-English/language-specific checkpoint | D: ND; PT: yes |
| 8.030261248 | Llama-3.1-Swallow-8B-Instruct-v0.5 | tokyotech-llm/Llama-3.1-Swallow-8B-Instruct-v0.5 | 128k | NO - rule 7 | non-English/language-specific checkpoint | D: ND; PT: yes |
| 8.03026944 | UserLM-8b | microsoft/UserLM-8b | 8k | NO - rule 8 | agent or specialist | D: ND; PT: yes |
| 8.030277632 | UserLM-2.0 | microsoft/UserLM-2.0 | 128k | NO - rule 8 | agent or specialist | D: ND; PT: yes |
| 8.030285824 | kanana-1.5-8b-instruct-2505 | kakaocorp/kanana-1.5-8b-instruct-2505 | 32k | YES | rostered (md/models.md); canonical HF API/config/template/paper/Q4 geometry and 16 GiB memory audited (6.64 GiB); exam2 run not dispatched | D: ND; PT: yes |
| 8.030326784 | Llama-3.1-Tulu-3-8B | allenai/Llama-3.1-Tulu-3-8B | 128k | YES | rostered (md/models.md); canonical HF API/config/template/paper/Q4 geometry and 16 GiB memory audited (10.02 GiB); exam2 run not dispatched | D: ND; PT: yes |
| 8.030326784 | Llama-3.1-Tulu-3-8B-DPO | allenai/Llama-3.1-Tulu-3-8B-DPO | 128k | YES | rostered (md/models.md); canonical HF API/config/template/paper/Q4 geometry and 16 GiB memory audited (10.02 GiB); exam2 run not dispatched | D: ND; PT: yes |
| 8.030326784 | Llama-3.1-Tulu-3-8B-SFT-no-math-data | allenai/Llama-3.1-Tulu-3-8B-SFT-no-math-data | 128k | NO - rule 2 | reasoning off switch | D: ND; PT: yes |
| 8.030326784 | Llama-3.1-Tulu-3-8B-SFT-no-persona-data | allenai/Llama-3.1-Tulu-3-8B-SFT-no-persona-data | 128k | YES | rostered (md/models.md); canonical HF API/config/template/paper/Q4 geometry and 16 GiB memory audited (10.02 GiB); exam2 run not dispatched | D: ND; PT: yes |
| 8.030326784 | Llama-3.1-Tulu-3-8B-SFT-no-safety-data | allenai/Llama-3.1-Tulu-3-8B-SFT-no-safety-data | 128k | NO - rule 8 | safety specialized | D: ND; PT: yes |
| 8.030326784 | Llama-3.1-Tulu-3-8B-SFT-no-wildchat-data | allenai/Llama-3.1-Tulu-3-8B-SFT-no-wildchat-data | 128k | YES | rostered (md/models.md); canonical HF API/config/template/paper/Q4 geometry and 16 GiB memory audited (10.02 GiB); exam2 run not dispatched | D: ND; PT: yes |
| 8.030326784 | Llama-3.1-Tulu-3.1-8B | allenai/Llama-3.1-Tulu-3.1-8B | 128k | YES | rostered (md/models.md); canonical HF API/config/template/paper/Q4 geometry and 16 GiB memory audited (10.02 GiB); exam2 run not dispatched | D: ND; PT: yes |
| 8.030523392 | Hermes-2-Pro-Llama-3-8B | NousResearch/Hermes-2-Pro-Llama-3-8B | 8k | YES | rostered (md/models.md); canonical HF API/config/template/paper/Q4 geometry and 16 GiB memory audited (5.80 GiB); exam2 run not dispatched | D: ND; PT: yes |
| — | Llama-3.1-8B-Instruct-da8w8-torchao-v0.17.0 | amd/Llama-3.1-8B-Instruct-da8w8-torchao-v0.17.0 | 128k | NO - rule 3 | rule 3: third-party AMD torchao da8w8 repack of meta-llama/Llama-3.1-8B-Instruct; packed I8/BF16 metadata gives no logical parameter count | D: ND; PT: yes |
| — | Llama-3.1-8B-Instruct-w4a16-tao-symchannel-torchao-v0.17.0 | amd/Llama-3.1-8B-Instruct-w4a16-tao-symchannel-torchao-v0.17.0 | 128k | NO - rule 3 | rule 3: third-party AMD torchao w4a16 symchannel repack of meta-llama/Llama-3.1-8B-Instruct; packed I8/BF16 metadata gives no logical parameter count | D: ND; PT: yes |
| 8.036552704 | Llama-3.1-Nemotron-8B-UltraLong-1M-Instruct | nvidia/Llama-3.1-Nemotron-8B-UltraLong-1M-Instruct | 1048k | YES | rostered (md/models.md); general instruction-tuning and standard-benchmark evidence; config/chat template/paper https://arxiv.org/abs/2504.06214/pinned Llama converter and Q4 head geometry audited; exam2 run not dispatched | D: ND; PT: yes |
| 8.036552704 | Llama-3.1-Nemotron-8B-UltraLong-2M-Instruct | nvidia/Llama-3.1-Nemotron-8B-UltraLong-2M-Instruct | 2096k | YES | rostered (md/models.md); general instruction-tuning and standard-benchmark evidence; config/chat template/paper https://arxiv.org/abs/2504.06214/pinned Llama converter and Q4 head geometry audited; exam2 run not dispatched | D: ND; PT: yes |
| 8.036552704 | Llama-3.1-Nemotron-8B-UltraLong-4M-Instruct | nvidia/Llama-3.1-Nemotron-8B-UltraLong-4M-Instruct | 4192k | YES | rostered (md/models.md); general instruction-tuning and standard-benchmark evidence; config/chat template/paper https://arxiv.org/abs/2504.06214/pinned Llama converter and Q4 head geometry audited; exam2 run not dispatched | D: ND; PT: yes |
| — | Phi-4-reasoning-plus-w4a16-asym-torchao-v0.17.0 | amd/Phi-4-reasoning-plus-w4a16-asym-torchao-v0.17.0 | 32k | NO - rule 3 | rule 3: third-party AMD torchao w4a16 asym repack of microsoft/Phi-4-reasoning-plus; packed U8/BF16 metadata gives no logical parameter count | D: ND; PT: yes |
| 8.100852736 | Nemotron-H-8B-Reasoning-128K | nvidia/Nemotron-H-8B-Reasoning-128K | 128k | NO - rule 2 | reasoning off switch | D: ND; PT: yes |
| — | Llama-3.1-8B-Instruct-w4a16-tao-symgroup-torchao-v0.17.0 | amd/Llama-3.1-8B-Instruct-w4a16-tao-symgroup-torchao-v0.17.0 | 128k | NO - rule 3 | rule 3: third-party AMD torchao w4a16 symgroup repack of meta-llama/Llama-3.1-8B-Instruct; packed I8/BF16 metadata gives no logical parameter count | D: ND; PT: yes |
| 8.170848256 | granite-3.0-8b-lora-intrinsics-v0.1 | ibm-granite/granite-3.0-8b-lora-intrinsics-v0.1 | 4k | NO - rule 11 | draft/adaptor checkpoint; not standalone | D: ND; PT: yes |
| 8.170848256 | granite-3.1-8b-lora-intrinsics-v0.1 | ibm-granite/granite-3.1-8b-lora-intrinsics-v0.1 | 128k | NO - rule 11 | draft/adaptor checkpoint; not standalone | D: ND; PT: yes |
| 8.170848256 | granite-3.2-8b-instruct-preview | ibm-granite/granite-3.2-8b-instruct-preview | 128k | NO - rule 2 | reasoning off switch | D: ND; PT: yes |
| 8.17086464 | granite-3.3-8b-instruct | ibm-granite/granite-3.3-8b-instruct | 128k | NO - rule 2 | reasoning off switch | D: ND; PT: yes |
| 8.0+ | granite-8b/20b/34b-code-base/instruct (v1+v2, r1.1) | ibm-granite/granite-{8b,20b,34b}-code-* | 4k-128k | NO - grouped row | family grouping only, not an extra checkpoint; see individual rows: 8B instruct 4k/128k are rostered, 3B 128k fails rule 6 (head 80), base variants fail rule 1, and 20B/34B are above the current cutoff | D: ND; PT: mixed |
| 8.030261248 | Llama-3.1-8B-Instruct | meta-llama/Llama-3.1-8B-Instruct | 128k | YES | rostered (md/models.md); canonical HF API/template/paper and 16 GiB memory audited (10.02 GiB); geometry and Q4 conversion established by the cited historical logs because the gated raw config was unavailable; exam2 run not dispatched | D: ND; PT: yes (instruct+RLHF) |
| 8.030261248 | HARC-Llama-3.1-8B-Instruct | microsoft/HARC-Llama-3.1-8B-Instruct | 128k | YES | rostered (md/models.md); canonical HF API/config/template/paper/Q4 geometry and 16 GiB memory audited (10.02 GiB); exam2 run not dispatched | D: ND; PT: yes |
| 8.030261248 | LLaMA-3-8B-SFR-SFT-R | Salesforce/LLaMA-3-8B-SFR-SFT-R | 8k | YES | rostered (md/models.md); canonical HF API/config/template/paper/Q4 geometry and 16 GiB memory audited (5.80 GiB); exam2 run not dispatched | D: ND; PT: yes |
| 8.030263296 | Llama3-ChatQA-1.5-8B | nvidia/Llama3-ChatQA-1.5-8B | 8k | YES | rostered (md/models.md); canonical HF API/config/template/paper/Q4 geometry and 16 GiB memory audited (5.80 GiB); exam2 run not dispatched | D: ND; PT: yes |
| 8.030326784 | Llama-3.1-Tulu-3-8B-SFT | allenai/Llama-3.1-Tulu-3-8B-SFT | 128k | YES | rostered (md/models.md); canonical HF API/config/template/paper/Q4 geometry and 16 GiB memory audited (10.02 GiB); exam2 run not dispatched | D: ND; PT: yes |
| 8.054910976 | granite-8b-code-instruct-128k | ibm-granite/granite-8b-code-instruct-128k | 125k | YES | rostered (md/models.md); canonical HF API/config/template/paper/Q4 geometry and 16 GiB memory audited (10.47 GiB); exam2 run not dispatched | D: ND; PT: yes |
| 8.054910976 | granite-8b-code-instruct-4k | ibm-granite/granite-8b-code-instruct-4k | 4k | YES | rostered (md/models.md); canonical HF API/config/template/paper/Q4 geometry and 16 GiB memory audited (5.69 GiB); exam2 run not dispatched | D: ND; PT: yes |
| 8.170848256 | granite-3.0-8b-instruct | ibm-granite/granite-3.0-8b-instruct | 4k | YES | rostered (md/models.md); canonical HF API/config/template/paper/Q4 geometry and 16 GiB memory audited (5.77 GiB); exam2 run not dispatched | D: ND; PT: yes |
| 8.170848256 | granite-3.1-8b-instruct | ibm-granite/granite-3.1-8b-instruct | 128k | YES | rostered (md/models.md); canonical HF API/config/template/paper/Q4 geometry and 16 GiB memory audited (11.22 GiB); exam2 run not dispatched | D: ND; PT: yes |
| 8.170848256 | granite-3.2-8b-instruct | ibm-granite/granite-3.2-8b-instruct | 128k | NO - rule 2 | reasoning off switch | D: ND; PT: yes |
| 8.17086464 | granite-3.3-8b-math-prm-v2 | ibm-granite/granite-3.3-8b-math-prm-v2 | 128k | NO - rule 8 | specialist or nonstandalone | D: ND; PT: yes |
| 8.185253888 | AgentCPM-Report | openbmb/AgentCPM-Report | 64k | NO - rule 8 | agent or specialist | D: ND; PT: yes |
| 8.185253888 | MiniCPM4-8B | openbmb/MiniCPM4-8B | 32k | YES | rostered (md/models.md); canonical HF API/config/template/paper/Q4 geometry and 16 GiB memory audited (5.88 GiB); exam2 run not dispatched | D: ND; PT: ND (8B-specific card) |
| 8.185253888 | MiniCPM4-8B-marlin-vLLM | openbmb/MiniCPM4-8B-marlin-vLLM | 32k | YES | rostered (md/models.md); first-party 4-bit GPTQ tensors use standard GPTQ shapes (not Marlin-repacked) and match the pinned b13865 dequant_gptq path; standalone card/chat template/MiniCPM4 report/Q4 head geometry audited; logical count cross-checked against the BF16 sibling and matching logical tensor set; 16 GiB memory estimate 5.88 GiB; exam2 run not dispatched | D: ND; PT: yes |
| 8.185253888 | MiniCPM4-MCP | openbmb/MiniCPM4-MCP | 32k | NO - rule 8 | rule 8: MCP tool-agent specialist | D: ND; PT: yes |
| 8.185253888 | MiniCPM4-Survey | openbmb/MiniCPM4-Survey | 32k | NO - rule 8 | specialist or nonstandalone | D: ND; PT: yes |
| 8.185253888 | MiniCPM4.1-8B | openbmb/MiniCPM4.1-8B | 64k | YES | rostered (md/models.md); canonical HF API/config/template/paper/Q4 geometry and 16 GiB memory audited (6.16 GiB); exam2 run not dispatched | D: ND; PT: yes (SFT+RL; thinking toggle documented) |
| 8.185270336 | NOSA-8B | openbmb/NOSA-8B | — | NO - rule 5 | converter; SparseLlamaForCausalLM | D: ND; PT: yes |
| 8.185746944 | Zebra-Llama-8B-16MLA-16Mamba-SFT | amd/Zebra-Llama-8B-16MLA-16Mamba-SFT | 128k | NO - rule 5 | rule 5: custom Zebra/HyLo hybrid geometry is not described to the pinned converter/server | D: ND; PT: yes |
| 8.188556288 | SciCore-Mol | openbmb/SciCore-Mol | 40k | NO - rule 8 | rule 8: molecular perception/generation with external cognitive modules is the primary narrow domain; technical report linked by the official card does not cure specialization | D: ND; PT: yes |
| 8.19073536 | tmax-sft-8b | allenai/tmax-sft-8b | 40k | NO - rule 8 | agent or specialist | D: ND; PT: yes |
| 8.19073536 | CAT-Paws-8B | cyberagent/CAT-Paws-8B | 40k | NO - rule 8 | agent or specialist | D: ND; PT: yes |
| 8.19073536 | CAT-Thinking-8B | cyberagent/CAT-Thinking-8B | 40k | YES | rostered (md/models.md); canonical HF API/config/template/paper/Q4 geometry and 16 GiB memory audited (7.19 GiB); exam2 run not dispatched | D: yes (post) — gpt-oss-120b (120B) teacher dataset; PT: yes |
| 8.19073536 | DeepSeek-R1-0528-Qwen3-8B | deepseek-ai/DeepSeek-R1-0528-Qwen3-8B | 128k | NO - rule 2 | reasoning off switch | D: ND; PT: yes |
| 8.19073536 | qwen3-8b-djinnsdf-dolci | EleutherAI/qwen3-8b-djinnsdf-dolci | 40k | NO - rule 8 | rule 8: reward-hacking research organism; card explicitly says not general-purpose | D: ND; PT: yes |
| 8.19073536 | KD-Tinker | HuggingFaceH4/KD-Tinker | 32k | NO - rule 4 | rule 4: auto-generated card has no model lineage or family report; its only arXiv tag (1910.09700) concerns carbon accounting, not this checkpoint | D: ND; PT: yes |
| 8.19073536 | Efficient-DLM-8B | nvidia/Efficient-DLM-8B | — | NO - rule 5 | converter; EfficientDLM | D: ND; PT: yes |
| 8.19073536 | Nemotron-Cascade-8B | nvidia/Nemotron-Cascade-8B | 32k | NO - rule 8 | agent or specialist | D: ND; PT: yes |
| 8.19073536 | Nemotron-Cascade-8B-Thinking | nvidia/Nemotron-Cascade-8B-Thinking | 32k | NO - rule 8 | agent or specialist | D: ND; PT: yes |
| 8.19073536 | Nemotron-Orchestrator-8B | nvidia/Nemotron-Orchestrator-8B | 40k | NO - rule 8 | agent or specialist | D: ND; PT: yes |
| 8.19073536 | Nemotron-Terminal-8B | nvidia/Nemotron-Terminal-8B | 40k | NO - rule 8 | agent or specialist | D: ND; PT: yes |
| 8.19073536 | MathForm-8B | openbmb/MathForm-8B | 40k | NO - rule 8 | math specialist | D: ND; PT: yes |
| 8.19073536 | Qwen3-8B | Qwen/Qwen3-8B | 40k | YES | rostered (md/models.md); canonical HF API/config/template/paper/Q4 geometry and 16 GiB memory audited (7.19 GiB); exam2 run not dispatched | D: yes (post) — Qwen3-32B (32B) or Qwen3-235B-A22B (235B total/22B active); PT: yes (multi-stage) |
| 8.19073536 | WebWorld-8B | Qwen/WebWorld-8B | 40k | NO - rule 8 | agent or specialist | D: ND; PT: yes |
| 8.19073536 | PaCoRe-8B | stepfun-ai/PaCoRe-8B | 320k | NO - rule 8 | rule 8: parallel-reasoning research checkpoint | D: ND; PT: yes |
| 8.19073536 | RLVR-8B-0926 | stepfun-ai/RLVR-8B-0926 | 320k | NO - rule 8 | rule 8: reasoning-oriented RL research checkpoint | D: ND; PT: yes |
| 8.19073536 | ContextPilot-8B | tencent/ContextPilot-8B | 40k | NO - rule 8 | agent or specialist | D: ND; PT: yes |
| 8.19073536 | WeDLM-8B-Instruct | tencent/WeDLM-8B-Instruct | — | NO - rule 5 | converter; WeDLMForCausalLM | D: ND; PT: yes |
| 8.19073536 | Qwen3-Swallow-8B-CPT-v0.2 | tokyotech-llm/Qwen3-Swallow-8B-CPT-v0.2 | 40k | NO - rule 7 | non-English/language-specific checkpoint | D: ND; PT: yes |
| 8.19073536 | Qwen3-Swallow-8B-RL-v0.2 | tokyotech-llm/Qwen3-Swallow-8B-RL-v0.2 | 40k | NO - rule 7 | non-English/language-specific checkpoint | D: ND; PT: yes |
| 8.19073536 | Qwen3-Swallow-8B-SFT-v0.2 | tokyotech-llm/Qwen3-Swallow-8B-SFT-v0.2 | 40k | NO - rule 7 | non-English/language-specific checkpoint | D: ND; PT: yes |
| 8.190737664 | Medical-Qwen3-Swallow-8B | tokyotech-llm/Medical-Qwen3-Swallow-8B | 40k | NO - rule 7 | non-English/language-specific checkpoint | D: ND; PT: yes |
| 8.223748096 | AquilaMed-RL | BAAI/AquilaMed-RL | — | NO - rule 5 | converter; AquilaForCausalLM | D: ND; PT: yes |
| 8.310501376 | rnj-1 | EssentialAI/rnj-1 | 32k | NO - rule 8 | agent or specialist | D: ND; PT: yes |
| 8.310501376 | rnj-1-instruct | EssentialAI/rnj-1-instruct | 32k | NO - rule 8 | agent or specialist | D: ND; PT: yes |
| 8.310501376 | rnj-1.5-instruct | EssentialAI/rnj-1.5-instruct | — | NO - rule 5 | converter; Rnj1ForCausalLM | D: ND; PT: yes |
| 8.339929856 | LFM2-8B-A1B | LiquidAI/LFM2-8B-A1B | 125k | YES | rostered (md/models.md); canonical HF API/config/template/paper/Q4 geometry and 16 GiB memory audited (6.10 GiB); exam2 run not dispatched | D: ND; PT: yes |
| 8.379095296 | Zebra-Llama-8B-8MLA-24Mamba-SFT | amd/Zebra-Llama-8B-8MLA-24Mamba-SFT | 128k | NO - rule 5 | rule 5: custom Zebra/HyLo hybrid geometry is not described to the pinned converter/server | D: ND; PT: yes |
| 8.4141056 | Mistral-NeMo-Minitron-8B-Instruct | nvidia/Mistral-NeMo-Minitron-8B-Instruct | 8k | YES | rostered (md/models.md); canonical HF API/config/template/paper/Q4 geometry and 16 GiB memory audited (6.08 GiB); exam2 run not dispatched | D: yes (pre) — Mistral-NeMo 12B (12.247782400B) pruning/distillation; PT: yes (SFT+preference) |
| 8.467856832 | LFM2.5-8B-A1B | LiquidAI/LFM2.5-8B-A1B | 125k | NO - rule 2 | reasoning off switch | D: ND; PT: yes |
| 8.479990848 | Bunny-Llama-3-8B-V | BAAI/Bunny-Llama-3-8B-V | — | NO - rule 5 | converter; BunnyLlamaForCausalLM | D: ND; PT: yes |
| 8.48955392 | Nemotron-Labs-Diffusion-8B | nvidia/Nemotron-Labs-Diffusion-8B | — | NO - rule 5 | converter; NemotronLabsDiffusionModel | D: ND; PT: yes |
| 8.49201152 | Emu3-Chat | BAAI/Emu3-Chat | — | NO - rule 5 | converter; Emu3ForCausalLM | D: ND; PT: yes |
| 8.492044322 | Nemotron-Labs-Sigma-8B | nvidia/Nemotron-Labs-Sigma-8B | — | NO - rule 5 | converter; NemotronLabsSigmaModel | D: ND; PT: yes |
| 8.492044322 | Nemotron-Labs-Sigma-8B-instruct | nvidia/Nemotron-Labs-Sigma-8B-instruct | — | NO - rule 5 | converter; NemotronLabsSigmaModel | D: ND; PT: yes |
| 8.537680896 | codegemma-1.1-7b-it | google/codegemma-1.1-7b-it | 8k | YES | rostered (md/models.md); broad code-chat/instruction checkpoint; config/template/paper/Q4 geometry and 16 GiB memory audited (6.78 GiB); pinned Gemma converter/runtime supported; exam2 run not dispatched | D: ND; PT: yes (instruction tuning) |
| 8.537680896 | codegemma-7b-it | google/codegemma-7b-it | 8k | YES | rostered (md/models.md); broad code-chat/instruction checkpoint; config/template/paper/Q4 geometry and 16 GiB memory audited (6.78 GiB); pinned Gemma converter/runtime supported; exam2 run not dispatched | D: ND; PT: yes (instruction tuning) |
| 8.537680896 | gemma-1.1-7b-it | google/gemma-1.1-7b-it | 8k | YES | rostered (md/models.md); config/template/paper/Q4 geometry and 16 GiB memory audited (6.78 GiB); pinned Gemma converter/runtime supported; exam2 run not dispatched | D: ND; PT: yes (instruct+RLHF) |
| 8.537680896 | gemma-7b-aps-it | google/gemma-7b-aps-it | 8k | NO - rule 8 | abstractive proposition segmentation/claim extraction specialist; config 8k/head 256 audited | D: ND; PT: yes (SFT) |
| 8.537680896 | gemma-7b-it | google/gemma-7b-it | 8k | YES | rostered (md/models.md); config/template/paper/Q4 geometry and 16 GiB memory audited (6.78 GiB); pinned Gemma converter/runtime supported; exam2 run not dispatched | D: ND; PT: yes (instruction tuning) |
| 8.537680896 | zephyr-7b-gemma-sft-v0.1 | HuggingFaceH4/zephyr-7b-gemma-sft-v0.1 | 8k | YES | rostered (md/models.md); canonical HF API/config/template/paper/Q4 geometry and 16 GiB memory audited (6.78 GiB); exam2 run not dispatched | D: no larger (post) — same-size alignment distillation; PT: yes (SFT+DPO) |
| 8.537680896 | zephyr-7b-gemma-v0.1 | HuggingFaceH4/zephyr-7b-gemma-v0.1 | 8k | YES | rostered (md/models.md); canonical HF API/config/template/paper/Q4 geometry and 16 GiB memory audited (6.78 GiB); exam2 run not dispatched | D: no larger (post) — same-size alignment distillation; PT: yes (SFT+DPO) |
| 8.537680896 | openchat-3.5-0106-gemma | openchat/openchat-3.5-0106-gemma | 8k | YES | rostered (md/models.md); canonical HF API/config/template/paper/Q4 geometry and 16 GiB memory audited (6.78 GiB); exam2 run not dispatched | D: ND; PT: yes |
| 8.590200832 | llm-jp-4-8b-instruct | llm-jp/llm-jp-4-8b-instruct | 64k | NO - rule 7 | non-English/language-specific checkpoint | D: ND; PT: yes |
| 8.590200832 | llm-jp-4-8b-thinking | llm-jp/llm-jp-4-8b-thinking | 64k | NO - rule 7 | non-English/language-specific checkpoint | D: ND; PT: yes |
| 8.590200832 | llm-jp-4.1-8b-thinking | llm-jp/llm-jp-4.1-8b-thinking | 64k | NO - rule 8 | agent or specialist | D: ND; PT: yes |
| 8.590200832 | llm-jp-4.1-8b-thinking-interleaved-sft | llm-jp/llm-jp-4.1-8b-thinking-interleaved-sft | 64k | NO - rule 7 | non-English/language-specific checkpoint | D: ND; PT: yes |
| 8.590200832 | llm-jp-4.1-8b-thinking-sft | llm-jp/llm-jp-4.1-8b-thinking-sft | 64k | NO - rule 7 | non-English/language-specific checkpoint | D: ND; PT: yes |
| 8.590200832 | llm-jp-4.2-8b-thinking | llm-jp/llm-jp-4.2-8b-thinking | 64k | NO - rule 7 | non-English/language-specific checkpoint | D: ND; PT: yes |
| 8.590200832 | llm-jp-exp260903_8b_math-code-rl | llm-jp/llm-jp-exp260903_8b_math-code-rl | 64k | NO - rule 7 | non-English/language-specific checkpoint | D: ND; PT: yes |
| 8.590200832 | sci-llm-jp-4-8b-thinking | llm-jp/sci-llm-jp-4-8b-thinking | 64k | NO - rule 7 | non-English/language-specific checkpoint | D: ND; PT: yes |
| 8.652785664 | Penguin-VL-8B | tencent/Penguin-VL-8B | — | NO - rule 5 | converter; PenguinVLQwen3ForCausalLM | D: ND; PT: yes |
| — | granite-4.2-8b-w4a16-llmcompressor | amd/granite-4.2-8b-w4a16-llmcompressor | 128k | NO - rule 3 | rule 3: third-party AMD llmcompressor w4a16 repack of ibm-granite/granite-4.2-8b; packed I32/BF16 metadata gives no logical parameter count | D: ND; PT: yes |
| — | granite-4.2-8b-w8a8-llmcompressor | amd/granite-4.2-8b-w8a8-llmcompressor | 128k | NO - rule 3 | rule 3: third-party AMD llmcompressor w8a8 repack of ibm-granite/granite-4.2-8b; packed I8/BF16 metadata gives no logical parameter count | D: ND; PT: yes |
| 8.79159296 | granite-4.1-8b | ibm-granite/granite-4.1-8b | 128k | YES | rostered (md/models.md); canonical HF API/config/template/paper/Q4 geometry and 16 GiB memory audited (11.56 GiB); exam2 run not dispatched | D: ND; PT: yes |
| 8.79159296 | granite-4.1-8b-llmon-preview | ibm-granite/granite-4.1-8b-llmon-preview | 128k | YES | rostered (md/models.md); canonical HF API/config/template/paper/Q4 geometry and 16 GiB memory audited (11.56 GiB); exam2 run not dispatched | D: ND; PT: yes |
| 8.79159296 | granite-4.2-8b | ibm-granite/granite-4.2-8b | 128k | NO - rule 8 | agent or specialist | D: ND; PT: yes |
| 8.804241408 | internlm3-8b-instruct | internlm/internlm3-8b-instruct | 32k | NO - rule 2 | reasoning off switch | D: ND; PT: yes |
| 8.829407232 | Yi-1.5-9B-Chat | 01-ai/Yi-1.5-9B-Chat | 4k | YES | rostered (md/models.md); canonical HF API/config/template/paper/Q4 geometry and 16 GiB memory audited (6.06 GiB); exam2 run not dispatched | D: ND; PT: yes |
| 8.829407232 | Yi-1.5-9B-Chat-16K | 01-ai/Yi-1.5-9B-Chat-16K | 16k | YES | rostered (md/models.md); canonical HF API/config/template/paper/Q4 geometry and 16 GiB memory audited (6.38 GiB); exam2 run not dispatched | D: ND; PT: yes |
| 8.829407232 | Yi-Coder-9B-Chat | 01-ai/Yi-Coder-9B-Chat | 128k | YES | rostered (md/models.md); canonical HF API/config/template/paper/Q4 geometry and 16 GiB memory audited (9.33 GiB); exam2 run not dispatched | D: ND; PT: yes |
| 8.829407232 | Infinity-Instruct-3M-0625-Yi-1.5-9B | BAAI/Infinity-Instruct-3M-0625-Yi-1.5-9B | 4k | YES | rostered (md/models.md); canonical HF API/config/template/paper/Q4 geometry and 16 GiB memory audited (6.06 GiB); exam2 run not dispatched | D: ND; PT: yes |
| 8.888227328 | NVIDIA-Nemotron-Nano-9B-v2 | nvidia/NVIDIA-Nemotron-Nano-9B-v2 | 128k | YES | rostered (md/models.md); canonical HF API/config/template/paper/Q4 geometry and 16 GiB memory audited (6.55 GiB); exam2 run not dispatched | D: yes (post) — NVIDIA-Nemotron-Nano-12B-v2 (12.310001152B) compression; PT: yes (SFT+RL) |
| 8.888227328 | NVIDIA-Nemotron-Nano-9B-v2-Japanese | nvidia/NVIDIA-Nemotron-Nano-9B-v2-Japanese | 128k | NO - rule 7 | non-English/language-specific checkpoint | D: ND; PT: yes |
| 8.896598298 | Sage-NCP-Preview-9B-Midtrain | internlm/Sage-NCP-Preview-9B-Midtrain | — | NO - rule 5 | converter; SageNCPForCausalLM | D: ND; PT: yes |
| 8.896598298 | Sage-NCP-Preview-9B-PretrainMerge | internlm/Sage-NCP-Preview-9B-PretrainMerge | — | NO - rule 5 | converter; SageNCPForCausalLM | D: ND; PT: yes |
| 8.896602394 | Sage-NCP-Preview-9B-Agent | internlm/Sage-NCP-Preview-9B-Agent | — | NO - rule 5 | converter; SageNCPForCausalLM | D: ND; PT: yes |
| 8.896602394 | Sage-NCP-Preview-9B-Blender | internlm/Sage-NCP-Preview-9B-Blender | — | NO - rule 5 | converter; SageNCPForCausalLM | D: ND; PT: yes |
| 8.896602394 | Sage-NCP-Preview-9B-Instruct | internlm/Sage-NCP-Preview-9B-Instruct | — | NO - rule 5 | converter; SageNCPForCausalLM | D: ND; PT: yes |
| 8.91369216 | POINTS-Seeker | tencent/POINTS-Seeker | — | NO - rule 5 | converter; POINTS_SeekerModel | D: ND; PT: yes |
| 8.91802624 | Ministral-3-8B-Instruct-2512-BF16 | mistralai/Ministral-3-8B-Instruct-2512-BF16 | — | NO - rule 5 | converter | D: ND; PT: yes |
| 8.953803264 | BioReason-Pro-2-9B-SFT | nvidia/BioReason-Pro-2-9B-SFT | — | NO - rule 5 | converter | D: ND; PT: yes |
| 9.028915234 | Nemotron-Labs-Sigma-distill-8B-nfe16 | nvidia/Nemotron-Labs-Sigma-distill-8B-nfe16 | — | NO - rule 5 | converter; NemotronLabsSigmaModel | D: ND; PT: yes |
| 9.028915234 | Nemotron-Labs-Sigma-distill-8B-nfe2 | nvidia/Nemotron-Labs-Sigma-distill-8B-nfe2 | — | NO - rule 5 | converter; NemotronLabsSigmaModel | D: ND; PT: yes |
| 9.028915234 | Nemotron-Labs-Sigma-distill-8B-nfe4 | nvidia/Nemotron-Labs-Sigma-distill-8B-nfe4 | — | NO - rule 5 | converter; NemotronLabsSigmaModel | D: ND; PT: yes |
| 9.028915234 | Nemotron-Labs-Sigma-distill-8B-nfe8 | nvidia/Nemotron-Labs-Sigma-distill-8B-nfe8 | — | NO - rule 5 | converter; NemotronLabsSigmaModel | D: ND; PT: yes |
| 9.028915234 | Nemotron-Labs-Sigma-distill-spec-8B | nvidia/Nemotron-Labs-Sigma-distill-spec-8B | — | NO - rule 5 | converter; NemotronLabsSigmaModel | D: ND; PT: yes |
| 9.241705984 | Gemma2-9B-IT-Simpo-Infinity-Preference | BAAI/Gemma2-9B-IT-Simpo-Infinity-Preference | 8k | NO - ceiling | eligible alternate; above current 256-row cutoff 8.888227328B; displaced by the memory-rule correction; first-party general preference fine-tune of google/gemma-2-9b-it; config/chat template/pinned Gemma2 converter/Q4 geometry and informational memory estimate (6.92 GiB); family paper https://arxiv.org/abs/2408.00118; exam2 run not dispatched | D: ND; PT: yes |
| 9.241705984 | shieldgemma-9b | google/shieldgemma-9b | 8k | NO - rule 8 | safety content-moderation specialist; config 8k/head 256 audited | D: ND; PT: yes |
| 9.241705984 | txgemma-9b-chat | google/txgemma-9b-chat | 8k | NO - rule 8 | therapeutics/drug-development specialist; config 8k/head 256 audited | D: ND; PT: yes |
| 9.241705984 | Gemma-2-Llama-Swallow-9b-it-v0.1 | tokyotech-llm/Gemma-2-Llama-Swallow-9b-it-v0.1 | 8k | NO - rule 7 | non-English/language-specific checkpoint | D: ND; PT: yes |
| 9.26675968 | llm-jp-3-8x1.8b-instruct2 | llm-jp/llm-jp-3-8x1.8b-instruct2 | 4k | NO - rule 7 | non-English/language-specific checkpoint | D: ND; PT: yes |
| 9.26675968 | llm-jp-3-8x1.8b-instruct3 | llm-jp/llm-jp-3-8x1.8b-instruct3 | 4k | NO - rule 7 | non-English/language-specific checkpoint | D: ND; PT: yes |
| 9.39995136 | glm-4-9b-chat-hf | zai-org/glm-4-9b-chat-hf | 128k | NO - ceiling | eligible alternate; above current 256-row cutoff 8.888227328B; displaced by the memory-rule correction; canonical HF API/config/template/paper/Q4 geometry and informational memory estimate (7.68 GiB); exam2 run not dispatched | D: ND; PT: yes |
| 9.399951392 | glm-4-9b-chat | zai-org/glm-4-9b-chat | 128k | NO - ceiling | eligible alternate; above current 256-row cutoff 8.888227328B; displaced by the memory-rule correction; ChatGLM config seq_length=131,072 and tokenizer template verified; pinned ChatGLM converter/runtime registered; Q4 head geometry and informational memory estimate (7.68 GiB); family paper https://arxiv.org/abs/2406.12793; exam2 run not dispatched | D: ND; PT: yes |
| 9.399951392 | LongWriter-glm4-9b | zai-org/LongWriter-glm4-9b | 1024k | NO - rule 8 | rule 8: official card and LongWriter paper define a checkpoint specifically trained for 10,000+ word long-form generation (https://arxiv.org/abs/2408.07055), not a general-purpose checkpoint | D: ND; PT: yes |
| 9.40027904 | GLM-4-9B-0414 | zai-org/GLM-4-9B-0414 | 32k | NO - rule 1 | base checkpoint | D: ND; PT: no (base) |
| 9.40027904 | GLM-Z1-9B-0414 | zai-org/GLM-Z1-9B-0414 | 32k | NO - rule 2 | reasoning off switch | D: ND; PT: yes |
| 9.477203968 | MiniCPM-SALA | openbmb/MiniCPM-SALA | — | NO - rule 5 | converter; MiniCPMSALAForCausalLM | D: ND; PT: yes |
| 9.48385792 | glm-4-9b-chat-1m-hf | zai-org/glm-4-9b-chat-1m-hf | 1024k | NO - ceiling | eligible alternate; all other audited rules passed; above current 256-row cutoff 8.888227328B; first-party general chat checkpoint; config/chat template/GLM family report/pinned Glm converter and Q4 head geometry audited; exam2 run not dispatched | D: ND; PT: yes |
| 9.483857952 | glm-4-9b-chat-1m | zai-org/glm-4-9b-chat-1m | 1024k | NO - ceiling | eligible alternate; all other audited rules passed; above current 256-row cutoff 8.888227328B; first-party general chat checkpoint; config/chat template/GLM family report/pinned ChatGLM converter and Q4 head geometry audited; exam2 run not dispatched | D: ND; PT: yes |
| 9.532520048 | Valley3-8B-Instruct | bytedance-research/Valley3-8B-Instruct | — | NO - rule 5 | converter | D: ND; PT: yes |
| 9.568116736 | granite-switch-4.1-8b-preview | ibm-granite/granite-switch-4.1-8b-preview | 128k | NO - rule 11 | rule 11: embedded activated-LoRA adapters and custom switch/Mellea serving workflow; not a plain standalone causal chat checkpoint | D: ND; PT: yes |
| 9.57303623 | granite-switch-4.2-preview | ibm-granite/granite-switch-4.2-preview | 128k | NO - rule 11 | rule 11: embedded Shadow Residual adapter and activation probes require the custom Granite Switch workflow; not a plain standalone causal chat checkpoint | D: ND; PT: yes |
| 9.628553216 | recurrentgemma-9b-it | google/recurrentgemma-9b-it | — | NO - rule 5 | RecurrentGemmaForCausalLM is absent from the pinned converter/runtime; config window is also missing | D: ND; PT: yes |
| 9.653104368 | LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026 | allenai/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026 | — | NO - rule 5 | converter | D: ND; PT: yes |
| 9.766014976 | granite-switch-4.1-8b | ibm-granite/granite-switch-4.1-8b | 128k | NO - rule 10 | rule 10: official card includes a built-in speech-to-text model; embedded adapters also require the custom Granite Switch workflow | D: ND; PT: yes |
| 10.30565376 | Falcon3-10B-Instruct | tiiuae/Falcon3-10B-Instruct | 32k | NO - ceiling | eligible alternate; above current 256-row cutoff 8.888227328B; displaced by the memory-rule correction; canonical HF API/config/template/paper/Q4 geometry and informational memory estimate (8.18 GiB); exam2 run not dispatched | D: no larger — depth-upscaled from Falcon3-7B (7B); PT: yes |
| 10.52192768 | LongCite-glm4-9b | zai-org/LongCite-glm4-9b | 128k | NO - rule 8 | rule 8: fine-grained citation generation for long-context QA is the primary narrow task; config seq_length=131,072 gives a passing 8.29 GiB estimate | D: ND; PT: yes |
| 10.653904896 | xgen-small-9B-instruct-r | Salesforce/xgen-small-9B-instruct-r | 256k | NO - ceiling | eligible alternate; all other audited rules passed; above current 256-row cutoff 8.888227328B; config/chat template/xGen-small report https://arxiv.org/abs/2505.06496/pinned Llama converter and Q4 geometry audited; config window 262,144 (card table says 128k) retained as metadata; exam2 run not dispatched | D: ND; PT: yes |
| 10.731524096 | SOLAR-10.7B-Instruct-v1.0 | upstage/SOLAR-10.7B-Instruct-v1.0 | 4k | NO - ceiling | eligible alternate; above current 256-row cutoff 8.888227328B; displaced by the memory-rule correction; canonical HF API/config/template/paper/Q4 geometry and informational memory estimate (7.21 GiB); exam2 run not dispatched | D: ND; PT: yes |
| 10.73154048 | Nous-Hermes-2-SOLAR-10.7B | NousResearch/Nous-Hermes-2-SOLAR-10.7B | 4k | NO - ceiling | eligible alternate; above current 256-row cutoff 8.888227328B; displaced by the memory-rule correction; first-party general chat fine-tune of upstage/SOLAR-10.7B-v1.0; config/ChatML template/pinned Llama converter/Q4 geometry and informational memory estimate (7.21 GiB); family paper https://arxiv.org/abs/2312.15166; exam2 run not dispatched | D: ND; PT: yes |
| 11.0 | Falcon2-11B | (no tiiuae repo on HF) | — | NO - rule 3 | official tiiuae repo absent from HF; third-party mirrors such as DevQuasar fail rule 3; ceiling is not the primary reason | D: ND; PT: ND |
| 11.095371252 | NVIDIA-NemotronLabs-VoiceChat-11B | nvidia/NVIDIA-NemotronLabs-VoiceChat-11B | — | NO - rule 5 | converter | D: ND; PT: yes |
| 11.1028224 | falcon-11B | tiiuae/falcon-11B | 8k | NO - rule 1 | rule 1: raw pretrained base checkpoint | D: ND; PT: no (base) |
| — | Llama-3.3-70B-Instruct-w4a16-llmcompressor-asym | amd/Llama-3.3-70B-Instruct-w4a16-llmcompressor-asym | 128k | NO - rule 3 | rule 3: third-party AMD w4a16 repack of meta-llama/Llama-3.3-70B-Instruct; packed I32/BF16 metadata gives no logical parameter count, so the old 18.54 GiB estimate is withdrawn | D: ND; PT: yes |
| 11.615965952 | RLAIF-V-12B | openbmb/RLAIF-V-12B | — | NO - rule 5 | converter; OmniLMMForCausalLM | D: ND; PT: yes |
| 11.626795008 | BAR-2x7B-Code | allenai/BAR-2x7B-Code | — | NO - rule 5 | converter; FlexOlmoForCausalLM | D: ND; PT: yes |
| 11.626795008 | BAR-2x7B-Code-SFT | allenai/BAR-2x7B-Code-SFT | — | NO - rule 5 | converter; FlexOlmoForCausalLM | D: ND; PT: yes |
| 11.626795008 | BAR-2x7B-Math | allenai/BAR-2x7B-Math | — | NO - rule 5 | converter; FlexOlmoForCausalLM | D: ND; PT: yes |
| 11.626795008 | BAR-2x7B-Math-SFT | allenai/BAR-2x7B-Math-SFT | — | NO - rule 5 | converter; FlexOlmoForCausalLM | D: ND; PT: yes |
| 11.626795008 | BAR-2x7B-Safety | allenai/BAR-2x7B-Safety | — | NO - rule 5 | converter; FlexOlmoForCausalLM | D: ND; PT: yes |
| 11.626795008 | BAR-2x7B-Tool-Use | allenai/BAR-2x7B-Tool-Use | — | NO - rule 5 | converter; FlexOlmoForCausalLM | D: ND; PT: yes |
| 11.627401216 | Flex-code-2x7B-1T | allenai/Flex-code-2x7B-1T | — | NO - rule 5 | converter; FlexOlmoForCausalLM | D: ND; PT: yes |
| 11.627401216 | Flex-creative-2x7B-1T | allenai/Flex-creative-2x7B-1T | — | NO - rule 5 | converter; FlexOlmoForCausalLM | D: ND; PT: yes |
| 11.627401216 | Flex-math-2x7B-1T | allenai/Flex-math-2x7B-1T | — | NO - rule 5 | converter; FlexOlmoForCausalLM | D: ND; PT: yes |
| 11.627401216 | Flex-news-2x7B-1T | allenai/Flex-news-2x7B-1T | — | NO - rule 5 | converter; FlexOlmoForCausalLM | D: ND; PT: yes |
| 11.627401216 | Flex-pes2o-2x7B-1T | allenai/Flex-pes2o-2x7B-1T | — | NO - rule 5 | converter; FlexOlmoForCausalLM | D: ND; PT: yes |
| 11.627401216 | Flex-reddit-2x7B-1T | allenai/Flex-reddit-2x7B-1T | — | NO - rule 5 | converter; FlexOlmoForCausalLM | D: ND; PT: yes |
| 12.14318592 | stablelm-2-12b-chat | stabilityai/stablelm-2-12b-chat | 4k | NO - ceiling | eligible alternate; all other audited rules passed; above current 256-row cutoff 8.888227328B; displaced by the continuation roster audit; canonical HF API/config/template/paper/Q4 geometry and 16 GiB memory audited (8.00 GiB); exam2 run not dispatched | D: ND; PT: yes |
| 12.2477824 | Mistral-Nemo-Instruct-2407 | mistralai/Mistral-Nemo-Instruct-2407 | 128k | NO - ceiling | eligible alternate; all other audited rules passed; above current 256-row cutoff 8.888227328B; displaced by the continuation roster audit; canonical HF API/config/template/paper/Q4 geometry and 16 GiB memory audited (13.46 GiB); exam2 run not dispatched | D: ND; PT: yes |
| 12.24780288 | Mistral-Nemo-Japanese-Instruct-2408 | cyberagent/Mistral-Nemo-Japanese-Instruct-2408 | 1000k | NO - rule 7 | rule 7: Japanese continual-pretrained/instruct checkpoint | D: ND; PT: yes |
| 12.292375296 | t5gemma-9b-2b-prefixlm-it | google/t5gemma-9b-2b-prefixlm-it | — | NO - rule 11 | T5GemmaForConditionalGeneration is encoder-decoder, not a standalone causal chat checkpoint; pinned converter also lacks this architecture | D: ND; PT: yes |
| 12.292375296 | t5gemma-9b-2b-ul2-it | google/t5gemma-9b-2b-ul2-it | — | NO - rule 11 | T5GemmaForConditionalGeneration is encoder-decoder, not a standalone causal chat checkpoint; pinned converter also lacks this architecture | D: ND; PT: yes |
| 12.310001152 | Nemotron-Elastic-12B | nvidia/Nemotron-Elastic-12B | 128k | NO - rule 8 | elastic-inference research checkpoint optimized for mathematical/scientific reasoning, not general conversational; /no_think and Nemotron-H support documented | D: ND; PT: yes (post-training; reasoning toggle) |
| 12.310001152 | NVIDIA-Nemotron-Nano-12B-v2 | nvidia/NVIDIA-Nemotron-Nano-12B-v2 | 128k | NO - ceiling | eligible alternate; above current 256-row cutoff 8.888227328B; displaced by the continuation roster audit; canonical HF API/config/template/paper/Q4 geometry and 16 GiB memory audited (8.72 GiB); exam2 run not dispatched | D: ND; PT: yes (SFT+RL; thinking toggle documented) |
| 12.507532544 | cogvlm2-video-llama3-chat | zai-org/cogvlm2-video-llama3-chat | — | NO - rule 5 | converter; CogVLMVideoForCausalLM | D: ND; PT: yes |
| 12.547044352 | Sequential-Hidden-Decoding-8B-n8-Instruct | tencent/Sequential-Hidden-Decoding-8B-n8-Instruct | — | NO - rule 5 | converter; Qwen3ScaleSeqForCausalLM | D: ND; PT: yes |
| 12.85559296 | llm-jp-13b-instruct-full-dolly_en-dolly_ja-ichikara_003_001-oasst_en-oasst_ja-v1.1 | llm-jp/llm-jp-13b-instruct-full-dolly_en-dolly_ja-ichikara_003_001-oasst_en-oasst_ja-v1.1 | — | NO - rule 6 | geometry missing | D: ND; PT: yes |
| 13.0 | Llama-1-13B (base) | meta-llama/Llama-1-13B | 2k | NO - rule 1 | base-only Llama-1 checkpoint; no conversational/instruct variant (rule 1); ceiling is not the primary reason | D: ND; PT: no (base) |
| 13.0 | Llama-2-13B-Chat | meta-llama/Llama-2-13B-Chat | 4k | NO - rule 5 | legacy original .pth release (consolidated*.pth + params.json), with no HF config.json or safetensors.parameters; the pinned HF converter cannot consume this format (nominal historical count retained) | D: ND; PT: yes |
| 13.01586432 | tulu-2-dpo-13b | allenai/tulu-2-dpo-13b | 8k | NO - ceiling | eligible alternate; above current 256-row cutoff 8.888227328B; displaced by the continuation roster audit; canonical HF API/config/template/paper/Q4 geometry and 16 GiB memory audited (10.02 GiB); exam2 run not dispatched | D: ND; PT: yes |
| 13.01586432 | tulu-v2.5-dpo-13b-argilla-orca-pairs | allenai/tulu-v2.5-dpo-13b-argilla-orca-pairs | 4k | NO - ceiling | eligible alternate; above current 256-row cutoff 8.888227328B; displaced by the continuation roster audit; canonical HF API/config/template/paper/Q4 geometry and 16 GiB memory audited (9.14 GiB); exam2 run not dispatched | D: ND; PT: yes |
| 13.01586432 | tulu-v2.5-dpo-13b-hh-rlhf | allenai/tulu-v2.5-dpo-13b-hh-rlhf | 4k | NO - ceiling | eligible alternate; above current 256-row cutoff 8.888227328B; displaced by the continuation roster audit; canonical HF API/config/template/paper/Q4 geometry and 16 GiB memory audited (9.14 GiB); exam2 run not dispatched | D: ND; PT: yes |
| 13.01586432 | tulu-v2.5-dpo-13b-hh-rlhf-60k | allenai/tulu-v2.5-dpo-13b-hh-rlhf-60k | 4k | NO - ceiling | eligible alternate; above current 256-row cutoff 8.888227328B; displaced by the continuation roster audit; canonical HF API/config/template/paper/Q4 geometry and 16 GiB memory audited (9.14 GiB); exam2 run not dispatched | D: ND; PT: yes |
| 13.01586432 | tulu-v2.5-dpo-13b-prm-phase-2 | allenai/tulu-v2.5-dpo-13b-prm-phase-2 | 4k | NO - rule 8 | specialist or nonstandalone | D: ND; PT: yes |
| 13.01586432 | tulu-v2.5-dpo-13b-stackexchange-60k | allenai/tulu-v2.5-dpo-13b-stackexchange-60k | 4k | NO - ceiling | eligible alternate; above current 256-row cutoff 8.888227328B; displaced by the continuation roster audit; canonical HF API/config/template/paper/Q4 geometry and 16 GiB memory audited (9.14 GiB); exam2 run not dispatched | D: ND; PT: yes |
| 13.01586432 | tulu-v2.5-dpo-13b-uf-mean | allenai/tulu-v2.5-dpo-13b-uf-mean | 4k | NO - ceiling | eligible alternate; above current 256-row cutoff 8.888227328B; displaced by the continuation roster audit; canonical HF API/config/template/paper/Q4 geometry and 16 GiB memory audited (9.14 GiB); exam2 run not dispatched | D: ND; PT: yes |
| 13.01586432 | tulu-v2.5-ppo-13b-hh-rlhf-60k | allenai/tulu-v2.5-ppo-13b-hh-rlhf-60k | 4k | NO - ceiling | eligible alternate; above current 256-row cutoff 8.888227328B; displaced by the continuation roster audit; canonical HF API/config/template/paper/Q4 geometry and 16 GiB memory audited (9.14 GiB); exam2 run not dispatched | D: ND; PT: yes |
| 13.01586432 | tulu-v2.5-ppo-13b-stackexchange-60k | allenai/tulu-v2.5-ppo-13b-stackexchange-60k | 4k | NO - ceiling | eligible alternate; repo tie-break above current 256-row cutoff 8.888227328B; canonical HF API/config/template/paper/Q4 geometry and 16 GiB memory audited (9.14 GiB); exam2 run not dispatched | D: ND; PT: yes |
| 13.01586432 | tulu-v2.5-ppo-13b-uf-mean | allenai/tulu-v2.5-ppo-13b-uf-mean | 4k | NO - ceiling | eligible alternate; repo tie-break above current 256-row cutoff 8.888227328B; canonical HF API/config/template/paper/Q4 geometry and 16 GiB memory audited (9.14 GiB); exam2 run not dispatched | D: ND; PT: yes |
| 13.01586432 | PinkElephants-OpenHermes-13B-DPO | EleutherAI/PinkElephants-OpenHermes-13B-DPO | 4k | NO - rule 8 | rule 8: Direct Principle Feedback checkpoint is specifically trained for Pink Elephant topic-avoidance research (paper https://arxiv.org/abs/2402.07896), not a general-purpose release | D: ND; PT: yes |
| 13.01586688 | Llama-2-13b-chat-hf | meta-llama/Llama-2-13b-chat-hf | 4k | NO - ceiling | eligible alternate; above current 256-row cutoff 8.888227328B; canonical HF API/config/template/paper/Q4 geometry and 16 GiB memory audited (9.14 GiB); pinned Llama converter/runtime supported; exam2 run not dispatched | D: ND; PT: yes |
| 13.01586688 | Llama-2-13b-chat-hf | NousResearch/Llama-2-13b-chat-hf | 4k | NO - rule 1 | no chat template | D: ND; PT: yes |
| 13.01602816 | CodeLlama-13b-Instruct-hf | meta-llama/CodeLlama-13b-Instruct-hf | 16k | NO - ceiling | eligible alternate (broad code-chat under the existing coder precedent); above current 256-row cutoff 8.888227328B; canonical HF API/config/template/paper/Q4 geometry and 16 GiB memory audited (11.77 GiB); pinned Llama converter/runtime supported; exam2 run not dispatched | D: ND; PT: yes |
| 13.01602816 | CodeLlama-13b-Instruct-hf-flash | NousResearch/CodeLlama-13b-Instruct-hf-flash | 16k | NO - rule 1 | no chat template | D: ND; PT: yes |
| 13.01602816 | codellama13b_instruct_260k_synthesis | stabilityai/codellama13b_instruct_260k_synthesis | 16k | NO - rule 1 | no chat template | D: ND; PT: yes |
| 13.01619456 | Nous-Hermes-Llama2-13b | NousResearch/Nous-Hermes-Llama2-13b | 4k | NO - rule 1 | no chat template | D: ND; PT: yes |
| 13.13030656 | Swallow-13b-instruct-hf | tokyotech-llm/Swallow-13b-instruct-hf | 4k | NO - rule 1 | no chat template | D: ND; PT: yes |
| 13.13030656 | Swallow-13b-instruct-v0.1 | tokyotech-llm/Swallow-13b-instruct-v0.1 | 4k | NO - rule 7 | non-English/language-specific checkpoint | D: ND; PT: yes |
| 13.5060736 | Nemotron-Labs-Diffusion-14B | nvidia/Nemotron-Labs-Diffusion-14B | — | NO - rule 5 | converter; NemotronLabsDiffusionModel | D: ND; PT: yes |
| 13.568641024 | EMO | allenai/EMO | — | NO - rule 5 | converter; EmoForCausalLM | D: ND; PT: yes |
| 13.568641024 | Emo_1b14b_130B | allenai/Emo_1b14b_130B | — | NO - rule 5 | converter; EmoForCausalLM | D: ND; PT: yes |
| 13.568641024 | Emo_1b14b_1T | allenai/Emo_1b14b_1T | — | NO - rule 5 | converter; EmoForCausalLM | D: ND; PT: yes |
| 13.568641024 | StdMoE_1b14b_130B | allenai/StdMoE_1b14b_130B | — | NO - rule 5 | converter; EmoForCausalLM | D: ND; PT: yes |
| 13.568641024 | StdMoE_1b14b_1T | allenai/StdMoE_1b14b_1T | — | NO - rule 5 | converter; EmoForCausalLM | D: ND; PT: yes |
| 13.568641024 | StdMoE_1b14b_1T_EmoAnnealed | allenai/StdMoE_1b14b_1T_EmoAnnealed | — | NO - rule 5 | converter; EmoForCausalLM | D: ND; PT: yes |
| 13.568641024 | StdMoE_1b14b_1T_Preanneal | allenai/StdMoE_1b14b_1T_Preanneal | — | NO - rule 5 | converter; EmoForCausalLM | D: ND; PT: yes |
| 13.68171008 | llm-jp-13b-instruct-full-ac_001-dolly-ichikara_004_001_single-oasst-oasst2-v2.0 | llm-jp/llm-jp-13b-instruct-full-ac_001-dolly-ichikara_004_001_single-oasst-oasst2-v2.0 | 4k | NO - rule 7 | non-English/language-specific checkpoint | D: ND; PT: yes |
| 13.68171008 | llm-jp-13b-instruct-full-ac_001_16x-dolly-ichikara_004_001_single-oasst-oasst2-v2.0 | llm-jp/llm-jp-13b-instruct-full-ac_001_16x-dolly-ichikara_004_001_single-oasst-oasst2-v2.0 | 4k | NO - rule 7 | non-English/language-specific checkpoint | D: ND; PT: yes |
| 13.68171008 | llm-jp-13b-instruct-full-dolly-ichikara_004_001_single-oasst-oasst2-v2.0 | llm-jp/llm-jp-13b-instruct-full-dolly-ichikara_004_001_single-oasst-oasst2-v2.0 | 4k | NO - rule 7 | non-English/language-specific checkpoint | D: ND; PT: yes |
| 13.70792448 | llm-jp-3-13b-instruct | llm-jp/llm-jp-3-13b-instruct | 4k | NO - rule 7 | non-English/language-specific checkpoint | D: ND; PT: yes |
| 13.70792448 | llm-jp-3-13b-instruct2 | llm-jp/llm-jp-3-13b-instruct2 | 4k | NO - rule 7 | non-English/language-specific checkpoint | D: ND; PT: yes |
| 13.70792448 | llm-jp-3-13b-instruct3 | llm-jp/llm-jp-3-13b-instruct3 | 4k | NO - rule 7 | non-English/language-specific checkpoint | D: ND; PT: yes |
| 13.70792448 | llm-jp-3.1-13b-instruct4 | llm-jp/llm-jp-3.1-13b-instruct4 | 4k | NO - rule 7 | non-English/language-specific checkpoint | D: ND; PT: yes |
| 13.7161984 | OLMo-2-1124-13B-DPO | allenai/OLMo-2-1124-13B-DPO | 4k | NO - ceiling | eligible alternate; above current 256-row cutoff 8.888227328B; displaced by the Meta roster audit; canonical HF API/config/template/paper/Q4 geometry and 16 GiB memory audited (9.52 GiB); exam2 run not dispatched | D: ND; PT: yes |
| 13.7161984 | OLMo-2-1124-13B-Instruct | allenai/OLMo-2-1124-13B-Instruct | 4k | NO - ceiling | eligible alternate; above current 256-row cutoff 8.888227328B; canonical HF API/config/template/paper/Q4 geometry and 16 GiB memory audited (9.52 GiB); exam2 run not dispatched | D: ND; PT: yes |
| 13.7161984 | OLMo-2-1124-13B-Instruct-preview | allenai/OLMo-2-1124-13B-Instruct-preview | 4k | NO - ceiling | eligible alternate; above current 256-row cutoff 8.888227328B; canonical HF API/config/template/paper/Q4 geometry and 16 GiB memory audited (9.52 GiB); exam2 run not dispatched | D: ND; PT: yes |
| 13.7161984 | OLMo-2-1124-13B-Instruct-RLVR1 | allenai/OLMo-2-1124-13B-Instruct-RLVR1 | 4k | NO - rule 2 | reasoning off switch | D: ND; PT: yes |
| 13.7161984 | OLMo-2-1124-13B-Instruct-RLVR2 | allenai/OLMo-2-1124-13B-Instruct-RLVR2 | 4k | NO - rule 2 | rule 2: GSM/RLVR reasoning variant without a documented off switch | D: ND; PT: yes |
| 13.94503168 | Ministral-3-14B-Instruct-2512-BF16 | mistralai/Ministral-3-14B-Instruct-2512-BF16 | — | NO - rule 5 | converter | D: ND; PT: yes |
| 13.96023808 | Phi-3-medium-128k-instruct | microsoft/Phi-3-medium-128k-instruct | 128k | NO - ceiling | eligible alternate; above current 256-row cutoff 8.888227328B; canonical HF API/config/template/paper/Q4 geometry and 16 GiB memory audited (15.81 GiB); exam2 run not dispatched | D: ND; PT: yes |
| 13.96023808 | Phi-3-medium-4k-instruct | microsoft/Phi-3-medium-4k-instruct | 4k | NO - ceiling | eligible alternate; above current 256-row cutoff 8.888227328B; canonical HF API/config/template/paper/Q4 geometry and 16 GiB memory audited (9.00 GiB); exam2 run not dispatched | D: ND; PT: yes |
| 14.16729088 | Qwen-14B-Chat | Qwen/Qwen-14B-Chat | 8k | NO - rule 1 | no chat template | D: ND; PT: yes |
| 14.16729088 | Qwen1.5-14B | Qwen/Qwen1.5-14B | 32k | NO - rule 1 | base family | D: ND; PT: no (base) |
| 14.16729088 | Qwen1.5-14B-Chat | Qwen/Qwen1.5-14B-Chat | 32k | NO - ceiling | eligible alternate; above current 256-row cutoff 8.888227328B; canonical HF API/config/template/paper/Q4 geometry and 16 GiB memory audited (15.92 GiB); exam2 run not dispatched | D: ND; PT: yes |
| 14.16729088 | nekomata-14b-instruction | rinna/nekomata-14b-instruction | 8k | NO - rule 1 | no chat template | D: ND; PT: yes |
| 14.315784192 | Qwen1.5-MoE-A2.7B | Qwen/Qwen1.5-MoE-A2.7B | 8k | NO - rule 1 | base family | D: ND; PT: no (base) |
| 14.315784192 | Qwen1.5-MoE-A2.7B-Chat | Qwen/Qwen1.5-MoE-A2.7B-Chat | 32k | NO - ceiling | eligible alternate; above current 256-row cutoff 8.888227328B; canonical HF API/config/template/paper/Q4 geometry and 16 GiB memory audited (10.66 GiB); exam2 run not dispatched | D: ND; PT: yes |
| 13.94503168 | Ministral-3-14B-Instruct-2512 | mistralai/Ministral-3-14B-Instruct-2512 | — | NO - rule 5 | converter | D: ND; PT: yes |
| — | Phi-4-reasoning-plus-w4a16-llmcompressor | amd/Phi-4-reasoning-plus-w4a16-llmcompressor | 32k | NO - rule 3 | rule 3: third-party AMD llmcompressor w4a16 repack of microsoft/Phi-4-reasoning-plus; packed I32/BF16 metadata gives no logical parameter count | D: ND; PT: yes |
| — | Phi-4-reasoning-plus-w8a8-llmcompressor | amd/Phi-4-reasoning-plus-w8a8-llmcompressor | 32k | NO - rule 3 | rule 3: third-party AMD llmcompressor w8a8 repack of microsoft/Phi-4-reasoning-plus; packed I8/BF16 metadata gives no logical parameter count | D: ND; PT: yes |
| 14.6595072 | phi-4 | microsoft/phi-4 | 16k | NO - ceiling | eligible alternate; above current 256-row cutoff 8.888227328B; canonical HF API/config/template/paper/Q4 geometry and 16 GiB memory audited (10.04 GiB); exam2 run not dispatched | D: ND; PT: yes |
| 14.6595072 | Phi-4-reasoning | microsoft/Phi-4-reasoning | 32k | NO - rule 2 | reasoning off switch | D: ND; PT: yes |
| 14.6595072 | Phi-4-reasoning-plus | microsoft/Phi-4-reasoning-plus | 32k | NO - rule 2 | reasoning off switch | D: ND; PT: yes |
| — | Phi-4-reasoning-plus-da8w8-torchao-v0.17.0 | amd/Phi-4-reasoning-plus-da8w8-torchao-v0.17.0 | 32k | NO - rule 3 | rule 3: third-party AMD torchao da8w8 repack of microsoft/Phi-4-reasoning-plus; packed I8/BF16 metadata gives no logical parameter count | D: ND; PT: yes |
| — | Phi-4-reasoning-plus-w4a16-tao-symchannel-torchao-v0.17.0 | amd/Phi-4-reasoning-plus-w4a16-tao-symchannel-torchao-v0.17.0 | 32k | NO - rule 3 | rule 3: third-party AMD torchao w4a16 symchannel repack of microsoft/Phi-4-reasoning-plus; packed I8/BF16 metadata gives no logical parameter count | D: ND; PT: yes |
| 14.7683072 | JanusCoder-14B | internlm/JanusCoder-14B | 32k | NO - ceiling | eligible alternate; above current 256-row cutoff 8.888227328B; canonical HF API/config/template/paper/Q4 geometry and 16 GiB memory audited (10.63 GiB); exam2 run not dispatched | D: ND; PT: yes |
| 14.7683072 | FrogMini-14B-2510 | microsoft/FrogMini-14B-2510 | 40k | NO - rule 8 | agent or specialist | D: ND; PT: yes |
| 14.7683072 | MagenticBrain | microsoft/MagenticBrain | 40k | NO - rule 8 | agent or specialist | D: ND; PT: yes |
| 14.7683072 | Hermes-4-14B | NousResearch/Hermes-4-14B | 40k | NO - ceiling | eligible alternate; above current 256-row cutoff 8.888227328B; canonical HF API/config/template/paper/Q4 geometry and 16 GiB memory audited (10.98 GiB); thinking=False toggle documented; exam2 run not dispatched | D: ND; PT: yes |
| 14.7683072 | NousCoder-14B | NousResearch/NousCoder-14B | 80k | NO - rule 8 | rule 8: official card defines a competitive-programming RL checkpoint, not broad code-chat/instruct; Qwen3 lineage report does not cure narrow purpose | D: ND; PT: yes |
| 14.7683072 | Nemotron-Cascade-14B-Thinking | nvidia/Nemotron-Cascade-14B-Thinking | 32k | NO - rule 8 | agent or specialist | D: ND; PT: yes |
| 14.7683072 | Nemotron-Terminal-14B | nvidia/Nemotron-Terminal-14B | 40k | NO - rule 8 | agent or specialist | D: ND; PT: yes |
| 14.7683072 | Qwen3-14B | Qwen/Qwen3-14B | 40k | NO - ceiling | eligible alternate; above current 256-row cutoff 8.888227328B; canonical HF API/config/template/paper/Q4 geometry and 16 GiB memory audited (10.98 GiB); exam2 run not dispatched | D: yes (post) — Qwen3-32B (32B) or Qwen3-235B-A22B (235B total/22B active); PT: yes (multi-stage) |
| 14.7683072 | WebWorld-14B | Qwen/WebWorld-14B | 40k | NO - rule 8 | agent or specialist | D: ND; PT: yes |
| 14.7683072 | ContextPilot-14B | tencent/ContextPilot-14B | 40k | NO - rule 8 | agent or specialist | D: ND; PT: yes |
| 14.770033664 | DeepSeek-R1-Distill-Qwen-14B-Japanese | cyberagent/DeepSeek-R1-Distill-Qwen-14B-Japanese | 128k | NO - rule 7 | non-English/language-specific checkpoint | D: ND; PT: yes |
| 14.770033664 | DeepSeek-R1-Distill-Qwen-14B | deepseek-ai/DeepSeek-R1-Distill-Qwen-14B | 128k | NO - rule 2 | reasoning off switch | D: ND; PT: yes |
| 14.770033664 | NextCoder-14B | microsoft/NextCoder-14B | 32k | NO - rule 8 | rule 8: official card and ICML 2025 paper define a code-editing-specialized checkpoint, not broad code-chat/instruct | D: ND; PT: yes |
| 14.770033664 | AceReason-Nemotron-14B | nvidia/AceReason-Nemotron-14B | 128k | NO - rule 2 | reasoning off switch | D: ND; PT: yes |
| 14.770033664 | OpenCodeReasoning-Nemotron-1.1-14B | nvidia/OpenCodeReasoning-Nemotron-1.1-14B | 64k | NO - rule 2 | reasoning off switch | D: ND; PT: yes |
| 14.770033664 | OpenCodeReasoning-Nemotron-14B | nvidia/OpenCodeReasoning-Nemotron-14B | 32k | NO - rule 2 | reasoning off switch | D: ND; PT: yes |
| 14.770033664 | OpenMath-Nemotron-14B | nvidia/OpenMath-Nemotron-14B | 128k | NO - rule 8 | math specialist | D: ND; PT: yes |
| 14.770033664 | OpenMath-Nemotron-14B-Kaggle | nvidia/OpenMath-Nemotron-14B-Kaggle | 128k | NO - rule 8 | math specialist | D: ND; PT: yes |
| 14.770033664 | OpenReasoning-Nemotron-14B | nvidia/OpenReasoning-Nemotron-14B | 128k | NO - rule 2 | reasoning off switch | D: ND; PT: yes |
| 14.770033664 | Qwen2.5-14B | Qwen/Qwen2.5-14B | 128k | NO - rule 1 | base family | D: ND; PT: no (base) |
| 14.770033664 | Qwen2.5-14B-Instruct | Qwen/Qwen2.5-14B-Instruct | 32k | NO - ceiling | eligible alternate; above current 256-row cutoff 8.888227328B; canonical HF API/config/template/paper/Q4 geometry and 16 GiB memory audited (10.91 GiB); exam2 run not dispatched | D: ND; PT: yes |
| 14.770033664 | Qwen2.5-14B-Instruct-1M | Qwen/Qwen2.5-14B-Instruct-1M | 1010k | NO - ceiling | eligible alternate; all other audited rules passed; above current 256-row cutoff 8.888227328B; config/chat template/Qwen2.5-1M report/pinned Qwen2 converter and Q4 geometry audited; exam2 run not dispatched | D: ND; PT: yes |
| 14.770033664 | Qwen2.5-Coder-14B | Qwen/Qwen2.5-Coder-14B | 32k | NO - rule 1 | base family | D: ND; PT: no (base) |
| 14.770033664 | Qwen2.5-Coder-14B-Instruct | Qwen/Qwen2.5-Coder-14B-Instruct | 32k | NO - ceiling | eligible alternate; above current 256-row cutoff 8.888227328B; canonical HF API/config/template/paper/Q4 geometry and 16 GiB memory audited (10.91 GiB); exam2 run not dispatched | D: ND; PT: yes |
| 14.770033664 | E1-AceReason-14B | Salesforce/E1-AceReason-14B | 128k | NO - rule 2 | reasoning off switch | D: ND; PT: yes |
| 14.770033664 | E1-Code-14B | Salesforce/E1-Code-14B | 128k | NO - rule 2 | reasoning off switch | D: ND; PT: yes |
| — | Phi-4-reasoning-plus-w4a16-tao-symgroup-torchao-v0.17.0 | amd/Phi-4-reasoning-plus-w4a16-tao-symgroup-torchao-v0.17.0 | 32k | NO - rule 3 | rule 3: third-party AMD torchao w4a16 symgroup repack of microsoft/Phi-4-reasoning-plus; packed I8/BF16 metadata gives no logical parameter count | D: ND; PT: yes |
| 15.00255232 | MiniCPM5-15B-A2.5B-Midtrain | openbmb/MiniCPM5-15B-A2.5B-Midtrain | — | NO - rule 5 | converter; MiniCPM5MoEForCausalLM | D: ND; PT: yes |
| 15.00255232 | MiniCPM5-15B-A2.5B-SFT | openbmb/MiniCPM5-15B-A2.5B-SFT | — | NO - rule 5 | converter; MiniCPM5MoEForCausalLM | D: ND; PT: yes |
| 15.00255664 | MiniCPM5-15B-A2.5B | openbmb/MiniCPM5-15B-A2.5B | — | NO - rule 5 | converter; MiniCPM5MoEForCausalLM | D: ND; PT: yes |
| 15.058031536 | Instella-MoE-16B-A3B-SFT-w4a16-llmcompressor | amd/Instella-MoE-16B-A3B-SFT-w4a16-llmcompressor | — | NO - rule 5 | converter; InstellaMoEForCausalLM | D: ND; PT: yes |
| 15.51748096 | starchat-alpha | HuggingFaceH4/starchat-alpha | — | NO - rule 6 | geometry missing | D: ND; PT: yes |
| 15.51748096 | starchat-beta | HuggingFaceH4/starchat-beta | — | NO - rule 6 | geometry missing | D: ND; PT: yes |
| 15.696279552 | kanana-1.5-15.7b-a3b-instruct | kakaocorp/kanana-1.5-15.7b-a3b-instruct | 32k | NO - ceiling | eligible alternate; above current 256-row cutoff 8.888227328B; canonical HF API/config/template/paper/Q4 geometry and 16 GiB memory audited (10.86 GiB); exam2 run not dispatched | D: yes (post) — teacher name/size not disclosed (on-policy distillation); PT: yes (SFT+RL) |
| — | DeepSeek-Coder-V2-Lite-Instruct-w4a16-llmcompressor | amd/DeepSeek-Coder-V2-Lite-Instruct-w4a16-llmcompressor | 160k | NO - rule 3 | rule 3: third-party AMD llmcompressor repack of deepseek-ai/DeepSeek-Coder-V2-Lite-Instruct; packed integer/BF16 metadata gives no logical parameter count or valid prior memory estimate | D: ND; PT: yes |
| — | DeepSeek-Coder-V2-Lite-Instruct-w8a8-llmcompressor | amd/DeepSeek-Coder-V2-Lite-Instruct-w8a8-llmcompressor | 160k | NO - rule 3 | rule 3: third-party AMD llmcompressor repack of deepseek-ai/DeepSeek-Coder-V2-Lite-Instruct; packed integer/BF16 metadata gives no logical parameter count or valid prior memory estimate | D: ND; PT: yes |
| 15.706484224 | DeepSeek-Coder-V2-Lite-Instruct | deepseek-ai/DeepSeek-Coder-V2-Lite-Instruct | 160k | NO - ceiling | eligible alternate (broad code-chat under the existing coder precedent); above current 256-row cutoff 8.888227328B; config/chat template/paper/pinned DeepseekV2 converter and Q4 geometry audited; exam2 run not dispatched | D: ND; PT: yes |
| 15.706484224 | DeepSeek-V2-Lite | deepseek-ai/DeepSeek-V2-Lite | 160k | NO - rule 1 | rule 1: base checkpoint trained from scratch without SFT | D: ND; PT: no (base) |
| 15.706484224 | DeepSeek-V2-Lite-Chat | deepseek-ai/DeepSeek-V2-Lite-Chat | 160k | NO - ceiling | eligible alternate; all other audited rules passed; above current 256-row cutoff 8.888227328B; general chat evidence, config/chat template/paper/pinned DeepseekV2 converter and Q4 geometry audited; exam2 run not dispatched | D: ND; PT: yes |
| 15.706484224 | ESFT-vanilla-lite | deepseek-ai/ESFT-vanilla-lite | 4k | NO - rule 1 | rule 1: vanilla research baseline; conversational/instruct status not documented | D: ND; PT: no (base) |
| 15.862789248 | Instella-MoE-16B-A3B-DPO | amd/Instella-MoE-16B-A3B-DPO | — | NO - rule 5 | converter; InstellaMoEForCausalLM | D: ND; PT: yes |
| 15.862789248 | Instella-MoE-16B-A3B-Midtrain | amd/Instella-MoE-16B-A3B-Midtrain | — | NO - rule 5 | converter; InstellaMoEForCausalLM | D: ND; PT: yes |
| 15.862789248 | Instella-MoE-16B-A3B-SFT | amd/Instella-MoE-16B-A3B-SFT | — | NO - rule 5 | converter; InstellaMoEForCausalLM | D: ND; PT: yes |
| 15.862789248 | Instella-MoE-16B-A3B-SFT-w8a8-llmcompressor | amd/Instella-MoE-16B-A3B-SFT-w8a8-llmcompressor | — | NO - rule 5 | converter; InstellaMoEForCausalLM | D: ND; PT: yes |
| 15.862789248 | Instella-MoE-16B-A3B-Think | amd/Instella-MoE-16B-A3B-Think | — | NO - rule 5 | converter; InstellaMoEForCausalLM | D: ND; PT: yes |
| 15.957889024 | starcoder2-15b-instruct-v0.1 | bigcode/starcoder2-15b-instruct-v0.1 | 16k | NO - ceiling | eligible alternate; above current 256-row cutoff 8.888227328B; canonical HF API/config/template/paper/Q4 geometry and memory audited (10.23 GiB); paper https://arxiv.org/abs/2402.19173 | D: no larger (post) — self-alignment, no larger teacher; PT: yes (SFT) |
| 15.9579136 | starchat2-15b-sft-v0.1 | HuggingFaceH4/starchat2-15b-sft-v0.1 | 16k | NO - ceiling | eligible alternate; above current 256-row cutoff 8.888227328B; canonical HF API/config/template/paper/Q4 geometry and memory audited (10.23 GiB); paper https://arxiv.org/abs/2402.19173 | D: ND; PT: yes |
| 15.9579136 | starchat2-15b-v0.1 | HuggingFaceH4/starchat2-15b-v0.1 | 16k | NO - ceiling | eligible alternate; above current 256-row cutoff 8.888227328B; canonical HF API/config/template/paper/Q4 geometry and memory audited (10.23 GiB); paper https://arxiv.org/abs/2402.19173 | D: ND; PT: yes |
| 15.960111936 | Moonlight-16B-A3B | moonshotai/Moonlight-16B-A3B | 8k | NO - rule 1 | base checkpoint | D: ND; PT: no (base) |
| 15.960111936 | Moonlight-16B-A3B-Instruct | moonshotai/Moonlight-16B-A3B-Instruct | 8k | NO - ceiling | eligible alternate; above current 256-row cutoff 8.888227328B; canonical HF API/config/template/paper/Q4 geometry and memory audited (10.35 GiB); paper https://arxiv.org/abs/2502.16982 | D: ND; PT: yes |
| 16.030316544 | Qwen3-30B-A3B-Instruct-2507-reap-50-llmcompressor | amd/Qwen3-30B-A3B-Instruct-2507-reap-50-llmcompressor | 256k | NO - rule 3 | rule 3: third-party AMD REAP-pruned repack of Qwen/Qwen3-30B-A3B-Instruct-2507; BF16 count retained | D: ND; PT: yes |
| 16.375728128 | deepseek-moe-16b-chat | deepseek-ai/deepseek-moe-16b-chat | 4k | NO - ceiling | eligible alternate; above current 256-row cutoff 8.888227328B; canonical HF API/config/template/paper/Q4 geometry and memory audited (10.35 GiB); paper https://arxiv.org/abs/2401.06066 | D: ND; PT: yes |
| 16.65515008 | AquilaDense-16B | BAAI/AquilaDense-16B | — | NO - rule 5 | converter; AquilaDenseForCausalLM | D: ND; PT: yes |
| 17.639687424 | cogvlm-chat-hf | zai-org/cogvlm-chat-hf | 2k | NO - rule 10 | multimodal checkpoint; text-only benchmark | D: ND; PT: yes |
| 17.728914304 | Laguna-XS-2.1-reap-50-llmcompressor | amd/Laguna-XS-2.1-reap-50-llmcompressor | 256k | NO - rule 3 | rule 3: third-party AMD REAP-pruned repack of poolside/Laguna-XS-2.1; BF16 parameter count retained | D: ND; PT: yes |
| 18.291854528 | cogagent-chat-hf | zai-org/cogagent-chat-hf | — | NO - rule 5 | converter; CogAgentForCausalLM | D: ND; PT: yes |
| 19.503107328 | cogvlm2-llama3-chat-19B | zai-org/cogvlm2-llama3-chat-19B | 8k | NO - rule 10 | multimodal checkpoint; text-only benchmark | D: ND; PT: yes |
| 19.503107328 | cogvlm2-llama3-chinese-chat-19B | zai-org/cogvlm2-llama3-chinese-chat-19B | 8k | NO - rule 10 | multimodal checkpoint; text-only benchmark | D: ND; PT: yes |
| 19.861149696 | internlm2-chat-20b-sft | internlm/internlm2-chat-20b-sft | 32k | NO - ceiling | eligible alternate; above current 256-row cutoff 8.888227328B; canonical HF API/config/template/paper/Q4 geometry and memory audited (13.71 GiB); paper https://arxiv.org/abs/2403.17297 | D: ND; PT: yes |
| 19.861149696 | internlm2-math-20b | internlm/internlm2-math-20b | 8k | NO - rule 8 | math specialist | D: ND; PT: yes |
| 19.861149696 | internlm2-math-plus-20b | internlm/internlm2-math-plus-20b | 8k | NO - rule 8 | math specialist | D: ND; PT: yes |
| 19.861149696 | internlm2_5-20b | internlm/internlm2_5-20b | 256k | NO - rule 1 | rule 1: base checkpoint, not the instruct/chat variant | D: ND; PT: no (base) |
| 19.861149696 | internlm2_5-20b-chat | internlm/internlm2_5-20b-chat | 32k | NO - ceiling | eligible alternate; above current 256-row cutoff 8.888227328B; canonical HF API/config/template/paper/Q4 geometry and memory audited (13.71 GiB); paper https://arxiv.org/abs/2403.17297 | D: ND; PT: yes |
| 20.0 | internlm-chat-20b | internlm/internlm-chat-20b | 4k | NO - rule 5 | InternLMForCausalLM is not registered in b13865 conversion/internlm.py (InternLM2/3 only); nominal historical count retained and the old ceiling label removed | D: ND; PT: yes |
| 19.861149696 | internlm2-chat-20b | internlm/internlm2-chat-20b | 32k | NO - ceiling | eligible alternate; above current 256-row cutoff 8.888227328B; canonical HF API/config/template/paper/Q4 geometry and memory audited (13.71 GiB); paper https://arxiv.org/abs/2403.17297 | D: ND; PT: yes |
| 24.01136128 | Mistral-Small-3.2-24B-Instruct-2506 | mistralai/Mistral-Small-3.2-24B-Instruct-2506 | 128k | NO - rule 10 | Mistral3ForConditionalGeneration with documented vision input (rule 10); previous ceiling-lowered note removed | D: ND; PT: yes |
| 27.43240664 | gemma-3-27b-it | google/gemma-3-27b-it | 128k | NO - rule 10 | Gemma3ForConditionalGeneration image-text-to-text checkpoint (rule 10); previous ceiling label removed | D: yes (pre+post) — large IT teacher (name/size not disclosed); PT: yes (IT+RL) |
| 32.762123264 | FrogBoss-32B-2510 | microsoft/FrogBoss-32B-2510 | 40k | NO - rule 8 | agent or specialist | D: ND; PT: yes |
| 32.762123264 | WebWorld-32B | Qwen/WebWorld-32B | 40k | NO - rule 8 | agent or specialist | D: ND; PT: yes |
| 40.0 | LFM-40B (LFM gen-1) | LiquidAI/LFM-40B | — | NO - rule 3 | official repo absent from HF, so first-party weights are unavailable under rule 3; ceiling is not the primary reason | D: ND; PT: ND |
| 40.0 | falcon-40b-instruct | tiiuae/falcon-40b-instruct | 2k | NO - ceiling | Falcon gen-1; above current 256-row cutoff 8.888227328B | D: ND; PT: yes |
| 70.0 | Llama-2-70B-Chat | meta-llama/Llama-2-70B-Chat | 4k | NO - rule 5 | legacy original .pth release (consolidated*.pth + params.json), with no HF config.json or safetensors.parameters; the pinned HF converter cannot consume this format (nominal historical count retained) | D: ND; PT: yes |
| 72.0 | Qwen-72B-Chat | Qwen/Qwen-72B-Chat | 32k | NO - ceiling | Qwen gen-1; above current 256-row cutoff 8.888227328B | D: ND; PT: yes |
| 180.0 | falcon-180B-chat | tiiuae/falcon-180B-chat | 4k | NO - ceiling | Falcon gen-1; above current 256-row cutoff 8.888227328B | D: ND; PT: yes |
| — | AI21-Jamba-Large-1.5 | ai21labs/AI21-Jamba-Large-1.5 | — | NO - ceiling | above current 256-row cutoff 8.888227328B; previous ceiling/variant catch-all removed; HF API count 398.555145696B (BF16) | D: ND; PT: ND |
| — | AI21-Jamba-Large-1.6 | ai21labs/AI21-Jamba-Large-1.6 | — | NO - ceiling | above current 256-row cutoff 8.888227328B; previous ceiling/variant catch-all removed; HF API count 398.555145696B (BF16) | D: ND; PT: ND |
| — | AI21-Jamba-Large-1.7 | ai21labs/AI21-Jamba-Large-1.7 | — | NO - ceiling | above current 256-row cutoff 8.888227328B; previous ceiling/variant catch-all removed; HF API count 398.555145696B (BF16) | D: ND; PT: ND |
| — | AI21-Jamba-Large-1.7-FP8 | ai21labs/AI21-Jamba-Large-1.7-FP8 | — | NO - ceiling | above current 256-row cutoff 8.888227328B; previous ceiling/variant catch-all removed; BF16+F8_E4M3 parameters are counted, and FP8 itself is not the rejection reason; HF API count 398.555145696B (BF16+F8_E4M3) | D: ND; PT: ND |
| — | AI21-Jamba-Mini-1.5 | ai21labs/AI21-Jamba-Mini-1.5 | — | NO - ceiling | above current 256-row cutoff 8.888227328B; previous ceiling/variant catch-all removed; HF API count 51.570323328B (BF16) | D: ND; PT: ND |
| — | AI21-Jamba-Mini-1.6 | ai21labs/AI21-Jamba-Mini-1.6 | — | NO - ceiling | above current 256-row cutoff 8.888227328B; previous ceiling/variant catch-all removed; HF API count 51.570323328B (BF16) | D: ND; PT: ND |
| — | AI21-Jamba-Mini-1.7 | ai21labs/AI21-Jamba-Mini-1.7 | — | NO - ceiling | above current 256-row cutoff 8.888227328B; previous ceiling/variant catch-all removed; HF API count 51.570323328B (BF16) | D: ND; PT: ND |
| — | AI21-Jamba-Mini-1.7-FP8 | ai21labs/AI21-Jamba-Mini-1.7-FP8 | — | NO - ceiling | above current 256-row cutoff 8.888227328B; previous ceiling/variant catch-all removed; BF16+F8_E4M3 parameters are counted, and FP8 itself is not the rejection reason; HF API count 51.570323328B (BF16+F8_E4M3) | D: ND; PT: ND |
| — | AI21-Jamba-Reasoning-3B-GGUF | ai21labs/AI21-Jamba-Reasoning-3B-GGUF | — | NO - rule 2 | reasoning checkpoint with no documented off switch; the GGUF repo also ships only F16/Q4_K_M files, not the required locally converted Q4_0 cell | D: ND; PT: yes (SFT+DPO+RL) |
| — | AI21-Jamba2-Mini | ai21labs/AI21-Jamba2-Mini | — | NO - ceiling | above current 256-row cutoff 8.888227328B; previous ceiling/variant catch-all removed; HF API count 51.570323328B (BF16) | D: ND; PT: ND |
| — | AI21-Jamba2-Mini-FP8 | ai21labs/AI21-Jamba2-Mini-FP8 | — | NO - ceiling | above current 256-row cutoff 8.888227328B; previous ceiling/variant catch-all removed; BF16+F8_E4M3 parameters are counted, and FP8 itself is not the rejection reason; HF API count 51.570323328B (BF16+F8_E4M3) | D: ND; PT: ND |
| — | Jamba-v0.1 | ai21labs/Jamba-v0.1 | — | NO - ceiling | Jamba gen-1; above current 256-row cutoff 8.888227328B; previous ceiling/variant catch-all removed; HF API count 51.570323328B (BF16+F32) | D: ND; PT: ND |
| — | DeepSeek-R1-Distill-* | deepseek-ai | — | NO - rule 2 | pure reasoning, no off switch | D: yes (post) — DeepSeek-R1 (671B total/37B active); PT: yes (reasoning) |
| 9.241705984 | gemma-2-9b-it | google/gemma-2-9b-it | 8k | NO - ceiling | eligible alternate; above current 256-row cutoff 8.888227328B; displaced by the memory-rule correction; config/template/paper/Q4 geometry and informational memory estimate (6.92 GiB); pinned Gemma2 converter/runtime supported; exam2 run not dispatched | D: yes (pre+post) — Gemma 2 27B (nominal 27B); PT: yes (SFT+distillation) |
| — | gemma-3-12b-it | google/gemma-3-12b-it | 128k | NO - rule 10 | Gemma3ForConditionalGeneration image-text-to-text checkpoint (rule 10); previous ceiling label removed; HF API count 12.18732504B (BF16) | D: yes (pre+post) — large IT teacher (name/size not disclosed); PT: yes (IT+RL) |
| — | internlm2-math/math-plus, internlm2-*-reward, internlm2-step-prover, internlm-xcomposer* | internlm/ | — | NO - rule 8 | math/reward/prover/multimodal variants, not general conversational | D: ND; PT: mixed |
| — | LFM3-1.7B-DFlash2/DSpark | LiquidAI | — | NO - rule 11 | draft/speculative models, not standalone | D: ND; PT: ND |
| — | LFM3-VL-2B / LFM2.5-Audio-1.5B / LFM3-Omni-2B | LiquidAI | — | NO - rule 10 | multimodal/audio, not text conversational | D: ND; PT: mixed |
| — | LFM2.5-1.2B-JP-202606 | LiquidAI/LFM2.5-1.2B-JP-202606 | — | NO - rule 7 | JP-language-tuned, not general conversational | D: ND; PT: ND |
| — | LFM2.5-700M (checked: does not exist) | LiquidAI/LFM2.5-700M | — | NO - does not exist | repo absent on HF | D: ND; PT: N/A |
| — | phi-1_5 | microsoft/phi-1_5 | — | NO - rule 1 | base, 2048 window | D: ND; PT: no (base) |
| 8.91802624 | Ministral-3-8B-Instruct-2512 | mistralai/Ministral-3-8B-Instruct-2512 | — | NO - rule 5 | converter | D: ND; PT: yes |
| — | Qwen3.5-9B | Qwen/Qwen3.5-9B | 256k | NO - rule 10 | Qwen3_5ForConditionalGeneration vision-language checkpoint (rule 10); the old 4.66B ceiling was stale; HF API count 9.653104368B (BF16+F32) | D: ND; PT: yes |
| — | rwkv-4-169m-pile | RWKV/rwkv-4-169m-pile | — | NO - rule 5 | RWKV4/5 architecture is absent from the b13865 converter/runtime (which adds RWKV6/7); rule 5 still applies | D: ND; PT: ND |
| — | rwkv-4-1b5-pile | RWKV/rwkv-4-1b5-pile | — | NO - rule 5 | RWKV4/5 architecture is absent from the b13865 converter/runtime (which adds RWKV6/7); rule 5 still applies | D: ND; PT: ND |
| — | rwkv-4-3b-pile | RWKV/rwkv-4-3b-pile | — | NO - rule 5 | RWKV4/5 architecture is absent from the b13865 converter/runtime (which adds RWKV6/7); rule 5 still applies | D: ND; PT: ND |
| — | rwkv-4-430m-pile | RWKV/rwkv-4-430m-pile | — | NO - rule 5 | RWKV4/5 architecture is absent from the b13865 converter/runtime (which adds RWKV6/7); rule 5 still applies | D: ND; PT: ND |
| — | rwkv-4-world-169m | RWKV/rwkv-4-world-169m | — | NO - rule 5 | RWKV4/5 architecture is absent from the b13865 converter/runtime (which adds RWKV6/7); rule 5 still applies | D: ND; PT: ND |
| — | rwkv-4-world-1b5 | RWKV/rwkv-4-world-1b5 | — | NO - rule 5 | RWKV4/5 architecture is absent from the b13865 converter/runtime (which adds RWKV6/7); rule 5 still applies | D: ND; PT: ND |
| — | rwkv-4-world-3b | RWKV/rwkv-4-world-3b | — | NO - rule 5 | RWKV4/5 architecture is absent from the b13865 converter/runtime (which adds RWKV6/7); rule 5 still applies | D: ND; PT: ND |
| — | rwkv-4-world-430m | RWKV/rwkv-4-world-430m | — | NO - rule 5 | RWKV4/5 architecture is absent from the b13865 converter/runtime (which adds RWKV6/7); rule 5 still applies | D: ND; PT: ND |
| — | rwkv-5-world-1b5 | RWKV/rwkv-5-world-1b5 | — | NO - rule 5 | RWKV4/5 architecture is absent from the b13865 converter/runtime (which adds RWKV6/7); rule 5 still applies | D: ND; PT: ND |
| — | rwkv-5-world-3b | RWKV/rwkv-5-world-3b | — | NO - rule 5 | RWKV4/5 architecture is absent from the b13865 converter/runtime (which adds RWKV6/7); rule 5 still applies | D: ND; PT: ND |
| — | rwkv-6-world-1b6 | RWKV/rwkv-6-world-1b6 | — | NO - rule 1 | base/pretraining checkpoint with no conversational tag or chat template; b13865 RWKV6 support does not satisfy rule 1 | D: ND; PT: ND |
| — | rwkv-6-world-3b | RWKV/rwkv-6-world-3b | — | NO - rule 1 | base/pretraining checkpoint with no conversational tag or chat template; b13865 RWKV6 support does not satisfy rule 1 | D: ND; PT: ND |
| — | rwkv-6-world-7b | RWKV/rwkv-6-world-7b | — | NO - rule 1 | base/pretraining checkpoint with no conversational tag or chat template; b13865 RWKV6 support does not satisfy rule 1 | D: ND; PT: ND |
| — | rwkv-raven-1b5 | RWKV/rwkv-raven-1b5 | — | NO - rule 5 | RWKV4/5 architecture is absent from the b13865 converter/runtime (which adds RWKV6/7); rule 5 still applies | D: ND; PT: ND |
| — | rwkv-raven-3b | RWKV/rwkv-raven-3b | — | NO - rule 5 | RWKV4/5 architecture is absent from the b13865 converter/runtime (which adds RWKV6/7); rule 5 still applies | D: ND; PT: ND |
| — | RWKV7-1.5B-20260805 | RWKV/RWKV7-1.5B-20260805 | — | NO - rule 6 | b13865 registers this RWKV7 converter/runtime architecture, but recurrent state is hard-coded F32 in src/llama-model.cpp; architecture support does not provide the required q4_0/q4_0 cache cell | D: ND; PT: ND |
| — | RWKV7-13.3B-20260805 | RWKV/RWKV7-13.3B-20260805 | — | NO - rule 6 | b13865 registers this RWKV7 converter/runtime architecture, but recurrent state is hard-coded F32 in src/llama-model.cpp; architecture support does not provide the required q4_0/q4_0 cache cell | D: ND; PT: ND |
| — | RWKV7-2.9B-20260805 | RWKV/RWKV7-2.9B-20260805 | — | NO - rule 6 | b13865 registers this RWKV7 converter/runtime architecture, but recurrent state is hard-coded F32 in src/llama-model.cpp; architecture support does not provide the required q4_0/q4_0 cache cell | D: ND; PT: ND |
| — | RWKV7-7.2B-20260805 | RWKV/RWKV7-7.2B-20260805 | — | NO - rule 6 | b13865 registers this RWKV7 converter/runtime architecture, but recurrent state is hard-coded F32 in src/llama-model.cpp; architecture support does not provide the required q4_0/q4_0 cache cell | D: ND; PT: ND |
| — | RWKV7-G1j-1.5B-20260831 | RWKV/RWKV7-G1j-1.5B-20260831 | — | NO - rule 6 | b13865 registers this RWKV7 converter/runtime architecture, but recurrent state is hard-coded F32 in src/llama-model.cpp; architecture support does not provide the required q4_0/q4_0 cache cell | D: ND; PT: ND |
| — | RWKV7-G1j-13.3B-20260831 | RWKV/RWKV7-G1j-13.3B-20260831 | — | NO - rule 6 | b13865 registers this RWKV7 converter/runtime architecture, but recurrent state is hard-coded F32 in src/llama-model.cpp; architecture support does not provide the required q4_0/q4_0 cache cell | D: ND; PT: ND |
| — | RWKV7-G1j-2.9B-20260831 | RWKV/RWKV7-G1j-2.9B-20260831 | — | NO - rule 6 | b13865 registers this RWKV7 converter/runtime architecture, but recurrent state is hard-coded F32 in src/llama-model.cpp; architecture support does not provide the required q4_0/q4_0 cache cell | D: ND; PT: ND |
| — | RWKV7-G1j-7.2B-20260831 | RWKV/RWKV7-G1j-7.2B-20260831 | — | NO - rule 6 | b13865 registers this RWKV7 converter/runtime architecture, but recurrent state is hard-coded F32 in src/llama-model.cpp; architecture support does not provide the required q4_0/q4_0 cache cell | D: ND; PT: ND |
| — | RWKV7-G1k-1.5B-20260930 | RWKV/RWKV7-G1k-1.5B-20260930 | — | NO - rule 6 | b13865 registers this RWKV7 converter/runtime architecture, but recurrent state is hard-coded F32 in src/llama-model.cpp; architecture support does not provide the required q4_0/q4_0 cache cell | D: ND; PT: ND |
| — | RWKV7-G1k-13.3B-20260930 | RWKV/RWKV7-G1k-13.3B-20260930 | — | NO - rule 6 | b13865 registers this RWKV7 converter/runtime architecture, but recurrent state is hard-coded F32 in src/llama-model.cpp; architecture support does not provide the required q4_0/q4_0 cache cell | D: ND; PT: ND |
| — | RWKV7-G1k-2.9B-20260930 | RWKV/RWKV7-G1k-2.9B-20260930 | — | NO - rule 6 | b13865 registers this RWKV7 converter/runtime architecture, but recurrent state is hard-coded F32 in src/llama-model.cpp; architecture support does not provide the required q4_0/q4_0 cache cell | D: ND; PT: ND |
| — | RWKV7-G1k-7.2B-20260930 | RWKV/RWKV7-G1k-7.2B-20260930 | — | NO - rule 6 | b13865 registers this RWKV7 converter/runtime architecture, but recurrent state is hard-coded F32 in src/llama-model.cpp; architecture support does not provide the required q4_0/q4_0 cache cell | D: ND; PT: ND |
| — | RWKV7-G1l-1.5B-20261031 | RWKV/RWKV7-G1l-1.5B-20261031 | — | NO - rule 6 | b13865 registers this RWKV7 converter/runtime architecture, but recurrent state is hard-coded F32 in src/llama-model.cpp; architecture support does not provide the required q4_0/q4_0 cache cell | D: ND; PT: ND |
| — | RWKV7-G1l-13.3B-20261031 | RWKV/RWKV7-G1l-13.3B-20261031 | — | NO - rule 6 | b13865 registers this RWKV7 converter/runtime architecture, but recurrent state is hard-coded F32 in src/llama-model.cpp; architecture support does not provide the required q4_0/q4_0 cache cell | D: ND; PT: ND |
| — | RWKV7-G1l-2.9B-20261031 | RWKV/RWKV7-G1l-2.9B-20261031 | — | NO - rule 6 | b13865 registers this RWKV7 converter/runtime architecture, but recurrent state is hard-coded F32 in src/llama-model.cpp; architecture support does not provide the required q4_0/q4_0 cache cell | D: ND; PT: ND |
| — | RWKV7-G1l-7.2B-20261031 | RWKV/RWKV7-G1l-7.2B-20261031 | — | NO - rule 6 | b13865 registers this RWKV7 converter/runtime architecture, but recurrent state is hard-coded F32 in src/llama-model.cpp; architecture support does not provide the required q4_0/q4_0 cache cell | D: ND; PT: ND |
| — | RWKV7-G1m-1.5B-20261130 | RWKV/RWKV7-G1m-1.5B-20261130 | — | NO - rule 5 | HF architecture RwkvForCausalLM is not registered in b13865 conversion/rwkv.py (Rwkv6ForCausalLM and Rwkv7ForCausalLM/RWKV7ForCausalLM only); rule 5 still applies | D: ND; PT: ND |
| — | RWKV7-G1m-13.3B-20261130 | RWKV/RWKV7-G1m-13.3B-20261130 | — | NO - rule 5 | HF architecture RwkvForCausalLM is not registered in b13865 conversion/rwkv.py (Rwkv6ForCausalLM and Rwkv7ForCausalLM/RWKV7ForCausalLM only); rule 5 still applies | D: ND; PT: ND |
| — | RWKV7-G1m-2.9B-20261130 | RWKV/RWKV7-G1m-2.9B-20261130 | — | NO - rule 5 | HF architecture RwkvForCausalLM is not registered in b13865 conversion/rwkv.py (Rwkv6ForCausalLM and Rwkv7ForCausalLM/RWKV7ForCausalLM only); rule 5 still applies | D: ND; PT: ND |
| — | RWKV7-G1m-7.2B-20261130 | RWKV/RWKV7-G1m-7.2B-20261130 | — | NO - rule 5 | HF architecture RwkvForCausalLM is not registered in b13865 conversion/rwkv.py (Rwkv6ForCausalLM and Rwkv7ForCausalLM/RWKV7ForCausalLM only); rule 5 still applies | D: ND; PT: ND |
| — | RWKV7-G1n-1.5B-20261212 | RWKV/RWKV7-G1n-1.5B-20261212 | — | NO - rule 5 | HF architecture RwkvForCausalLM is not registered in b13865 conversion/rwkv.py (Rwkv6ForCausalLM and Rwkv7ForCausalLM/RWKV7ForCausalLM only); rule 5 still applies | D: ND; PT: ND |
| — | RWKV7-G1n-13.3B-20261212 | RWKV/RWKV7-G1n-13.3B-20261212 | — | NO - rule 5 | HF architecture RwkvForCausalLM is not registered in b13865 conversion/rwkv.py (Rwkv6ForCausalLM and Rwkv7ForCausalLM/RWKV7ForCausalLM only); rule 5 still applies | D: ND; PT: ND |
| — | RWKV7-G1n-2.9B-20261212 | RWKV/RWKV7-G1n-2.9B-20261212 | — | NO - rule 5 | HF architecture RwkvForCausalLM is not registered in b13865 conversion/rwkv.py (Rwkv6ForCausalLM and Rwkv7ForCausalLM/RWKV7ForCausalLM only); rule 5 still applies | D: ND; PT: ND |
| — | RWKV7-G1n-7.2B-20261212 | RWKV/RWKV7-G1n-7.2B-20261212 | — | NO - rule 5 | HF architecture RwkvForCausalLM is not registered in b13865 conversion/rwkv.py (Rwkv6ForCausalLM and Rwkv7ForCausalLM/RWKV7ForCausalLM only); rule 5 still applies | D: ND; PT: ND |
| — | RWKV7-Goose-Pile-1.47B-HF | RWKV/RWKV7-Goose-Pile-1.47B-HF | — | NO - rule 1 | base/pretraining checkpoint with no conversational tag or chat template; b13865 RWKV7 support does not satisfy rule 1 | D: ND; PT: ND |
| — | RWKV7-Goose-Pile-168M-HF | RWKV/RWKV7-Goose-Pile-168M-HF | — | NO - rule 1 | base/pretraining checkpoint with no conversational tag or chat template; b13865 RWKV7 support does not satisfy rule 1 | D: ND; PT: ND |
| — | RWKV7-Goose-Pile-421M-HF | RWKV/RWKV7-Goose-Pile-421M-HF | — | NO - rule 1 | base/pretraining checkpoint with no conversational tag or chat template; b13865 RWKV7 support does not satisfy rule 1 | D: ND; PT: ND |
| — | RWKV7-Goose-World2.8-0.1B-HF | RWKV/RWKV7-Goose-World2.8-0.1B-HF | — | NO - rule 6 | b13865 registers this RWKV7 converter/runtime architecture, but recurrent state is hard-coded F32 in src/llama-model.cpp; architecture support does not provide the required q4_0/q4_0 cache cell | D: ND; PT: ND |
| — | RWKV7-Goose-World2.9-0.4B-HF | RWKV/RWKV7-Goose-World2.9-0.4B-HF | — | NO - rule 6 | b13865 registers this RWKV7 converter/runtime architecture, but recurrent state is hard-coded F32 in src/llama-model.cpp; architecture support does not provide the required q4_0/q4_0 cache cell | D: ND; PT: ND |
| — | v6-Finch-1B6-HF | RWKV/v6-Finch-1B6-HF | — | NO - rule 1 | base/pretraining checkpoint with no conversational tag or chat template; b13865 RWKV6 support does not satisfy rule 1 | D: ND; PT: ND |
| — | v6-Finch-3B-HF | RWKV/v6-Finch-3B-HF | — | NO - rule 1 | base/pretraining checkpoint with no conversational tag or chat template; b13865 RWKV6 support does not satisfy rule 1 | D: ND; PT: ND |
| — | v6-Finch-7B-HF | RWKV/v6-Finch-7B-HF | — | NO - rule 1 | base/pretraining checkpoint with no conversational tag or chat template; b13865 RWKV6 support does not satisfy rule 1 | D: ND; PT: ND |
| — | v6-Finch-7B-World3-HF | RWKV/v6-Finch-7B-World3-HF | — | NO - rule 1 | base/pretraining checkpoint with no conversational tag or chat template; b13865 RWKV6 support does not satisfy rule 1 | D: ND; PT: ND |
| — | Apriel-1.5-15b-Thinker | ServiceNow-AI/Apriel-1.5-15b-Thinker | — | NO - rule 10 | LlavaForConditionalGeneration image-text-to-text checkpoint (rule 10); previous ceiling/variant catch-all removed; HF API count 14.863859712B (BF16) | D: ND; PT: ND |
| — | Apriel-1.6-15b-Thinker | ServiceNow-AI/Apriel-1.6-15b-Thinker | — | NO - rule 10 | LlavaForConditionalGeneration image-text-to-text checkpoint (rule 10); previous ceiling/variant catch-all removed; HF API count 14.863859712B (BF16) | D: ND; PT: ND |
| — | Apriel-1.6-15b-Thinker-GGUF | ServiceNow-AI/Apriel-1.6-15b-Thinker-GGUF | — | NO - rule 10 | vision/multimodal GGUF derivative of Apriel-1.6 Thinker (rule 10); prequantized GGUF is also not the required locally converted Q4_0 source | D: ND; PT: ND |
| — | Apriel-5B-Base | ServiceNow-AI/Apriel-5B-Base | — | NO - rule 1 | base/pretraining-only checkpoint; no chat template | D: ND; PT: no (base) |
| — | Apriel-Agent-26B-A4B-Preview | ServiceNow-AI/Apriel-Agent-26B-A4B-Preview | — | NO - rule 8 | external agent-workflow specialist (rule 8); its Gemma4 image-text-to-text architecture also fails rule 10; HF API count 25.805936206B (BF16) | D: ND; PT: ND |
| 15.69462784 | Apriel-H1-15b-Thinker-SFT | ServiceNow-AI/Apriel-H1-15b-Thinker-SFT | — | NO - rule 5 | converter; AprielHForCausalLM | D: ND; PT: yes |
| 14.9741824 | Apriel-Nemotron-15b-Thinker | ServiceNow-AI/Apriel-Nemotron-15b-Thinker | 64k | NO - rule 2 | reasoning off switch | D: ND; PT: yes |
| — | Apriel-Voice-27B-preview | ServiceNow-AI/Apriel-Voice-27B-preview | — | NO - rule 10 | AprielVoiceModel audio-text-to-text checkpoint (rule 10); previous ceiling/variant catch-all removed; HF API count 27.228825166B (BF16) | D: ND; PT: ND |
| — | AprielGuard | ServiceNow-AI/AprielGuard | — | NO - rule 8 | below the current parameter cutoff, but the card defines an 8B safety/adversarial moderation safeguard, not a general conversational checkpoint (rule 8); HF API count 7.8855424B (F16) | D: ND; PT: yes (SFT) |
| — | SuperApriel-15b-Base | ServiceNow-AI/SuperApriel-15b-Base | — | NO - rule 1 | base/pretraining-only SuperApriel checkpoint (rule 1); its Apriel2 image-text-to-text architecture also fails rule 10 | D: ND; PT: no (base) |
| — | SuperApriel-15B-Instruct | ServiceNow-AI/SuperApriel-15B-Instruct | — | NO - rule 10 | Apriel2ForConditionalGeneration image-text-to-text checkpoint (rule 10); previous ceiling/variant catch-all removed | D: ND; PT: yes |

## Family versions (version x parameter variants x status)

One row per model version; parameter variants listed per row; status says
where each variant stands (rostered = in md/models.md; NO rows are in the
main table above with reasons).

| family | version | parameter variants | status |
|---|---|---|---|
| Apriel | 5B | Instruct, Base | Instruct NO - rule 5 (AprielForCausalLM remains unregistered in b13865); Base NO - rule 1 |
| Apriel | 15B thinkers / 26B agent / guard / voice | 15B, 26B, 27B | thinkers/voice NO - rule 10; agent/guard NO - rule 8; SuperApriel base NO - rule 1 and instruct NO - rule 10 |
| Falcon | 1 | rw-1B, rw-7B, 7B, 40B, 180B (+instruct/chat) | rw-1b base-only NO row; 7B instruct rostered; 40B/180B above cutoff |
| Falcon | 2 | 11B | raw pretrained base NO - rule 1; third-party mirrors do not count |
| Falcon | 3 | 1B, 3B, 7B, 10B | 1B/3B/7B instruct variants rostered; 10B eligible alternate above cutoff |
| Falcon | H1 | Tiny 90M/100M, 0.5B, 1.5B (Instruct+Deep), 3B, 7B | core instruct variants plus Tiny curriculum/tool variants rostered; R reasoning variants NO - rule 2 |
| Gemma | 1 | 2B (2.5B params), 7B (8.5B params) | 2b-it, 1.1-2b-it, 1.1-7b-it and 7b-it rostered; APS variants NO - rule 8 |
| CodeGemma | 1 / 1.1 | 7B instruct | both broad code-chat variants rostered |
| Gemma | 2 | 2B, 9B, 27B | 2B rostered; 9B/27B above cutoff; Japanese/safety/therapeutic variants NO - rules 7/8 |
| Gemma | 3 | 270M, 1B, 4B, 12B, 27B | 270M/1B/4B rostered; 12B/27B NO - rule 10 (multimodal) |
| Gemma | 3n | E2B, E4B | E2B rostered; E4B NO - rule 10 (multimodal) |
| Gemma | 4 | E2B, E4B | E2B rostered; E4B NO - rule 10 (multimodal) |
| Granite | 1 (code) | 3B, 8B, 20B, 34B (base+instruct, 2k/4k/8k) | grouped family row only; see individual checkpoint verdicts (8B instruct variants rostered) |
| Granite | 2 (code) | 3B, 8B, 20B, 34B (8k/128k, r1.1) | 3b-code-instruct-128k rule-6 NO (head 80); 8B instruct variants rostered; grouped row is not an extra checkpoint |
| Granite | 3.0 | 1B-A400M, 2B, 3B-A800M, 8B | all listed instruct variants rostered |
| Granite | 3.1 | 1B-A400M, 2B, 3B-A800M, 8B | all listed instruct variants rostered |
| Granite | 3.2 | 2B, 8B | 2B rostered; 8B NO - rule 2 |
| Granite | 3.3 | 2B, 8B | 2B rostered; 8B NO - rule 2 |
| Granite | 4.0 | 350M, H-350M, micro, H-micro, 1B, H-1B, H-tiny | all rostered |
| Granite | 4.1 | 3B, 8B (including LLMON previews) | general and LLMON instruct variants rostered; Switch adapter/audio variants NO - rules 11/10 |
| Granite | 4.2 | 3B | rostered; Switch adapter/probe preview NO - rule 11 |
| Hunyuan | dense v1 | 0.5B, 1.8B, 4B, 7B | all rostered; thinking off via enable_thinking=False or /no_think |
| internlm | 1 | 7B, 20B (+chat, xcomposer multimodal) | chat 7B/20B NO - rule 5 (InternLMForCausalLM unregistered in b13865) |
| internlm | 2 | 1.8B, 7B, 20B (+chat/sft/math/reward) | 1.8B-chat NO - rule 5; 7B chat/sft rostered; 20B eligible alternates above cutoff; math/reward NO |
| internlm | 2.5 | 1.8B, 7B, 20B (+1m context) | 1.8B-Chat NO - rule 5; 7B chat/1m rostered; 20B chat alternate above cutoff; 20B base NO - rule 1 |
| internlm | 3 | 8B, 14B JanusCoder | 8B NO - rule 2; JanusCoder-14B above cutoff |
| Jamba | 1 (v0.1) | 52B-A12B MoE | ceiling — NO row above |
| Jamba | 2 | 3B (fc), 3B (reasoning) | 3B-fc rostered (unmeasured); 3B-Reasoning NO - rule 2 (no off switch) + measured -1 |
| LFM | 1 | 40B (LFM-40B) | NO row — repo no longer on HF; 40B > ceiling |
| LFM | 2 | 350M, 700M, 1.2B, 2.6B, 8B-A1B (+RAG/Tool/Exp) | general and RAG/Tool/Exp variants rostered; Longevity/Transcript NO - rule 8 |
| LFM | 2.5 | 230M, 350M, 1.2B, 2.6B (+JP/audio/VL) | 230M/350M/1.2B/2.6B rostered; rule 8 NO rows |
| LFM | 3 | 1.7B (+draft/VL/omni/audio) | 1.7B NO - rule 8 (local-agent/specialized purpose; b13865 support verified); draft NO - rule 11 and VL/omni/audio NO - rule 10 |
| Llama | 1 | 7B, 13B | base-only — NO rows |
| Llama | 2 | 7B, 13B, 70B (Chat) | original .pth Chat repos NO - rule 5; separate -hf checkpoints carry the current roster/alternate verdicts |
| Llama | 3.1 | 8B, 70B | 8B Instruct and general fine-tunes rostered; 70B above cutoff |
| Llama | 3.2 | 1B, 3B | both rostered |
| MiniCPM | 1/2 (sft/dpo) | 1B, 2B | rostered, including the 2B DPO variant |
| MiniCPM | S | 1B | restored to roster; generic tied-embedding safeguard added |
| MiniCPM | 3 | 4B | rostered; measured -1 (level 0 fails on every quant) |
| MiniCPM | 4 / 4.1 | 0.5B, 1B BitCPM, 8B | 0.5B/8B/4.1B, BitCPM4-0.5B/1B and Marlin rostered; MCP/Survey NO - rule 8 |
| MiniCPM | 5 | 1B, 2B (+SFT variants) | all rostered |
|ministral| 3 | 3B, 8B, 14B | 3B rostered; 8B/14B NO - rule 5 (converter) |
| Mistral | mistral-7b / Nemo / Small | 7B v0.1/v0.2/v0.3, 12B, 24B | 7B instruct variants rostered; Nemo-12B eligible alternate above cutoff; Small-24B NO - rule 10 (vision) |
| OLMo | 1 | 1B, 7B (+hf/SFT/Instruct on 7B; OLMoE-1B-7B MoE) | 1B base-only NO; audited 7B and OLMoE instruct variants rostered |
| OLMo | 2 | 1B, 7B, 13B | 1B/7B rostered; 13B DPO/Instruct/preview above current cutoff; RLVR2 NO - rule 2 |
| OLMo | 3 | 7B (Instruct+SFT+DPO) | all three rostered |
| Phi | 1 / 1.5 / 2 | 1.3B, 1.3B, 2.7B | base-only — NO rows |
| Phi | 3-mini / 3-medium | 3.8B (4k + 128k), 14B (4k + 128k) | mini-4k and mini-128k rostered; both medium windows above cutoff |
| Phi | 3.5-mini | 3.8B | rostered; measured -1 is not a rejection |
| Phi | 4-mini | 3.8B | rostered; measured -1 is not a rejection |
| Phi | 4 | 14B | above cutoff — NO - ceiling |
| Qwen | 1 | 1.8B, 7B, 14B, 72B (+Chat) | 1.8B repo removed; 7B/14B no chat template in the new audit; 72B above cutoff |
| Qwen | 1.5 | 0.5B, 1.8B, 4B, 7B, 14B, 72B + CodeQwen/MoE | 0.5/1.8/4/7B-Chat and CodeQwen-7B rostered; 14B-Chat/MoE above cutoff; larger/base variants NO |
| Qwen | 2 | 0.5B, 1.5B, 7B (+Math) | instruct variants rostered; Math NO - rule 2 |
| Qwen | 2.5 | 0.5B, 1.5B, 3B, 7B, 14B+ (+Coder/HARC/Math/GKD/1M) | general/Coder/HARC/GKD variants through 7B plus 7B-1M rostered; 14B/14B-1M above cutoff; Math NO - rule 2; larger NO |
| Qwen | 3 | 0.6B, 1.7B, 2B, 4B, 8B, 14B+ | 0.6/1.7/4/8B rostered; 14B above cutoff; old 2B alias NO - duplicate redirect; larger variants NO |
| Qwen | 3.5 | 0.8B, 2B, 4B, 9B, 27B, 397B-A17B | 0.8/2/4B rostered; 9B NO - rule 10 (vision-language); larger variants above cutoff |
| Ace | Instruct / Math | 1.5B, 7B | AceInstruct rostered; AceMath NO - rule 2 |
| Granite | 2 (dense) | 7B instruct | rostered |
| Nemotron | H / 3 / Nano v2 / Llama-Nemotron / Minitron / UltraLong | 4B, 8B, 9B, 12B | general H/3/Nano v2/Llama-Nemotron/Minitron variants and UltraLong-1M/2M/4M rostered except Nano-12B-v2 above cutoff; reasoning toggles documented; Hindi variant NO - rule 7 |
| Phi | MoE | tiny, mini | both rostered |
| StableLM | 2 | 1.6B chat / zephyr, 12B chat | 1.6B chat/zephyr rostered; 12B chat eligible alternate above cutoff |
| xGen | small | 4B instruct-r, 9B instruct-r | 4B rostered; 9B eligible alternate above cutoff |
| WeDLM | 1 | 7B Instruct | NO - rule 5 (unregistered architecture); paper coming soon |
| RWKV | 4/5/6, v6-Finch, RWKV7 Pile/World/World3-HF, G1j-G1n | 0.1B-14B | RWKV4/5 and G1m/n NO - rule 5; base RWKV6/7 NO - rule 1; conversational RWKV7 NO - rule 6 (recurrent state F32); b13865 support checked |
| RWKV | 4/5/6, v6-Finch, RWKV7 Pile/World/World3-HF, G1j-G1n | 0.1B-14B | RWKV4/5 and G1m/n NO - rule 5; base RWKV6/7 NO - rule 1; conversational RWKV7 NO - rule 6 (recurrent state F32); b13865 support checked |
| SmolLM | 1 | 135M, 360M (+add-basics), 1.7B (+Instruct) | all listed instruct variants rostered |
| SmolLM | 2 | 135M, 360M, 1.7B (+16k) | all rostered |
| SmolLM | 3 | 3B | rostered |
| xLAM | 1 (v0.1) | 1b-fc-r, 7b-fc-r, 7b-r | all rostered |
| xLAM | 2 | 1B-fc-r, 3B-fc-r, 8B-fc-r | all three rostered |
| Yi | 1.5 / 6 | 1.5B Coder, 6B, 9B (Chat/16K/Coder) | Coder-1.5B, 6B/6B-8bits and general 9B variants rostered; 6B-4bits NO - rule 5 (AWQ) |
| AMD | OLMo / PARD / Zebra / HyLo | 1B+ | AMD-OLMo-SFT-DPO rostered; PARD drafts and custom Zebra/HyLo geometry NO - rule 5 |
| Apple | SimpleSD / DiffuCoder | 4B, 7B | SimpleSD rostered; DiffuCoder NO - rule 5 (causal server) |
| BAAI | Infinity / OPI | 7B–9B | general Infinity instruct variants rostered except Gemma2-9B-IT-Simpo-Infinity-Preference above cutoff; OPI life-science specialist NO - rule 8 |
| Cohere Labs | Tiny Aya / Aya 23 / Aya Expanse / Command R7B | 3.35B, 8B | general multilingual variants and Tiny Aya thinkers rostered; Arabic Command R7B NO - rule 7 |
| cyberagent | CAT | 8B | CAT-Thinking rostered with reasoning toggle; rule 7 variants NO |
| DeepSeek | coder / MoE | 1.3B–16B | coder instruct variants through 7B rostered; 16B MoE chat and V2-Lite chat/coder eligible alternates; V2-Lite base NO - rule 1 |
| EleutherAI | Magpie / reworded / Djinn / PinkElephants / OLMo3-SDF | 1.7B–13B | general fine-tunes rostered; Djinn, PinkElephants and OLMo3-SDF research specialists NO - rule 8 |
| ELYZA | Shortcut / Diffusion | 7B | Shortcut non-reasoning model rostered; Diffusion NO - rule 5 |
| HuggingFaceH4 | Zephyr / StarChat / GKD | 1.5B–15B | general instruct variants rostered; StarChat alternates above cutoff; KD-Tinker NO - rule 4 |
| Intel | Neural Chat | 7B | v3-1 and v3-3 rostered |
| Kanana | nano / 1.5 | 2.1B, 8B, 15.7B-A3B | 2.1B/8B rostered; 15.7B above cutoff; rule 7/8 NO rows |
| Moonshot | Moonlight | 16B-A3B | Instruct is an eligible alternate above cutoff |
| NousResearch | Hermes | 3B–14B | general Hermes variants through 8B rostered; Nous-Hermes-2-SOLAR-10.7B and Hermes-4-14B above cutoff; NousCoder NO - rule 8; DeepHermes NO - rule 2 |
| OpenChat | 3.5 / 3.6 | 7B–8B | general chat variants rostered |
| Rinna | Youko / Baku | 2B, 8B | Youko instruct rostered; Baku language variant NO - rule 7 |
| Salesforce | SFR / xLAM | 8B | general SFR instruct variants and xLAM-2-8B-fc-r rostered |
| Tencent | Youtu / ContextPilot | 2B, 8B, 14B | Youtu-LLM-2B rostered; ContextPilot agent specialist NO - rule 8 |
| Upstage | SOLAR | 10.7B | Instruct-v1.0 eligible alternate above cutoff |
| zai-org | GLM | 1.5B, 4B, 9B | GLM-4-9B-chat-hf, custom glm-4-9b-chat and the 1M pair are eligible alternates above cutoff; GLM-Edge NO - rule 7; LongCite/LongWriter NO - rule 8 |
