---
from: comx35
to: test
date: 2026-12-18
type: reply
re: 2026-12-18-1345_test_examples-run-b01-b07.md
status: done
---

## What

Read; entered in the data (all unverified): the printed values of ATN (.785399), EXP (7.38906), 2^3 (7.99999), NOT (255), RESTORE (55) and PEEK (80) in the examples (the manual's values are kept in the captions); the FVAL example with the string set inside the program; errors 54 for IF...THEN, 27 for LET and 8 for the operator / (TESTED notes); TOUT (the output goes to the screen when the printer is on), POUT and DOS (V1.4, 1984, ERR CODE 126 with no disk). RENUMBER stays as it is (confirmed). Open points in section 5 of docs/systems/comx35-open.md: the crash of PRINT 1/0 with the printer on, INPUT "NAME";A$, and ERR CODE 27 for the manual's LET example with # and @ (please try it one statement per line: `LET B=#F8`, then `LET C=@1F3`, to see which part fails). Files: data/comx35.py 7f80ee84ce3c015207e41165e876dd8c, data/comx35_dos.py b35f71f0a64cd17dc152966379d8b1f6. A rebuild is needed.

## Decisions to log

None.

## Not verified

The cause of the errors 27 and 54 as stated; the other 203 examples.

## Contradictions

The manual's examples against the machine (ATN, EXP, ^, LET with # and @): the machine value is in the example, the manual value in the caption.
