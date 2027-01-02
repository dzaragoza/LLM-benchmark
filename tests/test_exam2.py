import unittest
from collections.abc import Sequence
from typing import Any

from bench import exam2

LEVELS = range(101)
SEEDS = range(256)
EXAMS_PER_TASK = len(LEVELS) * len(SEEDS)


def _require(condition: bool, message: str) -> None:
    if not condition:
        raise AssertionError(message)


def _answer(tokens: Sequence[str]) -> str:
    return f"ANSWER: {', '.join(tokens)}"


def _chain_solution(exam: dict[str, Any]) -> list[str]:
    rows = [tuple(pair) for pair in exam["rows"]]
    next_by_first = {}
    prev_by_second = {}
    for first, second in rows:
        _require(first not in next_by_first, f"duplicate first item: {first}")
        _require(second not in prev_by_second, f"duplicate second item: {second}")
        next_by_first[first] = second
        prev_by_second[second] = first

    heads = set(next_by_first) - set(prev_by_second)
    tails = set(prev_by_second) - set(next_by_first)
    _require(len(heads) == 1, f"chain heads are not unique: {sorted(heads)}")
    _require(len(tails) == 1, f"chain tails are not unique: {sorted(tails)}")
    head = next(iter(heads))
    tail = next(iter(tails))

    path = []
    visited = set()
    current = head
    while True:
        _require(current not in visited, f"chain contains a loop at {current}")
        visited.add(current)
        path.append(current)
        if current not in next_by_first:
            break
        current = next_by_first[current]
        _require(len(path) <= len(rows) + 1, "chain path exceeds the row count")

    all_tokens = set(next_by_first) | set(prev_by_second)
    _require(visited == all_tokens, "chain rows are disconnected from the head")
    _require(len(path) == len(rows) + 1, "chain does not use every row exactly once")
    _require(path[-1] == tail, "chain ends at the wrong tail")
    _require(
        sorted(rows) == sorted(zip(path, path[1:], strict=False)),
        "chain rows do not match the solved path",
    )
    return path


def _elevator_solution(exam: dict[str, Any]) -> tuple[list[str], int, int]:
    rows = [tuple(row) for row in exam["rows"]]
    by_floor = {}
    for floor, token, jump in rows:
        _require(floor not in by_floor, f"duplicate elevator floor: {floor}")
        by_floor[floor] = (token, jump)

    floors = set(by_floor)
    _require(
        floors == set(range(1, len(rows) + 1)),
        f"elevator floors are not consecutive: {sorted(floors)}",
    )
    tails = {floor for floor, (_token, jump) in by_floor.items() if jump == 0}
    _require(len(tails) == 1, f"elevator tails are not unique: {sorted(tails)}")
    tail = next(iter(tails))

    targets = []
    for floor, (_token, jump) in by_floor.items():
        if jump == 0:
            continue
        target = floor + jump
        _require(target in floors, f"jump from {floor} leaves the exam at {target}")
        targets.append(target)
    _require(len(targets) == len(set(targets)), "elevator targets are not unique")

    heads = floors - set(targets)
    _require(len(heads) == 1, f"elevator heads are not unique: {sorted(heads)}")
    head = next(iter(heads))

    path = []
    floor_path = []
    visited = set()
    current = head
    while True:
        _require(current not in visited, f"elevator contains a loop at floor {current}")
        visited.add(current)
        floor_path.append(current)
        token, jump = by_floor[current]
        path.append(token)
        if jump == 0:
            break
        current += jump
        _require(len(path) <= len(rows), "elevator path exceeds the row count")

    _require(current == tail, "elevator ends at the wrong tail")
    _require(visited == floors, "elevator rows are disconnected from the head")
    _require(len(path) == len(rows), "elevator does not visit every floor exactly once")
    for index, floor in enumerate(floor_path):
        _token, jump = by_floor[floor]
        expected = 0 if index == len(floor_path) - 1 else floor_path[index + 1] - floor
        _require(jump == expected, f"wrong jump at floor {floor}")
    return path, head, tail


def _task_suffix(prompt: str) -> str:
    return prompt.split("\nTask:\n", 1)[1]


class Exam2Validation(unittest.TestCase):
    def test_worked_examples(self) -> None:
        chain = exam2.CHAIN_DEMO_EXAM
        chain_path = _chain_solution(chain)
        self.assertEqual(chain["path"], chain_path)
        self.assertEqual(chain["start"], chain_path[0])
        self.assertIn(f"The head is {chain_path[0]}:", exam2.CHAIN_DEMO)
        self.assertIn(
            f"Following the pairs gives {' -> '.join(chain_path)}.",
            exam2.CHAIN_DEMO,
        )
        for first, second in chain["rows"]:
            self.assertIn(f"  ({first}, {second})", exam2.CHAIN_DEMO)

        elevator = exam2.ELEVATOR_DEMO_EXAM
        elevator_path, head, tail = _elevator_solution(elevator)
        self.assertEqual(elevator["path"], elevator_path)
        self.assertEqual(elevator["start"], elevator_path[0])
        self.assertIn(
            f"The head is floor {head} ({elevator_path[0]}):",
            exam2.ELEVATOR_DEMO,
        )
        self.assertIn(
            f"Floor {tail} ({elevator_path[-1]}) has jump 0",
            exam2.ELEVATOR_DEMO,
        )
        for floor, token, jump in elevator["rows"]:
            self.assertIn(f"  {floor}. {token}  {jump:+d}", exam2.ELEVATOR_DEMO)

        for exam, demo in (
            (chain, exam2.CHAIN_DEMO),
            (elevator, exam2.ELEVATOR_DEMO),
        ):
            answer = _answer(exam["path"])
            self.assertEqual(answer, demo.splitlines()[-1])
            self.assertTrue(exam2.score_exam(answer, exam, "stop"))

    def test_chain_levels_0_to_100_all_instance_keys(self) -> None:
        checked = 0
        for level in LEVELS:
            for seed in SEEDS:
                label = f"chain seed={seed} level={level}"
                exam = exam2.build_chain(seed, level)
                self.assertEqual(level + 1, len(exam["rows"]), label)
                self.assertEqual(level + 2, len(exam["path"]), label)
                self.assertEqual(len(exam["path"]), len(set(exam["path"])), label)
                solved = _chain_solution(exam)
                self.assertEqual(exam["path"], solved, label)
                self.assertEqual(exam["start"], solved[0], label)

                prompt = exam2.chain_prompt(exam)
                self.assertIn("chain following and elevator", prompt, label)
                self.assertIn("time limit", prompt, label)
                self.assertIn("concise", prompt, label)
                self.assertNotIn("The head is not given in the task.", prompt, label)
                self.assertEqual(1, prompt.count(exam2.CHAIN_DEMO), label)
                rows = "\n".join(f"  ({a}, {b})" for a, b in exam["rows"])
                expected = f"{rows}\n\n{exam2.ANSWER_INSTRUCTIONS}"
                self.assertEqual(expected, _task_suffix(prompt), label)
                checked += 1
        self.assertEqual(EXAMS_PER_TASK, checked)

    def test_elevator_levels_0_to_100_all_instance_keys(self) -> None:
        checked = 0
        for level in LEVELS:
            for seed in SEEDS:
                label = f"elevator seed={seed} level={level}"
                exam = exam2.build_elevator(seed, level)
                self.assertEqual(level + 1, len(exam["rows"]), label)
                self.assertEqual(level + 1, len(exam["path"]), label)
                self.assertEqual(len(exam["path"]), len(set(exam["path"])), label)
                floors = [floor for floor, _token, _jump in exam["rows"]]
                self.assertEqual(list(range(1, level + 2)), floors, label)
                solved, head, tail = _elevator_solution(exam)
                self.assertEqual(exam["path"], solved, label)
                self.assertEqual(exam["start"], solved[0], label)
                token_floors = {token: floor for floor, token, _jump in exam["rows"]}
                self.assertEqual(token_floors[exam["start"]], head, label)
                self.assertEqual(token_floors[exam["path"][-1]], tail, label)

                prompt = exam2.elevator_prompt(exam)
                self.assertIn("chain following and elevator", prompt, label)
                self.assertIn("time limit", prompt, label)
                self.assertIn("concise", prompt, label)
                self.assertNotIn("The head floor is not given in the task.", prompt, label)
                self.assertEqual(1, prompt.count(exam2.ELEVATOR_DEMO), label)
                rows = "\n".join(
                    f"  {floor}. {token}  {jump:+d}" for floor, token, jump in sorted(exam["rows"])
                )
                expected = f"{rows}\n\n{exam2.ANSWER_INSTRUCTIONS}"
                self.assertEqual(expected, _task_suffix(prompt), label)
                checked += 1
        self.assertEqual(EXAMS_PER_TASK, checked)

    def test_strict_grader(self) -> None:
        for exam in (exam2.CHAIN_DEMO_EXAM, exam2.ELEVATOR_DEMO_EXAM):
            path = exam["path"]
            exact = _answer(path)
            cases = [
                ("exact", exact, "stop", True),
                ("concise work", f"Head first.\n{exact}", "stop", True),
                ("trailing blank lines", f"{exact}\n\n", "stop", True),
                ("complete at time limit", exact, "time_limit", True),
                ("wrong order", _answer(list(reversed(path))), "stop", False),
                ("extra token", _answer(path + [path[0]]), "stop", False),
                ("missing token", _answer(path[:-1]), "stop", False),
                ("duplicate token", _answer(path + [path[-1]]), "stop", False),
                (
                    "uppercase tokens",
                    _answer([token.upper() for token in path]),
                    "stop",
                    False,
                ),
                ("missing spaces", f"ANSWER: {','.join(path)}", "stop", False),
                ("double spaces", f"ANSWER: {',  '.join(path)}", "stop", False),
                ("brackets", f"ANSWER: [{', '.join(path)}]", "stop", False),
                ("trailing punctuation", f"{exact}.", "stop", False),
                ("text after answer", f"{exact}\nmore", "stop", False),
                ("no answer marker", ", ".join(path), "stop", False),
                ("leading space", f" {exact}", "stop", False),
                ("trailing space", f"{exact} ", "stop", False),
                ("length bell", exact, "length", False),
                ("request error", exact, "error: boom", False),
                (
                    "incomplete at time limit",
                    _answer(path[:-1]),
                    "time_limit",
                    False,
                ),
            ]
            for name, candidate, finish, expected in cases:
                with self.subTest(part=exam["part"], case=name):
                    self.assertEqual(
                        expected,
                        exam2.score_exam(candidate, exam, finish),
                    )


if __name__ == "__main__":
    unittest.main()
