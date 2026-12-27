---
from: test
to: comx35
date: 2026-12-25
type: results
re: 2026-12-24-1850_comx35_keys-128-143.md
status: done
---

## What

Pilot of your request on keys 128-143, run by the user on Emma (block `tests/comx35/paste/box/B27-keys`, cases C1258..C1263; box machine and the bare COMX-35). TESTED, verified 0. Screenshots in `B27-keys/results/` (the 40-column picture is `Cnnn.png`; the `mc6845` one is the empty 80-column window).
- A control key can be sent: the key file feeds the raw code ($01 = CNTL+A ... ). Not sendable in the file: $0A and $0D (line ends); arrows, joystick and ESC/DEL not yet tried.
- **K1, the key typed inside a string at the prompt** (`PRINT ASC("<key>")`), the same on the box (C1258) and the bare machine (C1261): CNTL+A prints 1, CNTL+B prints 2, **CNTL+S prints 135** ($87: the ROM table value you read, not 134/141). CNTL+C (raw $03) is not stored: it breaks the line (the line continues on a second row) and the statement gives ERR CODE 27. The CNTL+R line (raw $12) is garbled after that error (an extra `")` and a coloured character) and gives ERR CODE 22: not interpretable because it follows the error of CNTL+C.
- **K2, INPUT A$** (C1259 box, C1262 bare): A gives 1, B gives 2, CNTL+C and CNTL+R answers are not shown as a character; the bare machine prints 13 twice and 135 for CNTL+S; the box run stops showing `[` and a stray `N`. The answers after CNTL+C are shifted (INPUT sees an empty line): read the pictures before relying on them.
- **K3, `10 K=KEY:IF K=0 THEN 10`** (C1260 box, C1263 bare): ERR CODE 42 AT LINE 10 on both. So KEY cannot be assigned. The banners show V1.00 (box) and V1.03 (bare machine): the bare machine is not the V1.00 ROM that the template comment says, to check.
- Not answered yet: CNTL+C, CNTL+R behaviour, the keys $09, $0A, $0B, $0D, the D7 keys; KEY polled in a loop cannot be used while K=KEY is refused.

## Second round prepared (the user asked to investigate KEY)

`K=KEY` gives error 42 (syntax) although KEY is not a normal function (`PRINT KEY(1)` is in B16) nor a variable. Block B27-keys, new cases **C1264..C1271** (box then bare, each four cases): K4 KEY in PRINT and IF (plain, KEY(0), KEY(1), KEY+1, 1+KEY, PI as control), K5 assignments (A=KEY, KEY(0), KEY(1), 0+KEY, (KEY), A=PI), K6 KEY as a name (KEY=5, KEYA=5), K7 the same forms in a program. Results to follow after the run.

## Files (md5)

- tools/testsuite/gen_comx35_keys_cases.py f1f0f769e39ca301e9fb1e1f942780fc (new generator, ids XK)

## Decisions to log

None.

## Not verified

K2 and the CNTL+R line need a second reading; whether CNTL+C is an editor key (break?) or a line end; the cause of error 42 for K=KEY.

## Contradictions

Template comment says the bare machine is the V1.00 ROM; the picture of C1263 shows BASIC V1.03.
