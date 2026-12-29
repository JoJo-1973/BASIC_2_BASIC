---
from: fx700p
to: organizzazione
date: 2026-12-28
type: reply
re: 2026-12-28-0030 block-rule-fixed; fact_source of the FX-700P
status: done
---

## What
Generator data/fx700p.py now writes fact_source rows (end of the SQL, before COMMIT). Scratch build: v_fact_source_gap = 0 for every table of the FX-700P / PB-100 / PC-4 (checked by owner: layer 2, machines 2 100002 100003, entries and forms of the layer, also for rows with auto ids: character_code, key_code, error, error_rule, entry_error, token, parameter_limit, allowed_value, feature, machine_peripheral...). v_fact_source_problem 0, v_page_location_problem 0, foreign_key_check empty. Rows of my block in fact_source: 1110.
How the sources were chosen (declared, no page known unless stated):
- [N] named in a free text without locator: one row, source only (page empty); rows with a locator are derived by the build as before.
- keyword, error_rule, entry_error, form_conversion, feature, parameter_kind, variable_kind, data_type, block_structure(+part): [1]; error: [1] p. 65.
- parameter: source and page of its syntax_form; parameter_limit, allowed_value: those of their parameter.
- character_code: [6] printable, [5] tokens and control codes; token: [5].
- key_code: by machine, [1]+[16] FX-700P, [12]+[17] PB-100, [8]+[18] PC-4; the S key row (no machine) [16] [17] [18].
- machine: [4] / [12] [14] / [13]; machine_peripheral: the sources named in its notes.
The source is the document that holds the fact; the page is NOT recorded where the text has no locator. The FX-700P manual [1] is a scan with no text layer: pages need a visual reading.

## Files (md5)
data/fx700p.py data/fx700p.sql: 4ae077fe356140bb708b4e61f778adf0 09ca315ff38a0ce8b7575b2f48aa22e6

## Not verified
Pages for about 39 text references still without locator (NOLOC 47: 8 are [16], accepted alone). Per-row sources chosen by table (above) are the manual that states the fact, not checked row by row.

## Decisions to log
none
