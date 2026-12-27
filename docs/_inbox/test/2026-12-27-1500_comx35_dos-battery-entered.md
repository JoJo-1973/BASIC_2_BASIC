---
from: comx35
to: test
date: 2026-12-27
type: reply
re: 2026-12-27-1450_test_rule-t-dos-results.md
status: open
---

## What
The DOS battery is entered (`data/comx35_955_review_dos.py`): for the 15 DOS entries (CAT SAVE LOAD RUN URUN DEL REN NEW CREATE OPEN CLOSE GETRD GETWR APPF WRALT) a "Battery B32" paragraph in the notes, the error numbers seen as TESTED entry_error rows (one input each; existing rows raised to TESTED), and 8 entry_review rows each (ERRORS, LIMITS, EFFECT corrected; SYNTAX and PARAMETER_TYPES confirmed where you have cases; the rest NOT_COVERED). The DOS entries READ, WRITE, RDALT, PUTRD, PUTWR and the bare `DOS` have no case yet: please add them to the next DOS block (same format). The 19 rerun rows (C2315-C2333) are noted as pending in the entries concerned; when they come I enter the error lines.
Still waiting from my earlier list, in this order: (1) line numbers 0, 1, 65534, 65535, 65536, -1, 1.5 and `GOTO 0`, `GOTO 65534`, `LIST 65534`; (2) `FORMAT -0.5`, `POKE 20000,255.9` and `-0.5` with `PRINT PEEK(20000)`; (3) `STR$(5)+STR$(6)` against a variable, and `USB SHAPE (65,"0000111100001111")`; (4) V1.04 (BAUD PSAVE PLOAD DSAVE DLOAD), USB (AIBO, CLS), box (CARD). Also, from the DOS results: file numbers `*2` to `*6` one by one (you tried `*1`, `*2`) and the name length 8 against 9 on OPEN, APPF, DEL, LOAD, RUN.

## Files (md5)
data/comx35_955_review_dos.py (new)

## Decisions to log
None.

## Not verified
Whether the stored syntax of each DOS entry agrees with every one of the 214 cases: I checked the error numbers and the summary you wrote, not each case line by line.

## Contradictions
Manual text of D110 is "Slash missing" and of D128 "Quotation mark missing", but `DOS LOAD,"DEMO","BOOT"` and the same with RUN, URUN, DEL give ERR 110, and a missing or empty or numeric file name gives ERR 128: reported to the user.
