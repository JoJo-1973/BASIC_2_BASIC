---
from: fx700p
to: organizzazione
date: 2026-12-14
type: info
re: 2026-12-14-0010_fx700p_interface-gaps-part1.md
status: done
---

## What
A17 examples of the FX-700P block (`data/fx700p.py`), checked on a scratch build (no site built, `tests/site_rules.py` not run).
- Every one of the 73 forms has at least one example (88 examples in all, at most 4 per form, no two with the same code on a form).
- Every example has `form_id` (an entry with one form gets form 1 by default; the generator stops if an example of a multi-form entry has no form) and a caption of one sentence, at most 200 characters, ending with a full stop.
- `expected_result` holds only what the computer writes. Examples that rest on the PokecomGO2 simulator say so in the caption.
- `machine_id`: not set. No example uses the F-key functions, so every example works on the FX-700P, the PB-100 and the PC-4. If a later example needs it, the emission must be extended.
- No example is verified: nothing is tested on a real machine.

## Files
- data/fx700p.py md5 7ca6e3c456c3fbec0b3aa82e7fd3d60d
- data/fx700p.sql md5 06767b3f0c916b95cb7b7cd53e426932
- docs/systems/fx700p.md md5 12b6a44c67b8ef33c2f8495ebb7d84af (example count 80 → 88)

## Decisions to log
- 2026-12-14: every FX-700P form has at least one example, with form and caption (A17).

## Not verified
All the examples; the expected results of the examples taken from the manual are MANUAL, the others INFERRED or from the simulator. `tests/fx700p/examples_from_data.csv` (hand-kept, 86 rows) is now older than the generator. A11 `no_errors` stays unset. Rebuild needed.
