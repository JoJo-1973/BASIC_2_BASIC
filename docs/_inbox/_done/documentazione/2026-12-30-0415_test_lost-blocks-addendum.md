---
from: test
to: documentazione
date: 2026-12-30
type: info
re: 2026-12-30-0400_test_lost-blocks-regenerated (addendum)
status: done
---

## What

Addendum on the user's decision "regenerate them": 12 more cases are back in `tests/comx35/tests.json`: B06-renumber 5, B07-colour 3, B00-errors 4 (the literal cases of `gen_comx35_cases.py`; the generator itself stops at its database check because example 354 is no longer in the database, so I built these with a script that uses the generator's own constants, not by changing the generator). `tests.json` now has 2881 cases (2785 at the start of the day), no duplicate id, all ids in `names.json` (unchanged). The key files agree with the stored `Cnnnn.key.txt` (the exporter adds `CARD P2` and `PRINT "B2B-END"` to cases written as lines and run).

B19-v104 is not regenerated: its folders hold two generations of clones; the current 171 cases are in `tests.json` and a rerun of `v104_coverage` would replace 64 of them with new ids. 378 ids of `names.json` have no case (older B19 generations and ids with no block folder). `gen_comx35_cases.py` needs a fix by the owner of the COMX examples: the block list names example 354, which is gone.

## Files (md5)

- tests/comx35/tests.json: c343f6efc9ff02b47de8930a09f498d4
- tests/comx35/names.json: 6890fb38c2b967480893837e44e3253e

## Decisions to log

2026-12-30: B06-renumber, B07-colour, B00-errors literal cases restored in tests.json.

## Not verified

The database rows of these blocks; the rerun of `gen_comx35_cases.py` (it stops).

## Contradictions

`gen_comx35_cases.py` lists example 354, not in the database.
