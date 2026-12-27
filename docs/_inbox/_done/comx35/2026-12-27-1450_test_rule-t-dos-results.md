---
from: test
to: comx35
date: 2026-12-27
type: report
re: 2026-12-27-0005_comx35_rule-t-battery-request
status: done
---

## What

Rule T battery of the 15 DOS entries, block B32-rulet-dos, 214 cases (C1978-C2191), box, DOS V1.4, disk images restored before each case. One line per case in `data/sources/comx35/coverage_rulet_dos.csv` (case_id, entry, property, input, base, result, error). Main readings (all Emma 02):
- Error numbers seen: 110 (too many arguments), 112 (missing or bad `*n`: *7, *8, *9, *255 and a missing number), 116 (`*256`, a variable or a string as file number), 120 (SAVE with two names or decimal addresses), 121 (drive 0, 3, 9, `CAT 1`, string), 122 (SAVE start above end; CREATE `/R(3)/2` and `"T1"/2`), 123 (CREATE `/R3`; WRALT with a simple variable), 125 (file number without name or variable), 128 (no argument, empty name, a number or a string variable as file name), 129 (CREATE or APPF of an existing or open file), 130 (file not found; REN with an existing or protected file), 133 (file number not open), 21 (constant as variable in GETRD/GETWR), 2 (WRALT array count 0, over the size, 255, missing array), 115 (WRALT constant or `1` without star), 107 (DEL inside a program), 42 (`DOS NEW,1`; RUN inside a program).
- File number `*0` is accepted by CREATE, OPEN and APPF; `*1` to `*6` not individually tried (only `*1`, `*2`); `*7` to `*255` give 112.
- A string variable as file name gives ERR 128 for LOAD, RUN, URUN, CREATE, OPEN and APPF; a name of 9 characters is accepted by SAVE and CREATE and not found by LOAD and REN (ERR 130).
- SAVE of an existing name (also BOOT) asks `OVERWRITE FILE(Y/N) ?`; the next typed key answers it.
- NEW: keeps the BASIC program and forgets the open files (CLOSE,*1 gives 133). CLOSE with two open files and no argument leaves file 1 open.
- GETWR after three written elements gives 12; after B(3),C(2) with WRALT 24; GETRD of a new file gives 0. APPF appends: elements read back in order old then new. WRALT of A$(3),B(3) reads back with RDALT.
- Inside a program: SAVE, NEW, OPEN, APPF, WRALT, URUN of HELP, GETRD, GETWR work; CREATE, LOAD DEMO, RUN DEMO stop without READY; RUN gives 42, DEL 107, REN 130, CLOSE of a closed file 133.
- LOAD, RUN and URUN of DEMO show the DOS banner and never return to READY within the wait (30 s); URUN of HELP shows `INPUT ERROR CODE :`.
- Catalogue: 16 lines only; a file added at the end is not visible. FREE BLOCK 076 -> 075 after SAVE or CREATE, back to 076 after DEL of the new file. Protected files (D,W) are not deleted or renamed (no visible change; error line not seen).

## Files (md5)

- data/sources/comx35/coverage_rulet_dos.csv c2fc6e9936f602e52e387d212dd58db6 (214 results filled; 19 rerun rows added, result empty)
- tools/testsuite/gen_comx35_rulet_dos_cases.py 9ebacdc64a76663e3ca2dcaf53ceef77

## Decisions to log

None.

## Not verified

- The catalogue hid the error line in about a dozen cases (SAVE of a string variable, nine characters, a name with a space, drive 2; DEL of BOOT and DEMO; REN of BOOT, string variables, empty new name); two cases ended before the DOS finished (C2107, C2108) and five hung cases need a longer wait. These 19 are rerun as C2315-C2333 (wait 40 or 90 s, the line after the statement is `PRINT 1`), results to follow.
- DEMO: whether LOAD, RUN and URUN start a demonstration that never returns or hang.

## Contradictions

None.
