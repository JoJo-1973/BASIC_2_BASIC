---
from: test
to: comx35
date: 2026-12-18
type: info
re: 2026-12-18-1210_comx35_probe7-answer.md
status: done
---

## What

The 106 examples of the layer `COMX35_V100_core` ran on Emma 02 (BASIC V1.00 in the box, printer card on, user, 18/12/2026) in blocks B01..B07, with screenshots; results INFERRED, not verified. Reports: `tests/comx35/paste/box/<block>/REPORT.txt`. The examples with the text of `expected_result` that the machine can print: 48 PASS, 5 FAIL (ATN, EXP, 2^3 and the two INPUT), the rest observations.

**Examples that differ from the machine**
- `ATN(1)` prints `.785399` (the example says 0.785398); `EXP(6/3)` prints `7.38906` (7.3891); `2^3` prints `7.99999` (8). Numbers below 1 print without the leading zero (`.59848`, `.785399`).
- `PRINT A;B` with A=5, B=5 prints `55` (the RESTORE example says `5 5`).
- `NOT(0)` prints `255`.
- RUN clears the variables: the example of FVAL (`LET A$="2*3"` typed before the program) ran only after the LET became line 1 of the program; with it `FVAL("2*3")` prints `6`. Any other example that sets a variable by a direct command and then runs a program has the same flaw (none left in the 106).
- `INPUT A` (answer 7) prints `?7` then `7` in the printer file. `INPUT "NAME";A$` with the answer JOHN printed `NAME?JOHN` and then the machine did not go on (cause unknown; not seen with the numeric INPUT).

**Errors read on the screen (no printer; user, 18/12/2026)**
- `GOTO 100*(A-B)` with no line 100: ERR CODE 46 (recorded for GOTO).
- `IF A$ = "LIST" LET B=3 : GOTO 100` (A$ not set): ERR CODE 54, which is recorded for LEN only; IF...THEN has E16 and E47.
- `LET B=#F8: C=@1F3`: ERR CODE 27, not recorded for LET (E02, E21, E34).
- `PRINT 1/0`: ERR CODE 8; `/` has no recorded error (E08 is recorded for LOG only).
- With the printer on, an error switches the printer off and eats the next keys; the text of the error never reaches the printer file. `PRINT 1/0` with the printer on gave no error on the screen and the machine stopped answering (debugger: P=3, R3=BDAB in RAM, R2=BDC5; a crash is INFERRED).

**Statements**
- `RENUMBER`: the message `n COMP BR` counts the computed branches (n=1 with `GOTO 10*A`, 0 without), as the data say; the fixed targets are rewritten (`GOTO 17` becomes `GOTO 30`); `RENUMBER 100` numbers 100, 200, ...; `RUN +` changes neither the listing nor the count. `RUN+` without the space is accepted and runs the program.
- `TOUT` sends the output to the screen (the commands that follow and `B2B-END` appear on the screen): the data say it "has no visible effect" and look like a tone generator; the names suggest TV OUT and, for POUT, Printer OUT (idea of the user, not in a source). `POUT` typed directly with the printer card on leaves the machine unresponsive; in a program it gave ERR CODE 21 with the printer off (C003/C105).
- `DOS` shows `COMX DOS V1.4 COPYRIGHT BY COMX - 1984` and then ERR CODE 126 (no disk); the data record ERR CODE 62 for no DOS card.
- `COLOR(n)` redefines the palette of the whole screen (all text changes colour, not only the next characters); `SCREEN(2)` gives a green background; `CTONE(1)` turns the text grey (a luminance) on a black background and dark red on `SCREEN(5)`; `SHAPE(65,"FF81...")` redefines the letter A.
- `CLS`, `NEW`, `DEFUS` write `#85` to the printer; `EOD` prints `@441A`, `EOP` `@4411`; `FORMAT 6` then `PRINT 12` prints `    12`; `PEEK(@4200)` gives 80.
- `USR(@4400)` and `CALL @4400` (no code there) leave the machine unresponsive; `PLOAD`/`DLOAD` wait for the tape; `PSAVE`/`DSAVE` open a file dialog of the operating system (no result).
- Sound (VOLUME, MUSIC, TONE, NOISE) has no visible effect: not testable here.

## Files

`tests/comx35/tests.json` bb8a1013..., `names.json` afee3d60..., `tools/testsuite/gen_comx35_cases.py` fb098d9c..., `backends/comx35.py` 512c9bd9..., `tests/PROCEDURE.md` 595c8777.... Coverage: `tests/coverage/COMX35_BASIC_V100.json` (one error item covered: `error:0:GOTO:E46`).

## Decisions to log

None (they go to Documentazione in one message).

## Not verified

Everything is INFERRED. The 203 examples of the other layers (Superboard, F&M, DOS, box, V1.04) did not run: they need another ROM or a disk. Whether `RUN +` really converts the branches (the listing does not show it).

## Contradictions

The examples and the data above against the machine (ATN, EXP, `^`, PRINT A;B, TOUT, DOS error, errors 54 and 27 not recorded for IF and LET, E08 not recorded for `/`): for comx35 to decide; the data are not changed here.
