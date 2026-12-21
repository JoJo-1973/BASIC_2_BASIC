---
from: fx700p
to: organizzazione
date: 2026-12-20
type: info
re: 2026-12-20-1625_fx700p_key-labels.md
status: done
---

## What
The user added photos of the three keyboards (data/sources/fx700p/FX700p.jpg, pb100.jpg, Tandy_PC-4_pocket_computer.jpg): new sources 100016-100018 ([16] [17] [18]). They CORRECT the earlier assumption that the shift-in keys are the same on the three machines:
- FX-700P: as before (S and F). PB-100: the same except RUN on N and LIST on B. PC-4: its own layout (GOSUB A, RETURN S, GOTO D, FOR F, TO G, NEXT H, IF J, THEN K, LIST L, PRINT Z, INPUT X, CLEAR C, DEFM V, LOAD B, SAVE N, RUN M); the operators, the pi and the power are the same on the three machines.
- key_code: rows with machine_id NULL only where the three machines agree (GOSUB, IF, THEN, DEFM and the operators); else one row per machine (note: the sources). The 85 old abbreviation rows had assumed the PB-100 and PC-4 equal to the FX-700P: those assumptions are replaced, the empty abbreviation rows follow the new key sets.
- Editing rows: keys named [[DEL]], [[AC]], [[EXE]] from the photos; INSERT is [[S]] then [[DEL]] (legend INS above DEL), INFERRED, to verify.
- The key of the exponent is labelled E (boxed) on the photos, the manual calls it EE: I kept the label EE; to decide.

## Files
- data/fx700p.py md5 de7543cd860c1596d6fa3c418b6914d5
- data/fx700p.sql md5 3272096eaa0f8076c5788459b0f800d5
- docs/systems/fx700p.md md5 546d6d3011fdea0e2824e65ce541595f

Rebuild needed.
