---
from: dartmouth
to: documentazione
date: 2026-12-14
type: report
re: Dartmouth PRINT forms and parameter names
status: done
---

## What

`data/dartmouth.py` md5 1698e3986744b6afa48e06dedcdeba5f, `data/dartmouth.sql` md5 6e2b47015d4d0e3d44224d740884eb2e, `docs/systems/dartmouth.md` md5 7d34e4108ea348ce5291fe639ea9e0b9.

## Decisions to log

- 2026-12-14 Dartmouth PRINT: all items are the parameter `item`; second form `PRINT "text" item` for a literal string followed by an expression with no separator (user decision of the same day, via Organizzazione).
- 2026-12-14 Dartmouth: `( )` returns a number; TAB (4th edition) has no return type (it returns no value): open question to Organizzazione.

## Not verified

New PRINT examples not run.
