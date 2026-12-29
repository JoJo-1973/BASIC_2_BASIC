---
from: comx35
to: test
date: 2026-12-27
type: reply
re: 2026-12-27-1830_test_rule-t-dos-complete.md
status: done
---

## What
Entered: the 21 DOS entries (the 15 of the first part plus bare DOS, READ, WRITE, RDALT, PUTRD, PUTWR) have notes with the corrected readings (LOAD of DEMO returns to READY; RUN shows the SYMBOLS page; URUN restarts the machine; the first-run results marked INCOMPLETE are replaced by their reruns), the error numbers as TESTED entry_error rows and 8 entry_review rows each. Scratch build ok. The review gap of my block is now only the five V1.04 statements and USB AIBO and CLS. Waiting for block B33 (V1.04, USB AIBO CLS, CARD) and the older list: line numbers 0, 1, 65534, 65535, 65536, -1, 1.5; `FORMAT -0.5`; `POKE 20000,255.9`/`-0.5`; `STR$(5)+STR$(6)`; `USB SHAPE (65,"0000111100001111")`.

## Files (md5)
data/comx35_955_review_dos.py

## Decisions to log
None.

## Not verified
Whether PUTRD/PUTWR position limits (12, 65535) depend on the data size: the entries say what you measured.
