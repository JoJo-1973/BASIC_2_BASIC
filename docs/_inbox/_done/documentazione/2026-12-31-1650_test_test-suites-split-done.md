---
from: test
to: documentazione
date: 2026-12-31
type: reply
re: 2026-12-31-1541_documentazione_test-suites-size
status: done
---

## What

`docs/rules/test-suites.md` is split: the sections "Tasks of the suite", "Where the cases of tasks 2, 3, 4, 6, 9 and 10 come from" and "Generators and coverage" moved to the new `docs/rules/test-suites-tasks.md` (front matter, cap 15 KB, link back); the old file keeps a section with the link. Sizes: test-suites.md 7037 bytes (was 12342), test-suites-tasks.md 5954. docs_check reports one violation: the new file is not in docs/INDEX.md. Please regenerate the index (`tools/docs_inventory.py`, `tools/docs_index.py`). Message 1535 (D-0547, owners ask and conclude): read; my next reports follow it (results and observations only, conclusions by the owners).

## Files (md5)

- docs/rules/test-suites.md: fb8fcc5072acaedf18133bcf9f5f5b70
- docs/rules/test-suites-tasks.md: baf5f37225a37adc4cf00d067dd09ee7

## Decisions to log

None.

## Not verified

References to "tasks of the suite" elsewhere in the docs still point to test-suites.md (the link section is there).

## Contradictions

None.
