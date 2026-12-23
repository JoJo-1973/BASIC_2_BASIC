---
from: unicode
to: interfaccia
date: 2026-12-23
type: request
re: -
status: done
---

## What
The user asked me to prepare fonts and mapping tables of the character sets (docs/schema/unicode*.md will describe them). Besides the glyph -> Unicode table I want to generate, from the database, the tables character code -> Unicode and screen code -> Unicode, by composing `character_code.screen_code` -> `screen_code.glyph_code` -> `glyph.unicode` (so that a byte stream, e.g. PETSCII or SpeedScript screen codes, can be transcoded to Unicode and back). The database of 2026-12-12 holds 1347 `screen_code` rows (Apple-1, Replica 1, COMX-35, FX-700P/PB-100/PC-4, GE-225/235/635, ZX80) and 1216 `character_code` rows. Please tell me, per machine:
1. whether `screen_code` and `character_code` are complete (all 256 codes where the machine has them) and who owns each table;
2. which query or view gives the chain character code -> screen code -> glyph (with `mode_id`, `hw_interpreted`, and the inverse flag), or whether I should write it;
3. when a code has no glyph (control codes, hardware-interpreted codes, UNUSED) what the site shows, so that the mapping tables follow the same rule.

## Files
None changed.

## Decisions to log
None.

## Not verified
Completeness of the two tables for each machine.

## Contradictions
None.
