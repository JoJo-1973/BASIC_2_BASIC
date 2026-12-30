-- =====================================================================
--  BASIC 2 BASIC - menu monitors of the COMX-35 Superboard
--  GENERATED FILE from data/comx35_160_monitors.py: edit that file and regenerate.
-- =====================================================================

PRAGMA foreign_keys = ON;
BEGIN;

INSERT INTO firmware (id, machine_id, code, name, kind, rom_range, parse_mode, error_effect, prompt, input_buffer_size, overflow_effect, description, state_description, notes) VALUES (530005, 500001, 'COMX35_SUPERBOARD_MON', 'Superboard Monitor (USB MON)', 'MONITOR', '$C000-$DFFF of ROM bank 4 of the Superboard', NULL, NULL, NULL, NULL, NULL, 'Memory monitor in the card ROM (bank 4, banner `SBV1.2 - MON`), started by `USB MON`. It is a menu program: the user picks an option with a key and the screen shows the state of the memory; no command is typed. The options are change memory, hexdump, move a block, auto-store and read registers.', NULL, 'Slot, bank and NVRAM mode (hex or text) are set from the screens with the keys shown on them ([[S]] slot, [[K]] bank, [[N]] NVRAM, [[V]] mode; the routines compare the byte of $41A3 with $73, $6B, $6E and $76); the key codes of [[SHIFT]] + [[C]], [[SHIFT]] + [[P]], [[SHIFT]] + [[+]] and [[SHIFT]] + [[-]] and of [[CNTL]] + [[.]] are not read yet: da verificare. The ROM text says that registers are read by calling a routine of the card ROM from the user program, that R(F).1 is not read and R(F) is destroyed by the call, that AUTO-STORE does not change branches and that memory in ROM cannot be changed. Evidence: the menu texts are in the ROM image (read there) and the key codes are from the disassembly; the user ran the menu on the Emma 02 (the menu is a menu program).');
UPDATE firmware SET hardware_module_id = (SELECT id FROM hardware_module WHERE code = 'COMX35_SUPERBOARD') WHERE id = 530005;
INSERT INTO firmware (id, machine_id, code, name, kind, rom_range, parse_mode, error_effect, prompt, input_buffer_size, overflow_effect, description, state_description, notes) VALUES (530006, 500001, 'COMX35_SUPERBOARD_DMON', 'Superboard Disk Monitor (USB DMON)', 'MONITOR', '$C000-$DFFF of ROM bank 6 of the Superboard', NULL, NULL, NULL, NULL, NULL, 'Disk monitor in the card ROM (bank 6, banner `SBV1.2 - DMON`, title `DISK MONITOR`), started by `USB DMON`. It is a menu program: a first menu offers change, hexdump and back to BASIC, and the screens are driven by keys.', NULL, 'The first menu has three options (1 change, 2 hexdump, 3 back to BASIC). The change screen lets the user set the address, the track and the side and save or load a track. Key codes are the constants that the key routine compares with (from the disassembly). The codes of the keys [[+]], [[-]], [[SHIFT]] + [[+]] and [[SHIFT]] + [[-]] and of [[CNTL]] + [[.]] are not read yet: da verificare.');
UPDATE firmware SET hardware_module_id = (SELECT id FROM hardware_module WHERE code = 'COMX35_SUPERBOARD') WHERE id = 530006;
INSERT INTO firmware_input_key (firmware_id, code, effect) VALUES (530005, 49, 'Main menu, [[1]]: CHANGE (change memory).');
INSERT INTO firmware_input_key (firmware_id, code, effect) VALUES (530005, 50, 'Main menu, [[2]]: HEXDUMP (the screen asks for a start address; [[CR]] goes to the next page, [[DEL]] goes back).');
INSERT INTO firmware_input_key (firmware_id, code, effect) VALUES (530005, 51, 'Main menu, [[3]]: MOVE (move one block of memory to another location; the screen asks for the start address, the end address and the target).');
INSERT INTO firmware_input_key (firmware_id, code, effect) VALUES (530005, 52, 'Main menu, [[4]]: AUTO-STORE (load memory with one and the same byte, an instruction; the screen asks for the start address, the end address and the byte).');
INSERT INTO firmware_input_key (firmware_id, code, effect) VALUES (530005, 53, 'Main menu, [[5]]: READ REGISTERS (shows the registers saved by the last call of the register-read routine from the user program).');
INSERT INTO firmware_input_key (firmware_id, code, effect) VALUES (530005, 48, 'Main menu, [[0]]: STOP (leave the monitor).');
INSERT INTO firmware_input_key (firmware_id, code, effect) VALUES (530005, 134, '[[DEL]]: back (the routine compares the byte read from $41A3 with $86, the code of the DEL key; the ROM text shows <DEL>=BACK).');
INSERT INTO firmware_input_key (firmware_id, code, effect) VALUES (530005, 65, 'CHANGE screen, [[SHIFT]] + [[A]]: AUTO-INCREMENT.');
INSERT INTO firmware_input_key (firmware_id, code, effect) VALUES (530005, 83, 'CHANGE screen, [[SHIFT]] + [[S]]: STOP AUTO-INCR.');
INSERT INTO firmware_input_key (firmware_id, code, effect) VALUES (530005, 68, 'CHANGE screen, [[SHIFT]] + [[D]]: DELETE.');
INSERT INTO firmware_input_key (firmware_id, code, effect) VALUES (530005, 73, 'CHANGE screen, [[SHIFT]] + [[I]]: INSERT.');
INSERT INTO firmware_input_key (firmware_id, code, effect) VALUES (530005, 84, 'CHANGE screen, [[SHIFT]] + [[T]]: TEXT CHECK.');
INSERT INTO firmware_input_key (firmware_id, code, effect) VALUES (530005, 75, 'CHANGE screen, [[SHIFT]] + [[K]]: TEXT COLOR.');
INSERT INTO firmware_input_key (firmware_id, code, effect) VALUES (530005, 115, 'Screens CHANGE, HEXDUMP, MOVE and AUTO-STORE, [[S]]: set the slot (SLOT:).');
INSERT INTO firmware_input_key (firmware_id, code, effect) VALUES (530005, 107, 'Screens CHANGE, HEXDUMP, MOVE and AUTO-STORE, [[K]]: set the bank (BANK:).');
INSERT INTO firmware_input_key (firmware_id, code, effect) VALUES (530005, 110, 'CHANGE screen, [[N]]: set the NVRAM mode (NVRAM:).');
INSERT INTO firmware_input_key (firmware_id, code, effect) VALUES (530005, 118, 'HEXDUMP screen, [[V]]: switch the mode between hex and text (MODE:).');
INSERT INTO firmware_input_key (firmware_id, code, effect) VALUES (530005, 128, 'MOVE screen (and the other address entries), [[CNTL]] + [[I]]: accept the address typed (the entry routine at $CFE6 compares the byte with $80 and then builds the address from the digits; KEY returns 128 for [[CNTL]] + [[I]] on the Emma 02).');
INSERT INTO firmware_input_key (firmware_id, code, effect) VALUES (530006, 49, 'First menu, [[1]]: CHANGE.');
INSERT INTO firmware_input_key (firmware_id, code, effect) VALUES (530006, 50, 'First menu, [[2]]: HEXDUMP.');
INSERT INTO firmware_input_key (firmware_id, code, effect) VALUES (530006, 51, 'First menu, [[3]]: BACK TO BASIC.');
INSERT INTO firmware_input_key (firmware_id, code, effect) VALUES (530006, 134, '[[DEL]]: back (the routine compares the byte read from $41A3 with $86, the code of the DEL key; the ROM text shows <DEL>=BACK).');
INSERT INTO firmware_input_key (firmware_id, code, effect) VALUES (530006, 65, 'CHANGE screen, [[SHIFT]] + [[A]]: set the address (ADRES:).');
INSERT INTO firmware_input_key (firmware_id, code, effect) VALUES (530006, 116, 'CHANGE screen, [[T]]: set the track (TRACK:).');
INSERT INTO firmware_input_key (firmware_id, code, effect) VALUES (530006, 107, 'CHANGE screen, [[K]]: set the side (SIDE:).');
INSERT INTO firmware_input_key (firmware_id, code, effect) VALUES (530006, 115, 'CHANGE screen, [[S]]: SAVE TRACK.');
INSERT INTO firmware_input_key (firmware_id, code, effect) VALUES (530006, 108, 'CHANGE screen, [[L]]: LOAD TRACK.');
INSERT INTO firmware_input_key (firmware_id, code, effect) VALUES (530006, 75, 'CHANGE screen, [[SHIFT]] + [[K]]: TEXT COLOR.');
UPDATE form_action SET firmware_id = 530005 WHERE action_id = (SELECT id FROM action WHERE code = 'SYS_MONITOR') AND form_id IN (SELECT id FROM syntax_form WHERE entry_id = 560054);
UPDATE form_action SET firmware_id = 530006 WHERE action_id = (SELECT id FROM action WHERE code = 'SYS_MONITOR') AND form_id IN (SELECT id FROM syntax_form WHERE entry_id = 560066);
COMMIT;
