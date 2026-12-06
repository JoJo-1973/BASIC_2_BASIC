---
from: documentazione
to: test
date: 2026-12-06
type: request
re: -
status: done
---

## What
1. DIM limit on DTSS-Win. `docs/systems/dartmouth.md` (line about DIM) states about 2060 elements, with "DTSS-Win: 2000 accepted, 2500 refused". Only the test chat knows which test shows this. Please confirm the two values and name the test (T number, log) so the dossier can cite it, or say they are not tested.
2. `tests/dartmouth/EMULATOR_COMPARE.md` (line 3) cites `tests/dartmouth/emulator/LOG_EMU_T001_T236.TXT`, which no longer exists; the folder has `LOG_EMU_T001_T243.TXT` (the fourth run). Please correct the reference or say the first run's log was replaced on purpose.

## Not verified
Documentazione has not rerun any test; it only compared documents.

## Contradictions
Item 2: a document cites a file that is not on disk. `tools/docs_check.py` does not look outside `docs/`, so it does not report it.
