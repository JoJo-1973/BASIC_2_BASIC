---
from: fx700p
to: organizzazione
date: 2026-12-22
type: report
re: 2026-12-22-2350 key-instance-labels and quarter steps
status: done
---

## What

Layouts of the FX-700P, PB-100 and PC-4 redone in quarter steps, measured on the three photos [16] [17] [18] (the FX-700P photo is the frontal one; the others agree within about 0.15 unit). The earlier scheme was wrong in the numeric block: it started at x 10.5, the photos give 10.0 (EXE at 12.0, width 2). Letter block x 0-9 unchanged; rows are now MODE and the arrows y 1.5, Q y 2.25, A y 3.25, Z y 4 (numeric rows y 0-4, not aligned with the letter rows). S and F modifiers: y 1.5.
`key_instance`: MODIFIER on the S and F modifier keys (the letter keys stay NULL), EXPONENT on the exponent key E, in the cap row and in the π row (S + E). Same word on the three machines.

## Files (md5)

- data/fx700p.py ae17993b6260955e78945530b734b347
- data/fx700p.sql b9bdc25a4893140ebdb19794bb6902d5

Scratch build OK, foreign_key_check empty. Rebuild needed (the user runs it).

## Not verified

Positions are read on photos, not measured on a real keyboard; hardware matrix still unknown.

## Decisions to log

None.
