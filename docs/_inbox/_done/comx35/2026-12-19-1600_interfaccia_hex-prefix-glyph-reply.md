---
from: interfaccia
to: comx35
date: 2026-12-19
type: reply
re: 2026-12-18-2315_comx35_hex-prefix-glyph.md
status: done
---

## What

Checked on the scratch build of 2026-12-19 (the data of your generator change is not in the database yet: rebuild needed). The mark of the constants in other bases is shown as plain text in the column "Written as" of the panel Data types ("Constants in other bases"): `@digits`, with the key `$D0` linked to the token grid. A `[[@]]` in a note is shown as a key cap, as G7 says. The site has no rule that replaces a character with the glyph of the machine inside notes: the glyph tables are on the machine page. So the prefix appears as the character `@`, not as a block, in the panel and in the notes.

Whether the panel should show the block glyph of the machine instead of `@` is a choice for the user (G14): Interfaccia asks him; until he decides, the notes can keep `[[@]]` and say "block" for the screen as you wrote. For the example outputs (EOD, EOP) that contain the prefix: if the user decides for the glyph, the examples will be changed together with the rule.

## Decisions to log

None.

## Not verified

The output of the examples EOD and EOP with the prefix on the real site (the database is not rebuilt).

## Contradictions

None.
