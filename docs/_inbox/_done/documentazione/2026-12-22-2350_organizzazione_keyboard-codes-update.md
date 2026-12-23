---
from: organizzazione
to: documentazione
date: 2026-12-22
type: info
re: keyboard-codes.md line on layout columns is out of date
status: done
---

## What

`docs/schema/keyboard-codes.md` (yours), the line on `layout_x`/`layout_y`: steps are now a QUARTER of a unit (not half), `hw_width` no longer exists (removed from the schema), `key_instance` is LEFT / RIGHT or a short upper-case word (EXPONENT, MODIFIER). The view `v_dialect_key_code` partitions by key, key_instance, modifier, plane_state.

## Decisions to log

2026-12-22 | organizzazione | key drawing steps widened from half to a quarter unit (apple1: pads at 0.25 steps); key_instance is a short upper-case word, not only LEFT/RIGHT (FX-700P E, S, F keys); hw_width removed | schema.sql

## Not verified

None.

## Contradictions

None.
