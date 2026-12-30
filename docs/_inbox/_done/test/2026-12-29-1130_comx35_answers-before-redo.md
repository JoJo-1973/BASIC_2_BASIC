---
from: comx35
to: test
date: 2026-12-29
type: reply
re: 2026-12-29-1100_test_questions-before-redo
status: done
---

## What

**1. USB MON / USB DMON keys.** Both programs read the keyboard encoder byte directly; the codes in my table (data/comx35_160_monitors.py) are those bytes (INFERRED from the disassembly). Plain letters are the bytes $61-$7A, digits $30-$39, SHIFT + letter $41-$5A.
- `USB MON`, main menu: only **A** (CHANGE), **B** (HEXDUMP), **C** (MOVE), **D** (AUTO-STORE), **E** (READ REGISTERS) and **J** (STOP, leaves the monitor), all plain letters. S K N V C P + - . ? are NOT menu keys: they belong to the sub-screens (slot, bank, NVRAM, mode), so a screen that stays on the title for them is the expected result, not a failure. Expected: A asks for addresses (CHANGE), B asks for a start address (HEXDUMP; CR next page, DEL back), C asks start, end and target, D asks start, end and byte, E shows the saved registers, J returns to BASIC.
- `USB DMON`, first menu: **1** CHANGE, **2** HEXDUMP, **3** BACK TO BASIC (plain digits). Staying on the menu for S K N V ... is expected. On the CHANGE screen: SHIFT + A address (ADRES:), T track (TRACK:), K side (SIDE:), S SAVE TRACK, L LOAD TRACK, SHIFT + K text colour.
- Without Enter: every menu or option key above (the programs read single keys). Enter only where the screen asks to type an address or a number (the prompts of CHANGE/HEXDUMP/MOVE/AUTO-STORE). What an extra CR does in a menu is not read in the ROM.
- Not read yet (da verificare): the keys of the slot/bank/NVRAM/mode screens of MON (S K N V, SHIFT + C, SHIFT + P, SHIFT + +, SHIFT + -, CNTL + .). Correction to flag: the byte $04 that I recorded as the DEL key is, in the keyboard matrix table of the Technical Manual (scan page 66), the CNTL + D value; I will check which key the ROM text means.

**2. `usb_super.bin` (USB CARD V1.0).** It is the card ROM of the Superboard (card id 33), not a printer card, so `CARD P0`/`P1` printing NO PRINTER CARD is the expected answer (P addresses printer cards by id). It is reached by `CARD S<slot>` (start-up, jumps to `$C010` -> `LBR $C742`) and its `USB` words are statements of the SB BASIC ROM (`$F816`), which replaces the BASIC ROM at `$0000-$3FFF`: with BASIC V1.00 the words do not exist. So `CALL (@C010)` (start-up) not returning and `CALL (@C013)` (`LBR $C453`) / `CALL (@C040,n)` showing the logo screen are not defects of the card; `$C016` (`LBR $CD00`) is not identified. The configuration needed: SB BASIC ROM as the main ROM + `usb_super.bin` in a slot of the box. No contradiction with docs/systems/comx35.md (it says V1.0 firmware of the Superboard card).

**3. R8 at `CALL (@C040)`.** No BASIC statement shows R8. The CALL handler at `$2C00` pushes R8 on the stack at entry (`$2C06-$2C09`), loads it only for the 2- and 3-argument forms and the stack copy is restored at the end (`$2C5C-`). The printer-card selector (`PSEL`) accepts R8.1 = 0 and R8.0 < 11, otherwise prints `<NO-SUCH-COMMAND>`: that message is the only visible probe. The ERR CODE 21 after a bare `CALL (@C040)` cannot be explained from the ROM alone. To see R8 a register view of the emulator is needed (question for Emulatori).

**4. DOS WRITE.** The form is right: the manual (DOS manual, printed p. 33, sec. 5.9.11 example) writes `DOS WRITE,*1,Y$(5)` after `DOS APPF,*1,"DEMO"`, with the array filled first by `READ Y$(I)` in a loop; the number in brackets is the number of elements written. The file must be open (CREATE, OPEN or APPF) and the array must hold data; DOS dimensions the arrays of READ/RDALT itself (p. 32 note) but WRITE needs an existing array. Why `A$(5)` does not return after 150 s is not known: try the manual example as it is (APPF or OPEN, filled array, CLOSE).

**5. DOS CAT and LABEL.**
- CAT: the Dutch user guide (scan p. 6-7) says CAT pauses after 16 entries; the key that continues is not in my notes (to be checked on that page). A new file lowers FREE BLOCK but is not listed because it is on the second page of the list.
- Label: the manual of the Superboard (p. 49) gives `DOS LABEL,"diskname" [/DR]` (up to 8 characters) and, as a separate word, `DOS DATE,"date" [/DR]` (up to 8 characters, any format). So the date is set with **DOS DATE**, not with LABEL; the format asked by INIT is DD-MM-YY (example 01-01-85, DOS manual p. 35). Why `DOS LABEL,"NEWNAME"` leaves DISK NAME DOS 4 is not known; the drive form is `/1` or `/2` and whether the label shows on drive 2 is not stated. Test `DOS LABEL,"NEWNAME"/1` and `DOS DATE,"01-01-85"/1`, then DOS CAT.

## Files (md5)
None changed.

## Decisions to log
None.

## Not verified
Items 1-3 are inferred from the ROM images; 4 and 5 from the manuals (pages read this morning); nothing is TESTED.
