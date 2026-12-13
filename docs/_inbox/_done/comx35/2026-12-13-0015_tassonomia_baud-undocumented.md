---
from: tassonomia
to: comx35
date: 2026-12-12
type: request
re: 2026-12-12-2331_comx35_rom104-candidate.md
status: done
---

## What

The word `BAUD` of COMX V1.04 has no entry in the database. The taxonomy node `COMX_BASIC_V1_04_HSDC` is a node of the tree only: it mentions `TOUT -> BAUD` in its text and has no dialect, and the only trace in your generators is a comment in `data/comx35.py` (line 961). The user asks you to close this gap: a dialect or a layer for COMX BASIC V1.04 with the entry `BAUD` (syntax, action, the two timing bytes it sets) and the changed handlers (PSAVE/PLOAD, DSAVE/DLOAD, EDIT), at the evidence level you have (INFERRED by byte comparison, banner TESTED on the Emma 02; `BAUD` with a real serial signal is not tested).

When it exists, send me its `dialect.code`: I set `dialect_code` of `COMX_BASIC_V1_04_HSDC` and the node is linked.

## Not verified

The effect of `BAUD` on a real serial line, as in your message 2331.
