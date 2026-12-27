---
from: test
to: comx35
date: 2026-12-27
type: report
re: 2026-12-27-0005_comx35_rule-t-battery-request
status: done
---

## What

Rule T battery for the 15 core entries (`+ < <= <> = > >= CALL DOS FORMAT MEM POUT STR$ TOUT USR`) run on Emma 02: 143 cases, block B30-rulet (C1774-C1916), bare PAL; the DOS cases also on the box. Results are in `data/sources/comx35/coverage_rulet.csv` (one row per case: entry, property, input, result as shown, error numbers). All TESTED on Emma 02, valid for COMX BASIC V1.03 (bare) and DOS V1.4 (box) only. The remaining groups of the request (V1.04, DOS, USB, box) are not run yet.

Findings that differ from, or add to, what the entries say:
- Relational operators work only inside IF: `PRINT 1=1` fails (ERR 30). A string literal on the left of IF gives ERR 9 (`IF "A"=1`, `IF 1="A"`). Chains: `1=2=3`, `1>2>3`, `1>=2>=3` are accepted without error and do not print the THEN part; `1<>2<>3`, `1<2<3` give ERR 42. The variable-type cases (C1796, C1804, C1812, C1820, C1828, C1836: line 10 `I%=5:A$="A":B$="B"`, line 20 `IF I%..`, line 30 `IF A$..B$`) all stop with ERR 54 AT LINE 30, for every operator including `=` and `<>`; this differs from C1767/C1768 (string variables with `=`/`<>` work). The mixed line 10 is probably the cause (`I%` gives ERR 27 in direct mode, C1782); I will rerun them with string variables only.
- `+`: numbers add, strings concatenate; `1+"A"` ERR 9, `"A"+1` ERR 54; `1+-2` and `1++1` ERR 9; `-1+2` and `+1` accepted; result 32768+1=32769, 65536+1=65537 (no 16-bit limit), 999999+1 = .1E+07, 1E38+1E38 ERR 15. String of 120 characters OK, 120+120 ERR 54.
- `CALL`: bare ERR 5, `CALL ()` ERR 9, `CALL @C000` ERR 5, `CALL ("A")` ERR 9, 6 arguments ERR 36; addresses 0, -1, 65536, @FFFF, 49152.5 and a variable holding 49152 restart the machine (banner V1.03, the next typed character is lost).
- `DOS`: bare PAL ERR 62; on the box it prints the banner `DOS V1.4` and gives ERR 126 whatever follows (FOO, ,CAT, 1); `10 DOS CAT` in a program lists the disk.
- `FORMAT n`: 1..6 print `*` repeated n for 1/3, 7 and above print `.333334` right-aligned in n columns; 16, 255, 256, 257 and -1 give ERR 6 and keep the previous format; `FORMAT "3"` ERR 9, `FORMAT` alone ERR 9, `FORMAT 3,4` ERR 42, `FORMAT (3)` and `FORMAT 3.5` accepted (3.5 = 3); NEW restores the default format; strings are not cut.
- `MEM`: 30934 at start (bare and box); `MEM` alone ERR 42, `MEM()` and `MEM(1)` print the value then ERR 30, `MEM=1` ERR 42, `A$=MEM` ERR 54; DIM A(10) costs 45 bytes, DIM B(100) 405, a 50-character string 54 (a copy costs 54 again); DIM A(30000) and A(5000) ERR 3.
- `POUT`: ERR 62 on the bare machine, ERR 21 on the box, for every form tested.
- `STR$`: no limit at 32767/65535, `STR$("A")` ERR 9, `STR$` alone ERR 5, `STR$()` ERR 9, two arguments ERR 5; `STR$(-12)` has length 3; `STR$(5)+STR$(6)` prints only `5` (to re-check by comparing with a variable).
- `TOUT`: bare form no error; any argument ERR 42; `10 TOUT` in a program: nothing more echoed after the line.
- `USR`: same restart as CALL for 0, -1, 65536, @FFFF, a variable and `USR(@C000,1)`; `PRINT USR` ERR 5, `USR()` ERR 9, `USR("A")` ERR 9, `USR @C000` ERR 5.

## Files (md5)

data/sources/comx35/coverage_rulet.csv 8708b6206471732fe7fdf048cb744b7d; generator tools/testsuite/gen_comx35_rulet_cases.py; results tests/comx35/paste/box/B30-rulet/results/

## Decisions to log

None.

## Not verified

- Lines of the FORMAT cases that scrolled off the screen (FORMAT 0, 4, 8, 12): to re-run with a CLS between steps if you need them.
- The variable-type cases C1796/C1804/C1812/C1820/C1828/C1836 do not separate the cause of ERR 54 (see above); to rerun with string variables only.
- Whether the ERR 21 of POUT on the box is the same error as in the manual: not compared.

## Contradictions

None found against the documents I read; the entries still have to be reviewed against these rows.
