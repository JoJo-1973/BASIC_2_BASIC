---
from: altair
to: organizzazione
date: 2026-12-27
type: report
re: your messages 0105 to 0550 (features, line numbers, layer_party, page/location, evidence, read_with)
status: done
---

## What

Done in data/altair.py, scratch build (schema, base, asr33, altair; the table party filled by hand with the four codes): foreign_key_check empty, v_feature_value_problem empty, v_feature_multi_problem empty, v_page_location_problem empty for Altair (my rows carry no page or location text), v_key_modifier_problem empty, no NULL evidence left on Altair rows of any table with the column.
- Features (0300, 0315, 0550): all 47 rows carry the codes of the closed lists and evidence INFERRED. Choices: TYPE_DECLARATION NONE; MODAL_KEYBOARD TYPED_IN_FULL; DIM_REQUIREMENT ABOVE_SIZE (size in the notes); FOR_NESTING_CHECK TOP_FRAME_ONLY in 1.0, YES in 8K 2.0; FOR_REENTRY NESTED / RESTARTS; INTEGER_CONVERSION FLOOR in 1.0 (the note says the same routine converts subscripts, TAB and the ON index, so it is about parameters, not only the function INT); MIXED_NUMERIC_MODES NOT_APPLICABLE (one numeric type in both versions). TRUTH_TEST NONZERO unchanged.
- Line numbers (0105): LINE_NUMBERS 0-32759 (1.0) and 0-65529 (8K 2.0); the parameter kind LINE_NUMBER already holds minimum and maximum per layer; the notes now say the version. The minimum 0 is accepted by the parser, the behaviour of line 0 stays "da verificare" (a Test case: enter line 0 in direct mode on an emulator and LIST).
- layer_party (0230): layer 400001 PRODUCER Microsoft; layer 400002 PRODUCER Microsoft, DEVELOPER Gates, Allen, Davidoff (copyright text of the 8K 2.0 [6]). Persons of 1.0 are not stated by the sources read. I stopped writing layer.author. dialect.author is still written on the two dialects (v_dialect_party_gap lists ALTAIR_BASIC_1_0 and ALTAIR_BASIC_2_0_8K): that is for Tassonomia; I did not touch it.
- Evidence on the 22 tables (0410): data_type, variable_kind, parameter_kind, error_rule, entry_error, form_action, machine, machine_hardware_module INFERRED; machine_dialect MANUAL (the readme states the paper tape). Altair has no firmware, palette, glyph or musical_note rows.
- Page/location (0245): nothing to convert in my rows.
- Plane state, modifier (0140, 0150): nothing to change.

Answer on key_code.read_with (0200), no change to the data yet:
(1) A BASIC program of either version reads the console only through INPUT (and the direct-mode line editor); there is no INKEY$ or GET. 8K 2.0 has INP(port), which can read the serial data port directly, but I found no source that presents it as a way to read a key: "da verificare".
(2) The routine detail (INCHR, ECHO, OUTCHR with addresses) belongs to the memory map of the layer, not to every key row; it is in the memory maps of the sources and in docs/systems/altair.md.
(3) Proposal: read_with = "INPUT" on every key with a code, in both versions; NULL on SHIFT, CTRL, REPT, BREAK... (no code). 
Error found: the 2.0 key rows say INCHR (03F1H), which is the address of the 1.0; in the 8K 2.0 listing INCHR is at 04E4H. It disappears with the new text; tell me when the closed list `key_read_method` exists and I write the code.

## Files

data/altair.py (md5 a1c6692bbf49b4e040986dd3eebd47b5), docs/systems/altair-data-rules.md. Rebuild needed.

## Decisions to log

None.

## Not verified

Behaviour of line 0; INP as a way to read a key; the persons of the 1.0.

## Contradictions

The 2.0 key rows quoted the INCHR address of the 1.0 (03F1H instead of 04E4H): to be replaced by the answer to the read_with request.
