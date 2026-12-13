---
owner: chat "ZX80-ZX81"
scope: ZX80 data checked against the ROM listing (CONTINUE, memory layout corrections, line 0, REM bug); the listing is the final proof where it disagrees with the data; the main dossier is zx80.md
status: stable
last_review: 2026-12-06
cap: 15 KB
---

# ZX80: ROM listing check

Main dossier: `docs/systems/zx80.md`. Source: `data/sources/zx80/Sinclair-ZX80.asm` (source [2] in `data/zx80.py`). The listing is the final proof where it disagrees with data the editor entered.

- **CONTINUE** jumps to the system variable OLDPPC (`$4017`), set by MAIN-ERR after every report except 0: the line of the error, or line + 1 after STOP (9). A normal end leaves it unchanged. Switching on and NEW clear all RAM (NEW is a reset), so it starts at 0 (= GO TO 0); RUN and CLEAR do not reset it. So the first CONTINUE in a program loops from the top until the screen is full; later ones resume from the last interruption. Example `CONTINUE in a program`: the report of the first run is `5/20` (the `5/10` of the first version was a slip); a direct CONTINUE then gives only LINE2 and the next stop is again 5/20. After an error other than STOP, CONTINUE re-executes the line of the error (test with RETURN at line 20: `7/20` twice, no B).
- **Memory layouts, corrections**: numeric array name `AND $1F OR $A0` (was `$90`: bits 101, not 100 = string); FOR loop variable, line field LITTLE (was BIG: the ROM stores the low byte first). Everything else in the layouts, the operator precedence (power 10, sign 9, `*` 8, `/` 7, `+ -` 6, comparisons 5, NOT 4, AND 3, OR 2), the error numbers 1-9 and TL$ agrees with the ROM. Evidence of the layout rows stays MANUAL (no per-row source: the check is in the notes of `table_status`).
- **Line 0** is not stored: the text after the number runs as a direct command (`0 PRINT 1` prints 1, report 0/-2). The `LINE_NUMBERS` feature note says so.
- **ROM bug of REM**: a REM with no text swallows the next line. The routine starts with a zero in the accumulator, so the first character met, the NEWLINE, is skipped, and the search goes on through the next line, binary line number included. Seen on the machine: `10 PRINT "A"` / `20 REM` / `30 PRINT "B"` prints A and ends `0/20`. The search stops early only on a byte `$76` in the line number (low byte 118: lines 118, 374, 630...). With any text after REM the ROM behaves normally (not tested). Note and example are in REM.

## Entries that cannot cause errors

The ROM routines of CLEAR, CLS, REM, NEW (reset), SAVE, LOAD (with LD-ABORT) and CONTINUE (a jump to GO TO) contain no call of the error restart. Source: ROM listing [2], read. `entry.no_errors` is 1 for these seven entries (INFERRED from the listing, not tested on a machine).
