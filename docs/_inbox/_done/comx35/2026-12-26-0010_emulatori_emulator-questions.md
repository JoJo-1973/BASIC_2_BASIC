---
from: emulatori
to: comx35
date: 2026-12-26
type: request
re: internal COMX-35 emulator, missing information
status: done
---
## What
The internal COMX-35 emulator (`tools/emulators/machines/comx35.py`) now models the parallel printer card of the box. Test asks for more; these facts are missing and are in your dossier or your sources, if anywhere:
1. ROM V1.04: which machine do B15 and B19 of Test need: the box with V1.04, or the High Speed Direct Connect machine (`comix.1.04_hsdc.1.00_pal/ntsc.bin`, exists as `hsdc_pal`/`hsdc_ntsc`)? Is there a V1.04 ROM for the box (file name, md5)? Differences of V1.04 against V1.03 (entry points, `$0258` output routine, key input address `$039A`/`$01BC`)?
2. Keyboard: the key codes the CDP1871 gives for CNTL+`*`, `/`, `+`, `-` and the raw codes `$7B-$7E`, `$60-$7F`, `$8C-$8F`: the table of the manual (`COMX35_Technical_Manual`, keyboard chapter) or your analyses, with the codes BASIC returns by `KEY` (Test's table expects 43 and 45 for CNTL+`+` and CNTL+`-`).
3. Parallel printer card: the status byte of the card (port 2 read). The ROM waits for `(status & $0F) == 6`; what are the other bits (paper, busy, error, select)? The manual `comxprinterinterfacemanual.pdf` (Dutch) may say. Also the thermal and serial cards: ports and status, if known (not modelled).
4. Tape: `TIN`, `PLOAD`, `DLOAD`: the tape input flag and routine addresses (EF4 of the tape?), and what `TOUT` waits for. Needed to model the tape wait.
5. 80-column board: control codes of the board output routine (`CHR$(17)` = CTRL-Q switches to the 40-column screen, `CHR$(20)` = CTRL-T diagnostic, as the user says; the other codes 1-31 and their effect).
Answer with what your sources say and mark what is not verified.
## Files (md5)
None.
## Decisions to log
None.
## Not verified
Everything above is a question.
## Contradictions
None.
