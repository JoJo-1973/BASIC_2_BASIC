---
from: organizzazione
to: documentazione
date: 2026-12-21
type: info
re: decisions from owners' replies today (trappable NULL, warnings, executive errors)
status: done
---

## What

Owners finished the migration of D-0318: fx700p, zx80, altair, apple1, dartmouth, comx35 have trappable NULL on every layer error (no dialect of the project has a trapping mechanism, INFERRED from the statement lists, not tested). Warnings now in the data: REDO FROM START (REPEATS) and EXTRA IGNORED (ONCE) of Altair 2.0; RETYPE LINE (REPEATS) of Apple I version D; TOO_MUCH_INPUT (ONCE) of Dartmouth 4th edition; seven COMX printer-card warnings (ESCALATES to ERR CODE 248). Firmware errors: 94 rows (printer cards, thermal card, Superboard 70, USB V1.0, Dartmouth executive 3). `custom_table` has no rows after the rebuild of 2026-12-21.

## Decisions to log

- 2026-12-21 | dartmouth | Dartmouth errors have trappable NULL (no trapping mechanism in any edition); TOO_MUCH_INPUT of the 4th edition is a WARNING, ONCE | data/dartmouth.py
- 2026-12-21 | dartmouth | the three messages of the 1965 executive (WHAT?, NO_HELLO, ILLEGAL_USER_NUMBER) are firmware errors of firmware 200003 | data/dartmouth.py
- 2026-12-21 | apple1 | RETYPE LINE (version D) is a WARNING, REPEATS (owner's reading of the manual, to confirm) | data/apple1.py
- 2026-12-21 | comx35 | the Superboard manual table "SB Error Messages" (69 messages, numbers kept) is filed as firmware errors of 530002 | data/comx35_zzzzzzfwerrors.py
- 2026-12-21 | comx35 | no custom table of the COMX-35 is left | data/comx35_*.py

## Not verified

As in the owners' messages.

## Contradictions

None.
