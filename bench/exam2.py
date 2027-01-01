"""Exam2 chain prompts and strict grading; exam1 remains unchanged."""

from __future__ import annotations

import re
from typing import Any

from bench import exam as _exam1
from bench.contracts import warn_contract

ask_exam = _exam1.ask_exam
bell_window = _exam1.bell_window

TOKEN = re.compile(r"[a-z]{3}")
ANSWER_LINE = re.compile(r"ANSWER: ([a-z]{3}(?:, [a-z]{3})*)")

SHARED_INSTRUCTIONS = """You will solve two tasks: chain following and elevator. You will receive one task at a time.
There is a time limit. You may show your work, but be concise and finish before the time runs out.
Every input is well-formed: it has exactly one valid solution and uses every row exactly once."""

CHAIN_INSTRUCTIONS = """Task 1: chain following
Each pair (A, B) means that B immediately follows A.
Your goal is to find the head and list every token in chain order. The head is not given in the task.
The head is the only token that appears as a first item but never as a second item. Follow each pair until you reach the token that never appears as a first item."""


def _validate_path(exam: dict[str, Any]) -> None:
    path = exam.get("path")
    warn_contract(
        "pre",
        "exam2.path",
        isinstance(path, list)
        and bool(path)
        and all(isinstance(token, str) and TOKEN.fullmatch(token) for token in path),
        "the expected path must be a nonempty list of lowercase three-letter tokens",
    )


def _validate_chain(exam: dict[str, Any]) -> None:
    _validate_path(exam)
    path = exam["path"]
    raw_rows = exam.get("rows")
    warn_contract(
        "post",
        "exam2.chain_shape",
        exam.get("part") == "chain"
        and len(path) >= 2
        and len(set(path)) == len(path)
        and isinstance(raw_rows, list)
        and len(raw_rows) == len(path) - 1
        and all(isinstance(pair, (list, tuple)) and len(pair) == 2 for pair in raw_rows),
        "a chain must be a simple path with one row per link",
    )
    rows = [tuple(pair) for pair in raw_rows]
    first = {a for a, _b in rows}
    second = {b for _a, b in rows}
    warn_contract(
        "post",
        "exam2.chain_unique_head",
        first - second == {path[0]},
        f"expected the unique head {path[0]!r}, got {sorted(first - second)!r}",
    )
    warn_contract(
        "post",
        "exam2.chain_unique_tail",
        second - first == {path[-1]},
        f"expected the unique tail {path[-1]!r}, got {sorted(second - first)!r}",
    )
    warn_contract(
        "post",
        "exam2.chain_path",
        sorted(rows) == sorted(zip(path, path[1:])),
        "the rows do not form the expected path exactly once",
    )


def build_chain(seed: int, level: int) -> dict[str, Any]:
    warn_contract(
        "pre",
        "exam2.level",
        isinstance(level, int) and not isinstance(level, bool) and level >= 0,
        f"invalid exam level: {level!r}",
    )
    exam = _exam1.build_chain(seed, level)
    _validate_chain(exam)
    return exam


CHAIN_DEMO_EXAM: dict[str, Any] = {
    "part": "chain",
    "level": 2,
    "seed": -1,
    "rows": [("bbb", "ccc"), ("aaa", "bbb"), ("ccc", "ddd")],
    "start": "aaa",
    "path": ["aaa", "bbb", "ccc", "ddd"],
}


def _render_chain_demo(exam: dict[str, Any]) -> str:
    rows = "\n".join(f"  ({a}, {b})" for a, b in exam["rows"])
    path = exam["path"]
    return f"""Worked example:
{rows}
The head is {path[0]}: it appears as a first item but never as a second item.
Following the pairs gives {' -> '.join(path)}. The tail is {path[-1]} because it never appears as a first item.
ANSWER: {', '.join(path)}"""


_validate_chain(CHAIN_DEMO_EXAM)
CHAIN_DEMO = _render_chain_demo(CHAIN_DEMO_EXAM)


def chain_prompt(exam: dict[str, Any]) -> str:
    _validate_chain(exam)
    rows = "\n".join(f"  ({a}, {b})" for a, b in exam["rows"])
    prompt = f"""{SHARED_INSTRUCTIONS}

{CHAIN_INSTRUCTIONS}

{CHAIN_DEMO}

Task:
{rows}

You may show concise work before the answer. Your final line must match the example format exactly: the text ANSWER: followed by one space, then the tokens in order with one comma and one space between them. Do not add brackets, extra words, or trailing punctuation, and do not write anything after the final line."""
    warn_contract(
        "post",
        "exam2.shared_instructions",
        "chain following and elevator" in prompt
        and "time limit" in prompt
        and "concise" in prompt,
        "the prompt must announce both tasks, the time limit, and concise work",
    )
    warn_contract(
        "post",
        "exam2.head_not_given",
        f"the chain starts at {exam['start']}" not in prompt.lower(),
        "the actual chain head must not be stated in the prompt",
    )
    return prompt


def score_exam(answer: str, exam: dict[str, Any], finish_reason: str) -> bool:
    if exam.get("part") == "chain":
        _validate_chain(exam)
    else:
        _validate_path(exam)
    if finish_reason == "length" or finish_reason.startswith("error:"):
        return False
    lines = (answer or "").splitlines()
    while lines and not lines[-1].strip():
        lines.pop()
    if not lines:
        return False
    match = ANSWER_LINE.fullmatch(lines[-1])
    return match is not None and match.group(1).split(", ") == exam["path"]
