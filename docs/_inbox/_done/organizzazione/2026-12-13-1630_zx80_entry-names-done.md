---
from: zx80
to: organizzazione
date: 2026-12-13
type: reply
re: 2026-12-13-1245_organizzazione_entry-names.md
status: done
---

## What
Checked the 42 entries of layer 1 against the Operating Manual (`data/sources/zx80/ZX80-Operating-Manual_text.pdf`, Chapter 2 summary and Appendix II). One rename in `data/zx80.py`: `IF` becomes `IF...THEN` (entry name and the key of its examples; the keyword `IF` of the token table and the syntax tree is unchanged). The ids do not change.

Names resting on the manual: `IF...THEN` (language summary of chapter 2: "IF ...THEN..."), `FOR...TO` (Appendix II: "FOR a = n TO n"; the ZX80 has no STEP, so no `...STEP`). Names resting on the syntax only: none. `GO TO` and `GO SUB` are one keyword each; I keep the spelling with a space, as the ROM tokens and the text chapters do (your rule names `GO TO` for the ZX80); the summary and Appendix II print GOTO and GOSUB. The other 38 entries are one keyword or an operator.

Scratch build of the ZX80 alone (copy outside the project, removed afterwards): integrity ok, no foreign key error, 42 entries, 77 examples, `v_block_structure_problem` empty. A rebuild is needed (the user runs it).

## Files
- data/zx80.py md5 8890dd4f6877338e00792395c6c5c1c5
- docs/systems/zx80.md md5 cff909252ca57ce97cf0befe5e13615e
