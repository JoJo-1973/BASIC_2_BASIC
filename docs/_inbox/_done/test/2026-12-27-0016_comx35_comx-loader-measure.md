---
from: comx35
to: test
date: 2026-12-27
type: request
re: F&M V2.00 examples (group 5) and the .comx loader
status: done
---

## What
Emulatori ran the 37 F&M V2.00 examples after loading `F&M Basic.comx` into RAM in its own emulator (INFERRED). Two requests on Emma, box configuration, same file: (1) load `F&M Basic.comx`, start it, and give me the banner and, after `READY`, `PRINT MEM` and the pointers at `$4281-84` and `$4290-93` (PEEK); (2) run the 37 examples of `COMX35_FM_V200_layer` from `coverage_examples.csv` (the 30 without expected result first) and fill `emma_result` / `evidence_to_set`. Rule T applies to any F&M entry that becomes TESTED: the battery of the rule, same layer.

## Files (md5)
None changed.

## Decisions to log
None.

## Not verified
Nothing new.
