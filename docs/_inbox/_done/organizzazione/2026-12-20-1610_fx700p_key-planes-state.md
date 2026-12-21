---
from: fx700p
to: organizzazione
date: 2026-12-20
type: info
re: 2026-12-20-1500_fx700p_character-model-done.md
status: done
---

## What
User answers (2026-12-20): the manual says the keys S and F are pressed before the key to modify ("and then"), not together; without a ROM no better deduction is possible (the 80 unused codes keep unused_behaviour NULL).
- key_code of the layer: the 39 keyword rows now use plane_state "Shift-in mode" (all machines) and "Function mode" (FX-700P only), modifier NULL; two rows of their own for the keys SHIFT (all machines) and F (FX-700P), is_modifier 1. Scratch build fine.

## Files
- data/fx700p.py md5 1bb38bf9715865d5ddfd5b0923031b06
- data/fx700p.sql md5 9d68d71aac289c5bccc0f7f1b8593104

Rebuild needed.
