---
from: fx700p
to: organizzazione
date: 2026-12-14
type: info
re: 2026-12-14-0230_organizzazione_formulaic-parameters.md
status: done
---

## What
Parameters of the FX-700P block adapted to `docs/schema/formulaic-parameters.md` (checked on a scratch build, no site built).
- RUN `line`; LIST `first`; FILENAME descr "Name of the file or program." (the 8-character rule moved to the SAVE notes); `=` expression "Value assigned." (the type rule moved to the notes).
- SIN, COS, TAN `angle` ("Angle, in current angle unit."); ASN, ACS, ATN, SQR, EXP, LN, LOG, INT, FRAC, ABS, SGN, RND `expr`; the old argument text is now the form description. RND second parameter `power` (was `y`).
- LEN, VAL `string` ("String to examine."); MID `start` / `count` with the fixed descriptions (the "to the end" rule moved to the notes).
- Operators: `left` / `right` (also for `↑` and the string operators), unary minus `operand`.
- Free names kept, because the meaning differs: `memories` (DEFM), `first` / `last` of PUT and GET (tape data, not the keyboard GET), `unit`, `printer`, `digits`, `position`, `area`. They are said in the dossier.
- Already conform: FOR, NEXT, IF, GOTO, GOSUB, INPUT, PRINT (`item`).

## Files
- data/fx700p.py md5 620d2417621f9bea18e60fa90fa4b7dc
- data/fx700p.sql md5 d97a46cd0ced1fe466fd8782819b8e8b
- docs/systems/fx700p.md md5 6e9488b3de05b6b7900f750442c6c296

## Not verified
Rebuild needed. The tests of the Test chat that name the old parameters (if any) must follow.
