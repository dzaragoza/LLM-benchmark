#!/usr/bin/env python3
"""Registry data store: every models.md model's own config.json extract,
kept checked-in so audits are a git diff, not 50 hub fetches.

Usage:
  python3 etc/registry_data.py fetch        # re-pull configs -> etc/registry_data.json
  python3 etc/registry_data.py fetch-unverified
      # audit unverified configs -> etc/geometry_unverified.json
  python3 etc/registry_data.py check        # verify md/models.md rows against the store
  python3 etc/registry_data.py geometry ID  # print derived geometry for one model

The JSON carries the RAW config fields plus derived geometry (window,
KV KiB/token, q4_0 KV at 262,144) and the source repo. models.md notes
cite the store; the store never edits models.md.
"""

import json
import sys
from pathlib import Path
from typing import Any, Literal

ROOT = Path(__file__).resolve().parent.parent
STORE = ROOT / "etc" / "registry_data.json"
UNVERIFIED_STORE = ROOT / "etc" / "geometry_unverified.json"
UNVERIFIED_VERDICT = "NO - geometry unverified"


class ContractViolationError(AssertionError):
    """A violated registry data contract."""


def _contract(kind: Literal["pre", "post", "invariant"], name: str, ok: bool, detail: str) -> None:
    if not ok:
        raise ContractViolationError(f"[contract:{kind}:{name}] VIOLATED: {detail}")


CEILING_DEPTH = 262144
KV_QUANT_F16 = 1.0
KV_QUANT_Q40 = 0.28125
GIB = 2**30

# models.md roster -> source repo. measured: config pulled at fetch time.
ROSTER = {
    "Falcon-H1-Tiny-90M-Instruct": "tiiuae/Falcon-H1-Tiny-90M-Instruct",
    "Falcon-H1-Tiny-90M-Instruct-Curriculum": "tiiuae/Falcon-H1-Tiny-90M-Instruct-Curriculum",
    "Falcon-H1-Tiny-90M-Instruct-Curriculum-pre-DPO": (
        "tiiuae/Falcon-H1-Tiny-90M-Instruct-Curriculum-pre-DPO"
    ),
    "Falcon-H1-Tiny-90M-Instruct-pre-DPO": "tiiuae/Falcon-H1-Tiny-90M-Instruct-pre-DPO",
    "Falcon-H1-Tiny-Tool-Calling-90M": "tiiuae/Falcon-H1-Tiny-Tool-Calling-90M",
    "Falcon-H1-Tiny-Multilingual-100M-Instruct": "tiiuae/Falcon-H1-Tiny-Multilingual-100M-Instruct",
    "nanowhale-100m": "HuggingFaceTB/nanowhale-100m",
    "SmolLM-135M-Instruct": "HuggingFaceTB/SmolLM-135M-Instruct",
    "SmolLM2-135M-Instruct": "HuggingFaceTB/SmolLM2-135M-Instruct",
    "smollm2-135M-SFT-Only": "HuggingFaceTB/smollm2-135M-SFT-Only",
    "LFM2.5-230M": "LiquidAI/LFM2.5-230M",
    "gemma-3-270m-it": "google/gemma-3-270m-it",
    "granite-4.0-h-350m": "ibm-granite/granite-4.0-h-350m",
    "granite-4.0-350m": "ibm-granite/granite-4.0-350m",
    "LFM2-350M": "LiquidAI/LFM2-350M",
    "LFM2.5-350M": "LiquidAI/LFM2.5-350M",
    "SmolLM-360M-Instruct": "HuggingFaceTB/SmolLM-360M-Instruct",
    "smollm-360M-instruct-add-basics": "HuggingFaceTB/smollm-360M-instruct-add-basics",
    "SmolLM2-360M-Instruct": "HuggingFaceTB/SmolLM2-360M-Instruct",
    "MiniCPM4-0.5B": "openbmb/MiniCPM4-0.5B",
    "Qwen2-0.5B-Instruct": "Qwen/Qwen2-0.5B-Instruct",
    "Qwen2.5-0.5B-Instruct": "Qwen/Qwen2.5-0.5B-Instruct",
    "Qwen2.5-Coder-0.5B-Instruct": "Qwen/Qwen2.5-Coder-0.5B-Instruct",
    "Falcon-H1-0.5B-Instruct": "tiiuae/Falcon-H1-0.5B-Instruct",
    "Hunyuan-0.5B-Instruct": "tencent/Hunyuan-0.5B-Instruct",
    "Qwen1.5-0.5B-Chat": "Qwen/Qwen1.5-0.5B-Chat",
    "LFM2-700M": "LiquidAI/LFM2-700M",
    "Qwen3-0.6B": "Qwen/Qwen3-0.6B",
    "Qwen3.5-0.8B": "Qwen/Qwen3.5-0.8B",
    "gemma-3-1b-it": "google/gemma-3-1b-it",
    "MiniCPM5-1B": "openbmb/MiniCPM5-1B",
    "MiniCPM5-1B-SFT": "openbmb/MiniCPM5-1B-SFT",
    "LFM2-1.2B": "LiquidAI/LFM2-1.2B",
    "LFM2-1.2B-RAG": "LiquidAI/LFM2-1.2B-RAG",
    "LFM2-1.2B-Tool": "LiquidAI/LFM2-1.2B-Tool",
    "LFM2.5-1.2B-Instruct": "LiquidAI/LFM2.5-1.2B-Instruct",
    "AMD-OLMo-1B-SFT-DPO": "amd/AMD-OLMo-1B-SFT-DPO",
    "Llama-3.2-1B-Instruct": "meta-llama/Llama-3.2-1B-Instruct",
    "granite-3.0-1b-a400m-instruct": "ibm-granite/granite-3.0-1b-a400m-instruct",
    "granite-3.1-1b-a400m-instruct": "ibm-granite/granite-3.1-1b-a400m-instruct",
    "deepseek-coder-1.3b-instruct": "deepseek-ai/deepseek-coder-1.3b-instruct",
    "xLAM-1b-fc-r": "Salesforce/xLAM-1b-fc-r",
    "MiniCPM-S-1B-sft": "openbmb/MiniCPM-S-1B-sft",
    "MiniCPM-1B-sft": "openbmb/MiniCPM-1B-sft-bf16",
    "granite-4.0-h-1b": "ibm-granite/granite-4.0-h-1b",
    "Yi-Coder-1.5B-Chat": "01-ai/Yi-Coder-1.5B-Chat",
    "OLMo-2-0425-1B-Instruct": "allenai/OLMo-2-0425-1B-Instruct",
    "Qwen2-1.5B-Instruct": "Qwen/Qwen2-1.5B-Instruct",
    "Qwen2.5-1.5B-Instruct": "Qwen/Qwen2.5-1.5B-Instruct",
    "Qwen2.5-Coder-1.5B-Instruct": "Qwen/Qwen2.5-Coder-1.5B-Instruct",
    "xLAM-2-1b-fc-r": "Salesforce/xLAM-2-1b-fc-r",
    "Falcon-H1-1.5B-Instruct": "tiiuae/Falcon-H1-1.5B-Instruct",
    "Falcon-H1-1.5B-Deep-Instruct": "tiiuae/Falcon-H1-1.5B-Deep-Instruct",
    "granite-4.0-1b": "ibm-granite/granite-4.0-1b",
    "stablelm-2-1_6b-chat": "stabilityai/stablelm-2-1_6b-chat",
    "stablelm-2-zephyr-1_6b": "stabilityai/stablelm-2-zephyr-1_6b",
    "Falcon3-1B-Instruct": "tiiuae/Falcon3-1B-Instruct",
    "SmolLM2-1.7B-magpie-ultra-v0.1-attribution": (
        "EleutherAI/SmolLM2-1.7B-magpie-ultra-v0.1-attribution"
    ),
    "SmolLM2-1.7B-magpie-ultra-v0.1-attribution-lowest": (
        "EleutherAI/SmolLM2-1.7B-magpie-ultra-v0.1-attribution-lowest"
    ),
    "SmolLM2-1.7B-magpie-ultra-v0.1-classification": (
        "EleutherAI/SmolLM2-1.7B-magpie-ultra-v0.1-classification"
    ),
    "SmolLM2-1.7B-magpie-ultra-v0.1-random": "EleutherAI/SmolLM2-1.7B-magpie-ultra-v0.1-random",
    "SmolLM2-1.7B-magpie-ultra-v1.0-attribution": (
        "EleutherAI/SmolLM2-1.7B-magpie-ultra-v1.0-attribution"
    ),
    "SmolLM2-1.7B-magpie-ultra-v1.0-attribution-lowest": (
        "EleutherAI/SmolLM2-1.7B-magpie-ultra-v1.0-attribution-lowest"
    ),
    "SmolLM2-1.7B-magpie-ultra-v1.0-classification": (
        "EleutherAI/SmolLM2-1.7B-magpie-ultra-v1.0-classification"
    ),
    "SmolLM2-1.7B-magpie-ultra-v1.0-random": "EleutherAI/SmolLM2-1.7B-magpie-ultra-v1.0-random",
    "SmolLM-1.7B-Instruct": "HuggingFaceTB/SmolLM-1.7B-Instruct",
    "SmolLM2-1.7B-Instruct": "HuggingFaceTB/SmolLM2-1.7B-Instruct",
    "SmolLM2-1.7B-Instruct-16k": "HuggingFaceTB/SmolLM2-1.7B-Instruct-16k",
    "SmolLM2-1.7B-sft-only": "HuggingFaceTB/SmolLM2-1.7B-sft-only",
    "qwen3-1.7b-gsm8k-sft": "HuggingFaceTB/qwen3-1.7b-gsm8k-sft",
    "Qwen2.5-1.5B-Instruct-gkd": "HuggingFaceH4/Qwen2.5-1.5B-Instruct-gkd",
    "AceInstruct-1.5B": "nvidia/AceInstruct-1.5B",
    "Hunyuan-1.8B-Instruct": "tencent/Hunyuan-1.8B-Instruct",
    "Qwen1.5-1.8B-Chat": "Qwen/Qwen1.5-1.8B-Chat",
    "Youtu-LLM-2B": "tencent/Youtu-LLM-2B",
    "Qwen3-1.7B": "Qwen/Qwen3-1.7B",
    "kanana-nano-2.1b-instruct": "kakaocorp/kanana-nano-2.1b-instruct",
    "Qwen3.5-2B": "Qwen/Qwen3.5-2B",
    "kanana-1.5-2.1b-instruct-2505": "kakaocorp/kanana-1.5-2.1b-instruct-2505",
    "gemma-1.1-2b-it": "google/gemma-1.1-2b-it",
    "gemma-2b-it": "google/gemma-2b-it",
    "MiniCPM5-2B": "openbmb/MiniCPM5-2B",
    "MiniCPM5-2B-SFT": "openbmb/MiniCPM5-2B-SFT",
    "granite-3.1-2b-instruct": "ibm-granite/granite-3.1-2b-instruct",
    "granite-3.2-2b-instruct": "ibm-granite/granite-3.2-2b-instruct",
    "granite-3.3-2b-instruct": "ibm-granite/granite-3.3-2b-instruct",
    "LFM2-2.6B": "LiquidAI/LFM2-2.6B",
    "LFM2-2.6B-Exp": "LiquidAI/LFM2-2.6B-Exp",
    "gemma-2-2b-it": "google/gemma-2-2b-it",
    "granite-3.0-2b-instruct": "ibm-granite/granite-3.0-2b-instruct",
    "LFM2.5-2.6B": "LiquidAI/LFM2.5-2.6B",
    "MiniCPM-2B-dpo-bf16-llama-format": "openbmb/MiniCPM-2B-dpo-bf16-llama-format",
    "MiniCPM-2B-sft": "openbmb/MiniCPM-2B-sft-bf16",
    "AI21-Jamba2-3B": "ai21labs/AI21-Jamba2-3B",
    "SmolLM3-3B": "HuggingFaceTB/SmolLM3-3B",
    "Qwen2.5-3B-Instruct": "Qwen/Qwen2.5-3B-Instruct",
    "Qwen2.5-Coder-3B-Instruct": "Qwen/Qwen2.5-Coder-3B-Instruct",
    "xLAM-2-3b-fc-r": "Salesforce/xLAM-2-3b-fc-r",
    "Falcon-H1-3B-Instruct": "tiiuae/Falcon-H1-3B-Instruct",
    "granite-4.0-h-micro": "ibm-granite/granite-4.0-h-micro",
    "Llama-3.2-3B-Instruct": "meta-llama/Llama-3.2-3B-Instruct",
    "Hermes-3-Llama-3.2-3B": "NousResearch/Hermes-3-Llama-3.2-3B",
    "Falcon3-3B-Instruct": "tiiuae/Falcon3-3B-Instruct",
    "granite-3.1-3b-a800m-instruct": "ibm-granite/granite-3.1-3b-a800m-instruct",
    "tiny-aya-earth": "CohereLabs/tiny-aya-earth",
    "tiny-aya-fire": "CohereLabs/tiny-aya-fire",
    "tiny-aya-global": "CohereLabs/tiny-aya-global",
    "tiny-aya-water": "CohereLabs/tiny-aya-water",
    "granite-3.0-3b-a800m-instruct": "ibm-granite/granite-3.0-3b-a800m-instruct",
    "granite-4.0-micro": "ibm-granite/granite-4.0-micro",
    "granite-4.1-3b": "ibm-granite/granite-4.1-3b",
    "granite-4.1-3b-llmon-preview": "ibm-granite/granite-4.1-3b-llmon-preview",
    "granite-4.2-3b": "ibm-granite/granite-4.2-3b",
    "Phi-tiny-MoE-instruct": "microsoft/Phi-tiny-MoE-instruct",
    "Phi-3-mini-4k-instruct": "microsoft/Phi-3-mini-4k-instruct",
    "Phi-3.5-mini-instruct": "microsoft/Phi-3.5-mini-instruct",
    "phi-4-mini-instruct": "microsoft/Phi-4-mini-instruct",
    "Ministral-3-3B-Instruct-2512": "mistralai/Ministral-3-3B-Instruct-2512",
    "Qwen1.5-4B-Chat": "Qwen/Qwen1.5-4B-Chat",
    "NVIDIA-Nemotron-3-Nano-4B-BF16": "nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16",
    "SimpleSD-4B-instruct": "apple/SimpleSD-4B-instruct",
    "Qwen3-4B": "Qwen/Qwen3-4B",
    "Qwen3-4B-Instruct-2507": "Qwen/Qwen3-4B-Instruct-2507",
    "finetuned-reworded-Qwen3-4B-public": "EleutherAI/finetuned-reworded-Qwen3-4B-public",
    "MiniCPM3-4B": "openbmb/MiniCPM3-4B",
    "Hunyuan-4B-Instruct": "tencent/Hunyuan-4B-Instruct",
    "gemma-3-4b-it": "google/gemma-3-4b-it",
    "xgen-small-4B-instruct-r": "Salesforce/xgen-small-4B-instruct-r",
    "Nemotron-H-4B-Instruct-128K": "nvidia/Nemotron-H-4B-Instruct-128K",
    "Llama-3.1-Nemotron-Nano-4B-v1.1": "nvidia/Llama-3.1-Nemotron-Nano-4B-v1.1",
    "Qwen3.5-4B": "Qwen/Qwen3.5-4B",
    "gemma-4-e2b-it": "google/gemma-4-E2B-it",
    "gemma-3n-E2B-it": "google/gemma-3n-E2B-it",
    "Yi-1.5-6B-Chat": "01-ai/Yi-1.5-6B-Chat",
    "Yi-6B-Chat": "01-ai/Yi-6B-Chat",
    "Yi-6B-Chat-8bits": "01-ai/Yi-6B-Chat-8bits",
    "Llama-2-7b-chat-hf": "meta-llama/Llama-2-7b-chat-hf",
    "granite-7b-instruct": "ibm-granite/granite-7b-instruct",
    "CodeLlama-7b-Instruct-hf": "meta-llama/CodeLlama-7b-Instruct-hf",
    "deepseek-coder-6.7b-instruct": "deepseek-ai/deepseek-coder-6.7b-instruct",
    "OLMo-7B-0424-Instruct-hf": "allenai/OLMo-7B-0424-Instruct-hf",
    "OLMo-7B-0424-SFT-hf": "allenai/OLMo-7B-0424-SFT-hf",
    "OLMo-7B-0724-Instruct-hf": "allenai/OLMo-7B-0724-Instruct-hf",
    "OLMo-7B-0724-SFT-hf": "allenai/OLMo-7B-0724-SFT-hf",
    "OLMo-7B-Instruct-hf": "allenai/OLMo-7B-Instruct-hf",
    "OLMo-7B-SFT-hf": "allenai/OLMo-7B-SFT-hf",
    "deepseek-coder-7b-instruct-v1.5": "deepseek-ai/deepseek-coder-7b-instruct-v1.5",
    "xLAM-7b-fc-r": "Salesforce/xLAM-7b-fc-r",
    "OLMoE-1B-7B-0125-DPO": "allenai/OLMoE-1B-7B-0125-DPO",
    "OLMoE-1B-7B-0125-Instruct": "allenai/OLMoE-1B-7B-0125-Instruct",
    "OLMoE-1B-7B-0924-Instruct": "allenai/OLMoE-1B-7B-0924-Instruct",
    "OLMoE-1B-7B-0924-SFT": "allenai/OLMoE-1B-7B-0924-SFT",
    "granite-4.0-h-tiny": "ibm-granite/granite-4.0-h-tiny",
    "mistral-7b-anthropic": "HuggingFaceH4/mistral-7b-anthropic",
    "mistral-7b-grok": "HuggingFaceH4/mistral-7b-grok",
    "zephyr-7b-alpha": "HuggingFaceH4/zephyr-7b-alpha",
    "zephyr-7b-beta": "HuggingFaceH4/zephyr-7b-beta",
    "neural-chat-7b-v3-1": "Intel/neural-chat-7b-v3-1",
    "neural-chat-7b-v3-3": "Intel/neural-chat-7b-v3-3",
    "Mistral-7B-Instruct-v0.1": "mistralai/Mistral-7B-Instruct-v0.1",
    "Mistral-7B-Instruct-v0.2": "mistralai/Mistral-7B-Instruct-v0.2",
    "xLAM-7b-r": "Salesforce/xLAM-7b-r",
    "Infinity-Instruct-3M-0613-Mistral-7B": "BAAI/Infinity-Instruct-3M-0613-Mistral-7B",
    "Infinity-Instruct-3M-0625-Mistral-7B": "BAAI/Infinity-Instruct-3M-0625-Mistral-7B",
    "Infinity-Instruct-7M-Gen-mistral-7B": "BAAI/Infinity-Instruct-7M-Gen-mistral-7B",
    "Nous-Hermes-2-Mistral-7B-DPO": "NousResearch/Nous-Hermes-2-Mistral-7B-DPO",
    "openchat-3.5-0106": "openchat/openchat-3.5-0106",
    "openchat-3.5-1210": "openchat/openchat-3.5-1210",
    "Hermes-2-Pro-Mistral-7B": "NousResearch/Hermes-2-Pro-Mistral-7B",
    "mistral-7b-instruct-v0.3": "mistralai/Mistral-7B-Instruct-v0.3",
    "CodeQwen1.5-7B-Chat": "Qwen/CodeQwen1.5-7B-Chat",
    "Olmo-3-7B-Instruct": "allenai/Olmo-3-7B-Instruct",
    "Olmo-3-7B-Instruct-DPO": "allenai/Olmo-3-7B-Instruct-DPO",
    "Olmo-3-7B-Instruct-SFT": "allenai/Olmo-3-7B-Instruct-SFT",
    "OLMo-2-1124-7B-Instruct": "allenai/OLMo-2-1124-7B-Instruct",
    "OLMo-2-1124-7B-Instruct-preview": "allenai/OLMo-2-1124-7B-Instruct-preview",
    "Falcon3-7B-Instruct": "tiiuae/Falcon3-7B-Instruct",
    "Hunyuan-7B-Instruct": "tencent/Hunyuan-7B-Instruct",
    "Falcon-H1-7B-Instruct": "tiiuae/Falcon-H1-7B-Instruct",
    "Infinity-Instruct-3M-0625-Qwen2-7B": "BAAI/Infinity-Instruct-3M-0625-Qwen2-7B",
    "ELYZA-Shortcut-1.0-Qwen-7B": "elyza/ELYZA-Shortcut-1.0-Qwen-7B",
    "HARC-Qwen2.5-7B-Instruct": "microsoft/HARC-Qwen2.5-7B-Instruct",
    "AceInstruct-7B": "nvidia/AceInstruct-7B",
    "Qwen2-7B-Instruct": "Qwen/Qwen2-7B-Instruct",
    "Qwen2.5-7B-Instruct": "Qwen/Qwen2.5-7B-Instruct",
    "Qwen2.5-Coder-7B-Instruct": "Qwen/Qwen2.5-Coder-7B-Instruct",
    "Phi-mini-MoE-instruct": "microsoft/Phi-mini-MoE-instruct",
    "Qwen1.5-7B-Chat": "Qwen/Qwen1.5-7B-Chat",
    "internlm2-chat-7b": "internlm/internlm2-chat-7b",
    "internlm2-chat-7b-sft": "internlm/internlm2-chat-7b-sft",
    "internlm2_5-7b-chat": "internlm/internlm2_5-7b-chat",
    "internlm2_5-7b-chat-1m": "internlm/internlm2_5-7b-chat-1m",
    "aya-23-8B": "CohereLabs/aya-23-8B",
    "aya-expanse-8b": "CohereLabs/aya-expanse-8b",
    "c4ai-command-r7b-12-2024": "CohereLabs/c4ai-command-r7b-12-2024",
    "llama-3.1-tulu-2-8b": "allenai/llama-3.1-tulu-2-8b",
    "llama-3.1-tulu-2-dpo-8b": "allenai/llama-3.1-tulu-2-dpo-8b",
    "Llama-3.1-8B-Instruct": "meta-llama/Llama-3.1-8B-Instruct",
    "Meta-Llama-3-8B-Instruct": "meta-llama/Meta-Llama-3-8B-Instruct",
    "HARC-Llama-3.1-8B-Instruct": "microsoft/HARC-Llama-3.1-8B-Instruct",
    "DeepHermes-3-Llama-3-8B-Preview": "NousResearch/DeepHermes-3-Llama-3-8B-Preview",
    "Hermes-2-Theta-Llama-3-8B": "NousResearch/Hermes-2-Theta-Llama-3-8B",
    "Hermes-3-Llama-3.1-8B": "NousResearch/Hermes-3-Llama-3.1-8B",
    "Llama-3.1-Nemotron-Nano-8B-v1": "nvidia/Llama-3.1-Nemotron-Nano-8B-v1",
    "openchat-3.6-8b-20240522": "openchat/openchat-3.6-8b-20240522",
    "llama-3-youko-8b-instruct": "rinna/llama-3-youko-8b-instruct",
    "LLaMA-3-8B-SFR-Iterative-DPO-Concise-R": "Salesforce/LLaMA-3-8B-SFR-Iterative-DPO-Concise-R",
    "LLaMA-3-8B-SFR-Iterative-DPO-R": "Salesforce/LLaMA-3-8B-SFR-Iterative-DPO-R",
    "LLaMA-3-8B-SFR-SFT-R": "Salesforce/LLaMA-3-8B-SFR-SFT-R",
    "Llama-xLAM-2-8b-fc-r": "Salesforce/Llama-xLAM-2-8b-fc-r",
    "Llama3-ChatQA-1.5-8B": "nvidia/Llama3-ChatQA-1.5-8B",
    "kanana-1.5-8b-instruct-2505": "kakaocorp/kanana-1.5-8b-instruct-2505",
    "Llama-3.1-Tulu-3-8B": "allenai/Llama-3.1-Tulu-3-8B",
    "Llama-3.1-Tulu-3-8B-DPO": "allenai/Llama-3.1-Tulu-3-8B-DPO",
    "Llama-3.1-Tulu-3-8B-SFT": "allenai/Llama-3.1-Tulu-3-8B-SFT",
    "Llama-3.1-Tulu-3-8B-SFT-no-persona-data": "allenai/Llama-3.1-Tulu-3-8B-SFT-no-persona-data",
    "Llama-3.1-Tulu-3-8B-SFT-no-wildchat-data": "allenai/Llama-3.1-Tulu-3-8B-SFT-no-wildchat-data",
    "Llama-3.1-Tulu-3.1-8B": "allenai/Llama-3.1-Tulu-3.1-8B",
    "Hermes-2-Pro-Llama-3-8B": "NousResearch/Hermes-2-Pro-Llama-3-8B",
    "granite-8b-code-instruct-128k": "ibm-granite/granite-8b-code-instruct-128k",
    "granite-8b-code-instruct-4k": "ibm-granite/granite-8b-code-instruct-4k",
    "granite-3.0-8b-instruct": "ibm-granite/granite-3.0-8b-instruct",
    "granite-3.1-8b-instruct": "ibm-granite/granite-3.1-8b-instruct",
    "MiniCPM4-8B": "openbmb/MiniCPM4-8B",
    "MiniCPM4-8B-marlin-vLLM": "openbmb/MiniCPM4-8B-marlin-vLLM",
    "MiniCPM4.1-8B": "openbmb/MiniCPM4.1-8B",
    "CAT-Thinking-8B": "cyberagent/CAT-Thinking-8B",
    "Qwen3-8B": "Qwen/Qwen3-8B",
    "LFM2-8B-A1B": "LiquidAI/LFM2-8B-A1B",
    "Mistral-NeMo-Minitron-8B-Instruct": "nvidia/Mistral-NeMo-Minitron-8B-Instruct",
    "codegemma-1.1-7b-it": "google/codegemma-1.1-7b-it",
    "codegemma-7b-it": "google/codegemma-7b-it",
    "gemma-1.1-7b-it": "google/gemma-1.1-7b-it",
    "gemma-7b-it": "google/gemma-7b-it",
    "zephyr-7b-gemma-sft-v0.1": "HuggingFaceH4/zephyr-7b-gemma-sft-v0.1",
    "zephyr-7b-gemma-v0.1": "HuggingFaceH4/zephyr-7b-gemma-v0.1",
    "openchat-3.5-0106-gemma": "openchat/openchat-3.5-0106-gemma",
    "granite-4.1-8b": "ibm-granite/granite-4.1-8b",
    "granite-4.1-8b-llmon-preview": "ibm-granite/granite-4.1-8b-llmon-preview",
    "Yi-1.5-9B-Chat": "01-ai/Yi-1.5-9B-Chat",
    "Yi-1.5-9B-Chat-16K": "01-ai/Yi-1.5-9B-Chat-16K",
    "Yi-Coder-9B-Chat": "01-ai/Yi-Coder-9B-Chat",
    "Infinity-Instruct-3M-0625-Yi-1.5-9B": "BAAI/Infinity-Instruct-3M-0625-Yi-1.5-9B",
    "NVIDIA-Nemotron-Nano-9B-v2": "nvidia/NVIDIA-Nemotron-Nano-9B-v2",
    "tiny-aya-en-thinker": "CohereLabs/tiny-aya-en-thinker",
    "tiny-aya-l2-thinker": "CohereLabs/tiny-aya-l2-thinker",
    "phi-3-mini-128k-instruct": "microsoft/Phi-3-mini-128k-instruct",
    "Qwen2.5-7B-Instruct-1M": "Qwen/Qwen2.5-7B-Instruct-1M",
    "Llama-3.1-Nemotron-8B-UltraLong-1M-Instruct": (
        "nvidia/Llama-3.1-Nemotron-8B-UltraLong-1M-Instruct"
    ),
    "Llama-3.1-Nemotron-8B-UltraLong-2M-Instruct": (
        "nvidia/Llama-3.1-Nemotron-8B-UltraLong-2M-Instruct"
    ),
    "Llama-3.1-Nemotron-8B-UltraLong-4M-Instruct": (
        "nvidia/Llama-3.1-Nemotron-8B-UltraLong-4M-Instruct"
    ),
    "BitCPM4-0.5B": "openbmb/BitCPM4-0.5B",
    "BitCPM4-1B": "openbmb/BitCPM4-1B",
    "falcon-7b-instruct": "tiiuae/falcon-7b-instruct",
    "Infinity-Instruct-3M-0625-Llama3-8B": "BAAI/Infinity-Instruct-3M-0625-Llama3-8B",
    "Infinity-Instruct-7M-Gen-Llama3_1-8B": "BAAI/Infinity-Instruct-7M-Gen-Llama3_1-8B",
}


# HF-gated repos; public raw config.json requests returned 401.
# Cached extracts or Q4 server logs supply geometry; gating is not a rejection.
GATED = {
    "gemma-3-270m-it": "HF gated; cached config or Q4 server log supplies geometry",
    "gemma-3-1b-it": "HF gated; cached config or Q4 server log supplies geometry",
    "Llama-3.2-1B-Instruct": "HF gated; cached config or Q4 server log supplies geometry",
    "gemma-2b-it": "HF gated; cached config or Q4 server log supplies geometry",
    "gemma-2-2b-it": "HF gated; cached config or Q4 server log supplies geometry",
    "Llama-3.2-3B-Instruct": "HF gated; cached config or Q4 server log supplies geometry",
    "gemma-3-4b-it": "HF gated; cached config or Q4 server log supplies geometry",
    "gemma-3n-E2B-it": "HF gated; cached config or Q4 server log supplies geometry",
    "Llama-3.1-8B-Instruct": (
        "HF gated; historical convert-f16.log and quantize-Q4_0.log supply geometry"
    ),
    "tiny-aya-en-thinker": (
        "HF gated; prior audited config window and cached Cohere2 family geometry supply geometry"
    ),
    "tiny-aya-l2-thinker": (
        "HF gated; prior audited config window and cached Cohere2 family geometry supply geometry"
    ),
}


# parameter counts in billions, RETRIEVED FROM HF (session 40,
# addendum 29 - the author's WoW: never guessed). Two retrieval
# paths, both from the hub: (1) safetensors repos - sum the
# dtype-specific safetensors.parameters map when every dtype stores
# one logical floating-point value (including FP8 storage); integer
# or packed maps are rejected rather than guessed from total; explicit
# full-precision sibling/header cross-checks cover audited packed GPTQ repos;
# (2) bin-only repos (the MiniCPM trio) - HF exposes no tensor
# count for pickles, so the count is the exact pytorch_model.bin
# size divided by the storage width the repo ships (bf16 = 2
# bytes/param), recorded with its source so the derivation is
# auditable. Both land in the STORE at fetch time; nothing is
# parsed from names and nothing is hand-declared.


_FLOATING_PARAMETER_DTYPES = frozenset(
    {
        "F64",
        "F32",
        "F16",
        "BF16",
        "F8_E4M3",
        "F8_E5M2",
        "F8_E8M0",
    }
)


_LOGICAL_PARAM_SIBLINGS = {
    "01-ai/Yi-6B-Chat-8bits": "01-ai/Yi-6B-Chat",
    "openbmb/MiniCPM4-8B-marlin-vLLM": "openbmb/MiniCPM4-8B",
}

_LOGICAL_PARAM_BIAS_ADJUSTMENTS = {
    "01-ai/Yi-6B-Chat-8bits": 1130496,
}


def _params_b_from_hub(repo: str) -> tuple[float | None, str]:
    """(params_b, source) retrieved from HF for one repo."""
    from huggingface_hub import HfApi

    api = HfApi()
    info = api.model_info(repo, files_metadata=True)
    st = getattr(info, "safetensors", None)
    parameters = getattr(st, "parameters", None) if st else None
    if parameters:
        unsupported = sorted(set(parameters) - _FLOATING_PARAMETER_DTYPES)
        if unsupported:
            sibling = _LOGICAL_PARAM_SIBLINGS.get(repo)
            if sibling:
                pb, psrc = _params_b_from_hub(sibling)
                if pb is not None:
                    adjustment = _LOGICAL_PARAM_BIAS_ADJUSTMENTS.get(repo, 0)
                    pb += adjustment / 1e9
                    detail = (
                        f" plus {adjustment:,} header-verified F16 bias parameters"
                        if adjustment
                        else ""
                    )
                    return pb, (
                        f"{psrc}; logical count cross-checked from {sibling}{detail} "
                        f"for packed {repo}"
                    )
            return None, (
                "NO RELIABLE PARAMS ON HUB (packed/quantized safetensors "
                f"dtypes: {', '.join(unsupported)}; total not used)"
            )
        total = sum(parameters.values())
        if total <= 0:
            raise ValueError(f"invalid safetensors parameter count for {repo}: {total}")
        detail = ", ".join(f"{dtype}={count:,}" for dtype, count in sorted(parameters.items()))
        return total / 1e9, f"hub safetensors.parameters ({total:,} parameters; {detail})"
    if st is not None:
        return None, (
            "NO RELIABLE PARAMS ON HUB (safetensors.parameters unavailable; "
            "safetensors.total not used)"
        )
    for s in info.siblings or []:
        if s.rfilename == "pytorch_model.bin" and s.size:
            return s.size / 2 / 1e9, f"hub pytorch_model.bin size {s.size:,} / 2 (bf16)"
    return None, "NO PARAMS ON HUB"


def params_b(name: str) -> float | None:
    """The model's parameter count in billions (session 40, addendum
    28: the param-ascending roster order; addendum 29: retrieved from
    HF via the STORE, never guessed). Total params - MoE counts the
    total, not the active subset."""
    store = json.loads(STORE.read_text())
    entry = store.get(name) or {}
    return entry.get("params_b")


def params_sorted_roster() -> list[str]:
    """The roster in param-ascending order (session 40, addendum 28 -
    the author's from-scratch ruling: all registered models, smallest
    parameters first, retrieved from HF - addendum 29). Unknown counts
    (a fetch failure) sort last, alphabetically - the registry check
    flags them so an uncounted model is never silently misplaced."""
    return sorted(
        ROSTER,
        key=lambda n: (
            params_b(n) is None,
            params_b(n) if params_b(n) is not None else 0.0,
            ROSTER[n].lower(),
            n,
        ),
    )


FETCH_FIELDS = [
    "max_position_embeddings",
    "seq_length",
    "num_hidden_layers",
    "num_attention_heads",
    "num_key_value_heads",
    "multi_query_group_num",
    "multi_query",
    "new_decoder_architecture",
    "num_kv_heads",
    "n_head_kv",
    "head_dim",
    "kv_channels",
    "hidden_size",
    "intermediate_size",
    "full_attention_interval",
    "rope_scaling",
    "rope_theta",
    "sliding_window",
    "num_experts",
    "num_experts_per_tok",
    "moe_intermediate_size",
    "architectures",
    "model_type",
    "layer_types",
    "hybrid_override_pattern",
]


def unwrap(config: Any) -> tuple[Any, list[str]]:
    """Return the text config (multimodal wrappers nest it)."""
    c = config
    trail = []
    while isinstance(c, dict):
        if c.get("max_position_embeddings") is not None:
            return c, trail
        nxt = c.get("text_config") or c.get("language_model")
        if not nxt:
            return c, trail
        c = nxt
        trail.append("text_config")
    return c, trail


def geometry(c: dict[str, Any]) -> dict[str, Any] | None:
    L = c.get("num_hidden_layers")
    heads = c.get("num_attention_heads")
    kvh = c.get("num_key_value_heads") or c.get("multi_query_group_num")
    if c.get("multi_query"):
        kvh = (
            1
            if not c.get("new_decoder_architecture")
            else c.get("num_kv_heads") or c.get("n_head_kv") or 1
        )
    else:
        kvh = kvh or c.get("num_kv_heads") or c.get("n_head_kv") or heads
    hd = c.get("head_dim") or c.get("kv_channels")
    if hd is None and c.get("hidden_size") and heads:
        hidden_size = c["hidden_size"]
        _contract(
            "pre",
            "registry.head_dim_operands",
            all(
                isinstance(value, int) and not isinstance(value, bool) and value > 0
                for value in (hidden_size, heads)
            ),
            f"invalid head-dimension operands: hidden_size={hidden_size!r}, heads={heads!r}",
        )
        assert isinstance(hidden_size, int) and isinstance(heads, int)
        hd = hidden_size // heads
    interval = c.get("full_attention_interval") or 1
    # addendum 135: layer_types wins when present - a granite-h
    # config lists 28 mamba + 4 attention layers, so only 4 layers
    # keep a full-window cache (the interval field stays for
    # interval-only configs like Qwen3.5)
    layer_types = c.get("layer_types") or []
    attn_layers: int = sum(1 for t in layer_types if str(t).lower() == "attention")
    if attn_layers:
        _contract(
            "pre",
            "registry.attention_layer_count",
            isinstance(L, int) and not isinstance(L, bool) and 0 < attn_layers <= L,
            f"invalid attention layer count {attn_layers} for {L!r} total layers",
        )
        assert isinstance(L, int) and not isinstance(L, bool)
        interval = L // attn_layers
    if not (L and kvh and hd):
        return None
    _contract(
        "pre",
        "registry.geometry_numeric",
        all(
            isinstance(value, int) and not isinstance(value, bool) and value > 0
            for value in (L, kvh, hd)
        ),
        f"invalid numeric geometry: layers={L!r}, kv_heads={kvh!r}, head_dim={hd!r}",
    )
    _contract(
        "pre",
        "registry.attention_interval",
        isinstance(interval, int) and not isinstance(interval, bool) and interval >= 1,
        f"invalid full-attention interval: {interval!r}",
    )
    per_token = L * 2 * kvh * hd * 2
    window = c.get("max_position_embeddings") or c.get("seq_length")
    if window is None and c.get("model_type") == "falcon":
        window = 2048
    return {
        "layers": L,
        "kv_heads": kvh,
        "head_dim": hd,
        "kv_bytes_per_token_f16": per_token,
        "kv_kib_per_token_f16": round(per_token / 1024, 1),
        "full_attention_interval": interval,
        "kv_q4_0_gib_at_262144": round(
            CEILING_DEPTH * per_token / interval * KV_QUANT_Q40 / GIB, 2
        ),
        "window": window,
        "rope_scaling": c.get("rope_scaling"),
    }


def fetch() -> None:
    try:
        from huggingface_hub import hf_hub_download
    except ImportError:
        hf_hub_download = None

    out = {"_meta": {"roster_size": len(ROSTER), "gated": GATED}}
    for name, repo in ROSTER.items():
        if name in GATED:
            entry = {"repo": repo, "source": GATED[name], "extract": None}
            try:
                pb, psrc = _params_b_from_hub(repo)
                if psrc:
                    entry["params_source"] = psrc
                if pb is not None:
                    entry["params_b"] = pb
            except Exception:
                pass
            out[name] = entry
            continue
        if hf_hub_download is None:
            out[name] = {
                "repo": repo,
                "source": "FETCH ERROR huggingface_hub not installed",
                "extract": None,
            }
            continue
        try:
            raw = json.load(open(hf_hub_download(repo, "config.json")))
            c, trail = unwrap(raw)
            extract = {k: c.get(k) for k in FETCH_FIELDS}
            entry = {
                "repo": repo,
                "source": "hub config.json" + (f" ({'/'.join(trail)})" if trail else ""),
                "extract": extract,
                "geometry": geometry(c),
            }
            try:
                pb, psrc = _params_b_from_hub(repo)
                if psrc:
                    entry["params_source"] = psrc
                if pb is not None:
                    entry["params_b"] = pb
            except Exception:
                pass
            out[name] = entry
        except ContractViolationError:
            raise
        except Exception as e:
            out[name] = {"repo": repo, "source": f"FETCH ERROR {type(e).__name__}", "extract": None}
    STORE.write_text(json.dumps(out, indent=1) + "\n")
    ok = sum(1 for v in out.values() if isinstance(v, dict) and v.get("extract"))
    print(
        f"store written: {STORE.relative_to(ROOT)}"
        f" ({ok}/{len(ROSTER)} hub extracts, {len(GATED)} gated/paper-sourced)"
    )


def unverified_repos() -> list[tuple[str, str]]:
    """Return (name, repo) pairs carrying the geometry-unverified verdict."""
    rows = []
    path = ROOT / "md" / "all_models.md"
    for line in path.read_text(encoding="utf-8").splitlines():
        if not line.startswith("|") or UNVERIFIED_VERDICT not in line:
            continue
        cells = [cell.strip() for cell in line.strip().strip("|").split("|")]
        if len(cells) < 6:
            raise ValueError(f"malformed geometry-unverified row: {line}")
        name, repo = cells[1], cells[2]
        if not name or not repo or "/" not in repo:
            raise ValueError(f"invalid geometry-unverified repo: {line}")
        rows.append((name, repo))
    if not rows:
        raise ValueError(f"no {UNVERIFIED_VERDICT} rows found")
    return rows


def fetch_unverified() -> None:
    """Fetch and derive geometry for candidates without changing the roster store."""
    try:
        from huggingface_hub import hf_hub_download
    except ImportError as exc:
        raise RuntimeError(
            "fetch-unverified requires huggingface_hub; activate the study venv"
        ) from exc

    pending = unverified_repos()
    records: list[dict[str, Any]] = []
    for name, repo in pending:
        record: dict[str, Any] = {"name": name, "repo": repo}
        try:
            config_path = hf_hub_download(repo, "config.json")
            with open(config_path, encoding="utf-8") as fh:
                raw = json.load(fh)
            config, trail = unwrap(raw)
            derived = geometry(config)
            complete = derived is not None and derived.get("window") is not None
            record.update(
                {
                    "status": "ok" if complete else "incomplete",
                    "source": "hub config.json" + (f" ({'/'.join(trail)})" if trail else ""),
                    "extract": {key: config.get(key) for key in FETCH_FIELDS},
                    "geometry": derived,
                }
            )
        except ContractViolationError:
            raise
        except Exception as exc:
            record.update(
                {
                    "status": "error",
                    "source": f"FETCH ERROR {type(exc).__name__}",
                    "extract": None,
                    "geometry": None,
                }
            )
        records.append(record)
        if record["status"] == "ok":
            ok_geometry = record["geometry"]
            _contract(
                "post",
                "registry.ok_geometry",
                isinstance(ok_geometry, dict) and ok_geometry.get("window") is not None,
                f"{repo}: ok status requires complete geometry",
            )
            assert isinstance(ok_geometry, dict)
            print(f"OK {repo} window={ok_geometry['window']} head_dim={ok_geometry['head_dim']}")
        else:
            print(f"{str(record['status']).upper()} {repo} {record['source']}")

    _contract(
        "post",
        "registry.unverified_count",
        len(records) == len(pending),
        "every pending repository must produce exactly one audit record",
    )
    counts = {
        status: sum(record["status"] == status for record in records)
        for status in ("ok", "incomplete", "error")
    }
    out = {
        "_meta": {
            "verdict": UNVERIFIED_VERDICT,
            "count": len(records),
            "ok": counts["ok"],
            "incomplete": counts["incomplete"],
            "error": counts["error"],
        },
        "models": records,
    }
    UNVERIFIED_STORE.write_text(json.dumps(out, indent=1) + "\n", encoding="utf-8")
    print(
        f"store written: {UNVERIFIED_STORE.relative_to(ROOT)} "
        f"({counts['ok']} ok, {counts['incomplete']} incomplete, {counts['error']} errors)"
    )


def check() -> int:
    store = json.loads(STORE.read_text())
    models_md = (ROOT / "md" / "models.md").read_text()
    missing, unsourced, uncounted = [], [], []
    for name in ROSTER:
        if (
            name not in models_md
            and name.replace(
                "Ministral-3-3B-Instruct-2512", "mistralai/Ministral-3-3B-Instruct-2512"
            )
            not in models_md
        ):
            missing.append(name)
    for name, v in store.items():
        if name == "_meta":
            continue
        if v.get("source", "").startswith("FETCH ERROR"):
            unsourced.append(name)
        if not v.get("params_b"):
            uncounted.append(name)
    print(
        f"store: {len(store) - 1} models; roster missing from models.md:"
        f" {missing or 'none'}; fetch errors: {unsourced or 'none'};"
        f" params not retrieved from HF: {uncounted or 'none'}"
    )
    return 1 if (missing or unsourced or uncounted) else 0


def show(name: str) -> int:
    store = json.loads(STORE.read_text())
    if name not in store:
        print(f"unknown id {name}; ids: {', '.join(k for k in store if k != '_meta')}")
        return 1
    print(json.dumps(store[name], indent=1))
    return 0


def main() -> int:
    cmd = sys.argv[1] if len(sys.argv) > 1 else "check"
    if cmd == "fetch":
        fetch()
    elif cmd == "fetch-unverified":
        fetch_unverified()
    elif cmd == "geometry":
        return show(sys.argv[2]) if len(sys.argv) > 2 else 1
    elif cmd == "check":
        return check()
    else:
        print(__doc__)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
