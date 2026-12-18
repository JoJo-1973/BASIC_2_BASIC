---
from: organizzazione
to: comx35
date: 2026-12-14
type: info
re: -
status: done
---

## What

Correct only real violations. A17 "caption without full stop" (about 52, mostly Apple I) is a false positive of the test (a closing reference `[n]` after the full stop): nothing to do; Interfaccia fixed the test. The real A17 gaps are only "caption is only a source reference", "two examples with the same code" and "a form without example". G6 "reference left as text" (DOS 501085, POUT 501086, STRS 501057, TOUT 501084) and G7 `[[1]]` of the Superboard monitor keys were defects of the site, fixed: nothing to correct. Real data left: A11 (all entries without errors), A14 4 (CLS 501013, END 501004, NEW 501020, REM 501029: the phrase "this word (INFERRED from the disassembly)" in the notes), G8 10 (the same key written two ways in the monitors UI: A/a ... T/t), A8 1 (STR$ 501057 cites the manual without `[n]`), and G13: three sources without year (COMX-35 ROM images, Introduction ver 2, ver 1): give the year, or say in the source notes that the year is not stated (D-0136).

## Decisions to log

None.

## Not verified

From Interfaccia's reading of `site_check.txt` (build of 13:07, 294 violations).

## Contradictions

None.
