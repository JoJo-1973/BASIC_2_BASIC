---
owner: chat "Apple I"
scope: Apple-1 and Replica 1 hardware side of the Apple I data: WozMon and ACI firmware commands, keyboard, character codes, glyphs, machine page. Not the BASIC dialects (apple1.md).
status: draft
last_review: 2026-12-06
cap: 15 KB
---

# Apple I: firmware, keyboard, glyphs and machine page

Part of the Apple I dossier; keyboard, codes and glyphs are in `docs/systems/apple1-keyboard-glyphs.md`; the BASIC dialects, open questions, sources and generators are in `apple1.md`. Generator: `data/apple1.py`. Rules of the schema: `docs/schema/firmware.md`, `docs/schema/keyboard-codes.md`, `docs/schema/character-sets-and-glyphs.md`, `docs/schema/machine-page.md`.

## 1. State

- Firmware: WozMon (`$FF00-$FFFF`) and the cassette interface ACI (`$C100-$C1FF`) as syntax trees (5 and 3 command rows: 4 and 2 commands plus one "line" row each; 17 and 14 nodes), 3 firmware states (WozMon), 7 procedures (all `verified` = 0). `table_status` FIRMWARE_COMMANDS: PARTIAL (Apple-1), TO_DO (Replica 1).
- Keyboard: 176 `key_code` rows for the Datanetics Rev B (53 distinct keys including the modifiers and the non-matrix lines). Character codes: 256 rows (5 CONTROL, 190 PRINTABLE, 61 UNUSED). Glyphs 64 and screen codes 191, for each of the two machines. All COMPLETE except KEYBOARD_CODES (PARTIAL).

## 2. Live decisions

- **Firmware commands.** WozMon: `<address>`, `.<address>`, `:<byte>...`, `R` plus the line (REPEAT of COMMAND nodes); ACI: `<start>.<end>R`, `<start>.<end>W` plus its own line, prompt `*`, own error rule. State: two persistent addresses (examine and run, store) and the mode of the line. Ignored codes: WozMon $20-$2D, ACI $20 only. Where the editor's rules differed from the listings, the code was followed (separators, default addresses). Rules for the schema: `docs/schema/firmware.md`.
- **Firmware texts.** `rom_range` names the content of each block (`$FF00-$FFFF (WozMon, the resident monitor)`, `$C100-$C1FF (ACI, the cassette interface PROM)`); `state_description` of the monitor explains the two kept addresses (INFERRED; whether they survive RESET is not stated in the sources). Typed text and characters are in backticks, keys in double brackets (`docs/STYLE_SITE.md` G7).
- **Monitor ROM.** The monitor firmware belongs to the hardware module `APPLE1_MONITOR_ROM` (kind ROM, id 300950), built in on the Apple-1 and the Replica 1 (`machine_hardware_module`); it is written once. The ACI firmware stays on the Apple-1 only.
- **Replica 1.** Year 2003, medium ROM (Woz monitor and Apple I BASIC in ROM); no cassette interface firmware (ACI) and no cassette interface: said by the user and by the Wikipedia page [16] (INFERRED from the page, which does not name the ACI). The absence is in the machine notes: `machine_peripheral` has no way to record it.
- **Machine page.** Apple-1: video native, text only, black and white (inferred from the composite signal; the manual does not say it), no sound, cassette peripheral by expansion (ACI). The ACI stays a firmware of the machine, not a hardware module. Replica 1: video, sound and peripherals not entered (no source read).

## 3. Open questions

- Replica 1: video, sound and other peripherals not checked. The ACI is absent; the monitor is the same firmware as the Apple-1's (statement of the editor, source [17], which Claude could not read).
- Sources: `data/sources/apple1/apple.applei.1976.102646518.pdf` and `apple1-rom.txt` (WozMon), `acidisassemble1-4.jpg` (ACI), `MM5740AAE.xlsx` (keyboard encoder ROM), `apple1_charset.png` and `apple1_2513_cm2140.png` (glyphs). Current.
- **Replica 1 firmware sources** (`data/sources/apple1/replica1_firmware/`, source [28], GPL v2 with an added ban on commercial use, local, not published). Keyboard encoder Rev C (ATmega8515): the PS/2 scan codes (set 2) are translated by the table `chardata` (256 bytes, plain and Shift halves) into upper-case 7-bit ASCII, sent on port C with the strobe (bit 7) held for a short delay; make and break codes ($F0) and the extended prefix ($E0) are tracked; Ctrl subtracts $40 from codes $40 and above; Shift+digit row gives the US symbols; the keypad and the extended keys give $08 (Delete, Left), $01 (End: clear screen), $02 (Home, Up, Page Up), $0D (Down), $20 (Right), $10 (Insert), $03 (Page Down); ESC gives $1B, Backspace $08, Tab $09; function keys give nothing (Shift+F2 gives $1B, a quirk of the table). Video Rev C (ATmega8, 14.31818 MHz): 40 x 24 characters, 6-pixel cells with the glyph in 5 pixels (bits 1-5 of a byte, bit 0 is the first pixel out), 7 rows plus a blank row; eight tables of 256 bytes, one per row; codes $20-$5F, $60, $6D and $7B-$7E have a bitmap, the other codes up to $7F are blank, the tables of $80-$FF are the full block of the cursor (the firmware stores $80 for it; no character reaches them); codes $01 clears the screen, $02 homes the cursor, $0D moves to the next line, other codes below $20 print nothing, bit 7 is a data-available flag. Serial I/O firmware: a 2400-baud-style UART bridge between the RS-232 port and the keyboard port (the value written to the baud register is 191, the comment says 207). `tools/6502/replica1_firmware_check.py` reads the tables. Compared with the other glyph sources: the 64 bitmaps equal the table of the database (datasheet, MAME) in 56 glyphs and differ in `: @ G J R W Y _`; `charmap.rom` of POM1 has the same bytes as the firmware for $20-$5E (the underscore is one pixel wider and lower case is added), so POM1 took its glyphs from this firmware.
