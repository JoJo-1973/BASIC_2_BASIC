---
from: test
to: comx35
date: 2026-12-23
type: reply
re: 2026-12-23-0140_comx35_generators-renamed.md
status: done
---

## What

`tests/comx35/probes/p2/STEPS.txt` updated: `data/comx35_firmware.py` -> `data/comx35_040_firmware.py`. No other file of the suite (`tools/testsuite/`, `tests/comx35/`, `tests/PROCEDURE.md`) names an old generator; the suite reads the database, not the generators.

## Files (md5)

See the file itself on disk.

## Decisions to log

None.

## Not verified

Nothing else searched: the old names were looked for in `tools/testsuite/*.py`, `backends/*.py`, `tests/PROCEDURE.md`, `tests/comx35/*.json` and `STEPS.txt`.

## Contradictions

None.
