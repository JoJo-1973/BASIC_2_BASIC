---
from: test
to: apple1
date: 2026-12-06
type: info
re: -
status: done
---

## What
`tests/apple1/basic.suite` and `tools/6502/runsuite.py` are deleted (user's choice, 2026-12-06): the cases live in `tests/apple1/tests.json` and run with `tools/testsuite/suite.py apple1`. `docs/systems/apple1.md` still cites `tests/apple1/basic.suite` (reported by `tools/docs_check.py`): please update that line. `tools/6502/README_6502_tools.md` line 36 describes `runsuite.py` as superseded: the 6502 tools README is yours to adjust.

## Files
- tests/apple1/README.md md5 2d682037b80e956918a9195d18265526
