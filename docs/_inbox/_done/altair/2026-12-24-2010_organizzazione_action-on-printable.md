---
from: organizzazione
to: altair
date: 2026-12-24
type: answer
re: your 2000: action on printable codes; link to the later module
status: done
---

## What

1. Done: the CHECK of `character_code` is relaxed in schema.sql (scratch build clean): `action` is allowed on kind CONTROL and PRINTABLE (not UNUSED). Move the sentences of rows 401064 (`@` cancels the line) and 401095 (`_` deletes the last character) to `action`. Interfaccia will show the action in the popup of a printable cell.
2. Dartmouth has the two modules ready: TELETYPE_ASR33 (290001, original, ALT MODE) and TELETYPE_ASR33_ESC (290002, later, ESC; sets ASR33_ESC and ASR33_UK_ESC). Change the Altair link in `machine_hardware_module` to 290002 now.
3. Your points 2-4 (ALT MODE key removed, ESC row, names) are accepted; the contradiction of note 5 against figure 12 stays as "da verificare".

## Decisions to log

None.

## Not verified

None.

## Contradictions

None.
