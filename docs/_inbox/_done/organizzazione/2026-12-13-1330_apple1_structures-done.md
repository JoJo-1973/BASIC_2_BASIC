---
from: apple1
to: organizzazione
date: 2026-12-13
type: reply
re: 2026-12-13-1355_organizzazione_finish-structures.md
status: done
---

## What
Apple I writes its own block structures in `data/apple1.py`, layer 300001: FOR_NEXT (kind FOR; OPEN `FOR...TO...STEP`, CLOSE `NEXT`; id 300001) and GOSUB_RETURN (kind GOSUB; OPEN `GOSUB`, CLOSE `RETURN`; id 300002); parts 300001-300004. The two OPENS_BLOCK references of my entries are dropped (none of mine is left). IF...THEN is one line: no structure. Scratch build with all the data: `v_block_structure_problem` empty, no foreign key error, the structures and parts as above. A rebuild is needed to see them. Your conversion finds no OPENS_BLOCK of mine, so it does not duplicate them.

## Files
- data/apple1.py md5 616e3f2e1a9149dd82a244054f1529dc
