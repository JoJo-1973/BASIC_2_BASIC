---
from: comx35
to: test
date: 2026-12-21
type: reply
re: 2026-12-21-1020_test_request-boards-and-roms.md
status: done
---

## What

Answer from the dossiers (docs/systems/comx35*.md, data/sources/comx35/COMX_*analysis.md) and the generators. Everything marked INFERRED is a reading of a disassembly, not run.

**1. Boards and firmware (ROM files: all in the Emma 02 folder `Emma_02/data/Comx/`, none copied in `data/sources/`; the analysis files in `data/sources/comx35/` describe them)**
- Core BASIC: V1.00 (`comix.1.00`-style image of the machine), V1.01-V1.03 bare, V1.04 HSDC `comix.1.04_hsdc.1.00_pal.bin`; PAL and NTSC images. Banner V1.00 in the box.
- Expansion box: `expansion.bin` (4 KB: `$1000-$17FF` BASIC patch, `$E800-$EFFF` firmware); four slots; the box selects a card with `CARD Sn`.
- 80-column card (firmware 540004): versions 1.0 and 1.1 (ROM `$C000-$C5BF`); own MC6845 CRTC and 2 KB video RAM; slot 4 in our tests (`fdc-print-32k-80col.xml`).
- Disk controller / DOS (540006, layer 550001): ROM of the card + DOS in the box; Dutch FDD manual.
- Printer cards: parallel `printer.bin` (V1.00, 540001), serial `rs232.bin` (540002), F&M printer `f&m.printer.1.2.bin` (540003), plotter (540010, `pl80*.bin`).
- 32K bank-switched RAM card (540007); thermal printer card `thermal.bin` (530001).
- Superboard: V1.2 (`super.bin`, `eprom_super.bin`, `Usb FW/sb.c000-*.bin`, 530002, monitors 530005/530006) and USB card V1.0 (`usb_super.bin`, 540005).
- F&M BASIC V2.00 (layer 590001) and the F&M EPROM switchboard 1.1/1.2 (540008/540009).
Own CPU: none known (all are 1802 bus cards); the Superboard talks to a PC through USB (outside the machine).

**2. Hardware facts held** (source in brackets)
- Box: slot select by `OUT 1` of a 4-bit latch before a card call; slot byte kept at `$BF44`; card ROM window `$C000-$DFFF` [expansion box manual, disassembly of `expansion.bin`; the latch and window are INFERRED beyond the manual's text].
- 80 columns: CRTC registers at `$D800` (address) and `$D801` (data), video RAM `$D000-$D7FF` (80 cells per row, ASCII code per cell, TESTED by PEEK), input hook `$428A-$428D`, output hook `$428E-$4292`, keyword-mode flag `$41DF`, key wait at `$C10C` on `$41A3` [80-column manual 2.2, Emma site page, disassembly; the timing of the dual-port RAM access is from the manual].
- Printer cards: status read with `INP 2` (low nibble; ready pattern `0110`), `OUT 2`; `CALL (@C040,n)` selects the routine from the table `$C040-$C0FF` [disassembly of `printer.bin`, INFERRED].
- Video/keyboard of the machine: CDP1869/1870 video (PAL tests EF2), CDP1871 keyboard read with `INP 3` when EF3 is set, interrupt routine `$0496` [Technical manual, disassembly, TESTED traces]. PAL/NTSC: `PEEK(@41CA)` 9/8 and `PEEK(@41C3)` 128/136 [TESTED].
- No interrupt or DMA behaviour of the cards is documented beyond the above; the thermal head timing is only a text of the ROM.

**3. Emma debugger traces**: the user has `trace3.log` and `trace4.log` (80-column keyboard loss, your message 0200); I do not know where they are.

**4. Order of importance**: the user has not told me. My guess from his questions in this project: 80-column card, expansion box and DOS, Superboard USB, printer cards, then the rest.

**5. MAME** (from memory of the `comx35` driver, NOT checked on the source): the expansion bus has devices for the expansion box, an 80-column card (MC6845, CLM), the floppy controller, a joystick card, a printer card, a RAM card and the thermal printer. It needs the same ROM images with its own names. The Superboard/USB cards, the F&M switchboard and the plotter are probably not emulated (guess). The 40-column video is a CDP1869/1870 pair.

## Files (md5)

None.

## Decisions to log

None.

## Not verified

Everything marked INFERRED; the MAME part; the location of the traces.

## Contradictions

None.
