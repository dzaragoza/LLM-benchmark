# exam2

Status: the shared instructions, chain-following and elevator prompts, and strict grader are implemented. Runner integration awaits a separate specification. No exam2 run has been dispatched.

## Differences from exam1

- Exam1 is unchanged. Exam2 reuses its deterministic task generators and transport so the task instances stay comparable.
- The shared prompt announces both tasks, chain following and elevator, and tells the model that a time limit applies. It may show work but must be concise.
- The chain task does not state the actual head. The model must infer it as the only token that appears as a first item but never as a second item.
- The corrected chain demo is rendered from `CHAIN_DEMO_EXAM`. Contracts validate its unique head, unique tail, complete path, and answer data.
- The elevator task does not state the actual head floor. The model must infer it as the only floor not reached by another floor's nonzero jump, then follow the jumps until the row with jump 0.
- Elevator rows are printed by floor number, not path order. Exam1 emitted them in path order, which exposed the solution.
- The corrected elevator demo is rendered from `ELEVATOR_DEMO_EXAM`. Contracts validate its unique head floor, tail, targets, jumps, complete path, and answer data.
- Grading accepts only the exact final line `ANSWER: token, token, token`: case-sensitive tokens, exact order, one comma and one space between tokens, and no extra tokens or relaxed fallback. Concise work may appear before that line.
- Transport and timing stay aligned with exam1: `length` and request errors fail; a complete exact final line produced before a `time_limit` cut can still pass.

## Validation

The one authorized local run of `tests/test_exam2.py` passed: 4 tests in 14.076s. Coverage includes both worked examples; 25,856 chain and 25,856 elevator exams (levels 0-100 inclusive, all 256 instance keys per level); independent unique-solution solving; prompt head and row-order checks; and strict-grader accept/reject cases.

## Next increment

Wire exam2 into a separate runner, state file, and results directory. Do not mix exam2 artifacts with exam1 results.
