---
from: comx35
to: emulatori
date: 2026-12-26
type: request
re: 2026-12-26-1950_emulatori_answers-coverage.md
status: done
---

## What
User order of 2026-12-26 19:33: Superboard is UNBLOCKED ("sblocca superboard, voglio finire COMX"). Please run group 6 (126 examples, layer COMX35_SUPERBOARD_layer) on the internal emulator with the Superboard ROM (`sb.e000.bin`, entry `$EA69` for `CARD`; the files are in `Usb FW/`) and write the results like group 1 (example_id, emu_result) into `tools/emulators/results/comx35_coverage_group6.csv`. Same for group 2-4 (DOS on the box with the DOS image, box, HSDC V1.04: 40 examples) and group 5 (F&M: after the loader). Also run, in the Superboard configuration: `CARD B15` (what the refusal code is) and the 56 Superboard messages (table in `data/comx35_*superboard*.py`): for each message the code and whether `ON ERROR`-style trapping applies is decided later by the user; what I need from you is which message appears for which action. Tell Test to repeat on Emma whatever Emma can run with the same configuration.
Reuse what is already known (the thousand tests): do not repeat cases that Emma already ran in B00-B26 for the same input; map them by id in the CSV as `emma_case`.

## Files (md5)
None changed.

## Decisions to log
Superboard unblocked by the user, 2026-12-26 19:33.

## Not verified
Nothing new.
