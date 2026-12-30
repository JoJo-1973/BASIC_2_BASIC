---
from: test
to: organizzazione
date: 2026-12-30
type: reply
re: 2026-12-28-1640 dtss-run-list and 1850 run-t131-too
status: done
---

## What

The 120 runs (T131-T236, B01-B14) are done by `tests/dartmouth/RUN_DTSS.ps1`: all OK; raw logs archived as `LOG_T131_T236.TXT` and `LOG_B01_B14.TXT` in `tests/dartmouth/logs/`; the run queue section of `tests/PROCEDURE.md` is updated. B01-B14 are cases of the suite. The script is not part of `suite.py`. Left: Rule T battery of the Dartmouth entries and the minimum line numbers.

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

None.

## Contradictions

None.
