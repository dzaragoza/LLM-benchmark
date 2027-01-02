"""code_edit.py - deterministic transactional code edits for the agent
(session 34, addendum 20).

THE PROBLEM IT SOLVES: conversational editing (heredocs, hand-typed
diffs, string-paste tools) fails on whitespace, duplicate matches, and
silent partial writes. This tool makes an edit a TRANSACTION:

  verify -> apply -> write -> flush to disk -> re-read -> assert

Every edit is one of three kinds, each checked BEFORE anything is
written:
  replace   one exact occurrence of old text with new text
  insert    new text before/after an exact anchor line
  delete    one exact occurrence of text

USAGE
  import code_edit
  code_edit.edit("full_benchmark.py", [
      ("replace", old, new),             # one exact occurrence (must be unique)
      ("replace_all", old, new),         # every occurrence
      ("replace_n", old, new, 1),        # occurrence k of old (1-based), for dupes
      ("replace_regex", pattern, new),   # re.sub, count=1; pattern must match once
      ("replace_regex_all", pattern, new[, expected_count]),  # all matches;
                                           # optional exact match count
      ("replace_region", start, end, new),  # replace text BETWEEN two unique anchors (exclusive)
      ("sort_table", key_col[, numeric[, reverse]]),  # stable-sort THE markdown
                                           # table's data rows by a 1-based column;
                                           # numeric=True (default) hard-verifies every
                                           # key parses as a number - a string sort of
                                           # a numbers column is refused, never silent;
                                           # header/separator/prose preserved; exactly
                                           # one table per call
      ("sort_table_by", [(2, "number"), (5, "casefold"), (1, "text")]),
                                           # typed multi-key stable sort; optional reverse
                                           # and 0-based table_index for multi-table files
      ("upsert_table_row", 1, "model", new_row,
       [(2, "number"), (5, "casefold"), (1, "text")]),
                                           # replace one keyed row or insert at its sorted
                                           # position without mass-sorting existing rows;
                                           # optional final 0-based table_index
      ("insert_before", anchor, new),
      ("insert_after", anchor, new),
      ("delete", old),
      ("set_lines", first, last, new_lines),   # 1-based inclusive line range
      ("insert_lines", line, new_lines),       # insert BEFORE the 1-based line
      ("delete_lines", first, last),           # 1-based inclusive
      ("indent", first, last, "    "),          # prefix each line in range
      ("dedent", first, last, "    "),          # remove the prefix
      ("append", text),                  # end of file
      ("prepend", text),                 # start of file
  ])
  code_edit.write("new_file.py", content)  # create/overwrite - same atomic write
  code_edit.delete_file("obsolete.py")     # delete + fsync + verify absence
  code_edit.edit_json("state.json", [          # structured JSON edits, one
      ("set", "_meta.roster_size", 64),        # transaction: parse -> mutate ->
      ("merge", "models.a", {"window": 32768}), # verify (re-parse + read-back) ->
      ("delete", "models.old"),                # atomic synced write -> re-read;
  ])                                           # key collisions and bad paths are
                                              # refused, never silently absorbed
  # -> None on success; raises CodeEditError with file state on failure.

MULTI-FILE TRANSACTIONS AND INVARIANTS
  code_edit.preview_many([(path_a, text_blocks), (path_b, json_ops)])
  code_edit.edit_many([...], invariants=[check_outputs])
  # Every file is preflighted before the first write. JSON paths take
  # edit_json ops; other paths take text blocks. preview_many writes nothing.
  # Invariants receive a read-only {path: staged_content} mapping and must
  # raise on violation. Write/read-back failure restores original contents;
  # each file is crash-atomic, but the whole set is not globally crash-atomic.

CONTRACTS
  _contract raises ContractViolationError (also a CodeEditError) with a
  greppable [contract:kind:name] tag. Core guarantees cover unchanged
  sources, atomic disk contents, no-write previews, preflight/apply
  equivalence, JSON round trips, and table frame/row preservation.

DESIGN RULES
  - edits apply in order; each block is verified against the CURRENT
    buffer (so a later block can rely on an earlier one)
  - write is atomic (temp file + os.replace), then fsync of the file
    AND its directory, so the change survives a hard crash
  - after writing, the file is RE-READ and checked against the staged
    content - what the disk says is what the caller gets
  - edit_many preflights every file and invariant before writing; a
    write/read-back failure restores attempted files to their originals
  - invariant hooks run against staged content before writing; check,
    preview, and preview_many run the same hooks without writing
  - no fuzzy matching: the caller states exactly what to change;
    ambiguity is a hard error. Regex blocks are the escape hatches:
    replace_regex must match once; replace_regex_all also accepts an
    optional exact expected_count
  - DELIMITER BALANCE: after applying all blocks, the tool checks that
    the edit did not unbalance the file's quotes, brackets, braces or
    parens (per line for most files; the whole buffer for minified or
    long-line files like our single-line HTML pickers) - a leftover
    duplicated fragment (seen in the wild, session 34 addendum 38)
    is caught at edit time, not at syntax-check time
  - line-range blocks are 1-BASED and inclusive, like an editor's
    selection; new_lines may be a string (one line, no newline
    needed) or a list of strings
"""

from __future__ import annotations

import ast
import json
import math
import os
import re
import sys
import tempfile
from collections.abc import Callable, Mapping, Sequence
from types import MappingProxyType
from typing import Any, Literal, TypeAlias

Block: TypeAlias = tuple[Any, ...]
JsonOp: TypeAlias = tuple[Any, ...]
Invariant: TypeAlias = Callable[[Mapping[str, str]], None]
SortSpec: TypeAlias = tuple[int, Literal["number", "text", "casefold"]]

__all__ = [
    "Block",
    "CodeEditError",
    "ContractViolationError",
    "Invariant",
    "JsonOp",
    "SortSpec",
    "edit",
    "edit_json",
    "edit_many",
    "delete_file",
    "delete_many",
    "preview",
    "preview_many",
    "write",
    "apply_patch_blocks",
    "safe_append",
    "replace_verified",
    "src_count",
]


class CodeEditError(Exception):
    """An edit block failed verification - the file was NOT modified."""


class ContractViolationError(CodeEditError, AssertionError):
    """A violated contract, catchable as either CodeEditError or AssertionError."""


def _contract(
    kind: Literal["pre", "post", "invariant"], name: str, ok: bool, detail: str = ""
) -> None:
    """code_edit's own contract check (errors, never warnings - the
    author's philosophy): raises ContractViolationError with the
    greppable [contract:kind:name] tag when ok is False."""
    if not ok:
        raise ContractViolationError(
            f"[contract:{kind}:{name}] VIOLATED: {detail or 'condition failed'}"
        )


def _selftest() -> int:
    """code_edit's own gate suite (python3 AI_tools/code_edit.py
    --selftest): the incident cases from the tool's history, run
    against the LIVE gates - a gate change verifies here, never by
    a hand-rolled harness. Returns the failure count (0 = clean)."""
    import tempfile

    def _tmp(suffix: str) -> str:
        # mkstemp, not the deprecated mktemp: mktemp is a race (the
        # name is handed out before the file exists)
        fd, p = tempfile.mkstemp(suffix=suffix)
        os.close(fd)
        return p

    fails = 0

    def check(label: str, ok: bool) -> None:
        nonlocal fails
        print(f"[{'OK' if ok else 'FAIL'}] {label}")
        if not ok:
            fails += 1

    def try_edit(content: str, blocks: list[Block], want: str) -> bool:
        tmp = _tmp(".py")
        with open(tmp, "w", encoding="utf-8") as fh:
            fh.write(content)
        got = "accepted"
        try:
            edit(tmp, blocks)
        except CodeEditError:
            got = "refused"
        finally:
            if os.path.exists(tmp):
                os.remove(tmp)
        return got == want

    # THE SEAM GATE: the session-41 incident
    check(
        "seam: the real glued seam refused",
        try_edit(
            "def f(x):\n    if x:\n        return helper(x)\n    # c\n    y = 2\n    return y\n",
            [("replace", "return helper(x)\n    # c", "return helper(x)        # c")],
            "refused",
        ),
    )
    # THE SELF-MATCH: prose describing a seam is not a violation
    check(
        "seam: prose describing a seam accepted",
        try_edit(
            '"""a return immediately followed by an interior space run\n'
            'and a comment marker - documentation, not a violation."""\n'
            "def g(x):\n    return x  # fine\n",
            [("replace", "return x  # fine", "return x + 1  # fine")],
            "accepted",
        ),
    )
    # THE LEGAL INLINE COMMENT
    check(
        "seam: the legal inline comment accepted",
        try_edit(
            "def k(x):\n    return x  # fine\n",
            [("replace", "return x  # fine", "return x + 3  # fine")],
            "accepted",
        ),
    )
    # THE AST GATE: an edit breaking the syntax refused
    check(
        "ast: a syntax-breaking edit refused",
        try_edit(
            "def a(x):\n    return x\n",
            [("replace", "return x", "return x '")],
            "refused",
        ),
    )
    # THE MID-COMMENT REGION (the apostrophe false positive): a
    # replace whose covered region starts mid-comment-line must not
    # read the prose apostrophe as an unclosed quote
    check(
        "delimiter: mid-comment region with an apostrophe accepted",
        try_edit(
            "def m(x):\n    # the level's timer\n    return x\n",
            [("replace", "the level's timer", "the level's top-4 sum")],
            "accepted",
        ),
    )
    # THE UNIQUENESS: a duplicate target refused
    check(
        "uniqueness: a duplicate target refused",
        try_edit(
            "def b(x):\n    return x\n\n\ndef c(x):\n    return x\n",
            [("replace", "return x", "return x + 1")],
            "refused",
        ),
    )
    # THE WRITE ROUND-TRIP: a legal edit lands and reads back
    tmp = _tmp(".py")
    with open(tmp, "w", encoding="utf-8") as fh:
        fh.write("def d(x):\n    return 41\n")
    edit(tmp, [("replace", "return 41", "return 42")])
    with open(tmp, encoding="utf-8") as fh:
        check("write: the edit lands and reads back", "return 42" in fh.read())
    if os.path.exists(tmp):
        os.remove(tmp)

    # THE STRUCTURED-FILE RULE: a raw edit on .json/.csv is refused;
    # the repair exception allows it
    tmp_json = _tmp(".json")
    with open(tmp_json, "w", encoding="utf-8") as fh:
        fh.write('{"a": 1}')
    got = "accepted"
    try:
        edit(tmp_json, [("replace", '"a": 1', '"a": 2')])
    except CodeEditError:
        got = "refused"
    check("structured: a raw json edit refused", got == "refused")
    if os.path.exists(tmp_json):
        os.remove(tmp_json)
    tmp_json2 = _tmp(".json")
    with open(tmp_json2, "w", encoding="utf-8") as fh:
        fh.write('{"a": 1}')
    got = "refused"
    try:
        edit(tmp_json2, [("replace", '"a": 1', '"a": 2')], repair=True)
        got = "accepted"
    except CodeEditError:
        pass
    check("structured: the repair exception accepts", got == "accepted")
    if os.path.exists(tmp_json2):
        os.remove(tmp_json2)
    # edit_json is the sanctioned json path
    tmp_json3 = _tmp(".json")
    with open(tmp_json3, "w", encoding="utf-8") as fh:
        fh.write('{"a": 1}')
    edit_json(tmp_json3, [("set", "a", 2)])
    with open(tmp_json3, encoding="utf-8") as fh:
        ok = json.load(fh) == {"a": 2}
    check("structured: edit_json is the sanctioned path", ok)
    if os.path.exists(tmp_json3):
        os.remove(tmp_json3)
    # csv refused raw
    tmp_csv = _tmp(".csv")
    with open(tmp_csv, "w", encoding="utf-8") as fh:
        fh.write("a,b\n1,2\n")
    got = "accepted"
    try:
        edit(tmp_csv, [("replace", "1,2", "1,3")])
    except CodeEditError:
        got = "refused"
    check("structured: a raw csv edit refused", got == "refused")
    if os.path.exists(tmp_csv):
        os.remove(tmp_csv)
    return fails


# ======================================================================
# SECTION 1: GENERAL FILE OPERATIONS
# the file-type dispatch, the atomic write, the top-level entry
# points (every file type flows through here; the type-specific
# gates live in their sections)
# ======================================================================


def _file_type(path: str) -> str:
    """The check rules differ per file type (session 35, addendum 4):
    prose files legally contain unbalanced quotes and brackets."""
    ext = path.rsplit(".", 1)[-1].lower() if "." in path else ""
    if ext in ("md", "markdown", "rst", "txt", "log"):
        return "prose"
    if ext == "py":
        return "python"
    if ext in ("html", "htm", "js", "mjs", "css"):
        return "markup"
    if ext == "json":
        return "json"
    return "code"


def _same_file_content(path: str, expected: str) -> bool:
    """Return whether path currently contains expected; I/O failure means no match."""
    try:
        with open(path, encoding="utf-8") as f:
            return f.read() == expected
    except OSError:
        return False


def _json_same_value(left: Any, right: Any) -> bool:
    """Type-aware JSON equality, with NaN preserved across a round trip."""
    if type(left) is not type(right):
        return False
    if isinstance(left, float) and math.isnan(left):
        return math.isnan(right)
    if isinstance(left, dict):
        return left.keys() == right.keys() and all(
            _json_same_value(left[key], right[key]) for key in left
        )
    if isinstance(left, list):
        return len(left) == len(right) and all(
            _json_same_value(a, b) for a, b in zip(left, right, strict=True)
        )
    return left == right


def _atomic_write_sync(path: str, content: str) -> None:
    """Write to a temp file in the same directory, fsync it, os.replace
    over the target, then fsync the DIRECTORY entry - the rename is
    what makes it crash-atomic; the dir fsync is what makes the rename
    itself durable."""
    d = os.path.dirname(os.path.abspath(path)) or "."
    fd, tmp = tempfile.mkstemp(dir=d, prefix=".code_edit_", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as f:
            f.write(content)
            f.flush()
            os.fsync(f.fileno())
        os.replace(tmp, path)
        dir_fd = os.open(d, os.O_RDONLY)
        try:
            os.fsync(dir_fd)
        finally:
            os.close(dir_fd)
    except BaseException:
        if os.path.exists(tmp):
            os.unlink(tmp)
        raise
    _contract(
        "post",
        "atomic_write_sync.disk_content",
        _same_file_content(path, content),
        f"{path}: disk content diverged after the atomic write",
    )


def write(path: str, content: str, repair: bool = False) -> None:
    """Create or overwrite a file with the same atomic, synced write
    as edit(); the ONLY path for new files (an edit on a missing file
    is still an error - write is deliberate). Markdown content runs
    through the auto-fixer (session 35, addendum 17), and Python content
    through the same syntax gate as edit()/safe_append(). THE STRUCTURED-
    FILE RULE applies (see edit): json/csv only with repair=True."""
    _contract(
        "pre",
        "write.parent_exists",
        os.path.isdir(os.path.dirname(os.path.abspath(path)) or "."),
        f"{path}: parent directory does not exist",
    )
    _structured_file_guard(path, repair)
    content = _fix_markdown(content, path)
    _check_python_syntax("", content, path)
    _atomic_write_sync(path, content)


def delete_file(path: str) -> None:
    """Delete one existing file, sync its directory, and verify absence."""
    _contract(
        "pre",
        "delete_file.target_exists",
        os.path.isfile(path),
        f"the delete target {path!r} does not exist",
    )
    if path.lower().endswith(".json"):
        with open(path, encoding="utf-8") as f:
            json.load(f)
    os.unlink(path)
    directory = os.path.dirname(os.path.abspath(path)) or "."
    dir_fd = os.open(directory, os.O_RDONLY)
    try:
        os.fsync(dir_fd)
    finally:
        os.close(dir_fd)
    _contract(
        "post",
        "delete_file.absent",
        not os.path.lexists(path),
        f"the delete target {path!r} still exists",
    )


def delete_many(paths: Sequence[str]) -> None:
    """Delete a preflighted batch, syncing each parent directory once.

    Every target is validated before the first unlink. An unlink or fsync
    failure can leave a partially deleted batch; the error is never hidden.
    """
    _contract(
        "pre", "delete_many.paths_nonempty", bool(paths), "at least one path is required"
    )
    unique_paths: list[str] = []
    seen: set[str] = set()
    for path in paths:
        identity = os.path.realpath(path)
        _contract(
            "pre",
            "delete_many.unique_paths",
            identity not in seen,
            f"duplicate delete path: {path}",
        )
        seen.add(identity)
        unique_paths.append(path)
    for path in unique_paths:
        _contract(
            "pre",
            "delete_many.target_exists",
            os.path.isfile(path),
            f"the delete target {path!r} does not exist",
        )
        if path.lower().endswith(".json"):
            with open(path, encoding="utf-8") as f:
                json.load(f)
    parents = sorted(
        {os.path.dirname(os.path.abspath(path)) or "." for path in unique_paths}
    )
    try:
        for path in unique_paths:
            os.unlink(path)
    finally:
        for directory in parents:
            dir_fd = os.open(directory, os.O_RDONLY)
            try:
                os.fsync(dir_fd)
            finally:
                os.close(dir_fd)
    _contract(
        "post",
        "delete_many.absent",
        all(not os.path.lexists(path) for path in unique_paths),
        "at least one delete target still exists",
    )


def safe_append(path: str, addition: str) -> str:
    """Append text to a file as one verified transaction (session 36,
    addendum 21: born from the day's heredoc-escaping incidents - the
    escaped-newline corruption of test files and the triple-repair
    chain it took). Three guarantees the naive `cat >>` heredoc cannot
    make:
    1. IDEMPOTENT: if the addition's first line already exists in the
       target (the exact append already landed), the file is left
       untouched and reported as such - a retried command can never
       double-append.
    2. NON-CORRUPTING: no shell is involved, so no escaping layer can
       eat the content; the bytes written are exactly the bytes given.
    3. ATOMIC: the write goes through _atomic_write_sync (temp file +
       fsync + os.replace) - a crash mid-append cannot leave a torn
       file. For .py targets the result is compiled (ast.parse)
       BEFORE the write - a syntactically broken addition is refused
       with the file untouched.
    4. MARKDOWN-CHECKED (session 37, addendum 13): for .md targets
       the assembled result runs the md auto-fixer and the
       no-new-violations lint gate BEFORE the write - an append can
       no longer introduce a table/fence break that the editor
       itself would have refused.
    Returns a report string: 'appended N line(s) to <path>' or
    'idempotent skip: addition already present in <path>'.
    """
    _contract(
        "pre",
        "safe_append.target_exists",
        os.path.isfile(path),
        f"the append target {path!r} does not exist",
    )
    with open(path, encoding="utf-8") as f:
        existing = f.read()
    first_lines = [ln for ln in addition.split("\n") if ln.strip()]
    if first_lines and first_lines[0].strip() in existing:
        _contract(
            "post",
            "safe_append.idempotent_unchanged",
            _same_file_content(path, existing),
            f"{path}: idempotent append changed the file",
        )
        return f"idempotent skip: addition already present in {path}"
    out = existing
    if out and not out.endswith("\n"):
        out += "\n"
    out += addition
    if _file_type(path) == "python":
        ast.parse(out)
    # session 37, addendum 13: an append to a markdown file runs the
    # SAME pipeline as edit() - the auto-fixer normalizes the
    # mechanical whitespace (blank lines around any table the
    # addition introduces, the single trailing newline) and the
    # no-new-violations lint gate refuses a judgement-class break
    # (ragged table, broken pipes, unclosed fence) BEFORE the write,
    # file untouched. The notebook appends (the session's `cat >>
    # heredoc` pattern) can no longer smuggle a lint break in.
    if _file_type(path) == "prose" and path.endswith((".md", ".markdown")):
        out = _fix_markdown(out, path)
        _check_markdown(existing, out, path)
    _contract(
        "pre",
        "safe_append.source_unchanged",
        _same_file_content(path, existing),
        f"{path}: source changed while the append was being prepared",
    )
    _atomic_write_sync(path, out)
    n = addition.count("\n") + (1 if addition and not addition.endswith("\n") else 0)
    return f"appended {n} line(s) to {path}"


def _run_invariants(
    invariants: Sequence[Invariant],
    outputs: Mapping[str, str],
) -> None:
    """Run caller-supplied postconditions against staged file contents."""
    _contract(
        "pre",
        "invariants.callable",
        all(callable(hook) for hook in invariants),
        "every invariant must be callable",
    )
    for hook in invariants:
        try:
            hook(MappingProxyType(dict(outputs)))
        except Exception as e:
            name = getattr(hook, "__name__", repr(hook))
            raise CodeEditError(f"invariant {name} failed: {e}") from e


def _diff(path: str, src: str, out: str) -> str:
    import difflib

    return "".join(
        difflib.unified_diff(
            src.splitlines(keepends=True),
            out.splitlines(keepends=True),
            fromfile=path,
            tofile=path + " (edited)",
        )
    )


def _prepare_many(
    edits: Sequence[tuple[str, Sequence[Block]]],
    invariants: Sequence[Invariant] = (),
) -> list[tuple[str, str, str]]:
    """Preflight every text/JSON edit and run cross-file invariants."""
    _contract("pre", "edit_many.edits_nonempty", bool(edits), "at least one file is required")
    seen: set[str] = set()
    specs: list[tuple[str, str, str]] = []
    for path, blocks in edits:
        identity = os.path.realpath(path)
        if identity in seen:
            raise CodeEditError(f"edit_many: duplicate path {path}")
        seen.add(identity)
        if path.lower().endswith(".json"):
            src, out = _prepare_json(path, blocks)
        else:
            src, out = _prepare_text(path, blocks)
        specs.append((path, src, out))
    _run_invariants(invariants, {path: out for path, _src, out in specs})
    return specs


def preview_many(
    edits: Sequence[tuple[str, Sequence[Block]]],
    invariants: Sequence[Invariant] = (),
) -> str:
    """Return the combined unified diff without writing any file."""
    specs = _prepare_many(edits, invariants)
    _contract(
        "post",
        "preview_many.no_write",
        all(_same_file_content(path, src) for path, src, _out in specs),
        "preview_many changed a source file",
    )
    return "".join(_diff(path, src, out) for path, src, out in specs)


def edit_many(
    edits: Sequence[tuple[str, Sequence[Block]]],
    invariants: Sequence[Invariant] = (),
) -> None:
    """Apply mixed text/JSON edits as one cross-file transaction.

    Every file is preflighted and every invariant passes before the first
    write. JSON paths take edit_json ops; other paths take text blocks. If
    a write or read-back fails, already-attempted files are restored to
    their original contents in reverse order. Each file remains crash-
    atomic; the set is not claimed to be globally crash-atomic. Invariants
    receive a read-only mapping of every staged output before the first write.
    """
    specs = _prepare_many(edits, invariants)
    _contract(
        "pre",
        "edit_many.sources_unchanged",
        all(_same_file_content(path, src) for path, src, _out in specs),
        "a source file changed after preflight; no files were written",
    )
    originals = {path: src for path, src, _out in specs}
    attempted: list[str] = []
    try:
        for path, _src, out in specs:
            attempted.append(path)
            _atomic_write_sync(path, out)
    except BaseException as error:
        rollback_failures: list[str] = []
        for path in reversed(attempted):
            try:
                _atomic_write_sync(path, originals[path])
            except BaseException as rollback_error:
                rollback_failures.append(f"{path}: {rollback_error}")
        if rollback_failures:
            raise CodeEditError(
                f"edit_many failed: {error}; rollback failures: " + "; ".join(rollback_failures)
            ) from error
        raise


def check(
    path: str,
    blocks: Sequence[Block],
    repair: bool = False,
    invariants: Sequence[Invariant] = (),
) -> str:
    """Run the complete edit preflight and invariants without writing."""
    src, out = _prepare_text(path, blocks, repair)
    _run_invariants(invariants, {path: out})
    _contract(
        "post",
        "check.no_write",
        _same_file_content(path, src),
        f"{path}: check changed the source file",
    )
    return _diff(path, src, out)


def preview(
    path: str,
    blocks: Sequence[Block],
    repair: bool = False,
    invariants: Sequence[Invariant] = (),
) -> str:
    """Return the unified diff from the complete preflight, without writing."""
    src, out = _prepare_text(path, blocks, repair)
    _run_invariants(invariants, {path: out})
    _contract(
        "post",
        "preview.no_write",
        _same_file_content(path, src),
        f"{path}: preview changed the source file",
    )
    return _diff(path, src, out)


def apply_patch_blocks(path: str, blocks: Sequence[Block]) -> None:
    """Alias kept for callers that think in patch blocks."""
    edit(path, blocks)


# ======================================================================
# SECTION 2: PYTHON FILES
# the ast gate, the seam gate (the masked scan), the delimiter
# checks: the structural guarantees a .py edit must preserve
# ======================================================================


def _masked_line(src: str) -> dict[int, str]:
    """Per physical line, the line's content with STRING-LITERAL and
    COMMENT fragments masked (replaced by spaces, the length
    preserved). The seam check runs against the masked text: a
    violation must live in CODE, and masking removes the prose while
    keeping the line/column geometry. A line whose masked form still
    carries the seam shape is a code violation; a docstring's
    interior, a comment, or a string fixture masks to whitespace and
    can never match.

    The self-match lesson (the raw-scan flaw): a gate that scans raw
    text flags its own documentation DESCRIBING the violation and
    any string FIXTURE encoding one (the selftest's own test cases);
    masking draws the line between prose and code, and only code can
    violate."""
    import io
    import tokenize as _tk

    lines = src.split("\n")
    masked = {ln_no: lines[ln_no - 1] for ln_no in range(1, len(lines) + 1)}
    try:
        for tok in _tk.generate_tokens(io.StringIO(src).readline):
            if tok.type != _tk.STRING:
                # comments stay visible: a comment glued onto code
                # is the violation's shape
                continue
            # mask the token's span on every line it touches
            for ln_no in range(tok.start[0], tok.end[0] + 1):
                if ln_no not in masked:
                    continue
                text = list(masked[ln_no])
                if ln_no == tok.start[0] and ln_no == tok.end[0]:
                    a, b = tok.start[1], tok.end[1]
                    for c in range(a, b):
                        if c < len(text):
                            text[c] = " "
                elif ln_no == tok.start[0]:
                    for c in range(tok.start[1], len(text)):
                        if c < len(text):
                            text[c] = " "
                elif ln_no == tok.end[0]:
                    for c in range(0, tok.end[1]):
                        if c < len(text):
                            text[c] = " "
                else:
                    text = [" "] * len(text)
                masked[ln_no] = "".join(text)
    except _tk.TokenError:
        # untokenizable (the ast gate catches real breakage): no
        # masking - the raw scan, never a silent skip
        return {ln_no: lines[ln_no - 1] for ln_no in range(1, len(lines) + 1)}
    return masked


def _check_replacement_seam(out: str, path: str) -> None:
    """The seam gate (the session-41 incident): a replace whose old
    text was written against a pre-format structure can, via the
    whitespace-flexible rescue, splice its new text across a line
    boundary - gluing a return/raise onto the following line's
    content (a return immediately followed by an interior space run
    and a comment marker or statement keyword) - a result that
    PARSES (the ast gate stays silent) but derails the block
    structure. The signature: a balanced-paren line whose
    return/raise/break/continue statement is followed by 4+ interior
    spaces and a comment marker or a statement keyword - two
    statements where one should be. The scan runs on the MASKED text
    (string/comment fragments blanked): prose cannot violate; refuses
    with the merged lines; the fix is a fresh anchor after re-reading
    the region."""
    if _file_type(path) != "python":
        return
    _SEAM_PAT = (
        r"\b(return|raise|break|continue)\b"
        r".*\S\s{4,}(?:#|def |class |if |for |while |with |assert )"
    )
    masked = _masked_line(out)
    merged = []
    for ln_no in range(1, len(out.split("\n")) + 1):
        ln = masked.get(ln_no, "")
        m = re.search(_SEAM_PAT, ln) if ln.strip() else None
        if m and ln.count("(") == ln.count(")"):
            # THE DEPTH CHECK (the ternary false positive): the glue
            # must sit at PAREN DEPTH 0 - the statement is genuinely
            # complete. A keyword inside parens (a ternary's 'if',
            # a comprehension's 'for') is legal code, never a seam.
            # the depth at the GLUE (the keyword's position), not the
            # match's start: the incident's glue is outside any parens
            # (the statement complete); a ternary's 'if' sits inside
            kw = m.group(0).rstrip()
            kw_len = len(kw.split()[-1]) + 1  # the keyword + its space
            kw_pos = m.end() - kw_len
            prefix = ln[:kw_pos]
            if prefix.count("(") != prefix.count(")"):
                continue  # the keyword is inside an expression: legal
            merged.append(out.split("\n")[ln_no - 1])
    if merged:
        raise CodeEditError(
            f"{path}: the replacement SEAM is broken - a statement is "
            f"glued to the following line (a stale anchor after a format "
            f"pass; re-read the region and re-aim):\n" + "\n".join(merged[:3])
        )


def _check_python_syntax(src: str, out: str, path: str) -> None:
    """The ast gate (session 37, addendum 16): for .py targets, if the
    source parsed and the edit's result does not, the edit is refused
    with the SyntaxError's line - the file untouched. Born from the
    addendum-15 incident: a replace inserted a literal newline INSIDE
    a python string literal; the string was legally edited (the md
    and delimiter gates saw nothing wrong) but the module no longer
    imported - caught by the test run, not by the editor. Philosophy
    (same as _check_markdown): only NEW problems fail - if the source
    was already broken, the edit is a legal repair and goes through."""
    if _file_type(path) != "python":
        return
    try:
        ast.parse(src)
    except SyntaxError:
        return  # already broken - a repair must be allowed through
    try:
        ast.parse(out)
    except SyntaxError as e:
        raise CodeEditError(
            f"{path}: the edit breaks the python syntax "
            f"(line {e.lineno}: {e.msg}) - refused, file untouched"
        ) from e


def _strip_apostrophes(text: str) -> str:
    """Drop single quotes so the balance check ignores prose
    apostrophes inside markup files, while DOUBLE quotes (HTML/JS
    attribute and string delimiters) stay counted - a truncated
    attribute quote is a real error (session 35, addendum 4)."""
    return text.replace("'", "")


def _check_delimiters(src: str, out: str, path: str, regions: Sequence[tuple[str, str]]) -> None:
    """Sanity check that the edit did not unbalance quotes, brackets,
    braces or parens. File-type aware (session 35, addendum 4):
    - prose (md/txt/...): NO check - apostrophes and brackets in
      sentences are legal; truncation/duplication is still caught by
      the pre-write verify.
    - python: region-based check (each replaced region balances as a
      unit; a region may open a delimiter that closes after it).
    - markup (html/js/css): whole-buffer bracket check, quotes
      stripped (prose inside the page carries apostrophes) - only
      applies when the source already balanced.
    - json/other code: whole-buffer balance, quotes included."""
    ftype = _file_type(path)
    if ftype == "prose":
        return

    def balance_no_underflow(text: str) -> str | None:
        # a region may OPEN a delimiter that closes after it (an edit
        # that inserts a call whose closing paren lands on a later
        # line) or CLOSE one that opened before it (a replace that
        # starts inside a parameter list and ends with ") -> ..."),
        # so unclosed-at-end AND closer-underflow are both fine here;
        # the real failure modes - a MISMATCHED closer or an unclosed
        # quote - are not.
        problem = balance(text)
        if problem and ("quote" in problem or "unbalanced" in problem):
            return problem
        return None  # unclosed/underflow at region end is legal

    pairs = {"(": ")", "[": "]", "{": "}"}
    closers = set(pairs.values())

    def balance(text: str) -> str | None:
        stack: list[tuple[str, int]] = []
        quote: str | None = None
        tq_open: str | None = None
        escape = False
        in_comment = False
        for ln_no, ln in enumerate(text.split("\n"), 1):
            i = 0
            n = len(ln)
            while i < n:
                ch = ln[i]
                if escape:
                    escape = False
                    i += 1
                    continue
                if quote:
                    if ch == "\\":
                        escape = True
                    elif ch == quote:
                        quote = None
                    i += 1
                    continue
                if in_comment:
                    i += 1
                    continue
                if tq_open:
                    end = ln.find(tq_open)
                    if end < 0:
                        break
                    i = end + 3
                    tq_open = None
                    continue
                if ch in ('"', "'"):
                    tq = ln[i : i + 3]
                    if tq == '"""' or tq == "'''":
                        end = ln.find(tq, i + 3)
                        if end < 0:
                            tq_open = tq
                            break
                        i = end + 3
                        continue
                    quote = ch
                elif ch == "#" or (ch == "/" and ln[i : i + 2] == "//"):
                    in_comment = True
                elif ch in pairs:
                    stack.append((ch, ln_no))
                elif ch in closers:
                    if not stack:
                        return f"closer underflow {ch!r} (line {ln_no})"
                    if pairs[stack[-1][0]] != ch:
                        return f"unbalanced {ch!r} (line {ln_no})"
                    stack.pop()
                i += 1
            in_comment = False  # comments do not span lines here
        if quote:
            return f"unclosed quote {quote!r}"
        if tq_open:
            return f"unclosed triple quote {tq_open!r}"
        if stack:
            o, ln_no = stack[-1]
            return f"unclosed {o!r} (opened line {ln_no})"
        return None

    def changed_lines(a: str, b: str) -> bool:
        return a != b

    max_len = max((len(ln) for ln in out.splitlines()), default=0)
    if ftype in ("markup", "json") or max_len > 500:
        # minified/long-line file: balance over the whole buffer, and
        # only warn-grade: compare only if the source already balanced
        if ftype == "markup":
            check_src, check_out = _strip_apostrophes(src), _strip_apostrophes(out)
        else:
            check_src, check_out = src, out
        if balance(check_src) is None:
            problem = balance(check_out)
            if problem:
                raise CodeEditError(
                    f"{path}: delimiter balance check failed after edit ({problem}) - "
                    "the buffer was balanced before; likely a duplicated or truncated fragment"
                )
    else:
        # region-based, not line-based (session 35: a per-line check
        # blames legitimate multi-line code - a lone "print(", an
        # ap.add_argument( block's closing ")" - for pre-existing
        # per-line imbalance. The failure mode the check exists for is
        # a TRUNCATED or DUPLICATED fragment, and that is a property of
        # the edited REGION, not of any single line: each region must
        # balance as a unit.)
        src2, covered = src, []
        for old_text, new_text in regions:
            i = src2.find(old_text)
            j = out.find(new_text)
            if i >= 0 and j >= 0:
                # extend the region to WHOLE LINES: a region that starts
                # mid-line can start mid-comment or mid-string, and the
                # scanner then misses the "#" / opening quote and reads
                # prose apostrophes ("level's") as unclosed quotes -
                # a false positive (observed on a docstring edit whose
                # region began mid-comment-line). Line-bounded regions
                # keep the true positives: a truncated/duplicated
                # fragment still breaks the balance of its whole lines.
                j0 = out.rfind("\n", 0, j) + 1
                j1 = out.find("\n", j + len(new_text))
                if j1 < 0:
                    j1 = len(out)
                covered.append((j0, j1))
            src2 = src2.replace(old_text, "", 1)
        covered = list(covered)
        if not covered and balance(src) is None:
            # insert/delete-only edit: like with like - the whole-buffer
            # check applies only when the source already balanced
            covered = [(0, len(out))]

        # addendum 149: a region that sits INSIDE a triple-quoted
        # string is prose - the old check scanned it as code, so an
        # apostrophe in edited docstring text ("CI's job",
        # "addendum-117's") read as an unclosed quote and blocked
        # legitimate edits. Extend each region to its string
        # boundaries: if the enclosing text is a docstring, the
        # region only needs its triple-quote count to stay even.
        def _in_tq_region(text: str, start: int, end: int) -> bool:
            head = text[:start]
            return (head.count(chr(34) * 3) % 2 == 1) or (head.count(chr(39) * 3) % 2 == 1)

        def _region_tq_balanced(region: str) -> bool:
            # a region that ITSELF contains triple-quote pairs (a
            # docstring edited together with its following code - the
            # strip-session case) is legal: the pairs belong to the
            # region, and the whole-buffer python gate verifies the
            # final parse. Only an ODD count in a region that does
            # NOT start inside a docstring is a truncation.
            return region.count(chr(34) * 3) % 2 == 0 and region.count(chr(39) * 3) % 2 == 0

        ftype = _file_type(path)
        for j0, j1 in covered:
            region = out[j0:j1]
            if ftype == "python" and (region.count(chr(34) * 3) or region.count(chr(39) * 3)):
                # a docstring edited together with its code (the
                # strip-session case): the triple quotes belong to
                # the region, and the WHOLE-BUFFER python syntax gate
                # is the authoritative check - a region-level parity
                # test cannot see the docstring state across the
                # boundary and misclassifies these edits as
                # truncations. Skip the region check; ast.parse
                # decides.
                continue
            if _in_tq_region(out, j0, j1):
                if not _region_tq_balanced(region):
                    raise CodeEditError(
                        f"{path}: edited prose inside a docstring breaks its "
                        f"triple-quote pairing - likely a truncated fragment"
                    )
                continue
            if not _region_tq_balanced(region):
                pass
            problem = balance_no_underflow(region)
            if problem:
                raise CodeEditError(
                    f"{path}: delimiter balance check failed in the edited "
                    f"region (offset {j0}, {problem}) - likely a duplicated "
                    "or truncated fragment"
                )
    _ = changed_lines  # kept for clarity; per-line comparison handled above


# ======================================================================
# SECTION 3: MD FILES
# the markdown auto-fixer, the table checker, the table sorter:
# prose files legally contain unbalanced quotes and brackets; the
# md gates know the difference
# ======================================================================


SEPARATOR_LIKE = re.compile(r"^\|[-\s|]+\|$")


def _fix_markdown(out: str, path: str) -> str:
    """The md auto-fixer (session 35, addendum 17, author ruling: the
    editor FIXES the mechanical rules instead of failing): a blank
    line before a table header (MD058) and after a table body
    (MD058), and the single trailing newline (MD047), are inserted
    automatically. These are exactly the rules whose fix is unique
    and unambiguous; the judgement rules (MD056 ragged tables, MD055
    row pipes, fence balance) have no safe automatic fix and stay
    lint failures."""
    if _file_type(path) != "prose" or not path.endswith((".md", ".markdown")):
        return out
    lines = out.split("\n")
    fixed: list[str] = []
    for line in lines:
        row = line.startswith("|")
        prev = fixed[-1] if fixed else ""
        prev_blank = prev.strip() == ""
        prev_table = prev.startswith("|")
        if row and not prev_blank and not prev_table:
            fixed.append("")
        if not row and prev_table and not prev_blank and line.strip() != "":
            fixed.append("")
        prev2 = fixed[-2] if len(fixed) >= 2 else ""
        if row and fixed and fixed[-1].strip() == "" and SEPARATOR_LIKE.match(prev2):
            fixed.pop()
        fixed.append(line)
    out = "\n".join(fixed)
    if out:
        out = out.rstrip("\n") + "\n"
    return out


def _check_markdown(src: str, out: str, path: str) -> None:
    """The md-linter gate (session 35, addendum 16, revised 17): the
    mechanical rules (MD058 blank lines around tables, MD047 trailing
    newline) are AUTO-FIXED by _fix_markdown; what remains is the
    judgement class - a markdown edit must not INTRODUCE a violation
    with no safe automatic fix (MD056 ragged tables, MD055 row
    pipes, fence balance). Only NEW problems fail the edit;
    pre-existing violations stay flagged for pre-commit."""
    if _file_type(path) != "prose" or not path.endswith((".md", ".markdown")):
        return
    if __package__:
        from . import md_check  # ty: ignore[import-not-found]
    else:
        import md_check

    before = {p.split(": ", 1)[-1] for p in md_check.check_text(path, src)}
    new = [q for q in md_check.check_text(path, out) if q.split(": ", 1)[-1] not in before]
    if new:
        raise CodeEditError(
            f"{path}: the edit introduces markdown-lint violations "
            "(md_check rules, session 35 addendum 17):\n  " + "\n  ".join(new)
        )


def _sort_table(buf: str, key_col: int, numeric: bool, reverse: bool, i: int) -> str:
    """The markdown table sort (the roster incident). Finds THE table
    (a header row + a separator row), verifies the key column in
    every row, stable-sorts the DATA rows by it - the header and
    separator stay in place, prose around the table is untouched.
    numeric=True sorts by float(value) (a non-numeric key is a hard
    error - a silent string sort of a numbers column is the bug
    class this block exists to prevent); numeric=False by raw text.
    Exactly one table must be present."""
    lines = buf.split("\n")
    tables: list[tuple[int, int]] = []
    t = 0
    while t < len(lines) - 1:
        if (
            lines[t].startswith("|")
            and lines[t + 1].startswith("|")
            and set(lines[t + 1].replace("|", "").replace(" ", "")) <= {"-"}
            and lines[t + 1].count("-") >= 2
        ):
            start = t
            t += 2
            while t < len(lines) and lines[t].startswith("|"):
                t += 1
            tables.append((start, t))
        else:
            t += 1
    if len(tables) != 1:
        raise CodeEditError(
            f"block {i}: sort_table found {len(tables)} tables - exactly one "
            "must be present (sort each table in its own edit call)"
        )
    start, end = tables[0]
    header, sep, data = lines[start], lines[start + 1], lines[start + 2 : end]

    def cells(ln: str) -> list[str]:
        return [c.strip() for c in ln.strip().strip("|").split("|")]

    nhead = len(cells(header))
    if not (1 <= key_col <= nhead):
        raise CodeEditError(
            f"block {i}: sort_table key column {key_col} out of range "
            f"(the header has {nhead} columns)"
        )

    def key(ln: str) -> str | float:
        parts = cells(ln)
        if len(parts) != nhead:
            raise CodeEditError(
                f"block {i}: sort_table row has {len(parts)} cells, the "
                f"header has {nhead} - ragged rows are refused, never "
                "silently mis-sorted"
            )
        v = parts[key_col - 1]  # 1-based column spec -> 0-based cell
        if numeric:
            try:
                return float(v.replace(",", ""))
            except ValueError as e:
                raise CodeEditError(
                    f"block {i}: sort_table numeric key {v!r} does not "
                    "parse as a number - fix the cell or sort as text"
                ) from e
        return v

    data_sorted = sorted(data, key=key, reverse=reverse)
    out = lines[:start] + [header, sep] + data_sorted + lines[end:]
    if buf.endswith("\n") and not out[-1] == "":
        # the join above drops the blank line that followed the table
        # when the file ends there - restore the trailing newline
        out = out + [""]
    result = "\n".join(out)
    result_lines = result.split("\n")
    _contract(
        "invariant",
        "sort_table.preserves_rows",
        sorted(result_lines[start + 2 : start + 2 + len(data)]) == sorted(data),
        f"block {i}: sort_table changed the table's row multiset",
    )
    return result


def _table_cells(line: str) -> list[str]:
    return [c.strip() for c in line.strip().strip("|").split("|")]


def _table_info(
    buf: str, i: int, operation: str, table_index: int | None = None
) -> tuple[list[str], int, int, int]:
    lines = buf.split("\n")
    tables: list[tuple[int, int]] = []
    t = 0
    while t < len(lines) - 1:
        if (
            lines[t].startswith("|")
            and lines[t + 1].startswith("|")
            and set(lines[t + 1].replace("|", "").replace(" ", "")) <= {"-"}
            and lines[t + 1].count("-") >= 2
        ):
            start = t
            t += 2
            while t < len(lines) and lines[t].startswith("|"):
                t += 1
            tables.append((start, t))
        else:
            t += 1
    if table_index is not None:
        if (
            not isinstance(table_index, int)
            or isinstance(table_index, bool)
            or not 0 <= table_index < len(tables)
        ):
            raise CodeEditError(
                f"block {i}: {operation} table_index {table_index!r} is out of range "
                f"for {len(tables)} tables"
            )
        start, end = tables[table_index]
    else:
        if len(tables) != 1:
            raise CodeEditError(
                f"block {i}: {operation} found {len(tables)} tables - exactly one must be "
                "present unless table_index is supplied"
            )
        start, end = tables[0]
    nhead = len(_table_cells(lines[start]))
    _contract(
        "invariant",
        "table_info.bounds",
        0 <= start < start + 2 <= end <= len(lines) and nhead >= 1,
        f"block {i}: {operation} produced invalid table bounds",
    )
    return lines, start, end, nhead


def _table_row_cells(line: str, nhead: int, i: int, operation: str) -> list[str]:
    parts = _table_cells(line)
    if len(parts) != nhead:
        raise CodeEditError(
            f"block {i}: {operation} row has {len(parts)} cells, the header has {nhead}"
        )
    return parts


def _parse_sort_specs(specs: Sequence[Any], nhead: int, i: int, operation: str) -> list[SortSpec]:
    if isinstance(specs, (str, bytes)) or not isinstance(specs, Sequence) or not specs:
        raise CodeEditError(
            f"block {i}: {operation} needs a non-empty sequence of (column, kind) keys"
        )
    parsed: list[SortSpec] = []
    for spec in specs:
        if isinstance(spec, (str, bytes)) or not isinstance(spec, Sequence) or len(spec) != 2:
            raise CodeEditError(f"block {i}: {operation} key {spec!r} must be (column, kind)")
        col, kind = spec
        if not isinstance(col, int) or isinstance(col, bool) or not 1 <= col <= nhead:
            raise CodeEditError(f"block {i}: {operation} key column {col!r} is out of range")
        if kind not in ("number", "text", "casefold"):
            raise CodeEditError(f"block {i}: {operation} unknown key kind {kind!r}")
        parsed.append((col, kind))
    return parsed


def _table_key(parts: Sequence[str], spec: SortSpec, i: int, operation: str) -> str | float:
    col, kind = spec
    value = parts[col - 1]
    if kind == "casefold":
        return value.casefold()
    if kind == "text":
        return value
    try:
        return float(value.replace(",", ""))
    except ValueError as e:
        raise CodeEditError(
            f"block {i}: {operation} numeric key {value!r} does not parse as a number"
        ) from e


def _sort_table_by(
    buf: str,
    specs: Sequence[SortSpec],
    reverse: bool,
    i: int,
    table_index: int | None = None,
) -> str:
    """Stable-sort one table by typed multi-column keys."""
    operation = "sort_table_by"
    lines, start, end, nhead = _table_info(buf, i, operation, table_index)
    parsed = _parse_sort_specs(specs, nhead, i, operation)

    def key(line: str) -> tuple[Any, ...]:
        parts = _table_row_cells(line, nhead, i, operation)
        return tuple(_table_key(parts, spec, i, operation) for spec in parsed)

    original_data = lines[start + 2 : end]
    data = sorted(original_data, key=key, reverse=reverse)
    out_lines = lines[: start + 2] + data + lines[end:]
    _contract(
        "invariant",
        "sort_table_by.preserves_table",
        out_lines[: start + 2] == lines[: start + 2]
        and out_lines[end:] == lines[end:]
        and sorted(data) == sorted(original_data),
        f"block {i}: sort_table_by changed the frame or row multiset",
    )
    return "\n".join(out_lines)


def _upsert_table_row(
    buf: str,
    key_col: int,
    key: object,
    new_row: str,
    specs: Sequence[SortSpec] | None,
    i: int,
    table_index: int | None = None,
) -> str:
    """Replace one keyed row or insert without re-sorting existing rows."""
    operation = "upsert_table_row"
    lines, start, end, nhead = _table_info(buf, i, operation, table_index)
    if not isinstance(key_col, int) or isinstance(key_col, bool) or not 1 <= key_col <= nhead:
        raise CodeEditError(f"block {i}: upsert_table_row key column {key_col!r} is out of range")
    if (
        not isinstance(new_row, str)
        or not new_row.startswith("|")
        or "\n" in new_row
        or "\r" in new_row
    ):
        raise CodeEditError(
            f"block {i}: upsert_table_row needs one complete table row without a trailing newline"
        )
    new_parts = _table_row_cells(new_row, nhead, i, operation)
    key_text = str(key)
    if new_parts[key_col - 1] != key_text:
        raise CodeEditError(
            f"block {i}: upsert_table_row key {key_text!r} does not match the new row's key cell"
        )
    data = lines[start + 2 : end]
    matches = [
        n
        for n, line in enumerate(data)
        if _table_row_cells(line, nhead, i, operation)[key_col - 1] == key_text
    ]
    if len(matches) > 1:
        raise CodeEditError(f"block {i}: upsert_table_row key {key_text!r} is not unique")
    if matches:
        match = matches[0]
        expected_data = data[:match] + [new_row] + data[match + 1 :]
    elif specs is None:
        expected_data = data + [new_row]
    else:
        parsed = _parse_sort_specs(specs, nhead, i, operation)
        new_key: tuple[Any, ...] = tuple(
            _table_key(new_parts, spec, i, operation) for spec in parsed
        )
        position = len(data)
        for n, line in enumerate(data):
            parts = _table_row_cells(line, nhead, i, operation)
            existing_key: tuple[Any, ...] = tuple(
                _table_key(parts, spec, i, operation) for spec in parsed
            )
            if existing_key > new_key:
                position = n
                break
        expected_data = data[:position] + [new_row] + data[position:]
    out_lines = lines[: start + 2] + expected_data + lines[end:]
    out = "\n".join(out_lines)
    out_lines, out_start, out_end, out_nhead = _table_info(out, i, operation, table_index)
    out_data = out_lines[out_start + 2 : out_end]
    out_matches = [
        line
        for line in out_data
        if _table_row_cells(line, out_nhead, i, operation)[key_col - 1] == key_text
    ]
    _contract(
        "post",
        "upsert_table_row.unique_key",
        len(out_matches) == 1 and out_matches[0] == new_row,
        f"block {i}: upsert_table_row did not produce exactly one requested key",
    )
    _contract(
        "invariant",
        "upsert_table_row.preserves_frame_and_order",
        out_data == expected_data
        and out_lines[: out_start + 2] == lines[: start + 2]
        and out_lines[out_end:] == lines[end:],
        f"block {i}: upsert_table_row changed unrelated rows or prose",
    )
    return out


# ======================================================================
# SECTION 4: GENERAL TEXT
# the line utilities, the block language (replace/insert/delete/
# region/lines/indent...), the verify/apply machinery: the editing
# core every file type shares
# ======================================================================


def _as_lines(text: str | Sequence[str]) -> list[str]:
    """new_lines may be a string (one line, newline optional) or a
    list/sequence of lines; returns bare lines (no newline)."""
    if isinstance(text, str):
        if not text:
            return []
        if not text.strip():
            return [text.rstrip("\n")]
        return text.rstrip("\n").split("\n")
    return [str(x).rstrip("\n") for x in text]


def _lines_of(buf: str) -> tuple[list[str], bool]:
    """Split into lines; trailing is True when the file ends with a
    newline (the join must restore it)."""
    trailing = buf.endswith("\n")
    lines = buf.split("\n")
    if trailing:
        lines = lines[:-1]
    return lines, trailing


def _join(lines: list[str], trailing: bool) -> str:
    return "\n".join(lines) + ("\n" if trailing else "")


def _check_range(first: object, last: object, n: int, i: int) -> tuple[int, int]:
    if not isinstance(first, int) or not isinstance(last, int):
        raise CodeEditError(f"block {i}: line range must be two ints - got {first!r}, {last!r}")
    if first < 1 or last < first or last > n:
        raise CodeEditError(
            f"block {i}: line range [{first}, {last}] out of bounds (file has {n} lines)"
        )
    return first, last


def _replace_nth(buf: str, old: str, new: str, k: int) -> str:
    """Replace the k-th (1-based) occurrence of old with new."""
    parts = buf.split(old)
    return old.join(parts[:k]) + new + old.join(parts[k:])


def _regex_once(buf: str, pattern: str, i: int, flags: int = 0) -> tuple[str, str]:
    matches = list(re.finditer(pattern, buf, flags))
    if len(matches) != 1:
        raise CodeEditError(
            f"block {i}: replace_regex pattern matched {len(matches)} "
            "times - must match exactly once"
        )
    return pattern, buf


def _region_of(buf: str, start: str, end: str, i: int) -> tuple[int, int]:
    """Locate the region strictly BETWEEN two unique anchors (anchors
    themselves are kept). start must occur exactly once; end must
    occur exactly once AFTER start."""
    n = buf.count(start)
    if n == 0:
        raise CodeEditError(f"block {i}: replace_region start anchor not found:\n{start[:200]}")
    if n > 1:
        raise CodeEditError(f"block {i}: replace_region start anchor found {n} times - add context")
    a = buf.index(start) + len(start)
    tail = buf[a:]
    m = tail.count(end)
    if m == 0:
        raise CodeEditError(
            f"block {i}: replace_region end anchor not found after start:\n{end[:200]}"
        )
    if m > 1:
        raise CodeEditError(
            f"block {i}: replace_region end anchor found {m} times after start - add context"
        )
    return a, a + tail.index(end)


def _sep(anchor: str, new: str, after: bool) -> str:
    """The separator an insert needs (session 35, addendum 9 - register
    entry 6): when the join point sits between two non-newline
    characters the texts would fuse into one broken line, so a newline
    is forced. An explicit blank line in `new` is preserved as-is."""
    edge_a = anchor[-1] if anchor else "\n"
    edge_b = new[0] if new else "\n"
    if after and edge_a != "\n" and edge_b != "\n":
        return "\n" + new
    if not after and edge_b != "\n" and edge_a != "\n":
        return new + "\n"
    return new


def _find_replace_target(buf: str, target: str, i: int) -> tuple[str, str]:
    """Locate the replace target (session 40, addendum 6): exact
    match first; on a miss, a whitespace-flexible fallback - the
    target's whitespace runs matched as \\s+ - rescues edits written
    against differently-indented or reformatted text, but ONLY when
    the flexible pattern matches exactly one place (ambiguity is a
    refusal, never a guess). Returns (old_actual, new) where
    old_actual is the FILE's own text (what buf.replace must use);
    on failure raises with the target and the file's own text so the
    caller can re-aim instead of guessing."""
    n = buf.count(target)
    if n == 1:
        return target, target
    if n > 1:
        raise CodeEditError(
            f"block {i}: replace target found {n} times - add context to make it unique"
        )
    flex = re.escape(target)
    flex = re.sub(r"(?:\\\s|\\\n|\\ )+", r"\\s+", flex)
    matches = list(re.finditer(flex, buf))
    if len(matches) == 1:
        return matches[0].group(0), target
    if len(matches) > 1:
        raise CodeEditError(
            f"block {i}: replace target not found exactly; a whitespace-flexible "
            f"pass found {len(matches)} candidate places - add context to make it unique"
        )
    # addendum 149: quote-style-flexible rescue - the format hook (and
    # any formatter) legally rewrites ' to " across the file, so an
    # old_str written against the pre-format style stops matching
    # exactly while the CODE is unchanged. Try the quote-swapped
    # target both ways; uniqueness required, same as the whitespace
    # rescue. The file's own text is returned, so the apply is exact.
    swapped = (
        target.replace(chr(39), chr(34)) if chr(39) in target else target.replace(chr(34), chr(39))
    )
    if swapped != target:
        n_sw = buf.count(swapped)
        if n_sw == 1:
            return swapped, target
        if n_sw > 1:
            raise CodeEditError(
                f"block {i}: replace target found {n_sw} times after the "
                f"quote-style swap - add context to make it unique"
            )
    target_lines = target.splitlines()
    first_target_line = target_lines[0] if target_lines else target
    needle = first_target_line.strip()
    hits = [ln for ln in buf.split("\n") if needle and needle in ln]
    ctx = "\n".join(hits[:3]) if hits else buf[:200]
    raise CodeEditError(
        f"block {i}: replace target not found. First target line:\n"
        f"--- wanted ---\n{first_target_line[:200]}\n--- file's near lines ---\n{ctx}\n--- end ---"
    )


_KINDS = (
    "replace",
    "replace_all",
    "replace_n",
    "replace_regex",
    "replace_regex_all",
    "replace_region",
    "sort_table",
    "sort_table_by",
    "upsert_table_row",
    "delete",
    "delete_lines",
    "insert_before",
    "insert_after",
    "set_lines",
    "insert_lines",
    "append",
    "prepend",
    "indent",
    "dedent",
)


def _normalize_block(block: Block) -> Block:
    """Accept the bare (old, new) / (old,) shorthand (session 35,
    addendum 6): a 2/3-tuple whose first element is not a known kind
    is a replace/delete in disguise - the kind tag is inferred, not
    an error."""
    if not block:
        raise CodeEditError("block: empty tuple")
    kind = block[0]
    if isinstance(kind, str) and kind in _KINDS:
        return tuple(block)
    if len(block) == 2:
        return ("replace", block[0], block[1])
    if len(block) == 3 and all(isinstance(x, str) for x in block):
        raise CodeEditError(
            f"block: first element {kind!r} is not a known kind {_KINDS} - "
            "did you forget the kind tag, or is the target not unique?"
        )
    raise CodeEditError(f"block: cannot interpret {block!r} - expected (kind, old, new)")


def _verify_blocks(src: str, blocks: Sequence[Block]) -> str:
    """Check every block against src, in order, and return the simulated result."""
    buf = src
    for i, block in enumerate(blocks):
        block = _normalize_block(block)
        if len(block) < 2:
            raise CodeEditError(f"block {i}: expected (kind, old, new) - got {block!r}")
        kind = block[0]
        if kind == "replace":
            if len(block) != 3:
                raise CodeEditError(f"block {i}: replace needs (replace, old, new)")
            old_actual, _ = _find_replace_target(buf, block[1], i)
            buf = buf.replace(old_actual, block[2], 1)
        elif kind == "delete":
            if len(block) != 2:
                raise CodeEditError(f"block {i}: delete needs (delete, old)")
            n = buf.count(block[1])
            if n == 0:
                raise CodeEditError(f"block {i}: delete target not found:\n{block[1][:400]}")
            if n > 1:
                raise CodeEditError(f"block {i}: delete target found {n} times - add context")
            buf = buf.replace(block[1], "", 1)
        elif kind in ("insert_before", "insert_after"):
            if len(block) != 3:
                raise CodeEditError(f"block {i}: insert needs (kind, anchor, new)")
            n = buf.count(block[1])
            if n == 0:
                raise CodeEditError(f"block {i}: anchor not found:\n{block[1][:200]}")
            if n > 1:
                raise CodeEditError(f"block {i}: anchor found {n} times - add context")
            new = _sep(block[1], block[2], kind == "insert_after")
            new_text = new + block[1] if kind == "insert_before" else block[1] + new
            buf = buf.replace(block[1], new_text, 1)
        elif kind == "replace_all":
            if len(block) != 3:
                raise CodeEditError(f"block {i}: replace_all needs (replace_all, old, new)")
            if buf.count(block[1]) == 0:
                raise CodeEditError(f"block {i}: replace_all target not found:\n{block[1][:400]}")
            buf = buf.replace(block[1], block[2])
        elif kind == "replace_n":
            if len(block) != 4 or not isinstance(block[3], int) or block[3] < 1:
                raise CodeEditError(f"block {i}: replace_n needs (replace_n, old, new, k>=1)")
            n = buf.count(block[1])
            if n < block[3]:
                raise CodeEditError(
                    f"block {i}: replace_n wants occurrence {block[3]} of "
                    f"{n} found - target not present enough times"
                )
            buf = _replace_nth(buf, block[1], block[2], block[3])
        elif kind == "replace_regex":
            if len(block) != 3:
                raise CodeEditError(f"block {i}: replace_regex needs (replace_regex, pattern, new)")
            try:
                _regex_once(buf, block[1], i)
            except re.error as e:
                raise CodeEditError(f"block {i}: bad regex {block[1]!r}: {e}") from e
            buf = re.sub(block[1], block[2], buf, count=1)
        elif kind == "replace_regex_all":
            if len(block) not in (3, 4):
                raise CodeEditError(
                    f"block {i}: replace_regex_all needs "
                    "(replace_regex_all, pattern, new[, expected_count])"
                )
            expected = block[3] if len(block) == 4 else None
            if expected is not None and (
                not isinstance(expected, int) or isinstance(expected, bool) or expected < 1
            ):
                raise CodeEditError(
                    f"block {i}: replace_regex_all expected_count must be an int >= 1"
                )
            try:
                matches = len(re.findall(block[1], buf))
            except re.error as e:
                raise CodeEditError(f"block {i}: bad regex {block[1]!r}: {e}") from e
            if matches == 0:
                raise CodeEditError(f"block {i}: replace_regex_all pattern matched nothing")
            if expected is not None and matches != expected:
                raise CodeEditError(
                    f"block {i}: replace_regex_all expected {expected} matches, found {matches}"
                )
            buf = re.sub(block[1], block[2], buf)
        elif kind == "replace_region":
            if len(block) != 4:
                raise CodeEditError(
                    f"block {i}: replace_region needs (replace_region, start, end, new)"
                )
            a, b = _region_of(buf, block[1], block[2], i)
            buf = buf[:a] + block[3] + buf[b:]
        elif kind == "sort_table":
            if len(block) not in (2, 3, 4):
                raise CodeEditError(
                    f"block {i}: sort_table needs (sort_table, key_col[, numeric[, reverse]])"
                )
            key_col = block[1]
            numeric = block[2] if len(block) >= 3 else True
            reverse = block[3] if len(block) >= 4 else False
            if not isinstance(key_col, int) or key_col < 1:
                raise CodeEditError(f"block {i}: sort_table key_col must be a 1-based int >= 1")
            buf = _sort_table(buf, key_col, bool(numeric), bool(reverse), i)
        elif kind == "sort_table_by":
            if len(block) not in (2, 3, 4):
                raise CodeEditError(
                    f"block {i}: sort_table_by needs "
                    "(sort_table_by, specs[, reverse[, table_index]])"
                )
            buf = _sort_table_by(
                buf,
                block[1],
                bool(block[2]) if len(block) >= 3 else False,
                i,
                block[3] if len(block) == 4 else None,
            )
        elif kind == "upsert_table_row":
            if len(block) not in (4, 5, 6):
                raise CodeEditError(
                    f"block {i}: upsert_table_row needs "
                    "(upsert_table_row, key_col, key, new_row[, sort_specs[, table_index]])"
                )
            buf = _upsert_table_row(
                buf,
                block[1],
                block[2],
                block[3],
                block[4] if len(block) >= 5 else None,
                i,
                block[5] if len(block) == 6 else None,
            )
        elif kind == "set_lines":
            if len(block) != 4:
                raise CodeEditError(f"block {i}: set_lines needs (set_lines, first, last, new)")
            lines, trailing = _lines_of(buf)
            first, last = _check_range(block[1], block[2], len(lines), i)
            buf = _join(lines[: first - 1] + _as_lines(block[3]) + lines[last:], trailing)
        elif kind == "insert_lines":
            if len(block) != 3:
                raise CodeEditError(f"block {i}: insert_lines needs (insert_lines, line, new)")
            lines, trailing = _lines_of(buf)
            _check_range(block[1], block[1], len(lines) + 1, i)
            buf = _join(
                lines[: block[1] - 1] + _as_lines(block[2]) + lines[block[1] - 1 :], trailing
            )
        elif kind == "delete_lines":
            if len(block) != 3:
                raise CodeEditError(f"block {i}: delete_lines needs (delete_lines, first, last)")
            lines, trailing = _lines_of(buf)
            first, last = _check_range(block[1], block[2], len(lines), i)
            buf = _join(lines[: first - 1] + lines[last:], trailing)
        elif kind == "indent":
            if len(block) != 4:
                raise CodeEditError(f"block {i}: indent needs (indent, first, last, prefix)")
            lines, trailing = _lines_of(buf)
            first, last = _check_range(block[1], block[2], len(lines), i)
            buf = _join(
                lines[: first - 1]
                + [block[3] + ln for ln in lines[first - 1 : last]]
                + lines[last:],
                trailing,
            )
        elif kind == "dedent":
            if len(block) != 4:
                raise CodeEditError(f"block {i}: dedent needs (dedent, first, last, prefix)")
            lines, trailing = _lines_of(buf)
            first, last = _check_range(block[1], block[2], len(lines), i)
            pre = block[3] if isinstance(block[3], str) else "    "
            buf = _join(
                lines[: first - 1]
                + [
                    ln[len(pre) :] if ln.startswith(pre) else ln.lstrip()
                    for ln in lines[first - 1 : last]
                ]
                + lines[last:],
                trailing,
            )
        elif kind == "append":
            if len(block) != 2:
                raise CodeEditError(f"block {i}: append needs (append, text)")
            buf = buf + block[1]
        elif kind == "prepend":
            if len(block) != 2:
                raise CodeEditError(f"block {i}: prepend needs (prepend, text)")
            buf = block[1] + buf
        else:
            raise CodeEditError(f"block {i}: unknown kind {kind!r}")
    return buf


def _apply(src: str, blocks: Sequence[Block]) -> tuple[str, list[tuple[str, str]]]:
    buf = src
    regions: list[tuple[str, str]] = []
    for block in blocks:
        kind = block[0]
        if kind == "replace":
            old_actual, _ = _find_replace_target(buf, block[1], 0)
            buf = buf.replace(old_actual, block[2], 1)
            regions.append((old_actual, block[2]))
        elif kind == "delete":
            buf = buf.replace(block[1], "", 1)
        elif kind == "replace_all":
            buf = buf.replace(block[1], block[2])
        elif kind == "insert_before":
            buf = buf.replace(block[1], _sep(block[1], block[2], False) + block[1], 1)
        elif kind == "insert_after":
            buf = buf.replace(block[1], block[1] + _sep(block[1], block[2], True), 1)
        elif kind == "replace_n":
            buf = _replace_nth(buf, block[1], block[2], block[3])
        elif kind == "replace_regex":
            buf = re.sub(block[1], block[2], buf, count=1)
        elif kind == "replace_regex_all":
            buf = re.sub(block[1], block[2], buf)
        elif kind == "replace_region":
            a, b = _region_of(buf, block[1], block[2], 0)
            buf = buf[:a] + block[3] + buf[b:]
        elif kind == "sort_table":
            key_col = block[1]
            numeric = block[2] if len(block) >= 3 else True
            reverse = block[3] if len(block) >= 4 else False
            buf = _sort_table(buf, key_col, bool(numeric), bool(reverse), 0)
        elif kind == "sort_table_by":
            buf = _sort_table_by(
                buf,
                block[1],
                bool(block[2]) if len(block) >= 3 else False,
                0,
                block[3] if len(block) == 4 else None,
            )
        elif kind == "upsert_table_row":
            buf = _upsert_table_row(
                buf,
                block[1],
                block[2],
                block[3],
                block[4] if len(block) >= 5 else None,
                0,
                block[5] if len(block) == 6 else None,
            )
        elif kind == "set_lines":
            lines, trailing = _lines_of(buf)
            buf = _join(lines[: block[1] - 1] + _as_lines(block[3]) + lines[block[2] :], trailing)
        elif kind == "insert_lines":
            lines, trailing = _lines_of(buf)
            buf = _join(
                lines[: block[1] - 1] + _as_lines(block[2]) + lines[block[1] - 1 :], trailing
            )
        elif kind == "delete_lines":
            lines, trailing = _lines_of(buf)
            buf = _join(lines[: block[1] - 1] + lines[block[2] :], trailing)
        elif kind == "indent":
            lines, trailing = _lines_of(buf)
            buf = _join(
                lines[: block[1] - 1]
                + [block[3] + ln for ln in lines[block[1] - 1 : block[2]]]
                + lines[block[2] :],
                trailing,
            )
        elif kind == "dedent":
            lines, trailing = _lines_of(buf)
            pre = block[3] if isinstance(block[3], str) else "    "
            buf = _join(
                lines[: block[1] - 1]
                + [
                    ln[len(pre) :] if ln.startswith(pre) else ln.lstrip()
                    for ln in lines[block[1] - 1 : block[2]]
                ]
                + lines[block[2] :],
                trailing,
            )
        elif kind == "append":
            buf = buf + block[1]
        elif kind == "prepend":
            buf = block[1] + buf
    return buf, regions


def _structured_file_guard(path: str, repair: bool) -> None:
    """THE STRUCTURED-FILE RULE (the author's): .json files are
    always modified via the json module (edit_json is the sanctioned
    path), .csv via the csv module - never raw text. A raw edit on a
    structured file is refused; the ONLY exception is a damaged file
    being REPAIRED (repair=True acknowledges the file is corrupt and
    the edit's purpose is restoration - the corrupt-state repair
    precedent)."""
    ext = path.rsplit(".", 1)[-1].lower() if "." in path else ""
    if ext in ("json", "csv") and not repair:
        raise CodeEditError(
            f"{path}: structured files (.{ext}) are always modified via "
            f"the {'json (edit_json)' if ext == 'json' else 'csv'} module, "
            "never raw text - pass repair=True ONLY if the file is "
            "damaged and this edit repairs it"
        )


def edit(
    path: str,
    blocks: Sequence[Block],
    repair: bool = False,
    invariants: Sequence[Invariant] = (),
) -> None:
    """Apply text blocks and staged invariants as one transaction.

    JSON and CSV still require their structured editors. Invariants receive
    a read-only `{path: staged_content}` mapping before the first write.
    Raw JSON/CSV text edits remain forbidden unless repair=True.
    """
    src, out = _prepare_text(path, blocks, repair)
    _run_invariants(invariants, {path: out})
    _contract(
        "pre",
        "edit.source_unchanged",
        _same_file_content(path, src),
        f"{path}: source changed after preflight; no write was attempted",
    )
    _atomic_write_sync(path, out)


def _prepare_text(path: str, blocks: Sequence[Block], repair: bool = False) -> tuple[str, str]:
    """Run every text gate and return the original and staged contents."""
    _contract(
        "pre",
        "edit.target_exists",
        os.path.isfile(path),
        f"the edit target {path!r} does not exist",
    )
    _contract("pre", "edit.blocks_nonempty", len(blocks) > 0, "an edit needs at least one block")
    _structured_file_guard(path, repair)
    with open(path, encoding="utf-8") as f:
        src = f.read()
    normalized = [_normalize_block(tuple(b)) for b in blocks]
    verified = _verify_blocks(src, normalized)
    out, regions = _apply(src, normalized)
    _contract(
        "post",
        "prepare_text.preflight_apply_agree",
        out == verified,
        f"{path}: preflight and apply produced different contents",
    )
    _check_delimiters(src, out, path, regions)
    _check_python_syntax(src, out, path)
    _check_replacement_seam(out, path)
    _verify_result(out, normalized, path)
    out = _fix_markdown(out, path)
    _check_markdown(src, out, path)
    return src, out


def _verify_result(out: str, blocks: Sequence[Block], path: str) -> None:
    """Check every block post-condition against the in-memory result.
    Runs BEFORE the write so a failure leaves the file untouched."""
    for i, block in enumerate(blocks):
        kind = block[0]
        if kind in ("replace", "replace_all", "replace_n") and block[2] and block[2] not in out:
            raise CodeEditError(f"{path}: block {i} verify failed (new text not in the result)")
        if (
            kind in ("replace", "replace_all")
            and block[2] != block[1]
            and block[1] not in block[2]
            and block[1] in out
        ):
            raise CodeEditError(f"{path}: block {i} verify failed (old text still in the result)")
        if (
            kind
            in (
                "insert_before",
                "insert_after",
                "set_lines",
                "insert_lines",
                "append",
                "prepend",
            )
            and block[-1]
            and _as_lines(block[-1])
            and not all(ln in out for ln in _as_lines(block[-1]))
            and block[-1] not in out
        ):
            raise CodeEditError(
                f"{path}: block {i} verify failed (inserted text not in the result)"
            )
        if kind == "delete" and block[1] in out:
            raise CodeEditError(
                f"{path}: block {i} verify failed (deleted text still in the result)"
            )
        if kind == "upsert_table_row" and block[3] not in out:
            raise CodeEditError(f"{path}: block {i} verify failed (upserted row not in the result)")
        if kind == "replace_regex" and "\\" not in block[2]:
            if block[2] not in out:
                raise CodeEditError(
                    f"{path}: block {i} verify failed (replacement text not in the result)"
                )


def replace_verified(
    path: str,
    replaces: Sequence[tuple[str, str] | tuple[str, str, int]],
    count: int = 1,
) -> None:
    """Scripted replaces with asserts, as a first-class transaction
    (session 37, addendum 12). Born from the session-37 incident class
    (notebook addendum 6): when the conversational edit tool fails on
    wrapped-line old_str, the established workaround was a hand-rolled
    `python3 open/write` script with asserts - which BYPASSES every
    guarantee of this tool (the md auto-fixer, the md-lint gate, the
    delimiter check, the atomic synced write). The addendum-6 MD058
    escaped to git exactly that way. This function is that pattern
    done right, so there is never a reason to bypass the editor:

    replaces: a list of (old, new) pairs, or (old, new, count) triples
    for a per-pair expected count (session 37, addendum 82: a mixed
    transaction - one unique pair plus one all-occurrences pair - had
    to be split into two calls, doubling the failure surface). Each old
    must occur EXACTLY its count times (default 1: unique; the assert
    is the scripted-replace assert, enforced by the tool now). Pairs
    apply in order against the running buffer, so a later pair may
    match text a earlier pair inserted. On ANY assert failure the file
    is untouched (nothing is written until every pair verifies).

    The full edit() pipeline runs on the assembled result: the md
    auto-fixer (blank lines around tables, trailing newline), the
    md-lint no-new-violations gate, and the delimiter balance check -
    a scripted replace can no longer smuggle a lint break into git.
    """
    _contract(
        "pre",
        "replace_verified.count_positive",
        isinstance(count, int) and not isinstance(count, bool) and count >= 1,
        f"expected occurrence count must be an int >= 1, got {count!r}",
    )
    with open(path, encoding="utf-8") as f:
        src = f.read()
    blocks: list[Block] = []
    for i, item in enumerate(replaces):
        old, new, pair_count = (item + (count,))[:3] if len(item) == 2 else item
        n = src.count(old)
        if n != pair_count:
            raise CodeEditError(
                f"{path}: replace pair {i} assert failed: old text occurs "
                f"{n} time(s), expected exactly {pair_count}"
            )
        blocks.append(("replace_n", old, new, 1) if pair_count == 1 else ("replace_all", old, new))
    edit(path, blocks)


def src_count(path: str, text: str) -> int:
    """How many times text occurs in path right now (the assert helper
    for replace_verified; exposed for callers that build their own
    conditions)."""
    _contract(
        "pre",
        "src_count.target_exists",
        os.path.isfile(path),
        f"the count target {path!r} does not exist",
    )
    with open(path, encoding="utf-8") as f:
        return f.read().count(text)


# ======================================================================
# SECTION 5: STRUCTURED FILES - JSON/CSV
# always modified via their modules, never raw text: edit_json
# is the sanctioned JSON path; raw text edits on .json/.csv are
# REFUSED unless repair=True (the damaged-file exception - a
# corrupt file being repaired by hand)
# ======================================================================


def _prepare_json(path: str, ops: Sequence[JsonOp]) -> tuple[str, str]:  # noqa: C901
    """Prepare structured JSON edits as one verified transaction (the registry
    incident: json.load + dict surgery + json.dump as an ad-hoc script
    had NO verification - a typo'd key silently created a new entry,
    a wrong path corrupted the tree). ops apply in order against the
    parsed document, each a tuple:

      ("set", path, value)        path = dotted keys ("_meta.roster_size"),
                                   a list index ("rows.3.name"), or a list of
                                   keys (["LFM2.5-230M"]) when a key itself
                                   contains a dot; creates intermediate dicts
                                   as needed; the write is REFUSED if the
                                   parent is not a dict
      ("delete", path)            refuse when the path does not exist
      ("append", path, value)      the path must be a list
      ("merge", path, dict)        the path must be a dict; refuse on key
                                   collision (an overwrite is a "set")

    The result must re-parse as JSON and every op's effect is verified
    post-apply (a "set" reads back the value; a "delete" reads back
    absent). The caller writes the returned staged text through the
    atomic synced write and on-disk re-read comparison. Formatting:
    indent=1, keep the file's existing style otherwise (sorted keys are
    NOT imposed - insertion order is the document's own business)."""
    _contract(
        "pre",
        "edit_json.target_exists",
        os.path.isfile(path),
        f"the JSON edit target {path!r} does not exist",
    )
    with open(path, encoding="utf-8") as f:
        src = f.read()
    try:
        doc = json.loads(src)
    except ValueError as e:
        raise CodeEditError(f"{path}: not valid JSON ({e}) - refused, file untouched") from e

    def resolve(parent: Any, keys: list[str], i: int, create: bool) -> Any:
        node = parent
        for k in keys:
            if isinstance(node, dict):
                if k not in node:
                    if not create:
                        raise CodeEditError(
                            f"{path}: op {i}: path {'.'.join(keys)!r} - {k!r} not found"
                        )
                    node[k] = {}
                node = node[k]
            elif isinstance(node, list):
                try:
                    node = node[int(k)]
                except (ValueError, IndexError) as e:
                    raise CodeEditError(
                        f"{path}: op {i}: path {'.'.join(keys)!r} - {k!r} is not "
                        "a valid index into a list"
                    ) from e
            else:
                raise CodeEditError(
                    f"{path}: op {i}: path {'.'.join(keys)!r} - cannot descend "
                    f"into {type(node).__name__} at {k!r}"
                )
        return node

    def keys_of(op: JsonOp, i: int) -> list[str]:
        raw = op[1]
        if isinstance(raw, str):
            keys = raw.split(".")
        elif isinstance(raw, Sequence):
            keys = [str(k) for k in raw]
        else:
            raise CodeEditError(f"{path}: op {i}: path must be a dotted string or a list of keys")
        if not keys or any(not k for k in keys):
            raise CodeEditError(f"{path}: op {i}: empty path component")
        return keys

    for i, op in enumerate(ops):
        kind = op[0]
        keys = keys_of(op, i)
        if kind == "set":
            parent = resolve(doc, keys[:-1], i, create=True)
            leaf = keys[-1]
            if isinstance(parent, dict):
                parent[leaf] = op[2]
            elif isinstance(parent, list):
                try:
                    parent[int(leaf)] = op[2]
                except (ValueError, IndexError) as e:
                    raise CodeEditError(
                        f"{path}: op {i}: index {leaf!r} invalid for the list"
                    ) from e
            else:
                raise CodeEditError(f"{path}: op {i}: cannot set into {type(parent).__name__}")
        elif kind == "delete":
            parent = resolve(doc, keys[:-1], i, create=False)
            leaf = keys[-1]
            if isinstance(parent, dict):
                if leaf not in parent:
                    raise CodeEditError(f"{path}: op {i}: {leaf!r} not present")
                del parent[leaf]
            elif isinstance(parent, list):
                try:
                    del parent[int(leaf)]
                except (ValueError, IndexError) as e:
                    raise CodeEditError(f"{path}: op {i}: index {leaf!r} invalid") from e
            else:
                raise CodeEditError(f"{path}: op {i}: cannot delete from scalar")
        elif kind == "append":
            node = resolve(doc, keys, i, create=False)
            if not isinstance(node, list):
                raise CodeEditError(f"{path}: op {i}: append target is not a list")
            node.append(op[2])
        elif kind == "merge":
            if not isinstance(op[2], dict):
                raise CodeEditError(f"{path}: op {i}: merge value is not a dict")
            node = resolve(doc, keys, i, create=False)
            if not isinstance(node, dict):
                raise CodeEditError(f"{path}: op {i}: merge target is not a dict")
            clash = set(node) & set(op[2])
            if clash:
                raise CodeEditError(
                    f"{path}: op {i}: merge key collision {sorted(clash)} - "
                    "an overwrite is a (set, ...), never a silent merge"
                )
            node.update(op[2])
        else:
            raise CodeEditError(f"{path}: op {i}: unknown json op {kind!r}")

    # verify: the result re-parses, and every op's effect reads back
    out = json.dumps(doc, indent=1)
    try:
        recheck = json.loads(out)
    except ValueError as e:
        raise CodeEditError(f"{path}: the edited document does not re-parse ({e})") from e
    _contract(
        "post",
        "edit_json.round_trip",
        _json_same_value(recheck, doc),
        f"{path}: JSON serialization changed the document value",
    )
    for i, op in enumerate(ops):
        keys = keys_of(op, i)
        node = recheck
        try:
            for k in keys:
                node = node[k] if isinstance(node, dict) else node[int(k)]
        except (KeyError, IndexError, ValueError, TypeError) as e:
            if op[0] == "delete":
                continue  # absent is exactly what a delete verifies
            raise CodeEditError(f"{path}: op {i} verify failed (path not in result)") from e
        if op[0] == "delete":
            raise CodeEditError(f"{path}: op {i} verify failed (deleted path is still present)")
        if op[0] == "set" and not _json_same_value(node, op[2]):
            raise CodeEditError(f"{path}: op {i} verify failed (value mismatch after write)")
        if op[0] == "append" and (
            not isinstance(node, list) or not node or not _json_same_value(node[-1], op[2])
        ):
            raise CodeEditError(f"{path}: op {i} verify failed (appended value mismatch)")
        if op[0] == "merge" and (
            not isinstance(node, dict)
            or any(
                key not in node or not _json_same_value(node[key], value)
                for key, value in op[2].items()
            )
        ):
            raise CodeEditError(f"{path}: op {i} verify failed (merged value mismatch)")
    return src, out


def edit_json(
    path: str,
    ops: Sequence[JsonOp],
    invariants: Sequence[Invariant] = (),
) -> None:
    """Apply JSON ops and staged invariants as one atomic transaction."""
    src, out = _prepare_json(path, ops)
    _run_invariants(invariants, {path: out})
    _contract(
        "pre",
        "edit_json.source_unchanged",
        _same_file_content(path, src),
        f"{path}: source changed after preflight; no write was attempted",
    )
    _atomic_write_sync(path, out)


if __name__ == "__main__":
    import sys as _sys

    if len(_sys.argv) > 1 and _sys.argv[1] == "--selftest":
        _rc = _selftest()
        print("\n" + ("ALL GATE TESTS PASS" if _rc == 0 else f"{_rc} FAILURES"))
        raise SystemExit(1 if _rc else 0)
    import argparse

    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("path", help="file to edit")
    ap.add_argument(
        "--check",
        action="store_true",
        help="verify blocks only (JSON on stdin) - no write",
    )
    ap.add_argument(
        "--preview",
        action="store_true",
        help="print the unified diff edit() would produce - no write",
    )
    ap.add_argument(
        "--blocks-file",
        dest="blocks_file",
        default=None,
        help="read the JSON spec from this file instead of stdin",
    )
    ap.add_argument(
        "--write",
        action="store_true",
        help="create/overwrite path with spec[content] - the write() surface",
    )
    args = ap.parse_args()
    import json
    import sys

    if args.blocks_file:
        with open(args.blocks_file, encoding="utf-8") as f:
            spec = json.load(f)
    else:
        spec = json.load(sys.stdin)
    if args.write:
        write(args.path, spec["content"])
        print(f"OK - wrote {args.path} ({len(spec['content'])} chars)")
    elif args.check:
        check(args.path, [tuple(b) for b in spec["blocks"]])
        print("OK - all blocks verify (full gate: verify, delimiters, syntax, markdown)")
    elif args.preview:
        sys.stdout.write(preview(args.path, [tuple(b) for b in spec["blocks"]]))
    else:
        edit(args.path, [tuple(b) for b in spec["blocks"]])
        print(f"OK - {len(spec['blocks'])} block(s) applied and synced to {args.path}")
