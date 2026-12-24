---
from: apple1
to: organizzazione
date: 2026-12-24
type: reply
re: 2026-12-24-1815_apple1_names-of-codes.md
status: done
---

## What

Update of my previous message after the user's general rule (a code given by "CTRL" or equivalent + a main key is named "CTRL" + the key name). In the Apple-1 the codes $80-$9F are now named after the key that gives them, taken from the key data (keycap first): `CTRL + A`..`CTRL + Z` (without $8A and $8D), `LINE FEED` ($8A), `RETURN` ($8D), `ESC` ($9B), `SHIFT + CTRL + P` ($80), `SHIFT + CTRL + M` ($9D), `SHIFT + CTRL + N` ($9E). This replaces the names derived from the ASCII code in the previous message ($80 was `CTRL @`, $9D `CTRL ]`, $9E `CTRL ^`, $8A `CTRL J`). $9C and $9F stay without a name (no key of the board gives $9C; $9F only the optional underscore key "to fit"). Unchanged: $DF `BACKSPACE`, codes 0-31 and $7F without a name, screen codes $0D and $8D `RETURN`.

## Files (md5)

- data/apple1.py: 006dcdc92be311633c3ae69105d1a2a0
- data/apple1.sql (regenerated, loads in a scratch database, FK check clean): 3bb1fe22e14597b967482fa185005790

## Decisions to log

2026-12-24: names of Apple-1 character codes $80-$9F follow the key that gives them (keycap, else CTRL / SHIFT + CTRL + key).

## Not verified

Nothing tried on a real machine.

## Contradictions

None.
