#!/usr/bin/env python3
"""Predict the best observed exam score from pre-benchmark metadata.

The metadata snapshot contains only Hugging Face and roster fields. Benchmark
labels are read separately and are never passed to the feature builder.
"""

from __future__ import annotations

import argparse
import concurrent.futures
import hashlib
import json
import math
import random
import re
import sys
import tempfile
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Iterable

ROOT = Path(__file__).resolve().parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from infra.hf_download import get_metadata_json

SCHEMA_VERSION = 1
DEFAULT_ROSTER = ROOT / "md" / "models.md"
DEFAULT_LEDGER = ROOT / "md" / "exhaustive.md"
DEFAULT_METADATA = ROOT / "etc" / "predictor_metadata.json"
DEFAULT_REGISTRY = ROOT / "etc" / "registry_data.json"
EPOCH = datetime(2020, 1, 1, tzinfo=timezone.utc)

RECORD_KEYS = {
    "name", "repo", "params_b", "params_source", "hf_params_b", "window",
    "window_source", "config_window", "created_at", "config_status",
    "config_error", "architecture", "metadata",
}
ARCHITECTURE_KEYS = {
    "model_type", "architectures", "max_position_embeddings",
    "num_hidden_layers", "hidden_size", "intermediate_size",
    "num_attention_heads", "num_key_value_heads", "head_dim",
    "head_dim_derived", "vocab_size", "rope_theta", "rope_theta_path",
    "rope_type", "dtype", "num_experts", "num_experts_per_tok",
    "sliding_window", "layer_counts",
}
CARD_DATA_ALLOWED = {
    "license", "pipeline_tag", "library_name", "language", "datasets", "base_model",
}
METADATA_KEYS = {
    "owner", "model_type", "architectures", "license", "pipeline_tag",
    "library_name", "language_count", "dataset_count", "base_model_present",
    "gated", "flags",
}
FORBIDDEN_KEYS = {
    "label", "labels", "score", "best_score", "quant", "quants", "kv",
    "memory", "time", "time_s", "result", "results", "benchmark",
    "downloads", "likes", "lastModified", "cardData", "model-index",
}
ARCHITECTURE_FIELDS = [
    "model_type", "architectures", "max_position_embeddings",
    "num_hidden_layers", "hidden_size", "intermediate_size",
    "num_attention_heads", "num_key_value_heads", "head_dim", "vocab_size",
    "rope_theta", "rope_type", "dtype", "num_experts",
    "num_experts_per_tok", "sliding_window", "layer_types",
]
CORE_NUMERIC = [
    "log2_params", "log2_window", "hf_creation_years", "layers",
    "log2_hidden_size", "log2_intermediate_size", "attention_heads", "kv_heads",
    "log2_vocab_size", "params_per_layer", "hidden_per_layer", "gqa_ratio",
    "ffn_ratio", "window_params_interaction", "is_multimodal", "is_moe",
    "is_gated", "architecture_missing",
]
FULL_NUMERIC = CORE_NUMERIC + [
    "log2_head_dim", "log2_rope_theta", "language_count", "dataset_count",
    "has_base_model", "has_sliding_window", "is_code", "is_reasoning",
    "is_tool_calling", "is_conversational", "is_long_context",
    "head_dim_missing", "rope_theta_missing", "conv_layer_fraction",
    "sliding_attention_fraction",
]
FEATURE_SETS = {
    "params_linear": {"numeric": ["params_b"], "categorical": []},
    "params_log": {"numeric": ["log2_params"], "categorical": []},
    "params_window": {
        "numeric": ["log2_params", "log2_window"], "categorical": [],
    },
    "core": {"numeric": CORE_NUMERIC, "categorical": ["model_type"]},
    "full": {
        "numeric": FULL_NUMERIC,
        "categorical": ["model_type", "owner", "license", "pipeline_tag", "library_name"],
    },
}
CANDIDATES = [
    {"name": "mean", "feature_set": None, "alpha": 0.0},
    {"name": "params_linear", "feature_set": "params_linear", "alpha": 1.0},
    {"name": "params_log", "feature_set": "params_log", "alpha": 1.0},
    {"name": "params_window", "feature_set": "params_window", "alpha": 1.0},
    {"name": "core_alpha_1", "feature_set": "core", "alpha": 1.0},
    {"name": "core_alpha_10", "feature_set": "core", "alpha": 10.0},
    {"name": "core_alpha_100", "feature_set": "core", "alpha": 100.0},
    {"name": "full_alpha_10", "feature_set": "full", "alpha": 10.0},
    {"name": "full_alpha_100", "feature_set": "full", "alpha": 100.0},
]


class PredictorError(RuntimeError):
    """An input or prediction error with an actionable message."""


class ContractViolation(PredictorError):
    """A violated predictor invariant."""


def require(condition: bool, message: str) -> None:
    if not condition:
        raise ContractViolation(message)


def is_number(value: Any) -> bool:
    return (
        isinstance(value, (int, float))
        and not isinstance(value, bool)
        and math.isfinite(float(value))
    )


def number_or_none(value: Any) -> float | None:
    return float(value) if is_number(value) else None


def bool_or_none(value: Any) -> float | None:
    if isinstance(value, bool):
        return float(value)
    return number_or_none(value)


def gated_flag(value: Any) -> bool | None:
    if value is None:
        return None
    if isinstance(value, bool):
        return value
    if is_number(value):
        return bool(value)
    text = str(value).strip().lower()
    if text in {"1", "true", "yes", "y", "manual", "auto"}:
        return True
    if text in {"0", "false", "no", "n"}:
        return False
    return None


def safe_log2(value: Any) -> float | None:
    number = number_or_none(value)
    return math.log2(number) if number is not None and number > 0 else None


def safe_exp2(value: float) -> float:
    return math.exp2(max(-1022.0, min(1023.0, value)))


def parse_date(value: Any) -> datetime | None:
    if not isinstance(value, str) or not value:
        return None
    try:
        parsed = datetime.fromisoformat(value.replace("Z", "+00:00"))
    except ValueError:
        return None
    if parsed.tzinfo is None:
        parsed = parsed.replace(tzinfo=timezone.utc)
    return parsed.astimezone(timezone.utc)


def sha256_json(value: Any) -> str:
    encoded = json.dumps(value, sort_keys=True, separators=(",", ":")).encode()
    return hashlib.sha256(encoded).hexdigest()


def read_json(path: Path) -> Any:
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError) as error:
        raise PredictorError(f"cannot read JSON {path}: {error}") from error


def write_json_atomic(path: Path, value: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    encoded = json.dumps(value, indent=2, ensure_ascii=False, sort_keys=True) + "\n"
    with tempfile.NamedTemporaryFile(
        "w", encoding="utf-8", dir=path.parent, prefix=path.name + ".",
        suffix=".tmp", delete=False,
    ) as handle:
        temporary = Path(handle.name)
        handle.write(encoded)
        handle.flush()
    temporary.replace(path)


def parse_markdown_rows(path: Path, heading: str, expected_columns: int) -> list[list[str]]:
    lines = path.read_text(encoding="utf-8").splitlines()
    active = False
    rows: list[list[str]] = []
    for line in lines:
        if line.startswith(heading):
            active = True
            continue
        if not active:
            continue
        if line.startswith("## ") and not line.startswith(heading):
            break
        if not line.startswith("|"):
            continue
        cells = [cell.strip() for cell in line.strip().strip("|").split("|")]
        if len(cells) != expected_columns:
            continue
        if cells[0] in {"model", "model name", "params (B)"}:
            continue
        if cells and set(cells[0]) == {"-"}:
            continue
        rows.append(cells)
    return rows


def read_roster(path: Path = DEFAULT_ROSTER) -> list[dict[str, Any]]:
    rows = parse_markdown_rows(path, "| model name", 8)
    roster: list[dict[str, Any]] = []
    for cells in rows:
        try:
            params = float(cells[1].replace(",", ""))
            window = int(cells[3].replace(",", ""))
        except ValueError as error:
            raise PredictorError(f"invalid roster row in {path}: {cells}") from error
        roster.append({
            "name": cells[0], "params_b": params, "window": window,
            "repo": cells[4], "gated": cells[5], "paper": cells[6],
            "evidence": cells[7],
        })
    require(bool(roster), f"no roster rows found in {path}")
    require(len({row["name"] for row in roster}) == len(roster), "duplicate roster model")
    require(len({row["repo"] for row in roster}) == len(roster), "duplicate roster repo")
    for row in roster:
        require(row["params_b"] > 0 and row["window"] > 0, f"invalid roster values: {row}")
    return roster


def read_labels(path: Path = DEFAULT_LEDGER) -> dict[str, int | None]:
    rows = parse_markdown_rows(path, "## the per-model best", 5)
    labels: dict[str, int | None] = {}
    for cells in rows:
        name = cells[0]
        require(name not in labels, f"duplicate ledger label for {name}")
        if cells[1] == "-":
            labels[name] = None
            continue
        if not re.fullmatch(r"-?\d+", cells[1]):
            raise PredictorError(f"invalid label for {name}: {cells[1]}")
        labels[name] = int(cells[1])
    require(bool(labels), f"no per-model labels found in {path}")
    return labels


def validate_record(record: Any, require_core: bool = True) -> None:
    require(isinstance(record, dict), "metadata record must be an object")
    require(set(record) <= RECORD_KEYS, f"unexpected metadata keys: {set(record) - RECORD_KEYS}")
    require(not (set(record) & FORBIDDEN_KEYS), "benchmark-derived metadata key found")
    require(isinstance(record.get("name"), str) and record["name"], "record name is required")
    require(isinstance(record.get("repo"), str) and "/" in record["repo"], "record repo is required")
    architecture = record.get("architecture")
    metadata = record.get("metadata")
    require(isinstance(architecture, dict), f"architecture missing for {record.get('name')}")
    require(isinstance(metadata, dict), f"metadata missing for {record.get('name')}")
    require(set(architecture) <= ARCHITECTURE_KEYS, "unexpected architecture key")
    require(set(metadata) <= METADATA_KEYS, "unexpected metadata field")
    require(not (set(architecture) & FORBIDDEN_KEYS), "forbidden architecture key")
    require(not (set(metadata) & FORBIDDEN_KEYS), "forbidden metadata key")
    if require_core:
        require(is_number(record.get("params_b")) and record["params_b"] > 0,
                f"positive params_b required for {record['name']}")
        require(is_number(record.get("window")) and record["window"] > 0,
                f"positive window required for {record['name']}")


def read_snapshot(path: Path = DEFAULT_METADATA) -> tuple[dict[str, Any], list[dict[str, Any]]]:
    document = read_json(path)
    require(isinstance(document, dict), "metadata snapshot must be an object")
    require(document.get("_meta", {}).get("schema_version") == SCHEMA_VERSION,
            "unsupported metadata snapshot schema")
    records = document.get("models")
    require(isinstance(records, list), "metadata snapshot models must be a list")
    require(bool(records), "metadata snapshot has no models")
    for record in records:
        validate_record(record)
    require(len({record["name"] for record in records}) == len(records),
            "duplicate metadata model name")
    require(len({record["repo"] for record in records}) == len(records),
            "duplicate metadata repo")
    return document["_meta"], records


def unwrap_config(config: Any) -> dict[str, Any]:
    current = config if isinstance(config, dict) else {}
    for _ in range(10):
        if not isinstance(current, dict):
            return {}
        if any(current.get(key) is not None for key in (
            "max_position_embeddings", "num_hidden_layers", "hidden_size",
        )):
            return current
        nested = current.get("text_config") or current.get("language_model")
        if not isinstance(nested, dict):
            return current
        current = nested
    return current if isinstance(current, dict) else {}


def first_value(sources: Iterable[dict[str, Any]], key: str) -> Any:
    for source in sources:
        if isinstance(source, dict) and source.get(key) is not None:
            return source[key]
    return None


def find_rope_theta(config: Any, path: str = "") -> tuple[float | None, str | None]:
    if not isinstance(config, dict):
        return None, None
    direct = number_or_none(config.get("rope_theta"))
    if direct is not None:
        return direct, path or "rope_theta"
    parameters = config.get("rope_parameters")
    if isinstance(parameters, dict):
        direct = number_or_none(parameters.get("rope_theta"))
        if direct is not None:
            return direct, (path + "." if path else "") + "rope_parameters.rope_theta"
        for key in ("full_attention", "default", "sliding_attention"):
            value, found_path = find_rope_theta(parameters.get(key), key)
            if value is not None:
                return value, (path + "." if path else "") + "rope_parameters." + str(found_path)
    return None, None


def layer_counts(layer_types: Any) -> dict[str, int]:
    if not isinstance(layer_types, list):
        return {}
    counts = Counter(str(value).lower() for value in layer_types)
    return {
        "total": len(layer_types),
        "attention": counts.get("attention", 0) + counts.get("full_attention", 0),
        "conv": counts.get("conv", 0),
        "sliding_attention": counts.get("sliding_attention", 0),
        "full_attention": counts.get("full_attention", 0),
        "linear_attention": counts.get("linear_attention", 0),
    }


def count_metadata(value: Any) -> int | None:
    if value is None:
        return None
    if isinstance(value, list):
        return len(value)
    if isinstance(value, str):
        return 1 if value else 0
    return None


def tag_license(tags: list[str]) -> str | None:
    for tag in tags:
        if tag.startswith("license:"):
            return tag.split(":", 1)[1]
    return None


def metadata_flags(tags: list[str], pipeline_tag: Any, architectures: Any) -> dict[str, bool]:
    lowered = [tag.lower() for tag in tags]
    architecture_text = " ".join(architectures or []).lower()
    pipeline = str(pipeline_tag or "").lower()
    multimodal = pipeline not in {"", "text-generation"} or any(
        word in " ".join(lowered) or word in architecture_text
        for word in ("image", "video", "audio", "any-to-any", "multimodal")
    )
    return {
        "conversational": any("conversational" in tag or tag == "chat" for tag in lowered),
        "code": any("code" in tag for tag in lowered),
        "reasoning": any("reasoning" in tag or "thinking" in tag for tag in lowered),
        "tool_calling": any("tool" in tag or "function-calling" in tag for tag in lowered),
        "multimodal": multimodal,
        "long_context": any("long-context" in tag or "long_context" in tag for tag in lowered),
    }


def build_record(
    roster_row: dict[str, Any],
    api: dict[str, Any],
    raw_config: dict[str, Any] | None,
    registry_entry: dict[str, Any] | None,
    config_error: str | None = None,
    api_error: str | None = None,
) -> dict[str, Any]:
    repo = roster_row["repo"]
    api_config = api.get("config") if isinstance(api.get("config"), dict) else {}
    raw_unwrapped = unwrap_config(raw_config)
    registry_extract = (registry_entry or {}).get("extract") or {}
    sources = [raw_unwrapped, raw_config or {}, registry_extract, api_config]
    architecture: dict[str, Any] = {}
    for key in ARCHITECTURE_FIELDS:
        if key == "layer_types":
            continue
        value = first_value(sources, key)
        if value is not None:
            architecture[key] = value
    if not architecture.get("architectures"):
        architectures = first_value([raw_config or {}, api_config, registry_extract], "architectures")
        if architectures is not None:
            architecture["architectures"] = architectures
    if not architecture.get("model_type"):
        architecture["model_type"] = first_value([raw_unwrapped, registry_extract, api_config], "model_type")
    layer_types = first_value(sources, "layer_types")
    counts = layer_counts(layer_types)
    if counts:
        architecture["layer_counts"] = counts
    rope_theta, rope_path = find_rope_theta(raw_unwrapped)
    if rope_theta is None:
        rope_theta, rope_path = find_rope_theta(registry_extract)
    if rope_theta is not None:
        architecture["rope_theta"] = rope_theta
        architecture["rope_theta_path"] = rope_path
    elif architecture.get("rope_theta") is not None:
        architecture["rope_theta_path"] = "config.rope_theta"
    head_dim = number_or_none(architecture.get("head_dim"))
    hidden = number_or_none(architecture.get("hidden_size"))
    heads = number_or_none(architecture.get("num_attention_heads"))
    if head_dim is None and hidden is not None and heads:
        architecture["head_dim"] = hidden / heads
        architecture["head_dim_derived"] = True
    elif head_dim is not None:
        architecture["head_dim_derived"] = False
    safetensors = api.get("safetensors") if isinstance(api.get("safetensors"), dict) else {}
    hf_total = number_or_none(safetensors.get("total"))
    hf_params = hf_total / 1e9 if hf_total is not None else None
    roster_params = number_or_none(roster_row.get("params_b"))
    params = roster_params if roster_params is not None else hf_params
    if params is None:
        params = number_or_none(registry_extract.get("params_b"))
    roster_window = number_or_none(roster_row.get("window"))
    config_window = number_or_none(architecture.get("max_position_embeddings"))
    window = roster_window if roster_window is not None else config_window
    if window is None:
        window = number_or_none(registry_extract.get("window"))
    card_data = api.get("cardData") if isinstance(api.get("cardData"), dict) else {}
    card = {key: card_data[key] for key in CARD_DATA_ALLOWED if key in card_data}
    tags = api.get("tags") if isinstance(api.get("tags"), list) else []
    tags = [str(tag) for tag in tags]
    architectures = architecture.get("architectures") or api_config.get("architectures") or []
    if not isinstance(architectures, list):
        architectures = [str(architectures)]
    license_value = card.get("license") or tag_license(tags)
    base_model = card.get("base_model") if "base_model" in card else None
    metadata = {
        "owner": repo.split("/", 1)[0].lower(),
        "model_type": architecture.get("model_type") or api_config.get("model_type"),
        "architectures": architectures,
        "license": license_value,
        "pipeline_tag": api.get("pipeline_tag") or card.get("pipeline_tag"),
        "library_name": api.get("library_name") or card.get("library_name"),
        "language_count": count_metadata(card.get("language")),
        "dataset_count": count_metadata(card.get("datasets")),
        "base_model_present": bool(base_model) if base_model is not None else None,
        "gated": api.get("gated") if "gated" in api else roster_row.get("gated"),
        "flags": metadata_flags(tags, api.get("pipeline_tag"), architectures),
    }
    errors = [error for error in (api_error, config_error) if error]
    record = {
        "name": roster_row.get("name") or repo,
        "repo": repo,
        "params_b": params,
        "params_source": "md/models.md" if roster_params is not None else "huggingface/api",
        "hf_params_b": hf_params,
        "window": window,
        "window_source": "md/models.md" if roster_window is not None else "config.json",
        "config_window": config_window,
        "created_at": api.get("createdAt"),
        "config_status": "ok" if raw_config else ("registry" if registry_extract else "unavailable"),
        "config_error": "; ".join(errors) if errors else None,
        "architecture": architecture,
        "metadata": metadata,
    }
    validate_record(record, require_core=False)
    return record


def fetch_record(
    roster_row: dict[str, Any],
    registry_entry: dict[str, Any] | None,
    timeout: int,
) -> dict[str, Any]:
    repo = roster_row["repo"]
    api: dict[str, Any] = {}
    raw_config: dict[str, Any] | None = None
    api_error = None
    config_error = None
    try:
        api = get_metadata_json(f"https://huggingface.co/api/models/{repo}", timeout)
        if not isinstance(api, dict):
            raise PredictorError("model API response is not an object")
    except Exception as error:
        api_error = f"API: {error}"
    try:
        raw_config = get_metadata_json(
            f"https://huggingface.co/{repo}/raw/main/config.json", timeout,
        )
        if not isinstance(raw_config, dict):
            raise PredictorError("config response is not an object")
    except Exception as error:
        config_error = f"config: {error}"
    return build_record(roster_row, api, raw_config, registry_entry, config_error, api_error)


def refresh_metadata(args: argparse.Namespace) -> None:
    roster = read_roster(args.roster)
    registry = read_json(args.registry) if args.registry.exists() else {}
    existing = {}
    if args.output.exists():
        try:
            _meta, old_records = read_snapshot(args.output)
            existing = {record["repo"]: record for record in old_records}
        except PredictorError:
            existing = {}
    with concurrent.futures.ThreadPoolExecutor(max_workers=args.workers) as pool:
        futures = [
            pool.submit(fetch_record, row, registry.get(row["name"]), args.timeout)
            for row in roster
        ]
        records = [future.result() for future in futures]
    for record in records:
        old = existing.get(record["repo"])
        if old and record["config_status"] == "unavailable":
            record["architecture"] = old["architecture"]
            record["config_status"] = "stale"
            record["config_error"] = record["config_error"] or "using previous snapshot"
        validate_record(record, require_core=False)
    unavailable = [record["name"] for record in records if record["config_status"] == "unavailable"]
    document = {
        "_meta": {
            "schema_version": SCHEMA_VERSION,
            "fetched_at": datetime.now(timezone.utc).isoformat(),
            "source": "Hugging Face public API and config.json; md/models.md; registry fallback",
            "feature_policy": "pre_benchmark_metadata_only",
            "excluded_fields": sorted(FORBIDDEN_KEYS),
            "roster_sha256": sha256_json(roster),
            "notes": [
                "Labels are stored separately in md/exhaustive.md and are never metadata features.",
                "Current HF metadata can postdate older benchmark labels; freeze before prospective runs.",
                "No downloads, likes, lastModified, model-card metrics, quant, KV, memory, or timing fields.",
                "cardData is whitelisted to license, pipeline, library, language, datasets, and base_model only.",
            ],
            "config_unavailable": unavailable,
        },
        "models": records,
    }
    write_json_atomic(args.output, document)
    print(f"wrote {args.output} ({len(records)} models; {len(unavailable)} without public config)")
    for name in unavailable:
        print(f"  config unavailable: {name}")


def feature_dict(record: dict[str, Any]) -> dict[str, dict[str, Any]]:
    validate_record(record, require_core=False)
    architecture = record["architecture"]
    metadata = record["metadata"]
    flags = metadata.get("flags") or {}
    params = number_or_none(record.get("params_b"))
    window = number_or_none(record.get("window"))
    layers = number_or_none(architecture.get("num_hidden_layers"))
    hidden = number_or_none(architecture.get("hidden_size"))
    intermediate = number_or_none(architecture.get("intermediate_size"))
    heads = number_or_none(architecture.get("num_attention_heads"))
    kv_heads = number_or_none(architecture.get("num_key_value_heads"))
    head_dim = number_or_none(architecture.get("head_dim"))
    vocab = number_or_none(architecture.get("vocab_size"))
    rope_theta = number_or_none(architecture.get("rope_theta"))
    created = parse_date(record.get("created_at"))
    hf_creation_years = (created - EPOCH).total_seconds() / (365.25 * 86400) if created else None
    log_params = safe_log2(params)
    log_window = safe_log2(window)
    counts = architecture.get("layer_counts") or {}
    total_layers = number_or_none(counts.get("total"))
    conv_layers = number_or_none(counts.get("conv"))
    sliding_layers = number_or_none(counts.get("sliding_attention"))
    model_type = str(architecture.get("model_type") or metadata.get("model_type") or "")
    num_experts = number_or_none(architecture.get("num_experts"))
    is_moe = None
    if num_experts is not None or "moe" in model_type.lower():
        is_moe = float(bool(num_experts and num_experts > 1) or "moe" in model_type.lower())
    sliding_window = architecture.get("sliding_window")
    numeric = {
        "params_b": params,
        "log2_params": log_params,
        "log2_window": log_window,
        "hf_creation_years": hf_creation_years,
        "layers": layers,
        "hidden_size": hidden,
        "intermediate_size": intermediate,
        "attention_heads": heads,
        "kv_heads": kv_heads,
        "head_dim": head_dim,
        "vocab_size": vocab,
        "rope_theta": rope_theta,
        "log2_hidden_size": safe_log2(hidden),
        "log2_intermediate_size": safe_log2(intermediate),
        "log2_head_dim": safe_log2(head_dim),
        "log2_vocab_size": safe_log2(vocab),
        "log2_rope_theta": safe_log2(rope_theta),
        "params_per_layer": params / layers if params is not None and layers else None,
        "hidden_per_layer": hidden / layers if hidden is not None and layers else None,
        "gqa_ratio": heads / kv_heads if heads is not None and kv_heads else None,
        "ffn_ratio": intermediate / hidden if intermediate is not None and hidden else None,
        "window_params_interaction": (
            log_window * log_params if log_window is not None and log_params is not None else None
        ),
        "language_count": number_or_none(metadata.get("language_count")),
        "dataset_count": number_or_none(metadata.get("dataset_count")),
        "has_base_model": bool_or_none(metadata.get("base_model_present")),
        "has_sliding_window": (
            1.0 if sliding_window is not None
            else 0.0 if record.get("config_status") == "ok"
            else None
        ),
        "is_multimodal": bool_or_none(flags.get("multimodal")),
        "is_moe": is_moe,
        "is_gated": (
            float(gated_flag(metadata.get("gated")))
            if gated_flag(metadata.get("gated")) is not None else None
        ),
        "is_code": bool_or_none(flags.get("code")),
        "is_reasoning": bool_or_none(flags.get("reasoning")),
        "is_tool_calling": bool_or_none(flags.get("tool_calling")),
        "is_conversational": bool_or_none(flags.get("conversational")),
        "is_long_context": bool_or_none(flags.get("long_context")),
        "architecture_missing": float(layers is None or hidden is None),
        "head_dim_missing": float(head_dim is None),
        "rope_theta_missing": float(rope_theta is None),
        "conv_layer_fraction": conv_layers / total_layers if conv_layers is not None and total_layers else None,
        "sliding_attention_fraction": (
            sliding_layers / total_layers if sliding_layers is not None and total_layers else None
        ),
    }
    categorical = {
        "model_type": architecture.get("model_type") or metadata.get("model_type"),
        "owner": metadata.get("owner"),
        "license": metadata.get("license"),
        "pipeline_tag": metadata.get("pipeline_tag"),
        "library_name": metadata.get("library_name"),
    }
    require(not (set(numeric) & FORBIDDEN_KEYS), "forbidden numeric feature")
    require(not (set(categorical) & FORBIDDEN_KEYS), "forbidden categorical feature")
    return {"numeric": numeric, "categorical": categorical}


def make_training_rows(records: list[dict[str, Any]], labels: dict[str, int | None]) -> list[dict[str, Any]]:
    rows = []
    for record in records:
        require(record["name"] in labels, f"missing ledger label row for {record['name']}")
        label = labels[record["name"]]
        if label is None or label < 0:
            continue
        rows.append({"record": record, "label": float(label), "features": feature_dict(record)})
    require(len(rows) >= 8, "at least eight nonnegative labels are required")
    return rows


def median(values: list[float]) -> float:
    ordered = sorted(values)
    middle = len(ordered) // 2
    if len(ordered) % 2:
        return ordered[middle]
    return (ordered[middle - 1] + ordered[middle]) / 2


def quantile(values: list[float], probability: float) -> float:
    require(bool(values), "cannot take quantile of empty values")
    ordered = sorted(values)
    position = (len(ordered) - 1) * probability
    lower = int(math.floor(position))
    upper = int(math.ceil(position))
    fraction = position - lower
    return ordered[lower] * (1 - fraction) + ordered[upper] * fraction


class FeatureBuilder:
    """Fit imputation, scaling, and categorical levels on training rows only."""

    def __init__(self, feature_set: str):
        require(feature_set in FEATURE_SETS, f"unknown feature set {feature_set}")
        self.feature_set = feature_set
        self.numeric_names = FEATURE_SETS[feature_set]["numeric"]
        self.categorical_names = FEATURE_SETS[feature_set]["categorical"]
        self.numeric_stats: dict[str, dict[str, float]] = {}
        self.clip_numeric = feature_set in {"core", "full"}
        self.missing_indicators: list[str] = []
        self.category_levels: dict[str, list[str]] = {}

    @staticmethod
    def category(value: Any) -> str:
        return str(value).strip().lower() if value is not None and str(value).strip() else "__MISSING__"

    def fit(self, rows: list[dict[str, Any]]) -> None:
        for name in self.numeric_names:
            values = [number_or_none(row["features"]["numeric"].get(name)) for row in rows]
            observed = [value for value in values if value is not None]
            fill = median(observed) if observed else 0.0
            imputed = [value if value is not None else fill for value in values]
            mean = sum(imputed) / len(imputed)
            variance = sum((value - mean) ** 2 for value in imputed) / len(imputed)
            self.numeric_stats[name] = {
                "fill": fill, "mean": mean, "scale": math.sqrt(variance) or 1.0,
                "minimum": min(observed) if observed else fill,
                "maximum": max(observed) if observed else fill,
            }
            if len(observed) < len(values):
                self.missing_indicators.append(name)
        for name in self.categorical_names:
            counts = Counter(self.category(row["features"]["categorical"].get(name)) for row in rows)
            levels = [value for value, _count in counts.most_common(8)]
            if "__UNKNOWN__" not in levels:
                levels.append("__UNKNOWN__")
            self.category_levels[name] = levels

    def transform(self, row: dict[str, Any]) -> list[float]:
        features = row.get("features") or feature_dict(row["record"])
        values: list[float] = [1.0]
        for name in self.numeric_names:
            stat = self.numeric_stats[name]
            value = number_or_none(features["numeric"].get(name))
            missing = value is None
            value = stat["fill"] if missing else value
            scaled = (value - stat["mean"]) / stat["scale"]
            if self.clip_numeric:
                lower = (stat["minimum"] - stat["mean"]) / stat["scale"]
                upper = (stat["maximum"] - stat["mean"]) / stat["scale"]
                scaled = min(upper, max(lower, scaled))
            values.append(scaled)
        for name in self.missing_indicators:
            values.append(float(number_or_none(features["numeric"].get(name)) is None))
        for name in self.categorical_names:
            category = self.category(features["categorical"].get(name))
            levels = self.category_levels[name]
            if category not in levels:
                category = "__UNKNOWN__"
            values.extend(float(category == level) for level in levels)
        return values


def solve_linear(matrix: list[list[float]], vector: list[float]) -> list[float]:
    size = len(vector)
    augmented = [list(matrix[row]) + [vector[row]] for row in range(size)]
    for column in range(size):
        pivot = max(range(column, size), key=lambda row: abs(augmented[row][column]))
        require(abs(augmented[pivot][column]) > 1e-10, "singular ridge matrix")
        augmented[column], augmented[pivot] = augmented[pivot], augmented[column]
        divisor = augmented[column][column]
        for row in range(column + 1, size):
            factor = augmented[row][column] / divisor
            if factor == 0:
                continue
            for index in range(column, size + 1):
                augmented[row][index] -= factor * augmented[column][index]
    solution = [0.0] * size
    for row in range(size - 1, -1, -1):
        remainder = sum(augmented[row][column] * solution[column] for column in range(row + 1, size))
        solution[row] = (augmented[row][size] - remainder) / augmented[row][row]
    return solution


def fit_candidate(rows: list[dict[str, Any]], candidate: dict[str, Any]) -> dict[str, Any]:
    require(bool(rows), "cannot fit an empty training set")
    if candidate["feature_set"] is None:
        return {"candidate": candidate, "kind": "mean", "value": sum(row["label"] for row in rows) / len(rows)}
    builder = FeatureBuilder(candidate["feature_set"])
    builder.fit(rows)
    matrix = [builder.transform(row) for row in rows]
    labels = [row["label"] for row in rows]
    width = len(matrix[0])
    alpha = float(candidate["alpha"])
    gram = [[0.0] * width for _ in range(width)]
    rhs = [0.0] * width
    for vector, label in zip(matrix, labels):
        for left in range(width):
            rhs[left] += vector[left] * label
            for right in range(left, width):
                gram[left][right] += vector[left] * vector[right]
    for left in range(width):
        for right in range(left):
            gram[left][right] = gram[right][left]
        if left > 0:
            gram[left][left] += alpha
    coefficients = solve_linear(gram, rhs)
    return {"candidate": candidate, "kind": "ridge", "builder": builder, "coefficients": coefficients}


def predict_candidate(model: dict[str, Any], row: dict[str, Any]) -> float:
    if model["kind"] == "mean":
        prediction = model["value"]
    else:
        vector = model["builder"].transform(row)
        prediction = sum(a * b for a, b in zip(model["coefficients"], vector))
    require(math.isfinite(prediction), "non-finite prediction")
    return max(0.0, prediction)


def candidate_name(candidate: dict[str, Any]) -> str:
    return candidate["name"]


def fold_indices(rows: list[dict[str, Any]], folds: int, seed: int = 1729) -> list[int]:
    indices = list(range(len(rows)))
    random.Random(seed).shuffle(indices)
    assignments = [0] * len(rows)
    for position, index in enumerate(indices):
        assignments[index] = position % folds
    return assignments


def select_candidate(rows: list[dict[str, Any]], folds: int = 3) -> dict[str, Any]:
    require(len(rows) >= 6, "at least six rows are needed for model selection")
    folds = max(2, min(folds, len(rows)))
    assignments = fold_indices(rows, folds)
    outcomes: list[dict[str, Any]] = []
    for candidate in CANDIDATES:
        predictions: list[tuple[int, float, float]] = []
        for fold in range(folds):
            training = [row for index, row in enumerate(rows) if assignments[index] != fold]
            validation = [row for index, row in enumerate(rows) if assignments[index] == fold]
            if not training or not validation:
                continue
            model = fit_candidate(training, candidate)
            for index, row in enumerate(rows):
                if assignments[index] == fold:
                    predictions.append((index, row["label"], predict_candidate(model, row)))
        require(len(predictions) == len(rows), f"incomplete CV for {candidate_name(candidate)}")
        errors = [abs(actual - predicted) for _index, actual, predicted in predictions]
        mae = sum(errors) / len(errors)
        variance = sum((error - mae) ** 2 for error in errors) / max(1, len(errors) - 1)
        standard_error = math.sqrt(variance / len(errors))
        outcomes.append({
            "candidate": candidate, "mae": mae, "standard_error": standard_error,
            "predictions": predictions,
        })
    best = min(enumerate(outcomes), key=lambda pair: (pair[1]["mae"], pair[0]))[1]
    threshold = best["mae"] + best["standard_error"]
    chosen = next((outcome for outcome in outcomes[1:] if outcome["mae"] <= threshold), best)
    residuals = [actual - predicted for _index, actual, predicted in chosen["predictions"]]
    return {
        "candidate": chosen["candidate"], "inner_mae": chosen["mae"],
        "selection_rule": "simplest informative candidate within one standard error; mean is fallback",
        "best_inner_mae": best["mae"], "selection_threshold": threshold,
        "residuals": residuals,
        "interval_low_residual": quantile(residuals, 0.10),
        "interval_high_residual": quantile(residuals, 0.90),
        "candidate_mae": {candidate_name(outcome["candidate"]): outcome["mae"] for outcome in outcomes},
        "candidate_standard_error": {
            candidate_name(outcome["candidate"]): outcome["standard_error"] for outcome in outcomes
        },
    }


def prediction_record(row: dict[str, Any], prediction: float, selection: dict[str, Any] | None = None) -> dict[str, Any]:
    result = {
        "model": row["record"]["name"], "actual_score": row["label"],
        "predicted_score": prediction,
        "absolute_error": abs(row["label"] - prediction),
    }
    if selection is not None:
        low = max(0.0, prediction + selection["interval_low_residual"])
        high = max(low, prediction + selection["interval_high_residual"])
        result.update({
            "interval_low": low, "interval_high": high,
            "interval_covered": low <= row["label"] <= high,
            "selected_candidate": candidate_name(selection["candidate"]),
        })
    return result


def metrics(predictions: list[dict[str, Any]]) -> dict[str, Any]:
    require(bool(predictions), "no predictions to score")
    errors = [item["predicted_score"] - item["actual_score"] for item in predictions]
    absolute = [abs(error) for error in errors]
    actual_d = [safe_exp2(item["actual_score"]) for item in predictions]
    predicted_d = [safe_exp2(item["predicted_score"]) for item in predictions]
    difficulty_errors = [predicted - actual for actual, predicted in zip(actual_d, predicted_d)]
    result = {
        "n": len(predictions),
        "score_mae": sum(absolute) / len(absolute),
        "score_rmse": math.sqrt(sum(error * error for error in errors) / len(errors)),
        "score_median_ae": median(absolute),
        "score_bias": sum(errors) / len(errors),
        "within_1_level": sum(error <= 1.0 for error in absolute) / len(absolute),
        "within_2_levels": sum(error <= 2.0 for error in absolute) / len(absolute),
        "difficulty_mae": sum(abs(error) for error in difficulty_errors) / len(errors),
        "difficulty_median_ae": median([abs(error) for error in difficulty_errors]),
        "difficulty_rmse": math.sqrt(sum(error * error for error in difficulty_errors) / len(errors)),
    }
    covered = [item["interval_covered"] for item in predictions if "interval_covered" in item]
    if covered:
        result["interval_coverage"] = sum(covered) / len(covered)
        result["interval_mean_width"] = sum(
            item["interval_high"] - item["interval_low"]
            for item in predictions if "interval_low" in item
        ) / len(covered)
    return result


def baseline_predictions(train: list[dict[str, Any]], test: list[dict[str, Any]]) -> dict[str, list[dict[str, Any]]]:
    names = {"mean", "params_linear", "params_log", "params_window"}
    output = {}
    for candidate in CANDIDATES:
        if candidate["name"] not in names:
            continue
        model = fit_candidate(train, candidate)
        output[candidate["name"]] = [
            prediction_record(row, predict_candidate(model, row)) for row in test
        ]
    return output


def run_loo(rows: list[dict[str, Any]]) -> dict[str, Any]:
    predictions = []
    baselines: dict[str, list[dict[str, Any]]] = {"mean": [], "params_linear": [], "params_log": [], "params_window": []}
    selections = Counter()
    for index, test_row in enumerate(rows):
        train = rows[:index] + rows[index + 1:]
        selection = select_candidate(train, folds=3)
        model = fit_candidate(train, selection["candidate"])
        predictions.append(prediction_record(test_row, predict_candidate(model, test_row), selection))
        selections[candidate_name(selection["candidate"])] += 1
        baseline = baseline_predictions(train, [test_row])
        for name in baselines:
            baselines[name].extend(baseline[name])
    return {
        "scheme": "leave_one_out", "metrics": metrics(predictions),
        "baselines": {name: metrics(values) for name, values in baselines.items()},
        "selections": dict(selections), "predictions": predictions,
    }


def run_forward(rows: list[dict[str, Any]], initial: int = 20) -> dict[str, Any]:
    ordered = sorted(rows, key=lambda row: (
        parse_date(row["record"].get("created_at")) or datetime.max.replace(tzinfo=timezone.utc),
        row["record"]["name"],
    ))
    require(initial >= 6, "forward backtest needs at least six initial training rows")
    require(len(ordered) > initial + 2, "not enough rows for forward backtest")
    predictions = []
    baselines: dict[str, list[dict[str, Any]]] = {"mean": [], "params_linear": [], "params_log": [], "params_window": []}
    selections = Counter()
    for index in range(initial, len(ordered)):
        train = ordered[:index]
        test_row = ordered[index]
        selection = select_candidate(train, folds=3)
        model = fit_candidate(train, selection["candidate"])
        predictions.append(prediction_record(test_row, predict_candidate(model, test_row), selection))
        selections[candidate_name(selection["candidate"])] += 1
        baseline = baseline_predictions(train, [test_row])
        for name in baselines:
            baselines[name].extend(baseline[name])
    return {
        "scheme": "forward_by_hf_creation_date", "initial_train": initial,
        "metrics": metrics(predictions),
        "baselines": {name: metrics(values) for name, values in baselines.items()},
        "selections": dict(selections), "predictions": predictions,
    }


def run_owner_holdout(rows: list[dict[str, Any]]) -> dict[str, Any]:
    groups: dict[str, list[dict[str, Any]]] = {}
    for row in rows:
        owner = row["record"]["metadata"].get("owner") or "__UNKNOWN__"
        groups.setdefault(owner, []).append(row)
    predictions = []
    baselines: dict[str, list[dict[str, Any]]] = {"mean": [], "params_linear": [], "params_log": [], "params_window": []}
    selections = Counter()
    skipped = []
    for owner, test in sorted(groups.items()):
        train = [
            row for row in rows
            if (row["record"]["metadata"].get("owner") or "__UNKNOWN__") != owner
        ]
        if len(train) < 12:
            skipped.append({"owner": owner, "reason": "fewer than 12 training rows"})
            continue
        selection = select_candidate(train, folds=3)
        model = fit_candidate(train, selection["candidate"])
        for test_row in test:
            predictions.append(prediction_record(test_row, predict_candidate(model, test_row), selection))
        selections[candidate_name(selection["candidate"])] += 1
        baseline = baseline_predictions(train, test)
        for name in baselines:
            baselines[name].extend(baseline[name])
    require(bool(predictions), "no owner holdout predictions")
    return {
        "scheme": "leave_one_owner_out", "metrics": metrics(predictions),
        "baselines": {name: metrics(values) for name, values in baselines.items()},
        "selections": dict(selections), "skipped": skipped, "predictions": predictions,
    }


def coverage_report(records: list[dict[str, Any]]) -> dict[str, Any]:
    fields = [
        "num_hidden_layers", "hidden_size", "intermediate_size",
        "num_attention_heads", "num_key_value_heads", "head_dim", "vocab_size",
        "rope_theta",
    ]
    coverage = {}
    for field in fields:
        coverage[field] = sum(
            number_or_none(record["architecture"].get(field)) is not None for record in records
        )
    return {
        "models": len(records),
        "architecture_field_coverage": coverage,
        "config_unavailable": [
            record["name"] for record in records if record["config_status"] == "unavailable"
        ],
        "params_fallback": [
            record["name"] for record in records if record["params_source"] != "md/models.md"
        ],
    }


def backtest(args: argparse.Namespace) -> None:
    _meta, records = read_snapshot(args.metadata)
    labels = read_labels(args.ledger)
    rows = make_training_rows(records, labels)
    report = {
        "_meta": {
            "schema_version": SCHEMA_VERSION,
            "created_at": datetime.now(timezone.utc).isoformat(),
            "metadata_sha256": sha256_json(records), "labels_sha256": sha256_json(labels),
            "target": "highest observed score across tested quant/KV cells; not a theoretical maximum",
            "primary_metric": "score MAE; difficulty metrics are secondary and frontier-sensitive",
            "validation_caveat": (
                "Retrospective metadata may postdate older labels. Freeze metadata before prospective runs."
            ),
            "coverage": coverage_report(records),
            "labeled_rows": len(rows),
            "excluded_labels": {
                "unmeasured": sum(value is None for value in labels.values()),
                "negative": sum(value is not None and value < 0 for value in labels.values()),
            },
        },
        "schemes": {},
    }
    schemes = {
        "loo": lambda: run_loo(rows),
        "forward": lambda: run_forward(rows, args.initial_train),
        "owner": lambda: run_owner_holdout(rows),
    }
    selected = args.schemes or ["loo", "forward", "owner"]
    for name in selected:
        require(name in schemes, f"unknown backtest scheme {name}")
        print(f"running {name} backtest on {len(rows)} labeled models...", file=sys.stderr)
        report["schemes"][name] = schemes[name]()
    if args.output:
        write_json_atomic(args.output, report)
    print(json.dumps(report, indent=2, ensure_ascii=False, sort_keys=True))


def fit_final(rows: list[dict[str, Any]]) -> dict[str, Any]:
    selection = select_candidate(rows, folds=5)
    model = fit_candidate(rows, selection["candidate"])
    return {"model": model, "selection": selection}


def record_warnings(record: dict[str, Any], training_records: list[dict[str, Any]]) -> list[str]:
    warnings = []
    architecture = record["architecture"]
    missing = [
        key for key in ("num_hidden_layers", "hidden_size", "num_attention_heads", "vocab_size")
        if number_or_none(architecture.get(key)) is None
    ]
    if missing:
        warnings.append("missing architecture: " + ", ".join(missing))
    if record.get("config_status") != "ok":
        warnings.append(f"config status: {record.get('config_status')}")
    if not parse_date(record.get("created_at")):
        warnings.append("missing created_at")
    for key in ("params_b", "window"):
        value = number_or_none(record.get(key))
        training_values = [number_or_none(item.get(key)) for item in training_records]
        observed = [item for item in training_values if item is not None]
        if value is not None and observed and (value < min(observed) or value > max(observed)):
            warnings.append(f"{key} outside training range")
    return warnings


def custom_record(repo: str, args: argparse.Namespace, registry: dict[str, Any]) -> dict[str, Any]:
    row = {"name": repo, "repo": repo, "params_b": args.params_b, "window": args.window, "gated": None}
    record = fetch_record(row, registry.get(repo), args.timeout)
    if args.params_b is not None:
        record["params_b"] = args.params_b
        record["params_source"] = "user override"
    if args.window is not None:
        record["window"] = args.window
        record["window_source"] = "user override"
    validate_record(record)
    return record


def predict(args: argparse.Namespace) -> None:
    meta, records = read_snapshot(args.metadata)
    labels = read_labels(args.ledger)
    rows = make_training_rows(records, labels)
    final = fit_final(rows)
    by_name = {record["name"]: record for record in records}
    by_repo = {record["repo"]: record for record in records}
    selected: list[dict[str, Any]] = []
    if args.model:
        for name in args.model:
            require(name in by_name, f"unknown model {name}; refresh metadata or use --repo")
            selected.append(by_name[name])
    registry = read_json(args.registry) if args.registry.exists() else {}
    for repo in args.repo or []:
        if repo in by_repo:
            selected.append(by_repo[repo])
        else:
            selected.append(custom_record(repo, args, registry))
    if not args.model and not args.repo:
        selected = [record for record in records if labels.get(record["name"]) is None]
        if args.all:
            selected = records
    require(bool(selected), "no models selected for prediction")
    training_records = [row["record"] for row in rows]
    output = []
    for record in selected:
        validate_record(record)
        row = {"record": record, "features": feature_dict(record)}
        prediction = predict_candidate(final["model"], row)
        selection = final["selection"]
        low = max(0.0, prediction + selection["interval_low_residual"])
        high = max(low, prediction + selection["interval_high_residual"])
        output.append({
            "model": record["name"], "repo": record["repo"],
            "predicted_score": prediction,
            "rounded_score_estimate": int(math.floor(prediction + 0.5)),
            "predicted_difficulty": safe_exp2(prediction),
            "empirical_interval_score": [low, high],
            "empirical_interval_difficulty": [safe_exp2(low), safe_exp2(high)],
            "interval_meaning": "10th-90th percentile of inner-CV residuals; descriptive, not guaranteed",
            "data_warnings": record_warnings(record, training_records),
        })
    result = {
        "_meta": {
            "target": "highest observed score across tested quant/KV cells",
            "selected_candidate": candidate_name(final["selection"]["candidate"]),
            "selection_rule": final["selection"]["selection_rule"],
            "selection_cv_score_mae_descriptive": final["selection"]["inner_mae"],
            "selection_cv_note": "Descriptive inner CV for final selection; use backtest metrics for held-out estimates.",
            "metadata_fetched_at": meta.get("fetched_at"),
            "metadata_sha256": sha256_json(records), "labels_sha256": sha256_json(labels),
            "warning": "Not a validated forecast until tested on metadata frozen before new benchmark runs.",
        },
        "predictions": output,
    }
    if args.json:
        print(json.dumps(result, indent=2, ensure_ascii=False, sort_keys=True))
    else:
        print(f"model: {result['_meta']['selected_candidate']} (descriptive selection CV score MAE {final['selection']['inner_mae']:.3f})")
        print("model | predicted score | empirical score interval | difficulty | warnings")
        for item in output:
            interval = item["empirical_interval_score"]
            warnings = "; ".join(item["data_warnings"]) or "none"
            print(
                f"{item['model']} | {item['predicted_score']:.2f} | "
                f"{interval[0]:.2f}..{interval[1]:.2f} | "
                f"{item['predicted_difficulty']:.2f} | {warnings}"
            )
        print(result["_meta"]["warning"])


def audit(args: argparse.Namespace) -> None:
    _meta, records = read_snapshot(args.metadata)
    for record in records:
        validate_record(record)
        feature_dict(record)
    print(json.dumps({
        "records_validated": len(records),
        "feature_sets": FEATURE_SETS,
        "forbidden_keys": sorted(FORBIDDEN_KEYS),
        "coverage": coverage_report(records),
        "status": "metadata and feature contracts passed",
    }, indent=2, ensure_ascii=False, sort_keys=True))


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    subparsers = parser.add_subparsers(dest="command", required=True)
    refresh = subparsers.add_parser("refresh", help="fetch public HF metadata into a snapshot")
    refresh.add_argument("--roster", type=Path, default=DEFAULT_ROSTER)
    refresh.add_argument("--registry", type=Path, default=DEFAULT_REGISTRY)
    refresh.add_argument("--output", type=Path, default=DEFAULT_METADATA)
    refresh.add_argument("--workers", type=int, default=6)
    refresh.add_argument("--timeout", type=int, default=30)
    refresh.set_defaults(function=refresh_metadata)
    backtest_parser = subparsers.add_parser("backtest", help="run nested held-out evaluations")
    backtest_parser.add_argument("--metadata", type=Path, default=DEFAULT_METADATA)
    backtest_parser.add_argument("--ledger", type=Path, default=DEFAULT_LEDGER)
    backtest_parser.add_argument("--output", type=Path)
    backtest_parser.add_argument("--schemes", nargs="+", choices=["loo", "forward", "owner"])
    backtest_parser.add_argument("--initial-train", type=int, default=20)
    backtest_parser.set_defaults(function=backtest)
    predict_parser = subparsers.add_parser("predict", help="predict unmeasured models or explicit repos")
    predict_parser.add_argument("--metadata", type=Path, default=DEFAULT_METADATA)
    predict_parser.add_argument("--ledger", type=Path, default=DEFAULT_LEDGER)
    predict_parser.add_argument("--registry", type=Path, default=DEFAULT_REGISTRY)
    predict_parser.add_argument("--model", action="append", help="snapshot model name; repeatable")
    predict_parser.add_argument("--repo", action="append", help="HF owner/repo; repeatable")
    predict_parser.add_argument("--params-b", type=float, help="override for a custom repo")
    predict_parser.add_argument("--window", type=int, help="override for a custom repo")
    predict_parser.add_argument("--timeout", type=int, default=30)
    predict_parser.add_argument("--all", action="store_true", help="include measured models too")
    predict_parser.add_argument("--json", action="store_true")
    predict_parser.set_defaults(function=predict)
    audit_parser = subparsers.add_parser("audit", help="validate metadata and feature contracts")
    audit_parser.add_argument("--metadata", type=Path, default=DEFAULT_METADATA)
    audit_parser.set_defaults(function=audit)
    return parser


def main() -> int:
    parser = build_parser()
    args = parser.parse_args()
    try:
        if args.command == "refresh":
            require(args.workers > 0 and args.timeout > 0, "workers and timeout must be positive")
        args.function(args)
    except PredictorError as error:
        print(f"predictor: {error}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
