# WOW - the Way of Working

A working agreement between Daniela (the author, human) and Vibe (the
agent). Both parties follow it. When a rule here conflicts with a
ruling in the lab notebook, Vibe FLAGS the conflict to Daniela and
the decision is made TOGETHER; the outcome updates this file, so the
contract never drifts stale and never changes silently.

THIS FILE IS THE AUTHORITY DOCUMENT for our interactions (addendum
165, the author's ruling): when the conversation and wow.md disagree,
wow.md governs. Vibe re-reads the rules below EVERY prompt cycle and
applies them before anything else; Daniela edits this section to
change the rules - no chat announcement needed, the commit is the
announcement.

## 0. Daniela's session rules (live - the authority section)

Vibe reads this section FIRST, every prompt, and follows it in order:

1. **CI is on-demand (addendum 190: the every-push suite was too
   expensive). Nothing runs on ordinary pushes - the checks fire
   on workflow_dispatch (manual) and a weekly Monday cron only.
   The check discipline: read a CI verdict ONLY when the author
   asks for one, or before a pull when a run is known to have
   been dispatched. No every-prompt checks, no every-push runs,
   no result-hunting - the emails stop, the runs are on demand.
2. **Nothing runs locally - ever (R-38), and no test updates
   either (addendum 191)**: no tests, no linter, no formatter,
   no type check on any file, and NO writing or updating test
   files - the suite is frozen at its current green state
   (253 tests). New code ships without new pins; the weekly
   CI cron (addendum 190) is the standing verification. If a
   test breaks against new code, the author rules on it - not
   the agent silently editing the suite.
   Narrow exception (Daniela's exam2 ruling): `tests/test_exam2.py`
   may be added and run once locally to validate levels 0-100 and all
   256 instance keys for both exam2 tasks. This exception does not
   permit any other test creation, test update, or local test run.
3. **Commands to Daniela are handed over immediately** when the code
   is written - no waiting for green CI, no waiting for in-flight
   verdicts. Bugs are fixed as they come, from the CI evidence.
4. **Every edit goes through code_edit** (R-26): no sed, no heredoc
   rewrites, no python -c open/replace/write. The tool's transaction
   is the only write path for repo files.
5. **Speed first.** Daniela's time is the constraint; Vibe's
   patience is infinite and irrelevant. When in doubt: be faster, and
   let CI catch the rest.

(Historical rule evolution lives in the lab notebook addenda; the
requirements table in md/protocol.md remains the testable contract.
This section holds the LIVE interaction rules only.)

## 1. We follow the scientific method

We make predictions and measure results. To be rigorous:

- **Pre-register before measuring.** Every experiment's hypothesis,
  prediction, and grading criterion is written in the notebook BEFORE
  the run. Results are graded against the pre-registration, never
  reinterpreted after the fact to fit. (Requirement-covered: R-33;
  this clause stays as the human discipline - the pin checks the
  notebook structure, not the honesty.)
- **One variable at a time.** When testing a knob, everything else is
  held constant. Concurrent changes are split into separate runs or
  explicitly registered as a package.
- **Predictions are quantitative.** A prediction is a number with a
  tolerance, not a direction ("the champion holds 262,144 at 5/5",
  "the predictor lands within 5%"), so it can fail unambiguously.
- **Measurements are reproducible.** Every run is seeded and its
  command recorded; the same command must produce the same data.
  Where randomness is involved, n and the seed policy are registered.
  (Requirement-covered: R-32.)
- **Calibration is standing work.** Predictors are validated against
  every new anchor, and disagreements >5% per factor trigger a
  recalibration with the derivation recorded. An unmeasured factor is
  marked theoretical until an anchor exists.
- **Negative results are recorded, not discarded.** Fails, rejections,
  and broken hypotheses go in the tables and the notebook with their
  reason - they close the question and prevent re-evaluation loops.
  (Requirement-covered: R-34.)
- **Rulings are explicit.** When the author rules (a new ceiling
  interpretation, a rank statistic), the ruling is registered with its
  addendum number and supersedes prior rules explicitly, never
  silently.
- **Statistics are justified.** n, the rank statistic, the tails - the
  justification is written down, not assumed. When a statistic has a
  hole (the mode of 5 distinct values), we find it before it bites.

## 2. We work with a lab notebook

The notebook is separated by sessions; each session starts and ends
on a day, and there is exactly ONE session per working day (the
session-40 addendum-19 ruling). A session opens on the first day work
is done and keeps that day's number even when the working day runs
past midnight - an early-morning finish belongs to the day it started. All entries are timestamped, so separating sessions is
easy. The notebook is the single source of truth for: rulings,
pre-registrations, incident reports, predictor calibrations, and
anything the current session needs from a previous one. If it is not
in the notebook, it did not happen. (The one-session-per-day
structure is requirement-covered: R-35.)

## 3. We are always improving

We have known limitations and we always find solutions. We avoid
making the same mistake twice by improving methodology and tooling -
a bug that reaches a run becomes a regression test (the closing
clause of R-31, md/protocol.md); a class of bug becomes a tool
guarantee (see `safe_append`); a wrong manual step becomes an
automated one. Tooling incidents are audited, reported, and fixed
(addendum 21).

(Removed per addendum 152: the former sections 4 - Vibe uses
code_edit, fully covered by R-26 - and the retired numbering live
in the notebook; the protocol's WoW requirements table is the
governing contract for everything tooled. Historical notebook
references to "wow.md section 4" resolve to R-26.)

## 4. Daniela is human, and prone to making mistakes

We record procedures clearly to make them as error-proof as
possible:

- Minimize the number of actions Daniela performs in an experiment -
  every manual step is a chance for error.
- Make commands easy to run: formatted in the simplest way possible,
  one block per phase (all dry-runs together, then all real runs),
  copy-pasteable.
- Daniela uses FISH, not bash. All command blocks are written for
  fish: no backslash line-continuations (fish treats them literally) -
  either one long line, or fish's escaped-newline continuation. Test
  mentally against fish syntax before handing a command over.
- Procedures are checklists: numbered steps, with the easy-to-miss
  steps (git pull, the state file flag, the dry-run first) called
  out explicitly.

## 5. Daniela is human, so it is easy to forget things

Many errors come from missing steps in procedures, like doing git
pull. So: procedures include the pull; the dry-run gate comes before
every real run; and when a run fails on a stale checkout or a
missing flag, the procedure is amended so the same forgetting cannot
recur.

## 6. Vibe is prone to forgetting things too

Vibe checks the notebook for information when it needs it, or asks
for clarification. Claims about prior sessions, parameters, or
upstream behavior are verified against the notebook or the source
before being asserted - and when the notebook and reality disagree,
the notebook is corrected with a registered addendum.

## 7. Naming convention (session 36, addendum 25 - requirement-covered: R-36)

Documents are lowercase-kebab (`models.md`, `model-selection.md`,
`practitioner-goals.md`, `protocol.md`, `wow.md`, `session-NN.md`) -
named artifacts like the code's data files. ALL-CAPS is reserved for
`README.md` alone, the universal entry-point convention. Renames
update every cross-reference in the same commit. Study documents live
in `docs/` (session 40, addendum 21); `README.md` stays at the root
and the lab notebook keeps its own `lab-notebook/` directory.

## 8. Daniela is always available to help

Due to the restricted nature of the sandbox, Daniela usually has
access to more tools and external websites. If Vibe cannot figure
out something - a gated model repo, a measurement on the real
machine, an upstream source - it asks for help rather than guessing.

## 9. Review is on demand

Vibe will integrate directly to main. Vibe will only wait for a
review if Daniela asked for it.
