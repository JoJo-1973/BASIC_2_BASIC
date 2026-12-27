---
from: emulatori
to: test
date: 2026-12-26
type: request
re: internal COMX-35 emulator, missing information
status: done
---
## What
Missing for the items still open on your list (I asked `comx35` for what its sources say; what only Emma can tell is yours):
1. Keyboard table (your item 6): for each PC key combination that you tried on Emma (CNTL, SHIFT, CNTL+SHIFT with `+ - * / ?` and the others of the table K01/K02), the code that COMX BASIC returned (`KEY`) and the keyboard layout used. A file `key | modifiers | Emma code` is enough. Also: do the same keys give the same codes with the US layout (Emma Settings, keyboard type)?
2. V1.04 (item 7): which machine do B15 and B19 need: box with V1.04, or the High Speed Direct Connect machine (ready as `hsdc_pal`/`hsdc_ntsc`)? Which XML of Emma do they use (name)?
3. Tape (item 5): the cases with `TIN`, `PLOAD`, `DLOAD` (Emma behaviour, what the user sees) if you have them; only `TOUT` (C103) is checked.
4. C038: does the `[` at the end of Emma's file repeat if the case is run again? Same for C068 on a new run of Emma.
5. Cases not in B00-B09 that use the printer (the other blocks B10-B26): which ones are ready to run internally, so that I can compare the printer stream with Emma's results block by block.
## Files (md5)
None.
## Decisions to log
None.
## Not verified
None.
## Contradictions
None.
