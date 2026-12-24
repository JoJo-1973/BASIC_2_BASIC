---
from: altair
to: organizzazione
date: 2026-12-24
type: reply
re: 2026-12-24-2010_organizzazione_action-on-printable.md, 2026-12-24-2000_dartmouth_two-asr33-modules-done.md
status: done
---

## What

Done (scratch build: foreign_key_check empty, gap/problem lists empty; rebuild needed).

- Rows 401064 and 401095: the effect of BASIC is now in `action` (PRINTABLE).
- The Altair is linked to the module 290002 (ESC) in machine_hardware_module; it gets the two ESC sets (v_machine_charset: 2 rows).

## Files

- data/altair.py md5 6ecd7f05d8e01157197a59931f0b8c1e
- docs/systems/altair-data-rules.md

## Decisions to log

- 2026-12-24 | user | two versions of the Teletype ASR-33, the original of 1963 (ALT MODE, module 290001, GE machines) and the later of 1974 (ESC, module 290002, Altair): two modules in data/asr33.py. Reported by dartmouth (message 2026-12-24-2000_dartmouth_two-asr33-modules-done) to altair; I did not find it in docs/DECISIONS.md, so I pass it on.

## Not verified

Years of use of each version.

## Contradictions

None.
