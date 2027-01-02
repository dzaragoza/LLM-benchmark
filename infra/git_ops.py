"""git_ops.py -- the git interface (bottom layer).

Everything that shells out to the git binary lives here (session 40,
addendum 5: the three-layer audit found the orchestrator running git
via subprocess directly - a top-layer bypass of the bottom
interfaces). Import only.

Distinct from git_push.py, which is the sandbox's REST-API push
workaround (the direct git transport is proxy-blocked there); this
module is the plain-git seam for the orchestrator on the bench
machine.
"""

from __future__ import annotations

import os
import subprocess

from bench.contracts import warn_contract


def _run(args: list[str], text: bool = True) -> subprocess.CompletedProcess:
    return subprocess.run(args, capture_output=True, text=text)


def run(
    args: list[str], check: bool = False, timeout: float | None = None
) -> subprocess.CompletedProcess:
    """Public seam for git invocations the named wrappers do not
    cover (e.g. status --porcelain, rev-parse with a timeout). Every
    git call in the repo goes through this module - the bottom layer
    owns the git binary."""
    return subprocess.run(args, capture_output=True, text=True, check=check, timeout=timeout)


def inside_work_tree() -> bool:
    """True when the CWD is a git work tree."""
    r = _run(["git", "rev-parse", "--is-inside-work-tree"])
    return r.returncode == 0 and r.stdout.strip() == "true"


def fetch(quiet: bool = True) -> int:
    """git fetch (harmless - updates remote refs without touching the
    tree). Returns the return code."""
    args = ["git", "fetch"] + (["--quiet"] if quiet else [])
    return _run(args).returncode


def rev_parse(ref: str) -> tuple[int, str, str]:
    """git rev-parse <ref>. Returns (rc, stdout, stderr)."""
    r = _run(["git", "rev-parse", ref])
    return r.returncode, r.stdout, r.stderr


def ls_files_deleted(pathspec: str) -> list[str]:
    """git ls-files -d -- <pathspec>: the deleted-but-unstaged files
    under the pathspec. Returns the paths (empty list on failure)."""
    r = _run(["git", "ls-files", "-d", "--", pathspec])
    if r.returncode != 0:
        return []
    return [p for p in r.stdout.splitlines() if p]


def in_rebase() -> bool:
    """True when a rebase is in progress (an unresolved conflict from a
    previous pull). The 15:53 incident: the auto-commit pulled while a
    conflicted rebase was open, committed to the detached HEAD twice,
    and left the machine's git unusable (every later pull/push failed
    with 'You are not currently on a branch'). The envelope checks this
    BEFORE committing: a rebase in progress needs the operator's
    resolution, never another commit on top of it."""
    return os.path.isdir(os.path.join(".git", "rebase-merge")) or os.path.isdir(
        os.path.join(".git", "rebase-apply")
    )


def pull_rebase(autostash: bool = True) -> tuple[int, str, str]:
    """git pull --rebase (autostash optional). Returns (rc, stdout, stderr).

    Session 43, R-20: the no_verify bypass is REMOVED - the hooks are
    never omitted; a pull that trips a hook is fixed, not skipped."""
    # PRE: never pull inside an open rebase (the 15:53 incident's
    # guard - the recovery is the operator's, never the tool's)
    warn_contract(
        "pre",
        "git_ops.pull_not_mid_rebase",
        not in_rebase(),
        "a rebase is in progress (unresolved conflicts) - resolve it "
        "by hand: git status, fix the conflicts, git add, git rebase "
        "--continue; never commit onto the detached HEAD",
    )
    args = ["git", "pull", "--rebase"]
    if autostash:
        args.append("--autostash")
    r = _run(args)
    return r.returncode, r.stdout, r.stderr


def add(paths: list[str], force: bool = True) -> tuple[int, str]:
    """git add (force passes -f past ignores). Returns (rc, stderr)."""
    args = ["git", "add"] + (["-f"] if force else []) + ["--"] + paths
    r = _run(args)
    return r.returncode, r.stderr


def staged_changes_exist() -> bool:
    """True when the index differs from HEAD (rc 1 from diff --quiet)."""
    r = _run(["git", "diff", "--cached", "--quiet"])
    warn_contract(
        "post",
        "git_ops.diff_status",
        r.returncode in (0, 1),
        f"git diff --cached --quiet failed ({r.returncode}): {r.stderr.strip()}",
    )
    return r.returncode == 1


def commit(message: str) -> tuple[int, str]:
    """git commit -m. Returns (rc, stdout)."""
    r = _run(["git", "commit", "-m", message])
    return r.returncode, r.stdout


def push() -> tuple[int, str]:
    """git push. Returns (rc, stderr)."""
    r = _run(["git", "push"])
    return r.returncode, r.stderr
