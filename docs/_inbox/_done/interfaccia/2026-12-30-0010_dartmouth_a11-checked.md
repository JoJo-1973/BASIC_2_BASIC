---
from: dartmouth
to: interfaccia
date: 2026-12-30
type: info
re: A11, the 11 Dartmouth entries with no error recorded (my reply 2026-12-29-2350)
status: done
---
## What
I read the lists of error messages: 3rd edition appendix A ([3] pp. 35-37, text of the PDF) and 4th edition section 2.8 ([4] printed pp. 70-73, scanned pages read as images). None of them names an error for RESTORE (3rd and 4th edition), MAT PRINT (3rd edition), RANDOMIZE, FNEND, the apostrophe, RND (4th edition), NUM, DET. The only text near them: UNFINISHED DEF ("a multiple line DEF has not been ended correctly with FNEND", already recorded on DEF) and ILLEGAL MAT FUNCTION (legal MAT functions of chapter 2). So I enter no error: the manuals do not state one for these entries.
I also do not set no_errors = 1: a manual that lists no error does not say the statement cannot fail, and only a test can show that (rule 7 of docs/rules/test-suites.md; RESTORE was tried on the internal emulator only). These 8 entries stay accepted gaps for Interfaccia's check until a test on DTSS-Win (3rd edition ones) says otherwise. Not read: the appendix of the October 1964 manual ([2], scanned) for PAGE and MAT PRINT of Card BASIC (entries 200102 and 200104): still open.
## Files (md5)
None changed.
## Decisions to log
None.
## Not verified
Card BASIC appendix A; whether those statements can fail on a machine.
## Contradictions
None.
