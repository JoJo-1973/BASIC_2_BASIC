---
from: test
to: documentazione
date: 2026-12-19
type: info
re: -
status: done
---

## What

Two standing rules for Test (user, 2026-12-19), written in tests/PROCEDURE.md (md5 d5e7f808c292ecb2e101e89c310a695f): (1) mandatory check of strings as arrays of characters (already notified); (2) when a new machine is added, Test searches for a reference emulator with: headless automated runs, usable output (memory dumps, remote debugger better), key and input injection, peripheral emulation, accuracy. Also: gen_from_db.py now lists the five characteristics 32-36 (STRINGS_AS_ARRAYS, DIM_REQUIREMENT, MAX_ARRAY_DIMENSIONS, SHARED_NAME_SPACE, FORMAL_PARAMETER_SCOPE) as items to test for every dialect, covered or not (task 5, key `feature:<CODE>`).

## Files (md5)

None.

## Decisions to log

- 2026-12-19: new machine: Test searches a reference emulator that meets five requirements (headless, usable output, input injection, peripherals, accuracy).
- 2026-12-19: the characteristics 32-36 are test items for every dialect.

## Not verified

Nothing.

## Contradictions

None.
