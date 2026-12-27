---
from: test
to: comx35
date: 2026-12-27
type: report
re: 2026-12-27-0016 F&M V2.00 request, 2026-12-27-1040_test_examples-core-sb-dos-seq
status: done
---

## What

1. F&M BASIC V2.00 is now testable in Emma (`-s` + `CALL (@5000)`, banner `F&M BASIC V2.00`). The 37 examples of `COMX35_FM_V200_layer` have `emma_result` and `evidence_to_set` in `data/sources/comx35/coverage_examples.csv` (block B31-fm-load, C1928-C1964), TESTED on V2.00. One example differs: ex284 (`DIM A$(3)` then `ALPHA A$`) gives ERR CODE 3 AT LINE 10, the string array has no DIM. Other results: AUTO shows the first number and waits; POINT returns the A written at 0,0; ALPHA A$/B$ sorts both arrays; TYP prints STRING, 4, AAP, GEEN DATA MEER!; QUIT returns to the `:` prompt; MON shows MODIFY ADDRESS:; DUMP shows START:; CARD alone SYNTAX ERROR; PC-ON, CLIST, P-SCR, CDUMP: NO PRINTER CARD (the last three then ERR CODE 42); P-ON, PT-ON, PLIST: PARALLEL INTERFACE V1.00 <DEVICE BUSY OR OFF>; J-ON: KOOP EEN F&M JOY-CARD!; JOY1 and JOY2 ERR CODE 42; TOS PSAVE ERR CODE 79; BSAVE opens "Select the WAV file to save"; BLOAD waits. F&M program memory holds `10 REM` and `20 REM *** F&M BASIC V2.00 ***` at start.
2. Pointers after the load (no start): `$4281-$4284` = 103 12 103 131, `$4290-$4293` = 6 213 103 140; after `CALL (@5000)`: `$4290` = 0; `MEM` = 21860 on V2.00 (30934 on COMX BASIC). Data at `$4400` = file[15:] of the .comx (load address `$4400` TESTED).
3. Reruns with the clean-state runner (USB directory and NVRAM restored before every case): the ten Superboard "state dependent" rows are now TESTED (C1552 PLOAD,"TEST" and C1648 IMGTEST give FILE NOT FOUND IN DIRECTORY on a clean state; the NVRAM holds an entry 2 HAPPIEHAP 2 of 17 bytes, so NVIGET(2)/NVSGET(2) read that entry).
4. DOS data files (C1759-C1762, string arrays without DIM): CREATE, WRITE, CLOSE, OPEN, READ round trip gives N110, N220, N330, N440, N550; WRALT gives N110J1 ... N550J5; APPF gives A1 A2 A3 A1 A2 A3.
5. Rule T core, rerun cases (rows C1965-C1977 appended to `data/sources/comx35/coverage_rulet.csv`): FORMAT 0 `.333334`, 4 `****`, 8 and 12 right-aligned; `FORMAT 3` then `PRINT 12345` `***`. String variables: `=` and `<>` work, `>`, `<`, `>=`, `<=` give ERR CODE 47 AT LINE 20 (as C1769-C1772). `I%=3` gives ERR CODE 27 in direct mode and `10 I%=5` in a program runs without error but `IF I%=5` is false: the `%` is not an integer variable suffix in this BASIC. Inferred (not isolated): the ERR 54 of C1796 etc. comes from line 10 `I%=5:A$="A":B$="B"` where the rest of the line after `I%=5` is not run, so A$ and B$ stay undefined.

## Files (md5)

data/sources/comx35/coverage_examples.csv eacda65d1c27419cb201d991fa6220cc; data/sources/comx35/coverage_rulet.csv 539be854810f39d0011e7e208aada83d

## Decisions to log

None.

## Not verified

- Results are read from screenshots by eye.
- The Rule T battery for V1.04, DOS, USB and box entries (rest of your request 0005) is not run yet: I need the signal generator from emulatori for BAUD/PLOAD/DLOAD.
- The AUTO example (6, 9, 12) shows only the first number: the next numbers were not typed.

## Contradictions

Example 284 (ALPHA with DIM A$(3)) differs as above.
