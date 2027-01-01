"""Exam2 chain and elevator prompts with strict grading."""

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

ELEVATOR_INSTRUCTIONS = """Task 2: elevator
Each row shows a floor number, a token, and a signed jump.
From a floor, add the jump to the floor number to find the next floor. A jump of 0 marks the tail.
Your goal is to find the head floor and list every token in visit order. The head floor is not given in the task.
The head floor is the only floor not reached by another floor's nonzero jump. Follow the jumps until you reach the row whose jump is 0."""

ANSWER_INSTRUCTIONS = """You may show concise work before the answer. Your final line must match the example format exactly: the text ANSWER: followed by one space, then the tokens in order with one comma and one space between them. Do not add brackets, extra words, or trailing punctuation, and do not write anything after the final line."""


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


def _validate_level(level: int) -> None:
    warn_contract(
        "pre",
        "exam2.level",
        isinstance(level, int) and not isinstance(level, bool) and level >= 0,
        f"invalid exam level: {level!r}",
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
    _validate_level(level)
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


def _validate_shared_prompt(prompt: str) -> None:
    warn_contract(
        "post",
        "exam2.shared_instructions",
        "chain following and elevator" in prompt
        and "time limit" in prompt
        and "concise" in prompt,
        "the prompt must announce both tasks, the time limit, and concise work",
    )


def chain_prompt(exam: dict[str, Any]) -> str:
    _validate_chain(exam)
    rows = "\n".join(f"  ({a}, {b})" for a, b in exam["rows"])
    prompt = f"""{SHARED_INSTRUCTIONS}

{CHAIN_INSTRUCTIONS}

{CHAIN_DEMO}

Task:
{rows}

{ANSWER_INSTRUCTIONS}"""
    _validate_shared_prompt(prompt)
    warn_contract(
        "post",
        "exam2.head_not_given",
        f"the chain starts at {exam['start']}" not in prompt.lower(),
        "the actual chain head must not be stated in the prompt",
    )
    return prompt


def _elevator_head_floor(exam: dict[str, Any]) -> int:
    rows = exam["rows"]
    floors = {floor for floor, _token, _jump in rows}
    if len(rows) == 1:
        return rows[0][0]
    targets = {floor + jump for floor, _token, jump in rows if jump != 0}
    heads = floors - targets
    warn_contract(
        "post",
        "exam2.elevator_unique_head",
        len(heads) == 1,
        f"expected one head floor, got {sorted(heads)!r}",
    )
    return next(iter(heads))


def _validate_elevator(exam: dict[str, Any]) -> None:
    _validate_path(exam)
    path = exam["path"]
    raw_rows = exam.get("rows")
    warn_contract(
        "post",
        "exam2.elevator_shape",
        exam.get("part") == "elevator"
        and len(set(path)) == len(path)
        and isinstance(raw_rows, list)
        and len(raw_rows) == len(path)
        and all(
            isinstance(row, (list, tuple))
            and len(row) == 3
            and isinstance(row[0], int)
            and not isinstance(row[0], bool)
            and isinstance(row[1], str)
            and isinstance(row[2], int)
            and not isinstance(row[2], bool)
            for row in raw_rows
        ),
        "an elevator must have one floor, token, and integer jump per path token",
    )
    rows = [tuple(row) for row in raw_rows]
    floors = {floor for floor, _token, _jump in rows}
    tokens = {token for _floor, token, _jump in rows}
    warn_contract(
        "post",
        "exam2.elevator_rows",
        len(floors) == len(rows)
        and floors == set(range(1, len(rows) + 1))
        and tokens == set(path),
        "elevator floors must be unique and consecutive, with one row per path token",
    )
    token_floors = {token: floor for floor, token, _jump in rows}
    head_floor = _elevator_head_floor(exam)
    warn_contract(
        "post",
        "exam2.elevator_head",
        head_floor == token_floors[path[0]],
        f"expected head floor {token_floors[path[0]]}, got {head_floor}",
    )
    tails = {floor for floor, _token, jump in rows if jump == 0}
    warn_contract(
        "post",
        "exam2.elevator_tail",
        tails == {token_floors[path[-1]]},
        f"expected only tail floor {token_floors[path[-1]]}, got {sorted(tails)!r}",
    )
    targets = [floor + jump for floor, _token, jump in rows if jump != 0]
    warn_contract(
        "post",
        "exam2.elevator_targets",
        len(targets) == len(set(targets)) and set(targets) <= floors,
        "nonzero jumps must target distinct floors inside the task",
    )
    expected_rows = []
    for index, token in enumerate(path):
        floor = token_floors[token]
        jump = 0 if index == len(path) - 1 else token_floors[path[index + 1]] - floor
        expected_rows.append((floor, token, jump))
    warn_contract(
        "post",
        "exam2.elevator_path",
        sorted(rows) == sorted(expected_rows),
        "the floors and jumps do not form the expected path exactly once",
    )


def build_elevator(seed: int, level: int) -> dict[str, Any]:
    _validate_level(level)
    exam = _exam1.build_elevator(seed, level)
    exam["rows"].sort(key=lambda row: row[0])
    _validate_elevator(exam)
    return exam


ELEVATOR_DEMO_EXAM: dict[str, Any] = {
    "part": "elevator",
    "level": 3,
    "seed": -1,
    "rows": [(1, "bbb", 2), (2, "aaa", -1), (3, "ccc", 1), (4, "ddd", 0)],
    "start": "aaa",
    "path": ["aaa", "bbb", "ccc", "ddd"],
}


def _render_elevator_demo(exam: dict[str, Any]) -> str:
    rows = "\n".join(
        f"  {floor}. {token}  {jump:+d}"
        for floor, token, jump in sorted(exam["rows"])
    )
    path = exam["path"]
    head_floor = _elevator_head_floor(exam)
    token_floors = {token: floor for floor, token, _jump in exam["rows"]}
    tail_floor = token_floors[path[-1]]
    return f"""Worked example:
{rows}
The head is floor {head_floor} ({path[0]}): it is the only floor not reached by another floor's nonzero jump.
Following the jumps gives {' -> '.join(path)}. Floor {tail_floor} ({path[-1]}) has jump 0, so it is the tail.
ANSWER: {', '.join(path)}"""


_validate_elevator(ELEVATOR_DEMO_EXAM)
ELEVATOR_DEMO = _render_elevator_demo(ELEVATOR_DEMO_EXAM)


def elevator_prompt(exam: dict[str, Any]) -> str:
    _validate_elevator(exam)
    ordered_rows = sorted(exam["rows"])
    rows = "\n".join(
        f"  {floor}. {token}  {jump:+d}" for floor, token, jump in ordered_rows
    )
    prompt = f"""{SHARED_INSTRUCTIONS}

{ELEVATOR_INSTRUCTIONS}

{ELEVATOR_DEMO}

Task:
{rows}

{ANSWER_INSTRUCTIONS}"""
    _validate_shared_prompt(prompt)
    warn_contract(
        "post",
        "exam2.elevator_head_not_given",
        f"the chain starts at {exam['start']}" not in prompt.lower(),
        "the actual elevator head must not be stated in the prompt",
    )
    task = prompt.split("\nTask:\n", 1)[1].split("\n\n", 1)[0]
    rendered_floors = [int(line.strip().split(".", 1)[0]) for line in task.splitlines()]
    warn_contract(
        "post",
        "exam2.elevator_floor_order",
        rendered_floors == sorted(rendered_floors),
        "elevator rows must be printed by floor, never in path order",
    )
    return prompt


def score_exam(answer: str, exam: dict[str, Any], finish_reason: str) -> bool:
    if exam.get("part") == "chain":
        _validate_chain(exam)
    elif exam.get("part") == "elevator":
        _validate_elevator(exam)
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
