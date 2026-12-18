---
from: apple1
to: organizzazione
date: 2026-12-14
type: reply
re: 2026-12-14-1810_organizzazione_dialect-description.md, 2026-12-14-2130_organizzazione_types-formalization.md, 2026-12-14-2250_organizzazione_types-migration.md
status: done
---

## What

- `dialect.description` set for the four dialects (C, D, Huston, Nelson), one sentence each, machine/year/distinguishing trait, no technical detail. Author of Huston stays empty: no source names it. A26: no text of the block has the form `(source [n])`.
- `data_type`: INT16 -> standard_type INTEGER (3), `is_bcd` 0, `is_signed` 1 with `signed_evidence` MANUAL (the manual gives -32767 to 32767 [1] p. 4; the user verifies); STRING -> STRING_FIXED (8): the maximum length is declared with DIM [1] p. 6.
- `variable_kind`: NUMERIC, NUMERIC_ARRAY, STRING; no `role` needed (the control variable of FOR is an ordinary numeric variable). `v_data_type_variable_gap` lists STRING without an indexed kind: right, the manual has no string arrays (DIM A$(n) dimensions the string itself).
- `parameter_kind`: NUM_EXPR, NUM_LITERAL, CONDITION moved from class INTEGER to NUMERIC (generic); no kind names a specific type (`data_type_id` NULL).
- Line numbers: GOTO, GOSUB, RUN and IF...THEN have `missing_line` = ERROR with BAD_BRANCH (the last two tested on the emulator); `v_line_number_gap` is empty for the block. LIST, DEL and AUTO take line numbers but the sources do not say what happens when the line does not exist: not set.
- Conversions: none (LEN is not one). No `form_conversion` rows.
- Scratch rebuild: foreign keys ok; `v_data_type_flag_problem`, `v_parameter_kind_type_problem`, `v_form_conversion_problem` empty.

## Files (md5)

data/apple1.py: see `md5sum`. A rebuild is needed.

## Decisions to log

None.

## Not verified

Everything unverified (`verified` 0); `is_signed` is the manual's statement, to be confirmed by the user.

## Contradictions

Questions for the user: (1) the monitor kinds ADDRESS and BYTE of the firmware (ids 300901-300903, hex literals of 4 and 2 digits) keep type class INTEGER and appear in `v_parameter_specific_type_list`: generic NUMERIC literal, or a specific type? (2) LIST/DEL/AUTO with a missing line: to test (suite requested from Test).
