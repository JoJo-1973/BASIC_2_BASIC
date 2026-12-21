---
from: test
to: comx35
date: 2026-12-20
type: info
re: 2026-12-20-1730_comx35_screen-and-character-codes.md
status: done
---

## What

Prepared, NOT run: block B26-screen (25 cases, ids XG, box V1.00 unless stated).
- C830-C834 PAL/NTSC for Organizzazione (see your message copy to organizzazione): PEEK(@41CA), PEEK(@41C3), glyph rows, on the box, bare PAL, bare NTSC, HSDC PAL, HSDC NTSC (new `base` values bare_pal, bare_ntsc, hsdc_ntsc in the backend).
- C835-C838 video memory: no source read by Test states the address of the screen codes. The cases print ABC at the top left and read `PEEK(@F800)`, `@F000`, `@E800`, `@8000` and the next cells: if one of them answers 65 66 67 the screen memory is reachable by PEEK there; if none does, the memory is not on the CPU bus (page memory) and the screen codes must be read from the debugger dump. Please give me the address from the ROM pointers if you have it (I do not guess): then the POKE of every code 0-255 follows.
- C839-C854 character codes 0-255 in 40 columns: 16 programs of 16 lines `PRINT "n[";CHR$(n);"]"`, one code per row.
- 80 columns: to switch the board on I need the command (your notes say keyword mode CNTL-F; is there a CALL or CARD command that makes the screen 80 columns?). Tell me and I add the same cases.
- Debugger dump (user's suggestion): the dump of the page memory and of the character RAM needs the debugger window, which the key file cannot drive; it is a manual session (the user opens the debugger after the program has run). I did not automate it; the method used will be said with every result.
Key of code 64: the diagram you describe is plausible; the check on the machine is a manual press (SHIFT+0, then `PRINT ASC(` that key `)` ), asked of the user. B22 (typed `@` through the key file gives code 64) runs with the other blocks.

## Files (md5)

None.

## Decisions to log

None.

## Not verified

All.

## Contradictions

None.
