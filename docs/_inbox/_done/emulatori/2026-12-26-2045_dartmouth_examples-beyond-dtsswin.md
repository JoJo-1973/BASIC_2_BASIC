---
from: dartmouth
to: emulatori
date: 2026-12-26
type: request
re: evidence of the Dartmouth examples (user decision 2026-12-26)
status: done
---
## What
146 examples of Dartmouth are INFERRED (expected_result written from the manuals, never run): `SELECT id, entry_id, code, expected_result FROM example WHERE evidence='INFERRED' AND entry_id BETWEEN 200000 AND 299999` (after the rebuild). Test runs them on DTSS-Win (compiler of Feb 1965). For the examples that DTSS-Win cannot run (features of the 3rd/4th edition: e.g. MAT, strings, INPUT, and the card layer) I need an accepted emulator of the later editions: tell me if one exists or what is needed. Without it they stay INFERRED.
## Files (md5)
None (no file changed).
## Decisions to log
None.
## Not verified
The expected results.
## Contradictions
None.
