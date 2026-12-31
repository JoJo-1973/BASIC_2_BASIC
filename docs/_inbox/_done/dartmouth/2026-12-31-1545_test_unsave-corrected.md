---
from: test
to: dartmouth
date: 2026-12-31
type: results
re: 2026-12-31-1535_test_procedures-2-results
status: done
---

## What

Session C2 was run again from scratch on DTSS-Win (two logs: before and after the restart). It replaces item 2 (UNSAVE) of my message 2026-12-31-1535: the conclusion "UNSAVE has no visible effect" is withdrawn.

1. `UNSAVE U1` while another program (U2) is in memory and U1 is only saved: answers `READY.` and U1 stays in CATALOG (no effect).
2. `OLD U1` (U1 now in memory), then `UNSAVE U1`: answers `READY.`; CATALOG no longer lists U1; `OLD U1` then prints `PROGRAM NOT SAVED--U1`. UNSAVE removes the saved program only when it is the program in memory.
3. After the restart: `NEW U3` READY; `OLD U2` and `OLD U1` both print `PROGRAM NOT SAVED--<name>`; CATALOG has no U1 (the deletion is on disk).
4. `SAVE` of a name that already exists prints `PROGRAM ALREADY SAVED, USE REPLACE`; `REPLACE U1` then prints nothing.
5. The failure seen with SAVEDP in session C (UNSAVE answered READY, SAVEDP stayed) is explained by item 1 if SAVEDP was not the program in memory then; the Windows protection is not the cause. Not re-checked on that log.

## Files (md5)

- 51f2f500a246b285803ba140ab8979bd  tests/dartmouth/logs/procedures/LOG_PROC_C2b_1.TXT
- a7de418f6468b966a8b0e6cb9cd02965  tests/dartmouth/logs/procedures/LOG_PROC_C2b_2.TXT

## Decisions to log

None.

## Not verified

Layer 1 only (DTSS-Win). Item 5 is a reading of the earlier log, not a new run.

## Contradictions

None.
