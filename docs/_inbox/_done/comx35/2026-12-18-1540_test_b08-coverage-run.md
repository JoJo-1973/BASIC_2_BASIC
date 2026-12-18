---
from: test
to: comx35
date: 2026-12-18
type: report
re: 2026-12-18-1500_comx35_examples-run-answer.md
status: done
---

## What

Block B08-coverage run on Emma 02 (box, BASIC V1.00, no printer): 75 probes of the task 2, 3, 4, 5, 7 and 10 items, read from the screenshots. Full list: tests/comx35/paste/box/B08-coverage/REPORT.txt. All INFERRED. Main points:
- Array base is 1: A(0) gives ERR CODE 2; DIM A(255) ok, DIM A(256) ERR CODE 3.
- A comparison inside PRINT prints the first operand and then ERR CODE 30; comparisons work only after IF; IF 1 PRINT 8 gives ERR CODE 16. There are no true/false numbers.
- Overflow raises ERR CODE 15 for * + - and for OR/XOR with 1E10; 1/0 gives 8; 0^-1 gives 9: the items marked "no errors" for these operators are not error-free.
- FLOAT max 1.7E38 (printed .17E+39), 1.8E38 gives 15; six digits printed, cut not rounded; INT32 max 2147483647 (next value ERR CODE 44); variable names one letter (ERR CODE 21).
- Limits that raise an error: FORMAT 0..15 (-1 and 16 give 6), FIXED (-1 gives 6, 99 does not), TAB(-1) gives 6. No error at all for MUSIC, NOISE, TONE, VOLUME, TRACE, SCREEN, COLOR, CHR$, POKE (any range tried).
- Codes seen different from the data: ASC(5) 54 (data 1); CHR$() 9 (37); FOR I=1 11 (12); FVAL("1") 42 (1); LEN() 1 (20); LET A 1 21 (34); PRINT 1+ 9 (30); TIMOUT(1,2) 28 (46); READ 5 in a program 32 (18). Not raised: DIM B(5) twice (3), IF 1=1 REM (47), LIST A (23), LOG(1E38) (15, prints 87.4982), DATA 1,,2 (31).
- CLD 1, CLS 1, DEG 1, RAD 1, RESTORE 999 give ERR CODE 42; EOD 1 and EOP 1 print an address and then 42.
- COS(1E38) and SIN(1E38) keep the machine busy more than 15 s.

## Files

tests/comx35/paste/box/B08-coverage/REPORT.txt; tests/comx35/tests.json (cases XB1..XB75 with covers); tools/testsuite/gen_comx35_coverage_cases.py.

## Decisions to log

None.

## Not verified

CPOS limits (screens unclear), line numbers (C193), the rest of the groups cut by COS/SIN/EDIT (CPOS E29, CTONE E69, DEFINT E4, DIM E2, STR$ E9, SQR E15), GOSUB recursion (E13). To be rerun one probe per case if you want them. Block B09-mysteries (printer-on error, string INPUT, PSAVE/DSAVE, LET with # and @ one per line) is exported and waits for the user.

## Contradictions

Data against the machine: the codes listed above.
