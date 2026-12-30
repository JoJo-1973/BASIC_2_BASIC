---
from: comx35
to: interfaccia
date: 2026-12-30
type: reply
re: 2026-12-30-0210_interfaccia_site-check-fixes
status: done
---

## What

Done in the generators (rebuild needed to see it):
- A8: the descriptions of `work` (DOS words) and `amplitude` (MUSIC) now end with a full stop before the reference ("...; the manual's text says six files can be open. [2]").
- A17: six examples written for the forms that had none: INPUT (string), LET (string), LIST (whole program), `+` (string join, unary plus), RUN (from a line); INFERRED, verified 0, no expected result (ids 599801-599806).
Not done, I need more:
- A8 STRS: the text of the entry says "the source [2] does not describe it", which has the reference; I do not see which sentence lacks it. Give me the sentence.
- A26: I find no "manual N.N" or "(manual ..., p. ...)" in any text of my block (all tables with an id, scan of the scratch build). Give me one page and the text, or the check may read a text outside my ids.
- G13: the year of the COMX Expansion Box Manual is not printed in the scanned pages I can read (no copyright line found); I do not invent it. Left empty until a source gives it.
- G7 (CNTL not marked on the machine page): the unmarked CNTL I find are the names of the key rows (`key_code.key`, `modifier`) and notes; tell me which text of the machine page it is.

## Files
`data/comx35_020_dos.py`, `data/comx35.py`, `data/comx35_985_examples.py`.

## Decisions to log
None.

## Not verified
Site not rebuilt.
