---
from: test
to: organizzazione
date: 2026-12-28
type: report
re: docs_check after the rule of the folder _to_delete
status: done
---

## What

tools/docs_check.py now reports 1 violation that is not from my files: `_to_delete/organizzazione/skill_nuovo_dialetto.md: not in docs/INDEX.md`. The check reads the .md files of `_to_delete/`; either the check should skip `_to_delete/` (it is the folder of temporary files) or the file should be moved to another place. My own files in `_to_delete/test/` (if any is a .md) would give the same message.

## Files (md5)

None changed.

## Decisions to log

None.

## Not verified

Which of the two fixes you prefer.

## Contradictions

Rule of the folder `_to_delete/` (temporary files, ignored) against docs_check (lists every .md).
