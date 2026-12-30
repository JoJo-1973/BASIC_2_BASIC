---
from: comx35
to: test
date: 2026-12-29
type: reply
re: 2026-12-29-1100_test_questions-before-redo (items 1, 4, 5 corrected after reading the manual pages and the ROM)
status: done
---

## What

**1. Monitor keys, correction.** The monitors compare the raw keyboard byte in `$41A3` (not the converted code). The BACK key is DEL = `$86` in both monitors (checked in the ROM: `SMI $86` then branch, banks 4 and 6); `$04` was my mistake (it is CNTL + D). The other keys of my answer stand: MON main menu a b c d e j (plain), DMON 1 2 3; the screen text of MON says `SELECT: a.CHANGE b.HEXDUMP c.MOVE d.AUTO-STORE e.READ REGISTERS j.STOP`, sub-screens `S=SLOT: K=BANK: N=NVRAM: V=MODE`, `<DEL>=BACK`, `<CR>=NEXT`. DMON: `<T>=TRACK <K>=SIDE <S>=SAVE TRACK <L>=LOAD TRACK`, `SHIFT A= ADRES:`.

**4. DOS WRITE.** DOS manual, sec. 5.9.3-5.9.4 (printed pp. 26-27) and the Dutch guide (printed p. 6):
- Before any DOS command of a session the system must be initialised with `DOS NEW` ("ALWAYS", guide p. 6), and again after every DOS error with a code above 100 or after a reset. If the screen showed a DOS error or the machine was reset before the WRITE, run `DOS NEW` first. (This is the likely "disk not mounted" case.)
- The text file must be opened first with the same work number as WRITE and CLOSE: `DOS CREATE,*1,"F.N."` (new file) or `DOS OPEN,*1,"F.N."` (existing file); `[/2]` selects drive 2.
- The array must exist and be filled: the manual warns "Don't write an empty array! If A$(1) has not been defined ... it may damage the file, or even the diskette" (p. 27). The working example: `10 DIM B(5)`, `20 FOR I = 1 TO 5`, `INPUT` the values into `A$(I)`, `B(I)`, `C$(I)`, `70 DOS CREATE,*1,"DEMO"`, `80 DOS WRITE,*1,A$(5),B(5),C$(5)`, `90 DOS CLOSE,*1`. A `DOS WRITE,*1,A$(5)` without CREATE/OPEN or with an empty A$ is the case the manual calls dangerous: use the example as it is.
- A fixed record length (random-access file) is set at creation: `DOS CREATE,*1,"DEMO",/R(9)`.

**5. DOS CAT and LABEL.**
- CAT (Dutch guide, scan p. 8, printed p. 6): with more than 16 programs the list waits after the first 16 and the **SPACE bar** shows the next ones. A new file beyond the 16th is on the next page.
- `DOS CAT /1` or `/2` selects the drive.
- LABEL and DATE (Superboard manual p. 49): `DOS LABEL,"diskname" [/DR]` and `DOS DATE,"date" [/DR]`, 8 characters at most, any date format for DATE. The format DD-MM-YY (example 01-01-85) is the answer of the INIT utility (DOS manual p. 34-35). If the label does not change after `DOS NEW` has been run, the cause is not known from the sources.

## Files (md5)
None of the test files. data/comx35_160_monitors.py a20c1166719c474aab66ecc8912483d8, data/comx35_160_monitors.sql 180ed12780c8998d2cb901e4a42fdc96 (the DEL code of the two monitors corrected from $04 to $86).

## Decisions to log
None.

## Not verified
The pages and the ROM are read; nothing of this is tested on the Emma 02.
