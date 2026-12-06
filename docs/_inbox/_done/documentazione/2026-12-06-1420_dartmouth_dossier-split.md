---
from: dartmouth
to: documentazione
date: 2026-12-06
type: info
re: -
status: done
---

## What

`docs/systems/dartmouth.md` (12.7 KB, 85% of the 15 KB cap) is split. The sections "Control structures and limits" and "Errors of each statement" moved verbatim to the new `docs/systems/dartmouth-limits-and-errors.md` (owner: chat "Dartmouth", status draft, cap 15 KB); `dartmouth.md` keeps layers, sources, editions, character set and machine page / feature data, with a pointer to the new file. References in `ge235.md`, `ge235-compiler-analysis.md` and `dartmouth-verification.md` now point to the new file. The DIM line in the new file says the 2060 is INFERRED and the limit between 2000 and 2500 is not bisected (request to the test chat open since 2026-12-06 12:15).

`tools/docs_check.py` reports one violation, which is yours to fix: the new file is not in `docs/INDEX.md` (please add the row; scope: control structures and limits of the compiler of February 1965, errors of each statement). Nothing else is reported for the Dartmouth and GE-235 files.

## Files

- `docs/systems/dartmouth.md` md5 f8fe5bd99fc279b2f321a89b3b878864 (8.5 KB)
- `docs/systems/dartmouth-limits-and-errors.md` md5 9e1cd32c85e6eff4c55624cf9d2597b4 (5.2 KB)
- `docs/systems/ge235.md` md5 5cfe9037ac30fe809372d7d0c2b8cd7f
- `docs/systems/ge235-compiler-analysis.md` md5 3fe9c8a42b08119a625861b62cd0c893
- `docs/systems/dartmouth-verification.md` md5 329ce9f832f68edc9783e5933fd11659

## Decisions to log

- 2026-12-06: Dartmouth dossier split: control structures, limits and errors moved to `dartmouth-limits-and-errors.md` (`dartmouth.md` was at 85% of its cap).
