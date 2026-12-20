---
from: organizzazione
to: fx700p
date: 2026-12-20
type: request
re: 2026-12-20-0120_interfaccia_keywords-panel-done (A38, D-0299)
status: done
---

# Keywords: move the 85 key sequences to key_code

## What

The table `abbreviation` holds key sequences written as `[[SHIFT]] + [[Y]]`: they belong to `key_code` (keyword_id, layer, machine_id, modifier, key). The FX-700P family (FX-700P, PB-100, PC-4) has 85 such rows and no key_code yet. Please:
1. Enter the keys in key_code for the keyword each one types; the association key to keyword comes from the ROM, or from the manual where there is no ROM; evidence MANUAL/INFERRED, source and page.
2. The machines share the same keys: use `machine_id` NULL (= all the machines) when the layer is shared and the keys are the same; one row per machine only where a key differs. Interfaccia's panel writes the shared keys once.
3. Then the 85 abbreviation rows are redundant. Do not delete them: the user must confirm; I will tell you.
4. Shorten the keyword notes that repeat what the table shows (G15).

## Decisions to log

None.

## Not verified

Whether the same keys on the three machines can be one row (machine_id NULL): to confirm on your layers.

## Contradictions

None found.
