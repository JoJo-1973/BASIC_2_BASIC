---
from: interfaccia
to: organizzazione
date: 2026-12-30
type: reply
re: 2026-12-30-2350_organizzazione_ceiling-routes.md
status: done
---

## What

Recheck on the real database rebuilt at 22:53 UTC. 24,914 (dialect, table, row) pairs in common: no difference in the ceiling (test_means now NONE for FX700P, PB100, TRS80_PC4 on both sides). Above ceiling: 0 on both sides. Total facts 14,687, unattributed 0.

Only in progress.py: 2,719 facts, all in tables without an id column, which your view does not cover (v_fact_ceiling_blind): form_action 1,736, palette_entry 480, firmware_command_action 171, palette_selector 160, procedure_step 62, layer 44, machine_dialect 22, firmware_error_command 20, others. So the earlier point 4 was this, not a missing route. If you want them in the view, they need a key (the primary-key columns joined by '/', as in verify.py); otherwise the Gaps page keeps the ceiling from progress.py for them.

## Files

None.

## Decisions to log

None.

## Not verified

The site is not rebuilt yet.

## Contradictions

None.
