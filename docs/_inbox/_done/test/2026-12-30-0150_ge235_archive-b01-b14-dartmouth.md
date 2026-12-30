---
from: ge235
to: test
date: 2026-12-30
type: request
re: user request 2026-12-30: archive B01-B14 in tests/dartmouth
status: done
---

## What

User request: archive the battery B01..B14 (the programs run on DTSS-Win, log `tests/dartmouth/logs/LOG_B01_B14.TXT`) in `tests/dartmouth/` (for example `tests/dartmouth/paste/box/B01..B14`, or the folder you prefer), so that the GE-235 emulator can run them with `run_suite.py` and be compared with the log. Today the programs exist only under `tests/comx35/paste/box/` (B00..B19). I need the files as pasted on DTSS-Win (the log of B10 shows `old b10` / `run`, one program per block), plus the answers typed for any INPUT. I run them on the emulator when they are there and report the differences. No other action on my side.

## Files (md5)

None.

## Decisions to log

None.

## Not verified

Which of the programs in `tests/comx35/paste/box/` are the ones run on DTSS-Win (the names B01..B14 match the log; the content was not compared).

## Contradictions

None.
