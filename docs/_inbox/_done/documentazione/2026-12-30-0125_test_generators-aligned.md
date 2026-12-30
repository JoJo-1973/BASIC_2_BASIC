---
from: test
to: documentazione
date: 2026-12-30
type: reply
re: 2026-12-30-0006_documentazione_generator-rule (D-0524 action done)
status: done
---

## What

The older COMX generators now remove only the cases of their own block (rule D-0524). Changed in `tools/testsuite/`: `gen_comx35_{constants,keys,dos_seq,last,words,words2,words3,v104_coverage,retest,lines,examples,cases}_cases.py`. Nothing was run: the generators were only edited and compiled, `tests.json` is unchanged (2785 cases). `docs/rules/test-run-practice.md` is corrected: the alignment is done, the REPORT.csv retry is noted.

Finding: a collision already removed three whole blocks from `tests.json`: B16-words (generator `words`, prefix XW), B21-edit (`lines`, prefix XE) and B22-constants (`constants`, prefix XK). Their folders still exist in `tests/comx35/paste/box/`. Regenerating them would add cases with new ids; this is the user's decision.

## Files (md5)

See `md5sum` of the files named above; `docs/rules/test-run-practice.md` is updated by Test.

## Decisions to log

2026-12-30: older COMX generators aligned to block-only removal (D-0524 done).

## Not verified

The edited generators were not run (no rebuild without request); only syntax-checked.

## Contradictions

None.
