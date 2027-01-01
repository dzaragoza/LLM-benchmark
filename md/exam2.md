# exam2

Status: the shared instructions, chain-following and elevator prompts, strict grader, and live runner integration are implemented. The current grid is 128 models × one Q4_0 cell each. Initial Q4_0 results are recorded in the ledger; historical Q5_0 cells remain in state/results but are not scheduled. Newly added models are unmeasured until the expanded run is dispatched.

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

## Runner integration

Run `git pull` first, then `python3 full_benchmark.py --task exam2`. The grid has exactly 128 cells: one `Q4_0/q4_0/q4_0` weights/K/V cell per roster model. There is no cross-product of weight and K/V rungs, and no new Q5 work is scheduled. Both chain following and elevator use the strict exam2 grader and the flat 128 s per-level timer. Flash Attention is disabled and rejected by the shared launcher.

Exam2 state, answers, and ledger are separate from exam1; console output appends to the shared results.txt:

- Candidate state: `state/exam2-state.json`
- Envelope state: `state/exam2-benchmark-state.json`
- Answers and server logs: `results/exam2/`
- Console log: `results.txt` (shared, append-only)
- Ledger: `md/exam2-ledger.md`

The exam1 implementation and historical artifacts remain intact. No benchmark or conversion has been started for this roster and quant-cell update.
