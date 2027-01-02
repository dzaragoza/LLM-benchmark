"""Run the pinned HF-to-GGUF converter with generic tokenizer write contracts."""

from __future__ import annotations

import runpy
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

_VALUE_OPTIONS = {
    "--outfile",
    "--outtype",
    "--model-name",
    "--split-max-tensors",
    "--split-max-size",
    "--metadata",
    "--target-model-dir",
}
_FLAG_OPTIONS = {
    "-h",
    "--help",
    "--vocab-only",
    "--bigendian",
    "--use-temp-file",
    "--no-lazy",
    "--verbose",
    "--dry-run",
    "--no-tensor-first-split",
    "--print-supported-models",
    "--remote",
    "--mmproj",
    "--mtp",
    "--no-nextn",
    "--no-mtp",
    "--dspark",
    "--mistral-format",
    "--disable-mistral-community-chat-template",
    "--sentence-transformers-dense-modules",
    "--fuse-gate-up-exps",
    "--fp8-as-q8",
    "--fuse-qkv",
}


def _check_converter_arguments(args: list[str]) -> None:
    from infra.gguf_contract import ContractViolationError

    unknown: list[str] = []
    index = 0
    while index < len(args):
        arg = args[index]
        if arg == "--":
            break
        option = arg.split("=", 1)[0]
        if option in _VALUE_OPTIONS:
            index += 1 if "=" in arg else 2
            continue
        if arg in _FLAG_OPTIONS:
            index += 1
            continue
        if arg.startswith("-"):
            unknown.append(option)
        index += 1
    if unknown:
        raise ContractViolationError(
            "[contract:pre:convert.recognized_arguments] VIOLATED: "
            f"unrecognized converter arguments: {', '.join(dict.fromkeys(unknown))}"
        )


def main() -> None:
    if len(sys.argv) < 4 or sys.argv[1] != "--contract-source":
        raise SystemExit(
            "usage: run_converter.py --contract-source SOURCE_DIR MODEL [CONVERTER_ARGS]"
        )
    source_dir = sys.argv[2]
    del sys.argv[1:3]
    sys.path.insert(0, str(ROOT))
    sys.path.insert(0, str(ROOT / "llama.cpp"))
    sys.path.insert(0, str(ROOT / "llama.cpp" / "gguf-py"))
    import infra.gguf_contract as gguf_contract

    _check_converter_arguments(sys.argv[1:])
    gguf_contract.install_writer_contract(source_dir)
    gguf_contract.install_tied_embedding_contract()
    gguf_contract.install_fast_bpe_contract()
    gguf_contract.install_phi_rope_contract()
    gguf_contract.install_sentencepiece_null_contract()
    converter = ROOT / "llama.cpp" / "convert_hf_to_gguf.py"
    if not converter.is_file():
        raise SystemExit(f"pinned converter not found: {converter}")
    sys.argv[0] = str(converter)
    runpy.run_path(str(converter), run_name="__main__")


if __name__ == "__main__":
    main()
