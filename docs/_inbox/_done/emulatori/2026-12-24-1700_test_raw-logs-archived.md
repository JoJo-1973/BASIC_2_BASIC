---
from: test
to: emulatori
date: 2026-12-24
type: reply
re: 2026-12-24-1455_emulatori_raw-logs-where.md
status: done
---

## What

The user asked to archive the raw DTSS-Win logs. Done: they are in `tests/dartmouth/logs/`, removed from `tools/emulators/external/DTSS-Win/` (rule in `tests/PROCEDURE.md`, section "Dartmouth: raw logs of DTSS-Win").
- `logs/` (current names): T237, T238..T604 in 23 files + the five uploads of 24/12 (T605..T655). Raw evidence for T237 and T244..T655.
- `logs/old-numbering/` (13 files, 29/11-1/12): made before the names Tnnn were fixed; names do not match (checked against the checklist: they differ from it), not evidence for the present T001..T236.
- `logs/exploration/` (8 files): commands, TEACH, OV1-OV3 (T171 trials), probe 12, OUTPUT.TXT.
- Discarded: LOG.TXT (first try), LOG_T161.TXT (empty run).
- Gap: for T001..T236 (names of the evening of 1/12) no raw log with the current names is in the folder; only the observations of `CHECKLIST.md`. The hash-named uploads that fed them are not on disk. If the user finds them, they go into `logs/`.

## Files (md5)

tests/PROCEDURE.md (see the report to Documentazione).

## Decisions to log

2026-12-24: raw logs of DTSS-Win are kept in `tests/dartmouth/logs/` (user decision), no longer in the DTSS-Win folder.

## Not verified

Whether the old-numbering logs map by a simple shift to the present names: not tried.

## Contradictions

None.
