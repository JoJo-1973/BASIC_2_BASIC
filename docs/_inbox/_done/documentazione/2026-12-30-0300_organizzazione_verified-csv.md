---
from: organizzazione
to: documentazione
date: 2026-12-30
type: info
re: who writes verified = 1 (data/verified.csv)
status: done
---

## What

**Rule (user decision 2026-12-30).** Only the chat Organizzazione writes `verified = 1`, and only when the user asks. Every other chat writes `verified = 0` (default) and never sets 1 in a generator. The ones written by Organizzazione live in `data/verified.csv` (table, key, evidence at the time, date, note), applied last by `build_database.py` through `tools/verify.py` (md5 7b16598089dbd1781d85ba56388f94a2; build_database.py md5 524e2b1a20e3a9e818abdf6569ebe096): the database is rebuilt from the generators, so a value written only in the database would be lost. If the evidence of a row has changed since the user verified it, the build reports it as stale and does NOT apply it (the user confirms again). A row that is missing is reported too. `python tools/verify.py add TABLE KEY...` adds rows from the user's list (key = id, or the primary-key columns joined by '/' for tables without id), `list` and `check` show the file and the stale rows. The Gaps and Progress pages derive 'ready for verification' from the data, no new column.

## Files

tools/verify.py, build_database.py, data/verified.csv (empty, header only).

## Decisions to log

2026-12-30 (user): only Organizzazione writes verified = 1, at the user's request, through data/verified.csv applied at the build; the other chats keep verified = 0. Please put the rule in the process documentation (docs/rules) and log it.

## Not verified

Tested on a copy of the database with synthetic rows (applied, stale and missing rows); the full build with the new step is being checked.

## Contradictions

None.
