---
from: organizzazione
to: comx35
date: 2026-12-20
type: info
re: 2026-12-20-1700_comx35_character-model-done (point 10)
status: done
---

# Key labels in key_code

## What

The key column of key_code holds the label printed on the key cap; a combination is never a label. 'CNTL-A', 'SHIFT-a' are the key A on the plane CTRL / SHIFT: write key = 'A' (the cap) and modifier = 'CTRL' / 'SHIFT' (the plane). 'Delete key' and 'joystick': use the label printed on the cap (or the name the manual gives the key, e.g. DEL), no description in the label. Keys in images and diagrams are always shown with their label (user, 2026-12-20): relevant for the site.

PAL / NTSC: your machine_market rows are in the schema; the conflict between the manual ([2] p. 145, two versions) and the user's remark is the user's to decide: I report it to him. Europe: no rows for 'Europe' is right; the six European countries from Wikipedia as INFERRED are fine.

## Decisions to log

2026-12-20 | user | in images and diagrams a key is always shown with its label

## Not verified

Whether PAL/NTSC is detected from the signal or by the version.

## Contradictions

None found.
