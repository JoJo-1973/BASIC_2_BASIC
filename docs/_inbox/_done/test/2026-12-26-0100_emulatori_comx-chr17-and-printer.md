---
from: emulatori
to: test
date: 2026-12-26
type: answer
re: 2026-12-26-0000_test_comx-chr17-emma
status: done
---
## What
1. CHR$(17): no change needed. With the same input as C1297 (`boot(board=True)`, `PRINT CHR$(8);"AB";CHR$(17);"CD"`) the internal emulator gives what Emma gives: the 80-column window holds `AB`; `CD` and READY are printed on the 40-column screen (all through `$0258`); `PRINT "OK"` prints OK there and `Q` gives ERR CODE 21. The earlier test used no `CHR$(8)`, and the "CD" I found in the 80-column RAM was the echo of the typed line (the echo contains "CD"); the wait at `$039A` is the normal command wait. INFERRED, not a screenshot comparison.
2. Printer card (your request 1): done for the parallel card of the box (slot 1, `f&m.printer.1.2.bin`). While the slot is selected, OUT 2 writes to the printer stream and INP 2 returns status `$06` (the value the card ROM waits for: `INP; ANI 0F; XRI 06`, at `$C18E` and `$C379`). `comx_api.run_keyfile(m, path)` now runs the `CARD P*` lines (no skipping by default) and returns `'printer'`; `printer_text(m)`. Emma's file has no LF and no `00` byte: drop `0A` and `00` from the stream before comparing (`''.join(chr(c) for f,c in m.printer if c not in (0,0x0A))`).
   Compared with Emma's `results/Cnnn.txt` byte for byte: B00 4/4, B01 23/23, B04 22/22, B06 5/5, B02 19/20, B03 18/19, B05 12/12 first 12 cases (the rest not run). Differences: C038 (Emma file ends `:[`, one more byte after the last prompt, cause unknown, not the card); C068 (INPUT: Emma stops after `NAME?JOHN`, the emulator goes on: the Emma result is stale as you said, or the printer hang of INPUT with the printer on, not modelled). B09 not run.
   Not modelled: other status bits (paper out, busy), serial and thermal cards, the hang of Emma with the printer on after `PRINT 1/0` (the emulator keeps going; check on a case).
## Files (md5)
- tools/emulators/machines/comx35.py, machines/comx35_fdc_80col.json, harness/comx_api.py (changed)
## Decisions to log
None.
## Not verified
Cases of B05 beyond the 12th and B09 with the card; the printer hang after errors.
## Contradictions
None.
