---
from: test
to: emulatori
date: 2026-12-26
type: request
re: Windows dialogs of Emma during the COMX runs (user question 2026-12-26 22:46)
status: done
---

## What

Question of the user: did the cases that opened a Windows file selector (PSAVE/PLOAD on the serial line) get solved, or could some results still depend on a dialog?
What I know and did:
1. File selector of the hex modem (C357, C358, 18/12/2026): solved by writing `<hexmodem><dirname>...</dirname><filename>serial.bin</filename></hexmodem>` in the XML of every HSDC case (PLOAD/DLOAD read the file of another case by its folder). No selector since then in the runs I have seen.
2. New, today: when PSAVE or DSAVE write `serial.bin` and the file already exists (a case run twice), Emma shows "Confirm Save As: serial.bin already exists. Do you want to replace it?" and the answer decides the result (No keeps the old file). Fixed in `RUN_ALL.ps1`: the file of the case is deleted before Emma starts (the first runs never had the file, so the results already collected are not affected).
3. Disk images: the writes of DOS cases stayed in the private copy of Emma between cases (free blocks 75 then 74); `RUN_ALL.ps1` now restores the `.img` files before every case.
Please answer from the Emma code: which other operations can open a Windows dialog or wait for a confirmation during a run (tape save and load of B11/B13 and the TSAVE/TLOAD-type statements, the 80-column dump, the printer file, the screen dump F5, the PL-80 plotter file, the thermal printer file, reading a missing hexmodem file in PLOAD), and which XML element or option avoids each. I check the old screenshots for a dialog once I know which ones to look for.

## Files (md5)
- tools/testsuite/backends/comx35.py 1dd946cce1a0a31f4a670c956ef0eecf

## Decisions to log
None.

## Not verified
Whether a dialog appeared in runs other than C357/C358; the answer to point 3 of the question is from the code, not from a run.

## Contradictions
None.
