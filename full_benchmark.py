#!/usr/bin/env python3
"""full_benchmark.py -- the exam2 benchmark envelope.

One command: python3 full_benchmark.py --task exam2. Each of the 256
roster models runs Q4_0/q4_0/q4_0: 256 matched cells. Historical Q5_0
cells remain in state/results but are not scheduled. Exam2 uses separate
state, results, and ledger paths from exam1;
console output appends to the shared results.txt.

The envelope owns the requirements check, the git pull/push rail,
the crash commit, the SIGINT clean shutdown, the artifact ledger,
and the log truncation.

Everything is IDEMPOTENT and RESUMABLE: state is rewritten after
every candidate; rerun the same command to resume."""

from __future__ import annotations

import argparse
import glob
import json
import os
import signal
import sys
import time
from typing import Any

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import bench.tee_output as tee_output
import infra.convert_quant as convert_quant
import infra.git_ops as git_ops
import infra.hf_download as hf_download
import infra.llama_server as llama_server
from bench import state_store as _state_store

kill_stale_server = llama_server.kill_stale_server

QUANTIZE_BIN = convert_quant.QUANTIZE_BIN
MODELS_DIR_DEFAULT = "./models"
STATE_FILE_DEFAULT = "./state/exam2-benchmark-state.json"
RESULTS_FILE_DEFAULT = "./results.txt"
SERVER_BIN = llama_server.find_server()

# =========================================================== state


def stamp(msg: str) -> None:
    print(f"[{time.strftime('%Y-%m-%dT%H:%M:%S')}] {msg}")


def load_state(path: str) -> dict[str, Any]:
    return _state_store.load_state(path)


def save_state(path: str, state: dict[str, Any]) -> None:
    with open(path, "w") as f:
        json.dump(state, f, indent=1)


def stamp_disk(state: dict[str, Any], path: str) -> None:
    """The RUN'S OWN disk reading (session 40, addendum 51): the run
    stamps its machine's free disk and hostname into the state file,
    so the live page always reports the benchmark machine's headroom
    no matter which machine regenerates the page (the addendum-50
    fix made the page name the host; this makes the page carry the
    run's number itself)."""
    import socket

    try:
        free = hf_download.free_disk_gib(os.path.dirname(os.path.abspath(path)) or ".")
    except Exception:
        return
    if free is not None:
        state["disk"] = {
            "free_gib": round(free, 1),
            "host": socket.gethostname(),
            "at": time.strftime("%Y-%m-%d %H:%M"),
        }


# =========================================================== preflight

REQ_PACKAGES = [
    "huggingface_hub",
    "transformers",
    "torch",
    "safetensors",
    "numpy",
    "gguf",
    "sentencepiece",
    "protobuf",
    "pandas",
    "pyarrow",
    "hf_transfer",
]


def check_requirements() -> None:
    """Every requirements.txt package importable in THIS interpreter.
    Silent on success; a missing package is a hard stop BEFORE any
    work begins."""
    from importlib.metadata import PackageNotFoundError, version

    missing = []
    for name in REQ_PACKAGES:
        try:
            version(name)
        except PackageNotFoundError:
            missing.append(name)
    if missing:
        sys.exit(
            "missing python packages in this interpreter: "
            + ", ".join(missing)
            + " - interpreter: "
            + sys.executable
            + " - activate the study venv and/or: python3 -m pip install -r requirements.txt"
        )


def preflight_gc() -> None:
    """THE PREFLIGHT GC (the author's ruling): run the garbage
    collector BEFORE asserting anything - a run needs 16 GiB of
    headroom on /home for the f16 downloads and the quantization
    scratch, and the stranded quants / evictable f16s from an
    abruptly-stopped previous run are the first recovery source.
    This is the SAME cleanup the runtime watchdog runs (the
    stranded-quant sweep first, then the least-likely f16 eviction),
    executed synchronously here until the headroom is met or the
    sources are exhausted. It never touches the state or the
    results - only the model files the runtime rules would delete
    anyway."""
    import exhaustive_run as R

    free = R._free_gib()
    if free > R.GC_THRESHOLD_GIB:
        return  # the headroom already there
    print(f"[preflight] free {free:.1f} GiB <= {R.GC_THRESHOLD_GIB:g} GiB - running the gc first")
    # the same exclusions the watchdog uses: nothing active yet
    R._GC_POOL.clear()
    R._GC_POOL.extend(R.the_pool())
    guard = 0
    while R._free_gib() <= R.GC_THRESHOLD_GIB and guard < 1000:
        guard += 1
        # 1. the stranded-quant sweep (crash leftovers), newest kept
        stranded = R._stranded_quants("models", set())
        if stranded:
            for p in stranded:
                os.remove(p)
                print(f"[preflight] gc: removed stranded {os.path.basename(p)}")
            continue
        # 2. the least-likely f16 eviction
        victim = R._least_likely_f16("models", set(), R._GC_DONE_SET, R._GC_POOL)
        if not victim:
            break  # the sources exhausted: the assert will fire with the reason
        os.remove(victim)
        print(f"[preflight] gc: evicted the f16 of {os.path.basename(os.path.dirname(victim))}")
    free = R._free_gib()
    print(f"[preflight] the gc done: {free:.1f} GiB free")


def preflight_selfcheck() -> None:
    """The behavioral self-check (the ruff --fix lesson): syntax and
    lint cannot see the failure class that costs hours - a shadowed
    name silently returning the wrong paper. Before any candidate is
    touched, THE GC RUNS (the author's ruling - the disk headroom is
    recovered from the previous run's leftovers first), then the
    exam machinery, the pool, the state and the disk are verified
    against the live code. SILENT on success (the quiet-preflight
    ruling); ANY failure refuses to start the run with a printed
    reason. ~2s."""
    import exhaustive_run as R

    # --- THE PREFLIGHT GC (the author's ruling): the disk headroom is
    # --- recovered from the previous run's leftovers BEFORE asserting;
    # --- the run needs 16 GiB for the f16 downloads + quant scratch ---
    preflight_gc()
    free = R._free_gib()
    assert free > R.GC_THRESHOLD_GIB, (
        f"only {free:.1f} GiB free on /home - the run needs "
        f"{R.GC_THRESHOLD_GIB:g} GiB of headroom (the gc exhausted the "
        f"stranded quants and the evictable f16s; free some space by hand)"
    )
    print(f"[preflight] the disk headroom: {free:.1f} GiB free")

    import bench.exam2 as E
    import exhaustive_run as R
    from bench.roster import dyadic_picks, roster_from_models_md

    inst = {"path": ["abc", "def", "ghi"]}
    assert E.score_exam("ANSWER: abc, def, ghi", inst, "stop")
    assert E.score_exam("concise work\nANSWER: abc, def, ghi", inst, "stop")
    assert not E.score_exam("ANSWER: x abc y def z ghi", inst, "stop")
    assert not E.score_exam("ANSWER: abc,def,ghi", inst, "stop")
    assert not E.score_exam("ANSWER: abc, def, ghi\nextra", inst, "stop")
    assert not E.score_exam("ANSWER: abc, ghi, def", inst, "stop")
    assert not E.score_exam("ANSWER: abc, def, ghi", inst, "length")
    assert E.score_exam("ANSWER: abc, def, ghi", inst, "time_limit")
    assert not E.score_exam("ANSWER: abc, def, gh", inst, "time_limit")
    assert not E.score_exam("I cannot solve this", inst, "stop")

    # --- the exam builders: deterministic, level-shaped ---
    c0 = E.build_chain(1, 0)
    e0 = E.build_elevator(1, 0)
    assert c0["path"] and e0["path"], "the exam papers are empty"
    assert E.build_chain(1, 0) == c0, "the chain exam is not deterministic"
    assert len(E.build_chain(1, 3)["rows"]) == 4, "level d = d+1 pairs"
    assert len(E.build_elevator(1, 3)["rows"]) == 4, "level d = d+1 pairs"

    # --- the paper: the unknown-family branch ---
    assert E.bell_window({}, "no-such-family-xyz", "models") is None

    assert R.QUANT_CELLS == [
        ("Q4_0", "q4_0", "q4_0"),
    ], "exam2 must use exactly the Q4 matched quant cell"
    assert R.LADDER == ["Q4_0"], "exam2 weight rungs are broken"

    # --- the roster: the full models.md table, param-ascending ---
    roster = dyadic_picks()
    assert roster and roster == roster_from_models_md(), (
        "the roster must be every model in md/models.md, in table order"
    )
    assert roster[0][0] == "Falcon-H1-Tiny-90M-Instruct", (
        "the roster's param-ascending order broken"
    )

    pool = R.the_pool()
    total = sum(len(R.kv_cells(rung)) for _fam, rung in pool)
    assert len(roster) == 256, f"the roster must carry 256 models, got {len(roster)}"
    assert len(pool) == len(roster) * len(R.LADDER), "exam2 must have one pool pair per model"
    assert total == 256, f"exam2 must have exactly 256 cells, got {total}"
    assert all(len(R.kv_cells(rung)) == 1 for rung in R.LADDER), (
        "each weight rung needs one matched K/V cell"
    )
    assert R.PICK_BITS == max(1, (len(pool) - 1).bit_length()), "the pick width must fit the pool"
    assert R.PICK_BITS == 8, "the 256-pair pool must use eight pick bits"
    fams = {f for f, _fam in pool}
    roster_fams = {f for f, _repo in roster}
    assert fams == roster_fams, "the grid must carry every roster model exactly once"
    if os.path.isfile(R.EXHAUSTIVE_STATE_FILE):
        with open(R.EXHAUSTIVE_STATE_FILE, encoding="utf-8") as fh:
            st = json.load(fh)
        candidates = st.get("candidates", {})
        valid_cells = set(R.QUANT_CELLS)
        historical_cells = {("Q5_0", "q5_0", "q5_0")}
        assert all(
            isinstance(key, str)
            and len(key.split("|")) == 4
            and tuple(key.split("|")[1:]) in valid_cells | historical_cells
            for key in candidates
        ), "exam2 state contains a malformed cell or an unknown current/historical quant"
        roster_keys = [
            key
            for key in candidates
            if key.split("|", 1)[0] in roster_fams and tuple(key.split("|")[1:]) in valid_cells
        ]
        assert len(roster_keys) <= total, "the current-roster Q4 candidate set exceeds the grid"

    # --- the disk: an f16 download needs headroom (the 8 GiB gate
    # plus working space); a nearly-full disk fails mid-run ---
    import infra.hf_download as hf_download

    free = hf_download.free_disk_gib(".")
    if free is not None and free < 16.0:
        sys.exit(
            f"only {free:.1f} GiB free - the run needs 16 GiB of "
            "headroom for f16 downloads and quantization scratch"
        )


def check_llama_version() -> None:
    """Require the server binary and llama.cpp checkout to report one commit."""
    import re
    import subprocess

    if SERVER_BIN is None:
        sys.exit("llama-server not found - place the b13865 build in the repo root")
    source_dir = "./llama.cpp"
    try:
        binary = subprocess.run(
            [SERVER_BIN, "--version"],
            capture_output=True,
            text=True,
            timeout=15,
            check=False,
        )
        source = git_ops.run(
            ["git", "-C", source_dir, "rev-parse", "HEAD"],
            timeout=15,
        )
    except (OSError, subprocess.TimeoutExpired) as exc:
        sys.exit(f"could not verify the llama.cpp version: {exc}")

    binary_output = (binary.stdout + binary.stderr).strip()
    if binary.returncode != 0:
        sys.exit(f"{SERVER_BIN} --version failed ({binary.returncode}): {binary_output}")
    source_commit = source.stdout.strip()
    if source.returncode != 0:
        sys.exit(
            f"git -C {source_dir} rev-parse HEAD failed ({source.returncode}): "
            f"{source.stderr.strip()}"
        )
    match = re.search(r"\bcommit ([0-9a-fA-F]{7,64})\b", binary_output)
    if match is None or re.fullmatch(r"[0-9a-fA-F]{40}|[0-9a-fA-F]{64}", source_commit) is None:
        sys.exit(
            "could not parse the llama.cpp versions - "
            f"binary output: {binary_output!r}; source HEAD: {source_commit!r}"
        )
    binary_commit = match.group(1).lower()
    source_commit = source_commit.lower()
    if not source_commit.startswith(binary_commit):
        sys.exit(
            f"llama.cpp version mismatch: {SERVER_BIN} reports commit {binary_commit}, "
            f"but {source_dir} HEAD is {source_commit} - install the binary built from "
            "that checkout or restore the matching source commit"
        )
    binary_summary = binary_output.splitlines()[0] if binary_output else "unknown binary version"
    print(f"[preflight] {binary_summary} == {source_dir} HEAD {source_commit[:12]}")


def check_tooling(args: argparse.Namespace) -> None:
    """Verify the run's tooling (real runs only; addendum 79)."""
    for path, msg in [
        (
            QUANTIZE_BIN,
            f"llama-quantize not found at {QUANTIZE_BIN} - place the b13865 build in the repo root",
        ),
        (
            "./llama.cpp/convert_hf_to_gguf.py",
            "converter not found - the llama.cpp checkout must be in the repo root",
        ),
        (SERVER_BIN or "", "llama-server not found - place the b13865 build in the repo root"),
    ]:
        if not os.path.isfile(path):
            sys.exit(msg)
    check_llama_version()


# =========================================================== git


def git_sync_check() -> None:
    """THE SYNC CHECK (the author's ruling): the run REFUSES to start
    unless the local HEAD matches the latest remote commit - the
    missed-pull incident (the machine ran pre-two-phase code with
    full confidence, hours of prospect-only sweeps) is the evidence.
    The pull itself is the OPERATOR's job now: the tool never pulls;
    it only verifies. A fetch (harmless - it updates the remote
    refs without touching the tree) precedes the comparison, so the
    check is against the ACTUAL remote, not a stale tracking ref."""
    if os.environ.get("BENCH_NO_GIT_SYNC"):
        return
    if not git_ops.inside_work_tree():
        stamp("git sync skipped - not a git work tree")
        return
    rc = git_ops.fetch()
    if rc != 0:
        stamp("git fetch failed - cannot verify the sync; fix the remote access")
        raise SystemExit(1)
    _rc, local, _err = git_ops.rev_parse("HEAD")
    local = local.strip()
    remote_rc, remote, remote_err = git_ops.rev_parse("@{u}")
    if remote_rc != 0:
        stamp(f"git sync check: no upstream configured - aborting ({remote_err.strip()[:100]})")
        raise SystemExit(1)
    remote = remote.strip()
    if local != remote:
        stamp(
            f"git OUT OF SYNC - the local HEAD {local[:8]} != the remote "
            f"{remote[:8]}; run: git pull --rebase; and restart "
            f"(the tool never pulls - the sync is the operator's)"
        )
        raise SystemExit(1)


def git_tail(args: argparse.Namespace) -> None:
    """Commit and push every artifact the study needs (addendum 78
    item 5): state, results, dumps, sidecars, logs - force-added past
    the .gitignore.

    The rule (the author's v8 ruling): models/ holds ONLY re-
    downloadable or re-creatable data (quants and safetensors
    sources); every benchmark OUTPUT - exam answers, server and
    quantize logs, dumps, sidecars - lives in the results/ tree and
    is uploaded wholesale, so all debug data is always available
    remotely."""
    stamp("committing artifacts to git (state, results, dumps, mem sidecars)")
    import exhaustive_run as R

    paths = [args.state_file, args.results_file]
    # the ledger is a first-class artifact: every commit carries
    # the latest regeneration (the progress pushes depend on it)
    if os.path.isfile(R.LEDGER_FILE):
        paths += [R.LEDGER_FILE]
    if os.path.isfile(R.EXHAUSTIVE_STATE_FILE):
        paths += [R.EXHAUSTIVE_STATE_FILE]
    # the results tree wholesale: exam answers + logs, the historical
    # dumps and sidecars that predate the split. THE ARG-LIST FIX
    # (the author's report: [Errno 7] Argument list too long): the
    # tree holds 30k+ files and the glob overflowed exec's argv -
    # add the DIRECTORIES (git recurses) instead of every file.
    paths += ["results"]
    # tool failure logs from models/ (quantize/convert) are
    # BENCHMARK DEBUG DATA: they explain why a rung could not be
    # created - uploaded, never left stranded on the machine.
    # The gc's eliminations DELETE these logs from models/ - the
    # deletions must be staged too, else they stay unstaged and
    # block the next run's pull --rebase (the v9.1 lesson: git add
    # on an existing-file list never stages a deletion)
    paths += glob.glob("models/*/quantize-*.log")
    paths += glob.glob("models/*/convert-f16.log")
    deleted = git_ops.ls_files_deleted("models/")
    if deleted:
        rc, err = git_ops.add(deleted)
        if rc != 0:
            stamp(f"staging log deletions failed: {err.strip()[:120]}")
    # the historical output globs (pre-split locations, already
    # committed trees stay reachable; new artifacts land in results/)
    paths += (
        glob.glob("models/*/*.live-dump*.json")
        + glob.glob("models/*/*.sentinel*.json")
        + glob.glob("models/*/*.mem.json")
        + glob.glob("models/tournament-results/**/*", recursive=True)
        + glob.glob("models/*/ladder-results/*")
    )
    existing = []
    for p in paths:
        if not os.path.exists(p):
            continue
        try:
            if os.path.getsize(p) > 48 * 1024 * 1024:
                size_mib = os.path.getsize(p) / 2**20
                stamp(f"skipping {p}: {size_mib:.0f} MiB exceeds github's 50 MiB limit")
                continue
        except OSError:
            continue
        existing.append(p)
    if not existing:
        stamp("nothing to commit - no artifacts found")
        return
    if git_ops.in_rebase():
        stamp(
            "NOT committing: a rebase is in progress (unresolved "
            "conflicts) - resolve it by hand (git status, fix, git add, "
            "git rebase --continue) and restart; committing onto the "
            "detached HEAD makes recovery harder"
        )
        return
    rc, err = git_ops.add(existing)
    if rc != 0:
        stamp(f"git add failed: {err.strip()}")
        return
    if not git_ops.staged_changes_exist():
        stamp("nothing new to commit")
        return
    msg = (
        f"benchmark artifacts {time.strftime('%Y-%m-%d %H:%M')} "
        "(addendum 78 auto-commit): state, results, per-turn dumps, "
        "mem sidecars, ladder dumps"
    )
    rc, out = git_ops.commit(msg)
    if rc != 0:
        stamp(f"commit failed: {out.strip()}")
        return
    stamp(f"committed: {out.strip().splitlines()[0]}")
    rc, out, err = git_ops.pull_rebase()
    hint = "run: git pull --rebase --autostash; and git push"
    if rc != 0:
        stamp(f"pull before push failed: {err.strip()} - {hint}")
    rc, err = git_ops.push()
    if rc != 0:
        stamp(f"push failed: {err.strip()} - {hint}")
    else:
        stamp("pushed")


# =========================================================== sigint


_SHUTTING_DOWN = False


def sigint_shutdown(_signum: int, _frame: Any, args: argparse.Namespace | None = None) -> None:
    """Session 38, addendum 8: Ctrl-C stops cleanly - stop llama-server,
    stop results logging, git commit and pull. os._exit, not sys.exit:
    a SystemExit inside the handler unwinds through huggingface_hub's
    ThreadPoolExecutor shutdown(wait=True), which waits out every
    in-flight download - the Ctrl-C "did not stop".

    Re-entry hard-exits: the first press runs the clean shutdown (the
    git tail can take seconds), a SECOND press means the user wants
    out NOW - falling into the handler a second time mid-commit (two
    racing git processes, a torn tee) is the failure this guard
    closes. SIGTERM rides the same path: a bare `kill` must leave the
    machine as clean as Ctrl-C does, not strand a llama-server."""
    global _SHUTTING_DOWN
    if _SHUTTING_DOWN:
        stamp("shutdown already in progress - exiting immediately")
        sys.stdout.flush()
        sys.stderr.flush()
        os._exit(130)
    _SHUTTING_DOWN = True
    stamp("SIGINT - shutting down cleanly (addendum 8)")
    # truncate any oversized ei log BEFORE the rail commits:
    # the os._exit below skips run_candidate's finally, so a multi-hour
    # log would otherwise ride the artifact push past github's limits
    # (the 119MB granite-3.1 lesson)
    import glob as _glob

    import exhaustive_run as R

    pattern = os.path.join(R.RESULTS_DIR, "**", "exam-server-*.log")
    for p in _glob.glob(pattern, recursive=True):
        try:
            if os.path.getsize(p) > 20 * 2**20:
                with open(p, encoding="utf-8", errors="replace") as fh:
                    lines = fh.readlines()
                with open(p, "w", encoding="utf-8") as fh:
                    fh.writelines(lines[:100])
                    fh.write(f"... [SIGINT truncation: {len(lines)} lines]\n")
                    fh.writelines(lines[-300:])
                stamp(f"truncated oversized log {p} before commit")
        except OSError:
            pass
    stopped = llama_server.kill_stale_server()
    stamp("llama-server stopped" if stopped else "no llama-server to stop")
    try:
        tee_output.uninstall()
        stamp("results logging stopped")
    except Exception as e:
        stamp(f"results logging stop failed (ignored): {e}")
    if args is not None:
        try:
            git_tail(args)
        except Exception as e:
            stamp(f"git tail failed (ignored): {e}")
    stamp("shutdown complete - goodbye")
    sys.stdout.flush()
    sys.stderr.flush()
    os._exit(130)


def install_sigint_handler(args: argparse.Namespace) -> None:
    handler = lambda s, f: sigint_shutdown(s, f, args)  # noqa: E731
    signal.signal(signal.SIGINT, handler)
    signal.signal(signal.SIGTERM, handler)


# =========================================================== main


def build_parser() -> argparse.ArgumentParser:
    ap = argparse.ArgumentParser(
        description="exam2: 256 roster models, one Q4 matched cell each "
        "(256 total), with a flat 128s timer per level"
    )
    ap.add_argument("--models-dir", default=MODELS_DIR_DEFAULT)
    ap.add_argument("--state-file", default=STATE_FILE_DEFAULT)
    ap.add_argument("--results-file", default=RESULTS_FILE_DEFAULT)
    ap.add_argument(
        "--task",
        default="exam2",
        choices=["exam2"],
        help="run the exam2 benchmark",
    )
    ap.add_argument(
        "--clean",
        action="store_true",
        help="delete the exam2 state up front and start fresh",
    )
    ap.add_argument(
        "--seed",
        type=int,
        default=1,
        help="retained for compatibility; exam2 uses deterministic roster order",
    )
    return ap


def main() -> None:
    """The crash-safe entry: the git tail ALWAYS runs - on a clean
    finish, on any exception (the traceback is stamped into
    the console log and committed as a CRASH artifact), and on SIGINT
    (the existing handler). A crashed run must still upload its
    state and results - the author's session-43 ruling: the git
    rail runs always, and the crash is REPORTED, not dropped on
    the console of a machine you are not sitting at."""
    ap = build_parser()
    args = ap.parse_args()
    try:
        _run(args)
    except SystemExit:
        raise
    except BaseException:
        import traceback

        tb = traceback.format_exc()
        try:
            print(tb)
            stamp("CRASH DETECTED - committing artifacts before exit")
            try:
                llama_server.kill_stale_server()
            except Exception as e:
                stamp(f"stale-server kill failed (ignored): {e}")
            try:
                tee_output.uninstall()
            except Exception as e:
                stamp(f"results logging stop failed (ignored): {e}")
            with open(args.results_file, "a", encoding="utf-8") as f:
                f.write(f"\n===== CRASH {time.strftime('%Y-%m-%dT%H:%M:%S')} =====\n{tb}\n")
            try:
                git_tail(args)
            except Exception as e:
                stamp(f"git tail after crash failed (ignored): {e}")
        finally:
            sys.stdout.flush()
        raise


def _run(args: argparse.Namespace) -> None:
    install_sigint_handler(args)
    check_requirements()
    git_sync_check()
    tee_output.install(args.results_file)
    # THE COMMIT ID IN THE LOG (the author's audit request): the
    # sync check runs before the tee, so its print never reached
    # the console log - the pulls were invisible in the log. The id
    # stamps here, INSIDE the tee, so every section carries the
    # running code's identity.
    _rc, _local, _err = git_ops.rev_parse("HEAD")
    print(f"[preflight] the local commit: {_local.strip()[:8]}")
    kill_stale_server()
    check_tooling(args)
    preflight_selfcheck()
    state = load_state(args.state_file)
    stamp_disk(state, args.state_file)
    if args.task == "exam2":
        import exhaustive_run as R

        if args.clean and os.path.isfile(R.EXHAUSTIVE_STATE_FILE):
            os.remove(R.EXHAUSTIVE_STATE_FILE)
            stamp("exam2: state deleted (--clean) - a fresh grid")

        def push_progress(n: int) -> None:
            tee_output.uninstall()
            try:
                git_tail(args)
            finally:
                tee_output.install(args.results_file)

        try:
            R.main(on_progress=push_progress, walker_seed=args.seed)
        finally:
            active_exception = sys.exc_info()[1]
            # the git tail ALWAYS runs (the envelope's ruling): the
            # ledger, the state, and the answers are committed and
            # pushed whether the run finished, crashed, or was
            # SIGINTerrupted - the ei's own handler saves
            # its state and defers to this tail
            tee_output.uninstall()
            try:
                git_tail(args)
            except Exception as e:
                stamp(f"git tail failed (ignored): {e}")
            finally:
                if active_exception is not None and not isinstance(active_exception, SystemExit):
                    tee_output.install(args.results_file)
        return

    tee_output.uninstall()
    git_tail(args)
    stamp("run complete")


if __name__ == "__main__":
    main()
