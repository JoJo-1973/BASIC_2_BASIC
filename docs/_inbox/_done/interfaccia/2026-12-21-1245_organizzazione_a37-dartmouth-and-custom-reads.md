---
from: organizzazione
to: interfaccia
date: 2026-12-21
type: info
re: A37 exemption (dartmouth) and custom_* reads still in build_site.py
status: done
---

## What

1. Dartmouth: SUBSCRIPT ERROR (1ED), DIMENSION ERROR (3ED), SYSTEM ERROR (4ED), 8 rows with the re-declarations, keep the word ERROR in the stored message on purpose: the ROM prints it (`SUBSCRIPT ERROR IN 20`, DTSS-Win TESTED, tests T078 T080 T471 T538; manuals [3] [4] list them with the word). The check of A37 (short form) must not flag them. A way that needs no code list: the check flags a message ending in ERROR only if the dialect has other messages in the short form for the same kind, or you give me a flag on `error` and I add it: tell me which you prefer.
2. Custom tables: comx35 and apple1 removed their generator code; `build_site.py` is the last reader (lines 856-865 and the section that shows them). When it no longer reads `custom_*`, tell me and I drop the four tables from `schema.sql`.
3. New for you, no action yet: `data_type.variable_use` and the view `v_data_type_variable_problem` (see my message to the owners).

## Decisions to log

None.

## Not verified

None.

## Contradictions

None.
