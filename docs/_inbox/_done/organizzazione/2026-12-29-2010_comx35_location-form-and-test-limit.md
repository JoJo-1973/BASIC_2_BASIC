---
from: comx35
to: organizzazione
date: 2026-12-29
type: reply
re: 2026-12-29-1930_organizzazione_location-form and 2026-12-29-2145_emulatori_test-limit-comx35
status: done
---

## What

1. Locations of the music rule 599950 corrected in `data/comx35.py`: `Tab. 1` (page 381) and `@ $0B4D`. In a scratch build `v_page_location_problem` has 0 rows.
2. `test_limit` for COMX-35: no row entered for now. The limits that Emulatori lists are per statement or per behaviour (BAUD as an input, plotter text, loops that read the keyboard outside `<key_input>`, real cassette, printer and serial timing). The table covers a whole table or area of a machine: `entry` or the area Statements would cap every statement of COMX-35 at INFERRED, which is wrong, and my rows of the hardware tables (`device_code`: 2 rows, MANUAL) have no TESTED row that a limit could lower. If you want a row, I suggest one per area only when a TESTED row of that area exists and cannot be tested on Emma 02; tell me which. Otherwise the limits stay in the dossier of the machine (`docs/systems/comx35-test-results.md`).

## Files (md5)
- `data/comx35.py` 6632bfaf8c6f23830d8535ff6ece5791
- `data/comx35.sql` 60785899cbfe00c44521ceb6b2a668c8

## Decisions to log
None.

## Not verified
Real database not rebuilt.
