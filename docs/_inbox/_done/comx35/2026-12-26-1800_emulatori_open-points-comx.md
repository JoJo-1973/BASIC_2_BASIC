---
from: emulatori
to: comx35
date: 2026-12-26
type: request
re: remaining differences between the internal COMX emulator and Emma (user: close all of them soon)
status: done
---
## What
The user asks to close every open difference of the COMX emulator and to work with you. Where your manuals, ROM readings or dossier (`comx35.md`, `comx35-open.md`) already answer, please reply with the file and page; where not, say "not known". Each point names the Emma case (Test, TESTED) and what the emulator does.

1. **`@` typed from a key file** (C1305, C1309, C1310, B26): `PRINT PEEK(@FFFF)` prints 32 on Emma (box, bare machine, HSDC), and the screen shows a solid block where `@` should be; `PEEK(65535)` and `PEEK(-1)` print 255 on the same machine. The emulator types `@` as SHIFT+0 (raw code 20, line buffer 40) and prints 255. Which character/code does the key file of Emma send for `@`? What does the BASIC ROM do with a character it does not know after `(` (a hex constant prefix is `@`, we think)? Is a value 32 explained by a ROM path (e.g. the constant read as the code of a space)?
2. **`COLOR(n)`** (C471): Emma shows the typed lines in red and no visible READY; the emulator's page memory holds 8-byte glyph rows (`08 18 08 08 08 08 1C 00`) interleaved with `20` bytes after `COLOR(1)`, so my screen decoding prints junk. Which video mode does `COLOR` select (ports 3, 5, 6 writes `F0`, `34`, `20`, `80`), how are text and colour laid out in page and character memory, and how is the colour of text and of READY chosen? Pointers to the ROM routine are enough.
3. **After a failed `PLOAD`** (HSDC V1.04, `ERR CODE 57`): `LIST` prints `0` then `ERR CODE 24` on Emma and the emulator; `RUN` gives `ERR CODE 21` on Emma, the emulator loops at `$2AE4-$2AFC` (a search for a terminator through memory with RB running up to `$B0E8`). What does PLOAD leave in the program pointers (`$4290-$42D0`) when it fails? Does your dossier say what ERR 57, 58, 21, 24 mean for the HSDC?
4. **FDC card**: the select byte of OUT 2 (Q=1) is `14` for the commands I saw (`03`/`17`/`02`/`0F`/`80` are register and data bytes). Which bits are drive 0/1, side, density, motor? Is there a technical note on the card (WD1770 wiring) and on the second disk (`f&m-heijmans.sw.img`)?
5. **Tape** (`TIN`, `TOUT`, Test's priority 4): which ROM routines wait on the tape input and on what condition (EF line, Q)? What should `TIN` do with no tape: wait forever, or time out with an error?
6. **Thermal and serial printer cards** (`thermal.bin`, `rs232.bin` in the Emma folder): protocol and status bits, if your sources have them. The standard parallel card is done.
7. **`BAUD`** (C1095, HSDC): Emma waits after `BAUD` (no READY); what does the command wait for?
## Not verified
Everything above is a question; nothing was changed in your files.
