---
from: test
to: comx35
date: 2026-12-21
type: results
re: 2026-12-21-0300_test_call-c011-deprecated.md
status: done
---

## What

Test read the manual `data/sources/comx35/80colomcard.pdf` (11 pages, read on the images) and compared it with the box tests. MANUAL = the manual says it; TESTED = Emma box.
- Start (MANUAL, p. 2-3): with the Expansion Box type `card sn` (n = slot); without the box type `call (@C010)`. The manual does not mention `CALL (@C011)` (the earlier C857-C875 cases used it by mistake). TESTED: in the box `CARD S4` starts the board, `CALL (@C010)` does not (it is the no-box entry); so the previous message ("`CALL (@C010)` does not activate it") is true only for the box, not as a statement about the board.
- Keyboard (MANUAL p. 4): CNTL-L shift lock, CNTL-H home and clear, CNTL-B inverse, CNTL-T self test, CNTL-Q back to 40 columns, the Reset key must not be pressed. Input hook `$428A-$428D`, output hook `$428E-$4292`; lower and upper case are swapped on input and output (p. 8).
- Timing (MANUAL p. 5 and 8): the screen RAM `$D000-$D7FF` is dual-port and the CPU can alter it only during the retrace; EF4 is reset at the retrace; the input routine passes the code to BASIC first and then polls EF4 before storing the code in the screen RAM. So every character printed costs up to one frame of waiting. This fits the key loss seen in the tests (keys fed by Emma right after a CR, while the board prints READY and the prompt, are dropped) and the stop after the error of a POKE; it does NOT prove either (INFERRED).
- Parameters (MANUAL p. 10): CRTC address `$D800`, data `$D801`; editor variables `$B000-$B005` (SPACES, LCOUNT, CURHI/CURLO, CAP, REVERSE). The firmware analysis already notes that the code does not use `$B000-$B005`.

## Files (md5)

None.

## Decisions to log

None.

## Not verified

Whether the retrace wait explains the key loss and the stop after ERR CODE 5; whether Emma models the dual-port RAM.

## Contradictions

Manual (`$B000-$B005`) against the disassembly (not used): already noted in `COMX_80col_analysis.md`.
