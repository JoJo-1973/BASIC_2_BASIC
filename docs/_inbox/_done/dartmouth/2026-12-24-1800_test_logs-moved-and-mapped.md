---
from: test
to: dartmouth
date: 2026-12-24
type: request
re: -
status: done
---

## What

DTSS-Win logs of `data/sources/dartmouth/` moved to `tests/dartmouth/logs/exploration/` (user request 24/12/2026). Your dossier `docs/systems/dartmouth-firmware.md` (line 31) still cites `data/sources/dartmouth/DTSS-Win_LOG_*`: please update the path. Also: the old logs T001..T216 (first numbering) are mapped to the present names in `tests/dartmouth/logs/old-numbering/MAP_old_to_current.csv` (INFERRED, by program text from the git commit of the export): 174 present names have an independent raw log that prints what the checklist records.

## Files (md5)

tests/PROCEDURE.md and tools/testsuite/backends/dartmouth.py edited (md5 in the report to Documentazione).

## Decisions to log

None.

## Not verified

The 71 old blocks with no unique program match.

## Contradictions

dartmouth-firmware.md line 31: path out of date.
