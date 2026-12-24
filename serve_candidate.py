#!/usr/bin/env python3
"""serve_candidate.py -- serve ONE candidate exactly as the exhaustive
benchmark would: download the model, build the rung's quant, launch
llama-server on port 9000 with the benchmark's parameters and the
command line's k/v cache quants.

Usage:
    python serve_candidate.py "granite-4.0-350m Q6_K k=f16 v=iq4_nl"
    python serve_candidate.py --coder "Qwen2.5-0.5B-Instruct Q6_K k=f16 v=f16"
        (resolves and serves the coder variant, e.g. Qwen/Qwen2.5-Coder-0.5B-Instruct)

The string is "<model> <rung> k=<k-quant> v=<v-quant>". Ctrl-C stops
the server cleanly. The quant file stays in models/ (no file rule
here - this is a manual session, the gc owns cleanup).
"""

from __future__ import annotations

import argparse
import os
import re
import signal
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import infra.llama_server as llama_server
import exhaustive_run as R
from bench.exam import bell_window
from bench.roster import roster_from_models_md

PORT_DEFAULT = 9000

_SPEC_RE = re.compile(r"^(?P<fam>\S+)\s+(?P<rung>\S+)\s+k=(?P<k>\S+)\s+v=(?P<v>\S+)\s*$")


_SIZE_RE = re.compile(r"^(?P<base>.+?)-(?P<size>\d+(?:\.\d+)?[BbMm])(?P<rest>.*)$")


def coder_candidates(name: str) -> list[str]:
    """Candidate coder names for an instruct model name, most likely first.
    Vendors name coder variants differently (Qwen: 'Qwen2.5-Coder-0.5B-
    Instruct', i.e. Coder before the size; others: '-Instruct' -> '-Coder'),
    so several patterns are tried and verified against the Hub."""
    cands: list[str] = []
    if "-Instruct" in name:
        cands.append(name.replace("-Instruct", "-Coder"))
    m = _SIZE_RE.match(name)
    if m:
        cands.append(f"{m['base']}-Coder-{m['size']}{m['rest']}")
        cands.append(f"{m['base']}-Code-{m['size']}{m['rest']}")
    cands.append(name + "-Coder")
    seen: set[str] = set()
    return [c for c in cands if not (c in seen or seen.add(c))]


def resolve_coder_repo(repo: str) -> tuple[str, str]:
    """Resolve the coder variant of an instruct repo: try each candidate
    name under the same org against the HF API, return (fam_name, repo)
    of the first that exists. Dies loudly if none exists."""
    from huggingface_hub import HfApi

    org, name = repo.split("/", 1)
    api = HfApi()
    for cand in coder_candidates(name):
        try:
            api.model_info(f"{org}/{cand}")
        except Exception:
            continue
        return cand, f"{org}/{cand}"
    raise SystemExit(
        f"no coder variant found on the Hub for {repo!r} "
        f"(tried: {', '.join(coder_candidates(name))})"
    )


def parse_spec(spec: str) -> tuple[str, str, str, str]:
    m = _SPEC_RE.match(spec.strip())
    if not m:
        raise SystemExit(
            f'cannot parse {spec!r} - expected: "<model> <rung> k=<k> v=<v>" '
            'e.g. "granite-4.0-350m Q6_K k=f16 v=iq4_nl"'
        )
    return m.group("fam"), m.group("rung"), m.group("k"), m.group("v")


def main() -> None:
    ap = argparse.ArgumentParser(
        description="serve one benchmark candidate on port 9000: "
        '"<model> <rung> k=<k-quant> v=<v-quant>"'
    )
    ap.add_argument("spec", help='e.g. "granite-4.0-350m Q6_K k=f16 v=iq4_nl"')
    ap.add_argument("--models-dir", default="models")
    ap.add_argument("--port", type=int, default=PORT_DEFAULT)
    ap.add_argument(
        "--coder",
        action="store_true",
        help="serve the coder variant instead of the conversational model "
        "(the variant name is derived from the instruct name: "
        "'-Instruct' -> '-Coder')",
    )
    args = ap.parse_args()

    fam, rung, k_quant, v_quant = parse_spec(args.spec)
    repos = dict(roster_from_models_md())
    repo_override: str | None = None
    if fam not in repos:
        raise SystemExit(f"{fam!r} is not in md/models.md's roster")
    if args.coder:
        fam, repo_override = resolve_coder_repo(repos[fam])
        print(f"[serve] coder variant: {fam} (repo {repo_override})")
    print(f"[serve] {fam} {rung} k={k_quant} v={v_quant} on port {args.port}")

    llama_server.kill_stale_server()
    gguf = R._acquire(fam, rung, args.models_dir, repo=repo_override)
    if not gguf:
        raise SystemExit(
            f"acquire failed: {R._last_acquire_error.get('result', 'unknown')} "
            f"- {R._last_acquire_error.get('detail', '')}"
        )
    print(f"[serve] the model file: {gguf}")

    ctx = bell_window({}, fam, args.models_dir) or 262144
    print(f"[serve] the training window (the paper): {ctx}")

    kv_args: list[str] = []
    if k_quant != "f16":
        kv_args += ["--cache-type-k", k_quant]
    if v_quant != "f16":
        kv_args += ["--cache-type-v", v_quant]
    log_path = os.path.join(args.models_dir, fam, f"serve-{rung}-k{k_quant}-v{v_quant}.log")
    proc, healthy = llama_server.start_server(
        gguf,
        port=args.port,
        extra_args=[
            "--n-gpu-layers",
            "999",
            "--parallel",
            "1",
            "--jinja",
            "--reasoning",
            "off",
            "--reasoning-budget",
            "0",
        ]
        + kv_args,
        log_path=log_path,
    )
    if not healthy or not llama_server.wait_healthy(args.port, proc=proc):
        llama_server.stop_server(proc, args.port)
        raise SystemExit(f"the server did not become healthy - see {log_path}")
    print(f"[serve] healthy at http://127.0.0.1:{args.port} (log: {log_path})")
    print("[serve] Ctrl-C to stop")

    def _stop(_signum: object, _frame: object) -> None:
        llama_server.stop_server(proc, args.port)
        print("[serve] stopped")
        sys.stdout.flush()
        os._exit(130)

    signal.signal(signal.SIGINT, _stop)
    signal.signal(signal.SIGTERM, _stop)
    proc.wait()


if __name__ == "__main__":
    main()
