# Notes from the comx35.com pages (read 2026-12-04; secondary source)

Pages: `80column.html`, `superboard.html`, `floppy.html` (site by Ed Keefe, "Audio Visual Imagery"). Text obtained through a page-to-text summary, not the page itself: details such as names and numbers must be checked before use.

## 80-column card
- Little technical content: the card uses an MC6845 CRTC and has two ROMs (a program ROM and a character ROM, swappable in the socket); it is selected by a command typed on the 40-column screen; a switch inverts the video (white on black / black on white). It works in the Superboard (firmware fixed by Marcel van Tongeren for the prompt). No ROM names, no command list, no memory map.
- Consistent with the ROM analysis: `80column.1.x.bin` holds the program (command table) and the font in one 4 KB ROM.

## Superboard
- Hardware by Ed Keefe, firmware and PC software by Marcel van Tongeren (the author of Emma 02). Rev1/Rev2 boards; USB (FT232RL, 115,200 baud), two 32 KB EEPROMs and two 32 KB RAMs in the `C000-DFFF` window (emulating an EPROM switchboard and 32 KB RAM cards), RTC and NVRAM, two joystick ports (F&M Joy Card emulation), three expansion slots.
- ROM banks of slot 4: 0 main commands, 1 error text, 2 help and printer, 3 DOS/tape, 4 MON/SYSDISP, 5 TENNIS, 6 DMON/WORM/utilities, 7 HIT/SPACE.
- **The internal ROM is replaced** (the /EXTROM line is grounded). Bug fixes listed: the exclamation-mark dot (confirms the glyph difference found in the ROMs), boot stack location, the TOUT crash, READ with no DATA, the line-number 65535 crash, an F&M expansion ROM CARDS crash. Error codes print as text instead of numbers. Part of the expansion box ROM is copied to `1000h` (this agrees with the DOS entry address `E010`).
- New commands include the `USB ...` family (it reuses the unused TOUT/POUT slot), DOS and tape commands, utilities (DATE, TIME, CLOCK, HEX, BIN, MEMDUMP, ...), monitors and games, display and joystick commands, `CARD B/F`.
- Downloads named on the page, not in the project: `memory_details.pdf`, `ram_nvram.pdf`, `header_format.pdf`, `error_messages.pdf`.

## Floppy page
- Hardware repair story (WD1770 controller, 2764 EPROM burnt from the Emma 02 hex, 360 KB drives only, EF4 conflict with the Superboard). Only `DOS` and `DOS CAT` appear; DOS versions, the other commands and the disk format are **not** covered. It points to the Technical DOS Manual (COMX-Club) and to Emma 02 (INIT program, EPROM hex).

## Consequences
- The page confirms that `!` dot was a known bug (the Superboard authors fixed it), supporting the note on the V1.00 glyph.
- Nothing new on `POUT`, `TOUT`, `CARD`, `EXIT`, `CPOS`: still to find in ROM disassembly.
