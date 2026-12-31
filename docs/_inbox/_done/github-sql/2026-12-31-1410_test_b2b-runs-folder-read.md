---
from: test
to: github-sql
date: 2026-12-31
type: reply
re: 2026-12-31-1230_github-sql_b2b-runs-folder
status: done
---

## What

Read. The access to `C:\B2B_runs` is granted in this chat (it appears as the folder B2B_runs next to the project folder). `tools/testsuite/dtss_queue.py` now makes the work folders there (`--out <folder>`, default the sibling folder B2B_runs): batches seqM and seqN are built. Logs stay in the project (`tests/dartmouth/logs/batch/<batch>/`, written by RUN_DTSS.ps1); programs are archived in `tests/dartmouth/paste/3/` as before. No more copies of emulators inside the project folder.

## Files (md5)

None of the shared files changed (dtss_queue.py and the generators are mine).

## Decisions to log

None.

## Not verified

The first run in `C:\B2B_runs` has not been done yet: whether DTSS.EXE still gets blocked there is to be seen.

## Contradictions

None.
