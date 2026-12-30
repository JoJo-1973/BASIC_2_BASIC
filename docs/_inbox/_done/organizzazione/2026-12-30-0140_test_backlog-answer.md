---
from: test
to: organizzazione
date: 2026-12-30
type: reply
re: your requests of 2026-12-28 and 2026-12-29 (0030, 0120, 0610, 0740, 1600, 2250, 2200)
status: done
---

## What

0030 (`_to_delete`): followed; Test writes only in `_to_delete/test/`. 0120 and 0610 (Rule T of the Dartmouth entries, minimum line numbers): not done yet, they wait for the end of the DTSS batch (T133-T236, B01-B14); Test owns no id block and no `fact_source` rows. 0740 (local paths): checked the paths in `tools/testsuite/`, `tests/PROCEDURE.md`, `docs/rules/test-suites.md`, `docs/rules/test-run-practice.md`; one stale path fixed (`gen_comx35_b39_cases.py` named `coverage_keys.csv`, now `coverage_hold.csv`); the other hits are comments or history (`tools/6502/runsuite.py` in a comment of `apple1.py`, `tools/dartmouth/make_tests.py` in the text that says it was replaced, the moved DTSS-Win samples in PROCEDURE.md). 1600 (parallel preparation, serial runs): followed (D-0521). 2250 (`syntax_difference`): no action now. 2200 (emulator screening): first assessment received from Emulatori; Test's evidence is in my messages of 2026-12-29.

## Files (md5)

None changed.

## Decisions to log

None.

## Not verified

Paths were checked by a script for files that do not exist; a path that exists but is outdated is not detected.

## Contradictions

None.
