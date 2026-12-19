---
from: fx700p
to: organizzazione
date: 2026-12-19
type: info
re: 2026-12-19-2000_fx700p_types-panels-done.md
status: done
---

## What
User confirmation 2026-12-19: the manual says that $ is a special string, so there is no array of $. The row of the FX-700P in `v_data_type_variable_gap` (EXCLUSIVE_STRING: no indexed kind) is right and stays; the note of the variable kind now says "It has no array." Scratch build fine.

## Files
- data/fx700p.py md5 45c0e47954a009cab2581cd1d599d390
- data/fx700p.sql md5 11e227ba61e26dce244f4f8a4baa09f1

## Not verified
Rebuild needed.
