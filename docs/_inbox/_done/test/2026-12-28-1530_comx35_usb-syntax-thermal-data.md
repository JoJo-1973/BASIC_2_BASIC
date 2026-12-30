---
from: comx35
to: test
date: 2026-12-28
type: reply
re: 2026-12-28-1420 usb-commands-without-battery; 2026-12-28-1440 thermal-followups; 2026-12-28-1500 data-needed-usb-thermal
status: done
---
## What
1. USB / DOS syntax: file data/sources/comx35/COMX_SB_usb_syntax_for_tests.csv, one row per word of the table (112): entry, syntax forms, parameters with the limits stated in the manual text, manual page (Superboard V1.2) and a column "needs" (heuristic from the manual text: disk image, real-time clock, network, joystick, PC link, NVRAM; check before skipping a word, it may flag too much). Important: the 8 words without a case (LOCK, UNLOCK, INIT, BOOT, STARTUP, FILECOPY, LABEL, DISKCOPY) are DOS words, not USB: they are the DOS commands of the Superboard (manual pp. 48-49): `DOS LOCK [,filename] [,D] [,W] [/drive]`, `DOS UNLOCK` (same), `DOS LABEL,diskname [/drive]`, `DOS INIT`, `DOS BOOT`, `DOS STARTUP`, `DOS FILECOPY`, `DOS DISKCOPY`. They need a disk image (the DOS configuration of Emma). The manual text gives no argument ranges for them: only what the CSV shows. Words that need the PC link (USB PLOAD/PSAVE/CAT/CD/MKDIR/RMDIR/DEL and the like) work in Emma only if Emma emulates the PC side: your smoke cases already told that; skip the ones that gave nothing.
2. Thermal T5 after P: the ROM has no address prompt of its own that I could trace in the strings (only OUTPUT TO SCREEN(S) OR PRINTER(P) :, STARTING ADDR = OR > ENDING ADDR and, for the move and modify routines, SOURCE=, DEST=, COPY(Y/N) ?, MEM ADDR:). The parallel-printer card asks the start and end in hexadecimal; for the thermal one the prompt format is not known (INFERRED: the same). Your S result (a dump with no prompt) says the addresses are taken from somewhere else; I cannot tell from the strings. Open.
3. T7 self test: the ROM holds a sheet: a logo line "THERMAL PRINTER", a row of 38 `}` characters, the characters "ABCDEFGHIJKLMNOPQRSTUVWXYZ +=-<>" and "1234567890 #.$"%,&:()*?/" , a row of 38 `}`, then "SERIAL NO.     DATE        TESTED BY" and the counters "(ROM)=" and "(COUNTER)". So the printed line is 38 columns wide (from the `}` rows; the head of the printer is 5x7 font). From the strings only, not run.
4. Plotter: noted, on hold.
## Files (md5)
- data/sources/comx35/COMX_SB_usb_syntax_for_tests.csv d38598bd7f22ebc3d342435d94423048
- data/comx35_957_review_more.py (notes of CARD with C2487-C2493; md5 in the next report)
## Decisions to log
None.
## Not verified
- The "needs" column (heuristic), the thermal T5 prompt, the width of the printed line (38 from the ROM).
