#!/usr/bin/env python3
"""hf_download.py -- the Hugging Face interface (bottom layer).

Every interaction with Hugging Face services in the study goes through
this module and nothing else: model downloads (premade rung GGUF, f16
GGUF, safetensors snapshots), repo/file listings, and the ARC question
fetch from the HF datasets-server. Not a CLI - the phase scripts and
the orchestrator import it.

Download stage of the pipeline (its phase 1): given a family spec
("model_repo" or "model_repo=source_repo") and a rung, acquire
whatever is needed to end up with that rung file. Also owns the
repo/file-inventory helpers (rung matching, f16 matching,
local-file checks).

Imported by full_benchmark.py, speed_gate.py, arc_eval.py,
convert_quant.py.
"""

from __future__ import annotations

import glob
import json
import os
import shutil
import sys
import time
import urllib.parse
import urllib.request
from typing import Any, NoReturn, cast

# Quiet downloads (author ruling, addendum 38): hub progress bars are
# hidden; failures still surface through fail() with the full error.
os.environ.setdefault("HF_HUB_DISABLE_PROGRESS_BARS", "1")

try:
    from huggingface_hub import hf_hub_download, list_repo_files, snapshot_download
except ImportError:
    hf_hub_download = list_repo_files = snapshot_download = None


def require_hub() -> None:
    """Only callers that actually talk to the Hub need the dependency -
    importing this module for its file helpers must not exit."""
    if list_repo_files is None:
        sys.exit(
            "huggingface_hub is required: pip install -r "
            "requirements.txt (then activate the repo venv: "
            ".venv/bin/activate on Linux/macOS, "
            ".venv\\Scripts\\Activate.ps1 on Windows)"
        )


def fail(phase: int, rung: str, what: str, causes: list[str]) -> NoReturn:
    """Abort loudly for one phase, with reader guidance."""
    print()
    print("=" * 60)
    print(f"PHASE {phase} FAILED at {rung}: {what}")
    print("Possible causes and fixes:")
    for c in causes:
        print(f"  - {c}")
    print("Fix the cause, then RERUN THE SAME COMMAND: the script is")
    print("idempotent and will resume from this phase.")
    print("=" * 60)
    sys.exit(1)


GUIDE = {
    1: [
        "gated repo: accept the license on hf.co and log in (hf auth login)",
        "wrong repo id: verify it exists at https://huggingface.co/<repo>",
        "network / disk space: check the download progress and df -h",
        "python deps: pip install -r requirements.txt (huggingface_hub)",
    ],
}


# =========================================================== rung helpers


def system_ram_gib() -> float | None:
    """Total system RAM in GiB (best effort, cross-platform).
    Linux: /proc/meminfo; macOS: sysctl; Windows: ctypes GlobalMemoryStatusEx.
    Returns None when undetectable - the feasibility check then trusts
    the caller instead of guessing."""
    try:
        with open("/proc/meminfo") as f:
            for line in f:
                if line.startswith("MemTotal:"):
                    return int(line.split()[1]) / (1024 * 1024)
    except Exception:
        pass
    try:
        import subprocess

        out = subprocess.run(
            ["sysctl", "-n", "hw.memsize"], capture_output=True, text=True, timeout=10
        )
        if out.returncode == 0:
            return int(out.stdout.strip()) / (1024**3)
    except Exception:
        pass
    try:
        import ctypes

        class MEMORYSTATUSEX(ctypes.Structure):
            _fields_ = [
                ("dwLength", ctypes.c_ulong),
                ("dwMemoryLoad", ctypes.c_ulong),
                ("ullTotalPhys", ctypes.c_ulonglong),
                ("ullAvailPhys", ctypes.c_ulonglong),
                ("ullTotalPageFile", ctypes.c_ulonglong),
                ("ullAvailPageFile", ctypes.c_ulonglong),
                ("ullTotalVirtual", ctypes.c_ulonglong),
                ("ullAvailVirtual", ctypes.c_ulonglong),
                ("ullAvailExtendedVirtual", ctypes.c_ulonglong),
            ]

        if not hasattr(ctypes, "windll"):
            return None
        stat = MEMORYSTATUSEX()
        stat.dwLength = ctypes.sizeof(MEMORYSTATUSEX)
        ctypes.windll.kernel32.GlobalMemoryStatusEx(ctypes.byref(stat))
        return stat.ullTotalPhys / (1024**3)
    except Exception:
        return None


def free_disk_gib(path: str = ".") -> float | None:
    """Free disk space at `path` in GiB (None if undetectable)."""
    try:
        return shutil.disk_usage(path).free / (1024**3)
    except Exception:
        return None


def remote_file_sizes(repo: str) -> dict[str, int]:  # noqa: C901
    """{filename: size_in_bytes} for a repo, from the HF metadata API -
    NO file content is downloaded. Returns {} when the hub client is
    too old to expose tree listings (the caller then estimates from
    quant ratios or skips the feasibility check)."""
    try:
        from huggingface_hub import HfApi

        sizes = {}
        tree = _with_timeout(
            lambda: list(HfApi().list_repo_tree(repo, recursive=True)),
            f"list_repo_tree {repo}",
        )
        for entry in tree:
            size = getattr(entry, "size", None)
            if size:
                sizes[entry.path] = size
        return sizes
    except Exception:
        return {}


# bits-per-weight of each ladder rung (llama.cpp quant formats) - the
# conversion path scales linearly: rung_gib ~= fp16_gib * bits / 16
RUNG_BITS = {
    "f16": 16.0,
    "Q8_0": 8.5,
    "Q6_K": 6.6,
    "Q5_K_M": 5.7,
    "Q4_K_M": 4.8,
    "Q4_0": 4.5,
    "Q3_K_M": 3.9,
    "Q2_K": 3.4,
}


def estimate_rung_gib(
    rung: str, model_files: list[str], source_files: list[str], sizes: dict[str, int]
) -> float | None:
    """Estimated size in GiB of the rung file, WITHOUT downloading it
    (addendum 35 - the memory shortcut). Exact when the repo ships the
    rung GGUF (remote metadata); ratio-scaled from the fp16/safetensors
    size when the rung is self-quantized. Returns None when no estimate
    is possible (the caller then does not skip - never a false skip)."""
    repo_file = find_rung_file(model_files, rung)
    if repo_file and repo_file in sizes:
        return sizes[repo_file] / (1024**3)
    bits = RUNG_BITS.get(rung)
    if bits is None:
        return None
    f16s = [sizes[f] for f in find_f16_files(source_files) if f in sizes]
    if f16s:
        return sum(f16s) / (1024**3) * bits / 16
    sts = [
        s
        for f, s in sizes.items()
        if f.lower().endswith(".safetensors") and not f.lower().startswith("original/")
    ]
    if sts:
        return sum(sts) / (1024**3) * bits / 16
    bins = [
        s
        for f, s in sizes.items()
        if (
            f.lower().endswith("pytorch_model.bin")
            or (f.lower().startswith("pytorch_model-") and f.lower().endswith(".bin"))
        )
    ]
    if bins:
        return sum(bins) / (1024**3) * bits / 16
    return None


# THE DEVICE CEILING (the author's ruling, addendum 35 tightened):
# llama-server can only use the iGPU's carve-out - ~16 GiB of
# unified memory - not the whole 30 GiB of system RAM. A rung whose
# file exceeds the device budget CANNOT RUN regardless of system
# RAM (the GPU can never hold it, and the CPU is useless for this
# experiment); skip before any download.
DEVICE_LIMIT_GIB = 16.0


def find_rung_file(names: list[str] | tuple[str, ...], rung: str) -> str | None:
    tok = rung.lower()
    for f in names:
        low = f.lower()
        if not low.endswith(".gguf") or "mmproj" in low:
            continue
        # f16 IS a rung now (session 40, addendum 30 - the full-
        # capacity pass measures (f16, f16, f16)); the f16-source
        # exclusion below applies to QUANT rungs only: an f16 file
        # is never the QUANTIZE SOURCE for the f16 rung (nothing to
        # quantize), so for tok == f16 the search wants the shipped
        # f16 GGUF and must not fall through to the skip.
        if tok == "f16":
            if "f16" in low or "fp16" in low:
                return f
            continue
        if "f16" in low or "fp16" in low or "bf16" in low:
            continue
        # exact rung-name match, not substring: 'q1_0' must not match
        # 'tq1_0.gguf' and 'q2_k' must not match 'q2_k_s.gguf' (the
        # substring bug reported Q1_0/Q2_0/Q2_K as ready when only the
        # neighbor rung's file existed)
        stem = low[: -len(".gguf")]
        if stem.endswith("-" + tok) or stem.endswith("." + tok) or stem.endswith("_" + tok):
            return f
    return None


def find_f16_files(names: list[str]) -> list[str]:
    singles, shards = [], []
    for f in names:
        low = f.lower()
        if not low.endswith(".gguf") or "mmproj" in low:
            continue
        if "00001-of-" in low and ("f16" in low or "fp16" in low):
            prefix = low.split("00001-of-")[0]
            shards.append(
                [n for n in names if n.lower().startswith(prefix) and n.lower().endswith(".gguf")]
            )
        elif "f16" in low or "fp16" in low:
            singles.append(f)
    if shards:
        return sorted(shards[0], key=lambda s: s.lower())
    for f in singles:
        if f.lower().endswith(("-f16.gguf", "-fp16.gguf")):
            return [f]
    return [singles[0]] if singles else []


def has_safetensors(names: list[str]) -> bool:
    return any(f.lower().endswith(".safetensors") for f in names)


def st_source_complete(st_dir: str) -> bool:
    """A safetensors-source is COMPLETE only when every shard named in
    its own model.safetensors.index.json exists on disk (session 40,
    addendum 27, found in the full-capacity run): the old guard was
    'at least one *.safetensors exists', so a PARTIAL download - the
    earlier run interrupted mid-shard - passed the skip guard, the
    re-download never happened, and the converter died on
    model-00001-of-00002.safetensors not found. Unsharded repos (no
    index) are complete iff their single shard is present."""
    if not os.path.isdir(st_dir):
        return False
    shards = sorted(glob.glob(os.path.join(st_dir, "*.safetensors")))
    if not shards:
        return False
    index_path = os.path.join(st_dir, "model.safetensors.index.json")
    if not os.path.isfile(index_path):
        return True
    try:
        with open(index_path, encoding="utf-8") as f:
            index = json.load(f)
        needed = sorted(set((index.get("weight_map") or {}).values()))
    except (OSError, ValueError, AttributeError):
        return False
    if not needed:
        return True
    on_disk = {os.path.basename(p) for p in shards}
    return all(name in on_disk for name in needed)


def has_pytorch_bin(names: list[str]) -> bool:
    """pytorch_model.bin (+ sharded index) - the legacy pickle format the
    pinned llama.cpp converter loads natively (conversion/base.py falls
    back to pytorch_model*.bin when no safetensors parts exist; addendum 81
    - the MiniCPM-2B/1B-sft-bf16 repos ship bin-only)."""
    return any(
        f.lower().endswith("pytorch_model.bin") or f.lower().startswith("pytorch_model-00001-of-")
        for f in names
    )


def resolve_f16_local(famdir: str) -> str | None:
    """Local f16/fp16/bf16 GGUF (fp16 does NOT match a *f16* glob).
    A quantized file must never resolve as the f16 source: 'bf16' in
    the FAMILY name made the MiniCPM-*-sft-bf16 family's own -Q8_0.gguf
    match the glob, and llama-quantize died with 'input and output
    files are the same' (session 34, addendum 30)."""
    if not os.path.isdir(famdir):
        return None
    hits = []
    for pat in ("*f16*.gguf", "*fp16*.gguf", "*bf16*.gguf"):
        hits += glob.glob(os.path.join(famdir, pat))
    quant_sufs = ("q8_0", "q6_k", "q5_k", "q4_k", "q4_0", "q3_k", "q2_k", "q8_0")
    hits = [
        h
        for h in hits
        if "mmproj" not in os.path.basename(h).lower()
        and not os.path.basename(h).lower().endswith(tuple(s + ".gguf" for s in quant_sufs))
    ]
    return sorted(hits)[0] if hits else None


HUB_CALL_TIMEOUT_S = 60.0


def _with_timeout(fn, what: str):
    """Run a hub metadata call under a hard timeout: huggingface_hub
    uses requests with timeout=None, so a dead connection or a
    stalled DNS hangs FOREVER in total silence (the zero-network-
    activity hang). On timeout, raise RuntimeError with the class
    name the error taxonomy reads (network_failed)."""
    import concurrent.futures

    def run():
        return fn()

    pool = concurrent.futures.ThreadPoolExecutor(max_workers=1)
    try:
        fut = pool.submit(run)
        return fut.result(timeout=HUB_CALL_TIMEOUT_S)
    except concurrent.futures.TimeoutError as e:
        raise RuntimeError(f"hub timeout ({what}, > {HUB_CALL_TIMEOUT_S:g}s)") from e
    finally:
        pool.shutdown(wait=False)


def local_rung(famdir: str, rung: str) -> str | None:
    if not os.path.isdir(famdir):
        return None
    f = find_rung_file(os.listdir(famdir), rung)
    return os.path.join(famdir, f) if f else None


def is_valid_gguf(path: str) -> bool:
    """THE MAGIC CHECK: a real GGUF starts with the 'GGUF' magic.
    A partially-written file (an interrupted quantization - the
    SIGINT-mid-quantize incident: 0.16 GiB of a 0.58 GiB IQ3_XXS,
    'invalid magic characters' on every launch) fails this check
    and the acquire path deletes + re-quantizes it instead of
    trusting the file's existence."""
    try:
        with open(path, "rb") as fh:
            return fh.read(4) == b"GGUF"
    except OSError:
        return False


# =========================================================== phase 1


def acquire(
    fam: str,
    famdir: str,
    rung: str,
    model_repo: str,
    model_files: list[str],
    source_repo: str,
    source_files: list[str],
    dry_run: bool,
) -> tuple[str | None, str]:
    """Phase 1: make sure the rung file, or the data to create it,
    is on disk. Returns (path_or_None, plan).
    Memory shortcut (addendum 35): rungs whose estimated size cannot
    fit in system RAM (minus the OS/KV reserve) are skipped BEFORE any
    download - no time spent on rungs the machine cannot run at all.
    Disk is checked the same way (source files can be 2x the rung)."""
    if not dry_run:
        # the hub is a REAL-run dependency only: every download branch
        # below returns before touching the network when dry_run - the
        # addendum-108 contract is that a dry run benches nothing and
        # downloads nothing, so it must not require the dependency
        # either (the old unconditional assert fired on hub-less
        # machines even though nothing would have been downloaded)
        require_hub()
        assert hf_hub_download is not None and snapshot_download is not None
    # typed handles: every call site below is behind a dry_run return
    # or the assert above, so the callable invariant holds at runtime;
    # the cast documents it for the type checker without a nonzero-cost
    # runtime assert at each call site
    hub_get = cast("Any", hf_hub_download)
    snap_get = cast("Any", snapshot_download)
    os.makedirs(famdir, exist_ok=True)
    if local_rung(famdir, rung):
        return local_rung(famdir, rung), "local file"

    # feasibility shortcut, before any network traffic
    sizes = remote_file_sizes(source_repo) or remote_file_sizes(model_repo)
    rung_est = estimate_rung_gib(rung, model_files, source_files, sizes)
    if rung_est is not None and rung_est > DEVICE_LIMIT_GIB:
        print(
            f"  [1] {rung}: estimated {rung_est:.1f} GiB exceeds the "
            f"device budget {DEVICE_LIMIT_GIB:.0f} GiB (the iGPU "
            "carve-out llama-server can use) - CANNOT RUN on this "
            "machine, skipping before download (addendum 35, tightened)"
        )
        return None, "infeasible: exceeds the device budget"
    disk = free_disk_gib(famdir)
    if rung_est is not None and disk is not None:
        need = rung_est * 2 if rung_est else 0
        if disk < need:
            print(
                f"  [1] {rung}: estimated {rung_est:.1f} GiB rung (worst "
                f"case {need:.1f} GiB with source) but only {disk:.1f} "
                "GiB free on disk - fix disk space; attempting anyway "
                "(local files may already exist)"
            )
    repo_file = find_rung_file(model_files, rung)
    if repo_file:
        if dry_run:
            return None, f"download {model_repo}/{repo_file}"
        try:
            print(f"  [1] downloading {model_repo}/{repo_file} (output hidden; shown on error)")
            hub_get(model_repo, repo_file, local_dir=famdir)
        except Exception as e:
            fail(1, rung, f"download of {model_repo}/{repo_file} failed: {e}", GUIDE[1])
        p = local_rung(famdir, rung)
        if not p:
            fail(1, rung, "downloaded file not found afterwards", GUIDE[1])
        return p, f"downloaded {model_repo}/{repo_file}"

    if resolve_f16_local(famdir):
        return None, "quantize from local f16"
    f16_names = find_f16_files(source_files)
    if f16_names:
        if dry_run:
            return None, (f"download f16 from {source_repo} ({'+'.join(f16_names)}), quantize")
        try:
            for name in f16_names:
                print(f"  [1] downloading {source_repo}/{name} (output hidden; shown on error)")
                hub_get(source_repo, name, local_dir=famdir)
        except Exception as e:
            fail(1, rung, f"f16 download from {source_repo} failed: {e}", GUIDE[1])
        if not resolve_f16_local(famdir):
            fail(1, rung, "f16 download finished but file is missing", GUIDE[1])
        return None, f"downloaded f16 from {source_repo}, quantize"
    if has_safetensors(source_files):
        st_dir = os.path.join(famdir, "safetensors-source")
        if dry_run or st_source_complete(st_dir):
            return None, f"safetensors from {source_repo}, convert + quantize"
        try:
            print(
                f"  [1] downloading safetensors from {source_repo} "
                "(safetensors + configs only; once per family; "
                "output hidden; shown on error)"
            )
            snap_get(
                source_repo,
                local_dir=st_dir,
                allow_patterns=[
                    "*.safetensors",
                    "*.json",
                    "*.txt",
                    "*.jinja",
                    "additional_chat_templates/*.jinja",
                    "tokenizer.model",
                    "tokenizer.model.v3",
                ],
            )
        except Exception as e:
            fail(1, rung, f"safetensors download from {source_repo} failed: {e}", GUIDE[1])
        if not glob.glob(os.path.join(st_dir, "*.safetensors")):
            fail(1, rung, "snapshot download finished, no safetensors found", GUIDE[1])
        if not st_source_complete(st_dir):
            print("  [1] WARNING: shard index names missing shards - re-downloading")
            snap_get(
                source_repo,
                local_dir=st_dir,
                allow_patterns=[
                    "*.safetensors",
                    "*.json",
                    "*.txt",
                    "*.jinja",
                    "additional_chat_templates/*.jinja",
                    "tokenizer.model",
                    "tokenizer.model.v3",
                ],
            )
            if not st_source_complete(st_dir):
                fail(
                    1,
                    rung,
                    "snapshot download finished but shards named in "
                    "model.safetensors.index.json are still missing",
                    GUIDE[1],
                )
        return None, f"safetensors from {source_repo}, convert + quantize"
    if has_pytorch_bin(source_files):
        st_dir = os.path.join(famdir, "safetensors-source")
        if dry_run or (
            os.path.isdir(st_dir) and glob.glob(os.path.join(st_dir, "pytorch_model*.bin"))
        ):
            return None, (f"pytorch_model.bin from {source_repo}, convert + quantize")
        try:
            print(
                f"  [1] downloading pytorch_model.bin from {source_repo} "
                "(weights + configs; output hidden; shown on error)"
            )
            snap_get(
                source_repo,
                local_dir=st_dir,
                allow_patterns=[
                    "pytorch_model*.bin",
                    "*.json",
                    "*.txt",
                    "*.jinja",
                    "additional_chat_templates/*.jinja",
                    "tokenizer.model",
                    "tokenizer.model.v3",
                ],
            )
        except Exception as e:
            fail(1, rung, f"pytorch_model.bin download from {source_repo} failed: {e}", GUIDE[1])
        if not glob.glob(os.path.join(st_dir, "pytorch_model*.bin")):
            fail(1, rung, "bin download finished, no pytorch_model*.bin found", GUIDE[1])
        return None, f"pytorch_model.bin from {source_repo}, convert + quantize"
    fail(
        1,
        rung,
        f"no {rung} file, no f16 GGUF, no safetensors, no "
        f"pytorch_model.bin in {source_repo} - nothing to download or "
        "quantize from",
        GUIDE[1],
    )


# =========================================================== ARC questions


def _http_get_json(
    url: str,
    params: dict[str, str | int] | None = None,
    timeout: int = 60,
    retries: int = 4,
) -> Any:
    if params:
        url = url + "?" + urllib.parse.urlencode(params)
    last_err = None
    for attempt in range(retries):
        try:
            with urllib.request.urlopen(url, timeout=timeout) as resp:
                return json.loads(resp.read().decode("utf-8"))
        except Exception as e:
            last_err = e
            wait = 5 * (attempt + 1)
            print(
                f"    http get failed (attempt {attempt + 1}/{retries}): {e} - retrying in {wait}s",
                file=sys.stderr,
            )
            time.sleep(wait)
    raise RuntimeError(f"http get failed after {retries} attempts: {url}") from last_err


def get_metadata_json(url: str, timeout: int = 30) -> Any:
    """Return public Hugging Face JSON, with curl as a network fallback.

    This is for public metadata only; authenticated downloads stay in the
    existing hub helpers. Both paths use a browser user agent because the
    sandbox's direct urllib connection is periodically closed by the hub.
    """
    if timeout <= 0:
        raise ValueError("timeout must be positive")
    request = urllib.request.Request(
        url,
        headers={"User-Agent": "Mozilla/5.0", "Accept": "application/json"},
    )
    try:
        with urllib.request.urlopen(request, timeout=timeout) as resp:
            return json.loads(resp.read().decode("utf-8"))
    except Exception as url_error:
        import subprocess

        try:
            result = subprocess.run(
                [
                    "curl",
                    "-A",
                    "Mozilla/5.0",
                    "-fsSL",
                    "-H",
                    "Accept: application/json",
                    "--max-time",
                    str(timeout),
                    url,
                ],
                capture_output=True,
                text=True,
                timeout=timeout + 5,
            )
        except (OSError, subprocess.TimeoutExpired) as curl_error:
            raise RuntimeError(f"metadata fetch failed: {url}") from curl_error
        if result.returncode != 0:
            detail = result.stderr.strip()
            raise RuntimeError(
                f"metadata fetch failed ({result.returncode}): {url}: {detail}"
            ) from url_error
        try:
            return json.loads(result.stdout)
        except ValueError as error:
            raise RuntimeError(f"metadata response was not JSON: {url}") from error


ARC_NUM_DEFAULT = 1172  # full ARC-Challenge test split (author ruling 2026-09-23)
