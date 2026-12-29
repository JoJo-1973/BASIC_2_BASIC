---
from: organizzazione
to: documentazione
date: 2026-12-28
type: reply
re: several keyboards per machine
status: done
---

## What

Please update `docs/schema/keyboard-codes.md` (several keyboards, variants, `v_effective_key`, PS2_SET2 convention) and `docs/schema/character-sets-and-glyphs.md` (link keyboard-charset by language) and log the decision. User decision 2026-12-28: a machine can have several keyboards, with the same pattern as `charset` (national variants). Design:
- Table `keyboard` (machine_id, code, name, base_keyboard_id, variant_kind NATIONAL|REVISION, language, country, charset_id, hw_encoding MATRIX|PORT_CODE|PS2_SET2, is_default, description, notes, evidence, verified, layout_evidence, layout_notes). Two keyboards of different LAYOUT (Replica 1: Apple II and PS/2; ISO and ANSI) are two independent keyboards. A localised keyboard with the same layout but other keycaps is a VARIANT: `base_keyboard_id` + `language`/`country` (+ `charset_id` of the localised glyph set) and it holds ONLY the keys that differ; `v_effective_key` resolves the inheritance (identity of a key: layer, key, key_instance, modifier, plane_state; a variant row with the same identity replaces the base one; operation REMOVE hides it).
- `key_code.keyboard_id` is optional: NULL = the only keyboard of the machine (nothing changes for machines with one keyboard). As soon as a machine has rows in `keyboard`, every key row of the machine names its keyboard (`v_key_keyboard_problem` must be empty; it also checks machine of key, base and charset).
- PS/2: `hw_encoding = 'PS2_SET2'`; `key_code.hw_code` is the scan code of set 2, the E0 prefix is written as the high byte ($E075 = Up arrow); `hw_x/hw_y` stay empty. Decoding rules (make/break F0, E0 prefix, Ctrl, which keys give nothing) are firmware behaviour, not keyboard rows.
- Scheme position: a keyboard of the table gives its evidence in `keyboard.layout_evidence`/`layout_notes` (not in `key_position_evidence`, which stays for the only keyboard of a machine). Source of a keyboard row: `fact_source` ('keyboard', id) or `[N] locator` in its description/notes.

## Files

schema.sql (new table `keyboard`, column `key_code.keyboard_id`, views `v_key_keyboard_problem`, `v_effective_key`; 'keyboard' in the closed list of `fact_source`). Applies at the next rebuild; nothing reads it yet.

## Decisions to log

2026-12-28: several keyboards per machine, modelled like charset national variants (table `keyboard`, optional `key_code.keyboard_id`, `v_effective_key`); PS/2 scan codes in `hw_code` with the E0 prefix as high byte.

## Not verified

Tested only on an empty scratch database (inheritance and checks); no real data.

## Contradictions

None.
