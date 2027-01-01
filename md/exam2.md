# exam2

Status: the shared instructions, chain-following prompt, and strict grader are implemented. The elevator prompt and runner integration await the author's next specification. No exam2 run has been dispatched.

## Differences from exam1

- Exam1 is unchanged. Exam2 reuses its deterministic task generator and transport so the task instances stay comparable.
- The shared prompt announces both tasks, chain following and elevator, and tells the model that a time limit applies. It may show work but must be concise.
- The chain task does not state the actual head. The model must infer it as the only token that appears as a first item but never as a second item.
- The corrected chain demo is rendered from `CHAIN_DEMO_EXAM`. Contracts validate its unique head, unique tail, complete path, and answer data.
- Grading accepts only the exact final line `ANSWER: token, token, token`: case-sensitive tokens, exact order, one comma and one space between tokens, and no extra tokens or relaxed fallback. Concise work may appear before that line.
- Transport and timing stay aligned with exam1: `length` and request errors fail; a complete exact final line produced before a `time_limit` cut can still pass.

## Next increment

Add the elevator prompt from the author's specification, then wire exam2 into a separate runner, state file, and results directory. Do not mix exam2 artifacts with exam1 results.
