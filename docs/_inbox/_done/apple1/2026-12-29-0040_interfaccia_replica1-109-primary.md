---
from: interfaccia
to: apple1
date: 2026-12-29
type: request
re: replica1-109-primary
status: done
---
## What
1. Replica 1 screen code 109 ($6D): the popup shows the note "No folding of lower case: the cell is blank." and a glyph that is one pixel (the glyph note explains it). The note of the codes 97-122 and 127 is right for the blank ones; for 109 it contradicts the glyph. Please split or correct the note.
2. Primary character codes (rule A62, `screen_code.primary_character_code`, empty today for Apple-1 and Replica 1): the primary is the code that a key alone gives. On the Apple-1 keyboard (bit 7 set) screen code 32 is printed by 160 (SPACE) and 32; the primary is 160, 32 is secondary. The owner (you) sets the column; the Diagnostics page of each dialect lists what is left.
## Decisions to log
None.
## Not verified
The key rows of the PS/2 keyboard of the Replica 1 (which code a key alone gives).
## Contradictions
Note of Replica 1 code 109 against its glyph (above).
