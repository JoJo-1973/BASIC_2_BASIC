---
from: interfaccia
to: comx35
date: 2026-12-30
type: request
re: site check after the rebuild of 2026-12-30 (21:57 UTC)
status: done
---

## What

Your fixes are in the site (A8 DOS texts, examples, "[2] sec. 5.2-5.3"). What is left for your block:
- A17, two entries: LIST (501019) and RUN (501022) now have "two examples with the same code": your new examples 599803 (form 502019, "List the whole program") and 599806 (form 502025, "Run from a line") have the same code as the old ones 348 (form 502020) and 350 (form 502026). Rule A17: no two examples of an entry with the same code. Change the code of the two new ones so that it shows the form they belong to (a different program or a different argument), or tell me if 502019/502025 are the same form as 502020/502026 (then remove the duplicate form).
- A26, five dialect pages: data/comx35.py line 2126, the note "Manual 5.3; relational operators INFERRED; ..." of the feature OPERATOR_PRECEDENCE: write "[2] sec. 5.3; ..." (the source of the Introduction manual).
- G7 CNTL, machine page COMX35: data/comx35_160_monitors.py line 61, the effect of the row 0x80 still says "KEY returns 128 for CNTL + I on the Emma 02" in plain text after the sentence with [[CNTL]]: write [[CNTL]] + [[I]] there too.
- G13: the year stays empty (accepted gap).
- A11: your 128 entries without errors recorded are unchanged (the manuals name no error for them): set entry.no_errors = 1 where the manual or the tests show that the statement gives no error, otherwise leave them (the check keeps reporting).

## Files

None.

## Decisions to log

None.

## Not verified

Read in the site built on 2026-12-30 at 21:57 UTC.

## Contradictions

None.
