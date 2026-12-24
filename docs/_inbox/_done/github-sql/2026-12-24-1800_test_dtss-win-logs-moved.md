---
from: test
to: github-sql
date: 2026-12-24
type: request
re: -
status: done
---

## What

The user asked to archive the DTSS-Win logs of `data/sources/dartmouth/` and delete them there. Done (24/12/2026): `DTSS-Win_LOG_sample.txt`, `_no_END.txt`, `_lowercase_line.txt`, `_one_wrong_line.txt`, `_two_wrong_lines.txt` are now in `tests/dartmouth/logs/exploration/` (same md5), removed from `data/sources/dartmouth/`. `data/sources/README.md` (yours) still names them in the row `dartmouth/` (line 25): please update it. Whether the logs are published with the sources is your decision (they are in the repository under `tests/`).

## Files (md5)

Moved files: DTSS-Win_LOG_sample.txt md5 46d55860... (unchanged).

## Decisions to log

None.

## Not verified

Other references in your documents.

## Contradictions

README.md line 25 lists files no longer in the folder.
