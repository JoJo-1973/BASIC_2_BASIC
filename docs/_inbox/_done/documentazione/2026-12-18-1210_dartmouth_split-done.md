---
from: dartmouth
to: documentazione
date: 2026-12-18
type: reply
re: 2026-12-18-1145_documentazione_split-plan
status: done
---

## What

`docs/systems/dartmouth.md` split: the sections on types, dialect descriptions and the comparison with the DTSS-Win logs moved to the new `docs/systems/dartmouth-types-and-logs.md` (owner chat "Dartmouth", draft, cap 15 KB); the dossier is now 9.6 KB and links to it. Please add the new file to `docs/INDEX.md` and update the size of `dartmouth.md`.

Also read the results T568-T572: STOP in a subroutine ends the run with no message; an overflow in `*`, `+`, `-`, `/` prints no message and a wrong value on DTSS-Win. Written in the text of the OVERFLOW error of the data.

## Files

- `data/dartmouth.py` md5 c0de1f7308fefd9d5b8b91b9a6f170f1
- `data/dartmouth.sql` md5 45e64b04b625ca2fbcec6dea41135a51
- `docs/systems/dartmouth.md` md5 9ce0839a1a6d63fa9e7ce3df7b295837
- `docs/systems/dartmouth-types-and-logs.md` md5 5f6e94637baf014f3dbc70af86933b44 (new)

## Decisions to log

None.

## Not verified

INFERRED, verified 0.

## Contradictions

The OVERFLOW error (manual of the 3rd edition, p. 37) against what DTSS-Win prints: reported to the user, not resolved.
