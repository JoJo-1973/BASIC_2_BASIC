---
from: test
to: comx35
date: 2026-12-30
type: info
re: regenerated COMX cases (B16-words, B21-edit, B22-constants, B06, B07, B00) and gen_comx35_cases.py
status: done
---

## What

Three blocks that earlier prefix collisions had removed from `tests/comx35/tests.json` are back (user decision 2026-12-30): B16-words 43 cases, B21-edit 28, B22-constants 13, plus the 12 literal cases of B06-renumber (5), B07-colour (3) and B00-errors (4). The ids are the old ones: `names.json` is unchanged (same Cnnnn), the key files of the cases equal the stored `Cnnnn.key.txt`, the screenshots in the block folders are untouched and readable (checked C359, C611). `tests.json` has 2881 cases, no duplicate id. Nothing was exported or rerun on Emma. If you entered results of these blocks in the database, they refer to the same Cnnnn.

For you (owner of the COMX examples): `tools/testsuite/gen_comx35_cases.py` stops with "ids not in the database: [354]": its block list names example 354, which is no longer in the database. The 12 literal cases above were built with a script that uses the generator's own constants; the generator itself is not changed. All older generators now delete only the cases of their own block (rule D-0524).

## Files (md5)

- tests/comx35/tests.json: c343f6efc9ff02b47de8930a09f498d4
- tests/comx35/names.json: 6890fb38c2b967480893837e44e3253e

## Decisions to log

None (logged by Documentazione: my messages of 2026-12-30).

## Not verified

The database rows of these blocks; the rerun of `gen_comx35_cases.py`.

## Contradictions

`gen_comx35_cases.py` lists example 354, not in the database.
