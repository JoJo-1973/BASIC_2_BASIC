-- =====================================================================
--  BASIC 2 BASIC - Altair BASIC (MITS / Micro-Soft, Intel 8080)
--  GENERATED FILE from data/altair.py: edit that file and regenerate.
-- =====================================================================

PRAGMA foreign_keys = ON;
BEGIN;

INSERT INTO machine (id, test_means, code, name, manufacturer, year, cpu, char_encoding, video_kind, video_graphics, video_provided, notes, evidence) VALUES (400001, 'EMULATOR', 'ALTAIR_8800', 'MITS Altair 8800', 'MITS', NULL, 'Intel 8080', 'ASCII', 'TELEPRINTER', 'TEXT_ONLY', 'EXPANSION', 'No video output of its own: input and output go through a Teletype ASR-33 (stated by the editor, 2026-11-29) on the 88-SIO serial board (88-2SIO in a patched copy of the tape). The tape is loaded with a boot loader entered from the front panel (readme [2]). Year of the machine not stated by the sources read (da verificare).', 'INFERRED');
INSERT INTO key_read_method (id, machine_id, code, text, notes, evidence) VALUES (403900, 400001, 'INPUT', 'INPUT', 'No INKEY$ or GET in either version; INP(port) could read the serial port but no source presents it as a way to read a key (da verificare).', 'INFERRED');
INSERT INTO source (id, title, author, publisher, year, kind, url, notes) VALUES (400001, 'Altair BASIC 1.0 - 8080 disassembly (BASIC_Ver_1-0.lst)', 'BASIC 2 BASIC, chat "Altair BASIC"', NULL, 2026, 'LISTING', NULL, 'Disassembly of the tape image [2], made with tools/8080/mklst.py (static trace, Intel mnemonics, hex and octal addresses). Label names are working names, not those of a MITS listing. Local copy: data/sources/altair/BASIC_Ver_1-0.lst.');
INSERT INTO source (id, title, author, publisher, year, kind, url, notes) VALUES (400002, 'Altair BASIC 1.0 paper tape image (BASIC Ver 1-0.tap) and readme (BASIC Ver 1-0.pdf)', 'Micro-Soft (software); image and readme by the archive''s curator (name not stated)', 'deramp.com', 1975, 'OTHER', NULL, 'Memory dump of 4480 bytes loaded at 0000H, after 27 NUL bytes and the sync byte 6AH. The archive''s curator patched it: cold-start jump restored, console I/O for the 88-SIO rev 1 (the original expects rev 0), [[ESC]] after {{BYTES FREE}} replaced by NUL (readme). A second patched copy for the 88-2SIO differs in 24 bytes, all for the serial board. Local copies in data/sources/altair/ (amateur source). Year: that of the software; the dates of the image file and of the readme are not stated (the PDF metadata says 2018) (da verificare).');
INSERT INTO source (id, title, author, publisher, year, kind, url, notes) VALUES (400003, 'Altair BASIC 1.0 - memory layout (BASIC_Ver_1-0_memory_map.md)', 'BASIC 2 BASIC, chat "Altair BASIC"', NULL, 2026, 'OTHER', NULL, 'Memory map, number format, error codes, stack frames and language features read from the disassembly [1]. Local copy: data/sources/altair/BASIC_Ver_1-0_memory_map.md.');
INSERT INTO source (id, title, author, publisher, year, kind, url, notes) VALUES (400004, 'Teletype Model 33', NULL, 'Wikipedia', NULL, 'WEB', 'https://en.wikipedia.org/wiki/Teletype_Model_33', 'Typewheel of 64 characters; the keyboard sends 7-bit ASCII but only its upper-case subset: no lower case, no ` { | } ~. Same source as in data/dartmouth.py. Consulted, no fact cites it: the ASR-33 rows of Altair are the shared module''s (Dartmouth''s block).');
INSERT INTO source (id, title, author, publisher, year, kind, url, notes) VALUES (400005, '33 Keyboard: general description and principles of operation (Section 574-121-100TC, issue 4, June 1974)', NULL, 'Teletype Corporation', 1974, 'MANUAL', NULL, 'Local copy: data/sources/dartmouth/574-121-100TC - Keyboard Operation.pdf (read by the database chat for data/dartmouth.py; the ASR-33 rows here are copied from there).');
INSERT INTO source (id, title, author, publisher, year, kind, url, notes) VALUES (400006, 'Altair 8K BASIC 2.0 - 8080 disassembly (BASIC_8K_Ver_2-0.lst)', 'BASIC 2 BASIC, chat "Altair BASIC"', NULL, 2026, 'LISTING', NULL, 'Disassembly of the tape image [7], made with tools/8080/mklst20.py (reproducible). Label and RAM names are working names. Local copy: data/sources/altair/BASIC_8K_Ver_2-0.lst.');
INSERT INTO source (id, title, author, publisher, year, kind, url, notes) VALUES (400007, 'Altair 8K BASIC 2.0 paper tape image (8K BASIC Ver 2-0.tap) and readme (8K BASIC Ver 2-0.txt)', 'Micro-Soft (software); tape image provided by Dave Williams', 'deramp.com', 1975, 'OTHER', NULL, 'MITS checksum format: leader, checksum loader, 26 records (all checksums correct), image 0000H-1947H. Tape of Dave Williams. Supports the 88-SIO (rev 0 or 1) and the 88-ACR, not the 88-2SIO (readme). Amateur source. Year: that of the software; the date of the image file is not stated (da verificare).');
INSERT INTO source (id, title, author, publisher, year, kind, url, notes) VALUES (400008, 'Altair 8K BASIC 2.0 - memory layout and language (BASIC_8K_Ver_2-0_memory_map.md)', 'BASIC 2 BASIC, chat "Altair BASIC"', NULL, 2026, 'OTHER', NULL, 'Memory map, strings, stack frames, errors and features read from the disassembly [6].');
INSERT INTO source (id, title, author, publisher, year, kind, url, notes) VALUES (400009, 'MITS Altair BASIC Reference Manual (1975)', 'MITS', 'MITS, Inc.', 1975, 'MANUAL', NULL, 'Scanned manual of the 4K, 8K and Extended versions of 1975, with an errata sheet. Local copy: data/sources/altair/BASIC Manual 75.pdf (md5 f6eacb141912a5302c812b26d486c76a). It names the keys CONTROL/C and CONTROL/O (printed page 42). Whether its 8K text is that of the 8K 2.0 of the tape is da verificare: its break message differs from that of the listing.');
INSERT INTO hardware_module (id, code, name, kind, hardware_id, description, evidence, notes) VALUES (400001, 'ALTAIR_88_SIO', 'MITS 88-SIO Serial Interface Board', 'CARD', NULL, 'Serial interface board that connects the console terminal to the Altair 8800. Altair BASIC 1.0 talks to it through one status port and one data port, and its ready flags are active low. 8K BASIC 2.0 reads the front-panel switches at start-up to choose between those flags and active-high ones. The readme mentions two revisions of the board (rev 0 and rev 1); which setting matches which revision is not stated by the code.', 'INFERRED', 'Read from the disassemblies of 1.0 [3] and 8K 2.0 [8]. The 1.0 tape of the archive is patched for rev 1 by its curator [2].');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (430001, 'hardware_module', 400001, 400003, NULL, NULL);
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (430002, 'hardware_module', 400001, 400008, NULL, NULL);
INSERT INTO hardware_module (id, code, name, kind, hardware_id, description, evidence, notes) VALUES (400002, 'ALTAIR_88_2SIO', 'MITS 88-2SIO Dual Serial Interface Board', 'CARD', NULL, 'Dual serial interface board built around the 6850 ACIA. The variant of the Altair BASIC 1.0 tape made for it uses the first port as the console, with active-high ready flags, and sets the 6850 up at cold start.', 'INFERRED', 'Read from the memory map of 1.0 [3]. The 2SIO tape is a variant of the archive''s curator, not a MITS version [2]; the readme of the 8K 2.0 tape says that version does not support the 88-2SIO [7].');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (430003, 'hardware_module', 400002, 400003, NULL, NULL);
INSERT INTO machine_hardware_module (machine_id, hardware_module_id, connection, port, slot, connects_to_id, notes, evidence) VALUES (400001, 400001, 'BUS', 'S-100 bus', NULL, NULL, NULL, 'INFERRED');
INSERT INTO machine_hardware_module (machine_id, hardware_module_id, connection, port, slot, connects_to_id, notes, evidence) VALUES (400001, 400002, 'BUS', 'S-100 bus', NULL, NULL, NULL, 'INFERRED');
INSERT INTO machine_hardware_module (machine_id, hardware_module_id, connection, port, slot, connects_to_id, notes, evidence) VALUES (400001, 290002, 'PORT', 'Teletype line', NULL, NULL, 'Console of the Altair 8800 through a serial board.', 'INFERRED');
INSERT INTO key_position_evidence (machine_id, evidence, notes) VALUES (400001, 'DIAGRAM', 'A typical alphanumeric keyboard of the Teletype 33: the drawing of four rows and the space bar (layout_x, layout_y, layout_width, units of one key, quarter steps), measured on the centres of the key circles; approximate.');
INSERT INTO fact_source (id, table_name, row_key, source_id, page, location) VALUES (408002, 'key_position_evidence', '400001', 400005, '12', 'Fig. 12');
INSERT INTO layer (id, code, name, kind, year, control_name_fallback, notes) VALUES (400001, 'ALTAIR_BASIC_1_0_core', 'Altair BASIC 1.0', 'CORE', 1975, 'ASCII_ABBREVIATION', 'The first BASIC of the Altair 8800: numbers only, ON...GOTO, one-dimensional arrays.');
INSERT INTO layer (id, code, name, kind, year, control_name_fallback, notes) VALUES (400002, 'ALTAIR_BASIC_2_0_8K_layer', 'Altair BASIC 2.0 (8K)', 'LAYER', 1975, 'ASCII_ABBREVIATION', 'Adds strings, DEF FN, multi-dimensional arrays and ON...GOSUB; the tokens are renumbered.');
INSERT INTO dialect (id, code, name, version, description, author, year, notes) VALUES (400001, 'ALTAIR_BASIC_1_0', 'Altair BASIC', '1.0', 'The first BASIC of the MITS Altair 8800, 1975: numbers only (no strings), one-dimensional arrays and ON...GOTO as the only computed jump.', 'Micro-Soft (Bill Gates, Paul Allen, Monte Davidoff)', 1975, 'The first BASIC for the Altair, announced in the April 1975 issue of "Computer Notes" (readme [2]); start-up banner {{8080 BASIC VER 1.0}} [1]. Prompt {{READY}}, SCRATCH instead of NEW. Numbers only (no string variables), own floating-point format (not MBF). Authors as in the taxonomy node Altair BASIC; for 1.0 in particular they are not stated by the sources read.');
INSERT INTO dialect_layer (dialect_id, layer_id, position) VALUES (400001, 400001, 1);
INSERT INTO machine_dialect (machine_id, dialect_id, medium, is_default, notes, evidence) VALUES (400001, 400001, 'TAPE', 1, 'Paper tape, a raw memory dump without checksum loader (readme [2]).', 'MANUAL');
INSERT INTO dialect (id, code, name, version, description, author, year, notes) VALUES (400002, 'ALTAIR_BASIC_2_0_8K', 'Altair BASIC', '2.0 (8K)', 'The 8K BASIC of the MITS Altair 8800, 1975: adds strings, DEF FN, multi-dimensional arrays and ON...GOSUB to the first version.', 'Micro-Soft (Bill Gates, Paul Allen, Monte Davidoff)', 1975, 'Banner {{ALTAIR BASIC VERSION 2.0 [EIGHT-K VERSION]}}; the authors are named in the copyright text printed when `A` is the answer to {{MEMORY SIZE}} [6]. Year from the taxonomy node Altair BASIC (Wikipedia: version 2.0, 4K and 8K, released on 1 July 1975). Prompt {{OK}}, strings, DEF FN, multi-dimensional arrays; the 4K version of 2.0 is not entered (no tape).');
INSERT INTO dialect_layer (dialect_id, layer_id, position) VALUES (400002, 400001, 1);
INSERT INTO dialect_layer (dialect_id, layer_id, position) VALUES (400002, 400002, 2);
INSERT INTO machine_dialect (machine_id, dialect_id, medium, is_default, notes, evidence) VALUES (400001, 400002, 'TAPE', 1, 'Paper tape in the MITS checksum format, loaded by the bootstrap and the checksum loader; the readme also mentions the 88-ACR cassette interface [7].', 'MANUAL');

-- ================= layer ALTAIR_BASIC_1_0_core
INSERT INTO character_code (id, layer_id, code, evidence, kind, unused_behaviour, notes) VALUES (401000, 400001, 0, 'INFERRED', 'UNUSED', 'OTHER', 'The line editor ignores the codes 00H-0FH: echoed, not stored.');
INSERT INTO character_code (id, layer_id, code, evidence, kind, unused_behaviour, notes) VALUES (401001, 400001, 1, 'INFERRED', 'UNUSED', 'OTHER', 'The line editor ignores the codes 00H-0FH: echoed, not stored.');
INSERT INTO character_code (id, layer_id, code, evidence, kind, unused_behaviour, notes) VALUES (401002, 400001, 2, 'INFERRED', 'UNUSED', 'OTHER', 'The line editor ignores the codes 00H-0FH: echoed, not stored.');
INSERT INTO character_code (id, layer_id, code, evidence, kind, unused_behaviour, notes) VALUES (401003, 400001, 3, 'INFERRED', 'UNUSED', 'OTHER', 'The line editor ignores the codes 00H-0FH: echoed, not stored.');
INSERT INTO character_code (id, layer_id, code, evidence, kind, unused_behaviour, notes) VALUES (401004, 400001, 4, 'INFERRED', 'UNUSED', 'OTHER', 'The line editor ignores the codes 00H-0FH: echoed, not stored.');
INSERT INTO character_code (id, layer_id, code, evidence, kind, unused_behaviour, notes) VALUES (401005, 400001, 5, 'INFERRED', 'UNUSED', 'OTHER', 'The line editor ignores the codes 00H-0FH: echoed, not stored.');
INSERT INTO character_code (id, layer_id, code, evidence, kind, unused_behaviour, notes) VALUES (401006, 400001, 6, 'INFERRED', 'UNUSED', 'OTHER', 'The line editor ignores the codes 00H-0FH: echoed, not stored.');
INSERT INTO character_code (id, layer_id, code, evidence, kind, unused_behaviour, notes) VALUES (401007, 400001, 7, 'INFERRED', 'UNUSED', 'OTHER', 'The line editor ignores the codes 00H-0FH: echoed, not stored.');
INSERT INTO character_code (id, layer_id, code, evidence, kind, unused_behaviour, notes) VALUES (401008, 400001, 8, 'INFERRED', 'UNUSED', 'OTHER', 'The line editor ignores the codes 00H-0FH: echoed, not stored.');
INSERT INTO character_code (id, layer_id, code, evidence, kind, unused_behaviour, notes) VALUES (401009, 400001, 9, 'INFERRED', 'UNUSED', 'OTHER', 'The line editor ignores the codes 00H-0FH: echoed, not stored.');
INSERT INTO character_code (id, layer_id, code, evidence, kind, unused_behaviour, notes) VALUES (401010, 400001, 10, 'INFERRED', 'UNUSED', 'OTHER', 'The line editor ignores the codes 00H-0FH: echoed, not stored. Sent after every CR.');
INSERT INTO character_code (id, layer_id, code, evidence, kind, unused_behaviour, notes) VALUES (401011, 400001, 11, 'INFERRED', 'UNUSED', 'OTHER', 'The line editor ignores the codes 00H-0FH: echoed, not stored.');
INSERT INTO character_code (id, layer_id, code, evidence, kind, unused_behaviour, notes) VALUES (401012, 400001, 12, 'INFERRED', 'UNUSED', 'OTHER', 'The line editor ignores the codes 00H-0FH: echoed, not stored.');
INSERT INTO character_code (id, layer_id, code, evidence, kind, action, notes) VALUES (401013, 400001, 13, 'INFERRED', 'CONTROL', 'Ends the input line', 'BASIC answers with a line feed. On output every new line is CR followed by LF, and the column counter is reset.');
INSERT INTO character_code (id, layer_id, code, evidence, kind, unused_behaviour, notes) VALUES (401014, 400001, 14, 'INFERRED', 'UNUSED', 'OTHER', 'The line editor ignores the codes 00H-0FH: echoed, not stored.');
INSERT INTO character_code (id, layer_id, code, evidence, kind, unused_behaviour, notes) VALUES (401015, 400001, 15, 'INFERRED', 'UNUSED', 'OTHER', 'The line editor ignores the codes 00H-0FH: echoed, not stored.');
INSERT INTO character_code (id, layer_id, code, evidence, kind, screen_code, action, notes) VALUES (401064, 400001, 64, 'INFERRED', 'PRINTABLE', 64, 'Cancels the line being typed', 'It cannot be stored in a line.');
INSERT INTO character_code (id, layer_id, code, evidence, kind, screen_code, action, notes) VALUES (401095, 400001, 95, 'INFERRED', 'PRINTABLE', 95, 'Deletes the last character typed', 'Echoed, so the ASR-33 prints a back arrow. It cannot be stored in a line.');
INSERT INTO key_code (id, layer_id, machine_id, key, modifier, code, is_modifier, evidence, is_special, decoded_by, notes, layout_x, layout_y, is_keycap) VALUES (403000, 400001, 400001, 'A', NULL, 65, 0, 'MANUAL', 0, 'HARDWARE', '[5] p. 12; Fig. 12', 1.25, 2, 1);
INSERT INTO key_code_read (key_code_id, method_id) VALUES (403000, 403900);
INSERT INTO key_code (id, layer_id, machine_id, key, modifier, code, is_modifier, evidence, is_special, decoded_by, notes, layout_x, layout_y) VALUES (403001, 400001, 400001, 'A', 'CTRL', 1, 0, 'MANUAL', 0, 'HARDWARE', '[5] p. 12; Fig. 12 [[CTRL]] + letter: control code 1. BASIC: ignored by the line editor (code below 10H).', 1.25, 2);
INSERT INTO key_code_read (key_code_id, method_id) VALUES (403001, 403900);
INSERT INTO key_code (id, layer_id, machine_id, key, modifier, code, is_modifier, evidence, is_special, decoded_by, notes, layout_x, layout_y, is_keycap) VALUES (403002, 400001, 400001, 'B', NULL, 66, 0, 'MANUAL', 0, 'HARDWARE', '[5] p. 12; Fig. 12', 5.75, 3, 1);
INSERT INTO key_code_read (key_code_id, method_id) VALUES (403002, 403900);
INSERT INTO key_code (id, layer_id, machine_id, key, modifier, code, is_modifier, evidence, is_special, decoded_by, notes, layout_x, layout_y) VALUES (403003, 400001, 400001, 'B', 'CTRL', 2, 0, 'MANUAL', 0, 'HARDWARE', '[5] p. 12; Fig. 12 [[CTRL]] + letter: control code 2. BASIC: ignored by the line editor (code below 10H).', 5.75, 3);
INSERT INTO key_code_read (key_code_id, method_id) VALUES (403003, 403900);
INSERT INTO key_code (id, layer_id, machine_id, key, modifier, code, is_modifier, evidence, is_special, decoded_by, notes, layout_x, layout_y, is_keycap) VALUES (403004, 400001, 400001, 'C', NULL, 67, 0, 'MANUAL', 0, 'HARDWARE', '[5] p. 12; Fig. 12', 3.75, 3, 1);
INSERT INTO key_code_read (key_code_id, method_id) VALUES (403004, 403900);
INSERT INTO key_code (id, layer_id, machine_id, key, modifier, code, is_modifier, evidence, is_special, decoded_by, notes, layout_x, layout_y) VALUES (403005, 400001, 400001, 'C', 'CTRL', 3, 0, 'MANUAL', 0, 'HARDWARE', '[5] p. 12; Fig. 12 [[CTRL]] + letter: control code 3. BASIC: ignored by the line editor (code below 10H).', 3.75, 3);
INSERT INTO key_code_read (key_code_id, method_id) VALUES (403005, 403900);
INSERT INTO key_code (id, layer_id, machine_id, key, modifier, code, is_modifier, evidence, is_special, decoded_by, notes, layout_x, layout_y, is_keycap) VALUES (403006, 400001, 400001, 'D', NULL, 68, 0, 'MANUAL', 0, 'HARDWARE', '[5] p. 12; Fig. 12', 3.25, 2, 1);
INSERT INTO key_code_read (key_code_id, method_id) VALUES (403006, 403900);
INSERT INTO key_code (id, layer_id, machine_id, key, modifier, code, is_modifier, evidence, is_special, decoded_by, notes, layout_x, layout_y) VALUES (403007, 400001, 400001, 'D', 'CTRL', 4, 0, 'MANUAL', 0, 'HARDWARE', '[5] p. 12; Fig. 12 [[CTRL]] + letter: control code 4. BASIC: ignored by the line editor (code below 10H).', 3.25, 2);
INSERT INTO key_code_read (key_code_id, method_id) VALUES (403007, 403900);
INSERT INTO key_code (id, layer_id, machine_id, key, modifier, code, is_modifier, evidence, is_special, decoded_by, notes, layout_x, layout_y, is_keycap) VALUES (403008, 400001, 400001, 'E', NULL, 69, 0, 'MANUAL', 0, 'HARDWARE', '[5] p. 12; Fig. 12', 3.0, 1, 1);
INSERT INTO key_code_read (key_code_id, method_id) VALUES (403008, 403900);
INSERT INTO key_code (id, layer_id, machine_id, key, modifier, code, is_modifier, evidence, is_special, decoded_by, notes, layout_x, layout_y) VALUES (403009, 400001, 400001, 'E', 'CTRL', 5, 0, 'MANUAL', 0, 'HARDWARE', '[5] p. 12; Fig. 12 [[CTRL]] + letter: control code 5. BASIC: ignored by the line editor (code below 10H).', 3.0, 1);
INSERT INTO key_code_read (key_code_id, method_id) VALUES (403009, 403900);
INSERT INTO key_code (id, layer_id, machine_id, key, modifier, code, is_modifier, evidence, is_special, decoded_by, notes, layout_x, layout_y, is_keycap) VALUES (403010, 400001, 400001, 'F', NULL, 70, 0, 'MANUAL', 0, 'HARDWARE', '[5] p. 12; Fig. 12', 4.25, 2, 1);
INSERT INTO key_code_read (key_code_id, method_id) VALUES (403010, 403900);
INSERT INTO key_code (id, layer_id, machine_id, key, modifier, code, is_modifier, evidence, is_special, decoded_by, notes, layout_x, layout_y) VALUES (403011, 400001, 400001, 'F', 'CTRL', 6, 0, 'MANUAL', 0, 'HARDWARE', '[5] p. 12; Fig. 12 [[CTRL]] + letter: control code 6. BASIC: ignored by the line editor (code below 10H).', 4.25, 2);
INSERT INTO key_code_read (key_code_id, method_id) VALUES (403011, 403900);
INSERT INTO key_code (id, layer_id, machine_id, key, modifier, code, is_modifier, evidence, is_special, decoded_by, notes, layout_x, layout_y, is_keycap) VALUES (403012, 400001, 400001, 'G', NULL, 71, 0, 'MANUAL', 0, 'HARDWARE', '[5] p. 12; Fig. 12', 5.25, 2, 1);
INSERT INTO key_code_read (key_code_id, method_id) VALUES (403012, 403900);
INSERT INTO key_code (id, layer_id, machine_id, key, modifier, code, is_modifier, evidence, is_special, decoded_by, notes, layout_x, layout_y) VALUES (403013, 400001, 400001, 'G', 'CTRL', 7, 0, 'MANUAL', 0, 'HARDWARE', '[5] p. 12; Fig. 12 [[CTRL]] + letter: control code 7. BASIC: ignored by the line editor (code below 10H).', 5.25, 2);
INSERT INTO key_code_read (key_code_id, method_id) VALUES (403013, 403900);
INSERT INTO key_code (id, layer_id, machine_id, key, modifier, code, is_modifier, evidence, is_special, decoded_by, notes, layout_x, layout_y, is_keycap) VALUES (403014, 400001, 400001, 'H', NULL, 72, 0, 'MANUAL', 0, 'HARDWARE', '[5] p. 12; Fig. 12', 6.25, 2, 1);
INSERT INTO key_code_read (key_code_id, method_id) VALUES (403014, 403900);
INSERT INTO key_code (id, layer_id, machine_id, key, modifier, code, is_modifier, evidence, is_special, decoded_by, notes, layout_x, layout_y) VALUES (403015, 400001, 400001, 'H', 'CTRL', 8, 0, 'MANUAL', 0, 'HARDWARE', '[5] p. 12; Fig. 12 [[CTRL]] + letter: control code 8. BASIC: ignored by the line editor (code below 10H).', 6.25, 2);
INSERT INTO key_code_read (key_code_id, method_id) VALUES (403015, 403900);
INSERT INTO key_code (id, layer_id, machine_id, key, modifier, code, is_modifier, evidence, is_special, decoded_by, notes, layout_x, layout_y, is_keycap) VALUES (403016, 400001, 400001, 'I', NULL, 73, 0, 'MANUAL', 0, 'HARDWARE', '[5] p. 12; Fig. 12', 8.0, 1, 1);
INSERT INTO key_code_read (key_code_id, method_id) VALUES (403016, 403900);
INSERT INTO key_code (id, layer_id, machine_id, key, modifier, code, is_modifier, evidence, is_special, decoded_by, notes, layout_x, layout_y) VALUES (403017, 400001, 400001, 'I', 'CTRL', 9, 0, 'MANUAL', 0, 'HARDWARE', '[5] p. 12; Fig. 12 [[CTRL]] + letter: control code 9. BASIC: ignored by the line editor (code below 10H).', 8.0, 1);
INSERT INTO key_code_read (key_code_id, method_id) VALUES (403017, 403900);
INSERT INTO key_code (id, layer_id, machine_id, key, modifier, code, is_modifier, evidence, is_special, decoded_by, notes, layout_x, layout_y, is_keycap) VALUES (403018, 400001, 400001, 'J', NULL, 74, 0, 'MANUAL', 0, 'HARDWARE', '[5] p. 12; Fig. 12', 7.25, 2, 1);
INSERT INTO key_code_read (key_code_id, method_id) VALUES (403018, 403900);
INSERT INTO key_code (id, layer_id, machine_id, key, modifier, code, is_modifier, evidence, is_special, decoded_by, notes, layout_x, layout_y) VALUES (403019, 400001, 400001, 'J', 'CTRL', 10, 0, 'MANUAL', 0, 'HARDWARE', '[5] p. 12; Fig. 12 [[CTRL]] + letter: control code 10. BASIC: ignored by the line editor (code below 10H).', 7.25, 2);
INSERT INTO key_code_read (key_code_id, method_id) VALUES (403019, 403900);
INSERT INTO key_code (id, layer_id, machine_id, key, modifier, code, is_modifier, evidence, is_special, decoded_by, notes, layout_x, layout_y, is_keycap) VALUES (403020, 400001, 400001, 'K', NULL, 75, 0, 'MANUAL', 0, 'HARDWARE', '[5] p. 12; Fig. 12', 8.25, 2, 1);
INSERT INTO key_code_read (key_code_id, method_id) VALUES (403020, 403900);
INSERT INTO key_code (id, layer_id, machine_id, key, modifier, code, is_modifier, evidence, is_special, decoded_by, notes, layout_x, layout_y) VALUES (403021, 400001, 400001, 'K', 'CTRL', 11, 0, 'MANUAL', 0, 'HARDWARE', '[5] p. 12; Fig. 12 [[CTRL]] + letter: control code 11. BASIC: ignored by the line editor (code below 10H).', 8.25, 2);
INSERT INTO key_code_read (key_code_id, method_id) VALUES (403021, 403900);
INSERT INTO key_code (id, layer_id, machine_id, key, modifier, code, is_modifier, evidence, is_special, decoded_by, notes, layout_x, layout_y) VALUES (403022, 400001, 400001, 'K', 'SHIFT', 91, 0, 'MANUAL', 0, 'HARDWARE', '[5] p. 12; Fig. 12 [[SHIFT]] + [[K]] gives the character printed above the key.', 8.25, 2);
INSERT INTO key_code_read (key_code_id, method_id) VALUES (403022, 403900);
INSERT INTO key_code (id, layer_id, machine_id, key, modifier, code, is_modifier, evidence, is_special, decoded_by, notes, layout_x, layout_y) VALUES (403023, 400001, 400001, 'K', 'SHIFT + CTRL', 27, 0, 'MANUAL', 0, 'HARDWARE', '[5] p. 12; Fig. 12 Note 7: [[SHIFT]] + [[CTRL]] + [[K]].', 8.25, 2);
INSERT INTO key_code_read (key_code_id, method_id) VALUES (403023, 403900);
INSERT INTO key_code (id, layer_id, machine_id, key, modifier, code, is_modifier, evidence, is_special, decoded_by, notes, layout_x, layout_y, is_keycap) VALUES (403024, 400001, 400001, 'L', NULL, 76, 0, 'MANUAL', 0, 'HARDWARE', '[5] p. 12; Fig. 12', 9.25, 2, 1);
INSERT INTO key_code_read (key_code_id, method_id) VALUES (403024, 403900);
INSERT INTO key_code (id, layer_id, machine_id, key, modifier, code, is_modifier, evidence, is_special, decoded_by, notes, layout_x, layout_y) VALUES (403025, 400001, 400001, 'L', 'CTRL', 12, 0, 'MANUAL', 0, 'HARDWARE', '[5] p. 12; Fig. 12 [[CTRL]] + letter: control code 12. BASIC: ignored by the line editor (code below 10H).', 9.25, 2);
INSERT INTO key_code_read (key_code_id, method_id) VALUES (403025, 403900);
INSERT INTO key_code (id, layer_id, machine_id, key, modifier, code, is_modifier, evidence, is_special, decoded_by, notes, layout_x, layout_y) VALUES (403026, 400001, 400001, 'L', 'SHIFT', 92, 0, 'MANUAL', 0, 'HARDWARE', '[5] p. 12; Fig. 12 [[SHIFT]] + [[L]] gives the character printed above the key.', 9.25, 2);
INSERT INTO key_code_read (key_code_id, method_id) VALUES (403026, 403900);
INSERT INTO key_code (id, layer_id, machine_id, key, modifier, code, is_modifier, evidence, is_special, decoded_by, notes, layout_x, layout_y) VALUES (403027, 400001, 400001, 'L', 'SHIFT + CTRL', 28, 0, 'MANUAL', 0, 'HARDWARE', '[5] p. 12; Fig. 12 Note 7: [[SHIFT]] + [[CTRL]] + [[L]].', 9.25, 2);
INSERT INTO key_code_read (key_code_id, method_id) VALUES (403027, 403900);
INSERT INTO key_code (id, layer_id, machine_id, key, modifier, code, is_modifier, evidence, is_special, decoded_by, notes, layout_x, layout_y, is_keycap) VALUES (403028, 400001, 400001, 'M', NULL, 77, 0, 'MANUAL', 0, 'HARDWARE', '[5] p. 12; Fig. 12', 7.75, 3, 1);
INSERT INTO key_code_read (key_code_id, method_id) VALUES (403028, 403900);
INSERT INTO key_code (id, layer_id, machine_id, key, modifier, code, is_modifier, evidence, is_special, decoded_by, notes, layout_x, layout_y) VALUES (403029, 400001, 400001, 'M', 'CTRL', 13, 0, 'MANUAL', 0, 'HARDWARE', '[5] p. 12; Fig. 12 [[CTRL]] + letter: control code 13. BASIC: ends the input line.', 7.75, 3);
INSERT INTO key_code_read (key_code_id, method_id) VALUES (403029, 403900);
INSERT INTO key_code (id, layer_id, machine_id, key, modifier, code, is_modifier, evidence, is_special, decoded_by, notes, layout_x, layout_y) VALUES (403030, 400001, 400001, 'M', 'SHIFT', 93, 0, 'MANUAL', 0, 'HARDWARE', '[5] p. 12; Fig. 12 [[SHIFT]] + [[M]] gives the character printed above the key.', 7.75, 3);
INSERT INTO key_code_read (key_code_id, method_id) VALUES (403030, 403900);
INSERT INTO key_code (id, layer_id, machine_id, key, modifier, code, is_modifier, evidence, is_special, decoded_by, notes, layout_x, layout_y) VALUES (403031, 400001, 400001, 'M', 'SHIFT + CTRL', 29, 0, 'MANUAL', 0, 'HARDWARE', '[5] p. 12; Fig. 12 Note 7: [[SHIFT]] + [[CTRL]] + [[M]].', 7.75, 3);
INSERT INTO key_code_read (key_code_id, method_id) VALUES (403031, 403900);
INSERT INTO key_code (id, layer_id, machine_id, key, modifier, code, is_modifier, evidence, is_special, decoded_by, notes, layout_x, layout_y, is_keycap) VALUES (403032, 400001, 400001, 'N', NULL, 78, 0, 'MANUAL', 0, 'HARDWARE', '[5] p. 12; Fig. 12', 6.75, 3, 1);
INSERT INTO key_code_read (key_code_id, method_id) VALUES (403032, 403900);
INSERT INTO key_code (id, layer_id, machine_id, key, modifier, code, is_modifier, evidence, is_special, decoded_by, notes, layout_x, layout_y) VALUES (403033, 400001, 400001, 'N', 'CTRL', 14, 0, 'MANUAL', 0, 'HARDWARE', '[5] p. 12; Fig. 12 [[CTRL]] + letter: control code 14. BASIC: ignored by the line editor (code below 10H).', 6.75, 3);
INSERT INTO key_code_read (key_code_id, method_id) VALUES (403033, 403900);
INSERT INTO key_code (id, layer_id, machine_id, key, modifier, code, is_modifier, evidence, is_special, decoded_by, notes, layout_x, layout_y) VALUES (403034, 400001, 400001, 'N', 'SHIFT', 94, 0, 'MANUAL', 0, 'HARDWARE', '[5] p. 12; Fig. 12 [[SHIFT]] + [[N]] gives the character printed above the key.', 6.75, 3);
INSERT INTO key_code_read (key_code_id, method_id) VALUES (403034, 403900);
INSERT INTO key_code (id, layer_id, machine_id, key, modifier, code, is_modifier, evidence, is_special, decoded_by, notes, layout_x, layout_y) VALUES (403035, 400001, 400001, 'N', 'SHIFT + CTRL', 30, 0, 'MANUAL', 0, 'HARDWARE', '[5] p. 12; Fig. 12 Note 7: [[SHIFT]] + [[CTRL]] + [[N]].', 6.75, 3);
INSERT INTO key_code_read (key_code_id, method_id) VALUES (403035, 403900);
INSERT INTO key_code (id, layer_id, machine_id, key, modifier, code, is_modifier, evidence, is_special, decoded_by, notes, layout_x, layout_y, is_keycap) VALUES (403036, 400001, 400001, 'O', NULL, 79, 0, 'MANUAL', 0, 'HARDWARE', '[5] p. 12; Fig. 12', 9.0, 1, 1);
INSERT INTO key_code_read (key_code_id, method_id) VALUES (403036, 403900);
INSERT INTO key_code (id, layer_id, machine_id, key, modifier, code, is_modifier, evidence, is_special, decoded_by, notes, layout_x, layout_y) VALUES (403037, 400001, 400001, 'O', 'CTRL', 15, 0, 'MANUAL', 0, 'HARDWARE', '[5] p. 12; Fig. 12 [[CTRL]] + letter: control code 15. BASIC: ignored by the line editor (code below 10H).', 9.0, 1);
INSERT INTO key_code_read (key_code_id, method_id) VALUES (403037, 403900);
INSERT INTO key_code (id, layer_id, machine_id, key, modifier, code, is_modifier, evidence, is_special, decoded_by, notes, layout_x, layout_y) VALUES (403038, 400001, 400001, 'O', 'SHIFT', 95, 0, 'MANUAL', 0, 'HARDWARE', '[5] p. 12; Fig. 12 [[SHIFT]] + [[O]] gives the character printed above the key. BASIC: deletes the last character typed.', 9.0, 1);
INSERT INTO key_code_read (key_code_id, method_id) VALUES (403038, 403900);
INSERT INTO key_code (id, layer_id, machine_id, key, modifier, code, is_modifier, evidence, is_special, decoded_by, notes, layout_x, layout_y) VALUES (403039, 400001, 400001, 'O', 'SHIFT + CTRL', 31, 0, 'MANUAL', 0, 'HARDWARE', '[5] p. 12; Fig. 12 Note 7: [[SHIFT]] + [[CTRL]] + [[O]].', 9.0, 1);
INSERT INTO key_code_read (key_code_id, method_id) VALUES (403039, 403900);
INSERT INTO key_code (id, layer_id, machine_id, key, modifier, code, is_modifier, evidence, is_special, decoded_by, notes, layout_x, layout_y, is_keycap) VALUES (403040, 400001, 400001, 'P', NULL, 80, 0, 'MANUAL', 0, 'HARDWARE', '[5] p. 12; Fig. 12', 10.0, 1, 1);
INSERT INTO key_code_read (key_code_id, method_id) VALUES (403040, 403900);
INSERT INTO key_code (id, layer_id, machine_id, key, modifier, code, is_modifier, evidence, is_special, decoded_by, notes, layout_x, layout_y) VALUES (403041, 400001, 400001, 'P', 'CTRL', 16, 0, 'MANUAL', 0, 'HARDWARE', '[5] p. 12; Fig. 12 [[CTRL]] + letter: control code 16.', 10.0, 1);
INSERT INTO key_code_read (key_code_id, method_id) VALUES (403041, 403900);
INSERT INTO key_code (id, layer_id, machine_id, key, modifier, code, is_modifier, evidence, is_special, decoded_by, notes, layout_x, layout_y) VALUES (403042, 400001, 400001, 'P', 'SHIFT', 64, 0, 'MANUAL', 0, 'HARDWARE', '[5] p. 12; Fig. 12 [[SHIFT]] + [[P]] gives the character printed above the key. BASIC: cancels the line being typed.', 10.0, 1);
INSERT INTO key_code_read (key_code_id, method_id) VALUES (403042, 403900);
INSERT INTO key_code (id, layer_id, machine_id, key, modifier, code, is_modifier, evidence, is_special, decoded_by, notes, layout_x, layout_y) VALUES (403043, 400001, 400001, 'P', 'SHIFT + CTRL', 0, 0, 'MANUAL', 0, 'HARDWARE', '[5] p. 12; Fig. 12 Note 7: [[SHIFT]] + [[CTRL]] + [[P]]. BASIC: ignored by the line editor (code below 10H).', 10.0, 1);
INSERT INTO key_code_read (key_code_id, method_id) VALUES (403043, 403900);
INSERT INTO key_code (id, layer_id, machine_id, key, modifier, code, is_modifier, evidence, is_special, decoded_by, notes, layout_x, layout_y, is_keycap) VALUES (403044, 400001, 400001, 'Q', NULL, 81, 0, 'MANUAL', 0, 'HARDWARE', '[5] p. 12; Fig. 12', 1.0, 1, 1);
INSERT INTO key_code_read (key_code_id, method_id) VALUES (403044, 403900);
INSERT INTO key_code (id, layer_id, machine_id, key, modifier, code, is_modifier, evidence, is_special, decoded_by, notes, layout_x, layout_y) VALUES (403045, 400001, 400001, 'Q', 'CTRL', 17, 0, 'MANUAL', 0, 'HARDWARE', '[5] p. 12; Fig. 12 [[CTRL]] + letter: control code 17.', 1.0, 1);
INSERT INTO key_code_read (key_code_id, method_id) VALUES (403045, 403900);
INSERT INTO key_code (id, layer_id, machine_id, key, modifier, code, is_modifier, evidence, is_special, decoded_by, notes, layout_x, layout_y, is_keycap) VALUES (403046, 400001, 400001, 'R', NULL, 82, 0, 'MANUAL', 0, 'HARDWARE', '[5] p. 12; Fig. 12', 4.0, 1, 1);
INSERT INTO key_code_read (key_code_id, method_id) VALUES (403046, 403900);
INSERT INTO key_code (id, layer_id, machine_id, key, modifier, code, is_modifier, evidence, is_special, decoded_by, notes, layout_x, layout_y) VALUES (403047, 400001, 400001, 'R', 'CTRL', 18, 0, 'MANUAL', 0, 'HARDWARE', '[5] p. 12; Fig. 12 [[CTRL]] + letter: control code 18.', 4.0, 1);
INSERT INTO key_code_read (key_code_id, method_id) VALUES (403047, 403900);
INSERT INTO key_code (id, layer_id, machine_id, key, modifier, code, is_modifier, evidence, is_special, decoded_by, notes, layout_x, layout_y, is_keycap) VALUES (403048, 400001, 400001, 'S', NULL, 83, 0, 'MANUAL', 0, 'HARDWARE', '[5] p. 12; Fig. 12', 2.25, 2, 1);
INSERT INTO key_code_read (key_code_id, method_id) VALUES (403048, 403900);
INSERT INTO key_code (id, layer_id, machine_id, key, modifier, code, is_modifier, evidence, is_special, decoded_by, notes, layout_x, layout_y) VALUES (403049, 400001, 400001, 'S', 'CTRL', 19, 0, 'MANUAL', 0, 'HARDWARE', '[5] p. 12; Fig. 12 [[CTRL]] + letter: control code 19.', 2.25, 2);
INSERT INTO key_code_read (key_code_id, method_id) VALUES (403049, 403900);
INSERT INTO key_code (id, layer_id, machine_id, key, modifier, code, is_modifier, evidence, is_special, decoded_by, notes, layout_x, layout_y, is_keycap) VALUES (403050, 400001, 400001, 'T', NULL, 84, 0, 'MANUAL', 0, 'HARDWARE', '[5] p. 12; Fig. 12', 5.0, 1, 1);
INSERT INTO key_code_read (key_code_id, method_id) VALUES (403050, 403900);
INSERT INTO key_code (id, layer_id, machine_id, key, modifier, code, is_modifier, evidence, is_special, decoded_by, notes, layout_x, layout_y) VALUES (403051, 400001, 400001, 'T', 'CTRL', 20, 0, 'MANUAL', 0, 'HARDWARE', '[5] p. 12; Fig. 12 [[CTRL]] + letter: control code 20.', 5.0, 1);
INSERT INTO key_code_read (key_code_id, method_id) VALUES (403051, 403900);
INSERT INTO key_code (id, layer_id, machine_id, key, modifier, code, is_modifier, evidence, is_special, decoded_by, notes, layout_x, layout_y, is_keycap) VALUES (403052, 400001, 400001, 'U', NULL, 85, 0, 'MANUAL', 0, 'HARDWARE', '[5] p. 12; Fig. 12', 7.0, 1, 1);
INSERT INTO key_code_read (key_code_id, method_id) VALUES (403052, 403900);
INSERT INTO key_code (id, layer_id, machine_id, key, modifier, code, is_modifier, evidence, is_special, decoded_by, notes, layout_x, layout_y) VALUES (403053, 400001, 400001, 'U', 'CTRL', 21, 0, 'MANUAL', 0, 'HARDWARE', '[5] p. 12; Fig. 12 [[CTRL]] + letter: control code 21.', 7.0, 1);
INSERT INTO key_code_read (key_code_id, method_id) VALUES (403053, 403900);
INSERT INTO key_code (id, layer_id, machine_id, key, modifier, code, is_modifier, evidence, is_special, decoded_by, notes, layout_x, layout_y, is_keycap) VALUES (403054, 400001, 400001, 'V', NULL, 86, 0, 'MANUAL', 0, 'HARDWARE', '[5] p. 12; Fig. 12', 4.75, 3, 1);
INSERT INTO key_code_read (key_code_id, method_id) VALUES (403054, 403900);
INSERT INTO key_code (id, layer_id, machine_id, key, modifier, code, is_modifier, evidence, is_special, decoded_by, notes, layout_x, layout_y) VALUES (403055, 400001, 400001, 'V', 'CTRL', 22, 0, 'MANUAL', 0, 'HARDWARE', '[5] p. 12; Fig. 12 [[CTRL]] + letter: control code 22.', 4.75, 3);
INSERT INTO key_code_read (key_code_id, method_id) VALUES (403055, 403900);
INSERT INTO key_code (id, layer_id, machine_id, key, modifier, code, is_modifier, evidence, is_special, decoded_by, notes, layout_x, layout_y, is_keycap) VALUES (403056, 400001, 400001, 'W', NULL, 87, 0, 'MANUAL', 0, 'HARDWARE', '[5] p. 12; Fig. 12', 2.0, 1, 1);
INSERT INTO key_code_read (key_code_id, method_id) VALUES (403056, 403900);
INSERT INTO key_code (id, layer_id, machine_id, key, modifier, code, is_modifier, evidence, is_special, decoded_by, notes, layout_x, layout_y) VALUES (403057, 400001, 400001, 'W', 'CTRL', 23, 0, 'MANUAL', 0, 'HARDWARE', '[5] p. 12; Fig. 12 [[CTRL]] + letter: control code 23.', 2.0, 1);
INSERT INTO key_code_read (key_code_id, method_id) VALUES (403057, 403900);
INSERT INTO key_code (id, layer_id, machine_id, key, modifier, code, is_modifier, evidence, is_special, decoded_by, notes, layout_x, layout_y, is_keycap) VALUES (403058, 400001, 400001, 'X', NULL, 88, 0, 'MANUAL', 0, 'HARDWARE', '[5] p. 12; Fig. 12', 2.75, 3, 1);
INSERT INTO key_code_read (key_code_id, method_id) VALUES (403058, 403900);
INSERT INTO key_code (id, layer_id, machine_id, key, modifier, code, is_modifier, evidence, is_special, decoded_by, notes, layout_x, layout_y) VALUES (403059, 400001, 400001, 'X', 'CTRL', 24, 0, 'MANUAL', 0, 'HARDWARE', '[5] p. 12; Fig. 12 [[CTRL]] + letter: control code 24.', 2.75, 3);
INSERT INTO key_code_read (key_code_id, method_id) VALUES (403059, 403900);
INSERT INTO key_code (id, layer_id, machine_id, key, modifier, code, is_modifier, evidence, is_special, decoded_by, notes, layout_x, layout_y, is_keycap) VALUES (403060, 400001, 400001, 'Y', NULL, 89, 0, 'MANUAL', 0, 'HARDWARE', '[5] p. 12; Fig. 12', 6.0, 1, 1);
INSERT INTO key_code_read (key_code_id, method_id) VALUES (403060, 403900);
INSERT INTO key_code (id, layer_id, machine_id, key, modifier, code, is_modifier, evidence, is_special, decoded_by, notes, layout_x, layout_y) VALUES (403061, 400001, 400001, 'Y', 'CTRL', 25, 0, 'MANUAL', 0, 'HARDWARE', '[5] p. 12; Fig. 12 [[CTRL]] + letter: control code 25.', 6.0, 1);
INSERT INTO key_code_read (key_code_id, method_id) VALUES (403061, 403900);
INSERT INTO key_code (id, layer_id, machine_id, key, modifier, code, is_modifier, evidence, is_special, decoded_by, notes, layout_x, layout_y, is_keycap) VALUES (403062, 400001, 400001, 'Z', NULL, 90, 0, 'MANUAL', 0, 'HARDWARE', '[5] p. 12; Fig. 12', 1.75, 3, 1);
INSERT INTO key_code_read (key_code_id, method_id) VALUES (403062, 403900);
INSERT INTO key_code (id, layer_id, machine_id, key, modifier, code, is_modifier, evidence, is_special, decoded_by, notes, layout_x, layout_y) VALUES (403063, 400001, 400001, 'Z', 'CTRL', 26, 0, 'MANUAL', 0, 'HARDWARE', '[5] p. 12; Fig. 12 [[CTRL]] + letter: control code 26.', 1.75, 3);
INSERT INTO key_code_read (key_code_id, method_id) VALUES (403063, 403900);
INSERT INTO key_code (id, layer_id, machine_id, key, modifier, code, is_modifier, evidence, is_special, decoded_by, notes, layout_x, layout_y, is_keycap) VALUES (403064, 400001, 400001, '1', NULL, 49, 0, 'MANUAL', 0, 'HARDWARE', '[5] p. 12; Fig. 12', 0.5, 0, 1);
INSERT INTO key_code_read (key_code_id, method_id) VALUES (403064, 403900);
INSERT INTO key_code (id, layer_id, machine_id, key, modifier, code, is_modifier, evidence, is_special, decoded_by, notes, layout_x, layout_y) VALUES (403065, 400001, 400001, '1', 'SHIFT', 33, 0, 'MANUAL', 0, 'HARDWARE', '[5] p. 12; Fig. 12', 0.5, 0);
INSERT INTO key_code_read (key_code_id, method_id) VALUES (403065, 403900);
INSERT INTO key_code (id, layer_id, machine_id, key, modifier, code, is_modifier, evidence, is_special, decoded_by, notes, layout_x, layout_y, is_keycap) VALUES (403066, 400001, 400001, '2', NULL, 50, 0, 'MANUAL', 0, 'HARDWARE', '[5] p. 12; Fig. 12', 1.5, 0, 1);
INSERT INTO key_code_read (key_code_id, method_id) VALUES (403066, 403900);
INSERT INTO key_code (id, layer_id, machine_id, key, modifier, code, is_modifier, evidence, is_special, decoded_by, notes, layout_x, layout_y) VALUES (403067, 400001, 400001, '2', 'SHIFT', 34, 0, 'MANUAL', 0, 'HARDWARE', '[5] p. 12; Fig. 12', 1.5, 0);
INSERT INTO key_code_read (key_code_id, method_id) VALUES (403067, 403900);
INSERT INTO key_code (id, layer_id, machine_id, key, modifier, code, is_modifier, evidence, is_special, decoded_by, notes, layout_x, layout_y, is_keycap) VALUES (403068, 400001, 400001, '3', NULL, 51, 0, 'MANUAL', 0, 'HARDWARE', '[5] p. 12; Fig. 12', 2.5, 0, 1);
INSERT INTO key_code_read (key_code_id, method_id) VALUES (403068, 403900);
INSERT INTO key_code (id, layer_id, machine_id, key, modifier, code, is_modifier, evidence, is_special, decoded_by, notes, layout_x, layout_y) VALUES (403069, 400001, 400001, '3', 'SHIFT', 35, 0, 'MANUAL', 0, 'HARDWARE', '[5] p. 12; Fig. 12', 2.5, 0);
INSERT INTO key_code_read (key_code_id, method_id) VALUES (403069, 403900);
INSERT INTO key_code (id, layer_id, machine_id, key, modifier, code, is_modifier, evidence, is_special, decoded_by, notes, layout_x, layout_y, is_keycap) VALUES (403070, 400001, 400001, '4', NULL, 52, 0, 'MANUAL', 0, 'HARDWARE', '[5] p. 12; Fig. 12', 3.5, 0, 1);
INSERT INTO key_code_read (key_code_id, method_id) VALUES (403070, 403900);
INSERT INTO key_code (id, layer_id, machine_id, key, modifier, code, is_modifier, evidence, is_special, decoded_by, notes, layout_x, layout_y) VALUES (403071, 400001, 400001, '4', 'SHIFT', 36, 0, 'MANUAL', 0, 'HARDWARE', '[5] p. 12; Fig. 12', 3.5, 0);
INSERT INTO key_code_read (key_code_id, method_id) VALUES (403071, 403900);
INSERT INTO key_code (id, layer_id, machine_id, key, modifier, code, is_modifier, evidence, is_special, decoded_by, notes, layout_x, layout_y, is_keycap) VALUES (403072, 400001, 400001, '5', NULL, 53, 0, 'MANUAL', 0, 'HARDWARE', '[5] p. 12; Fig. 12', 4.5, 0, 1);
INSERT INTO key_code_read (key_code_id, method_id) VALUES (403072, 403900);
INSERT INTO key_code (id, layer_id, machine_id, key, modifier, code, is_modifier, evidence, is_special, decoded_by, notes, layout_x, layout_y) VALUES (403073, 400001, 400001, '5', 'SHIFT', 37, 0, 'MANUAL', 0, 'HARDWARE', '[5] p. 12; Fig. 12', 4.5, 0);
INSERT INTO key_code_read (key_code_id, method_id) VALUES (403073, 403900);
INSERT INTO key_code (id, layer_id, machine_id, key, modifier, code, is_modifier, evidence, is_special, decoded_by, notes, layout_x, layout_y, is_keycap) VALUES (403074, 400001, 400001, '6', NULL, 54, 0, 'MANUAL', 0, 'HARDWARE', '[5] p. 12; Fig. 12', 5.5, 0, 1);
INSERT INTO key_code_read (key_code_id, method_id) VALUES (403074, 403900);
INSERT INTO key_code (id, layer_id, machine_id, key, modifier, code, is_modifier, evidence, is_special, decoded_by, notes, layout_x, layout_y) VALUES (403075, 400001, 400001, '6', 'SHIFT', 38, 0, 'MANUAL', 0, 'HARDWARE', '[5] p. 12; Fig. 12', 5.5, 0);
INSERT INTO key_code_read (key_code_id, method_id) VALUES (403075, 403900);
INSERT INTO key_code (id, layer_id, machine_id, key, modifier, code, is_modifier, evidence, is_special, decoded_by, notes, layout_x, layout_y, is_keycap) VALUES (403076, 400001, 400001, '7', NULL, 55, 0, 'MANUAL', 0, 'HARDWARE', '[5] p. 12; Fig. 12', 6.5, 0, 1);
INSERT INTO key_code_read (key_code_id, method_id) VALUES (403076, 403900);
INSERT INTO key_code (id, layer_id, machine_id, key, modifier, code, is_modifier, evidence, is_special, decoded_by, notes, layout_x, layout_y) VALUES (403077, 400001, 400001, '7', 'SHIFT', 39, 0, 'MANUAL', 0, 'HARDWARE', '[5] p. 12; Fig. 12', 6.5, 0);
INSERT INTO key_code_read (key_code_id, method_id) VALUES (403077, 403900);
INSERT INTO key_code (id, layer_id, machine_id, key, modifier, code, is_modifier, evidence, is_special, decoded_by, notes, layout_x, layout_y, is_keycap) VALUES (403078, 400001, 400001, '8', NULL, 56, 0, 'MANUAL', 0, 'HARDWARE', '[5] p. 12; Fig. 12', 7.5, 0, 1);
INSERT INTO key_code_read (key_code_id, method_id) VALUES (403078, 403900);
INSERT INTO key_code (id, layer_id, machine_id, key, modifier, code, is_modifier, evidence, is_special, decoded_by, notes, layout_x, layout_y) VALUES (403079, 400001, 400001, '8', 'SHIFT', 40, 0, 'MANUAL', 0, 'HARDWARE', '[5] p. 12; Fig. 12', 7.5, 0);
INSERT INTO key_code_read (key_code_id, method_id) VALUES (403079, 403900);
INSERT INTO key_code (id, layer_id, machine_id, key, modifier, code, is_modifier, evidence, is_special, decoded_by, notes, layout_x, layout_y, is_keycap) VALUES (403080, 400001, 400001, '9', NULL, 57, 0, 'MANUAL', 0, 'HARDWARE', '[5] p. 12; Fig. 12', 8.5, 0, 1);
INSERT INTO key_code_read (key_code_id, method_id) VALUES (403080, 403900);
INSERT INTO key_code (id, layer_id, machine_id, key, modifier, code, is_modifier, evidence, is_special, decoded_by, notes, layout_x, layout_y) VALUES (403081, 400001, 400001, '9', 'SHIFT', 41, 0, 'MANUAL', 0, 'HARDWARE', '[5] p. 12; Fig. 12', 8.5, 0);
INSERT INTO key_code_read (key_code_id, method_id) VALUES (403081, 403900);
INSERT INTO key_code (id, layer_id, machine_id, key, modifier, code, is_modifier, evidence, is_special, decoded_by, notes, layout_x, layout_y, is_keycap) VALUES (403082, 400001, 400001, '0', NULL, 48, 0, 'MANUAL', 0, 'HARDWARE', '[5] p. 12; Fig. 12 SHIFT and CTRL are both locked out on this key.', 9.5, 0, 1);
INSERT INTO key_code_read (key_code_id, method_id) VALUES (403082, 403900);
INSERT INTO key_code (id, layer_id, machine_id, key, modifier, code, is_modifier, evidence, is_special, decoded_by, notes, layout_x, layout_y, is_keycap) VALUES (403083, 400001, 400001, ':', NULL, 58, 0, 'MANUAL', 0, 'HARDWARE', '[5] p. 12; Fig. 12', 10.5, 0, 1);
INSERT INTO key_code_read (key_code_id, method_id) VALUES (403083, 403900);
INSERT INTO key_code (id, layer_id, machine_id, key, modifier, code, is_modifier, evidence, is_special, decoded_by, notes, layout_x, layout_y) VALUES (403084, 400001, 400001, ':', 'SHIFT', 42, 0, 'MANUAL', 0, 'HARDWARE', '[5] p. 12; Fig. 12', 10.5, 0);
INSERT INTO key_code_read (key_code_id, method_id) VALUES (403084, 403900);
INSERT INTO key_code (id, layer_id, machine_id, key, modifier, code, is_modifier, evidence, is_special, decoded_by, notes, layout_x, layout_y, is_keycap) VALUES (403085, 400001, 400001, '-', NULL, 45, 0, 'MANUAL', 0, 'HARDWARE', '[5] p. 12; Fig. 12', 11.5, 0, 1);
INSERT INTO key_code_read (key_code_id, method_id) VALUES (403085, 403900);
INSERT INTO key_code (id, layer_id, machine_id, key, modifier, code, is_modifier, evidence, is_special, decoded_by, notes, layout_x, layout_y) VALUES (403086, 400001, 400001, '-', 'SHIFT', 61, 0, 'MANUAL', 0, 'HARDWARE', '[5] p. 12; Fig. 12', 11.5, 0);
INSERT INTO key_code_read (key_code_id, method_id) VALUES (403086, 403900);
INSERT INTO key_code (id, layer_id, machine_id, key, modifier, code, is_modifier, evidence, is_special, decoded_by, notes, layout_x, layout_y, is_keycap) VALUES (403087, 400001, 400001, ';', NULL, 59, 0, 'MANUAL', 0, 'HARDWARE', '[5] p. 12; Fig. 12', 10.25, 2, 1);
INSERT INTO key_code_read (key_code_id, method_id) VALUES (403087, 403900);
INSERT INTO key_code (id, layer_id, machine_id, key, modifier, code, is_modifier, evidence, is_special, decoded_by, notes, layout_x, layout_y) VALUES (403088, 400001, 400001, ';', 'SHIFT', 43, 0, 'MANUAL', 0, 'HARDWARE', '[5] p. 12; Fig. 12', 10.25, 2);
INSERT INTO key_code_read (key_code_id, method_id) VALUES (403088, 403900);
INSERT INTO key_code (id, layer_id, machine_id, key, modifier, code, is_modifier, evidence, is_special, decoded_by, notes, layout_x, layout_y, is_keycap) VALUES (403089, 400001, 400001, ',', NULL, 44, 0, 'MANUAL', 0, 'HARDWARE', '[5] p. 12; Fig. 12', 8.75, 3, 1);
INSERT INTO key_code_read (key_code_id, method_id) VALUES (403089, 403900);
INSERT INTO key_code (id, layer_id, machine_id, key, modifier, code, is_modifier, evidence, is_special, decoded_by, notes, layout_x, layout_y) VALUES (403090, 400001, 400001, ',', 'SHIFT', 60, 0, 'MANUAL', 0, 'HARDWARE', '[5] p. 12; Fig. 12', 8.75, 3);
INSERT INTO key_code_read (key_code_id, method_id) VALUES (403090, 403900);
INSERT INTO key_code (id, layer_id, machine_id, key, modifier, code, is_modifier, evidence, is_special, decoded_by, notes, layout_x, layout_y, is_keycap) VALUES (403091, 400001, 400001, '.', NULL, 46, 0, 'MANUAL', 0, 'HARDWARE', '[5] p. 12; Fig. 12', 9.75, 3, 1);
INSERT INTO key_code_read (key_code_id, method_id) VALUES (403091, 403900);
INSERT INTO key_code (id, layer_id, machine_id, key, modifier, code, is_modifier, evidence, is_special, decoded_by, notes, layout_x, layout_y) VALUES (403092, 400001, 400001, '.', 'SHIFT', 62, 0, 'MANUAL', 0, 'HARDWARE', '[5] p. 12; Fig. 12', 9.75, 3);
INSERT INTO key_code_read (key_code_id, method_id) VALUES (403092, 403900);
INSERT INTO key_code (id, layer_id, machine_id, key, modifier, code, is_modifier, evidence, is_special, decoded_by, notes, layout_x, layout_y, is_keycap) VALUES (403093, 400001, 400001, '/', NULL, 47, 0, 'MANUAL', 0, 'HARDWARE', '[5] p. 12; Fig. 12', 10.75, 3, 1);
INSERT INTO key_code_read (key_code_id, method_id) VALUES (403093, 403900);
INSERT INTO key_code (id, layer_id, machine_id, key, modifier, code, is_modifier, evidence, is_special, decoded_by, notes, layout_x, layout_y) VALUES (403094, 400001, 400001, '/', 'SHIFT', 63, 0, 'MANUAL', 0, 'HARDWARE', '[5] p. 12; Fig. 12', 10.75, 3);
INSERT INTO key_code_read (key_code_id, method_id) VALUES (403094, 403900);
INSERT INTO key_code (id, layer_id, machine_id, key, modifier, code, is_modifier, evidence, is_special, decoded_by, notes, layout_x, layout_y, layout_width, is_keycap) VALUES (403095, 400001, 400001, 'SPACE', NULL, 32, 0, 'MANUAL', 0, 'HARDWARE', '[5] p. 12; Fig. 12 SHIFT and CTRL are both locked out on this key.', 5.0, 4, 4, 1);
INSERT INTO key_code_read (key_code_id, method_id) VALUES (403095, 403900);
INSERT INTO key_code (id, layer_id, machine_id, key, modifier, code, is_modifier, evidence, is_special, decoded_by, notes, layout_x, layout_y, is_keycap) VALUES (403096, 400001, 400001, 'RETURN', NULL, 13, 0, 'MANUAL', 0, 'HARDWARE', '[5] p. 12; Fig. 12 Dedicated key: the same code as [[CTRL]] + [[M]]. BASIC: ends the input line.', 12.0, 1, 1);
INSERT INTO key_code_read (key_code_id, method_id) VALUES (403096, 403900);
INSERT INTO key_code (id, layer_id, machine_id, key, modifier, code, is_modifier, evidence, is_special, decoded_by, notes, layout_x, layout_y, is_keycap) VALUES (403097, 400001, 400001, 'LINE FEED', NULL, 10, 0, 'MANUAL', 0, 'HARDWARE', '[5] p. 12; Fig. 12 Dedicated key: the same code as [[CTRL]] + [[J]]. BASIC: ignored by the line editor (code below 10H).', 11.0, 1, 1);
INSERT INTO key_code_read (key_code_id, method_id) VALUES (403097, 403900);
INSERT INTO key_code (id, layer_id, machine_id, key, modifier, code, is_modifier, evidence, is_special, decoded_by, notes, layout_x, layout_y, is_keycap) VALUES (403098, 400001, 400001, 'ESC', NULL, 27, 0, 'MANUAL', 0, 'HARDWARE', '[5] p. 12; Fig. 12 The [[ESC]] key (note 6); also [[SHIFT]] + [[CTRL]] + [[K]].', 0.0, 1, 1);
INSERT INTO key_code_read (key_code_id, method_id) VALUES (403098, 403900);
INSERT INTO key_code (id, layer_id, machine_id, key, modifier, code, is_modifier, evidence, is_special, decoded_by, notes, layout_x, layout_y, is_keycap) VALUES (403099, 400001, 400001, 'RUB OUT', NULL, 127, 0, 'MANUAL', 0, 'HARDWARE', '[5] p. 12; Fig. 12 Printed RUB OUT on the keyboard of the photograph, DELETE on figure 12 of [5]. Blocked by CTRL. In BASIC 1.0 it does not delete: the key to delete is [[SHIFT]] + [[O]] (back arrow).', 11.25, 2, 1);
INSERT INTO key_code_read (key_code_id, method_id) VALUES (403099, 403900);
INSERT INTO key_code (id, layer_id, machine_id, key, modifier, code, is_modifier, evidence, is_special, decoded_by, notes, layout_x, layout_y, is_keycap) VALUES (403100, 400001, 400001, 'REPT', NULL, NULL, 0, 'MANUAL', 1, NULL, '[5] p. 12; Fig. 12 Repeats the character being sent while it is held; no code of its own (5.16).', 12.25, 2, 1);
INSERT INTO key_code (id, layer_id, machine_id, key, modifier, code, is_modifier, evidence, is_special, decoded_by, notes, layout_x, layout_y, is_keycap) VALUES (403101, 400001, 400001, 'BREAK', NULL, NULL, 0, 'MANUAL', 1, NULL, '[5] p. 12; Fig. 12 Opens the line (a long space), no code (5.15).', 13.25, 2, 1);
INSERT INTO key_code (id, layer_id, machine_id, key, modifier, code, is_modifier, evidence, is_special, decoded_by, notes, layout_x, layout_y, is_keycap) VALUES (403102, 400001, 400001, 'HERE IS', NULL, NULL, 0, 'MANUAL', 1, NULL, '[5] p. 12; Fig. 12 Starts the local answerback of the typing unit; no code is sent by the keyboard (5.17).', 12.5, 0, 1);
INSERT INTO key_code (id, layer_id, machine_id, key, modifier, code, is_modifier, evidence, is_special, decoded_by, notes, key_instance, layout_x, layout_y, is_keycap) VALUES (403103, 400001, 400001, 'SHIFT', NULL, NULL, 1, 'MANUAL', 0, NULL, '[5] p. 12; Fig. 12 Inverts code element 5. Two keys that work the same, a left one and a right one.', 'LEFT', 0.75, 3, 1);
INSERT INTO key_code (id, layer_id, machine_id, key, modifier, code, is_modifier, evidence, is_special, decoded_by, notes, key_instance, layout_x, layout_y, is_keycap) VALUES (403104, 400001, 400001, 'SHIFT', NULL, NULL, 1, 'MANUAL', 0, NULL, '[5] p. 12; Fig. 12 Inverts code element 5. Two keys that work the same, a left one and a right one.', 'RIGHT', 11.75, 3, 1);
INSERT INTO key_code (id, layer_id, machine_id, key, modifier, code, is_modifier, evidence, is_special, decoded_by, notes, layout_x, layout_y, is_keycap) VALUES (403105, 400001, 400001, 'CTRL', NULL, NULL, 1, 'MANUAL', 0, NULL, '[5] p. 12; Fig. 12 Clears code element 7 and blocks the keys with element 6 set.', 0.25, 2, 1);

INSERT INTO data_type (id, layer_id, code, name, suffix, type_class_id, minimum, maximum, precision, bytes, notes, operation, redefines_id, standard_type_id, is_bcd, point_kind, mantissa_bits, is_signed, signed_evidence, exponent_bits, exponent_min, exponent_max, evidence) VALUES (400001, 400001, 'FLOAT32', 'Floating point', NULL, 3, -1.7014118346046923e+38, 1.7014116317805963e+38, '24-bit two''s complement mantissa (about 7 digits); 6 digits printed', 4, 'The only type. 4 bytes: exponent (signed byte, two''s complement), then a 24-bit two''s complement mantissa, most significant byte first; value = mantissa / 2^23 * 2^exponent. Normalised: |mantissa| / 2^23 in [0.5, 1); zero has a zero mantissa. Not Microsoft Binary Format. Examples: 01 40 00 00 = 1, FF 80 00 00 = -0.5, 00 58 B9 0C = LN 2 (all the constant tables of the ROM decode to the expected values) [1]. Overflow gives OV; the smallest normalised magnitude is 0.5 * 2^-128.', 'ADD', NULL, 6, 0, 'FLOATING', 24, 1, 'INFERRED', 8, -128, 127, 'INFERRED');
INSERT INTO variable_kind (id, layer_id, code, name, data_type_id, dimensions, name_rule, name_pattern, max_name_length, significant_chars, examples, notes, operation, redefines_id, role, evidence) VALUES (400001, 400001, 'NUMERIC', 'Numeric variable', 400001, 0, 'a letter, optionally followed by a letter or a digit; further letters and digits are read and ignored', '^[A-Z][A-Z0-9]*$', NULL, 2, 'A, B1, XY', 'Only the first two characters count: names that start with the same two are the same variable [1] @ $0882. Keywords are crunched anywhere in the line, so a name cannot contain a reserved word. A variable is created (value 0) the first time it is met, also when it is only read.', 'ADD', NULL, 'GENERAL', 'INFERRED');
INSERT INTO variable_kind (id, layer_id, code, name, data_type_id, dimensions, name_rule, name_pattern, max_name_length, significant_chars, examples, notes, operation, redefines_id, role, evidence) VALUES (400002, 400001, 'LOOP_VAR', 'Loop control variable', 400001, 0, 'same names as the numeric variables', '^[A-Z][A-Z0-9]*$', NULL, 2, 'I, J1', 'The control variable of FOR and NEXT: a simple numeric variable [1].', 'ADD', NULL, 'LOOP_CONTROL', 'INFERRED');
INSERT INTO variable_kind (id, layer_id, code, name, data_type_id, dimensions, name_rule, name_pattern, max_name_length, significant_chars, examples, notes, operation, redefines_id, role, evidence) VALUES (400003, 400001, 'NUMERIC_ARRAY', 'Numeric array', 400001, 1, 'same names as the numeric variables; an element is written with one subscript in parentheses', '^[A-Z][A-Z0-9]*$', NULL, 2, 'A(5), B1(I)', 'One dimension. Without DIM an array is created with 11 elements (0 to 10) the first time it is used; DIM A(n) creates n+1 elements. Arrays and simple variables with the same name are separate [1].', 'ADD', NULL, 'GENERAL', 'INFERRED');
INSERT INTO variable_layout_field (variable_kind_id, layout, layout_name, position, name, offset, size, byte_order, description, evidence) VALUES (400001, 1, NULL, 1, 'Second character', 0, 1, NULL, 'ASCII code of the second character of the name, 00H if there is none.', 'INFERRED');
INSERT INTO variable_layout_field (variable_kind_id, layout, layout_name, position, name, offset, size, byte_order, description, evidence) VALUES (400001, 1, NULL, 2, 'First character', 1, 1, NULL, 'ASCII code of the first letter.', 'INFERRED');
INSERT INTO variable_layout_field (variable_kind_id, layout, layout_name, position, name, offset, size, byte_order, description, evidence) VALUES (400001, 1, NULL, 3, 'Exponent', 2, 1, NULL, 'Signed byte (two''s complement).', 'INFERRED');
INSERT INTO variable_layout_field (variable_kind_id, layout, layout_name, position, name, offset, size, byte_order, description, evidence) VALUES (400001, 1, NULL, 4, 'Mantissa', 3, 3, 'BIG', '24-bit two''s complement, most significant byte first; value = mantissa / 2^23 * 2^exponent.', 'INFERRED');
INSERT INTO variable_layout_field (variable_kind_id, layout, layout_name, position, name, offset, size, byte_order, description, evidence) VALUES (400003, 1, NULL, 1, 'Second character', 0, 1, NULL, 'As in the simple variables.', 'INFERRED');
INSERT INTO variable_layout_field (variable_kind_id, layout, layout_name, position, name, offset, size, byte_order, description, evidence) VALUES (400003, 1, NULL, 2, 'First character', 1, 1, NULL, 'As in the simple variables.', 'INFERRED');
INSERT INTO variable_layout_field (variable_kind_id, layout, layout_name, position, name, offset, size, byte_order, description, evidence) VALUES (400003, 1, NULL, 3, 'Size', 2, 2, 'LITTLE', 'Bytes of the elements that follow: 4 * number of elements (002CH = 44 for an array created without DIM).', 'INFERRED');
INSERT INTO variable_layout_field (variable_kind_id, layout, layout_name, position, name, offset, size, byte_order, description, evidence) VALUES (400003, 1, NULL, 4, 'Elements', 4, NULL, NULL, '4 bytes each, same format as a simple variable''s value (exponent, mantissa); element k at offset 4 + 4k. Zeroed when the array is created.', 'INFERRED');
INSERT INTO parameter_kind (id, layer_id, code, name, nature, is_line_number, minimum, maximum, type_class_id, variable_kind_id, notes, operation, redefines_id, evidence) VALUES (400001, 400001, 'LINE_NUMBER', 'Line number', 'LITERAL', 1, 0, 32759, 1, NULL, 'Digits only, not an expression. A larger number gives SN [1] @ $0540.', 'ADD', NULL, 'INFERRED');
INSERT INTO parameter_kind (id, layer_id, code, name, nature, is_line_number, minimum, maximum, type_class_id, variable_kind_id, notes, operation, redefines_id, evidence) VALUES (400002, 400001, 'NUM_LITERAL', 'Numeric literal', 'LITERAL', 0, NULL, NULL, 1, NULL, 'Digits with an optional point and an exponent E with an optional sign.', 'ADD', NULL, 'INFERRED');
INSERT INTO parameter_kind (id, layer_id, code, name, nature, is_line_number, minimum, maximum, type_class_id, variable_kind_id, notes, operation, redefines_id, evidence) VALUES (400003, 400001, 'STR_LITERAL', 'String literal', 'LITERAL', 0, NULL, NULL, 4, NULL, 'Enclosed in quotes; only in PRINT.', 'ADD', NULL, 'INFERRED');
INSERT INTO parameter_kind (id, layer_id, code, name, nature, is_line_number, minimum, maximum, type_class_id, variable_kind_id, notes, operation, redefines_id, evidence) VALUES (400004, 400001, 'NUM_EXPR', 'Numeric expression', 'EXPRESSION', 0, NULL, NULL, 1, NULL, NULL, 'ADD', NULL, 'INFERRED');
INSERT INTO parameter_kind (id, layer_id, code, name, nature, is_line_number, minimum, maximum, type_class_id, variable_kind_id, notes, operation, redefines_id, evidence) VALUES (400005, 400001, 'NUM_VAR', 'Numeric variable name', 'VARIABLE', 0, NULL, NULL, NULL, 400001, NULL, 'ADD', NULL, 'INFERRED');
INSERT INTO parameter_kind (id, layer_id, code, name, nature, is_line_number, minimum, maximum, type_class_id, variable_kind_id, notes, operation, redefines_id, evidence) VALUES (400006, 400001, 'ARRAY_NAME', 'Array name', 'ARRAY_NAME', 0, NULL, NULL, NULL, 400003, NULL, 'ADD', NULL, 'INFERRED');
INSERT INTO parameter_kind (id, layer_id, code, name, nature, is_line_number, minimum, maximum, type_class_id, variable_kind_id, notes, operation, redefines_id, evidence) VALUES (400007, 400001, 'ARRAY_ELEMENT', 'Array element', 'ARRAY_ELEMENT', 0, NULL, NULL, NULL, 400003, 'E.g. A(3).', 'ADD', NULL, 'INFERRED');
INSERT INTO parameter_kind (id, layer_id, code, name, nature, is_line_number, minimum, maximum, type_class_id, variable_kind_id, notes, operation, redefines_id, evidence) VALUES (400008, 400001, 'FREE_TEXT', 'Free text', 'FREE_TEXT', 0, NULL, NULL, NULL, NULL, NULL, 'ADD', NULL, 'INFERRED');
INSERT INTO parameter_kind (id, layer_id, code, name, nature, is_line_number, minimum, maximum, type_class_id, variable_kind_id, notes, operation, redefines_id, evidence) VALUES (400009, 400001, 'STATEMENT', 'Statement', 'STATEMENT', 0, NULL, NULL, NULL, NULL, NULL, 'ADD', NULL, 'INFERRED');
INSERT INTO parameter_kind (id, layer_id, code, name, nature, is_line_number, minimum, maximum, type_class_id, variable_kind_id, notes, operation, redefines_id, evidence) VALUES (400010, 400001, 'LOOP_VAR', 'Loop control variable name', 'VARIABLE', 0, NULL, NULL, NULL, 400002, NULL, 'ADD', NULL, 'INFERRED');

INSERT INTO memory_area (layer_id, area, prologue, epilogue, notes, evidence, operation, redefines_id) VALUES (400001, 'PROGRAM', '$00 (the byte before TXTTAB)', '$00, $00 (a link of zero)', 'The program starts where the interpreter ends, according to the answer to {{WANT SIN-COS-ATN?}} at cold start: 117FH (`Y`), 1016H (`A`: ATN removed), 0FA0H (otherwise: SIN, COS and ATN removed) [3].', 'INFERRED', 'ADD', NULL);
INSERT INTO memory_area (layer_id, area, prologue, epilogue, notes, evidence, operation, redefines_id) VALUES (400001, 'VARIABLES', '', 'six $FF bytes (sentinel)', 'Simple variables from VARTAB to ARYTAB, arrays from ARYTAB to STREND. CLEAR and DIM write six FFH bytes at STREND; before every statement the interpreter checks the first four, and gives OC if the stack has overwritten them. Free memory and the 8080 stack follow, the stack growing down from MEMTOP.', 'INFERRED', 'ADD', NULL);
INSERT INTO memory_pointer (layer_id, area, name, kind, address, size, byte_order, fixed_value, points_to, variable_kind_id, notes, evidence, operation, redefines_id) VALUES (400001, 'PROGRAM', 'TXTTAB', 'START', 456, 2, 'LITTLE', NULL, 'First byte of the first program line.', NULL, 'Set at cold start (117FH on the tape). Working name, as for all the pointers below.', 'INFERRED', 'ADD', NULL);
INSERT INTO memory_pointer (layer_id, area, name, kind, address, size, byte_order, fixed_value, points_to, variable_kind_id, notes, evidence, operation, redefines_id) VALUES (400001, 'PROGRAM', 'VARTAB', 'END', 458, 2, 'LITTLE', NULL, 'First byte after the end link of the program (= start of the simple variables).', NULL, NULL, 'INFERRED', 'ADD', NULL);
INSERT INTO memory_pointer (layer_id, area, name, kind, address, size, byte_order, fixed_value, points_to, variable_kind_id, notes, evidence, operation, redefines_id) VALUES (400001, 'PROGRAM', 'CURLIN', 'CURRENT', 452, 2, 'LITTLE', NULL, 'Line number (not an address) of the current line; 0 in direct mode.', NULL, NULL, 'INFERRED', 'ADD', NULL);
INSERT INTO memory_pointer (layer_id, area, name, kind, address, size, byte_order, fixed_value, points_to, variable_kind_id, notes, evidence, operation, redefines_id) VALUES (400001, 'PROGRAM', 'LINPTR', 'OTHER', 448, 2, 'LITTLE', NULL, 'Address of the line found by the line search; also the address of the variable just assigned by LET (read by FOR).', NULL, NULL, 'INFERRED', 'ADD', NULL);
INSERT INTO memory_pointer (layer_id, area, name, kind, address, size, byte_order, fixed_value, points_to, variable_kind_id, notes, evidence, operation, redefines_id) VALUES (400001, 'PROGRAM', 'TXTPTR_SAVE', 'OTHER', 450, 2, 'LITTLE', NULL, 'Text pointer saved during the evaluation of an expression.', NULL, NULL, 'INFERRED', 'ADD', NULL);
INSERT INTO memory_pointer (layer_id, area, name, kind, address, size, byte_order, fixed_value, points_to, variable_kind_id, notes, evidence, operation, redefines_id) VALUES (400001, 'PROGRAM', 'DATPTR', 'OTHER', 464, 2, 'LITTLE', NULL, 'Position of the next DATA item; RESTORE sets it to TXTTAB-1.', NULL, NULL, 'INFERRED', 'ADD', NULL);
INSERT INTO memory_pointer (layer_id, area, name, kind, address, size, byte_order, fixed_value, points_to, variable_kind_id, notes, evidence, operation, redefines_id) VALUES (400001, 'VARIABLES', 'VARTAB', 'START', 458, 2, 'LITTLE', NULL, 'First simple variable.', 400001, NULL, 'INFERRED', 'ADD', NULL);
INSERT INTO memory_pointer (layer_id, area, name, kind, address, size, byte_order, fixed_value, points_to, variable_kind_id, notes, evidence, operation, redefines_id) VALUES (400001, 'VARIABLES', 'ARYTAB', 'START', 460, 2, 'LITTLE', NULL, 'First array (= end of the simple variables).', 400003, NULL, 'INFERRED', 'ADD', NULL);
INSERT INTO memory_pointer (layer_id, area, name, kind, address, size, byte_order, fixed_value, points_to, variable_kind_id, notes, evidence, operation, redefines_id) VALUES (400001, 'VARIABLES', 'STREND', 'END', 462, 2, 'LITTLE', NULL, 'First byte after the arrays, where the six-byte sentinel is.', NULL, 'Out of memory (OC) when it would exceed the stack pointer minus 12 (routine at 0990H).', 'INFERRED', 'ADD', NULL);
INSERT INTO memory_pointer (layer_id, area, name, kind, address, size, byte_order, fixed_value, points_to, variable_kind_id, notes, evidence, operation, redefines_id) VALUES (400001, 'OTHER', 'MEMTOP', 'LIMIT', 454, 2, 'LITTLE', NULL, 'Top of memory: initial stack pointer, reloaded by CLEAR, RUN and after every error.', NULL, 'Set at cold start from the answer to MEMSIZ (number - 1); not a number: the word at 114AH, 1770H = top of a 6000-byte memory.', 'INFERRED', 'ADD', NULL);
INSERT INTO program_layout_field (layer_id, position, name, offset, size, byte_order, description, evidence, operation, redefines_id) VALUES (400001, 1, 'Link', 0, 2, 'LITTLE', 'Address of the next line; 0000H ends the program.', 'INFERRED', 'ADD', NULL);
INSERT INTO program_layout_field (layer_id, position, name, offset, size, byte_order, description, evidence, operation, redefines_id) VALUES (400001, 2, 'Line number', 2, 2, 'LITTLE', '0 to 32759.', 'INFERRED', 'ADD', NULL);
INSERT INTO program_layout_field (layer_id, position, name, offset, size, byte_order, description, evidence, operation, redefines_id) VALUES (400001, 3, 'Line text', 4, NULL, NULL, 'Crunched text: reserved words as tokens 80H + 2 * index, other characters (spaces included) as typed; text between quotes and after REM (up to a colon) is not crunched.', 'INFERRED', 'ADD', NULL);
INSERT INTO program_layout_field (layer_id, position, name, offset, size, byte_order, description, evidence, operation, redefines_id) VALUES (400001, 4, 'Terminator', NULL, 1, NULL, '$00.', 'INFERRED', 'ADD', NULL);
INSERT INTO table_status (table_kind_id, layer_id, status, notes) SELECT id, 400001, 'COMPLETE', 'What the line editor of BASIC 1.0 does with the codes 00H-0FH, 40H and 5FH [1]; the other codes and what the terminal does with them are those of the Teletype ASR-33 (shared firmware).' FROM table_kind WHERE code = 'CHARACTER_CODES';
INSERT INTO table_status (table_kind_id, layer_id, status, notes) SELECT id, 400001, 'COMPLETE', 'The keyboard of the Teletype ASR-33 (non-parity), the console of the Altair 8800 (stated by the editor), copied from data/dartmouth.py. BASIC has no function to read a key: the codes reach the line editor of INPUT and of direct mode, which uses [[RETURN]], [[SHIFT]] + [[O]] (back arrow, delete) and [[SHIFT]] + [[P]] (@, cancel the line).' FROM table_kind WHERE code = 'KEYBOARD_CODES';
INSERT INTO table_status (table_kind_id, layer_id, status, notes) SELECT id, 400001, 'PARTIAL', 'FOR and GOSUB (the only control structures of 1.0), read from the disassembly [1]; not tested on an emulator and not checked against a manual.' FROM table_kind WHERE code = 'CONTROL_STRUCTURES';
INSERT INTO table_status (table_kind_id, layer_id, status, notes) SELECT id, 400001, 'COMPLETE', 'Printed as `?` + code + ` ERROR IN ` + line number after a new line, e.g. {{?SN ERROR IN 10}} (table at 013EH, routine at 01E5H). In direct mode the line number is that of CURLIN, 0 (INFERRED). Every code is raised somewhere in the code; the descriptions come from the conditions, not from a manual. No statement traps errors (INFERRED from the list of statements).' FROM table_kind WHERE code = 'ERRORS';
INSERT INTO table_status (table_kind_id, layer_id, status, notes) SELECT id, 400001, 'COMPLETE', 'Binary operators from the table at 004EH: + and - 79H, * and / 7AH, ^ 7FH; equal precedences from left to right; the unary minus applies to its operand first. Relational signs only in IF.' FROM table_kind WHERE code = 'OPERATOR_PRECEDENCE';
INSERT INTO table_status (table_kind_id, layer_id, status, notes) SELECT id, 400001, 'COMPLETE', 'Read from the disassembly [1] @ $0882.' FROM table_kind WHERE code = 'VARIABLE_LAYOUT';
INSERT INTO table_status (table_kind_id, layer_id, status, notes) SELECT id, 400001, 'COMPLETE', 'Read from the disassembly [1] @ $0222; @ $0283 (line entry, relinking).' FROM table_kind WHERE code = 'PROGRAM_LAYOUT';
INSERT INTO table_status (table_kind_id, layer_id, status, notes) SELECT id, 400001, 'NOT_APPLICABLE', 'No sound statements.' FROM table_kind WHERE code = 'MUSICAL_NOTES';
INSERT INTO table_status (table_kind_id, layer_id, status, notes) SELECT id, 400001, 'NOT_APPLICABLE', 'No statement addresses a device by name or number: there are no file or tape statements, and OUT, INP and WAIT take an I/O port number, not a device code [1].' FROM table_kind WHERE code = 'DEVICE_CODES';
INSERT INTO table_status (table_kind_id, layer_id, status, notes) SELECT id, 400001, 'COMPLETE', 'No editor: a line is corrected while it is typed and modified by retyping it; read in the input routine [1].' FROM table_kind WHERE code = 'EDITING';
INSERT INTO table_status (table_kind_id, machine_id, status, notes) SELECT id, 400001, 'NOT_APPLICABLE', 'No video output of its own: BASIC writes to a serial terminal chosen by the user (decision of Tassonomia, 2026-11-28).' FROM table_kind WHERE code = 'GLYPHS';
INSERT INTO table_status (table_kind_id, machine_id, status, notes) SELECT id, 400001, 'NOT_APPLICABLE', 'No video memory.' FROM table_kind WHERE code = 'SCREEN_CODES';
INSERT INTO table_status (table_kind_id, machine_id, status, notes) SELECT id, 400001, 'NOT_APPLICABLE', 'No video output of its own.' FROM table_kind WHERE code = 'COLORS';
INSERT INTO table_status (table_kind_id, machine_id, status, notes) SELECT id, 400001, 'NOT_APPLICABLE', 'No monitor: the boot loader is entered from the front panel (readme [2]).' FROM table_kind WHERE code = 'FIRMWARE_COMMANDS';
INSERT INTO editor_config (id, layer_id, code, name, editor_class, is_default, position, notes, operation, evidence) VALUES (408001, 400001, 'LINE_EDITOR', 'Line editor', 'NONE', 1, 1, NULL, 'ADD', 'INFERRED');
INSERT INTO editor_row (id, config_id, part, operation_id, position, key_code_id, key_text, notes, evidence) SELECT 408101, 408001, 'ENTRY', o.id, 1, (SELECT id FROM key_code WHERE layer_id = 400001 AND key = 'O' AND modifier = 'SHIFT'), NULL, 'On an empty line it starts a new line. The same in 2.0 [6].', 'INFERRED' FROM editor_operation o WHERE o.code = 'DELETE_CHAR';
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (430004, 'editor_row', 408101, 400001, NULL, '@ $0386');
INSERT INTO editor_row (id, config_id, part, operation_id, position, key_code_id, key_text, notes, evidence) SELECT 408102, 408001, 'ENTRY', o.id, 2, (SELECT id FROM key_code WHERE layer_id = 400001 AND key = 'P' AND modifier = 'SHIFT'), NULL, 'It starts a new input line. The same in 2.0 [6].', 'INFERRED' FROM editor_operation o WHERE o.code = 'CANCEL_LINE';
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (430005, 'editor_row', 408102, 400001, NULL, '@ $0386');
INSERT INTO editor_row (id, config_id, part, operation_id, position, key_code_id, key_text, notes, evidence) SELECT 408103, 408001, 'ENTRY', o.id, 3, (SELECT id FROM key_code WHERE layer_id = 400001 AND key = 'RETURN' AND modifier IS NULL), NULL, 'The same in 2.0 [6].', 'INFERRED' FROM editor_operation o WHERE o.code = 'END_LINE';
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (430006, 'editor_row', 408103, 400001, NULL, '@ $0386');
INSERT INTO editor_row (id, config_id, part, operation_id, position, key_code_id, key_text, notes, evidence) SELECT 408104, 408001, 'EDIT', o.id, 4, NULL, 'Line number alone + RETURN', 'An unknown number is ignored, with no error. The same in 2.0 (MAIN) [6] @ $030B.', 'INFERRED' FROM editor_operation o WHERE o.code = 'DELETE_LINE';
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (430007, 'editor_row', 408104, 400001, NULL, '@ $0222');

INSERT INTO error (id, layer_id, code, number, message, description, operation, redefines_id, trappable, severity, behaviour, evidence) VALUES (400101, 400001, 'SN', 1, 'SN', 'Syntax: a syntax check (RST 1) fails, a statement starts with a token that is not a statement, a name does not start with a letter, a line number is above 32759, IF without a relational operator, or something follows CLEAR or SCRATCH.', 'ADD', NULL, NULL, 'ERROR', NULL, 'INFERRED');
INSERT INTO error (id, layer_id, code, number, message, description, operation, redefines_id, trappable, severity, behaviour, evidence) VALUES (400102, 400001, 'RG', 2, 'RG', 'RETURN when the frame on top of the stack is not a GOSUB frame.', 'ADD', NULL, NULL, 'ERROR', NULL, 'INFERRED');
INSERT INTO error (id, layer_id, code, number, message, description, operation, redefines_id, trappable, severity, behaviour, evidence) VALUES (400103, 400001, 'OD', 3, 'OD', 'READ after the last DATA item.', 'ADD', NULL, NULL, 'ERROR', NULL, 'INFERRED');
INSERT INTO error (id, layer_id, code, number, message, description, operation, redefines_id, trappable, severity, behaviour, evidence) VALUES (400104, 400001, 'FC', 4, 'FC', 'USR when its vector at 004BH has not been patched; SIN, COS or ATN removed at cold start; LOG of a number <= 0; a negative number raised to a non-integer power.', 'ADD', NULL, NULL, 'ERROR', NULL, 'INFERRED');
INSERT INTO error (id, layer_id, code, number, message, description, operation, redefines_id, trappable, severity, behaviour, evidence) VALUES (400105, 400001, 'OV', 5, 'OV', 'Floating-point overflow (multiplication, division, EXP and the power). This error also runs CLEAR.', 'ADD', NULL, NULL, 'ERROR', NULL, 'INFERRED');
INSERT INTO error (id, layer_id, code, number, message, description, operation, redefines_id, trappable, severity, behaviour, evidence) VALUES (400106, 400001, 'OC', 6, 'OC', 'Out of memory: no room for a line, a variable or an array (STREND above the stack pointer minus 12), or the stack has overwritten the sentinel at STREND (checked before every statement).', 'ADD', NULL, NULL, 'ERROR', NULL, 'INFERRED');
INSERT INTO error (id, layer_id, code, number, message, description, operation, redefines_id, trappable, severity, behaviour, evidence) VALUES (400107, 400001, 'US', 7, 'US', 'GOTO, GOSUB, ON...GOTO, IF...THEN or RUN to a line that does not exist.', 'ADD', NULL, NULL, 'ERROR', NULL, 'INFERRED');
INSERT INTO error (id, layer_id, code, number, message, description, operation, redefines_id, trappable, severity, behaviour, evidence) VALUES (400108, 400001, 'BS', 8, 'BS', 'Array subscript below 0 or above the last element.', 'ADD', NULL, NULL, 'ERROR', NULL, 'INFERRED');
INSERT INTO error (id, layer_id, code, number, message, description, operation, redefines_id, trappable, severity, behaviour, evidence) VALUES (400109, 400001, 'FN', 9, 'FN', 'NEXT names a variable that is not the one of the FOR frame on top of the stack.', 'ADD', NULL, NULL, 'ERROR', NULL, 'INFERRED');
INSERT INTO error (id, layer_id, code, number, message, description, operation, redefines_id, trappable, severity, behaviour, evidence) VALUES (400110, 400001, 'DD', 10, 'DD', 'DIM of an array that already exists (also one created without DIM).', 'ADD', NULL, NULL, 'ERROR', NULL, 'INFERRED');
INSERT INTO error (id, layer_id, code, number, message, description, operation, redefines_id, trappable, severity, behaviour, evidence) VALUES (400111, 400001, '/0', 11, '/0', 'Division by zero.', 'ADD', NULL, NULL, 'ERROR', NULL, 'INFERRED');
INSERT INTO error (id, layer_id, code, number, message, description, operation, redefines_id, trappable, severity, behaviour, evidence) VALUES (400112, 400001, 'NF', 12, 'NF', 'NEXT when the frame on top of the stack is not a FOR frame.', 'ADD', NULL, NULL, 'ERROR', NULL, 'INFERRED');
INSERT INTO error (id, layer_id, code, number, message, description, operation, redefines_id, trappable, severity, behaviour, evidence) VALUES (400113, 400001, 'NP', 13, 'NP', 'RUN without a line number when there is no program.', 'ADD', NULL, NULL, 'ERROR', NULL, 'INFERRED');
INSERT INTO error_rule (layer_id, selector, selector_value, error_code, cause, verified, evidence) VALUES (400001, 'PARAMETER_KIND', 'NUM_EXPR', 'SN', 'The expression is malformed (missing operand, parenthesis or operator).', 0, 'INFERRED');
INSERT INTO error_rule (layer_id, selector, selector_value, error_code, cause, verified, evidence) VALUES (400001, 'PARAMETER_KIND', 'NUM_EXPR', 'OV', 'A calculation in the expression overflows.', 0, 'INFERRED');
INSERT INTO error_rule (layer_id, selector, selector_value, error_code, cause, verified, evidence) VALUES (400001, 'PARAMETER_KIND', 'NUM_EXPR', '/0', 'A division by zero in the expression.', 0, 'INFERRED');
INSERT INTO error_rule (layer_id, selector, selector_value, error_code, cause, verified, evidence) VALUES (400001, 'PARAMETER_KIND', 'NUM_EXPR', 'FC', 'A function in the expression gives FC (LOG, USR, removed SIN/COS/ATN, power of a negative number).', 0, 'INFERRED');
INSERT INTO error_rule (layer_id, selector, selector_value, error_code, cause, verified, evidence) VALUES (400001, 'PARAMETER_KIND', 'NUM_EXPR', 'BS', 'An array element in the expression has a subscript out of range.', 0, 'INFERRED');
INSERT INTO error_rule (layer_id, selector, selector_value, error_code, cause, verified, evidence) VALUES (400001, 'PARAMETER_KIND', 'NUM_EXPR', 'OC', 'A variable or array met for the first time is created and there is no room for it.', 0, 'INFERRED');
INSERT INTO error_rule (layer_id, selector, selector_value, error_code, cause, verified, evidence) VALUES (400001, 'PARAMETER_KIND', 'ARRAY_ELEMENT', 'BS', 'Subscript below 0 or above the last element.', 0, 'INFERRED');
INSERT INTO error_rule (layer_id, selector, selector_value, error_code, cause, verified, evidence) VALUES (400001, 'PARAMETER_KIND', 'ARRAY_ELEMENT', 'OC', 'The array is created (11 elements) the first time and there is no room.', 0, 'INFERRED');
INSERT INTO error_rule (layer_id, selector, selector_value, error_code, cause, verified, evidence) VALUES (400001, 'PARAMETER_KIND', 'NUM_VAR', 'OC', 'A new variable is created and there is no room for it.', 0, 'INFERRED');
INSERT INTO error_rule (layer_id, selector, selector_value, error_code, cause, verified, evidence) VALUES (400001, 'PARAMETER_KIND', 'NUM_VAR', 'SN', 'The name does not start with a letter.', 0, 'INFERRED');
INSERT INTO error_rule (layer_id, selector, selector_value, error_code, cause, verified, evidence) VALUES (400001, 'PARAMETER_KIND', 'LINE_NUMBER', 'SN', 'The number is above 32759.', 0, 'INFERRED');
INSERT INTO error_rule (layer_id, selector, selector_value, error_code, cause, verified, evidence) VALUES (400001, 'OPERATOR_CLASS', 'ARITHMETIC', 'OV', 'The result overflows.', 0, 'INFERRED');
INSERT INTO control_structure (id, layer_id, kind_id, storage, location, frame_size, depth_limit, max_depth, overflow_error, underflow_error, description, evidence, operation, redefines_id) SELECT 400001, 400001, id, 'MACHINE_STACK', 'The 8080 stack, shared with the interpreter, between the sentinel at STREND and MEMTOP.', 18, 'MEMORY', NULL, 'OC', 'NF', 'FOR assigns the start value (through LET), evaluates limit and step once and pushes an 18-byte frame marked by the FOR token 82H, then goes on with the next statement: there is no test before the first pass. NEXT checks the frame on top of the stack (NF if it is not a FOR frame, FN if the variable named is another), adds the step, stores the variable, compares with the limit taking the sign of the step, and either goes back to the end of the FOR statement or removes the frame. FOR does not search the stack for an open loop on the same variable. Overflow is noticed by the sentinel check before the next statement (OC). Errors, RUN, CLEAR and entering a line reset the stack to MEMTOP. A GOTO out of a loop leaves its frame on the stack.', 'INFERRED', 'ADD', NULL FROM control_structure_kind WHERE code = 'FOR';
INSERT INTO control_structure_field (control_structure_id, position, name, offset, size, byte_order, description, evidence) VALUES (400001, 1, 'Unused', 0, 1, NULL, 'Low byte of the word that holds the marker.', 'INFERRED');
INSERT INTO control_structure_field (control_structure_id, position, name, offset, size, byte_order, description, evidence) VALUES (400001, 2, 'Marker', 1, 1, NULL, '82H, the FOR token.', 'INFERRED');
INSERT INTO control_structure_field (control_structure_id, position, name, offset, size, byte_order, description, evidence) VALUES (400001, 3, 'Variable address', 2, 2, 'LITTLE', 'Address of the value of the loop variable.', 'INFERRED');
INSERT INTO control_structure_field (control_structure_id, position, name, offset, size, byte_order, description, evidence) VALUES (400001, 4, 'Flags', 4, 1, NULL, 'Not used (pushed with PUSH PSW).', 'INFERRED');
INSERT INTO control_structure_field (control_structure_id, position, name, offset, size, byte_order, description, evidence) VALUES (400001, 5, 'Step sign', 5, 1, NULL, '01H positive, FFH negative, 00H zero.', 'INFERRED');
INSERT INTO control_structure_field (control_structure_id, position, name, offset, size, byte_order, description, evidence) VALUES (400001, 6, 'Step', 6, 4, NULL, 'Value of STEP (1 if omitted). 4-byte number pushed as two words: in memory mantissa middle, mantissa low, exponent, mantissa high (neither big nor little endian).', 'INFERRED');
INSERT INTO control_structure_field (control_structure_id, position, name, offset, size, byte_order, description, evidence) VALUES (400001, 7, 'Limit', 10, 4, NULL, 'Value after TO. 4-byte number pushed as two words: in memory mantissa middle, mantissa low, exponent, mantissa high (neither big nor little endian).', 'INFERRED');
INSERT INTO control_structure_field (control_structure_id, position, name, offset, size, byte_order, description, evidence) VALUES (400001, 8, 'Line number', 14, 2, 'LITTLE', 'Line of the FOR statement (restored into CURLIN by NEXT).', 'INFERRED');
INSERT INTO control_structure_field (control_structure_id, position, name, offset, size, byte_order, description, evidence) VALUES (400001, 9, 'Text pointer', 16, 2, 'LITTLE', 'End of the FOR statement (its 00H or `:`), where the next pass starts.', 'INFERRED');
INSERT INTO control_structure (id, layer_id, kind_id, storage, location, frame_size, depth_limit, max_depth, overflow_error, underflow_error, description, evidence, operation, redefines_id) SELECT 400002, 400001, id, 'MACHINE_STACK', 'The 8080 stack, shared with the interpreter, between the sentinel at STREND and MEMTOP.', 6, 'MEMORY', NULL, 'OC', 'RG', 'GOSUB pushes a 6-byte frame marked by the GOSUB token 98H and jumps to the line. RETURN checks the frame on top of the stack (RG if it is not a GOSUB frame, for example an open FOR inside the subroutine), restores the line number and continues after the GOSUB statement. Only memory limits the depth; recursion is allowed.', 'INFERRED', 'ADD', NULL FROM control_structure_kind WHERE code = 'GOSUB';
INSERT INTO control_structure_field (control_structure_id, position, name, offset, size, byte_order, description, evidence) VALUES (400002, 1, 'Unused', 0, 1, NULL, 'Low byte of the word that holds the marker.', 'INFERRED');
INSERT INTO control_structure_field (control_structure_id, position, name, offset, size, byte_order, description, evidence) VALUES (400002, 2, 'Marker', 1, 1, NULL, '98H, the GOSUB token.', 'INFERRED');
INSERT INTO control_structure_field (control_structure_id, position, name, offset, size, byte_order, description, evidence) VALUES (400002, 3, 'Line number', 2, 2, 'LITTLE', 'Line of the GOSUB statement.', 'INFERRED');
INSERT INTO control_structure_field (control_structure_id, position, name, offset, size, byte_order, description, evidence) VALUES (400002, 4, 'Text pointer', 4, 2, 'LITTLE', 'Position after the GOSUB token; RETURN skips the rest of the statement from there.', 'INFERRED');
INSERT INTO feature (layer_id, feature_kind_id, value, evidence, verified, notes, operation, redefines_id) SELECT 400001, k.id, '0-32759', 'INFERRED', 0, 'BASIC 1.0. A larger number gives SN. The parser accepts the minimum 0; whether line 0 behaves like the others is da verificare. [1]', 'ADD', NULL FROM feature_kind k WHERE k.code = 'LINE_NUMBERS';
INSERT INTO feature (layer_id, feature_kind_id, value, evidence, verified, notes, operation, redefines_id) SELECT 400001, k.id, 'FLOATING_POINT', 'INFERRED', 0, NULL, 'ADD', NULL FROM feature_kind k WHERE k.code = 'DEFAULT_NUMERIC_TYPE';
INSERT INTO feature (layer_id, feature_kind_id, value, evidence, verified, notes, operation, redefines_id) SELECT 400001, k.id, 'NONE', 'INFERRED', 0, NULL, 'ADD', NULL FROM feature_kind k WHERE k.code = 'TYPE_DECLARATION';
INSERT INTO feature (layer_id, feature_kind_id, value, evidence, verified, notes, operation, redefines_id) SELECT 400001, k.id, 'NOT_STATED', 'INFERRED', 0, NULL, 'ADD', NULL FROM feature_kind k WHERE k.code = 'MIXED_NUMERIC_MODES';
INSERT INTO feature (layer_id, feature_kind_id, value, evidence, verified, notes, operation, redefines_id) SELECT 400001, k.id, 'YES', 'INFERRED', 0, NULL, 'ADD', NULL FROM feature_kind k WHERE k.code = 'MULTIPLE_STATEMENTS';
INSERT INTO feature (layer_id, feature_kind_id, value, evidence, verified, notes, operation, redefines_id) SELECT 400001, k.id, 'COLON', 'INFERRED', 0, NULL, 'ADD', NULL FROM feature_kind k WHERE k.code = 'STATEMENT_SEPARATOR';
INSERT INTO feature (layer_id, feature_kind_id, value, evidence, verified, notes, operation, redefines_id) SELECT 400001, k.id, 'OPTIONAL', 'INFERRED', 0, NULL, 'ADD', NULL FROM feature_kind k WHERE k.code = 'LET';
INSERT INTO feature (layer_id, feature_kind_id, value, evidence, verified, notes, operation, redefines_id) SELECT 400001, k.id, 'None', 'INFERRED', 0, 'Relational signs work only in IF; a comparison has no value of its own. [1]', 'ADD', NULL FROM feature_kind k WHERE k.code = 'TRUE_VALUE';
INSERT INTO feature (layer_id, feature_kind_id, value, evidence, verified, notes, operation, redefines_id) SELECT 400001, k.id, 'None', 'INFERRED', 0, NULL, 'ADD', NULL FROM feature_kind k WHERE k.code = 'FALSE_VALUE';
INSERT INTO feature (layer_id, feature_kind_id, value, evidence, verified, notes, operation, redefines_id) SELECT 400001, k.id, 'SEQUENCE', 'INFERRED', 0, '`<=`, `>=` and `<>` are read as two tokens whose bit masks are combined (table at 004EH). [1] @ $004E', 'ADD', NULL FROM feature_kind k WHERE k.code = 'RELATIONAL_COMPOUND';
INSERT INTO feature (layer_id, feature_kind_id, value, evidence, verified, notes, operation, redefines_id) SELECT 400001, k.id, 'YES', 'INFERRED', 0, '`=<`, `=>` and `><` give the same masks as the normal forms. Blanks between the signs are accepted, a repeated sign counts once (`<<` is `<`) and `<=>` is always true. [1]', 'ADD', NULL FROM feature_kind k WHERE k.code = 'RELATIONAL_REVERSED';
INSERT INTO feature (layer_id, feature_kind_id, value, evidence, verified, notes, operation, redefines_id) SELECT 400001, k.id, 'FLOOR', 'INFERRED', 0, 'INT(-1.5) = -2. The same routine converts subscripts, TAB and the ON index. [1]', 'ADD', NULL FROM feature_kind k WHERE k.code = 'INTEGER_CONVERSION';
INSERT INTO feature (layer_id, feature_kind_id, value, evidence, verified, notes, operation, redefines_id) SELECT 400001, k.id, 'YES', 'INFERRED', 0, NULL, 'ADD', NULL FROM feature_kind k WHERE k.code = 'FOR_RUNS_ONCE';
INSERT INTO feature (layer_id, feature_kind_id, value, evidence, verified, notes, operation, redefines_id) SELECT 400001, k.id, 'YES', 'INFERRED', 0, 'NEXT adds the step to the current value of the variable. [1]', 'ADD', NULL FROM feature_kind k WHERE k.code = 'FOR_VARIABLE_CHANGEABLE';
INSERT INTO feature (layer_id, feature_kind_id, value, evidence, verified, notes, operation, redefines_id) SELECT 400001, k.id, 'TYPED_IN_FULL', 'INFERRED', 0, NULL, 'ADD', NULL FROM feature_kind k WHERE k.code = 'MODAL_KEYBOARD';
INSERT INTO feature (layer_id, feature_kind_id, value, evidence, verified, notes, operation, redefines_id) SELECT 400001, k.id, '14 columns', 'INFERRED', 0, 'The terminal line is broken at column 70. [1]', 'ADD', NULL FROM feature_kind k WHERE k.code = 'TAB_ZONE_WIDTH';
INSERT INTO feature (layer_id, feature_kind_id, value, evidence, verified, notes, operation, redefines_id) SELECT 400001, k.id, 'NO', 'INFERRED', 0, NULL, 'ADD', NULL FROM feature_kind k WHERE k.code = 'VARIABLE_TAB_STOPS';
INSERT INTO feature (layer_id, feature_kind_id, value, evidence, verified, notes, operation, redefines_id) SELECT 400001, k.id, '0', 'INFERRED', 0, 'DIM A(n) creates A(0) to A(n). [1]', 'ADD', NULL FROM feature_kind k WHERE k.code = 'ARRAY_BASE';
INSERT INTO feature (layer_id, feature_kind_id, value, evidence, verified, notes, operation, redefines_id) SELECT 400001, k.id, 'NONE', 'INFERRED', 0, 'Strings exist only as literals in PRINT. [1]', 'ADD', NULL FROM feature_kind k WHERE k.code = 'STRING_STORAGE';
INSERT INTO feature (layer_id, feature_kind_id, value, evidence, verified, notes, operation, redefines_id) SELECT 400001, k.id, 'Not applicable', 'INFERRED', 0, NULL, 'ADD', NULL FROM feature_kind k WHERE k.code = 'STRING_TERMINATOR';
INSERT INTO feature (layer_id, feature_kind_id, value, evidence, verified, notes, operation, redefines_id) SELECT 400001, k.id, 'ABOVE_SIZE', 'INFERRED', 0, 'Up to 11 elements (0 to 10) exist without DIM. [1]', 'ADD', NULL FROM feature_kind k WHERE k.code = 'DIM_REQUIREMENT';
INSERT INTO feature (layer_id, feature_kind_id, value, evidence, verified, notes, operation, redefines_id) SELECT 400001, k.id, '1', 'INFERRED', 0, NULL, 'ADD', NULL FROM feature_kind k WHERE k.code = 'MAX_ARRAY_DIMENSIONS';
INSERT INTO feature (layer_id, feature_kind_id, value, evidence, verified, notes, operation, redefines_id) SELECT 400001, k.id, 'NOT_APPLICABLE', 'INFERRED', 0, NULL, 'ADD', NULL FROM feature_kind k WHERE k.code = 'STRINGS_AS_ARRAYS';
INSERT INTO feature (layer_id, feature_kind_id, value, evidence, verified, notes, operation, redefines_id) SELECT 400001, k.id, 'NO', 'INFERRED', 0, 'Arrays and simple variables with the same name are separate. [1]', 'ADD', NULL FROM feature_kind k WHERE k.code = 'SHARED_NAME_SPACE';
INSERT INTO feature (layer_id, feature_kind_id, value, evidence, verified, notes, operation, redefines_id) SELECT 400001, k.id, '69 characters', 'INFERRED', 0, 'The line number is counted. The 70th character cancels the line and starts a new one. [1]', 'ADD', NULL FROM feature_kind k WHERE k.code = 'LINE_MAX_CHARS';
INSERT INTO feature (layer_id, feature_kind_id, value, evidence, verified, notes, operation, redefines_id) SELECT 400001, k.id, 'YES', 'INFERRED', 0, 'A negative step is allowed. STEP 0 ends the loop only when the variable equals the limit. [1]', 'ADD', NULL FROM feature_kind k WHERE k.code = 'FOR_STEP';
INSERT INTO feature (layer_id, feature_kind_id, value, evidence, verified, notes, operation, redefines_id) SELECT 400001, k.id, 'OPTIONAL', 'INFERRED', 0, 'NEXT without a variable closes the innermost loop. [1]', 'ADD', NULL FROM feature_kind k WHERE k.code = 'NEXT_VARIABLE';
INSERT INTO feature (layer_id, feature_kind_id, value, evidence, verified, notes, operation, redefines_id) SELECT 400001, k.id, 'ONCE_AT_FOR', 'INFERRED', 0, NULL, 'ADD', NULL FROM feature_kind k WHERE k.code = 'FOR_LIMIT_EVALUATED';
INSERT INTO feature (layer_id, feature_kind_id, value, evidence, verified, notes, operation, redefines_id) SELECT 400001, k.id, 'FIRST_PAST_LIMIT', 'INFERRED', 0, 'FOR I=1 TO 10 leaves I = 11. [1]', 'ADD', NULL FROM feature_kind k WHERE k.code = 'FOR_VALUE_AFTER_LOOP';
INSERT INTO feature (layer_id, feature_kind_id, value, evidence, verified, notes, operation, redefines_id) SELECT 400001, k.id, 'TOP_FRAME_ONLY', 'INFERRED', 0, 'NEXT checks only the top frame: NF if it is not a FOR frame, FN if its variable is not the one named. [1]', 'ADD', NULL FROM feature_kind k WHERE k.code = 'FOR_NESTING_CHECK';
INSERT INTO feature (layer_id, feature_kind_id, value, evidence, verified, notes, operation, redefines_id) SELECT 400001, k.id, 'NESTED', 'INFERRED', 0, 'FOR does not look for an open loop on the same variable. [1]', 'ADD', NULL FROM feature_kind k WHERE k.code = 'FOR_REENTRY';
INSERT INTO feature (layer_id, feature_kind_id, value, evidence, verified, notes, operation, redefines_id) SELECT 400001, k.id, 'YES', 'INFERRED', 0, 'Only memory limits the depth. [1]', 'ADD', NULL FROM feature_kind k WHERE k.code = 'GOSUB_NESTING';
INSERT INTO feature (layer_id, feature_kind_id, value, evidence, verified, notes, operation, redefines_id) SELECT 400001, k.id, 'YES', 'INFERRED', 0, NULL, 'ADD', NULL FROM feature_kind k WHERE k.code = 'GOSUB_RECURSION';

INSERT INTO keyword (id, layer_id, text, notes, operation, redefines_id, evidence) VALUES (400001, 400001, 'END', 'ROM table at 0060H, last character of each word with bit 7 set, end byte 00H. Token = 80H + 2 * position in the table (checked on the syntax checks: ''='' B4H, TO ACH, STEP B0H, THEN AEH, GOTO 90H). The statement tokens 80H-A8H index the dispatch table at 00FFH, the function tokens C2H-D4H the one at 00EBH.', 'ADD', NULL, 'INFERRED');
INSERT INTO token (keyword_id, machine_id, hex_value, evidence) VALUES (400001, 400001, '80', 'INFERRED');
INSERT INTO keyword (id, layer_id, text, notes, operation, redefines_id, evidence) VALUES (400002, 400001, 'FOR', NULL, 'ADD', NULL, 'INFERRED');
INSERT INTO token (keyword_id, machine_id, hex_value, evidence) VALUES (400002, 400001, '82', 'INFERRED');
INSERT INTO keyword (id, layer_id, text, notes, operation, redefines_id, evidence) VALUES (400003, 400001, 'NEXT', NULL, 'ADD', NULL, 'INFERRED');
INSERT INTO token (keyword_id, machine_id, hex_value, evidence) VALUES (400003, 400001, '84', 'INFERRED');
INSERT INTO keyword (id, layer_id, text, notes, operation, redefines_id, evidence) VALUES (400004, 400001, 'DATA', NULL, 'ADD', NULL, 'INFERRED');
INSERT INTO token (keyword_id, machine_id, hex_value, evidence) VALUES (400004, 400001, '86', 'INFERRED');
INSERT INTO keyword (id, layer_id, text, notes, operation, redefines_id, evidence) VALUES (400005, 400001, 'INPUT', NULL, 'ADD', NULL, 'INFERRED');
INSERT INTO token (keyword_id, machine_id, hex_value, evidence) VALUES (400005, 400001, '88', 'INFERRED');
INSERT INTO keyword (id, layer_id, text, notes, operation, redefines_id, evidence) VALUES (400006, 400001, 'DIM', NULL, 'ADD', NULL, 'INFERRED');
INSERT INTO token (keyword_id, machine_id, hex_value, evidence) VALUES (400006, 400001, '8A', 'INFERRED');
INSERT INTO keyword (id, layer_id, text, notes, operation, redefines_id, evidence) VALUES (400007, 400001, 'READ', NULL, 'ADD', NULL, 'INFERRED');
INSERT INTO token (keyword_id, machine_id, hex_value, evidence) VALUES (400007, 400001, '8C', 'INFERRED');
INSERT INTO keyword (id, layer_id, text, notes, operation, redefines_id, evidence) VALUES (400008, 400001, 'LET', NULL, 'ADD', NULL, 'INFERRED');
INSERT INTO token (keyword_id, machine_id, hex_value, evidence) VALUES (400008, 400001, '8E', 'INFERRED');
INSERT INTO keyword (id, layer_id, text, notes, operation, redefines_id, evidence) VALUES (400009, 400001, 'GOTO', NULL, 'ADD', NULL, 'INFERRED');
INSERT INTO token (keyword_id, machine_id, hex_value, evidence) VALUES (400009, 400001, '90', 'INFERRED');
INSERT INTO keyword (id, layer_id, text, notes, operation, redefines_id, evidence) VALUES (400010, 400001, 'RUN', NULL, 'ADD', NULL, 'INFERRED');
INSERT INTO token (keyword_id, machine_id, hex_value, evidence) VALUES (400010, 400001, '92', 'INFERRED');
INSERT INTO keyword (id, layer_id, text, notes, operation, redefines_id, evidence) VALUES (400011, 400001, 'IF', NULL, 'ADD', NULL, 'INFERRED');
INSERT INTO token (keyword_id, machine_id, hex_value, evidence) VALUES (400011, 400001, '94', 'INFERRED');
INSERT INTO keyword (id, layer_id, text, notes, operation, redefines_id, evidence) VALUES (400012, 400001, 'RESTORE', NULL, 'ADD', NULL, 'INFERRED');
INSERT INTO token (keyword_id, machine_id, hex_value, evidence) VALUES (400012, 400001, '96', 'INFERRED');
INSERT INTO keyword (id, layer_id, text, notes, operation, redefines_id, evidence) VALUES (400013, 400001, 'GOSUB', NULL, 'ADD', NULL, 'INFERRED');
INSERT INTO token (keyword_id, machine_id, hex_value, evidence) VALUES (400013, 400001, '98', 'INFERRED');
INSERT INTO keyword (id, layer_id, text, notes, operation, redefines_id, evidence) VALUES (400014, 400001, 'RETURN', NULL, 'ADD', NULL, 'INFERRED');
INSERT INTO token (keyword_id, machine_id, hex_value, evidence) VALUES (400014, 400001, '9A', 'INFERRED');
INSERT INTO keyword (id, layer_id, text, notes, operation, redefines_id, evidence) VALUES (400015, 400001, 'ON', NULL, 'ADD', NULL, 'INFERRED');
INSERT INTO token (keyword_id, machine_id, hex_value, evidence) VALUES (400015, 400001, '9C', 'INFERRED');
INSERT INTO keyword (id, layer_id, text, notes, operation, redefines_id, evidence) VALUES (400016, 400001, 'REM', NULL, 'ADD', NULL, 'INFERRED');
INSERT INTO token (keyword_id, machine_id, hex_value, evidence) VALUES (400016, 400001, '9E', 'INFERRED');
INSERT INTO keyword (id, layer_id, text, notes, operation, redefines_id, evidence) VALUES (400017, 400001, 'STOP', NULL, 'ADD', NULL, 'INFERRED');
INSERT INTO token (keyword_id, machine_id, hex_value, evidence) VALUES (400017, 400001, 'A0', 'INFERRED');
INSERT INTO keyword (id, layer_id, text, notes, operation, redefines_id, evidence) VALUES (400018, 400001, 'PRINT', NULL, 'ADD', NULL, 'INFERRED');
INSERT INTO token (keyword_id, machine_id, hex_value, evidence) VALUES (400018, 400001, 'A2', 'INFERRED');
INSERT INTO keyword (id, layer_id, text, notes, operation, redefines_id, evidence) VALUES (400019, 400001, 'LIST', NULL, 'ADD', NULL, 'INFERRED');
INSERT INTO token (keyword_id, machine_id, hex_value, evidence) VALUES (400019, 400001, 'A4', 'INFERRED');
INSERT INTO keyword (id, layer_id, text, notes, operation, redefines_id, evidence) VALUES (400020, 400001, 'CLEAR', NULL, 'ADD', NULL, 'INFERRED');
INSERT INTO token (keyword_id, machine_id, hex_value, evidence) VALUES (400020, 400001, 'A6', 'INFERRED');
INSERT INTO keyword (id, layer_id, text, notes, operation, redefines_id, evidence) VALUES (400021, 400001, 'SCRATCH', NULL, 'ADD', NULL, 'INFERRED');
INSERT INTO token (keyword_id, machine_id, hex_value, evidence) VALUES (400021, 400001, 'A8', 'INFERRED');
INSERT INTO keyword (id, layer_id, text, notes, operation, redefines_id, evidence) VALUES (400022, 400001, 'TAB(', 'The parenthesis is part of the reserved word.', 'ADD', NULL, 'INFERRED');
INSERT INTO token (keyword_id, machine_id, hex_value, evidence) VALUES (400022, 400001, 'AA', 'INFERRED');
INSERT INTO keyword (id, layer_id, text, notes, operation, redefines_id, evidence) VALUES (400023, 400001, 'TO', NULL, 'ADD', NULL, 'INFERRED');
INSERT INTO token (keyword_id, machine_id, hex_value, evidence) VALUES (400023, 400001, 'AC', 'INFERRED');
INSERT INTO keyword (id, layer_id, text, notes, operation, redefines_id, evidence) VALUES (400024, 400001, 'THEN', NULL, 'ADD', NULL, 'INFERRED');
INSERT INTO token (keyword_id, machine_id, hex_value, evidence) VALUES (400024, 400001, 'AE', 'INFERRED');
INSERT INTO keyword (id, layer_id, text, notes, operation, redefines_id, evidence) VALUES (400025, 400001, 'STEP', NULL, 'ADD', NULL, 'INFERRED');
INSERT INTO token (keyword_id, machine_id, hex_value, evidence) VALUES (400025, 400001, 'B0', 'INFERRED');
INSERT INTO keyword (id, layer_id, text, notes, operation, redefines_id, evidence) VALUES (400026, 400001, '<', 'Relational: only in IF; combined with = and > in any order (bit mask table at 004EH: 01, 02, 04).', 'ADD', NULL, 'INFERRED');
INSERT INTO token (keyword_id, machine_id, hex_value, evidence) VALUES (400026, 400001, 'B2', 'INFERRED');
INSERT INTO keyword (id, layer_id, text, notes, operation, redefines_id, evidence) VALUES (400027, 400001, '=', 'Relational in IF (bit 02H); also the assignment sign in LET and FOR.', 'ADD', NULL, 'INFERRED');
INSERT INTO token (keyword_id, machine_id, hex_value, evidence) VALUES (400027, 400001, 'B4', 'INFERRED');
INSERT INTO keyword (id, layer_id, text, notes, operation, redefines_id, evidence) VALUES (400028, 400001, '>', 'Relational: only in IF; combined with < and = in any order.', 'ADD', NULL, 'INFERRED');
INSERT INTO token (keyword_id, machine_id, hex_value, evidence) VALUES (400028, 400001, 'B6', 'INFERRED');
INSERT INTO keyword (id, layer_id, text, notes, operation, redefines_id, evidence) VALUES (400029, 400001, '+', 'Also crunched in numbers: the sign of an exponent is stored as this token.', 'ADD', NULL, 'INFERRED');
INSERT INTO token (keyword_id, machine_id, hex_value, evidence) VALUES (400029, 400001, 'B8', 'INFERRED');
INSERT INTO keyword (id, layer_id, text, notes, operation, redefines_id, evidence) VALUES (400030, 400001, '-', 'Also crunched in numbers: the sign of an exponent is stored as this token.', 'ADD', NULL, 'INFERRED');
INSERT INTO token (keyword_id, machine_id, hex_value, evidence) VALUES (400030, 400001, 'BA', 'INFERRED');
INSERT INTO keyword (id, layer_id, text, notes, operation, redefines_id, evidence) VALUES (400031, 400001, '*', NULL, 'ADD', NULL, 'INFERRED');
INSERT INTO token (keyword_id, machine_id, hex_value, evidence) VALUES (400031, 400001, 'BC', 'INFERRED');
INSERT INTO keyword (id, layer_id, text, notes, operation, redefines_id, evidence) VALUES (400032, 400001, '/', NULL, 'ADD', NULL, 'INFERRED');
INSERT INTO token (keyword_id, machine_id, hex_value, evidence) VALUES (400032, 400001, 'BE', 'INFERRED');
INSERT INTO keyword (id, layer_id, text, notes, operation, redefines_id, evidence) VALUES (400033, 400001, '^', NULL, 'ADD', NULL, 'INFERRED');
INSERT INTO token (keyword_id, machine_id, hex_value, evidence) VALUES (400033, 400001, 'C0', 'INFERRED');
INSERT INTO keyword (id, layer_id, text, notes, operation, redefines_id, evidence) VALUES (400034, 400001, 'SGN', NULL, 'ADD', NULL, 'INFERRED');
INSERT INTO token (keyword_id, machine_id, hex_value, evidence) VALUES (400034, 400001, 'C2', 'INFERRED');
INSERT INTO keyword (id, layer_id, text, notes, operation, redefines_id, evidence) VALUES (400035, 400001, 'INT', NULL, 'ADD', NULL, 'INFERRED');
INSERT INTO token (keyword_id, machine_id, hex_value, evidence) VALUES (400035, 400001, 'C4', 'INFERRED');
INSERT INTO keyword (id, layer_id, text, notes, operation, redefines_id, evidence) VALUES (400036, 400001, 'ABS', NULL, 'ADD', NULL, 'INFERRED');
INSERT INTO token (keyword_id, machine_id, hex_value, evidence) VALUES (400036, 400001, 'C6', 'INFERRED');
INSERT INTO keyword (id, layer_id, text, notes, operation, redefines_id, evidence) VALUES (400037, 400001, 'LOG', NULL, 'ADD', NULL, 'INFERRED');
INSERT INTO token (keyword_id, machine_id, hex_value, evidence) VALUES (400037, 400001, 'C8', 'INFERRED');
INSERT INTO keyword (id, layer_id, text, notes, operation, redefines_id, evidence) VALUES (400038, 400001, 'EXP', NULL, 'ADD', NULL, 'INFERRED');
INSERT INTO token (keyword_id, machine_id, hex_value, evidence) VALUES (400038, 400001, 'CA', 'INFERRED');
INSERT INTO keyword (id, layer_id, text, notes, operation, redefines_id, evidence) VALUES (400039, 400001, 'RND', NULL, 'ADD', NULL, 'INFERRED');
INSERT INTO token (keyword_id, machine_id, hex_value, evidence) VALUES (400039, 400001, 'CC', 'INFERRED');
INSERT INTO keyword (id, layer_id, text, notes, operation, redefines_id, evidence) VALUES (400040, 400001, 'USR', NULL, 'ADD', NULL, 'INFERRED');
INSERT INTO token (keyword_id, machine_id, hex_value, evidence) VALUES (400040, 400001, 'CE', 'INFERRED');
INSERT INTO keyword (id, layer_id, text, notes, operation, redefines_id, evidence) VALUES (400041, 400001, 'COS', NULL, 'ADD', NULL, 'INFERRED');
INSERT INTO token (keyword_id, machine_id, hex_value, evidence) VALUES (400041, 400001, 'D0', 'INFERRED');
INSERT INTO keyword (id, layer_id, text, notes, operation, redefines_id, evidence) VALUES (400042, 400001, 'SIN', NULL, 'ADD', NULL, 'INFERRED');
INSERT INTO token (keyword_id, machine_id, hex_value, evidence) VALUES (400042, 400001, 'D2', 'INFERRED');
INSERT INTO keyword (id, layer_id, text, notes, operation, redefines_id, evidence) VALUES (400043, 400001, 'ATN', NULL, 'ADD', NULL, 'INFERRED');
INSERT INTO token (keyword_id, machine_id, hex_value, evidence) VALUES (400043, 400001, 'D4', 'INFERRED');

-- RUN
INSERT INTO entry (id, layer_id, name, category_id, description, notes, usage_mode, operation, redefines_id, difference_notes, evidence) VALUES (400001, 400001, 'RUN', 1, 'Clears the variables and runs the program, from the start or from a given line.', NULL, 'BOTH', 'ADD', NULL, NULL, 'INFERRED');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (430008, 'entry', 400001, 400001, NULL, NULL);
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence) VALUES (400001, 400001, 1, 'From the start', NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, 'INFERRED');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (430009, 'syntax_form', 400001, 400001, NULL, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (4000001, 400001, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (4000002, 400001, 4000001, 1, 'KEYWORD', 0, NULL, 400010);
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 400001, id, 'FULL', 'Also clears variables, arrays, DATA pointer and stack', 'INFERRED' FROM action WHERE code = 'PROG_RUN';
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence) VALUES (400002, 400001, 2, 'From a line', NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, 'INFERRED');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (430010, 'syntax_form', 400002, 400001, NULL, NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (400001, 400002, 'line', 'NONE', NULL, 'ERROR', 'Target line number.', 'INFERRED');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (4000003, 400002, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (4000004, 400002, 4000003, 1, 'KEYWORD', 0, NULL, 400010);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (4000005, 400002, 4000003, 2, 'PARAMETER', 0, NULL, 400001, 400001);
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 400002, id, 'FULL', NULL, 'INFERRED' FROM action WHERE code = 'PROG_RUN';
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, evidence, verified) VALUES (400001, 400001, 1, 'Run from the start', 'Run from the start.', '10 PRINT 1
20 PRINT 2
RUN', ' 1 
 2 
READY', 'INFERRED', 0);
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, evidence, verified) VALUES (400001, 400002, 2, 'Run from a line', 'Run from a line.', '10 PRINT 1
20 PRINT 2
RUN 20', ' 2 
READY', 'INFERRED', 0);
INSERT INTO entry_error (entry_id, form_id, parameter_id, error_code, operation, cause, verified, position, evidence) VALUES (400001, 400001, NULL, 'NP', 'ADD', 'No line number and no program in memory.', 0, 1, 'INFERRED');
INSERT INTO entry_error (entry_id, form_id, parameter_id, error_code, operation, cause, verified, position, evidence) VALUES (400001, 400002, NULL, 'US', 'ADD', 'The line given does not exist.', 0, 2, 'INFERRED');

-- LIST
INSERT INTO entry (id, layer_id, name, category_id, description, notes, usage_mode, operation, redefines_id, difference_notes, evidence) VALUES (400002, 400001, 'LIST', 1, 'Lists the program to the end, from the start or from a given line.', 'Tokens are printed as their reserved words, the other bytes as they are. It ends by returning to {{READY}}, so in a program it also stops the run.', 'BOTH', 'ADD', NULL, NULL, 'INFERRED');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (430011, 'entry', 400002, 400001, NULL, NULL);
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence) VALUES (400003, 400002, 1, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, 'INFERRED');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (430012, 'syntax_form', 400003, 400001, NULL, NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (400002, 400003, 'first', 'NONE', NULL, 'NEXT_LINE', 'First line of the range.', 'INFERRED');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (4000006, 400003, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (4000007, 400003, 4000006, 1, 'KEYWORD', 0, NULL, 400019);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (4000008, 400003, 4000006, 2, 'OPTIONAL', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (4000009, 400003, 4000008, 1, 'PARAMETER', 0, NULL, 400002, 400001);
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 400003, id, 'FULL', 'No end line', 'INFERRED' FROM action WHERE code = 'PROG_LIST';
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, evidence, verified) VALUES (400002, 400003, 1, 'List from a line', 'The listing starts from line 20 and goes to the end.', '10 PRINT 1
20 PRINT 2
LIST 20', '20 PRINT 2
READY', 'INFERRED', 0);
INSERT INTO entry_error (entry_id, form_id, parameter_id, error_code, operation, cause, verified, position, evidence) VALUES (400002, NULL, NULL, 'SN', 'ADD', 'The argument is not a line number.', 0, 1, 'INFERRED');

-- SCRATCH
INSERT INTO entry (id, layer_id, name, category_id, description, notes, usage_mode, operation, redefines_id, difference_notes, evidence) VALUES (400003, 400001, 'SCRATCH', 1, 'Erases program and variables.', 'Erases the program and then clears the variables. It ends by returning to {{READY}}, so in a program it also stops the run.', 'BOTH', 'ADD', NULL, NULL, 'INFERRED');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (430013, 'entry', 400003, 400001, NULL, NULL);
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence) VALUES (400004, 400003, 1, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, 'INFERRED');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (430014, 'syntax_form', 400004, 400001, NULL, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (4000010, 400004, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (4000011, 400004, 4000010, 1, 'KEYWORD', 0, NULL, 400021);
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 400004, id, 'FULL', NULL, 'INFERRED' FROM action WHERE code = 'PROG_NEW';
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, evidence, verified) VALUES (400003, 400004, 1, 'Erase the program', 'After SCRATCH the program is empty, so LIST prints nothing.', '10 PRINT 1
SCRATCH
LIST', 'READY
READY', 'INFERRED', 0);
INSERT INTO entry_error (entry_id, form_id, parameter_id, error_code, operation, cause, verified, position, evidence) VALUES (400003, NULL, NULL, 'SN', 'ADD', 'Anything after the keyword.', 0, 1, 'INFERRED');

-- CLEAR
INSERT INTO entry (id, layer_id, name, category_id, description, notes, usage_mode, operation, redefines_id, difference_notes, evidence) VALUES (400004, 400001, 'CLEAR', 1, 'Clears variables and arrays, restores the DATA pointer and empties the stack.', 'It ends by returning to {{READY}}, so in a program it also stops the run.', 'BOTH', 'ADD', NULL, NULL, 'INFERRED');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (430015, 'entry', 400004, 400001, NULL, NULL);
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence) VALUES (400005, 400004, 1, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, 'INFERRED');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (430016, 'syntax_form', 400005, 400001, NULL, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (4000012, 400005, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (4000013, 400005, 4000012, 1, 'KEYWORD', 0, NULL, 400020);
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 400005, id, 'FULL', NULL, 'INFERRED' FROM action WHERE code = 'VAR_CLEAR';
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, evidence, verified) VALUES (400004, 400005, 1, 'Clear the variables', 'After CLEAR the variable A is created again with value 0.', 'A=5
CLEAR
PRINT A', ' 0 ', 'INFERRED', 0);
INSERT INTO entry_error (entry_id, form_id, parameter_id, error_code, operation, cause, verified, position, evidence) VALUES (400004, NULL, NULL, 'SN', 'ADD', 'Anything after the keyword.', 0, 1, 'INFERRED');

-- LET
INSERT INTO entry (id, layer_id, name, category_id, description, notes, usage_mode, operation, redefines_id, difference_notes, evidence) VALUES (400005, 400001, 'LET', 1, 'Assigns the value of an expression to a variable or an array element.', NULL, 'BOTH', 'ADD', NULL, NULL, 'INFERRED');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (430017, 'entry', 400005, 400001, NULL, NULL);
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence) VALUES (400006, 400005, 1, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, 'INFERRED');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (430018, 'syntax_form', 400006, 400001, NULL, NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (400003, 400006, 'variable', 'NONE', NULL, NULL, 'Variable that receives the value.', 'INFERRED');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (400004, 400006, 'expression', 'NONE', NULL, NULL, 'Value assigned.', 'INFERRED');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (4000014, 400006, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (4000015, 400006, 4000014, 1, 'OPTIONAL', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (4000016, 400006, 4000015, 1, 'KEYWORD', 0, NULL, 400008);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (4000017, 400006, 4000014, 2, 'CHOICE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (4000018, 400006, 4000017, 1, 'PARAMETER', 0, NULL, 400003, 400005);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (4000019, 400006, 4000017, 2, 'PARAMETER', 0, NULL, 400003, 400007);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (4000020, 400006, 4000014, 3, 'KEYWORD', 0, NULL, 400027);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (4000021, 400006, 4000014, 4, 'PARAMETER', 0, NULL, 400004, 400004);
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 400006, id, 'FULL', 'LET can be omitted', 'INFERRED' FROM action WHERE code = 'VAR_LET';
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, evidence, verified) VALUES (400005, 400006, 1, 'Assignment with and without LET', 'Assignment with and without LET.', '10 LET A=2
20 B=A*3
30 PRINT A;B', ' 2  6 ', 'INFERRED', 0);
INSERT INTO entry_error (entry_id, form_id, parameter_id, error_code, operation, cause, verified, position, evidence) VALUES (400005, NULL, NULL, 'OC', 'ADD', 'No room for a new variable.', 0, 1, 'INFERRED');

-- PRINT
INSERT INTO entry (id, layer_id, name, category_id, description, notes, usage_mode, operation, redefines_id, difference_notes, evidence) VALUES (400006, 400001, 'PRINT', 1, 'Prints numbers, quoted strings and spaces on the terminal.', 'Numbers: 6 significant digits, no leading zero (`.5`), trailing zeros removed; outside 0.1 to 999999 the E format is used (`1E6`, `1E-5`: no plus sign). The terminal line is broken at column 70.', 'BOTH', 'ADD', NULL, NULL, 'INFERRED');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (430019, 'entry', 400006, 400001, NULL, NULL);
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence) VALUES (400007, 400006, 1, NULL, '`,` moves to the next zone of 14 columns, `;` joins the items; items can also follow each other with no separator. A `,` or `;` at the end suppresses the new line.', NULL, NULL, NULL, NULL, NULL, NULL, NULL, 'INFERRED');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (430020, 'syntax_form', 400007, 400001, NULL, NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (400005, 400007, 'item', 'NONE', NULL, NULL, 'Value or text to print; repeatable.', 'INFERRED');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (400006, 400007, 'text', 'NONE', NULL, NULL, 'Text printed as it is, written between quotes.', 'INFERRED');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (400007, 400007, 'column', 'TRUNCATE', NULL, NULL, 'Column to move to.', 'INFERRED');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (4000022, 400007, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (4000023, 400007, 4000022, 1, 'KEYWORD', 0, NULL, 400018);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, separator, min_occ, max_occ) VALUES (4000024, 400007, 4000022, 2, 'REPEAT', 1, NULL, NULL, 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (4000025, 400007, 4000024, 1, 'CHOICE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (4000026, 400007, 4000025, 1, 'PARAMETER', 0, NULL, 400005, 400004);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (4000027, 400007, 4000025, 2, 'PARAMETER', 0, NULL, 400006, 400003);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (4000028, 400007, 4000025, 3, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (4000029, 400007, 4000028, 1, 'KEYWORD', 0, NULL, 400022);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (4000030, 400007, 4000028, 2, 'PARAMETER', 1, NULL, 400007, 400004);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (4000031, 400007, 4000028, 3, 'LITERAL', 1, NULL, ')');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (4000032, 400007, 4000025, 4, 'LITERAL', 0, NULL, ',');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (4000033, 400007, 4000025, 5, 'LITERAL', 0, NULL, ';');
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 400007, id, 'FULL', NULL, 'INFERRED' FROM action WHERE code = 'IO_PRINT';
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 400007, id, 'FULL', 'TAB( and zones of 14 columns', 'INFERRED' FROM action WHERE code = 'IO_POSITION';
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 400007, id, 'PARTIAL', 'Fixed: 6 digits, E format outside 0.1-999999', 'INFERRED' FROM action WHERE code = 'IO_FORMAT';
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, evidence, verified) VALUES (400006, 400007, 1, 'Numbers, text, zones and TAB', 'A number has a space before and after it; the comma moves to the next zone of 14 columns; TAB(5) moves to column 5.', '10 PRINT "A=";5
20 PRINT 1,2
30 PRINT TAB(5);"X"', 'A= 5 
 1             2 
     X', 'INFERRED', 0);

-- INPUT
INSERT INTO entry (id, layer_id, name, category_id, description, notes, usage_mode, operation, redefines_id, difference_notes, evidence) VALUES (400007, 400001, 'INPUT', 1, 'Reads numbers typed at the terminal into variables.', 'Prints {{?}} and a space, then reads a line; values are separated by commas. If the line has fewer values than the variables, another {{?}} asks for the rest. The input line holds at most 69 characters: the 70th cancels it. `_` deletes the last character, `@` cancels the line.', 'BOTH', 'ADD', NULL, NULL, 'INFERRED');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (430021, 'entry', 400007, 400001, NULL, NULL);
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence) VALUES (400008, 400007, 1, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, 'INFERRED');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (430022, 'syntax_form', 400008, 400001, NULL, NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (400008, 400008, 'variable', 'NONE', NULL, NULL, 'Variable that receives the typed value; repeatable.', 'INFERRED');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (4000034, 400008, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (4000035, 400008, 4000034, 1, 'KEYWORD', 0, NULL, 400005);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, separator, min_occ, max_occ) VALUES (4000036, 400008, 4000034, 2, 'REPEAT', 1, NULL, ',', 1, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (4000037, 400008, 4000036, 1, 'CHOICE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (4000038, 400008, 4000037, 1, 'PARAMETER', 0, NULL, 400008, 400005);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (4000039, 400008, 4000037, 2, 'PARAMETER', 0, NULL, 400008, 400007);
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 400008, id, 'PARTIAL', 'No prompt text', 'INFERRED' FROM action WHERE code = 'IO_INPUT';
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, evidence, verified) VALUES (400007, 400008, 1, 'Two values on one line', 'INPUT prints {{?}} and a space; the user types `3,4`.', '10 INPUT A,B
20 PRINT A+B
RUN', '? 3,4
 7 ', 'INFERRED', 0);
INSERT INTO entry_error (entry_id, form_id, parameter_id, error_code, operation, cause, verified, position, evidence) VALUES (400007, NULL, NULL, 'OC', 'ADD', 'No room for a new variable.', 0, 1, 'INFERRED');

-- IF...THEN
INSERT INTO entry (id, layer_id, name, category_id, description, notes, usage_mode, operation, redefines_id, difference_notes, evidence) VALUES (400008, 400001, 'IF...THEN', 1, 'Compares two expressions; if the relation is true, goes to a line or executes a statement.', 'The relation is any combination of `<`, `=` and `>`, so `<=`, `>=`, `<>`, `=<`, `=>` and `><` are all accepted. When the relation is false only the rest of the statement is skipped, up to the next `:` or the end of the line: the statements after a `:` are executed in both cases.', 'BOTH', 'ADD', NULL, NULL, 'INFERRED');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (430023, 'entry', 400008, 400001, NULL, NULL);
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence) VALUES (400009, 400008, 1, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, 'INFERRED');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (430024, 'syntax_form', 400009, 400001, NULL, NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (400009, 400009, 'left', 'NONE', NULL, NULL, 'Expression on the left of the relation.', 'INFERRED');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (400010, 400009, 'right', 'NONE', NULL, NULL, 'Expression on the right of the relation.', 'INFERRED');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (400011, 400009, 'line', 'NONE', NULL, 'ERROR', 'Line to jump to when the condition is true.', 'INFERRED');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (400012, 400009, 'statement', 'NONE', NULL, NULL, 'Statement run when the condition is true.', 'INFERRED');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (4000040, 400009, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (4000041, 400009, 4000040, 1, 'KEYWORD', 0, NULL, 400011);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (4000042, 400009, 4000040, 2, 'PARAMETER', 0, NULL, 400009, 400004);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, separator, min_occ, max_occ) VALUES (4000043, 400009, 4000040, 3, 'REPEAT', 0, 'relation', NULL, 1, 3);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (4000044, 400009, 4000043, 1, 'CHOICE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (4000045, 400009, 4000044, 1, 'KEYWORD', 0, NULL, 400026);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (4000046, 400009, 4000044, 2, 'KEYWORD', 0, NULL, 400027);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (4000047, 400009, 4000044, 3, 'KEYWORD', 0, NULL, 400028);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (4000048, 400009, 4000040, 4, 'PARAMETER', 0, NULL, 400010, 400004);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (4000049, 400009, 4000040, 5, 'KEYWORD', 0, NULL, 400024);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (4000050, 400009, 4000040, 6, 'CHOICE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (4000051, 400009, 4000050, 1, 'PARAMETER', 0, NULL, 400011, 400001);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (4000052, 400009, 4000050, 2, 'PARAMETER', 0, NULL, 400012, 400009);
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 400009, id, 'FULL', 'No ELSE', 'INFERRED' FROM action WHERE code = 'FLOW_IF';
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, evidence, verified) VALUES (400008, 400009, 1, 'Relation combined from two signs', 'Relation combined from two signs.', '10 A=3
20 IF A>=3 THEN 40
30 PRINT "NO"
40 PRINT "YES"', 'YES', 'INFERRED', 0);
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, evidence, verified) VALUES (400008, 400009, 2, 'A false IF skips only up to the colon', 'When the relation is false only the statement after THEN is skipped, up to the `:`; `PRINT "B"` runs anyway.', '10 IF 1=2 THEN PRINT "A": PRINT "B"', 'B', 'INFERRED', 0);
INSERT INTO entry_error (entry_id, form_id, parameter_id, error_code, operation, cause, verified, position, evidence) VALUES (400008, NULL, NULL, 'SN', 'ADD', 'No relational operator between the two expressions.', 0, 1, 'INFERRED');
INSERT INTO entry_error (entry_id, form_id, parameter_id, error_code, operation, cause, verified, position, evidence) VALUES (400008, NULL, NULL, 'US', 'ADD', 'THEN is followed by a line that does not exist.', 0, 2, 'INFERRED');

-- GOTO
INSERT INTO entry (id, layer_id, name, category_id, description, notes, usage_mode, operation, redefines_id, difference_notes, evidence) VALUES (400009, 400001, 'GOTO', 1, 'Jumps to a line.', 'The search starts from the current line when the target is after it, otherwise from the start.', 'BOTH', 'ADD', NULL, NULL, 'INFERRED');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (430025, 'entry', 400009, 400001, NULL, NULL);
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence) VALUES (400010, 400009, 1, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, 'INFERRED');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (430026, 'syntax_form', 400010, 400001, NULL, NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (400013, 400010, 'line', 'NONE', NULL, 'ERROR', 'Target line number.', 'INFERRED');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (4000053, 400010, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (4000054, 400010, 4000053, 1, 'KEYWORD', 0, NULL, 400009);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (4000055, 400010, 4000053, 2, 'PARAMETER', 0, NULL, 400013, 400001);
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 400010, id, 'FULL', 'Line number only, no expression', 'INFERRED' FROM action WHERE code = 'FLOW_GOTO';
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, evidence, verified) VALUES (400009, 400010, 1, 'Jump over a line', 'Jump over a line.', '10 GOTO 30
20 PRINT "NO"
30 PRINT "YES"', 'YES', 'INFERRED', 0);
INSERT INTO entry_error (entry_id, form_id, parameter_id, error_code, operation, cause, verified, position, evidence) VALUES (400009, NULL, NULL, 'US', 'ADD', 'The line does not exist.', 0, 1, 'INFERRED');

-- GOSUB
INSERT INTO entry (id, layer_id, name, category_id, description, notes, usage_mode, operation, redefines_id, difference_notes, evidence) VALUES (400010, 400001, 'GOSUB', 1, 'Calls the subroutine at a line; RETURN comes back after the GOSUB.', NULL, 'BOTH', 'ADD', NULL, NULL, 'INFERRED');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (430027, 'entry', 400010, 400001, NULL, NULL);
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence) VALUES (400011, 400010, 1, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, 'INFERRED');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (430028, 'syntax_form', 400011, 400001, NULL, NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (400014, 400011, 'line', 'NONE', NULL, 'ERROR', 'Target line number.', 'INFERRED');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (4000056, 400011, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (4000057, 400011, 4000056, 1, 'KEYWORD', 0, NULL, 400013);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (4000058, 400011, 4000056, 2, 'PARAMETER', 0, NULL, 400014, 400001);
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 400011, id, 'FULL', NULL, 'INFERRED' FROM action WHERE code = 'FLOW_GOSUB';
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, evidence, verified) VALUES (400010, 400011, 1, 'Call a subroutine', 'Call a subroutine.', '10 GOSUB 100
20 PRINT "BACK"
30 END
100 PRINT "SUB"
110 RETURN', 'SUB
BACK', 'INFERRED', 0);
INSERT INTO entry_error (entry_id, form_id, parameter_id, error_code, operation, cause, verified, position, evidence) VALUES (400010, NULL, NULL, 'US', 'ADD', 'The line does not exist.', 0, 1, 'INFERRED');
INSERT INTO entry_error (entry_id, form_id, parameter_id, error_code, operation, cause, verified, position, evidence) VALUES (400010, NULL, NULL, 'OC', 'ADD', 'The stack has grown over the sentinel at STREND (reported before the next statement).', 0, 2, 'INFERRED');

-- RETURN
INSERT INTO entry (id, layer_id, name, category_id, description, notes, usage_mode, operation, redefines_id, difference_notes, evidence) VALUES (400011, 400001, 'RETURN', 1, 'Returns from the last GOSUB.', NULL, 'BOTH', 'ADD', NULL, NULL, 'INFERRED');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (430029, 'entry', 400011, 400001, NULL, NULL);
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence) VALUES (400012, 400011, 1, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, 'INFERRED');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (430030, 'syntax_form', 400012, 400001, NULL, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (4000059, 400012, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (4000060, 400012, 4000059, 1, 'KEYWORD', 0, NULL, 400014);
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 400012, id, 'FULL', NULL, 'INFERRED' FROM action WHERE code = 'FLOW_RETURN';
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, evidence, verified) VALUES (400011, 400012, 1, 'RETURN without GOSUB', 'The top of the stack holds no GOSUB frame.', '10 RETURN', '?RG ERROR IN 10', 'INFERRED', 0);
INSERT INTO entry_error (entry_id, form_id, parameter_id, error_code, operation, cause, verified, position, evidence) VALUES (400011, NULL, NULL, 'RG', 'ADD', 'The frame on top of the stack is not a GOSUB frame.', 0, 1, 'INFERRED');

-- ON...GOTO
INSERT INTO entry (id, layer_id, name, category_id, description, notes, usage_mode, operation, redefines_id, difference_notes, evidence) VALUES (400012, 400001, 'ON...GOTO', 1, 'Goes to the n-th line of a list.', '1.0 has no ON...GOSUB: only GOTO is accepted after the index.', 'BOTH', 'ADD', NULL, NULL, 'INFERRED');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (430031, 'entry', 400012, 400001, NULL, NULL);
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence) VALUES (400013, 400012, 1, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, 'INFERRED');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (430032, 'syntax_form', 400013, 400001, NULL, NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (400015, 400013, 'index', 'TRUNCATE', NULL, NULL, 'Expression that selects the line.', 'INFERRED');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (400016, 400013, 'line_list', 'NONE', NULL, 'ERROR', 'List of target line numbers.', 'INFERRED');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (4000061, 400013, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (4000062, 400013, 4000061, 1, 'KEYWORD', 0, NULL, 400015);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (4000063, 400013, 4000061, 2, 'PARAMETER', 0, NULL, 400015, 400004);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (4000064, 400013, 4000061, 3, 'KEYWORD', 0, NULL, 400009);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, separator, min_occ, max_occ) VALUES (4000065, 400013, 4000061, 4, 'REPEAT', 0, NULL, ',', 1, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (4000066, 400013, 4000065, 1, 'PARAMETER', 0, NULL, 400016, 400001);
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 400013, id, 'FULL', 'Only GOTO', 'INFERRED' FROM action WHERE code = 'FLOW_ON_GOTO';
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, evidence, verified) VALUES (400012, 400013, 1, 'Choose a line', 'Choose a line.', '10 N=2
20 ON N GOTO 100,200
100 PRINT "ONE"
110 END
200 PRINT "TWO"', 'TWO', 'INFERRED', 0);
INSERT INTO entry_error (entry_id, form_id, parameter_id, error_code, operation, cause, verified, position, evidence) VALUES (400012, NULL, NULL, 'US', 'ADD', 'The selected line does not exist.', 0, 1, 'INFERRED');

-- FOR...TO...STEP
INSERT INTO entry (id, layer_id, name, category_id, description, notes, usage_mode, operation, redefines_id, difference_notes, evidence) VALUES (400013, 400001, 'FOR...TO...STEP', 1, 'Starts a loop: the variable goes from the start value to the limit by the step.', 'See the control structure FOR: 18-byte frame on the 8080 stack.', 'BOTH', 'ADD', NULL, NULL, 'INFERRED');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (430033, 'entry', 400013, 400001, NULL, NULL);
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence) VALUES (400014, 400013, 1, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, 'INFERRED');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (430034, 'syntax_form', 400014, 400001, NULL, NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (400017, 400014, 'var', 'NONE', NULL, NULL, 'Loop control variable.', 'INFERRED');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (400018, 400014, 'start', 'NONE', NULL, NULL, 'Initial value.', 'INFERRED');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (400019, 400014, 'limit', 'NONE', NULL, NULL, 'Final value.', 'INFERRED');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (400020, 400014, 'incr', 'NONE', NULL, NULL, 'Increment; defaults to 1 if STEP is omitted.', 'INFERRED');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (4000067, 400014, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (4000068, 400014, 4000067, 1, 'KEYWORD', 0, NULL, 400002);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (4000069, 400014, 4000067, 2, 'PARAMETER', 0, NULL, 400017, 400010);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (4000070, 400014, 4000067, 3, 'KEYWORD', 0, NULL, 400027);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (4000071, 400014, 4000067, 4, 'PARAMETER', 0, NULL, 400018, 400004);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (4000072, 400014, 4000067, 5, 'KEYWORD', 0, NULL, 400023);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (4000073, 400014, 4000067, 6, 'PARAMETER', 0, NULL, 400019, 400004);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (4000074, 400014, 4000067, 7, 'OPTIONAL', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (4000075, 400014, 4000074, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (4000076, 400014, 4000075, 1, 'KEYWORD', 0, NULL, 400025);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (4000077, 400014, 4000075, 2, 'PARAMETER', 0, NULL, 400020, 400004);
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 400014, id, 'FULL', NULL, 'INFERRED' FROM action WHERE code = 'FLOW_FOR';
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, evidence, verified) VALUES (400013, 400014, 1, 'Count with a step', 'Count with a step.', '10 FOR I=1 TO 7 STEP 3
20 PRINT I;
30 NEXT I', ' 1  4  7 ', 'INFERRED', 0);
INSERT INTO entry_error (entry_id, form_id, parameter_id, error_code, operation, cause, verified, position, evidence) VALUES (400013, NULL, NULL, 'OC', 'ADD', 'The stack has grown over the sentinel at STREND (reported before the next statement).', 0, 1, 'INFERRED');

-- NEXT
INSERT INTO entry (id, layer_id, name, category_id, description, notes, usage_mode, operation, redefines_id, difference_notes, evidence) VALUES (400014, 400001, 'NEXT', 1, 'Adds the step to the loop variable and repeats the loop while the limit is not passed.', NULL, 'BOTH', 'ADD', NULL, NULL, 'INFERRED');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (430035, 'entry', 400014, 400001, NULL, NULL);
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence) VALUES (400015, 400014, 1, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, 'INFERRED');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (430036, 'syntax_form', 400015, 400001, NULL, NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (400021, 400015, 'var', 'NONE', NULL, NULL, 'Loop control variable.', 'INFERRED');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (4000078, 400015, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (4000079, 400015, 4000078, 1, 'KEYWORD', 0, NULL, 400003);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (4000080, 400015, 4000078, 2, 'OPTIONAL', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (4000081, 400015, 4000080, 1, 'PARAMETER', 0, NULL, 400021, 400010);
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 400015, id, 'FULL', 'One variable only', 'INFERRED' FROM action WHERE code = 'FLOW_NEXT';
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, evidence, verified) VALUES (400014, 400015, 1, 'Value after the loop', 'NEXT without a variable closes the innermost loop; the variable is left one step past the limit.', '10 FOR I=1 TO 3
20 NEXT
30 PRINT I', ' 4 ', 'INFERRED', 0);
INSERT INTO entry_error (entry_id, form_id, parameter_id, error_code, operation, cause, verified, position, evidence) VALUES (400014, NULL, NULL, 'NF', 'ADD', 'The frame on top of the stack is not a FOR frame.', 0, 1, 'INFERRED');
INSERT INTO entry_error (entry_id, form_id, parameter_id, error_code, operation, cause, verified, position, evidence) VALUES (400014, NULL, NULL, 'FN', 'ADD', 'The variable named is not the one of the FOR frame on top of the stack.', 0, 2, 'INFERRED');

-- END
INSERT INTO entry (id, layer_id, name, category_id, description, notes, usage_mode, operation, redefines_id, difference_notes, no_errors, evidence) VALUES (400015, 400001, 'END', 1, 'Ends the program and returns to {{READY}}.', 'Same as STOP: no message.', 'BOTH', 'ADD', NULL, NULL, 1, 'INFERRED');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (430037, 'entry', 400015, 400001, NULL, NULL);
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence) VALUES (400016, 400015, 1, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, 'INFERRED');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (430038, 'syntax_form', 400016, 400001, NULL, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (4000082, 400016, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (4000083, 400016, 4000082, 1, 'KEYWORD', 0, NULL, 400001);
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 400016, id, 'FULL', NULL, 'INFERRED' FROM action WHERE code = 'FLOW_END';
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, evidence, verified) VALUES (400015, 400016, 1, 'End of the program', 'End of the program.', '10 PRINT 1
20 END
30 PRINT 2', ' 1 
READY', 'INFERRED', 0);

-- STOP
INSERT INTO entry (id, layer_id, name, category_id, description, notes, usage_mode, operation, redefines_id, difference_notes, no_errors, evidence) VALUES (400016, 400001, 'STOP', 1, 'Stops the program and returns to {{READY}}.', 'Same as END: no message, no way to continue.', 'BOTH', 'ADD', NULL, NULL, 1, 'INFERRED');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (430039, 'entry', 400016, 400001, NULL, NULL);
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence) VALUES (400017, 400016, 1, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, 'INFERRED');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (430040, 'syntax_form', 400017, 400001, NULL, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (4000084, 400017, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (4000085, 400017, 4000084, 1, 'KEYWORD', 0, NULL, 400017);
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 400017, id, 'PARTIAL', 'No message and no way to continue', 'INFERRED' FROM action WHERE code = 'FLOW_STOP';
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, evidence, verified) VALUES (400016, 400017, 1, 'Stop with no message', 'Same routine as END: no message, no way to continue.', '10 PRINT 1
20 STOP
30 PRINT 2', ' 1 
READY', 'INFERRED', 0);

-- DIM
INSERT INTO entry (id, layer_id, name, category_id, description, notes, usage_mode, operation, redefines_id, difference_notes, evidence) VALUES (400017, 400001, 'DIM', 1, 'Creates arrays with subscripts from 0 to n.', NULL, 'BOTH', 'ADD', NULL, NULL, 'INFERRED');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (430041, 'entry', 400017, 400001, NULL, NULL);
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence) VALUES (400018, 400017, 1, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, 'INFERRED');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (430042, 'syntax_form', 400018, 400001, NULL, NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (400022, 400018, 'array', 'NONE', NULL, NULL, 'Name of the array.', 'INFERRED');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (400023, 400018, 'size', 'TRUNCATE', NULL, NULL, 'Highest subscript of the dimension.', 'INFERRED');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (4000086, 400018, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (4000087, 400018, 4000086, 1, 'KEYWORD', 0, NULL, 400006);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, separator, min_occ, max_occ) VALUES (4000088, 400018, 4000086, 2, 'REPEAT', 0, NULL, ',', 1, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (4000089, 400018, 4000088, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (4000090, 400018, 4000089, 1, 'PARAMETER', 0, NULL, 400022, 400006);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (4000091, 400018, 4000089, 2, 'LITERAL', 1, NULL, '(');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (4000092, 400018, 4000089, 3, 'PARAMETER', 1, NULL, 400023, 400004);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (4000093, 400018, 4000089, 4, 'LITERAL', 1, NULL, ')');
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 400018, id, 'PARTIAL', 'One dimension only', 'INFERRED' FROM action WHERE code = 'VAR_DIM';
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, evidence, verified) VALUES (400017, 400018, 1, 'Array of 21 elements', 'Array of 21 elements.', '10 DIM A(20)
20 A(20)=5
30 PRINT A(20)', ' 5 ', 'INFERRED', 0);
INSERT INTO entry_error (entry_id, form_id, parameter_id, error_code, operation, cause, verified, position, evidence) VALUES (400017, NULL, NULL, 'DD', 'ADD', 'The array already exists.', 0, 1, 'INFERRED');
INSERT INTO entry_error (entry_id, form_id, parameter_id, error_code, operation, cause, verified, position, evidence) VALUES (400017, NULL, NULL, 'OC', 'ADD', 'No room for the array.', 0, 2, 'INFERRED');

-- READ
INSERT INTO entry (id, layer_id, name, category_id, description, notes, usage_mode, operation, redefines_id, difference_notes, evidence) VALUES (400018, 400001, 'READ', 1, 'Assigns the next DATA values to variables.', NULL, 'BOTH', 'ADD', NULL, NULL, 'INFERRED');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (430043, 'entry', 400018, 400001, NULL, NULL);
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence) VALUES (400019, 400018, 1, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, 'INFERRED');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (430044, 'syntax_form', 400019, 400001, NULL, NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (400024, 400019, 'variable', 'NONE', NULL, NULL, 'Variable that receives the next DATA value.', 'INFERRED');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (4000094, 400019, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (4000095, 400019, 4000094, 1, 'KEYWORD', 0, NULL, 400007);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, separator, min_occ, max_occ) VALUES (4000096, 400019, 4000094, 2, 'REPEAT', 1, NULL, ',', 1, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (4000097, 400019, 4000096, 1, 'CHOICE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (4000098, 400019, 4000097, 1, 'PARAMETER', 0, NULL, 400024, 400005);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (4000099, 400019, 4000097, 2, 'PARAMETER', 0, NULL, 400024, 400007);
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 400019, id, 'FULL', NULL, 'INFERRED' FROM action WHERE code = 'DATA_READ';
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, evidence, verified) VALUES (400018, 400019, 1, 'Read values from DATA', 'Read values from DATA.', '10 READ A,B
20 PRINT A*B
30 DATA 6,7', ' 42 ', 'INFERRED', 0);
INSERT INTO entry_error (entry_id, form_id, parameter_id, error_code, operation, cause, verified, position, evidence) VALUES (400018, NULL, NULL, 'OD', 'ADD', 'No more DATA items.', 0, 1, 'INFERRED');

-- DATA
INSERT INTO entry (id, layer_id, name, category_id, description, notes, usage_mode, operation, redefines_id, difference_notes, no_errors, evidence) VALUES (400019, 400001, 'DATA', 1, 'Holds values for READ; skipped when executed.', 'Executed, it skips to the next `:` or the end of the line, like REM.', 'BOTH', 'ADD', NULL, NULL, 1, 'INFERRED');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (430045, 'entry', 400019, 400001, NULL, NULL);
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence) VALUES (400020, 400019, 1, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, 'INFERRED');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (430046, 'syntax_form', 400020, 400001, NULL, NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (400025, 400020, 'value', 'NONE', NULL, NULL, 'Constant stored for READ.', 'INFERRED');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (4000100, 400020, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (4000101, 400020, 4000100, 1, 'KEYWORD', 0, NULL, 400004);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, separator, min_occ, max_occ) VALUES (4000102, 400020, 4000100, 2, 'REPEAT', 1, NULL, ',', 1, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (4000103, 400020, 4000102, 1, 'PARAMETER', 0, NULL, 400025, 400002);
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 400020, id, 'FULL', 'Numbers only', 'INFERRED' FROM action WHERE code = 'DATA_DEFINE';
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, evidence, verified) VALUES (400019, 400020, 1, 'Out of data', 'Out of data.', '10 READ A,B
20 DATA 1', '?OD ERROR IN 10', 'INFERRED', 0);

-- RESTORE
INSERT INTO entry (id, layer_id, name, category_id, description, notes, usage_mode, operation, redefines_id, difference_notes, no_errors, evidence) VALUES (400020, 400001, 'RESTORE', 1, 'Sets the DATA pointer back to the start of the program.', NULL, 'BOTH', 'ADD', NULL, NULL, 1, 'INFERRED');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (430047, 'entry', 400020, 400001, NULL, NULL);
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence) VALUES (400021, 400020, 1, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, 'INFERRED');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (430048, 'syntax_form', 400021, 400001, NULL, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (4000104, 400021, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (4000105, 400021, 4000104, 1, 'KEYWORD', 0, NULL, 400012);
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 400021, id, 'FULL', NULL, 'INFERRED' FROM action WHERE code = 'DATA_RESTORE';
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, evidence, verified) VALUES (400020, 400021, 1, 'Read the same DATA twice', 'Read the same DATA twice.', '10 READ A
20 RESTORE
30 READ B
40 PRINT A;B
50 DATA 9', ' 9  9 ', 'INFERRED', 0);

-- REM
INSERT INTO entry (id, layer_id, name, category_id, description, notes, usage_mode, operation, redefines_id, difference_notes, no_errors, evidence) VALUES (400021, 400001, 'REM', 1, 'Comment.', 'The comment ends at the first `:`: what follows is crunched and executed (the cruncher copies the text after REM up to a colon, and REM, like DATA, skips to the next `:`) [1].', 'BOTH', 'ADD', NULL, NULL, 1, 'INFERRED');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (430049, 'entry', 400021, 400001, NULL, NULL);
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence) VALUES (400022, 400021, 1, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, 'INFERRED');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (430050, 'syntax_form', 400022, 400001, NULL, NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (400026, 400022, 'text', 'NONE', NULL, NULL, 'Comment ignored by the interpreter.', 'INFERRED');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (4000106, 400022, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (4000107, 400022, 4000106, 1, 'KEYWORD', 0, NULL, 400016);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (4000108, 400022, 4000106, 2, 'OPTIONAL', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (4000109, 400022, 4000108, 1, 'PARAMETER', 0, NULL, 400026, 400008);
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 400022, id, 'PARTIAL', 'Ends at a colon', 'INFERRED' FROM action WHERE code = 'PROG_REM';
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, evidence, verified) VALUES (400021, 400022, 1, 'A comment ends at the colon', 'The cruncher stops copying the comment at the first `:`, and REM skips only to that colon, so `PRINT 1` is executed.', '10 REM NOTE: PRINT 1', ' 1 ', 'INFERRED', 0);

-- SGN
INSERT INTO entry (id, layer_id, name, category_id, description, notes, usage_mode, operation, redefines_id, difference_notes, evidence) VALUES (400022, 400001, 'SGN', 3, 'Sign: -1, 0 or 1.', NULL, 'BOTH', 'ADD', NULL, NULL, 'INFERRED');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (430051, 'entry', 400022, 400001, NULL, NULL);
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence) VALUES (400023, 400022, 1, NULL, NULL, NULL, 400001, -1, 1, NULL, NULL, NULL, 'INFERRED');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (430052, 'syntax_form', 400023, 400001, NULL, NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (400027, 400023, 'expr', 'NONE', NULL, NULL, 'Numeric expression the function is applied to.', 'INFERRED');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (4000110, 400023, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (4000111, 400023, 4000110, 1, 'KEYWORD', 0, NULL, 400034);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (4000112, 400023, 4000110, 2, 'LITERAL', 1, NULL, '(');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (4000113, 400023, 4000110, 3, 'PARAMETER', 1, NULL, 400027, 400004);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (4000114, 400023, 4000110, 4, 'LITERAL', 1, NULL, ')');
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 400023, id, 'FULL', NULL, 'INFERRED' FROM action WHERE code = 'MATH_SGN';
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, evidence, verified) VALUES (400022, 400023, 1, 'Sign of three numbers', 'Sign of three numbers.', 'PRINT SGN(-3);SGN(0);SGN(5)', ' -1  0  1 ', 'INFERRED', 0);

-- INT
INSERT INTO entry (id, layer_id, name, category_id, description, notes, usage_mode, operation, redefines_id, difference_notes, evidence) VALUES (400023, 400001, 'INT', 3, 'Largest integer not greater than x.', NULL, 'BOTH', 'ADD', NULL, NULL, 'INFERRED');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (430053, 'entry', 400023, 400001, NULL, NULL);
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence) VALUES (400024, 400023, 1, NULL, NULL, NULL, 400001, NULL, NULL, NULL, NULL, NULL, 'INFERRED');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (430054, 'syntax_form', 400024, 400001, NULL, NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (400028, 400024, 'expr', 'NONE', NULL, NULL, 'Numeric expression the function is applied to.', 'INFERRED');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (4000115, 400024, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (4000116, 400024, 4000115, 1, 'KEYWORD', 0, NULL, 400035);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (4000117, 400024, 4000115, 2, 'LITERAL', 1, NULL, '(');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (4000118, 400024, 4000115, 3, 'PARAMETER', 1, NULL, 400028, 400004);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (4000119, 400024, 4000115, 4, 'LITERAL', 1, NULL, ')');
INSERT INTO form_conversion (form_id, from_standard_type_id, to_standard_type_id, mode, notes, evidence) VALUES (400024, 6, 6, 'FLOOR', 'Rounds down, also for negative numbers; the result is still a real number.', 'INFERRED');
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 400024, id, 'FULL', 'Rounds down: INT(-1.5) = -2', 'INFERRED' FROM action WHERE code = 'MATH_INT';
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, evidence, verified) VALUES (400023, 400024, 1, 'Rounding down', 'INT rounds down, also for negative numbers.', 'PRINT INT(2.7);INT(-1.5)', ' 2  -2 ', 'INFERRED', 0);

-- ABS
INSERT INTO entry (id, layer_id, name, category_id, description, notes, usage_mode, operation, redefines_id, difference_notes, evidence) VALUES (400024, 400001, 'ABS', 3, 'Absolute value.', NULL, 'BOTH', 'ADD', NULL, NULL, 'INFERRED');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (430055, 'entry', 400024, 400001, NULL, NULL);
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence) VALUES (400025, 400024, 1, NULL, NULL, NULL, 400001, NULL, NULL, NULL, NULL, NULL, 'INFERRED');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (430056, 'syntax_form', 400025, 400001, NULL, NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (400029, 400025, 'expr', 'NONE', NULL, NULL, 'Numeric expression the function is applied to.', 'INFERRED');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (4000120, 400025, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (4000121, 400025, 4000120, 1, 'KEYWORD', 0, NULL, 400036);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (4000122, 400025, 4000120, 2, 'LITERAL', 1, NULL, '(');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (4000123, 400025, 4000120, 3, 'PARAMETER', 1, NULL, 400029, 400004);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (4000124, 400025, 4000120, 4, 'LITERAL', 1, NULL, ')');
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 400025, id, 'FULL', NULL, 'INFERRED' FROM action WHERE code = 'MATH_ABS';
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, evidence, verified) VALUES (400024, 400025, 1, 'Absolute value', 'Absolute value.', 'PRINT ABS(-7)', ' 7 ', 'INFERRED', 0);

-- LOG
INSERT INTO entry (id, layer_id, name, category_id, description, notes, usage_mode, operation, redefines_id, difference_notes, evidence) VALUES (400025, 400001, 'LOG', 3, 'Natural logarithm.', NULL, 'BOTH', 'ADD', NULL, NULL, 'INFERRED');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (430057, 'entry', 400025, 400001, NULL, NULL);
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence) VALUES (400026, 400025, 1, NULL, NULL, NULL, 400001, NULL, NULL, NULL, NULL, NULL, 'INFERRED');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (430058, 'syntax_form', 400026, 400001, NULL, NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (400030, 400026, 'expr', 'NONE', NULL, NULL, 'Numeric expression the function is applied to.', 'INFERRED');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (4000125, 400026, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (4000126, 400026, 4000125, 1, 'KEYWORD', 0, NULL, 400037);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (4000127, 400026, 4000125, 2, 'LITERAL', 1, NULL, '(');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (4000128, 400026, 4000125, 3, 'PARAMETER', 1, NULL, 400030, 400004);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (4000129, 400026, 4000125, 4, 'LITERAL', 1, NULL, ')');
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 400026, id, 'FULL', NULL, 'INFERRED' FROM action WHERE code = 'MATH_LN';
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, evidence, verified) VALUES (400025, 400026, 1, 'Natural logarithm', 'Natural logarithm.', 'PRINT LOG(1)', ' 0 ', 'INFERRED', 0);
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, evidence, verified) VALUES (400025, 400026, 2, 'Logarithm of zero', 'In direct mode the line number printed is 0.', 'PRINT LOG(0)', '?FC ERROR IN 0', 'INFERRED', 0);
INSERT INTO entry_error (entry_id, form_id, parameter_id, error_code, operation, cause, verified, position, evidence) VALUES (400025, NULL, NULL, 'FC', 'ADD', 'The argument is 0 or negative.', 0, 1, 'INFERRED');

-- EXP
INSERT INTO entry (id, layer_id, name, category_id, description, notes, usage_mode, operation, redefines_id, difference_notes, evidence) VALUES (400026, 400001, 'EXP', 3, 'e to the power x.', NULL, 'BOTH', 'ADD', NULL, NULL, 'INFERRED');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (430059, 'entry', 400026, 400001, NULL, NULL);
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence) VALUES (400027, 400026, 1, NULL, NULL, NULL, 400001, NULL, NULL, NULL, NULL, NULL, 'INFERRED');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (430060, 'syntax_form', 400027, 400001, NULL, NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (400031, 400027, 'expr', 'NONE', NULL, NULL, 'Numeric expression the function is applied to.', 'INFERRED');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (4000130, 400027, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (4000131, 400027, 4000130, 1, 'KEYWORD', 0, NULL, 400038);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (4000132, 400027, 4000130, 2, 'LITERAL', 1, NULL, '(');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (4000133, 400027, 4000130, 3, 'PARAMETER', 1, NULL, 400031, 400004);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (4000134, 400027, 4000130, 4, 'LITERAL', 1, NULL, ')');
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 400027, id, 'FULL', NULL, 'INFERRED' FROM action WHERE code = 'MATH_EXP';
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, evidence, verified) VALUES (400026, 400027, 1, 'e to the power 0', 'e to the power 0.', 'PRINT EXP(0)', ' 1 ', 'INFERRED', 0);
INSERT INTO entry_error (entry_id, form_id, parameter_id, error_code, operation, cause, verified, position, evidence) VALUES (400026, NULL, NULL, 'OV', 'ADD', 'The result is too large.', 0, 1, 'INFERRED');

-- RND
INSERT INTO entry (id, layer_id, name, category_id, description, notes, usage_mode, operation, redefines_id, difference_notes, evidence) VALUES (400027, 400001, 'RND', 3, 'Next pseudo-random number between 0 and 1.', 'The next number is computed from the previous one, so the sequence is always the same at cold start. There is no way to set the seed from BASIC.', 'BOTH', 'ADD', NULL, NULL, 'INFERRED');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (430061, 'entry', 400027, 400001, NULL, NULL);
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence) VALUES (400028, 400027, 1, NULL, NULL, NULL, 400001, 0, 1, NULL, NULL, NULL, 'INFERRED');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (430062, 'syntax_form', 400028, 400001, NULL, NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (400032, 400028, 'expr', 'NONE', NULL, NULL, 'Numeric expression the function is applied to.', 'INFERRED');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (4000135, 400028, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (4000136, 400028, 4000135, 1, 'KEYWORD', 0, NULL, 400039);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (4000137, 400028, 4000135, 2, 'LITERAL', 1, NULL, '(');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (4000138, 400028, 4000135, 3, 'PARAMETER', 1, NULL, 400032, 400004);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (4000139, 400028, 4000135, 4, 'LITERAL', 1, NULL, ')');
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 400028, id, 'FULL', NULL, 'INFERRED' FROM action WHERE code = 'RND_VALUE';
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, evidence, verified) VALUES (400027, 400028, 1, 'A random number', 'The argument is not used.', 'PRINT RND(1)', 'A number between 0 and 1, e.g. ` .5 ` (different on each call).', 'INFERRED', 0);

-- USR
INSERT INTO entry (id, layer_id, name, category_id, description, notes, usage_mode, operation, redefines_id, difference_notes, evidence) VALUES (400028, 400001, 'USR', 3, 'Calls a machine code routine through the jump at 004BH.', 'By default USR gives the FC error until the address of the machine-language program is set. How the argument is passed and the result returned is da verificare.', 'BOTH', 'ADD', NULL, NULL, 'INFERRED');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (430063, 'entry', 400028, 400001, NULL, NULL);
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence) VALUES (400029, 400028, 1, NULL, NULL, NULL, 400001, NULL, NULL, NULL, NULL, NULL, 'INFERRED');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (430064, 'syntax_form', 400029, 400001, NULL, NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (400033, 400029, 'argument', 'NONE', NULL, NULL, 'Value passed to the routine.', 'INFERRED');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (4000140, 400029, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (4000141, 400029, 4000140, 1, 'KEYWORD', 0, NULL, 400040);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (4000142, 400029, 4000140, 2, 'LITERAL', 1, NULL, '(');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (4000143, 400029, 4000140, 3, 'PARAMETER', 1, NULL, 400033, 400004);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (4000144, 400029, 4000140, 4, 'LITERAL', 1, NULL, ')');
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 400029, id, 'PARTIAL', 'Through a fixed jump that the user must patch', 'INFERRED' FROM action WHERE code = 'MEM_CALL';
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, evidence, verified) VALUES (400028, 400029, 1, 'USR without a routine', 'Until the jump at 004BH is patched, USR gives FC.', 'PRINT USR(0)', '?FC ERROR IN 0', 'INFERRED', 0);
INSERT INTO entry_error (entry_id, form_id, parameter_id, error_code, operation, cause, verified, position, evidence) VALUES (400028, NULL, NULL, 'FC', 'ADD', 'Always, unless the program has patched the jump at 004BH (by default it jumps to the FC error).', 0, 1, 'INFERRED');

-- COS
INSERT INTO entry (id, layer_id, name, category_id, description, notes, usage_mode, operation, redefines_id, difference_notes, evidence) VALUES (400029, 400001, 'COS', 3, 'Cosine of x (radians).', 'Can be removed at cold start to make room for the program (answer other than `Y` or `A` to {{WANT SIN-COS-ATN?}}).', 'BOTH', 'ADD', NULL, NULL, 'INFERRED');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (430065, 'entry', 400029, 400001, NULL, NULL);
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence) VALUES (400030, 400029, 1, NULL, NULL, NULL, 400001, -1, 1, NULL, NULL, NULL, 'INFERRED');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (430066, 'syntax_form', 400030, 400001, NULL, NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (400034, 400030, 'angle', 'NONE', NULL, NULL, 'Angle, in radians.', 'INFERRED');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (4000145, 400030, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (4000146, 400030, 4000145, 1, 'KEYWORD', 0, NULL, 400041);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (4000147, 400030, 4000145, 2, 'LITERAL', 1, NULL, '(');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (4000148, 400030, 4000145, 3, 'PARAMETER', 1, NULL, 400034, 400004);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (4000149, 400030, 4000145, 4, 'LITERAL', 1, NULL, ')');
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 400030, id, 'FULL', NULL, 'INFERRED' FROM action WHERE code = 'MATH_COS';
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, evidence, verified) VALUES (400029, 400030, 1, 'Cosine of 0', 'Needs `Y` or `A` at {{WANT SIN-COS-ATN?}}.', 'PRINT COS(0)', ' 1 ', 'INFERRED', 0);
INSERT INTO entry_error (entry_id, form_id, parameter_id, error_code, operation, cause, verified, position, evidence) VALUES (400029, NULL, NULL, 'FC', 'ADD', 'COS was removed at cold start (answer other than `Y` or `A` to {{WANT SIN-COS-ATN?}}).', 0, 1, 'INFERRED');

-- SIN
INSERT INTO entry (id, layer_id, name, category_id, description, notes, usage_mode, operation, redefines_id, difference_notes, evidence) VALUES (400030, 400001, 'SIN', 3, 'Sine of x (radians).', 'Can be removed at cold start (answer other than `Y` or `A` to {{WANT SIN-COS-ATN?}}).', 'BOTH', 'ADD', NULL, NULL, 'INFERRED');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (430067, 'entry', 400030, 400001, NULL, NULL);
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence) VALUES (400031, 400030, 1, NULL, NULL, NULL, 400001, -1, 1, NULL, NULL, NULL, 'INFERRED');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (430068, 'syntax_form', 400031, 400001, NULL, NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (400035, 400031, 'angle', 'NONE', NULL, NULL, 'Angle, in radians.', 'INFERRED');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (4000150, 400031, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (4000151, 400031, 4000150, 1, 'KEYWORD', 0, NULL, 400042);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (4000152, 400031, 4000150, 2, 'LITERAL', 1, NULL, '(');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (4000153, 400031, 4000150, 3, 'PARAMETER', 1, NULL, 400035, 400004);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (4000154, 400031, 4000150, 4, 'LITERAL', 1, NULL, ')');
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 400031, id, 'FULL', NULL, 'INFERRED' FROM action WHERE code = 'MATH_SIN';
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, evidence, verified) VALUES (400030, 400031, 1, 'Sine of 0', 'Needs `Y` or `A` at {{WANT SIN-COS-ATN?}}.', 'PRINT SIN(0)', ' 0 ', 'INFERRED', 0);
INSERT INTO entry_error (entry_id, form_id, parameter_id, error_code, operation, cause, verified, position, evidence) VALUES (400030, NULL, NULL, 'FC', 'ADD', 'SIN was removed at cold start (answer other than `Y` or `A` to {{WANT SIN-COS-ATN?}}).', 0, 1, 'INFERRED');

-- ATN
INSERT INTO entry (id, layer_id, name, category_id, description, notes, usage_mode, operation, redefines_id, difference_notes, evidence) VALUES (400031, 400001, 'ATN', 3, 'Arctangent of x, in radians.', 'Can be removed at cold start (answer other than `Y` to {{WANT SIN-COS-ATN?}}).', 'BOTH', 'ADD', NULL, NULL, 'INFERRED');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (430069, 'entry', 400031, 400001, NULL, NULL);
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence) VALUES (400032, 400031, 1, NULL, NULL, NULL, 400001, NULL, NULL, NULL, NULL, NULL, 'INFERRED');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (430070, 'syntax_form', 400032, 400001, NULL, NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (400036, 400032, 'expr', 'NONE', NULL, NULL, 'Numeric expression the function is applied to.', 'INFERRED');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (4000155, 400032, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (4000156, 400032, 4000155, 1, 'KEYWORD', 0, NULL, 400043);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (4000157, 400032, 4000155, 2, 'LITERAL', 1, NULL, '(');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (4000158, 400032, 4000155, 3, 'PARAMETER', 1, NULL, 400036, 400004);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (4000159, 400032, 4000155, 4, 'LITERAL', 1, NULL, ')');
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 400032, id, 'FULL', NULL, 'INFERRED' FROM action WHERE code = 'MATH_ATN';
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, evidence, verified) VALUES (400031, 400032, 1, 'Arctangent of 0', 'Needs `Y` at {{WANT SIN-COS-ATN?}}.', 'PRINT ATN(0)', ' 0 ', 'INFERRED', 0);
INSERT INTO entry_error (entry_id, form_id, parameter_id, error_code, operation, cause, verified, position, evidence) VALUES (400031, NULL, NULL, 'FC', 'ADD', 'ATN was removed at cold start (answer other than `Y` to {{WANT SIN-COS-ATN?}}).', 0, 1, 'INFERRED');

-- ^
INSERT INTO entry (id, layer_id, name, category_id, description, notes, usage_mode, operation, redefines_id, difference_notes, evidence) VALUES (400032, 400001, '^', 4, 'Power.', 'Equal precedences are evaluated from left to right: 2^3^2 = 64. A unary minus applies to the operand before the power: -2^2 = 4. 0 to any power gives 0.', 'BOTH', 'ADD', NULL, NULL, 'INFERRED');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (430071, 'entry', 400032, 400001, NULL, NULL);
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence) VALUES (400033, 400032, 1, NULL, NULL, NULL, 400001, NULL, NULL, 3, 'LEFT', 1, 'INFERRED');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (430072, 'syntax_form', 400033, 400001, NULL, NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (400037, 400033, 'left', 'NONE', NULL, NULL, 'Left operand.', 'INFERRED');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (400038, 400033, 'right', 'NONE', NULL, NULL, 'Right operand.', 'INFERRED');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (4000160, 400033, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (4000161, 400033, 4000160, 1, 'PARAMETER', 0, NULL, 400037, 400004);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (4000162, 400033, 4000160, 2, 'KEYWORD', 0, NULL, 400033);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (4000163, 400033, 4000160, 3, 'PARAMETER', 0, NULL, 400038, 400004);
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 400033, id, 'FULL', NULL, 'INFERRED' FROM action WHERE code = 'OP_POWER';
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, evidence, verified) VALUES (400032, 400033, 1, 'Power, left to right', 'The power is computed through LOG and EXP, so the last digit may differ.', 'PRINT 2^3', ' 8 ', 'INFERRED', 0);
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, evidence, verified) VALUES (400032, 400033, 2, 'Unary minus before the power', 'The minus applies to 2 first: (-2)^2.', 'PRINT -2^2', ' 4 ', 'INFERRED', 0);
INSERT INTO entry_error (entry_id, form_id, parameter_id, error_code, operation, cause, verified, position, evidence) VALUES (400032, NULL, NULL, 'FC', 'ADD', 'Negative base with a non-integer exponent (the power is computed as EXP(y*LOG(x))).', 0, 1, 'INFERRED');
INSERT INTO entry_error (entry_id, form_id, parameter_id, error_code, operation, cause, verified, position, evidence) VALUES (400032, NULL, NULL, 'OV', 'ADD', 'The result is too large.', 0, 2, 'INFERRED');

-- -
INSERT INTO entry (id, layer_id, name, category_id, description, notes, usage_mode, operation, redefines_id, difference_notes, evidence) VALUES (400033, 400001, '-', 4, 'Change of sign and subtraction.', 'The change of sign applies to the operand that follows, before any binary operator.', 'BOTH', 'ADD', NULL, NULL, 'INFERRED');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (430073, 'entry', 400033, 400001, NULL, NULL);
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence) VALUES (400034, 400033, 1, 'Change of sign', NULL, NULL, 400001, NULL, NULL, 4, 'NONE', 9, 'INFERRED');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (430074, 'syntax_form', 400034, 400001, NULL, NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (400039, 400034, 'operand', 'NONE', NULL, NULL, 'Operand of a unary operator.', 'INFERRED');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (4000164, 400034, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (4000165, 400034, 4000164, 1, 'KEYWORD', 0, NULL, 400030);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (4000166, 400034, 4000164, 2, 'PARAMETER', 1, NULL, 400039, 400004);
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 400034, id, 'FULL', NULL, 'INFERRED' FROM action WHERE code = 'OP_NEG';
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence) VALUES (400035, 400033, 2, 'Subtraction', NULL, NULL, 400001, NULL, NULL, 1, 'LEFT', 1, 'INFERRED');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (430075, 'syntax_form', 400035, 400001, NULL, NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (400040, 400035, 'left', 'NONE', NULL, NULL, 'Left operand.', 'INFERRED');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (400041, 400035, 'right', 'NONE', NULL, NULL, 'Right operand.', 'INFERRED');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (4000167, 400035, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (4000168, 400035, 4000167, 1, 'PARAMETER', 0, NULL, 400040, 400004);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (4000169, 400035, 4000167, 2, 'KEYWORD', 0, NULL, 400030);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (4000170, 400035, 4000167, 3, 'PARAMETER', 0, NULL, 400041, 400004);
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 400035, id, 'FULL', NULL, 'INFERRED' FROM action WHERE code = 'OP_SUB';
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, evidence, verified) VALUES (400033, 400034, 1, 'Change of sign', 'Change of sign.', 'A=5
PRINT -A', ' -5 ', 'INFERRED', 0);
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, evidence, verified) VALUES (400033, 400035, 2, 'Subtraction', 'Subtraction.', 'PRINT 10-4', ' 6 ', 'INFERRED', 0);

-- +
INSERT INTO entry (id, layer_id, name, category_id, description, notes, usage_mode, operation, redefines_id, difference_notes, evidence) VALUES (400034, 400001, '+', 4, 'Unary plus and addition.', NULL, 'BOTH', 'ADD', NULL, NULL, 'INFERRED');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (430076, 'entry', 400034, 400001, NULL, NULL);
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence) VALUES (400036, 400034, 1, 'Unary plus', NULL, NULL, 400001, NULL, NULL, 4, 'NONE', 9, 'INFERRED');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (430077, 'syntax_form', 400036, 400001, NULL, NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (400042, 400036, 'operand', 'NONE', NULL, NULL, 'Operand of a unary operator.', 'INFERRED');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (4000171, 400036, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (4000172, 400036, 4000171, 1, 'KEYWORD', 0, NULL, 400029);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (4000173, 400036, 4000171, 2, 'PARAMETER', 1, NULL, 400042, 400004);
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 400036, id, 'FULL', NULL, 'INFERRED' FROM action WHERE code = 'OP_POS';
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence) VALUES (400037, 400034, 2, 'Addition', NULL, NULL, 400001, NULL, NULL, 1, 'LEFT', 1, 'INFERRED');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (430078, 'syntax_form', 400037, 400001, NULL, NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (400043, 400037, 'left', 'NONE', NULL, NULL, 'Left operand.', 'INFERRED');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (400044, 400037, 'right', 'NONE', NULL, NULL, 'Right operand.', 'INFERRED');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (4000174, 400037, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (4000175, 400037, 4000174, 1, 'PARAMETER', 0, NULL, 400043, 400004);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (4000176, 400037, 4000174, 2, 'KEYWORD', 0, NULL, 400029);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (4000177, 400037, 4000174, 3, 'PARAMETER', 0, NULL, 400044, 400004);
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 400037, id, 'FULL', NULL, 'INFERRED' FROM action WHERE code = 'OP_ADD';
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, evidence, verified) VALUES (400034, 400036, 1, 'Unary plus', 'Unary plus.', 'PRINT +5', ' 5 ', 'INFERRED', 0);
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, evidence, verified) VALUES (400034, 400037, 2, 'Addition', 'Addition.', 'PRINT 2+3', ' 5 ', 'INFERRED', 0);

-- *
INSERT INTO entry (id, layer_id, name, category_id, description, notes, usage_mode, operation, redefines_id, difference_notes, evidence) VALUES (400035, 400001, '*', 4, 'Multiplication.', NULL, 'BOTH', 'ADD', NULL, NULL, 'INFERRED');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (430079, 'entry', 400035, 400001, NULL, NULL);
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence) VALUES (400038, 400035, 1, NULL, NULL, NULL, 400001, NULL, NULL, 2, 'LEFT', 1, 'INFERRED');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (430080, 'syntax_form', 400038, 400001, NULL, NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (400045, 400038, 'left', 'NONE', NULL, NULL, 'Left operand.', 'INFERRED');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (400046, 400038, 'right', 'NONE', NULL, NULL, 'Right operand.', 'INFERRED');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (4000178, 400038, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (4000179, 400038, 4000178, 1, 'PARAMETER', 0, NULL, 400045, 400004);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (4000180, 400038, 4000178, 2, 'KEYWORD', 0, NULL, 400031);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (4000181, 400038, 4000178, 3, 'PARAMETER', 0, NULL, 400046, 400004);
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 400038, id, 'FULL', NULL, 'INFERRED' FROM action WHERE code = 'OP_MUL';
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, evidence, verified) VALUES (400035, 400038, 1, 'Multiplication', 'Multiplication.', 'PRINT 6*7', ' 42 ', 'INFERRED', 0);
INSERT INTO entry_error (entry_id, form_id, parameter_id, error_code, operation, cause, verified, position, evidence) VALUES (400035, NULL, NULL, 'OV', 'ADD', 'The product is too large.', 0, 1, 'INFERRED');

-- /
INSERT INTO entry (id, layer_id, name, category_id, description, notes, usage_mode, operation, redefines_id, difference_notes, evidence) VALUES (400036, 400001, '/', 4, 'Division.', NULL, 'BOTH', 'ADD', NULL, NULL, 'INFERRED');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (430081, 'entry', 400036, 400001, NULL, NULL);
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence) VALUES (400039, 400036, 1, NULL, NULL, NULL, 400001, NULL, NULL, 2, 'LEFT', 1, 'INFERRED');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (430082, 'syntax_form', 400039, 400001, NULL, NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (400047, 400039, 'left', 'NONE', NULL, NULL, 'Left operand.', 'INFERRED');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (400048, 400039, 'right', 'NONE', NULL, NULL, 'Right operand.', 'INFERRED');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (4000182, 400039, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (4000183, 400039, 4000182, 1, 'PARAMETER', 0, NULL, 400047, 400004);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (4000184, 400039, 4000182, 2, 'KEYWORD', 0, NULL, 400032);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (4000185, 400039, 4000182, 3, 'PARAMETER', 0, NULL, 400048, 400004);
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 400039, id, 'FULL', NULL, 'INFERRED' FROM action WHERE code = 'OP_DIV';
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, evidence, verified) VALUES (400036, 400039, 1, 'Division', 'Division.', 'PRINT 7/2', ' 3.5 ', 'INFERRED', 0);
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, evidence, verified) VALUES (400036, 400039, 2, 'Division by zero', 'Division by zero.', 'PRINT 1/0', '?/0 ERROR IN 0', 'INFERRED', 0);
INSERT INTO entry_error (entry_id, form_id, parameter_id, error_code, operation, cause, verified, position, evidence) VALUES (400036, NULL, NULL, '/0', 'ADD', 'The divisor is 0.', 0, 1, 'INFERRED');
INSERT INTO entry_error (entry_id, form_id, parameter_id, error_code, operation, cause, verified, position, evidence) VALUES (400036, NULL, NULL, 'OV', 'ADD', 'The quotient is too large.', 0, 2, 'INFERRED');

-- ( )
INSERT INTO entry (id, layer_id, name, category_id, description, notes, usage_mode, operation, redefines_id, difference_notes, evidence) VALUES (400037, 400001, '( )', 4, 'Parentheses: the expression inside is evaluated first.', NULL, 'BOTH', 'ADD', NULL, NULL, 'INFERRED');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (430083, 'entry', 400037, 400001, NULL, NULL);
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence) VALUES (400040, 400037, 1, NULL, NULL, NULL, 400001, NULL, NULL, NULL, 'NONE', 8, 'INFERRED');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (430084, 'syntax_form', 400040, 400001, NULL, NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (400049, 400040, 'expression', 'NONE', NULL, NULL, 'Expression evaluated first.', 'INFERRED');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (4000186, 400040, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (4000187, 400040, 4000186, 1, 'LITERAL', 0, NULL, '(');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (4000188, 400040, 4000186, 2, 'PARAMETER', 1, NULL, 400049, 400004);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (4000189, 400040, 4000186, 3, 'LITERAL', 1, NULL, ')');
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 400040, id, 'FULL', NULL, 'INFERRED' FROM action WHERE code = 'OP_GROUP';
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, evidence, verified) VALUES (400037, 400040, 1, 'Parentheses first', 'Parentheses first.', 'PRINT (2+3)*4', ' 20 ', 'INFERRED', 0);

-- <
INSERT INTO entry (id, layer_id, name, category_id, description, notes, usage_mode, operation, redefines_id, difference_notes, evidence) VALUES (400038, 400001, '<', 4, 'Less than: relational sign, only in IF.', 'The three signs can be combined in any order, each one adding a case (bit mask 01 <, 02 =, 04 >). A comparison has no value outside IF.', 'BOTH', 'ADD', NULL, NULL, 'INFERRED');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (430085, 'entry', 400038, 400001, NULL, NULL);
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence, returns_value) VALUES (400041, 400038, 1, 'In IF', NULL, NULL, NULL, NULL, NULL, NULL, NULL, 6, 'INFERRED', 0);
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (430086, 'syntax_form', 400041, 400001, NULL, NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (400050, 400041, 'left', 'NONE', NULL, NULL, 'Left operand.', 'INFERRED');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (400051, 400041, 'right', 'NONE', NULL, NULL, 'Right operand.', 'INFERRED');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (4000190, 400041, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (4000191, 400041, 4000190, 1, 'PARAMETER', 0, NULL, 400050, 400004);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (4000192, 400041, 4000190, 2, 'KEYWORD', 0, NULL, 400026);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (4000193, 400041, 4000190, 3, 'PARAMETER', 0, NULL, 400051, 400004);
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 400041, id, 'FULL', NULL, 'INFERRED' FROM action WHERE code = 'OP_LT';
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 400041, id, 'PARTIAL', 'Combined with another sign', 'INFERRED' FROM action WHERE code = 'OP_LE';
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 400041, id, 'PARTIAL', 'Combined with another sign', 'INFERRED' FROM action WHERE code = 'OP_NE';
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, evidence, verified) VALUES (400038, 400041, 1, 'Less than and not equal', 'Less than and not equal.', '10 IF 2<3 THEN PRINT "LT"
20 IF 2<>3 THEN PRINT "NE"', 'LT
NE', 'INFERRED', 0);

-- =
INSERT INTO entry (id, layer_id, name, category_id, description, notes, usage_mode, operation, redefines_id, difference_notes, evidence) VALUES (400039, 400001, '=', 4, 'Equal: relational sign, only in IF.', 'The three signs can be combined in any order, each one adding a case (bit mask 01 <, 02 =, 04 >). A comparison has no value outside IF.', 'BOTH', 'ADD', NULL, NULL, 'INFERRED');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (430087, 'entry', 400039, 400001, NULL, NULL);
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence, returns_value) VALUES (400042, 400039, 1, 'In IF', NULL, NULL, NULL, NULL, NULL, NULL, NULL, 6, 'INFERRED', 0);
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (430088, 'syntax_form', 400042, 400001, NULL, NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (400052, 400042, 'left', 'NONE', NULL, NULL, 'Left operand.', 'INFERRED');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (400053, 400042, 'right', 'NONE', NULL, NULL, 'Right operand.', 'INFERRED');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (4000194, 400042, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (4000195, 400042, 4000194, 1, 'PARAMETER', 0, NULL, 400052, 400004);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (4000196, 400042, 4000194, 2, 'KEYWORD', 0, NULL, 400027);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (4000197, 400042, 4000194, 3, 'PARAMETER', 0, NULL, 400053, 400004);
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 400042, id, 'FULL', NULL, 'INFERRED' FROM action WHERE code = 'OP_EQ';
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 400042, id, 'PARTIAL', 'Combined with another sign', 'INFERRED' FROM action WHERE code = 'OP_LE';
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 400042, id, 'PARTIAL', 'Combined with another sign', 'INFERRED' FROM action WHERE code = 'OP_GE';
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, evidence, verified) VALUES (400039, 400042, 1, 'Equal', 'Equal.', '10 IF 4=4 THEN PRINT "EQ"', 'EQ', 'INFERRED', 0);

-- >
INSERT INTO entry (id, layer_id, name, category_id, description, notes, usage_mode, operation, redefines_id, difference_notes, evidence) VALUES (400040, 400001, '>', 4, 'Greater than: relational sign, only in IF.', 'The three signs can be combined in any order, each one adding a case (bit mask 01 <, 02 =, 04 >). A comparison has no value outside IF.', 'BOTH', 'ADD', NULL, NULL, 'INFERRED');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (430089, 'entry', 400040, 400001, NULL, NULL);
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence, returns_value) VALUES (400043, 400040, 1, 'In IF', NULL, NULL, NULL, NULL, NULL, NULL, NULL, 6, 'INFERRED', 0);
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (430090, 'syntax_form', 400043, 400001, NULL, NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (400054, 400043, 'left', 'NONE', NULL, NULL, 'Left operand.', 'INFERRED');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (400055, 400043, 'right', 'NONE', NULL, NULL, 'Right operand.', 'INFERRED');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (4000198, 400043, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (4000199, 400043, 4000198, 1, 'PARAMETER', 0, NULL, 400054, 400004);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (4000200, 400043, 4000198, 2, 'KEYWORD', 0, NULL, 400028);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (4000201, 400043, 4000198, 3, 'PARAMETER', 0, NULL, 400055, 400004);
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 400043, id, 'FULL', NULL, 'INFERRED' FROM action WHERE code = 'OP_GT';
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 400043, id, 'PARTIAL', 'Combined with another sign', 'INFERRED' FROM action WHERE code = 'OP_GE';
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 400043, id, 'PARTIAL', 'Combined with another sign', 'INFERRED' FROM action WHERE code = 'OP_NE';
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, evidence, verified) VALUES (400040, 400043, 1, 'Greater than', 'Greater than.', '10 IF 5>2 THEN PRINT "GT"', 'GT', 'INFERRED', 0);

INSERT INTO block_structure (id, layer_id, code, name, kind_id, description, operation, redefines_id, evidence) VALUES (407001, 400001, 'FOR_NEXT', 'FOR...NEXT loop', (SELECT id FROM control_structure_kind WHERE code = 'FOR'), 'Counted loop with a control variable.', 'ADD', NULL, 'INFERRED');
INSERT INTO block_structure_part (id, structure_id, position, role, entry_id, form_id, optional, repeatable, evidence) VALUES (407101, 407001, 1, 'OPEN', 400013, NULL, 0, 0, 'INFERRED');
INSERT INTO block_structure_part (id, structure_id, position, role, entry_id, form_id, optional, repeatable, evidence) VALUES (407102, 407001, 2, 'CLOSE', 400014, NULL, 0, 0, 'INFERRED');
INSERT INTO block_structure (id, layer_id, code, name, kind_id, description, operation, redefines_id, evidence) VALUES (407002, 400001, 'GOSUB_RETURN', 'GOSUB...RETURN subroutine call', (SELECT id FROM control_structure_kind WHERE code = 'GOSUB'), 'Subroutine call: jumps to a routine and comes back after the call.', 'ADD', NULL, 'INFERRED');
INSERT INTO block_structure_part (id, structure_id, position, role, entry_id, form_id, optional, repeatable, evidence) VALUES (407103, 407002, 1, 'OPEN', 400010, NULL, 0, 0, 'INFERRED');
INSERT INTO block_structure_part (id, structure_id, position, role, entry_id, form_id, optional, repeatable, evidence) VALUES (407104, 407002, 2, 'CLOSE', 400011, NULL, 0, 0, 'INFERRED');

INSERT INTO open_question (layer_id, position, question) VALUES (400001, 1, 'Test on an emulator (with the 88-SIO rev 1 or 2SIO patched tape): line 0, INPUT with too many values, the exact limits of the E format, RND distribution, USR argument passing.');
INSERT INTO open_question (layer_id, position, question) VALUES (400001, 2, 'No manual of version 1.0 has been found: the 1975 manual in data/sources/altair describes later versions.');
INSERT INTO reference (entry_id, related_entry_id, kind) VALUES (400018, 400019, 'SEE_ALSO');
INSERT INTO reference (entry_id, related_entry_id, kind) VALUES (400020, 400019, 'SEE_ALSO');
INSERT INTO reference (entry_id, related_entry_id, kind) VALUES (400015, 400016, 'SEE_ALSO');
INSERT INTO reference (entry_id, related_entry_id, kind) VALUES (400003, 400004, 'SEE_ALSO');
INSERT INTO reference (entry_id, related_entry_id, kind) VALUES (400025, 400026, 'SEE_ALSO');
INSERT INTO reference (entry_id, related_entry_id, kind) VALUES (400030, 400029, 'SEE_ALSO');

-- ================= layer ALTAIR_BASIC_2_0_8K_layer
INSERT INTO character_code (id, layer_id, code, evidence, operation, redefines_id, kind, unused_behaviour, notes) VALUES (401200, 400002, 0, 'INFERRED', 'REPLACE', 401000, 'UNUSED', 'NOTHING', 'Ignored by the line editor: not echoed, not stored.');
INSERT INTO character_code (id, layer_id, code, evidence, operation, redefines_id, kind, unused_behaviour, notes) VALUES (401201, 400002, 1, 'INFERRED', 'REPLACE', 401001, 'UNUSED', 'NOTHING', 'Ignored by the line editor: not echoed, not stored.');
INSERT INTO character_code (id, layer_id, code, evidence, operation, redefines_id, kind, unused_behaviour, notes) VALUES (401202, 400002, 2, 'INFERRED', 'REPLACE', 401002, 'UNUSED', 'NOTHING', 'Ignored by the line editor: not echoed, not stored.');
INSERT INTO character_code (id, layer_id, code, evidence, operation, redefines_id, kind, name, action, notes) VALUES (401203, 400002, 3, 'INFERRED', 'REPLACE', 401003, 'CONTROL', 'CTRL + C', 'Stops the running program', 'Checked before every statement and while listing; the program stops with {{BREAK IN n}}. The name: [9] p. 42.');
INSERT INTO character_code (id, layer_id, code, evidence, operation, redefines_id, kind, unused_behaviour, notes) VALUES (401204, 400002, 4, 'INFERRED', 'REPLACE', 401004, 'UNUSED', 'NOTHING', 'Ignored by the line editor: not echoed, not stored.');
INSERT INTO character_code (id, layer_id, code, evidence, operation, redefines_id, kind, unused_behaviour, notes) VALUES (401205, 400002, 5, 'INFERRED', 'REPLACE', 401005, 'UNUSED', 'NOTHING', 'Ignored by the line editor: not echoed, not stored.');
INSERT INTO character_code (id, layer_id, code, evidence, operation, redefines_id, kind, unused_behaviour, notes) VALUES (401206, 400002, 6, 'INFERRED', 'REPLACE', 401006, 'UNUSED', 'NOTHING', 'Ignored by the line editor: not echoed, not stored.');
INSERT INTO character_code (id, layer_id, code, evidence, operation, redefines_id, kind, action, notes) VALUES (401207, 400002, 7, 'INFERRED', 'REPLACE', 401007, 'CONTROL', 'Rings the bell', 'Sent when the input line is full (71 characters).');
INSERT INTO character_code (id, layer_id, code, evidence, operation, redefines_id, kind, unused_behaviour, notes) VALUES (401208, 400002, 8, 'INFERRED', 'REPLACE', 401008, 'UNUSED', 'NOTHING', 'Ignored by the line editor: not echoed, not stored.');
INSERT INTO character_code (id, layer_id, code, evidence, operation, redefines_id, kind, unused_behaviour, notes) VALUES (401209, 400002, 9, 'INFERRED', 'REPLACE', 401009, 'UNUSED', 'NOTHING', 'Ignored by the line editor: not echoed, not stored.');
INSERT INTO character_code (id, layer_id, code, evidence, operation, redefines_id, kind, unused_behaviour, notes) VALUES (401210, 400002, 10, 'INFERRED', 'REPLACE', 401010, 'UNUSED', 'NOTHING', 'Ignored by the line editor: not echoed, not stored.');
INSERT INTO character_code (id, layer_id, code, evidence, operation, redefines_id, kind, unused_behaviour, notes) VALUES (401211, 400002, 11, 'INFERRED', 'REPLACE', 401011, 'UNUSED', 'NOTHING', 'Ignored by the line editor: not echoed, not stored.');
INSERT INTO character_code (id, layer_id, code, evidence, operation, redefines_id, kind, unused_behaviour, notes) VALUES (401212, 400002, 12, 'INFERRED', 'REPLACE', 401012, 'UNUSED', 'NOTHING', 'Ignored by the line editor: not echoed, not stored.');
INSERT INTO character_code (id, layer_id, code, evidence, operation, redefines_id, kind, action, notes) VALUES (401213, 400002, 13, 'INFERRED', 'REPLACE', 401013, 'CONTROL', 'Ends the input line', 'On output CR, LF and the NUL characters set by NULL.');
INSERT INTO character_code (id, layer_id, code, evidence, operation, redefines_id, kind, unused_behaviour, notes) VALUES (401214, 400002, 14, 'INFERRED', 'REPLACE', 401014, 'UNUSED', 'NOTHING', 'Ignored by the line editor: not echoed, not stored.');
INSERT INTO character_code (id, layer_id, code, evidence, operation, redefines_id, kind, name, action, notes) VALUES (401215, 400002, 15, 'INFERRED', 'REPLACE', 401015, 'CONTROL', 'CTRL + O', 'Switches the output off and on', 'The output flag is at 020FH. The name: [9] p. 42.');
INSERT INTO character_code (id, layer_id, code, evidence, kind, unused_behaviour, notes) VALUES (401216, 400002, 16, 'INFERRED', 'UNUSED', 'NOTHING', 'Ignored by the line editor: not echoed, not stored.');
INSERT INTO character_code (id, layer_id, code, evidence, kind, unused_behaviour, notes) VALUES (401217, 400002, 17, 'INFERRED', 'UNUSED', 'NOTHING', 'Ignored by the line editor: not echoed, not stored.');
INSERT INTO character_code (id, layer_id, code, evidence, kind, unused_behaviour, notes) VALUES (401218, 400002, 18, 'INFERRED', 'UNUSED', 'NOTHING', 'Ignored by the line editor: not echoed, not stored.');
INSERT INTO character_code (id, layer_id, code, evidence, kind, unused_behaviour, notes) VALUES (401219, 400002, 19, 'INFERRED', 'UNUSED', 'NOTHING', 'Ignored by the line editor: not echoed, not stored.');
INSERT INTO character_code (id, layer_id, code, evidence, kind, unused_behaviour, notes) VALUES (401220, 400002, 20, 'INFERRED', 'UNUSED', 'NOTHING', 'Ignored by the line editor: not echoed, not stored.');
INSERT INTO character_code (id, layer_id, code, evidence, kind, unused_behaviour, notes) VALUES (401221, 400002, 21, 'INFERRED', 'UNUSED', 'NOTHING', 'Ignored by the line editor: not echoed, not stored.');
INSERT INTO character_code (id, layer_id, code, evidence, kind, unused_behaviour, notes) VALUES (401222, 400002, 22, 'INFERRED', 'UNUSED', 'NOTHING', 'Ignored by the line editor: not echoed, not stored.');
INSERT INTO character_code (id, layer_id, code, evidence, kind, unused_behaviour, notes) VALUES (401223, 400002, 23, 'INFERRED', 'UNUSED', 'NOTHING', 'Ignored by the line editor: not echoed, not stored.');
INSERT INTO character_code (id, layer_id, code, evidence, kind, unused_behaviour, notes) VALUES (401224, 400002, 24, 'INFERRED', 'UNUSED', 'NOTHING', 'Ignored by the line editor: not echoed, not stored.');
INSERT INTO character_code (id, layer_id, code, evidence, kind, unused_behaviour, notes) VALUES (401225, 400002, 25, 'INFERRED', 'UNUSED', 'NOTHING', 'Ignored by the line editor: not echoed, not stored.');
INSERT INTO character_code (id, layer_id, code, evidence, kind, unused_behaviour, notes) VALUES (401226, 400002, 26, 'INFERRED', 'UNUSED', 'NOTHING', 'Ignored by the line editor: not echoed, not stored.');
INSERT INTO character_code (id, layer_id, code, evidence, kind, unused_behaviour, notes) VALUES (401227, 400002, 27, 'INFERRED', 'UNUSED', 'NOTHING', 'Ignored by the line editor: not echoed, not stored.');
INSERT INTO character_code (id, layer_id, code, evidence, kind, unused_behaviour, notes) VALUES (401228, 400002, 28, 'INFERRED', 'UNUSED', 'NOTHING', 'Ignored by the line editor: not echoed, not stored.');
INSERT INTO character_code (id, layer_id, code, evidence, kind, unused_behaviour, notes) VALUES (401229, 400002, 29, 'INFERRED', 'UNUSED', 'NOTHING', 'Ignored by the line editor: not echoed, not stored.');
INSERT INTO character_code (id, layer_id, code, evidence, kind, unused_behaviour, notes) VALUES (401230, 400002, 30, 'INFERRED', 'UNUSED', 'NOTHING', 'Ignored by the line editor: not echoed, not stored.');
INSERT INTO character_code (id, layer_id, code, evidence, kind, unused_behaviour, notes) VALUES (401231, 400002, 31, 'INFERRED', 'UNUSED', 'NOTHING', 'Ignored by the line editor: not echoed, not stored.');
INSERT INTO character_code (id, layer_id, code, evidence, kind, unused_behaviour, notes) VALUES (401325, 400002, 125, 'INFERRED', 'UNUSED', 'NOTHING', 'Ignored by the line editor: not echoed, not stored.');
INSERT INTO character_code (id, layer_id, code, evidence, kind, unused_behaviour, notes) VALUES (401326, 400002, 126, 'INFERRED', 'UNUSED', 'NOTHING', 'Ignored by the line editor: not echoed, not stored.');
INSERT INTO character_code (id, layer_id, code, evidence, kind, unused_behaviour, notes) VALUES (401327, 400002, 127, 'INFERRED', 'UNUSED', 'NOTHING', 'Ignored by the line editor: not echoed, not stored.');
INSERT INTO key_code (id, layer_id, machine_id, key, modifier, code, is_modifier, evidence, is_special, decoded_by, notes, layout_x, layout_y, operation, redefines_id) VALUES (403501, 400002, 400001, 'A', 'CTRL', 1, 0, 'MANUAL', 0, 'HARDWARE', '[5] p. 12; Fig. 12 [[CTRL]] + letter: control code 1. BASIC 2.0: ignored by the line editor.', 1.25, 2, 'REPLACE', 403001);
INSERT INTO key_code_read (key_code_id, method_id) VALUES (403501, 403900);
INSERT INTO key_code (id, layer_id, machine_id, key, modifier, code, is_modifier, evidence, is_special, decoded_by, notes, layout_x, layout_y, operation, redefines_id) VALUES (403503, 400002, 400001, 'B', 'CTRL', 2, 0, 'MANUAL', 0, 'HARDWARE', '[5] p. 12; Fig. 12 [[CTRL]] + letter: control code 2. BASIC 2.0: ignored by the line editor.', 5.75, 3, 'REPLACE', 403003);
INSERT INTO key_code_read (key_code_id, method_id) VALUES (403503, 403900);
INSERT INTO key_code (id, layer_id, machine_id, key, modifier, code, is_modifier, evidence, is_special, decoded_by, notes, layout_x, layout_y, operation, redefines_id) VALUES (403505, 400002, 400001, 'C', 'CTRL', 3, 0, 'MANUAL', 0, 'HARDWARE', '[5] p. 12; Fig. 12 [[CTRL]] + letter: control code 3. BASIC 2.0: stops the running program.', 3.75, 3, 'REPLACE', 403005);
INSERT INTO key_code_read (key_code_id, method_id) VALUES (403505, 403900);
INSERT INTO key_code (id, layer_id, machine_id, key, modifier, code, is_modifier, evidence, is_special, decoded_by, notes, layout_x, layout_y, operation, redefines_id) VALUES (403507, 400002, 400001, 'D', 'CTRL', 4, 0, 'MANUAL', 0, 'HARDWARE', '[5] p. 12; Fig. 12 [[CTRL]] + letter: control code 4. BASIC 2.0: ignored by the line editor.', 3.25, 2, 'REPLACE', 403007);
INSERT INTO key_code_read (key_code_id, method_id) VALUES (403507, 403900);
INSERT INTO key_code (id, layer_id, machine_id, key, modifier, code, is_modifier, evidence, is_special, decoded_by, notes, layout_x, layout_y, operation, redefines_id) VALUES (403509, 400002, 400001, 'E', 'CTRL', 5, 0, 'MANUAL', 0, 'HARDWARE', '[5] p. 12; Fig. 12 [[CTRL]] + letter: control code 5. BASIC 2.0: ignored by the line editor.', 3.0, 1, 'REPLACE', 403009);
INSERT INTO key_code_read (key_code_id, method_id) VALUES (403509, 403900);
INSERT INTO key_code (id, layer_id, machine_id, key, modifier, code, is_modifier, evidence, is_special, decoded_by, notes, layout_x, layout_y, operation, redefines_id) VALUES (403511, 400002, 400001, 'F', 'CTRL', 6, 0, 'MANUAL', 0, 'HARDWARE', '[5] p. 12; Fig. 12 [[CTRL]] + letter: control code 6. BASIC 2.0: ignored by the line editor.', 4.25, 2, 'REPLACE', 403011);
INSERT INTO key_code_read (key_code_id, method_id) VALUES (403511, 403900);
INSERT INTO key_code (id, layer_id, machine_id, key, modifier, code, is_modifier, evidence, is_special, decoded_by, notes, layout_x, layout_y, operation, redefines_id) VALUES (403513, 400002, 400001, 'G', 'CTRL', 7, 0, 'MANUAL', 0, 'HARDWARE', '[5] p. 12; Fig. 12 [[CTRL]] + letter: control code 7. BASIC 2.0: ignored by the line editor.', 5.25, 2, 'REPLACE', 403013);
INSERT INTO key_code_read (key_code_id, method_id) VALUES (403513, 403900);
INSERT INTO key_code (id, layer_id, machine_id, key, modifier, code, is_modifier, evidence, is_special, decoded_by, notes, layout_x, layout_y, operation, redefines_id) VALUES (403515, 400002, 400001, 'H', 'CTRL', 8, 0, 'MANUAL', 0, 'HARDWARE', '[5] p. 12; Fig. 12 [[CTRL]] + letter: control code 8. BASIC 2.0: ignored by the line editor.', 6.25, 2, 'REPLACE', 403015);
INSERT INTO key_code_read (key_code_id, method_id) VALUES (403515, 403900);
INSERT INTO key_code (id, layer_id, machine_id, key, modifier, code, is_modifier, evidence, is_special, decoded_by, notes, layout_x, layout_y, operation, redefines_id) VALUES (403517, 400002, 400001, 'I', 'CTRL', 9, 0, 'MANUAL', 0, 'HARDWARE', '[5] p. 12; Fig. 12 [[CTRL]] + letter: control code 9. BASIC 2.0: ignored by the line editor.', 8.0, 1, 'REPLACE', 403017);
INSERT INTO key_code_read (key_code_id, method_id) VALUES (403517, 403900);
INSERT INTO key_code (id, layer_id, machine_id, key, modifier, code, is_modifier, evidence, is_special, decoded_by, notes, layout_x, layout_y, operation, redefines_id) VALUES (403519, 400002, 400001, 'J', 'CTRL', 10, 0, 'MANUAL', 0, 'HARDWARE', '[5] p. 12; Fig. 12 [[CTRL]] + letter: control code 10. BASIC 2.0: ignored by the line editor.', 7.25, 2, 'REPLACE', 403019);
INSERT INTO key_code_read (key_code_id, method_id) VALUES (403519, 403900);
INSERT INTO key_code (id, layer_id, machine_id, key, modifier, code, is_modifier, evidence, is_special, decoded_by, notes, layout_x, layout_y, operation, redefines_id) VALUES (403521, 400002, 400001, 'K', 'CTRL', 11, 0, 'MANUAL', 0, 'HARDWARE', '[5] p. 12; Fig. 12 [[CTRL]] + letter: control code 11. BASIC 2.0: ignored by the line editor.', 8.25, 2, 'REPLACE', 403021);
INSERT INTO key_code_read (key_code_id, method_id) VALUES (403521, 403900);
INSERT INTO key_code (id, layer_id, machine_id, key, modifier, code, is_modifier, evidence, is_special, decoded_by, notes, layout_x, layout_y, operation, redefines_id) VALUES (403523, 400002, 400001, 'K', 'SHIFT + CTRL', 27, 0, 'MANUAL', 0, 'HARDWARE', '[5] p. 12; Fig. 12 Note 7: [[SHIFT]] + [[CTRL]] + [[K]]. BASIC 2.0: ignored by the line editor.', 8.25, 2, 'REPLACE', 403023);
INSERT INTO key_code_read (key_code_id, method_id) VALUES (403523, 403900);
INSERT INTO key_code (id, layer_id, machine_id, key, modifier, code, is_modifier, evidence, is_special, decoded_by, notes, layout_x, layout_y, operation, redefines_id) VALUES (403525, 400002, 400001, 'L', 'CTRL', 12, 0, 'MANUAL', 0, 'HARDWARE', '[5] p. 12; Fig. 12 [[CTRL]] + letter: control code 12. BASIC 2.0: ignored by the line editor.', 9.25, 2, 'REPLACE', 403025);
INSERT INTO key_code_read (key_code_id, method_id) VALUES (403525, 403900);
INSERT INTO key_code (id, layer_id, machine_id, key, modifier, code, is_modifier, evidence, is_special, decoded_by, notes, layout_x, layout_y, operation, redefines_id) VALUES (403527, 400002, 400001, 'L', 'SHIFT + CTRL', 28, 0, 'MANUAL', 0, 'HARDWARE', '[5] p. 12; Fig. 12 Note 7: [[SHIFT]] + [[CTRL]] + [[L]]. BASIC 2.0: ignored by the line editor.', 9.25, 2, 'REPLACE', 403027);
INSERT INTO key_code_read (key_code_id, method_id) VALUES (403527, 403900);
INSERT INTO key_code (id, layer_id, machine_id, key, modifier, code, is_modifier, evidence, is_special, decoded_by, notes, layout_x, layout_y, operation, redefines_id) VALUES (403531, 400002, 400001, 'M', 'SHIFT + CTRL', 29, 0, 'MANUAL', 0, 'HARDWARE', '[5] p. 12; Fig. 12 Note 7: [[SHIFT]] + [[CTRL]] + [[M]]. BASIC 2.0: ignored by the line editor.', 7.75, 3, 'REPLACE', 403031);
INSERT INTO key_code_read (key_code_id, method_id) VALUES (403531, 403900);
INSERT INTO key_code (id, layer_id, machine_id, key, modifier, code, is_modifier, evidence, is_special, decoded_by, notes, layout_x, layout_y, operation, redefines_id) VALUES (403533, 400002, 400001, 'N', 'CTRL', 14, 0, 'MANUAL', 0, 'HARDWARE', '[5] p. 12; Fig. 12 [[CTRL]] + letter: control code 14. BASIC 2.0: ignored by the line editor.', 6.75, 3, 'REPLACE', 403033);
INSERT INTO key_code_read (key_code_id, method_id) VALUES (403533, 403900);
INSERT INTO key_code (id, layer_id, machine_id, key, modifier, code, is_modifier, evidence, is_special, decoded_by, notes, layout_x, layout_y, operation, redefines_id) VALUES (403535, 400002, 400001, 'N', 'SHIFT + CTRL', 30, 0, 'MANUAL', 0, 'HARDWARE', '[5] p. 12; Fig. 12 Note 7: [[SHIFT]] + [[CTRL]] + [[N]]. BASIC 2.0: ignored by the line editor.', 6.75, 3, 'REPLACE', 403035);
INSERT INTO key_code_read (key_code_id, method_id) VALUES (403535, 403900);
INSERT INTO key_code (id, layer_id, machine_id, key, modifier, code, is_modifier, evidence, is_special, decoded_by, notes, layout_x, layout_y, operation, redefines_id) VALUES (403537, 400002, 400001, 'O', 'CTRL', 15, 0, 'MANUAL', 0, 'HARDWARE', '[5] p. 12; Fig. 12 [[CTRL]] + letter: control code 15. BASIC 2.0: switches the output off and on.', 9.0, 1, 'REPLACE', 403037);
INSERT INTO key_code_read (key_code_id, method_id) VALUES (403537, 403900);
INSERT INTO key_code (id, layer_id, machine_id, key, modifier, code, is_modifier, evidence, is_special, decoded_by, notes, layout_x, layout_y, operation, redefines_id) VALUES (403539, 400002, 400001, 'O', 'SHIFT + CTRL', 31, 0, 'MANUAL', 0, 'HARDWARE', '[5] p. 12; Fig. 12 Note 7: [[SHIFT]] + [[CTRL]] + [[O]]. BASIC 2.0: ignored by the line editor.', 9.0, 1, 'REPLACE', 403039);
INSERT INTO key_code_read (key_code_id, method_id) VALUES (403539, 403900);
INSERT INTO key_code (id, layer_id, machine_id, key, modifier, code, is_modifier, evidence, is_special, decoded_by, notes, layout_x, layout_y, operation, redefines_id) VALUES (403541, 400002, 400001, 'P', 'CTRL', 16, 0, 'MANUAL', 0, 'HARDWARE', '[5] p. 12; Fig. 12 [[CTRL]] + letter: control code 16. BASIC 2.0: ignored by the line editor.', 10.0, 1, 'REPLACE', 403041);
INSERT INTO key_code_read (key_code_id, method_id) VALUES (403541, 403900);
INSERT INTO key_code (id, layer_id, machine_id, key, modifier, code, is_modifier, evidence, is_special, decoded_by, notes, layout_x, layout_y, operation, redefines_id) VALUES (403543, 400002, 400001, 'P', 'SHIFT + CTRL', 0, 0, 'MANUAL', 0, 'HARDWARE', '[5] p. 12; Fig. 12 Note 7: [[SHIFT]] + [[CTRL]] + [[P]]. BASIC 2.0: ignored by the line editor.', 10.0, 1, 'REPLACE', 403043);
INSERT INTO key_code_read (key_code_id, method_id) VALUES (403543, 403900);
INSERT INTO key_code (id, layer_id, machine_id, key, modifier, code, is_modifier, evidence, is_special, decoded_by, notes, layout_x, layout_y, operation, redefines_id) VALUES (403545, 400002, 400001, 'Q', 'CTRL', 17, 0, 'MANUAL', 0, 'HARDWARE', '[5] p. 12; Fig. 12 [[CTRL]] + letter: control code 17. BASIC 2.0: ignored by the line editor.', 1.0, 1, 'REPLACE', 403045);
INSERT INTO key_code_read (key_code_id, method_id) VALUES (403545, 403900);
INSERT INTO key_code (id, layer_id, machine_id, key, modifier, code, is_modifier, evidence, is_special, decoded_by, notes, layout_x, layout_y, operation, redefines_id) VALUES (403547, 400002, 400001, 'R', 'CTRL', 18, 0, 'MANUAL', 0, 'HARDWARE', '[5] p. 12; Fig. 12 [[CTRL]] + letter: control code 18. BASIC 2.0: ignored by the line editor.', 4.0, 1, 'REPLACE', 403047);
INSERT INTO key_code_read (key_code_id, method_id) VALUES (403547, 403900);
INSERT INTO key_code (id, layer_id, machine_id, key, modifier, code, is_modifier, evidence, is_special, decoded_by, notes, layout_x, layout_y, operation, redefines_id) VALUES (403549, 400002, 400001, 'S', 'CTRL', 19, 0, 'MANUAL', 0, 'HARDWARE', '[5] p. 12; Fig. 12 [[CTRL]] + letter: control code 19. BASIC 2.0: ignored by the line editor.', 2.25, 2, 'REPLACE', 403049);
INSERT INTO key_code_read (key_code_id, method_id) VALUES (403549, 403900);
INSERT INTO key_code (id, layer_id, machine_id, key, modifier, code, is_modifier, evidence, is_special, decoded_by, notes, layout_x, layout_y, operation, redefines_id) VALUES (403551, 400002, 400001, 'T', 'CTRL', 20, 0, 'MANUAL', 0, 'HARDWARE', '[5] p. 12; Fig. 12 [[CTRL]] + letter: control code 20. BASIC 2.0: ignored by the line editor.', 5.0, 1, 'REPLACE', 403051);
INSERT INTO key_code_read (key_code_id, method_id) VALUES (403551, 403900);
INSERT INTO key_code (id, layer_id, machine_id, key, modifier, code, is_modifier, evidence, is_special, decoded_by, notes, layout_x, layout_y, operation, redefines_id) VALUES (403553, 400002, 400001, 'U', 'CTRL', 21, 0, 'MANUAL', 0, 'HARDWARE', '[5] p. 12; Fig. 12 [[CTRL]] + letter: control code 21. BASIC 2.0: ignored by the line editor.', 7.0, 1, 'REPLACE', 403053);
INSERT INTO key_code_read (key_code_id, method_id) VALUES (403553, 403900);
INSERT INTO key_code (id, layer_id, machine_id, key, modifier, code, is_modifier, evidence, is_special, decoded_by, notes, layout_x, layout_y, operation, redefines_id) VALUES (403555, 400002, 400001, 'V', 'CTRL', 22, 0, 'MANUAL', 0, 'HARDWARE', '[5] p. 12; Fig. 12 [[CTRL]] + letter: control code 22. BASIC 2.0: ignored by the line editor.', 4.75, 3, 'REPLACE', 403055);
INSERT INTO key_code_read (key_code_id, method_id) VALUES (403555, 403900);
INSERT INTO key_code (id, layer_id, machine_id, key, modifier, code, is_modifier, evidence, is_special, decoded_by, notes, layout_x, layout_y, operation, redefines_id) VALUES (403557, 400002, 400001, 'W', 'CTRL', 23, 0, 'MANUAL', 0, 'HARDWARE', '[5] p. 12; Fig. 12 [[CTRL]] + letter: control code 23. BASIC 2.0: ignored by the line editor.', 2.0, 1, 'REPLACE', 403057);
INSERT INTO key_code_read (key_code_id, method_id) VALUES (403557, 403900);
INSERT INTO key_code (id, layer_id, machine_id, key, modifier, code, is_modifier, evidence, is_special, decoded_by, notes, layout_x, layout_y, operation, redefines_id) VALUES (403559, 400002, 400001, 'X', 'CTRL', 24, 0, 'MANUAL', 0, 'HARDWARE', '[5] p. 12; Fig. 12 [[CTRL]] + letter: control code 24. BASIC 2.0: ignored by the line editor.', 2.75, 3, 'REPLACE', 403059);
INSERT INTO key_code_read (key_code_id, method_id) VALUES (403559, 403900);
INSERT INTO key_code (id, layer_id, machine_id, key, modifier, code, is_modifier, evidence, is_special, decoded_by, notes, layout_x, layout_y, operation, redefines_id) VALUES (403561, 400002, 400001, 'Y', 'CTRL', 25, 0, 'MANUAL', 0, 'HARDWARE', '[5] p. 12; Fig. 12 [[CTRL]] + letter: control code 25. BASIC 2.0: ignored by the line editor.', 6.0, 1, 'REPLACE', 403061);
INSERT INTO key_code_read (key_code_id, method_id) VALUES (403561, 403900);
INSERT INTO key_code (id, layer_id, machine_id, key, modifier, code, is_modifier, evidence, is_special, decoded_by, notes, layout_x, layout_y, operation, redefines_id) VALUES (403563, 400002, 400001, 'Z', 'CTRL', 26, 0, 'MANUAL', 0, 'HARDWARE', '[5] p. 12; Fig. 12 [[CTRL]] + letter: control code 26. BASIC 2.0: ignored by the line editor.', 1.75, 3, 'REPLACE', 403063);
INSERT INTO key_code_read (key_code_id, method_id) VALUES (403563, 403900);
INSERT INTO key_code (id, layer_id, machine_id, key, modifier, code, is_modifier, evidence, is_special, decoded_by, notes, layout_x, layout_y, is_keycap, operation, redefines_id) VALUES (403597, 400002, 400001, 'LINE FEED', NULL, 10, 0, 'MANUAL', 0, 'HARDWARE', '[5] p. 12; Fig. 12 Dedicated key: the same code as [[CTRL]] + [[J]]. BASIC 2.0: ignored by the line editor.', 11.0, 1, 1, 'REPLACE', 403097);
INSERT INTO key_code_read (key_code_id, method_id) VALUES (403597, 403900);
INSERT INTO key_code (id, layer_id, machine_id, key, modifier, code, is_modifier, evidence, is_special, decoded_by, notes, layout_x, layout_y, is_keycap, operation, redefines_id) VALUES (403598, 400002, 400001, 'ESC', NULL, 27, 0, 'MANUAL', 0, 'HARDWARE', '[5] p. 12; Fig. 12 The [[ESC]] key (note 6); also [[SHIFT]] + [[CTRL]] + [[K]]. BASIC 2.0: ignored by the line editor.', 0.0, 1, 1, 'REPLACE', 403098);
INSERT INTO key_code_read (key_code_id, method_id) VALUES (403598, 403900);
INSERT INTO key_code (id, layer_id, machine_id, key, modifier, code, is_modifier, evidence, is_special, decoded_by, notes, layout_x, layout_y, is_keycap, operation, redefines_id) VALUES (403599, 400002, 400001, 'RUB OUT', NULL, 127, 0, 'MANUAL', 0, 'HARDWARE', '[5] p. 12; Fig. 12 Printed RUB OUT on the keyboard of the photograph, DELETE on figure 12 of [5]. Blocked by CTRL. In BASIC 1.0 it does not delete: the key to delete is [[SHIFT]] + [[O]] (back arrow). BASIC 2.0: ignored by the line editor.', 11.25, 2, 1, 'REPLACE', 403099);
INSERT INTO key_code_read (key_code_id, method_id) VALUES (403599, 403900);

INSERT INTO data_type (id, layer_id, code, name, suffix, type_class_id, minimum, maximum, precision, bytes, notes, operation, redefines_id, standard_type_id, is_bcd, point_kind, mantissa_bits, is_signed, signed_evidence, exponent_bits, exponent_min, exponent_max, evidence) VALUES (400002, 400002, 'FLOAT32', 'Floating point', NULL, 3, -1.7014118346046923e+38, 1.7014116317805963e+38, '24-bit two''s complement mantissa (about 7 digits); 6 digits printed', 4, '4 bytes: exponent in excess 80H (00H = zero), then a 24-bit two''s complement mantissa, most significant byte first; value = mantissa / 2^23 * 2^(exponent - 80H). The layout of 1.0 with a biased exponent instead of a signed one; not MBF. Examples: 81 40 00 00 = 1, 7F 80 00 00 = -0.5, 80 58 B9 0C = LN 2 [6].', 'REPLACE', 400001, 6, 0, 'FLOATING', 24, 1, 'INFERRED', 8, -127, 127, 'INFERRED');
INSERT INTO data_type (id, layer_id, code, name, suffix, type_class_id, minimum, maximum, precision, bytes, notes, operation, redefines_id, standard_type_id, evidence) VALUES (400003, 400002, 'STRING', 'String', '$', 4, NULL, NULL, '0 to 255 characters', 4, 'Kept as a 4-byte descriptor (length, unused byte, address of the characters); the characters are in the string space (set at cold start by {{STRING SPACE}}, 200 bytes by default) or in the program text for a literal. Longer than 255: LS.', 'ADD', NULL, 9, 'INFERRED');
INSERT INTO variable_kind (id, layer_id, code, name, data_type_id, dimensions, name_rule, name_pattern, max_name_length, significant_chars, examples, notes, operation, redefines_id, role, evidence) VALUES (400004, 400002, 'NUMERIC_ARRAY', 'Numeric array', 400002, 255, 'same names as the numeric variables; an element is written with its subscripts in parentheses, separated by commas', '^[A-Z][A-Z0-9]*$', NULL, 2, 'A(5), B1(I,J)', 'Any number of dimensions. Without DIM an array is created with 11 elements (0 to 10) in each dimension used; DIM A(n,m) creates (n+1)*(m+1) elements. Arrays and simple variables with the same name are separate [6]. The number of dimensions is kept in one byte, hence 255 as the maximum; no other limit seen in the code (da verificare).', 'REPLACE', 400003, 'GENERAL', 'INFERRED');
INSERT INTO variable_kind (id, layer_id, code, name, data_type_id, dimensions, name_rule, name_pattern, max_name_length, significant_chars, examples, notes, operation, redefines_id, role, evidence) VALUES (400005, 400002, 'STRING', 'String variable', 400003, 0, 'a letter, optionally followed by a letter or a digit, then $; further letters and digits are read and ignored', '^[A-Z][A-Z0-9]*\$$', NULL, 2, 'A$, N1$', 'Bit 7 of the second name byte marks a string variable, so A and A$ are different variables [6] @ $0B24.', 'ADD', NULL, 'GENERAL', 'INFERRED');
INSERT INTO variable_kind (id, layer_id, code, name, data_type_id, dimensions, name_rule, name_pattern, max_name_length, significant_chars, examples, notes, operation, redefines_id, role, evidence) VALUES (400006, 400002, 'STRING_ARRAY', 'String array', 400003, 255, 'a letter, optionally followed by a letter or a digit, then $; further letters and digits are read and ignored; subscripts in parentheses', '^[A-Z][A-Z0-9]*\$$', NULL, 2, 'A$(3)', 'Elements are 4-byte descriptors.', 'ADD', NULL, 'GENERAL', 'INFERRED');
INSERT INTO variable_kind (id, layer_id, code, name, data_type_id, dimensions, name_rule, name_pattern, max_name_length, significant_chars, examples, notes, operation, redefines_id, role, evidence) VALUES (400007, 400002, 'FORMAL_PARAMETER', 'Formal parameter', 400002, 0, 'same names as the numeric variables', '^[A-Z][A-Z0-9]*$', NULL, 2, 'X, A1', 'The dummy argument written in DEF FN: a numeric variable that holds the value of the call only while the function is evaluated [6].', 'ADD', NULL, 'FORMAL_PARAMETER', 'INFERRED');
INSERT INTO variable_kind (id, layer_id, code, name, data_type_id, dimensions, name_rule, name_pattern, max_name_length, significant_chars, examples, notes, operation, redefines_id, role, evidence) VALUES (400008, 400002, 'USER_FUNCTION', 'User function', 400002, 0, 'FN followed by a letter and an optional letter or digit', '^FN[A-Z][A-Z0-9]?$', NULL, 2, 'FNA, FNB2', 'The name of a function defined by DEF FN [6].', 'ADD', NULL, 'USER_FUNCTION', 'INFERRED');
INSERT INTO variable_layout_field (variable_kind_id, layout, layout_name, position, name, offset, size, byte_order, description, evidence) VALUES (400004, 1, NULL, 1, 'Second character', 0, 1, NULL, 'As in the simple variables; bit 7 set for a string array.', 'INFERRED');
INSERT INTO variable_layout_field (variable_kind_id, layout, layout_name, position, name, offset, size, byte_order, description, evidence) VALUES (400004, 1, NULL, 2, 'First character', 1, 1, NULL, 'As in the simple variables.', 'INFERRED');
INSERT INTO variable_layout_field (variable_kind_id, layout, layout_name, position, name, offset, size, byte_order, description, evidence) VALUES (400004, 1, NULL, 3, 'Size', 2, 2, 'LITTLE', 'Bytes of the rest of the entry.', 'INFERRED');
INSERT INTO variable_layout_field (variable_kind_id, layout, layout_name, position, name, offset, size, byte_order, description, evidence) VALUES (400004, 1, NULL, 4, 'Dimensions', 4, 1, NULL, 'Number of dimensions.', 'INFERRED');
INSERT INTO variable_layout_field (variable_kind_id, layout, layout_name, position, name, offset, size, byte_order, description, evidence) VALUES (400004, 1, NULL, 5, 'Elements per dimension', 5, NULL, 'LITTLE', 'Two bytes for each dimension (the number of elements, n + 1).', 'INFERRED');
INSERT INTO variable_layout_field (variable_kind_id, layout, layout_name, position, name, offset, size, byte_order, description, evidence) VALUES (400004, 1, NULL, 6, 'Elements', NULL, NULL, NULL, '4 bytes each: numbers (exponent, mantissa) or string descriptors; zeroed at creation.', 'INFERRED');
INSERT INTO variable_layout_field (variable_kind_id, layout, layout_name, position, name, offset, size, byte_order, description, evidence) VALUES (400006, 1, NULL, 1, 'Second character', 0, 1, NULL, 'As in the simple variables; bit 7 set for a string array.', 'INFERRED');
INSERT INTO variable_layout_field (variable_kind_id, layout, layout_name, position, name, offset, size, byte_order, description, evidence) VALUES (400006, 1, NULL, 2, 'First character', 1, 1, NULL, 'As in the simple variables.', 'INFERRED');
INSERT INTO variable_layout_field (variable_kind_id, layout, layout_name, position, name, offset, size, byte_order, description, evidence) VALUES (400006, 1, NULL, 3, 'Size', 2, 2, 'LITTLE', 'Bytes of the rest of the entry.', 'INFERRED');
INSERT INTO variable_layout_field (variable_kind_id, layout, layout_name, position, name, offset, size, byte_order, description, evidence) VALUES (400006, 1, NULL, 4, 'Dimensions', 4, 1, NULL, 'Number of dimensions.', 'INFERRED');
INSERT INTO variable_layout_field (variable_kind_id, layout, layout_name, position, name, offset, size, byte_order, description, evidence) VALUES (400006, 1, NULL, 5, 'Elements per dimension', 5, NULL, 'LITTLE', 'Two bytes for each dimension (the number of elements, n + 1).', 'INFERRED');
INSERT INTO variable_layout_field (variable_kind_id, layout, layout_name, position, name, offset, size, byte_order, description, evidence) VALUES (400006, 1, NULL, 6, 'Elements', NULL, NULL, NULL, '4 bytes each: numbers (exponent, mantissa) or string descriptors; zeroed at creation.', 'INFERRED');
INSERT INTO variable_layout_field (variable_kind_id, layout, layout_name, position, name, offset, size, byte_order, description, evidence) VALUES (400005, 1, NULL, 1, 'Second character', 0, 1, NULL, 'ASCII code of the second character (00H if none) with bit 7 set.', 'INFERRED');
INSERT INTO variable_layout_field (variable_kind_id, layout, layout_name, position, name, offset, size, byte_order, description, evidence) VALUES (400005, 1, NULL, 2, 'First character', 1, 1, NULL, 'ASCII code of the first letter.', 'INFERRED');
INSERT INTO variable_layout_field (variable_kind_id, layout, layout_name, position, name, offset, size, byte_order, description, evidence) VALUES (400005, 1, NULL, 3, 'Length', 2, 1, NULL, '0 to 255.', 'INFERRED');
INSERT INTO variable_layout_field (variable_kind_id, layout, layout_name, position, name, offset, size, byte_order, description, evidence) VALUES (400005, 1, NULL, 4, 'Unused', 3, 1, NULL, 'Not used by the descriptor.', 'INFERRED');
INSERT INTO variable_layout_field (variable_kind_id, layout, layout_name, position, name, offset, size, byte_order, description, evidence) VALUES (400005, 1, NULL, 5, 'Address', 4, 2, 'LITTLE', 'Address of the characters, in the string space or in the program text.', 'INFERRED');
INSERT INTO variable_layout_field (variable_kind_id, layout, layout_name, position, name, offset, size, byte_order, description, evidence) VALUES (400008, 1, NULL, 1, 'Second character', 0, 1, NULL, 'Second character of the name, 00H if none.', 'INFERRED');
INSERT INTO variable_layout_field (variable_kind_id, layout, layout_name, position, name, offset, size, byte_order, description, evidence) VALUES (400008, 1, NULL, 2, 'First character', 1, 1, NULL, 'First letter of the name (see the notes of the kind).', 'INFERRED');
INSERT INTO variable_layout_field (variable_kind_id, layout, layout_name, position, name, offset, size, byte_order, description, evidence) VALUES (400008, 1, NULL, 3, 'Expression', 2, 2, 'LITTLE', 'Address of the expression after `=` in the DEF statement.', 'INFERRED');
INSERT INTO variable_layout_field (variable_kind_id, layout, layout_name, position, name, offset, size, byte_order, description, evidence) VALUES (400008, 1, NULL, 4, 'Parameter', 4, 2, 'LITTLE', 'Address of the value of the parameter variable.', 'INFERRED');
INSERT INTO parameter_kind (id, layer_id, code, name, nature, is_line_number, minimum, maximum, type_class_id, variable_kind_id, notes, operation, redefines_id, evidence) VALUES (400011, 400002, 'LINE_NUMBER', 'Line number', 'LITERAL', 1, 0, 65529, 1, NULL, 'Digits only, not an expression. A larger number gives SN (limit 6552 before the last digit) [6] @ $067E.', 'REPLACE', 400001, 'INFERRED');
INSERT INTO parameter_kind (id, layer_id, code, name, nature, is_line_number, minimum, maximum, type_class_id, variable_kind_id, notes, operation, redefines_id, evidence) VALUES (400012, 400002, 'INT_EXPR', 'Integer expression', 'EXPRESSION', 0, NULL, NULL, 1, NULL, 'A numeric expression converted to an integer (rounded down). The limits depend on the routine: 0-32767 for addresses (0665H), 0-255 for bytes (1037H); outside them FC.', 'ADD', NULL, 'INFERRED');
INSERT INTO parameter_kind (id, layer_id, code, name, nature, is_line_number, minimum, maximum, type_class_id, variable_kind_id, notes, operation, redefines_id, evidence) VALUES (400013, 400002, 'STR_EXPR', 'String expression', 'EXPRESSION', 0, NULL, NULL, 4, NULL, NULL, 'ADD', NULL, 'INFERRED');
INSERT INTO parameter_kind (id, layer_id, code, name, nature, is_line_number, minimum, maximum, type_class_id, variable_kind_id, notes, operation, redefines_id, evidence) VALUES (400014, 400002, 'STR_VAR', 'String variable name', 'VARIABLE', 0, NULL, NULL, NULL, 400005, NULL, 'ADD', NULL, 'INFERRED');
INSERT INTO parameter_kind (id, layer_id, code, name, nature, is_line_number, minimum, maximum, type_class_id, variable_kind_id, notes, operation, redefines_id, evidence) VALUES (400015, 400002, 'STR_ELEMENT', 'String array element', 'ARRAY_ELEMENT', 0, NULL, NULL, NULL, 400006, 'E.g. A$(2).', 'ADD', NULL, 'INFERRED');
INSERT INTO parameter_kind (id, layer_id, code, name, nature, is_line_number, minimum, maximum, type_class_id, variable_kind_id, notes, operation, redefines_id, evidence) VALUES (400016, 400002, 'STR_ARRAY_NAME', 'String array name', 'ARRAY_NAME', 0, NULL, NULL, NULL, 400006, NULL, 'ADD', NULL, 'INFERRED');
INSERT INTO parameter_kind (id, layer_id, code, name, nature, is_line_number, minimum, maximum, type_class_id, variable_kind_id, notes, operation, redefines_id, evidence) VALUES (400017, 400002, 'ANY_EXPR', 'Expression', 'EXPRESSION', 0, NULL, NULL, 5, NULL, 'Numeric or string expression.', 'ADD', NULL, 'INFERRED');
INSERT INTO parameter_kind (id, layer_id, code, name, nature, is_line_number, minimum, maximum, type_class_id, variable_kind_id, notes, operation, redefines_id, evidence) VALUES (400018, 400002, 'FN_NAME', 'Function name', 'FUNCTION_NAME', 0, NULL, NULL, NULL, NULL, 'The letters after FN.', 'ADD', NULL, 'INFERRED');
INSERT INTO parameter_kind (id, layer_id, code, name, nature, is_line_number, minimum, maximum, type_class_id, variable_kind_id, notes, operation, redefines_id, evidence) VALUES (400019, 400002, 'FORMAL_VAR', 'Formal parameter name', 'VARIABLE', 0, NULL, NULL, NULL, 400007, NULL, 'ADD', NULL, 'INFERRED');
INSERT INTO parameter_kind (id, layer_id, code, name, nature, is_line_number, minimum, maximum, type_class_id, variable_kind_id, notes, operation, redefines_id, evidence) VALUES (400020, 400002, 'STR_DATA', 'Data item', 'LITERAL', 0, NULL, NULL, 5, NULL, 'A number, or a string, with or without quotes (without quotes it ends at a comma or a colon).', 'ADD', NULL, 'INFERRED');

INSERT INTO memory_area (layer_id, area, prologue, epilogue, notes, evidence, operation, redefines_id) VALUES (400002, 'PROGRAM', '$00 (the byte before TXTTAB)', '$00, $00 (a link of zero)', 'The program starts where the interpreter ends, according to the answer to {{WANT SIN-COS-TAN-ATN}} at cold start: 177FH (`Y`), 1722H (`A`: ATN removed), 16A0H (`N`: COS, SIN, TAN and ATN removed). The cold-start code is always overwritten [6].', 'INFERRED', 'REPLACE', (SELECT id FROM memory_area WHERE area = 'PROGRAM' AND layer_id >= 400000 AND layer_id < 400002 ORDER BY id DESC LIMIT 1));
INSERT INTO memory_area (layer_id, area, prologue, epilogue, notes, evidence, operation, redefines_id) VALUES (400002, 'VARIABLES', '', '', 'Simple variables (numbers, string descriptors, user functions) from VARTAB to ARYTAB, arrays from ARYTAB to STREND, then free memory and the 8080 stack down from STKTOP. Above them the string space, from STRBOT to MEMSIZ: strings are allocated downward from MEMSIZ, FRETOP marks the lowest one; when it is full the garbage collector compacts it (0E03H), then OS. OM when STREND would come within 22 bytes of the stack pointer (02B7H).', 'INFERRED', 'REPLACE', (SELECT id FROM memory_area WHERE area = 'VARIABLES' AND layer_id >= 400000 AND layer_id < 400002 ORDER BY id DESC LIMIT 1));
INSERT INTO memory_pointer (layer_id, area, name, kind, evidence, operation, redefines_id) SELECT 400002, area, name, kind, 'INFERRED', 'REMOVE', id FROM memory_pointer WHERE area = 'PROGRAM' AND name = 'LINPTR' AND layer_id >= 400000 AND layer_id < 400002 ORDER BY id DESC LIMIT 1;
INSERT INTO memory_pointer (layer_id, area, name, kind, evidence, operation, redefines_id) SELECT 400002, area, name, kind, 'INFERRED', 'REMOVE', id FROM memory_pointer WHERE area = 'PROGRAM' AND name = 'TXTPTR_SAVE' AND layer_id >= 400000 AND layer_id < 400002 ORDER BY id DESC LIMIT 1;
INSERT INTO memory_pointer (layer_id, area, name, kind, evidence, operation, redefines_id) SELECT 400002, area, name, kind, 'INFERRED', 'REMOVE', id FROM memory_pointer WHERE area = 'OTHER' AND name = 'MEMTOP' AND layer_id >= 400000 AND layer_id < 400002 ORDER BY id DESC LIMIT 1;
INSERT INTO memory_pointer (layer_id, area, name, kind, address, size, byte_order, fixed_value, points_to, variable_kind_id, notes, evidence, operation, redefines_id) VALUES (400002, 'PROGRAM', 'TXTTAB', 'START', 574, 2, 'LITTLE', NULL, 'First byte of the first program line.', NULL, 'Set at cold start. Working name, as for all the pointers below.', 'INFERRED', 'REPLACE', (SELECT id FROM memory_pointer WHERE area = 'PROGRAM' AND name = 'TXTTAB' AND layer_id >= 400000 AND layer_id < 400002 ORDER BY id DESC LIMIT 1));
INSERT INTO memory_pointer (layer_id, area, name, kind, address, size, byte_order, fixed_value, points_to, variable_kind_id, notes, evidence, operation, redefines_id) VALUES (400002, 'PROGRAM', 'VARTAB', 'END', 576, 2, 'LITTLE', NULL, 'First byte after the end link of the program.', NULL, NULL, 'INFERRED', 'REPLACE', (SELECT id FROM memory_pointer WHERE area = 'PROGRAM' AND name = 'VARTAB' AND layer_id >= 400000 AND layer_id < 400002 ORDER BY id DESC LIMIT 1));
INSERT INTO memory_pointer (layer_id, area, name, kind, address, size, byte_order, fixed_value, points_to, variable_kind_id, notes, evidence, operation, redefines_id) VALUES (400002, 'PROGRAM', 'CURLIN', 'CURRENT', 566, 2, 'LITTLE', NULL, 'Line number of the current line; FFFFH in direct mode (no ` IN n` in error messages).', NULL, NULL, 'INFERRED', 'REPLACE', (SELECT id FROM memory_pointer WHERE area = 'PROGRAM' AND name = 'CURLIN' AND layer_id >= 400000 AND layer_id < 400002 ORDER BY id DESC LIMIT 1));
INSERT INTO memory_pointer (layer_id, area, name, kind, address, size, byte_order, fixed_value, points_to, variable_kind_id, notes, evidence, operation, redefines_id) VALUES (400002, 'PROGRAM', 'SAVTXT', 'OTHER', 562, 2, 'LITTLE', NULL, 'Text pointer of the current statement; LET leaves the address of the variable here, and FOR reads it.', NULL, NULL, 'INFERRED', 'ADD', NULL);
INSERT INTO memory_pointer (layer_id, area, name, kind, address, size, byte_order, fixed_value, points_to, variable_kind_id, notes, evidence, operation, redefines_id) VALUES (400002, 'PROGRAM', 'DATPTR', 'OTHER', 582, 2, 'LITTLE', NULL, 'Position of the next DATA item; RESTORE sets it to TXTTAB-1.', NULL, NULL, 'INFERRED', 'REPLACE', (SELECT id FROM memory_pointer WHERE area = 'PROGRAM' AND name = 'DATPTR' AND layer_id >= 400000 AND layer_id < 400002 ORDER BY id DESC LIMIT 1));
INSERT INTO memory_pointer (layer_id, area, name, kind, address, size, byte_order, fixed_value, points_to, variable_kind_id, notes, evidence, operation, redefines_id) VALUES (400002, 'PROGRAM', 'DATLIN', 'OTHER', 558, 2, 'LITTLE', NULL, 'Line of the DATA statement being read (SN is reported there).', NULL, NULL, 'INFERRED', 'ADD', NULL);
INSERT INTO memory_pointer (layer_id, area, name, kind, address, size, byte_order, fixed_value, points_to, variable_kind_id, notes, evidence, operation, redefines_id) VALUES (400002, 'PROGRAM', 'OLDLIN', 'OTHER', 568, 2, 'LITTLE', NULL, 'Line where END, STOP or BREAK happened, for CONT.', NULL, NULL, 'INFERRED', 'ADD', NULL);
INSERT INTO memory_pointer (layer_id, area, name, kind, address, size, byte_order, fixed_value, points_to, variable_kind_id, notes, evidence, operation, redefines_id) VALUES (400002, 'PROGRAM', 'OLDTXT', 'OTHER', 570, 2, 'LITTLE', NULL, 'Text pointer for CONT; 0 = cannot continue (CN).', NULL, NULL, 'INFERRED', 'ADD', NULL);
INSERT INTO memory_pointer (layer_id, area, name, kind, address, size, byte_order, fixed_value, points_to, variable_kind_id, notes, evidence, operation, redefines_id) VALUES (400002, 'VARIABLES', 'VARTAB', 'START', 576, 2, 'LITTLE', NULL, 'First simple variable.', 400001, NULL, 'INFERRED', 'REPLACE', (SELECT id FROM memory_pointer WHERE area = 'VARIABLES' AND name = 'VARTAB' AND layer_id >= 400000 AND layer_id < 400002 ORDER BY id DESC LIMIT 1));
INSERT INTO memory_pointer (layer_id, area, name, kind, address, size, byte_order, fixed_value, points_to, variable_kind_id, notes, evidence, operation, redefines_id) VALUES (400002, 'VARIABLES', 'ARYTAB', 'START', 578, 2, 'LITTLE', NULL, 'First array.', 400004, NULL, 'INFERRED', 'REPLACE', (SELECT id FROM memory_pointer WHERE area = 'VARIABLES' AND name = 'ARYTAB' AND layer_id >= 400000 AND layer_id < 400002 ORDER BY id DESC LIMIT 1));
INSERT INTO memory_pointer (layer_id, area, name, kind, address, size, byte_order, fixed_value, points_to, variable_kind_id, notes, evidence, operation, redefines_id) VALUES (400002, 'VARIABLES', 'STREND', 'END', 580, 2, 'LITTLE', NULL, 'First byte after the arrays.', NULL, NULL, 'INFERRED', 'REPLACE', (SELECT id FROM memory_pointer WHERE area = 'VARIABLES' AND name = 'STREND' AND layer_id >= 400000 AND layer_id < 400002 ORDER BY id DESC LIMIT 1));
INSERT INTO memory_pointer (layer_id, area, name, kind, address, size, byte_order, fixed_value, points_to, variable_kind_id, notes, evidence, operation, redefines_id) VALUES (400002, 'VARIABLES', 'STRBOT', 'START', 552, 2, 'LITTLE', NULL, 'Bottom of the string space (MEMSIZ - {{STRING SPACE}} answer).', 400005, NULL, 'INFERRED', 'ADD', NULL);
INSERT INTO memory_pointer (layer_id, area, name, kind, address, size, byte_order, fixed_value, points_to, variable_kind_id, notes, evidence, operation, redefines_id) VALUES (400002, 'VARIABLES', 'FRETOP', 'CURRENT', 554, 2, 'LITTLE', NULL, 'Lowest string in use: new strings are allocated below it.', 400005, NULL, 'INFERRED', 'ADD', NULL);
INSERT INTO memory_pointer (layer_id, area, name, kind, address, size, byte_order, fixed_value, points_to, variable_kind_id, notes, evidence, operation, redefines_id) VALUES (400002, 'VARIABLES', 'TEMPPT', 'OTHER', 534, 2, 'LITTLE', NULL, 'Next free temporary string descriptor (three at 0218H-0223H; a fourth gives ST).', 400005, NULL, 'INFERRED', 'ADD', NULL);
INSERT INTO memory_pointer (layer_id, area, name, kind, address, size, byte_order, fixed_value, points_to, variable_kind_id, notes, evidence, operation, redefines_id) VALUES (400002, 'OTHER', 'MEMSIZ', 'LIMIT', 532, 2, 'LITTLE', NULL, 'Top of memory, also the top of the string space.', NULL, 'From the answer to {{MEMORY SIZE}}, or found by the memory test (empty answer).', 'INFERRED', 'ADD', NULL);
INSERT INTO memory_pointer (layer_id, area, name, kind, address, size, byte_order, fixed_value, points_to, variable_kind_id, notes, evidence, operation, redefines_id) VALUES (400002, 'OTHER', 'STKTOP', 'START', 572, 2, 'LITTLE', NULL, 'Initial stack pointer, reloaded by CLEAR, RUN and after every error.', NULL, NULL, 'INFERRED', 'ADD', NULL);
INSERT INTO program_layout_field (layer_id, position, name, offset, size, byte_order, description, evidence, operation, redefines_id) VALUES (400002, 2, 'Line number', 2, 2, 'LITTLE', '0 to 65529.', 'INFERRED', 'REPLACE', (SELECT id FROM program_layout_field WHERE position = 2 AND layer_id >= 400000 AND layer_id < 400002 ORDER BY id DESC LIMIT 1));
INSERT INTO table_status (table_kind_id, layer_id, status, notes) SELECT id, 400002, 'COMPLETE', 'Same as 1.0: no editor; read in the input routine [6].' FROM table_kind WHERE code = 'EDITING';
INSERT INTO table_status (table_kind_id, layer_id, status, notes) SELECT id, 400002, 'NOT_APPLICABLE', 'No statement addresses a device by name or number: there are no file or tape statements, and OUT, INP and WAIT take an I/O port number, not a device code [6].' FROM table_kind WHERE code = 'DEVICE_CODES';
INSERT INTO table_status (table_kind_id, layer_id, status, notes) SELECT id, 400002, 'COMPLETE', 'The line editor of 2.0 ignores the codes 00H-1FH and 7DH-7FH, except 03H, 07H, 0DH and 0FH [6].' FROM table_kind WHERE code = 'CHARACTER_CODES';
INSERT INTO table_status (table_kind_id, layer_id, status, notes) SELECT id, 400002, 'COMPLETE', 'The ASR-33 keyboard of 1.0; the rows of the control codes are replaced for their role in 2.0.' FROM table_kind WHERE code = 'KEYBOARD_CODES';
INSERT INTO table_status (table_kind_id, layer_id, status, notes) SELECT id, 400002, 'PARTIAL', 'FOR, GOSUB and the user function (DEF FN), read from the disassembly [6]; not tested.' FROM table_kind WHERE code = 'CONTROL_STRUCTURES';
INSERT INTO table_status (table_kind_id, layer_id, status, notes) SELECT id, 400002, 'COMPLETE', '18 codes in the table at 01A2H; printed as `?` + code + ` ERROR`, plus ` IN n` when a program runs, then {{OK}}. BREAK, REDO FROM START and EXTRA IGNORED are printed by their own routines. No statement traps errors (INFERRED from the list of statements). Every code is raised somewhere in the code; descriptions from the conditions.' FROM table_kind WHERE code = 'ERRORS';
INSERT INTO table_status (table_kind_id, layer_id, status, notes) SELECT id, 400002, 'COMPLETE', 'Table at 0079H: ^ 7FH, change of sign 7DH, * / 7BH, + - 79H, relational 64H, NOT 5AH, AND 50H, OR 46H; equal precedences from left to right.' FROM table_kind WHERE code = 'OPERATOR_PRECEDENCE';
INSERT INTO table_status (table_kind_id, layer_id, status, notes) SELECT id, 400002, 'COMPLETE', 'Read from the disassembly [6] @ $0B24; @ $0C4C-$0D25; @ $0D73 (PTRGET, arrays, strings).' FROM table_kind WHERE code = 'VARIABLE_LAYOUT';
INSERT INTO table_status (table_kind_id, layer_id, status, notes) SELECT id, 400002, 'COMPLETE', 'As in 1.0, with line numbers up to 65529.' FROM table_kind WHERE code = 'PROGRAM_LAYOUT';

INSERT INTO error (id, layer_id, code, number, message, operation, redefines_id, trappable, evidence) SELECT 400114, 400002, code, number, message, 'REMOVE', id, NULL, 'INFERRED' FROM error WHERE id = 400106;
INSERT INTO error (id, layer_id, code, number, message, operation, redefines_id, trappable, evidence) SELECT 400115, 400002, code, number, message, 'REMOVE', id, NULL, 'INFERRED' FROM error WHERE id = 400109;
INSERT INTO error (id, layer_id, code, number, message, operation, redefines_id, trappable, evidence) SELECT 400116, 400002, code, number, message, 'REMOVE', id, NULL, 'INFERRED' FROM error WHERE id = 400113;
INSERT INTO error (id, layer_id, code, number, message, description, operation, redefines_id, trappable, severity, behaviour, evidence) VALUES (400117, 400002, 'NF', 0, 'NF', 'NEXT without a matching FOR frame on the stack.', 'REPLACE', 400112, NULL, 'ERROR', NULL, 'INFERRED');
INSERT INTO error (id, layer_id, code, number, message, description, operation, redefines_id, trappable, severity, behaviour, evidence) VALUES (400118, 400002, 'SN', 2, 'SN', 'Syntax error; also a DATA item that cannot be read (reported in the DATA line).', 'REPLACE', 400101, NULL, 'ERROR', NULL, 'INFERRED');
INSERT INTO error (id, layer_id, code, number, message, description, operation, redefines_id, trappable, severity, behaviour, evidence) VALUES (400119, 400002, 'RG', 4, 'RG', 'RETURN without a GOSUB frame.', 'REPLACE', 400102, NULL, 'ERROR', NULL, 'INFERRED');
INSERT INTO error (id, layer_id, code, number, message, description, operation, redefines_id, trappable, severity, behaviour, evidence) VALUES (400120, 400002, 'OD', 6, 'OD', 'READ after the last DATA item.', 'REPLACE', 400103, NULL, 'ERROR', NULL, 'INFERRED');
INSERT INTO error (id, layer_id, code, number, message, description, operation, redefines_id, trappable, severity, behaviour, evidence) VALUES (400121, 400002, 'FC', 8, 'FC', 'Function call or argument out of range: USR not patched, SIN/COS/TAN/ATN removed at cold start, an integer argument outside its range (negative or 32768 and more for addresses, more than 255 for bytes), LOG of a number <= 0, ASC of an empty string, a length of 0 in LEFT$/RIGHT$/MID$.', 'REPLACE', 400104, NULL, 'ERROR', NULL, 'INFERRED');
INSERT INTO error (id, layer_id, code, number, message, description, operation, redefines_id, trappable, severity, behaviour, evidence) VALUES (400122, 400002, 'OV', 10, 'OV', 'Floating-point overflow.', 'REPLACE', 400105, NULL, 'ERROR', NULL, 'INFERRED');
INSERT INTO error (id, layer_id, code, number, message, description, operation, redefines_id, trappable, severity, behaviour, evidence) VALUES (400123, 400002, 'OM', 12, 'OM', 'Out of memory: no room for a line, a variable or an array, or the stack would come within 22 bytes of the arrays.', 'ADD', NULL, NULL, 'ERROR', NULL, 'INFERRED');
INSERT INTO error (id, layer_id, code, number, message, description, operation, redefines_id, trappable, severity, behaviour, evidence) VALUES (400124, 400002, 'US', 14, 'US', 'GOTO, GOSUB, ON or IF to a line that does not exist.', 'REPLACE', 400107, NULL, 'ERROR', NULL, 'INFERRED');
INSERT INTO error (id, layer_id, code, number, message, description, operation, redefines_id, trappable, severity, behaviour, evidence) VALUES (400125, 400002, 'BS', 16, 'BS', 'Array subscript out of range.', 'REPLACE', 400108, NULL, 'ERROR', NULL, 'INFERRED');
INSERT INTO error (id, layer_id, code, number, message, description, operation, redefines_id, trappable, severity, behaviour, evidence) VALUES (400126, 400002, 'DD', 18, 'DD', 'DIM of an array that already exists (also one created without DIM).', 'REPLACE', 400110, NULL, 'ERROR', NULL, 'INFERRED');
INSERT INTO error (id, layer_id, code, number, message, description, operation, redefines_id, trappable, severity, behaviour, evidence) VALUES (400127, 400002, '/0', 20, '/0', 'Division by zero.', 'REPLACE', 400111, NULL, 'ERROR', NULL, 'INFERRED');
INSERT INTO error (id, layer_id, code, number, message, description, operation, redefines_id, trappable, severity, behaviour, evidence) VALUES (400128, 400002, 'ID', 22, 'ID', 'INPUT or DEF in direct mode.', 'ADD', NULL, NULL, 'ERROR', NULL, 'INFERRED');
INSERT INTO error (id, layer_id, code, number, message, description, operation, redefines_id, trappable, severity, behaviour, evidence) VALUES (400129, 400002, 'TM', 24, 'TM', 'A number where a string is needed, or the other way round.', 'ADD', NULL, NULL, 'ERROR', NULL, 'INFERRED');
INSERT INTO error (id, layer_id, code, number, message, description, operation, redefines_id, trappable, severity, behaviour, evidence) VALUES (400130, 400002, 'OS', 26, 'OS', 'Out of string space, after garbage collection.', 'ADD', NULL, NULL, 'ERROR', NULL, 'INFERRED');
INSERT INTO error (id, layer_id, code, number, message, description, operation, redefines_id, trappable, severity, behaviour, evidence) VALUES (400131, 400002, 'LS', 28, 'LS', 'String longer than 255 characters.', 'ADD', NULL, NULL, 'ERROR', NULL, 'INFERRED');
INSERT INTO error (id, layer_id, code, number, message, description, operation, redefines_id, trappable, severity, behaviour, evidence) VALUES (400132, 400002, 'ST', 30, 'ST', 'String formula too complex: more than three temporary strings.', 'ADD', NULL, NULL, 'ERROR', NULL, 'INFERRED');
INSERT INTO error (id, layer_id, code, number, message, description, operation, redefines_id, trappable, severity, behaviour, evidence) VALUES (400133, 400002, 'CN', 32, 'CN', 'CONT when the program cannot be continued (after an error, an edit or NEW).', 'ADD', NULL, NULL, 'ERROR', NULL, 'INFERRED');
INSERT INTO error (id, layer_id, code, number, message, description, operation, redefines_id, trappable, severity, behaviour, evidence) VALUES (400134, 400002, 'UF', 34, 'UF', 'FN of a function that has not been defined.', 'ADD', NULL, NULL, 'ERROR', NULL, 'INFERRED');
INSERT INTO error (id, layer_id, code, number, message, description, operation, redefines_id, trappable, severity, behaviour, evidence) VALUES (400135, 400002, 'BREAK', NULL, 'BREAK', 'CTRL-C or STOP: the program stops and {{BREAK IN n}} is printed.', 'ADD', NULL, NULL, 'ERROR', NULL, 'INFERRED');
INSERT INTO error (id, layer_id, code, number, message, description, operation, redefines_id, trappable, severity, behaviour, evidence) VALUES (400136, 400002, 'REDO FROM START', NULL, 'REDO FROM START', 'INPUT with a value that is not valid for its variable: {{?REDO FROM START}} is printed and the whole INPUT is asked again [6].', 'ADD', NULL, NULL, 'WARNING', 'REPEATS', 'INFERRED');
INSERT INTO error (id, layer_id, code, number, message, description, operation, redefines_id, trappable, severity, behaviour, evidence) VALUES (400137, 400002, 'EXTRA IGNORED', NULL, 'EXTRA IGNORED', 'INPUT with more values than variables: {{?EXTRA IGNORED}} is printed once, the extra values are dropped and the program goes on [6].', 'ADD', NULL, NULL, 'WARNING', 'ONCE', 'INFERRED');
INSERT INTO error_rule (layer_id, selector, selector_value, error_code, cause, verified, evidence) VALUES (400002, 'PARAMETER_KIND', 'NUM_EXPR', 'OM', 'A variable or array met for the first time is created and there is no room.', 0, 'INFERRED');
INSERT INTO error_rule (layer_id, selector, selector_value, error_code, cause, verified, evidence) VALUES (400002, 'PARAMETER_KIND', 'NUM_EXPR', 'TM', 'A string where a number is needed.', 0, 'INFERRED');
INSERT INTO error_rule (layer_id, selector, selector_value, error_code, cause, verified, evidence) VALUES (400002, 'PARAMETER_KIND', 'NUM_EXPR', 'ST', 'More than three temporary strings in the expression.', 0, 'INFERRED');
INSERT INTO error_rule (layer_id, selector, selector_value, error_code, cause, verified, evidence) VALUES (400002, 'PARAMETER_KIND', 'INT_EXPR', 'FC', 'The value is outside the range of the routine (negative, 32768 or more, or more than 255 for a byte).', 0, 'INFERRED');
INSERT INTO error_rule (layer_id, selector, selector_value, error_code, cause, verified, evidence) VALUES (400002, 'PARAMETER_KIND', 'INT_EXPR', 'TM', 'A string where a number is needed.', 0, 'INFERRED');
INSERT INTO error_rule (layer_id, selector, selector_value, error_code, cause, verified, evidence) VALUES (400002, 'PARAMETER_KIND', 'STR_EXPR', 'TM', 'A number where a string is needed.', 0, 'INFERRED');
INSERT INTO error_rule (layer_id, selector, selector_value, error_code, cause, verified, evidence) VALUES (400002, 'PARAMETER_KIND', 'STR_EXPR', 'OS', 'No room in the string space for the result.', 0, 'INFERRED');
INSERT INTO error_rule (layer_id, selector, selector_value, error_code, cause, verified, evidence) VALUES (400002, 'PARAMETER_KIND', 'STR_EXPR', 'LS', 'A result longer than 255 characters.', 0, 'INFERRED');
INSERT INTO error_rule (layer_id, selector, selector_value, error_code, cause, verified, evidence) VALUES (400002, 'PARAMETER_KIND', 'STR_EXPR', 'ST', 'More than three temporary strings in the expression.', 0, 'INFERRED');
INSERT INTO error_rule (layer_id, selector, selector_value, error_code, cause, verified, evidence) VALUES (400002, 'PARAMETER_KIND', 'ARRAY_ELEMENT', 'OM', 'The array is created the first time and there is no room.', 0, 'INFERRED');
INSERT INTO error_rule (layer_id, selector, selector_value, error_code, cause, verified, evidence) VALUES (400002, 'PARAMETER_KIND', 'STR_ELEMENT', 'BS', 'Subscript out of range.', 0, 'INFERRED');
INSERT INTO error_rule (layer_id, selector, selector_value, error_code, cause, verified, evidence) VALUES (400002, 'PARAMETER_KIND', 'STR_ELEMENT', 'OM', 'The array is created the first time and there is no room.', 0, 'INFERRED');
INSERT INTO error_rule (layer_id, selector, selector_value, error_code, cause, verified, evidence) VALUES (400002, 'PARAMETER_KIND', 'NUM_VAR', 'OM', 'A new variable is created and there is no room for it.', 0, 'INFERRED');
INSERT INTO error_rule (layer_id, selector, selector_value, error_code, cause, verified, evidence) VALUES (400002, 'PARAMETER_KIND', 'STR_VAR', 'OM', 'A new variable is created and there is no room for it.', 0, 'INFERRED');
INSERT INTO control_structure (id, layer_id, kind_id, storage, location, frame_size, depth_limit, max_depth, overflow_error, underflow_error, description, evidence, operation, redefines_id) SELECT 400003, 400002, id, 'MACHINE_STACK', 'The 8080 stack, shared with the interpreter, below STKTOP.', 18, 'MEMORY', NULL, 'OM', 'NF', 'The 18-byte frame of 1.0, marked by the new FOR token 81H. FOR first looks for an open loop on the same variable and removes it with everything above it (FNDFOR, 027BH), checks the stack room (GETSTK, 18 bytes, OM), pushes the frame and goes on: there is no test before the first pass. NEXT walks the FOR frames until it finds its variable (any frame if there is no variable), removing the inner ones; NF if none; `NEXT I,J` closes two loops. RETURN also removes the open FOR frames.', 'INFERRED', 'REPLACE', 400001 FROM control_structure_kind WHERE code = 'FOR';
INSERT INTO control_structure_field (control_structure_id, position, name, offset, size, byte_order, description, evidence) VALUES (400003, 1, 'Unused', 0, 1, NULL, 'Low byte of the word that holds the marker.', 'INFERRED');
INSERT INTO control_structure_field (control_structure_id, position, name, offset, size, byte_order, description, evidence) VALUES (400003, 2, 'Marker', 1, 1, NULL, '81H, the FOR token.', 'INFERRED');
INSERT INTO control_structure_field (control_structure_id, position, name, offset, size, byte_order, description, evidence) VALUES (400003, 3, 'Variable address', 2, 2, 'LITTLE', 'Address of the value of the loop variable.', 'INFERRED');
INSERT INTO control_structure_field (control_structure_id, position, name, offset, size, byte_order, description, evidence) VALUES (400003, 4, 'Flags', 4, 1, NULL, 'Not used (pushed with PUSH PSW).', 'INFERRED');
INSERT INTO control_structure_field (control_structure_id, position, name, offset, size, byte_order, description, evidence) VALUES (400003, 5, 'Step sign', 5, 1, NULL, '01H positive, FFH negative, 00H zero.', 'INFERRED');
INSERT INTO control_structure_field (control_structure_id, position, name, offset, size, byte_order, description, evidence) VALUES (400003, 6, 'Step', 6, 4, NULL, 'Value of STEP (1 if omitted). 4-byte number pushed as two words: in memory mantissa middle, mantissa low, exponent, mantissa high (neither big nor little endian).', 'INFERRED');
INSERT INTO control_structure_field (control_structure_id, position, name, offset, size, byte_order, description, evidence) VALUES (400003, 7, 'Limit', 10, 4, NULL, 'Value after TO. 4-byte number pushed as two words: in memory mantissa middle, mantissa low, exponent, mantissa high (neither big nor little endian).', 'INFERRED');
INSERT INTO control_structure_field (control_structure_id, position, name, offset, size, byte_order, description, evidence) VALUES (400003, 8, 'Line number', 14, 2, 'LITTLE', 'Line of the FOR statement.', 'INFERRED');
INSERT INTO control_structure_field (control_structure_id, position, name, offset, size, byte_order, description, evidence) VALUES (400003, 9, 'Text pointer', 16, 2, 'LITTLE', 'End of the FOR statement (its 00H or `:`).', 'INFERRED');
INSERT INTO control_structure (id, layer_id, kind_id, storage, location, frame_size, depth_limit, max_depth, overflow_error, underflow_error, description, evidence, operation, redefines_id) SELECT 400004, 400002, id, 'MACHINE_STACK', 'The 8080 stack, shared with the interpreter, below STKTOP.', 6, 'MEMORY', NULL, 'OM', 'RG', 'The 6-byte frame of 1.0, marked by the new GOSUB token 8CH; GETSTK checks 6 bytes (OM). RETURN first removes the open FOR frames above it, then needs a GOSUB frame (RG otherwise).', 'INFERRED', 'REPLACE', 400002 FROM control_structure_kind WHERE code = 'GOSUB';
INSERT INTO control_structure_field (control_structure_id, position, name, offset, size, byte_order, description, evidence) VALUES (400004, 1, 'Unused', 0, 1, NULL, 'Low byte of the word that holds the marker.', 'INFERRED');
INSERT INTO control_structure_field (control_structure_id, position, name, offset, size, byte_order, description, evidence) VALUES (400004, 2, 'Marker', 1, 1, NULL, '8CH, the GOSUB token.', 'INFERRED');
INSERT INTO control_structure_field (control_structure_id, position, name, offset, size, byte_order, description, evidence) VALUES (400004, 3, 'Line number', 2, 2, 'LITTLE', 'Line of the GOSUB statement.', 'INFERRED');
INSERT INTO control_structure_field (control_structure_id, position, name, offset, size, byte_order, description, evidence) VALUES (400004, 4, 'Text pointer', 4, 2, 'LITTLE', 'Position after the GOSUB token.', 'INFERRED');
INSERT INTO control_structure (id, layer_id, kind_id, storage, location, frame_size, depth_limit, max_depth, overflow_error, underflow_error, description, evidence, operation, redefines_id) SELECT 400005, 400002, id, 'VARIABLES_AREA', 'The 6-byte slot of the function in the area of the simple variables.', 6, 'MEMORY', NULL, 'OM', 'UF', 'DEF stores the address of the expression and of the parameter variable in the slot of the function (not allowed in direct mode: ID). A call evaluates the argument, saves the current value of the parameter variable on the stack, stores the argument in it, evaluates the expression and restores the old value (0BECH). One parameter, numeric only. Calling a function that has not been defined gives UF. The underflow error column holds UF.', 'INFERRED', 'ADD', NULL FROM control_structure_kind WHERE code = 'USER_FUNCTION';
INSERT INTO control_structure_field (control_structure_id, position, name, offset, size, byte_order, description, evidence) VALUES (400005, 1, 'Expression', 2, 2, 'LITTLE', 'Address of the expression after `=`.', 'INFERRED');
INSERT INTO control_structure_field (control_structure_id, position, name, offset, size, byte_order, description, evidence) VALUES (400005, 2, 'Parameter', 4, 2, 'LITTLE', 'Address of the value of the parameter variable.', 'INFERRED');
INSERT INTO feature (layer_id, feature_kind_id, value, evidence, verified, notes, operation, redefines_id) SELECT 400002, k.id, '0-65529', 'INFERRED', 0, '8K 2.0. A larger number gives SN. The parser accepts the minimum 0 as in 1.0; whether line 0 behaves like the others is da verificare. [6]', 'REPLACE', (SELECT f.id FROM feature f WHERE f.feature_kind_id = k.id AND f.layer_id >= 400000 AND f.layer_id < 400002 ORDER BY f.id DESC LIMIT 1) FROM feature_kind k WHERE k.code = 'LINE_NUMBERS';
INSERT INTO feature (layer_id, feature_kind_id, value, evidence, verified, notes, operation, redefines_id) SELECT 400002, k.id, '-1', 'INFERRED', 0, NULL, 'REPLACE', (SELECT f.id FROM feature f WHERE f.feature_kind_id = k.id AND f.layer_id >= 400000 AND f.layer_id < 400002 ORDER BY f.id DESC LIMIT 1) FROM feature_kind k WHERE k.code = 'TRUE_VALUE';
INSERT INTO feature (layer_id, feature_kind_id, value, evidence, verified, notes, operation, redefines_id) SELECT 400002, k.id, '0', 'INFERRED', 0, NULL, 'REPLACE', (SELECT f.id FROM feature f WHERE f.feature_kind_id = k.id AND f.layer_id >= 400000 AND f.layer_id < 400002 ORDER BY f.id DESC LIMIT 1) FROM feature_kind k WHERE k.code = 'FALSE_VALUE';
INSERT INTO feature (layer_id, feature_kind_id, value, evidence, verified, notes, operation, redefines_id) SELECT 400002, k.id, 'NONZERO', 'INFERRED', 0, 'AND, OR and NOT work bit by bit on 16-bit integers. [6]', 'ADD', NULL FROM feature_kind k WHERE k.code = 'TRUTH_TEST';
INSERT INTO feature (layer_id, feature_kind_id, value, evidence, verified, notes, operation, redefines_id) SELECT 400002, k.id, 'DYNAMIC', 'INFERRED', 0, 'The length is from 0 to 255. The string space is set at cold start ({{STRING SPACE}}, 200 bytes by default) and is compacted when it is full. [6]', 'REPLACE', (SELECT f.id FROM feature f WHERE f.feature_kind_id = k.id AND f.layer_id >= 400000 AND f.layer_id < 400002 ORDER BY f.id DESC LIMIT 1) FROM feature_kind k WHERE k.code = 'STRING_STORAGE';
INSERT INTO feature (layer_id, feature_kind_id, value, evidence, verified, notes, operation, redefines_id) SELECT 400002, k.id, 'None', 'INFERRED', 0, NULL, 'REPLACE', (SELECT f.id FROM feature f WHERE f.feature_kind_id = k.id AND f.layer_id >= 400000 AND f.layer_id < 400002 ORDER BY f.id DESC LIMIT 1) FROM feature_kind k WHERE k.code = 'STRING_TERMINATOR';
INSERT INTO feature (layer_id, feature_kind_id, value, evidence, verified, notes, operation, redefines_id) SELECT 400002, k.id, '255', 'INFERRED', 0, 'The number of dimensions is kept in one byte; no other limit seen in the code. [6]', 'REPLACE', (SELECT f.id FROM feature f WHERE f.feature_kind_id = k.id AND f.layer_id >= 400000 AND f.layer_id < 400002 ORDER BY f.id DESC LIMIT 1) FROM feature_kind k WHERE k.code = 'MAX_ARRAY_DIMENSIONS';
INSERT INTO feature (layer_id, feature_kind_id, value, evidence, verified, notes, operation, redefines_id) SELECT 400002, k.id, 'NO', 'INFERRED', 0, NULL, 'REPLACE', (SELECT f.id FROM feature f WHERE f.feature_kind_id = k.id AND f.layer_id >= 400000 AND f.layer_id < 400002 ORDER BY f.id DESC LIMIT 1) FROM feature_kind k WHERE k.code = 'STRINGS_AS_ARRAYS';
INSERT INTO feature (layer_id, feature_kind_id, value, evidence, verified, notes, operation, redefines_id) SELECT 400002, k.id, 'NO', 'INFERRED', 0, 'Arrays and simple variables with the same name are separate. Whether a user function and a variable share a slot is da verificare. [6]', 'REPLACE', (SELECT f.id FROM feature f WHERE f.feature_kind_id = k.id AND f.layer_id >= 400000 AND f.layer_id < 400002 ORDER BY f.id DESC LIMIT 1) FROM feature_kind k WHERE k.code = 'SHARED_NAME_SPACE';
INSERT INTO feature (layer_id, feature_kind_id, value, evidence, verified, notes, operation, redefines_id) SELECT 400002, k.id, 'LOCAL', 'INFERRED', 0, NULL, 'ADD', NULL FROM feature_kind k WHERE k.code = 'FORMAL_PARAMETER_SCOPE';
INSERT INTO feature (layer_id, feature_kind_id, value, evidence, verified, notes, operation, redefines_id) SELECT 400002, k.id, '71 characters', 'INFERRED', 0, 'The line number is counted. From the 72nd character on the bell rings and the character is not stored. [6]', 'REPLACE', (SELECT f.id FROM feature f WHERE f.feature_kind_id = k.id AND f.layer_id >= 400000 AND f.layer_id < 400002 ORDER BY f.id DESC LIMIT 1) FROM feature_kind k WHERE k.code = 'LINE_MAX_CHARS';
INSERT INTO feature (layer_id, feature_kind_id, value, evidence, verified, notes, operation, redefines_id) SELECT 400002, k.id, 'YES', 'INFERRED', 0, 'NEXT with a variable removes the inner loops until it finds the frame of that variable; NF if there is none. [6]', 'REPLACE', (SELECT f.id FROM feature f WHERE f.feature_kind_id = k.id AND f.layer_id >= 400000 AND f.layer_id < 400002 ORDER BY f.id DESC LIMIT 1) FROM feature_kind k WHERE k.code = 'FOR_NESTING_CHECK';
INSERT INTO feature (layer_id, feature_kind_id, value, evidence, verified, notes, operation, redefines_id) SELECT 400002, k.id, 'RESTARTS', 'INFERRED', 0, 'FOR removes an open loop on the same variable, with everything above it, before pushing the new frame. [6]', 'REPLACE', (SELECT f.id FROM feature f WHERE f.feature_kind_id = k.id AND f.layer_id >= 400000 AND f.layer_id < 400002 ORDER BY f.id DESC LIMIT 1) FROM feature_kind k WHERE k.code = 'FOR_REENTRY';
INSERT INTO feature (layer_id, feature_kind_id, value, evidence, verified, notes, operation, redefines_id) SELECT 400002, k.id, '14 columns', 'INFERRED', 0, 'A comma past column 56 starts a new line; the terminal line is 72 columns. [6]', 'REPLACE', (SELECT f.id FROM feature f WHERE f.feature_kind_id = k.id AND f.layer_id >= 400000 AND f.layer_id < 400002 ORDER BY f.id DESC LIMIT 1) FROM feature_kind k WHERE k.code = 'TAB_ZONE_WIDTH';

INSERT INTO keyword (id, layer_id, text, operation, redefines_id, evidence) VALUES (400044, 400002, 'SCRATCH', 'REMOVE', 400021, 'INFERRED');
INSERT INTO keyword (id, layer_id, text, notes, operation, redefines_id, evidence) VALUES (400045, 400002, 'END', 'ROM table at 008EH, last character of each word with bit 7 set, end byte 00H. Token = 80H + index (checked on the syntax checks: TO 9CH, = A3H, GOTO 88H, THEN 9FH, FN 9EH, STEP A1H). Statement tokens 80H-9AH index the dispatch table at 016CH, function tokens ACH-C3H the one at 0049H.', 'REPLACE', 400001, 'INFERRED');
INSERT INTO token (keyword_id, machine_id, hex_value, evidence) VALUES (400045, 400001, '80', 'INFERRED');
INSERT INTO keyword (id, layer_id, text, notes, operation, redefines_id, evidence) VALUES (400046, 400002, 'FOR', NULL, 'REPLACE', 400002, 'INFERRED');
INSERT INTO token (keyword_id, machine_id, hex_value, evidence) VALUES (400046, 400001, '81', 'INFERRED');
INSERT INTO keyword (id, layer_id, text, notes, operation, redefines_id, evidence) VALUES (400047, 400002, 'NEXT', NULL, 'REPLACE', 400003, 'INFERRED');
INSERT INTO token (keyword_id, machine_id, hex_value, evidence) VALUES (400047, 400001, '82', 'INFERRED');
INSERT INTO keyword (id, layer_id, text, notes, operation, redefines_id, evidence) VALUES (400048, 400002, 'DATA', NULL, 'REPLACE', 400004, 'INFERRED');
INSERT INTO token (keyword_id, machine_id, hex_value, evidence) VALUES (400048, 400001, '83', 'INFERRED');
INSERT INTO keyword (id, layer_id, text, notes, operation, redefines_id, evidence) VALUES (400049, 400002, 'INPUT', NULL, 'REPLACE', 400005, 'INFERRED');
INSERT INTO token (keyword_id, machine_id, hex_value, evidence) VALUES (400049, 400001, '84', 'INFERRED');
INSERT INTO keyword (id, layer_id, text, notes, operation, redefines_id, evidence) VALUES (400050, 400002, 'DIM', NULL, 'REPLACE', 400006, 'INFERRED');
INSERT INTO token (keyword_id, machine_id, hex_value, evidence) VALUES (400050, 400001, '85', 'INFERRED');
INSERT INTO keyword (id, layer_id, text, notes, operation, redefines_id, evidence) VALUES (400051, 400002, 'READ', NULL, 'REPLACE', 400007, 'INFERRED');
INSERT INTO token (keyword_id, machine_id, hex_value, evidence) VALUES (400051, 400001, '86', 'INFERRED');
INSERT INTO keyword (id, layer_id, text, notes, operation, redefines_id, evidence) VALUES (400052, 400002, 'LET', NULL, 'REPLACE', 400008, 'INFERRED');
INSERT INTO token (keyword_id, machine_id, hex_value, evidence) VALUES (400052, 400001, '87', 'INFERRED');
INSERT INTO keyword (id, layer_id, text, notes, operation, redefines_id, evidence) VALUES (400053, 400002, 'GOTO', NULL, 'REPLACE', 400009, 'INFERRED');
INSERT INTO token (keyword_id, machine_id, hex_value, evidence) VALUES (400053, 400001, '88', 'INFERRED');
INSERT INTO keyword (id, layer_id, text, notes, operation, redefines_id, evidence) VALUES (400054, 400002, 'RUN', NULL, 'REPLACE', 400010, 'INFERRED');
INSERT INTO token (keyword_id, machine_id, hex_value, evidence) VALUES (400054, 400001, '89', 'INFERRED');
INSERT INTO keyword (id, layer_id, text, notes, operation, redefines_id, evidence) VALUES (400055, 400002, 'IF', NULL, 'REPLACE', 400011, 'INFERRED');
INSERT INTO token (keyword_id, machine_id, hex_value, evidence) VALUES (400055, 400001, '8A', 'INFERRED');
INSERT INTO keyword (id, layer_id, text, notes, operation, redefines_id, evidence) VALUES (400056, 400002, 'RESTORE', NULL, 'REPLACE', 400012, 'INFERRED');
INSERT INTO token (keyword_id, machine_id, hex_value, evidence) VALUES (400056, 400001, '8B', 'INFERRED');
INSERT INTO keyword (id, layer_id, text, notes, operation, redefines_id, evidence) VALUES (400057, 400002, 'GOSUB', NULL, 'REPLACE', 400013, 'INFERRED');
INSERT INTO token (keyword_id, machine_id, hex_value, evidence) VALUES (400057, 400001, '8C', 'INFERRED');
INSERT INTO keyword (id, layer_id, text, notes, operation, redefines_id, evidence) VALUES (400058, 400002, 'RETURN', NULL, 'REPLACE', 400014, 'INFERRED');
INSERT INTO token (keyword_id, machine_id, hex_value, evidence) VALUES (400058, 400001, '8D', 'INFERRED');
INSERT INTO keyword (id, layer_id, text, notes, operation, redefines_id, evidence) VALUES (400059, 400002, 'ON', NULL, 'REPLACE', 400015, 'INFERRED');
INSERT INTO token (keyword_id, machine_id, hex_value, evidence) VALUES (400059, 400001, '8E', 'INFERRED');
INSERT INTO keyword (id, layer_id, text, notes, operation, redefines_id, evidence) VALUES (400060, 400002, 'REM', NULL, 'REPLACE', 400016, 'INFERRED');
INSERT INTO token (keyword_id, machine_id, hex_value, evidence) VALUES (400060, 400001, '8F', 'INFERRED');
INSERT INTO keyword (id, layer_id, text, notes, operation, redefines_id, evidence) VALUES (400061, 400002, 'STOP', NULL, 'REPLACE', 400017, 'INFERRED');
INSERT INTO token (keyword_id, machine_id, hex_value, evidence) VALUES (400061, 400001, '90', 'INFERRED');
INSERT INTO keyword (id, layer_id, text, notes, operation, redefines_id, evidence) VALUES (400062, 400002, 'OUT', NULL, 'ADD', NULL, 'INFERRED');
INSERT INTO token (keyword_id, machine_id, hex_value, evidence) VALUES (400062, 400001, '91', 'INFERRED');
INSERT INTO keyword (id, layer_id, text, notes, operation, redefines_id, evidence) VALUES (400063, 400002, 'NULL', NULL, 'ADD', NULL, 'INFERRED');
INSERT INTO token (keyword_id, machine_id, hex_value, evidence) VALUES (400063, 400001, '92', 'INFERRED');
INSERT INTO keyword (id, layer_id, text, notes, operation, redefines_id, evidence) VALUES (400064, 400002, 'WAIT', NULL, 'ADD', NULL, 'INFERRED');
INSERT INTO token (keyword_id, machine_id, hex_value, evidence) VALUES (400064, 400001, '93', 'INFERRED');
INSERT INTO keyword (id, layer_id, text, notes, operation, redefines_id, evidence) VALUES (400065, 400002, 'POKE', NULL, 'ADD', NULL, 'INFERRED');
INSERT INTO token (keyword_id, machine_id, hex_value, evidence) VALUES (400065, 400001, '94', 'INFERRED');
INSERT INTO keyword (id, layer_id, text, notes, operation, redefines_id, evidence) VALUES (400066, 400002, 'PRINT', NULL, 'REPLACE', 400018, 'INFERRED');
INSERT INTO token (keyword_id, machine_id, hex_value, evidence) VALUES (400066, 400001, '95', 'INFERRED');
INSERT INTO abbreviation (keyword_id, machine_id, text, kind, notes, evidence) VALUES (400066, 400001, '?', 'SYMBOL', 'Stored as the token of PRINT; LIST prints PRINT. Not in a REM or in DATA [6].', 'INFERRED');
INSERT INTO keyword (id, layer_id, text, notes, operation, redefines_id, evidence) VALUES (400067, 400002, 'DEF', NULL, 'ADD', NULL, 'INFERRED');
INSERT INTO token (keyword_id, machine_id, hex_value, evidence) VALUES (400067, 400001, '96', 'INFERRED');
INSERT INTO keyword (id, layer_id, text, notes, operation, redefines_id, evidence) VALUES (400068, 400002, 'CONT', NULL, 'ADD', NULL, 'INFERRED');
INSERT INTO token (keyword_id, machine_id, hex_value, evidence) VALUES (400068, 400001, '97', 'INFERRED');
INSERT INTO keyword (id, layer_id, text, notes, operation, redefines_id, evidence) VALUES (400069, 400002, 'LIST', NULL, 'REPLACE', 400019, 'INFERRED');
INSERT INTO token (keyword_id, machine_id, hex_value, evidence) VALUES (400069, 400001, '98', 'INFERRED');
INSERT INTO keyword (id, layer_id, text, notes, operation, redefines_id, evidence) VALUES (400070, 400002, 'CLEAR', NULL, 'REPLACE', 400020, 'INFERRED');
INSERT INTO token (keyword_id, machine_id, hex_value, evidence) VALUES (400070, 400001, '99', 'INFERRED');
INSERT INTO keyword (id, layer_id, text, notes, operation, redefines_id, evidence) VALUES (400071, 400002, 'NEW', NULL, 'ADD', NULL, 'INFERRED');
INSERT INTO token (keyword_id, machine_id, hex_value, evidence) VALUES (400071, 400001, '9A', 'INFERRED');
INSERT INTO keyword (id, layer_id, text, notes, operation, redefines_id, evidence) VALUES (400072, 400002, 'TAB(', 'The parenthesis is part of the reserved word.', 'REPLACE', 400022, 'INFERRED');
INSERT INTO token (keyword_id, machine_id, hex_value, evidence) VALUES (400072, 400001, '9B', 'INFERRED');
INSERT INTO keyword (id, layer_id, text, notes, operation, redefines_id, evidence) VALUES (400073, 400002, 'TO', NULL, 'REPLACE', 400023, 'INFERRED');
INSERT INTO token (keyword_id, machine_id, hex_value, evidence) VALUES (400073, 400001, '9C', 'INFERRED');
INSERT INTO keyword (id, layer_id, text, notes, operation, redefines_id, evidence) VALUES (400074, 400002, 'SPC(', 'The parenthesis is part of the reserved word.', 'ADD', NULL, 'INFERRED');
INSERT INTO token (keyword_id, machine_id, hex_value, evidence) VALUES (400074, 400001, '9D', 'INFERRED');
INSERT INTO keyword (id, layer_id, text, notes, operation, redefines_id, evidence) VALUES (400075, 400002, 'FN', NULL, 'ADD', NULL, 'INFERRED');
INSERT INTO token (keyword_id, machine_id, hex_value, evidence) VALUES (400075, 400001, '9E', 'INFERRED');
INSERT INTO keyword (id, layer_id, text, notes, operation, redefines_id, evidence) VALUES (400076, 400002, 'THEN', NULL, 'REPLACE', 400024, 'INFERRED');
INSERT INTO token (keyword_id, machine_id, hex_value, evidence) VALUES (400076, 400001, '9F', 'INFERRED');
INSERT INTO keyword (id, layer_id, text, notes, operation, redefines_id, evidence) VALUES (400077, 400002, 'NOT', NULL, 'ADD', NULL, 'INFERRED');
INSERT INTO token (keyword_id, machine_id, hex_value, evidence) VALUES (400077, 400001, 'A0', 'INFERRED');
INSERT INTO keyword (id, layer_id, text, notes, operation, redefines_id, evidence) VALUES (400078, 400002, 'STEP', NULL, 'REPLACE', 400025, 'INFERRED');
INSERT INTO token (keyword_id, machine_id, hex_value, evidence) VALUES (400078, 400001, 'A1', 'INFERRED');
INSERT INTO keyword (id, layer_id, text, notes, operation, redefines_id, evidence) VALUES (400079, 400002, '+', 'Also joins strings.', 'REPLACE', 400029, 'INFERRED');
INSERT INTO token (keyword_id, machine_id, hex_value, evidence) VALUES (400079, 400001, 'A2', 'INFERRED');
INSERT INTO keyword (id, layer_id, text, notes, operation, redefines_id, evidence) VALUES (400080, 400002, '-', NULL, 'REPLACE', 400030, 'INFERRED');
INSERT INTO token (keyword_id, machine_id, hex_value, evidence) VALUES (400080, 400001, 'A3', 'INFERRED');
INSERT INTO keyword (id, layer_id, text, notes, operation, redefines_id, evidence) VALUES (400081, 400002, '*', NULL, 'REPLACE', 400031, 'INFERRED');
INSERT INTO token (keyword_id, machine_id, hex_value, evidence) VALUES (400081, 400001, 'A4', 'INFERRED');
INSERT INTO keyword (id, layer_id, text, notes, operation, redefines_id, evidence) VALUES (400082, 400002, '/', NULL, 'REPLACE', 400032, 'INFERRED');
INSERT INTO token (keyword_id, machine_id, hex_value, evidence) VALUES (400082, 400001, 'A5', 'INFERRED');
INSERT INTO keyword (id, layer_id, text, notes, operation, redefines_id, evidence) VALUES (400083, 400002, '^', NULL, 'REPLACE', 400033, 'INFERRED');
INSERT INTO token (keyword_id, machine_id, hex_value, evidence) VALUES (400083, 400001, 'A6', 'INFERRED');
INSERT INTO keyword (id, layer_id, text, notes, operation, redefines_id, evidence) VALUES (400084, 400002, 'AND', NULL, 'ADD', NULL, 'INFERRED');
INSERT INTO token (keyword_id, machine_id, hex_value, evidence) VALUES (400084, 400001, 'A7', 'INFERRED');
INSERT INTO keyword (id, layer_id, text, notes, operation, redefines_id, evidence) VALUES (400085, 400002, 'OR', NULL, 'ADD', NULL, 'INFERRED');
INSERT INTO token (keyword_id, machine_id, hex_value, evidence) VALUES (400085, 400001, 'A8', 'INFERRED');
INSERT INTO keyword (id, layer_id, text, notes, operation, redefines_id, evidence) VALUES (400086, 400002, '>', 'Relational, in any expression; combined with = and <.', 'REPLACE', 400028, 'INFERRED');
INSERT INTO token (keyword_id, machine_id, hex_value, evidence) VALUES (400086, 400001, 'A9', 'INFERRED');
INSERT INTO keyword (id, layer_id, text, notes, operation, redefines_id, evidence) VALUES (400087, 400002, '=', 'Relational in expressions; also the assignment sign in LET, FOR and DEF.', 'REPLACE', 400027, 'INFERRED');
INSERT INTO token (keyword_id, machine_id, hex_value, evidence) VALUES (400087, 400001, 'AA', 'INFERRED');
INSERT INTO keyword (id, layer_id, text, notes, operation, redefines_id, evidence) VALUES (400088, 400002, '<', 'Relational, in any expression; combined with = and >.', 'REPLACE', 400026, 'INFERRED');
INSERT INTO token (keyword_id, machine_id, hex_value, evidence) VALUES (400088, 400001, 'AB', 'INFERRED');
INSERT INTO keyword (id, layer_id, text, notes, operation, redefines_id, evidence) VALUES (400089, 400002, 'SGN', NULL, 'REPLACE', 400034, 'INFERRED');
INSERT INTO token (keyword_id, machine_id, hex_value, evidence) VALUES (400089, 400001, 'AC', 'INFERRED');
INSERT INTO keyword (id, layer_id, text, notes, operation, redefines_id, evidence) VALUES (400090, 400002, 'INT', NULL, 'REPLACE', 400035, 'INFERRED');
INSERT INTO token (keyword_id, machine_id, hex_value, evidence) VALUES (400090, 400001, 'AD', 'INFERRED');
INSERT INTO keyword (id, layer_id, text, notes, operation, redefines_id, evidence) VALUES (400091, 400002, 'ABS', NULL, 'REPLACE', 400036, 'INFERRED');
INSERT INTO token (keyword_id, machine_id, hex_value, evidence) VALUES (400091, 400001, 'AE', 'INFERRED');
INSERT INTO keyword (id, layer_id, text, notes, operation, redefines_id, evidence) VALUES (400092, 400002, 'USR', NULL, 'REPLACE', 400040, 'INFERRED');
INSERT INTO token (keyword_id, machine_id, hex_value, evidence) VALUES (400092, 400001, 'AF', 'INFERRED');
INSERT INTO keyword (id, layer_id, text, notes, operation, redefines_id, evidence) VALUES (400093, 400002, 'FRE', NULL, 'ADD', NULL, 'INFERRED');
INSERT INTO token (keyword_id, machine_id, hex_value, evidence) VALUES (400093, 400001, 'B0', 'INFERRED');
INSERT INTO keyword (id, layer_id, text, notes, operation, redefines_id, evidence) VALUES (400094, 400002, 'POS', NULL, 'ADD', NULL, 'INFERRED');
INSERT INTO token (keyword_id, machine_id, hex_value, evidence) VALUES (400094, 400001, 'B1', 'INFERRED');
INSERT INTO keyword (id, layer_id, text, notes, operation, redefines_id, evidence) VALUES (400095, 400002, 'LOG', NULL, 'REPLACE', 400037, 'INFERRED');
INSERT INTO token (keyword_id, machine_id, hex_value, evidence) VALUES (400095, 400001, 'B2', 'INFERRED');
INSERT INTO keyword (id, layer_id, text, notes, operation, redefines_id, evidence) VALUES (400096, 400002, 'EXP', NULL, 'REPLACE', 400038, 'INFERRED');
INSERT INTO token (keyword_id, machine_id, hex_value, evidence) VALUES (400096, 400001, 'B3', 'INFERRED');
INSERT INTO keyword (id, layer_id, text, notes, operation, redefines_id, evidence) VALUES (400097, 400002, 'SQR', NULL, 'ADD', NULL, 'INFERRED');
INSERT INTO token (keyword_id, machine_id, hex_value, evidence) VALUES (400097, 400001, 'B4', 'INFERRED');
INSERT INTO keyword (id, layer_id, text, notes, operation, redefines_id, evidence) VALUES (400098, 400002, 'RND', NULL, 'REPLACE', 400039, 'INFERRED');
INSERT INTO token (keyword_id, machine_id, hex_value, evidence) VALUES (400098, 400001, 'B5', 'INFERRED');
INSERT INTO keyword (id, layer_id, text, notes, operation, redefines_id, evidence) VALUES (400099, 400002, 'COS', NULL, 'REPLACE', 400041, 'INFERRED');
INSERT INTO token (keyword_id, machine_id, hex_value, evidence) VALUES (400099, 400001, 'B6', 'INFERRED');
INSERT INTO keyword (id, layer_id, text, notes, operation, redefines_id, evidence) VALUES (400100, 400002, 'SIN', NULL, 'REPLACE', 400042, 'INFERRED');
INSERT INTO token (keyword_id, machine_id, hex_value, evidence) VALUES (400100, 400001, 'B7', 'INFERRED');
INSERT INTO keyword (id, layer_id, text, notes, operation, redefines_id, evidence) VALUES (400101, 400002, 'TAN', NULL, 'ADD', NULL, 'INFERRED');
INSERT INTO token (keyword_id, machine_id, hex_value, evidence) VALUES (400101, 400001, 'B8', 'INFERRED');
INSERT INTO keyword (id, layer_id, text, notes, operation, redefines_id, evidence) VALUES (400102, 400002, 'ATN', NULL, 'REPLACE', 400043, 'INFERRED');
INSERT INTO token (keyword_id, machine_id, hex_value, evidence) VALUES (400102, 400001, 'B9', 'INFERRED');
INSERT INTO keyword (id, layer_id, text, notes, operation, redefines_id, evidence) VALUES (400103, 400002, 'INP', NULL, 'ADD', NULL, 'INFERRED');
INSERT INTO token (keyword_id, machine_id, hex_value, evidence) VALUES (400103, 400001, 'BA', 'INFERRED');
INSERT INTO keyword (id, layer_id, text, notes, operation, redefines_id, evidence) VALUES (400104, 400002, 'PEEK', NULL, 'ADD', NULL, 'INFERRED');
INSERT INTO token (keyword_id, machine_id, hex_value, evidence) VALUES (400104, 400001, 'BB', 'INFERRED');
INSERT INTO keyword (id, layer_id, text, notes, operation, redefines_id, evidence) VALUES (400105, 400002, 'LEN', NULL, 'ADD', NULL, 'INFERRED');
INSERT INTO token (keyword_id, machine_id, hex_value, evidence) VALUES (400105, 400001, 'BC', 'INFERRED');
INSERT INTO keyword (id, layer_id, text, notes, operation, redefines_id, evidence) VALUES (400106, 400002, 'STR$', NULL, 'ADD', NULL, 'INFERRED');
INSERT INTO token (keyword_id, machine_id, hex_value, evidence) VALUES (400106, 400001, 'BD', 'INFERRED');
INSERT INTO keyword (id, layer_id, text, notes, operation, redefines_id, evidence) VALUES (400107, 400002, 'VAL', NULL, 'ADD', NULL, 'INFERRED');
INSERT INTO token (keyword_id, machine_id, hex_value, evidence) VALUES (400107, 400001, 'BE', 'INFERRED');
INSERT INTO keyword (id, layer_id, text, notes, operation, redefines_id, evidence) VALUES (400108, 400002, 'ASC', NULL, 'ADD', NULL, 'INFERRED');
INSERT INTO token (keyword_id, machine_id, hex_value, evidence) VALUES (400108, 400001, 'BF', 'INFERRED');
INSERT INTO keyword (id, layer_id, text, notes, operation, redefines_id, evidence) VALUES (400109, 400002, 'CHR$', NULL, 'ADD', NULL, 'INFERRED');
INSERT INTO token (keyword_id, machine_id, hex_value, evidence) VALUES (400109, 400001, 'C0', 'INFERRED');
INSERT INTO keyword (id, layer_id, text, notes, operation, redefines_id, evidence) VALUES (400110, 400002, 'LEFT$', NULL, 'ADD', NULL, 'INFERRED');
INSERT INTO token (keyword_id, machine_id, hex_value, evidence) VALUES (400110, 400001, 'C1', 'INFERRED');
INSERT INTO keyword (id, layer_id, text, notes, operation, redefines_id, evidence) VALUES (400111, 400002, 'RIGHT$', NULL, 'ADD', NULL, 'INFERRED');
INSERT INTO token (keyword_id, machine_id, hex_value, evidence) VALUES (400111, 400001, 'C2', 'INFERRED');
INSERT INTO keyword (id, layer_id, text, notes, operation, redefines_id, evidence) VALUES (400112, 400002, 'MID$', NULL, 'ADD', NULL, 'INFERRED');
INSERT INTO token (keyword_id, machine_id, hex_value, evidence) VALUES (400112, 400001, 'C3', 'INFERRED');

INSERT INTO entry (id, layer_id, name, category_id, description, usage_mode, operation, redefines_id, difference_notes, evidence) VALUES (400041, 400002, 'SCRATCH', 1, 'Erases the program and the variables.', 'BOTH', 'REMOVE', 400003, 'Replaced by NEW.', 'INFERRED');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (430091, 'entry', 400041, 400006, NULL, NULL);
-- NEW
INSERT INTO entry (id, layer_id, name, category_id, description, notes, usage_mode, operation, redefines_id, difference_notes, evidence) VALUES (400042, 400002, 'NEW', 1, 'Erases program and variables.', 'Erases the program and then clears the variables. Anything after the keyword gives SN.', 'BOTH', 'ADD', NULL, NULL, 'INFERRED');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (430092, 'entry', 400042, 400006, NULL, NULL);
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence) VALUES (400044, 400042, 1, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, 'INFERRED');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (430093, 'syntax_form', 400044, 400006, NULL, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (4000202, 400044, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (4000203, 400044, 4000202, 1, 'KEYWORD', 0, NULL, 400071);
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 400044, id, 'FULL', NULL, 'INFERRED' FROM action WHERE code = 'PROG_NEW';
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, evidence, verified) VALUES (400042, 400044, 1, 'Erase the program', 'Erase the program.', '10 PRINT 1
NEW
LIST', 'OK
OK', 'INFERRED', 0);
INSERT INTO entry_error (entry_id, form_id, parameter_id, error_code, operation, cause, verified, position, evidence) VALUES (400042, NULL, NULL, 'SN', 'ADD', 'Anything after the keyword.', 0, 1, 'INFERRED');

-- LIST
INSERT INTO entry (id, layer_id, name, category_id, description, notes, usage_mode, operation, redefines_id, difference_notes, evidence) VALUES (400043, 400002, 'LIST', 1, 'Lists the program to the end, from the start or from a given line.', 'Tokens are printed as their reserved words. In a program it ends by returning to {{OK}}, so it stops the run.', 'BOTH', 'REPLACE', 400002, '[[CTRL]] + [[C]] stops the listing; at the end the prompt is {{OK}}.', 'INFERRED');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (430094, 'entry', 400043, 400006, NULL, NULL);
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence) VALUES (400045, 400043, 1, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, 'INFERRED');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (430095, 'syntax_form', 400045, 400006, NULL, NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (400056, 400045, 'first', 'NONE', NULL, 'NEXT_LINE', 'First line of the range.', 'INFERRED');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (4000204, 400045, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (4000205, 400045, 4000204, 1, 'KEYWORD', 0, NULL, 400069);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (4000206, 400045, 4000204, 2, 'OPTIONAL', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (4000207, 400045, 4000206, 1, 'PARAMETER', 0, NULL, 400056, 400011);
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 400045, id, 'FULL', 'No end line', 'INFERRED' FROM action WHERE code = 'PROG_LIST';
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, evidence, verified) VALUES (400043, 400045, 1, 'List from a line', 'List from a line.', '10 PRINT 1
20 PRINT 2
LIST 20', '20 PRINT 2
OK', 'INFERRED', 0);

-- CLEAR
INSERT INTO entry (id, layer_id, name, category_id, description, notes, usage_mode, operation, redefines_id, difference_notes, evidence) VALUES (400044, 400002, 'CLEAR', 1, 'Clears variables, arrays and strings, restores the DATA pointer and empties the stack.', 'Also cancels CONT.', 'BOTH', 'REPLACE', 400004, 'The program goes on after CLEAR (1.0 returned to {{READY}}); strings are cleared too.', 'INFERRED');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (430096, 'entry', 400044, 400006, NULL, NULL);
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence) VALUES (400046, 400044, 1, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, 'INFERRED');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (430097, 'syntax_form', 400046, 400006, NULL, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (4000208, 400046, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (4000209, 400046, 4000208, 1, 'KEYWORD', 0, NULL, 400070);
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 400046, id, 'FULL', NULL, 'INFERRED' FROM action WHERE code = 'VAR_CLEAR';
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, evidence, verified) VALUES (400044, 400046, 1, 'CLEAR inside a program', 'The program goes on after CLEAR.', '10 A=5
20 CLEAR
30 PRINT A', ' 0 ', 'INFERRED', 0);
INSERT INTO entry_error (entry_id, form_id, parameter_id, error_code, operation, cause, verified, position, evidence) VALUES (400044, NULL, NULL, 'SN', 'ADD', 'Anything after the keyword.', 0, 1, 'INFERRED');

-- END
INSERT INTO entry (id, layer_id, name, category_id, description, notes, usage_mode, operation, redefines_id, difference_notes, no_errors, evidence) VALUES (400045, 400002, 'END', 1, 'Ends the program and returns to {{OK}}.', 'No message.', 'BOTH', 'REPLACE', 400015, 'Saves the line and the position for CONT; the prompt is {{OK}}.', 1, 'INFERRED');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (430098, 'entry', 400045, 400006, NULL, NULL);
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence) VALUES (400047, 400045, 1, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, 'INFERRED');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (430099, 'syntax_form', 400047, 400006, NULL, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (4000210, 400047, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (4000211, 400047, 4000210, 1, 'KEYWORD', 0, NULL, 400045);
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 400047, id, 'FULL', NULL, 'INFERRED' FROM action WHERE code = 'FLOW_END';
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, evidence, verified) VALUES (400045, 400047, 1, 'End and continue', 'End and continue.', '10 PRINT 1
20 END
30 PRINT 2
RUN
CONT', ' 1 
OK
 2 
OK', 'INFERRED', 0);

-- STOP
INSERT INTO entry (id, layer_id, name, category_id, description, notes, usage_mode, operation, redefines_id, difference_notes, no_errors, evidence) VALUES (400046, 400002, 'STOP', 1, 'Stops the program with the message {{BREAK IN n}}; CONT resumes it.', '[[CTRL]] + [[C]] typed while a program runs does the same before the next statement.', 'BOTH', 'REPLACE', 400016, 'Prints {{BREAK IN n}} and can be continued with CONT (1.0: no message, no CONT).', 1, 'INFERRED');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (430100, 'entry', 400046, 400006, NULL, NULL);
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence) VALUES (400048, 400046, 1, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, 'INFERRED');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (430101, 'syntax_form', 400048, 400006, NULL, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (4000212, 400048, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (4000213, 400048, 4000212, 1, 'KEYWORD', 0, NULL, 400061);
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 400048, id, 'FULL', NULL, 'INFERRED' FROM action WHERE code = 'FLOW_STOP';
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, evidence, verified) VALUES (400046, 400048, 1, 'Stop with a message', 'Stop with a message.', '10 PRINT 1
20 STOP
30 PRINT 2', ' 1 
BREAK IN 20
OK', 'INFERRED', 0);

-- CONT
INSERT INTO entry (id, layer_id, name, category_id, description, notes, usage_mode, operation, redefines_id, difference_notes, evidence) VALUES (400047, 400002, 'CONT', 1, 'Resumes a program stopped by STOP, END, [[CTRL]] + [[C]] or an empty INPUT.', 'CN when there is nothing to continue: after an error, after editing the program, after NEW or CLEAR.', 'BOTH', 'ADD', NULL, NULL, 'INFERRED');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (430102, 'entry', 400047, 400006, NULL, NULL);
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence) VALUES (400049, 400047, 1, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, 'INFERRED');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (430103, 'syntax_form', 400049, 400006, NULL, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (4000214, 400049, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (4000215, 400049, 4000214, 1, 'KEYWORD', 0, NULL, 400068);
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 400049, id, 'FULL', NULL, 'INFERRED' FROM action WHERE code = 'FLOW_CONTINUE';
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, evidence, verified) VALUES (400047, 400049, 1, 'Continue after STOP', 'Continue after STOP.', '10 STOP
20 PRINT "GO ON"
RUN
CONT', 'BREAK IN 10
OK
GO ON
OK', 'INFERRED', 0);
INSERT INTO entry_error (entry_id, form_id, parameter_id, error_code, operation, cause, verified, position, evidence) VALUES (400047, NULL, NULL, 'CN', 'ADD', 'Nothing to continue: after an error, an edit of the program, NEW or CLEAR.', 0, 1, 'INFERRED');

-- LET
INSERT INTO entry (id, layer_id, name, category_id, description, notes, usage_mode, operation, redefines_id, difference_notes, evidence) VALUES (400048, 400002, 'LET', 1, 'Assigns the value of an expression to a variable or an array element.', NULL, 'BOTH', 'REPLACE', 400005, 'Also string variables and multi-dimensional elements.', 'INFERRED');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (430104, 'entry', 400048, 400006, NULL, NULL);
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence) VALUES (400050, 400048, 1, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, 'INFERRED');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (430105, 'syntax_form', 400050, 400006, NULL, NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (400057, 400050, 'variable', 'NONE', NULL, NULL, 'Variable that receives the value.', 'INFERRED');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (400058, 400050, 'expression', 'NONE', NULL, NULL, 'Value assigned.', 'INFERRED');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (4000216, 400050, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (4000217, 400050, 4000216, 1, 'OPTIONAL', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (4000218, 400050, 4000217, 1, 'KEYWORD', 0, NULL, 400052);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (4000219, 400050, 4000216, 2, 'CHOICE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (4000220, 400050, 4000219, 1, 'PARAMETER', 0, NULL, 400057, 400005);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (4000221, 400050, 4000219, 2, 'PARAMETER', 0, NULL, 400057, 400007);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (4000222, 400050, 4000219, 3, 'PARAMETER', 0, NULL, 400057, 400014);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (4000223, 400050, 4000219, 4, 'PARAMETER', 0, NULL, 400057, 400015);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (4000224, 400050, 4000216, 3, 'KEYWORD', 0, NULL, 400087);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (4000225, 400050, 4000216, 4, 'PARAMETER', 0, NULL, 400058, 400017);
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 400050, id, 'FULL', 'LET can be omitted', 'INFERRED' FROM action WHERE code = 'VAR_LET';
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, evidence, verified) VALUES (400048, 400050, 1, 'String assignment', 'String assignment.', '10 A$="HELLO"
20 LET B=LEN(A$)
30 PRINT A$;B', 'HELLO 5 ', 'INFERRED', 0);
INSERT INTO entry_error (entry_id, form_id, parameter_id, error_code, operation, cause, verified, position, evidence) VALUES (400048, NULL, NULL, 'TM', 'ADD', 'The expression is not of the type of the variable.', 0, 1, 'INFERRED');
INSERT INTO entry_error (entry_id, form_id, parameter_id, error_code, operation, cause, verified, position, evidence) VALUES (400048, NULL, NULL, 'OM', 'ADD', 'No room for a new variable.', 0, 2, 'INFERRED');

-- PRINT
INSERT INTO entry (id, layer_id, name, category_id, description, notes, usage_mode, operation, redefines_id, difference_notes, evidence) VALUES (400049, 400002, 'PRINT', 1, 'Prints numbers, strings and spaces on the terminal.', 'After every new line NULL decides how many NUL characters are sent. [[CTRL]] + [[O]] typed at the terminal suppresses the output until the next [[CTRL]] + [[O]].', 'BOTH', 'REPLACE', 400006, 'Strings and string expressions, SPC(; a positive number gets a space instead of a sign; a number that does not fit on the line starts a new one; the line is 72 columns.', 'INFERRED');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (430106, 'entry', 400049, 400006, NULL, NULL);
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence) VALUES (400051, 400049, 1, NULL, '`,` moves to the next zone of 14 columns (past column 56 to a new line), `;` joins the items. A `,` or `;` at the end suppresses the new line.', NULL, NULL, NULL, NULL, NULL, NULL, NULL, 'INFERRED');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (430107, 'syntax_form', 400051, 400006, NULL, NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (400059, 400051, 'item', 'NONE', NULL, NULL, 'Value or text to print; repeatable.', 'INFERRED');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (400060, 400051, 'column', 'TRUNCATE', NULL, NULL, 'Column to move to.', 'INFERRED');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (400061, 400051, 'count', 'TRUNCATE', NULL, NULL, 'Number of spaces to print.', 'INFERRED');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (4000226, 400051, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (4000227, 400051, 4000226, 1, 'KEYWORD', 0, NULL, 400066);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, separator, min_occ, max_occ) VALUES (4000228, 400051, 4000226, 2, 'REPEAT', 1, NULL, NULL, 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (4000229, 400051, 4000228, 1, 'CHOICE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (4000230, 400051, 4000229, 1, 'PARAMETER', 0, NULL, 400059, 400017);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (4000231, 400051, 4000229, 2, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (4000232, 400051, 4000231, 1, 'KEYWORD', 0, NULL, 400072);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (4000233, 400051, 4000231, 2, 'PARAMETER', 1, NULL, 400060, 400012);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (4000234, 400051, 4000231, 3, 'LITERAL', 1, NULL, ')');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (4000235, 400051, 4000229, 3, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (4000236, 400051, 4000235, 1, 'KEYWORD', 0, NULL, 400074);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (4000237, 400051, 4000235, 2, 'PARAMETER', 1, NULL, 400061, 400012);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (4000238, 400051, 4000235, 3, 'LITERAL', 1, NULL, ')');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (4000239, 400051, 4000229, 4, 'LITERAL', 0, NULL, ',');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (4000240, 400051, 4000229, 5, 'LITERAL', 0, NULL, ';');
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 400051, id, 'FULL', NULL, 'INFERRED' FROM action WHERE code = 'IO_PRINT';
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 400051, id, 'FULL', 'TAB(, SPC( and zones of 14 columns', 'INFERRED' FROM action WHERE code = 'IO_POSITION';
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 400051, id, 'PARTIAL', 'Fixed: 6 digits', 'INFERRED' FROM action WHERE code = 'IO_FORMAT';
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, evidence, verified) VALUES (400049, 400051, 1, 'Strings, numbers and SPC', 'A positive number gets a space in place of the sign.', '10 PRINT "A";SPC(3);"B"
20 PRINT -5;5', 'A   B
-5  5 ', 'INFERRED', 0);

-- INPUT
INSERT INTO entry (id, layer_id, name, category_id, description, notes, usage_mode, operation, redefines_id, difference_notes, evidence) VALUES (400050, 400002, 'INPUT', 1, 'Reads numbers or strings typed at the terminal.', 'Prints {{?}} and a space (after the prompt, if any) and reads a line of up to 71 characters. A string can be typed with or without quotes. An empty line stops the program like END (CONT resumes it).', 'PROGRAM', 'REPLACE', 400007, 'Prompt text, string variables, {{??}} for the rest of the values, {{?REDO FROM START}} and {{?EXTRA IGNORED}}; refused in direct mode (ID); an empty answer stops the program.', 'INFERRED');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (430108, 'entry', 400050, 400006, NULL, NULL);
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence) VALUES (400052, 400050, 1, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, 'INFERRED');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (430109, 'syntax_form', 400052, 400006, NULL, NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (400062, 400052, 'prompt', 'NONE', NULL, NULL, 'Text shown before the question mark.', 'INFERRED');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (400063, 400052, 'variable', 'NONE', NULL, NULL, 'Variable that receives the typed value; repeatable.', 'INFERRED');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (4000241, 400052, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (4000242, 400052, 4000241, 1, 'KEYWORD', 0, NULL, 400049);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (4000243, 400052, 4000241, 2, 'OPTIONAL', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (4000244, 400052, 4000243, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (4000245, 400052, 4000244, 1, 'PARAMETER', 0, NULL, 400062, 400003);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (4000246, 400052, 4000244, 2, 'LITERAL', 0, NULL, ';');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, separator, min_occ, max_occ) VALUES (4000247, 400052, 4000241, 3, 'REPEAT', 1, NULL, ',', 1, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (4000248, 400052, 4000247, 1, 'CHOICE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (4000249, 400052, 4000248, 1, 'PARAMETER', 0, NULL, 400063, 400005);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (4000250, 400052, 4000248, 2, 'PARAMETER', 0, NULL, 400063, 400007);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (4000251, 400052, 4000248, 3, 'PARAMETER', 0, NULL, 400063, 400014);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (4000252, 400052, 4000248, 4, 'PARAMETER', 0, NULL, 400063, 400015);
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 400052, id, 'FULL', NULL, 'INFERRED' FROM action WHERE code = 'IO_INPUT';
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, evidence, verified) VALUES (400050, 400052, 1, 'Prompt and string', 'The user types BOB.', '10 INPUT "NAME";N$
20 PRINT "HI ";N$
RUN', 'NAME? BOB
HI BOB', 'INFERRED', 0);
INSERT INTO entry_error (entry_id, form_id, parameter_id, error_code, operation, cause, verified, position, evidence) VALUES (400050, NULL, NULL, 'ID', 'ADD', 'INPUT in direct mode.', 0, 1, 'INFERRED');
INSERT INTO entry_error (entry_id, form_id, parameter_id, error_code, operation, cause, verified, position, evidence) VALUES (400050, NULL, NULL, 'OM', 'ADD', 'No room for a new variable.', 0, 2, 'INFERRED');
INSERT INTO entry_error (entry_id, form_id, parameter_id, error_code, operation, cause, verified, position, evidence) VALUES (400050, NULL, NULL, 'REDO FROM START', 'ADD', 'A value that is not a number.', 0, 3, 'INFERRED');
INSERT INTO entry_error (entry_id, form_id, parameter_id, error_code, operation, cause, verified, position, evidence) VALUES (400050, NULL, NULL, 'EXTRA IGNORED', 'ADD', 'More values than variables.', 0, 4, 'INFERRED');

-- IF...THEN
INSERT INTO entry (id, layer_id, name, category_id, description, notes, usage_mode, operation, redefines_id, difference_notes, evidence) VALUES (400051, 400002, 'IF...THEN', 1, 'If the expression is not 0, goes to a line or executes the rest of the line.', 'When the condition is false the rest of the line is skipped like a REM.', 'BOTH', 'REPLACE', 400008, 'The condition is any expression; IF...GOTO is accepted; a false condition skips the whole rest of the line (1.0: only up to the next colon).', 'INFERRED');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (430110, 'entry', 400051, 400006, NULL, NULL);
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence) VALUES (400053, 400051, 1, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, 'INFERRED');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (430111, 'syntax_form', 400053, 400006, NULL, NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (400064, 400053, 'condition', 'NONE', NULL, NULL, 'Expression tested.', 'INFERRED');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (400065, 400053, 'line', 'NONE', NULL, 'ERROR', 'Line to jump to when the condition is true.', 'INFERRED');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (400066, 400053, 'statement', 'NONE', NULL, NULL, 'Statement run when the condition is true.', 'INFERRED');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (4000253, 400053, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (4000254, 400053, 4000253, 1, 'KEYWORD', 0, NULL, 400055);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (4000255, 400053, 4000253, 2, 'PARAMETER', 0, NULL, 400064, 400004);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (4000256, 400053, 4000253, 3, 'OPTIONAL', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (4000257, 400053, 4000256, 1, 'LITERAL', 0, NULL, ',');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (4000258, 400053, 4000253, 4, 'CHOICE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (4000259, 400053, 4000258, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (4000260, 400053, 4000259, 1, 'KEYWORD', 0, NULL, 400076);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (4000261, 400053, 4000259, 2, 'CHOICE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (4000262, 400053, 4000261, 1, 'PARAMETER', 0, NULL, 400065, 400011);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (4000263, 400053, 4000261, 2, 'PARAMETER', 0, NULL, 400066, 400009);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (4000264, 400053, 4000258, 2, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (4000265, 400053, 4000264, 1, 'KEYWORD', 0, NULL, 400053);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (4000266, 400053, 4000264, 2, 'PARAMETER', 0, NULL, 400065, 400011);
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 400053, id, 'FULL', 'No ELSE', 'INFERRED' FROM action WHERE code = 'FLOW_IF';
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, evidence, verified) VALUES (400051, 400053, 1, 'Condition as a value', 'Condition as a value.', '10 A=3
20 IF A THEN PRINT "TRUE"', 'TRUE', 'INFERRED', 0);
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, evidence, verified) VALUES (400051, 400053, 2, 'A false IF skips the whole line', 'Unlike 1.0, `PRINT "B"` is skipped too.', '10 IF 1=2 THEN PRINT "A": PRINT "B"
20 PRINT "C"', 'C', 'INFERRED', 0);
INSERT INTO entry_error (entry_id, form_id, parameter_id, error_code, operation, cause, verified, position, evidence) VALUES (400051, NULL, NULL, 'US', 'ADD', 'THEN or GOTO is followed by a line that does not exist.', 0, 1, 'INFERRED');

-- RETURN
INSERT INTO entry (id, layer_id, name, category_id, description, notes, usage_mode, operation, redefines_id, difference_notes, evidence) VALUES (400052, 400002, 'RETURN', 1, 'Returns from the last GOSUB.', NULL, 'BOTH', 'REPLACE', 400011, 'Removes the open FOR loops of the subroutine before returning (1.0 gave RG).', 'INFERRED');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (430112, 'entry', 400052, 400006, NULL, NULL);
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence) VALUES (400054, 400052, 1, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, 'INFERRED');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (430113, 'syntax_form', 400054, 400006, NULL, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (4000267, 400054, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (4000268, 400054, 4000267, 1, 'KEYWORD', 0, NULL, 400058);
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 400054, id, 'FULL', NULL, 'INFERRED' FROM action WHERE code = 'FLOW_RETURN';
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, evidence, verified) VALUES (400052, 400054, 1, 'RETURN from inside a loop', 'RETURN removes the open FOR loop (1.0 gave RG).', '10 GOSUB 100
20 PRINT "BACK"
30 END
100 FOR I=1 TO 5
110 RETURN', 'BACK', 'INFERRED', 0);
INSERT INTO entry_error (entry_id, form_id, parameter_id, error_code, operation, cause, verified, position, evidence) VALUES (400052, NULL, NULL, 'RG', 'ADD', 'No GOSUB frame on the stack.', 0, 1, 'INFERRED');

-- ON...GOTO
INSERT INTO entry (id, layer_id, name, category_id, description, notes, usage_mode, operation, redefines_id, difference_notes, evidence) VALUES (400053, 400002, 'ON...GOTO', 1, 'Goes to the n-th line of a list.', NULL, 'BOTH', 'REPLACE', 400012, 'The index must be 0-255 (FC otherwise); ON...GOSUB is a statement of its own.', 'INFERRED');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (430114, 'entry', 400053, 400006, NULL, NULL);
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence) VALUES (400055, 400053, 1, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, 'INFERRED');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (430115, 'syntax_form', 400055, 400006, NULL, NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (400067, 400055, 'index', 'TRUNCATE', NULL, NULL, 'Expression that selects the line.', 'INFERRED');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (400068, 400055, 'line_list', 'NONE', NULL, 'ERROR', 'List of target line numbers.', 'INFERRED');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (4000269, 400055, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (4000270, 400055, 4000269, 1, 'KEYWORD', 0, NULL, 400059);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (4000271, 400055, 4000269, 2, 'PARAMETER', 0, NULL, 400067, 400012);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (4000272, 400055, 4000269, 3, 'KEYWORD', 0, NULL, 400053);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, separator, min_occ, max_occ) VALUES (4000273, 400055, 4000269, 4, 'REPEAT', 0, NULL, ',', 1, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (4000274, 400055, 4000273, 1, 'PARAMETER', 0, NULL, 400068, 400011);
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 400055, id, 'FULL', NULL, 'INFERRED' FROM action WHERE code = 'FLOW_ON_GOTO';
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, evidence, verified) VALUES (400053, 400055, 1, 'Choose a line', 'Choose a line.', '10 N=2
20 ON N GOTO 100,200
100 PRINT "ONE"
110 END
200 PRINT "TWO"', 'TWO', 'INFERRED', 0);
INSERT INTO entry_error (entry_id, form_id, parameter_id, error_code, operation, cause, verified, position, evidence) VALUES (400053, NULL, NULL, 'US', 'ADD', 'The selected line does not exist.', 0, 1, 'INFERRED');
INSERT INTO entry_error (entry_id, form_id, parameter_id, error_code, operation, cause, verified, position, evidence) VALUES (400053, NULL, NULL, 'FC', 'ADD', 'The index is negative or more than 255.', 0, 2, 'INFERRED');

-- ON...GOSUB
INSERT INTO entry (id, layer_id, name, category_id, description, notes, usage_mode, operation, redefines_id, difference_notes, evidence) VALUES (400054, 400002, 'ON...GOSUB', 1, 'Calls the subroutine at the n-th line of a list; RETURN comes back after the ON statement.', 'Keeps the same return information as GOSUB.', 'BOTH', 'ADD', NULL, NULL, 'INFERRED');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (430116, 'entry', 400054, 400006, NULL, NULL);
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence) VALUES (400056, 400054, 1, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, 'INFERRED');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (430117, 'syntax_form', 400056, 400006, NULL, NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (400069, 400056, 'index', 'TRUNCATE', NULL, NULL, 'Expression that selects the line.', 'INFERRED');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (400070, 400056, 'line_list', 'NONE', NULL, 'ERROR', 'List of target line numbers.', 'INFERRED');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (4000275, 400056, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (4000276, 400056, 4000275, 1, 'KEYWORD', 0, NULL, 400059);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (4000277, 400056, 4000275, 2, 'PARAMETER', 0, NULL, 400069, 400012);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (4000278, 400056, 4000275, 3, 'KEYWORD', 0, NULL, 400057);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, separator, min_occ, max_occ) VALUES (4000279, 400056, 4000275, 4, 'REPEAT', 0, NULL, ',', 1, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (4000280, 400056, 4000279, 1, 'PARAMETER', 0, NULL, 400070, 400011);
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 400056, id, 'FULL', NULL, 'INFERRED' FROM action WHERE code = 'FLOW_ON_GOSUB';
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, evidence, verified) VALUES (400054, 400056, 1, 'Choose a subroutine', 'Choose a subroutine.', '10 ON 2 GOSUB 100,200
20 END
100 PRINT "ONE":RETURN
200 PRINT "TWO":RETURN', 'TWO', 'INFERRED', 0);
INSERT INTO entry_error (entry_id, form_id, parameter_id, error_code, operation, cause, verified, position, evidence) VALUES (400054, NULL, NULL, 'US', 'ADD', 'The selected line does not exist.', 0, 1, 'INFERRED');
INSERT INTO entry_error (entry_id, form_id, parameter_id, error_code, operation, cause, verified, position, evidence) VALUES (400054, NULL, NULL, 'FC', 'ADD', 'The index is negative or more than 255.', 0, 2, 'INFERRED');

-- FOR...TO...STEP
INSERT INTO entry (id, layer_id, name, category_id, description, notes, usage_mode, operation, redefines_id, difference_notes, evidence) VALUES (400055, 400002, 'FOR...TO...STEP', 1, 'Starts a loop: the variable goes from the start value to the limit by the step.', 'See the control structure FOR for the way the loop is kept in memory.', 'BOTH', 'REPLACE', 400013, 'A FOR on a variable whose loop is still open restarts that loop instead of opening a new one.', 'INFERRED');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (430118, 'entry', 400055, 400006, NULL, NULL);
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence) VALUES (400057, 400055, 1, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, 'INFERRED');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (430119, 'syntax_form', 400057, 400006, NULL, NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (400071, 400057, 'var', 'NONE', NULL, NULL, 'Loop control variable.', 'INFERRED');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (400072, 400057, 'start', 'NONE', NULL, NULL, 'Initial value.', 'INFERRED');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (400073, 400057, 'limit', 'NONE', NULL, NULL, 'Final value.', 'INFERRED');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (400074, 400057, 'incr', 'NONE', NULL, NULL, 'Increment; defaults to 1 if STEP is omitted.', 'INFERRED');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (4000281, 400057, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (4000282, 400057, 4000281, 1, 'KEYWORD', 0, NULL, 400046);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (4000283, 400057, 4000281, 2, 'PARAMETER', 0, NULL, 400071, 400010);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (4000284, 400057, 4000281, 3, 'KEYWORD', 0, NULL, 400087);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (4000285, 400057, 4000281, 4, 'PARAMETER', 0, NULL, 400072, 400004);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (4000286, 400057, 4000281, 5, 'KEYWORD', 0, NULL, 400073);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (4000287, 400057, 4000281, 6, 'PARAMETER', 0, NULL, 400073, 400004);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (4000288, 400057, 4000281, 7, 'OPTIONAL', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (4000289, 400057, 4000288, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (4000290, 400057, 4000289, 1, 'KEYWORD', 0, NULL, 400078);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (4000291, 400057, 4000289, 2, 'PARAMETER', 0, NULL, 400074, 400004);
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 400057, id, 'FULL', NULL, 'INFERRED' FROM action WHERE code = 'FLOW_FOR';
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, evidence, verified) VALUES (400055, 400057, 1, 'FOR on an open loop restarts it', 'The second FOR replaces the loop of I instead of opening a new one.', '10 FOR I=1 TO 2
20 FOR I=5 TO 6
30 PRINT I;
40 NEXT I', ' 5  6 ', 'INFERRED', 0);
INSERT INTO entry_error (entry_id, form_id, parameter_id, error_code, operation, cause, verified, position, evidence) VALUES (400055, NULL, NULL, 'OM', 'ADD', 'No stack room for the 18-byte frame.', 0, 1, 'INFERRED');

-- NEXT
INSERT INTO entry (id, layer_id, name, category_id, description, notes, usage_mode, operation, redefines_id, difference_notes, evidence) VALUES (400056, 400002, 'NEXT', 1, 'Ends a loop: adds the step and repeats while the limit is not passed.', NULL, 'BOTH', 'REPLACE', 400014, 'Closes the inner loops until it finds its variable (1.0: FN error); accepts a list `NEXT I,J`.', 'INFERRED');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (430120, 'entry', 400056, 400006, NULL, NULL);
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence) VALUES (400058, 400056, 1, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, 'INFERRED');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (430121, 'syntax_form', 400058, 400006, NULL, NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (400075, 400058, 'var', 'NONE', NULL, NULL, 'Loop control variable.', 'INFERRED');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (4000292, 400058, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (4000293, 400058, 4000292, 1, 'KEYWORD', 0, NULL, 400047);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (4000294, 400058, 4000292, 2, 'OPTIONAL', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, separator, min_occ, max_occ) VALUES (4000295, 400058, 4000294, 1, 'REPEAT', 0, NULL, ',', 1, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (4000296, 400058, 4000295, 1, 'PARAMETER', 0, NULL, 400075, 400010);
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 400058, id, 'FULL', NULL, 'INFERRED' FROM action WHERE code = 'FLOW_NEXT';
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, evidence, verified) VALUES (400056, 400058, 1, 'Two loops closed at once', 'Two loops closed at once.', '10 FOR I=1 TO 2
20 FOR J=1 TO 2
30 PRINT I;J
40 NEXT J,I', ' 1  1 
 1  2 
 2  1 
 2  2 ', 'INFERRED', 0);
INSERT INTO entry_error (entry_id, form_id, parameter_id, error_code, operation, cause, verified, position, evidence) VALUES (400056, NULL, NULL, 'NF', 'ADD', 'No FOR frame of that variable on the stack.', 0, 1, 'INFERRED');

-- DIM
INSERT INTO entry (id, layer_id, name, category_id, description, notes, usage_mode, operation, redefines_id, difference_notes, evidence) VALUES (400057, 400002, 'DIM', 1, 'Creates arrays with subscripts from 0 to n in each dimension.', NULL, 'BOTH', 'REPLACE', 400017, 'Several dimensions and string arrays.', 'INFERRED');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (430122, 'entry', 400057, 400006, NULL, NULL);
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence) VALUES (400059, 400057, 1, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, 'INFERRED');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (430123, 'syntax_form', 400059, 400006, NULL, NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (400076, 400059, 'array', 'NONE', NULL, NULL, 'Name of the array.', 'INFERRED');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (400077, 400059, 'size', 'TRUNCATE', NULL, NULL, 'Highest subscript of the dimension.', 'INFERRED');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (4000297, 400059, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (4000298, 400059, 4000297, 1, 'KEYWORD', 0, NULL, 400050);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, separator, min_occ, max_occ) VALUES (4000299, 400059, 4000297, 2, 'REPEAT', 0, NULL, ',', 1, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (4000300, 400059, 4000299, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (4000301, 400059, 4000300, 1, 'CHOICE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (4000302, 400059, 4000301, 1, 'PARAMETER', 0, NULL, 400076, 400006);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (4000303, 400059, 4000301, 2, 'PARAMETER', 0, NULL, 400076, 400016);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (4000304, 400059, 4000300, 2, 'LITERAL', 1, NULL, '(');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, separator, min_occ, max_occ) VALUES (4000305, 400059, 4000300, 3, 'REPEAT', 1, NULL, ',', 1, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (4000306, 400059, 4000305, 1, 'PARAMETER', 0, NULL, 400077, 400012);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (4000307, 400059, 4000300, 4, 'LITERAL', 1, NULL, ')');
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 400059, id, 'FULL', NULL, 'INFERRED' FROM action WHERE code = 'VAR_DIM';
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, evidence, verified) VALUES (400057, 400059, 1, 'Two-dimensional array', 'Two-dimensional array.', '10 DIM A(2,3)
20 A(2,3)=7
30 PRINT A(2,3)', ' 7 ', 'INFERRED', 0);
INSERT INTO entry_error (entry_id, form_id, parameter_id, error_code, operation, cause, verified, position, evidence) VALUES (400057, NULL, NULL, 'DD', 'ADD', 'The array already exists.', 0, 1, 'INFERRED');
INSERT INTO entry_error (entry_id, form_id, parameter_id, error_code, operation, cause, verified, position, evidence) VALUES (400057, NULL, NULL, 'OM', 'ADD', 'No room for the array.', 0, 2, 'INFERRED');
INSERT INTO entry_error (entry_id, form_id, parameter_id, error_code, operation, cause, verified, position, evidence) VALUES (400057, NULL, NULL, 'FC', 'ADD', 'A size below 0 or of 32768 and more.', 0, 3, 'INFERRED');

-- READ
INSERT INTO entry (id, layer_id, name, category_id, description, notes, usage_mode, operation, redefines_id, difference_notes, evidence) VALUES (400058, 400002, 'READ', 1, 'Assigns the next DATA items to variables.', NULL, 'BOTH', 'REPLACE', 400018, 'String variables; a DATA item of the wrong kind gives SN reported in the DATA line.', 'INFERRED');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (430124, 'entry', 400058, 400006, NULL, NULL);
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence) VALUES (400060, 400058, 1, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, 'INFERRED');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (430125, 'syntax_form', 400060, 400006, NULL, NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (400078, 400060, 'variable', 'NONE', NULL, NULL, 'Variable that receives the next DATA value.', 'INFERRED');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (4000308, 400060, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (4000309, 400060, 4000308, 1, 'KEYWORD', 0, NULL, 400051);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, separator, min_occ, max_occ) VALUES (4000310, 400060, 4000308, 2, 'REPEAT', 1, NULL, ',', 1, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (4000311, 400060, 4000310, 1, 'CHOICE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (4000312, 400060, 4000311, 1, 'PARAMETER', 0, NULL, 400078, 400005);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (4000313, 400060, 4000311, 2, 'PARAMETER', 0, NULL, 400078, 400007);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (4000314, 400060, 4000311, 3, 'PARAMETER', 0, NULL, 400078, 400014);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (4000315, 400060, 4000311, 4, 'PARAMETER', 0, NULL, 400078, 400015);
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 400060, id, 'FULL', NULL, 'INFERRED' FROM action WHERE code = 'DATA_READ';
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, evidence, verified) VALUES (400058, 400060, 1, 'Numbers and strings', 'Numbers and strings.', '10 READ N$,A
20 PRINT N$;A
30 DATA BOB,42', 'BOB 42 ', 'INFERRED', 0);
INSERT INTO entry_error (entry_id, form_id, parameter_id, error_code, operation, cause, verified, position, evidence) VALUES (400058, NULL, NULL, 'OD', 'ADD', 'No more DATA items.', 0, 1, 'INFERRED');
INSERT INTO entry_error (entry_id, form_id, parameter_id, error_code, operation, cause, verified, position, evidence) VALUES (400058, NULL, NULL, 'SN', 'ADD', 'A DATA item of the wrong kind (reported in the DATA line).', 0, 2, 'INFERRED');

-- DATA
INSERT INTO entry (id, layer_id, name, category_id, description, notes, usage_mode, operation, redefines_id, difference_notes, no_errors, evidence) VALUES (400059, 400002, 'DATA', 1, 'Holds numbers and strings for READ; skipped when executed.', 'Executed, it skips to the next `:` or the end of the line.', 'BOTH', 'REPLACE', 400019, 'Also strings, with or without quotes.', 1, 'INFERRED');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (430126, 'entry', 400059, 400006, NULL, NULL);
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence) VALUES (400061, 400059, 1, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, 'INFERRED');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (430127, 'syntax_form', 400061, 400006, NULL, NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (400079, 400061, 'value', 'NONE', NULL, NULL, 'Constant stored for READ.', 'INFERRED');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (4000316, 400061, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (4000317, 400061, 4000316, 1, 'KEYWORD', 0, NULL, 400048);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, separator, min_occ, max_occ) VALUES (4000318, 400061, 4000316, 2, 'REPEAT', 1, NULL, ',', 1, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (4000319, 400061, 4000318, 1, 'PARAMETER', 0, NULL, 400079, 400020);
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 400061, id, 'FULL', NULL, 'INFERRED' FROM action WHERE code = 'DATA_DEFINE';
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, evidence, verified) VALUES (400059, 400061, 1, 'Quoted string with a comma', 'Quoted string with a comma.', '10 READ A$
20 PRINT A$
30 DATA "A,B"', 'A,B', 'INFERRED', 0);

-- REM
INSERT INTO entry (id, layer_id, name, category_id, description, notes, usage_mode, operation, redefines_id, difference_notes, no_errors, evidence) VALUES (400060, 400002, 'REM', 1, 'Comment up to the end of the line.', NULL, 'BOTH', 'REPLACE', 400021, 'The comment goes to the end of the line (1.0: up to the first colon).', 1, 'INFERRED');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (430128, 'entry', 400060, 400006, NULL, NULL);
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence) VALUES (400062, 400060, 1, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, 'INFERRED');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (430129, 'syntax_form', 400062, 400006, NULL, NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (400080, 400062, 'text', 'NONE', NULL, NULL, 'Comment ignored by the interpreter.', 'INFERRED');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (4000320, 400062, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (4000321, 400062, 4000320, 1, 'KEYWORD', 0, NULL, 400060);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (4000322, 400062, 4000320, 2, 'OPTIONAL', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (4000323, 400062, 4000322, 1, 'PARAMETER', 0, NULL, 400080, 400008);
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 400062, id, 'FULL', NULL, 'INFERRED' FROM action WHERE code = 'PROG_REM';
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, evidence, verified) VALUES (400060, 400062, 1, 'A comment to the end of the line', 'Unlike 1.0, `PRINT 1` is part of the comment.', '10 REM NOTE: PRINT 1
20 PRINT 2', ' 2 ', 'INFERRED', 0);

-- DEF FN
INSERT INTO entry (id, layer_id, name, category_id, description, notes, usage_mode, operation, redefines_id, difference_notes, evidence) VALUES (400061, 400002, 'DEF FN', 1, 'Defines a one-line function of one numeric parameter.', 'ID in direct mode. See the control structure USER_FUNCTION.', 'PROGRAM', 'ADD', NULL, NULL, 'INFERRED');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (430130, 'entry', 400061, 400006, NULL, NULL);
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence) VALUES (400063, 400061, 1, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, 'INFERRED');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (430131, 'syntax_form', 400063, 400006, NULL, NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (400081, 400063, 'name', 'NONE', NULL, NULL, 'Name of the function.', 'INFERRED');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (400082, 400063, 'argument', 'NONE', NULL, NULL, 'Dummy argument.', 'INFERRED');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (400083, 400063, 'expression', 'NONE', NULL, NULL, 'Definition.', 'INFERRED');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (4000324, 400063, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (4000325, 400063, 4000324, 1, 'KEYWORD', 0, NULL, 400067);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (4000326, 400063, 4000324, 2, 'KEYWORD', 0, NULL, 400075);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (4000327, 400063, 4000324, 3, 'PARAMETER', 1, NULL, 400081, 400018);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (4000328, 400063, 4000324, 4, 'LITERAL', 1, NULL, '(');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (4000329, 400063, 4000324, 5, 'PARAMETER', 1, NULL, 400082, 400019);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (4000330, 400063, 4000324, 6, 'LITERAL', 1, NULL, ')');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (4000331, 400063, 4000324, 7, 'KEYWORD', 0, NULL, 400087);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (4000332, 400063, 4000324, 8, 'PARAMETER', 0, NULL, 400083, 400004);
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 400063, id, 'FULL', 'One numeric parameter', 'INFERRED' FROM action WHERE code = 'FN_DEFINE';
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, evidence, verified) VALUES (400061, 400063, 1, 'A function of one parameter', 'A function of one parameter.', '10 DEF FNA(X)=X*X+1
20 PRINT FNA(3)', ' 10 ', 'INFERRED', 0);
INSERT INTO entry_error (entry_id, form_id, parameter_id, error_code, operation, cause, verified, position, evidence) VALUES (400061, NULL, NULL, 'ID', 'ADD', 'DEF in direct mode.', 0, 1, 'INFERRED');

-- POKE
INSERT INTO entry (id, layer_id, name, category_id, description, notes, usage_mode, operation, redefines_id, difference_notes, evidence) VALUES (400062, 400002, 'POKE', 1, 'Writes a byte into memory.', 'The address is converted to an integer, so 32768 and more give FC.', 'BOTH', 'ADD', NULL, NULL, 'INFERRED');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (430132, 'entry', 400062, 400006, NULL, NULL);
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence) VALUES (400064, 400062, 1, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, 'INFERRED');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (430133, 'syntax_form', 400064, 400006, NULL, NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (400084, 400064, 'address', 'TRUNCATE', NULL, NULL, 'Memory address.', 'INFERRED');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (400085, 400064, 'value', 'TRUNCATE', NULL, NULL, 'Byte to store.', 'INFERRED');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (4000333, 400064, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (4000334, 400064, 4000333, 1, 'KEYWORD', 0, NULL, 400065);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (4000335, 400064, 4000333, 2, 'PARAMETER', 0, NULL, 400084, 400012);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (4000336, 400064, 4000333, 3, 'LITERAL', 0, NULL, ',');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (4000337, 400064, 4000333, 4, 'PARAMETER', 0, NULL, 400085, 400012);
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 400064, id, 'PARTIAL', 'Addresses up to 32767 only', 'INFERRED' FROM action WHERE code = 'MEM_POKE';
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, evidence, verified) VALUES (400062, 400064, 1, 'Write and read back a byte', 'Address 20000 must be free RAM above the program.', '10 POKE 20000,65
20 PRINT PEEK(20000)', ' 65 ', 'INFERRED', 0);
INSERT INTO entry_error (entry_id, form_id, parameter_id, error_code, operation, cause, verified, position, evidence) VALUES (400062, NULL, NULL, 'FC', 'ADD', 'The address is 32768 or more.', 0, 1, 'INFERRED');

-- OUT
INSERT INTO entry (id, layer_id, name, category_id, description, notes, usage_mode, operation, redefines_id, difference_notes, evidence) VALUES (400063, 400002, 'OUT', 1, 'Sends a byte to an I/O port.', 'The port number is a run-time value: it is patched into the instruction that sends the byte.', 'BOTH', 'ADD', NULL, NULL, 'INFERRED');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (430134, 'entry', 400063, 400006, NULL, NULL);
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence) VALUES (400065, 400063, 1, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, 'INFERRED');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (430135, 'syntax_form', 400065, 400006, NULL, NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (400086, 400065, 'port', 'TRUNCATE', NULL, NULL, 'Number of the output port.', 'INFERRED');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (400087, 400065, 'value', 'TRUNCATE', NULL, NULL, 'Byte sent to the port.', 'INFERRED');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (4000338, 400065, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (4000339, 400065, 4000338, 1, 'KEYWORD', 0, NULL, 400062);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (4000340, 400065, 4000338, 2, 'PARAMETER', 0, NULL, 400086, 400012);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (4000341, 400065, 4000338, 3, 'LITERAL', 0, NULL, ',');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (4000342, 400065, 4000338, 4, 'PARAMETER', 0, NULL, 400087, 400012);
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 400065, id, 'FULL', NULL, 'INFERRED' FROM action WHERE code = 'IO_PORT_OUT';
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, evidence, verified) VALUES (400063, 400065, 1, 'Send a byte to a port', 'Send a byte to a port.', 'OUT 255,0', 'The byte 0 is sent to port 255; nothing is printed.', 'INFERRED', 0);
INSERT INTO entry_error (entry_id, form_id, parameter_id, error_code, operation, cause, verified, position, evidence) VALUES (400063, NULL, NULL, 'FC', 'ADD', 'The port is outside 0-255.', 0, 1, 'INFERRED');

-- WAIT
INSERT INTO entry (id, layer_id, name, category_id, description, notes, usage_mode, operation, redefines_id, difference_notes, evidence) VALUES (400064, 400002, 'WAIT', 1, 'Waits until an I/O port shows given bits.', 'Repeats `(INP(port) XOR invert) AND mask` until it is not 0.', 'BOTH', 'ADD', NULL, NULL, 'INFERRED');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (430136, 'entry', 400064, 400006, NULL, NULL);
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence) VALUES (400066, 400064, 1, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, 'INFERRED');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (430137, 'syntax_form', 400066, 400006, NULL, NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (400088, 400066, 'port', 'TRUNCATE', NULL, NULL, 'Number of the port read.', 'INFERRED');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (400089, 400066, 'mask', 'TRUNCATE', NULL, NULL, 'Bits tested.', 'INFERRED');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (400090, 400066, 'invert', 'TRUNCATE', NULL, NULL, 'Bits inverted before the test; 0 if omitted.', 'INFERRED');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (4000343, 400066, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (4000344, 400066, 4000343, 1, 'KEYWORD', 0, NULL, 400064);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (4000345, 400066, 4000343, 2, 'PARAMETER', 0, NULL, 400088, 400012);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (4000346, 400066, 4000343, 3, 'LITERAL', 0, NULL, ',');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (4000347, 400066, 4000343, 4, 'PARAMETER', 0, NULL, 400089, 400012);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (4000348, 400066, 4000343, 5, 'OPTIONAL', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (4000349, 400066, 4000348, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (4000350, 400066, 4000349, 1, 'LITERAL', 0, NULL, ',');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (4000351, 400066, 4000349, 2, 'PARAMETER', 0, NULL, 400090, 400012);
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 400066, id, 'FULL', NULL, 'INFERRED' FROM action WHERE code = 'IO_PORT_WAIT';
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, evidence, verified) VALUES (400064, 400066, 1, 'Wait for the console', 'Wait for the console.', 'WAIT 0,1,1', 'Waits until bit 0 of port 0 is 0 (inverted by the third value), e.g. a character typed on the 88-SIO.', 'INFERRED', 0);
INSERT INTO entry_error (entry_id, form_id, parameter_id, error_code, operation, cause, verified, position, evidence) VALUES (400064, NULL, NULL, 'FC', 'ADD', 'The port or the mask is outside 0-255.', 0, 1, 'INFERRED');

-- NULL
INSERT INTO entry (id, layer_id, name, category_id, description, notes, usage_mode, operation, redefines_id, difference_notes, evidence) VALUES (400065, 400002, 'NULL', 1, 'Sets how many NUL characters follow each new line.', 'For slow terminals: the NUL characters give the carriage time to return. More than 70 gives SN.', 'BOTH', 'ADD', NULL, NULL, 'INFERRED');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (430138, 'entry', 400065, 400006, NULL, NULL);
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence) VALUES (400067, 400065, 1, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, 'INFERRED');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (430139, 'syntax_form', 400067, 400006, NULL, NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (400091, 400067, 'count', 'NONE', NULL, NULL, 'Number of NUL characters sent after each new line.', 'INFERRED');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (4000352, 400067, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (4000353, 400067, 4000352, 1, 'KEYWORD', 0, NULL, 400063);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (4000354, 400067, 4000352, 2, 'PARAMETER', 0, NULL, 400091, 400011);
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 400067, id, 'FULL', NULL, 'INFERRED' FROM action WHERE code = 'IO_PADDING';
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, evidence, verified) VALUES (400065, 400067, 1, 'Three NUL characters per new line', 'Three NUL characters per new line.', 'NULL 3', 'OK', 'INFERRED', 0);
INSERT INTO entry_error (entry_id, form_id, parameter_id, error_code, operation, cause, verified, position, evidence) VALUES (400065, NULL, NULL, 'SN', 'ADD', 'More than 70.', 0, 1, 'INFERRED');

-- COS
INSERT INTO entry (id, layer_id, name, category_id, description, notes, usage_mode, operation, redefines_id, difference_notes, evidence) VALUES (400066, 400002, 'COS', 3, 'Cosine of x (radians).', 'FC when removed.', 'BOTH', 'REPLACE', 400029, 'Removed at cold start by the answer `N` to {{WANT SIN-COS-TAN-ATN}}.', 'INFERRED');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (430140, 'entry', 400066, 400006, NULL, NULL);
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence) VALUES (400068, 400066, 1, NULL, NULL, NULL, 400002, -1, 1, NULL, NULL, NULL, 'INFERRED');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (430141, 'syntax_form', 400068, 400006, NULL, NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (400092, 400068, 'angle', 'NONE', NULL, NULL, 'Angle, in radians.', 'INFERRED');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (4000355, 400068, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (4000356, 400068, 4000355, 1, 'KEYWORD', 0, NULL, 400099);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (4000357, 400068, 4000355, 2, 'LITERAL', 1, NULL, '(');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (4000358, 400068, 4000355, 3, 'PARAMETER', 1, NULL, 400092, 400004);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (4000359, 400068, 4000355, 4, 'LITERAL', 1, NULL, ')');
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 400068, id, 'FULL', NULL, 'INFERRED' FROM action WHERE code = 'MATH_COS';
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, evidence, verified) VALUES (400066, 400068, 1, 'Cosine of 0', 'Needs `Y` or `A` at {{WANT SIN-COS-TAN-ATN}}.', 'PRINT COS(0)', ' 1 ', 'INFERRED', 0);
INSERT INTO entry_error (entry_id, form_id, parameter_id, error_code, operation, cause, verified, position, evidence) VALUES (400066, NULL, NULL, 'FC', 'ADD', 'COS was removed at cold start (answer `N`).', 0, 1, 'INFERRED');

-- SIN
INSERT INTO entry (id, layer_id, name, category_id, description, notes, usage_mode, operation, redefines_id, difference_notes, evidence) VALUES (400067, 400002, 'SIN', 3, 'Sine of x (radians).', 'FC when removed.', 'BOTH', 'REPLACE', 400030, 'Removed at cold start by the answer `N` to {{WANT SIN-COS-TAN-ATN}}.', 'INFERRED');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (430142, 'entry', 400067, 400006, NULL, NULL);
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence) VALUES (400069, 400067, 1, NULL, NULL, NULL, 400002, -1, 1, NULL, NULL, NULL, 'INFERRED');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (430143, 'syntax_form', 400069, 400006, NULL, NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (400093, 400069, 'angle', 'NONE', NULL, NULL, 'Angle, in radians.', 'INFERRED');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (4000360, 400069, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (4000361, 400069, 4000360, 1, 'KEYWORD', 0, NULL, 400100);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (4000362, 400069, 4000360, 2, 'LITERAL', 1, NULL, '(');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (4000363, 400069, 4000360, 3, 'PARAMETER', 1, NULL, 400093, 400004);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (4000364, 400069, 4000360, 4, 'LITERAL', 1, NULL, ')');
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 400069, id, 'FULL', NULL, 'INFERRED' FROM action WHERE code = 'MATH_SIN';
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, evidence, verified) VALUES (400067, 400069, 1, 'Sine of 0', 'Needs `Y` or `A` at {{WANT SIN-COS-TAN-ATN}}.', 'PRINT SIN(0)', ' 0 ', 'INFERRED', 0);
INSERT INTO entry_error (entry_id, form_id, parameter_id, error_code, operation, cause, verified, position, evidence) VALUES (400067, NULL, NULL, 'FC', 'ADD', 'SIN was removed at cold start (answer `N`).', 0, 1, 'INFERRED');

-- ATN
INSERT INTO entry (id, layer_id, name, category_id, description, notes, usage_mode, operation, redefines_id, difference_notes, evidence) VALUES (400068, 400002, 'ATN', 3, 'Arctangent of x, in radians.', 'FC when removed.', 'BOTH', 'REPLACE', 400031, 'Removed at cold start by the answers `A` and `N` to {{WANT SIN-COS-TAN-ATN}}.', 'INFERRED');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (430144, 'entry', 400068, 400006, NULL, NULL);
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence) VALUES (400070, 400068, 1, NULL, NULL, NULL, 400002, NULL, NULL, NULL, NULL, NULL, 'INFERRED');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (430145, 'syntax_form', 400070, 400006, NULL, NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (400094, 400070, 'expr', 'NONE', NULL, NULL, 'Numeric expression the function is applied to.', 'INFERRED');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (4000365, 400070, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (4000366, 400070, 4000365, 1, 'KEYWORD', 0, NULL, 400102);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (4000367, 400070, 4000365, 2, 'LITERAL', 1, NULL, '(');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (4000368, 400070, 4000365, 3, 'PARAMETER', 1, NULL, 400094, 400004);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (4000369, 400070, 4000365, 4, 'LITERAL', 1, NULL, ')');
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 400070, id, 'FULL', NULL, 'INFERRED' FROM action WHERE code = 'MATH_ATN';
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, evidence, verified) VALUES (400068, 400070, 1, 'Arctangent of 0', 'Needs `Y` at {{WANT SIN-COS-TAN-ATN}}.', 'PRINT ATN(0)', ' 0 ', 'INFERRED', 0);
INSERT INTO entry_error (entry_id, form_id, parameter_id, error_code, operation, cause, verified, position, evidence) VALUES (400068, NULL, NULL, 'FC', 'ADD', 'ATN was removed at cold start (answer A or N).', 0, 1, 'INFERRED');

-- TAN
INSERT INTO entry (id, layer_id, name, category_id, description, notes, usage_mode, operation, redefines_id, difference_notes, evidence) VALUES (400069, 400002, 'TAN', 3, 'Tangent of x (radians).', 'Computed as SIN(x)/COS(x). Removed at cold start by the answer `N` to {{WANT SIN-COS-TAN-ATN}}.', 'BOTH', 'ADD', NULL, NULL, 'INFERRED');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (430146, 'entry', 400069, 400006, NULL, NULL);
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence) VALUES (400071, 400069, 1, NULL, NULL, NULL, 400002, NULL, NULL, NULL, NULL, NULL, 'INFERRED');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (430147, 'syntax_form', 400071, 400006, NULL, NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (400095, 400071, 'angle', 'NONE', NULL, NULL, 'Angle, in radians.', 'INFERRED');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (4000370, 400071, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (4000371, 400071, 4000370, 1, 'KEYWORD', 0, NULL, 400101);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (4000372, 400071, 4000370, 2, 'LITERAL', 1, NULL, '(');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (4000373, 400071, 4000370, 3, 'PARAMETER', 1, NULL, 400095, 400004);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (4000374, 400071, 4000370, 4, 'LITERAL', 1, NULL, ')');
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 400071, id, 'FULL', NULL, 'INFERRED' FROM action WHERE code = 'MATH_TAN';
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, evidence, verified) VALUES (400069, 400071, 1, 'Tangent of 0', 'Tangent of 0.', 'PRINT TAN(0)', ' 0 ', 'INFERRED', 0);
INSERT INTO entry_error (entry_id, form_id, parameter_id, error_code, operation, cause, verified, position, evidence) VALUES (400069, NULL, NULL, 'FC', 'ADD', 'TAN was removed at cold start (answer `N` to {{WANT SIN-COS-TAN-ATN}}).', 0, 1, 'INFERRED');
INSERT INTO entry_error (entry_id, form_id, parameter_id, error_code, operation, cause, verified, position, evidence) VALUES (400069, NULL, NULL, '/0', 'ADD', 'COS(x) is 0.', 0, 2, 'INFERRED');

-- SQR
INSERT INTO entry (id, layer_id, name, category_id, description, notes, usage_mode, operation, redefines_id, difference_notes, evidence) VALUES (400070, 400002, 'SQR', 3, 'Square root.', 'Computed as x^0.5: a negative argument gives FC like the power.', 'BOTH', 'ADD', NULL, NULL, 'INFERRED');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (430148, 'entry', 400070, 400006, NULL, NULL);
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence) VALUES (400072, 400070, 1, NULL, NULL, NULL, 400002, NULL, NULL, NULL, NULL, NULL, 'INFERRED');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (430149, 'syntax_form', 400072, 400006, NULL, NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (400096, 400072, 'expr', 'NONE', NULL, NULL, 'Numeric expression the function is applied to.', 'INFERRED');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (4000375, 400072, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (4000376, 400072, 4000375, 1, 'KEYWORD', 0, NULL, 400097);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (4000377, 400072, 4000375, 2, 'LITERAL', 1, NULL, '(');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (4000378, 400072, 4000375, 3, 'PARAMETER', 1, NULL, 400096, 400004);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (4000379, 400072, 4000375, 4, 'LITERAL', 1, NULL, ')');
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 400072, id, 'FULL', NULL, 'INFERRED' FROM action WHERE code = 'MATH_SQR';
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, evidence, verified) VALUES (400070, 400072, 1, 'Square root', 'Computed as 16^0.5: the last digit may differ.', 'PRINT SQR(16)', ' 4 ', 'INFERRED', 0);
INSERT INTO entry_error (entry_id, form_id, parameter_id, error_code, operation, cause, verified, position, evidence) VALUES (400070, NULL, NULL, 'FC', 'ADD', 'Negative argument (computed as x^0.5).', 0, 1, 'INFERRED');

-- RND
INSERT INTO entry (id, layer_id, name, category_id, description, notes, usage_mode, operation, redefines_id, difference_notes, evidence) VALUES (400071, 400002, 'RND', 3, 'Pseudo-random number between 0 and 1.', 'Same generator as 1.0.', 'BOTH', 'REPLACE', 400027, 'The argument is used: 0 repeats the last number, a negative value reseeds the sequence.', 'INFERRED');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (430150, 'entry', 400071, 400006, NULL, NULL);
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence) VALUES (400073, 400071, 1, NULL, NULL, NULL, 400002, 0, 1, NULL, NULL, NULL, 'INFERRED');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (430151, 'syntax_form', 400073, 400006, NULL, NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (400097, 400073, 'expr', 'NONE', NULL, NULL, 'Numeric expression the function is applied to.', 'INFERRED');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (4000380, 400073, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (4000381, 400073, 4000380, 1, 'KEYWORD', 0, NULL, 400098);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (4000382, 400073, 4000380, 2, 'LITERAL', 1, NULL, '(');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (4000383, 400073, 4000380, 3, 'PARAMETER', 1, NULL, 400097, 400004);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (4000384, 400073, 4000380, 4, 'LITERAL', 1, NULL, ')');
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 400073, id, 'FULL', NULL, 'INFERRED' FROM action WHERE code = 'RND_VALUE';
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 400073, id, 'PARTIAL', 'With a negative argument', 'INFERRED' FROM action WHERE code = 'RND_SEED';
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, evidence, verified) VALUES (400071, 400073, 1, 'Repeat the last number', 'RND(0) gives the last number again.', '10 A=RND(1)
20 PRINT A=RND(0)', '-1 ', 'INFERRED', 0);

-- USR
INSERT INTO entry (id, layer_id, name, category_id, description, notes, usage_mode, operation, redefines_id, difference_notes, evidence) VALUES (400072, 400002, 'USR', 3, 'Calls a machine code routine through its dispatch entry.', 'By default the entry points to the FC error. Argument and result passing are da verificare.', 'BOTH', 'REPLACE', 400028, 'The entry to patch is the word at 004FH in the function table (1.0: the jump at 004BH).', 'INFERRED');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (430152, 'entry', 400072, 400006, NULL, NULL);
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence) VALUES (400074, 400072, 1, NULL, NULL, NULL, 400002, NULL, NULL, NULL, NULL, NULL, 'INFERRED');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (430153, 'syntax_form', 400074, 400006, NULL, NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (400098, 400074, 'argument', 'NONE', NULL, NULL, 'Value passed to the routine.', 'INFERRED');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (4000385, 400074, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (4000386, 400074, 4000385, 1, 'KEYWORD', 0, NULL, 400092);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (4000387, 400074, 4000385, 2, 'LITERAL', 1, NULL, '(');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (4000388, 400074, 4000385, 3, 'PARAMETER', 1, NULL, 400098, 400004);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (4000389, 400074, 4000385, 4, 'LITERAL', 1, NULL, ')');
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 400074, id, 'PARTIAL', 'The user must patch the dispatch entry', 'INFERRED' FROM action WHERE code = 'MEM_CALL';
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, evidence, verified) VALUES (400072, 400074, 1, 'USR without a routine', 'No ` IN n` in direct mode.', 'PRINT USR(0)', '?FC ERROR', 'INFERRED', 0);
INSERT INTO entry_error (entry_id, form_id, parameter_id, error_code, operation, cause, verified, position, evidence) VALUES (400072, NULL, NULL, 'FC', 'ADD', 'Always, unless the program has patched the dispatch entry at 004FH.', 0, 1, 'INFERRED');

-- FRE
INSERT INTO entry (id, layer_id, name, category_id, description, notes, usage_mode, operation, redefines_id, difference_notes, evidence) VALUES (400073, 400002, 'FRE', 3, 'Free memory.', NULL, 'BOTH', 'ADD', NULL, NULL, 'INFERRED');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (430154, 'entry', 400073, 400006, NULL, NULL);
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence) VALUES (400075, 400073, 1, NULL, NULL, NULL, 400002, NULL, NULL, NULL, NULL, NULL, 'INFERRED');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (430155, 'syntax_form', 400075, 400006, NULL, NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (400099, 400075, 'argument', 'NONE', NULL, NULL, 'Dummy argument; its type selects the memory counted.', 'INFERRED');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (4000390, 400075, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (4000391, 400075, 4000390, 1, 'KEYWORD', 0, NULL, 400093);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (4000392, 400075, 4000390, 2, 'LITERAL', 1, NULL, '(');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (4000393, 400075, 4000390, 3, 'PARAMETER', 1, NULL, 400099, 400004);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (4000394, 400075, 4000390, 4, 'LITERAL', 1, NULL, ')');
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 400075, id, 'FULL', NULL, 'INFERRED' FROM action WHERE code = 'MEM_FREE';
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, evidence, verified) VALUES (400073, 400075, 1, 'Free memory and string space', 'Free memory and string space.', 'PRINT FRE(0);FRE("")', 'Two numbers: free bytes between the arrays and the stack, then the free string space.', 'INFERRED', 0);

-- POS
INSERT INTO entry (id, layer_id, name, category_id, description, notes, usage_mode, operation, redefines_id, difference_notes, evidence) VALUES (400074, 400002, 'POS', 3, 'Column of the terminal head.', NULL, 'BOTH', 'ADD', NULL, NULL, 'INFERRED');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (430156, 'entry', 400074, 400006, NULL, NULL);
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence) VALUES (400076, 400074, 1, NULL, NULL, NULL, 400002, 0, 71, NULL, NULL, NULL, 'INFERRED');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (430157, 'syntax_form', 400076, 400006, NULL, NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (400100, 400076, 'argument', 'NONE', NULL, NULL, 'Dummy argument; it is not used.', 'INFERRED');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (4000395, 400076, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (4000396, 400076, 4000395, 1, 'KEYWORD', 0, NULL, 400094);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (4000397, 400076, 4000395, 2, 'LITERAL', 1, NULL, '(');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (4000398, 400076, 4000395, 3, 'PARAMETER', 1, NULL, 400100, 400004);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (4000399, 400076, 4000395, 4, 'LITERAL', 1, NULL, ')');
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 400076, id, 'PARTIAL', 'Reads the column', 'INFERRED' FROM action WHERE code = 'IO_POSITION';
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, evidence, verified) VALUES (400074, 400076, 1, 'Column after a text', 'Column after a text.', 'PRINT "ABC";POS(0)', 'ABC 3 ', 'INFERRED', 0);

-- INP
INSERT INTO entry (id, layer_id, name, category_id, description, notes, usage_mode, operation, redefines_id, difference_notes, evidence) VALUES (400075, 400002, 'INP', 3, 'Reads a byte from an I/O port.', 'The port number is a run-time value: it is patched into the instruction that reads the byte.', 'BOTH', 'ADD', NULL, NULL, 'INFERRED');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (430158, 'entry', 400075, 400006, NULL, NULL);
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence) VALUES (400077, 400075, 1, NULL, NULL, NULL, 400002, 0, 255, NULL, NULL, NULL, 'INFERRED');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (430159, 'syntax_form', 400077, 400006, NULL, NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (400101, 400077, 'port', 'TRUNCATE', NULL, NULL, 'Number of the input port.', 'INFERRED');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (4000400, 400077, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (4000401, 400077, 4000400, 1, 'KEYWORD', 0, NULL, 400103);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (4000402, 400077, 4000400, 2, 'LITERAL', 1, NULL, '(');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (4000403, 400077, 4000400, 3, 'PARAMETER', 1, NULL, 400101, 400012);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (4000404, 400077, 4000400, 4, 'LITERAL', 1, NULL, ')');
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 400077, id, 'FULL', NULL, 'INFERRED' FROM action WHERE code = 'IO_PORT_IN';
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, evidence, verified) VALUES (400075, 400077, 1, 'Read the console status port', 'Read the console status port.', 'PRINT INP(0)', 'The byte read from port 0, e.g. ` 129 `.', 'INFERRED', 0);
INSERT INTO entry_error (entry_id, form_id, parameter_id, error_code, operation, cause, verified, position, evidence) VALUES (400075, NULL, NULL, 'FC', 'ADD', 'The port is outside 0-255.', 0, 1, 'INFERRED');

-- PEEK
INSERT INTO entry (id, layer_id, name, category_id, description, notes, usage_mode, operation, redefines_id, difference_notes, evidence) VALUES (400076, 400002, 'PEEK', 3, 'Reads a byte from memory.', NULL, 'BOTH', 'ADD', NULL, NULL, 'INFERRED');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (430160, 'entry', 400076, 400006, NULL, NULL);
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence) VALUES (400078, 400076, 1, NULL, NULL, NULL, 400002, 0, 255, NULL, NULL, NULL, 'INFERRED');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (430161, 'syntax_form', 400078, 400006, NULL, NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (400102, 400078, 'address', 'TRUNCATE', NULL, NULL, 'Memory address read.', 'INFERRED');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (4000405, 400078, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (4000406, 400078, 4000405, 1, 'KEYWORD', 0, NULL, 400104);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (4000407, 400078, 4000405, 2, 'LITERAL', 1, NULL, '(');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (4000408, 400078, 4000405, 3, 'PARAMETER', 1, NULL, 400102, 400012);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (4000409, 400078, 4000405, 4, 'LITERAL', 1, NULL, ')');
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 400078, id, 'PARTIAL', 'Addresses up to 32767 only', 'INFERRED' FROM action WHERE code = 'MEM_PEEK';
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, evidence, verified) VALUES (400076, 400078, 1, 'First byte of BASIC', 'Address 0 holds DI (F3H).', 'PRINT PEEK(0)', ' 243 ', 'INFERRED', 0);
INSERT INTO entry_error (entry_id, form_id, parameter_id, error_code, operation, cause, verified, position, evidence) VALUES (400076, NULL, NULL, 'FC', 'ADD', 'The address is 32768 or more.', 0, 1, 'INFERRED');

-- LEN
INSERT INTO entry (id, layer_id, name, category_id, description, notes, usage_mode, operation, redefines_id, difference_notes, evidence) VALUES (400077, 400002, 'LEN', 3, 'Length of a string.', NULL, 'BOTH', 'ADD', NULL, NULL, 'INFERRED');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (430162, 'entry', 400077, 400006, NULL, NULL);
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence) VALUES (400079, 400077, 1, NULL, NULL, NULL, 400002, 0, 255, NULL, NULL, NULL, 'INFERRED');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (430163, 'syntax_form', 400079, 400006, NULL, NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (400103, 400079, 'string', 'NONE', NULL, NULL, 'String to examine.', 'INFERRED');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (4000410, 400079, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (4000411, 400079, 4000410, 1, 'KEYWORD', 0, NULL, 400105);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (4000412, 400079, 4000410, 2, 'LITERAL', 1, NULL, '(');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (4000413, 400079, 4000410, 3, 'PARAMETER', 1, NULL, 400103, 400013);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (4000414, 400079, 4000410, 4, 'LITERAL', 1, NULL, ')');
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 400079, id, 'FULL', NULL, 'INFERRED' FROM action WHERE code = 'STR_LEN';
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, evidence, verified) VALUES (400077, 400079, 1, 'Length of a string', 'Length of a string.', 'PRINT LEN("ALTAIR")', ' 6 ', 'INFERRED', 0);
INSERT INTO entry_error (entry_id, form_id, parameter_id, error_code, operation, cause, verified, position, evidence) VALUES (400077, NULL, NULL, 'TM', 'ADD', 'The argument is a number.', 0, 1, 'INFERRED');

-- STR$
INSERT INTO entry (id, layer_id, name, category_id, description, notes, usage_mode, operation, redefines_id, difference_notes, evidence) VALUES (400078, 400002, 'STR$', 3, 'Number converted to a string, as PRINT writes it.', 'A positive number keeps its leading space.', 'BOTH', 'ADD', NULL, NULL, 'INFERRED');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (430164, 'entry', 400078, 400006, NULL, NULL);
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence) VALUES (400080, 400078, 1, NULL, NULL, NULL, 400003, NULL, NULL, NULL, NULL, NULL, 'INFERRED');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (430165, 'syntax_form', 400080, 400006, NULL, NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (400104, 400080, 'number', 'NONE', NULL, NULL, 'Number to convert.', 'INFERRED');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (4000415, 400080, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (4000416, 400080, 4000415, 1, 'KEYWORD', 0, NULL, 400106);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (4000417, 400080, 4000415, 2, 'LITERAL', 1, NULL, '(');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (4000418, 400080, 4000415, 3, 'PARAMETER', 1, NULL, 400104, 400004);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (4000419, 400080, 4000415, 4, 'LITERAL', 1, NULL, ')');
INSERT INTO form_conversion (form_id, from_standard_type_id, to_standard_type_id, mode, notes, evidence) VALUES (400080, 6, 9, 'FORMAT', 'As PRINT writes the number, with the leading space.', 'INFERRED');
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 400080, id, 'FULL', NULL, 'INFERRED' FROM action WHERE code = 'STR_FROM_NUM';
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, evidence, verified) VALUES (400078, 400080, 1, 'Number to string', 'The leading space counts.', '10 A$=STR$(42)
20 PRINT LEN(A$)', ' 3 ', 'INFERRED', 0);
INSERT INTO entry_error (entry_id, form_id, parameter_id, error_code, operation, cause, verified, position, evidence) VALUES (400078, NULL, NULL, 'TM', 'ADD', 'The argument is a string.', 0, 1, 'INFERRED');

-- VAL
INSERT INTO entry (id, layer_id, name, category_id, description, notes, usage_mode, operation, redefines_id, difference_notes, evidence) VALUES (400079, 400002, 'VAL', 3, 'String converted to a number.', 'An empty string gives 0.', 'BOTH', 'ADD', NULL, NULL, 'INFERRED');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (430166, 'entry', 400079, 400006, NULL, NULL);
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence) VALUES (400081, 400079, 1, NULL, NULL, NULL, 400002, NULL, NULL, NULL, NULL, NULL, 'INFERRED');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (430167, 'syntax_form', 400081, 400006, NULL, NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (400105, 400081, 'string', 'NONE', NULL, NULL, 'String to examine.', 'INFERRED');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (4000420, 400081, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (4000421, 400081, 4000420, 1, 'KEYWORD', 0, NULL, 400107);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (4000422, 400081, 4000420, 2, 'LITERAL', 1, NULL, '(');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (4000423, 400081, 4000420, 3, 'PARAMETER', 1, NULL, 400105, 400013);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (4000424, 400081, 4000420, 4, 'LITERAL', 1, NULL, ')');
INSERT INTO form_conversion (form_id, from_standard_type_id, to_standard_type_id, mode, notes, evidence) VALUES (400081, 9, 6, 'PARSE', NULL, 'INFERRED');
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 400081, id, 'FULL', NULL, 'INFERRED' FROM action WHERE code = 'STR_TO_NUM';
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, evidence, verified) VALUES (400079, 400081, 1, 'String to number', 'String to number.', 'PRINT VAL("12")+1', ' 13 ', 'INFERRED', 0);
INSERT INTO entry_error (entry_id, form_id, parameter_id, error_code, operation, cause, verified, position, evidence) VALUES (400079, NULL, NULL, 'TM', 'ADD', 'The argument is a number.', 0, 1, 'INFERRED');

-- ASC
INSERT INTO entry (id, layer_id, name, category_id, description, notes, usage_mode, operation, redefines_id, difference_notes, evidence) VALUES (400080, 400002, 'ASC', 3, 'Code of the first character of a string.', NULL, 'BOTH', 'ADD', NULL, NULL, 'INFERRED');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (430168, 'entry', 400080, 400006, NULL, NULL);
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence) VALUES (400082, 400080, 1, NULL, NULL, NULL, 400002, 0, 255, NULL, NULL, NULL, 'INFERRED');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (430169, 'syntax_form', 400082, 400006, NULL, NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (400106, 400082, 'string', 'NONE', NULL, NULL, 'String to examine.', 'INFERRED');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (4000425, 400082, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (4000426, 400082, 4000425, 1, 'KEYWORD', 0, NULL, 400108);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (4000427, 400082, 4000425, 2, 'LITERAL', 1, NULL, '(');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (4000428, 400082, 4000425, 3, 'PARAMETER', 1, NULL, 400106, 400013);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (4000429, 400082, 4000425, 4, 'LITERAL', 1, NULL, ')');
INSERT INTO form_conversion (form_id, from_standard_type_id, to_standard_type_id, mode, notes, evidence) VALUES (400082, 9, 6, 'CODE', 'The result is a floating-point number, like every number of the dialect.', 'INFERRED');
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 400082, id, 'FULL', NULL, 'INFERRED' FROM action WHERE code = 'STR_CODE';
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, evidence, verified) VALUES (400080, 400082, 1, 'Code of a letter', 'Code of a letter.', 'PRINT ASC("A")', ' 65 ', 'INFERRED', 0);
INSERT INTO entry_error (entry_id, form_id, parameter_id, error_code, operation, cause, verified, position, evidence) VALUES (400080, NULL, NULL, 'FC', 'ADD', 'Empty string.', 0, 1, 'INFERRED');

-- CHR$
INSERT INTO entry (id, layer_id, name, category_id, description, notes, usage_mode, operation, redefines_id, difference_notes, evidence) VALUES (400081, 400002, 'CHR$', 3, 'One-character string from its code.', NULL, 'BOTH', 'ADD', NULL, NULL, 'INFERRED');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (430170, 'entry', 400081, 400006, NULL, NULL);
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence) VALUES (400083, 400081, 1, NULL, NULL, NULL, 400003, NULL, NULL, NULL, NULL, NULL, 'INFERRED');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (430171, 'syntax_form', 400083, 400006, NULL, NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (400107, 400083, 'code', 'TRUNCATE', NULL, NULL, 'Character code.', 'INFERRED');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (4000430, 400083, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (4000431, 400083, 4000430, 1, 'KEYWORD', 0, NULL, 400109);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (4000432, 400083, 4000430, 2, 'LITERAL', 1, NULL, '(');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (4000433, 400083, 4000430, 3, 'PARAMETER', 1, NULL, 400107, 400012);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (4000434, 400083, 4000430, 4, 'LITERAL', 1, NULL, ')');
INSERT INTO form_conversion (form_id, from_standard_type_id, to_standard_type_id, mode, notes, evidence) VALUES (400083, 3, 9, 'CODE', 'The argument is converted to an integer from 0 to 255.', 'INFERRED');
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 400083, id, 'FULL', NULL, 'INFERRED' FROM action WHERE code = 'STR_CHR';
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, evidence, verified) VALUES (400081, 400083, 1, 'Letter from its code', 'Letter from its code.', 'PRINT CHR$(66)', 'B', 'INFERRED', 0);
INSERT INTO entry_error (entry_id, form_id, parameter_id, error_code, operation, cause, verified, position, evidence) VALUES (400081, NULL, NULL, 'FC', 'ADD', 'The code is outside 0-255.', 0, 1, 'INFERRED');

-- LEFT$
INSERT INTO entry (id, layer_id, name, category_id, description, notes, usage_mode, operation, redefines_id, difference_notes, evidence) VALUES (400082, 400002, 'LEFT$', 3, 'The first n characters of a string.', NULL, 'BOTH', 'ADD', NULL, NULL, 'INFERRED');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (430172, 'entry', 400082, 400006, NULL, NULL);
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence) VALUES (400084, 400082, 1, NULL, NULL, NULL, 400003, NULL, NULL, NULL, NULL, NULL, 'INFERRED');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (430173, 'syntax_form', 400084, 400006, NULL, NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (400108, 400084, 'string', 'NONE', NULL, NULL, 'String to examine.', 'INFERRED');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (400109, 400084, 'count', 'TRUNCATE', NULL, NULL, 'Number of characters.', 'INFERRED');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (4000435, 400084, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (4000436, 400084, 4000435, 1, 'KEYWORD', 0, NULL, 400110);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (4000437, 400084, 4000435, 2, 'LITERAL', 1, NULL, '(');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (4000438, 400084, 4000435, 3, 'PARAMETER', 1, NULL, 400108, 400013);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (4000439, 400084, 4000435, 4, 'LITERAL', 1, NULL, ',');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (4000440, 400084, 4000435, 5, 'PARAMETER', 1, NULL, 400109, 400012);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (4000441, 400084, 4000435, 6, 'LITERAL', 1, NULL, ')');
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 400084, id, 'FULL', NULL, 'INFERRED' FROM action WHERE code = 'STR_SUBSTRING';
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, evidence, verified) VALUES (400082, 400084, 1, 'First characters', 'First characters.', 'PRINT LEFT$("ALTAIR",3)', 'ALT', 'INFERRED', 0);
INSERT INTO entry_error (entry_id, form_id, parameter_id, error_code, operation, cause, verified, position, evidence) VALUES (400082, NULL, NULL, 'FC', 'ADD', 'Length 0.', 0, 1, 'INFERRED');

-- RIGHT$
INSERT INTO entry (id, layer_id, name, category_id, description, notes, usage_mode, operation, redefines_id, difference_notes, evidence) VALUES (400083, 400002, 'RIGHT$', 3, 'The last n characters of a string.', NULL, 'BOTH', 'ADD', NULL, NULL, 'INFERRED');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (430174, 'entry', 400083, 400006, NULL, NULL);
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence) VALUES (400085, 400083, 1, NULL, NULL, NULL, 400003, NULL, NULL, NULL, NULL, NULL, 'INFERRED');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (430175, 'syntax_form', 400085, 400006, NULL, NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (400110, 400085, 'string', 'NONE', NULL, NULL, 'String to examine.', 'INFERRED');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (400111, 400085, 'count', 'TRUNCATE', NULL, NULL, 'Number of characters.', 'INFERRED');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (4000442, 400085, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (4000443, 400085, 4000442, 1, 'KEYWORD', 0, NULL, 400111);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (4000444, 400085, 4000442, 2, 'LITERAL', 1, NULL, '(');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (4000445, 400085, 4000442, 3, 'PARAMETER', 1, NULL, 400110, 400013);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (4000446, 400085, 4000442, 4, 'LITERAL', 1, NULL, ',');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (4000447, 400085, 4000442, 5, 'PARAMETER', 1, NULL, 400111, 400012);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (4000448, 400085, 4000442, 6, 'LITERAL', 1, NULL, ')');
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 400085, id, 'FULL', NULL, 'INFERRED' FROM action WHERE code = 'STR_SUBSTRING';
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, evidence, verified) VALUES (400083, 400085, 1, 'Last characters', 'Last characters.', 'PRINT RIGHT$("ALTAIR",3)', 'AIR', 'INFERRED', 0);
INSERT INTO entry_error (entry_id, form_id, parameter_id, error_code, operation, cause, verified, position, evidence) VALUES (400083, NULL, NULL, 'FC', 'ADD', 'Length 0.', 0, 1, 'INFERRED');

-- MID$
INSERT INTO entry (id, layer_id, name, category_id, description, notes, usage_mode, operation, redefines_id, difference_notes, evidence) VALUES (400084, 400002, 'MID$', 3, 'Part of a string from position p, of length m or to the end.', NULL, 'BOTH', 'ADD', NULL, NULL, 'INFERRED');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (430176, 'entry', 400084, 400006, NULL, NULL);
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence) VALUES (400086, 400084, 1, NULL, NULL, NULL, 400003, NULL, NULL, NULL, NULL, NULL, 'INFERRED');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (430177, 'syntax_form', 400086, 400006, NULL, NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (400112, 400086, 'string', 'NONE', NULL, NULL, 'String to examine.', 'INFERRED');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (400113, 400086, 'start', 'TRUNCATE', NULL, NULL, 'Position of the first character, counted from 1.', 'INFERRED');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (400114, 400086, 'length', 'TRUNCATE', NULL, NULL, 'Number of characters; to the end if omitted.', 'INFERRED');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (4000449, 400086, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (4000450, 400086, 4000449, 1, 'KEYWORD', 0, NULL, 400112);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (4000451, 400086, 4000449, 2, 'LITERAL', 1, NULL, '(');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (4000452, 400086, 4000449, 3, 'PARAMETER', 1, NULL, 400112, 400013);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (4000453, 400086, 4000449, 4, 'LITERAL', 1, NULL, ',');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (4000454, 400086, 4000449, 5, 'PARAMETER', 1, NULL, 400113, 400012);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (4000455, 400086, 4000449, 6, 'OPTIONAL', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (4000456, 400086, 4000455, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (4000457, 400086, 4000456, 1, 'LITERAL', 1, NULL, ',');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (4000458, 400086, 4000456, 2, 'PARAMETER', 1, NULL, 400114, 400012);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (4000459, 400086, 4000449, 7, 'LITERAL', 1, NULL, ')');
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 400086, id, 'FULL', NULL, 'INFERRED' FROM action WHERE code = 'STR_SUBSTRING';
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, evidence, verified) VALUES (400084, 400086, 1, 'Middle characters', 'Middle characters.', 'PRINT MID$("ALTAIR",2,3)', 'LTA', 'INFERRED', 0);
INSERT INTO entry_error (entry_id, form_id, parameter_id, error_code, operation, cause, verified, position, evidence) VALUES (400084, NULL, NULL, 'FC', 'ADD', 'Position 0.', 0, 1, 'INFERRED');

-- FN
INSERT INTO entry (id, layer_id, name, category_id, description, notes, usage_mode, operation, redefines_id, difference_notes, evidence) VALUES (400085, 400002, 'FN', 3, 'Calls a function defined with DEF.', NULL, 'BOTH', 'ADD', NULL, NULL, 'INFERRED');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (430178, 'entry', 400085, 400006, NULL, NULL);
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence) VALUES (400087, 400085, 1, NULL, NULL, NULL, 400002, NULL, NULL, NULL, NULL, NULL, 'INFERRED');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (430179, 'syntax_form', 400087, 400006, NULL, NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (400115, 400087, 'name', 'NONE', NULL, NULL, 'Name of a defined function.', 'INFERRED');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (400116, 400087, 'argument', 'NONE', NULL, NULL, 'Value passed to the function.', 'INFERRED');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (4000460, 400087, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (4000461, 400087, 4000460, 1, 'KEYWORD', 0, NULL, 400075);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (4000462, 400087, 4000460, 2, 'PARAMETER', 1, NULL, 400115, 400018);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (4000463, 400087, 4000460, 3, 'LITERAL', 1, NULL, '(');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (4000464, 400087, 4000460, 4, 'PARAMETER', 1, NULL, 400116, 400004);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (4000465, 400087, 4000460, 5, 'LITERAL', 1, NULL, ')');
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 400087, id, 'FULL', NULL, 'INFERRED' FROM action WHERE code = 'FN_CALL';
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, evidence, verified) VALUES (400085, 400087, 1, 'Undefined function', 'Undefined function.', '10 PRINT FNB(1)', '?UF ERROR IN 10', 'INFERRED', 0);
INSERT INTO entry_error (entry_id, form_id, parameter_id, error_code, operation, cause, verified, position, evidence) VALUES (400085, NULL, NULL, 'UF', 'ADD', 'The function has not been defined.', 0, 1, 'INFERRED');

-- ^
INSERT INTO entry (id, layer_id, name, category_id, description, notes, usage_mode, operation, redefines_id, difference_notes, evidence) VALUES (400086, 400002, '^', 4, 'Power.', 'Equal precedences are evaluated from left to right.', 'BOTH', 'REPLACE', 400032, 'The unary minus now comes after the power: -2^2 = -4 (1.0: 4).', 'INFERRED');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (430180, 'entry', 400086, 400006, NULL, NULL);
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence) VALUES (400088, 400086, 1, NULL, NULL, NULL, 400002, NULL, NULL, 8, 'LEFT', 1, 'INFERRED');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (430181, 'syntax_form', 400088, 400006, NULL, NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (400117, 400088, 'left', 'NONE', NULL, NULL, 'Left operand.', 'INFERRED');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (400118, 400088, 'right', 'NONE', NULL, NULL, 'Right operand.', 'INFERRED');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (4000466, 400088, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (4000467, 400088, 4000466, 1, 'PARAMETER', 0, NULL, 400117, 400004);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (4000468, 400088, 4000466, 2, 'KEYWORD', 0, NULL, 400083);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (4000469, 400088, 4000466, 3, 'PARAMETER', 0, NULL, 400118, 400004);
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 400088, id, 'FULL', NULL, 'INFERRED' FROM action WHERE code = 'OP_POWER';
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, evidence, verified) VALUES (400086, 400088, 1, 'Unary minus after the power', '1.0 printed 4.', 'PRINT -2^2', '-4 ', 'INFERRED', 0);
INSERT INTO entry_error (entry_id, form_id, parameter_id, error_code, operation, cause, verified, position, evidence) VALUES (400086, NULL, NULL, 'FC', 'ADD', 'Negative base with a non-integer exponent.', 0, 1, 'INFERRED');
INSERT INTO entry_error (entry_id, form_id, parameter_id, error_code, operation, cause, verified, position, evidence) VALUES (400086, NULL, NULL, 'OV', 'ADD', 'The result is too large.', 0, 2, 'INFERRED');

-- -
INSERT INTO entry (id, layer_id, name, category_id, description, notes, usage_mode, operation, redefines_id, difference_notes, evidence) VALUES (400087, 400002, '-', 4, 'Change of sign and subtraction.', NULL, 'BOTH', 'REPLACE', 400033, 'The change of sign has precedence 7DH: below the power, above * and /.', 'INFERRED');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (430182, 'entry', 400087, 400006, NULL, NULL);
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence) VALUES (400089, 400087, 1, 'Change of sign', NULL, NULL, 400002, NULL, NULL, 7, 'NONE', 9, 'INFERRED');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (430183, 'syntax_form', 400089, 400006, NULL, NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (400119, 400089, 'operand', 'NONE', NULL, NULL, 'Operand of a unary operator.', 'INFERRED');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (4000470, 400089, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (4000471, 400089, 4000470, 1, 'KEYWORD', 0, NULL, 400080);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (4000472, 400089, 4000470, 2, 'PARAMETER', 1, NULL, 400119, 400004);
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 400089, id, 'FULL', NULL, 'INFERRED' FROM action WHERE code = 'OP_NEG';
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence) VALUES (400090, 400087, 2, 'Subtraction', NULL, NULL, 400002, NULL, NULL, 5, 'LEFT', 1, 'INFERRED');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (430184, 'syntax_form', 400090, 400006, NULL, NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (400120, 400090, 'left', 'NONE', NULL, NULL, 'Left operand.', 'INFERRED');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (400121, 400090, 'right', 'NONE', NULL, NULL, 'Right operand.', 'INFERRED');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (4000473, 400090, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (4000474, 400090, 4000473, 1, 'PARAMETER', 0, NULL, 400120, 400004);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (4000475, 400090, 4000473, 2, 'KEYWORD', 0, NULL, 400080);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (4000476, 400090, 4000473, 3, 'PARAMETER', 0, NULL, 400121, 400004);
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 400090, id, 'FULL', NULL, 'INFERRED' FROM action WHERE code = 'OP_SUB';
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, evidence, verified) VALUES (400087, 400089, 1, 'Change of sign', 'Change of sign.', 'A=5
PRINT -A', '-5 ', 'INFERRED', 0);
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, evidence, verified) VALUES (400087, 400090, 2, 'Subtraction', 'Subtraction.', 'PRINT 10-4', ' 6 ', 'INFERRED', 0);

-- +
INSERT INTO entry (id, layer_id, name, category_id, description, notes, usage_mode, operation, redefines_id, difference_notes, evidence) VALUES (400088, 400002, '+', 4, 'Unary plus, addition and joining of strings.', 'Unary plus, precedence 7: no effect, the evaluator skips the sign token, so the level cannot be observed; the same as the unary minus by convention [6] @ $0A1F-$0A21.', 'BOTH', 'REPLACE', 400034, 'Also joins strings (LS if the result is longer than 255).', 'INFERRED');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (430185, 'entry', 400088, 400006, NULL, NULL);
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence) VALUES (400091, 400088, 1, 'Unary plus', NULL, NULL, 400002, NULL, NULL, 7, 'NONE', 9, 'INFERRED');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (430186, 'syntax_form', 400091, 400006, NULL, NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (400122, 400091, 'operand', 'NONE', NULL, NULL, 'Operand of a unary operator.', 'INFERRED');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (4000477, 400091, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (4000478, 400091, 4000477, 1, 'KEYWORD', 0, NULL, 400079);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (4000479, 400091, 4000477, 2, 'PARAMETER', 1, NULL, 400122, 400004);
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 400091, id, 'FULL', NULL, 'INFERRED' FROM action WHERE code = 'OP_POS';
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence) VALUES (400092, 400088, 2, 'Addition', NULL, NULL, 400002, NULL, NULL, 5, 'LEFT', 1, 'INFERRED');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (430187, 'syntax_form', 400092, 400006, NULL, NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (400123, 400092, 'left', 'NONE', NULL, NULL, 'Left operand.', 'INFERRED');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (400124, 400092, 'right', 'NONE', NULL, NULL, 'Right operand.', 'INFERRED');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (4000480, 400092, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (4000481, 400092, 4000480, 1, 'PARAMETER', 0, NULL, 400123, 400004);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (4000482, 400092, 4000480, 2, 'KEYWORD', 0, NULL, 400079);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (4000483, 400092, 4000480, 3, 'PARAMETER', 0, NULL, 400124, 400004);
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 400092, id, 'FULL', NULL, 'INFERRED' FROM action WHERE code = 'OP_ADD';
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence) VALUES (400093, 400088, 3, 'Joining strings', NULL, NULL, 400003, NULL, NULL, 5, 'LEFT', 7, 'INFERRED');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (430188, 'syntax_form', 400093, 400006, NULL, NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (400125, 400093, 'left', 'NONE', NULL, NULL, 'Left operand.', 'INFERRED');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (400126, 400093, 'right', 'NONE', NULL, NULL, 'Right operand.', 'INFERRED');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (4000484, 400093, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (4000485, 400093, 4000484, 1, 'PARAMETER', 0, NULL, 400125, 400013);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (4000486, 400093, 4000484, 2, 'KEYWORD', 0, NULL, 400079);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (4000487, 400093, 4000484, 3, 'PARAMETER', 0, NULL, 400126, 400013);
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 400093, id, 'FULL', NULL, 'INFERRED' FROM action WHERE code = 'STR_CONCAT';
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, evidence, verified) VALUES (400088, 400091, 1, 'Unary plus', 'Unary plus.', 'PRINT +5', ' 5 ', 'INFERRED', 0);
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, evidence, verified) VALUES (400088, 400092, 2, 'Addition', 'Addition.', 'PRINT 2+3', ' 5 ', 'INFERRED', 0);
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, evidence, verified) VALUES (400088, 400093, 3, 'Joining strings', 'Joining strings.', 'PRINT "AL"+"TAIR"', 'ALTAIR', 'INFERRED', 0);
INSERT INTO entry_error (entry_id, form_id, parameter_id, error_code, operation, cause, verified, position, evidence) VALUES (400088, 400093, NULL, 'LS', 'ADD', 'The joined string is longer than 255 characters.', 0, 1, 'INFERRED');
INSERT INTO entry_error (entry_id, form_id, parameter_id, error_code, operation, cause, verified, position, evidence) VALUES (400088, 400093, NULL, 'OS', 'ADD', 'No room in the string space for the joined string.', 0, 2, 'INFERRED');

-- *
INSERT INTO entry (id, layer_id, name, category_id, description, notes, usage_mode, operation, redefines_id, difference_notes, evidence) VALUES (400089, 400002, '*', 4, 'Multiplication.', NULL, 'BOTH', 'REPLACE', 400035, 'Same operation; precedence renumbered for the new operators (byte 7BH).', 'INFERRED');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (430189, 'entry', 400089, 400006, NULL, NULL);
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence) VALUES (400094, 400089, 1, NULL, NULL, NULL, 400002, NULL, NULL, 6, 'LEFT', 1, 'INFERRED');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (430190, 'syntax_form', 400094, 400006, NULL, NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (400127, 400094, 'left', 'NONE', NULL, NULL, 'Left operand.', 'INFERRED');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (400128, 400094, 'right', 'NONE', NULL, NULL, 'Right operand.', 'INFERRED');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (4000488, 400094, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (4000489, 400094, 4000488, 1, 'PARAMETER', 0, NULL, 400127, 400004);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (4000490, 400094, 4000488, 2, 'KEYWORD', 0, NULL, 400081);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (4000491, 400094, 4000488, 3, 'PARAMETER', 0, NULL, 400128, 400004);
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 400094, id, 'FULL', NULL, 'INFERRED' FROM action WHERE code = 'OP_MUL';
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, evidence, verified) VALUES (400089, 400094, 1, 'Multiplication', 'Multiplication.', 'PRINT 6*7', ' 42 ', 'INFERRED', 0);
INSERT INTO entry_error (entry_id, form_id, parameter_id, error_code, operation, cause, verified, position, evidence) VALUES (400089, NULL, NULL, 'OV', 'ADD', 'The product is too large.', 0, 1, 'INFERRED');

-- /
INSERT INTO entry (id, layer_id, name, category_id, description, notes, usage_mode, operation, redefines_id, difference_notes, evidence) VALUES (400090, 400002, '/', 4, 'Division.', NULL, 'BOTH', 'REPLACE', 400036, 'Same operation; precedence renumbered for the new operators (byte 7BH).', 'INFERRED');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (430191, 'entry', 400090, 400006, NULL, NULL);
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence) VALUES (400095, 400090, 1, NULL, NULL, NULL, 400002, NULL, NULL, 6, 'LEFT', 1, 'INFERRED');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (430192, 'syntax_form', 400095, 400006, NULL, NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (400129, 400095, 'left', 'NONE', NULL, NULL, 'Left operand.', 'INFERRED');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (400130, 400095, 'right', 'NONE', NULL, NULL, 'Right operand.', 'INFERRED');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (4000492, 400095, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (4000493, 400095, 4000492, 1, 'PARAMETER', 0, NULL, 400129, 400004);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (4000494, 400095, 4000492, 2, 'KEYWORD', 0, NULL, 400082);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (4000495, 400095, 4000492, 3, 'PARAMETER', 0, NULL, 400130, 400004);
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 400095, id, 'FULL', NULL, 'INFERRED' FROM action WHERE code = 'OP_DIV';
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, evidence, verified) VALUES (400090, 400095, 1, 'Division', 'Division.', 'PRINT 7/2', ' 3.5 ', 'INFERRED', 0);
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, evidence, verified) VALUES (400090, 400095, 2, 'Division by zero', 'Division by zero.', 'PRINT 1/0', '?/0 ERROR', 'INFERRED', 0);
INSERT INTO entry_error (entry_id, form_id, parameter_id, error_code, operation, cause, verified, position, evidence) VALUES (400090, NULL, NULL, '/0', 'ADD', 'The divisor is 0.', 0, 1, 'INFERRED');
INSERT INTO entry_error (entry_id, form_id, parameter_id, error_code, operation, cause, verified, position, evidence) VALUES (400090, NULL, NULL, 'OV', 'ADD', 'The quotient is too large.', 0, 2, 'INFERRED');

-- NOT
INSERT INTO entry (id, layer_id, name, category_id, description, notes, usage_mode, operation, redefines_id, difference_notes, evidence) VALUES (400091, 400002, 'NOT', 4, 'Bitwise complement of a 16-bit integer.', 'The operand is converted to an integer from -32768 to 32767 (FC otherwise).', 'BOTH', 'ADD', NULL, NULL, 'INFERRED');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (430193, 'entry', 400091, 400006, NULL, NULL);
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence) VALUES (400096, 400091, 1, NULL, NULL, NULL, 400002, NULL, NULL, 3, 'NONE', 2, 'INFERRED');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (430194, 'syntax_form', 400096, 400006, NULL, NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (400131, 400096, 'operand', 'NONE', NULL, NULL, 'Operand of a unary operator.', 'INFERRED');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (4000496, 400096, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (4000497, 400096, 4000496, 1, 'KEYWORD', 0, NULL, 400077);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (4000498, 400096, 4000496, 2, 'PARAMETER', 0, NULL, 400131, 400004);
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 400096, id, 'FULL', 'Bit by bit: NOT 0 = -1', 'INFERRED' FROM action WHERE code = 'OP_NOT';
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, evidence, verified) VALUES (400091, 400096, 1, 'Complement', 'Complement.', 'PRINT NOT 0', '-1 ', 'INFERRED', 0);
INSERT INTO entry_error (entry_id, form_id, parameter_id, error_code, operation, cause, verified, position, evidence) VALUES (400091, NULL, NULL, 'FC', 'ADD', 'The operand is outside -32768 to 32767.', 0, 1, 'INFERRED');

-- AND
INSERT INTO entry (id, layer_id, name, category_id, description, notes, usage_mode, operation, redefines_id, difference_notes, evidence) VALUES (400092, 400002, 'AND', 4, 'Bitwise AND of two 16-bit integers.', 'With the truth values -1 and 0 it acts as a logical AND.', 'BOTH', 'ADD', NULL, NULL, 'INFERRED');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (430195, 'entry', 400092, 400006, NULL, NULL);
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence) VALUES (400097, 400092, 1, NULL, NULL, NULL, 400002, NULL, NULL, 2, 'LEFT', 2, 'INFERRED');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (430196, 'syntax_form', 400097, 400006, NULL, NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (400132, 400097, 'left', 'NONE', NULL, NULL, 'Left operand.', 'INFERRED');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (400133, 400097, 'right', 'NONE', NULL, NULL, 'Right operand.', 'INFERRED');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (4000499, 400097, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (4000500, 400097, 4000499, 1, 'PARAMETER', 0, NULL, 400132, 400004);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (4000501, 400097, 4000499, 2, 'KEYWORD', 0, NULL, 400084);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (4000502, 400097, 4000499, 3, 'PARAMETER', 0, NULL, 400133, 400004);
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 400097, id, 'FULL', 'Bit by bit', 'INFERRED' FROM action WHERE code = 'OP_AND';
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, evidence, verified) VALUES (400092, 400097, 1, 'Bits in common', 'Bits in common.', 'PRINT 12 AND 10', ' 8 ', 'INFERRED', 0);
INSERT INTO entry_error (entry_id, form_id, parameter_id, error_code, operation, cause, verified, position, evidence) VALUES (400092, NULL, NULL, 'FC', 'ADD', 'An operand is outside -32768 to 32767.', 0, 1, 'INFERRED');

-- OR
INSERT INTO entry (id, layer_id, name, category_id, description, notes, usage_mode, operation, redefines_id, difference_notes, evidence) VALUES (400093, 400002, 'OR', 4, 'Bitwise OR of two 16-bit integers.', NULL, 'BOTH', 'ADD', NULL, NULL, 'INFERRED');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (430197, 'entry', 400093, 400006, NULL, NULL);
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence) VALUES (400098, 400093, 1, NULL, NULL, NULL, 400002, NULL, NULL, 1, 'LEFT', 2, 'INFERRED');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (430198, 'syntax_form', 400098, 400006, NULL, NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (400134, 400098, 'left', 'NONE', NULL, NULL, 'Left operand.', 'INFERRED');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (400135, 400098, 'right', 'NONE', NULL, NULL, 'Right operand.', 'INFERRED');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (4000503, 400098, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (4000504, 400098, 4000503, 1, 'PARAMETER', 0, NULL, 400134, 400004);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (4000505, 400098, 4000503, 2, 'KEYWORD', 0, NULL, 400085);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (4000506, 400098, 4000503, 3, 'PARAMETER', 0, NULL, 400135, 400004);
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 400098, id, 'FULL', 'Bit by bit', 'INFERRED' FROM action WHERE code = 'OP_OR';
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, evidence, verified) VALUES (400093, 400098, 1, 'Bits of either', 'Bits of either.', 'PRINT 12 OR 10', ' 14 ', 'INFERRED', 0);
INSERT INTO entry_error (entry_id, form_id, parameter_id, error_code, operation, cause, verified, position, evidence) VALUES (400093, NULL, NULL, 'FC', 'ADD', 'An operand is outside -32768 to 32767.', 0, 1, 'INFERRED');

-- <
INSERT INTO entry (id, layer_id, name, category_id, description, notes, usage_mode, operation, redefines_id, difference_notes, evidence) VALUES (400094, 400002, '<', 4, 'Less than: relational sign, gives -1 (true) or 0 (false).', 'The three signs combine in any order.', 'BOTH', 'REPLACE', 400038, 'Works in any expression and gives -1 or 0; also compares strings (1.0: only in IF).', 'INFERRED');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (430199, 'entry', 400094, 400006, NULL, NULL);
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence) VALUES (400099, 400094, 1, 'Numbers', NULL, NULL, 400002, -1, 0, 4, 'LEFT', 6, 'INFERRED');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (430200, 'syntax_form', 400099, 400006, NULL, NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (400136, 400099, 'left', 'NONE', NULL, NULL, 'Left operand.', 'INFERRED');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (400137, 400099, 'right', 'NONE', NULL, NULL, 'Right operand.', 'INFERRED');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (4000507, 400099, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (4000508, 400099, 4000507, 1, 'PARAMETER', 0, NULL, 400136, 400004);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (4000509, 400099, 4000507, 2, 'KEYWORD', 0, NULL, 400088);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (4000510, 400099, 4000507, 3, 'PARAMETER', 0, NULL, 400137, 400004);
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 400099, id, 'FULL', NULL, 'INFERRED' FROM action WHERE code = 'OP_LT';
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 400099, id, 'PARTIAL', 'Combined with another sign', 'INFERRED' FROM action WHERE code = 'OP_LE';
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 400099, id, 'PARTIAL', 'Combined with another sign', 'INFERRED' FROM action WHERE code = 'OP_NE';
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence) VALUES (400100, 400094, 2, 'Strings', NULL, NULL, 400002, -1, 0, 4, 'LEFT', 6, 'INFERRED');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (430201, 'syntax_form', 400100, 400006, NULL, NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (400138, 400100, 'left', 'NONE', NULL, NULL, 'Left operand.', 'INFERRED');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (400139, 400100, 'right', 'NONE', NULL, NULL, 'Right operand.', 'INFERRED');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (4000511, 400100, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (4000512, 400100, 4000511, 1, 'PARAMETER', 0, NULL, 400138, 400013);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (4000513, 400100, 4000511, 2, 'KEYWORD', 0, NULL, 400088);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (4000514, 400100, 4000511, 3, 'PARAMETER', 0, NULL, 400139, 400013);
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 400100, id, 'FULL', NULL, 'INFERRED' FROM action WHERE code = 'OP_STR_LT';
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 400100, id, 'PARTIAL', 'Combined with another sign', 'INFERRED' FROM action WHERE code = 'OP_STR_LE';
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 400100, id, 'PARTIAL', 'Combined with another sign', 'INFERRED' FROM action WHERE code = 'OP_STR_NE';
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, evidence, verified) VALUES (400094, 400099, 1, 'Relation as a value', 'Relation as a value.', 'PRINT 2<3;3<2', '-1  0 ', 'INFERRED', 0);
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, evidence, verified) VALUES (400094, 400100, 2, 'String comparison', 'String comparison.', 'PRINT "A"<"B"', '-1 ', 'INFERRED', 0);

-- =
INSERT INTO entry (id, layer_id, name, category_id, description, notes, usage_mode, operation, redefines_id, difference_notes, evidence) VALUES (400095, 400002, '=', 4, 'Equal: relational sign, gives -1 (true) or 0 (false).', 'The three signs combine in any order.', 'BOTH', 'REPLACE', 400039, 'Works in any expression and gives -1 or 0; also compares strings (1.0: only in IF).', 'INFERRED');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (430202, 'entry', 400095, 400006, NULL, NULL);
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence) VALUES (400101, 400095, 1, 'Numbers', NULL, NULL, 400002, -1, 0, 4, 'LEFT', 6, 'INFERRED');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (430203, 'syntax_form', 400101, 400006, NULL, NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (400140, 400101, 'left', 'NONE', NULL, NULL, 'Left operand.', 'INFERRED');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (400141, 400101, 'right', 'NONE', NULL, NULL, 'Right operand.', 'INFERRED');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (4000515, 400101, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (4000516, 400101, 4000515, 1, 'PARAMETER', 0, NULL, 400140, 400004);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (4000517, 400101, 4000515, 2, 'KEYWORD', 0, NULL, 400087);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (4000518, 400101, 4000515, 3, 'PARAMETER', 0, NULL, 400141, 400004);
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 400101, id, 'FULL', NULL, 'INFERRED' FROM action WHERE code = 'OP_EQ';
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 400101, id, 'PARTIAL', 'Combined with another sign', 'INFERRED' FROM action WHERE code = 'OP_LE';
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 400101, id, 'PARTIAL', 'Combined with another sign', 'INFERRED' FROM action WHERE code = 'OP_GE';
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence) VALUES (400102, 400095, 2, 'Strings', NULL, NULL, 400002, -1, 0, 4, 'LEFT', 6, 'INFERRED');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (430204, 'syntax_form', 400102, 400006, NULL, NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (400142, 400102, 'left', 'NONE', NULL, NULL, 'Left operand.', 'INFERRED');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (400143, 400102, 'right', 'NONE', NULL, NULL, 'Right operand.', 'INFERRED');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (4000519, 400102, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (4000520, 400102, 4000519, 1, 'PARAMETER', 0, NULL, 400142, 400013);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (4000521, 400102, 4000519, 2, 'KEYWORD', 0, NULL, 400087);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (4000522, 400102, 4000519, 3, 'PARAMETER', 0, NULL, 400143, 400013);
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 400102, id, 'FULL', NULL, 'INFERRED' FROM action WHERE code = 'OP_STR_EQ';
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 400102, id, 'PARTIAL', 'Combined with another sign', 'INFERRED' FROM action WHERE code = 'OP_STR_LE';
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 400102, id, 'PARTIAL', 'Combined with another sign', 'INFERRED' FROM action WHERE code = 'OP_STR_GE';
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, evidence, verified) VALUES (400095, 400101, 1, 'Equal as a value', 'Equal as a value.', 'PRINT 4=4', '-1 ', 'INFERRED', 0);
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, evidence, verified) VALUES (400095, 400102, 2, 'Equal strings', 'Equal strings.', 'PRINT "AB"="AB"', '-1 ', 'INFERRED', 0);

-- >
INSERT INTO entry (id, layer_id, name, category_id, description, notes, usage_mode, operation, redefines_id, difference_notes, evidence) VALUES (400096, 400002, '>', 4, 'Greater than: relational sign, gives -1 (true) or 0 (false).', 'The three signs combine in any order.', 'BOTH', 'REPLACE', 400040, 'Works in any expression and gives -1 or 0; also compares strings (1.0: only in IF).', 'INFERRED');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (430205, 'entry', 400096, 400006, NULL, NULL);
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence) VALUES (400103, 400096, 1, 'Numbers', NULL, NULL, 400002, -1, 0, 4, 'LEFT', 6, 'INFERRED');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (430206, 'syntax_form', 400103, 400006, NULL, NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (400144, 400103, 'left', 'NONE', NULL, NULL, 'Left operand.', 'INFERRED');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (400145, 400103, 'right', 'NONE', NULL, NULL, 'Right operand.', 'INFERRED');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (4000523, 400103, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (4000524, 400103, 4000523, 1, 'PARAMETER', 0, NULL, 400144, 400004);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (4000525, 400103, 4000523, 2, 'KEYWORD', 0, NULL, 400086);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (4000526, 400103, 4000523, 3, 'PARAMETER', 0, NULL, 400145, 400004);
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 400103, id, 'FULL', NULL, 'INFERRED' FROM action WHERE code = 'OP_GT';
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 400103, id, 'PARTIAL', 'Combined with another sign', 'INFERRED' FROM action WHERE code = 'OP_GE';
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 400103, id, 'PARTIAL', 'Combined with another sign', 'INFERRED' FROM action WHERE code = 'OP_NE';
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence) VALUES (400104, 400096, 2, 'Strings', NULL, NULL, 400002, -1, 0, 4, 'LEFT', 6, 'INFERRED');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (430207, 'syntax_form', 400104, 400006, NULL, NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (400146, 400104, 'left', 'NONE', NULL, NULL, 'Left operand.', 'INFERRED');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (400147, 400104, 'right', 'NONE', NULL, NULL, 'Right operand.', 'INFERRED');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (4000527, 400104, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (4000528, 400104, 4000527, 1, 'PARAMETER', 0, NULL, 400146, 400013);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (4000529, 400104, 4000527, 2, 'KEYWORD', 0, NULL, 400086);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (4000530, 400104, 4000527, 3, 'PARAMETER', 0, NULL, 400147, 400013);
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 400104, id, 'FULL', NULL, 'INFERRED' FROM action WHERE code = 'OP_STR_GT';
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 400104, id, 'PARTIAL', 'Combined with another sign', 'INFERRED' FROM action WHERE code = 'OP_STR_GE';
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 400104, id, 'PARTIAL', 'Combined with another sign', 'INFERRED' FROM action WHERE code = 'OP_STR_NE';
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, evidence, verified) VALUES (400096, 400103, 1, 'Greater than as a value', 'Greater than as a value.', 'PRINT 5>2', '-1 ', 'INFERRED', 0);
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, evidence, verified) VALUES (400096, 400104, 2, 'Greater string', 'Greater string.', 'PRINT "B">"A"', '-1 ', 'INFERRED', 0);

INSERT INTO block_structure (id, layer_id, code, name, kind_id, description, operation, redefines_id, evidence) VALUES (407003, 400002, 'FOR_NEXT', 'FOR...NEXT loop', (SELECT id FROM control_structure_kind WHERE code = 'FOR'), 'Counted loop with a control variable.', 'REPLACE', 407001, 'INFERRED');
INSERT INTO block_structure_part (id, structure_id, position, role, entry_id, form_id, optional, repeatable, evidence) VALUES (407105, 407003, 1, 'OPEN', 400055, NULL, 0, 0, 'INFERRED');
INSERT INTO block_structure_part (id, structure_id, position, role, entry_id, form_id, optional, repeatable, evidence) VALUES (407106, 407003, 2, 'CLOSE', 400056, NULL, 0, 0, 'INFERRED');
INSERT INTO block_structure (id, layer_id, code, name, kind_id, description, operation, redefines_id, evidence) VALUES (407004, 400002, 'GOSUB_RETURN', 'GOSUB...RETURN subroutine call', (SELECT id FROM control_structure_kind WHERE code = 'GOSUB'), 'Subroutine call: jumps to a routine and comes back after the call.', 'REPLACE', 407002, 'INFERRED');
INSERT INTO block_structure_part (id, structure_id, position, role, entry_id, form_id, optional, repeatable, evidence) VALUES (407107, 407004, 1, 'OPEN', 400010, NULL, 0, 0, 'INFERRED');
INSERT INTO block_structure_part (id, structure_id, position, role, entry_id, form_id, optional, repeatable, evidence) VALUES (407108, 407004, 1, 'OPEN', 400054, NULL, 0, 0, 'INFERRED');
INSERT INTO block_structure_part (id, structure_id, position, role, entry_id, form_id, optional, repeatable, evidence) VALUES (407109, 407004, 2, 'CLOSE', 400052, NULL, 0, 0, 'INFERRED');

INSERT INTO open_question (layer_id, position, question) VALUES (400002, 1, 'Whether FNA and the numeric variable A share the same slot (the ORI 80H at 0C42H seems to be lost): test on an emulator.');
INSERT INTO open_question (layer_id, position, question) VALUES (400002, 2, 'Which revision of the 88-SIO matches each setting of bit 6 of the front-panel switches at cold start.');
INSERT INTO open_question (layer_id, position, question) VALUES (400002, 3, 'The 4K version of 2.0 has no known tape: not entered.');
INSERT INTO reference (entry_id, related_entry_id, kind) VALUES (400061, 400085, 'SEE_ALSO');
INSERT INTO reference (entry_id, related_entry_id, kind) VALUES (400047, 400046, 'SEE_ALSO');
INSERT INTO reference (entry_id, related_entry_id, kind) VALUES (400076, 400062, 'SEE_ALSO');
INSERT INTO reference (entry_id, related_entry_id, kind) VALUES (400075, 400063, 'SEE_ALSO');
INSERT INTO reference (entry_id, related_entry_id, kind) VALUES (400082, 400084, 'SEE_ALSO');
INSERT INTO reference (entry_id, related_entry_id, kind) VALUES (400080, 400081, 'SEE_ALSO');

INSERT INTO fact_source (id, table_name, row_key, source_id) VALUES (408000, 'machine_dialect', '400001/400001', 400002);
INSERT INTO fact_source (id, table_name, row_key, source_id) VALUES (408001, 'machine_dialect', '400001/400002', 400007);
INSERT INTO test_limit (id, machine_id, area, ceiling, reason, evidence, verified) VALUES (408200, 400001, 'Editor', 'INFERRED', 'The runs of the reference emulator (Open SIMH AltairZ80) did not cover the editor codes of BASIC 1.0, so an editor fact of 1.0 cannot be shown by a test yet.', 'INFERRED', 0);
COMMIT;

-- AFTER_LINEAGE
PRAGMA foreign_keys = ON;
BEGIN;
INSERT INTO layer_party (layer_id, party_id, role, position, notes) SELECT 400001, id, 'PRODUCER', 1, 'Written as Micro-Soft at the time.' FROM party WHERE code = 'O_MICROSOFT';
INSERT INTO layer_party (layer_id, party_id, role, position, notes) SELECT 400002, id, 'PRODUCER', 1, 'Written as Micro-Soft at the time.' FROM party WHERE code = 'O_MICROSOFT';
INSERT INTO layer_party (layer_id, party_id, role, position, notes) SELECT 400002, id, 'DEVELOPER', 1, 'Named in the copyright text of the 8K 2.0 [6].' FROM party WHERE code = 'P_BILL_GATES';
INSERT INTO layer_party (layer_id, party_id, role, position, notes) SELECT 400002, id, 'DEVELOPER', 2, 'Named in the copyright text of the 8K 2.0 [6].' FROM party WHERE code = 'P_PAUL_ALLEN';
INSERT INTO layer_party (layer_id, party_id, role, position, notes) SELECT 400002, id, 'DEVELOPER', 3, 'Named in the copyright text of the 8K 2.0 [6].' FROM party WHERE code = 'P_MONTE_DAVIDOFF';
COMMIT;
