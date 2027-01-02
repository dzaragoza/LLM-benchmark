#!/usr/bin/env python3
"""convert_quant.py -- the llama.cpp conversion/quantization interface
(bottom layer).

Everything that shells out to llama.cpp conversion tooling lives here
and nothing else shells out to it: safetensors -> f16 conversion with
the pinned converter (./llama.cpp/convert_hf_to_gguf.py, checkout
f1abd29) and f16 -> rung quantization with the pinned llama-quantize
binary (build b13865, version 1.3.0-dev). Not a CLI - the orchestrator imports it.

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
from bench.contracts import warn_contract

QUANTIZE_BIN = os.path.join(
    ".", "llama-b13865", "llama-quantize.exe" if os.name == "nt" else "llama-quantize"
)
CONVERTER = "./infra/run_converter.py"

GUIDE = {
    2: [
        "converter deps: pip install -r requirements.txt "
        "(needs transformers, torch, gguf, sentencepiece, protobuf)",
        "pinned converter missing: ./llama.cpp must be the matching checkout",
        "quantizer missing: place the b13865 build at ./llama-b13865/",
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
    warn_contract(
        "pre",
        "convert.command",
        bool(cmd) and all(isinstance(arg, str) and bool(arg) for arg in cmd),
        f"invalid command vector: {cmd!r}",
    )
    with open(log_path, "w", encoding="utf-8") as log:
        r = subprocess.run(cmd, stdout=log, stderr=subprocess.STDOUT)
    warn_contract(
        "post", "convert.log_captured", os.path.isfile(log_path), f"missing tool log: {log_path}"
    )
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


def create(fam: str, famdir: str, rung: str, plan: str = "", dry_run: bool = False) -> str | None:
    """Phase 2: ensure the rung file exists locally. Returns its path
    (None on dry run with nothing to do)."""
    warn_contract(
        "pre",
        "convert.create_request",
        bool(fam and famdir and rung),
        f"invalid conversion request: {(fam, famdir, rung)!r}",
    )
    st_dir = os.path.join(famdir, "safetensors-source")
    convert_log = os.path.join(famdir, "convert-f16.log")

    def validate(path: str, name: str, require_smoke: bool, reference: str | None = None) -> None:
        gguf_contract.validate_gguf(
            path,
            source_dir=st_dir if os.path.isdir(st_dir) else None,
            log_path=convert_log if os.path.isfile(convert_log) else None,
            smoke_log_path=os.path.join(famdir, f"contract-{name}.log"),
            require_smoke=require_smoke,
            reference_path=reference,
        )
        warn_contract(
            "post",
            "convert.validated_file",
            os.path.isfile(path),
            f"validated file is missing: {path}",
        )

    p = hf_download.local_rung(famdir, rung)
    if p:
        if not dry_run:
            f16 = hf_download.resolve_f16_local(famdir)
            f16_ready = bool(f16 and gguf_contract.marker_valid(f16, require_smoke=True))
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
        # the pinned converter (f1abd29) has NO generic --chat-template flag -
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
        warn_contract(
            "post",
            "convert.f16_output",
            f16 is not None and os.path.isfile(f16),
            f"f16 output is missing: {f16!r}",
        )
        print(f"  [2] f16 rung - {os.path.basename(f16)} is the rung file (no quantize step)")
        return f16
    out = os.path.join(famdir, f"{fam}-{rung}.gguf")
    log = os.path.join(famdir, f"quantize-{rung}.log")
    cmd = [QUANTIZE_BIN, f16, out, rung]
    print(f"  [2] quantizing {os.path.basename(f16)} -> {rung} (output hidden; shown on error)")
    rc = run_quiet(cmd, log, 2, rung, "llama-quantize run")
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
    warn_contract(
        "post", "convert.output_exists", os.path.isfile(out), f"quantized output is missing: {out}"
    )
    return out
