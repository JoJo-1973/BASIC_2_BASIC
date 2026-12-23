---
owner: chat "Apple I"
scope: Apple-1 and Replica 1 hardware side of the Apple I data: WozMon and ACI firmware commands, keyboard, character codes, glyphs, machine page. Not the BASIC dialects (apple1.md).
status: draft
last_review: 2026-12-06
cap: 15 KB
---

# Apple I: firmware, keyboard, glyphs and machine page

Part of the Apple I dossier; the BASIC dialects, open questions, sources and generators are in `apple1.md`. Generator: `data/apple1.py`. Rules of the schema: `docs/schema/firmware.md`, `docs/schema/keyboard-codes.md`, `docs/schema/character-sets-and-glyphs.md`, `docs/schema/machine-page.md`.

## 1. State

- Firmware: WozMon (`$FF00-$FFFF`) and the cassette interface ACI (`$C100-$C1FF`) as syntax trees (5 and 3 command rows: 4 and 2 commands plus one "line" row each; 17 and 14 nodes), 3 firmware states (WozMon), 7 procedures (all `verified` = 0). `table_status` FIRMWARE_COMMANDS: PARTIAL (Apple-1), TO_DO (Replica 1).
- Keyboard: 176 `key_code` rows for the Datanetics Rev B (53 distinct keys including the modifiers and the non-matrix lines). Character codes: 256 rows (5 CONTROL, 190 PRINTABLE, 61 UNUSED). Glyphs 64 and screen codes 191, for each of the two machines. All COMPLETE except KEYBOARD_CODES (PARTIAL).

## 2. Live decisions

- **Firmware commands.** WozMon: `<address>`, `.<address>`, `:<byte>...`, `R` plus the line (REPEAT of COMMAND nodes); ACI: `<start>.<end>R`, `<start>.<end>W` plus its own line, prompt `*`, own error rule. State: two persistent addresses (examine and run, store) and the mode of the line. Ignored codes: WozMon $20-$2D, ACI $20 only. Where the editor's rules differed from the listings, the code was followed (separators, default addresses). Rules for the schema: `docs/schema/firmware.md`.
- **Firmware texts.** `rom_range` names the content of each block (`$FF00-$FFFF (WozMon, the resident monitor)`, `$C100-$C1FF (ACI, the cassette interface PROM)`); `state_description` of the monitor explains the two kept addresses (INFERRED; whether they survive RESET is not stated in the sources). Typed text and characters are in backticks, keys in double brackets (`docs/STYLE_SITE.md` G7).
- **Keyboard, codes, glyphs.** The codes entered are those of the de facto standard Datanetics Rev B (MM5740/AAE; matrix read from the willegal.net schematic, code ROM from `MM5740AAE.xlsx`): the keyboard always gives bit 7 set, so the codes it can give are the real ones and the others are duplicates. `character_code.kind` follows the ROM: `$0D`/`$8D` (new line), `$84` (ends AUTO), `$9B` (cancels the line) and `$DF` (backspace, shown as an underscore) are CONTROL; `$FF` prints an underscore but does not delete; `$7F` prints nothing. Glyphs are TESTED from the datasheet of the Signetics 2513 CM2140 (5 x 8 grids in 7 x 8 cells); the POM1 screenshot is used only for the codes that print. The Replica 1 has its own copy of charset and screen codes (same glyphs). The chip also exists as CM4800 with katakana: not entered. Unicode names checked against 18.0.0: no difference (4/12/2026).
- **Keyboard scheme and sources.** `layout_x`/`layout_y`/`layout_width` (quarter steps) come from the pads of the key switches in the Gerber files of the Rev B reproduction (`dc-6e.zip`, source [22], evidence DIAGRAM; pitch 0.75 in); order and legends from the photograph of an original Rev B (`dataneticsrevb_original.jpg`, source [20]), which agrees with the replica photograph. Offsets in key units: digits 0.5, ESC row 0, CTRL row 0.25, bottom letter row 0.75, BL1 1.75, space bar 2.75 (width 8), BL2 10.75; cap sizes not measured. The Rev B has 56 keys: 47 in the matrix (all 47 checked on the copper: each pair of pads reaches the X/Y pins of the schematic), two SHIFT, CTRL, REPT and five blank caps outside the matrix: RESET (end of row 1, front fingers J-K), BL4 (end of row 2, rear pins 8-9), BL3 (end of row 3, pins 10-11), BL1 (bottom left, pins 12-13), BL2 (bottom right, pins 14-15). The blog names only BL1-BL4; RESET has its own pads. Apple II layout of the build guide = RESET + BL4 (clear screen), the one the data draw; Byte Shop layout = BL3 (reset) + BL2 (clear screen). `Underscore key (to fit)` is the free matrix position X4/Y3 (Shift gives `$5F`), not a BL key. The matrix of Willegal and that of the replica schematic (`Apple1Keyb.pdf`) are the same, so the second is no independent check. The firmware of the replica (`main.c`) agrees with `MM5740AAE.xlsx` on 359 of 360 codes; the difference is Ctrl-P at X3/Y3 (`$50` instead of `$10`), noted on the key (INFERRED slip of the replica; POM1 gives no hardware evidence).
- **Monitor ROM.** The monitor firmware belongs to the hardware module `APPLE1_MONITOR_ROM` (kind ROM, id 300950), built in on the Apple-1 and the Replica 1 (`machine_hardware_module`); it is written once. The ACI firmware stays on the Apple-1 only.
- **Replica 1.** Year 2003, medium ROM (Woz monitor and Apple I BASIC in ROM); no cassette interface firmware (ACI) and no cassette interface: said by the user and by the Wikipedia page [16] (INFERRED from the page, which does not name the ACI). The absence is in the machine notes: `machine_peripheral` has no way to record it.
- **Machine page.** Apple-1: video native, text only, black and white (inferred from the composite signal; the manual does not say it), no sound, cassette peripheral by expansion (ACI). The ACI stays a firmware of the machine, not a hardware module. Replica 1: video, sound and peripherals not entered (no source read).

## 3. Open questions

- Keyboard: on the front of the Gerber of the reproduction the vertical X2 trace touches the horizontal trace of BL2 (rear pin 14) at about 4.12 in, 1.06 in; the guide cuts X2 on both sides and adds a jumper. That this is the mistake Willegal means is not stated by him (INFERRED); the effect on a board was not tested.
- Replica 1: video, sound and other peripherals not checked. The ACI is absent; the monitor is the same firmware as the Apple-1's (statement of the editor, source [17], which Claude could not read).
- Sources: `data/sources/apple1/apple.applei.1976.102646518.pdf` and `apple1-rom.txt` (WozMon), `acidisassemble1-4.jpg` (ACI), `MM5740AAE.xlsx` (keyboard encoder ROM), `apple1_charset.png` and `apple1_2513_cm2140.png` (glyphs). Current.
