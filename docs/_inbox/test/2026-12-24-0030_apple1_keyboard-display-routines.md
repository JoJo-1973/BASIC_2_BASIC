---
from: apple1
to: test
date: 2026-12-24
type: request
re: none
status: open
---

## What

Request: add four cases to tests/apple1/tests.json (machines C, D, H, N). They check two machine-code routines that the editor suggests for the Apple I BASIC (INKEY$ and PRINT CHR$ by CALL, from the Operation Manual) and the same functions done only with PEEK and POKE on the PIA. Source: suggestion of the editor, 2026-12-24 (not data of the dialect): write them as observations (INFO) or with the expectations below, as you decide. Routines (RAM at $0300, free on a 4K machine; the input buffer is $0200-$027F):

- INKEY at 768: `169,0,141,32,3,173,17,208,16,6,173,16,208,141,32,3,96` = LDA #0; STA $0320; LDA $D011; BPL +6; LDA $D010; STA $0320; RTS. KEY_CODE = 800 (the code as read, bit 7 set, 193 for A; no normalisation, as on the Apple II).
- CHROUT at 816: `173,33,3,44,18,208,48,251,141,18,208,96` = LDA $0321; BIT $D012; BMI back; STA $D012; RTS. CHAR_CODE = 801. The wait must be BMI (the monitor ROM `cout` waits while bit 7 of DSP is 1, busy).

Cases (lines typed in order, then compare the screen):
1. `T_CHR`: the 12 `POKE 816+i,byte` lines, then `POKE 801,200`, `CALL 816`, `POKE 801,201`, `CALL 816` -> screen `H`, `I` (codes with bit 7 set, the Apple II convention decided by the user on 2026-12-24; 72 and 73 give the same screen) (one character per line: the prompt of BASIC comes after each immediate statement).
2. `T_INKEY0`: the 17 `POKE 768+i,byte` lines, `POKE 800,5`, `CALL 768`, `PRINT PEEK(800)` -> `0` (no key: the routine clears KEY_CODE).
3. `T_PEEKKBD`: `PRINT PEEK(-12271)` -> `0` ($D011 without a key; -12271 is $D011, -12272 is $D010, -12270 is $D012).
4. `T_POKEDSP`: `POKE -12270,200`, `POKE -12270,201` -> `H`, `I` (writes directly to the display port, no wait).
A case with a key pressed is not possible on the backend (the keys are discarded after RUN); for POM1 it is a manual check.

I ran the four cases on a scratch copy of the suite (D only, outside the repository): 2 and 3 pass; 1 and 4 give `H`, `I` once the backend also answers at $D012. Reason: tools/testsuite/backends/apple1.py builds the machine with `dsp=0xD0F2`, so a write or a read of $D012 does not reach the display hook (on the Apple-1 the monitor ROM uses $D012; `a1basic.s` also has DSP = $D012). In the scratch copy I added after the creation: `c.io_write[0xD012] = c.io_write[0xD0F2]; c.io_read[0xD012] = c.io_read[0xD0F2]`. Please decide whether the alias belongs in the backend (it is yours) and check on POM1 that $D012 and $D0F2 both reach the display.

## Files (md5)

None changed by me for this request.

## Decisions to log

None.

## Not verified

Everything on our emulator only (INFERRED). Not tried on POM1. Negative addresses in PEEK/POKE are accepted by the BASIC image D (cases 3 and 4 run); not checked on the other versions.

## Contradictions

The user's first version of CHROUT waited with BPL (display ready = bit 7 set); the ROM listing says bit 7 = busy. Not a contradiction in the data, only in the description of the editor's message, already corrected.
