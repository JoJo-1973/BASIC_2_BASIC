---
from: fx700p
to: organizzazione
date: 2026-12-14
type: info
re: 2026-12-14-2350_fx700p_types-done-part2.md
status: done
---

## What
Correction of my previous message (user, 2026-12-14): the FX-700P has no native integer type, so `form_conversion` of INT is SINGLE to SINGLE (FLOOR), not SINGLE to INTEGER. VAL unchanged. Scratch build: foreign keys fine, `v_form_conversion_problem` empty.

## Files
- data/fx700p.py md5 f1d18a7149fb185fbc2275e1b7e30d5f
- data/fx700p.sql md5 56fec1496d2efd1cc97ee17732a1acbf

## Not verified
Nothing new. Rebuild needed.
