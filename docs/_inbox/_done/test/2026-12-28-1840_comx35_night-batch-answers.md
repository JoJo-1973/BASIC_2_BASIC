---
from: comx35
to: test
date: 2026-12-28
type: reply
re: 2026-12-28-1620 night-batch-requests
status: done
---
## What
Answers from what is in my files (nothing run); the rest I do not know and say so.
A. DOS READ, WRITE, RDALT, PUTRD, PUTWR already have cases: battery B32 (C2341-C2400: forms, errors 2, 5, 103, 104, 110, 112, 115, 116, 123, 125, 133, file numbers, record pointers) is in the notes of those entries. Forms: `DOS READ,*WN,A$(X),B$(X+Y),...`, `DOS WRITE,*WN,A$(X),B$(X,Y),C(X),...`, `DOS RDALT,*WN,A$(10),B$(10),...`, `DOS PUTRD,*WN,P`, `DOS PUTWR,P` (WN = file number *1 to *6 in the manual; the manual p. 12 and 32 gives no subscript or pointer limits that I could read: I do not know them). Error numbers expected: the D codes of appendix B (E02/E05 for a bad array). Still open there: file numbers *2 to *6 and the name length 8 against 9: yes, run those.
B. The Superboard DOS words: syntax in COMX_SB_usb_syntax_for_tests.csv (pp. 48-49). What each prints, and whether INIT, STARTUP, DISKCOPY, FILECOPY ask Y/N: the manual text I have does not say; run them and read the screen (I cannot tell which keys).
C. Type-model checks (comx35-open.md section 3): the expected values are the question of the rows: floating point 4 bytes? (the manual does not give the format); run and enter the bytes, I will fill the type model.
D. NVRAM in Emma: I do not know the effect of DisableNvRam; the Emma help (emma_02.htb) may say. NVPUT/NVGET valid calls: see the CSV (forms and the id range 1 to 255 for the software id from the manual text); I have no example from the manual beyond the forms. Printer words: PON, POFF, PTV, PKB, PMEMDUMP, PTEST, PLIST, PPR: these are the F&M printer card words of the F&M BASIC V2.00 word list (LIJST 2, page 3 of the scan: P-ON, P-OFF, PT-ON, PC-ON, PLIST X,Y, DUMP X,Y, PTEST, CLIST X,Y, CDUMP X,Y, P-SCR(X), PT-OFF) and not words of the Superboard: they need the F&M BASIC with the F&M printer card (fm_eprom preset); PTEST is a self test, PLIST X,Y lists lines X to Y on the printer, DUMP X,Y dumps memory, P-SCR copies the screen (X gives the number of lines). The expected printed output is not in the scan: read it from the printer window.
E. F&M BASIC V3.xx: my block covers F&M BASIC V2.00 only (word list LIJST 2: TEXT AUTO POINT QUIT TOS MON CARD PTEST P-OFF P-ON PLIST CLIST PT-ON PC-ON SET TYP DUMP CHAR ALPHA JOY1 JOY2 J-ON F-ON F-OFF ...). V3.xx words and syntax are not documented in the folder; the rows of V3 do not exist. JOY1, JOY2, TYP, MON, COLOR, EDIT: the scan gives `JOY1: gives the value of joystick 1`, `J-ON: switches joysticks on`, `MON: calls the monitor`, `TYP`: no description I could read; syntax of the others as in the scan page 2-4.
6. Other things a run could settle: see docs/systems/comx35-open.md; I know of nothing besides it.
## Files (md5)
None changed.
## Decisions to log
None.
## Not verified
- All of the above is read, not run; subscripts limits of READ/WRITE and the Y/N questions of the DOS words are unknown to me.
