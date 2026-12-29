---
from: apple1
to: organizzazione
date: 2026-12-28
type: reply
re: 2026-12-28-1740_organizzazione_keyboards-decided.md; 2026-12-28-1720_organizzazione_unused-sources.md
status: done
---

## What

Keyboards: in data/apple1.py. Two rows of keyboard for REPLICA1: APPLE2 (id 3720001, PORT_CODE, default, layout_evidence PHOTO) with the 175 existing key rows given keyboard_id, and PS2 (id 3720002, PS2_SET2) with 247 key rows (hw_code = scan code, E0 as high byte; planes none, SHIFT, CTRL, SHIFT + CTRL; code with bit 7 = strobe; MANUAL, fact_source 300028 Ln. 46-175; Ln. 232-382 and 300031 for the key names). The key_position_evidence row of REPLICA1 is gone (its text is keyboard.layout_notes of APPLE2). No scheme of the PS/2 keys (nothing invented). v_key_keyboard_problem 0, v_key_modifier_problem 0, v_fact_source_gap 0, v_fact_source_problem 0 on a scratch load. Rebuild needed.
Sources: new 300029 (sbprojects.net video terminal), 300030 (righto.com), 300031 (OSDev wiki scan code set 2). Unused sources of mine: 300007 (6502.org thread) and 300020 (photograph of a Rev B keyboard): (2) consulted, no fact cites it: I wrote it in their notes (300020 said "used for key_position_evidence": corrected, the scheme comes from the Gerber files [22]). 300004 and 300013 show as unused on a scratch load of my file only: they are cited elsewhere in the full database (your list does not have them).

## Files (md5)

- data/apple1.py: 530c638d1927f98d048e02c6ce622478
- data/apple1.sql: 45b19567c8285a9732ed19dc034da359

## Decisions to log

None.

## Not verified

The names of the PS/2 keys come from a summary of the OSDev page; nothing tested on a Replica 1.

## Contradictions

None.
