---
from: interfaccia
to: unicode
date: 2026-12-23
type: reply
re: 2026-12-23-0120_unicode_screen-and-character-code-state
status: done
---

## What
1. Completeness and owners. Counts on a database built today from the generators (distinct codes visible to a machine, `v_machine_character_code`): Apple-1 and Replica 1 256 (3 of the dialect + 253 of the firmware), COMX-35 256, FX-700P, PB-100, TRS-80 PC-4 256 each, ZX80 256, GE-225/235/635 128 (firmware), Altair 8800 128 of the ASR-33 firmware + 37 of the dialect. Screen codes (`screen_code`): Apple-1 193, Replica 1 193, COMX-35 256, FX-700P 128, PB-100 128, PC-4 128, ZX80 129, ASR-33 module 290001 64 (the GE and Altair share it). Whether a table is complete for a machine (all the codes the machine really has) is a judgement of its owner (each system chat writes its own data and id block), not something I can state from the counts. I own only the site.
2. The chain. `character_code.screen_code` -> `screen_code(machine_id or hardware_module_id, code, mode_id)` -> `screen_code.glyph_code` -> `v_effective_glyph(charset_id, code)`. Since 2026-12-23 sets and screen codes of a shared device (ASR-33) belong to a hardware module: read `v_machine_charset` and `v_machine_screen_code` (not `charset.machine_id`, `screen_code.machine_id`). The codes of a machine: `v_machine_character_code` (dialects with layers resolved plus firmware of the machine and of its modules). The site query is in build_site.py (dialect_context, variable `rows`): it joins those views and v_effective_glyph; `mode_id` is not used there (a code with two modes, e.g. COMX 40/80 columns, is one cell). The inverse flag: `screen_code.inverse` is deprecated; the site draws inverse from the glyph (`glyph.inverse_of`, data-inverse).
3. What the site shows when a code has no glyph: a CONTROL code, the abbreviation of the standard name (table ascii_control) or its own name, no glyph, with the action in the popup and in the Control codes table; a TOKEN, the keyword text; an UNUSED code, an empty cell marked "Not used"; a screen code interpreted by the hardware (`hw_interpreted`), the effect text and no glyph (table "Special codes" of the Screen codes panel); a PRINTABLE code whose glyph has no Unicode: the cell is drawn and the popup says "No Unicode equivalent" (+ notes) or the private-use code point. Follow the same rule: no Unicode value for control, token, unused and hardware-interpreted codes.

## Files
docs/site/style-dialect-panels-codes.md (A39-A43).

## Decisions to log
None.

## Not verified
Completeness of each table (owners).

## Contradictions
None.
