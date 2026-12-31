#!/usr/bin/env python3
"""convert_quant.py -- the llama.cpp conversion/quantization interface
(bottom layer).

Everything that shells out to llama.cpp conversion tooling lives here
and nothing else shells out to it: safetensors -> f16 conversion with
the pinned converter (./llama.cpp/convert_hf_to_gguf.py, checkout
b29c606e2) and f16 -> rung quantization with the pinned llama-quantize
binary (build b11669). Not a CLI - the orchestrator imports it.

Create stage of the pipeline (its phase 2).

Imported by full_benchmark.py; file helpers shared from hf_download.py.
"""

from __future__ import annotations

import glob
import os
import subprocess
import sys
from typing import NoReturn

import infra.gguf_contract as gguf_contract
import infra.hf_download as hf_download

QUANTIZE_BIN = os.path.join(
    ".", "llama-b11669", "llama-quantize.exe" if os.name == "nt" else "llama-quantize"
)
CONVERTER = "./infra/run_converter.py"

IMATRIX_BIN = os.path.join(
    ".", "llama-b11669", "llama-imatrix.exe" if os.name == "nt" else "llama-imatrix"
)

# types the b11669 quantizer refuses without an importance matrix
# (llama-quantize: "this quantization requires an importance matrix")
IMATRIX_RUNGS = {
    "IQ1_S",
    "IQ1_M",
    "TQ1_0",
    "TQ2_0",
    "IQ2_XXS",
    "IQ2_XS",
    "IQ2_S",
    "IQ2_M",
    "Q2_K_S",
    "IQ3_XXS",
    "IQ3_XS",
    "IQ3_S",
    "IQ3_M",
    "IQ4_NL",
    "IQ4_XS",
    "Q1_0",
    "Q2_0",
}

# calibration text for the imatrix: the full arena English sample
# (arena/english_sample.json) flattened to plain text by
# build_imatrix_corpus.py (all 5000 conversations, every turn)
IMATRIX_CORPUS = "./data/imatrix-corpus.txt"


def _device_lost(log: str) -> bool:
    """the vulkan device-lost signature in a tool's log (the RADV
    OOM path: 'Not enough memory for command submission' ->
    'device lost on Vulkan0'). Used by the imatrix retry - a
    transient driver failure deserves one retry, a persistent tool
    failure does not."""
    try:
        with open(log, errors="replace") as fh:
            return "device lost" in fh.read()
    except OSError:
        return False


def ensure_imatrix(fam: str, famdir: str, f16: str) -> str | None:
    """Build the family's importance matrix once (from the f16, with the
    repo corpus as calibration text) and return its path. llama-imatrix
    writes <f16>.imatrix next to the model; reused on reruns."""
    out = f16 + ".imatrix"
    if os.path.isfile(out):
        return out
    txt = os.path.join(famdir, "imatrix-calib.txt")
    # every quantized tensor needs imatrix data or llama-quantize bails
    # out ("Missing importance matrix ... in a very low-bit
    # quantization"); the full arena corpus (10 MB, built once by
    # build_imatrix_corpus.py) exercises every tensor
    if not os.path.isfile(IMATRIX_CORPUS):
        import subprocess

        print("  [2] building the imatrix calibration corpus from the arena sample")
        r = subprocess.run([sys.executable, "build_imatrix_corpus.py"], cwd=".")
        if r.returncode != 0 or not os.path.isfile(IMATRIX_CORPUS):
            fail(
                2,
                "imatrix",
                "could not build the calibration corpus (build_imatrix_corpus.py failed)",
                GUIDE[2],
            )
    # THE CALIB IS IDEMPOTENT: if txt exists (a hardlink of the
    # corpus from a previous attempt, or a copy), reuse it - the
    # content is identical, the inode does not matter. The retry
    # path previously fell into shutil.copyfile's SameFileError
    # (the existing calib IS a link of the corpus, same inode),
    # build_crashing every subsequent IQ rung of the family forever
    # (the 2,597-record flood in the state).
    if not os.path.isfile(txt):
        try:
            os.link(IMATRIX_CORPUS, txt)
        except OSError:
            import shutil

            shutil.copyfile(IMATRIX_CORPUS, txt)
    log = os.path.join(famdir, "imatrix.log")
    print(
        f"  [2] computing importance matrix from {os.path.basename(f16)} "
        "(output hidden; shown on error)"
    )

    # THE GENTLE IMATRIX (the vulkan guard): the default submission
    # (batch 2048 x 4 seqs) trips RADV's 'Not enough memory for
    # command submission' -> device lost -> the machine can crash.
    # A quarter of the batch (512) keeps the command buffers small -
    # the imatrix quality is a per-tensor statistic, insensitive to
    # the batch shape.
    def imatrix_cmd() -> list[str]:
        return [IMATRIX_BIN, "-m", f16, "-f", txt, "-o", out, "--no-ppl", "--batch-size", "512"]

    rc = run_quiet(imatrix_cmd(), log, 2, "imatrix", "llama-imatrix run")
    if rc != 0 and _device_lost(log):
        # THE DEVICE-LOST RETRY: a transient driver OOM (the common
        # case on the iGPU) - one gentle retry after the device
        # settles; a persistent failure fails as before
        print("  [2] imatrix: device lost (a transient driver OOM) - retrying once")
        if os.path.isfile(out):
            os.remove(out)  # a partial imatrix is never trusted
        rc = run_quiet(imatrix_cmd(), log, 2, "imatrix", "llama-imatrix run (retry)")
    if rc != 0 or not os.path.isfile(out):
        fail(2, "imatrix", f"llama-imatrix failed (full log: {log})", GUIDE[2])
    return out


GUIDE = {
    2: [
        "converter deps: pip install -r requirements.txt "
        "(needs transformers, torch, gguf, sentencepiece, protobuf)",
        "pinned converter missing: ./llama.cpp must be the matching checkout",
        "quantizer missing: place the b11669 build at ./llama-b11669/",
        "RAM/disk: f16 conversion needs several GB of each",
        "disk space: free some (the f16 gguf is written next to its "
        "source; both live together until the verified delete)",
        "GGUF contract: fix the converter special-token metadata, then delete the "
        "invalid GGUF and its .contract-v*.json sidecar before rerunning",
    ],
}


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


def run_quiet(cmd: list[str], log_path: str, phase: int, rung: str, what: str) -> int:
    """Quiet tooling (author ruling, addendum 38): the converter's and
    quantizer's stdout/stderr is captured to log_path and printed
    only when the tool fails - success stays silent."""
    with open(log_path, "w", encoding="utf-8") as log:
        r = subprocess.run(cmd, stdout=log, stderr=subprocess.STDOUT)
    if r.returncode != 0:
        print()
        print(f"--- output of the failed {what} (full log: {log_path}) ---")
        try:
            with open(log_path, encoding="utf-8") as f:
                tail = f.read()
            print(tail if tail.strip() else "(no output captured)")
        except OSError:
            print("(log unreadable)")
        print("--- end of tool output ---")
    return r.returncode


def _missing_imatrix_tensors(log: str) -> list[str]:
    """Tensor names from a failed llama-quantize log that bail out with
    'Missing importance matrix for tensor X' - tensors no forward pass
    ever exercises (hybrid SSM/attention layers; the imatrix collector
    only records executed multiplications), so no corpus can cover
    them."""
    names: list[str] = []
    try:
        with open(log, encoding="utf-8") as f:
            for line in f:
                if "Missing importance matrix for tensor" in line:
                    name = (
                        line.split("Missing importance matrix for tensor", 1)[1].strip().split()[0]
                    )
                    if name and name not in names:
                        names.append(name)
    except OSError:
        pass
    return names


def _add_overrides(famdir: str, overrides: str, names: list[str]) -> list[str]:
    """Persist Q8_0 overrides for the imatrix-less tensors (one per line,
    'name=q8_0'). Existing entries are kept - the file accumulates across
    rungs and reruns (every very-low-bit rung hits the same dead tensors,
    so the first failure teaches the rest)."""
    known = set()
    if os.path.isfile(overrides):
        with open(overrides, encoding="utf-8") as f:
            known = {ln.split("=", 1)[0].strip() for ln in f if "=" in ln}
    added: list[str] = []
    with open(overrides, "a", encoding="utf-8") as f:
        for n in sorted(names):
            base = n.rsplit(".", 1)[0]  # strip the trailing '.weight'
            if base not in known:
                f.write(f"{base}=q8_0\n")
                known.add(base)
                added.append(base)
    return added


def create(fam: str, famdir: str, rung: str, plan: str = "", dry_run: bool = False) -> str | None:
    """Phase 2: ensure the rung file exists locally. Returns its path
    (None on dry run with nothing to do)."""
    st_dir = os.path.join(famdir, "safetensors-source")
    convert_log = os.path.join(famdir, "convert-f16.log")

    def validate(
        path: str, name: str, require_smoke: bool, reference: str | None = None
    ) -> None:
        gguf_contract.validate_gguf(
            path,
            source_dir=st_dir if os.path.isdir(st_dir) else None,
            log_path=convert_log if os.path.isfile(convert_log) else None,
            smoke_log_path=os.path.join(famdir, f"contract-{name}.log"),
            require_smoke=require_smoke,
            reference_path=reference,
        )

    p = hf_download.local_rung(famdir, rung)
    if p:
        if not dry_run:
            f16 = hf_download.resolve_f16_local(famdir)
            f16_ready = bool(
                f16 and gguf_contract.marker_valid(f16, require_smoke=True)
            )
            require_smoke = rung.lower() == "f16" or not f16_ready
            validate(p, rung, require_smoke)
        return p
    if dry_run:
        return None
    f16 = hf_download.resolve_f16_local(famdir)
    if f16:
        validate(f16, "F16", True)
    has_st = os.path.isdir(st_dir) and (
        hf_download.st_source_complete(st_dir)
        or glob.glob(os.path.join(st_dir, "pytorch_model*.bin"))
    )
    if not f16 and not has_st:
        print(
            f"  [2] no local source to build {rung} from "
            "(no rung file, no f16, no safetensors-source)"
        )
        return None
    if not f16:
        out_f16 = os.path.join(famdir, fam + "-f16.gguf")
        # addendum 48: the disk check is a HARD GATE before the
        # conversion starts, not a warning - the f16 write is the
        # pipeline's transient peak (source + gguf live together until
        # the verified delete), and dying mid-write leaves a corrupt
        # partial gguf that the next run's local_rung could trust
        src_gib = (
            sum(
                os.path.getsize(os.path.join(st_dir, f))
                for f in os.listdir(st_dir)
                if os.path.isfile(os.path.join(st_dir, f))
            )
            / (1024**3)
            if os.path.isdir(st_dir)
            else 0.0
        )
        disk = hf_download.free_disk_gib(famdir)
        if disk is not None and disk < src_gib:
            print(
                f"  [2] f16 conversion needs ~{src_gib:.1f} GiB free "
                f"(the f16 is roughly the source's tensor payload) but only "
                f"{disk:.1f} GiB is free - free disk space and rerun; "
                "the script resumes from this phase"
            )
            fail(2, rung, "not enough disk for the f16 conversion", GUIDE[2])
        print(
            "  [2] converting safetensors -> f16 (pinned converter; output hidden; shown on error)"
        )
        log = convert_log
        # the pinned converter (b29c606e2) has NO --chat-template flag -
        # it reads the template itself from the model dir (tokenizer_config.json's
        # chat_template, else chat_template.jinja) and embeds it in the gguf
        rc = run_quiet(
            [
                sys.executable,
                CONVERTER,
                "--contract-source",
                st_dir,
                st_dir,
                "--outfile",
                out_f16,
                "--outtype",
                "f16",
            ],
            log,
            2,
            rung,
            "safetensors -> f16 conversion",
        )
        if rc != 0 or not os.path.isfile(out_f16):
            if os.path.isfile(out_f16):
                os.remove(out_f16)
            fail(2, rung, f"f16 conversion failed (full log: {log})", GUIDE[2])
        try:
            validate(out_f16, "F16", True)
        except gguf_contract.ContractViolationError:
            if os.path.isfile(out_f16):
                os.remove(out_f16)
            raise
        f16 = out_f16
        # the tensors are dead weight once the f16 exists (addendum 42):
        # every further quant comes from the f16, never the safetensors.
        # Deleted only after the conversion is verified on disk.
        import shutil

        st_dir = os.path.join(famdir, "safetensors-source")
        if os.path.isdir(st_dir):
            shutil.rmtree(st_dir)
            print("  [2] safetensors-source deleted (the f16 is the quant source from here)")
    # session 40, addendum 30: the f16 rung IS the f16 - no quantize
    # step (the full-capacity pass measures (f16, f16, f16); quanting
    # f16 -> f16 through llama-quantize would be a wasteful copy)
    if rung.lower() == "f16":
        print(f"  [2] f16 rung - {os.path.basename(f16)} is the rung file (no quantize step)")
        return f16
    out = os.path.join(famdir, f"{fam}-{rung}.gguf")
    log = os.path.join(famdir, f"quantize-{rung}.log")
    overrides = os.path.join(famdir, "imatrix-overrides.txt")

    def build_cmd() -> list[str]:
        cmd: list[str] = [QUANTIZE_BIN]
        if rung.upper() in IMATRIX_RUNGS:
            imx = ensure_imatrix(fam, famdir, f16)
            if imx:
                cmd += ["--imatrix", imx]
                print(f"  [2] using importance matrix {os.path.basename(imx)}")
        if os.path.isfile(overrides):
            cmd += ["--tensor-type-file", overrides]
            print(f"  [2] using tensor overrides {os.path.basename(overrides)}")
        return cmd + [f16, out, rung]

    print(f"  [2] quantizing {os.path.basename(f16)} -> {rung} (output hidden; shown on error)")
    rc = run_quiet(build_cmd(), log, 2, rung, "llama-quantize run")
    # the retry LOOP: each failed attempt surfaces the NEXT dead tensor
    # (llama-quantize bails on the first missing one it meets); the
    # overrides file accumulates them and the next attempt gets further,
    # until a pass adds nothing new and the run either succeeds or fails
    # for a real reason. A whole hybrid layer can be dead (attn_q/k/v/
    # output, ffn_gate/up/down - a dozen-plus tensors), and each attempt
    # dies cheap at the first check, so the bound only needs to exceed
    # the tensor count of one layer; 64 is comfortably that
    for _ in range(64):
        if rc == 0:
            break
        missing = _missing_imatrix_tensors(log)
        if not missing:
            break
        added = _add_overrides(famdir, overrides, missing)
        if not added:
            break
        print(f"  [2] retrying {rung}: the imatrix can never cover these")
        print("      (hybrid-architecture tensors that no forward pass exercises);")
        print(f"      they quantize to Q8_0 instead: {', '.join(added)}")
        rc = run_quiet(build_cmd(), log, 2, rung, "llama-quantize run")
    if rc != 0 or not os.path.isfile(out):
        # a failed llama-quantize leaves a TRUNCATED partial output that
        # the next run's local_rung would trust as ready (the 9-corrupt-
        # files lesson: 'invalid magic characters' on load) - delete it
        if os.path.isfile(out):
            os.remove(out)
            print("  [2] removed the partial output of the failed run")
        fail(2, rung, f"llama-quantize failed (full log: {log})", GUIDE[2])
    try:
        validate(out, rung, False, f16)
    except gguf_contract.ContractViolationError:
        if os.path.isfile(out):
            os.remove(out)
        raise
    return out
