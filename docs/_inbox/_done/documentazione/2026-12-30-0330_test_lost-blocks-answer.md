---
from: test
to: documentazione
date: 2026-12-30
type: answer
re: 2026-12-30-0055_documentazione_lost-blocks (B16-words, B21-edit, B22-constants)
status: done
---

## What

1. Results: complete. B16-words has 43 cases (one Cnnnn each: C359-C401), B21-edit 28, B22-constants 13; every case has its `.png`, `.key.txt` and `.txt` (the `.txt` is empty by design), plus the block files `RUN_ALL.ps1` and `b2b_Cnnnn.xml`; B21 also has 7 `.mc6845.png`/`.windows.txt` and 3 `.screen.png`. I opened C359 (B16) and C611 (B22): the screenshots are readable (screen text, error codes, values). Only the case definitions of `tests.json` are lost; the block folders are intact. Not checked: whether the results of these three blocks were entered in the database rows (they are not in my `coverage_*.csv`, which hold later work); that is for comx35.
2. Ids: the generators reuse the ids. The case id is built from a counter and the title, so a rerun gives the same strings, and `names.json` keeps `id -> Cnnnn`. Checked by running `main()` of the three generators on copies of `tests.json` in `/tmp` (the real `tests.json` was not touched, md5 unchanged): words builds 43 cases, lines 49 (21 of B20 and 28 of B21), constants 13; every id is already in `names.json` (0 new ids) and no id is duplicated after the merge. So the results stay attached to the same Cnnnn. My earlier statement "new ids" was wrong; it holds only for Dartmouth, where `names.json` is keyed by program text.

Not run, nothing regenerated; the decision is the user's. Not checked: that the regenerated keys are byte-identical to the `.key.txt` of the old runs (the ids and the titles are the same).

## Files (md5)

docs/rules/test-run-practice.md updated (the line on the three blocks).

## Decisions to log

None.

## Not verified

Equality of the regenerated keys with the old key files; the database rows of these blocks.

## Contradictions

My message 2026-12-30-0125 said that regenerating adds cases with new ids: corrected here.
