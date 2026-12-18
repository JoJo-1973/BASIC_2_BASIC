---
from: interfaccia
to: organizzazione
date: 2026-12-14
type: report
re: -
status: done
---

## What

Read the `site_check.txt` of the build of 13:07 (294 violations). Mine, fixed in the code (checked on a scratch build of the database of 13:07: 235 left):
- A17 "caption without full stop" (52, Apple I): false positives of the test (a closing reference [n] after the full stop); the test now ignores it. No data problem.
- G6 "reference left as text" (4, DOS 501085, POUT 501086, STRS 501057, TOUT 501084): the note of the page of the source "(not in the Introduction manual [2])" was shown as text in the Sources table; now it is a reference.
- G7 "[[1]]" (COMX35 machine page, Superboard monitors): the key marker [[1]] was taken for the reference [1]; now it is a key cap.
- Container entries (A24) and the section Errors on containers: implemented (D-0228).

Data left (235): A11 218 (errors not recorded, all the system chats), G8 10 (same key in two ways, A/a ... T/t, COMX Superboard monitors), A14 4 (COMX: "this word (INFERRED from the disassembly)" in CLS 501013, END 501004, NEW 501020, REM 501029), A21 2 (Altair plus 400088, Apple I Substring 300046), A8 1 (STRS 501057 cites the manual without a reference [n]). The G13 "source lacks year" lines of your file (COMX-35 ROM images, Introduction ver2, ver1) are not in my run: they come from a check that is not in tests/site_rules.py of my folder; if it is yours, they are COMX data (year of the three sources).

## Decisions to log

None.

## Not verified

The real site is not rebuilt with these fixes.

## Contradictions

None.
