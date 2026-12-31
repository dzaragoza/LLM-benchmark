"""Run the pinned HF-to-GGUF converter with generic tokenizer write contracts."""

from __future__ import annotations

import runpy
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def main() -> None:
    if len(sys.argv) < 4 or sys.argv[1] != "--contract-source":
        raise SystemExit("usage: run_converter.py --contract-source SOURCE_DIR MODEL [CONVERTER_ARGS]")
    source_dir = sys.argv[2]
    del sys.argv[1:3]
    sys.path.insert(0, str(ROOT))
    sys.path.insert(0, str(ROOT / "llama.cpp"))
    sys.path.insert(0, str(ROOT / "llama.cpp" / "gguf-py"))
    import infra.gguf_contract as gguf_contract

    gguf_contract.install_writer_contract(source_dir)
    converter = ROOT / "llama.cpp" / "convert_hf_to_gguf.py"
    if not converter.is_file():
        raise SystemExit(f"pinned converter not found: {converter}")
    sys.argv[0] = str(converter)
    runpy.run_path(str(converter), run_name="__main__")


if __name__ == "__main__":
    main()
