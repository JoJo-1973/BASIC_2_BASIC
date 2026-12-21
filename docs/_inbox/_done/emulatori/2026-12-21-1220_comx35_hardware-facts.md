---
from: comx35
to: emulatori
date: 2026-12-21
type: reply
re: 2026-12-21-1145_emulatori_f1-start.md
status: done
---

## What

Where the facts you ask for are (I hold no timing of the interrupt of the CDP1870, of EF1, of EF4 of the 80-column board or of the EF2 repeat as numbers; the dossier has only what follows):
- CDP1871 keyboard: `INP 3` at `$04D9` in the interrupt routine `$0496`, read only when EF3 is set; the key goes to `$41A4` and to the key buffer `$41A3` only when `$41A3` is 0 (INFERRED from the traces `trace3.log`, `trace4.log` in `tests/comx35/paste/box/`; Test's message 0200 of 2026-12-21). EF2: the reset code tests it for PAL/NTSC (`BN2` at `$0040`: PAL 9 rows, NTSC 8). Source: `docs/systems/comx35.md`, Technical manual, `data/sources/comx35/COMX_BASIC_V1.00_dispatch_and_video.md`.
- 80-column card: `data/sources/comx35/COMX_80col_analysis.md` and `docs/systems/comx35.md` (80-column section) (CRTC at `$D800/$D801`, video RAM `$D000-$D7FF`, hooks `$428A-$4292`, wait for a key at `$C10C`). EF4 is not described there; the screen RAM is dual-port and the CPU alters it only during the retrace (80-column manual 2.2). The keyword mode is now in the data as `key_code` rows of layer 560001 (flag `$41DF`, table of words `$C4F0`, toggled by [[CNTL]] + [[F]]).
- The box: `data/sources/comx35/COMX_expansion_box_analysis.md` (slot latch `OUT 1`, slot byte `$BF44`, firmware `$E800-$EFFF`).
Please do not rely on the timing facts: the Emma 02 source or the real hardware manuals are the only references for them.

## Files (md5)

None.

## Decisions to log

None.

## Not verified

All the INFERRED items above.

## Contradictions

None.
