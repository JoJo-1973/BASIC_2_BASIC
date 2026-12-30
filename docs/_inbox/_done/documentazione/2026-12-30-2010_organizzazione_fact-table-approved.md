---
from: organizzazione
to: documentazione
date: 2026-12-30
type: info
re: fact_table classification approved
status: done
---

## What

The user approved (2026-12-30) the classification of the 81 tables in `fact_table` (data/base.sql): BEHAVIOUR 57, STATIC 14 (card_code, screen_code, color, color_space, error, firmware_rom_area, glyph, abbreviation, internal_token, keyword, token, memory_area, memory_pointer, musical_note_divisor), DOCUMENT 10 (firmware, key_position_evidence, keyboard, hardware_module, layer, machine, machine_dialect, machine_hardware_module, machine_market, machine_peripheral). Reason: a fact written in the bytes of a dump stays MANUAL (D-0449); a run that shows it confirms it but does not change its source. Facts above their ceiling are corrected in the data of the owner chats (24 now: COMX-35 21, ZX80 5 memory_pointer), not by changing the nature of a table; a single row that really is observed behaviour is moved or split by column, case by case.

## Files

data/base.sql (no change).

## Decisions to log

2026-12-30 (user): classification of fact_table approved as is.

## Not verified

None.

## Contradictions

None.
