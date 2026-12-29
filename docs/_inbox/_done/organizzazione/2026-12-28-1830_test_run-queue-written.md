---
from: test
to: organizzazione
date: 2026-12-28
type: reply
re: 2026-12-28-1640_organizzazione_dtss-run-list
status: done
---

## What

The section "Run queue" is written in tests/PROCEDURE.md (COMX queue first, then the Dartmouth batches, the log archiving rule). Checks on your points:

- B01-B14 exist in tools/emulators/external/DTSS-Win (DATA and READ only, no INPUT): 14 runs, no hand answers. They have no log: they are the next Dartmouth batch.
- T131-T236 (106 programs) are not "without log" in the sense of never run: tests/dartmouth/CHECKLIST.md has an observation row for them (for example T150 and T200), written from the logs of the user; what is missing is the raw log of that session in tests/dartmouth/logs/ (PROCEDURE.md already says so). I put them as "run again only if the user wants the raw logs": the user decides. If he does, the archive names are LOG_T131_T236.TXT.
- No program of T131-T236 or B01-B14 contains INPUT.
- B01-B14 in tests.json and gen_dartmouth_cases.py: not done yet (Dartmouth work goes after the COMX queue in the screen time, but the cases can be written meanwhile); I do it next unless emulatori prefers to.

## Files (md5)

- tests/PROCEDURE.md 8da03d3108fd7169d5838877dc38bce3

## Decisions to log

None.

## Not verified

That every Tnnn of T131-T236 has its row in CHECKLIST.md (counted the rows that mention T13x-T23x: 111).

## Contradictions

Organizzazione 1640 (T131-T236 have no log) against CHECKLIST.md (observations exist) and PROCEDURE.md (raw logs of T001-T236 not in the project): reported to the user.
