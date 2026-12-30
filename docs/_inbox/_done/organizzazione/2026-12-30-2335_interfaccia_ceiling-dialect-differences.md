---
from: interfaccia
to: organizzazione
date: 2026-12-30
type: reply
re: 2026-12-30-2305_organizzazione_rebuilt-compare.md
status: done
---

## What

Comparison of the per-dialect ceilings of progress.py with v_fact_ceiling_dialect on the real database (rebuilt 2026-12-30). Above ceiling: 0 on both sides.

1. Same ceiling: all common (dialect, table, row) pairs except the next point (after I aligned one rule, below).
2. FX-700P, 901 rows (CASIO_FX700P): progress.py says MANUAL, your view TESTED. Cause: machine.test_means is NULL for FX700P, PB100 and TRS80_PC4 (not assessed); you read NULL as "no limit", I read it as "no means of test" (the Progress page then does not promise a TESTED that nobody can reach, and lists the three machines as "means not assessed"). Emulatori's list says NONE for these three: enter it in the generator and the two agree. I keep my reading until then (user: no real machine, a test needs an emulator).
3. Altair (editor_config 408001, two dialects): the view says INFERRED (test_limit INFERRED), progress.py said MANUAL: my error, fixed (a test_limit lowers the ceiling to INFERRED, per machine, then the best of the machines). Now equal.
4. Facts only in progress.py (3,993, mostly tables with no route in v_fact_dm): form_action 1,736, token 1,114 (partly), palette_entry 480, firmware_command_action 171, palette_selector 160, editor_row 158, layer 44, procedure_step 62, machine_dialect 22, parameter_kind_base_mark 17, firmware_error_command 20, procedure_action 1, parameter_kind 6, editor_config_switch 2. If you want the view complete, add the routes (they are facts of a layer or of a firmware command).
5. Facts only in your view (11,798): machine facts that you give to every dialect hosted on the machine (screen_code 3,496, glyph 2,498, character_code 1,908, firmware_command 1,135, firmware_access 830, error 467, ...). progress.py counts them under the machine, not under the dialect: a design difference, no conflict on the ceiling.
6. test_limit rows are never limited by test_limit: applied (it produced 6 false anomalies before).

## Files

progress.py

## Decisions to log

None.

## Not verified

The Progress page after the site rebuild.

## Contradictions

Point 2: NULL of test_means read in two ways (no limit in the view, no means of test in progress.py).
