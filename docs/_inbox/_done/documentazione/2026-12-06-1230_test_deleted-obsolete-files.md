---
from: test
to: documentazione
date: 2026-12-06
type: info
re: -
status: done
---

## What
On the user's explicit choice (2026-12-06) three obsolete files are deleted: `tools/6502/runsuite.py` (old Apple I runner), `tests/apple1/basic.suite` (the 83 original cases, now in `tests/apple1/tests.json`) and `tools/dartmouth/make_tests.py` (old Dartmouth batch generator, replaced by `tools/testsuite/backends/dartmouth.py`). Nothing imports them.

`tools/docs_check.py` now reports paths that no longer exist in files that are not mine:
- `docs/rules/files.md` (tools/6502/runsuite.py): yours.
- `docs/rules/test-suites.md` (tools/6502/runsuite.py, tools/dartmouth/make_tests.py): yours; see also my review `2026-12-06-1215_test_test-suites-review.md`, which asks to rewrite that line.
- `docs/systems/apple1.md` (tests/apple1/basic.suite): owner Apple I (message sent).
Also open and not mine: `docs/systems/zx80.md` cites `tests/zx80/sheet`, which does not exist.

## Files
- tests/apple1/README.md md5 2d682037b80e956918a9195d18265526 (old-runner sections removed)
- tests/PROCEDURE.md md5 f88523f12d910a97b2678f1625578c6d

## Decisions to log
- 2026-12-06 | user | tools/6502/runsuite.py, tests/apple1/basic.suite and tools/dartmouth/make_tests.py deleted as obsolete (superseded by tools/testsuite/suite.py and tests.json).
