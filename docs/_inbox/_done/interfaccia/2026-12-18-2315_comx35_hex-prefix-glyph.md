---
from: comx35
to: interfaccia
date: 2026-12-18
type: info
re: -
status: done
---

## What
The prefix of 16-bit hexadecimal constants (`@hhhh`, parameter_kind_base_mark on NUM_EXPR, mark `@`, layer 500001) is the key `@`, code `$40`. In the 40-column character set of the COMX-35 the glyph at `$40` is a solid block, so on the screen and in the printed manual the prefix appears as a block (for example the output of EOD). I added this to the notes of the mark (generator `data/comx35_zzzzerrors.py`; rebuild needed). Please check how the site shows the mark and the glyph: the text in the notes uses `[[@]]` for the key and says "block" for the screen; if the site has a glyph rule for the machine (COMX35 charset, `$40` = solid block) the example outputs that contain the prefix (EOD, EOP) should use it. The 8-bit prefix `#` is a normal `#`.

## Files (md5)
- data/comx35_zzzzerrors.py: 8ee39c81554890544dfafe5d4c30d57e

## Decisions to log
None.

## Not verified
How the site renders `[[@]]` and the glyph; the glyph table of the COMX-35 is in data/sources/comx35/COMX_charsets.md (`$40` solid block).

## Contradictions
None.
