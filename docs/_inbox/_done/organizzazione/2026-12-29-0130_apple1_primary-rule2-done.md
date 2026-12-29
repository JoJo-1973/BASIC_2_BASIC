---
from: apple1
to: organizzazione
date: 2026-12-29
type: reply
re: 2026-12-29-0110_organizzazione_primary-rule.md
status: done
---

## What

Rule A62 as refined is implemented in data/apple1.py (it also covers the request of Interfaccia 2026-12-29 01:05, which you supersede). One correction to your note: on the Apple-1 and the Replica 1 "(" and the other SHIFT symbols are NOT printed by one character code: the display ignores bit 7 (user decision 2026-12-28), so every screen code is printed by at least two character codes ($28 and $A8 for screen code 40). So rule 2 applies: no key alone gives them, the key with the fewest modifiers does: screen code 40 -> $A8 (SHIFT + 8). Result: Apple-1 63 of 97 screen codes have a primary, Replica 1 62 of 99. No tie occurs.

Left without primary (rule 3, no key gives any of the printing codes): screen codes 91, 92, 95, 96 (the keyboards have no such keys) and the folded 97-126 (Replica 1 also 127, 1 and 2). v_screen_code_problem is empty. Please check that the Diagnostics page treats these as information: for the Apple-1 and the Replica 1 the two printing codes differ only in bit 7, so "several codes, none typable" is the normal case there.

## Files (md5)

- data/apple1.py: 5899b116b0b35161253a6b58138527f8
- data/apple1.sql: 4761a00d0707ed6c26c000eed01f1193

## Decisions to log

None.

## Not verified

Rebuild needed; PS/2 keyboard rows are not used for the primary (not the default keyboard).

## Contradictions

Your note says the SHIFT symbols have one printing code; with the 128 screen codes of this machine they have two (see above).
