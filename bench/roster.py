"""bench.roster -- the roster and the candidate machinery v9 needs,
extracted from the retired bench/sweet.py (the sweet walk is gone;
its ladder, window lookup, roster reader and build path survive
here as the exam's acquisition layer)."""

from __future__ import annotations

import json
import os
import sys
from typing import Any, cast

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import infra.convert_quant as convert_quant
import infra.hf_download as hf_download
from bench.contracts import warn_contract

# the quant acquisition ladder, sorted by tg/s (fastest first) - the
# EXAMINATION order within each family, and the order in which
# candidates surface. F16 last: the f16 master is the quantization
# source for every quant of its family, so it is examined (and
# deleted by the gc) last.
# BF16 is cut (the author's ruling: f16 is basically the same thing)
# THE FULL SAFE LADDER (the exhaustive era): the 15 rungs,
# bits-per-weight ascending - the exhaustive collection sweeps them
# all (the author's ruling: collect the data, predict after).
LADDER = [
    "Q2_K",
    "Q3_K_S",
    "Q4_0",
    "Q3_K_M",
    "Q4_K_S",
    "Q4_1",
    "Q4_K_M",
    "Q3_K_L",
    "Q5_K_S",
    "Q5_0",
    "Q5_K_M",
    "Q5_1",
    "Q6_K",
    "Q8_0",
    "F16",
]

# the fallback training window when a config.json cannot be read
WINDOW_DEFAULT = 262144  # every Qwen3.5 trains at 2**18


def dyadic_picks() -> list[tuple[str, str]]:
    """THE FULL ROSTER (the author's ruling): every model in
    md/models.md, in the table's own order (param-ascending) -
    256 picks on the current roster. Returns (fam, repo) pairs."""
    return roster_from_models_md()


def roster_from_models_md() -> list[tuple[str, str]]:
    """The roster AS WRITTEN in md/models.md (the source of truth): the
    table rows in file order (param-ascending), model name + repo. The
    'unknown'-param rows sort to their file position - the table's own
    order decides, no re-sorting here."""
    rows: list[tuple[str, str]] = []
    path = os.path.join(
        os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "md", "models.md"
    )
    in_table = False
    for line in open(path, encoding="utf-8"):
        if line.startswith("| model name"):
            in_table = True
            continue
        if in_table and line.startswith("|"):
            parts = [p.strip() for p in line.strip().strip("|").split("|")]
            if len(parts) >= 5 and parts[0] and parts[0] != "model name" and set(parts[0]) != {"-"}:
                # the table: name | params | f16 (GiB) | window | repo -
                # the repo is column 5 (the f16 column shifted it right)
                rows.append((parts[0], parts[4]))
    warn_contract(
        "post",
        "roster.rows",
        bool(rows)
        and len({fam for fam, _repo in rows}) == len(rows)
        and all(fam and "/" in repo for fam, repo in rows),
        "md/models.md must yield unique model names and owner/repo values",
    )
    return rows


def window(repo: str, famdir: str) -> int:
    """The model's training window (text_config.max_position_embeddings;
    Qwen3.5 configs nest it)."""
    try:
        cfg_path = os.path.join(famdir, "config.json")
        if not os.path.isfile(cfg_path):
            hub_get = cast("Any", hf_download.hf_hub_download)
            cfg_path = hub_get(repo, "config.json", local_dir=famdir)
        with open(cfg_path, encoding="utf-8") as f:
            cfg = json.load(f)
        c = cfg
        while isinstance(c, dict):
            if c.get("max_position_embeddings") is not None:
                return int(c["max_position_embeddings"])
            c = c.get("text_config") or c.get("language_model")
            if not isinstance(c, dict):
                break
    except Exception:
        pass
    return WINDOW_DEFAULT


def build(fam: str, repo: str, famdir: str, rung: str) -> str | None:
    """Acquire one rung file: download or quantize on demand. None =
    the rung cannot exist on this machine (RAM-infeasible, a tensor
    shape the quantizer cannot express, a tool failure) - recorded,
    skipped, never a model verdict."""
    warn_contract(
        "pre",
        "roster.build_pair",
        bool(fam and repo and famdir and rung) and rung in LADDER,
        f"invalid build request: {(fam, repo, famdir, rung)!r}",
    )
    hf_download.require_hub()
    list_repo_files = cast("Any", hf_download.list_repo_files)
    print(f"  [hub] listing files for {repo} ...")
    files = hf_download._with_timeout(lambda: list_repo_files(repo), f"list_repo_files {repo}")
    print(f"  [hub] {len(files)} files listed")
    path, plan = hf_download.acquire(fam, famdir, rung, repo, files, repo, files, False)
    if path:
        return path
    if plan.startswith("infeasible"):
        return None
    try:
        return convert_quant.create(fam, famdir, rung, plan, False)
    except SystemExit as e:
        if e.code == 130:  # SIGINT must still kill the run
            raise
        return None
