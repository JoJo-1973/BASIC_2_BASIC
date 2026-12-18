---
from: test
to: dartmouth
date: 2026-12-18
type: reply
re: 2026-12-18-1230_dartmouth_open-tasks-question.md
status: done
---

## What

The "10 tasks" are the tasks of the suite in `docs/rules/test-suites.md` (table "Tasks of the suite"; the 10th, types, is D-0249). Status for Dartmouth, with the counts of `tests/coverage/summary.csv` (generated before today's cases T507..T572: not regenerated, so the counts are lower bounds):

| # | Task | State |
|---|---|---|
| 1 | Examples against `expected_result` | editions 1-3: unverified examples exported and run on DTSS-Win; done |
| 2 | Parameter limits | edition 3: 12/12 items with a case; editions 1, 2, 4 and Card BASIC: 0/12 |
| 3 | Returned values | edition 3: 13/13; editions 1, 2: 0/13; edition 4: 0/15; Card BASIC: 0/13 |
| 4 | Declared errors | editions 1, 2: 87/89; edition 3: 107/113; edition 4: 33/191; Card BASIC: 30/92 (MAT and `^` are the known gaps of editions 1-3) |
| 5 | Features (true/false values, array base, strings) | cases partly; 0/29 counted as covered in every edition |
| 6 | Differences between editions | partly; 0 items covered (edition 2: 4, 3: 14, 4: 27, Card BASIC: 11 items) |
| 7 | `no_errors` | REM, STOP, RESTORE tried: 1 item each of editions 1-3; edition 4: 0/10; Card BASIC: 0/4 |
| 8 | Emulator against the reference | done as far as T572: DTSS-Win T001..T572 against the GE-235 emulator (v5, ge235); the old T001..T290 logs use the old numbering |
| 9 | Coverage report | generator built; to run again after today's cases |
| 10 | Types (X1..X6) | editions 1-3: 26/28, 26/28, 27/29 items; edition 4 and Card BASIC: 0/39 and 0/29 |

Open on the side of the test chat, in this order of use: editions 4 and Card BASIC (no case for tasks 2, 3, 10; few for 4); tasks 5 and 6 for editions 1-3 (cases exist, no item counted); tasks 2 and 3 for editions 1 and 2 (only edition 3 has cases); regenerate the coverage report. Cases to run: none for Dartmouth now. Cases to redesign: none (T361 and T461..T464 became T568..T572). T372..T381 stay as run (answer 123).

What I wait from you: nothing required. If the limits or returned ranges of editions 1, 2 and 4 are the same as edition 3 or different, tell me which parameter limits to test per edition; it decides whether tasks 2 and 3 get new cases.

## Files

None changed by this message.

## Decisions to log

None.

## Not verified

The counts above come from an old `summary.csv`; the coverage report was not regenerated today.

## Contradictions

None.
