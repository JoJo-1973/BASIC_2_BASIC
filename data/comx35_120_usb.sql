-- =====================================================================
--  BASIC 2 BASIC - COMX-35 Superboard V1.2: the USB statements (firmware commands)
--  GENERATED FILE from data/comx35_120_usb.py: edit that file and regenerate.
-- =====================================================================

PRAGMA foreign_keys = ON;
BEGIN;

INSERT INTO source (id, title, author, publisher, year, kind, url, notes) VALUES (550101, 'Superboard V1.2 firmware, bank 0 of the card ROM (sb.c000-0.bin)', 'Ed Keefe, Marcel van Tongeren', 'Emma 02 project (data/Comx/Usb FW)', NULL, 'OTHER', NULL, '8,192 bytes at `$C000-$DFFF`, md5 d72008f17dd5a4f484366193f8a58f6e; header `00 21 10` and `SBV1.2 - MAIN`, `LBR $C915` at `$C010`; the `USB` command table is `$C013-$C3F5` (112 records, read by tools in data/sources/comx35/COMX_SB_usb_command_table.csv). Not run.');
INSERT INTO layer (id, code, name, kind, author, year, hardware_module_id, notes) VALUES (550002, 'COMX35_SUPERBOARD_layer', 'COMX-35 Superboard V1.2', 'LAYER', NULL, 2016, NULL, 'Adds the USB statements of the Superboard card and its patched BASIC ROM.');
UPDATE layer SET hardware_module_id = (SELECT id FROM hardware_module WHERE code = 'COMX35_SUPERBOARD') WHERE id = 550002;
INSERT INTO dialect (id, code, name, version, author, year, description, notes) VALUES (550001, 'COMX35_SUPERBOARD_BASIC', 'COMX BASIC', 'V1.02 (Super Board V1.2, Build 200)', 'Ed Keefe, Marcel van Tongeren', 2016, 'The COMX-35 BASIC as patched and extended for the Superboard card, 2016: it adds the USB words for a PC link, a clock and text error messages.', 'The COMX-35 BASIC with the patches and additions of the Superboard card (USB statements, text errors, expressions as arguments). Derives from the COMX BASIC V1.01-V1.03 family (closest comx35.1.1.bin).');
INSERT INTO dialect_layer (dialect_id, layer_id, position, presence) VALUES (550001, 500001, 1, 'REQUIRED');
INSERT INTO dialect_layer (dialect_id, layer_id, position, presence) VALUES (550001, 550002, 2, 'REQUIRED');
INSERT INTO dialect_layer (dialect_id, layer_id, position, presence) VALUES (550001, 550001, 3, 'OPTIONAL');
INSERT INTO dialect_layer (dialect_id, layer_id, position, presence) VALUES (550001, 580001, 4, 'OPTIONAL');
INSERT INTO dialect_layer (dialect_id, layer_id, position, presence) VALUES (550001, 560001, 5, 'OPTIONAL');
INSERT INTO dialect_layer (dialect_id, layer_id, position, presence) VALUES (550001, 530003, 6, 'OPTIONAL');
INSERT INTO machine_dialect (machine_id, dialect_id, medium, is_default, notes) VALUES (500001, 550001, 'OTHER', 0, NULL);
INSERT INTO entry (id, layer_id, name, category_id, operation, redefines_id, description, difference_notes, notes, usage_mode, implemented) VALUES (560001, 550002, 'USB NVSAVE', 1, 'ADD', NULL, 'Saves the user and software part of the NVRAM to the back-up file `nvram.bin` in the root directory set in the PC program.', NULL, NULL, 'BOTH', 1);
INSERT INTO entry_source (entry_id, source_id, page, location) VALUES (560001, 530102, '20', NULL);
INSERT INTO entry_source (entry_id, source_id, page, location) VALUES (560001, 550101, NULL, 'Tab. $C013');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, source_id, page, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence, location) VALUES (562001, 560001, 1, NULL, NULL, 'USB NVSAVE', 530102, '20', NULL, NULL, NULL, NULL, NULL, NULL, 'MANUAL', NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (9500001, 562001, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500002, 562001, 9500001, 1, 'LITERAL', 0, NULL, 'USB');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500003, 562001, 9500001, 2, 'LITERAL', 0, NULL, 'NVSAVE');
INSERT INTO firmware_command (id, firmware_id, position, name, syntax, description, evidence, source_id, page, entry_id, location) VALUES (551001, 530002, 5, 'Back up the NVRAM to the PC', 'USB NVSAVE', 'Saves the user and software part of the NVRAM to the back-up file `nvram.bin` in the root directory set in the PC program.

Entry 1 of the command table (`$C013` in bank 0 of the card ROM): routine at `$D163` in the same bank; type `$11` (it switches the printer off (b4)).', 'MANUAL', 530102, '20', 560001, NULL);
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind) VALUES (8500001, 551001, NULL, 1, 'SEQUENCE');
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, text, attached) VALUES (8500002, 551001, 8500001, 1, 'LITERAL', 'USB', 0);
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, text, attached) VALUES (8500003, 551001, 8500001, 2, 'LITERAL', 'NVSAVE', 0);
INSERT INTO entry (id, layer_id, name, category_id, operation, redefines_id, description, difference_notes, notes, usage_mode, implemented) VALUES (560002, 550002, 'USB SYSSAVE', 1, 'ADD', NULL, 'Saves the NVRAM system area to the back-up file `system.bin` in the root directory of the PC program.', NULL, NULL, 'BOTH', 1);
INSERT INTO entry_source (entry_id, source_id, page, location) VALUES (560002, 530102, '20', NULL);
INSERT INTO entry_source (entry_id, source_id, page, location) VALUES (560002, 550101, NULL, 'Tab. $C01D');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, source_id, page, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence, location) VALUES (562002, 560002, 1, NULL, NULL, 'USB SYSSAVE', 530102, '20', NULL, NULL, NULL, NULL, NULL, NULL, 'MANUAL', NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (9500004, 562002, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500005, 562002, 9500004, 1, 'LITERAL', 0, NULL, 'USB');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500006, 562002, 9500004, 2, 'LITERAL', 0, NULL, 'SYSSAVE');
INSERT INTO firmware_command (id, firmware_id, position, name, syntax, description, evidence, source_id, page, entry_id, location) VALUES (551002, 530002, 6, 'Back up the system settings to the PC', 'USB SYSSAVE', 'Saves the NVRAM system area to the back-up file `system.bin` in the root directory of the PC program.

Entry 2 of the command table (`$C01D` in bank 0 of the card ROM): routine at `$D17E` in the same bank; type `$11` (it switches the printer off (b4)).', 'MANUAL', 530102, '20', 560002, NULL);
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind) VALUES (8500004, 551002, NULL, 1, 'SEQUENCE');
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, text, attached) VALUES (8500005, 551002, 8500004, 1, 'LITERAL', 'USB', 0);
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, text, attached) VALUES (8500006, 551002, 8500004, 2, 'LITERAL', 'SYSSAVE', 0);
INSERT INTO entry (id, layer_id, name, category_id, operation, redefines_id, description, difference_notes, notes, usage_mode, implemented) VALUES (560003, 550002, 'USB PSAVE', 1, 'ADD', NULL, 'Saves the program in memory to a `.comx` file of the PC: the BASIC program and any assembler code below the start of the BASIC (with F&M BASIC 2.0 only the BASIC part). With a start address only the memory from there on is saved, which is a way to save only the BASIC part. With a start and an end address that block is saved, with an optional execution address that `USB PLOAD` with `R` uses to start the machine-code program. `B` saves the block as a `.bin` file and `D` as a text dump (`.txt`); `Bx` also saves a RAM bank, or all of them, to the `.ram` file of the same name. A card selected with `CARD Sx` can be saved directly by giving the range of its window.', NULL, NULL, 'BOTH', 1);
INSERT INTO entry_source (entry_id, source_id, page, location) VALUES (560003, 530102, '8', NULL);
INSERT INTO entry_source (entry_id, source_id, page, location) VALUES (560003, 550101, NULL, 'Tab. $C028');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, source_id, page, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence, location) VALUES (562003, 560003, 1, 'Save the BASIC program', NULL, 'USB PSAVE,filename [,start] [,Bx]', 530102, '8', NULL, NULL, NULL, NULL, NULL, NULL, 'MANUAL', NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (564001, 562003, 'filename', 'NONE', NULL, NULL, 'Name of the file on the PC, between quotation marks and without extension: the PC program adds `.comx`, `.bin`, `.ram`, `.img` or `.txt`.', 'MANUAL');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (564002, 562003, 'start', 'NONE', NULL, NULL, 'First address to save (a variable expression cannot start with B or D).', 'MANUAL');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (564003, 562003, 'bank', 'NONE', NULL, NULL, 'RAM bank number, 8 to 14 (A for all the banks).', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (9500007, 562003, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500008, 562003, 9500007, 1, 'LITERAL', 0, NULL, 'USB');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500009, 562003, 9500007, 2, 'LITERAL', 0, NULL, 'PSAVE');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500010, 562003, 9500007, 3, 'LITERAL', 0, NULL, ',');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (9500011, 562003, 9500007, 4, 'PARAMETER', 0, NULL, 564001, 500802);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (9500012, 562003, 9500007, 5, 'OPTIONAL', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (9500013, 562003, 9500012, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500014, 562003, 9500013, 1, 'LITERAL', 0, NULL, ',');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (9500015, 562003, 9500013, 2, 'PARAMETER', 0, NULL, 564002, 500801);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (9500016, 562003, 9500007, 6, 'OPTIONAL', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (9500017, 562003, 9500016, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500018, 562003, 9500017, 1, 'LITERAL', 0, NULL, ',');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500019, 562003, 9500017, 2, 'LITERAL', 0, NULL, 'B');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (9500020, 562003, 9500017, 3, 'PARAMETER', 1, NULL, 564003, 500801);
INSERT INTO form_action (form_id, action_id, coverage, notes) SELECT 562003, id, 'PARTIAL', 'The BASIC program, to a file of the PC.' FROM action WHERE code = 'LINK_PROG_SAVE';
INSERT INTO form_action (form_id, action_id, coverage, notes) SELECT 562003, id, 'PARTIAL', 'A block of memory, with start and end.' FROM action WHERE code = 'LINK_MEMORY_SAVE';
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, source_id, page, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence, location) VALUES (562004, 560003, 2, 'Save a block of memory', NULL, 'USB PSAVE,filename,start,end [,exec] [,B] [,D] [,Bx]', 530102, '8', NULL, NULL, NULL, NULL, NULL, NULL, 'MANUAL', NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (564004, 562004, 'filename', 'NONE', NULL, NULL, 'Name of the file on the PC, between quotation marks and without extension: the PC program adds `.comx`, `.bin`, `.ram`, `.img` or `.txt`.', 'MANUAL');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (564005, 562004, 'start', 'NONE', NULL, NULL, 'First address to save (a variable expression cannot start with B or D).', 'MANUAL');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (564006, 562004, 'end', 'NONE', NULL, NULL, 'Last address to save.', 'MANUAL');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (564007, 562004, 'exec', 'NONE', NULL, NULL, 'Address where `USB PLOAD` with `R` starts the program.', 'MANUAL');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (564008, 562004, 'bank', 'NONE', NULL, NULL, 'RAM bank number, 8 to 14 (A for all the banks).', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (9500021, 562004, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500022, 562004, 9500021, 1, 'LITERAL', 0, NULL, 'USB');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500023, 562004, 9500021, 2, 'LITERAL', 0, NULL, 'PSAVE');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500024, 562004, 9500021, 3, 'LITERAL', 0, NULL, ',');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (9500025, 562004, 9500021, 4, 'PARAMETER', 0, NULL, 564004, 500802);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500026, 562004, 9500021, 5, 'LITERAL', 0, NULL, ',');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (9500027, 562004, 9500021, 6, 'PARAMETER', 0, NULL, 564005, 500801);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500028, 562004, 9500021, 7, 'LITERAL', 0, NULL, ',');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (9500029, 562004, 9500021, 8, 'PARAMETER', 0, NULL, 564006, 500801);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (9500030, 562004, 9500021, 9, 'OPTIONAL', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (9500031, 562004, 9500030, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500032, 562004, 9500031, 1, 'LITERAL', 0, NULL, ',');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (9500033, 562004, 9500031, 2, 'PARAMETER', 0, NULL, 564007, 500801);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (9500034, 562004, 9500021, 10, 'OPTIONAL', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (9500035, 562004, 9500034, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500036, 562004, 9500035, 1, 'LITERAL', 0, NULL, ',');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500037, 562004, 9500035, 2, 'LITERAL', 0, NULL, 'B');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (9500038, 562004, 9500021, 11, 'OPTIONAL', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (9500039, 562004, 9500038, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500040, 562004, 9500039, 1, 'LITERAL', 0, NULL, ',');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500041, 562004, 9500039, 2, 'LITERAL', 0, NULL, 'D');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (9500042, 562004, 9500021, 12, 'OPTIONAL', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (9500043, 562004, 9500042, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500044, 562004, 9500043, 1, 'LITERAL', 0, NULL, ',');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500045, 562004, 9500043, 2, 'LITERAL', 0, NULL, 'B');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (9500046, 562004, 9500043, 3, 'PARAMETER', 1, NULL, 564008, 500801);
INSERT INTO form_action (form_id, action_id, coverage, notes) SELECT 562004, id, 'PARTIAL', 'The BASIC program, to a file of the PC.' FROM action WHERE code = 'LINK_PROG_SAVE';
INSERT INTO form_action (form_id, action_id, coverage, notes) SELECT 562004, id, 'PARTIAL', 'A block of memory, with start and end.' FROM action WHERE code = 'LINK_MEMORY_SAVE';
INSERT INTO firmware_command (id, firmware_id, position, name, syntax, description, evidence, source_id, page, entry_id, location) VALUES (551003, 530002, 7, 'Save a program to the PC', 'USB PSAVE,filename [,start] [,Bx]', 'Saves the program in memory to a `.comx` file of the PC: the BASIC program and any assembler code below the start of the BASIC (with F&M BASIC 2.0 only the BASIC part). With a start address only the memory from there on is saved, which is a way to save only the BASIC part. With a start and an end address that block is saved, with an optional execution address that `USB PLOAD` with `R` uses to start the machine-code program. `B` saves the block as a `.bin` file and `D` as a text dump (`.txt`); `Bx` also saves a RAM bank, or all of them, to the `.ram` file of the same name. A card selected with `CARD Sx` can be saved directly by giving the range of its window.

Other forms: `USB PSAVE,filename,start,end [,exec] [,B] [,D] [,Bx]`.

Entry 3 of the command table (`$C028` in bank 0 of the card ROM): routine at `$C417` in the same bank; type `$11` (it switches the printer off (b4)).', 'MANUAL', 530102, '8', 560003, NULL);
INSERT INTO firmware_command_action (firmware_command_id, action_id, coverage, notes) SELECT 551003, id, 'PARTIAL', 'The BASIC program, to a file of the PC.' FROM action WHERE code = 'LINK_PROG_SAVE';
INSERT INTO firmware_command_action (firmware_command_id, action_id, coverage, notes) SELECT 551003, id, 'PARTIAL', 'A block of memory, with start and end.' FROM action WHERE code = 'LINK_MEMORY_SAVE';
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind) VALUES (8500007, 551003, NULL, 1, 'SEQUENCE');
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, text, attached) VALUES (8500008, 551003, 8500007, 1, 'LITERAL', 'USB', 0);
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, text, attached) VALUES (8500009, 551003, 8500007, 2, 'LITERAL', 'PSAVE', 0);
INSERT INTO entry (id, layer_id, name, category_id, operation, redefines_id, description, difference_notes, notes, usage_mode, implemented) VALUES (560004, 550002, 'USB NVLOAD', 1, 'ADD', NULL, 'Restores the user and software part of the NVRAM from the back-up file `nvram.bin` in the root directory set in the PC program.', NULL, NULL, 'BOTH', 1);
INSERT INTO entry_source (entry_id, source_id, page, location) VALUES (560004, 530102, '20', NULL);
INSERT INTO entry_source (entry_id, source_id, page, location) VALUES (560004, 550101, NULL, 'Tab. $C02D');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, source_id, page, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence, location) VALUES (562005, 560004, 1, NULL, NULL, 'USB NVLOAD', 530102, '20', NULL, NULL, NULL, NULL, NULL, NULL, 'MANUAL', NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (9500047, 562005, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500048, 562005, 9500047, 1, 'LITERAL', 0, NULL, 'USB');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500049, 562005, 9500047, 2, 'LITERAL', 0, NULL, 'NVLOAD');
INSERT INTO firmware_command (id, firmware_id, position, name, syntax, description, evidence, source_id, page, entry_id, location) VALUES (551004, 530002, 8, 'Restore the NVRAM from the PC', 'USB NVLOAD', 'Restores the user and software part of the NVRAM from the back-up file `nvram.bin` in the root directory set in the PC program.

Entry 4 of the command table (`$C02D` in bank 0 of the card ROM): routine at `$D199` in the same bank; type `$11` (it switches the printer off (b4)).', 'MANUAL', 530102, '20', 560004, NULL);
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind) VALUES (8500010, 551004, NULL, 1, 'SEQUENCE');
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, text, attached) VALUES (8500011, 551004, 8500010, 1, 'LITERAL', 'USB', 0);
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, text, attached) VALUES (8500012, 551004, 8500010, 2, 'LITERAL', 'NVLOAD', 0);
INSERT INTO entry (id, layer_id, name, category_id, operation, redefines_id, description, difference_notes, notes, usage_mode, implemented) VALUES (560005, 550002, 'USB SYSLOAD', 1, 'ADD', NULL, 'Restores the NVRAM system area from the back-up file `system.bin` in the root directory of the PC program. The screen is cleared if the screen editor is not active.', NULL, NULL, 'BOTH', 1);
INSERT INTO entry_source (entry_id, source_id, page, location) VALUES (560005, 530102, '20', NULL);
INSERT INTO entry_source (entry_id, source_id, page, location) VALUES (560005, 550101, NULL, 'Tab. $C037');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, source_id, page, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence, location) VALUES (562006, 560005, 1, NULL, NULL, 'USB SYSLOAD', 530102, '20', NULL, NULL, NULL, NULL, NULL, NULL, 'MANUAL', NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (9500050, 562006, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500051, 562006, 9500050, 1, 'LITERAL', 0, NULL, 'USB');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500052, 562006, 9500050, 2, 'LITERAL', 0, NULL, 'SYSLOAD');
INSERT INTO firmware_command (id, firmware_id, position, name, syntax, description, evidence, source_id, page, entry_id, location) VALUES (551005, 530002, 9, 'Restore the system settings from the PC', 'USB SYSLOAD', 'Restores the NVRAM system area from the back-up file `system.bin` in the root directory of the PC program. The screen is cleared if the screen editor is not active.

Entry 5 of the command table (`$C037` in bank 0 of the card ROM): routine at `$D201` in the same bank; type `$11` (it switches the printer off (b4)).', 'MANUAL', 530102, '20', 560005, NULL);
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind) VALUES (8500013, 551005, NULL, 1, 'SEQUENCE');
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, text, attached) VALUES (8500014, 551005, 8500013, 1, 'LITERAL', 'USB', 0);
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, text, attached) VALUES (8500015, 551005, 8500013, 2, 'LITERAL', 'SYSLOAD', 0);
INSERT INTO entry (id, layer_id, name, category_id, operation, redefines_id, description, difference_notes, notes, usage_mode, implemented) VALUES (560006, 550002, 'USB PLOAD', 1, 'ADD', NULL, 'Loads a program from a `.comx` file of the PC into the memory of the COMX. A BASIC program goes to the usual start of the user area unless a start address is given (it is rounded down to a multiple of 256); a machine-code file goes back to the addresses it was saved from. `S` shows what the file holds (start, end and execution address, or only BASIC), `R` runs the program when it is loaded, and a bank (`Bx`) also loads the `.ram` file of the same name into that RAM bank or into all of them. A binary file (`.bin`) needs the `B` option and a start address. With a RAM bank or a 32 KB RAM card selected, the program is loaded straight into it (it must run in the card window and have been saved from its start; `R` does not work there). With a string variable in front, an error does not stop the program: the string holds the error message and is empty when all went well.', NULL, NULL, 'BOTH', 1);
INSERT INTO entry_source (entry_id, source_id, page, location) VALUES (560006, 530102, '8', NULL);
INSERT INTO entry_source (entry_id, source_id, page, location) VALUES (560006, 550101, NULL, 'Tab. $C042');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, source_id, page, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence, location) VALUES (562007, 560006, 1, 'Load a program file', 'Returns a string.', '[STR =] USB PLOAD,filename [,start] [,S] [,R] [,Bx]', 530102, '8', NULL, NULL, NULL, NULL, NULL, NULL, 'MANUAL', NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (564009, 562007, 'filename', 'NONE', NULL, NULL, 'Name of the file on the PC, between quotation marks and without extension: the PC program adds `.comx`, `.bin`, `.ram`, `.img` or `.txt`.', 'MANUAL');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (564010, 562007, 'start', 'NONE', NULL, NULL, 'First address to load to (rounded down to a multiple of 256); a variable expression cannot start with R, S or B.', 'MANUAL');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (564011, 562007, 'bank', 'NONE', NULL, NULL, 'RAM bank number, 8 to 14 (A for all the banks).', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (9500053, 562007, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500054, 562007, 9500053, 1, 'LITERAL', 0, NULL, 'USB');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500055, 562007, 9500053, 2, 'LITERAL', 0, NULL, 'PLOAD');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500056, 562007, 9500053, 3, 'LITERAL', 0, NULL, ',');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (9500057, 562007, 9500053, 4, 'PARAMETER', 0, NULL, 564009, 500802);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (9500058, 562007, 9500053, 5, 'OPTIONAL', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (9500059, 562007, 9500058, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500060, 562007, 9500059, 1, 'LITERAL', 0, NULL, ',');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (9500061, 562007, 9500059, 2, 'PARAMETER', 0, NULL, 564010, 500801);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (9500062, 562007, 9500053, 6, 'OPTIONAL', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (9500063, 562007, 9500062, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500064, 562007, 9500063, 1, 'LITERAL', 0, NULL, ',');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500065, 562007, 9500063, 2, 'LITERAL', 0, NULL, 'S');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (9500066, 562007, 9500053, 7, 'OPTIONAL', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (9500067, 562007, 9500066, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500068, 562007, 9500067, 1, 'LITERAL', 0, NULL, ',');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500069, 562007, 9500067, 2, 'LITERAL', 0, NULL, 'R');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (9500070, 562007, 9500053, 8, 'OPTIONAL', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (9500071, 562007, 9500070, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500072, 562007, 9500071, 1, 'LITERAL', 0, NULL, ',');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500073, 562007, 9500071, 2, 'LITERAL', 0, NULL, 'B');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (9500074, 562007, 9500071, 3, 'PARAMETER', 1, NULL, 564011, 500801);
INSERT INTO form_action (form_id, action_id, coverage, notes) SELECT 562007, id, 'FULL', 'From a file of the PC.' FROM action WHERE code = 'LINK_PROG_LOAD';
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, source_id, page, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence, location) VALUES (562008, 560006, 2, 'Load a binary file', 'Returns a string.', '[STR =] USB PLOAD,filename,start,B [,Bx]', 530102, '8', NULL, NULL, NULL, NULL, NULL, NULL, 'MANUAL', NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (564012, 562008, 'filename', 'NONE', NULL, NULL, 'Name of the file on the PC, between quotation marks and without extension: the PC program adds `.comx`, `.bin`, `.ram`, `.img` or `.txt`.', 'MANUAL');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (564013, 562008, 'start', 'NONE', NULL, NULL, 'First address to load to (rounded down to a multiple of 256); a variable expression cannot start with R, S or B.', 'MANUAL');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (564014, 562008, 'bank', 'NONE', NULL, NULL, 'RAM bank number, 8 to 14 (A for all the banks).', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (9500075, 562008, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500076, 562008, 9500075, 1, 'LITERAL', 0, NULL, 'USB');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500077, 562008, 9500075, 2, 'LITERAL', 0, NULL, 'PLOAD');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500078, 562008, 9500075, 3, 'LITERAL', 0, NULL, ',');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (9500079, 562008, 9500075, 4, 'PARAMETER', 0, NULL, 564012, 500802);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500080, 562008, 9500075, 5, 'LITERAL', 0, NULL, ',');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (9500081, 562008, 9500075, 6, 'PARAMETER', 0, NULL, 564013, 500801);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500082, 562008, 9500075, 7, 'LITERAL', 0, NULL, ',');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500083, 562008, 9500075, 8, 'LITERAL', 0, NULL, 'B');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (9500084, 562008, 9500075, 9, 'OPTIONAL', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (9500085, 562008, 9500084, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500086, 562008, 9500085, 1, 'LITERAL', 0, NULL, ',');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500087, 562008, 9500085, 2, 'LITERAL', 0, NULL, 'B');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (9500088, 562008, 9500085, 3, 'PARAMETER', 1, NULL, 564014, 500801);
INSERT INTO form_action (form_id, action_id, coverage, notes) SELECT 562008, id, 'FULL', 'From a file of the PC.' FROM action WHERE code = 'LINK_PROG_LOAD';
INSERT INTO firmware_command (id, firmware_id, position, name, syntax, description, evidence, source_id, page, entry_id, location) VALUES (551006, 530002, 10, 'Load a program from the PC', 'USB PLOAD,filename [,start] [,S] [,R] [,Bx]', 'Loads a program from a `.comx` file of the PC into the memory of the COMX. A BASIC program goes to the usual start of the user area unless a start address is given (it is rounded down to a multiple of 256); a machine-code file goes back to the addresses it was saved from. `S` shows what the file holds (start, end and execution address, or only BASIC), `R` runs the program when it is loaded, and a bank (`Bx`) also loads the `.ram` file of the same name into that RAM bank or into all of them. A binary file (`.bin`) needs the `B` option and a start address. With a RAM bank or a 32 KB RAM card selected, the program is loaded straight into it (it must run in the card window and have been saved from its start; `R` does not work there). With a string variable in front, an error does not stop the program: the string holds the error message and is empty when all went well.

Other forms: `USB PLOAD,filename,start,B [,Bx]`.

Entry 6 of the command table (`$C042` in bank 0 of the card ROM): routine at `$C53A` in the same bank; type `$13` (it can return a string or an integer (b1); it switches the printer off (b4)).', 'MANUAL', 530102, '8', 560006, NULL);
INSERT INTO firmware_command_action (firmware_command_id, action_id, coverage, notes) SELECT 551006, id, 'FULL', 'From a file of the PC.' FROM action WHERE code = 'LINK_PROG_LOAD';
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind) VALUES (8500016, 551006, NULL, 1, 'SEQUENCE');
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, text, attached) VALUES (8500017, 551006, 8500016, 1, 'LITERAL', 'USB', 0);
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, text, attached) VALUES (8500018, 551006, 8500016, 2, 'LITERAL', 'PLOAD', 0);
INSERT INTO entry (id, layer_id, name, category_id, operation, redefines_id, description, difference_notes, notes, usage_mode, implemented) VALUES (560007, 550002, 'USB DSAVE', 1, 'ADD', NULL, 'Saves the data area for strings and arrays to a `.comx` file of the PC.', NULL, NULL, 'BOTH', 1);
INSERT INTO entry_source (entry_id, source_id, page, location) VALUES (560007, 530102, '9', NULL);
INSERT INTO entry_source (entry_id, source_id, page, location) VALUES (560007, 550101, NULL, 'Tab. $C047');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, source_id, page, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence, location) VALUES (562009, 560007, 1, NULL, NULL, 'USB DSAVE,filename', 530102, '9', NULL, NULL, NULL, NULL, NULL, NULL, 'MANUAL', NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (564015, 562009, 'filename', 'NONE', NULL, NULL, 'Name of the file on the PC, between quotation marks and without extension: the PC program adds `.comx`, `.bin`, `.ram`, `.img` or `.txt`.', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (9500089, 562009, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500090, 562009, 9500089, 1, 'LITERAL', 0, NULL, 'USB');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500091, 562009, 9500089, 2, 'LITERAL', 0, NULL, 'DSAVE');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500092, 562009, 9500089, 3, 'LITERAL', 0, NULL, ',');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (9500093, 562009, 9500089, 4, 'PARAMETER', 0, NULL, 564015, 500802);
INSERT INTO form_action (form_id, action_id, coverage, notes) SELECT 562009, id, 'FULL', 'To a file of the PC.' FROM action WHERE code = 'LINK_DATA_SAVE';
INSERT INTO firmware_command (id, firmware_id, position, name, syntax, description, evidence, source_id, page, entry_id, location) VALUES (551007, 530002, 11, 'Save the variables to the PC', 'USB DSAVE,filename', 'Saves the data area for strings and arrays to a `.comx` file of the PC.

Entry 7 of the command table (`$C047` in bank 0 of the card ROM): routine at `$C8C1` in the same bank; type `$11` (it switches the printer off (b4)).', 'MANUAL', 530102, '9', 560007, NULL);
INSERT INTO firmware_command_action (firmware_command_id, action_id, coverage, notes) SELECT 551007, id, 'FULL', 'To a file of the PC.' FROM action WHERE code = 'LINK_DATA_SAVE';
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind) VALUES (8500019, 551007, NULL, 1, 'SEQUENCE');
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, text, attached) VALUES (8500020, 551007, 8500019, 1, 'LITERAL', 'USB', 0);
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, text, attached) VALUES (8500021, 551007, 8500019, 2, 'LITERAL', 'DSAVE', 0);
INSERT INTO entry (id, layer_id, name, category_id, operation, redefines_id, description, difference_notes, notes, usage_mode, implemented) VALUES (560008, 550002, 'USB DLOAD', 1, 'ADD', NULL, 'Loads the data area for strings and arrays from a `.comx` file of the PC. With a string variable in front, a missing file does not stop the program: the string holds the error message (error 130 of the DOS) and is empty if the file was found.', NULL, NULL, 'BOTH', 1);
INSERT INTO entry_source (entry_id, source_id, page, location) VALUES (560008, 530102, '9', NULL);
INSERT INTO entry_source (entry_id, source_id, page, location) VALUES (560008, 550101, NULL, 'Tab. $C04C');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, source_id, page, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence, location) VALUES (562010, 560008, 1, NULL, 'Returns a string.', '[STR =] USB DLOAD,filename', 530102, '9', NULL, NULL, NULL, NULL, NULL, NULL, 'MANUAL', NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (564016, 562010, 'filename', 'NONE', NULL, NULL, 'Name of the file on the PC, between quotation marks and without extension: the PC program adds `.comx`, `.bin`, `.ram`, `.img` or `.txt`.', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (9500094, 562010, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500095, 562010, 9500094, 1, 'LITERAL', 0, NULL, 'USB');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500096, 562010, 9500094, 2, 'LITERAL', 0, NULL, 'DLOAD');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500097, 562010, 9500094, 3, 'LITERAL', 0, NULL, ',');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (9500098, 562010, 9500094, 4, 'PARAMETER', 0, NULL, 564016, 500802);
INSERT INTO form_action (form_id, action_id, coverage, notes) SELECT 562010, id, 'FULL', 'From a file of the PC.' FROM action WHERE code = 'LINK_DATA_LOAD';
INSERT INTO firmware_command (id, firmware_id, position, name, syntax, description, evidence, source_id, page, entry_id, location) VALUES (551008, 530002, 12, 'Load the variables from the PC', 'USB DLOAD,filename', 'Loads the data area for strings and arrays from a `.comx` file of the PC. With a string variable in front, a missing file does not stop the program: the string holds the error message (error 130 of the DOS) and is empty if the file was found.

Entry 8 of the command table (`$C04C` in bank 0 of the card ROM): routine at `$DA43` in the same bank; type `$13` (it can return a string or an integer (b1); it switches the printer off (b4)).', 'MANUAL', 530102, '9', 560008, NULL);
INSERT INTO firmware_command_action (firmware_command_id, action_id, coverage, notes) SELECT 551008, id, 'FULL', 'From a file of the PC.' FROM action WHERE code = 'LINK_DATA_LOAD';
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind) VALUES (8500022, 551008, NULL, 1, 'SEQUENCE');
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, text, attached) VALUES (8500023, 551008, 8500022, 1, 'LITERAL', 'USB', 0);
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, text, attached) VALUES (8500024, 551008, 8500022, 2, 'LITERAL', 'DLOAD', 0);
INSERT INTO entry (id, layer_id, name, category_id, operation, redefines_id, description, difference_notes, notes, usage_mode, implemented) VALUES (560009, 550002, 'USB CAT', 1, 'ADD', NULL, 'Shows the content of the current PC directory in the format of the COMX DOS catalogue. With `/W` the list is condensed to two names per line and the directories are marked with `*`.', NULL, NULL, 'BOTH', 1);
INSERT INTO entry_source (entry_id, source_id, page, location) VALUES (560009, 530102, '11', NULL);
INSERT INTO entry_source (entry_id, source_id, page, location) VALUES (560009, 550101, NULL, 'Tab. $C051');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, source_id, page, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence, location) VALUES (562011, 560009, 1, NULL, NULL, 'USB CAT [/W]', 530102, '11', NULL, NULL, NULL, NULL, NULL, NULL, 'MANUAL', NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (9500099, 562011, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500100, 562011, 9500099, 1, 'LITERAL', 0, NULL, 'USB');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500101, 562011, 9500099, 2, 'LITERAL', 0, NULL, 'CAT');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (9500102, 562011, 9500099, 3, 'OPTIONAL', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (9500103, 562011, 9500102, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500104, 562011, 9500103, 1, 'LITERAL', 0, NULL, '/');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500105, 562011, 9500103, 2, 'LITERAL', 0, NULL, 'W');
INSERT INTO form_action (form_id, action_id, coverage, notes) SELECT 562011, id, 'FULL', 'The directory of the PC.' FROM action WHERE code = 'DOS_DIRECTORY';
INSERT INTO firmware_command (id, firmware_id, position, name, syntax, description, evidence, source_id, page, entry_id, location) VALUES (551009, 530002, 13, 'List the PC directory', 'USB CAT [/W]', 'Shows the content of the current PC directory in the format of the COMX DOS catalogue. With `/W` the list is condensed to two names per line and the directories are marked with `*`.

Entry 9 of the command table (`$C051` in bank 0 of the card ROM): routine at `$CA34` in the same bank; type `$01` (no flag set).', 'MANUAL', 530102, '11', 560009, NULL);
INSERT INTO firmware_command_action (firmware_command_id, action_id, coverage, notes) SELECT 551009, id, 'FULL', 'The directory of the PC.' FROM action WHERE code = 'DOS_DIRECTORY';
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind) VALUES (8500025, 551009, NULL, 1, 'SEQUENCE');
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, text, attached) VALUES (8500026, 551009, 8500025, 1, 'LITERAL', 'USB', 0);
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, text, attached) VALUES (8500027, 551009, 8500025, 2, 'LITERAL', 'CAT', 0);
INSERT INTO entry (id, layer_id, name, category_id, operation, redefines_id, description, difference_notes, notes, usage_mode, implemented) VALUES (560010, 550002, 'USB CD', 1, 'ADD', NULL, 'Changes to a sub directory of the PC and gives back the current path (the last 127 characters if it is longer). Without a name nothing changes and the path is given; `..` goes up one level, and only one name per command is allowed.', NULL, NULL, 'BOTH', 1);
INSERT INTO entry_source (entry_id, source_id, page, location) VALUES (560010, 530102, '10', NULL);
INSERT INTO entry_source (entry_id, source_id, page, location) VALUES (560010, 550101, NULL, 'Tab. $C058');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, source_id, page, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence, location) VALUES (562012, 560010, 1, NULL, 'Returns a string.', '[STR =] USB CD [,dirname]', 530102, '10', NULL, NULL, NULL, NULL, NULL, NULL, 'MANUAL', NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (564017, 562012, 'dirname', 'NONE', NULL, NULL, 'Name of a sub directory of the current PC directory, between quotation marks.', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (9500106, 562012, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500107, 562012, 9500106, 1, 'LITERAL', 0, NULL, 'USB');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500108, 562012, 9500106, 2, 'LITERAL', 0, NULL, 'CD');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (9500109, 562012, 9500106, 3, 'OPTIONAL', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (9500110, 562012, 9500109, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500111, 562012, 9500110, 1, 'LITERAL', 0, NULL, ',');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (9500112, 562012, 9500110, 2, 'PARAMETER', 0, NULL, 564017, 500802);
INSERT INTO firmware_command (id, firmware_id, position, name, syntax, description, evidence, source_id, page, entry_id, location) VALUES (551010, 530002, 14, 'Change the PC directory', 'USB CD [,dirname]', 'Changes to a sub directory of the PC and gives back the current path (the last 127 characters if it is longer). Without a name nothing changes and the path is given; `..` goes up one level, and only one name per command is allowed.

Entry 10 of the command table (`$C058` in bank 0 of the card ROM): routine at `$C9E3` in the same bank; type `$03` (it can return a string or an integer (b1)).', 'MANUAL', 530102, '10', 560010, NULL);
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind) VALUES (8500028, 551010, NULL, 1, 'SEQUENCE');
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, text, attached) VALUES (8500029, 551010, 8500028, 1, 'LITERAL', 'USB', 0);
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, text, attached) VALUES (8500030, 551010, 8500028, 2, 'LITERAL', 'CD', 0);
INSERT INTO entry (id, layer_id, name, category_id, operation, redefines_id, description, difference_notes, notes, usage_mode, implemented) VALUES (560011, 550002, 'USB RTCFT', 1, 'ADD', NULL, 'Sets the FT bit of the real-time clock chip (an M48T58) to 0 or 1. Any other odd value counts as 1 and any other even value as 0.', NULL, NULL, 'BOTH', 1);
INSERT INTO entry_source (entry_id, source_id, page, location) VALUES (560011, 530102, '14', NULL);
INSERT INTO entry_source (entry_id, source_id, page, location) VALUES (560011, 550101, NULL, 'Tab. $C05E');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, source_id, page, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence, location) VALUES (562013, 560011, 1, NULL, NULL, 'USB RTCFT (state)', 530102, '14', NULL, NULL, NULL, NULL, NULL, NULL, 'MANUAL', NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (564018, 562013, 'state', 'NONE', NULL, NULL, 'Value of the FT bit of the real-time clock, 0 or 1.', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (9500113, 562013, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500114, 562013, 9500113, 1, 'LITERAL', 0, NULL, 'USB');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500115, 562013, 9500113, 2, 'LITERAL', 0, NULL, 'RTCFT');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500116, 562013, 9500113, 3, 'LITERAL', 0, NULL, '(');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (9500117, 562013, 9500113, 4, 'PARAMETER', 0, NULL, 564018, 500801);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500118, 562013, 9500113, 5, 'LITERAL', 0, NULL, ')');
INSERT INTO firmware_command (id, firmware_id, position, name, syntax, description, evidence, source_id, page, entry_id, location) VALUES (551011, 530002, 15, 'Set the FT bit of the clock chip', 'USB RTCFT (state)', 'Sets the FT bit of the real-time clock chip (an M48T58) to 0 or 1. Any other odd value counts as 1 and any other even value as 0.

Entry 11 of the command table (`$C05E` in bank 0 of the card ROM): routine at `$D22A` in bank 6 (slot code `$D0`); type `$11` (it switches the printer off (b4)).', 'MANUAL', 530102, '14', 560011, NULL);
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind) VALUES (8500031, 551011, NULL, 1, 'SEQUENCE');
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, text, attached) VALUES (8500032, 551011, 8500031, 1, 'LITERAL', 'USB', 0);
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, text, attached) VALUES (8500033, 551011, 8500031, 2, 'LITERAL', 'RTCFT', 0);
INSERT INTO entry (id, layer_id, name, category_id, operation, redefines_id, description, difference_notes, notes, usage_mode, implemented) VALUES (560012, 550002, 'USB RTCPC', 1, 'ADD', NULL, 'Reads the date and time of the PC and sets the clock chip to it. The date format and the 12 or 24 hour format of the PC are stored in the NVRAM for `USB DATE` and `USB TIME`.', NULL, NULL, 'BOTH', 1);
INSERT INTO entry_source (entry_id, source_id, page, location) VALUES (560012, 530102, '14', NULL);
INSERT INTO entry_source (entry_id, source_id, page, location) VALUES (560012, 550101, NULL, 'Tab. $C068');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, source_id, page, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence, location) VALUES (562014, 560012, 1, NULL, NULL, 'USB RTCPC', 530102, '14', NULL, NULL, NULL, NULL, NULL, NULL, 'MANUAL', NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (9500119, 562014, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500120, 562014, 9500119, 1, 'LITERAL', 0, NULL, 'USB');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500121, 562014, 9500119, 2, 'LITERAL', 0, NULL, 'RTCPC');
INSERT INTO firmware_command (id, firmware_id, position, name, syntax, description, evidence, source_id, page, entry_id, location) VALUES (551012, 530002, 16, 'Set the clock from the PC', 'USB RTCPC', 'Reads the date and time of the PC and sets the clock chip to it. The date format and the 12 or 24 hour format of the PC are stored in the NVRAM for `USB DATE` and `USB TIME`.

Entry 12 of the command table (`$C068` in bank 0 of the card ROM): routine at `$CD77` in the same bank; type `$11` (it switches the printer off (b4)).', 'MANUAL', 530102, '14', 560012, NULL);
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind) VALUES (8500034, 551012, NULL, 1, 'SEQUENCE');
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, text, attached) VALUES (8500035, 551012, 8500034, 1, 'LITERAL', 'USB', 0);
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, text, attached) VALUES (8500036, 551012, 8500034, 2, 'LITERAL', 'RTCPC', 0);
INSERT INTO entry (id, layer_id, name, category_id, operation, redefines_id, description, difference_notes, notes, usage_mode, implemented) VALUES (560013, 550002, 'USB VER', 1, 'ADD', NULL, 'Shows the version, copyright and date of the firmware.', NULL, NULL, 'BOTH', 1);
INSERT INTO entry_source (entry_id, source_id, page, location) VALUES (560013, 530102, '50', NULL);
INSERT INTO entry_source (entry_id, source_id, page, location) VALUES (560013, 550101, NULL, 'Tab. $C071');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, source_id, page, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence, location) VALUES (562015, 560013, 1, NULL, NULL, 'USB VER', 530102, '50', NULL, NULL, NULL, NULL, NULL, NULL, 'MANUAL', NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (9500122, 562015, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500123, 562015, 9500122, 1, 'LITERAL', 0, NULL, 'USB');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500124, 562015, 9500122, 2, 'LITERAL', 0, NULL, 'VER');
INSERT INTO firmware_command (id, firmware_id, position, name, syntax, description, evidence, source_id, page, entry_id, location) VALUES (551013, 530002, 17, 'Show the version', 'USB VER', 'Shows the version, copyright and date of the firmware.

Entry 13 of the command table (`$C071` in bank 0 of the card ROM): routine at `$DD08` in bank 1 (slot code `$30`); type `$01` (no flag set).', 'MANUAL', 530102, '50', 560013, NULL);
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind) VALUES (8500037, 551013, NULL, 1, 'SEQUENCE');
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, text, attached) VALUES (8500038, 551013, 8500037, 1, 'LITERAL', 'USB', 0);
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, text, attached) VALUES (8500039, 551013, 8500037, 2, 'LITERAL', 'VER', 0);
INSERT INTO entry (id, layer_id, name, category_id, operation, redefines_id, description, difference_notes, notes, usage_mode, implemented) VALUES (560014, 550002, 'USB MKDIR', 1, 'ADD', NULL, 'Creates a sub directory on the PC.', NULL, NULL, 'BOTH', 1);
INSERT INTO entry_source (entry_id, source_id, page, location) VALUES (560014, 530102, '10', NULL);
INSERT INTO entry_source (entry_id, source_id, page, location) VALUES (560014, 550101, NULL, 'Tab. $C079');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, source_id, page, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence, location) VALUES (562016, 560014, 1, NULL, NULL, 'USB MKDIR,dirname', 530102, '10', NULL, NULL, NULL, NULL, NULL, NULL, 'MANUAL', NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (564019, 562016, 'dirname', 'NONE', NULL, NULL, 'Name of a sub directory of the current PC directory, between quotation marks.', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (9500125, 562016, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500126, 562016, 9500125, 1, 'LITERAL', 0, NULL, 'USB');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500127, 562016, 9500125, 2, 'LITERAL', 0, NULL, 'MKDIR');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500128, 562016, 9500125, 3, 'LITERAL', 0, NULL, ',');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (9500129, 562016, 9500125, 4, 'PARAMETER', 0, NULL, 564019, 500802);
INSERT INTO firmware_command (id, firmware_id, position, name, syntax, description, evidence, source_id, page, entry_id, location) VALUES (551014, 530002, 18, 'Create a PC directory', 'USB MKDIR,dirname', 'Creates a sub directory on the PC.

Entry 14 of the command table (`$C079` in bank 0 of the card ROM): routine at `$CA1B` in the same bank; type `$11` (it switches the printer off (b4)).', 'MANUAL', 530102, '10', 560014, NULL);
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind) VALUES (8500040, 551014, NULL, 1, 'SEQUENCE');
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, text, attached) VALUES (8500041, 551014, 8500040, 1, 'LITERAL', 'USB', 0);
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, text, attached) VALUES (8500042, 551014, 8500040, 2, 'LITERAL', 'MKDIR', 0);
INSERT INTO entry (id, layer_id, name, category_id, operation, redefines_id, description, difference_notes, notes, usage_mode, implemented) VALUES (560015, 550002, 'USB RMDIR', 1, 'ADD', NULL, 'Removes a sub directory on the PC.', NULL, NULL, 'BOTH', 1);
INSERT INTO entry_source (entry_id, source_id, page, location) VALUES (560015, 530102, '11', NULL);
INSERT INTO entry_source (entry_id, source_id, page, location) VALUES (560015, 550101, NULL, 'Tab. $C082');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, source_id, page, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence, location) VALUES (562017, 560015, 1, NULL, NULL, 'USB RMDIR,dirname', 530102, '11', NULL, NULL, NULL, NULL, NULL, NULL, 'MANUAL', NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (564020, 562017, 'dirname', 'NONE', NULL, NULL, 'Name of a sub directory of the current PC directory, between quotation marks.', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (9500130, 562017, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500131, 562017, 9500130, 1, 'LITERAL', 0, NULL, 'USB');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500132, 562017, 9500130, 2, 'LITERAL', 0, NULL, 'RMDIR');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500133, 562017, 9500130, 3, 'LITERAL', 0, NULL, ',');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (9500134, 562017, 9500130, 4, 'PARAMETER', 0, NULL, 564020, 500802);
INSERT INTO firmware_command (id, firmware_id, position, name, syntax, description, evidence, source_id, page, entry_id, location) VALUES (551015, 530002, 19, 'Remove a PC directory', 'USB RMDIR,dirname', 'Removes a sub directory on the PC.

Entry 15 of the command table (`$C082` in bank 0 of the card ROM): routine at `$CC45` in the same bank; type `$11` (it switches the printer off (b4)).', 'MANUAL', 530102, '11', 560015, NULL);
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind) VALUES (8500043, 551015, NULL, 1, 'SEQUENCE');
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, text, attached) VALUES (8500044, 551015, 8500043, 1, 'LITERAL', 'USB', 0);
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, text, attached) VALUES (8500045, 551015, 8500043, 2, 'LITERAL', 'RMDIR', 0);
INSERT INTO entry (id, layer_id, name, category_id, operation, redefines_id, description, difference_notes, notes, usage_mode, implemented) VALUES (560016, 550002, 'USB DEL', 1, 'ADD', NULL, 'Deletes a file of the PC. Without an option it is the `.comx` file; `A` deletes the file of all five types (`.comx`, `.bin`, `.img`, `.ram`, `.txt`), `B`, `I`, `R` and `T` the binary, image, RAM bank and text file, and `X` also the back-up files. With a string variable in front, a failure does not stop the program: the string holds the error message.', NULL, NULL, 'BOTH', 1);
INSERT INTO entry_source (entry_id, source_id, page, location) VALUES (560016, 530102, '10', NULL);
INSERT INTO entry_source (entry_id, source_id, page, location) VALUES (560016, 550101, NULL, 'Tab. $C08B');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, source_id, page, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence, location) VALUES (562018, 560016, 1, NULL, 'Returns a string.', '[STR =] USB DEL,filename [,A] [,B] [,I] [,R] [,T] [,X]', 530102, '10', NULL, NULL, NULL, NULL, NULL, NULL, 'MANUAL', NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (564021, 562018, 'filename', 'NONE', NULL, NULL, 'Name of the file on the PC, between quotation marks and without extension: the PC program adds `.comx`, `.bin`, `.ram`, `.img` or `.txt`.', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (9500135, 562018, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500136, 562018, 9500135, 1, 'LITERAL', 0, NULL, 'USB');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500137, 562018, 9500135, 2, 'LITERAL', 0, NULL, 'DEL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500138, 562018, 9500135, 3, 'LITERAL', 0, NULL, ',');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (9500139, 562018, 9500135, 4, 'PARAMETER', 0, NULL, 564021, 500802);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (9500140, 562018, 9500135, 5, 'OPTIONAL', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (9500141, 562018, 9500140, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500142, 562018, 9500141, 1, 'LITERAL', 0, NULL, ',');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500143, 562018, 9500141, 2, 'LITERAL', 0, NULL, 'A');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (9500144, 562018, 9500135, 6, 'OPTIONAL', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (9500145, 562018, 9500144, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500146, 562018, 9500145, 1, 'LITERAL', 0, NULL, ',');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500147, 562018, 9500145, 2, 'LITERAL', 0, NULL, 'B');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (9500148, 562018, 9500135, 7, 'OPTIONAL', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (9500149, 562018, 9500148, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500150, 562018, 9500149, 1, 'LITERAL', 0, NULL, ',');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500151, 562018, 9500149, 2, 'LITERAL', 0, NULL, 'I');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (9500152, 562018, 9500135, 8, 'OPTIONAL', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (9500153, 562018, 9500152, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500154, 562018, 9500153, 1, 'LITERAL', 0, NULL, ',');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500155, 562018, 9500153, 2, 'LITERAL', 0, NULL, 'R');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (9500156, 562018, 9500135, 9, 'OPTIONAL', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (9500157, 562018, 9500156, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500158, 562018, 9500157, 1, 'LITERAL', 0, NULL, ',');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500159, 562018, 9500157, 2, 'LITERAL', 0, NULL, 'T');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (9500160, 562018, 9500135, 10, 'OPTIONAL', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (9500161, 562018, 9500160, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500162, 562018, 9500161, 1, 'LITERAL', 0, NULL, ',');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500163, 562018, 9500161, 2, 'LITERAL', 0, NULL, 'X');
INSERT INTO form_action (form_id, action_id, coverage, notes) SELECT 562018, id, 'FULL', 'A file of the PC.' FROM action WHERE code = 'DOS_DELETE';
INSERT INTO firmware_command (id, firmware_id, position, name, syntax, description, evidence, source_id, page, entry_id, location) VALUES (551016, 530002, 20, 'Delete a file on the PC', 'USB DEL,filename [,A] [,B] [,I] [,R] [,T] [,X]', 'Deletes a file of the PC. Without an option it is the `.comx` file; `A` deletes the file of all five types (`.comx`, `.bin`, `.img`, `.ram`, `.txt`), `B`, `I`, `R` and `T` the binary, image, RAM bank and text file, and `X` also the back-up files. With a string variable in front, a failure does not stop the program: the string holds the error message.

Entry 16 of the command table (`$C08B` in bank 0 of the card ROM): routine at `$CC77` in the same bank; type `$13` (it can return a string or an integer (b1); it switches the printer off (b4)).', 'MANUAL', 530102, '10', 560016, NULL);
INSERT INTO firmware_command_action (firmware_command_id, action_id, coverage, notes) SELECT 551016, id, 'FULL', 'A file of the PC.' FROM action WHERE code = 'DOS_DELETE';
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind) VALUES (8500046, 551016, NULL, 1, 'SEQUENCE');
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, text, attached) VALUES (8500047, 551016, 8500046, 1, 'LITERAL', 'USB', 0);
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, text, attached) VALUES (8500048, 551016, 8500046, 2, 'LITERAL', 'DEL', 0);
INSERT INTO entry (id, layer_id, name, category_id, operation, redefines_id, description, difference_notes, notes, usage_mode, implemented) VALUES (560017, 550002, 'USB OLD', 1, 'ADD', NULL, 'Recalls the program at the given start-of-program address, or at the default one. At the default address the recall works only if the original program began with `10 REM`.', NULL, NULL, 'BOTH', 1);
INSERT INTO entry_source (entry_id, source_id, page, location) VALUES (560017, 530102, '50', NULL);
INSERT INTO entry_source (entry_id, source_id, page, location) VALUES (560017, 550101, NULL, 'Tab. $C092');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, source_id, page, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence, location) VALUES (562019, 560017, 1, NULL, NULL, 'USB OLD [,address]', 530102, '50', NULL, NULL, NULL, NULL, NULL, NULL, 'MANUAL', NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (564022, 562019, 'address', 'NONE', NULL, NULL, 'Start address of the program to recall.', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (9500164, 562019, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500165, 562019, 9500164, 1, 'LITERAL', 0, NULL, 'USB');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500166, 562019, 9500164, 2, 'LITERAL', 0, NULL, 'OLD');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (9500167, 562019, 9500164, 3, 'OPTIONAL', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (9500168, 562019, 9500167, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500169, 562019, 9500168, 1, 'LITERAL', 0, NULL, ',');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (9500170, 562019, 9500168, 2, 'PARAMETER', 0, NULL, 564022, 500801);
INSERT INTO firmware_command (id, firmware_id, position, name, syntax, description, evidence, source_id, page, entry_id, location) VALUES (551017, 530002, 21, 'Restore the old program', 'USB OLD [,address]', 'Recalls the program at the given start-of-program address, or at the default one. At the default address the recall works only if the original program began with `10 REM`.

Entry 17 of the command table (`$C092` in bank 0 of the card ROM): routine at `$D255` in bank 6 (slot code `$D0`); type `$11` (it switches the printer off (b4)).', 'MANUAL', 530102, '50', 560017, NULL);
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind) VALUES (8500049, 551017, NULL, 1, 'SEQUENCE');
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, text, attached) VALUES (8500050, 551017, 8500049, 1, 'LITERAL', 'USB', 0);
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, text, attached) VALUES (8500051, 551017, 8500049, 2, 'LITERAL', 'OLD', 0);
INSERT INTO entry (id, layer_id, name, category_id, operation, redefines_id, description, difference_notes, notes, usage_mode, implemented) VALUES (560018, 550002, 'USB CLOCK', 1, 'ADD', NULL, 'Controls the clock at the top right of the screen: 0 removes and stops it, 1 shows it when no program is running, 2 shows it also while a program runs (software with its own interrupt routine may switch it off), 3 is the same as 0.', NULL, NULL, 'BOTH', 1);
INSERT INTO entry_source (entry_id, source_id, page, location) VALUES (560018, 530102, '14', NULL);
INSERT INTO entry_source (entry_id, source_id, page, location) VALUES (560018, 550101, NULL, 'Tab. $C09A');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, source_id, page, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence, location) VALUES (562020, 560018, 1, NULL, NULL, 'USB CLOCK (mode)', 530102, '14', NULL, NULL, NULL, NULL, NULL, NULL, 'MANUAL', NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (564023, 562020, 'mode', 'NONE', NULL, NULL, '0 to 3: off, shown when idle, always shown, off.', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (9500171, 562020, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500172, 562020, 9500171, 1, 'LITERAL', 0, NULL, 'USB');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500173, 562020, 9500171, 2, 'LITERAL', 0, NULL, 'CLOCK');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500174, 562020, 9500171, 3, 'LITERAL', 0, NULL, '(');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (9500175, 562020, 9500171, 4, 'PARAMETER', 0, NULL, 564023, 500801);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500176, 562020, 9500171, 5, 'LITERAL', 0, NULL, ')');
INSERT INTO firmware_command (id, firmware_id, position, name, syntax, description, evidence, source_id, page, entry_id, location) VALUES (551018, 530002, 22, 'Show the clock on the screen', 'USB CLOCK (mode)', 'Controls the clock at the top right of the screen: 0 removes and stops it, 1 shows it when no program is running, 2 shows it also while a program runs (software with its own interrupt routine may switch it off), 3 is the same as 0.

Entry 18 of the command table (`$C09A` in bank 0 of the card ROM): routine at `$CAB6` in bank 6 (slot code `$D0`); type `$11` (it switches the printer off (b4)).', 'MANUAL', 530102, '14', 560018, NULL);
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind) VALUES (8500052, 551018, NULL, 1, 'SEQUENCE');
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, text, attached) VALUES (8500053, 551018, 8500052, 1, 'LITERAL', 'USB', 0);
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, text, attached) VALUES (8500054, 551018, 8500052, 2, 'LITERAL', 'CLOCK', 0);
INSERT INTO entry (id, layer_id, name, category_id, operation, redefines_id, description, difference_notes, notes, usage_mode, implemented) VALUES (560019, 550002, 'USB DCHAR', 1, 'ADD', NULL, 'Bit 0 chooses 16 lines per character instead of 9 (8 on NTSC); bit 1 clears the new lines. With 1 or 3 the graphic capacity almost doubles; lines 10 to 16 show random shapes until `USB SHAPE` sets them, unless bit 1 is set. With 3 the screen editor is switched off and a `USB GRAPH` is run on return to the BASIC prompt. With 1 half of the lines are no longer shown: give state 0 to go back.', NULL, NULL, 'BOTH', 1);
INSERT INTO entry_source (entry_id, source_id, page, location) VALUES (560019, 530102, '41', NULL);
INSERT INTO entry_source (entry_id, source_id, page, location) VALUES (560019, 550101, NULL, 'Tab. $C0A4');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, source_id, page, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence, location) VALUES (562021, 560019, 1, NULL, NULL, 'USB DCHAR (state)', 530102, '41', NULL, NULL, NULL, NULL, NULL, NULL, 'MANUAL', NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (564024, 562021, 'state', 'NONE', NULL, NULL, '0 to 3: bit 0 sixteen lines, bit 1 clear the new lines.', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (9500177, 562021, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500178, 562021, 9500177, 1, 'LITERAL', 0, NULL, 'USB');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500179, 562021, 9500177, 2, 'LITERAL', 0, NULL, 'DCHAR');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500180, 562021, 9500177, 3, 'LITERAL', 0, NULL, '(');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (9500181, 562021, 9500177, 4, 'PARAMETER', 0, NULL, 564024, 500801);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500182, 562021, 9500177, 5, 'LITERAL', 0, NULL, ')');
INSERT INTO firmware_command (id, firmware_id, position, name, syntax, description, evidence, source_id, page, entry_id, location) VALUES (551019, 530002, 23, 'Double the character lines', 'USB DCHAR (state)', 'Bit 0 chooses 16 lines per character instead of 9 (8 on NTSC); bit 1 clears the new lines. With 1 or 3 the graphic capacity almost doubles; lines 10 to 16 show random shapes until `USB SHAPE` sets them, unless bit 1 is set. With 3 the screen editor is switched off and a `USB GRAPH` is run on return to the BASIC prompt. With 1 half of the lines are no longer shown: give state 0 to go back.

Entry 19 of the command table (`$C0A4` in bank 0 of the card ROM): routine at `$DD89` in bank 7 (slot code `$F0`); type `$11` (it switches the printer off (b4)).', 'MANUAL', 530102, '41', 560019, NULL);
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind) VALUES (8500055, 551019, NULL, 1, 'SEQUENCE');
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, text, attached) VALUES (8500056, 551019, 8500055, 1, 'LITERAL', 'USB', 0);
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, text, attached) VALUES (8500057, 551019, 8500055, 2, 'LITERAL', 'DCHAR', 0);
INSERT INTO entry (id, layer_id, name, category_id, operation, redefines_id, description, difference_notes, notes, usage_mode, implemented) VALUES (560020, 550002, 'USB CHAR', 1, 'ADD', NULL, 'Re-shapes the character set. Values 0 to 3 are kept in the NVRAM and used at the next start; 4 to 7 are not. The set is the standard COMX characters (0, 4), lower case by default and upper case on [[SHIFT]] (1, 5), upper case by default and lower case on [[SHIFT]] (2, 6) or the other way round (3, 7). Without a value the last set is shaped again. `COLOR` colours only part of the characters; a `USB CHAR` after it colours them all.', NULL, NULL, 'BOTH', 1);
INSERT INTO entry_source (entry_id, source_id, page, location) VALUES (560020, 530102, '17', NULL);
INSERT INTO entry_source (entry_id, source_id, page, location) VALUES (560020, 550101, NULL, 'Tab. $C0AE');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, source_id, page, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence, location) VALUES (562022, 560020, 1, NULL, NULL, 'USB CHAR [(character_set)]', 530102, '17', NULL, NULL, NULL, NULL, NULL, NULL, 'MANUAL', NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (564025, 562022, 'character_set', 'NONE', NULL, NULL, '0 to 7: the character set; 4 to 7 are not kept.', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (9500183, 562022, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500184, 562022, 9500183, 1, 'LITERAL', 0, NULL, 'USB');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500185, 562022, 9500183, 2, 'LITERAL', 0, NULL, 'CHAR');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (9500186, 562022, 9500183, 3, 'OPTIONAL', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (9500187, 562022, 9500186, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500188, 562022, 9500187, 1, 'LITERAL', 0, NULL, '(');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (9500189, 562022, 9500187, 2, 'PARAMETER', 0, NULL, 564025, 500801);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500190, 562022, 9500187, 3, 'LITERAL', 0, NULL, ')');
INSERT INTO form_action (form_id, action_id, coverage, notes) SELECT 562022, id, 'PARTIAL', 'The whole character set.' FROM action WHERE code = 'SCREEN_DEFINE_CHAR';
INSERT INTO firmware_command (id, firmware_id, position, name, syntax, description, evidence, source_id, page, entry_id, location) VALUES (551020, 530002, 24, 'Choose the character set', 'USB CHAR [(character_set)]', 'Re-shapes the character set. Values 0 to 3 are kept in the NVRAM and used at the next start; 4 to 7 are not. The set is the standard COMX characters (0, 4), lower case by default and upper case on [[SHIFT]] (1, 5), upper case by default and lower case on [[SHIFT]] (2, 6) or the other way round (3, 7). Without a value the last set is shaped again. `COLOR` colours only part of the characters; a `USB CHAR` after it colours them all.

Entry 20 of the command table (`$C0AE` in bank 0 of the card ROM): routine at `$D98D` in bank 1 (slot code `$30`); type `$11` (it switches the printer off (b4)).', 'MANUAL', 530102, '17', 560020, NULL);
INSERT INTO firmware_command_action (firmware_command_id, action_id, coverage, notes) SELECT 551020, id, 'PARTIAL', 'The whole character set.' FROM action WHERE code = 'SCREEN_DEFINE_CHAR';
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind) VALUES (8500058, 551020, NULL, 1, 'SEQUENCE');
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, text, attached) VALUES (8500059, 551020, 8500058, 1, 'LITERAL', 'USB', 0);
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, text, attached) VALUES (8500060, 551020, 8500058, 2, 'LITERAL', 'CHAR', 0);
INSERT INTO entry (id, layer_id, name, category_id, operation, redefines_id, description, difference_notes, notes, usage_mode, implemented) VALUES (560021, 550002, 'USB JOY', 1, 'ADD', NULL, 'Reads joystick 1 or 2 and gives the value, or prints it.', NULL, NULL, 'BOTH', 1);
INSERT INTO entry_source (entry_id, source_id, page, location) VALUES (560021, 530102, '25', NULL);
INSERT INTO entry_source (entry_id, source_id, page, location) VALUES (560021, 550101, NULL, 'Tab. $C0B7');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, source_id, page, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence, location) VALUES (562023, 560021, 1, NULL, 'Returns an integer.', 'INT = USB JOY (joystick)', 530102, '25', NULL, NULL, NULL, NULL, NULL, NULL, 'MANUAL', NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (564026, 562023, 'joystick', 'NONE', NULL, NULL, '1 or 2: the joystick.', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (9500191, 562023, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500192, 562023, 9500191, 1, 'LITERAL', 0, NULL, 'USB');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500193, 562023, 9500191, 2, 'LITERAL', 0, NULL, 'JOY');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500194, 562023, 9500191, 3, 'LITERAL', 0, NULL, '(');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (9500195, 562023, 9500191, 4, 'PARAMETER', 0, NULL, 564026, 500801);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500196, 562023, 9500191, 5, 'LITERAL', 0, NULL, ')');
INSERT INTO form_action (form_id, action_id, coverage, notes) SELECT 562023, id, 'FULL', NULL FROM action WHERE code = 'IO_JOYSTICK';
INSERT INTO firmware_command (id, firmware_id, position, name, syntax, description, evidence, source_id, page, entry_id, location) VALUES (551021, 530002, 25, 'Read a joystick', 'USB JOY (joystick)', 'Reads joystick 1 or 2 and gives the value, or prints it.

Entry 21 of the command table (`$C0B7` in bank 0 of the card ROM): routine at `$DA13` in the same bank; type `$16` (a value is always returned (b0 = 0); it can return a string or an integer (b1); it leaves the USB routine and goes back to BASIC (b2); it switches the printer off (b4)).', 'MANUAL', 530102, '25', 560021, NULL);
INSERT INTO firmware_command_action (firmware_command_id, action_id, coverage, notes) SELECT 551021, id, 'FULL', NULL FROM action WHERE code = 'IO_JOYSTICK';
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind) VALUES (8500061, 551021, NULL, 1, 'SEQUENCE');
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, text, attached) VALUES (8500062, 551021, 8500061, 1, 'LITERAL', 'USB', 0);
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, text, attached) VALUES (8500063, 551021, 8500061, 2, 'LITERAL', 'JOY', 0);
INSERT INTO entry (id, layer_id, name, category_id, operation, redefines_id, description, difference_notes, notes, usage_mode, implemented) VALUES (560022, 550002, 'USB LINE', 1, 'ADD', NULL, 'Without arguments it switches off the F&M screen editor and uses the line editor of the COMX. With five arguments it draws a line from one point to another on the graphic screen, with the origin at the bottom left (unlike the text positions). The colour is one of 1 to 8; only one colour per 6 pixels of a row and per character cell can show.', NULL, NULL, 'BOTH', 1);
INSERT INTO entry_source (entry_id, source_id, page, location) VALUES (560022, 530102, '16, 40', NULL);
INSERT INTO entry_source (entry_id, source_id, page, location) VALUES (560022, 550101, NULL, 'Tab. $C0BE');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, source_id, page, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence, location) VALUES (562024, 560022, 1, 'Use the COMX line editor', NULL, 'USB LINE', 530102, '16, 40', NULL, NULL, NULL, NULL, NULL, NULL, 'MANUAL', NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (9500197, 562024, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500198, 562024, 9500197, 1, 'LITERAL', 0, NULL, 'USB');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500199, 562024, 9500197, 2, 'LITERAL', 0, NULL, 'LINE');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, source_id, page, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence, location) VALUES (562025, 560022, 2, 'Draw a line', NULL, 'USB LINE (x, y, color, x2, y2)', 530102, '16, 40', NULL, NULL, NULL, NULL, NULL, NULL, 'MANUAL', NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (564027, 562025, 'x', 'NONE', NULL, NULL, 'Horizontal position of the start.', 'MANUAL');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (564028, 562025, 'y', 'NONE', NULL, NULL, 'Vertical position of the start.', 'MANUAL');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (564029, 562025, 'color', 'NONE', NULL, NULL, 'Colour number, 1 (black) to 8 (white), as in the screen colours of the COMX.', 'MANUAL');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (564030, 562025, 'x2', 'NONE', NULL, NULL, 'Horizontal position of the end.', 'MANUAL');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (564031, 562025, 'y2', 'NONE', NULL, NULL, 'Vertical position of the end.', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (9500200, 562025, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500201, 562025, 9500200, 1, 'LITERAL', 0, NULL, 'USB');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500202, 562025, 9500200, 2, 'LITERAL', 0, NULL, 'LINE');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500203, 562025, 9500200, 3, 'LITERAL', 0, NULL, '(');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (9500204, 562025, 9500200, 4, 'PARAMETER', 0, NULL, 564027, 500801);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500205, 562025, 9500200, 5, 'LITERAL', 0, NULL, ',');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (9500206, 562025, 9500200, 6, 'PARAMETER', 0, NULL, 564028, 500801);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500207, 562025, 9500200, 7, 'LITERAL', 0, NULL, ',');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (9500208, 562025, 9500200, 8, 'PARAMETER', 0, NULL, 564029, 500801);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500209, 562025, 9500200, 9, 'LITERAL', 0, NULL, ',');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (9500210, 562025, 9500200, 10, 'PARAMETER', 0, NULL, 564030, 500801);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500211, 562025, 9500200, 11, 'LITERAL', 0, NULL, ',');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (9500212, 562025, 9500200, 12, 'PARAMETER', 0, NULL, 564031, 500801);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500213, 562025, 9500200, 13, 'LITERAL', 0, NULL, ')');
INSERT INTO form_action (form_id, action_id, coverage, notes) SELECT 562025, id, 'PARTIAL', 'The form with arguments.' FROM action WHERE code = 'PLOT_LINE';
INSERT INTO firmware_command (id, firmware_id, position, name, syntax, description, evidence, source_id, page, entry_id, location) VALUES (551022, 530002, 26, 'Use the line editor, or draw a line', 'USB LINE', 'Without arguments it switches off the F&M screen editor and uses the line editor of the COMX. With five arguments it draws a line from one point to another on the graphic screen, with the origin at the bottom left (unlike the text positions). The colour is one of 1 to 8; only one colour per 6 pixels of a row and per character cell can show.

Other forms: `USB LINE (x, y, color, x2, y2)`.

Entry 22 of the command table (`$C0BE` in bank 0 of the card ROM): routine at `$D2E2` in bank 6 (slot code `$D0`); type `$11` (it switches the printer off (b4)).', 'MANUAL', 530102, '16, 40', 560022, NULL);
INSERT INTO firmware_command_action (firmware_command_id, action_id, coverage, notes) SELECT 551022, id, 'PARTIAL', 'The form with arguments.' FROM action WHERE code = 'PLOT_LINE';
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind) VALUES (8500064, 551022, NULL, 1, 'SEQUENCE');
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, text, attached) VALUES (8500065, 551022, 8500064, 1, 'LITERAL', 'USB', 0);
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, text, attached) VALUES (8500066, 551022, 8500064, 2, 'LITERAL', 'LINE', 0);
INSERT INTO entry (id, layer_id, name, category_id, operation, redefines_id, description, difference_notes, notes, usage_mode, implemented) VALUES (560023, 550002, 'USB SCREEN', 1, 'ADD', NULL, 'Without an argument it activates the F&M screen editor and clears the screen. With a colour number (1 black, 2 green, 3 blue, 4 cyan, 5 red, 6 yellow, 7 magenta, 8 white) it sets the background colour now and at start-up: unlike `SCREEN`, the value is kept in the NVRAM. The start-up colour is black unless set.', NULL, NULL, 'BOTH', 1);
INSERT INTO entry_source (entry_id, source_id, page, location) VALUES (560023, 530102, '16', NULL);
INSERT INTO entry_source (entry_id, source_id, page, location) VALUES (560023, 550101, NULL, 'Tab. $C0C7');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, source_id, page, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence, location) VALUES (562026, 560023, 1, 'Use the F&M screen editor', NULL, 'USB SCREEN', 530102, '16', NULL, NULL, NULL, NULL, NULL, NULL, 'MANUAL', NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (9500214, 562026, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500215, 562026, 9500214, 1, 'LITERAL', 0, NULL, 'USB');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500216, 562026, 9500214, 2, 'LITERAL', 0, NULL, 'SCREEN');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, source_id, page, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence, location) VALUES (562027, 560023, 2, 'Set the start-up background colour', NULL, 'USB SCREEN (color)', 530102, '16', NULL, NULL, NULL, NULL, NULL, NULL, 'MANUAL', NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (564032, 562027, 'color', 'NONE', NULL, NULL, 'Colour number, 1 (black) to 8 (white).', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (9500217, 562027, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500218, 562027, 9500217, 1, 'LITERAL', 0, NULL, 'USB');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500219, 562027, 9500217, 2, 'LITERAL', 0, NULL, 'SCREEN');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500220, 562027, 9500217, 3, 'LITERAL', 0, NULL, '(');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (9500221, 562027, 9500217, 4, 'PARAMETER', 0, NULL, 564032, 500801);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500222, 562027, 9500217, 5, 'LITERAL', 0, NULL, ')');
INSERT INTO form_action (form_id, action_id, coverage, notes) SELECT 562027, id, 'PARTIAL', 'The form with a colour; it is also kept for the next start.' FROM action WHERE code = 'SCREEN_BACKGROUND';
INSERT INTO firmware_command (id, firmware_id, position, name, syntax, description, evidence, source_id, page, entry_id, location) VALUES (551023, 530002, 27, 'Use the screen editor, or set the start-up background', 'USB SCREEN', 'Without an argument it activates the F&M screen editor and clears the screen. With a colour number (1 black, 2 green, 3 blue, 4 cyan, 5 red, 6 yellow, 7 magenta, 8 white) it sets the background colour now and at start-up: unlike `SCREEN`, the value is kept in the NVRAM. The start-up colour is black unless set.

Other forms: `USB SCREEN (color)`.

Entry 23 of the command table (`$C0C7` in bank 0 of the card ROM): routine at `$D314` in bank 6 (slot code `$D0`); type `$11` (it switches the printer off (b4)).', 'MANUAL', 530102, '16', 560023, NULL);
INSERT INTO firmware_command_action (firmware_command_id, action_id, coverage, notes) SELECT 551023, id, 'PARTIAL', 'The form with a colour; it is also kept for the next start.' FROM action WHERE code = 'SCREEN_BACKGROUND';
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind) VALUES (8500067, 551023, NULL, 1, 'SEQUENCE');
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, text, attached) VALUES (8500068, 551023, 8500067, 1, 'LITERAL', 'USB', 0);
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, text, attached) VALUES (8500069, 551023, 8500067, 2, 'LITERAL', 'SCREEN', 0);
INSERT INTO entry (id, layer_id, name, category_id, operation, redefines_id, description, difference_notes, notes, usage_mode, implemented) VALUES (560024, 550002, 'USB LOGOTUNE', 1, 'ADD', NULL, 'Switches the tune of the start-up screen on (1) or off (0); the state is kept in the NVRAM.', NULL, NULL, 'BOTH', 1);
INSERT INTO entry_source (entry_id, source_id, page, location) VALUES (560024, 530102, '17', NULL);
INSERT INTO entry_source (entry_id, source_id, page, location) VALUES (560024, 550101, NULL, 'Tab. $C0CD');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, source_id, page, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence, location) VALUES (562028, 560024, 1, NULL, NULL, 'USB LOGOTUNE (state)', 530102, '17', NULL, NULL, NULL, NULL, NULL, NULL, 'MANUAL', NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (564033, 562028, 'state', 'NONE', NULL, NULL, '0 or 1: off or on.', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (9500223, 562028, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500224, 562028, 9500223, 1, 'LITERAL', 0, NULL, 'USB');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500225, 562028, 9500223, 2, 'LITERAL', 0, NULL, 'LOGOTUNE');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500226, 562028, 9500223, 3, 'LITERAL', 0, NULL, '(');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (9500227, 562028, 9500223, 4, 'PARAMETER', 0, NULL, 564033, 500801);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500228, 562028, 9500223, 5, 'LITERAL', 0, NULL, ')');
INSERT INTO firmware_command (id, firmware_id, position, name, syntax, description, evidence, source_id, page, entry_id, location) VALUES (551024, 530002, 28, 'Switch the start-up tune on or off', 'USB LOGOTUNE (state)', 'Switches the tune of the start-up screen on (1) or off (0); the state is kept in the NVRAM.

Entry 24 of the command table (`$C0CD` in bank 0 of the card ROM): routine at `$D9F2` in bank 6 (slot code `$D0`); type `$11` (it switches the printer off (b4)).', 'MANUAL', 530102, '17', 560024, NULL);
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind) VALUES (8500070, 551024, NULL, 1, 'SEQUENCE');
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, text, attached) VALUES (8500071, 551024, 8500070, 1, 'LITERAL', 'USB', 0);
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, text, attached) VALUES (8500072, 551024, 8500070, 2, 'LITERAL', 'LOGOTUNE', 0);
INSERT INTO entry (id, layer_id, name, category_id, operation, redefines_id, description, difference_notes, notes, usage_mode, implemented) VALUES (560025, 550002, 'USB GO', 1, 'ADD', NULL, '`USB GO40` switches the 80-column card off and goes back to the normal 40-column video; BASIC commands after a colon on the same line are ignored. `USB GO80` switches the 80-column card on. With x it sets the automatic start of the card: on (1) or off (0); no start-up screen is shown, and on a reset the machine asks for a warm (W) or cold (other key) start.', NULL, NULL, 'BOTH', 1);
INSERT INTO entry_source (entry_id, source_id, page, location) VALUES (560025, 530102, '18', NULL);
INSERT INTO entry_source (entry_id, source_id, page, location) VALUES (560025, 550101, NULL, 'Tab. $C0D8');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, source_id, page, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence, location) VALUES (562029, 560025, 1, 'Back to 40 columns', NULL, 'USB GO40', 530102, '18', NULL, NULL, NULL, NULL, NULL, NULL, 'MANUAL', NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (9500229, 562029, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500230, 562029, 9500229, 1, 'LITERAL', 0, NULL, 'USB');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500231, 562029, 9500229, 2, 'LITERAL', 0, NULL, 'GO40');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, source_id, page, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence, location) VALUES (562030, 560025, 2, 'Use the 80-column card', NULL, 'USB GO80 [(state)]', 530102, '18', NULL, NULL, NULL, NULL, NULL, NULL, 'MANUAL', NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (564034, 562030, 'state', 'NONE', NULL, NULL, '0 or 1: automatic start of the 80-column card off or on.', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (9500232, 562030, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500233, 562030, 9500232, 1, 'LITERAL', 0, NULL, 'USB');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500234, 562030, 9500232, 2, 'LITERAL', 0, NULL, 'GO80');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (9500235, 562030, 9500232, 3, 'OPTIONAL', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (9500236, 562030, 9500235, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500237, 562030, 9500236, 1, 'LITERAL', 0, NULL, '(');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (9500238, 562030, 9500236, 2, 'PARAMETER', 0, NULL, 564034, 500801);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500239, 562030, 9500236, 3, 'LITERAL', 0, NULL, ')');
INSERT INTO firmware_command (id, firmware_id, position, name, syntax, description, evidence, source_id, page, entry_id, location) VALUES (551025, 530002, 29, 'Switch between 40 and 80 columns', 'USB GO40', '`USB GO40` switches the 80-column card off and goes back to the normal 40-column video; BASIC commands after a colon on the same line are ignored. `USB GO80` switches the 80-column card on. With x it sets the automatic start of the card: on (1) or off (0); no start-up screen is shown, and on a reset the machine asks for a warm (W) or cold (other key) start.

Other forms: `USB GO80 [(state)]`.

Entry 25 of the command table (`$C0D8` in bank 0 of the card ROM): routine at `$DA0C` in bank 6 (slot code `$D0`); type `$11` (it switches the printer off (b4)).', 'MANUAL', 530102, '18', 560025, NULL);
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind) VALUES (8500073, 551025, NULL, 1, 'SEQUENCE');
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, text, attached) VALUES (8500074, 551025, 8500073, 1, 'LITERAL', 'USB', 0);
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, text, attached) VALUES (8500075, 551025, 8500073, 2, 'LITERAL', 'GO40', 0);
INSERT INTO entry (id, layer_id, name, category_id, operation, redefines_id, description, difference_notes, notes, usage_mode, implemented) VALUES (560026, 550002, 'USB BOOTMSG', 1, 'ADD', NULL, 'Switches the warm-start message of the start-up screen on (1) or off (0); the state is kept in the NVRAM.', NULL, NULL, 'BOTH', 1);
INSERT INTO entry_source (entry_id, source_id, page, location) VALUES (560026, 530102, '18', NULL);
INSERT INTO entry_source (entry_id, source_id, page, location) VALUES (560026, 550101, NULL, 'Tab. $C0DF');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, source_id, page, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence, location) VALUES (562031, 560026, 1, NULL, NULL, 'USB BOOTMSG (state)', 530102, '18', NULL, NULL, NULL, NULL, NULL, NULL, 'MANUAL', NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (564035, 562031, 'state', 'NONE', NULL, NULL, '0 or 1: off or on.', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (9500240, 562031, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500241, 562031, 9500240, 1, 'LITERAL', 0, NULL, 'USB');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500242, 562031, 9500240, 2, 'LITERAL', 0, NULL, 'BOOTMSG');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500243, 562031, 9500240, 3, 'LITERAL', 0, NULL, '(');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (9500244, 562031, 9500240, 4, 'PARAMETER', 0, NULL, 564035, 500801);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500245, 562031, 9500240, 5, 'LITERAL', 0, NULL, ')');
INSERT INTO firmware_command (id, firmware_id, position, name, syntax, description, evidence, source_id, page, entry_id, location) VALUES (551026, 530002, 30, 'Switch the warm-start message on or off', 'USB BOOTMSG (state)', 'Switches the warm-start message of the start-up screen on (1) or off (0); the state is kept in the NVRAM.

Entry 26 of the command table (`$C0DF` in bank 0 of the card ROM): routine at `$DA62` in bank 6 (slot code `$D0`); type `$11` (it switches the printer off (b4)).', 'MANUAL', 530102, '18', 560026, NULL);
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind) VALUES (8500076, 551026, NULL, 1, 'SEQUENCE');
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, text, attached) VALUES (8500077, 551026, 8500076, 1, 'LITERAL', 'USB', 0);
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, text, attached) VALUES (8500078, 551026, 8500076, 2, 'LITERAL', 'BOOTMSG', 0);
INSERT INTO entry (id, layer_id, name, category_id, operation, redefines_id, description, difference_notes, notes, usage_mode, implemented) VALUES (560027, 550002, 'USB SYSDEF', 1, 'ADD', NULL, 'Writes the default values to the NVRAM system area: boot message and logo tune on, screen editor on, standard characters, clock display off, date format dd/mm/yy, 24-hour time, 80-column auto boot off, colours screen 1, colour 12 and tone 0, volume 4, online on, flash off, and the printer settings (serial printer: 600 baud, 8 bits, no parity, LF, 2 stop bits, CR pause 5). The screen is cleared if the screen editor is not active; the start of the NVRAM software area is not changed (use `USB NVSTART`).', NULL, NULL, 'BOTH', 1);
INSERT INTO entry_source (entry_id, source_id, page, location) VALUES (560027, 530102, '18', NULL);
INSERT INTO entry_source (entry_id, source_id, page, location) VALUES (560027, 550101, NULL, 'Tab. $C0EB');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, source_id, page, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence, location) VALUES (562032, 560027, 1, NULL, NULL, 'USB SYSDEF', 530102, '18', NULL, NULL, NULL, NULL, NULL, NULL, 'MANUAL', NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (9500246, 562032, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500247, 562032, 9500246, 1, 'LITERAL', 0, NULL, 'USB');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500248, 562032, 9500246, 2, 'LITERAL', 0, NULL, 'SYSDEF');
INSERT INTO firmware_command (id, firmware_id, position, name, syntax, description, evidence, source_id, page, entry_id, location) VALUES (551027, 530002, 31, 'Reset the system settings', 'USB SYSDEF', 'Writes the default values to the NVRAM system area: boot message and logo tune on, screen editor on, standard characters, clock display off, date format dd/mm/yy, 24-hour time, 80-column auto boot off, colours screen 1, colour 12 and tone 0, volume 4, online on, flash off, and the printer settings (serial printer: 600 baud, 8 bits, no parity, LF, 2 stop bits, CR pause 5). The screen is cleared if the screen editor is not active; the start of the NVRAM software area is not changed (use `USB NVSTART`).

Entry 27 of the command table (`$C0EB` in bank 0 of the card ROM): routine at `$CDBA` in the same bank; type `$11` (it switches the printer off (b4)).', 'MANUAL', 530102, '18', 560027, NULL);
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind) VALUES (8500079, 551027, NULL, 1, 'SEQUENCE');
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, text, attached) VALUES (8500080, 551027, 8500079, 1, 'LITERAL', 'USB', 0);
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, text, attached) VALUES (8500081, 551027, 8500079, 2, 'LITERAL', 'SYSDEF', 0);
INSERT INTO entry (id, layer_id, name, category_id, operation, redefines_id, description, difference_notes, notes, usage_mode, implemented) VALUES (560028, 550002, 'USB DATE', 1, 'ADD', NULL, 'Gives the current date as a string, in the format received from the PC with `USB RTCPC`, or sets it from a string in that format. The separator comes from the PC too (for example `/` or `-`; `PR USB DATE` shows it). The date is checked for format, month and day (also leap years) and an error is given if it is wrong.', NULL, NULL, 'BOTH', 1);
INSERT INTO entry_source (entry_id, source_id, page, location) VALUES (560028, 530102, '14', NULL);
INSERT INTO entry_source (entry_id, source_id, page, location) VALUES (560028, 550101, NULL, 'Tab. $C0F5');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, source_id, page, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence, location) VALUES (562033, 560028, 1, 'Read the date', 'Returns a string.', 'STR = USB DATE', 530102, '14', NULL, NULL, NULL, NULL, NULL, NULL, 'MANUAL', NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (9500249, 562033, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500250, 562033, 9500249, 1, 'LITERAL', 0, NULL, 'USB');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500251, 562033, 9500249, 2, 'LITERAL', 0, NULL, 'DATE');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, source_id, page, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence, location) VALUES (562034, 560028, 2, 'Set the date', NULL, 'USB DATE,date', 530102, '14', NULL, NULL, NULL, NULL, NULL, NULL, 'MANUAL', NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (564036, 562034, 'date', 'NONE', NULL, NULL, 'The date as text, in the format of the PC.', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (9500252, 562034, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500253, 562034, 9500252, 1, 'LITERAL', 0, NULL, 'USB');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500254, 562034, 9500252, 2, 'LITERAL', 0, NULL, 'DATE');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500255, 562034, 9500252, 3, 'LITERAL', 0, NULL, ',');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (9500256, 562034, 9500252, 4, 'PARAMETER', 0, NULL, 564036, 500802);
INSERT INTO firmware_command (id, firmware_id, position, name, syntax, description, evidence, source_id, page, entry_id, location) VALUES (551028, 530002, 32, 'Read or set the date', 'USB DATE', 'Gives the current date as a string, in the format received from the PC with `USB RTCPC`, or sets it from a string in that format. The separator comes from the PC too (for example `/` or `-`; `PR USB DATE` shows it). The date is checked for format, month and day (also leap years) and an error is given if it is wrong.

Other forms: `USB DATE,date`.

Entry 28 of the command table (`$C0F5` in bank 0 of the card ROM): routine at `$CE12` in the same bank; type `$1B` (it can return a string or an integer (b1); DOS command (b3); it switches the printer off (b4)).', 'MANUAL', 530102, '14', 560028, NULL);
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind) VALUES (8500082, 551028, NULL, 1, 'SEQUENCE');
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, text, attached) VALUES (8500083, 551028, 8500082, 1, 'LITERAL', 'USB', 0);
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, text, attached) VALUES (8500084, 551028, 8500082, 2, 'LITERAL', 'DATE', 0);
INSERT INTO entry (id, layer_id, name, category_id, operation, redefines_id, description, difference_notes, notes, usage_mode, implemented) VALUES (560029, 550002, 'USB TIMEPM', 1, 'ADD', NULL, 'Sets the time from a string, read as PM time. It works whatever the clock format.', NULL, NULL, 'BOTH', 1);
INSERT INTO entry_source (entry_id, source_id, page, location) VALUES (560029, 530102, '15', NULL);
INSERT INTO entry_source (entry_id, source_id, page, location) VALUES (560029, 550101, NULL, 'Tab. $C0FD');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, source_id, page, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence, location) VALUES (562035, 560029, 1, NULL, NULL, 'USB TIMEPM,time', 530102, '15', NULL, NULL, NULL, NULL, NULL, NULL, 'MANUAL', NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (564037, 562035, 'time', 'NONE', NULL, NULL, 'The time as text, `hh:mm:ss`.', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (9500257, 562035, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500258, 562035, 9500257, 1, 'LITERAL', 0, NULL, 'USB');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500259, 562035, 9500257, 2, 'LITERAL', 0, NULL, 'TIMEPM');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500260, 562035, 9500257, 3, 'LITERAL', 0, NULL, ',');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (9500261, 562035, 9500257, 4, 'PARAMETER', 0, NULL, 564037, 500802);
INSERT INTO firmware_command (id, firmware_id, position, name, syntax, description, evidence, source_id, page, entry_id, location) VALUES (551029, 530002, 33, 'Set the time, PM', 'USB TIMEPM,time', 'Sets the time from a string, read as PM time. It works whatever the clock format.

Entry 29 of the command table (`$C0FD` in bank 0 of the card ROM): routine at `$D0B8` in the same bank; type `$13` (it can return a string or an integer (b1); it switches the printer off (b4)).', 'MANUAL', 530102, '15', 560029, NULL);
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind) VALUES (8500085, 551029, NULL, 1, 'SEQUENCE');
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, text, attached) VALUES (8500086, 551029, 8500085, 1, 'LITERAL', 'USB', 0);
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, text, attached) VALUES (8500087, 551029, 8500085, 2, 'LITERAL', 'TIMEPM', 0);
INSERT INTO entry (id, layer_id, name, category_id, operation, redefines_id, description, difference_notes, notes, usage_mode, implemented) VALUES (560030, 550002, 'USB TIMEAM', 1, 'ADD', NULL, 'Sets the time from a string, read as AM time. It works whatever the clock format.', NULL, NULL, 'BOTH', 1);
INSERT INTO entry_source (entry_id, source_id, page, location) VALUES (560030, 530102, '15', NULL);
INSERT INTO entry_source (entry_id, source_id, page, location) VALUES (560030, 550101, NULL, 'Tab. $C104');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, source_id, page, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence, location) VALUES (562036, 560030, 1, NULL, NULL, 'USB TIMEAM,time', 530102, '15', NULL, NULL, NULL, NULL, NULL, NULL, 'MANUAL', NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (564038, 562036, 'time', 'NONE', NULL, NULL, 'The time as text, `hh:mm:ss`.', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (9500262, 562036, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500263, 562036, 9500262, 1, 'LITERAL', 0, NULL, 'USB');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500264, 562036, 9500262, 2, 'LITERAL', 0, NULL, 'TIMEAM');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500265, 562036, 9500262, 3, 'LITERAL', 0, NULL, ',');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (9500266, 562036, 9500262, 4, 'PARAMETER', 0, NULL, 564038, 500802);
INSERT INTO firmware_command (id, firmware_id, position, name, syntax, description, evidence, source_id, page, entry_id, location) VALUES (551030, 530002, 34, 'Set the time, AM', 'USB TIMEAM,time', 'Sets the time from a string, read as AM time. It works whatever the clock format.

Entry 30 of the command table (`$C104` in bank 0 of the card ROM): routine at `$D0D0` in the same bank; type `$13` (it can return a string or an integer (b1); it switches the printer off (b4)).', 'MANUAL', 530102, '15', 560030, NULL);
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind) VALUES (8500088, 551030, NULL, 1, 'SEQUENCE');
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, text, attached) VALUES (8500089, 551030, 8500088, 1, 'LITERAL', 'USB', 0);
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, text, attached) VALUES (8500090, 551030, 8500088, 2, 'LITERAL', 'TIMEAM', 0);
INSERT INTO entry (id, layer_id, name, category_id, operation, redefines_id, description, difference_notes, notes, usage_mode, implemented) VALUES (560031, 550002, 'USB TIME', 1, 'ADD', NULL, 'Gives the current time as a string, or sets it. The string follows the format of the PC given with `USB RTCPC`: 24 hours, or 12 hours with AM or PM at the end.', NULL, NULL, 'BOTH', 1);
INSERT INTO entry_source (entry_id, source_id, page, location) VALUES (560031, 530102, '14', NULL);
INSERT INTO entry_source (entry_id, source_id, page, location) VALUES (560031, 550101, NULL, 'Tab. $C10B');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, source_id, page, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence, location) VALUES (562037, 560031, 1, 'Read the time', 'Returns a string.', 'STR = USB TIME', 530102, '14', NULL, NULL, NULL, NULL, NULL, NULL, 'MANUAL', NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (9500267, 562037, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500268, 562037, 9500267, 1, 'LITERAL', 0, NULL, 'USB');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500269, 562037, 9500267, 2, 'LITERAL', 0, NULL, 'TIME');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, source_id, page, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence, location) VALUES (562038, 560031, 2, 'Set the time', NULL, 'USB TIME,time', 530102, '14', NULL, NULL, NULL, NULL, NULL, NULL, 'MANUAL', NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (564039, 562038, 'time', 'NONE', NULL, NULL, 'The time as text, `hh:mm:ss`.', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (9500270, 562038, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500271, 562038, 9500270, 1, 'LITERAL', 0, NULL, 'USB');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500272, 562038, 9500270, 2, 'LITERAL', 0, NULL, 'TIME');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500273, 562038, 9500270, 3, 'LITERAL', 0, NULL, ',');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (9500274, 562038, 9500270, 4, 'PARAMETER', 0, NULL, 564039, 500802);
INSERT INTO firmware_command (id, firmware_id, position, name, syntax, description, evidence, source_id, page, entry_id, location) VALUES (551031, 530002, 35, 'Read or set the time', 'USB TIME', 'Gives the current time as a string, or sets it. The string follows the format of the PC given with `USB RTCPC`: 24 hours, or 12 hours with AM or PM at the end.

Other forms: `USB TIME,time`.

Entry 31 of the command table (`$C10B` in bank 0 of the card ROM): routine at `$CFFD` in the same bank; type `$13` (it can return a string or an integer (b1); it switches the printer off (b4)).', 'MANUAL', 530102, '14', 560031, NULL);
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind) VALUES (8500091, 551031, NULL, 1, 'SEQUENCE');
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, text, attached) VALUES (8500092, 551031, 8500091, 1, 'LITERAL', 'USB', 0);
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, text, attached) VALUES (8500093, 551031, 8500091, 2, 'LITERAL', 'TIME', 0);
INSERT INTO entry (id, layer_id, name, category_id, operation, redefines_id, description, difference_notes, notes, usage_mode, implemented) VALUES (560032, 550002, 'USB NVPOKE', 1, 'ADD', NULL, 'Stores a byte in the NVRAM: it enables the writing, stores the value and protects the NVRAM again. The address must be in the NVRAM range.', NULL, NULL, 'BOTH', 1);
INSERT INTO entry_source (entry_id, source_id, page, location) VALUES (560032, 530102, '21', NULL);
INSERT INTO entry_source (entry_id, source_id, page, location) VALUES (560032, 550101, NULL, 'Tab. $C110');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, source_id, page, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence, location) VALUES (562039, 560032, 1, NULL, NULL, 'USB NVPOKE (address, value)', 530102, '21', NULL, NULL, NULL, NULL, NULL, NULL, 'MANUAL', NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (564040, 562039, 'address', 'NONE', NULL, NULL, 'NVRAM address, within the NVRAM window.', 'MANUAL');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (564041, 562039, 'value', 'NONE', NULL, NULL, 'The byte to store.', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (9500275, 562039, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500276, 562039, 9500275, 1, 'LITERAL', 0, NULL, 'USB');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500277, 562039, 9500275, 2, 'LITERAL', 0, NULL, 'NVPOKE');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500278, 562039, 9500275, 3, 'LITERAL', 0, NULL, '(');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (9500279, 562039, 9500275, 4, 'PARAMETER', 0, NULL, 564040, 500801);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500280, 562039, 9500275, 5, 'LITERAL', 0, NULL, ',');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (9500281, 562039, 9500275, 6, 'PARAMETER', 0, NULL, 564041, 500801);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500282, 562039, 9500275, 7, 'LITERAL', 0, NULL, ')');
INSERT INTO form_action (form_id, action_id, coverage, notes) SELECT 562039, id, 'PARTIAL', 'NVRAM only.' FROM action WHERE code = 'MEM_POKE';
INSERT INTO firmware_command (id, firmware_id, position, name, syntax, description, evidence, source_id, page, entry_id, location) VALUES (551032, 530002, 36, 'Store a byte in the NVRAM', 'USB NVPOKE (address, value)', 'Stores a byte in the NVRAM: it enables the writing, stores the value and protects the NVRAM again. The address must be in the NVRAM range.

Entry 32 of the command table (`$C110` in bank 0 of the card ROM): routine at `$D351` in bank 6 (slot code `$D0`); type `$11` (it switches the printer off (b4)).', 'MANUAL', 530102, '21', 560032, NULL);
INSERT INTO firmware_command_action (firmware_command_id, action_id, coverage, notes) SELECT 551032, id, 'PARTIAL', 'NVRAM only.' FROM action WHERE code = 'MEM_POKE';
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind) VALUES (8500094, 551032, NULL, 1, 'SEQUENCE');
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, text, attached) VALUES (8500095, 551032, 8500094, 1, 'LITERAL', 'USB', 0);
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, text, attached) VALUES (8500096, 551032, 8500094, 2, 'LITERAL', 'NVPOKE', 0);
INSERT INTO entry (id, layer_id, name, category_id, operation, redefines_id, description, difference_notes, notes, usage_mode, implemented) VALUES (560033, 550002, 'USB PPOKE', 1, 'ADD', NULL, 'Stores a value in the page RAM of the video chip (addresses 0 to 1023, higher ones wrap). Unlike printing a character, it can put any character on the screen, including the line feed and carriage return codes. Where address 0 sits on the screen depends on the scrolling done; the system variables hold the current top of the screen.', NULL, NULL, 'BOTH', 1);
INSERT INTO entry_source (entry_id, source_id, page, location) VALUES (560033, 530102, '42', NULL);
INSERT INTO entry_source (entry_id, source_id, page, location) VALUES (560033, 550101, NULL, 'Tab. $C118');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, source_id, page, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence, location) VALUES (562040, 560033, 1, NULL, NULL, 'USB PPOKE (address, value)', 530102, '42', NULL, NULL, NULL, NULL, NULL, NULL, 'MANUAL', NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (564042, 562040, 'address', 'NONE', NULL, NULL, 'Page RAM address, 0 to 1023.', 'MANUAL');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (564043, 562040, 'value', 'NONE', NULL, NULL, 'The value to send or store.', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (9500283, 562040, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500284, 562040, 9500283, 1, 'LITERAL', 0, NULL, 'USB');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500285, 562040, 9500283, 2, 'LITERAL', 0, NULL, 'PPOKE');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500286, 562040, 9500283, 3, 'LITERAL', 0, NULL, '(');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (9500287, 562040, 9500283, 4, 'PARAMETER', 0, NULL, 564042, 500801);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500288, 562040, 9500283, 5, 'LITERAL', 0, NULL, ',');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (9500289, 562040, 9500283, 6, 'PARAMETER', 0, NULL, 564043, 500801);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500290, 562040, 9500283, 7, 'LITERAL', 0, NULL, ')');
INSERT INTO form_action (form_id, action_id, coverage, notes) SELECT 562040, id, 'PARTIAL', 'Page memory of the video chip.' FROM action WHERE code = 'MEM_POKE';
INSERT INTO firmware_command (id, firmware_id, position, name, syntax, description, evidence, source_id, page, entry_id, location) VALUES (551033, 530002, 37, 'Store a byte in the page memory', 'USB PPOKE (address, value)', 'Stores a value in the page RAM of the video chip (addresses 0 to 1023, higher ones wrap). Unlike printing a character, it can put any character on the screen, including the line feed and carriage return codes. Where address 0 sits on the screen depends on the scrolling done; the system variables hold the current top of the screen.

Entry 33 of the command table (`$C118` in bank 0 of the card ROM): routine at `$DEB6` in bank 7 (slot code `$F0`); type `$11` (it switches the printer off (b4)).', 'MANUAL', 530102, '42', 560033, NULL);
INSERT INTO firmware_command_action (firmware_command_id, action_id, coverage, notes) SELECT 551033, id, 'PARTIAL', 'Page memory of the video chip.' FROM action WHERE code = 'MEM_POKE';
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind) VALUES (8500097, 551033, NULL, 1, 'SEQUENCE');
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, text, attached) VALUES (8500098, 551033, 8500097, 1, 'LITERAL', 'USB', 0);
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, text, attached) VALUES (8500099, 551033, 8500097, 2, 'LITERAL', 'PPOKE', 0);
INSERT INTO entry (id, layer_id, name, category_id, operation, redefines_id, description, difference_notes, notes, usage_mode, implemented) VALUES (560034, 550002, 'USB CPOKE', 1, 'ADD', NULL, 'Stores a value in the character RAM of the video chip, which holds 16 bytes per character and one byte per line (address 0 to 2047, higher ones wrap). The address is the character number times 16 plus the line; the second form gives character and line apart.', NULL, NULL, 'BOTH', 1);
INSERT INTO entry_source (entry_id, source_id, page, location) VALUES (560034, 530102, '42', NULL);
INSERT INTO entry_source (entry_id, source_id, page, location) VALUES (560034, 550101, NULL, 'Tab. $C11F');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, source_id, page, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence, location) VALUES (562041, 560034, 1, 'By address', NULL, 'USB CPOKE (address, value)', 530102, '42', NULL, NULL, NULL, NULL, NULL, NULL, 'MANUAL', NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (564044, 562041, 'address', 'NONE', NULL, NULL, 'Character RAM address, 0 to 2047.', 'MANUAL');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (564045, 562041, 'value', 'NONE', NULL, NULL, 'The value to send or store.', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (9500291, 562041, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500292, 562041, 9500291, 1, 'LITERAL', 0, NULL, 'USB');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500293, 562041, 9500291, 2, 'LITERAL', 0, NULL, 'CPOKE');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500294, 562041, 9500291, 3, 'LITERAL', 0, NULL, '(');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (9500295, 562041, 9500291, 4, 'PARAMETER', 0, NULL, 564044, 500801);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500296, 562041, 9500291, 5, 'LITERAL', 0, NULL, ',');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (9500297, 562041, 9500291, 6, 'PARAMETER', 0, NULL, 564045, 500801);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500298, 562041, 9500291, 7, 'LITERAL', 0, NULL, ')');
INSERT INTO form_action (form_id, action_id, coverage, notes) SELECT 562041, id, 'PARTIAL', 'Character memory of the video chip.' FROM action WHERE code = 'MEM_POKE';
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, source_id, page, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence, location) VALUES (562042, 560034, 2, 'By character and line', NULL, 'USB CPOKE (character, line, value)', 530102, '42', NULL, NULL, NULL, NULL, NULL, NULL, 'MANUAL', NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (564046, 562042, 'character', 'NONE', NULL, NULL, 'Code of the character whose shape is changed.', 'MANUAL');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (564047, 562042, 'line', 'NONE', NULL, NULL, 'Line of the character, 0 to 15.', 'MANUAL');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (564048, 562042, 'value', 'NONE', NULL, NULL, 'The value to send or store.', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (9500299, 562042, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500300, 562042, 9500299, 1, 'LITERAL', 0, NULL, 'USB');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500301, 562042, 9500299, 2, 'LITERAL', 0, NULL, 'CPOKE');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500302, 562042, 9500299, 3, 'LITERAL', 0, NULL, '(');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (9500303, 562042, 9500299, 4, 'PARAMETER', 0, NULL, 564046, 500801);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500304, 562042, 9500299, 5, 'LITERAL', 0, NULL, ',');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (9500305, 562042, 9500299, 6, 'PARAMETER', 0, NULL, 564047, 500801);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500306, 562042, 9500299, 7, 'LITERAL', 0, NULL, ',');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (9500307, 562042, 9500299, 8, 'PARAMETER', 0, NULL, 564048, 500801);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500308, 562042, 9500299, 9, 'LITERAL', 0, NULL, ')');
INSERT INTO form_action (form_id, action_id, coverage, notes) SELECT 562042, id, 'PARTIAL', 'Character memory of the video chip.' FROM action WHERE code = 'MEM_POKE';
INSERT INTO firmware_command (id, firmware_id, position, name, syntax, description, evidence, source_id, page, entry_id, location) VALUES (551034, 530002, 38, 'Store a byte in the character memory', 'USB CPOKE (address, value)', 'Stores a value in the character RAM of the video chip, which holds 16 bytes per character and one byte per line (address 0 to 2047, higher ones wrap). The address is the character number times 16 plus the line; the second form gives character and line apart.

Other forms: `USB CPOKE (character, line, value)`.

Entry 34 of the command table (`$C11F` in bank 0 of the card ROM): routine at `$DDBF` in bank 7 (slot code `$F0`); type `$11` (it switches the printer off (b4)).', 'MANUAL', 530102, '42', 560034, NULL);
INSERT INTO firmware_command_action (firmware_command_id, action_id, coverage, notes) SELECT 551034, id, 'PARTIAL', 'Character memory of the video chip.' FROM action WHERE code = 'MEM_POKE';
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind) VALUES (8500100, 551034, NULL, 1, 'SEQUENCE');
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, text, attached) VALUES (8500101, 551034, 8500100, 1, 'LITERAL', 'USB', 0);
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, text, attached) VALUES (8500102, 551034, 8500100, 2, 'LITERAL', 'CPOKE', 0);
INSERT INTO entry (id, layer_id, name, category_id, operation, redefines_id, description, difference_notes, notes, usage_mode, implemented) VALUES (560035, 550002, 'USB HELP', 1, 'ADD', NULL, 'Shows the format of a command, or of every command that contains the given text (`USB HELP "USB"` shows all `USB` commands). `*` shows all the BASIC commands, and with no text a short explanation is shown. A page of more than 24 lines waits for a key; Q quits.', NULL, NULL, 'BOTH', 1);
INSERT INTO entry_source (entry_id, source_id, page, location) VALUES (560035, 530102, '50', NULL);
INSERT INTO entry_source (entry_id, source_id, page, location) VALUES (560035, 550101, NULL, 'Tab. $C126');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, source_id, page, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence, location) VALUES (562043, 560035, 1, NULL, NULL, 'USB HELP [,command]', 530102, '50', NULL, NULL, NULL, NULL, NULL, NULL, 'MANUAL', NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (564049, 562043, 'command', 'NONE', NULL, NULL, 'Text to look for, between quotation marks.', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (9500309, 562043, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500310, 562043, 9500309, 1, 'LITERAL', 0, NULL, 'USB');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500311, 562043, 9500309, 2, 'LITERAL', 0, NULL, 'HELP');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (9500312, 562043, 9500309, 3, 'OPTIONAL', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (9500313, 562043, 9500312, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500314, 562043, 9500313, 1, 'LITERAL', 0, NULL, ',');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (9500315, 562043, 9500313, 2, 'PARAMETER', 0, NULL, 564049, 500802);
INSERT INTO firmware_command (id, firmware_id, position, name, syntax, description, evidence, source_id, page, entry_id, location) VALUES (551035, 530002, 39, 'Show the help for a command', 'USB HELP [,command]', 'Shows the format of a command, or of every command that contains the given text (`USB HELP "USB"` shows all `USB` commands). `*` shows all the BASIC commands, and with no text a short explanation is shown. A page of more than 24 lines waits for a key; Q quits.

Entry 35 of the command table (`$C126` in bank 0 of the card ROM): routine at `$DF7C` in bank 2 (slot code `$50`); type `$01` (no flag set).', 'MANUAL', 530102, '50', 560035, NULL);
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind) VALUES (8500103, 551035, NULL, 1, 'SEQUENCE');
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, text, attached) VALUES (8500104, 551035, 8500103, 1, 'LITERAL', 'USB', 0);
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, text, attached) VALUES (8500105, 551035, 8500103, 2, 'LITERAL', 'HELP', 0);
INSERT INTO entry (id, layer_id, name, category_id, operation, redefines_id, description, difference_notes, notes, usage_mode, implemented) VALUES (560036, 550002, 'USB INP', 1, 'ADD', NULL, 'Reads an input port and gives the value, or prints it.', NULL, NULL, 'BOTH', 1);
INSERT INTO entry_source (entry_id, source_id, page, location) VALUES (560036, 530102, '25', NULL);
INSERT INTO entry_source (entry_id, source_id, page, location) VALUES (560036, 550101, NULL, 'Tab. $C12F');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, source_id, page, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence, location) VALUES (562044, 560036, 1, NULL, 'Returns an integer.', 'INT = USB INP (port)', 530102, '25', NULL, NULL, NULL, NULL, NULL, NULL, 'MANUAL', NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (564050, 562044, 'port', 'NONE', NULL, NULL, 'Port number, 1 to 7.', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (9500316, 562044, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500317, 562044, 9500316, 1, 'LITERAL', 0, NULL, 'USB');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500318, 562044, 9500316, 2, 'LITERAL', 0, NULL, 'INP');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500319, 562044, 9500316, 3, 'LITERAL', 0, NULL, '(');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (9500320, 562044, 9500316, 4, 'PARAMETER', 0, NULL, 564050, 500801);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500321, 562044, 9500316, 5, 'LITERAL', 0, NULL, ')');
INSERT INTO form_action (form_id, action_id, coverage, notes) SELECT 562044, id, 'FULL', NULL FROM action WHERE code = 'IO_PORT_IN';
INSERT INTO firmware_command (id, firmware_id, position, name, syntax, description, evidence, source_id, page, entry_id, location) VALUES (551036, 530002, 40, 'Read an input port', 'USB INP (port)', 'Reads an input port and gives the value, or prints it.

Entry 36 of the command table (`$C12F` in bank 0 of the card ROM): routine at `$D26E` in the same bank; type `$16` (a value is always returned (b0 = 0); it can return a string or an integer (b1); it leaves the USB routine and goes back to BASIC (b2); it switches the printer off (b4)).', 'MANUAL', 530102, '25', 560036, NULL);
INSERT INTO firmware_command_action (firmware_command_id, action_id, coverage, notes) SELECT 551036, id, 'FULL', NULL FROM action WHERE code = 'IO_PORT_IN';
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind) VALUES (8500106, 551036, NULL, 1, 'SEQUENCE');
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, text, attached) VALUES (8500107, 551036, 8500106, 1, 'LITERAL', 'USB', 0);
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, text, attached) VALUES (8500108, 551036, 8500106, 2, 'LITERAL', 'INP', 0);
INSERT INTO entry (id, layer_id, name, category_id, operation, redefines_id, description, difference_notes, notes, usage_mode, implemented) VALUES (560037, 550002, 'USB OUT', 1, 'ADD', NULL, 'Sends a value to an output port. The value is 8 bits for ports 1 to 3 and 16 bits for ports 4 to 7.', NULL, NULL, 'BOTH', 1);
INSERT INTO entry_source (entry_id, source_id, page, location) VALUES (560037, 530102, '25', NULL);
INSERT INTO entry_source (entry_id, source_id, page, location) VALUES (560037, 550101, NULL, 'Tab. $C136');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, source_id, page, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence, location) VALUES (562045, 560037, 1, NULL, NULL, 'USB OUT (port, value)', 530102, '25', NULL, NULL, NULL, NULL, NULL, NULL, 'MANUAL', NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (564051, 562045, 'port', 'NONE', NULL, NULL, 'Port number, 1 to 7.', 'MANUAL');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (564052, 562045, 'value', 'NONE', NULL, NULL, 'The value to send or store.', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (9500322, 562045, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500323, 562045, 9500322, 1, 'LITERAL', 0, NULL, 'USB');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500324, 562045, 9500322, 2, 'LITERAL', 0, NULL, 'OUT');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500325, 562045, 9500322, 3, 'LITERAL', 0, NULL, '(');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (9500326, 562045, 9500322, 4, 'PARAMETER', 0, NULL, 564051, 500801);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500327, 562045, 9500322, 5, 'LITERAL', 0, NULL, ',');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (9500328, 562045, 9500322, 6, 'PARAMETER', 0, NULL, 564052, 500801);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500329, 562045, 9500322, 7, 'LITERAL', 0, NULL, ')');
INSERT INTO form_action (form_id, action_id, coverage, notes) SELECT 562045, id, 'FULL', NULL FROM action WHERE code = 'IO_PORT_OUT';
INSERT INTO firmware_command (id, firmware_id, position, name, syntax, description, evidence, source_id, page, entry_id, location) VALUES (551037, 530002, 41, 'Write to an output port', 'USB OUT (port, value)', 'Sends a value to an output port. The value is 8 bits for ports 1 to 3 and 16 bits for ports 4 to 7.

Entry 37 of the command table (`$C136` in bank 0 of the card ROM): routine at `$D2CF` in the same bank; type `$11` (it switches the printer off (b4)).', 'MANUAL', 530102, '25', 560037, NULL);
INSERT INTO firmware_command_action (firmware_command_id, action_id, coverage, notes) SELECT 551037, id, 'FULL', NULL FROM action WHERE code = 'IO_PORT_OUT';
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind) VALUES (8500109, 551037, NULL, 1, 'SEQUENCE');
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, text, attached) VALUES (8500110, 551037, 8500109, 1, 'LITERAL', 'USB', 0);
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, text, attached) VALUES (8500111, 551037, 8500109, 2, 'LITERAL', 'OUT', 0);
INSERT INTO entry (id, layer_id, name, category_id, operation, redefines_id, description, difference_notes, notes, usage_mode, implemented) VALUES (560038, 550002, 'USB HISTORY', 1, 'ADD', NULL, 'Shows the last 8 commands, which the screen editor can recall with [[CNTL]] + [[R]].', NULL, NULL, 'BOTH', 1);
INSERT INTO entry_source (entry_id, source_id, page, location) VALUES (560038, 530102, '50', NULL);
INSERT INTO entry_source (entry_id, source_id, page, location) VALUES (560038, 550101, NULL, 'Tab. $C13D');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, source_id, page, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence, location) VALUES (562046, 560038, 1, NULL, NULL, 'USB HISTORY', 530102, '50', NULL, NULL, NULL, NULL, NULL, NULL, 'MANUAL', NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (9500330, 562046, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500331, 562046, 9500330, 1, 'LITERAL', 0, NULL, 'USB');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500332, 562046, 9500330, 2, 'LITERAL', 0, NULL, 'HISTORY');
INSERT INTO firmware_command (id, firmware_id, position, name, syntax, description, evidence, source_id, page, entry_id, location) VALUES (551038, 530002, 42, 'Show the last commands', 'USB HISTORY', 'Shows the last 8 commands, which the screen editor can recall with [[CNTL]] + [[R]].

Entry 38 of the command table (`$C13D` in bank 0 of the card ROM): routine at `$D35F` in the same bank; type `$01` (no flag set).', 'MANUAL', 530102, '50', 560038, NULL);
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind) VALUES (8500112, 551038, NULL, 1, 'SEQUENCE');
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, text, attached) VALUES (8500113, 551038, 8500112, 1, 'LITERAL', 'USB', 0);
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, text, attached) VALUES (8500114, 551038, 8500112, 2, 'LITERAL', 'HISTORY', 0);
INSERT INTO entry (id, layer_id, name, category_id, operation, redefines_id, description, difference_notes, notes, usage_mode, implemented) VALUES (560039, 550002, 'USB SYSDISP', 1, 'ADD', NULL, 'Shows the settings kept in the NVRAM system area. The printer settings are shown only if the card and printer type are connected.', NULL, NULL, 'BOTH', 1);
INSERT INTO entry_source (entry_id, source_id, page, location) VALUES (560039, 530102, '18', NULL);
INSERT INTO entry_source (entry_id, source_id, page, location) VALUES (560039, 550101, NULL, 'Tab. $C147');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, source_id, page, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence, location) VALUES (562047, 560039, 1, NULL, NULL, 'USB SYSDISP', 530102, '18', NULL, NULL, NULL, NULL, NULL, NULL, 'MANUAL', NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (9500333, 562047, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500334, 562047, 9500333, 1, 'LITERAL', 0, NULL, 'USB');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500335, 562047, 9500333, 2, 'LITERAL', 0, NULL, 'SYSDISP');
INSERT INTO firmware_command (id, firmware_id, position, name, syntax, description, evidence, source_id, page, entry_id, location) VALUES (551039, 530002, 43, 'Show the system settings', 'USB SYSDISP', 'Shows the settings kept in the NVRAM system area. The printer settings are shown only if the card and printer type are connected.

Entry 39 of the command table (`$C147` in bank 0 of the card ROM): routine at `$D824` in bank 4 (slot code `$90`); type `$01` (no flag set).', 'MANUAL', 530102, '18', 560039, NULL);
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind) VALUES (8500115, 551039, NULL, 1, 'SEQUENCE');
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, text, attached) VALUES (8500116, 551039, 8500115, 1, 'LITERAL', 'USB', 0);
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, text, attached) VALUES (8500117, 551039, 8500115, 2, 'LITERAL', 'SYSDISP', 0);
INSERT INTO entry (id, layer_id, name, category_id, operation, redefines_id, description, difference_notes, notes, usage_mode, implemented) VALUES (560040, 550002, 'USB HEX', 1, 'ADD', NULL, 'Gives the hexadecimal text of a number or variable; the largest value is 8388607 (7FFFFF).', NULL, NULL, 'BOTH', 1);
INSERT INTO entry_source (entry_id, source_id, page, location) VALUES (560040, 530102, '50', NULL);
INSERT INTO entry_source (entry_id, source_id, page, location) VALUES (560040, 550101, NULL, 'Tab. $C153');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, source_id, page, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence, location) VALUES (562048, 560040, 1, NULL, 'Returns a string.', 'STR = USB HEX (value)', 530102, '50', NULL, NULL, NULL, NULL, NULL, NULL, 'MANUAL', NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (564053, 562048, 'value', 'NONE', NULL, NULL, 'The value to send or store.', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (9500336, 562048, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500337, 562048, 9500336, 1, 'LITERAL', 0, NULL, 'USB');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500338, 562048, 9500336, 2, 'LITERAL', 0, NULL, 'HEX');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500339, 562048, 9500336, 3, 'LITERAL', 0, NULL, '(');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (9500340, 562048, 9500336, 4, 'PARAMETER', 0, NULL, 564053, 500801);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500341, 562048, 9500336, 5, 'LITERAL', 0, NULL, ')');
INSERT INTO firmware_command (id, firmware_id, position, name, syntax, description, evidence, source_id, page, entry_id, location) VALUES (551040, 530002, 44, 'Convert a number to hexadecimal', 'USB HEX (value)', 'Gives the hexadecimal text of a number or variable; the largest value is 8388607 (7FFFFF).

Entry 40 of the command table (`$C153` in bank 0 of the card ROM): routine at `$DAE5` in bank 6 (slot code `$D0`); type `$02` (a value is always returned (b0 = 0); it can return a string or an integer (b1)).', 'MANUAL', 530102, '50', 560040, NULL);
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind) VALUES (8500118, 551040, NULL, 1, 'SEQUENCE');
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, text, attached) VALUES (8500119, 551040, 8500118, 1, 'LITERAL', 'USB', 0);
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, text, attached) VALUES (8500120, 551040, 8500118, 2, 'LITERAL', 'HEX', 0);
INSERT INTO entry (id, layer_id, name, category_id, operation, redefines_id, description, difference_notes, notes, usage_mode, implemented) VALUES (560041, 550002, 'USB BIN', 1, 'ADD', NULL, 'Gives the binary text of a number or variable, in 8, 16 or 24 bits; the largest value is 8388607.', NULL, NULL, 'BOTH', 1);
INSERT INTO entry_source (entry_id, source_id, page, location) VALUES (560041, 530102, '50', NULL);
INSERT INTO entry_source (entry_id, source_id, page, location) VALUES (560041, 550101, NULL, 'Tab. $C15B');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, source_id, page, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence, location) VALUES (562049, 560041, 1, NULL, 'Returns a string.', 'STR = USB BIN (value)', 530102, '50', NULL, NULL, NULL, NULL, NULL, NULL, 'MANUAL', NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (564054, 562049, 'value', 'NONE', NULL, NULL, 'The value to send or store.', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (9500342, 562049, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500343, 562049, 9500342, 1, 'LITERAL', 0, NULL, 'USB');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500344, 562049, 9500342, 2, 'LITERAL', 0, NULL, 'BIN');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500345, 562049, 9500342, 3, 'LITERAL', 0, NULL, '(');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (9500346, 562049, 9500342, 4, 'PARAMETER', 0, NULL, 564054, 500801);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500347, 562049, 9500342, 5, 'LITERAL', 0, NULL, ')');
INSERT INTO firmware_command (id, firmware_id, position, name, syntax, description, evidence, source_id, page, entry_id, location) VALUES (551041, 530002, 45, 'Convert a number to binary', 'USB BIN (value)', 'Gives the binary text of a number or variable, in 8, 16 or 24 bits; the largest value is 8388607.

Entry 41 of the command table (`$C15B` in bank 0 of the card ROM): routine at `$DB3B` in bank 6 (slot code `$D0`); type `$02` (a value is always returned (b0 = 0); it can return a string or an integer (b1)).', 'MANUAL', 530102, '50', 560041, NULL);
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind) VALUES (8500121, 551041, NULL, 1, 'SEQUENCE');
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, text, attached) VALUES (8500122, 551041, 8500121, 1, 'LITERAL', 'USB', 0);
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, text, attached) VALUES (8500123, 551041, 8500121, 2, 'LITERAL', 'BIN', 0);
INSERT INTO entry (id, layer_id, name, category_id, operation, redefines_id, description, difference_notes, notes, usage_mode, implemented) VALUES (560042, 550002, 'USB POS', 1, 'ADD', NULL, 'Gives the character code at a screen position; row 0, column 0 is the top left corner.', NULL, NULL, 'BOTH', 1);
INSERT INTO entry_source (entry_id, source_id, page, location) VALUES (560042, 530102, '50', NULL);
INSERT INTO entry_source (entry_id, source_id, page, location) VALUES (560042, 550101, NULL, 'Tab. $C163');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, source_id, page, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence, location) VALUES (562050, 560042, 1, NULL, 'Returns an integer.', 'INT = USB POS (row, column)', 530102, '50', NULL, NULL, NULL, NULL, NULL, NULL, 'MANUAL', NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (564055, 562050, 'row', 'NONE', NULL, NULL, 'Row, from 0 at the top.', 'MANUAL');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (564056, 562050, 'column', 'NONE', NULL, NULL, 'Column, from 0 at the left.', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (9500348, 562050, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500349, 562050, 9500348, 1, 'LITERAL', 0, NULL, 'USB');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500350, 562050, 9500348, 2, 'LITERAL', 0, NULL, 'POS');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500351, 562050, 9500348, 3, 'LITERAL', 0, NULL, '(');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (9500352, 562050, 9500348, 4, 'PARAMETER', 0, NULL, 564055, 500801);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500353, 562050, 9500348, 5, 'LITERAL', 0, NULL, ',');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (9500354, 562050, 9500348, 6, 'PARAMETER', 0, NULL, 564056, 500801);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500355, 562050, 9500348, 7, 'LITERAL', 0, NULL, ')');
INSERT INTO form_action (form_id, action_id, coverage, notes) SELECT 562050, id, 'FULL', NULL FROM action WHERE code = 'SCREEN_READ_CHAR';
INSERT INTO firmware_command (id, firmware_id, position, name, syntax, description, evidence, source_id, page, entry_id, location) VALUES (551042, 530002, 46, 'Read a character from the screen', 'USB POS (row, column)', 'Gives the character code at a screen position; row 0, column 0 is the top left corner.

Entry 42 of the command table (`$C163` in bank 0 of the card ROM): routine at `$DA38` in the same bank; type `$16` (a value is always returned (b0 = 0); it can return a string or an integer (b1); it leaves the USB routine and goes back to BASIC (b2); it switches the printer off (b4)).', 'MANUAL', 530102, '50', 560042, NULL);
INSERT INTO firmware_command_action (firmware_command_id, action_id, coverage, notes) SELECT 551042, id, 'FULL', NULL FROM action WHERE code = 'SCREEN_READ_CHAR';
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind) VALUES (8500124, 551042, NULL, 1, 'SEQUENCE');
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, text, attached) VALUES (8500125, 551042, 8500124, 1, 'LITERAL', 'USB', 0);
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, text, attached) VALUES (8500126, 551042, 8500124, 2, 'LITERAL', 'POS', 0);
INSERT INTO entry (id, layer_id, name, category_id, operation, redefines_id, description, difference_notes, notes, usage_mode, implemented) VALUES (560043, 550002, 'USB CPEEK', 1, 'ADD', NULL, 'Reads a value from the character RAM of the video chip, by address or by character and line (as `USB CPOKE`).', NULL, NULL, 'BOTH', 1);
INSERT INTO entry_source (entry_id, source_id, page, location) VALUES (560043, 530102, '42', NULL);
INSERT INTO entry_source (entry_id, source_id, page, location) VALUES (560043, 550101, NULL, 'Tab. $C16A');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, source_id, page, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence, location) VALUES (562051, 560043, 1, 'By address', 'Returns an integer.', 'INT = USB CPEEK (address)', 530102, '42', NULL, NULL, NULL, NULL, NULL, NULL, 'MANUAL', NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (564057, 562051, 'address', 'NONE', NULL, NULL, 'Character RAM address, 0 to 2047.', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (9500356, 562051, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500357, 562051, 9500356, 1, 'LITERAL', 0, NULL, 'USB');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500358, 562051, 9500356, 2, 'LITERAL', 0, NULL, 'CPEEK');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500359, 562051, 9500356, 3, 'LITERAL', 0, NULL, '(');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (9500360, 562051, 9500356, 4, 'PARAMETER', 0, NULL, 564057, 500801);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500361, 562051, 9500356, 5, 'LITERAL', 0, NULL, ')');
INSERT INTO form_action (form_id, action_id, coverage, notes) SELECT 562051, id, 'PARTIAL', 'Character memory of the video chip.' FROM action WHERE code = 'MEM_PEEK';
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, source_id, page, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence, location) VALUES (562052, 560043, 2, 'By character and line', 'Returns an integer.', 'INT = USB CPEEK (character, line)', 530102, '42', NULL, NULL, NULL, NULL, NULL, NULL, 'MANUAL', NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (564058, 562052, 'character', 'NONE', NULL, NULL, 'Code of the character whose shape is read.', 'MANUAL');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (564059, 562052, 'line', 'NONE', NULL, NULL, 'Line of the character, 0 to 15.', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (9500362, 562052, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500363, 562052, 9500362, 1, 'LITERAL', 0, NULL, 'USB');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500364, 562052, 9500362, 2, 'LITERAL', 0, NULL, 'CPEEK');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500365, 562052, 9500362, 3, 'LITERAL', 0, NULL, '(');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (9500366, 562052, 9500362, 4, 'PARAMETER', 0, NULL, 564058, 500801);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500367, 562052, 9500362, 5, 'LITERAL', 0, NULL, ',');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (9500368, 562052, 9500362, 6, 'PARAMETER', 0, NULL, 564059, 500801);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500369, 562052, 9500362, 7, 'LITERAL', 0, NULL, ')');
INSERT INTO form_action (form_id, action_id, coverage, notes) SELECT 562052, id, 'PARTIAL', 'Character memory of the video chip.' FROM action WHERE code = 'MEM_PEEK';
INSERT INTO firmware_command (id, firmware_id, position, name, syntax, description, evidence, source_id, page, entry_id, location) VALUES (551043, 530002, 47, 'Read a byte of the character memory', 'USB CPEEK (address)', 'Reads a value from the character RAM of the video chip, by address or by character and line (as `USB CPOKE`).

Other forms: `USB CPEEK (character, line)`.

Entry 43 of the command table (`$C16A` in bank 0 of the card ROM): routine at `$221C` in the same bank; type `$16` (a value is always returned (b0 = 0); it can return a string or an integer (b1); it leaves the USB routine and goes back to BASIC (b2); it switches the printer off (b4)).', 'MANUAL', 530102, '42', 560043, NULL);
INSERT INTO firmware_command_action (firmware_command_id, action_id, coverage, notes) SELECT 551043, id, 'PARTIAL', 'Character memory of the video chip.' FROM action WHERE code = 'MEM_PEEK';
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind) VALUES (8500127, 551043, NULL, 1, 'SEQUENCE');
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, text, attached) VALUES (8500128, 551043, 8500127, 1, 'LITERAL', 'USB', 0);
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, text, attached) VALUES (8500129, 551043, 8500127, 2, 'LITERAL', 'CPEEK', 0);
INSERT INTO entry (id, layer_id, name, category_id, operation, redefines_id, description, difference_notes, notes, usage_mode, implemented) VALUES (560044, 550002, 'USB TSAVE', 1, 'ADD', NULL, 'The F&M turbo tape routine that saves a program to tape like the normal command but much faster. The `+` form is the improved version with a different recording format: files made by the normal form load with both, files made by the `+` form load only with the `+` form.', NULL, NULL, 'BOTH', 1);
INSERT INTO entry_source (entry_id, source_id, page, location) VALUES (560044, 530102, '32', NULL);
INSERT INTO entry_source (entry_id, source_id, page, location) VALUES (560044, 550101, NULL, 'Tab. $C170');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, source_id, page, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence, location) VALUES (562053, 560044, 1, NULL, NULL, 'USB TSAVE [+]', 530102, '32', NULL, NULL, NULL, NULL, NULL, NULL, 'MANUAL', NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (9500370, 562053, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500371, 562053, 9500370, 1, 'LITERAL', 0, NULL, 'USB');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500372, 562053, 9500370, 2, 'LITERAL', 0, NULL, 'TSAVE');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (9500373, 562053, 9500370, 3, 'OPTIONAL', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (9500374, 562053, 9500373, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500375, 562053, 9500374, 1, 'LITERAL', 0, NULL, '+');
INSERT INTO firmware_command (id, firmware_id, position, name, syntax, description, evidence, source_id, page, entry_id, location) VALUES (551044, 530002, 48, 'Save a program to tape, turbo', 'USB TSAVE [+]', 'The F&M turbo tape routine that saves a program to tape like the normal command but much faster. The `+` form is the improved version with a different recording format: files made by the normal form load with both, files made by the `+` form load only with the `+` form.

Entry 44 of the command table (`$C170` in bank 0 of the card ROM): routine at `$DEA0` in bank 3 (slot code `$70`); type `$11` (it switches the printer off (b4)).', 'MANUAL', 530102, '32', 560044, NULL);
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind) VALUES (8500130, 551044, NULL, 1, 'SEQUENCE');
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, text, attached) VALUES (8500131, 551044, 8500130, 1, 'LITERAL', 'USB', 0);
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, text, attached) VALUES (8500132, 551044, 8500130, 2, 'LITERAL', 'TSAVE', 0);
INSERT INTO entry (id, layer_id, name, category_id, operation, redefines_id, description, difference_notes, notes, usage_mode, implemented) VALUES (560045, 550002, 'USB TLOAD', 1, 'ADD', NULL, 'The F&M turbo tape routine that loads a program from tape like the normal command but much faster. The `+` form is the improved version with a different recording format: files made by the normal form load with both, files made by the `+` form load only with the `+` form.', NULL, NULL, 'BOTH', 1);
INSERT INTO entry_source (entry_id, source_id, page, location) VALUES (560045, 530102, '32', NULL);
INSERT INTO entry_source (entry_id, source_id, page, location) VALUES (560045, 550101, NULL, 'Tab. $C17A');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, source_id, page, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence, location) VALUES (562054, 560045, 1, NULL, NULL, 'USB TLOAD [+]', 530102, '32', NULL, NULL, NULL, NULL, NULL, NULL, 'MANUAL', NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (9500376, 562054, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500377, 562054, 9500376, 1, 'LITERAL', 0, NULL, 'USB');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500378, 562054, 9500376, 2, 'LITERAL', 0, NULL, 'TLOAD');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (9500379, 562054, 9500376, 3, 'OPTIONAL', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (9500380, 562054, 9500379, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500381, 562054, 9500380, 1, 'LITERAL', 0, NULL, '+');
INSERT INTO firmware_command (id, firmware_id, position, name, syntax, description, evidence, source_id, page, entry_id, location) VALUES (551045, 530002, 49, 'Load a program from tape, turbo', 'USB TLOAD [+]', 'The F&M turbo tape routine that loads a program from tape like the normal command but much faster. The `+` form is the improved version with a different recording format: files made by the normal form load with both, files made by the `+` form load only with the `+` form.

Entry 45 of the command table (`$C17A` in bank 0 of the card ROM): routine at `$DEA6` in bank 3 (slot code `$70`); type `$11` (it switches the printer off (b4)).', 'MANUAL', 530102, '32', 560045, NULL);
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind) VALUES (8500133, 551045, NULL, 1, 'SEQUENCE');
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, text, attached) VALUES (8500134, 551045, 8500133, 1, 'LITERAL', 'USB', 0);
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, text, attached) VALUES (8500135, 551045, 8500133, 2, 'LITERAL', 'TLOAD', 0);
INSERT INTO entry (id, layer_id, name, category_id, operation, redefines_id, description, difference_notes, notes, usage_mode, implemented) VALUES (560046, 550002, 'USB TDSAVE', 1, 'ADD', NULL, 'The F&M turbo tape routine that saves the strings and arrays to tape like the normal command but much faster. The `+` form is the improved version with a different recording format: files made by the normal form load with both, files made by the `+` form load only with the `+` form.', NULL, NULL, 'BOTH', 1);
INSERT INTO entry_source (entry_id, source_id, page, location) VALUES (560046, 530102, '32', NULL);
INSERT INTO entry_source (entry_id, source_id, page, location) VALUES (560046, 550101, NULL, 'Tab. $C184');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, source_id, page, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence, location) VALUES (562055, 560046, 1, NULL, NULL, 'USB TDSAVE [+]', 530102, '32', NULL, NULL, NULL, NULL, NULL, NULL, 'MANUAL', NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (9500382, 562055, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500383, 562055, 9500382, 1, 'LITERAL', 0, NULL, 'USB');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500384, 562055, 9500382, 2, 'LITERAL', 0, NULL, 'TDSAVE');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (9500385, 562055, 9500382, 3, 'OPTIONAL', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (9500386, 562055, 9500385, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500387, 562055, 9500386, 1, 'LITERAL', 0, NULL, '+');
INSERT INTO firmware_command (id, firmware_id, position, name, syntax, description, evidence, source_id, page, entry_id, location) VALUES (551046, 530002, 50, 'Save the variables to tape, turbo', 'USB TDSAVE [+]', 'The F&M turbo tape routine that saves the strings and arrays to tape like the normal command but much faster. The `+` form is the improved version with a different recording format: files made by the normal form load with both, files made by the `+` form load only with the `+` form.

Entry 46 of the command table (`$C184` in bank 0 of the card ROM): routine at `$DEA3` in bank 3 (slot code `$70`); type `$11` (it switches the printer off (b4)).', 'MANUAL', 530102, '32', 560046, NULL);
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind) VALUES (8500136, 551046, NULL, 1, 'SEQUENCE');
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, text, attached) VALUES (8500137, 551046, 8500136, 1, 'LITERAL', 'USB', 0);
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, text, attached) VALUES (8500138, 551046, 8500136, 2, 'LITERAL', 'TDSAVE', 0);
INSERT INTO entry (id, layer_id, name, category_id, operation, redefines_id, description, difference_notes, notes, usage_mode, implemented) VALUES (560047, 550002, 'USB TDLOAD', 1, 'ADD', NULL, 'The F&M turbo tape routine that loads the strings and arrays from tape like the normal command but much faster. The `+` form is the improved version with a different recording format: files made by the normal form load with both, files made by the `+` form load only with the `+` form.', NULL, NULL, 'BOTH', 1);
INSERT INTO entry_source (entry_id, source_id, page, location) VALUES (560047, 530102, '32', NULL);
INSERT INTO entry_source (entry_id, source_id, page, location) VALUES (560047, 550101, NULL, 'Tab. $C18B');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, source_id, page, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence, location) VALUES (562056, 560047, 1, NULL, NULL, 'USB TDLOAD [+]', 530102, '32', NULL, NULL, NULL, NULL, NULL, NULL, 'MANUAL', NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (9500388, 562056, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500389, 562056, 9500388, 1, 'LITERAL', 0, NULL, 'USB');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500390, 562056, 9500388, 2, 'LITERAL', 0, NULL, 'TDLOAD');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (9500391, 562056, 9500388, 3, 'OPTIONAL', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (9500392, 562056, 9500391, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500393, 562056, 9500392, 1, 'LITERAL', 0, NULL, '+');
INSERT INTO firmware_command (id, firmware_id, position, name, syntax, description, evidence, source_id, page, entry_id, location) VALUES (551047, 530002, 51, 'Load the variables from tape, turbo', 'USB TDLOAD [+]', 'The F&M turbo tape routine that loads the strings and arrays from tape like the normal command but much faster. The `+` form is the improved version with a different recording format: files made by the normal form load with both, files made by the `+` form load only with the `+` form.

Entry 47 of the command table (`$C18B` in bank 0 of the card ROM): routine at `$DEA9` in bank 3 (slot code `$70`); type `$11` (it switches the printer off (b4)).', 'MANUAL', 530102, '32', 560047, NULL);
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind) VALUES (8500139, 551047, NULL, 1, 'SEQUENCE');
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, text, attached) VALUES (8500140, 551047, 8500139, 1, 'LITERAL', 'USB', 0);
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, text, attached) VALUES (8500141, 551047, 8500139, 2, 'LITERAL', 'TDLOAD', 0);
INSERT INTO entry (id, layer_id, name, category_id, operation, redefines_id, description, difference_notes, notes, usage_mode, implemented) VALUES (560048, 550002, 'DOS LOCK', 1, 'ADD', NULL, 'Protects a file of the disk, or all the files if no name is given: `D` against deletion and `W` against writing; with neither, both. Drive 1 is used unless a drive is given.', NULL, NULL, 'BOTH', 1);
INSERT INTO entry_source (entry_id, source_id, page, location) VALUES (560048, 530102, '49', NULL);
INSERT INTO entry_source (entry_id, source_id, page, location) VALUES (560048, 550101, NULL, 'Tab. $C192');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, source_id, page, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence, location) VALUES (562057, 560048, 1, NULL, NULL, 'DOS LOCK [,filename] [,D] [,W] [/drive]', 530102, '49', NULL, NULL, NULL, NULL, NULL, NULL, 'MANUAL', NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (564060, 562057, 'filename', 'NONE', NULL, NULL, 'Name of the file on the PC, between quotation marks and without extension: the PC program adds `.comx`, `.bin`, `.ram`, `.img` or `.txt`.', 'MANUAL');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (564061, 562057, 'drive', 'NONE', NULL, NULL, 'Drive number, 1 or 2.', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (9500394, 562057, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id, token_id) VALUES (9500395, 562057, 9500394, 1, 'KEYWORD', 0, NULL, 500445, 500445);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500396, 562057, 9500394, 2, 'LITERAL', 0, NULL, 'LOCK');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (9500397, 562057, 9500394, 3, 'OPTIONAL', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (9500398, 562057, 9500397, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500399, 562057, 9500398, 1, 'LITERAL', 0, NULL, ',');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (9500400, 562057, 9500398, 2, 'PARAMETER', 0, NULL, 564060, 500802);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (9500401, 562057, 9500394, 4, 'OPTIONAL', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (9500402, 562057, 9500401, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500403, 562057, 9500402, 1, 'LITERAL', 0, NULL, ',');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500404, 562057, 9500402, 2, 'LITERAL', 0, NULL, 'D');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (9500405, 562057, 9500394, 5, 'OPTIONAL', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (9500406, 562057, 9500405, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500407, 562057, 9500406, 1, 'LITERAL', 0, NULL, ',');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500408, 562057, 9500406, 2, 'LITERAL', 0, NULL, 'W');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (9500409, 562057, 9500394, 6, 'OPTIONAL', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (9500410, 562057, 9500409, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500411, 562057, 9500410, 1, 'LITERAL', 0, NULL, '/');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (9500412, 562057, 9500410, 2, 'PARAMETER', 0, NULL, 564061, 500801);
INSERT INTO firmware_command (id, firmware_id, position, name, syntax, description, evidence, source_id, page, entry_id, location) VALUES (551048, 530002, 52, 'Protect files', 'DOS LOCK [,filename] [,D] [,W] [/drive]', 'Protects a file of the disk, or all the files if no name is given: `D` against deletion and `W` against writing; with neither, both. Drive 1 is used unless a drive is given.

Entry 48 of the command table (`$C192` in bank 0 of the card ROM): routine at `$C0E0` in bank 3 (slot code `$70`); type `$18` (a value is always returned (b0 = 0); DOS command (b3); it switches the printer off (b4)).', 'MANUAL', 530102, '49', 560048, NULL);
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind) VALUES (8500142, 551048, NULL, 1, 'SEQUENCE');
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, text, attached) VALUES (8500143, 551048, 8500142, 1, 'LITERAL', 'DOS', 0);
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, text, attached) VALUES (8500144, 551048, 8500142, 2, 'LITERAL', 'LOCK', 0);
INSERT INTO entry (id, layer_id, name, category_id, operation, redefines_id, description, difference_notes, notes, usage_mode, implemented) VALUES (560049, 550002, 'DOS UNLOCK', 1, 'ADD', NULL, 'Removes the protection of a file of the disk, or of all the files: `D` the protection against deletion and `W` against writing; with neither, both. Drive 1 is used unless a drive is given.', NULL, NULL, 'BOTH', 1);
INSERT INTO entry_source (entry_id, source_id, page, location) VALUES (560049, 530102, '49', NULL);
INSERT INTO entry_source (entry_id, source_id, page, location) VALUES (560049, 550101, NULL, 'Tab. $C19B');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, source_id, page, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence, location) VALUES (562058, 560049, 1, NULL, NULL, 'DOS UNLOCK [,filename] [,D] [,W] [/drive]', 530102, '49', NULL, NULL, NULL, NULL, NULL, NULL, 'MANUAL', NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (564062, 562058, 'filename', 'NONE', NULL, NULL, 'Name of the file on the PC, between quotation marks and without extension: the PC program adds `.comx`, `.bin`, `.ram`, `.img` or `.txt`.', 'MANUAL');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (564063, 562058, 'drive', 'NONE', NULL, NULL, 'Drive number, 1 or 2.', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (9500413, 562058, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id, token_id) VALUES (9500414, 562058, 9500413, 1, 'KEYWORD', 0, NULL, 500445, 500445);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500415, 562058, 9500413, 2, 'LITERAL', 0, NULL, 'UNLOCK');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (9500416, 562058, 9500413, 3, 'OPTIONAL', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (9500417, 562058, 9500416, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500418, 562058, 9500417, 1, 'LITERAL', 0, NULL, ',');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (9500419, 562058, 9500417, 2, 'PARAMETER', 0, NULL, 564062, 500802);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (9500420, 562058, 9500413, 4, 'OPTIONAL', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (9500421, 562058, 9500420, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500422, 562058, 9500421, 1, 'LITERAL', 0, NULL, ',');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500423, 562058, 9500421, 2, 'LITERAL', 0, NULL, 'D');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (9500424, 562058, 9500413, 5, 'OPTIONAL', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (9500425, 562058, 9500424, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500426, 562058, 9500425, 1, 'LITERAL', 0, NULL, ',');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500427, 562058, 9500425, 2, 'LITERAL', 0, NULL, 'W');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (9500428, 562058, 9500413, 6, 'OPTIONAL', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (9500429, 562058, 9500428, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500430, 562058, 9500429, 1, 'LITERAL', 0, NULL, '/');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (9500431, 562058, 9500429, 2, 'PARAMETER', 0, NULL, 564063, 500801);
INSERT INTO firmware_command (id, firmware_id, position, name, syntax, description, evidence, source_id, page, entry_id, location) VALUES (551049, 530002, 53, 'Remove file protection', 'DOS UNLOCK [,filename] [,D] [,W] [/drive]', 'Removes the protection of a file of the disk, or of all the files: `D` the protection against deletion and `W` against writing; with neither, both. Drive 1 is used unless a drive is given.

Entry 49 of the command table (`$C19B` in bank 0 of the card ROM): routine at `$C260` in bank 3 (slot code `$70`); type `$18` (a value is always returned (b0 = 0); DOS command (b3); it switches the printer off (b4)).', 'MANUAL', 530102, '49', 560049, NULL);
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind) VALUES (8500145, 551049, NULL, 1, 'SEQUENCE');
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, text, attached) VALUES (8500146, 551049, 8500145, 1, 'LITERAL', 'DOS', 0);
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, text, attached) VALUES (8500147, 551049, 8500145, 2, 'LITERAL', 'UNLOCK', 0);
INSERT INTO entry (id, layer_id, name, category_id, operation, redefines_id, description, difference_notes, notes, usage_mode, implemented) VALUES (560050, 550002, 'DOS INIT', 1, 'ADD', NULL, 'Formats a disk, with the same questions as the INIT program of the DOS disk. The DOS is booted afterwards.', NULL, NULL, 'BOTH', 1);
INSERT INTO entry_source (entry_id, source_id, page, location) VALUES (560050, 530102, '48', NULL);
INSERT INTO entry_source (entry_id, source_id, page, location) VALUES (560050, 550101, NULL, 'Tab. $C1A6');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, source_id, page, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence, location) VALUES (562059, 560050, 1, NULL, NULL, 'DOS INIT', 530102, '48', NULL, NULL, NULL, NULL, NULL, NULL, 'MANUAL', NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (9500432, 562059, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id, token_id) VALUES (9500433, 562059, 9500432, 1, 'KEYWORD', 0, NULL, 500445, 500445);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500434, 562059, 9500432, 2, 'LITERAL', 0, NULL, 'INIT');
INSERT INTO firmware_command (id, firmware_id, position, name, syntax, description, evidence, source_id, page, entry_id, location) VALUES (551050, 530002, 54, 'Format a disk', 'DOS INIT', 'Formats a disk, with the same questions as the INIT program of the DOS disk. The DOS is booted afterwards.

Entry 50 of the command table (`$C1A6` in bank 0 of the card ROM): routine at `$CEA1` in bank 3 (slot code `$70`); type `$18` (a value is always returned (b0 = 0); DOS command (b3); it switches the printer off (b4)).', 'MANUAL', 530102, '48', 560050, NULL);
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind) VALUES (8500148, 551050, NULL, 1, 'SEQUENCE');
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, text, attached) VALUES (8500149, 551050, 8500148, 1, 'LITERAL', 'DOS', 0);
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, text, attached) VALUES (8500150, 551050, 8500148, 2, 'LITERAL', 'INIT', 0);
INSERT INTO entry (id, layer_id, name, category_id, operation, redefines_id, description, difference_notes, notes, usage_mode, implemented) VALUES (560051, 550002, 'DOS BOOT', 1, 'ADD', NULL, 'Forces the COMX DOS 1.4 to be booted again from the ROM. The startup program of a disk is not used.', NULL, NULL, 'BOTH', 1);
INSERT INTO entry_source (entry_id, source_id, page, location) VALUES (560051, 530102, '48', NULL);
INSERT INTO entry_source (entry_id, source_id, page, location) VALUES (560051, 550101, NULL, 'Tab. $C1AF');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, source_id, page, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence, location) VALUES (562060, 560051, 1, NULL, NULL, 'DOS BOOT', 530102, '48', NULL, NULL, NULL, NULL, NULL, NULL, 'MANUAL', NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (9500435, 562060, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id, token_id) VALUES (9500436, 562060, 9500435, 1, 'KEYWORD', 0, NULL, 500445, 500445);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500437, 562060, 9500435, 2, 'LITERAL', 0, NULL, 'BOOT');
INSERT INTO firmware_command (id, firmware_id, position, name, syntax, description, evidence, source_id, page, entry_id, location) VALUES (551051, 530002, 55, 'Boot the DOS from ROM', 'DOS BOOT', 'Forces the COMX DOS 1.4 to be booted again from the ROM. The startup program of a disk is not used.

Entry 51 of the command table (`$C1AF` in bank 0 of the card ROM): routine at `$C013` in bank 3 (slot code `$70`); type `$18` (a value is always returned (b0 = 0); DOS command (b3); it switches the printer off (b4)).', 'MANUAL', 530102, '48', 560051, NULL);
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind) VALUES (8500151, 551051, NULL, 1, 'SEQUENCE');
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, text, attached) VALUES (8500152, 551051, 8500151, 1, 'LITERAL', 'DOS', 0);
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, text, attached) VALUES (8500153, 551051, 8500151, 2, 'LITERAL', 'BOOT', 0);
INSERT INTO entry (id, layer_id, name, category_id, operation, redefines_id, description, difference_notes, notes, usage_mode, implemented) VALUES (560052, 550002, 'DOS STARTUP', 1, 'ADD', NULL, 'Formats a disk like `DOS INIT`, but with an F&M boot sector that loads and runs a program called `STARTUP` when the DOS is booted from that disk after a power-up. Right afterwards the next DOS command fails with error 130, because the DOS boots and finds no `STARTUP` yet; a `DOS NEW` clears it.', NULL, NULL, 'BOTH', 1);
INSERT INTO entry_source (entry_id, source_id, page, location) VALUES (560052, 530102, '48', NULL);
INSERT INTO entry_source (entry_id, source_id, page, location) VALUES (560052, 550101, NULL, 'Tab. $C1B8');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, source_id, page, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence, location) VALUES (562061, 560052, 1, NULL, NULL, 'DOS STARTUP', 530102, '48', NULL, NULL, NULL, NULL, NULL, NULL, 'MANUAL', NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (9500438, 562061, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id, token_id) VALUES (9500439, 562061, 9500438, 1, 'KEYWORD', 0, NULL, 500445, 500445);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500440, 562061, 9500438, 2, 'LITERAL', 0, NULL, 'STARTUP');
INSERT INTO firmware_command (id, firmware_id, position, name, syntax, description, evidence, source_id, page, entry_id, location) VALUES (551052, 530002, 56, 'Format a disk with a startup program', 'DOS STARTUP', 'Formats a disk like `DOS INIT`, but with an F&M boot sector that loads and runs a program called `STARTUP` when the DOS is booted from that disk after a power-up. Right afterwards the next DOS command fails with error 130, because the DOS boots and finds no `STARTUP` yet; a `DOS NEW` clears it.

Entry 52 of the command table (`$C1B8` in bank 0 of the card ROM): routine at `$CEF5` in bank 3 (slot code `$70`); type `$18` (a value is always returned (b0 = 0); DOS command (b3); it switches the printer off (b4)).', 'MANUAL', 530102, '48', 560052, NULL);
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind) VALUES (8500154, 551052, NULL, 1, 'SEQUENCE');
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, text, attached) VALUES (8500155, 551052, 8500154, 1, 'LITERAL', 'DOS', 0);
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, text, attached) VALUES (8500156, 551052, 8500154, 2, 'LITERAL', 'STARTUP', 0);
INSERT INTO entry (id, layer_id, name, category_id, operation, redefines_id, description, difference_notes, notes, usage_mode, implemented) VALUES (560053, 550002, 'DOS FILECOPY', 1, 'ADD', NULL, 'Copies one file of a disk. It destroys RAM banks 13 and 14, which hold the BASIC memory in use during the copy; that memory is restored only if the command ends well.', NULL, NULL, 'BOTH', 1);
INSERT INTO entry_source (entry_id, source_id, page, location) VALUES (560053, 530102, '49', NULL);
INSERT INTO entry_source (entry_id, source_id, page, location) VALUES (560053, 550101, NULL, 'Tab. $C1C4');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, source_id, page, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence, location) VALUES (562062, 560053, 1, NULL, NULL, 'DOS FILECOPY', 530102, '49', NULL, NULL, NULL, NULL, NULL, NULL, 'MANUAL', NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (9500441, 562062, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id, token_id) VALUES (9500442, 562062, 9500441, 1, 'KEYWORD', 0, NULL, 500445, 500445);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500443, 562062, 9500441, 2, 'LITERAL', 0, NULL, 'FILECOPY');
INSERT INTO firmware_command (id, firmware_id, position, name, syntax, description, evidence, source_id, page, entry_id, location) VALUES (551053, 530002, 57, 'Copy a file', 'DOS FILECOPY', 'Copies one file of a disk. It destroys RAM banks 13 and 14, which hold the BASIC memory in use during the copy; that memory is restored only if the command ends well.

Entry 53 of the command table (`$C1C4` in bank 0 of the card ROM): routine at `$D0B7` in bank 3 (slot code `$70`); type `$18` (a value is always returned (b0 = 0); DOS command (b3); it switches the printer off (b4)).', 'MANUAL', 530102, '49', 560053, NULL);
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind) VALUES (8500157, 551053, NULL, 1, 'SEQUENCE');
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, text, attached) VALUES (8500158, 551053, 8500157, 1, 'LITERAL', 'DOS', 0);
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, text, attached) VALUES (8500159, 551053, 8500157, 2, 'LITERAL', 'FILECOPY', 0);
INSERT INTO entry (id, layer_id, name, category_id, operation, redefines_id, description, difference_notes, notes, usage_mode, implemented) VALUES (560054, 550002, 'USB MON', 1, 'ADD', NULL, 'Starts the F&M machine-code monitor. Its program start value is kept in the first bytes of the user area, so it is saved with the program by `USB PSAVE` and must never be set below the end of that area, or the monitor crashes. A machine-code program can call the register read function of the monitor through a subroutine of the firmware.', NULL, 'A menu program, not a command-line monitor: the options (change memory, hexdump, move, auto-store, read registers, auto-increment, increment and decrement, delete, insert, clear, program start, text colour, back) are chosen with the keys named on the screen and no command is typed, so it adds no row to the table of firmware commands: its keys are in the firmware section of the monitor. TESTED by the user on the Emma 02; the names of the options are the texts of the card ROM (INFERRED).', 'BOTH', 1);
INSERT INTO entry_source (entry_id, source_id, page, location) VALUES (560054, 530102, '35', NULL);
INSERT INTO entry_source (entry_id, source_id, page, location) VALUES (560054, 550101, NULL, 'Tab. $C1D1');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, source_id, page, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence, location) VALUES (562063, 560054, 1, NULL, NULL, 'USB MON', 530102, '35', NULL, NULL, NULL, NULL, NULL, NULL, 'MANUAL', NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (9500444, 562063, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500445, 562063, 9500444, 1, 'LITERAL', 0, NULL, 'USB');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500446, 562063, 9500444, 2, 'LITERAL', 0, NULL, 'MON');
INSERT INTO form_action (form_id, action_id, coverage, notes) SELECT 562063, id, 'FULL', 'The menu keys of the monitor are in the firmware section Superboard monitor (USB MON).' FROM action WHERE code = 'SYS_MONITOR';
INSERT INTO firmware_command (id, firmware_id, position, name, syntax, description, evidence, source_id, page, entry_id, location) VALUES (551054, 530002, 58, 'Start the F&M monitor', 'USB MON', 'Starts the F&M machine-code monitor. Its program start value is kept in the first bytes of the user area, so it is saved with the program by `USB PSAVE` and must never be set below the end of that area, or the monitor crashes. A machine-code program can call the register read function of the monitor through a subroutine of the firmware.

Entry 54 of the command table (`$C1D1` in bank 0 of the card ROM): routine at `$D9D3` in bank 6 (slot code `$D0`); type `$11` (it switches the printer off (b4)).', 'MANUAL', 530102, '35', 560054, NULL);
INSERT INTO firmware_command_action (firmware_command_id, action_id, coverage, notes) SELECT 551054, id, 'FULL', 'The menu keys of the monitor are in the firmware section Superboard monitor (USB MON).' FROM action WHERE code = 'SYS_MONITOR';
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind) VALUES (8500160, 551054, NULL, 1, 'SEQUENCE');
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, text, attached) VALUES (8500161, 551054, 8500160, 1, 'LITERAL', 'USB', 0);
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, text, attached) VALUES (8500162, 551054, 8500160, 2, 'LITERAL', 'MON', 0);
INSERT INTO entry (id, layer_id, name, category_id, operation, redefines_id, description, difference_notes, notes, usage_mode, implemented) VALUES (560055, 550002, 'USB TENNIS', 1, 'ADD', NULL, 'Starts the game Tennismania. The BASIC RAM it uses is saved to RAM bank 15 and restored on exit ([[CNTL]] + [[B]]); the high scores are kept in the NVRAM under software number 11.', NULL, NULL, 'BOTH', 1);
INSERT INTO entry_source (entry_id, source_id, page, location) VALUES (560055, 530102, '36', NULL);
INSERT INTO entry_source (entry_id, source_id, page, location) VALUES (560055, 550101, NULL, 'Tab. $C1D9');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, source_id, page, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence, location) VALUES (562064, 560055, 1, NULL, NULL, 'USB TENNIS', 530102, '36', NULL, NULL, NULL, NULL, NULL, NULL, 'MANUAL', NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (9500447, 562064, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500448, 562064, 9500447, 1, 'LITERAL', 0, NULL, 'USB');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500449, 562064, 9500447, 2, 'LITERAL', 0, NULL, 'TENNIS');
INSERT INTO firmware_command (id, firmware_id, position, name, syntax, description, evidence, source_id, page, entry_id, location) VALUES (551055, 530002, 59, 'Play Tennismania', 'USB TENNIS', 'Starts the game Tennismania. The BASIC RAM it uses is saved to RAM bank 15 and restored on exit ([[CNTL]] + [[B]]); the high scores are kept in the NVRAM under software number 11.

Entry 55 of the command table (`$C1D9` in bank 0 of the card ROM): routine at `$D919` in bank 6 (slot code `$D0`); type `$11` (it switches the printer off (b4)).', 'MANUAL', 530102, '36', 560055, NULL);
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind) VALUES (8500163, 551055, NULL, 1, 'SEQUENCE');
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, text, attached) VALUES (8500164, 551055, 8500163, 1, 'LITERAL', 'USB', 0);
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, text, attached) VALUES (8500165, 551055, 8500163, 2, 'LITERAL', 'TENNIS', 0);
INSERT INTO entry (id, layer_id, name, category_id, operation, redefines_id, description, difference_notes, notes, usage_mode, implemented) VALUES (560056, 550002, 'DOS LABEL', 1, 'ADD', NULL, 'Changes the name of the disk to a string of at most 8 characters.', NULL, NULL, 'BOTH', 1);
INSERT INTO entry_source (entry_id, source_id, page, location) VALUES (560056, 530102, '49', NULL);
INSERT INTO entry_source (entry_id, source_id, page, location) VALUES (560056, 550101, NULL, 'Tab. $C1E4');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, source_id, page, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence, location) VALUES (562065, 560056, 1, NULL, NULL, 'DOS LABEL,diskname [/drive]', 530102, '49', NULL, NULL, NULL, NULL, NULL, NULL, 'MANUAL', NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (564064, 562065, 'diskname', 'NONE', NULL, NULL, 'The new name, at most 8 characters.', 'MANUAL');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (564065, 562065, 'drive', 'NONE', NULL, NULL, 'Drive number, 1 or 2.', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (9500450, 562065, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id, token_id) VALUES (9500451, 562065, 9500450, 1, 'KEYWORD', 0, NULL, 500445, 500445);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500452, 562065, 9500450, 2, 'LITERAL', 0, NULL, 'LABEL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500453, 562065, 9500450, 3, 'LITERAL', 0, NULL, ',');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (9500454, 562065, 9500450, 4, 'PARAMETER', 0, NULL, 564064, 500802);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (9500455, 562065, 9500450, 5, 'OPTIONAL', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (9500456, 562065, 9500455, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500457, 562065, 9500456, 1, 'LITERAL', 0, NULL, '/');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (9500458, 562065, 9500456, 2, 'PARAMETER', 0, NULL, 564065, 500801);
INSERT INTO firmware_command (id, firmware_id, position, name, syntax, description, evidence, source_id, page, entry_id, location) VALUES (551056, 530002, 60, 'Change the disk name', 'DOS LABEL,diskname [/drive]', 'Changes the name of the disk to a string of at most 8 characters.

Entry 56 of the command table (`$C1E4` in bank 0 of the card ROM): routine at `$CF2B` in bank 3 (slot code `$70`); type `$18` (a value is always returned (b0 = 0); DOS command (b3); it switches the printer off (b4)).', 'MANUAL', 530102, '49', 560056, NULL);
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind) VALUES (8500166, 551056, NULL, 1, 'SEQUENCE');
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, text, attached) VALUES (8500167, 551056, 8500166, 1, 'LITERAL', 'DOS', 0);
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, text, attached) VALUES (8500168, 551056, 8500166, 2, 'LITERAL', 'LABEL', 0);
INSERT INTO entry (id, layer_id, name, category_id, operation, redefines_id, description, difference_notes, notes, usage_mode, implemented) VALUES (560057, 550002, 'USB NVPUT', 1, 'ADD', NULL, 'Stores data in the NVRAM software area under an identification number: either a block of memory (from the source address, the given number of bytes) or the value of an integer variable together with a string. The returned string is empty when it worked, or holds the error message. Without a string variable an error stops the program. A machine-code program can call the block form through a subroutine of the firmware.', NULL, NULL, 'BOTH', 1);
INSERT INTO entry_source (entry_id, source_id, page, location) VALUES (560057, 530102, '21', NULL);
INSERT INTO entry_source (entry_id, source_id, page, location) VALUES (560057, 550101, NULL, 'Tab. $C1EE');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, source_id, page, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence, location) VALUES (562066, 560057, 1, 'Store a block of memory', 'Returns a string.', '[STR =] USB NVPUT (id, source, bytes)', 530102, '21', NULL, NULL, NULL, NULL, NULL, NULL, 'MANUAL', NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (564066, 562066, 'id', 'NONE', NULL, NULL, 'Software identification number in the NVRAM software area, 1 to 255.', 'MANUAL');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (564067, 562066, 'source', 'NONE', NULL, NULL, 'First address of the block to store.', 'MANUAL');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (564068, 562066, 'bytes', 'NONE', NULL, NULL, 'Number of bytes to store.', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (9500459, 562066, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500460, 562066, 9500459, 1, 'LITERAL', 0, NULL, 'USB');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500461, 562066, 9500459, 2, 'LITERAL', 0, NULL, 'NVPUT');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500462, 562066, 9500459, 3, 'LITERAL', 0, NULL, '(');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (9500463, 562066, 9500459, 4, 'PARAMETER', 0, NULL, 564066, 500801);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500464, 562066, 9500459, 5, 'LITERAL', 0, NULL, ',');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (9500465, 562066, 9500459, 6, 'PARAMETER', 0, NULL, 564067, 500801);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500466, 562066, 9500459, 7, 'LITERAL', 0, NULL, ',');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (9500467, 562066, 9500459, 8, 'PARAMETER', 0, NULL, 564068, 500801);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500468, 562066, 9500459, 9, 'LITERAL', 0, NULL, ')');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, source_id, page, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence, location) VALUES (562067, 560057, 2, 'Store an integer and a string', 'Returns a string.', '[STR =] USB NVPUT (id, integer, string)', 530102, '21', NULL, NULL, NULL, NULL, NULL, NULL, 'MANUAL', NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (564069, 562067, 'id', 'NONE', NULL, NULL, 'Software identification number in the NVRAM software area, 1 to 255.', 'MANUAL');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (564070, 562067, 'integer', 'NONE', NULL, NULL, 'An integer variable.', 'MANUAL');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (564071, 562067, 'string', 'NONE', NULL, NULL, 'A string variable.', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (9500469, 562067, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500470, 562067, 9500469, 1, 'LITERAL', 0, NULL, 'USB');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500471, 562067, 9500469, 2, 'LITERAL', 0, NULL, 'NVPUT');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500472, 562067, 9500469, 3, 'LITERAL', 0, NULL, '(');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (9500473, 562067, 9500469, 4, 'PARAMETER', 0, NULL, 564069, 500801);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500474, 562067, 9500469, 5, 'LITERAL', 0, NULL, ',');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (9500475, 562067, 9500469, 6, 'PARAMETER', 0, NULL, 564070, 500801);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500476, 562067, 9500469, 7, 'LITERAL', 0, NULL, ',');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (9500477, 562067, 9500469, 8, 'PARAMETER', 0, NULL, 564071, 500801);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500478, 562067, 9500469, 9, 'LITERAL', 0, NULL, ')');
INSERT INTO firmware_command (id, firmware_id, position, name, syntax, description, evidence, source_id, page, entry_id, location) VALUES (551057, 530002, 61, 'Store data in the NVRAM software area', 'USB NVPUT (id, source, bytes)', 'Stores data in the NVRAM software area under an identification number: either a block of memory (from the source address, the given number of bytes) or the value of an integer variable together with a string. The returned string is empty when it worked, or holds the error message. Without a string variable an error stops the program. A machine-code program can call the block form through a subroutine of the firmware.

Other forms: `USB NVPUT (id, integer, string)`.

Entry 57 of the command table (`$C1EE` in bank 0 of the card ROM): routine at `$D3CB` in the same bank; type `$13` (it can return a string or an integer (b1); it switches the printer off (b4)).', 'MANUAL', 530102, '21', 560057, NULL);
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind) VALUES (8500169, 551057, NULL, 1, 'SEQUENCE');
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, text, attached) VALUES (8500170, 551057, 8500169, 1, 'LITERAL', 'USB', 0);
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, text, attached) VALUES (8500171, 551057, 8500169, 2, 'LITERAL', 'NVPUT', 0);
INSERT INTO entry (id, layer_id, name, category_id, operation, redefines_id, description, difference_notes, notes, usage_mode, implemented) VALUES (560058, 550002, 'USB NVIGET', 1, 'ADD', NULL, 'Gives the integer stored under an identification number by the second form of `USB NVPUT`; the value is 0 if the number is not found or there is no NVRAM.', NULL, NULL, 'BOTH', 1);
INSERT INTO entry_source (entry_id, source_id, page, location) VALUES (560058, 530102, '23', NULL);
INSERT INTO entry_source (entry_id, source_id, page, location) VALUES (560058, 550101, NULL, 'Tab. $C1F7');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, source_id, page, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence, location) VALUES (562068, 560058, 1, NULL, 'Returns an integer.', 'INT = USB NVIGET (id)', 530102, '23', NULL, NULL, NULL, NULL, NULL, NULL, 'MANUAL', NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (564072, 562068, 'id', 'NONE', NULL, NULL, 'Software identification number in the NVRAM software area, 1 to 255.', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (9500479, 562068, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500480, 562068, 9500479, 1, 'LITERAL', 0, NULL, 'USB');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500481, 562068, 9500479, 2, 'LITERAL', 0, NULL, 'NVIGET');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500482, 562068, 9500479, 3, 'LITERAL', 0, NULL, '(');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (9500483, 562068, 9500479, 4, 'PARAMETER', 0, NULL, 564072, 500801);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500484, 562068, 9500479, 5, 'LITERAL', 0, NULL, ')');
INSERT INTO firmware_command (id, firmware_id, position, name, syntax, description, evidence, source_id, page, entry_id, location) VALUES (551058, 530002, 62, 'Get a stored integer', 'USB NVIGET (id)', 'Gives the integer stored under an identification number by the second form of `USB NVPUT`; the value is 0 if the number is not found or there is no NVRAM.

Entry 58 of the command table (`$C1F7` in bank 0 of the card ROM): routine at `$D595` in the same bank; type `$16` (a value is always returned (b0 = 0); it can return a string or an integer (b1); it leaves the USB routine and goes back to BASIC (b2); it switches the printer off (b4)).', 'MANUAL', 530102, '23', 560058, NULL);
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind) VALUES (8500172, 551058, NULL, 1, 'SEQUENCE');
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, text, attached) VALUES (8500173, 551058, 8500172, 1, 'LITERAL', 'USB', 0);
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, text, attached) VALUES (8500174, 551058, 8500172, 2, 'LITERAL', 'NVIGET', 0);
INSERT INTO entry (id, layer_id, name, category_id, operation, redefines_id, description, difference_notes, notes, usage_mode, implemented) VALUES (560059, 550002, 'USB NVSGET', 1, 'ADD', NULL, 'Gives the string stored under an identification number by the second form of `USB NVPUT`; the string is empty if the number is not found or there is no NVRAM.', NULL, NULL, 'BOTH', 1);
INSERT INTO entry_source (entry_id, source_id, page, location) VALUES (560059, 530102, '23', NULL);
INSERT INTO entry_source (entry_id, source_id, page, location) VALUES (560059, 550101, NULL, 'Tab. $C201');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, source_id, page, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence, location) VALUES (562069, 560059, 1, NULL, 'Returns a string.', 'STR = USB NVSGET (id)', 530102, '23', NULL, NULL, NULL, NULL, NULL, NULL, 'MANUAL', NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (564073, 562069, 'id', 'NONE', NULL, NULL, 'Software identification number in the NVRAM software area, 1 to 255.', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (9500485, 562069, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500486, 562069, 9500485, 1, 'LITERAL', 0, NULL, 'USB');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500487, 562069, 9500485, 2, 'LITERAL', 0, NULL, 'NVSGET');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500488, 562069, 9500485, 3, 'LITERAL', 0, NULL, '(');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (9500489, 562069, 9500485, 4, 'PARAMETER', 0, NULL, 564073, 500801);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500490, 562069, 9500485, 5, 'LITERAL', 0, NULL, ')');
INSERT INTO firmware_command (id, firmware_id, position, name, syntax, description, evidence, source_id, page, entry_id, location) VALUES (551059, 530002, 63, 'Get a stored string', 'USB NVSGET (id)', 'Gives the string stored under an identification number by the second form of `USB NVPUT`; the string is empty if the number is not found or there is no NVRAM.

Entry 59 of the command table (`$C201` in bank 0 of the card ROM): routine at `$D5F4` in the same bank; type `$12` (a value is always returned (b0 = 0); it can return a string or an integer (b1); it switches the printer off (b4)).', 'MANUAL', 530102, '23', 560059, NULL);
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind) VALUES (8500175, 551059, NULL, 1, 'SEQUENCE');
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, text, attached) VALUES (8500176, 551059, 8500175, 1, 'LITERAL', 'USB', 0);
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, text, attached) VALUES (8500177, 551059, 8500175, 2, 'LITERAL', 'NVSGET', 0);
INSERT INTO entry (id, layer_id, name, category_id, operation, redefines_id, description, difference_notes, notes, usage_mode, implemented) VALUES (560060, 550002, 'USB NVGET', 1, 'ADD', NULL, 'Copies the block stored under an identification number back to memory, starting at the destination address. The returned string is empty when it worked, or holds the error message. Without a string variable an error stops the program. A machine-code program can call it through a subroutine of the firmware.', NULL, NULL, 'BOTH', 1);
INSERT INTO entry_source (entry_id, source_id, page, location) VALUES (560060, 530102, '22', NULL);
INSERT INTO entry_source (entry_id, source_id, page, location) VALUES (560060, 550101, NULL, 'Tab. $C20B');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, source_id, page, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence, location) VALUES (562070, 560060, 1, NULL, 'Returns a string.', '[STR =] USB NVGET (id, destination)', 530102, '22', NULL, NULL, NULL, NULL, NULL, NULL, 'MANUAL', NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (564074, 562070, 'id', 'NONE', NULL, NULL, 'Software identification number in the NVRAM software area, 1 to 255.', 'MANUAL');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (564075, 562070, 'destination', 'NONE', NULL, NULL, 'First address where the block is put.', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (9500491, 562070, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500492, 562070, 9500491, 1, 'LITERAL', 0, NULL, 'USB');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500493, 562070, 9500491, 2, 'LITERAL', 0, NULL, 'NVGET');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500494, 562070, 9500491, 3, 'LITERAL', 0, NULL, '(');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (9500495, 562070, 9500491, 4, 'PARAMETER', 0, NULL, 564074, 500801);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500496, 562070, 9500491, 5, 'LITERAL', 0, NULL, ',');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (9500497, 562070, 9500491, 6, 'PARAMETER', 0, NULL, 564075, 500801);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500498, 562070, 9500491, 7, 'LITERAL', 0, NULL, ')');
INSERT INTO firmware_command (id, firmware_id, position, name, syntax, description, evidence, source_id, page, entry_id, location) VALUES (551060, 530002, 64, 'Get data from the NVRAM software area', 'USB NVGET (id, destination)', 'Copies the block stored under an identification number back to memory, starting at the destination address. The returned string is empty when it worked, or holds the error message. Without a string variable an error stops the program. A machine-code program can call it through a subroutine of the firmware.

Entry 60 of the command table (`$C20B` in bank 0 of the card ROM): routine at `$D533` in the same bank; type `$13` (it can return a string or an integer (b1); it switches the printer off (b4)).', 'MANUAL', 530102, '22', 560060, NULL);
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind) VALUES (8500178, 551060, NULL, 1, 'SEQUENCE');
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, text, attached) VALUES (8500179, 551060, 8500178, 1, 'LITERAL', 'USB', 0);
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, text, attached) VALUES (8500180, 551060, 8500178, 2, 'LITERAL', 'NVGET', 0);
INSERT INTO entry (id, layer_id, name, category_id, operation, redefines_id, description, difference_notes, notes, usage_mode, implemented) VALUES (560061, 550002, 'USB NVSTART', 1, 'ADD', NULL, 'Moves the start of the software area, which also sets how much NVRAM is left to the user area. The address goes from the start of the NVRAM upwards in steps of 4 bytes; the stored data are moved, and the command is refused if the new area is too small to hold them. It is better not to use it in programs, so as not to change the setup of other users.', NULL, NULL, 'BOTH', 1);
INSERT INTO entry_source (entry_id, source_id, page, location) VALUES (560061, 530102, '23', NULL);
INSERT INTO entry_source (entry_id, source_id, page, location) VALUES (560061, 550101, NULL, 'Tab. $C214');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, source_id, page, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence, location) VALUES (562071, 560061, 1, NULL, NULL, 'USB NVSTART (start)', 530102, '23', NULL, NULL, NULL, NULL, NULL, NULL, 'MANUAL', NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (564076, 562071, 'start', 'NONE', NULL, NULL, 'New start address of the software area, a multiple of 4.', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (9500499, 562071, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500500, 562071, 9500499, 1, 'LITERAL', 0, NULL, 'USB');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500501, 562071, 9500499, 2, 'LITERAL', 0, NULL, 'NVSTART');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500502, 562071, 9500499, 3, 'LITERAL', 0, NULL, '(');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (9500503, 562071, 9500499, 4, 'PARAMETER', 0, NULL, 564076, 500801);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500504, 562071, 9500499, 5, 'LITERAL', 0, NULL, ')');
INSERT INTO firmware_command (id, firmware_id, position, name, syntax, description, evidence, source_id, page, entry_id, location) VALUES (551061, 530002, 65, 'Set the start of the NVRAM software area', 'USB NVSTART (start)', 'Moves the start of the software area, which also sets how much NVRAM is left to the user area. The address goes from the start of the NVRAM upwards in steps of 4 bytes; the stored data are moved, and the command is refused if the new area is too small to hold them. It is better not to use it in programs, so as not to change the setup of other users.

Entry 61 of the command table (`$C214` in bank 0 of the card ROM): routine at `$D62F` in the same bank; type `$11` (it switches the printer off (b4)).', 'MANUAL', 530102, '23', 560061, NULL);
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind) VALUES (8500181, 551061, NULL, 1, 'SEQUENCE');
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, text, attached) VALUES (8500182, 551061, 8500181, 1, 'LITERAL', 'USB', 0);
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, text, attached) VALUES (8500183, 551061, 8500181, 2, 'LITERAL', 'NVSTART', 0);
INSERT INTO entry (id, layer_id, name, category_id, operation, redefines_id, description, difference_notes, notes, usage_mode, implemented) VALUES (560062, 550002, 'USB NVCLR', 1, 'ADD', NULL, 'Clears the whole software area of the NVRAM.', NULL, NULL, 'BOTH', 1);
INSERT INTO entry_source (entry_id, source_id, page, location) VALUES (560062, 530102, '23', NULL);
INSERT INTO entry_source (entry_id, source_id, page, location) VALUES (560062, 550101, NULL, 'Tab. $C21F');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, source_id, page, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence, location) VALUES (562072, 560062, 1, NULL, NULL, 'USB NVCLR', 530102, '23', NULL, NULL, NULL, NULL, NULL, NULL, 'MANUAL', NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (9500505, 562072, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500506, 562072, 9500505, 1, 'LITERAL', 0, NULL, 'USB');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500507, 562072, 9500505, 2, 'LITERAL', 0, NULL, 'NVCLR');
INSERT INTO firmware_command (id, firmware_id, position, name, syntax, description, evidence, source_id, page, entry_id, location) VALUES (551062, 530002, 66, 'Clear the NVRAM software area', 'USB NVCLR', 'Clears the whole software area of the NVRAM.

Entry 62 of the command table (`$C21F` in bank 0 of the card ROM): routine at `$D730` in the same bank; type `$11` (it switches the printer off (b4)).', 'MANUAL', 530102, '23', 560062, NULL);
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind) VALUES (8500184, 551062, NULL, 1, 'SEQUENCE');
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, text, attached) VALUES (8500185, 551062, 8500184, 1, 'LITERAL', 'USB', 0);
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, text, attached) VALUES (8500186, 551062, 8500184, 2, 'LITERAL', 'NVCLR', 0);
INSERT INTO entry (id, layer_id, name, category_id, operation, redefines_id, description, difference_notes, notes, usage_mode, implemented) VALUES (560063, 550002, 'USB NVDEL', 1, 'ADD', NULL, 'Deletes the data stored under an identification number from the NVRAM software area.', NULL, NULL, 'BOTH', 1);
INSERT INTO entry_source (entry_id, source_id, page, location) VALUES (560063, 530102, '24', NULL);
INSERT INTO entry_source (entry_id, source_id, page, location) VALUES (560063, 550101, NULL, 'Tab. $C228');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, source_id, page, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence, location) VALUES (562073, 560063, 1, NULL, NULL, 'USB NVDEL (id)', 530102, '24', NULL, NULL, NULL, NULL, NULL, NULL, 'MANUAL', NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (564077, 562073, 'id', 'NONE', NULL, NULL, 'Software identification number in the NVRAM software area, 1 to 255.', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (9500508, 562073, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500509, 562073, 9500508, 1, 'LITERAL', 0, NULL, 'USB');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500510, 562073, 9500508, 2, 'LITERAL', 0, NULL, 'NVDEL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500511, 562073, 9500508, 3, 'LITERAL', 0, NULL, '(');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (9500512, 562073, 9500508, 4, 'PARAMETER', 0, NULL, 564077, 500801);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500513, 562073, 9500508, 5, 'LITERAL', 0, NULL, ')');
INSERT INTO firmware_command (id, firmware_id, position, name, syntax, description, evidence, source_id, page, entry_id, location) VALUES (551063, 530002, 67, 'Delete a stored item', 'USB NVDEL (id)', 'Deletes the data stored under an identification number from the NVRAM software area.

Entry 63 of the command table (`$C228` in bank 0 of the card ROM): routine at `$D766` in the same bank; type `$11` (it switches the printer off (b4)).', 'MANUAL', 530102, '24', 560063, NULL);
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind) VALUES (8500187, 551063, NULL, 1, 'SEQUENCE');
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, text, attached) VALUES (8500188, 551063, 8500187, 1, 'LITERAL', 'USB', 0);
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, text, attached) VALUES (8500189, 551063, 8500187, 2, 'LITERAL', 'NVDEL', 0);
INSERT INTO entry (id, layer_id, name, category_id, operation, redefines_id, description, difference_notes, notes, usage_mode, implemented) VALUES (560064, 550002, 'USB NVLIST', 1, 'ADD', NULL, 'Lists the software area of the NVRAM: the user area defined, the space used and free, and the identification number, size and name (when known) of each stored item. The NVRAM has four areas: the user area, free for any use with `USB NVPOKE` and `PEEK`; the software area, managed with `USB NVPUT`, `NVGET`, `NVIGET`, `NVSGET`, `NVCLR` and `NVDEL`; the system area, reserved to the firmware; and the clock registers.', NULL, NULL, 'BOTH', 1);
INSERT INTO entry_source (entry_id, source_id, page, location) VALUES (560064, 530102, '20', NULL);
INSERT INTO entry_source (entry_id, source_id, page, location) VALUES (560064, 550101, NULL, 'Tab. $C231');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, source_id, page, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence, location) VALUES (562074, 560064, 1, NULL, NULL, 'USB NVLIST', 530102, '20', NULL, NULL, NULL, NULL, NULL, NULL, 'MANUAL', NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (9500514, 562074, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500515, 562074, 9500514, 1, 'LITERAL', 0, NULL, 'USB');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500516, 562074, 9500514, 2, 'LITERAL', 0, NULL, 'NVLIST');
INSERT INTO firmware_command (id, firmware_id, position, name, syntax, description, evidence, source_id, page, entry_id, location) VALUES (551064, 530002, 68, 'List the NVRAM software area', 'USB NVLIST', 'Lists the software area of the NVRAM: the user area defined, the space used and free, and the identification number, size and name (when known) of each stored item. The NVRAM has four areas: the user area, free for any use with `USB NVPOKE` and `PEEK`; the software area, managed with `USB NVPUT`, `NVGET`, `NVIGET`, `NVSGET`, `NVCLR` and `NVDEL`; the system area, reserved to the firmware; and the clock registers.

Entry 64 of the command table (`$C231` in bank 0 of the card ROM): routine at `$D78B` in the same bank; type `$01` (no flag set).', 'MANUAL', 530102, '20', 560064, NULL);
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind) VALUES (8500190, 551064, NULL, 1, 'SEQUENCE');
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, text, attached) VALUES (8500191, 551064, 8500190, 1, 'LITERAL', 'USB', 0);
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, text, attached) VALUES (8500192, 551064, 8500190, 2, 'LITERAL', 'NVLIST', 0);
INSERT INTO entry (id, layer_id, name, category_id, operation, redefines_id, description, difference_notes, notes, usage_mode, implemented) VALUES (560065, 550002, 'USB CLS', 1, 'ADD', NULL, 'Clears the screen.', NULL, 'It is in the command table of the ROM but not described in the manual [30102]: the effect is from the name and the start-up code, da verificare.', 'BOTH', 1);
INSERT INTO entry_source (entry_id, source_id, page, location) VALUES (560065, 550101, NULL, 'Tab. $C238');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, source_id, page, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence, location) VALUES (562075, 560065, 1, NULL, NULL, 'USB CLS', 550101, '71', NULL, NULL, NULL, NULL, NULL, NULL, 'INFERRED', NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (9500517, 562075, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500518, 562075, 9500517, 1, 'LITERAL', 0, NULL, 'USB');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500519, 562075, 9500517, 2, 'LITERAL', 0, NULL, 'CLS');
INSERT INTO form_action (form_id, action_id, coverage, notes) SELECT 562075, id, 'FULL', NULL FROM action WHERE code = 'SCREEN_CLS';
INSERT INTO firmware_command (id, firmware_id, position, name, syntax, description, evidence, source_id, page, entry_id, location) VALUES (551065, 530002, 69, 'Clear the screen', 'USB CLS', 'Clears the screen.

Entry 65 of the command table (`$C238` in bank 0 of the card ROM): routine at `$DC86` in bank 6 (slot code `$D0`); type `$11` (it switches the printer off (b4)).', 'INFERRED', 550101, NULL, 560065, 'Tab. $C238');
INSERT INTO firmware_command_action (firmware_command_id, action_id, coverage, notes) SELECT 551065, id, 'FULL', NULL FROM action WHERE code = 'SCREEN_CLS';
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind) VALUES (8500193, 551065, NULL, 1, 'SEQUENCE');
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, text, attached) VALUES (8500194, 551065, 8500193, 1, 'LITERAL', 'USB', 0);
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, text, attached) VALUES (8500195, 551065, 8500193, 2, 'LITERAL', 'CLS', 0);
INSERT INTO entry (id, layer_id, name, category_id, operation, redefines_id, description, difference_notes, notes, usage_mode, implemented) VALUES (560066, 550002, 'USB DMON', 1, 'ADD', NULL, 'Starts the F&M disk monitor. It uses some BASIC RAM: the command saves these areas to RAM bank 15 and restores them on the way back to BASIC (key 3).', NULL, 'A menu program, not a command-line monitor: the options (address, increment and decrement, speed, track, side, save track, load track, text colour, back) are chosen with the keys named on the screen and no command is typed, so it adds no row to the table of firmware commands: its keys are in the firmware section of the monitor. TESTED by the user on the Emma 02; the names of the options are the texts of the card ROM (INFERRED).', 'BOTH', 1);
INSERT INTO entry_source (entry_id, source_id, page, location) VALUES (560066, 530102, '35', NULL);
INSERT INTO entry_source (entry_id, source_id, page, location) VALUES (560066, 550101, NULL, 'Tab. $C23E');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, source_id, page, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence, location) VALUES (562076, 560066, 1, NULL, NULL, 'USB DMON', 530102, '35', NULL, NULL, NULL, NULL, NULL, NULL, 'MANUAL', NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (9500520, 562076, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500521, 562076, 9500520, 1, 'LITERAL', 0, NULL, 'USB');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500522, 562076, 9500520, 2, 'LITERAL', 0, NULL, 'DMON');
INSERT INTO form_action (form_id, action_id, coverage, notes) SELECT 562076, id, 'FULL', 'The disk monitor. Its menu keys are in the firmware section Superboard disk monitor (USB DMON).' FROM action WHERE code = 'SYS_MONITOR';
INSERT INTO firmware_command (id, firmware_id, position, name, syntax, description, evidence, source_id, page, entry_id, location) VALUES (551066, 530002, 70, 'Start the F&M disk monitor', 'USB DMON', 'Starts the F&M disk monitor. It uses some BASIC RAM: the command saves these areas to RAM bank 15 and restores them on the way back to BASIC (key 3).

Entry 66 of the command table (`$C23E` in bank 0 of the card ROM): routine at `$D569` in bank 6 (slot code `$D0`); type `$11` (it switches the printer off (b4)).', 'MANUAL', 530102, '35', 560066, NULL);
INSERT INTO firmware_command_action (firmware_command_id, action_id, coverage, notes) SELECT 551066, id, 'FULL', 'The disk monitor. Its menu keys are in the firmware section Superboard disk monitor (USB DMON).' FROM action WHERE code = 'SYS_MONITOR';
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind) VALUES (8500196, 551066, NULL, 1, 'SEQUENCE');
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, text, attached) VALUES (8500197, 551066, 8500196, 1, 'LITERAL', 'USB', 0);
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, text, attached) VALUES (8500198, 551066, 8500196, 2, 'LITERAL', 'DMON', 0);
INSERT INTO entry (id, layer_id, name, category_id, operation, redefines_id, description, difference_notes, notes, usage_mode, implemented) VALUES (560067, 550002, 'USB POFF', 1, 'ADD', NULL, 'Switches the printer output off.', NULL, NULL, 'BOTH', 1);
INSERT INTO entry_source (entry_id, source_id, page, location) VALUES (560067, 530102, '33', NULL);
INSERT INTO entry_source (entry_id, source_id, page, location) VALUES (560067, 550101, NULL, 'Tab. $C247');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, source_id, page, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence, location) VALUES (562077, 560067, 1, NULL, NULL, 'USB POFF', 530102, '33', NULL, NULL, NULL, NULL, NULL, NULL, 'MANUAL', NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (9500523, 562077, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500524, 562077, 9500523, 1, 'LITERAL', 0, NULL, 'USB');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500525, 562077, 9500523, 2, 'LITERAL', 0, NULL, 'POFF');
INSERT INTO form_action (form_id, action_id, coverage, notes) SELECT 562077, id, 'FULL', NULL FROM action WHERE code = 'HW_PRINTER_OFF';
INSERT INTO firmware_command (id, firmware_id, position, name, syntax, description, evidence, source_id, page, entry_id, location) VALUES (551067, 530002, 71, 'Switch the printer off', 'USB POFF', 'Switches the printer output off.

Entry 67 of the command table (`$C247` in bank 0 of the card ROM): routine at `$DE26` in bank 2 (slot code `$50`); type `$01` (no flag set).', 'MANUAL', 530102, '33', 560067, NULL);
INSERT INTO firmware_command_action (firmware_command_id, action_id, coverage, notes) SELECT 551067, id, 'FULL', NULL FROM action WHERE code = 'HW_PRINTER_OFF';
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind) VALUES (8500199, 551067, NULL, 1, 'SEQUENCE');
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, text, attached) VALUES (8500200, 551067, 8500199, 1, 'LITERAL', 'USB', 0);
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, text, attached) VALUES (8500201, 551067, 8500199, 2, 'LITERAL', 'POFF', 0);
INSERT INTO entry (id, layer_id, name, category_id, operation, redefines_id, description, difference_notes, notes, usage_mode, implemented) VALUES (560068, 550002, 'USB PTV', 1, 'ADD', NULL, 'Chooses what happens to the screen after `USB PON`: with 0 (the default) the text goes to the printer only, with 1 to the screen and the printer. With 1 the clock is switched off while the printer is on.', NULL, NULL, 'BOTH', 1);
INSERT INTO entry_source (entry_id, source_id, page, location) VALUES (560068, 530102, '33', NULL);
INSERT INTO entry_source (entry_id, source_id, page, location) VALUES (560068, 550101, NULL, 'Tab. $C250');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, source_id, page, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence, location) VALUES (562078, 560068, 1, NULL, NULL, 'USB PTV (mode)', 530102, '33', NULL, NULL, NULL, NULL, NULL, NULL, 'MANUAL', NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (564078, 562078, 'mode', 'NONE', NULL, NULL, '0 printer only, 1 screen and printer.', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (9500526, 562078, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500527, 562078, 9500526, 1, 'LITERAL', 0, NULL, 'USB');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500528, 562078, 9500526, 2, 'LITERAL', 0, NULL, 'PTV');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500529, 562078, 9500526, 3, 'LITERAL', 0, NULL, '(');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (9500530, 562078, 9500526, 4, 'PARAMETER', 0, NULL, 564078, 500801);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500531, 562078, 9500526, 5, 'LITERAL', 0, NULL, ')');
INSERT INTO firmware_command (id, firmware_id, position, name, syntax, description, evidence, source_id, page, entry_id, location) VALUES (551068, 530002, 72, 'Show the text on the screen while printing', 'USB PTV (mode)', 'Chooses what happens to the screen after `USB PON`: with 0 (the default) the text goes to the printer only, with 1 to the screen and the printer. With 1 the clock is switched off while the printer is on.

Entry 68 of the command table (`$C250` in bank 0 of the card ROM): routine at `$DA99` in bank 6 (slot code `$D0`); type `$01` (no flag set).', 'MANUAL', 530102, '33', 560068, NULL);
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind) VALUES (8500202, 551068, NULL, 1, 'SEQUENCE');
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, text, attached) VALUES (8500203, 551068, 8500202, 1, 'LITERAL', 'USB', 0);
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, text, attached) VALUES (8500204, 551068, 8500202, 2, 'LITERAL', 'PTV', 0);
INSERT INTO entry (id, layer_id, name, category_id, operation, redefines_id, description, difference_notes, notes, usage_mode, implemented) VALUES (560069, 550002, 'USB PON', 1, 'ADD', NULL, 'Looks for a standard printer card and, if there is none, for the thermal printer card, selects it and sends the text output to the printer; control characters are suppressed. `USB POFF` switches it off. Most `USB` and `DOS` commands also switch the printer off, except `USB CAT`, `VER`, `CD`, `HEX`, `BIN`, `NVLIST`, `HELP`, `SYSDISP` and `HISTORY`.', NULL, NULL, 'BOTH', 1);
INSERT INTO entry_source (entry_id, source_id, page, location) VALUES (560069, 530102, '33', NULL);
INSERT INTO entry_source (entry_id, source_id, page, location) VALUES (560069, 550101, NULL, 'Tab. $C258');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, source_id, page, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence, location) VALUES (562079, 560069, 1, NULL, NULL, 'USB PON', 530102, '33', NULL, NULL, NULL, NULL, NULL, NULL, 'MANUAL', NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (9500532, 562079, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500533, 562079, 9500532, 1, 'LITERAL', 0, NULL, 'USB');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500534, 562079, 9500532, 2, 'LITERAL', 0, NULL, 'PON');
INSERT INTO form_action (form_id, action_id, coverage, notes) SELECT 562079, id, 'FULL', NULL FROM action WHERE code = 'HW_PRINTER_ON';
INSERT INTO firmware_command (id, firmware_id, position, name, syntax, description, evidence, source_id, page, entry_id, location) VALUES (551069, 530002, 73, 'Switch the printer on', 'USB PON', 'Looks for a standard printer card and, if there is none, for the thermal printer card, selects it and sends the text output to the printer; control characters are suppressed. `USB POFF` switches it off. Most `USB` and `DOS` commands also switch the printer off, except `USB CAT`, `VER`, `CD`, `HEX`, `BIN`, `NVLIST`, `HELP`, `SYSDISP` and `HISTORY`.

Entry 69 of the command table (`$C258` in bank 0 of the card ROM): routine at `$DDEE` in bank 2 (slot code `$50`); type `$01` (no flag set).', 'MANUAL', 530102, '33', 560069, NULL);
INSERT INTO firmware_command_action (firmware_command_id, action_id, coverage, notes) SELECT 551069, id, 'FULL', NULL FROM action WHERE code = 'HW_PRINTER_ON';
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind) VALUES (8500205, 551069, NULL, 1, 'SEQUENCE');
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, text, attached) VALUES (8500206, 551069, 8500205, 1, 'LITERAL', 'USB', 0);
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, text, attached) VALUES (8500207, 551069, 8500205, 2, 'LITERAL', 'PON', 0);
INSERT INTO entry (id, layer_id, name, category_id, operation, redefines_id, description, difference_notes, notes, usage_mode, implemented) VALUES (560070, 550002, 'USB PKB', 1, 'ADD', NULL, 'Chooses whether the keys typed are also sent to the printer: yes (1, the default) or no (0).', NULL, NULL, 'BOTH', 1);
INSERT INTO entry_source (entry_id, source_id, page, location) VALUES (560070, 530102, '33', NULL);
INSERT INTO entry_source (entry_id, source_id, page, location) VALUES (560070, 550101, NULL, 'Tab. $C260');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, source_id, page, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence, location) VALUES (562080, 560070, 1, NULL, NULL, 'USB PKB (state)', 530102, '33', NULL, NULL, NULL, NULL, NULL, NULL, 'MANUAL', NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (564079, 562080, 'state', 'NONE', NULL, NULL, '0 or 1: off or on.', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (9500535, 562080, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500536, 562080, 9500535, 1, 'LITERAL', 0, NULL, 'USB');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500537, 562080, 9500535, 2, 'LITERAL', 0, NULL, 'PKB');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500538, 562080, 9500535, 3, 'LITERAL', 0, NULL, '(');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (9500539, 562080, 9500535, 4, 'PARAMETER', 0, NULL, 564079, 500801);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500540, 562080, 9500535, 5, 'LITERAL', 0, NULL, ')');
INSERT INTO firmware_command (id, firmware_id, position, name, syntax, description, evidence, source_id, page, entry_id, location) VALUES (551070, 530002, 74, 'Send the keyboard to the printer', 'USB PKB (state)', 'Chooses whether the keys typed are also sent to the printer: yes (1, the default) or no (0).

Entry 70 of the command table (`$C260` in bank 0 of the card ROM): routine at `$DAC8` in bank 6 (slot code `$D0`); type `$01` (no flag set).', 'MANUAL', 530102, '33', 560070, NULL);
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind) VALUES (8500208, 551070, NULL, 1, 'SEQUENCE');
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, text, attached) VALUES (8500209, 551070, 8500208, 1, 'LITERAL', 'USB', 0);
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, text, attached) VALUES (8500210, 551070, 8500208, 2, 'LITERAL', 'PKB', 0);
INSERT INTO entry (id, layer_id, name, category_id, operation, redefines_id, description, difference_notes, notes, usage_mode, implemented) VALUES (560071, 550002, 'USB PMEMDUMP', 1, 'ADD', NULL, 'Prints a memory dump on the printer. If the card window is included, the slot and bank selected with `CARD Sx` and `CARD Bx` are printed.', NULL, NULL, 'BOTH', 1);
INSERT INTO entry_source (entry_id, source_id, page, location) VALUES (560071, 530102, '33', NULL);
INSERT INTO entry_source (entry_id, source_id, page, location) VALUES (560071, 550101, NULL, 'Tab. $C268');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, source_id, page, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence, location) VALUES (562081, 560071, 1, NULL, NULL, 'USB PMEMDUMP (start, end)', 530102, '33', NULL, NULL, NULL, NULL, NULL, NULL, 'MANUAL', NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (564080, 562081, 'start', 'NONE', NULL, NULL, 'First address of the block (16-bit, decimal or hexadecimal, or a variable expression).', 'MANUAL');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (564081, 562081, 'end', 'NONE', NULL, NULL, 'Last address of the block (16-bit, decimal or hexadecimal, or a variable expression).', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (9500541, 562081, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500542, 562081, 9500541, 1, 'LITERAL', 0, NULL, 'USB');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500543, 562081, 9500541, 2, 'LITERAL', 0, NULL, 'PMEMDUMP');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500544, 562081, 9500541, 3, 'LITERAL', 0, NULL, '(');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (9500545, 562081, 9500541, 4, 'PARAMETER', 0, NULL, 564080, 500801);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500546, 562081, 9500541, 5, 'LITERAL', 0, NULL, ',');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (9500547, 562081, 9500541, 6, 'PARAMETER', 0, NULL, 564081, 500801);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500548, 562081, 9500541, 7, 'LITERAL', 0, NULL, ')');
INSERT INTO form_action (form_id, action_id, coverage, notes) SELECT 562081, id, 'PARTIAL', NULL FROM action WHERE code = 'PRINTER_DUMP';
INSERT INTO firmware_command (id, firmware_id, position, name, syntax, description, evidence, source_id, page, entry_id, location) VALUES (551071, 530002, 75, 'Print a memory dump', 'USB PMEMDUMP (start, end)', 'Prints a memory dump on the printer. If the card window is included, the slot and bank selected with `CARD Sx` and `CARD Bx` are printed.

Entry 71 of the command table (`$C268` in bank 0 of the card ROM): routine at `$DDD3` in bank 2 (slot code `$50`); type `$01` (no flag set).', 'MANUAL', 530102, '33', 560071, NULL);
INSERT INTO firmware_command_action (firmware_command_id, action_id, coverage, notes) SELECT 551071, id, 'PARTIAL', NULL FROM action WHERE code = 'PRINTER_DUMP';
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind) VALUES (8500211, 551071, NULL, 1, 'SEQUENCE');
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, text, attached) VALUES (8500212, 551071, 8500211, 1, 'LITERAL', 'USB', 0);
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, text, attached) VALUES (8500213, 551071, 8500211, 2, 'LITERAL', 'PMEMDUMP', 0);
INSERT INTO entry (id, layer_id, name, category_id, operation, redefines_id, description, difference_notes, notes, usage_mode, implemented) VALUES (560072, 550002, 'USB PTEST', 1, 'ADD', NULL, 'Runs the printer test routine.', NULL, NULL, 'BOTH', 1);
INSERT INTO entry_source (entry_id, source_id, page, location) VALUES (560072, 530102, '34', NULL);
INSERT INTO entry_source (entry_id, source_id, page, location) VALUES (560072, 550101, NULL, 'Tab. $C273');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, source_id, page, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence, location) VALUES (562082, 560072, 1, NULL, NULL, 'USB PTEST', 530102, '34', NULL, NULL, NULL, NULL, NULL, NULL, 'MANUAL', NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (9500549, 562082, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500550, 562082, 9500549, 1, 'LITERAL', 0, NULL, 'USB');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500551, 562082, 9500549, 2, 'LITERAL', 0, NULL, 'PTEST');
INSERT INTO form_action (form_id, action_id, coverage, notes) SELECT 562082, id, 'PARTIAL', NULL FROM action WHERE code = 'HW_PRINTER_TEST';
INSERT INTO firmware_command (id, firmware_id, position, name, syntax, description, evidence, source_id, page, entry_id, location) VALUES (551072, 530002, 76, 'Run the printer test', 'USB PTEST', 'Runs the printer test routine.

Entry 72 of the command table (`$C273` in bank 0 of the card ROM): routine at `$DD97` in bank 2 (slot code `$50`); type `$01` (no flag set).', 'MANUAL', 530102, '34', 560072, NULL);
INSERT INTO firmware_command_action (firmware_command_id, action_id, coverage, notes) SELECT 551072, id, 'PARTIAL', NULL FROM action WHERE code = 'HW_PRINTER_TEST';
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind) VALUES (8500214, 551072, NULL, 1, 'SEQUENCE');
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, text, attached) VALUES (8500215, 551072, 8500214, 1, 'LITERAL', 'USB', 0);
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, text, attached) VALUES (8500216, 551072, 8500214, 2, 'LITERAL', 'PTEST', 0);
INSERT INTO entry (id, layer_id, name, category_id, operation, redefines_id, description, difference_notes, notes, usage_mode, implemented) VALUES (560073, 550002, 'USB PCNTL', 1, 'ADD', NULL, 'Chooses what is printed for control characters: suppressed (1) or as hexadecimal values (0). The value is kept in the NVRAM and used by `USB PON`, `PTEST`, `PLIST` and `PPR`.', NULL, NULL, 'BOTH', 1);
INSERT INTO entry_source (entry_id, source_id, page, location) VALUES (560073, 530102, '33', NULL);
INSERT INTO entry_source (entry_id, source_id, page, location) VALUES (560073, 550101, NULL, 'Tab. $C27D');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, source_id, page, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence, location) VALUES (562083, 560073, 1, NULL, NULL, 'USB PCNTL (state)', 530102, '33', NULL, NULL, NULL, NULL, NULL, NULL, 'MANUAL', NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (564082, 562083, 'state', 'NONE', NULL, NULL, '0 or 1: off or on.', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (9500552, 562083, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500553, 562083, 9500552, 1, 'LITERAL', 0, NULL, 'USB');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500554, 562083, 9500552, 2, 'LITERAL', 0, NULL, 'PCNTL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500555, 562083, 9500552, 3, 'LITERAL', 0, NULL, '(');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (9500556, 562083, 9500552, 4, 'PARAMETER', 0, NULL, 564082, 500801);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500557, 562083, 9500552, 5, 'LITERAL', 0, NULL, ')');
INSERT INTO firmware_command (id, firmware_id, position, name, syntax, description, evidence, source_id, page, entry_id, location) VALUES (551073, 530002, 77, 'Choose how control characters are printed', 'USB PCNTL (state)', 'Chooses what is printed for control characters: suppressed (1) or as hexadecimal values (0). The value is kept in the NVRAM and used by `USB PON`, `PTEST`, `PLIST` and `PPR`.

Entry 73 of the command table (`$C27D` in bank 0 of the card ROM): routine at `$D87D` in bank 6 (slot code `$D0`); type `$01` (no flag set).', 'MANUAL', 530102, '33', 560073, NULL);
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind) VALUES (8500217, 551073, NULL, 1, 'SEQUENCE');
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, text, attached) VALUES (8500218, 551073, 8500217, 1, 'LITERAL', 'USB', 0);
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, text, attached) VALUES (8500219, 551073, 8500217, 2, 'LITERAL', 'PCNTL', 0);
INSERT INTO entry (id, layer_id, name, category_id, operation, redefines_id, description, difference_notes, notes, usage_mode, implemented) VALUES (560074, 550002, 'USB PSET', 1, 'ADD', NULL, 'Sets the configuration of the serial printer; it is kept in the NVRAM and used by the other printer commands.', NULL, NULL, 'BOTH', 1);
INSERT INTO entry_source (entry_id, source_id, page, location) VALUES (560074, 530102, '34', NULL);
INSERT INTO entry_source (entry_id, source_id, page, location) VALUES (560074, 550101, NULL, 'Tab. $C287');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, source_id, page, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence, location) VALUES (562084, 560074, 1, NULL, NULL, 'USB PSET', 530102, '34', NULL, NULL, NULL, NULL, NULL, NULL, 'MANUAL', NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (9500558, 562084, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500559, 562084, 9500558, 1, 'LITERAL', 0, NULL, 'USB');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500560, 562084, 9500558, 2, 'LITERAL', 0, NULL, 'PSET');
INSERT INTO firmware_command (id, firmware_id, position, name, syntax, description, evidence, source_id, page, entry_id, location) VALUES (551074, 530002, 78, 'Set the serial printer', 'USB PSET', 'Sets the configuration of the serial printer; it is kept in the NVRAM and used by the other printer commands.

Entry 74 of the command table (`$C287` in bank 0 of the card ROM): routine at `$DE57` in bank 2 (slot code `$50`); type `$01` (no flag set).', 'MANUAL', 530102, '34', 560074, NULL);
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind) VALUES (8500220, 551074, NULL, 1, 'SEQUENCE');
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, text, attached) VALUES (8500221, 551074, 8500220, 1, 'LITERAL', 'USB', 0);
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, text, attached) VALUES (8500222, 551074, 8500220, 2, 'LITERAL', 'PSET', 0);
INSERT INTO entry (id, layer_id, name, category_id, operation, redefines_id, description, difference_notes, notes, usage_mode, implemented) VALUES (560075, 550002, 'USB PLIST', 1, 'ADD', NULL, 'Does the same as `LIST`, with the output sent to the printer.', NULL, NULL, 'BOTH', 1);
INSERT INTO entry_source (entry_id, source_id, page, location) VALUES (560075, 530102, '34', NULL);
INSERT INTO entry_source (entry_id, source_id, page, location) VALUES (560075, 550101, NULL, 'Tab. $C290');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, source_id, page, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence, location) VALUES (562085, 560075, 1, NULL, NULL, 'USB PLIST', 530102, '34', NULL, NULL, NULL, NULL, NULL, NULL, 'MANUAL', NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (9500561, 562085, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500562, 562085, 9500561, 1, 'LITERAL', 0, NULL, 'USB');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500563, 562085, 9500561, 2, 'LITERAL', 0, NULL, 'PLIST');
INSERT INTO form_action (form_id, action_id, coverage, notes) SELECT 562085, id, 'FULL', NULL FROM action WHERE code = 'PRINTER_LIST';
INSERT INTO firmware_command (id, firmware_id, position, name, syntax, description, evidence, source_id, page, entry_id, location) VALUES (551075, 530002, 79, 'List the program on the printer', 'USB PLIST', 'Does the same as `LIST`, with the output sent to the printer.

Entry 75 of the command table (`$C290` in bank 0 of the card ROM): routine at `$DD4B` in bank 2 (slot code `$50`); type `$01` (no flag set).', 'MANUAL', 530102, '34', 560075, NULL);
INSERT INTO firmware_command_action (firmware_command_id, action_id, coverage, notes) SELECT 551075, id, 'FULL', NULL FROM action WHERE code = 'PRINTER_LIST';
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind) VALUES (8500223, 551075, NULL, 1, 'SEQUENCE');
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, text, attached) VALUES (8500224, 551075, 8500223, 1, 'LITERAL', 'USB', 0);
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, text, attached) VALUES (8500225, 551075, 8500223, 2, 'LITERAL', 'PLIST', 0);
INSERT INTO entry (id, layer_id, name, category_id, operation, redefines_id, description, difference_notes, notes, usage_mode, implemented) VALUES (560076, 550002, 'USB PPR', 1, 'ADD', NULL, 'Does the same as `PRINT`, with the output sent to the printer.', NULL, 'The manual [30102] writes `USB PPR / USB PPRINT`; the command table of the ROM holds the word `PPR` (da verificare whether `PPRINT` is also accepted).', 'BOTH', 1);
INSERT INTO entry_source (entry_id, source_id, page, location) VALUES (560076, 530102, '34', NULL);
INSERT INTO entry_source (entry_id, source_id, page, location) VALUES (560076, 550101, NULL, 'Tab. $C297');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, source_id, page, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence, location) VALUES (562086, 560076, 1, NULL, NULL, 'USB PPR', 530102, '34', NULL, NULL, NULL, NULL, NULL, NULL, 'MANUAL', NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (9500564, 562086, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500565, 562086, 9500564, 1, 'LITERAL', 0, NULL, 'USB');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500566, 562086, 9500564, 2, 'LITERAL', 0, NULL, 'PPR');
INSERT INTO form_action (form_id, action_id, coverage, notes) SELECT 562086, id, 'FULL', NULL FROM action WHERE code = 'PRINTER_PRINT';
INSERT INTO firmware_command (id, firmware_id, position, name, syntax, description, evidence, source_id, page, entry_id, location) VALUES (551076, 530002, 80, 'Print on the printer', 'USB PPR', 'Does the same as `PRINT`, with the output sent to the printer.

Entry 76 of the command table (`$C297` in bank 0 of the card ROM): routine at `$DD7D` in bank 2 (slot code `$50`); type `$01` (no flag set).', 'MANUAL', 530102, '34', 560076, NULL);
INSERT INTO firmware_command_action (firmware_command_id, action_id, coverage, notes) SELECT 551076, id, 'FULL', NULL FROM action WHERE code = 'PRINTER_PRINT';
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind) VALUES (8500226, 551076, NULL, 1, 'SEQUENCE');
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, text, attached) VALUES (8500227, 551076, 8500226, 1, 'LITERAL', 'USB', 0);
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, text, attached) VALUES (8500228, 551076, 8500226, 2, 'LITERAL', 'PPR', 0);
INSERT INTO entry (id, layer_id, name, category_id, operation, redefines_id, description, difference_notes, notes, usage_mode, implemented) VALUES (560077, 550002, 'USB MEMDUMP', 1, 'ADD', NULL, 'Shows a memory dump on the screen. If the card window is included, the slot and bank selected with `CARD Sx` and `CARD Bx` are shown.', NULL, NULL, 'BOTH', 1);
INSERT INTO entry_source (entry_id, source_id, page, location) VALUES (560077, 530102, '51', NULL);
INSERT INTO entry_source (entry_id, source_id, page, location) VALUES (560077, 550101, NULL, 'Tab. $C29E');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, source_id, page, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence, location) VALUES (562087, 560077, 1, NULL, NULL, 'USB MEMDUMP (start, end)', 530102, '51', NULL, NULL, NULL, NULL, NULL, NULL, 'MANUAL', NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (564083, 562087, 'start', 'NONE', NULL, NULL, 'First address of the block (16-bit, decimal or hexadecimal, or a variable expression).', 'MANUAL');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (564084, 562087, 'end', 'NONE', NULL, NULL, 'Last address of the block (16-bit, decimal or hexadecimal, or a variable expression).', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (9500567, 562087, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500568, 562087, 9500567, 1, 'LITERAL', 0, NULL, 'USB');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500569, 562087, 9500567, 2, 'LITERAL', 0, NULL, 'MEMDUMP');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500570, 562087, 9500567, 3, 'LITERAL', 0, NULL, '(');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (9500571, 562087, 9500567, 4, 'PARAMETER', 0, NULL, 564083, 500801);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500572, 562087, 9500567, 5, 'LITERAL', 0, NULL, ',');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (9500573, 562087, 9500567, 6, 'PARAMETER', 0, NULL, 564084, 500801);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500574, 562087, 9500567, 7, 'LITERAL', 0, NULL, ')');
INSERT INTO firmware_command (id, firmware_id, position, name, syntax, description, evidence, source_id, page, entry_id, location) VALUES (551077, 530002, 81, 'Show a memory dump', 'USB MEMDUMP (start, end)', 'Shows a memory dump on the screen. If the card window is included, the slot and bank selected with `CARD Sx` and `CARD Bx` are shown.

Entry 77 of the command table (`$C29E` in bank 0 of the card ROM): routine at `$DCE2` in bank 6 (slot code `$D0`); type `$01` (no flag set).', 'MANUAL', 530102, '51', 560077, NULL);
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind) VALUES (8500229, 551077, NULL, 1, 'SEQUENCE');
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, text, attached) VALUES (8500230, 551077, 8500229, 1, 'LITERAL', 'USB', 0);
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, text, attached) VALUES (8500231, 551077, 8500229, 2, 'LITERAL', 'MEMDUMP', 0);
INSERT INTO entry (id, layer_id, name, category_id, operation, redefines_id, description, difference_notes, notes, usage_mode, implemented) VALUES (560078, 550002, 'USB PLOT', 1, 'ADD', NULL, 'Plots a pixel at x, y with the origin at the bottom left of the screen (not like CPOS). The colour is 1 (black) to 8 (white); only one colour is possible for each 6 pixels of a row and only colours 1 to 4 or 5 to 8 on one character cell, so a new colour can change pixels already drawn. With a fourth argument it draws a character as defined in the ROM set, with x, y at its top left corner.', NULL, NULL, 'BOTH', 1);
INSERT INTO entry_source (entry_id, source_id, page, location) VALUES (560078, 530102, '40', NULL);
INSERT INTO entry_source (entry_id, source_id, page, location) VALUES (560078, 550101, NULL, 'Tab. $C2A8');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, source_id, page, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence, location) VALUES (562088, 560078, 1, 'Plot a pixel', NULL, 'USB PLOT (x, y, color)', 530102, '40', NULL, NULL, NULL, NULL, NULL, NULL, 'MANUAL', NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (564085, 562088, 'x', 'NONE', NULL, NULL, 'Horizontal position.', 'MANUAL');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (564086, 562088, 'y', 'NONE', NULL, NULL, 'Vertical position, from the bottom.', 'MANUAL');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (564087, 562088, 'color', 'NONE', NULL, NULL, 'Colour number, 1 (black) to 8 (white), as in the screen colours of the COMX.', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (9500575, 562088, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500576, 562088, 9500575, 1, 'LITERAL', 0, NULL, 'USB');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500577, 562088, 9500575, 2, 'LITERAL', 0, NULL, 'PLOT');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500578, 562088, 9500575, 3, 'LITERAL', 0, NULL, '(');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (9500579, 562088, 9500575, 4, 'PARAMETER', 0, NULL, 564085, 500801);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500580, 562088, 9500575, 5, 'LITERAL', 0, NULL, ',');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (9500581, 562088, 9500575, 6, 'PARAMETER', 0, NULL, 564086, 500801);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500582, 562088, 9500575, 7, 'LITERAL', 0, NULL, ',');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (9500583, 562088, 9500575, 8, 'PARAMETER', 0, NULL, 564087, 500801);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500584, 562088, 9500575, 9, 'LITERAL', 0, NULL, ')');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, source_id, page, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence, location) VALUES (562089, 560078, 2, 'Plot a character', NULL, 'USB PLOT (x, y, color, character)', 530102, '40', NULL, NULL, NULL, NULL, NULL, NULL, 'MANUAL', NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (564088, 562089, 'x', 'NONE', NULL, NULL, 'Horizontal position.', 'MANUAL');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (564089, 562089, 'y', 'NONE', NULL, NULL, 'Vertical position, from the bottom.', 'MANUAL');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (564090, 562089, 'color', 'NONE', NULL, NULL, 'Colour number, 1 (black) to 8 (white), as in the screen colours of the COMX.', 'MANUAL');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (564091, 562089, 'character', 'NONE', NULL, NULL, 'Character number (A is 65, lower case 97 to 122).', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (9500585, 562089, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500586, 562089, 9500585, 1, 'LITERAL', 0, NULL, 'USB');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500587, 562089, 9500585, 2, 'LITERAL', 0, NULL, 'PLOT');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500588, 562089, 9500585, 3, 'LITERAL', 0, NULL, '(');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (9500589, 562089, 9500585, 4, 'PARAMETER', 0, NULL, 564088, 500801);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500590, 562089, 9500585, 5, 'LITERAL', 0, NULL, ',');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (9500591, 562089, 9500585, 6, 'PARAMETER', 0, NULL, 564089, 500801);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500592, 562089, 9500585, 7, 'LITERAL', 0, NULL, ',');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (9500593, 562089, 9500585, 8, 'PARAMETER', 0, NULL, 564090, 500801);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500594, 562089, 9500585, 9, 'LITERAL', 0, NULL, ',');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (9500595, 562089, 9500585, 10, 'PARAMETER', 0, NULL, 564091, 500801);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500596, 562089, 9500585, 11, 'LITERAL', 0, NULL, ')');
INSERT INTO firmware_command (id, firmware_id, position, name, syntax, description, evidence, source_id, page, entry_id, location) VALUES (551078, 530002, 82, 'Plot a pixel or a character', 'USB PLOT (x, y, color)', 'Plots a pixel at x, y with the origin at the bottom left of the screen (not like CPOS). The colour is 1 (black) to 8 (white); only one colour is possible for each 6 pixels of a row and only colours 1 to 4 or 5 to 8 on one character cell, so a new colour can change pixels already drawn. With a fourth argument it draws a character as defined in the ROM set, with x, y at its top left corner.

Other forms: `USB PLOT (x, y, color, character)`.

Entry 78 of the command table (`$C2A8` in bank 0 of the card ROM): routine at `$D5D2` in bank 7 (slot code `$F0`); type `$01` (no flag set).', 'MANUAL', 530102, '40', 560078, NULL);
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind) VALUES (8500232, 551078, NULL, 1, 'SEQUENCE');
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, text, attached) VALUES (8500233, 551078, 8500232, 1, 'LITERAL', 'USB', 0);
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, text, attached) VALUES (8500234, 551078, 8500232, 2, 'LITERAL', 'PLOT', 0);
INSERT INTO entry (id, layer_id, name, category_id, operation, redefines_id, description, difference_notes, notes, usage_mode, implemented) VALUES (560079, 550002, 'USB CIRCLE', 1, 'ADD', NULL, 'Draws a circle with its centre at x, y, with the origin at the bottom left of the screen.', NULL, NULL, 'BOTH', 1);
INSERT INTO entry_source (entry_id, source_id, page, location) VALUES (560079, 530102, '40', NULL);
INSERT INTO entry_source (entry_id, source_id, page, location) VALUES (560079, 550101, NULL, 'Tab. $C2B1');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, source_id, page, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence, location) VALUES (562090, 560079, 1, NULL, NULL, 'USB CIRCLE (x, y, color, radius)', 530102, '40', NULL, NULL, NULL, NULL, NULL, NULL, 'MANUAL', NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (564092, 562090, 'x', 'NONE', NULL, NULL, 'Horizontal position of the centre.', 'MANUAL');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (564093, 562090, 'y', 'NONE', NULL, NULL, 'Vertical position of the centre.', 'MANUAL');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (564094, 562090, 'color', 'NONE', NULL, NULL, 'Colour number, 1 (black) to 8 (white), as in the screen colours of the COMX.', 'MANUAL');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (564095, 562090, 'radius', 'NONE', NULL, NULL, 'Radius in pixels.', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (9500597, 562090, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500598, 562090, 9500597, 1, 'LITERAL', 0, NULL, 'USB');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500599, 562090, 9500597, 2, 'LITERAL', 0, NULL, 'CIRCLE');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500600, 562090, 9500597, 3, 'LITERAL', 0, NULL, '(');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (9500601, 562090, 9500597, 4, 'PARAMETER', 0, NULL, 564092, 500801);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500602, 562090, 9500597, 5, 'LITERAL', 0, NULL, ',');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (9500603, 562090, 9500597, 6, 'PARAMETER', 0, NULL, 564093, 500801);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500604, 562090, 9500597, 7, 'LITERAL', 0, NULL, ',');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (9500605, 562090, 9500597, 8, 'PARAMETER', 0, NULL, 564094, 500801);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500606, 562090, 9500597, 9, 'LITERAL', 0, NULL, ',');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (9500607, 562090, 9500597, 10, 'PARAMETER', 0, NULL, 564095, 500801);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500608, 562090, 9500597, 11, 'LITERAL', 0, NULL, ')');
INSERT INTO form_action (form_id, action_id, coverage, notes) SELECT 562090, id, 'FULL', NULL FROM action WHERE code = 'PLOT_CIRCLE';
INSERT INTO firmware_command (id, firmware_id, position, name, syntax, description, evidence, source_id, page, entry_id, location) VALUES (551079, 530002, 83, 'Draw a circle', 'USB CIRCLE (x, y, color, radius)', 'Draws a circle with its centre at x, y, with the origin at the bottom left of the screen.

Entry 79 of the command table (`$C2B1` in bank 0 of the card ROM): routine at `$D8CE` in bank 7 (slot code `$F0`); type `$01` (no flag set).', 'MANUAL', 530102, '40', 560079, NULL);
INSERT INTO firmware_command_action (firmware_command_id, action_id, coverage, notes) SELECT 551079, id, 'FULL', NULL FROM action WHERE code = 'PLOT_CIRCLE';
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind) VALUES (8500235, 551079, NULL, 1, 'SEQUENCE');
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, text, attached) VALUES (8500236, 551079, 8500235, 1, 'LITERAL', 'USB', 0);
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, text, attached) VALUES (8500237, 551079, 8500235, 2, 'LITERAL', 'CIRCLE', 0);
INSERT INTO entry (id, layer_id, name, category_id, operation, redefines_id, description, difference_notes, notes, usage_mode, implemented) VALUES (560080, 550002, 'USB ELLIPSE', 1, 'ADD', NULL, 'Draws an ellipse with its centre at x, y, horizontal radius a and vertical radius b, with the origin at the bottom left of the screen.', NULL, NULL, 'BOTH', 1);
INSERT INTO entry_source (entry_id, source_id, page, location) VALUES (560080, 530102, '40', NULL);
INSERT INTO entry_source (entry_id, source_id, page, location) VALUES (560080, 550101, NULL, 'Tab. $C2BC');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, source_id, page, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence, location) VALUES (562091, 560080, 1, NULL, NULL, 'USB ELLIPSE (x, y, color, a, b)', 530102, '40', NULL, NULL, NULL, NULL, NULL, NULL, 'MANUAL', NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (564096, 562091, 'x', 'NONE', NULL, NULL, 'Horizontal position of the centre.', 'MANUAL');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (564097, 562091, 'y', 'NONE', NULL, NULL, 'Vertical position of the centre.', 'MANUAL');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (564098, 562091, 'color', 'NONE', NULL, NULL, 'Colour number, 1 (black) to 8 (white), as in the screen colours of the COMX.', 'MANUAL');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (564099, 562091, 'a', 'NONE', NULL, NULL, 'Horizontal radius.', 'MANUAL');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (564100, 562091, 'b', 'NONE', NULL, NULL, 'Vertical radius.', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (9500609, 562091, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500610, 562091, 9500609, 1, 'LITERAL', 0, NULL, 'USB');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500611, 562091, 9500609, 2, 'LITERAL', 0, NULL, 'ELLIPSE');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500612, 562091, 9500609, 3, 'LITERAL', 0, NULL, '(');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (9500613, 562091, 9500609, 4, 'PARAMETER', 0, NULL, 564096, 500801);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500614, 562091, 9500609, 5, 'LITERAL', 0, NULL, ',');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (9500615, 562091, 9500609, 6, 'PARAMETER', 0, NULL, 564097, 500801);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500616, 562091, 9500609, 7, 'LITERAL', 0, NULL, ',');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (9500617, 562091, 9500609, 8, 'PARAMETER', 0, NULL, 564098, 500801);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500618, 562091, 9500609, 9, 'LITERAL', 0, NULL, ',');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (9500619, 562091, 9500609, 10, 'PARAMETER', 0, NULL, 564099, 500801);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500620, 562091, 9500609, 11, 'LITERAL', 0, NULL, ',');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (9500621, 562091, 9500609, 12, 'PARAMETER', 0, NULL, 564100, 500801);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500622, 562091, 9500609, 13, 'LITERAL', 0, NULL, ')');
INSERT INTO form_action (form_id, action_id, coverage, notes) SELECT 562091, id, 'FULL', NULL FROM action WHERE code = 'PLOT_ELLIPSE';
INSERT INTO firmware_command (id, firmware_id, position, name, syntax, description, evidence, source_id, page, entry_id, location) VALUES (551080, 530002, 84, 'Draw an ellipse', 'USB ELLIPSE (x, y, color, a, b)', 'Draws an ellipse with its centre at x, y, horizontal radius a and vertical radius b, with the origin at the bottom left of the screen.

Entry 80 of the command table (`$C2BC` in bank 0 of the card ROM): routine at `$D99B` in bank 7 (slot code `$F0`); type `$01` (no flag set).', 'MANUAL', 530102, '40', 560080, NULL);
INSERT INTO firmware_command_action (firmware_command_id, action_id, coverage, notes) SELECT 551080, id, 'FULL', NULL FROM action WHERE code = 'PLOT_ELLIPSE';
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind) VALUES (8500238, 551080, NULL, 1, 'SEQUENCE');
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, text, attached) VALUES (8500239, 551080, 8500238, 1, 'LITERAL', 'USB', 0);
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, text, attached) VALUES (8500240, 551080, 8500238, 2, 'LITERAL', 'ELLIPSE', 0);
INSERT INTO entry (id, layer_id, name, category_id, operation, redefines_id, description, difference_notes, notes, usage_mode, implemented) VALUES (560081, 550002, 'USB GRAPH', 1, 'ADD', NULL, 'Without an argument it goes back to the normal text screen (clears it and shapes the character set again); this also happens when a program ends. With a number from 0 to 7 it sets the graphic screen: bit 0 makes characters 6 by 16 pixels, bit 1 double width and height pixels, bit 2 the NTSC resolution. The graphics are simulated with 127 characters, so only part of the area can be addressed and `USB PLOT`, `LINE`, `CIRCLE` and `ELLIPSE` stop drawing when the characters run out; screen 7 is the one where they never run out.', NULL, NULL, 'BOTH', 1);
INSERT INTO entry_source (entry_id, source_id, page, location) VALUES (560081, 530102, '38', NULL);
INSERT INTO entry_source (entry_id, source_id, page, location) VALUES (560081, 550101, NULL, 'Tab. $C2C8');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, source_id, page, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence, location) VALUES (562092, 560081, 1, 'Back to the text screen', NULL, 'USB GRAPH', 530102, '38', NULL, NULL, NULL, NULL, NULL, NULL, 'MANUAL', NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (9500623, 562092, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500624, 562092, 9500623, 1, 'LITERAL', 0, NULL, 'USB');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500625, 562092, 9500623, 2, 'LITERAL', 0, NULL, 'GRAPH');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, source_id, page, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence, location) VALUES (562093, 560081, 2, 'Choose a graphic screen', NULL, 'USB GRAPH (screen)', 530102, '38', NULL, NULL, NULL, NULL, NULL, NULL, 'MANUAL', NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (564101, 562093, 'screen', 'NONE', NULL, NULL, '0 to 7: the graphic screen; 0, 2, 4 and 6 also allow PRINT and CPOS.', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (9500626, 562093, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500627, 562093, 9500626, 1, 'LITERAL', 0, NULL, 'USB');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500628, 562093, 9500626, 2, 'LITERAL', 0, NULL, 'GRAPH');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500629, 562093, 9500626, 3, 'LITERAL', 0, NULL, '(');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (9500630, 562093, 9500626, 4, 'PARAMETER', 0, NULL, 564101, 500801);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500631, 562093, 9500626, 5, 'LITERAL', 0, NULL, ')');
INSERT INTO firmware_command (id, firmware_id, position, name, syntax, description, evidence, source_id, page, entry_id, location) VALUES (551081, 530002, 85, 'Choose a graphic screen', 'USB GRAPH', 'Without an argument it goes back to the normal text screen (clears it and shapes the character set again); this also happens when a program ends. With a number from 0 to 7 it sets the graphic screen: bit 0 makes characters 6 by 16 pixels, bit 1 double width and height pixels, bit 2 the NTSC resolution. The graphics are simulated with 127 characters, so only part of the area can be addressed and `USB PLOT`, `LINE`, `CIRCLE` and `ELLIPSE` stop drawing when the characters run out; screen 7 is the one where they never run out.

Other forms: `USB GRAPH (screen)`.

Entry 81 of the command table (`$C2C8` in bank 0 of the card ROM): routine at `$D79E` in bank 6 (slot code `$D0`); type `$01` (no flag set).', 'MANUAL', 530102, '38', 560081, NULL);
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind) VALUES (8500241, 551081, NULL, 1, 'SEQUENCE');
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, text, attached) VALUES (8500242, 551081, 8500241, 1, 'LITERAL', 'USB', 0);
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, text, attached) VALUES (8500243, 551081, 8500241, 2, 'LITERAL', 'GRAPH', 0);
INSERT INTO entry (id, layer_id, name, category_id, operation, redefines_id, description, difference_notes, notes, usage_mode, implemented) VALUES (560082, 550002, 'DOS DISKCOPY', 1, 'ADD', NULL, 'Makes an exact copy of a disk, formatting the destination first. It destroys RAM banks 13 and 14, which hold the BASIC memory in use during the copy; that memory is restored only if the command ends well.', NULL, NULL, 'BOTH', 1);
INSERT INTO entry_source (entry_id, source_id, page, location) VALUES (560082, 530102, '49', NULL);
INSERT INTO entry_source (entry_id, source_id, page, location) VALUES (560082, 550101, NULL, 'Tab. $C2D2');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, source_id, page, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence, location) VALUES (562094, 560082, 1, NULL, NULL, 'DOS DISKCOPY', 530102, '49', NULL, NULL, NULL, NULL, NULL, NULL, 'MANUAL', NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (9500632, 562094, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id, token_id) VALUES (9500633, 562094, 9500632, 1, 'KEYWORD', 0, NULL, 500445, 500445);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500634, 562094, 9500632, 2, 'LITERAL', 0, NULL, 'DISKCOPY');
INSERT INTO firmware_command (id, firmware_id, position, name, syntax, description, evidence, source_id, page, entry_id, location) VALUES (551082, 530002, 86, 'Copy a whole disk', 'DOS DISKCOPY', 'Makes an exact copy of a disk, formatting the destination first. It destroys RAM banks 13 and 14, which hold the BASIC memory in use during the copy; that memory is restored only if the command ends well.

Entry 82 of the command table (`$C2D2` in bank 0 of the card ROM): routine at `$D031` in bank 3 (slot code `$70`); type `$18` (a value is always returned (b0 = 0); DOS command (b3); it switches the printer off (b4)).', 'MANUAL', 530102, '49', 560082, NULL);
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind) VALUES (8500244, 551082, NULL, 1, 'SEQUENCE');
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, text, attached) VALUES (8500245, 551082, 8500244, 1, 'LITERAL', 'DOS', 0);
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, text, attached) VALUES (8500246, 551082, 8500244, 2, 'LITERAL', 'DISKCOPY', 0);
INSERT INTO entry (id, layer_id, name, category_id, operation, redefines_id, description, difference_notes, notes, usage_mode, implemented) VALUES (560083, 550002, 'USB RSAVE', 1, 'ADD', NULL, 'Saves the program in the first 8 KB of the user area to RAM bank 8 to 14. See `USB RLOAD` for how the two are used to build programs larger than 32 KB.', NULL, NULL, 'BOTH', 1);
INSERT INTO entry_source (entry_id, source_id, page, location) VALUES (560083, 530102, '13', NULL);
INSERT INTO entry_source (entry_id, source_id, page, location) VALUES (560083, 550101, NULL, 'Tab. $C2DF');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, source_id, page, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence, location) VALUES (562095, 560083, 1, NULL, NULL, 'USB RSAVE (bank)', 530102, '13', NULL, NULL, NULL, NULL, NULL, NULL, 'MANUAL', NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (564102, 562095, 'bank', 'NONE', NULL, NULL, 'Bank number, 8 to 14.', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (9500635, 562095, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500636, 562095, 9500635, 1, 'LITERAL', 0, NULL, 'USB');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500637, 562095, 9500635, 2, 'LITERAL', 0, NULL, 'RSAVE');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500638, 562095, 9500635, 3, 'LITERAL', 0, NULL, '(');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (9500639, 562095, 9500635, 4, 'PARAMETER', 0, NULL, 564102, 500801);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500640, 562095, 9500635, 5, 'LITERAL', 0, NULL, ')');
INSERT INTO firmware_command (id, firmware_id, position, name, syntax, description, evidence, source_id, page, entry_id, location) VALUES (551083, 530002, 87, 'Save a program to a RAM bank', 'USB RSAVE (bank)', 'Saves the program in the first 8 KB of the user area to RAM bank 8 to 14. See `USB RLOAD` for how the two are used to build programs larger than 32 KB.

Entry 83 of the command table (`$C2DF` in bank 0 of the card ROM): routine at `$D7D6` in the same bank; type `$11` (it switches the printer off (b4)).', 'MANUAL', 530102, '13', 560083, NULL);
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind) VALUES (8500247, 551083, NULL, 1, 'SEQUENCE');
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, text, attached) VALUES (8500248, 551083, 8500247, 1, 'LITERAL', 'USB', 0);
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, text, attached) VALUES (8500249, 551083, 8500247, 2, 'LITERAL', 'RSAVE', 0);
INSERT INTO entry (id, layer_id, name, category_id, operation, redefines_id, description, difference_notes, notes, usage_mode, implemented) VALUES (560084, 550002, 'USB RLOAD', 1, 'ADD', NULL, 'Loads the program stored in RAM bank 8 to 14 into the main memory, in the first 8 KB of the user area. Together with `USB RSAVE` and `USB OLD` it lets a program swap pieces in and out of that area, so that a program can be much larger than the 32 KB of the machine. The program loaded must be continued: the main program can only go on after a `USB OLD`. Strings and arrays set in the swapped program before the main program has run are lost when it starts.', NULL, NULL, 'BOTH', 1);
INSERT INTO entry_source (entry_id, source_id, page, location) VALUES (560084, 530102, '12', NULL);
INSERT INTO entry_source (entry_id, source_id, page, location) VALUES (560084, 550101, NULL, 'Tab. $C2E8');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, source_id, page, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence, location) VALUES (562096, 560084, 1, NULL, NULL, 'USB RLOAD (bank)', 530102, '12', NULL, NULL, NULL, NULL, NULL, NULL, 'MANUAL', NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (564103, 562096, 'bank', 'NONE', NULL, NULL, 'Bank number, 8 to 14.', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (9500641, 562096, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500642, 562096, 9500641, 1, 'LITERAL', 0, NULL, 'USB');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500643, 562096, 9500641, 2, 'LITERAL', 0, NULL, 'RLOAD');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500644, 562096, 9500641, 3, 'LITERAL', 0, NULL, '(');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (9500645, 562096, 9500641, 4, 'PARAMETER', 0, NULL, 564103, 500801);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500646, 562096, 9500641, 5, 'LITERAL', 0, NULL, ')');
INSERT INTO firmware_command (id, firmware_id, position, name, syntax, description, evidence, source_id, page, entry_id, location) VALUES (551084, 530002, 88, 'Load a program from a RAM bank', 'USB RLOAD (bank)', 'Loads the program stored in RAM bank 8 to 14 into the main memory, in the first 8 KB of the user area. Together with `USB RSAVE` and `USB OLD` it lets a program swap pieces in and out of that area, so that a program can be much larger than the 32 KB of the machine. The program loaded must be continued: the main program can only go on after a `USB OLD`. Strings and arrays set in the swapped program before the main program has run are lost when it starts.

Entry 84 of the command table (`$C2E8` in bank 0 of the card ROM): routine at `$D818` in the same bank; type `$11` (it switches the printer off (b4)).', 'MANUAL', 530102, '12', 560084, NULL);
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind) VALUES (8500250, 551084, NULL, 1, 'SEQUENCE');
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, text, attached) VALUES (8500251, 551084, 8500250, 1, 'LITERAL', 'USB', 0);
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, text, attached) VALUES (8500252, 551084, 8500250, 2, 'LITERAL', 'RLOAD', 0);
INSERT INTO entry (id, layer_id, name, category_id, operation, redefines_id, description, difference_notes, notes, usage_mode, implemented) VALUES (560085, 550002, 'USB MOVE', 1, 'ADD', NULL, 'Copies the memory from start to end to the destination; source and destination may overlap. A warning is given when the destination is ROM or an unsafe RAM area (the system area at the start of RAM, the top page and the stack), unless the force parameter is not zero; a copy into the card window always warns unless force is 1. A source in the card window comes from the slot and bank selected with `CARD Sx` and `CARD Bx`; the destination slot and bank can be given.', NULL, NULL, 'BOTH', 1);
INSERT INTO entry_source (entry_id, source_id, page, location) VALUES (560085, 530102, '13', NULL);
INSERT INTO entry_source (entry_id, source_id, page, location) VALUES (560085, 550101, NULL, 'Tab. $C2F1');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, source_id, page, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence, location) VALUES (562097, 560085, 1, NULL, NULL, 'USB MOVE (start, end, destination [,force [,slot, bank]])', 530102, '13', NULL, NULL, NULL, NULL, NULL, NULL, 'MANUAL', NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (564104, 562097, 'start', 'NONE', NULL, NULL, 'First address of the block (16-bit, decimal or hexadecimal, or a variable expression).', 'MANUAL');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (564105, 562097, 'end', 'NONE', NULL, NULL, 'Last address of the block (16-bit, decimal or hexadecimal, or a variable expression).', 'MANUAL');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (564106, 562097, 'destination', 'NONE', NULL, NULL, 'First address of the copy.', 'MANUAL');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (564107, 562097, 'force', 'NONE', NULL, NULL, 'Not zero: do the move without any warning.', 'MANUAL');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (564108, 562097, 'slot', 'NONE', NULL, NULL, 'Destination slot of a copy into the card window.', 'MANUAL');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (564109, 562097, 'bank', 'NONE', NULL, NULL, 'Destination bank of a copy into the card window.', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (9500647, 562097, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500648, 562097, 9500647, 1, 'LITERAL', 0, NULL, 'USB');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500649, 562097, 9500647, 2, 'LITERAL', 0, NULL, 'MOVE');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500650, 562097, 9500647, 3, 'LITERAL', 0, NULL, '(');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (9500651, 562097, 9500647, 4, 'PARAMETER', 0, NULL, 564104, 500801);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500652, 562097, 9500647, 5, 'LITERAL', 0, NULL, ',');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (9500653, 562097, 9500647, 6, 'PARAMETER', 0, NULL, 564105, 500801);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500654, 562097, 9500647, 7, 'LITERAL', 0, NULL, ',');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (9500655, 562097, 9500647, 8, 'PARAMETER', 0, NULL, 564106, 500801);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (9500656, 562097, 9500647, 9, 'OPTIONAL', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (9500657, 562097, 9500656, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500658, 562097, 9500657, 1, 'LITERAL', 0, NULL, ',');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (9500659, 562097, 9500657, 2, 'PARAMETER', 0, NULL, 564107, 500801);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (9500660, 562097, 9500657, 3, 'OPTIONAL', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (9500661, 562097, 9500660, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500662, 562097, 9500661, 1, 'LITERAL', 0, NULL, ',');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (9500663, 562097, 9500661, 2, 'PARAMETER', 0, NULL, 564108, 500801);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500664, 562097, 9500661, 3, 'LITERAL', 0, NULL, ',');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (9500665, 562097, 9500661, 4, 'PARAMETER', 0, NULL, 564109, 500801);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500666, 562097, 9500647, 10, 'LITERAL', 0, NULL, ')');
INSERT INTO form_action (form_id, action_id, coverage, notes) SELECT 562097, id, 'FULL', NULL FROM action WHERE code = 'MEM_MOVE';
INSERT INTO firmware_command (id, firmware_id, position, name, syntax, description, evidence, source_id, page, entry_id, location) VALUES (551085, 530002, 89, 'Move or copy a block of memory', 'USB MOVE (start, end, destination [,force [,slot, bank]])', 'Copies the memory from start to end to the destination; source and destination may overlap. A warning is given when the destination is ROM or an unsafe RAM area (the system area at the start of RAM, the top page and the stack), unless the force parameter is not zero; a copy into the card window always warns unless force is 1. A source in the card window comes from the slot and bank selected with `CARD Sx` and `CARD Bx`; the destination slot and bank can be given.

Entry 85 of the command table (`$C2F1` in bank 0 of the card ROM): routine at `$D888` in the same bank; type `$11` (it switches the printer off (b4)).', 'MANUAL', 530102, '13', 560085, NULL);
INSERT INTO firmware_command_action (firmware_command_id, action_id, coverage, notes) SELECT 551085, id, 'FULL', NULL FROM action WHERE code = 'MEM_MOVE';
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind) VALUES (8500253, 551085, NULL, 1, 'SEQUENCE');
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, text, attached) VALUES (8500254, 551085, 8500253, 1, 'LITERAL', 'USB', 0);
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, text, attached) VALUES (8500255, 551085, 8500253, 2, 'LITERAL', 'MOVE', 0);
INSERT INTO entry (id, layer_id, name, category_id, operation, redefines_id, description, difference_notes, notes, usage_mode, implemented) VALUES (560086, 550002, 'USB SPACE', 1, 'ADD', NULL, 'Starts Space Invaders. [[CNTL]] + [[B]] goes back to BASIC and `S` switches the sound on and off; the high score and the sound setting are kept in the NVRAM under software number 4. The BASIC RAM it uses is saved to RAM bank 15 and restored on exit.', NULL, NULL, 'BOTH', 1);
INSERT INTO entry_source (entry_id, source_id, page, location) VALUES (560086, 530102, '36', NULL);
INSERT INTO entry_source (entry_id, source_id, page, location) VALUES (560086, 550101, NULL, 'Tab. $C2F9');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, source_id, page, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence, location) VALUES (562098, 560086, 1, NULL, NULL, 'USB SPACE', 530102, '36', NULL, NULL, NULL, NULL, NULL, NULL, 'MANUAL', NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (9500667, 562098, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500668, 562098, 9500667, 1, 'LITERAL', 0, NULL, 'USB');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500669, 562098, 9500667, 2, 'LITERAL', 0, NULL, 'SPACE');
INSERT INTO firmware_command (id, firmware_id, position, name, syntax, description, evidence, source_id, page, entry_id, location) VALUES (551086, 530002, 90, 'Play Space Invaders', 'USB SPACE', 'Starts Space Invaders. [[CNTL]] + [[B]] goes back to BASIC and `S` switches the sound on and off; the high score and the sound setting are kept in the NVRAM under software number 4. The BASIC RAM it uses is saved to RAM bank 15 and restored on exit.

Entry 86 of the command table (`$C2F9` in bank 0 of the card ROM): routine at `$D75C` in bank 6 (slot code `$D0`); type `$11` (it switches the printer off (b4)).', 'MANUAL', 530102, '36', 560086, NULL);
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind) VALUES (8500256, 551086, NULL, 1, 'SEQUENCE');
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, text, attached) VALUES (8500257, 551086, 8500256, 1, 'LITERAL', 'USB', 0);
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, text, attached) VALUES (8500258, 551086, 8500256, 2, 'LITERAL', 'SPACE', 0);
INSERT INTO entry (id, layer_id, name, category_id, operation, redefines_id, description, difference_notes, notes, usage_mode, implemented) VALUES (560087, 550002, 'USB WORM', 1, 'ADD', NULL, 'Starts Eat a Worm, a version without the bonus and level features but with a counter of the worms to eat before a wall forms, and a speed that grows the longer you play. [[CNTL]] + [[B]] goes back to BASIC and `S` switches the sound on and off; the high score and sound setting are kept in the NVRAM under software number 5. The BASIC RAM it uses is saved to RAM bank 15 and restored on exit.', NULL, NULL, 'BOTH', 1);
INSERT INTO entry_source (entry_id, source_id, page, location) VALUES (560087, 530102, '36', NULL);
INSERT INTO entry_source (entry_id, source_id, page, location) VALUES (560087, 550101, NULL, 'Tab. $C303');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, source_id, page, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence, location) VALUES (562099, 560087, 1, NULL, NULL, 'USB WORM', 530102, '36', NULL, NULL, NULL, NULL, NULL, NULL, 'MANUAL', NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (9500670, 562099, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500671, 562099, 9500670, 1, 'LITERAL', 0, NULL, 'USB');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500672, 562099, 9500670, 2, 'LITERAL', 0, NULL, 'WORM');
INSERT INTO firmware_command (id, firmware_id, position, name, syntax, description, evidence, source_id, page, entry_id, location) VALUES (551087, 530002, 91, 'Play Eat a Worm', 'USB WORM', 'Starts Eat a Worm, a version without the bonus and level features but with a counter of the worms to eat before a wall forms, and a speed that grows the longer you play. [[CNTL]] + [[B]] goes back to BASIC and `S` switches the sound on and off; the high score and sound setting are kept in the NVRAM under software number 5. The BASIC RAM it uses is saved to RAM bank 15 and restored on exit.

Entry 87 of the command table (`$C303` in bank 0 of the card ROM): routine at `$D6F4` in bank 6 (slot code `$D0`); type `$11` (it switches the printer off (b4)).', 'MANUAL', 530102, '36', 560087, NULL);
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind) VALUES (8500259, 551087, NULL, 1, 'SEQUENCE');
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, text, attached) VALUES (8500260, 551087, 8500259, 1, 'LITERAL', 'USB', 0);
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, text, attached) VALUES (8500261, 551087, 8500259, 2, 'LITERAL', 'WORM', 0);
INSERT INTO entry (id, layer_id, name, category_id, operation, redefines_id, description, difference_notes, notes, usage_mode, implemented) VALUES (560088, 550002, 'USB IMGTODISK', 1, 'ADD', NULL, 'Copies an image file (`.img`, the extension is not typed) of the PC to a floppy disk, showing the side and track being written. The disk must have been formatted with `DOS INIT` with the same parameters as the image (`USB IMGTEST` tells which). A long press of ESC stops the command, but the disk is then unusable.', NULL, NULL, 'BOTH', 1);
INSERT INTO entry_source (entry_id, source_id, page, location) VALUES (560088, 530102, '37', NULL);
INSERT INTO entry_source (entry_id, source_id, page, location) VALUES (560088, 550101, NULL, 'Tab. $C30B');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, source_id, page, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence, location) VALUES (562100, 560088, 1, NULL, NULL, 'USB IMGTODISK,filename [/drive]', 530102, '37', NULL, NULL, NULL, NULL, NULL, NULL, 'MANUAL', NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (564110, 562100, 'filename', 'NONE', NULL, NULL, 'Name of the file on the PC, between quotation marks and without extension: the PC program adds `.comx`, `.bin`, `.ram`, `.img` or `.txt`.', 'MANUAL');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (564111, 562100, 'drive', 'NONE', NULL, NULL, 'Drive number, 1 or 2.', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (9500673, 562100, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500674, 562100, 9500673, 1, 'LITERAL', 0, NULL, 'USB');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500675, 562100, 9500673, 2, 'LITERAL', 0, NULL, 'IMGTODISK');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500676, 562100, 9500673, 3, 'LITERAL', 0, NULL, ',');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (9500677, 562100, 9500673, 4, 'PARAMETER', 0, NULL, 564110, 500802);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (9500678, 562100, 9500673, 5, 'OPTIONAL', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (9500679, 562100, 9500678, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500680, 562100, 9500679, 1, 'LITERAL', 0, NULL, '/');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (9500681, 562100, 9500679, 2, 'PARAMETER', 0, NULL, 564111, 500801);
INSERT INTO firmware_command (id, firmware_id, position, name, syntax, description, evidence, source_id, page, entry_id, location) VALUES (551088, 530002, 92, 'Copy a disk image to a floppy disk', 'USB IMGTODISK,filename [/drive]', 'Copies an image file (`.img`, the extension is not typed) of the PC to a floppy disk, showing the side and track being written. The disk must have been formatted with `DOS INIT` with the same parameters as the image (`USB IMGTEST` tells which). A long press of ESC stops the command, but the disk is then unusable.

Entry 88 of the command table (`$C30B` in bank 0 of the card ROM): routine at `$D8F0` in the same bank; type `$11` (it switches the printer off (b4)).', 'MANUAL', 530102, '37', 560088, NULL);
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind) VALUES (8500262, 551088, NULL, 1, 'SEQUENCE');
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, text, attached) VALUES (8500263, 551088, 8500262, 1, 'LITERAL', 'USB', 0);
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, text, attached) VALUES (8500264, 551088, 8500262, 2, 'LITERAL', 'IMGTODISK', 0);
INSERT INTO entry (id, layer_id, name, category_id, operation, redefines_id, description, difference_notes, notes, usage_mode, implemented) VALUES (560089, 550002, 'USB DISKTOIMG', 1, 'ADD', NULL, 'Copies the floppy disk to an image file (`.img`, the extension is not typed) of the PC, showing the side and track being read. A long press of ESC stops the command, but the image is then unusable.', NULL, NULL, 'BOTH', 1);
INSERT INTO entry_source (entry_id, source_id, page, location) VALUES (560089, 530102, '37', NULL);
INSERT INTO entry_source (entry_id, source_id, page, location) VALUES (560089, 550101, NULL, 'Tab. $C317');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, source_id, page, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence, location) VALUES (562101, 560089, 1, NULL, NULL, 'USB DISKTOIMG,filename [/drive]', 530102, '37', NULL, NULL, NULL, NULL, NULL, NULL, 'MANUAL', NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (564112, 562101, 'filename', 'NONE', NULL, NULL, 'Name of the file on the PC, between quotation marks and without extension: the PC program adds `.comx`, `.bin`, `.ram`, `.img` or `.txt`.', 'MANUAL');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (564113, 562101, 'drive', 'NONE', NULL, NULL, 'Drive number, 1 or 2.', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (9500682, 562101, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500683, 562101, 9500682, 1, 'LITERAL', 0, NULL, 'USB');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500684, 562101, 9500682, 2, 'LITERAL', 0, NULL, 'DISKTOIMG');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500685, 562101, 9500682, 3, 'LITERAL', 0, NULL, ',');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (9500686, 562101, 9500682, 4, 'PARAMETER', 0, NULL, 564112, 500802);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (9500687, 562101, 9500682, 5, 'OPTIONAL', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (9500688, 562101, 9500687, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500689, 562101, 9500688, 1, 'LITERAL', 0, NULL, '/');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (9500690, 562101, 9500688, 2, 'PARAMETER', 0, NULL, 564113, 500801);
INSERT INTO firmware_command (id, firmware_id, position, name, syntax, description, evidence, source_id, page, entry_id, location) VALUES (551089, 530002, 93, 'Copy a floppy disk to an image file', 'USB DISKTOIMG,filename [/drive]', 'Copies the floppy disk to an image file (`.img`, the extension is not typed) of the PC, showing the side and track being read. A long press of ESC stops the command, but the image is then unusable.

Entry 89 of the command table (`$C317` in bank 0 of the card ROM): routine at `$D98F` in the same bank; type `$11` (it switches the printer off (b4)).', 'MANUAL', 530102, '37', 560089, NULL);
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind) VALUES (8500265, 551089, NULL, 1, 'SEQUENCE');
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, text, attached) VALUES (8500266, 551089, 8500265, 1, 'LITERAL', 'USB', 0);
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, text, attached) VALUES (8500267, 551089, 8500265, 2, 'LITERAL', 'DISKTOIMG', 0);
INSERT INTO entry (id, layer_id, name, category_id, operation, redefines_id, description, difference_notes, notes, usage_mode, implemented) VALUES (560090, 550002, 'USB TV', 1, 'ADD', NULL, 'Switches the TV picture off (0) or on (1). Printing a screen with the picture off and then switching it on shows it very fast; the keyboard is disabled while the picture is off.', NULL, NULL, 'BOTH', 1);
INSERT INTO entry_source (entry_id, source_id, page, location) VALUES (560090, 530102, '41', NULL);
INSERT INTO entry_source (entry_id, source_id, page, location) VALUES (560090, 550101, NULL, 'Tab. $C323');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, source_id, page, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence, location) VALUES (562102, 560090, 1, NULL, NULL, 'USB TV (state)', 530102, '41', NULL, NULL, NULL, NULL, NULL, NULL, 'MANUAL', NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (564114, 562102, 'state', 'NONE', NULL, NULL, '0 or 1: off or on.', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (9500691, 562102, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500692, 562102, 9500691, 1, 'LITERAL', 0, NULL, 'USB');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500693, 562102, 9500691, 2, 'LITERAL', 0, NULL, 'TV');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500694, 562102, 9500691, 3, 'LITERAL', 0, NULL, '(');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (9500695, 562102, 9500691, 4, 'PARAMETER', 0, NULL, 564114, 500801);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500696, 562102, 9500691, 5, 'LITERAL', 0, NULL, ')');
INSERT INTO firmware_command (id, firmware_id, position, name, syntax, description, evidence, source_id, page, entry_id, location) VALUES (551090, 530002, 94, 'Switch the picture on or off', 'USB TV (state)', 'Switches the TV picture off (0) or on (1). Printing a screen with the picture off and then switching it on shows it very fast; the keyboard is disabled while the picture is off.

Entry 90 of the command table (`$C323` in bank 0 of the card ROM): routine at `$D53C` in bank 6 (slot code `$D0`); type `$11` (it switches the printer off (b4)).', 'MANUAL', 530102, '41', 560090, NULL);
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind) VALUES (8500268, 551090, NULL, 1, 'SEQUENCE');
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, text, attached) VALUES (8500269, 551090, 8500268, 1, 'LITERAL', 'USB', 0);
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, text, attached) VALUES (8500270, 551090, 8500268, 2, 'LITERAL', 'TV', 0);
INSERT INTO entry (id, layer_id, name, category_id, operation, redefines_id, description, difference_notes, notes, usage_mode, implemented) VALUES (560091, 550002, 'USB IMGTEST', 1, 'ADD', NULL, 'Checks the format of a disk image file of the PC and tells whether the floppy disk must be formatted single or double sided and single or double density.', NULL, NULL, 'BOTH', 1);
INSERT INTO entry_source (entry_id, source_id, page, location) VALUES (560091, 530102, '37', NULL);
INSERT INTO entry_source (entry_id, source_id, page, location) VALUES (560091, 550101, NULL, 'Tab. $C32A');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, source_id, page, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence, location) VALUES (562103, 560091, 1, NULL, NULL, 'USB IMGTEST,filename', 530102, '37', NULL, NULL, NULL, NULL, NULL, NULL, 'MANUAL', NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (564115, 562103, 'filename', 'NONE', NULL, NULL, 'Name of the file on the PC, between quotation marks and without extension: the PC program adds `.comx`, `.bin`, `.ram`, `.img` or `.txt`.', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (9500697, 562103, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500698, 562103, 9500697, 1, 'LITERAL', 0, NULL, 'USB');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500699, 562103, 9500697, 2, 'LITERAL', 0, NULL, 'IMGTEST');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500700, 562103, 9500697, 3, 'LITERAL', 0, NULL, ',');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (9500701, 562103, 9500697, 4, 'PARAMETER', 0, NULL, 564115, 500802);
INSERT INTO firmware_command (id, firmware_id, position, name, syntax, description, evidence, source_id, page, entry_id, location) VALUES (551091, 530002, 95, 'Check a disk image on the PC', 'USB IMGTEST,filename', 'Checks the format of a disk image file of the PC and tells whether the floppy disk must be formatted single or double sided and single or double density.

Entry 91 of the command table (`$C32A` in bank 0 of the card ROM): routine at `$D9F9` in the same bank; type `$11` (it switches the printer off (b4)).', 'MANUAL', 530102, '37', 560091, NULL);
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind) VALUES (8500271, 551091, NULL, 1, 'SEQUENCE');
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, text, attached) VALUES (8500272, 551091, 8500271, 1, 'LITERAL', 'USB', 0);
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, text, attached) VALUES (8500273, 551091, 8500271, 2, 'LITERAL', 'IMGTEST', 0);
INSERT INTO entry (id, layer_id, name, category_id, operation, redefines_id, description, difference_notes, notes, usage_mode, implemented) VALUES (560092, 550002, 'USB Q', 1, 'ADD', NULL, 'Sets the Q output line of the processor to the value, or reads it and gives the value.', NULL, NULL, 'BOTH', 1);
INSERT INTO entry_source (entry_id, source_id, page, location) VALUES (560092, 530102, '25', NULL);
INSERT INTO entry_source (entry_id, source_id, page, location) VALUES (560092, 550101, NULL, 'Tab. $C335');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, source_id, page, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence, location) VALUES (562104, 560092, 1, 'Set the Q line', NULL, 'USB Q (value)', 530102, '25', NULL, NULL, NULL, NULL, NULL, NULL, 'MANUAL', NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (564116, 562104, 'value', 'NONE', NULL, NULL, 'The new state of Q.', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (9500702, 562104, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500703, 562104, 9500702, 1, 'LITERAL', 0, NULL, 'USB');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500704, 562104, 9500702, 2, 'LITERAL', 0, NULL, 'Q');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500705, 562104, 9500702, 3, 'LITERAL', 0, NULL, '(');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (9500706, 562104, 9500702, 4, 'PARAMETER', 0, NULL, 564116, 500801);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500707, 562104, 9500702, 5, 'LITERAL', 0, NULL, ')');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, source_id, page, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence, location) VALUES (562105, 560092, 2, 'Read the Q line', 'Returns an integer.', 'INT = USB Q', 530102, '25', NULL, NULL, NULL, NULL, NULL, NULL, 'MANUAL', NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (9500708, 562105, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500709, 562105, 9500708, 1, 'LITERAL', 0, NULL, 'USB');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500710, 562105, 9500708, 2, 'LITERAL', 0, NULL, 'Q');
INSERT INTO firmware_command (id, firmware_id, position, name, syntax, description, evidence, source_id, page, entry_id, location) VALUES (551092, 530002, 96, 'Read or set the Q line', 'USB Q (value)', 'Sets the Q output line of the processor to the value, or reads it and gives the value.

Other forms: `USB Q`.

Entry 92 of the command table (`$C335` in bank 0 of the card ROM): routine at `$DA1E` in bank 0 (slot code `$10`); type `$17` (it can return a string or an integer (b1); it leaves the USB routine and goes back to BASIC (b2); it switches the printer off (b4)). Second form: routine at `$D55F` in bank 6 (slot code `$D0`); type `$11` (it switches the printer off (b4)).', 'MANUAL', 530102, '25', 560092, NULL);
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind) VALUES (8500274, 551092, NULL, 1, 'SEQUENCE');
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, text, attached) VALUES (8500275, 551092, 8500274, 1, 'LITERAL', 'USB', 0);
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, text, attached) VALUES (8500276, 551092, 8500274, 2, 'LITERAL', 'Q', 0);
INSERT INTO entry (id, layer_id, name, category_id, operation, redefines_id, description, difference_notes, notes, usage_mode, implemented) VALUES (560093, 550002, 'USB EF', 1, 'ADD', NULL, 'Reads one of the EF input flags of the processor and gives the value, or prints it.', NULL, NULL, 'BOTH', 1);
INSERT INTO entry_source (entry_id, source_id, page, location) VALUES (560093, 530102, '25', NULL);
INSERT INTO entry_source (entry_id, source_id, page, location) VALUES (560093, 550101, NULL, 'Tab. $C33F');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, source_id, page, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence, location) VALUES (562106, 560093, 1, NULL, 'Returns an integer.', 'INT = USB EF (flag)', 530102, '25', NULL, NULL, NULL, NULL, NULL, NULL, 'MANUAL', NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (564117, 562106, 'flag', 'NONE', NULL, NULL, 'Number of the flag, 1 to 4.', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (9500711, 562106, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500712, 562106, 9500711, 1, 'LITERAL', 0, NULL, 'USB');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500713, 562106, 9500711, 2, 'LITERAL', 0, NULL, 'EF');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500714, 562106, 9500711, 3, 'LITERAL', 0, NULL, '(');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (9500715, 562106, 9500711, 4, 'PARAMETER', 0, NULL, 564117, 500801);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500716, 562106, 9500711, 5, 'LITERAL', 0, NULL, ')');
INSERT INTO firmware_command (id, firmware_id, position, name, syntax, description, evidence, source_id, page, entry_id, location) VALUES (551093, 530002, 97, 'Read an EF line', 'USB EF (flag)', 'Reads one of the EF input flags of the processor and gives the value, or prints it.

Entry 93 of the command table (`$C33F` in bank 0 of the card ROM): routine at `$DA2D` in the same bank; type `$16` (a value is always returned (b0 = 0); it can return a string or an integer (b1); it leaves the USB routine and goes back to BASIC (b2); it switches the printer off (b4)).', 'MANUAL', 530102, '25', 560093, NULL);
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind) VALUES (8500277, 551093, NULL, 1, 'SEQUENCE');
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, text, attached) VALUES (8500278, 551093, 8500277, 1, 'LITERAL', 'USB', 0);
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, text, attached) VALUES (8500279, 551093, 8500277, 2, 'LITERAL', 'EF', 0);
INSERT INTO entry (id, layer_id, name, category_id, operation, redefines_id, description, difference_notes, notes, usage_mode, implemented) VALUES (560094, 550002, 'USB DWIDTH', 1, 'ADD', NULL, 'Sets the pixel width to double (1) or normal (0). Half of the lines are no longer shown and the screen editor copes badly: [[CNTL]] + [[S]] or state 0 goes back.', NULL, NULL, 'BOTH', 1);
INSERT INTO entry_source (entry_id, source_id, page, location) VALUES (560094, 530102, '43', NULL);
INSERT INTO entry_source (entry_id, source_id, page, location) VALUES (560094, 550101, NULL, 'Tab. $C345');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, source_id, page, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence, location) VALUES (562107, 560094, 1, NULL, NULL, 'USB DWIDTH (state)', 530102, '43', NULL, NULL, NULL, NULL, NULL, NULL, 'MANUAL', NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (564118, 562107, 'state', 'NONE', NULL, NULL, '0 or 1: off or on.', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (9500717, 562107, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500718, 562107, 9500717, 1, 'LITERAL', 0, NULL, 'USB');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500719, 562107, 9500717, 2, 'LITERAL', 0, NULL, 'DWIDTH');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500720, 562107, 9500717, 3, 'LITERAL', 0, NULL, '(');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (9500721, 562107, 9500717, 4, 'PARAMETER', 0, NULL, 564118, 500801);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500722, 562107, 9500717, 5, 'LITERAL', 0, NULL, ')');
INSERT INTO firmware_command (id, firmware_id, position, name, syntax, description, evidence, source_id, page, entry_id, location) VALUES (551094, 530002, 98, 'Double the pixel width', 'USB DWIDTH (state)', 'Sets the pixel width to double (1) or normal (0). Half of the lines are no longer shown and the screen editor copes badly: [[CNTL]] + [[S]] or state 0 goes back.

Entry 94 of the command table (`$C345` in bank 0 of the card ROM): routine at `$D8DD` in bank 6 (slot code `$D0`); type `$11` (it switches the printer off (b4)).', 'MANUAL', 530102, '43', 560094, NULL);
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind) VALUES (8500280, 551094, NULL, 1, 'SEQUENCE');
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, text, attached) VALUES (8500281, 551094, 8500280, 1, 'LITERAL', 'USB', 0);
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, text, attached) VALUES (8500282, 551094, 8500280, 2, 'LITERAL', 'DWIDTH', 0);
INSERT INTO entry (id, layer_id, name, category_id, operation, redefines_id, description, difference_notes, notes, usage_mode, implemented) VALUES (560095, 550002, 'USB DHEIGHT', 1, 'ADD', NULL, 'Sets the pixel height to double (1) or normal (0). Half of the lines are no longer shown and the screen editor copes badly: [[CNTL]] + [[S]] or state 0 goes back.', NULL, NULL, 'BOTH', 1);
INSERT INTO entry_source (entry_id, source_id, page, location) VALUES (560095, 530102, '43', NULL);
INSERT INTO entry_source (entry_id, source_id, page, location) VALUES (560095, 550101, NULL, 'Tab. $C350');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, source_id, page, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence, location) VALUES (562108, 560095, 1, NULL, NULL, 'USB DHEIGHT (state)', 530102, '43', NULL, NULL, NULL, NULL, NULL, NULL, 'MANUAL', NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (564119, 562108, 'state', 'NONE', NULL, NULL, '0 or 1: off or on.', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (9500723, 562108, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500724, 562108, 9500723, 1, 'LITERAL', 0, NULL, 'USB');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500725, 562108, 9500723, 2, 'LITERAL', 0, NULL, 'DHEIGHT');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500726, 562108, 9500723, 3, 'LITERAL', 0, NULL, '(');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (9500727, 562108, 9500723, 4, 'PARAMETER', 0, NULL, 564119, 500801);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500728, 562108, 9500723, 5, 'LITERAL', 0, NULL, ')');
INSERT INTO firmware_command (id, firmware_id, position, name, syntax, description, evidence, source_id, page, entry_id, location) VALUES (551095, 530002, 99, 'Double the pixel height', 'USB DHEIGHT (state)', 'Sets the pixel height to double (1) or normal (0). Half of the lines are no longer shown and the screen editor copes badly: [[CNTL]] + [[S]] or state 0 goes back.

Entry 95 of the command table (`$C350` in bank 0 of the card ROM): routine at `$D8F9` in bank 6 (slot code `$D0`); type `$11` (it switches the printer off (b4)).', 'MANUAL', 530102, '43', 560095, NULL);
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind) VALUES (8500283, 551095, NULL, 1, 'SEQUENCE');
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, text, attached) VALUES (8500284, 551095, 8500283, 1, 'LITERAL', 'USB', 0);
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, text, attached) VALUES (8500285, 551095, 8500283, 2, 'LITERAL', 'DHEIGHT', 0);
INSERT INTO entry (id, layer_id, name, category_id, operation, redefines_id, description, difference_notes, notes, usage_mode, implemented) VALUES (560096, 550002, 'USB BSAVE', 1, 'ADD', NULL, 'Saves RAM bank x (8 to 14, 8 KB) to a `.ram` file of the PC, or all the banks (a 64 KB file) when x is `A` or the bank is left out.', NULL, NULL, 'BOTH', 1);
INSERT INTO entry_source (entry_id, source_id, page, location) VALUES (560096, 530102, '9', NULL);
INSERT INTO entry_source (entry_id, source_id, page, location) VALUES (560096, 550101, NULL, 'Tab. $C35C');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, source_id, page, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence, location) VALUES (562109, 560096, 1, NULL, NULL, 'USB BSAVE,filename [,Bx]', 530102, '9', NULL, NULL, NULL, NULL, NULL, NULL, 'MANUAL', NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (564120, 562109, 'filename', 'NONE', NULL, NULL, 'Name of the file on the PC, between quotation marks and without extension: the PC program adds `.comx`, `.bin`, `.ram`, `.img` or `.txt`.', 'MANUAL');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (564121, 562109, 'bank', 'NONE', NULL, NULL, 'RAM bank number, 8 to 14 (A for all the banks).', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (9500729, 562109, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500730, 562109, 9500729, 1, 'LITERAL', 0, NULL, 'USB');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500731, 562109, 9500729, 2, 'LITERAL', 0, NULL, 'BSAVE');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500732, 562109, 9500729, 3, 'LITERAL', 0, NULL, ',');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (9500733, 562109, 9500729, 4, 'PARAMETER', 0, NULL, 564120, 500802);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (9500734, 562109, 9500729, 5, 'OPTIONAL', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (9500735, 562109, 9500734, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500736, 562109, 9500735, 1, 'LITERAL', 0, NULL, ',');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500737, 562109, 9500735, 2, 'LITERAL', 0, NULL, 'B');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (9500738, 562109, 9500735, 3, 'PARAMETER', 1, NULL, 564121, 500801);
INSERT INTO firmware_command (id, firmware_id, position, name, syntax, description, evidence, source_id, page, entry_id, location) VALUES (551096, 530002, 100, 'Save a RAM bank to the PC', 'USB BSAVE,filename [,Bx]', 'Saves RAM bank x (8 to 14, 8 KB) to a `.ram` file of the PC, or all the banks (a 64 KB file) when x is `A` or the bank is left out.

Entry 96 of the command table (`$C35C` in bank 0 of the card ROM): routine at `$DAEF` in the same bank; type `$11` (it switches the printer off (b4)).', 'MANUAL', 530102, '9', 560096, NULL);
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind) VALUES (8500286, 551096, NULL, 1, 'SEQUENCE');
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, text, attached) VALUES (8500287, 551096, 8500286, 1, 'LITERAL', 'USB', 0);
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, text, attached) VALUES (8500288, 551096, 8500286, 2, 'LITERAL', 'BSAVE', 0);
INSERT INTO entry (id, layer_id, name, category_id, operation, redefines_id, description, difference_notes, notes, usage_mode, implemented) VALUES (560097, 550002, 'USB BLOAD', 1, 'ADD', NULL, 'Loads a `.ram` file of the PC straight into RAM bank x (8 to 14, at most 8 KB), or into all the banks (up to 64 KB) when x is `A` or the bank is left out. With a string variable in front, a missing file does not stop the program: the string holds `RAM bank file not found`.', NULL, NULL, 'BOTH', 1);
INSERT INTO entry_source (entry_id, source_id, page, location) VALUES (560097, 530102, '9', NULL);
INSERT INTO entry_source (entry_id, source_id, page, location) VALUES (560097, 550101, NULL, 'Tab. $C365');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, source_id, page, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence, location) VALUES (562110, 560097, 1, NULL, 'Returns a string.', '[STR =] USB BLOAD,filename [,Bx]', 530102, '9', NULL, NULL, NULL, NULL, NULL, NULL, 'MANUAL', NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (564122, 562110, 'filename', 'NONE', NULL, NULL, 'Name of the file on the PC, between quotation marks and without extension: the PC program adds `.comx`, `.bin`, `.ram`, `.img` or `.txt`.', 'MANUAL');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (564123, 562110, 'bank', 'NONE', NULL, NULL, 'RAM bank number, 8 to 14 (A for all the banks).', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (9500739, 562110, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500740, 562110, 9500739, 1, 'LITERAL', 0, NULL, 'USB');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500741, 562110, 9500739, 2, 'LITERAL', 0, NULL, 'BLOAD');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500742, 562110, 9500739, 3, 'LITERAL', 0, NULL, ',');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (9500743, 562110, 9500739, 4, 'PARAMETER', 0, NULL, 564122, 500802);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (9500744, 562110, 9500739, 5, 'OPTIONAL', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (9500745, 562110, 9500744, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500746, 562110, 9500745, 1, 'LITERAL', 0, NULL, ',');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500747, 562110, 9500745, 2, 'LITERAL', 0, NULL, 'B');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (9500748, 562110, 9500745, 3, 'PARAMETER', 1, NULL, 564123, 500801);
INSERT INTO firmware_command (id, firmware_id, position, name, syntax, description, evidence, source_id, page, entry_id, location) VALUES (551097, 530002, 101, 'Load a RAM bank from the PC', 'USB BLOAD,filename [,Bx]', 'Loads a `.ram` file of the PC straight into RAM bank x (8 to 14, at most 8 KB), or into all the banks (up to 64 KB) when x is `A` or the bank is left out. With a string variable in front, a missing file does not stop the program: the string holds `RAM bank file not found`.

Entry 97 of the command table (`$C365` in bank 0 of the card ROM): routine at `$DB7E` in the same bank; type `$13` (it can return a string or an integer (b1); it switches the printer off (b4)).', 'MANUAL', 530102, '9', 560097, NULL);
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind) VALUES (8500289, 551097, NULL, 1, 'SEQUENCE');
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, text, attached) VALUES (8500290, 551097, 8500289, 1, 'LITERAL', 'USB', 0);
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, text, attached) VALUES (8500291, 551097, 8500289, 2, 'LITERAL', 'BLOAD', 0);
INSERT INTO entry (id, layer_id, name, category_id, operation, redefines_id, description, difference_notes, notes, usage_mode, implemented) VALUES (560098, 550002, 'USB COMP', 1, 'ADD', NULL, 'Compares two files of the PC and gives 0 when they are identical, or the position of the first difference. Without an option the two `.comx` files are compared; `B`, `I`, `R` and `T` choose binary, image, RAM bank or text files.', NULL, NULL, 'BOTH', 1);
INSERT INTO entry_source (entry_id, source_id, page, location) VALUES (560098, 530102, '10', NULL);
INSERT INTO entry_source (entry_id, source_id, page, location) VALUES (560098, 550101, NULL, 'Tab. $C36E');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, source_id, page, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence, location) VALUES (562111, 560098, 1, NULL, 'Returns an integer.', 'INT = USB COMP(filename1,filename2 [,B] [,I] [,R] [,T])', 530102, '10', NULL, NULL, NULL, NULL, NULL, NULL, 'MANUAL', NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (564124, 562111, 'filename1', 'NONE', NULL, NULL, 'Name of the first file.', 'MANUAL');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (564125, 562111, 'filename2', 'NONE', NULL, NULL, 'Name of the second file.', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (9500749, 562111, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500750, 562111, 9500749, 1, 'LITERAL', 0, NULL, 'USB');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500751, 562111, 9500749, 2, 'LITERAL', 0, NULL, 'COMP');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500752, 562111, 9500749, 3, 'LITERAL', 0, NULL, '(');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (9500753, 562111, 9500749, 4, 'PARAMETER', 0, NULL, 564124, 500802);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500754, 562111, 9500749, 5, 'LITERAL', 0, NULL, ',');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (9500755, 562111, 9500749, 6, 'PARAMETER', 0, NULL, 564125, 500802);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (9500756, 562111, 9500749, 7, 'OPTIONAL', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (9500757, 562111, 9500756, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500758, 562111, 9500757, 1, 'LITERAL', 0, NULL, ',');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500759, 562111, 9500757, 2, 'LITERAL', 0, NULL, 'B');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (9500760, 562111, 9500749, 8, 'OPTIONAL', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (9500761, 562111, 9500760, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500762, 562111, 9500761, 1, 'LITERAL', 0, NULL, ',');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500763, 562111, 9500761, 2, 'LITERAL', 0, NULL, 'I');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (9500764, 562111, 9500749, 9, 'OPTIONAL', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (9500765, 562111, 9500764, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500766, 562111, 9500765, 1, 'LITERAL', 0, NULL, ',');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500767, 562111, 9500765, 2, 'LITERAL', 0, NULL, 'R');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (9500768, 562111, 9500749, 10, 'OPTIONAL', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (9500769, 562111, 9500768, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500770, 562111, 9500769, 1, 'LITERAL', 0, NULL, ',');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500771, 562111, 9500769, 2, 'LITERAL', 0, NULL, 'T');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500772, 562111, 9500749, 11, 'LITERAL', 0, NULL, ')');
INSERT INTO firmware_command (id, firmware_id, position, name, syntax, description, evidence, source_id, page, entry_id, location) VALUES (551098, 530002, 102, 'Compare two files on the PC', 'USB COMP(filename1,filename2 [,B] [,I] [,R] [,T])', 'Compares two files of the PC and gives 0 when they are identical, or the position of the first difference. Without an option the two `.comx` files are compared; `B`, `I`, `R` and `T` choose binary, image, RAM bank or text files.

Entry 98 of the command table (`$C36E` in bank 0 of the card ROM): routine at `$DC57` in the same bank; type `$16` (a value is always returned (b0 = 0); it can return a string or an integer (b1); it leaves the USB routine and goes back to BASIC (b2); it switches the printer off (b4)).', 'MANUAL', 530102, '10', 560098, NULL);
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind) VALUES (8500292, 551098, NULL, 1, 'SEQUENCE');
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, text, attached) VALUES (8500293, 551098, 8500292, 1, 'LITERAL', 'USB', 0);
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, text, attached) VALUES (8500294, 551098, 8500292, 2, 'LITERAL', 'COMP', 0);
INSERT INTO entry (id, layer_id, name, category_id, operation, redefines_id, description, difference_notes, notes, usage_mode, implemented) VALUES (560099, 550002, 'USB HSWEB', 1, 'ADD', NULL, 'Synchronises the high scores stored in the NVRAM with the Superboard high-score server, for the games that have a score stored. The player name and location come from the PC program. The returned string is empty if it worked, or the error message; without a string variable an error stops the program.', NULL, NULL, 'BOTH', 1);
INSERT INTO entry_source (entry_id, source_id, page, location) VALUES (560099, 530102, '30', NULL);
INSERT INTO entry_source (entry_id, source_id, page, location) VALUES (560099, 550101, NULL, 'Tab. $C376');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, source_id, page, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence, location) VALUES (562112, 560099, 1, NULL, 'Returns a string.', '[STR =] USB HSWEB', 530102, '30', NULL, NULL, NULL, NULL, NULL, NULL, 'MANUAL', NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (9500773, 562112, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500774, 562112, 9500773, 1, 'LITERAL', 0, NULL, 'USB');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500775, 562112, 9500773, 2, 'LITERAL', 0, NULL, 'HSWEB');
INSERT INTO firmware_command (id, firmware_id, position, name, syntax, description, evidence, source_id, page, entry_id, location) VALUES (551099, 530002, 103, 'Send the high scores to the server', 'USB HSWEB', 'Synchronises the high scores stored in the NVRAM with the Superboard high-score server, for the games that have a score stored. The player name and location come from the PC program. The returned string is empty if it worked, or the error message; without a string variable an error stops the program.

Entry 99 of the command table (`$C376` in bank 0 of the card ROM): routine at `$DD58` in the same bank; type `$13` (it can return a string or an integer (b1); it switches the printer off (b4)).', 'MANUAL', 530102, '30', 560099, NULL);
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind) VALUES (8500295, 551099, NULL, 1, 'SEQUENCE');
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, text, attached) VALUES (8500296, 551099, 8500295, 1, 'LITERAL', 'USB', 0);
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, text, attached) VALUES (8500297, 551099, 8500295, 2, 'LITERAL', 'HSWEB', 0);
INSERT INTO entry (id, layer_id, name, category_id, operation, redefines_id, description, difference_notes, notes, usage_mode, implemented) VALUES (560100, 550002, 'USB ONLINE', 1, 'ADD', NULL, 'Switches the online features (`USB HSWEB`, `URL`, `URLGET`, `URLDISP` and `BROWSER`) off (0) or on (1). Off also stops the built-in games from syncing their high scores, and removes the delays when the machine runs without a PC.', NULL, NULL, 'BOTH', 1);
INSERT INTO entry_source (entry_id, source_id, page, location) VALUES (560100, 530102, '26', NULL);
INSERT INTO entry_source (entry_id, source_id, page, location) VALUES (560100, 550101, NULL, 'Tab. $C37F');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, source_id, page, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence, location) VALUES (562113, 560100, 1, NULL, NULL, 'USB ONLINE (state)', 530102, '26', NULL, NULL, NULL, NULL, NULL, NULL, 'MANUAL', NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (564126, 562113, 'state', 'NONE', NULL, NULL, '0 or 1: off or on.', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (9500776, 562113, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500777, 562113, 9500776, 1, 'LITERAL', 0, NULL, 'USB');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500778, 562113, 9500776, 2, 'LITERAL', 0, NULL, 'ONLINE');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500779, 562113, 9500776, 3, 'LITERAL', 0, NULL, '(');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (9500780, 562113, 9500776, 4, 'PARAMETER', 0, NULL, 564126, 500801);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500781, 562113, 9500776, 5, 'LITERAL', 0, NULL, ')');
INSERT INTO firmware_command (id, firmware_id, position, name, syntax, description, evidence, source_id, page, entry_id, location) VALUES (551100, 530002, 104, 'Switch the online features on or off', 'USB ONLINE (state)', 'Switches the online features (`USB HSWEB`, `URL`, `URLGET`, `URLDISP` and `BROWSER`) off (0) or on (1). Off also stops the built-in games from syncing their high scores, and removes the delays when the machine runs without a PC.

Entry 100 of the command table (`$C37F` in bank 0 of the card ROM): routine at `$DBFA` in bank 6 (slot code `$D0`); type `$11` (it switches the printer off (b4)).', 'MANUAL', 530102, '26', 560100, NULL);
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind) VALUES (8500298, 551100, NULL, 1, 'SEQUENCE');
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, text, attached) VALUES (8500299, 551100, 8500298, 1, 'LITERAL', 'USB', 0);
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, text, attached) VALUES (8500300, 551100, 8500298, 2, 'LITERAL', 'ONLINE', 0);
INSERT INTO entry (id, layer_id, name, category_id, operation, redefines_id, description, difference_notes, notes, usage_mode, implemented) VALUES (560101, 550002, 'USB URLGET', 1, 'ADD', NULL, 'Fetches screen number x of the page at the address set with `USB URL`, from the PC. The returned string is empty if it worked, or the error message.', NULL, NULL, 'BOTH', 1);
INSERT INTO entry_source (entry_id, source_id, page, location) VALUES (560101, 530102, '26', NULL);
INSERT INTO entry_source (entry_id, source_id, page, location) VALUES (560101, 550101, NULL, 'Tab. $C38A');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, source_id, page, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence, location) VALUES (562114, 560101, 1, NULL, 'Returns a string.', '[STR =] USB URLGET (screen)', 530102, '26', NULL, NULL, NULL, NULL, NULL, NULL, 'MANUAL', NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (564127, 562114, 'screen', 'NONE', NULL, NULL, 'Number of the screen of the page.', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (9500782, 562114, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500783, 562114, 9500782, 1, 'LITERAL', 0, NULL, 'USB');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500784, 562114, 9500782, 2, 'LITERAL', 0, NULL, 'URLGET');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500785, 562114, 9500782, 3, 'LITERAL', 0, NULL, '(');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (9500786, 562114, 9500782, 4, 'PARAMETER', 0, NULL, 564127, 500801);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500787, 562114, 9500782, 5, 'LITERAL', 0, NULL, ')');
INSERT INTO firmware_command (id, firmware_id, position, name, syntax, description, evidence, source_id, page, entry_id, location) VALUES (551101, 530002, 105, 'Fetch a screen of the set URL', 'USB URLGET (screen)', 'Fetches screen number x of the page at the address set with `USB URL`, from the PC. The returned string is empty if it worked, or the error message.

Entry 101 of the command table (`$C38A` in bank 0 of the card ROM): routine at `$DDA6` in the same bank; type `$13` (it can return a string or an integer (b1); it switches the printer off (b4)).', 'MANUAL', 530102, '26', 560101, NULL);
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind) VALUES (8500301, 551101, NULL, 1, 'SEQUENCE');
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, text, attached) VALUES (8500302, 551101, 8500301, 1, 'LITERAL', 'USB', 0);
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, text, attached) VALUES (8500303, 551101, 8500301, 2, 'LITERAL', 'URLGET', 0);
INSERT INTO entry (id, layer_id, name, category_id, operation, redefines_id, description, difference_notes, notes, usage_mode, implemented) VALUES (560102, 550002, 'USB URLDISP', 1, 'ADD', NULL, 'Shows the last screen fetched with `USB URLGET`, with the character set of `USB CHAR (7)` and the colours of the page. If no valid data were fetched the machine will most likely crash.', NULL, NULL, 'BOTH', 1);
INSERT INTO entry_source (entry_id, source_id, page, location) VALUES (560102, 530102, '26', NULL);
INSERT INTO entry_source (entry_id, source_id, page, location) VALUES (560102, 550101, NULL, 'Tab. $C394');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, source_id, page, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence, location) VALUES (562115, 560102, 1, NULL, NULL, 'USB URLDISP', 530102, '26', NULL, NULL, NULL, NULL, NULL, NULL, 'MANUAL', NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (9500788, 562115, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500789, 562115, 9500788, 1, 'LITERAL', 0, NULL, 'USB');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500790, 562115, 9500788, 2, 'LITERAL', 0, NULL, 'URLDISP');
INSERT INTO firmware_command (id, firmware_id, position, name, syntax, description, evidence, source_id, page, entry_id, location) VALUES (551102, 530002, 106, 'Show the fetched screen', 'USB URLDISP', 'Shows the last screen fetched with `USB URLGET`, with the character set of `USB CHAR (7)` and the colours of the page. If no valid data were fetched the machine will most likely crash.

Entry 102 of the command table (`$C394` in bank 0 of the card ROM): routine at `$DEC7` in the same bank; type `$11` (it switches the printer off (b4)).', 'MANUAL', 530102, '26', 560102, NULL);
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind) VALUES (8500304, 551102, NULL, 1, 'SEQUENCE');
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, text, attached) VALUES (8500305, 551102, 8500304, 1, 'LITERAL', 'USB', 0);
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, text, attached) VALUES (8500306, 551102, 8500304, 2, 'LITERAL', 'URLDISP', 0);
INSERT INTO entry (id, layer_id, name, category_id, operation, redefines_id, description, difference_notes, notes, usage_mode, implemented) VALUES (560103, 550002, 'USB URL', 1, 'ADD', NULL, 'Sets the address used by `USB URLGET`, from a string or from a numbered link on the screen shown. The returned string is the address for the first form and empty for the second, or the error message.', NULL, NULL, 'BOTH', 1);
INSERT INTO entry_source (entry_id, source_id, page, location) VALUES (560103, 530102, '26', NULL);
INSERT INTO entry_source (entry_id, source_id, page, location) VALUES (560103, 550101, NULL, 'Tab. $C39F');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, source_id, page, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence, location) VALUES (562116, 560103, 1, 'Set the address from a string', 'Returns a string.', '[STR =] USB URL,url', 530102, '26', NULL, NULL, NULL, NULL, NULL, NULL, 'MANUAL', NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (564128, 562116, 'url', 'NONE', NULL, NULL, 'The address, as text.', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (9500791, 562116, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500792, 562116, 9500791, 1, 'LITERAL', 0, NULL, 'USB');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500793, 562116, 9500791, 2, 'LITERAL', 0, NULL, 'URL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500794, 562116, 9500791, 3, 'LITERAL', 0, NULL, ',');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (9500795, 562116, 9500791, 4, 'PARAMETER', 0, NULL, 564128, 500802);
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, source_id, page, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence, location) VALUES (562117, 560103, 2, 'Set the address from a link on the screen', 'Returns a string.', '[STR =] USB URL (link)', 530102, '26', NULL, NULL, NULL, NULL, NULL, NULL, 'MANUAL', NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (564129, 562117, 'link', 'NONE', NULL, NULL, 'Number of the link on the screen.', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (9500796, 562117, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500797, 562117, 9500796, 1, 'LITERAL', 0, NULL, 'USB');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500798, 562117, 9500796, 2, 'LITERAL', 0, NULL, 'URL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500799, 562117, 9500796, 3, 'LITERAL', 0, NULL, '(');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (9500800, 562117, 9500796, 4, 'PARAMETER', 0, NULL, 564129, 500801);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500801, 562117, 9500796, 5, 'LITERAL', 0, NULL, ')');
INSERT INTO firmware_command (id, firmware_id, position, name, syntax, description, evidence, source_id, page, entry_id, location) VALUES (551103, 530002, 107, 'Set the URL to fetch', 'USB URL,url', 'Sets the address used by `USB URLGET`, from a string or from a numbered link on the screen shown. The returned string is the address for the first form and empty for the second, or the error message.

Other forms: `USB URL (link)`.

Entry 103 of the command table (`$C39F` in bank 0 of the card ROM): routine at `$DD84` in the same bank; type `$13` (it can return a string or an integer (b1); it switches the printer off (b4)).', 'MANUAL', 530102, '26', 560103, NULL);
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind) VALUES (8500307, 551103, NULL, 1, 'SEQUENCE');
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, text, attached) VALUES (8500308, 551103, 8500307, 1, 'LITERAL', 'USB', 0);
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, text, attached) VALUES (8500309, 551103, 8500307, 2, 'LITERAL', 'URL', 0);
INSERT INTO entry (id, layer_id, name, category_id, operation, redefines_id, description, difference_notes, notes, usage_mode, implemented) VALUES (560104, 550002, 'USB BROWSER', 1, 'ADD', NULL, 'Opens an address in the text browser, or the home page if none is given. The joystick moves between the links and follows them, `+` and `-` scroll, `G` goes to an address, `H` to the home page, the digits to the bookmarks, `?` shows the help and [[CNTL]] + [[B]] goes back to BASIC.', NULL, NULL, 'BOTH', 1);
INSERT INTO entry_source (entry_id, source_id, page, location) VALUES (560104, 530102, '27', NULL);
INSERT INTO entry_source (entry_id, source_id, page, location) VALUES (560104, 550101, NULL, 'Tab. $C3A6');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, source_id, page, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence, location) VALUES (562118, 560104, 1, NULL, NULL, 'USB BROWSER [,url]', 530102, '27', NULL, NULL, NULL, NULL, NULL, NULL, 'MANUAL', NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (564130, 562118, 'url', 'NONE', NULL, NULL, 'Address to open, as text; the home page when omitted.', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (9500802, 562118, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500803, 562118, 9500802, 1, 'LITERAL', 0, NULL, 'USB');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500804, 562118, 9500802, 2, 'LITERAL', 0, NULL, 'BROWSER');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (9500805, 562118, 9500802, 3, 'OPTIONAL', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (9500806, 562118, 9500805, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500807, 562118, 9500806, 1, 'LITERAL', 0, NULL, ',');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (9500808, 562118, 9500806, 2, 'PARAMETER', 0, NULL, 564130, 500802);
INSERT INTO firmware_command (id, firmware_id, position, name, syntax, description, evidence, source_id, page, entry_id, location) VALUES (551104, 530002, 108, 'Start the text browser', 'USB BROWSER [,url]', 'Opens an address in the text browser, or the home page if none is given. The joystick moves between the links and follows them, `+` and `-` scroll, `G` goes to an address, `H` to the home page, the digits to the bookmarks, `?` shows the help and [[CNTL]] + [[B]] goes back to BASIC.

Entry 104 of the command table (`$C3A6` in bank 0 of the card ROM): routine at `$DE25` in the same bank; type `$11` (it switches the printer off (b4)).', 'MANUAL', 530102, '27', 560104, NULL);
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind) VALUES (8500310, 551104, NULL, 1, 'SEQUENCE');
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, text, attached) VALUES (8500311, 551104, 8500310, 1, 'LITERAL', 'USB', 0);
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, text, attached) VALUES (8500312, 551104, 8500310, 2, 'LITERAL', 'BROWSER', 0);
INSERT INTO entry (id, layer_id, name, category_id, operation, redefines_id, description, difference_notes, notes, usage_mode, implemented) VALUES (560105, 550002, 'USB COLOR', 1, 'ADD', NULL, 'Sets the colours of the characters now and at start-up; unlike `COLOR`, the value is kept in the NVRAM. The number 1 to 12 chooses a pair: the colour of normal text and the colour of the high characters (URL links); the start-up value is 12 (cyan and white).', NULL, NULL, 'BOTH', 1);
INSERT INTO entry_source (entry_id, source_id, page, location) VALUES (560105, 530102, '16', NULL);
INSERT INTO entry_source (entry_id, source_id, page, location) VALUES (560105, 550101, NULL, 'Tab. $C3B1');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, source_id, page, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence, location) VALUES (562119, 560105, 1, NULL, NULL, 'USB COLOR (color_pair)', 530102, '16', NULL, NULL, NULL, NULL, NULL, NULL, 'MANUAL', NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (564131, 562119, 'color_pair', 'NONE', NULL, NULL, 'Colour pair, 1 to 12.', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (9500809, 562119, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500810, 562119, 9500809, 1, 'LITERAL', 0, NULL, 'USB');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500811, 562119, 9500809, 2, 'LITERAL', 0, NULL, 'COLOR');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500812, 562119, 9500809, 3, 'LITERAL', 0, NULL, '(');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (9500813, 562119, 9500809, 4, 'PARAMETER', 0, NULL, 564131, 500801);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500814, 562119, 9500809, 5, 'LITERAL', 0, NULL, ')');
INSERT INTO form_action (form_id, action_id, coverage, notes) SELECT 562119, id, 'PARTIAL', 'Also kept for the next start.' FROM action WHERE code = 'SCREEN_COLOR';
INSERT INTO firmware_command (id, firmware_id, position, name, syntax, description, evidence, source_id, page, entry_id, location) VALUES (551105, 530002, 109, 'Set the start-up character colours', 'USB COLOR (color_pair)', 'Sets the colours of the characters now and at start-up; unlike `COLOR`, the value is kept in the NVRAM. The number 1 to 12 chooses a pair: the colour of normal text and the colour of the high characters (URL links); the start-up value is 12 (cyan and white).

Entry 105 of the command table (`$C3B1` in bank 0 of the card ROM): routine at `$CA48` in bank 6 (slot code `$D0`); type `$11` (it switches the printer off (b4)).', 'MANUAL', 530102, '16', 560105, NULL);
INSERT INTO firmware_command_action (firmware_command_id, action_id, coverage, notes) SELECT 551105, id, 'PARTIAL', 'Also kept for the next start.' FROM action WHERE code = 'SCREEN_COLOR';
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind) VALUES (8500313, 551105, NULL, 1, 'SEQUENCE');
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, text, attached) VALUES (8500314, 551105, 8500313, 1, 'LITERAL', 'USB', 0);
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, text, attached) VALUES (8500315, 551105, 8500313, 2, 'LITERAL', 'COLOR', 0);
INSERT INTO entry (id, layer_id, name, category_id, operation, redefines_id, description, difference_notes, notes, usage_mode, implemented) VALUES (560106, 550002, 'USB CTONE', 1, 'ADD', NULL, 'Sets the colour mode of the characters now and at start-up: 0 is colour and 1 is black and white. Unlike `CTONE`, the value is kept in the NVRAM.', NULL, NULL, 'BOTH', 1);
INSERT INTO entry_source (entry_id, source_id, page, location) VALUES (560106, 530102, '17', NULL);
INSERT INTO entry_source (entry_id, source_id, page, location) VALUES (560106, 550101, NULL, 'Tab. $C3B7');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, source_id, page, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence, location) VALUES (562120, 560106, 1, NULL, NULL, 'USB CTONE (mode)', 530102, '17', NULL, NULL, NULL, NULL, NULL, NULL, 'MANUAL', NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (564132, 562120, 'mode', 'NONE', NULL, NULL, '0 colour, 1 black and white.', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (9500815, 562120, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500816, 562120, 9500815, 1, 'LITERAL', 0, NULL, 'USB');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500817, 562120, 9500815, 2, 'LITERAL', 0, NULL, 'CTONE');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500818, 562120, 9500815, 3, 'LITERAL', 0, NULL, '(');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (9500819, 562120, 9500815, 4, 'PARAMETER', 0, NULL, 564132, 500801);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500820, 562120, 9500815, 5, 'LITERAL', 0, NULL, ')');
INSERT INTO form_action (form_id, action_id, coverage, notes) SELECT 562120, id, 'PARTIAL', 'Also kept for the next start.' FROM action WHERE code = 'SCREEN_COLOR_MODE';
INSERT INTO firmware_command (id, firmware_id, position, name, syntax, description, evidence, source_id, page, entry_id, location) VALUES (551106, 530002, 110, 'Set the start-up colour mode', 'USB CTONE (mode)', 'Sets the colour mode of the characters now and at start-up: 0 is colour and 1 is black and white. Unlike `CTONE`, the value is kept in the NVRAM.

Entry 106 of the command table (`$C3B7` in bank 0 of the card ROM): routine at `$CA40` in bank 6 (slot code `$D0`); type `$11` (it switches the printer off (b4)).', 'MANUAL', 530102, '17', 560106, NULL);
INSERT INTO firmware_command_action (firmware_command_id, action_id, coverage, notes) SELECT 551106, id, 'PARTIAL', 'Also kept for the next start.' FROM action WHERE code = 'SCREEN_COLOR_MODE';
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind) VALUES (8500316, 551106, NULL, 1, 'SEQUENCE');
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, text, attached) VALUES (8500317, 551106, 8500316, 1, 'LITERAL', 'USB', 0);
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, text, attached) VALUES (8500318, 551106, 8500316, 2, 'LITERAL', 'CTONE', 0);
INSERT INTO entry (id, layer_id, name, category_id, operation, redefines_id, description, difference_notes, notes, usage_mode, implemented) VALUES (560107, 550002, 'USB EMAIL', 1, 'ADD', NULL, 'Starts the e-mail editor: a form is filled in with the keys and the joystick, and aliases defined in the PC program can be used as recipients. [[CNTL]] + [[B]] goes back to BASIC.', NULL, NULL, 'BOTH', 1);
INSERT INTO entry_source (entry_id, source_id, page, location) VALUES (560107, 530102, '30', NULL);
INSERT INTO entry_source (entry_id, source_id, page, location) VALUES (560107, 550101, NULL, 'Tab. $C3BD');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, source_id, page, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence, location) VALUES (562121, 560107, 1, NULL, NULL, 'USB EMAIL', 530102, '30', NULL, NULL, NULL, NULL, NULL, NULL, 'MANUAL', NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (9500821, 562121, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500822, 562121, 9500821, 1, 'LITERAL', 0, NULL, 'USB');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500823, 562121, 9500821, 2, 'LITERAL', 0, NULL, 'EMAIL');
INSERT INTO firmware_command (id, firmware_id, position, name, syntax, description, evidence, source_id, page, entry_id, location) VALUES (551107, 530002, 111, 'Start the e-mail editor', 'USB EMAIL', 'Starts the e-mail editor: a form is filled in with the keys and the joystick, and aliases defined in the PC program can be used as recipients. [[CNTL]] + [[B]] goes back to BASIC.

Entry 107 of the command table (`$C3BD` in bank 0 of the card ROM): routine at `$DEEF` in the same bank; type `$11` (it switches the printer off (b4)).', 'MANUAL', 530102, '30', 560107, NULL);
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind) VALUES (8500319, 551107, NULL, 1, 'SEQUENCE');
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, text, attached) VALUES (8500320, 551107, 8500319, 1, 'LITERAL', 'USB', 0);
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, text, attached) VALUES (8500321, 551107, 8500319, 2, 'LITERAL', 'EMAIL', 0);
INSERT INTO entry (id, layer_id, name, category_id, operation, redefines_id, description, difference_notes, notes, usage_mode, implemented) VALUES (560108, 550002, 'USB AIBO', 1, 'ADD', NULL, 'Scrolls the screen clear and prints a tribute to a dog named Aibo: the meaning of the name in Japanese and a farewell from the authors. With an argument (`USB AIBO X`) it gives an error.', NULL, 'A word of the command table that the manual [30102] does not describe. TESTED on the Emma 02 with Super Board V1.2; the ROM shows the same: it scrolls the screen with nine blank lines and then prints the text.', 'BOTH', 1);
INSERT INTO entry_source (entry_id, source_id, page, location) VALUES (560108, 550101, NULL, 'Tab. $C3C6');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, source_id, page, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence) VALUES (562122, 560108, 1, NULL, NULL, 'USB AIBO', 550101, NULL, NULL, NULL, NULL, NULL, NULL, NULL, 'TESTED');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (9500824, 562122, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500825, 562122, 9500824, 1, 'LITERAL', 0, NULL, 'USB');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500826, 562122, 9500824, 2, 'LITERAL', 0, NULL, 'AIBO');
INSERT INTO firmware_command (id, firmware_id, position, name, syntax, description, evidence, source_id, page, entry_id, location) VALUES (551108, 530002, 112, 'Tribute text', 'USB AIBO', 'Scrolls the screen clear and prints a tribute to a dog named Aibo: the meaning of the name in Japanese and a farewell from the authors. With an argument (`USB AIBO X`) it gives an error.

Entry 108 of the command table (`$C3C6` in bank 0 of the card ROM): routine at `$DF09` in the same bank; type `$11` (it switches the printer off (b4)).', 'TESTED', 550101, NULL, 560108, 'Tab. $C3C6');
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind) VALUES (8500322, 551108, NULL, 1, 'SEQUENCE');
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, text, attached) VALUES (8500323, 551108, 8500322, 1, 'LITERAL', 'USB', 0);
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, text, attached) VALUES (8500324, 551108, 8500322, 2, 'LITERAL', 'AIBO', 0);
INSERT INTO entry (id, layer_id, name, category_id, operation, redefines_id, description, difference_notes, notes, usage_mode, implemented) VALUES (560109, 550002, 'USB SHAPE', 1, 'ADD', NULL, 'Like `SHAPE`, but the string can hold 16 bytes so that the lines 10 to 16 of the character can be shaped too (for use with `USB DCHAR (1)`). The screen editor reads the character number from line 10 of the shape, so after such a shape the character can no longer be typed; `USB LINE` at the start of the program and `USB GRAPH` and `USB SCREEN` at the end avoid this.', NULL, NULL, 'BOTH', 1);
INSERT INTO entry_source (entry_id, source_id, page, location) VALUES (560109, 530102, '41', NULL);
INSERT INTO entry_source (entry_id, source_id, page, location) VALUES (560109, 550101, NULL, 'Tab. $C3CE');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, source_id, page, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence, location) VALUES (562123, 560109, 1, NULL, NULL, 'USB SHAPE (character, shape_string)', 530102, '41', NULL, NULL, NULL, NULL, NULL, NULL, 'MANUAL', NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (564133, 562123, 'character', 'NONE', NULL, NULL, 'Code of the character whose shape is defined.', 'MANUAL');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (564134, 562123, 'shape_string', 'NONE', NULL, NULL, 'The shape bytes as hexadecimal digits, two per line.', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (9500827, 562123, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500828, 562123, 9500827, 1, 'LITERAL', 0, NULL, 'USB');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500829, 562123, 9500827, 2, 'LITERAL', 0, NULL, 'SHAPE');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500830, 562123, 9500827, 3, 'LITERAL', 0, NULL, '(');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (9500831, 562123, 9500827, 4, 'PARAMETER', 0, NULL, 564133, 500801);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500832, 562123, 9500827, 5, 'LITERAL', 0, NULL, ',');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (9500833, 562123, 9500827, 6, 'PARAMETER', 0, NULL, 564134, 500802);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500834, 562123, 9500827, 7, 'LITERAL', 0, NULL, ')');
INSERT INTO form_action (form_id, action_id, coverage, notes) SELECT 562123, id, 'FULL', NULL FROM action WHERE code = 'SCREEN_DEFINE_CHAR';
INSERT INTO firmware_command (id, firmware_id, position, name, syntax, description, evidence, source_id, page, entry_id, location) VALUES (551109, 530002, 113, 'Shape a character, extended', 'USB SHAPE (character, shape_string)', 'Like `SHAPE`, but the string can hold 16 bytes so that the lines 10 to 16 of the character can be shaped too (for use with `USB DCHAR (1)`). The screen editor reads the character number from line 10 of the shape, so after such a shape the character can no longer be typed; `USB LINE` at the start of the program and `USB GRAPH` and `USB SCREEN` at the end avoid this.

Entry 109 of the command table (`$C3CE` in bank 0 of the card ROM): routine at `$DE9E` in bank 7 (slot code `$F0`); type `$01` (no flag set).', 'MANUAL', 530102, '41', 560109, NULL);
INSERT INTO firmware_command_action (firmware_command_id, action_id, coverage, notes) SELECT 551109, id, 'FULL', NULL FROM action WHERE code = 'SCREEN_DEFINE_CHAR';
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind) VALUES (8500325, 551109, NULL, 1, 'SEQUENCE');
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, text, attached) VALUES (8500326, 551109, 8500325, 1, 'LITERAL', 'USB', 0);
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, text, attached) VALUES (8500327, 551109, 8500325, 2, 'LITERAL', 'SHAPE', 0);
INSERT INTO entry (id, layer_id, name, category_id, operation, redefines_id, description, difference_notes, notes, usage_mode, implemented) VALUES (560110, 550002, 'USB LIGHTRM', 1, 'ADD', NULL, 'Changes the colour of the text of the `REM` on that line from the output colour to the input colour; a second time on the same line goes back.', NULL, NULL, 'BOTH', 1);
INSERT INTO entry_source (entry_id, source_id, page, location) VALUES (560110, 530102, '44', NULL);
INSERT INTO entry_source (entry_id, source_id, page, location) VALUES (560110, 550101, NULL, 'Tab. $C3D4');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, source_id, page, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence, location) VALUES (562124, 560110, 1, NULL, NULL, 'USB LIGHTRM line', 530102, '44', NULL, NULL, NULL, NULL, NULL, NULL, 'MANUAL', NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (564135, 562124, 'line', 'NONE', NULL, NULL, 'Line number of the REM.', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (9500835, 562124, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500836, 562124, 9500835, 1, 'LITERAL', 0, NULL, 'USB');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500837, 562124, 9500835, 2, 'LITERAL', 0, NULL, 'LIGHTRM');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (9500838, 562124, 9500835, 3, 'PARAMETER', 0, NULL, 564135, 500801);
INSERT INTO firmware_command (id, firmware_id, position, name, syntax, description, evidence, source_id, page, entry_id, location) VALUES (551110, 530002, 114, 'Highlight a REM line', 'USB LIGHTRM line', 'Changes the colour of the text of the `REM` on that line from the output colour to the input colour; a second time on the same line goes back.

Entry 110 of the command table (`$C3D4` in bank 0 of the card ROM): routine at `$DA90` in bank 7 (slot code `$F0`); type `$01` (no flag set).', 'MANUAL', 530102, '44', 560110, NULL);
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind) VALUES (8500328, 551110, NULL, 1, 'SEQUENCE');
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, text, attached) VALUES (8500329, 551110, 8500328, 1, 'LITERAL', 'USB', 0);
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, text, attached) VALUES (8500330, 551110, 8500328, 2, 'LITERAL', 'LIGHTRM', 0);
INSERT INTO entry (id, layer_id, name, category_id, operation, redefines_id, description, difference_notes, notes, usage_mode, implemented) VALUES (560111, 550002, 'USB HIDERM', 1, 'ADD', NULL, 'Hides the line number of a `REM` line: the text after the `REM` is written over the number, so it can be used to place text on the screen. A second time on the same line goes back. Hidden lines cannot be edited from the screen.', NULL, NULL, 'BOTH', 1);
INSERT INTO entry_source (entry_id, source_id, page, location) VALUES (560111, 530102, '44', NULL);
INSERT INTO entry_source (entry_id, source_id, page, location) VALUES (560111, 550101, NULL, 'Tab. $C3E0');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, source_id, page, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence, location) VALUES (562125, 560111, 1, NULL, NULL, 'USB HIDERM line', 530102, '44', NULL, NULL, NULL, NULL, NULL, NULL, 'MANUAL', NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (564136, 562125, 'line', 'NONE', NULL, NULL, 'Line number of the REM.', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (9500839, 562125, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500840, 562125, 9500839, 1, 'LITERAL', 0, NULL, 'USB');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500841, 562125, 9500839, 2, 'LITERAL', 0, NULL, 'HIDERM');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (9500842, 562125, 9500839, 3, 'PARAMETER', 0, NULL, 564136, 500801);
INSERT INTO firmware_command (id, firmware_id, position, name, syntax, description, evidence, source_id, page, entry_id, location) VALUES (551111, 530002, 115, 'Hide the number of a REM line', 'USB HIDERM line', 'Hides the line number of a `REM` line: the text after the `REM` is written over the number, so it can be used to place text on the screen. A second time on the same line goes back. Hidden lines cannot be edited from the screen.

Entry 111 of the command table (`$C3E0` in bank 0 of the card ROM): routine at `$DA93` in bank 7 (slot code `$F0`); type `$01` (no flag set).', 'MANUAL', 530102, '44', 560111, NULL);
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind) VALUES (8500331, 551111, NULL, 1, 'SEQUENCE');
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, text, attached) VALUES (8500332, 551111, 8500331, 1, 'LITERAL', 'USB', 0);
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, text, attached) VALUES (8500333, 551111, 8500331, 2, 'LITERAL', 'HIDERM', 0);
INSERT INTO entry (id, layer_id, name, category_id, operation, redefines_id, description, difference_notes, notes, usage_mode, implemented) VALUES (560112, 550002, 'USB FLASH', 1, 'ADD', NULL, 'Since FW build 196 the screen is no longer switched off while `SHAPE`, `COLOR` and `USB CHAR` run. This command brings the old behaviour back (1) or removes it (0); the state is kept in the NVRAM.', NULL, NULL, 'BOTH', 1);
INSERT INTO entry_source (entry_id, source_id, page, location) VALUES (560112, 530102, '17', NULL);
INSERT INTO entry_source (entry_id, source_id, page, location) VALUES (560112, 550101, NULL, 'Tab. $C3EB');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, source_id, page, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence, location) VALUES (562126, 560112, 1, NULL, NULL, 'USB FLASH (state)', 530102, '17', NULL, NULL, NULL, NULL, NULL, NULL, 'MANUAL', NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (564137, 562126, 'state', 'NONE', NULL, NULL, '0 or 1: off or on.', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (9500843, 562126, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500844, 562126, 9500843, 1, 'LITERAL', 0, NULL, 'USB');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500845, 562126, 9500843, 2, 'LITERAL', 0, NULL, 'FLASH');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500846, 562126, 9500843, 3, 'LITERAL', 0, NULL, '(');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (9500847, 562126, 9500843, 4, 'PARAMETER', 0, NULL, 564137, 500801);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (9500848, 562126, 9500843, 5, 'LITERAL', 0, NULL, ')');
INSERT INTO firmware_command (id, firmware_id, position, name, syntax, description, evidence, source_id, page, entry_id, location) VALUES (551112, 530002, 116, 'Switch the screen flash on or off', 'USB FLASH (state)', 'Since FW build 196 the screen is no longer switched off while `SHAPE`, `COLOR` and `USB CHAR` run. This command brings the old behaviour back (1) or removes it (0); the state is kept in the NVRAM.

Entry 112 of the command table (`$C3EB` in bank 0 of the card ROM): routine at `$DEA6` in bank 7 (slot code `$F0`); type `$11` (it switches the printer off (b4)).', 'MANUAL', 530102, '17', 560112, NULL);
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind) VALUES (8500334, 551112, NULL, 1, 'SEQUENCE');
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, text, attached) VALUES (8500335, 551112, 8500334, 1, 'LITERAL', 'USB', 0);
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, text, attached) VALUES (8500336, 551112, 8500334, 2, 'LITERAL', 'FLASH', 0);
INSERT INTO firmware_command_action (firmware_command_id, action_id, coverage, notes) SELECT 551044, id, 'FULL', NULL FROM action WHERE code = 'TAPE_PROG_SAVE';
INSERT INTO firmware_command_action (firmware_command_id, action_id, coverage, notes) SELECT 551045, id, 'FULL', NULL FROM action WHERE code = 'TAPE_PROG_LOAD';
INSERT INTO firmware_command_action (firmware_command_id, action_id, coverage, notes) SELECT 551046, id, 'FULL', NULL FROM action WHERE code = 'TAPE_DATA_SAVE';
INSERT INTO firmware_command_action (firmware_command_id, action_id, coverage, notes) SELECT 551047, id, 'FULL', NULL FROM action WHERE code = 'TAPE_DATA_LOAD';
INSERT INTO firmware_command_action (firmware_command_id, action_id, coverage, notes) SELECT 551040, id, 'PARTIAL', 'The number comes back as hexadecimal text.' FROM action WHERE code = 'STR_FROM_NUM';
INSERT INTO firmware_command_action (firmware_command_id, action_id, coverage, notes) SELECT 551041, id, 'PARTIAL', 'The number comes back as binary text.' FROM action WHERE code = 'STR_FROM_NUM';
INSERT INTO firmware_command_action (firmware_command_id, action_id, coverage, notes) SELECT 551051, id, 'PARTIAL', 'It boots the DOS again from the ROM.' FROM action WHERE code = 'DOS_RESET';
INSERT INTO firmware_command_action (firmware_command_id, action_id, coverage, notes) SELECT 551068, id, 'FULL', NULL FROM action WHERE code = 'HW_PRINTER_MODE';
INSERT INTO firmware_command_action (firmware_command_id, action_id, coverage, notes) SELECT 551070, id, 'FULL', NULL FROM action WHERE code = 'HW_PRINTER_MODE';
INSERT INTO firmware_command_action (firmware_command_id, action_id, coverage, notes) SELECT 551073, id, 'FULL', NULL FROM action WHERE code = 'HW_PRINTER_MODE';
INSERT INTO firmware_command_action (firmware_command_id, action_id, coverage, notes) SELECT 551074, id, 'PARTIAL', 'Sets the serial printer.' FROM action WHERE code = 'HW_PRINTER_MODE';
INSERT INTO firmware_command_action (firmware_command_id, action_id, coverage, notes) SELECT 551001, id, 'FULL', NULL FROM action WHERE code = 'NVRAM_BACKUP';
INSERT INTO firmware_command_action (firmware_command_id, action_id, coverage, notes) SELECT 551002, id, 'FULL', NULL FROM action WHERE code = 'NVRAM_BACKUP';
INSERT INTO firmware_command_action (firmware_command_id, action_id, coverage, notes) SELECT 551004, id, 'FULL', NULL FROM action WHERE code = 'NVRAM_RESTORE';
INSERT INTO firmware_command_action (firmware_command_id, action_id, coverage, notes) SELECT 551005, id, 'FULL', NULL FROM action WHERE code = 'NVRAM_RESTORE';
INSERT INTO firmware_command_action (firmware_command_id, action_id, coverage, notes) SELECT 551010, id, 'FULL', NULL FROM action WHERE code = 'DOS_CHDIR';
INSERT INTO firmware_command_action (firmware_command_id, action_id, coverage, notes) SELECT 551014, id, 'FULL', NULL FROM action WHERE code = 'DOS_MKDIR';
INSERT INTO firmware_command_action (firmware_command_id, action_id, coverage, notes) SELECT 551015, id, 'FULL', NULL FROM action WHERE code = 'DOS_RMDIR';
INSERT INTO firmware_command_action (firmware_command_id, action_id, coverage, notes) SELECT 551017, id, 'FULL', NULL FROM action WHERE code = 'PROG_RECALL';
INSERT INTO firmware_command_action (firmware_command_id, action_id, coverage, notes) SELECT 551018, id, 'FULL', NULL FROM action WHERE code = 'TIME_CLOCK_SHOW';
INSERT INTO firmware_command_action (firmware_command_id, action_id, coverage, notes) SELECT 551019, id, 'FULL', NULL FROM action WHERE code = 'SYS_SETTINGS_SET';
INSERT INTO firmware_command_action (firmware_command_id, action_id, coverage, notes) SELECT 551024, id, 'FULL', NULL FROM action WHERE code = 'SYS_SETTINGS_SET';
INSERT INTO firmware_command_action (firmware_command_id, action_id, coverage, notes) SELECT 551025, id, 'PARTIAL', '`USB GO40` and `USB GO80` switch the 80-column card.' FROM action WHERE code = 'SYS_SETTINGS_SET';
INSERT INTO firmware_command_action (firmware_command_id, action_id, coverage, notes) SELECT 551026, id, 'FULL', NULL FROM action WHERE code = 'SYS_SETTINGS_SET';
INSERT INTO firmware_command_action (firmware_command_id, action_id, coverage, notes) SELECT 551027, id, 'FULL', NULL FROM action WHERE code = 'SYS_SETTINGS_RESET';
INSERT INTO firmware_command_action (firmware_command_id, action_id, coverage, notes) SELECT 551031, id, 'PARTIAL', 'Without an argument it reads the time, with one it sets it.' FROM action WHERE code = 'TIME_TIME_GET';
INSERT INTO firmware_command_action (firmware_command_id, action_id, coverage, notes) SELECT 551031, id, 'PARTIAL', 'Without an argument it reads the time, with one it sets it.' FROM action WHERE code = 'TIME_TIME_SET';
INSERT INTO firmware_command_action (firmware_command_id, action_id, coverage, notes) SELECT 551028, id, 'PARTIAL', 'Without an argument it reads the date, with one it sets it.' FROM action WHERE code = 'TIME_DATE_GET';
INSERT INTO firmware_command_action (firmware_command_id, action_id, coverage, notes) SELECT 551028, id, 'PARTIAL', 'Without an argument it reads the date, with one it sets it.' FROM action WHERE code = 'TIME_DATE_SET';
INSERT INTO firmware_command_action (firmware_command_id, action_id, coverage, notes) SELECT 551029, id, 'FULL', NULL FROM action WHERE code = 'TIME_TIME_SET';
INSERT INTO firmware_command_action (firmware_command_id, action_id, coverage, notes) SELECT 551030, id, 'FULL', NULL FROM action WHERE code = 'TIME_TIME_SET';
INSERT INTO firmware_command_action (firmware_command_id, action_id, coverage, notes) SELECT 551012, id, 'PARTIAL', 'The date and the time come from the PC.' FROM action WHERE code = 'TIME_DATE_SET';
INSERT INTO firmware_command_action (firmware_command_id, action_id, coverage, notes) SELECT 551012, id, 'PARTIAL', 'The date and the time come from the PC.' FROM action WHERE code = 'TIME_TIME_SET';
INSERT INTO firmware_command_action (firmware_command_id, action_id, coverage, notes) SELECT 551035, id, 'FULL', NULL FROM action WHERE code = 'SYS_HELP';
INSERT INTO firmware_command_action (firmware_command_id, action_id, coverage, notes) SELECT 551038, id, 'FULL', NULL FROM action WHERE code = 'SYS_HISTORY';
INSERT INTO firmware_command_action (firmware_command_id, action_id, coverage, notes) SELECT 551039, id, 'FULL', NULL FROM action WHERE code = 'SYS_SETTINGS_SHOW';
INSERT INTO firmware_command_action (firmware_command_id, action_id, coverage, notes) SELECT 551048, id, 'FULL', NULL FROM action WHERE code = 'DOS_PROTECT';
INSERT INTO firmware_command_action (firmware_command_id, action_id, coverage, notes) SELECT 551049, id, 'FULL', NULL FROM action WHERE code = 'DOS_UNPROTECT';
INSERT INTO firmware_command_action (firmware_command_id, action_id, coverage, notes) SELECT 551050, id, 'FULL', NULL FROM action WHERE code = 'DOS_FORMAT';
INSERT INTO firmware_command_action (firmware_command_id, action_id, coverage, notes) SELECT 551052, id, 'PARTIAL', 'With an F&M boot sector.' FROM action WHERE code = 'DOS_FORMAT';
INSERT INTO firmware_command_action (firmware_command_id, action_id, coverage, notes) SELECT 551053, id, 'FULL', NULL FROM action WHERE code = 'DOS_COPY_FILE';
INSERT INTO firmware_command_action (firmware_command_id, action_id, coverage, notes) SELECT 551082, id, 'FULL', NULL FROM action WHERE code = 'DOS_COPY_DISK';
INSERT INTO firmware_command_action (firmware_command_id, action_id, coverage, notes) SELECT 551056, id, 'FULL', NULL FROM action WHERE code = 'DOS_LABEL';
INSERT INTO firmware_command_action (firmware_command_id, action_id, coverage, notes) SELECT 551055, id, 'FULL', NULL FROM action WHERE code = 'SYS_RUN_PROGRAM';
INSERT INTO firmware_command_action (firmware_command_id, action_id, coverage, notes) SELECT 551086, id, 'FULL', NULL FROM action WHERE code = 'SYS_RUN_PROGRAM';
INSERT INTO firmware_command_action (firmware_command_id, action_id, coverage, notes) SELECT 551087, id, 'FULL', NULL FROM action WHERE code = 'SYS_RUN_PROGRAM';
INSERT INTO firmware_command_action (firmware_command_id, action_id, coverage, notes) SELECT 551057, id, 'FULL', NULL FROM action WHERE code = 'NVRAM_PUT';
INSERT INTO firmware_command_action (firmware_command_id, action_id, coverage, notes) SELECT 551058, id, 'FULL', NULL FROM action WHERE code = 'NVRAM_GET';
INSERT INTO firmware_command_action (firmware_command_id, action_id, coverage, notes) SELECT 551059, id, 'FULL', NULL FROM action WHERE code = 'NVRAM_GET';
INSERT INTO firmware_command_action (firmware_command_id, action_id, coverage, notes) SELECT 551060, id, 'FULL', NULL FROM action WHERE code = 'NVRAM_GET';
INSERT INTO firmware_command_action (firmware_command_id, action_id, coverage, notes) SELECT 551061, id, 'FULL', NULL FROM action WHERE code = 'NVRAM_SET_START';
INSERT INTO firmware_command_action (firmware_command_id, action_id, coverage, notes) SELECT 551062, id, 'FULL', NULL FROM action WHERE code = 'NVRAM_CLEAR';
INSERT INTO firmware_command_action (firmware_command_id, action_id, coverage, notes) SELECT 551063, id, 'FULL', NULL FROM action WHERE code = 'NVRAM_DELETE';
INSERT INTO firmware_command_action (firmware_command_id, action_id, coverage, notes) SELECT 551064, id, 'FULL', NULL FROM action WHERE code = 'NVRAM_LIST';
INSERT INTO firmware_command_action (firmware_command_id, action_id, coverage, notes) SELECT 551077, id, 'FULL', NULL FROM action WHERE code = 'MEM_DUMP';
INSERT INTO firmware_command_action (firmware_command_id, action_id, coverage, notes) SELECT 551078, id, 'FULL', NULL FROM action WHERE code = 'PLOT_POINT';
INSERT INTO firmware_command_action (firmware_command_id, action_id, coverage, notes) SELECT 551083, id, 'FULL', NULL FROM action WHERE code = 'DISK_PROG_SAVE';
INSERT INTO firmware_command_action (firmware_command_id, action_id, coverage, notes) SELECT 551084, id, 'FULL', NULL FROM action WHERE code = 'DISK_PROG_LOAD';
INSERT INTO firmware_command_action (firmware_command_id, action_id, coverage, notes) SELECT 551094, id, 'FULL', NULL FROM action WHERE code = 'SYS_SETTINGS_SET';
INSERT INTO firmware_command_action (firmware_command_id, action_id, coverage, notes) SELECT 551095, id, 'FULL', NULL FROM action WHERE code = 'SYS_SETTINGS_SET';
INSERT INTO firmware_command_action (firmware_command_id, action_id, coverage, notes) SELECT 551096, id, 'PARTIAL', 'RAM banks to a file of the PC.' FROM action WHERE code = 'LINK_MEMORY_SAVE';
INSERT INTO firmware_command_action (firmware_command_id, action_id, coverage, notes) SELECT 551097, id, 'PARTIAL', 'A file of the PC into RAM banks.' FROM action WHERE code = 'LINK_MEMORY_LOAD';
INSERT INTO firmware_command_action (firmware_command_id, action_id, coverage, notes) SELECT 551098, id, 'FULL', NULL FROM action WHERE code = 'DOS_COMPARE_FILES';
INSERT INTO firmware_command_action (firmware_command_id, action_id, coverage, notes) SELECT 551100, id, 'FULL', NULL FROM action WHERE code = 'NET_ONLINE';
INSERT INTO firmware_command_action (firmware_command_id, action_id, coverage, notes) SELECT 551101, id, 'FULL', NULL FROM action WHERE code = 'NET_URL_GET';
INSERT INTO firmware_command_action (firmware_command_id, action_id, coverage, notes) SELECT 551102, id, 'FULL', NULL FROM action WHERE code = 'NET_URL_SHOW';
INSERT INTO firmware_command_action (firmware_command_id, action_id, coverage, notes) SELECT 551103, id, 'PARTIAL', 'It only sets the address that `USB URLGET` fetches.' FROM action WHERE code = 'NET_URL_GET';
INSERT INTO firmware_command_action (firmware_command_id, action_id, coverage, notes) SELECT 551104, id, 'FULL', NULL FROM action WHERE code = 'NET_BROWSER';
INSERT INTO firmware_command_action (firmware_command_id, action_id, coverage, notes) SELECT 551107, id, 'FULL', NULL FROM action WHERE code = 'NET_EMAIL';
INSERT INTO firmware_command_action (firmware_command_id, action_id, coverage, notes) SELECT 551108, id, 'FULL', NULL FROM action WHERE code = 'SYS_EASTER_EGG';
INSERT INTO firmware_command_action (firmware_command_id, action_id, coverage, notes) SELECT 551110, id, 'FULL', NULL FROM action WHERE code = 'SCREEN_REM_LIGHT';
INSERT INTO firmware_command_action (firmware_command_id, action_id, coverage, notes) SELECT 551111, id, 'FULL', NULL FROM action WHERE code = 'SCREEN_REM_HIDE';
INSERT INTO firmware_command_action (firmware_command_id, action_id, coverage, notes) SELECT 551112, id, 'FULL', NULL FROM action WHERE code = 'SCREEN_FLASH_MODE';
INSERT INTO firmware_command_action (firmware_command_id, action_id, coverage, notes) SELECT 551092, id, 'PARTIAL', 'With a value it sets the line, without it reads it.' FROM action WHERE code = 'IO_Q_SET';
INSERT INTO firmware_command_action (firmware_command_id, action_id, coverage, notes) SELECT 551092, id, 'PARTIAL', 'With a value it sets the line, without it reads it.' FROM action WHERE code = 'IO_Q_GET';
INSERT INTO firmware_command_action (firmware_command_id, action_id, coverage, notes) SELECT 551093, id, 'FULL', NULL FROM action WHERE code = 'IO_EF_READ';
INSERT INTO firmware_command_action (firmware_command_id, action_id, coverage, notes) SELECT 531005, id, 'FULL', NULL FROM action WHERE code = 'HW_PRINTER_MODE';
INSERT INTO firmware_command_action (firmware_command_id, action_id, coverage, notes) SELECT 531008, id, 'FULL', NULL FROM action WHERE code = 'HW_PRINTER_TEST';
INSERT INTO firmware_command_action (firmware_command_id, action_id, coverage, notes) SELECT 531013, id, 'PARTIAL', 'It prints the list of the entries of the card.' FROM action WHERE code = 'SYS_HELP';
INSERT INTO firmware_command_action (firmware_command_id, action_id, coverage, notes) SELECT 541007, id, 'FULL', NULL FROM action WHERE code = 'HW_PRINTER_MODE';
INSERT INTO firmware_command_action (firmware_command_id, action_id, coverage, notes) SELECT 542007, id, 'FULL', NULL FROM action WHERE code = 'HW_PRINTER_MODE';
INSERT INTO firmware_command_action (firmware_command_id, action_id, coverage, notes) SELECT 543007, id, 'FULL', NULL FROM action WHERE code = 'HW_PRINTER_MODE';
INSERT INTO firmware_command_action (firmware_command_id, action_id, coverage, notes) SELECT 541008, id, 'FULL', 'The entry only prints the message of an unused slot.' FROM action WHERE code = 'SYS_NO_EFFECT';
INSERT INTO firmware_command_action (firmware_command_id, action_id, coverage, notes) SELECT 541010, id, 'FULL', 'The entry only prints the message of an unused slot.' FROM action WHERE code = 'SYS_NO_EFFECT';
INSERT INTO firmware_command_action (firmware_command_id, action_id, coverage, notes) SELECT 541012, id, 'FULL', 'The entry only prints the message of an unused slot.' FROM action WHERE code = 'SYS_NO_EFFECT';
INSERT INTO firmware_command_action (firmware_command_id, action_id, coverage, notes) SELECT 542009, id, 'FULL', 'The entry only prints the message of an unused slot.' FROM action WHERE code = 'SYS_NO_EFFECT';
INSERT INTO firmware_command_action (firmware_command_id, action_id, coverage, notes) SELECT 542010, id, 'FULL', 'The entry only prints the message of an unused slot.' FROM action WHERE code = 'SYS_NO_EFFECT';
INSERT INTO firmware_command_action (firmware_command_id, action_id, coverage, notes) SELECT 542012, id, 'FULL', 'The entry only prints the message of an unused slot.' FROM action WHERE code = 'SYS_NO_EFFECT';
INSERT INTO firmware_command_action (firmware_command_id, action_id, coverage, notes) SELECT 541011, id, 'FULL', NULL FROM action WHERE code = 'HW_PRINTER_TEST';
INSERT INTO firmware_command_action (firmware_command_id, action_id, coverage, notes) SELECT 542011, id, 'FULL', NULL FROM action WHERE code = 'HW_PRINTER_TEST';
INSERT INTO firmware_command_action (firmware_command_id, action_id, coverage, notes) SELECT 543011, id, 'FULL', NULL FROM action WHERE code = 'HW_PRINTER_TEST';
INSERT INTO firmware_command_action (firmware_command_id, action_id, coverage, notes) SELECT 542008, id, 'FULL', 'It asks and sets the serial line parameters.' FROM action WHERE code = 'HW_PRINTER_MODE';
INSERT INTO firmware_command_action (firmware_command_id, action_id, coverage, notes) SELECT 543008, id, 'PARTIAL', 'Menu of the printer modes.' FROM action WHERE code = 'HW_PRINTER_MODE';
INSERT INTO firmware_command_action (firmware_command_id, action_id, coverage, notes) SELECT 543010, id, 'FULL', NULL FROM action WHERE code = 'HW_PRINTER_MODE';
INSERT INTO firmware_command_action (firmware_command_id, action_id, coverage, notes) SELECT 543012, id, 'FULL', NULL FROM action WHERE code = 'PROG_RECALL';
INSERT INTO firmware_command_action (firmware_command_id, action_id, coverage, notes) SELECT 543015, id, 'FULL', NULL FROM action WHERE code = 'TAPE_PROG_SAVE';
INSERT INTO firmware_command_action (firmware_command_id, action_id, coverage, notes) SELECT 543016, id, 'FULL', NULL FROM action WHERE code = 'TAPE_PROG_LOAD';
INSERT INTO firmware_command_action (firmware_command_id, action_id, coverage, notes) SELECT 543017, id, 'FULL', NULL FROM action WHERE code = 'TAPE_DATA_SAVE';
INSERT INTO firmware_command_action (firmware_command_id, action_id, coverage, notes) SELECT 543018, id, 'FULL', NULL FROM action WHERE code = 'TAPE_DATA_LOAD';
INSERT INTO firmware_command_action (firmware_command_id, action_id, coverage, notes) SELECT 548001, id, 'FULL', NULL FROM action WHERE code = 'SYS_RUN_PROGRAM';
INSERT INTO firmware_command_action (firmware_command_id, action_id, coverage, notes) SELECT 548101, id, 'FULL', NULL FROM action WHERE code = 'SYS_RUN_PROGRAM';
INSERT INTO firmware_command_action (firmware_command_id, action_id, coverage, notes) SELECT 546106, id, 'PARTIAL', 'Inferred from the name of the word and the V1.2 firmware: da verificare.' FROM action WHERE code = 'DOS_CHDIR';
INSERT INTO firmware_command_action (firmware_command_id, action_id, coverage, notes) SELECT 546112, id, 'PARTIAL', 'Inferred from the name of the word and the V1.2 firmware: da verificare.' FROM action WHERE code = 'DOS_MKDIR';
INSERT INTO firmware_command_action (firmware_command_id, action_id, coverage, notes) SELECT 546113, id, 'PARTIAL', 'Inferred from the name of the word and the V1.2 firmware: da verificare.' FROM action WHERE code = 'DOS_RMDIR';
INSERT INTO firmware_command_action (firmware_command_id, action_id, coverage, notes) SELECT 546116, id, 'PARTIAL', 'Inferred from the routine in the box ROM and from the V1.2 word.' FROM action WHERE code = 'PROG_RECALL';
INSERT INTO firmware_command_action (firmware_command_id, action_id, coverage, notes) SELECT 546117, id, 'PARTIAL', 'Inferred from the name of the word and the V1.2 firmware: da verificare.' FROM action WHERE code = 'TIME_CLOCK_SHOW';
INSERT INTO firmware_command_action (firmware_command_id, action_id, coverage, notes) SELECT 546118, id, 'PARTIAL', 'Inferred from the name of the word and the V1.2 firmware: da verificare.' FROM action WHERE code = 'TIME_CLOCK_SHOW';
INSERT INTO firmware_command_action (firmware_command_id, action_id, coverage, notes) SELECT 546119, id, 'PARTIAL', 'Inferred from the name of the word and the V1.2 firmware: da verificare.' FROM action WHERE code = 'IO_JOYSTICK';
INSERT INTO firmware_command_action (firmware_command_id, action_id, coverage, notes) SELECT 546120, id, 'PARTIAL', 'Inferred from the name of the word and the V1.2 firmware: da verificare.' FROM action WHERE code = 'IO_JOYSTICK';
INSERT INTO firmware_command_action (firmware_command_id, action_id, coverage, notes) SELECT 546121, id, 'PARTIAL', 'Inferred from the name of the word and the V1.2 firmware: da verificare.' FROM action WHERE code = 'PLOT_LINE';
INSERT INTO firmware_command_action (firmware_command_id, action_id, coverage, notes) SELECT 546122, id, 'PARTIAL', 'Inferred from the name of the word and the V1.2 firmware: da verificare.' FROM action WHERE code = 'SCREEN_BACKGROUND';
INSERT INTO firmware_command_action (firmware_command_id, action_id, coverage, notes) SELECT 546115, id, 'PARTIAL', 'The table entry jumps to the start-up routine of the card.' FROM action WHERE code = 'SYS_CARD_START';
INSERT INTO firmware_command_action (firmware_command_id, action_id, coverage, notes) SELECT 546107, id, 'PARTIAL', 'A fixed block of 5,760 bytes, with no file name.' FROM action WHERE code = 'LINK_MEMORY_SAVE';
INSERT INTO firmware_command_action (firmware_command_id, action_id, coverage, notes) SELECT 546108, id, 'PARTIAL', 'A fixed block of 5,760 bytes, with no file name.' FROM action WHERE code = 'LINK_MEMORY_LOAD';
INSERT INTO firmware_command_action (firmware_command_id, action_id, coverage, notes) SELECT 546109, id, 'PARTIAL', 'An EPROM of the box; with no parameter it only shows the current one.' FROM action WHERE code = 'MEM_BANK_SELECT';
INSERT INTO firmware_command_action (firmware_command_id, action_id, coverage, notes) SELECT 546110, id, 'FULL', 'RAM bank 0 to 7; with no number it only shows the current one.' FROM action WHERE code = 'MEM_BANK_SELECT';
INSERT INTO firmware_command_action (firmware_command_id, action_id, coverage, notes) SELECT 531001, id, 'FULL', NULL FROM action WHERE code = 'SYS_FUNCTION_SELECT';
INSERT INTO firmware_command_action (firmware_command_id, action_id, coverage, notes) SELECT 541001, id, 'FULL', NULL FROM action WHERE code = 'SYS_FUNCTION_SELECT';
INSERT INTO firmware_command_action (firmware_command_id, action_id, coverage, notes) SELECT 542001, id, 'FULL', NULL FROM action WHERE code = 'SYS_FUNCTION_SELECT';
INSERT INTO firmware_command_action (firmware_command_id, action_id, coverage, notes) SELECT 543001, id, 'FULL', NULL FROM action WHERE code = 'SYS_FUNCTION_SELECT';
INSERT INTO firmware_command_action (firmware_command_id, action_id, coverage, notes) SELECT 545004, id, 'FULL', NULL FROM action WHERE code = 'SYS_CARD_START';
INSERT INTO firmware_command_action (firmware_command_id, action_id, coverage, notes) SELECT 544001, id, 'FULL', NULL FROM action WHERE code = 'SYS_CARD_START';
INSERT INTO firmware_command_action (firmware_command_id, action_id, coverage, notes) SELECT 546001, id, 'FULL', NULL FROM action WHERE code = 'SYS_CARD_START';
INSERT INTO firmware_command_action (firmware_command_id, action_id, coverage, notes) SELECT 551013, id, 'FULL', NULL FROM action WHERE code = 'SYS_VERSION_SHOW';
INSERT INTO firmware_command_action (firmware_command_id, action_id, coverage, notes) SELECT 546111, id, 'FULL', NULL FROM action WHERE code = 'SYS_VERSION_SHOW';
INSERT INTO firmware_command_action (firmware_command_id, action_id, coverage, notes) SELECT 547002, id, 'FULL', NULL FROM action WHERE code = 'MEM_BANK_GET';
INSERT INTO firmware_command_action (firmware_command_id, action_id, coverage, notes) SELECT 551081, id, 'FULL', NULL FROM action WHERE code = 'SCREEN_GRAPHIC_MODE';
INSERT INTO firmware_command_action (firmware_command_id, action_id, coverage, notes) SELECT 551090, id, 'FULL', NULL FROM action WHERE code = 'SCREEN_VIDEO_SWITCH';
INSERT INTO firmware_command_action (firmware_command_id, action_id, coverage, notes) SELECT 551088, id, 'FULL', NULL FROM action WHERE code = 'DOS_IMAGE_WRITE';
INSERT INTO firmware_command_action (firmware_command_id, action_id, coverage, notes) SELECT 551089, id, 'FULL', NULL FROM action WHERE code = 'DOS_IMAGE_READ';
INSERT INTO firmware_command_action (firmware_command_id, action_id, coverage, notes) SELECT 551091, id, 'FULL', NULL FROM action WHERE code = 'DOS_IMAGE_CHECK';
INSERT INTO firmware_command_action (firmware_command_id, action_id, coverage, notes) SELECT 551099, id, 'FULL', NULL FROM action WHERE code = 'NET_HIGHSCORE_SYNC';
INSERT INTO firmware_command_action (firmware_command_id, action_id, coverage, notes) SELECT 551011, id, 'FULL', NULL FROM action WHERE code = 'HW_CLOCK_SET_BIT';
INSERT INTO form_action (form_id, action_id, coverage, notes) SELECT f.id, fca.action_id, fca.coverage, fca.notes FROM syntax_form f JOIN entry e ON e.id = f.entry_id JOIN firmware_command fc ON fc.entry_id = e.id JOIN firmware_command_action fca ON fca.firmware_command_id = fc.id JOIN action a ON a.id = fca.action_id WHERE e.layer_id = 550002 AND NOT EXISTS (SELECT 1 FROM form_action x WHERE x.form_id = f.id) AND NOT (e.name = 'USB DATE' AND ((f.title = 'Read the date' AND a.code = 'TIME_DATE_SET') OR (f.title = 'Set the date' AND a.code = 'TIME_DATE_GET'))) AND NOT (e.name = 'USB TIME' AND ((f.title = 'Read the time' AND a.code = 'TIME_TIME_SET') OR (f.title = 'Set the time' AND a.code = 'TIME_TIME_GET'))) AND NOT (e.name = 'USB Q' AND ((f.title = 'Read the Q line' AND a.code = 'IO_Q_SET') OR (f.title = 'Set the Q line' AND a.code = 'IO_Q_GET')));
UPDATE form_action SET coverage = 'FULL', notes = NULL WHERE form_id IN (SELECT f.id FROM syntax_form f JOIN entry e ON e.id = f.entry_id WHERE e.layer_id = 550002 AND ((e.name = 'USB DATE' AND f.title IN ('Read the date', 'Set the date')) OR (e.name = 'USB TIME' AND f.title IN ('Read the time', 'Set the time')) OR (e.name = 'USB Q' AND f.title IN ('Read the Q line', 'Set the Q line')))) AND notes LIKE '%reads%';
INSERT INTO entry (id, layer_id, name, category_id, operation, redefines_id, description, difference_notes, notes, usage_mode, implemented) VALUES (550000, 550002, 'USB', 1, 'REPLACE', 501084, 'Gives a command to the Superboard. The word after `USB` selects the command, and each command has an entry of its own, for example `USB MON`, `USB DMON`, `USB CLOCK` or `USB SCREEN`.', 'The Superboard BASIC has the word `USB` where the COMX BASIC has `TOUT`.', 'This entry only groups the commands of the Superboard: it has no syntax of its own, and each command has its own entry.', 'BOTH', 1);
INSERT INTO entry_source (entry_id, source_id, page, location) VALUES (550000, 550101, NULL, '@ token of the word USB in the Superboard ROM');
UPDATE entry SET container = 1 WHERE id = 550000;
UPDATE entry SET parent_id = 550000 WHERE layer_id = 550002 AND name LIKE 'USB %';
COMMIT;
