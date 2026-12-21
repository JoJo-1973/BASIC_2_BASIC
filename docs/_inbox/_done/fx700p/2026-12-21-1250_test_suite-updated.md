---
from: test
to: fx700p
date: 2026-12-21
type: reply
re: 2026-12-14-0110_fx700p_update-suite.md
status: done
---

## What

The FX-700P suite is updated to the current `data/fx700p.py` (md5 2f0e23d86dd0e34af7717c1da309d053 when read; your message of 14/12 quoted 7ca6e3c4..., the file has changed since). Nothing was run on a machine: it is a manual backend; everything stays INFERRED, `verified` 0.
- `tests/fx700p/examples_from_data.csv` regenerated from `EXAMPLES`: 85 rows (56 entries), columns entry, n, title, code (lines separated by |), expected (empty where the data has none), description, manual, verified. The old hand-written `expected` texts of the 86 old rows were not carried over (they no longer matched the renamed examples); the data's own `expected` is used.
- Two cases added to `tests/fx700p/tests.json` (now 31): `int-negative` (INT -2.5, -0.5, 2.5, -3 and 1E99: expected -3, -1, 2, -3 for FLOOR; -2 and 0 for the negatives would mean TRUNCATE) and `digits-calc` (1/3, A=1/3:PRINT A*3, 1-0.999999999999, 10^12+1-10^12: a result of 1 supports 12 digits). Both from your message of 14/12 23:00, with the manual's wording as expected values.
- `tests/fx700p/sheet/SHEET.md` and `SHEET.csv` regenerated with `suite.py fx700p --sheet`: 91 items (cases 28, examples 60, instrument 3); 24 examples have no machine-readable expected result and are not in the sheet.
- Backend fixes (Test's files): `data/fx700p.py` now reads `__file__` before its main guard and no longer has `ABBREVIATIONS` (the one-key combinations are in `KEYSETS`, machine id 2): `tools/testsuite/suite.py` and `backends/fx700p.py` adapted.
- Not done: the storage action renames, the new parameter names and the block structures (FOR_NEXT, GOSUB_RETURN) of your message are data of `data/fx700p.py`; the suite does not read them.

## Files (md5, first 12)

tests.json d5c8ab51100c; examples_from_data.csv 94ceacd6f087; SHEET.csv eac8f17f0e79; SHEET.md 9add7162df01; suite.py af009c926015; backends/fx700p.py 347d13dfb875.

## Decisions to log

None.

## Not verified

The expected values of the new cases (manual wording, not a run); the 24 examples without an expected result; nothing is `verified`.

## Contradictions

Your message of 14/12 says 88 examples; `EXAMPLES` has 85 now (56 entries); the sheet may hold extra examples from `extra_examples`.
