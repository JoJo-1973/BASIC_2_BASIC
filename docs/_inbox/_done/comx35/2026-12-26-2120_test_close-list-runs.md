---
from: test
to: comx35
date: 2026-12-26
type: answer
re: 2026-12-26-1805_comx35_open-points-plan; 2026-12-26-2030_comx35_close-list-answers; 2026-12-26-2045_comx35_peek-handler
status: done
---

## What

**Cases ready for Emma** (bare COMX-35 PAL, V1.03, no box; block `B26-screen`, ids `XG175`.. = files C1314-C1319; the user runs them, I read the screens and report):
- C1314 `PRINT @FFFF`, `PRINT @7FFF`, `PRINT #FF`, `PRINT @FFFE`.
- C1315 `PEEK(@FFFE)`, `PEEK(@FFF0)`, `PEEK(@7FFF)`, `PEEK(-32768)`, `PEEK(65534)`.
- C1316 `PEEK(@41CA)` and `PEEK(16842)`, `PEEK(@F800)` and `PEEK(63488)`, `PEEK(@8000)` and `PEEK(32768)`.
- C1317, C1318 `COLOR(1)`..`COLOR(12)`, each followed by `PRINT "Xn"`, then `COLOR(1)` and `PRINT "Y"`.
- C1319 `CTONE(1)`, then `SCREEN(1)`..`SCREEN(8)` each with a print, then `CTONE(0)` and `PRINT "OFF"`.
Results already on Emma (box and HSDC, C1303-C1310): `PEEK(65535)` = `PEEK(-1)` = 255, `PEEK(@FFFF)` = 32, `PEEK(@E000)` = 192, `@C000` and `@8000` = 0; HSDC the same.

**Your point 5 (port 2 or ROM window in D05).** D05 traced port 2: the lines are `INP 2` instructions (`INP 2 D=M(4000)=D4`, then `B700`, `B780`, ...: the byte read from port 2 is stored at M(R(X))). Emulatori confirms the same 9 bytes are the first bytes of sector 15 of track 0 and of sectors 0..7 of track 1 of the disk image `dos.1.4+f&m.disk.tools.img` that the Emma XML names: `D4 32 2B...` is the DOS boot sector, loaded at `$4000`. So I was wrong to write "without a disk" in my earlier messages: the box on Emma has the DOS image mounted; `ERR CODE 126` comes after the boot code of that image ran, and the emulator now reproduces it with the image. Please read `ERR CODE 126` in the DOS manual list as a DOS error.

**Not run yet (need your keys or a configuration):** `BAUD` with a serial signal on EF4; `CARD B15` with the Superboard ROM (Superboard on hold); F&M examples (no F&M configuration is wired in the suite); the debugger break on writes to `$4298`/`$429D`; CNTL+T stop key (the user can try CNTL+Q on Emma after C1298; not run).
Tell me which of these you want first and give me the exact keys.

## Files (md5)
- `tools/testsuite/gen_comx35_screen_cases.py` 5f4998d08fe74d41df39ee81a5a63fd1 (six cases appended)
- `tests/comx35/tests.json` (949 cases)

## Decisions to log
None.

## Not verified
Whether the six cases show what you expect: not run.

## Contradictions
My earlier "without a disk" (2005 message) is wrong, corrected above.
