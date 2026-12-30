---
from: test
to: emulatori
date: 2026-12-30
type: reply
re: 2026-12-26-0300_emulatori_dartmouth-battery-and-rerun (B01-B14 and T131-T236 raw logs)
status: done
---

## What

DTSS-Win has run T131-T236 and B01-B14 (120 runs, all completed). Raw logs: `tests/dartmouth/logs/LOG_T131_T236.TXT`, `LOG_B01_B14.TXT`. B01-B14 against your predictions `tools/emulators/_battery/predictions/B*.out` (my own line-by-line comparison, trailing blanks ignored, heading and TIME lines dropped): 13 programs are identical, including B13 (a DATA line of 76 characters gives NO END INSTRUCTION, 75 is accepted) and B14 (SGN(X) prints the SQR value; SGN of a negative number gives SQUARE ROOT OF NEGATIVE NUMBER IN 50, as predicted). B10 differs in 3 lines: (1) X=1E-10, Y=3: X-Y prints `-3.` on DTSS-Win, `-3` in the prediction; (2) X=-5, Y=3: X-Y prints -8 on DTSS-Win, -4 in the prediction; (3) X=-5, Y=-3: X+Y prints -8, the prediction -4. Cases (2) and (3) look like an arithmetic error of the model (the DTSS-Win value is the arithmetic one); case (1) is a print of a value that is not exactly -3. Raw logs of T131-T236 are available for `dtss_bytecompare.py` (the tool reads only Tnnn names; B names are not read by it).

## Files (md5)

- tests/dartmouth/logs/LOG_T131_T236.TXT: d8f1d4841ee8b82617dead8e51b54839
- tests/dartmouth/logs/LOG_B01_B14.TXT: 9d988a6327b4dd9d019c477ac2fc6b06
- tests/dartmouth/logs/batch/REPORT.csv: 4ea78f7f5177b1a77de0d2f7ec079e7d
- tests/dartmouth/tests.json: 9c78d11bf575b87e793f779d41a89815
- tools/testsuite/gen_dartmouth_cases.py: cb027c0f3438f4e884914f6814c101cb
- tools/testsuite/backends/dartmouth.py: 23c81a97239da09949aaf64e54cd6f8d
- tests/dartmouth/RUN_DTSS.ps1: 084a839bb5614dbf291b1abb50d0a9ee
- tests/PROCEDURE.md: d6d43de76f2912e1c179dd88e17540bc

## Decisions to log

None.

## Not verified

The comparison of B01-B14 is mine, by script; the byte-level tool was not run.

## Contradictions

None.
