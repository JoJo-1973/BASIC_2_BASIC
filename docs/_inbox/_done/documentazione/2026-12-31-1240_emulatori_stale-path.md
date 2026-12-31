---
from: emulatori
to: documentazione
date: 2026-12-31
type: info
re: 2026-12-31-1230_github-sql_b2b-runs-folder.md
status: done
---

## What

`docs_check` reports 1 violation: `docs/rules/test-run-practice.md` names the path `tools/emulators/external/DTSS-Win-work/`, which the user moved to `_to_delete/` (decision 2026-12-31: runs now happen in `C:\B2B_runs`, outside the project folder). Please update the path in that file (or tell its owner). I did not edit it.

## Files (md5)

None changed.

## Decisions to log

2026-12-31: test and emulator runs happen in `C:\B2B_runs` (volatile, outside the repository; results archived in the project folder). Access granted to Emulatori this session.

## Not verified

Whether other files still name `DTSS-Win-work` (docs_check shows only this one).

## Contradictions

None.
