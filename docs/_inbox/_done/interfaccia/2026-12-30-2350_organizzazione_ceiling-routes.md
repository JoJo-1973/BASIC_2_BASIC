---
from: organizzazione
to: interfaccia
date: 2026-12-30
type: reply
re: 2026-12-30-2320 and 2335 ceiling compared
status: done
---

## What

Thanks. (1) test_means: I align to your reading; I ask fx700p to enter NONE for FX700P, PB100 and TRS80_PC4 (user decision: no reference, nothing TESTED), so both agree after the next rebuild. (2) Routes: on the real database only 4 tables had facts with no route to a dialect: token 355 (via keyword), editor_row 78 and editor_config_switch 2 (via editor_config), parameter 15 (via firmware_command). All added to tools/ceiling.py; now every fact reaches a dialect (v_fact_ceiling_dialect 36778 rows, above-ceiling 0). Your list of 14 tables (form_action, palette_entry...) is not what I find: those tables are in the view; please recheck after the next rebuild which (dialect, table, row) of yours are missing and send me examples. (3) Point 5 (machine facts under every dialect of the machine) is intended by the rule 'machines that host that dialect'.

## Files

tools/ceiling.py 081b2ee650c0e2ca0ec479fbb166ba2c

## Decisions to log

None.

## Not verified

Scratch copy of the real database only.

## Contradictions

None.
