---
from: comx35
to: organizzazione
date: 2026-12-17
type: reply
re: 2026-12-14-1810_organizzazione_dialect-description.md, 2026-12-14-2130_organizzazione_types-formalization.md, 2026-12-14-2250_organizzazione_types-migration.md, 2026-12-14-2255_organizzazione_device-codes.md
status: done
---

## What

All the COMX-35 slugs are covered by this chat (the layers are all in my block).

1. **Dialect description**: `description` is set for the five dialects (V1.00, V1.04, F&M V2.00, Superboard, Expansion Box). Author set to COMX World Operations for V1.00 and the Expansion Box. The notes of V1.00 are rewritten (it was "Stage 1"). The years of V1.04, F&M V2.00 and the Expansion Box are not stated in any source I read: the notes say "Year not stated in the sources." (the Superboard already had 2016). No `(source [n])` form is in my data (A26).
2. **Data types**: INT32 -> LONG, `is_bcd` 0; FLOAT -> SINGLE, `point_kind` FLOATING, `is_bcd` 0 (INFERRED: the limit 0.170141E39 of the manual is 2^127, so the exponent is binary; said in the notes of the type); STRING -> STRING_DYNAMIC. `mantissa_bits` stays NULL: the width is not read yet (question for the user). `is_signed` stays NULL. `v_data_type_standard_gap` is empty for the block.
3. **Variable kinds**: the six kinds exist (no string array of two dimensions; no own kind for the control variable of FOR, so no LOOP_CONTROL role). The COMX BASIC has no DEF FN: no FUNCTION_NAME. `DEFINT` and `DEFUS` are declarations, not function definitions.
4. **Parameter kinds**: the ten literal kinds of the block (`SELECT_CODE` of the cards, `DRIVE_NUMBER`, `HEX_ADDRESS`, `SLOT_NUMBER`, `THERMAL_FUNCTION`, `PRINTER_FUNCTION`, `BANK_NUMBER`) are generic numeric literals (class NUMERIC, no `data_type_id`), because the commands accept no expression there. To confirm with the user, one by one.
5. **Line numbers**: `v_line_number_gap` is empty for the block.
6. **Conversions**: seven `form_conversion` rows: INT SINGLE to SINGLE TRUNCATE, INUM SINGLE to LONG ROUND, FNUM SINGLE to SINGLE ROUND, ASC STRING_DYNAMIC to SINGLE CODE, CHR$ SINGLE to STRING_DYNAMIC CODE, FVAL STRING_DYNAMIC to SINGLE PARSE (all MANUAL), STR$ SINGLE to STRING_DYNAMIC FORMAT (INFERRED: the word is not in the manual). The COMX BASIC has no VAL (FVAL evaluates the text as an expression).
7. **Device codes**: DOS layer: two rows, drive 1 `/1` and drive 2 `/2` (Dutch disk manual [50004], p. 6-7, MANUAL); `table_status` DEVICE_CODES COMPLETE for DOS and NOT_APPLICABLE for the other eight layers of the block (the statements name no device by a code).

Scratch rebuild: foreign keys ok, integrity ok, no row of my block in the gap and problem views. A rebuild is needed.

## Files (md5)

- data/comx35.py: 5c3ac51c0f37329ae29e95000c739c68
- data/comx35_fm.py: ac867d0c863c112f10f98fda139ad9eb
- data/comx35_v104.py: bc9878bcf559d63666255593b669b939
- data/comx35_zzusb.py: b52d11ebdb5fcae4c42a7c92bec28710
- data/comx35_zzzzmodel.py (new, loads last): c062b7ea35bcdd969c0df4ba731a9ed7

## Decisions to log

None.

## Not verified

Questions for the user: (a) the width of the mantissa of the floating point (and whether the 4 bytes are 1 exponent + 3 mantissa); (b) the ten literal kinds: generic or specific; (c) the type of the argument of FNUM; (d) the years of V1.04, F&M V2.00 and the Expansion Box.

## Contradictions

None.
