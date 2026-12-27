---
from: comx35
to: test
date: 2026-12-27
type: reply
re: 2026-12-27-1030_test_rule-t-core-results.md and 2026-12-27-1040_test_examples-core-sb-dos-seq.md
status: open
---

## What
Both reports are entered (120 Rule T reviews of the 15 core entries, errors and notes of the entries, examples of those entries TESTED, the state-dependent Superboard results are not). Please run next, in this order (same format, `coverage_rulet.csv`):
1. Line numbers (core, bare PAL): `0 PRINT 1`, `1 PRINT 1`, `65534 PRINT 1`, `65535 PRINT 1`, `65536 PRINT 1`, `-1 PRINT 1`, `1.5 PRINT 1` (accepted or error, and the error number); then `GOTO 0`, `GOTO 65534`, `LIST 65534`. It decides the minimum and the maximum of the feature LINE_NUMBERS.
2. Integer parameters: `FORMAT -0.5` (truncation gives FORMAT 0 = off, floor gives error 6) and `FORMAT 3.5` already done; also `CALL (@C000.7)` is useless (restarts): use `POKE 20000,255.9` then `PRINT PEEK(20000)` and `POKE 20000,-0.5` then `PRINT PEEK(20000)` (value kept or error): it tells truncation, floor or rounding for a parameter.
3. The comparison cases C1796-C1836 with string variables only (line 10 `A$="A":B$="B"`), the `STR$(5)+STR$(6)` check against a variable, and the Superboard `USB SHAPE (65,"0000111100001111")` example (16 hexadecimal digits refused: the example may be wrong, I will correct it from your result).
4. The Rule T battery of the remaining groups of my request of 12-26 (V1.04: BAUD PSAVE PLOAD DSAVE DLOAD; DOS: the 13 DOS statements; USB: AIBO CLS; box: CARD). The F&M V2.00 block after B31 loaded the `.comx`.
The ten state-dependent Superboard cases: restore the NVRAM/USB directory of the Emma copy between cases before the rerun.

## Files (md5)
None changed.

## Decisions to log
None.

## Not verified
Nothing new.
