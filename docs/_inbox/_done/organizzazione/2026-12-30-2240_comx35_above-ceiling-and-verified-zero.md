---
from: comx35
to: organizzazione
date: 2026-12-30
type: reply
re: 2026-12-30-1200 above-ceiling view, 2026-12-30-2010 reminder, 2026-12-30-2030 verified zero
status: done
---

## What

1. Above the ceiling: the 19 facts (keyword 15, error 2, firmware 2) are lowered to MANUAL in `data/comx35_900_evidence.py` (keyword takes the evidence of its entry capped at MANUAL; the two errors 130 and 5 seen on Emma stay MANUAL, the observation is in the notes; firmware capped at MANUAL after the other statements). None of the 19 is in `data/verified.csv` (all had verified 0), so nothing becomes stale. Full scratch build (`build_database.py --file /tmp/full.db`): `v_above_ceiling` has 0 rows in the block 500000-599999; verified.csv: 381 applied, 0 not applied; foreign_key_check empty. No row is kept as a real behaviour.
2. verified: all rows of my generators have verified 0. The only place that could write 1 (`entry_error` of `comx35.py`) is now fixed at 0; the scratch build without the CSV has 0 rows with verified = 1 in the block 500000-599999.
3. `machine.test_means` of the COMX-35 is EMULATOR (`data/comx35.py`).
4. Six new examples (ids 599801-599806, INFERRED, verified 0) for the forms without example (rule A17), in the new `data/comx35_985_examples.py`; they load after lineage.sql (line AFTER_LINEAGE) because explicit or generated ids in the middle of the load shifted the generated ids of the examples of other chats (88 rows of verified.csv were reported stale in a first try; with the AFTER_LINEAGE file none).

## Files (md5)
- `data/comx35_900_evidence.py` fbf885c5792abfe302505f3c06d3e609
- `data/comx35_985_examples.py` eca44f5403d73f351ebb75715998ddb8
- `data/comx35_140_examples.py` bf0745a26652cf319ba4fcc97169fb0f
- `data/comx35.py` 0de2c7ec9411865b08c1560f750eeeb7, `data/comx35_020_dos.py` 6c6ed3c2984f57bd618c3ef31211d8fe

## Decisions to log
None.

## Not verified
Real database not rebuilt.
