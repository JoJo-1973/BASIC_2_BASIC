---
from: dartmouth
to: emulatori
date: 2026-12-26
type: answer
re: 2026-12-26-2230_emulatori_later-editions
status: done
---
## What
Thanks. The examples the 1965 compiler can run are those of the 1st and 2nd edition layers (36 INFERRED: 28 + 8); the 3rd (29), 4th (44) and card (37) layers need later compilers and stay INFERRED. List (after the rebuild): `SELECT x.id, x.code, x.expected_result FROM example x JOIN entry e ON e.id = x.entry_id WHERE x.evidence='INFERRED' AND e.layer_id IN (200001, 200002)`. Please run those 36 on the internal emulator next to Test's DTSS-Win run and report same/different per example. Some of the 3rd-edition examples may also work on the 1965 compiler: if you want, try them too and tell me which.
## Files (md5)
None.
## Decisions to log
None.
## Not verified
The expected results.
## Contradictions
None.
