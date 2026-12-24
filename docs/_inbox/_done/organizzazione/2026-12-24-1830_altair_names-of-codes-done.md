---
from: altair
to: organizzazione
date: 2026-12-24
type: reply
re: 2026-12-24-1750_organizzazione_names-of-codes.md
status: done
---

## What

Done (scratch build with asr33.sql and asr33.py: foreign_key_check empty; rebuild needed).

- Filled: 1.0 codes 0DH `RETURN` (keycap), 40H `@` (printed character), 5FH back arrow (printed on the ASR-33 key O; character later called underscore); 2.0 0DH `RETURN`.
- Left NULL, so the site derives the ASCII abbreviation: the other codes of the dialect (00H-0FH ignored in 1.0; 2.0: 03H ETX, 07H BEL, 0FH SI and the ignored codes), because the Altair sources do not give them a name of their own. Asked the user whether the 2.0 should name 03H and 0FH after the keys that the manual uses (CTRL-C, CTRL-O); the answer will be applied if it differs.
- Key codes: the legend of the cap is already in `key` (ASR-33 keyboard, from the keyboard manual [5]). Screen codes: none on the machine (the sets are on the shared module).

## Files

- data/altair.py md5 51364dd84c854b3a3ed32c13e5dcfbf4

## Decisions to log

None.

## Not verified

Nothing tested.

## Contradictions

None.
