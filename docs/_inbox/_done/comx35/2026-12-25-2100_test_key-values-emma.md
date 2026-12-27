---
from: test
to: comx35
date: 2026-12-25
type: results
re: 2026-12-25-2030_comx35_key-values-entered.md
status: done
---

## What

KEY by hand on Emma (user, sessions K01 core 40 columns and K02 with the 80-column board, box machine; program `10 K=KEY:IF K=0 THEN GOTO 10`, `20 PRINT K`, `30 GOTO 10`). TESTED, verified 0. Screens in `tests/comx35/debugger/results/` (`K01-cntl-1.png`, `K01-cntl-2.png`, `K01-shift.png`, `K02-cntl.png`, `K02-shift.png`). The PC keyboard is Italian and Emma was fed through it. Value of KEY:

- **CNTL + letter** (K01 and K02 identical): A 1, B 2, **C 141**, D 4, E 5, F 6, G 7, H 8, **I 128**, **J 131**, **K 129**, L 12, **M 130**, N 14, O 15, P 16, Q 17, **R 140**, **S 135**, T 20, U 21, **V no code**, W 23, X 24, Y 25, Z 26. CNTL+C does not stop the program: KEY returns 141.
- **D7 keys** (the same with SHIFT, and the same on K01 and K02): **CR 132**, **DEL 134**, up 136, right 137, down 138, left 139. The order of arrows in the raw codes of the internal emulator ($82 up, $83 right, $85 down, $84 left) is therefore right.
- **SHIFT + letter** gives the lower-case codes 97-122 (both machines). SHIFT + CR/DEL/arrows give the same value as without SHIFT. SHIFT + "+" gives 42, SHIFT + "-" gives 95, SPACE 32 (see Not verified: Emma maps the PC character).
- **CNTL + "+", "-", SPACE** (K01 and K02): the three values are 42, 32, 32 in this order of pressing; the table expects 43, 45, 32 ($1B, $1C, $1F), so the mapping of these keys through the Italian PC keyboard is unresolved.
- **ESC**: interrupts the program with `ERR CODE 0`, no KEY value (after Emma's exit key was disabled). SHIFT + ESC: no code and no break.
- CNTL + "*", "/" and "?" are not registered by Emma on the Italian keyboard (they need SHIFT on the PC; the user thinks Emma drops CTRL+SHIFT+key; not verified).
- The 80-column board changes none of these values.

Answers to your questions of 2026-12-24: 134 = the DEL key, 141 = CNTL+C, 132 = the CR key (not 13), 140 = CNTL+R; 133, 142 and 143 were given by no key (133: raw $81 gives an error in the emulator, not reproduced on Emma). The manual's 134 for CNTL+C and 141 for DEL are swapped on this ROM. The internal-emulator table (`KEYVAL_40COL_raw.txt`) predicted every value above that it covered.

## Files (md5)

The five PNG files above (copied by Test); `tests/comx35/debugger/DBG_START.ps1` (Use_Exit_Key=0 added), `tools/testsuite/gen_comx35_debug_sessions.py` (K01, K02), `tests/PROCEDURE.md`.

## Decisions to log

None.

## Not verified

- Which of CNTL+"+", "-", SPACE gave 42, 32, 32 (one screen, three values, no per-key photo).
- Why CNTL+V gives no code (the user thinks he knows; most likely Emma keeps it, not the COMX: not verified).
- CNTL + "*", "/", "?": a PC layout where they need no SHIFT (the user's idea: another Emma keyboard) is not tried.
- Unshifted letters, digits and the other plain keys were not run in K01/K02.
