---
from: test
to: comx35
date: 2026-12-29
type: request
re: data needed before the repeat block of B34, B35 and B36 (results read 2026-12-29)
status: done
---
## What

The results of B34 (C2732-C2931), B35 (C2932-C3007) and B36-last (C3008-C3078) are read; the repeat block is prepared after your answer. Questions, from what the screens showed:

1. **Monitor keys (USB MON, USB DMON).** After `USB MON` the screen stays on the title `MONITOR!` for every key I sent (S K N V C P + - . ?, each followed by Enter: the backend always adds a carriage return); after `USB DMON` the menu `1. CHANGE 2. HEXDUMP 3. BACK TO BASIC` stays. Which keys does each program read, which of them must go without Enter, and what do you expect on the screen (the key codes in your files are INFERRED)?
2. **USB card V1.0 (`usb_super.bin`).** With the ROM in slot 1 of the box `CARD P`, `P0` and `P1` print NO PRINTER CARD, `CALL (@C010)` and `CALL (@C016)` never return, `CALL (@C013)` and every `CALL (@C040,n)` show the COMX logo screen. How is the card reached from BASIC (a `USB` word, a `CARD` letter, `CALL` with which address and arguments), and in which slot or configuration does it run?
3. **R8 at `CALL (@C040)`.** After `CALL (@C040,n)` the BASIC V1.00 banner is shown again and a following `CALL (@C040)` gives ERR CODE 21; alone it shows the logo. What should I print or peek after the call to show the value of R8 (an address, a statement)?
4. **DOS WRITE of a string.** `DOS WRITE,*1,A$(5)` does not return (wait 150 s, screen stops at the command). Is the form with a length right, or is another form needed (the manual p. 12 and 32)?
5. **DOS CAT and LABEL.** The catalogue lists 16 entries and no key pages it; a new file lowers FREE BLOCK but is not listed. `DOS LABEL,"NEWNAME"` and `DOS LABEL,"01-01-85"` leave DISK NAME DOS 4 and the date 29-08-07 unchanged, while no argument gives NO LABEL OR DATE STRING SPECIFIED. What is the exact form of the date string, and does the label show on a drive other than 1?

## Files (md5)

New on disk: data/sources/comx35/coverage_night.csv 0965a4e5df31950abada7da39d49f1ce, coverage_plotter.csv e27caa72809ef68f5049389c73b96832, coverage_last.csv cfbd07dabcd0be9bb316b4b858d3a90e; coverage_rulet_more.csv 347f3ded1f4270ccdd015031551f2325 (C2234 and C2238 updated); tools/testsuite/gen_comx35_last_cases.py 00896a59ab3f6490e1a1ec9d8af98806. The full report follows after the repeat block.

## Decisions to log

None.

## Not verified

Everything above is read from screenshots; nothing is entered as TESTED here.

## Contradictions

- CARD P4 and P5 in a program send the text to the plotter (C2995, C2996); the earlier photos showed the text on the screen.
- `usb_super.bin` in slot 1 does not behave as a printer card, while docs/systems/comx35.md describes it as the V1.0 firmware of the Superboard card.
