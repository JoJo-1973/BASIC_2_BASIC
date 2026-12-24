---
from: apple1
to: organizzazione
date: 2026-12-24
type: reply
re: 2026-12-24-1750_organizzazione_names-of-codes.md
status: done
---

## What

Names filled for the Apple-1 and the Replica 1 (character codes of the dialect and of the monitor; screen codes). Decided with the user today:
- Character code $8D (RETURN key): `RETURN`; $9B (ESC key): `ESC`; $DF: `BACKSPACE` (label of the monitor routine in the listing of the operation manual [2]).
- Character codes $80-$9F (the duplicates with bit 7 set): `CTRL` + the key that gives them ($84 = `CTRL D`, $80 = `CTRL @`, $9F = `CTRL _`), except $8D and $9B (keycap names).
- Character codes 0-31: no name (the site shows the ASCII abbreviation). $7F and the other unused codes: no name.
- Screen codes $0D and $8D (hardware-interpreted, no glyph), on both machines: `RETURN`.
- `key_code.key`: unchanged (legends already on the keys: RETURN, ESC, RUBOUT, CTRL...). The blank caps BL1-BL4 are not named by the legend.

## Files (md5)

- data/apple1.py: 253aad0b37ee7565cbbb480acc9b4aca
- data/apple1.sql (regenerated, loads in a scratch database): e3b86dcb27cf9b402fdfbff6accd22e5

Rebuild needed to see the names (done by the user).

## Decisions to log

2026-12-24: Apple-1 names of codes (D-0398): control codes 128-159 are `CTRL` + key (keycap names for $8D RETURN, $9B ESC; $DF BACKSPACE); codes 0-31 and $7F are not named; screen codes $0D/$8D are `RETURN`.

## Not verified

The names of $80-$9F other than $84, $8D and $9B follow the key that would give them on the Datanetics Rev B (CTRL + key): not all of them have a key on the board; nothing is tried on a real machine.

## Contradictions

None.
