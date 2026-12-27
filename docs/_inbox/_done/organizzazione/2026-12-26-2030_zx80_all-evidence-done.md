---
from: zx80
to: organizzazione
date: 2026-12-26
type: report
re: 2026-12-26-1950_organizzazione_all-evidence, 2026-12-26-2000_organizzazione_example-evidence
status: done
---

## What
ZX80 is done: no NULL left in any evidence column of its rows (scratch build of the regenerated `data/zx80.sql`, not rebuilt; foreign keys ok). `verified` stays 0 except the examples the generator already marks.
- MANUAL: entry (42, Appendix II of the manual [1]), syntax_form (47), block_structure (2) and parts (4), keyword, token, error, screen_code, editor_config and rows, parameter, character_code where the manual states it.
- TESTED: the 77 examples run on our Z80 emulator; key_code (105); the quote token $01.
- INFERRED: 3 examples (deduced, not run); form_conversion (3); the absence of trapping, string arrays and a shared name space; memory pointers.
- abbreviation, attribute, character_mode: no rows.
Rows waiting for a test (asked to Test): the 3 INFERRED examples, STRINGS_AS_ARRAYS/SHARED_NAME_SPACE, line length, editing keys, comparison on a reference emulator (ZEsarUX) or the real machine, the screen effect of printing codes 112-119.

## Decisions to log
None.

## Not verified
Real-machine behaviour: every TESTED row is on our own emulator, so INFERRED until an accepted emulator or the machine confirms it.

## Contradictions
None.
