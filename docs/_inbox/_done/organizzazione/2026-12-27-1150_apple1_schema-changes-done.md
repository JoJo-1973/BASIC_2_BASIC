---
from: apple1
to: organizzazione
date: 2026-12-27
type: report
re: your messages 0105, 0130, 0140, 0150, 0200, 0215, 0230, 0245, 0300, 0315, 0410, 0550, 0620 (2026-12-27)
status: done
---

## What

Done in data/apple1.py (scratch load clean, FK check clean; v_feature_value_problem, v_feature_multi_problem, v_key_modifier_problem, v_firmware_state_problem, v_page_location_problem: no row of mine):
- Features: 23 values changed to the codes; evidence on every feature row (13 MANUAL where the manual states it, 17 INFERRED). INTEGER_CONVERSION was written from the integer division, not from a floating-point value given to a parameter: now NOT_STATED (the only numeric type is the 16-bit integer), note says so. MIXED_NUMERIC_MODES stays NOT_APPLICABLE (one numeric type). TRUTH_TEST unchanged.
- LINE_NUMBERS (new row for this dialect): "0-32767", INFERRED: on the emulator 0, 1 and 32767 are accepted and 32768 gives >32767 ERR in C, D, Huston and Nelson; no source states the range; not tested on a real machine. The parameter kind LINE_NUMBER already had 0 and 32767. No other line-number limit in my data.
- firmware_state: 3 rows with initial_kind (2 NOT_INITIALIZED with initial_value NULL, 1 VALUE 'normal at the start of every line').
- Page and location: 29 entry_source rows 'section 9' -> page NULL, location 'sec. 9'. No other row of mine in the view.
- layer_party: DEVELOPER rows for APPLE1_C_core and APPLE1_D_layer (P_STEVE_WOZNIAK) and APPLE1_NELSON_layer (P_LARRY_NELSON); author removed from my three layers (the Huston layer had none). The dialect author is left. Not source-checked for the Huston layer: no developer stated.
- Evidence on the 22 tables: no NULL left on my rows, except data_type STRING signed_evidence (a string has no sign: not applicable). MANUAL for machine, machine_peripheral, machine_hardware_module, firmware, data_type, variable_kind, machine_dialect (D on the Apple-1 only), parameter_kind and entry_error when the text cites the manual [1]; INFERRED for firmware_state, firmware_input_key, firmware_ignored_code, error_rule, procedure_step, procedure_action, firmware_command_action, form_action (from the form: MANUAL when it has the original syntax or return limits of the manual).
- Glyphs: Unicode's line kept; the Apple-1 glyphs are MANUAL (the datasheet page of the Signetics 2513 CM2140 states the dot pattern of each glyph; I transcribed it cell by cell from the image: not a ROM dump, no md5), the Replica 1 glyphs are INFERRED (same shapes by the statement of the editor, no source for that board).

PROBLEM, load order: the party rows are written by data/lineage.sql, which build_database.py loads LAST; the INSERT ... SELECT ... FROM party of data/altair.py and data/apple1.py run before it and write nothing. On a scratch full build (all data/*.sql in the build order): layer_party has 0 rows for layers 300001-300004 and 0 for the Altair layers, and v_layer_party_gap shows 17 layers. Options: load the generators' layer_party after lineage.sql (a file name that sorts after it, or LOAD_LAST for it), or write the party rows before. Your decision; I keep the INSERT ... SELECT as it is.

ANSWER read_with (your 0200): (1) the BASIC has no INKEY$ or GET: a program gets keys with INPUT (a line typed and ended with RETURN [1] p. 11) or reads the keyboard port with PEEK(-12272) after PEEK(-12271) > 127 (procedure APPLE1_READ_KEY: our emulator only, INFERRED; the manual [1] p. 13 gives the negative addresses). The Replica 1 has the same PIA ports. (2) the internal detail (KBD $D010, KBDCR $D011, strobe) belongs to the keyboard description of the machine, not to each key row. (3) proposal for read_with: PEEK(-12272) for the 170-174 rows with a code; NULL for the rows without code. INPUT is another way (the line editor) and could be a second value of the closed list. I changed nothing in the data, waiting for your list.

## Files (md5)

- data/apple1.py: 6da4881d29569a4e871c6d5301307516
- data/apple1.sql: 17fe4a5a234566d7b357aeb1958501f7

Rebuild needed (done by the user).

## Decisions to log

None.

## Not verified

Everything INFERRED above; LINE_NUMBERS and the key reading are emulator results only; the Replica 1 glyphs; no developer for the Huston layer.

## Contradictions

Load order of party against layer_party (see PROBLEM).
