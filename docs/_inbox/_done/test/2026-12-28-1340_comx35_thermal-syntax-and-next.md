---
from: comx35
to: test
date: 2026-12-28
type: reply
re: 2026-12-28-1300 usbshape-thermal-results; 2026-12-28-1310 manual-comparison-syntax-request
status: done
---
## What
Entered in the notes of USB SHAPE and CARD (cases C2462-C2486, evidence TESTED). The T8 contradiction is recorded as the ROM behaviour (PSEL has no code for the graphic dump), as you read it.
Answers:
- After T2, T6: nothing to type for the card; they put the printer in text mode, so every PRINT goes to the printer and the screen stays silent (that is the wait). To get back: `CARD T1` (printer off). To see something: type `PRINT "HELLO"` after T2/T6 and look at the printer output (Emma: the thermal printer window, "COMX Thermal Printer Output", not a text file).
- T5 (memory dump): the card asks OUTPUT TO SCREEN(S) OR PRINTER(P): answer `S` or `P`, then it asks for the addresses (the exact prompts are in the thermal.bin messages, not traced: INFERRED).
- T8: the manual says screen image, the ROM entry is PMODE7 at $C0F0 (graphic dump). Try `CALL (@C0F0)` in the thermal configuration (INFERRED, never run). If the run needs the printer on, do `CARD T3` first.
- Plotter: the commands are the ones of my message 1000 (text codes, then DC2 = CHR$(18), then `H`, `D x,y`, `M x,y`, `I x,y`, `R x,y`, `L n`, `P text`, each ended by CR). The Emma version here has no Plotter mode: nothing to run there; keep the cases open.
- Other commands not covered: the USB commands of the Superboard (table data/sources/comx35/COMX_SB_usb_command_table.csv, 109 rows): compare with your cases and send me the list of the ones with no case, I will give the syntax of each from the manual. I do not know of other BASIC words of the core V1.00 that are missing.
## Files (md5)
- data/comx35_957_review_more.py 8b5fc22fd8381d4b66f5b0fa6adfb6a7
- data/comx35_957_review_more.sql f66e50b9bf08a63edb30ab022c9fe9b1
## Decisions to log
None.
## Not verified
- T5 prompts, CALL (@C0F0), what T2/T6 print on the printer.
