"""Generic GGUF conversion metadata and stopping contracts."""

from __future__ import annotations

import json
import os
import re
import socket
import tempfile
from dataclasses import dataclass
from numbers import Integral
from pathlib import Path
from typing import Any, Literal, cast

import infra.llama_server as llama_server

CONTRACT_VERSION = 7
SMOKE_MAX_TOKENS = 64
SMOKE_TIMEOUT_S = 180.0
SPECIAL_KEYS = {
    "bos": "tokenizer.ggml.bos_token_id",
    "eos": "tokenizer.ggml.eos_token_id",
    "eot": "tokenizer.ggml.eot_token_id",
    "eom": "tokenizer.ggml.eom_token_id",
    "unk": "tokenizer.ggml.unknown_token_id",
    "pad": "tokenizer.ggml.padding_token_id",
    "sep": "tokenizer.ggml.seperator_token_id",
    "cls": "tokenizer.ggml.cls_token_id",
    "mask": "tokenizer.ggml.mask_token_id",
}
ADD_KEYS = {typ: f"tokenizer.ggml.add_{typ}_token" for typ in SPECIAL_KEYS}
FIM_KEYS = {
    "prefix": "tokenizer.ggml.fim_pre_token_id",
    "suffix": "tokenizer.ggml.fim_suf_token_id",
    "middle": "tokenizer.ggml.fim_mid_token_id",
    "fsep": "tokenizer.ggml.fim_sep_token_id",
    "fim_pre": "tokenizer.ggml.fim_pre_token_id",
    "fim_suf": "tokenizer.ggml.fim_suf_token_id",
    "fim_mid": "tokenizer.ggml.fim_mid_token_id",
    "fim_pad": "tokenizer.ggml.fim_pad_token_id",
    "fim_rep": "tokenizer.ggml.fim_rep_token_id",
    "fim_sep": "tokenizer.ggml.fim_sep_token_id",
}
TOKEN_KEYS = {**SPECIAL_KEYS, **FIM_KEYS}
WRITER_TOKEN_KEYS = {typ: key for typ, key in TOKEN_KEYS.items() if typ != "cls"}
WRITER_ADD_KEYS = {typ: ADD_KEYS[typ] for typ in ("bos", "eos", "sep")}
DUPLICATE_RE = re.compile(r"Duplicated key name '([^']+)', overwriting it with new value")
ORDERED_METADATA_OVERRIDES = frozenset(
    {
        "falcon-h1.attention.head_count",
        "falcon-h1.block_count",
        "falcon-h1.context_length",
        "falcon-h1.feed_forward_length",
        "gemma3.attention.head_count",
        "gemma3.attention.head_count_kv",
        "gemma3.attention.key_length",
        "gemma3.attention.layer_norm_rms_epsilon",
        "gemma3.attention.value_length",
        "gemma3.context_length",
        "gemma3.rope.freq_base",
        "gemma3n.attention.head_count",
        "gemma3n.attention.head_count_kv",
        "gemma3n.attention.key_length",
        "gemma3n.attention.layer_norm_rms_epsilon",
        "gemma3n.attention.value_length",
        "gemma3n.context_length",
        "gemma3n.rope.freq_base",
        "gemma4.attention.head_count",
        "gemma4.attention.head_count_kv",
        "gemma4.attention.key_length",
        "gemma4.attention.layer_norm_rms_epsilon",
        "gemma4.attention.value_length",
        "gemma4.context_length",
        "gemma4.feed_forward_length",
        "gemma4.rope.freq_base",
        "granite.attention.head_count_kv",
        "granitehybrid.attention.head_count_kv",
        "granitehybrid.context_length",
        "hunyuan-dense.context_length",
        "hunyuan-dense.rope.freq_base",
        "lfm2.attention.layer_norm_rms_epsilon",
        "lfm2.feed_forward_length",
        "nemotron_h_moe.attention.head_count_kv",
        "nemotron_h_moe.context_length",
        "nemotron_h_moe.expert_count",
        "nemotron_h_moe.expert_group_count",
        "nemotron_h_moe.expert_used_count",
        "nemotron_h_moe.feed_forward_length",
        "olmoe.attention.layer_norm_rms_epsilon",
    }
)
TEMPLATE_TOKEN_RE = re.compile(r"\b([a-z]+)_token\b")
EOG_TOKEN_RE = re.compile(r"\bprint_info:\s+EOG token\s*=\s*(\d+)")


class ContractViolationError(AssertionError):
    """A violated conversion contract."""


def _contract(kind: Literal["pre", "post"], name: str, ok: bool, detail: str) -> None:
    if not ok:
        raise ContractViolationError(f"[contract:{kind}:{name}] VIOLATED: {detail}")


@dataclass(frozen=True)
class _Special:
    ids: tuple[int, ...]
    content: str | None
    origin: str


@dataclass(frozen=True)
class _Source:
    specials: dict[str, _Special]
    add_flags: dict[str, bool]
    template: Any
    literals: dict[str, int]
    pair_separator: _Special | None = None
    bpe_cleanup: bool = False


def _read_json(path: Path) -> dict[str, Any]:
    if not path.is_file():
        return {}
    try:
        with path.open(encoding="utf-8") as fh:
            value = json.load(fh)
    except (OSError, ValueError) as exc:
        raise ContractViolationError(
            f"[contract:pre:convert.json_readable] VIOLATED: {path}: {exc}"
        ) from exc
    _contract("pre", "convert.json_object", isinstance(value, dict), f"{path} is not an object")
    return value


def _literal_tokens(tokenizer_config: dict[str, Any], tokenizer: dict[str, Any]) -> dict[str, int]:
    result: dict[str, int] = {}
    reverse: dict[int, str] = {}

    def add(content: Any, raw_id: Any, origin: str) -> None:
        if not isinstance(content, str) or isinstance(raw_id, bool):
            return
        if not isinstance(raw_id, Integral):
            try:
                raw_id = int(raw_id)
            except (TypeError, ValueError):
                return
        token_id = int(raw_id)
        if content in result and result[content] != token_id:
            _contract(
                "pre",
                "convert.literal_token_conflict",
                False,
                f"{content!r} has IDs {result[content]} and {token_id} at {origin}",
            )
        if token_id in reverse and reverse[token_id] != content:
            _contract(
                "pre",
                "convert.literal_token_conflict",
                False,
                f"ID {token_id} has contents {reverse[token_id]!r} and {content!r} at {origin}",
            )
        result[content] = token_id
        reverse[token_id] = content

    decoder = tokenizer_config.get("added_tokens_decoder") or {}
    if isinstance(decoder, dict):
        for raw_id, entry in decoder.items():
            if isinstance(entry, dict):
                add(entry.get("content"), raw_id, "tokenizer_config.json:added_tokens_decoder")
    for config, origin in (
        (tokenizer_config, "tokenizer_config.json:added_tokens"),
        (tokenizer, "tokenizer.json:added_tokens"),
    ):
        entries = config.get("added_tokens") or []
        if isinstance(entries, list):
            for entry in entries:
                if isinstance(entry, dict):
                    add(entry.get("content"), entry.get("id"), origin)
    return result


def _content(value: Any) -> str | None:
    if isinstance(value, str):
        return value
    if isinstance(value, dict):
        content = value.get("content")
        return content if isinstance(content, str) else None
    if isinstance(value, list) and value:
        return _content(value[0])
    return None


def _as_ids(value: Any, literals: dict[str, int]) -> tuple[int, ...] | None:
    if isinstance(value, bool):
        return None
    if isinstance(value, Integral):
        return (int(value),)
    if isinstance(value, str):
        token_id = literals.get(value)
        return (token_id,) if token_id is not None else None
    if isinstance(value, dict):
        if "id" in value:
            return _as_ids(value["id"], literals)
        if "content" in value:
            return _as_ids(value["content"], literals)
        return None
    if isinstance(value, list):
        ids: list[int] = []
        for item in value:
            resolved = _as_ids(item, literals)
            if resolved is None:
                return None
            ids.extend(resolved)
        return tuple(dict.fromkeys(ids))
    return None


def _content_for_id(token_id: int, literals: dict[str, int]) -> str | None:
    return next((content for content, candidate in literals.items() if candidate == token_id), None)


def _pair_separator(tokenizer: dict[str, Any], literals: dict[str, int]) -> _Special | None:
    post_processor = tokenizer.get("post_processor")
    if not isinstance(post_processor, dict):
        return None
    processors = post_processor.get("processors")
    if isinstance(processors, list):
        for processor in processors:
            if not isinstance(processor, dict):
                continue
            nested = dict(tokenizer)
            nested["post_processor"] = processor
            separator = _pair_separator(nested, literals)
            if separator is not None:
                return separator
    if post_processor.get("type") != "TemplateProcessing":
        return None
    pair = post_processor.get("pair")
    if not isinstance(pair, list):
        return None

    def sequence_index(label: str) -> int | None:
        for index, entry in enumerate(pair):
            sequence = entry.get("Sequence") if isinstance(entry, dict) else None
            if isinstance(sequence, dict) and sequence.get("id") == label:
                return index
        return None

    start = sequence_index("A")
    end = sequence_index("B")
    if start is None or end is None or end <= start:
        return None
    ids: list[int] = []
    content: str | None = None
    for entry in pair[start + 1 : end]:
        special = entry.get("SpecialToken") if isinstance(entry, dict) else None
        if not isinstance(special, dict):
            continue
        resolved = _as_ids(special.get("id"), literals)
        if not resolved:
            return None
        for token_id in resolved:
            if token_id not in ids:
                ids.append(token_id)
        if content is None:
            content = _content(special.get("id")) or _content_for_id(resolved[0], literals)
    if not ids:
        return None
    _contract(
        "pre",
        "convert.separator_token_supported",
        len(ids) == 1,
        f"TemplateProcessing<pair> needs separator IDs {ids}, but GGUF stores only one",
    )
    return _Special((ids[0],), content, "tokenizer.json:post_processor.pair")


def _load_source(root: Path) -> _Source:
    tokenizer_config = _read_json(root / "tokenizer_config.json")
    generation_config = _read_json(root / "generation_config.json")
    model_config = _read_json(root / "config.json")
    tokenizer = _read_json(root / "tokenizer.json")
    literals = _literal_tokens(tokenizer_config, tokenizer)
    sources: list[tuple[str, dict[str, Any], bool]] = [
        ("tokenizer_config.json", tokenizer_config, True),
        ("generation_config.json", generation_config, False),
        ("config.json", model_config, False),
    ]
    text_config = model_config.get("text_config")
    if isinstance(text_config, dict):
        sources.append(("config.json:text_config", text_config, False))
    specials: dict[str, _Special] = {}
    add_flags: dict[str, bool] = {}
    for typ in TOKEN_KEYS:
        candidates: list[_Special] = []
        for origin, config, include_token in sources:
            fields = [f"{typ}_token_id"]
            if include_token:
                fields.append(f"{typ}_token")
            for field in fields:
                if field not in config:
                    continue
                value = config[field]
                ids = _as_ids(value, literals)
                if not ids:
                    continue
                content = (
                    _content(value)
                    if field == f"{typ}_token"
                    else _content_for_id(ids[0], literals)
                )
                candidates.append(_Special(ids, content, f"{origin}:{field}"))
        if candidates:
            primary = candidates[0]
            for other in candidates[1:]:
                if other.origin.split(":", 1)[0] != primary.origin.split(":", 1)[0]:
                    continue
                left, right = set(primary.ids), set(other.ids)
                compatible = left == right or left < right or right < left
                _contract(
                    "post",
                    "convert.special_token_precedence",
                    compatible,
                    f"{typ} has conflicting source IDs: "
                    f"{primary.ids} at {primary.origin} versus {other.ids} at {other.origin}",
                )
            if primary.content is None:
                content = next(
                    (
                        item.content
                        for item in candidates[1:]
                        if item.content and item.ids[0] == primary.ids[0]
                    ),
                    None,
                )
                primary = _Special(primary.ids, content, primary.origin)
            specials[typ] = primary
    for typ in SPECIAL_KEYS:
        for _origin, config, _include_token in sources:
            flag = config.get(f"add_{typ}_token")
            if not isinstance(flag, bool):
                continue
            add_flags.setdefault(typ, flag)
            break
    pair_separator = _pair_separator(tokenizer, literals)
    if pair_separator is not None:
        existing = specials.get("sep")
        _contract(
            "pre",
            "convert.separator_token_precedence",
            existing is None or existing.ids[0] == pair_separator.ids[0],
            f"sep_token has ID {existing.ids if existing else None}, but the pair template uses "
            f"{pair_separator.ids[0]}",
        )
        _contract(
            "pre",
            "convert.add_separator_token_precedence",
            add_flags.get("sep", True) is True,
            "tokenizer_config.json disables add_sep_token but the pair template requires it",
        )
        if existing is None:
            specials["sep"] = pair_separator
        add_flags["sep"] = True
    template = tokenizer_config.get("chat_template")
    if template is None:
        jinja = root / "chat_template.jinja"
        if jinja.is_file():
            template = jinja.read_text(encoding="utf-8")
    if template is None:
        template = _read_json(root / "chat_template.json").get("chat_template")
    _contract(
        "pre",
        "convert.chat_template_type",
        template is None or isinstance(template, (str, list)),
        f"unsupported chat template type in {root}",
    )
    tokenizer_model = tokenizer.get("model")
    fast_bpe = isinstance(tokenizer_model, dict) and tokenizer_model.get("type") == "BPE"
    slow_bpe = (
        not tokenizer
        and tokenizer_config.get("tokenizer_class") == "GPT2Tokenizer"
        and (root / "vocab.json").is_file()
        and (root / "merges.txt").is_file()
    )
    bpe_cleanup = (fast_bpe or slow_bpe) and tokenizer_config.get(
        "clean_up_tokenization_spaces"
    ) is True
    return _Source(specials, add_flags, template, literals, pair_separator, bpe_cleanup)


def _metadata(path: str) -> dict[str, Any]:
    try:
        import gguf
    except ImportError as exc:
        raise ContractViolationError(
            "[contract:pre:convert.gguf_dependency] VIOLATED: install the pinned gguf package"
        ) from exc
    try:
        reader = gguf.GGUFReader(path)
    except Exception as exc:
        raise ContractViolationError(
            f"[contract:pre:convert.gguf_readable] VIOLATED: {path}: {exc}"
        ) from exc
    wanted = (
        set(TOKEN_KEYS.values())
        | set(ADD_KEYS.values())
        | {
            "tokenizer.ggml.tokens",
            "tokenizer.ggml.token_type",
            "tokenizer.chat_template",
        }
    )
    for name in reader.fields:
        if name.startswith("tokenizer.chat_template"):
            wanted.add(name)
        if name.startswith("tokenizer.ggml.") and (name.endswith("_token_id") or ".add_" in name):
            wanted.add(name)
    result: dict[str, Any] = {}
    for name in wanted:
        field = reader.fields.get(name)
        if field is not None:
            result[name] = field.contents()
    return result


def _numeric_ids(value: Any) -> tuple[int, ...]:
    if isinstance(value, bool):
        return ()
    if isinstance(value, Integral):
        return (int(value),)
    if isinstance(value, (list, tuple)):
        ids: list[int] = []
        for item in value:
            ids.extend(_numeric_ids(item))
        return tuple(ids)
    return ()


def _validate_metadata(
    metadata: dict[str, Any], source: _Source | None, reference_path: str | None
) -> None:
    tokens = metadata.get("tokenizer.ggml.tokens")
    _contract(
        "post",
        "convert.token_list_present",
        isinstance(tokens, list) and bool(tokens),
        "tokenizer.ggml.tokens is missing or empty",
    )
    assert isinstance(tokens, list) and bool(tokens)
    token_types = metadata.get("tokenizer.ggml.token_type")
    if token_types is not None:
        _contract(
            "post",
            "convert.token_type_shape",
            isinstance(token_types, list) and len(token_types) == len(tokens),
            "tokenizer.ggml.token_type does not match the token list length",
        )

    def checked(value: Any, label: str) -> tuple[int, ...]:
        ids = _numeric_ids(value)
        _contract("post", "convert.special_token_ids", bool(ids), f"{label} has no integer ID")
        for token_id in ids:
            _contract(
                "post",
                "convert.special_token_range",
                0 <= token_id < len(tokens),
                f"{label} ID {token_id} is outside the {len(tokens)}-token vocabulary",
            )
        return ids

    for name, value in sorted(metadata.items()):
        if name.startswith("tokenizer.ggml.") and name.endswith("_token_id"):
            checked(value, name)
    template = metadata.get("tokenizer.chat_template")
    if isinstance(template, str):
        for typ in set(TEMPLATE_TOKEN_RE.findall(template)):
            key = TOKEN_KEYS.get(typ)
            if key is not None:
                _contract(
                    "post",
                    "convert.template_token_metadata",
                    key in metadata,
                    f"the chat template references {typ}_token but {key} is missing",
                )
    if reference_path is not None:
        reference = _metadata(reference_path)
        names = {name for name in set(metadata) | set(reference) if name.startswith("tokenizer.")}
        for name in sorted(names):
            _contract(
                "post",
                "convert.quantize_preserves_tokenizer",
                name in metadata and name in reference and metadata[name] == reference[name],
                f"quantization changed or dropped {name} relative to {reference_path}",
            )
    if source is None:
        return
    if isinstance(source.template, str):
        _contract(
            "post",
            "convert.chat_template_preserved",
            metadata.get("tokenizer.chat_template") == source.template,
            "the embedded chat template differs from the source template",
        )
    elif source.template is not None:
        _contract(
            "post",
            "convert.chat_template_present",
            any(name.startswith("tokenizer.chat_template") for name in metadata),
            "the source chat template was not embedded",
        )
    for typ, expected in source.specials.items():
        key = TOKEN_KEYS[typ]
        _contract(
            "post",
            "convert.special_token_present",
            key in metadata,
            f"{key} is required by {expected.origin}",
        )
        actual = checked(metadata[key], key)
        matches = actual == expected.ids or (
            len(actual) == 1 and bool(expected.ids) and actual[0] == expected.ids[0]
        )
        _contract(
            "post",
            "convert.special_token_matches_source",
            matches,
            f"{key}: expected {expected.ids} from {expected.origin}, got {actual}",
        )
        if expected.content:
            _contract(
                "post",
                "convert.special_token_content",
                tokens[actual[0]] == expected.content,
                f"{key} points to {tokens[actual[0]]!r}, expected {expected.content!r}",
            )
    for typ, flag in source.add_flags.items():
        key = ADD_KEYS[typ]
        if key not in metadata and typ not in {"bos", "eos"}:
            continue
        _contract("post", "convert.add_special_token_present", key in metadata, f"{key} is missing")
        _contract(
            "post",
            "convert.add_special_token_matches",
            bool(metadata[key]) == flag,
            f"{key}: expected {flag}, got {metadata[key]}",
        )
    template_text = source.template if isinstance(source.template, str) else template
    if isinstance(template_text, str):
        for content, token_id in source.literals.items():
            if not content or content not in template_text:
                continue
            _contract(
                "post",
                "convert.template_literal_token",
                0 <= token_id < len(tokens) and tokens[token_id] == content,
                f"template token {content!r} is missing or has the wrong ID in the GGUF",
            )


LOG_SIGNAL_RE = re.compile(
    r"(?:^|\s)(?:warning|error|critical):"
    r"|\b[a-z_][a-z0-9_]*(?:error|warning):"
    r"|\btraceback \(most recent call last\):",
    re.IGNORECASE,
)
TRANSFORMERS_WARNING_RE = re.compile(
    r"^\[transformers\].*\b(?:ignoring|warning|error)\b", re.IGNORECASE
)
LOG_BENIGN_LINES = (
    "WARNING:hf-to-gguf:Trying to load config.json instead",
    "WARNING:hf-to-gguf:Unknown RoPE type: default",
    "WARNING:gguf.gguf_writer:Model fails split requirements, not splitting",
)


def _accuracy_log_line(line: str) -> bool:
    """Return whether a log line can change model or tokenizer behavior."""
    stripped = line.strip()
    if stripped in LOG_BENIGN_LINES:
        return False
    return bool(LOG_SIGNAL_RE.search(stripped) or TRANSFORMERS_WARNING_RE.search(stripped))


def _validate_log(path: str) -> None:
    """Check tokenizer uniqueness and accuracy signals, allowing ordered model overrides."""
    try:
        with open(path, encoding="utf-8", errors="replace") as fh:
            lines = fh.read().splitlines()
    except OSError as exc:
        raise ContractViolationError(
            f"[contract:pre:convert.log_readable] VIOLATED: {path}: {exc}"
        ) from exc
    tokenizer_duplicates = []
    ordered_duplicates = []
    other_duplicates = []
    for line in lines:
        match = DUPLICATE_RE.search(line)
        if not match:
            continue
        if match.group(1).startswith("tokenizer."):
            tokenizer_duplicates.append(line.strip())
        elif match.group(1) in ORDERED_METADATA_OVERRIDES:
            ordered_duplicates.append(line.strip())
        else:
            other_duplicates.append(line.strip())
    _contract(
        "post",
        "convert.unique_tokenizer_metadata",
        not tokenizer_duplicates,
        f"the converter wrote duplicate tokenizer metadata in {path}; resolve each key "
        "once instead of overwriting it\n" + "\n".join(tokenizer_duplicates[:5]),
    )
    _contract(
        "post",
        "convert.unique_metadata",
        not other_duplicates,
        f"the converter overwrote unexpected model metadata in {path}\n"
        + "\n".join(other_duplicates[:5]),
    )
    broken = [
        line.strip()
        for line in lines
        if "No handler for special token type" in line or "out of range, must be under" in line
    ]
    _contract(
        "post",
        "convert.special_token_supported",
        not broken,
        "the converter could not represent special-token metadata\n" + "\n".join(broken[:5]),
    )
    excluded = (
        set(broken) | set(tokenizer_duplicates) | set(ordered_duplicates) | set(other_duplicates)
    )
    accuracy = [
        line.strip() for line in lines if line.strip() not in excluded and _accuracy_log_line(line)
    ]
    _contract(
        "post",
        "convert.accuracy_log",
        not accuracy,
        "the converter emitted accuracy-affecting warnings or errors\n" + "\n".join(accuracy[:10]),
    )


_MISSING = object()


def _writer_value_matches(value: Any, expected: Any) -> bool:
    if isinstance(expected, tuple):
        if isinstance(value, Integral) and not isinstance(value, bool):
            return bool(expected) and int(value) == expected[0]
        return _numeric_ids(value) == expected
    return value == expected


def install_tied_embedding_contract() -> None:
    """Materialize a missing token embedding when the source ties it to output."""
    import logging

    from conversion import ModelBase  # ty: ignore[import-not-found]

    if getattr(ModelBase, "_tied_embedding_contract_installed", False):
        return
    ModelBase._tied_embedding_contract_installed = True
    original_prepare = ModelBase.prepare_tensors
    original_modify = ModelBase.modify_tensors
    logger = logging.getLogger(__name__)
    pending_attr = "_source_contract_tied_embedding_pending"

    def checked_prepare(self: Any, *args: Any, **kwargs: Any) -> Any:
        result = original_prepare(self, *args, **kwargs)
        tied = self.hparams.get("tie_word_embeddings", True)
        _contract(
            "pre",
            "convert.tie_word_embeddings_bool",
            isinstance(tied, bool),
            f"tie_word_embeddings must be boolean, got {tied!r}",
        )
        has_token_embedding = any(
            self.tensor_map.get_name(name, try_suffixes=(".weight", ".bias")) == "token_embd.weight"
            for name in self.model_tensors
        )
        setattr(self, pending_attr, tied and not has_token_embedding)
        return result

    def checked_modify(self: Any, *args: Any, **kwargs: Any) -> Any:
        results = list(original_modify(self, *args, **kwargs))
        if not getattr(self, pending_attr, False):
            return results
        names = {name for name, _data in results}
        if "output.weight" not in names or "token_embd.weight" in names:
            return results
        data = next(data for name, data in results if name == "output.weight")
        results.append(("token_embd.weight", data))
        setattr(self, pending_attr, False)
        logger.info("duplicated output.weight as token_embd.weight for tied embeddings")
        return results

    ModelBase.prepare_tensors = checked_prepare
    ModelBase.modify_tensors = checked_modify


def install_fast_bpe_contract() -> None:
    """Prefer a declared fast BPE tokenizer over an ambiguous SentencePiece file."""
    from conversion.llama import LlamaModel  # ty: ignore[import-not-found]

    if getattr(LlamaModel, "_fast_bpe_contract_installed", False):
        return
    LlamaModel._fast_bpe_contract_installed = True
    original_set_vocab = LlamaModel.set_vocab

    def checked_set_vocab(self: Any, *args: Any, **kwargs: Any) -> Any:
        root = Path(self.dir_model)
        tokenizer_config = _read_json(root / "tokenizer_config.json")
        tokenizer = _read_json(root / "tokenizer.json")
        model = tokenizer.get("model")
        preferred = (
            not getattr(self, "is_eagle3", False)
            and tokenizer_config.get("tokenizer_class") == "PreTrainedTokenizerFast"
            and isinstance(model, dict)
            and model.get("type") == "BPE"
            and (root / "tokenizer.model").is_file()
        )
        if not preferred:
            return original_set_vocab(self, *args, **kwargs)
        had_own = "_set_vocab_sentencepiece" in self.__dict__
        own = self.__dict__.get("_set_vocab_sentencepiece")

        def skip_sentencepiece() -> None:
            raise FileNotFoundError("tokenizer.json BPE takes precedence over tokenizer.model")

        self.__dict__["_set_vocab_sentencepiece"] = skip_sentencepiece
        try:
            return original_set_vocab(self, *args, **kwargs)
        finally:
            if had_own:
                self.__dict__["_set_vocab_sentencepiece"] = own
            else:
                self.__dict__.pop("_set_vocab_sentencepiece", None)

    LlamaModel.set_vocab = checked_set_vocab


def install_phi_rope_contract() -> None:
    """Default the original context only for Phi configs without RoPE scaling."""
    from conversion.phi import Phi3MiniModel  # ty: ignore[import-not-found]

    if getattr(Phi3MiniModel, "_rope_fallback_contract_installed", False):
        return
    Phi3MiniModel._rope_fallback_contract_installed = True
    original_set = Phi3MiniModel.set_gguf_parameters
    original_extra = Phi3MiniModel.generate_extra_tensors

    def with_default(self: Any, method: Any, *args: Any, **kwargs: Any) -> Any:
        configured = self.hparams.get("rope_parameters") or self.hparams.get("rope_scaling")
        if not configured and "original_max_position_embeddings" not in self.rope_parameters:
            maximum = self.find_hparam(["n_positions", "max_position_embeddings"], optional=True)
            if maximum is not None:
                self.rope_parameters["original_max_position_embeddings"] = maximum
        return method(self, *args, **kwargs)

    def checked_set(self: Any) -> Any:
        return with_default(self, original_set)

    def checked_extra(self: Any) -> Any:
        return with_default(self, original_extra)

    Phi3MiniModel.set_gguf_parameters = checked_set
    Phi3MiniModel.generate_extra_tensors = checked_extra


def install_sentencepiece_null_contract() -> None:
    """Load SentencePiece models after replacing null pieces rejected by the runtime."""
    try:
        from sentencepiece import SentencePieceProcessor
    except ImportError:
        return
    if getattr(SentencePieceProcessor, "_null_piece_contract_installed", False):
        return
    cast(Any, SentencePieceProcessor)._null_piece_contract_installed = True
    original_load = SentencePieceProcessor.LoadFromFile

    def checked_load(self: Any, filename: Any, *args: Any, **kwargs: Any) -> Any:
        try:
            return original_load(self, filename, *args, **kwargs)
        except RuntimeError as exc:
            if "piece must not include null character" not in str(exc):
                raise
            from sentencepiece import sentencepiece_model_pb2 as model

            proto = cast(Any, model).ModelProto()
            with open(filename, "rb") as fh:
                proto.ParseFromString(fh.read())
            changed = False
            for piece in proto.pieces:
                if "\x00" in piece.piece:
                    piece.piece = piece.piece.replace("\x00", "🐉")
                    changed = True
            if not changed:
                raise
            return self.LoadFromSerializedProto(proto.SerializeToString())

    cast(Any, SentencePieceProcessor).LoadFromFile = checked_load


def install_writer_contract(source_dir: str) -> None:
    """Reconcile converter metadata with the source before writing the GGUF."""
    import logging
    from types import SimpleNamespace

    import conversion.base as conversion_base  # ty: ignore[import-not-found]
    import gguf
    import gguf.vocab as vocab_module
    from conversion import ModelBase  # ty: ignore[import-not-found]
    from transformers import AutoTokenizer

    if getattr(gguf.GGUFWriter, "_source_contract_installed", False):
        return
    source = _load_source(Path(source_dir))
    expected: dict[str, Any] = {
        WRITER_TOKEN_KEYS[typ]: special.ids
        for typ, special in source.specials.items()
        if typ in WRITER_TOKEN_KEYS
    }
    expected.update({ADD_KEYS[typ]: flag for typ, flag in source.add_flags.items()})
    if isinstance(source.template, str):
        expected["tokenizer.chat_template"] = source.template
    original = gguf.GGUFWriter.add_key_value
    logger = logging.getLogger(__name__)
    original_load_hparams = ModelBase.load_hparams
    original_tokenizer_load = AutoTokenizer.from_pretrained

    def checked_tokenizer_load(
        cls: Any, pretrained_model_name_or_path: Any, *args: Any, **kwargs: Any
    ) -> Any:
        if (
            source.bpe_cleanup
            and Path(pretrained_model_name_or_path).resolve() == Path(source_dir).resolve()
        ):
            kwargs["clean_up_tokenization_spaces"] = False
            logger.info("disabled destructive clean_up_tokenization_spaces for BPE tokenizer")
        try:
            return original_tokenizer_load(pretrained_model_name_or_path, *args, **kwargs)
        except ValueError as exc:
            if kwargs.get("use_fast") is False or "instantiate the backend tokenizer" not in str(
                exc
            ):
                raise
            kwargs["use_fast"] = False
            logger.info("retrying tokenizer load with use_fast=False")
            return original_tokenizer_load(pretrained_model_name_or_path, *args, **kwargs)

    cast(Any, AutoTokenizer).from_pretrained = classmethod(checked_tokenizer_load)

    class RawConfig:
        def __init__(self, values: dict[str, Any]) -> None:
            self.values = values

        def to_dict(self) -> dict[str, Any]:
            return dict(self.values)

    def checked_load_hparams(dir_model: Path, is_mistral_format: bool) -> dict[str, Any]:
        if is_mistral_format:
            return original_load_hparams(dir_model, is_mistral_format)
        original_auto_config = conversion_base.AutoConfig

        def from_pretrained(pretrained_model_name_or_path: Any, *args: Any, **kwargs: Any) -> Any:
            try:
                return original_auto_config.from_pretrained(
                    pretrained_model_name_or_path, *args, **kwargs
                )
            except Exception as exc:
                message = str(exc)
                if (
                    kwargs.get("trust_remote_code") is not False
                    or "contains custom code which must be executed" not in message
                ):
                    raise
                config_path = Path(pretrained_model_name_or_path) / "config.json"
                if not config_path.is_file():
                    raise
                with config_path.open(encoding="utf-8") as fh:
                    values = json.load(fh)
                _contract(
                    "pre",
                    "convert.json_object",
                    isinstance(values, dict),
                    f"{config_path} is not an object",
                )
                logger.info("using config.json directly because AutoConfig requires custom code")
                return RawConfig(values)

        conversion_base.AutoConfig = SimpleNamespace(from_pretrained=from_pretrained)
        try:
            return original_load_hparams(dir_model, is_mistral_format)
        finally:
            conversion_base.AutoConfig = original_auto_config

    ModelBase.load_hparams = staticmethod(checked_load_hparams)

    def checked_write(self: Any, key: str, val: Any, vtype: Any, sub_type: Any = None) -> None:
        existing = next((kv[key] for kv in self.kv_data if key in kv), None)
        if existing is None:
            original(self, key, val, vtype, sub_type)
            return
        if not key.startswith("tokenizer."):
            architecture_override = (
                key == "general.architecture"
                and existing.value == "granitehybrid"
                and val in {"granite", "granitemoe"}
                and val == self.arch
            )
            if key not in ORDERED_METADATA_OVERRIDES and not architecture_override:
                original(self, key, val, vtype, sub_type)
                return
            if existing.value == val:
                return
            logger.info("overriding model metadata %s: %r -> %r", key, existing.value, val)
            self.kv_data[0][key] = gguf.GGUFValue(value=val, type=vtype, sub_type=sub_type)
            return
        if existing.value == val:
            return
        expected_value = expected.get(key, _MISSING)
        if expected_value is _MISSING:
            raise ContractViolationError(
                f"[contract:post:convert.unique_tokenizer_metadata] VIOLATED: "
                f"duplicate {key} has no source-contract value: {existing.value!r} versus {val!r}"
            )
        old_matches = _writer_value_matches(existing.value, expected_value)
        new_matches = _writer_value_matches(val, expected_value)
        if old_matches and not new_matches:
            logger.info(
                "keeping source-contract value for %s: %r; ignoring conflicting write %r",
                key,
                existing.value,
                val,
            )
            return
        if new_matches:
            self.kv_data[0][key] = gguf.GGUFValue(value=val, type=vtype, sub_type=sub_type)
            logger.info("resolved duplicate %s using source-contract value %r", key, val)
            return
        raise ContractViolationError(
            f"[contract:post:convert.unique_tokenizer_metadata] VIOLATED: "
            f"ambiguous duplicate {key}: {existing.value!r} versus {val!r}; "
            f"source contract requires {expected_value!r}"
        )

    if isinstance(source.template, str):
        template_text = source.template
    elif isinstance(source.template, list):
        template_text = "\n".join(
            choice.get("template", "")
            for choice in source.template
            if isinstance(choice, dict) and isinstance(choice.get("template"), str)
        )
    else:
        template_text = ""

    def has_key(writer: Any, key: str) -> bool:
        return any(key in kv for kv in writer.kv_data)

    def add_missing_metadata(writer: Any) -> None:
        for typ, special in source.specials.items():
            if typ not in WRITER_TOKEN_KEYS:
                raise ContractViolationError(
                    f"[contract:pre:convert.special_token_supported] VIOLATED: "
                    f"{typ} from {special.origin} has no standard GGUF metadata key"
                )
            key = WRITER_TOKEN_KEYS[typ]
            if has_key(writer, key):
                continue
            writer.add_uint32(key, special.ids[0])
            logger.info("added missing %s from %s", key, special.origin)
        for typ, flag in source.add_flags.items():
            if typ not in WRITER_ADD_KEYS:
                raise ContractViolationError(
                    f"[contract:pre:convert.add_special_token_supported] VIOLATED: "
                    f"add_{typ}_token has no standard GGUF metadata key"
                )
            key = WRITER_ADD_KEYS[typ]
            if has_key(writer, key):
                continue
            writer.add_bool(key, flag)
            logger.info("added missing %s from source", key)
        has_template = any(
            key == "tokenizer.chat_template" or key.startswith("tokenizer.chat_template.")
            for kv in writer.kv_data
            for key in kv
        )
        if source.template is not None and not has_template:
            writer.add_chat_template(source.template)
            logger.info("added missing chat template from source")

    original_try_load = vocab_module.SpecialVocab._try_load_from_tokenizer_json
    original_add_to_gguf = gguf.SpecialVocab.add_to_gguf
    original_write_header = gguf.GGUFWriter.write_header_to_file

    def checked_try_load(self: Any, path: Path) -> bool:
        separator = source.pair_separator
        if separator is None or separator.content is None:
            return original_try_load(self, path)
        original_json = vocab_module.json

        def load_with_separator(fp: Any, *args: Any, **kwargs: Any) -> Any:
            value = original_json.load(fp, *args, **kwargs)
            if Path(str(getattr(fp, "name", ""))).name == "tokenizer_config.json" and isinstance(
                value, dict
            ):
                value = dict(value)
                value.setdefault("sep_token", separator.content)
                value.setdefault("add_sep_token", True)
                logger.info(
                    "using pair separator %r with ID %d from %s",
                    separator.content,
                    separator.ids[0],
                    separator.origin,
                )
            return value

        cast(Any, vocab_module).json = SimpleNamespace(load=load_with_separator)
        try:
            return original_try_load(self, path)
        finally:
            vocab_module.json = original_json

    def checked_add_to_gguf(self: Any, gw: Any, quiet: bool = False) -> None:
        required: dict[str, int] = {}
        for typ, special in source.specials.items():
            if typ not in WRITER_TOKEN_KEYS:
                raise ContractViolationError(
                    f"[contract:pre:convert.special_token_supported] VIOLATED: "
                    f"{typ} from {special.origin} has no standard GGUF metadata key"
                )
            handler = getattr(gw, f"add_{typ}_token_id", None)
            if handler is not None:
                self.special_token_ids[typ] = special.ids[0]
            else:
                required[typ] = special.ids[0]
                self.special_token_ids.pop(typ, None)
        for typ, token_id in list(self.special_token_ids.items()):
            if typ in source.specials:
                continue
            if getattr(gw, f"add_{typ}_token_id", None) is not None:
                continue
            content = _content_for_id(token_id, source.literals)
            if content and content in template_text:
                raise ContractViolationError(
                    f"[contract:pre:convert.special_token_supported] VIOLATED: "
                    f"template uses {content!r} for unsupported token type {typ} with id {token_id}"
                )
            del self.special_token_ids[typ]
            logger.info(
                "dropping unsupported hardcoded special token type %s with id %d",
                typ,
                token_id,
            )
        required_add: dict[str, bool] = {}
        for typ, flag in source.add_flags.items():
            if typ not in WRITER_ADD_KEYS:
                raise ContractViolationError(
                    f"[contract:pre:convert.add_special_token_supported] VIOLATED: "
                    f"add_{typ}_token has no standard GGUF metadata key"
                )
            handler = getattr(gw, f"add_add_{typ}_token", None)
            if handler is not None:
                self.add_special_token[typ] = flag
            else:
                required_add[typ] = flag
                self.add_special_token.pop(typ, None)
        for typ in list(self.add_special_token):
            if typ in source.add_flags:
                continue
            if getattr(gw, f"add_add_{typ}_token", None) is None:
                raise ContractViolationError(
                    f"[contract:pre:convert.add_special_token_supported] VIOLATED: "
                    f"unsupported add_{typ}_token flag with value {self.add_special_token[typ]}"
                )
        original_add_to_gguf(self, gw, quiet)
        for typ, token_id in required.items():
            gw.add_uint32(WRITER_TOKEN_KEYS[typ], token_id)
        for typ, flag in required_add.items():
            gw.add_bool(WRITER_ADD_KEYS[typ], flag)

    def checked_write_header(self: Any, path: Any = None) -> None:
        add_missing_metadata(self)
        original_write_header(self, path)

    gguf.GGUFWriter.add_key_value = checked_write
    gguf.SpecialVocab._try_load_from_tokenizer_json = checked_try_load
    gguf.SpecialVocab.add_to_gguf = checked_add_to_gguf
    gguf.GGUFWriter.write_header_to_file = checked_write_header
    cast(Any, gguf.GGUFWriter)._source_contract_installed = True


def _free_port() -> int:
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
        sock.bind(("127.0.0.1", 0))
        return int(sock.getsockname()[1])


def _smoke_stop(gguf_path: str, log_path: str, expected_eog_ids: frozenset[int]) -> None:
    port = _free_port()
    proc = None
    try:
        proc, healthy = llama_server.start_server(
            gguf_path,
            port=port,
            extra_args=[
                "--host",
                "127.0.0.1",
                "--ctx-size",
                "2048",
                "--n-gpu-layers",
                "999",
                "--parallel",
                "1",
                "--jinja",
                "--reasoning",
                "off",
                "--reasoning-budget",
                "0",
            ],
            health_timeout=300,
            log_path=log_path,
        )
        _contract(
            "post",
            "convert.smoke_server_healthy",
            healthy,
            f"llama-server did not become healthy; see {log_path}",
        )
        payload = {
            "messages": [
                {"role": "user", "content": "Reply with exactly OK."},
                {"role": "assistant", "content": "OK"},
                {"role": "user", "content": "Reply with exactly OK again."},
            ],
            "max_tokens": SMOKE_MAX_TOKENS,
            "temperature": 0,
            "seed": 1024,
            "stream": False,
            "chat_template_kwargs": {"enable_thinking": False},
        }
        try:
            response = llama_server.post_json(
                port, "/v1/chat/completions", payload, timeout=SMOKE_TIMEOUT_S
            )
        except Exception as exc:
            raise ContractViolationError(
                f"[contract:post:convert.smoke_request] VIOLATED: {exc}; see {log_path}"
            ) from exc
        choices = response.get("choices") or []
        _contract(
            "post",
            "convert.smoke_response",
            len(choices) == 1,
            f"expected one completion choice, got {len(choices)}; see {log_path}",
        )
        choice = choices[0]
        message = choice.get("message") or {}
        content = message.get("content")
        _contract(
            "post",
            "convert.smoke_answer_nonempty",
            isinstance(content, str) and bool(content.strip()),
            f"the smoke completion was empty; see {log_path}",
        )
        finish = choice.get("finish_reason")
        _contract(
            "post",
            "convert.smoke_stop",
            finish == "stop",
            f"expected finish_reason 'stop', got {finish!r}; see {log_path}",
        )
    finally:
        if proc is not None:
            llama_server.stop_server(proc, port, warn_after=5)
    try:
        with open(log_path, encoding="utf-8", errors="replace") as fh:
            log = fh.read()
    except OSError as exc:
        raise ContractViolationError(
            f"[contract:post:convert.smoke_log_readable] VIOLATED: {log_path}: {exc}"
        ) from exc
    final_eog_ids = {
        int(match.group(1))
        for line in log.splitlines()
        if (match := EOG_TOKEN_RE.search(line)) is not None
    }
    missing_eog_ids = sorted(expected_eog_ids - final_eog_ids)
    _contract(
        "post",
        "convert.eog_consistent",
        not missing_eog_ids,
        f"validated EOS/EOT/EOM IDs {sorted(expected_eog_ids)} are missing from the final "
        f"server EOG set {sorted(final_eog_ids)}; missing {missing_eog_ids}; see {log_path}",
    )


def _marker_path(gguf_path: str) -> str:
    return f"{gguf_path}.contract-v{CONTRACT_VERSION}.json"


def _stamp(gguf_path: str) -> tuple[int, int]:
    stat = os.stat(gguf_path)
    return stat.st_size, stat.st_mtime_ns


def marker_valid(gguf_path: str, require_smoke: bool) -> bool:
    try:
        with open(_marker_path(gguf_path), encoding="utf-8") as fh:
            marker = json.load(fh)
        size, mtime_ns = _stamp(gguf_path)
    except (OSError, ValueError, TypeError):
        return False
    if not isinstance(marker, dict):
        return False
    return (
        marker.get("version") == CONTRACT_VERSION
        and marker.get("size") == size
        and marker.get("mtime_ns") == mtime_ns
        and (not require_smoke or marker.get("smoke") is True)
    )


def _write_marker(gguf_path: str, smoke: bool) -> None:
    size, mtime_ns = _stamp(gguf_path)
    marker = {
        "version": CONTRACT_VERSION,
        "size": size,
        "mtime_ns": mtime_ns,
        "smoke": smoke,
    }
    directory = os.path.dirname(os.path.abspath(gguf_path))
    fd, temporary = tempfile.mkstemp(dir=directory, prefix=".gguf-contract-", suffix=".json")
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as fh:
            json.dump(marker, fh, sort_keys=True)
            fh.write("\n")
            fh.flush()
            os.fsync(fh.fileno())
        os.replace(temporary, _marker_path(gguf_path))
    except BaseException:
        if os.path.exists(temporary):
            os.remove(temporary)
        raise


def validate_gguf(
    gguf_path: str,
    *,
    source_dir: str | None = None,
    log_path: str | None = None,
    smoke_log_path: str | None = None,
    require_smoke: bool = True,
    reference_path: str | None = None,
) -> None:
    """Validate one GGUF; source precedence is tokenizer, generation, then model config."""
    _contract("pre", "convert.gguf_exists", os.path.isfile(gguf_path), gguf_path)
    _contract(
        "pre",
        "convert.source_dir",
        source_dir is None or os.path.isdir(source_dir),
        f"source directory does not exist: {source_dir}",
    )
    if reference_path is None and marker_valid(gguf_path, require_smoke):
        return
    try:
        os.remove(_marker_path(gguf_path))
    except FileNotFoundError:
        pass
    if log_path is not None:
        _validate_log(log_path)
    metadata = _metadata(gguf_path)
    source = _load_source(Path(source_dir)) if source_dir is not None else None
    _validate_metadata(metadata, source, reference_path)
    if require_smoke:
        expected_eog_ids = frozenset(
            token_id
            for typ in ("eos", "eot", "eom")
            for token_id in _numeric_ids(metadata.get(SPECIAL_KEYS[typ]))
        )
        _smoke_stop(
            gguf_path,
            smoke_log_path or f"{gguf_path}.smoke.log",
            expected_eog_ids,
        )
    _write_marker(gguf_path, require_smoke)
