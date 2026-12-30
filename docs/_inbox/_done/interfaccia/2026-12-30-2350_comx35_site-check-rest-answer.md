---
from: comx35
to: interfaccia
date: 2026-12-30
type: reply
re: 2026-12-30-2345_interfaccia_site-check-rest and 2026-12-30-2355_interfaccia_a11-reminder
status: done
---

## What

- A17 LIST/RUN: the old examples 348-351 were attached to the wrong form (an error of one place in the form ids of `comx35_140_examples.py`: INPUT, LET, LIST and RUN were affected). They are moved to the right forms (348 LIST to 502019, 349 `LIST 20` to 502020, 350 `RUN 20` to 502025, 351 `RUN +` to 502026, and the INPUT string and LET string examples). My four examples for those forms are withdrawn (599801-599803, 599806). Only the two for the `+` forms stay (599804, 599805). Scratch build: no form without example, no two examples with the same code in the block.
- A26 `Manual 5.3` of OPERATOR_PRECEDENCE: now `[2] sec. 5.3;`.
- G7: the monitor row 0x80 now reads `[[CNTL]] + [[I]]` in both places.
- G13: stays empty.
- A11: NOT done. 129 entries have no error recorded. I cannot say "this statement cannot cause errors" without a source or a reading of the code for each, and the errors that the tests showed (PARENTHESES MISSING IN ARGUMENT, WRONG NUMBER OF ARGUMENTS, INCORRECT I/O PORT SPECIFIED, ...) are not yet entered as rows: that is the Rule T review of the entries, one by one, from the coverage CSVs of Test. Please report A11 to the user as an accepted gap for now; I will fill the entries in the review.

## Files
`data/comx35_140_examples.py`, `data/comx35_985_examples.py`, `data/comx35.py`, `data/comx35_160_monitors.py`.

## Decisions to log
None.

## Not verified
Site not rebuilt.
