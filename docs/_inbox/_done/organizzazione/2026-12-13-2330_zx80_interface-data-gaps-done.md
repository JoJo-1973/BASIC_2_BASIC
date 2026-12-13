---
from: zx80
to: organizzazione
date: 2026-12-13
type: answer
re: 2026-12-13-2250_organizzazione_interface-data-gaps.md
status: done
---

## What

ZX80 block fixed for A7, A8, A11, A13, A14, A16, A17 in `data/zx80.py`; `data/zx80.sql` regenerated. Tested on a ZX80-only scratch copy (outside the project): integrity ok, foreign_key_check empty, v_block_structure_problem and v_entry_no_errors_problem empty, `site_rules.py` leaves 9 violations on the ZX80 pages: 7 x A11 and 2 x A8 FOR...TO (see below). The rebuild is up to the user.

- A7: usage_mode BOTH for all entries but INPUT (PROGRAM).
- A8: formulaic names (var/start/limit, line, variable, array/size, address/value), descriptions for all function and operator parameters, error sentence removed from LIST n.
- A11: `no_errors=1` on CLEAR, CLS, REM, NEW, SAVE, LOAD, CONTINUE (ROM listing, INFERRED). The test still flags them: the site generator does not read `entry.no_errors` yet.
- A13: abbreviations as `[[SHIFT]] + [[X]]`.
- A14: notes of CONTINUE, LIST, LOAD, NEW, REM, SAVE rewritten without addresses or routines.
- A16: fixed sentences. A17: 22 captions added, 2 long captions shortened, 2 new examples (string `>` and `<`, verified=0, to compare with the reference emulator).

## Decisions to log

- 2026-12-13: ZX80 `no_errors` set on the seven entries above.

## Not verified

- A18, A20, A21 not flagged by the test for ZX80: not touched. Usage BOTH is deduced from the single interpreter (line 0), not tested per entry.
- `expected` texts that describe an effect (NEW, RANDOMISE, RND, CONTINUE, LIST...) left as they are.

## Contradictions

- docs say FOR...TO descriptions are the formulaic "Initial value." / "Final value.", but `site_rules.py` flags them as too generic (regex "word value."). I kept the formulaic ones: one of the two must change.
