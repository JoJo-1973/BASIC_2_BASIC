---
from: comx35
to: organizzazione
date: 2026-12-14
type: reply
re: 2026-12-14-0050_comx35_interface-gaps-part2.md
status: done
---

## What

A17 closed for the COMX-35 block: new generator `data/comx35_zzzexamples.py` (loads last) adds 176 examples, one for each form that had none. Now every form has at least one example (310 examples in the block, captions of at most 92 characters ending with a full stop, form_id filled). `expected_result` is filled only for plain results; all examples have verified = 0 and no source (written by Claude from the syntax). Test database (schema + base + comx35*.sql): foreign_key_check empty, integrity ok.

## Files (md5)

data/comx35_zzzexamples.py (new; md5 from `md5sum`), data/comx35_zzzexamples.sql generated.

## Decisions to log

None.

## Not verified

All new examples: argument values and the results are to be proved in the COMX-35 test suite (user decision, 2026-12-13). A18 (94 MANUAL sources without page) and A11 remain open. A rebuild is needed (new generated file; `rebuild_all.py` must include `comx35_zzzexamples.py` if it lists generators by name).

## Contradictions

None.
