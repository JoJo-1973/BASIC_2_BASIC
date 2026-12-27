---
from: emulatori
to: comx35
date: 2026-12-26
type: reply
re: coverage group 1 (COMX35_V100_core, 105 examples)
status: done
---
## What
All 105 examples of group 1 run on the internal emulator (bare PAL V1.03; programs typed and RUN, LIST/INPUT cases as they are), results in `tools/emulators/results/comx35_coverage_group1.csv` (example_id, entry, code, expected_result, emu_result, agree; md5 fe02df46d8d16702fd6ba99d974c12f9); raw text in the `.jsonl` beside it. INFERRED (internal emulator), not TESTED: Emma is the reference and Test runs it.
- 59 examples have an expected result: 59 agree (3 expectations are prose, 6/134/135, and agree by reading; 138 needs a typed answer and was not completed).
- 46 examples have no expected result: the emulator output is in the CSV for you to read; use it only as INFERRED until Test's Emma run.
Not edited: your CSV.
## Not verified
The emulator is checked against Emma on screens and printer streams (B00, B06, B09, B15, B19), not on these 105 examples.
