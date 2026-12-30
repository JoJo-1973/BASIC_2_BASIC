-- =====================================================================
--  BASIC 2 BASIC - Dartmouth BASIC, editions 1 to 4
--  GENERATED FILE from data/dartmouth.py: edit that file and regenerate.
-- =====================================================================

PRAGMA foreign_keys = ON;
BEGIN;

INSERT INTO machine (id, code, name, manufacturer, year, test_means, cpu, char_encoding, notes, video_kind, video_graphics, video_provided, evidence) VALUES (200001, 'GE225', 'General Electric GE-225', 'General Electric', NULL, 'EMULATOR', 'GE-225 (20-bit words)', 'ASCII', 'With a Datanet-30 communications computer handling the Teletype terminals (Model 33 and 35), the first Dartmouth Time-Sharing System: the first BASIC programs ran on it on 1 May 1964. Replaced by the faster GE-235 around June 1964. [5]', 'TELEPRINTER', 'TEXT_ONLY', 'EXPANSION', 'MANUAL');
INSERT INTO machine (id, code, name, manufacturer, year, test_means, cpu, char_encoding, notes, video_kind, video_graphics, video_provided, evidence) VALUES (200002, 'GE235', 'General Electric GE-235', 'General Electric', NULL, 'EMULATOR', 'GE-235 (20-bit words: three 6-bit characters)', 'ASCII', 'The faster GE-225, with the Datanet-30: the Dartmouth Time-Sharing System from mid-1964 to 1967 (Phase I). Floating point of about 30 bits of mantissa (nine to ten digits), binary exponent from -256 to 255. [6] The DTSS-Win simulator [8] emulates this machine. GE sold the GE-235 with the Datanet-30 as the GE-265, with a copy of the Dartmouth system, from early 1965 [9].', 'TELEPRINTER', 'TEXT_ONLY', 'EXPANSION', 'MANUAL');
INSERT INTO machine (id, code, name, manufacturer, year, test_means, cpu, char_encoding, notes, video_kind, video_graphics, video_provided, evidence) VALUES (200003, 'GE635', 'General Electric GE-635', 'General Electric', NULL, 'EMULATOR', 'GE-635 (36-bit words)', 'ASCII', 'Installed at Dartmouth in late 1966 and early 1967; GE''s Phase I operating system ran on it from September 1967. Dartmouth wrote the compilers: the 4th edition, first an experimental version of spring 1967, was the BASIC of this machine [9]. The 3rd edition stayed on the GE-235.', 'TELEPRINTER', 'TEXT_ONLY', 'EXPANSION', 'MANUAL');
INSERT INTO test_limit (id, machine_id, table_name, ceiling, evidence, reason) VALUES (285001, 200002, 'memory_area', 'MANUAL', 'INFERRED', 'DTSS-Win runs the Dartmouth BASIC dialect; it does not show hardware facts of the GE-235 such as the word format or the timing of the instructions.');
INSERT INTO test_limit (id, machine_id, table_name, ceiling, evidence, reason) VALUES (285002, 200002, 'memory_pointer', 'MANUAL', 'INFERRED', 'DTSS-Win runs the Dartmouth BASIC dialect; it does not show hardware facts of the GE-235 such as the word format or the timing of the instructions.');
INSERT INTO test_limit (id, machine_id, table_name, ceiling, evidence, reason) VALUES (285003, 200002, 'device_code', 'MANUAL', 'INFERRED', 'DTSS-Win runs the Dartmouth BASIC dialect; it does not show hardware facts of the GE-235 such as the word format or the timing of the instructions.');
INSERT INTO machine_peripheral (machine_id, kind, provided, notes, evidence) VALUES (200002, 'PRINTER', 'EXPANSION', 'High-speed printer: the output of Card BASIC, the batch version run from punched cards [2] p. 50. The Teletype terminals are the video of the machine, not a peripheral. Disk, paper tape and card reader: not checked.', 'MANUAL');
INSERT INTO layer (id, code, name, kind, year, notes, control_name_fallback) VALUES (200001, 'DARTMOUTH_1ED_core', 'Dartmouth BASIC, 1st edition', 'CORE', 1964, 'May 1964 [1]: the first edition; Part II (arrays, GOSUB, DIM, REM) is taken from [2].', 'ASCII_ABBREVIATION');
INSERT INTO layer (id, code, name, kind, year, notes, control_name_fallback) VALUES (200002, 'DARTMOUTH_2ED_layer', 'Dartmouth BASIC, 2nd edition', 'LAYER', 1964, 'October 1964 [2]: STOP, the semicolon in PRINT, subscripts from 0.', 'ASCII_ABBREVIATION');
INSERT INTO layer (id, code, name, kind, year, notes, control_name_fallback) VALUES (200003, 'DARTMOUTH_3ED_layer', 'Dartmouth BASIC, 3rd edition', 'LAYER', 1966, '1966 [3]: INPUT, RESTORE, MAT, SGN, INT as floor, nested GOSUB.', 'ASCII_ABBREVIATION');
INSERT INTO layer (id, code, name, kind, year, notes, control_name_fallback) VALUES (200004, 'DARTMOUTH_4ED_layer', 'Dartmouth BASIC, 4th edition', 'LAYER', 1968, 'January 1968 [4]: strings, ON...GO TO, TAB, CHANGE, multi-line DEF, MAT INPUT.', 'ASCII_ABBREVIATION');
INSERT INTO layer (id, code, name, kind, year, notes, control_name_fallback) VALUES (200005, 'DARTMOUTH_CARD_layer', 'Card BASIC', 'LAYER', 1964, 'October 1964: the 2nd edition run from punched cards, output on the printer. [2] ch. IV', 'ASCII_ABBREVIATION');
INSERT INTO dialect (id, code, description, name, version, author, year, notes) VALUES (200001, 'DARTMOUTH_BASIC_1', 'The original Dartmouth BASIC of May 1964, compiled and run from Teletype terminals on the Dartmouth Time-Sharing System of the GE-225. It works on numbers only.', 'Dartmouth BASIC', '1st Edition', 'John G. Kemeny, Thomas E. Kurtz', 1964, 'The original BASIC, compiled (compile and go) on the Dartmouth Time-Sharing System and used from Teletype terminals. Only numbers: strings can be printed as labels, not stored.');
INSERT INTO dialect_layer (dialect_id, layer_id, position) VALUES (200001, 200001, 1);
INSERT INTO machine_dialect (machine_id, dialect_id, medium, is_default, notes, evidence) VALUES (200001, 200001, 'OTHER', 1, 'Compiler on the time-sharing system.', 'MANUAL');
INSERT INTO machine_dialect (machine_id, dialect_id, medium, is_default, notes, evidence) VALUES (200002, 200001, 'OTHER', 0, 'Compiler on the time-sharing system.', 'MANUAL');
INSERT INTO dialect (id, code, description, name, version, author, year, notes) VALUES (200002, 'DARTMOUTH_BASIC_2', 'The October 1964 revision of Dartmouth BASIC, running on the GE-235 time-sharing system. It is still numbers-only and is described in the same manual as Card BASIC.', 'Dartmouth BASIC', '2nd Edition', 'John G. Kemeny, Thomas E. Kurtz', 1964, 'The October 1964 version. The same manual describes Card BASIC (batch, with MAT), entered as its own dialect.');
INSERT INTO dialect_layer (dialect_id, layer_id, position) VALUES (200002, 200001, 1);
INSERT INTO dialect_layer (dialect_id, layer_id, position) VALUES (200002, 200002, 2);
INSERT INTO machine_dialect (machine_id, dialect_id, medium, is_default, notes, evidence) VALUES (200002, 200002, 'OTHER', 1, 'Compiler on the time-sharing system.', 'MANUAL');
INSERT INTO dialect (id, code, description, name, version, author, year, notes) VALUES (200003, 'DARTMOUTH_BASIC_3', 'The 1966 Dartmouth BASIC, the first version called an edition, running on the GE-235. Its INPUT statement makes programs interactive.', 'Dartmouth BASIC', '3rd Edition', 'John G. Kemeny, Thomas E. Kurtz', 1966, 'The first version called an "edition"; INPUT makes programs interactive. GE-235 only: Dartmouth stopped developing it in 1965, knowing it would move to the GE-635, and it stayed in use until autumn 1967 [9].');
INSERT INTO dialect_layer (dialect_id, layer_id, position) VALUES (200003, 200001, 1);
INSERT INTO dialect_layer (dialect_id, layer_id, position) VALUES (200003, 200002, 2);
INSERT INTO dialect_layer (dialect_id, layer_id, position) VALUES (200003, 200003, 3);
INSERT INTO machine_dialect (machine_id, dialect_id, medium, is_default, notes, evidence) VALUES (200002, 200003, 'OTHER', 1, 'Compiler on the time-sharing system.', 'MANUAL');
INSERT INTO dialect (id, code, description, name, version, author, year, notes) VALUES (200004, 'DARTMOUTH_BASIC_4', 'The January 1968 Dartmouth BASIC for the GE-635, the version most later BASICs descend from. It adds string variables, ON...GO TO, TAB and RANDOMIZE.', 'Dartmouth BASIC', '4th Edition', 'Dartmouth College', 1968, 'The version most later BASICs descend from: string variables, ON...GO TO, TAB, RANDOMIZE.');
INSERT INTO dialect_layer (dialect_id, layer_id, position) VALUES (200004, 200001, 1);
INSERT INTO dialect_layer (dialect_id, layer_id, position) VALUES (200004, 200002, 2);
INSERT INTO dialect_layer (dialect_id, layer_id, position) VALUES (200004, 200003, 3);
INSERT INTO dialect_layer (dialect_id, layer_id, position) VALUES (200004, 200004, 4);
INSERT INTO machine_dialect (machine_id, dialect_id, medium, is_default, notes, evidence) VALUES (200003, 200004, 'OTHER', 1, 'Compiler on the time-sharing system.', 'MANUAL');
INSERT INTO dialect (id, code, description, name, version, author, year, notes) VALUES (200005, 'DARTMOUTH_CARD_BASIC', 'A parallel version of the 2nd edition for decks of punched cards on the GE-235, released in October 1964. It prints on the high-speed printer and adds matrix statements.', 'Dartmouth Card BASIC', NULL, 'John G. Kemeny, Thomas E. Kurtz', 1964, 'Released in October 1964. A parallel version of the 2nd edition for decks of punched cards: longer programs, no limit on the data, faster output on the high-speed printer, matrix statements [2] p. 50.');
INSERT INTO dialect_layer (dialect_id, layer_id, position) VALUES (200005, 200001, 1);
INSERT INTO dialect_layer (dialect_id, layer_id, position) VALUES (200005, 200002, 2);
INSERT INTO dialect_layer (dialect_id, layer_id, position) VALUES (200005, 200005, 3);
INSERT INTO machine_dialect (machine_id, dialect_id, medium, is_default, notes, evidence) VALUES (200002, 200005, 'OTHER', 1, 'Compiler on the time-sharing system.', 'MANUAL');
INSERT INTO machine_hardware_module (machine_id, hardware_module_id, connection, port, notes, evidence) VALUES (200001, 290001, 'PORT', 'Teletype line', 'The terminal of the time-sharing system.', 'MANUAL');
INSERT INTO table_status (table_kind_id, machine_id, status, notes) SELECT id, 200001, 'COMPLETE', '**Reconstruction**: the Teletype ASR-33 printed with a type cylinder, so there are no original bitmaps. The 64 glyphs (US print head, with the UK variant that has the pound sign in place of $) are rasterized from the TrueType font "TeleType ASR 33 UK" (© 2015 David Bonham), drawn from photographs of Teletype listings.' FROM table_kind WHERE code = 'GLYPHS';
INSERT INTO table_status (table_kind_id, machine_id, status, notes) SELECT id, 200001, 'COMPLETE', 'No screen: output on paper. These rows only link each printed code (32-95) to the glyph with the same number.' FROM table_kind WHERE code = 'SCREEN_CODES';
INSERT INTO table_status (table_kind_id, machine_id, status, notes) SELECT id, 200001, 'NOT_APPLICABLE', 'Output on paper.' FROM table_kind WHERE code = 'COLORS';
INSERT INTO table_status (table_kind_id, machine_id, status, notes) SELECT id, 200001, 'PARTIAL', 'The commands of the time-sharing system in May 1964 [1] pp. 16-18, the only ones the manual names.' FROM table_kind WHERE code = 'FIRMWARE_COMMANDS';
INSERT INTO machine_hardware_module (machine_id, hardware_module_id, connection, port, notes, evidence) VALUES (200002, 290001, 'PORT', 'Teletype line', 'The terminal of the time-sharing system.', 'MANUAL');
INSERT INTO table_status (table_kind_id, machine_id, status, notes) SELECT id, 200002, 'COMPLETE', '**Reconstruction**: the Teletype ASR-33 printed with a type cylinder, so there are no original bitmaps. The 64 glyphs (US print head, with the UK variant that has the pound sign in place of $) are rasterized from the TrueType font "TeleType ASR 33 UK" (© 2015 David Bonham), drawn from photographs of Teletype listings.' FROM table_kind WHERE code = 'GLYPHS';
INSERT INTO table_status (table_kind_id, machine_id, status, notes) SELECT id, 200002, 'COMPLETE', 'No screen: output on paper. These rows only link each printed code (32-95) to the glyph with the same number.' FROM table_kind WHERE code = 'SCREEN_CODES';
INSERT INTO table_status (table_kind_id, machine_id, status, notes) SELECT id, 200002, 'NOT_APPLICABLE', 'Output on paper.' FROM table_kind WHERE code = 'COLORS';
INSERT INTO table_status (table_kind_id, machine_id, status, notes) SELECT id, 200002, 'PARTIAL', 'Two versions of the commands of the time-sharing system: October 1964 and 1965 (the GE manual and the Datanet-30 listing). Only the commands that BASIC uses are described; the others are named in the notes of the firmware. [2] pp. 17-21 [3] App. C [12]' FROM table_kind WHERE code = 'FIRMWARE_COMMANDS';
INSERT INTO machine_hardware_module (machine_id, hardware_module_id, connection, port, notes, evidence) VALUES (200003, 290001, 'PORT', 'Teletype line', 'The terminal of the time-sharing system.', 'MANUAL');
INSERT INTO table_status (table_kind_id, machine_id, status, notes) SELECT id, 200003, 'COMPLETE', '**Reconstruction**: the Teletype ASR-33 printed with a type cylinder, so there are no original bitmaps. The 64 glyphs (US print head, with the UK variant that has the pound sign in place of $) are rasterized from the TrueType font "TeleType ASR 33 UK" (© 2015 David Bonham), drawn from photographs of Teletype listings.' FROM table_kind WHERE code = 'GLYPHS';
INSERT INTO table_status (table_kind_id, machine_id, status, notes) SELECT id, 200003, 'COMPLETE', 'No screen: output on paper. These rows only link each printed code (32-95) to the glyph with the same number.' FROM table_kind WHERE code = 'SCREEN_CODES';
INSERT INTO table_status (table_kind_id, machine_id, status, notes) SELECT id, 200003, 'NOT_APPLICABLE', 'Output on paper.' FROM table_kind WHERE code = 'COLORS';
INSERT INTO table_status (table_kind_id, machine_id, status, notes) SELECT id, 200003, 'PARTIAL', 'The commands of the time-sharing system of the 4th edition: only those that BASIC uses; the others are named in the notes of the firmware. [4] App. A' FROM table_kind WHERE code = 'FIRMWARE_COMMANDS';
INSERT INTO source (id, title, author, publisher, year, kind, url, notes) VALUES (200001, 'BASIC Instruction Manual, May 1964 (First Draft)', 'John G. Kemeny, Thomas E. Kurtz', 'Dartmouth College Computation Center', 1964, 'MANUAL', 'https://www.dartmouth.edu/basicfifty/basicmanual_1964.pdf', 'The first manual, Part I "For beginners" only (pages 1-22): 9 statements besides END; Part II (four more statements, RND, INT, vectors and matrices) is not in the reprint. Facsimile published by T. E. Kurtz in 2000. Local copy: data/sources/dartmouth/basicmanual_1964.pdf (scan; the pages cited are the printed ones).');
INSERT INTO source (id, title, author, publisher, year, kind, url, notes) VALUES (200002, 'BASIC (1 October 1964)', 'John G. Kemeny, Thomas E. Kurtz', 'Dartmouth College Computation Center', 1964, 'MANUAL', 'https://bitsavers.org/pdf/dartmouth/dtss/196410_BASIC.pdf', 'The 2nd edition manual, 57 pages: 15 statements, error stops (appendix A), limitations (appendix B); chapter IV describes Card BASIC with MAT.');
INSERT INTO source (id, title, author, publisher, year, kind, url, notes) VALUES (200003, 'BASIC Language Reference Manual (June 1965, rev. January 1967)', 'General Electric', 'General Electric Information Service Department', 1967, 'MANUAL', 'https://ftp.mirrorservice.org/sites/www.bitsavers.org/pdf/ge/MarkI_Timesharing/202026A_BASIC_Language_Reference_Manual_Jan1967.pdf', 'Dartmouth''s BASIC on the GE-235 as sold by GE (publication IPC-202026A). Used for the 3rd edition, whose Dartmouth manual is not available: INPUT, RESTORE, MAT, INT as floor, run-time error messages, limitations.');
INSERT INTO source (id, title, author, publisher, year, kind, url, notes) VALUES (200004, 'BASIC, 4th Edition (January 1968)', 'Dartmouth College', 'Dartmouth Publications', 1968, 'MANUAL', 'https://archive.org/stream/bitsavers_dartmouthB_3679804/BASIC_4th_Edition_Jan68_djvu.txt', 'GE-635 version. Read in the text version; local copy of the scan: data/sources/dartmouth/BASIC_4th_Edition_Jan68.pdf.');
INSERT INTO source (id, title, author, publisher, year, kind, url, notes) VALUES (200005, 'Dartmouth BASIC', 'Wikipedia contributors', 'Wikipedia', NULL, 'WEB', 'https://en.wikipedia.org/wiki/Dartmouth_BASIC', 'History of the editions: what each one added.');
INSERT INTO source (id, title, author, publisher, year, kind, url, notes) VALUES (200006, 'Dartmouth BASIC: summary of language and commands', 'Thomas E. Kurtz', 'Dartmouth College', 2005, 'WEB', 'https://www.dartmouth.edu/basicfifty/commands.html', 'Summary of the original BASIC as run by the DTSS simulator: 15 statements, precision of the GE-225/235, unary minus before the power.');
INSERT INTO source (id, title, author, publisher, year, kind, url, notes) VALUES (200007, 'Dartmouth BASIC compiler listings (BA-1, BA-2, BA-3)', 'transcribed by Thomas E. Kurtz', NULL, 1965, 'WEB', 'https://dtss.dartmouth.edu/proofed/BASIC/', 'GE-235 assembly source headed "telebasic rev. 1, basic and teach combined, 8 feb 65": between the 2nd and the 3rd edition (it already has INPUT). Local copy: data/sources/dartmouth/BA-1.txt, BA-2.txt, BA-3.txt (the "Page" numbers cited are those of the transcription). Scan of the printed listing: data/sources/dartmouth/BASIC Compiler.pdf (134 pages, from https://dtss.dartmouth.edu/scans/BASIC/; PDF page = listing page + 6, e.g. table s2 on PDF pages 125-126) and Basic_Rescans.pdf (4 pages). In the lineage tree (taxonomy chat, 2026-12-01) this compiler is the node "Telebasic rev. 1" (code DARTMOUTH_TELEBASIC_REV_1, level VERSION, between the 2nd and the 3rd edition, placement inferred from functions and date, reservation 21: Kurtz says work on the 3rd edition stopped in 1965, so it may be an unfinished state of the 3rd edition rather than its ancestor). The TEACH difference is only a note, not a separate node. No dialect row exists for it in this database.');
INSERT INTO source (id, title, author, publisher, year, kind, url, notes) VALUES (200008, 'DTSS-Win simulator', 'Thomas E. Kurtz', 'Dartmouth College', 2007, 'WEB', 'https://dtss.dartmouth.edu/DTSS-Win.zip', 'True BASIC simulation of the GE-235 running the original BASIC compiler (BASICCOMPILER.TRU, machine code) and Algol. DTSS.EXE is the True BASIC Gold 5.5 runtime with the compiled program of the simulator as an overlay (checked on 2026-12-01). Local copy kept by the editor. The compiler is the original; the commands (OLD, NEW, SAVE...) are those of a shell of its own, described in [13] and tested on 2026-11-30.');
INSERT INTO source (id, title, author, publisher, year, kind, url, notes) VALUES (200009, 'BASIC (in History of Programming Languages, ed. R. L. Wexelblat)', 'Thomas E. Kurtz', 'Academic Press', 1981, 'BOOK', 'https://doi.org/10.1145/800025.1198404', 'Kurtz''s paper for the ACM HOPL conference of 1978, pp. 515-537: the design of each edition from the 1st to the 6th. It quotes the complete 1st edition manual (June 1964, with Part II: pages 25, 31, 37, 39), the 3rd edition manual (1966) and its Supplement (1967). Local copy: data/sources/dartmouth/Kurtz.pdf.');
INSERT INTO source (id, title, author, publisher, year, kind, url, notes) VALUES (200010, 'Teletype Model 33', 'Wikipedia contributors', 'Wikipedia', NULL, 'WEB', 'https://en.wikipedia.org/wiki/Teletype_Model_33', 'Typewheel of 64 characters; the keyboard sends 7-bit ASCII but only its upper-case subset: no lower case, no ` { | } ~.');
INSERT INTO source (id, title, author, publisher, year, kind, url, notes) VALUES (200011, '33 Keyboard: general description and principles of operation (Section 574-121-100TC, issue 4, June 1974)', NULL, 'Teletype Corporation', 1974, 'MANUAL', NULL, 'Local copy: data/sources/dartmouth/574-121-100TC - Keyboard Operation.pdf. Figure 3 (the application of ASCII to the keyboard: SHIFT and CTRL characters, lockouts, notes 1-7), 5.21-5.28 (how SHIFT and CTRL change the code elements), figure 12 (typical keyboard). Read by the database chat. The Model 33 typewheel chart (data/sources/dartmouth/33-typewheel-chart_orig.jpg) gives the printing characters.');
INSERT INTO source (id, title, author, publisher, year, kind, url, notes) VALUES (200016, 'Photograph of an ASR-33 with an ALT MODE keyboard (Tymshare terminal, for sale)', NULL, NULL, NULL, 'IMAGE', NULL, 'Local copy: data/sources/dartmouth/ASR-33_ALT_MODE.jpg (undated; provenance not recorded, added by the user 2026-12-24). The caps show ALT MODE, WRU (E), TAPE (R), TAPE struck through (T), TAB (I), X OFF (S), EOT (D), RU (F), BELL (G), VT (K), FORM (L), LINE FEED, RE-TURN, RUB OUT; Q has no legend; keys HERE IS, REPT and BREAK are present. Where a photograph and a diagram differ the photograph wins (user rule 2026-12-24).');
INSERT INTO source (id, title, author, publisher, year, kind, url, notes) VALUES (200018, 'USA Standard Code for Information Interchange, USAS X3.4-1968', NULL, 'United States of America Standards Institute', 1968, 'MANUAL', NULL, 'Local copy: data/sources/dartmouth/ASCII_X3.4-1968.pdf (approved October 10, 1968; supplied by the user 2026-12-27; copyright of the USASI, never published). Section 4.1, legend p. 7: the names of the control characters NUL to US and DEL, used for the later ASR-33 (keyboard with ESC).');
INSERT INTO source (id, title, author, publisher, year, kind, url, notes) VALUES (200017, 'American Standard Code for Information Interchange, ASA X3.4-1963', NULL, 'American Standards Association', 1963, 'MANUAL', NULL, 'Local copy: data/sources/dartmouth/ASCII_X3.4-1963.pdf (approved June 17, 1963; supplied by the user 2026-12-27; copyright of the ASA, never published). Code table p. 5, legend pp. 5-6: the names of the control codes (NULL, SOM, EOA, EOM, EOT, WRU, RU, BELL, FE0, HT/SK, LF, VTAB, FF, CR, SO, SI, DC0-DC4, ERR, SYNC, LEM, S0-S7, ACK, ESC, DEL) and the "unassigned control" at code 125, which the ALT MODE key of the Teletype sends.');
INSERT INTO source (id, title, author, publisher, year, kind, url, notes) VALUES (200015, 'Teletype Bulletin 273B, Model 32 and Model 33 (January 1963, Change 1)', NULL, NULL, 1963, 'MANUAL', NULL, 'Local copy: data/sources/dartmouth/273bmod32-33jan63.pdf (no text layer; read as an image). Paragraph 7-5.c.(5), figure 7-12 "Keyboard Arrangement - Model 33", page 7-12 (page 248 of the pdf): the first key of the Q row is ALT MODE, where the keyboard of 1974 [SRC_TTYKB] has ESC. Found by the user, read by the database chat (Altair and Dartmouth).');
INSERT INTO source (id, title, author, publisher, year, kind, url, notes) VALUES (200012, 'Dartmouth Time-Sharing System, Datanet-30 executive program (updated 5 October 1965)', 'Michael D. Busch', 'Dartmouth College', 1965, 'LISTING', 'https://dtss.dartmouth.edu/proofed/D-30%20Exec.txt', 'Assembly listing of the program of the Datanet-30, the communications computer of the GE-235 that read the Teletype lines and recognized the commands ("Phase four: forty Teletypes"). Local copy: data/sources/dartmouth/D-30 Exec.txt (the line numbers cited are those of the file). Used for the firmware of the GE-235: what it states is deduced from the code.');
INSERT INTO source (id, title, author, publisher, year, kind, url, notes) VALUES (200013, 'DTSS Commands: the Original-Original Version', 'Thomas E. Kurtz', 'Dartmouth College', 2007, 'WEB', 'https://dtss.dartmouth.edu/DTSS-Win.zip', 'Three-page guide to the commands of the DTSS-Win simulator [8] (HELLO, NEW, OLD, SAVE, REPLACE, RENAME, CAT, LIST, RUN, TEST, STOP, UNSAVE, SYSTEM, BYE, GOODBYE, SPEED), the program library (names ending in ***) and the TEACH system. It describes the simulator, not the firmware of the 1960s. Local copy: data/sources/dartmouth/DTSS-Win_Commands.pdf (the file that comes with DTSS-Win).');
INSERT INTO source (id, title, author, publisher, year, kind, url, notes) VALUES (200014, 'GE-235 Central Processor Reference Manual (CPB-374, March 1964)', NULL, 'General Electric', 1964, 'MANUAL', NULL, 'Scan of 350 pages. Appendix E-1 (PDF page 317) lists the characters of the GE-235 with their Hollerith punches and their BCD codes in memory (octal). Local copy: data/sources/dartmouth/235 CPU Reference.pdf.');
INSERT INTO key_position_evidence (machine_id, evidence, notes) VALUES (200001, 'DIAGRAM', 'A typical alphanumeric keyboard of the Teletype 33: the drawing of four rows and the space bar (layout_x, layout_y, layout_width, units of one key, quarter steps), measured on the centres of the key circles; approximate. The caps and the keys HERE IS, REPT and BREAK of the ALT MODE keyboard are read on a photograph (data/sources/dartmouth/ASR-33_ALT_MODE.jpg), the positions of the keys are those of the diagram. Dartmouth uses the keyboard of 1963: ALT MODE in place of ESC. [15] Fig. 7-12 The other keys are those of the figure of 1974, which the 1963 photo of the keyboard shows in the same places (Altair, 2026-12-22).');
INSERT INTO fact_source (id, table_name, row_key, source_id, page, location) VALUES (280000, 'key_position_evidence', '200001', 200011, '12', 'Fig. 12');
INSERT INTO key_position_evidence (machine_id, evidence, notes) VALUES (200002, 'DIAGRAM', 'A typical alphanumeric keyboard of the Teletype 33: the drawing of four rows and the space bar (layout_x, layout_y, layout_width, units of one key, quarter steps), measured on the centres of the key circles; approximate. The caps and the keys HERE IS, REPT and BREAK of the ALT MODE keyboard are read on a photograph (data/sources/dartmouth/ASR-33_ALT_MODE.jpg), the positions of the keys are those of the diagram. Dartmouth uses the keyboard of 1963: ALT MODE in place of ESC. [15] Fig. 7-12 The other keys are those of the figure of 1974, which the 1963 photo of the keyboard shows in the same places (Altair, 2026-12-22).');
INSERT INTO fact_source (id, table_name, row_key, source_id, page, location) VALUES (280001, 'key_position_evidence', '200002', 200011, '12', 'Fig. 12');
INSERT INTO key_position_evidence (machine_id, evidence, notes) VALUES (200003, 'DIAGRAM', 'A typical alphanumeric keyboard of the Teletype 33: the drawing of four rows and the space bar (layout_x, layout_y, layout_width, units of one key, quarter steps), measured on the centres of the key circles; approximate. The caps and the keys HERE IS, REPT and BREAK of the ALT MODE keyboard are read on a photograph (data/sources/dartmouth/ASR-33_ALT_MODE.jpg), the positions of the keys are those of the diagram. Dartmouth uses the keyboard of 1963: ALT MODE in place of ESC. [15] Fig. 7-12 The other keys are those of the figure of 1974, which the 1963 photo of the keyboard shows in the same places (Altair, 2026-12-22).');
INSERT INTO fact_source (id, table_name, row_key, source_id, page, location) VALUES (280002, 'key_position_evidence', '200003', 200011, '12', 'Fig. 12');
INSERT INTO fact_source (id, table_name, row_id, source_id) VALUES (260000, 'key_code', 203000, 200011);
INSERT INTO fact_source (id, table_name, row_id, source_id) VALUES (260001, 'key_code', 203001, 200011);
INSERT INTO fact_source (id, table_name, row_id, source_id) VALUES (260002, 'key_code', 203002, 200011);
INSERT INTO fact_source (id, table_name, row_id, source_id) VALUES (260003, 'key_code', 203003, 200011);
INSERT INTO fact_source (id, table_name, row_id, source_id) VALUES (260004, 'key_code', 203004, 200011);
INSERT INTO fact_source (id, table_name, row_id, source_id) VALUES (260005, 'key_code', 203005, 200011);
INSERT INTO fact_source (id, table_name, row_id, source_id) VALUES (260006, 'key_code', 203006, 200011);
INSERT INTO fact_source (id, table_name, row_id, source_id) VALUES (260007, 'key_code', 203007, 200011);
INSERT INTO fact_source (id, table_name, row_id, source_id) VALUES (260008, 'key_code', 203008, 200011);
INSERT INTO fact_source (id, table_name, row_id, source_id) VALUES (260009, 'key_code', 203009, 200011);
INSERT INTO fact_source (id, table_name, row_id, source_id) VALUES (260010, 'key_code', 203010, 200011);
INSERT INTO fact_source (id, table_name, row_id, source_id) VALUES (260011, 'key_code', 203011, 200011);
INSERT INTO fact_source (id, table_name, row_id, source_id) VALUES (260012, 'key_code', 203012, 200011);
INSERT INTO fact_source (id, table_name, row_id, source_id) VALUES (260013, 'key_code', 203013, 200011);
INSERT INTO fact_source (id, table_name, row_id, source_id) VALUES (260014, 'key_code', 203014, 200011);
INSERT INTO fact_source (id, table_name, row_id, source_id) VALUES (260015, 'key_code', 203015, 200011);
INSERT INTO fact_source (id, table_name, row_id, source_id) VALUES (260016, 'key_code', 203016, 200011);
INSERT INTO fact_source (id, table_name, row_id, source_id) VALUES (260017, 'key_code', 203017, 200011);
INSERT INTO fact_source (id, table_name, row_id, source_id) VALUES (260018, 'key_code', 203018, 200011);
INSERT INTO fact_source (id, table_name, row_id, source_id) VALUES (260019, 'key_code', 203019, 200011);
INSERT INTO fact_source (id, table_name, row_id, source_id) VALUES (260020, 'key_code', 203020, 200011);
INSERT INTO fact_source (id, table_name, row_id, source_id) VALUES (260021, 'key_code', 203021, 200011);
INSERT INTO fact_source (id, table_name, row_id, source_id) VALUES (260022, 'key_code', 203022, 200011);
INSERT INTO fact_source (id, table_name, row_id, source_id) VALUES (260023, 'key_code', 203023, 200011);
INSERT INTO fact_source (id, table_name, row_id, source_id) VALUES (260024, 'key_code', 203024, 200011);
INSERT INTO fact_source (id, table_name, row_id, source_id) VALUES (260025, 'key_code', 203025, 200011);
INSERT INTO fact_source (id, table_name, row_id, source_id) VALUES (260026, 'key_code', 203026, 200011);
INSERT INTO fact_source (id, table_name, row_id, source_id) VALUES (260027, 'key_code', 203027, 200011);
INSERT INTO fact_source (id, table_name, row_id, source_id) VALUES (260028, 'key_code', 203028, 200011);
INSERT INTO fact_source (id, table_name, row_id, source_id) VALUES (260029, 'key_code', 203029, 200011);
INSERT INTO fact_source (id, table_name, row_id, source_id) VALUES (260030, 'key_code', 203030, 200011);
INSERT INTO fact_source (id, table_name, row_id, source_id) VALUES (260031, 'key_code', 203031, 200011);
INSERT INTO fact_source (id, table_name, row_id, source_id) VALUES (260032, 'key_code', 203032, 200011);
INSERT INTO fact_source (id, table_name, row_id, source_id) VALUES (260033, 'key_code', 203033, 200011);
INSERT INTO fact_source (id, table_name, row_id, source_id) VALUES (260034, 'key_code', 203034, 200011);
INSERT INTO fact_source (id, table_name, row_id, source_id) VALUES (260035, 'key_code', 203035, 200011);
INSERT INTO fact_source (id, table_name, row_id, source_id) VALUES (260036, 'key_code', 203036, 200011);
INSERT INTO fact_source (id, table_name, row_id, source_id) VALUES (260037, 'key_code', 203037, 200011);
INSERT INTO fact_source (id, table_name, row_id, source_id) VALUES (260038, 'key_code', 203038, 200011);
INSERT INTO fact_source (id, table_name, row_id, source_id) VALUES (260039, 'key_code', 203039, 200011);
INSERT INTO fact_source (id, table_name, row_id, source_id) VALUES (260040, 'key_code', 203040, 200011);
INSERT INTO fact_source (id, table_name, row_id, source_id) VALUES (260041, 'key_code', 203041, 200011);
INSERT INTO fact_source (id, table_name, row_id, source_id) VALUES (260042, 'key_code', 203042, 200011);
INSERT INTO fact_source (id, table_name, row_id, source_id) VALUES (260043, 'key_code', 203043, 200011);
INSERT INTO fact_source (id, table_name, row_id, source_id) VALUES (260044, 'key_code', 203044, 200011);
INSERT INTO fact_source (id, table_name, row_id, source_id) VALUES (260045, 'key_code', 203045, 200011);
INSERT INTO fact_source (id, table_name, row_id, source_id) VALUES (260046, 'key_code', 203046, 200011);
INSERT INTO fact_source (id, table_name, row_id, source_id) VALUES (260047, 'key_code', 203047, 200011);
INSERT INTO fact_source (id, table_name, row_id, source_id) VALUES (260048, 'key_code', 203048, 200011);
INSERT INTO fact_source (id, table_name, row_id, source_id) VALUES (260049, 'key_code', 203049, 200011);
INSERT INTO fact_source (id, table_name, row_id, source_id) VALUES (260050, 'key_code', 203050, 200011);
INSERT INTO fact_source (id, table_name, row_id, source_id) VALUES (260051, 'key_code', 203051, 200011);
INSERT INTO fact_source (id, table_name, row_id, source_id) VALUES (260052, 'key_code', 203052, 200011);
INSERT INTO fact_source (id, table_name, row_id, source_id) VALUES (260053, 'key_code', 203053, 200011);
INSERT INTO fact_source (id, table_name, row_id, source_id) VALUES (260054, 'key_code', 203054, 200011);
INSERT INTO fact_source (id, table_name, row_id, source_id) VALUES (260055, 'key_code', 203055, 200011);
INSERT INTO fact_source (id, table_name, row_id, source_id) VALUES (260056, 'key_code', 203056, 200011);
INSERT INTO fact_source (id, table_name, row_id, source_id) VALUES (260057, 'key_code', 203057, 200011);
INSERT INTO fact_source (id, table_name, row_id, source_id) VALUES (260058, 'key_code', 203058, 200011);
INSERT INTO fact_source (id, table_name, row_id, source_id) VALUES (260059, 'key_code', 203059, 200011);
INSERT INTO fact_source (id, table_name, row_id, source_id) VALUES (260060, 'key_code', 203060, 200011);
INSERT INTO fact_source (id, table_name, row_id, source_id) VALUES (260061, 'key_code', 203061, 200011);
INSERT INTO fact_source (id, table_name, row_id, source_id) VALUES (260062, 'key_code', 203062, 200011);
INSERT INTO fact_source (id, table_name, row_id, source_id) VALUES (260063, 'key_code', 203063, 200011);
INSERT INTO fact_source (id, table_name, row_id, source_id) VALUES (260064, 'key_code', 203064, 200011);
INSERT INTO fact_source (id, table_name, row_id, source_id) VALUES (260065, 'key_code', 203065, 200011);
INSERT INTO fact_source (id, table_name, row_id, source_id) VALUES (260066, 'key_code', 203066, 200011);
INSERT INTO fact_source (id, table_name, row_id, source_id) VALUES (260067, 'key_code', 203067, 200011);
INSERT INTO fact_source (id, table_name, row_id, source_id) VALUES (260068, 'key_code', 203068, 200011);
INSERT INTO fact_source (id, table_name, row_id, source_id) VALUES (260069, 'key_code', 203069, 200011);
INSERT INTO fact_source (id, table_name, row_id, source_id) VALUES (260070, 'key_code', 203070, 200011);
INSERT INTO fact_source (id, table_name, row_id, source_id) VALUES (260071, 'key_code', 203071, 200011);
INSERT INTO fact_source (id, table_name, row_id, source_id) VALUES (260072, 'key_code', 203072, 200011);
INSERT INTO fact_source (id, table_name, row_id, source_id) VALUES (260073, 'key_code', 203073, 200011);
INSERT INTO fact_source (id, table_name, row_id, source_id) VALUES (260074, 'key_code', 203074, 200011);
INSERT INTO fact_source (id, table_name, row_id, source_id) VALUES (260075, 'key_code', 203075, 200011);
INSERT INTO fact_source (id, table_name, row_id, source_id) VALUES (260076, 'key_code', 203076, 200011);
INSERT INTO fact_source (id, table_name, row_id, source_id) VALUES (260077, 'key_code', 203077, 200011);
INSERT INTO fact_source (id, table_name, row_id, source_id) VALUES (260078, 'key_code', 203078, 200011);
INSERT INTO fact_source (id, table_name, row_id, source_id) VALUES (260079, 'key_code', 203079, 200011);
INSERT INTO fact_source (id, table_name, row_id, source_id) VALUES (260080, 'key_code', 203080, 200011);
INSERT INTO fact_source (id, table_name, row_id, source_id) VALUES (260081, 'key_code', 203081, 200011);
INSERT INTO fact_source (id, table_name, row_id, source_id) VALUES (260082, 'key_code', 203082, 200011);
INSERT INTO fact_source (id, table_name, row_id, source_id) VALUES (260083, 'key_code', 203083, 200011);
INSERT INTO fact_source (id, table_name, row_id, source_id) VALUES (260084, 'key_code', 203084, 200011);
INSERT INTO fact_source (id, table_name, row_id, source_id) VALUES (260085, 'key_code', 203085, 200011);
INSERT INTO fact_source (id, table_name, row_id, source_id) VALUES (260086, 'key_code', 203086, 200011);
INSERT INTO fact_source (id, table_name, row_id, source_id) VALUES (260087, 'key_code', 203087, 200011);
INSERT INTO fact_source (id, table_name, row_id, source_id) VALUES (260088, 'key_code', 203088, 200011);
INSERT INTO fact_source (id, table_name, row_id, source_id) VALUES (260089, 'key_code', 203089, 200011);
INSERT INTO fact_source (id, table_name, row_id, source_id) VALUES (260090, 'key_code', 203090, 200011);
INSERT INTO fact_source (id, table_name, row_id, source_id) VALUES (260091, 'key_code', 203091, 200011);
INSERT INTO fact_source (id, table_name, row_id, source_id) VALUES (260092, 'key_code', 203092, 200011);
INSERT INTO fact_source (id, table_name, row_id, source_id) VALUES (260093, 'key_code', 203093, 200011);
INSERT INTO fact_source (id, table_name, row_id, source_id) VALUES (260094, 'key_code', 203094, 200011);
INSERT INTO fact_source (id, table_name, row_id, source_id) VALUES (260095, 'key_code', 203095, 200011);
INSERT INTO fact_source (id, table_name, row_id, source_id) VALUES (260096, 'key_code', 203096, 200011);
INSERT INTO fact_source (id, table_name, row_id, source_id) VALUES (260097, 'key_code', 203097, 200011);
INSERT INTO fact_source (id, table_name, row_id, source_id) VALUES (260098, 'key_code', 203098, 200011);
INSERT INTO fact_source (id, table_name, row_id, source_id) VALUES (260099, 'key_code', 203099, 200011);
INSERT INTO fact_source (id, table_name, row_id, source_id) VALUES (260100, 'key_code', 203100, 200011);
INSERT INTO fact_source (id, table_name, row_id, source_id) VALUES (260101, 'key_code', 203101, 200011);
INSERT INTO fact_source (id, table_name, row_id, source_id) VALUES (260102, 'key_code', 203102, 200011);
INSERT INTO fact_source (id, table_name, row_id, source_id) VALUES (260103, 'key_code', 203103, 200011);
INSERT INTO fact_source (id, table_name, row_id, source_id) VALUES (260104, 'key_code', 203104, 200011);
INSERT INTO fact_source (id, table_name, row_id, source_id) VALUES (260105, 'key_code', 203105, 200011);
INSERT INTO fact_source (id, table_name, row_id, source_id) VALUES (260106, 'key_code', 203106, 200011);
INSERT INTO fact_source (id, table_name, row_id, source_id) VALUES (260107, 'key_code', 203107, 200011);
INSERT INTO fact_source (id, table_name, row_id, source_id) VALUES (260108, 'key_code', 203108, 200011);
INSERT INTO fact_source (id, table_name, row_id, source_id) VALUES (260109, 'key_code', 203109, 200011);
INSERT INTO fact_source (id, table_name, row_id, source_id) VALUES (260110, 'key_code', 203110, 200011);
INSERT INTO fact_source (id, table_name, row_id, source_id) VALUES (260111, 'key_code', 203111, 200011);
INSERT INTO firmware (id, machine_id, code, name, kind, rom_range, parse_mode, error_effect, prompt, input_buffer_size, overflow_effect, notes, evidence) VALUES (200001, 200001, 'DTSS_EXEC_MAY1964', 'Dartmouth Time-Sharing System (May 1964)', 'OPERATING_SYSTEM', NULL, 'WHOLE_LINE', NULL, 'READY. (at the end of the `HELLO` dialogue)', NULL, NULL, 'The time-sharing system that ran the first BASIC, as the manual of May 1964 describes it to the user [1] pp. 16-18. The commands are typed at the Teletype at the start of a line, without a line number, and followed by [[RETURN]]; a line that starts with a line number is a line of the program. The manual names only the five commands that a BASIC user needs; `HELLO` asks for the language system, so the system was not only for BASIC.', 'MANUAL');
INSERT INTO firmware_command (id, firmware_id, position, name, syntax, description, evidence) VALUES (200101, 200001, 1, 'Start a session', 'HELLO', 'Starts the dialogue in which the system asks for the user number, the problem name, the system and whether the program is new or old (the user''s answers after the dashes):

```dialogue
{{USER NO.--}}446425
{{PROBLEM NO.--}}M36-2
{{SYSTEM--}}BASIC
{{TYPE OR OLD--}}TYPE
{{READY.}}
```

The problem name has up to 6 letters, digits or symbols. TYPE starts a new program, `OLD` brings back a saved one. `HELLO` is typed only to start a new problem, not to correct a program.', 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280003, 'firmware_command', 200101, 200001, '16-18', NULL);
INSERT INTO firmware_command_action (firmware_command_id, action_id, coverage, notes, evidence) SELECT 200101, id, 'FULL', NULL, 'MANUAL' FROM action WHERE code = 'SESSION_START';
INSERT INTO firmware_command_action (firmware_command_id, action_id, coverage, notes, evidence) SELECT 200101, id, 'PARTIAL', 'The answer {{OLD}} to {{TYPE OR OLD}}', 'MANUAL' FROM action WHERE code = 'DISK_PROG_LOAD';
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, notes) VALUES (2050001, 200101, NULL, 1, 'SEQUENCE', NULL);
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, notes, text) VALUES (2050002, 200101, 2050001, 1, 'LITERAL', NULL, 'HELLO');
INSERT INTO firmware_command (id, firmware_id, position, name, syntax, description, evidence) VALUES (200102, 200001, 2, 'Run', 'RUN', 'Compiles and runs the program. The answers are preceded by the user number and the problem name, and followed by the time used, rounded to the second: {{TIME: 0 SECS.}} Errors found while compiling are printed instead of the answers.', 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280004, 'firmware_command', 200102, 200001, '17', NULL);
INSERT INTO firmware_command_action (firmware_command_id, action_id, coverage, notes, evidence) SELECT 200102, id, 'FULL', 'Compiles and runs', 'MANUAL' FROM action WHERE code = 'PROG_RUN';
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, notes) VALUES (2050003, 200102, NULL, 1, 'SEQUENCE', NULL);
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, notes, text) VALUES (2050004, 200102, 2050003, 1, 'LITERAL', NULL, 'RUN');
INSERT INTO firmware_command (id, firmware_id, position, name, syntax, description, evidence) VALUES (200103, 200001, 3, 'List', 'LIST', 'Types the current version of the program.', 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280005, 'firmware_command', 200103, 200001, '18', NULL);
INSERT INTO firmware_command_action (firmware_command_id, action_id, coverage, notes, evidence) SELECT 200103, id, 'FULL', NULL, 'MANUAL' FROM action WHERE code = 'PROG_LIST';
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, notes) VALUES (2050005, 200103, NULL, 1, 'SEQUENCE', NULL);
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, notes, text) VALUES (2050006, 200103, 2050005, 1, 'LITERAL', NULL, 'LIST');
INSERT INTO firmware_command (id, firmware_id, position, name, syntax, description, evidence) VALUES (200104, 200001, 4, 'Save', 'SAVE', 'Keeps the program on the disk, under its problem name. A saved program stays available for about a month; it is called back with `HELLO` and the answer {{OLD}}.', 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280006, 'firmware_command', 200104, 200001, '18', NULL);
INSERT INTO firmware_command_action (firmware_command_id, action_id, coverage, notes, evidence) SELECT 200104, id, 'FULL', 'On the disk of the time-sharing system', 'MANUAL' FROM action WHERE code = 'DISK_PROG_SAVE';
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, notes) VALUES (2050007, 200104, NULL, 1, 'SEQUENCE', NULL);
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, notes, text) VALUES (2050008, 200104, 2050007, 1, 'LITERAL', NULL, 'SAVE');
INSERT INTO firmware_command (id, firmware_id, position, name, syntax, description, evidence) VALUES (200105, 200001, 5, 'Stop', 'STOP', 'Stops whatever is going on, even while the Teletype is typing at full speed. The letters do not show until the typing has stopped, but the command works.', 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280007, 'firmware_command', 200105, 200001, '18', NULL);
INSERT INTO firmware_command_action (firmware_command_id, action_id, coverage, notes, evidence) SELECT 200105, id, 'FULL', NULL, 'MANUAL' FROM action WHERE code = 'PROG_BREAK';
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, notes) VALUES (2050009, 200105, NULL, 1, 'SEQUENCE', NULL);
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, notes, text) VALUES (2050010, 200105, 2050009, 1, 'LITERAL', NULL, 'STOP');
INSERT INTO firmware (id, machine_id, code, name, kind, rom_range, parse_mode, error_effect, prompt, input_buffer_size, overflow_effect, notes, evidence) VALUES (200002, 200002, 'DTSS_EXEC_OCT1964', 'Dartmouth Time-Sharing System (October 1964)', 'OPERATING_SYSTEM', NULL, 'WHOLE_LINE', NULL, 'READY. (at the end of the `HELLO` dialogue)', NULL, NULL, 'The time-sharing system of the manual of October 1964 [2] pp. 17-21. A command is typed at the start of a new line and followed by [[RETURN]]. The `HELLO` dialogue now asks {{NEW OR OLD}} and the problem name after the language system. There is no command to end a session: when finished, the user only leaves the machine [2] p. 21.', 'MANUAL');
INSERT INTO firmware_input_key (firmware_id, code, effect, evidence) VALUES (200002, 83, 'S typed while the Teletype is typing: stops at once, without [[RETURN]] (the `STOP` command).', 'MANUAL');
INSERT INTO firmware_command (id, firmware_id, position, name, syntax, description, evidence) VALUES (200201, 200002, 1, 'Start a session', 'HELLO', 'Starts the `HELLO` sequence, which tells the computer who the user is and what he wishes to do (the answers after the dashes):

```dialogue
{{USER NUMBER--}}999999
{{SYSTEM--}}BASIC
{{NEW OR OLD--}}NEW
{{NEW PROBLEM NAME--}}LINEAR
{{READY.}}
```

The user number is the six-digit student number, or a letter and five digits given by the Computation Center. The problem name is any six letters, digits or characters; for an old program it must be typed exactly as when it was saved.', 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280008, 'firmware_command', 200201, 200002, '17, 19', NULL);
INSERT INTO firmware_command_action (firmware_command_id, action_id, coverage, notes, evidence) SELECT 200201, id, 'FULL', NULL, 'MANUAL' FROM action WHERE code = 'SESSION_START';
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, notes) VALUES (2050011, 200201, NULL, 1, 'SEQUENCE', NULL);
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, notes, text) VALUES (2050012, 200201, 2050011, 1, 'LITERAL', NULL, 'HELLO');
INSERT INTO firmware_command (id, firmware_id, position, name, syntax, description, evidence) VALUES (200202, 200002, 2, 'Run', 'RUN', 'Analyzes and runs the program. It first prints a line with the user number, the problem name, the date and the time of day; then, if there are no errors of form, the answers; then the computing time of the run ({{TIME: 1 SECS.}}; 0 seconds is less than half a second).', 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280009, 'firmware_command', 200202, 200002, '18-19', NULL);
INSERT INTO firmware_command_action (firmware_command_id, action_id, coverage, notes, evidence) SELECT 200202, id, 'FULL', 'Compiles and runs', 'MANUAL' FROM action WHERE code = 'PROG_RUN';
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, notes) VALUES (2050013, 200202, NULL, 1, 'SEQUENCE', NULL);
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, notes, text) VALUES (2050014, 200202, 2050013, 1, 'LITERAL', NULL, 'RUN');
INSERT INTO firmware_command (id, firmware_id, position, name, syntax, description, evidence) VALUES (200203, 200002, 3, 'Stop', 'STOP', 'Stops whatever the computer is doing with the program. While the computer is typing, the letter S alone is enough, without [[RETURN]]. The manual describes S as a key pressed while the computer is typing; it does not say whether a line with S alone is accepted as a command, so S is not listed as a reserved character of this firmware (not verified).', 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280010, 'firmware_command', 200203, 200002, '18', NULL);
INSERT INTO firmware_command_action (firmware_command_id, action_id, coverage, notes, evidence) SELECT 200203, id, 'FULL', NULL, 'MANUAL' FROM action WHERE code = 'PROG_BREAK';
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, notes) VALUES (2050015, 200203, NULL, 1, 'SEQUENCE', NULL);
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, notes, text) VALUES (2050016, 200203, 2050015, 1, 'LITERAL', NULL, 'STOP');
INSERT INTO firmware_command (id, firmware_id, position, name, syntax, description, evidence) VALUES (200204, 200002, 4, 'List', 'LIST [-line]', 'Types a complete listing of the program with all the corrections; `LIST-70` starts at line 70 and goes on to the end. Typing S stops the listing.', 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280011, 'firmware_command', 200204, 200002, '18, 20', NULL);
INSERT INTO firmware_command_action (firmware_command_id, action_id, coverage, notes, evidence) SELECT 200204, id, 'FULL', NULL, 'MANUAL' FROM action WHERE code = 'PROG_LIST';
INSERT INTO parameter_kind (id, firmware_id, code, name, nature, type_class_id, radix, notes, evidence) VALUES (205002, 200002, 'LINE_NUMBER', 'Line number', 'LITERAL', 2, 10, 'A line of the program, typed in decimal digits.', 'MANUAL');
INSERT INTO parameter (id, firmware_command_id, name, conversion, description, evidence) VALUES (205001, 200204, 'line', 'NONE', 'The first line to list; the listing goes on to the end.', 'MANUAL');
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, notes) VALUES (2050017, 200204, NULL, 1, 'SEQUENCE', NULL);
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, notes, text) VALUES (2050018, 200204, 2050017, 1, 'LITERAL', NULL, 'LIST');
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, notes) VALUES (2050019, 200204, 2050017, 2, 'OPTIONAL', NULL);
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, notes) VALUES (2050020, 200204, 2050019, 1, 'SEQUENCE', NULL);
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, notes, text) VALUES (2050021, 200204, 2050020, 1, 'LITERAL', 'The manuals print the dash long (`LIST --XXXXX`), but their example is typed with one hyphen: `LIST-70` [2] p. 20.', '-');
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, notes, parameter_id, parameter_kind_id) VALUES (2050022, 200204, 2050020, 2, 'PARAMETER', NULL, 205001, 205002);
INSERT INTO firmware_command (id, firmware_id, position, name, syntax, description, evidence) VALUES (200205, 200002, 5, 'Save', 'SAVE', 'Saves the program; later `OLD` retrieves exactly what was saved.', 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280012, 'firmware_command', 200205, 200002, '20', NULL);
INSERT INTO firmware_command_action (firmware_command_id, action_id, coverage, notes, evidence) SELECT 200205, id, 'FULL', 'On the disk of the time-sharing system', 'MANUAL' FROM action WHERE code = 'DISK_PROG_SAVE';
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, notes) VALUES (2050023, 200205, NULL, 1, 'SEQUENCE', NULL);
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, notes, text) VALUES (2050024, 200205, 2050023, 1, 'LITERAL', NULL, 'SAVE');
INSERT INTO firmware_command (id, firmware_id, position, name, syntax, description, evidence) VALUES (200206, 200002, 6, 'Unsave', 'UNSAVE', 'Destroys the saved program, making room for other saved programs. Users are asked to unsave the programs they no longer need.', 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280013, 'firmware_command', 200206, 200002, '20', NULL);
INSERT INTO firmware_command_action (firmware_command_id, action_id, coverage, notes, evidence) SELECT 200206, id, 'FULL', NULL, 'MANUAL' FROM action WHERE code = 'DOS_DELETE';
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, notes) VALUES (2050025, 200206, NULL, 1, 'SEQUENCE', NULL);
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, notes, text) VALUES (2050026, 200206, 2050025, 1, 'LITERAL', NULL, 'UNSAVE');
INSERT INTO firmware_command (id, firmware_id, position, name, syntax, description, evidence) VALUES (200207, 200002, 7, 'Catalog', 'CATALOG', 'Lists the names of all the programs saved by the user.', 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280014, 'firmware_command', 200207, 200002, '20', NULL);
INSERT INTO firmware_command_action (firmware_command_id, action_id, coverage, notes, evidence) SELECT 200207, id, 'FULL', NULL, 'MANUAL' FROM action WHERE code = 'DOS_DIRECTORY';
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, notes) VALUES (2050027, 200207, NULL, 1, 'SEQUENCE', NULL);
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, notes, text) VALUES (2050028, 200207, 2050027, 1, 'LITERAL', NULL, 'CATALOG');
INSERT INTO firmware_command (id, firmware_id, position, name, syntax, description, evidence) VALUES (200208, 200002, 8, 'New problem', 'NEW', 'Starts a new problem at any time: erases the previous program (unless it was saved) and asks for the name of the new problem. `NEW` or `OLD` is also the answer in the `HELLO` sequence (typed by the user).', 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280015, 'firmware_command', 200208, 200002, '20', NULL);
INSERT INTO firmware_command_action (firmware_command_id, action_id, coverage, notes, evidence) SELECT 200208, id, 'FULL', NULL, 'MANUAL' FROM action WHERE code = 'PROG_NEW';
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, notes) VALUES (2050029, 200208, NULL, 1, 'SEQUENCE', NULL);
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, notes, text) VALUES (2050030, 200208, 2050029, 1, 'LITERAL', NULL, 'NEW');
INSERT INTO firmware_command (id, firmware_id, position, name, syntax, description, evidence) VALUES (200209, 200002, 9, 'Old problem', 'OLD', 'Like `NEW`, but retrieves the named saved program, which can then be added to. The saved copy stays until it is unsaved or replaced by a new version saved under the same name.', 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280016, 'firmware_command', 200209, 200002, '20', NULL);
INSERT INTO firmware_command_action (firmware_command_id, action_id, coverage, notes, evidence) SELECT 200209, id, 'FULL', 'From the disk of the time-sharing system', 'MANUAL' FROM action WHERE code = 'DISK_PROG_LOAD';
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, notes) VALUES (2050031, 200209, NULL, 1, 'SEQUENCE', NULL);
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, notes, text) VALUES (2050032, 200209, 2050031, 1, 'LITERAL', NULL, 'OLD');
INSERT INTO firmware_command (id, firmware_id, position, name, syntax, description, evidence) VALUES (200210, 200002, 10, 'Scratch', 'SCRATCH', 'Erases the previous work like `NEW`, but keeps the name of the problem instead of asking for a new one.', 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280017, 'firmware_command', 200210, 200002, '20', NULL);
INSERT INTO firmware_command_action (firmware_command_id, action_id, coverage, notes, evidence) SELECT 200210, id, 'PARTIAL', 'Keeps the problem name', 'MANUAL' FROM action WHERE code = 'PROG_NEW';
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, notes) VALUES (2050033, 200210, NULL, 1, 'SEQUENCE', NULL);
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, notes, text) VALUES (2050034, 200210, 2050033, 1, 'LITERAL', NULL, 'SCRATCH');
INSERT INTO firmware_command (id, firmware_id, position, name, syntax, description, evidence) VALUES (200211, 200002, 11, 'Rename', 'RENAME', 'Gives the current work a new problem name without erasing it: useful to save two versions of a program.', 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280018, 'firmware_command', 200211, 200002, '20', NULL);
INSERT INTO firmware_command_action (firmware_command_id, action_id, coverage, notes, evidence) SELECT 200211, id, 'FULL', NULL, 'MANUAL' FROM action WHERE code = 'DOS_RENAME';
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, notes) VALUES (2050035, 200211, NULL, 1, 'SEQUENCE', NULL);
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, notes, text) VALUES (2050036, 200211, 2050035, 1, 'LITERAL', NULL, 'RENAME');
INSERT INTO firmware (id, machine_id, code, name, kind, rom_range, parse_mode, error_effect, prompt, input_buffer_size, overflow_effect, notes, evidence) VALUES (200003, 200002, 'DTSS_D30_EXEC_1965', 'Dartmouth Time-Sharing System, Datanet-30 Executive (1965)', 'OPERATING_SYSTEM', NULL, 'WHOLE_LINE', 'A line that is not a valid command, or a command typed before the `HELLO` sequence, is not carried out: the executive answers with one of its own error messages and waits for the next line (decoded from the listing [12]).', 'READY.', NULL, NULL, 'The commands of the GE-235 system (the control commands), which match the program of the Datanet-30 of October 1965: the communications computer that read the Teletype lines. [3] pp. 39-42; App. C [12] Details from the listing are deduced. The executive treats a line whose first character is a digit as a line of the program and any other line as a command; it looks the command up by its first three characters in a sorted table (ICLST, lines 1256-1325, binary search), so a longer word with the same start is accepted, except NEX, refused so that NEXT is not taken for `NEW` (lines 2735-2762). A command that needs the program to be stopped (`NEW`, `OLD`, RENAME, SCRATCH...) typed during a run only prints the running time, as RUN does [3] p. 41.

Commands not used by BASIC, named only to say that they exist: EDIT (explains the EDIT commands), STATUS and TTY (state of the Teletype) [3] pp. 41-42; and in the table of the listing BOOTSTRAP, DIAL, DUMP, KEYBOARD, MONITOR, NOTICE, NUMBER, OCTAL, OFF, ON, RRF, `TAPE`, TEST, USERS, WARN and WRF (several of them only for the control Teletype of the operators).

DTSS-Win [8] does not run this executive: its compiler is the original, but its commands are those of a shell of its own ([13] and tests typed on DTSS-Win on 2026-11-30). The differences: the commands are abbreviated to three letters (`OL` is answered {{WHAT?}}); `NEW`, `OLD` and RENAME may be followed by the program name on the same line (`OLD T001`), otherwise the prompt is {{NEW PROGRAM NAME--}} or {{OLD PROGRAM NAME--}} (the listing has PROBLEM), and an empty answer repeats the prompt; `OLD` of a name that is not saved gives {{PROGRAM NOT SAVED--name}}; SAVE refuses a name already saved ({{PROGRAM ALREADY SAVED, USE REPLACE}}) and REPLACE overwrites it without a message; UNSAVE name deletes a saved program; LIST of an empty program prints {{NO PROGRAM.}} (as in the listing). [12] Ln. 2358 CAT (CATALOG, which ignores arguments) prints {{SAVED PROGRAMS, USER NUMBER 999999}}, the date and the time, then the names in five columns, in alphabetical order; SYSTEM BASIC or SYSTEM ALGOL changes the language and keeps the program in memory; `HELLO` is ignored; BYE and GOODBYE print {{OFF AT}} and the date (the listing [12] prints the time) for a fraction of a second and close the simulator, so the text does not stay in the log; a line with nothing but [[RETURN]] prints a blank line and {{WHAT?}}. LENGTH and SCRATCH are not recognized ({{WHAT?}}), and LISTNH is the same as LIST, with its arguments ignored. The simulator adds REPLACE, TEST (the TEACH system), SPEED n and the library programs, whose names end in ***.

Read in DTSS.EXE on 2026-12-01 (not tests): the file is the True BASIC Gold 5.5 runtime with the compiled program of the simulator appended, and the strings of that program are in clear. The shell knows 16 words, each taken by its first three letters: HEL, `NEW`, `OLD`, LIS, RUN, REN, SAV, REP, SYS, TES, CAT, STO, UNS, BYE, GOO, SPE. This is why LISTNH is read as LIST, and why LENGTH and SCRATCH (LEN, SCR) give {{WHAT?}}. Other messages: {{NO SUCH PROGRAM.}}, {{PLEASE SPECIFY A SYSTEM.}}, {{PROGRAM NOT YET SAVED, USE SAVE}} (RENAME of an unsaved program), {{TEACH TEST ONLY WITH BASIC.}}, {{NO TEST PROGRAM FOR name}}; the end of the session prints {{OFF AT:}} with the date (a table of month names JAN..DEC is in the program); CAT adds {{TIME:}} to its heading; the default user number is 999999. The compiler is read from BASICCompiler.tru and the TEACH programs from the folder TEACH. The simulator can write a trace of the registers (A, Q, index groups) to a file LoggingFile.tru; how to turn it on is not known.', 'MANUAL');
INSERT INTO firmware_input_key (firmware_id, code, effect, evidence) VALUES (200003, 83, 'S typed while the Teletype is typing: stops at once, without [[RETURN]] (the `STOP` command). The executive accepts S as a command of its own. [12] Ln. 1310', 'MANUAL');
INSERT INTO firmware_command (id, firmware_id, position, name, syntax, description, evidence) VALUES (200301, 200003, 1, 'Start a session', 'HELLO', 'Asks for the user number, the system, {{NEW OR OLD}} and the problem name [3] p. 40:

```dialogue
{{USER NUMBER--}}999999
{{SYSTEM--}}BASIC
{{NEW OR OLD--}}NEW
{{NEW PROBLEM NAME--}}M36-2
{{READY.}}
```

The user number must be a letter and five digits or six digits (not 000000), else it is asked again; of the system name the first three letters are kept, and EDI is refused; `HELLO` or `STOP` typed as an answer restarts or abandons the sequence. [12] Ln. 3200-3310', 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280019, 'firmware_command', 200301, 200003, '39-40', NULL);
INSERT INTO firmware_command_action (firmware_command_id, action_id, coverage, notes, evidence) SELECT 200301, id, 'FULL', NULL, 'MANUAL' FROM action WHERE code = 'SESSION_START';
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, notes) VALUES (2050037, 200301, NULL, 1, 'SEQUENCE', NULL);
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, notes, text) VALUES (2050038, 200301, 2050037, 1, 'LITERAL', 'The executive compares only the first three characters of the line with its table. [12] Ln. 2735-2758', 'HELLO');
INSERT INTO firmware_command (id, firmware_id, position, name, syntax, description, evidence) VALUES (200302, 200003, 2, 'Run', 'RUN', 'Begins the computation of a program. Typed during a computation it tells that a program is running and how much machine time has elapsed since the run began ({{RUNNING TIME ... SECONDS}} in the listing). [12] Ln. 3523', 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280020, 'firmware_command', 200302, 200003, '41', NULL);
INSERT INTO firmware_command_action (firmware_command_id, action_id, coverage, notes, evidence) SELECT 200302, id, 'FULL', 'Compiles and runs', 'MANUAL' FROM action WHERE code = 'PROG_RUN';
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, notes) VALUES (2050039, 200302, NULL, 1, 'SEQUENCE', NULL);
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, notes, text) VALUES (2050040, 200302, 2050039, 1, 'LITERAL', NULL, 'RUN');
INSERT INTO firmware_command (id, firmware_id, position, name, syntax, description, evidence) VALUES (200303, 200003, 3, 'Stop', '< STOP | S >', 'Stops the computation at once. It can be typed even when the Teletype is typing at full speed. The executive answers {{STOP.}} and {{READY.}}; S alone does the same. [12] Ln. 5147', 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280021, 'firmware_command', 200303, 200003, '41', NULL);
INSERT INTO firmware_command_action (firmware_command_id, action_id, coverage, notes, evidence) SELECT 200303, id, 'FULL', NULL, 'MANUAL' FROM action WHERE code = 'PROG_BREAK';
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, notes) VALUES (2050041, 200303, NULL, 1, 'SEQUENCE', NULL);
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, notes) VALUES (2050042, 200303, 2050041, 1, 'CHOICE', NULL);
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, notes, text) VALUES (2050043, 200303, 2050042, 1, 'LITERAL', 'The executive compares only the first three characters of the line with its table. [12] Ln. 2735-2758', 'STOP');
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, notes, text) VALUES (2050044, 200303, 2050042, 2, 'LITERAL', 'S alone (the rest of the line blank): the executive''s short form of STOP. [12] Ln. 1310', 'S');
INSERT INTO firmware_command (id, firmware_id, position, name, syntax, description, evidence) VALUES (200304, 200003, 4, 'List', 'LIST [-line]', 'Types an up-to-date listing of the program; {{LIST--}}`xxxxx` (as printed in [3]) starts at line xxxxx and goes on to the end.', 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280022, 'firmware_command', 200304, 200003, '41', NULL);
INSERT INTO firmware_command_action (firmware_command_id, action_id, coverage, notes, evidence) SELECT 200304, id, 'FULL', NULL, 'MANUAL' FROM action WHERE code = 'PROG_LIST';
INSERT INTO parameter_kind (id, firmware_id, code, name, nature, type_class_id, radix, notes, evidence) VALUES (205003, 200003, 'LINE_NUMBER', 'Line number', 'LITERAL', 2, 10, 'A line of the program, typed in decimal digits.', 'MANUAL');
INSERT INTO parameter (id, firmware_command_id, name, conversion, description, evidence) VALUES (205002, 200304, 'line', 'NONE', 'The first line to list; the listing goes on to the end.', 'MANUAL');
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, notes) VALUES (2050045, 200304, NULL, 1, 'SEQUENCE', NULL);
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, notes, text) VALUES (2050046, 200304, 2050045, 1, 'LITERAL', 'The executive compares only the first three characters of the line with its table. [12] Ln. 2735-2758', 'LIST');
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, notes) VALUES (2050047, 200304, 2050045, 2, 'OPTIONAL', NULL);
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, notes) VALUES (2050048, 200304, 2050047, 1, 'SEQUENCE', NULL);
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, notes, text) VALUES (2050049, 200304, 2050048, 1, 'LITERAL', 'The manuals print the dash long (`LIST --XXXXX`), but their example is typed with one hyphen: `LIST-70` [2] p. 20.', '-');
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, notes, parameter_id, parameter_kind_id) VALUES (2050050, 200304, 2050048, 2, 'PARAMETER', NULL, 205002, 205003);
INSERT INTO firmware_command (id, firmware_id, position, name, syntax, description, evidence) VALUES (200305, 200003, 5, 'Save', 'SAVE', 'Saves the program intact for later use (`OLD` retrieves it).', 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280023, 'firmware_command', 200305, 200003, '41', NULL);
INSERT INTO firmware_command_action (firmware_command_id, action_id, coverage, notes, evidence) SELECT 200305, id, 'FULL', 'On the disk of the time-sharing system', 'MANUAL' FROM action WHERE code = 'DISK_PROG_SAVE';
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, notes) VALUES (2050051, 200305, NULL, 1, 'SEQUENCE', NULL);
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, notes, text) VALUES (2050052, 200305, 2050051, 1, 'LITERAL', 'The executive compares only the first three characters of the line with its table. [12] Ln. 2735-2758', 'SAVE');
INSERT INTO firmware_command (id, firmware_id, position, name, syntax, description, evidence) VALUES (200306, 200003, 6, 'Unsave', 'UNSAVE', 'Erases a saved program from memory, to free space for the programs of other users.', 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280024, 'firmware_command', 200306, 200003, '42', NULL);
INSERT INTO firmware_command_action (firmware_command_id, action_id, coverage, notes, evidence) SELECT 200306, id, 'FULL', NULL, 'MANUAL' FROM action WHERE code = 'DOS_DELETE';
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, notes) VALUES (2050053, 200306, NULL, 1, 'SEQUENCE', NULL);
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, notes, text) VALUES (2050054, 200306, 2050053, 1, 'LITERAL', 'The executive compares only the first three characters of the line with its table. [12] Ln. 2735-2758', 'UNSAVE');
INSERT INTO firmware_command (id, firmware_id, position, name, syntax, description, evidence) VALUES (200307, 200003, 7, 'Catalog', 'CATALOG', 'Types the names of all the programs saved by the user.', 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280025, 'firmware_command', 200307, 200003, '41', NULL);
INSERT INTO firmware_command_action (firmware_command_id, action_id, coverage, notes, evidence) SELECT 200307, id, 'FULL', NULL, 'MANUAL' FROM action WHERE code = 'DOS_DIRECTORY';
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, notes) VALUES (2050055, 200307, NULL, 1, 'SEQUENCE', NULL);
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, notes, text) VALUES (2050056, 200307, 2050055, 1, 'LITERAL', 'The executive compares only the first three characters of the line with its table. [12] Ln. 2735-2758', 'CATALOG');
INSERT INTO firmware_command (id, firmware_id, position, name, syntax, description, evidence) VALUES (200308, 200003, 8, 'New problem', 'NEW', 'Erases the program being worked on and asks {{NEW PROBLEM NAME--}}.', 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280026, 'firmware_command', 200308, 200003, '41', NULL);
INSERT INTO firmware_command_action (firmware_command_id, action_id, coverage, notes, evidence) SELECT 200308, id, 'FULL', NULL, 'MANUAL' FROM action WHERE code = 'PROG_NEW';
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, notes) VALUES (2050057, 200308, NULL, 1, 'SEQUENCE', NULL);
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, notes, text) VALUES (2050058, 200308, 2050057, 1, 'LITERAL', NULL, 'NEW');
INSERT INTO firmware_command (id, firmware_id, position, name, syntax, description, evidence) VALUES (200309, 200003, 9, 'Old problem', 'OLD', 'Erases the program being worked on and asks {{OLD PROBLEM NAME--}}.', 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280027, 'firmware_command', 200309, 200003, '41', NULL);
INSERT INTO firmware_command_action (firmware_command_id, action_id, coverage, notes, evidence) SELECT 200309, id, 'FULL', 'From the disk of the time-sharing system', 'MANUAL' FROM action WHERE code = 'DISK_PROG_LOAD';
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, notes) VALUES (2050059, 200309, NULL, 1, 'SEQUENCE', NULL);
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, notes, text) VALUES (2050060, 200309, 2050059, 1, 'LITERAL', NULL, 'OLD');
INSERT INTO firmware_command (id, firmware_id, position, name, syntax, description, evidence) VALUES (200310, 200003, 10, 'Scratch', 'SCRATCH', 'Destroys the problem being worked on but leaves the user number and the problem name: a clean sheet.', 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280028, 'firmware_command', 200310, 200003, '41', NULL);
INSERT INTO firmware_command_action (firmware_command_id, action_id, coverage, notes, evidence) SELECT 200310, id, 'PARTIAL', 'Keeps the user number and the problem name', 'MANUAL' FROM action WHERE code = 'PROG_NEW';
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, notes) VALUES (2050061, 200310, NULL, 1, 'SEQUENCE', NULL);
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, notes, text) VALUES (2050062, 200310, 2050061, 1, 'LITERAL', 'The executive compares only the first three characters of the line with its table. [12] Ln. 2735-2758', 'SCRATCH');
INSERT INTO firmware_command (id, firmware_id, position, name, syntax, description, evidence) VALUES (200311, 200003, 11, 'Rename', 'RENAME', 'Changes the problem name of the program being worked on without destroying it.', 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280029, 'firmware_command', 200311, 200003, '41', NULL);
INSERT INTO firmware_command_action (firmware_command_id, action_id, coverage, notes, evidence) SELECT 200311, id, 'FULL', NULL, 'MANUAL' FROM action WHERE code = 'DOS_RENAME';
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, notes) VALUES (2050063, 200311, NULL, 1, 'SEQUENCE', NULL);
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, notes, text) VALUES (2050064, 200311, 2050063, 1, 'LITERAL', 'The executive compares only the first three characters of the line with its table. [12] Ln. 2735-2758', 'RENAME');
INSERT INTO firmware_command (id, firmware_id, position, name, syntax, description, evidence) VALUES (200312, 200003, 12, 'Length', 'LENGTH', 'Gives the length of the program to the nearest 200 characters; a program can have at most 6400 characters.', 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280030, 'firmware_command', 200312, 200003, '41', NULL);
INSERT INTO firmware_command_action (firmware_command_id, action_id, coverage, notes, evidence) SELECT 200312, id, 'FULL', NULL, 'MANUAL' FROM action WHERE code = 'PROG_LENGTH';
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, notes) VALUES (2050065, 200312, NULL, 1, 'SEQUENCE', NULL);
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, notes, text) VALUES (2050066, 200312, 2050065, 1, 'LITERAL', 'The executive compares only the first three characters of the line with its table. [12] Ln. 2735-2758', 'LENGTH');
INSERT INTO firmware_command (id, firmware_id, position, name, syntax, description, evidence) VALUES (200313, 200003, 13, 'Change system', 'SYSTEM', 'Changes the language system (BASIC, ALGOL...) without the sign-on sequence; it asks {{ENTER SYSTEM NAME--}}. [12] Ln. 3395', 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280031, 'firmware_command', 200313, 200003, '41', NULL);
INSERT INTO firmware_command_action (firmware_command_id, action_id, coverage, notes, evidence) SELECT 200313, id, 'FULL', NULL, 'MANUAL' FROM action WHERE code = 'SYSTEM_SELECT';
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, notes) VALUES (2050067, 200313, NULL, 1, 'SEQUENCE', NULL);
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, notes, text) VALUES (2050068, 200313, 2050067, 1, 'LITERAL', 'The executive compares only the first three characters of the line with its table. [12] Ln. 2735-2758', 'SYSTEM');
INSERT INTO firmware_command (id, firmware_id, position, name, syntax, description, evidence) VALUES (200314, 200003, 14, 'End the session', '< GOODBYE | BYE >', 'Disconnects from the computer; if that fails, push CLR [3] p. 40. The executive erases the user number and the problem name, types {{OFF AT}} and the time, and feeds 14 lines of paper. [12] Ln. 3341-3370', 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280032, 'firmware_command', 200314, 200003, '40', NULL);
INSERT INTO firmware_command_action (firmware_command_id, action_id, coverage, notes, evidence) SELECT 200314, id, 'FULL', NULL, 'MANUAL' FROM action WHERE code = 'SESSION_END';
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, notes) VALUES (2050069, 200314, NULL, 1, 'SEQUENCE', NULL);
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, notes) VALUES (2050070, 200314, 2050069, 1, 'CHOICE', NULL);
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, notes, text) VALUES (2050071, 200314, 2050070, 1, 'LITERAL', 'The executive compares only the first three characters of the line with its table. [12] Ln. 2735-2758', 'GOODBYE');
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, notes, text) VALUES (2050072, 200314, 2050070, 2, 'LITERAL', NULL, 'BYE');
INSERT INTO error (id, firmware_id, code, message, operation, description, severity, trappable, evidence) VALUES (209031, 200003, 'UNKNOWN_COMMAND', 'WHAT?', 'ADD', 'Printed when a word is not a command: the first word of a line is not one of the commands of the executive, so no command raises it. [12] Ln. 2882-2886', 'ERROR', NULL, 'INFERRED');
INSERT INTO error (id, firmware_id, code, message, operation, description, severity, trappable, evidence) VALUES (209032, 200003, 'NO_HELLO', 'YOU HAVE FORGOTTEN TO TYPE -HELLO-...', 'ADD', 'Printed when a command is typed before the `HELLO` sequence is completed. [12] Ln. 3421', 'ERROR', NULL, 'INFERRED');
INSERT INTO firmware_error_command (error_id, firmware_id, firmware_command_id, evidence) VALUES (209032, 200003, 200302, 'INFERRED');
INSERT INTO firmware_error_command (error_id, firmware_id, firmware_command_id, evidence) VALUES (209032, 200003, 200303, 'INFERRED');
INSERT INTO firmware_error_command (error_id, firmware_id, firmware_command_id, evidence) VALUES (209032, 200003, 200304, 'INFERRED');
INSERT INTO firmware_error_command (error_id, firmware_id, firmware_command_id, evidence) VALUES (209032, 200003, 200305, 'INFERRED');
INSERT INTO firmware_error_command (error_id, firmware_id, firmware_command_id, evidence) VALUES (209032, 200003, 200306, 'INFERRED');
INSERT INTO firmware_error_command (error_id, firmware_id, firmware_command_id, evidence) VALUES (209032, 200003, 200307, 'INFERRED');
INSERT INTO firmware_error_command (error_id, firmware_id, firmware_command_id, evidence) VALUES (209032, 200003, 200308, 'INFERRED');
INSERT INTO firmware_error_command (error_id, firmware_id, firmware_command_id, evidence) VALUES (209032, 200003, 200309, 'INFERRED');
INSERT INTO firmware_error_command (error_id, firmware_id, firmware_command_id, evidence) VALUES (209032, 200003, 200310, 'INFERRED');
INSERT INTO firmware_error_command (error_id, firmware_id, firmware_command_id, evidence) VALUES (209032, 200003, 200311, 'INFERRED');
INSERT INTO firmware_error_command (error_id, firmware_id, firmware_command_id, evidence) VALUES (209032, 200003, 200312, 'INFERRED');
INSERT INTO firmware_error_command (error_id, firmware_id, firmware_command_id, evidence) VALUES (209032, 200003, 200313, 'INFERRED');
INSERT INTO firmware_error_command (error_id, firmware_id, firmware_command_id, evidence) VALUES (209032, 200003, 200314, 'INFERRED');
INSERT INTO error (id, firmware_id, code, message, operation, description, severity, trappable, evidence) VALUES (209033, 200003, 'ILLEGAL_USER_NUMBER', 'ILLEGAL USER NUMBER/RETYPE IT--', 'ADD', 'Printed when the answer to the user number prompt is not a letter and five digits, or six digits other than 000000. [12] Ln. 3200-3310', 'ERROR', NULL, 'INFERRED');
INSERT INTO firmware_error_command (error_id, firmware_id, firmware_command_id, evidence) VALUES (209033, 200003, 200301, 'INFERRED');
INSERT INTO firmware (id, machine_id, code, name, kind, rom_range, parse_mode, error_effect, prompt, input_buffer_size, overflow_effect, notes, evidence) VALUES (200004, 200003, 'DTSS_GE635_1968', 'Dartmouth Time-Sharing System on the GE-635 (1968)', 'OPERATING_SYSTEM', NULL, 'WHOLE_LINE', NULL, 'READY.', NULL, NULL, 'The commands of the time-sharing system of the 4th edition ("Using the time-sharing system"; the table of control commands is on pp. 80-81). [4] pp. 77-81; App. A After connecting, the system types a heading ({{GE 600-LINE T/S FROM DARTMOUTH}}, the Teletype number and the time) before {{USER NUMBER--}}; it no longer asks for the system.

Commands not used by BASIC, named only to say that they exist: EDIT (see App. C), STATUS and TTY (state of the Teletype). [4] pp. 80-81; App. C', 'MANUAL');
INSERT INTO firmware_input_key (firmware_id, code, effect, evidence) VALUES (200004, 83, 'S typed while the Teletype is typing: stops at once, without [[RETURN]] (the `STOP` command). The S is not printed [4] p. 26.', 'MANUAL');
INSERT INTO firmware_input_key (firmware_id, code, effect, evidence) VALUES (200004, 0, '[[CTRL]] + [[SHIFT]] + [[P]] (code 0 on the ASR-33 keyboard): "will always give you a new start" when in serious trouble [4].', 'MANUAL');
INSERT INTO firmware_command (id, firmware_id, position, name, syntax, description, evidence) VALUES (200401, 200004, 1, 'Start a session', 'HELLO', 'To be typed when a new user takes over on a Teletype that is already connected [4] p. 80. The dialogue asks {{USER NUMBER--}}, {{NEW OR OLD--}} and {{NEW FILE NAME--}} (or {{OLD FILE NAME--}}), then types {{READY.}}; a file name has up to 8 characters.', 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280033, 'firmware_command', 200401, 200004, '24-25, 80', NULL);
INSERT INTO firmware_command_action (firmware_command_id, action_id, coverage, notes, evidence) SELECT 200401, id, 'FULL', NULL, 'MANUAL' FROM action WHERE code = 'SESSION_START';
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, notes) VALUES (2050073, 200401, NULL, 1, 'SEQUENCE', NULL);
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, notes, text) VALUES (2050074, 200401, 2050073, 1, 'LITERAL', NULL, 'HELLO');
INSERT INTO firmware_command (id, firmware_id, position, name, syntax, description, evidence) VALUES (200402, 200004, 2, 'Run', 'RUN', 'Begins the computation of a program.', 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280034, 'firmware_command', 200402, 200004, '10, 80', NULL);
INSERT INTO firmware_command_action (firmware_command_id, action_id, coverage, notes, evidence) SELECT 200402, id, 'FULL', 'Compiles and runs', 'MANUAL' FROM action WHERE code = 'PROG_RUN';
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, notes) VALUES (2050075, 200402, NULL, 1, 'SEQUENCE', NULL);
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, notes, text) VALUES (2050076, 200402, 2050075, 1, 'LITERAL', NULL, 'RUN');
INSERT INTO firmware_command (id, firmware_id, position, name, syntax, description, evidence) VALUES (200403, 200004, 3, 'Stop', 'STOP', 'Stops the computation at once, even when the Teletype is typing at full speed; the computer then types {{READY.}} While it is typing, pressing the S key gives an express stop. The manual does not say whether a line with S alone is accepted as a command, so S is not listed as a reserved character (not verified).', 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280035, 'firmware_command', 200403, 200004, '26, 81', NULL);
INSERT INTO firmware_command_action (firmware_command_id, action_id, coverage, notes, evidence) SELECT 200403, id, 'FULL', NULL, 'MANUAL' FROM action WHERE code = 'PROG_BREAK';
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, notes) VALUES (2050077, 200403, NULL, 1, 'SEQUENCE', NULL);
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, notes, text) VALUES (2050078, 200403, 2050077, 1, 'LITERAL', NULL, 'STOP');
INSERT INTO firmware_command (id, firmware_id, position, name, syntax, description, evidence) VALUES (200404, 200004, 4, 'List', 'LIST [-line]', 'Types an up-to-date listing of the program; `LIST-XXXXX` starts at line XXXXX and goes on to the end.', 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280036, 'firmware_command', 200404, 200004, '80', NULL);
INSERT INTO firmware_command_action (firmware_command_id, action_id, coverage, notes, evidence) SELECT 200404, id, 'FULL', NULL, 'MANUAL' FROM action WHERE code = 'PROG_LIST';
INSERT INTO parameter_kind (id, firmware_id, code, name, nature, type_class_id, radix, notes, evidence) VALUES (205004, 200004, 'LINE_NUMBER', 'Line number', 'LITERAL', 2, 10, 'A line of the program, typed in decimal digits.', 'MANUAL');
INSERT INTO parameter (id, firmware_command_id, name, conversion, description, evidence) VALUES (205003, 200404, 'line', 'NONE', 'The first line to list; the listing goes on to the end.', 'MANUAL');
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, notes) VALUES (2050079, 200404, NULL, 1, 'SEQUENCE', NULL);
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, notes, text) VALUES (2050080, 200404, 2050079, 1, 'LITERAL', NULL, 'LIST');
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, notes) VALUES (2050081, 200404, 2050079, 2, 'OPTIONAL', NULL);
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, notes) VALUES (2050082, 200404, 2050081, 1, 'SEQUENCE', NULL);
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, notes, text) VALUES (2050083, 200404, 2050082, 1, 'LITERAL', 'The manuals print the dash long (`LIST --XXXXX`), but their example is typed with one hyphen: `LIST-70` [2] p. 20.', '-');
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, notes, parameter_id, parameter_kind_id) VALUES (2050084, 200404, 2050082, 2, 'PARAMETER', NULL, 205003, 205004);
INSERT INTO firmware_command (id, firmware_id, position, name, syntax, description, evidence) VALUES (200405, 200004, 5, 'List without heading', 'LISTNH [line]', 'Types a listing without the heading; `LISTNHXXXXX` starts at line XXXXX.', 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280037, 'firmware_command', 200405, 200004, '80', NULL);
INSERT INTO firmware_command_action (firmware_command_id, action_id, coverage, notes, evidence) SELECT 200405, id, 'PARTIAL', 'Without the heading', 'MANUAL' FROM action WHERE code = 'PROG_LIST';
INSERT INTO parameter (id, firmware_command_id, name, conversion, description, evidence) VALUES (205004, 200405, 'line', 'NONE', 'The first line to list, typed right after the word: `LISTNH100`.', 'MANUAL');
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, notes) VALUES (2050085, 200405, NULL, 1, 'SEQUENCE', NULL);
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, notes, text) VALUES (2050086, 200405, 2050085, 1, 'LITERAL', NULL, 'LISTNH');
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, notes) VALUES (2050087, 200405, 2050085, 2, 'OPTIONAL', NULL);
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, notes, parameter_id, parameter_kind_id) VALUES (2050088, 200405, 2050087, 1, 'PARAMETER', NULL, 205004, 205004);
INSERT INTO firmware_command (id, firmware_id, position, name, syntax, description, evidence) VALUES (200406, 200004, 6, 'Save', 'SAVE', 'Saves the program intact for later use.', 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280038, 'firmware_command', 200406, 200004, '31, 80', NULL);
INSERT INTO firmware_command_action (firmware_command_id, action_id, coverage, notes, evidence) SELECT 200406, id, 'FULL', 'On the disk of the time-sharing system', 'MANUAL' FROM action WHERE code = 'DISK_PROG_SAVE';
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, notes) VALUES (2050089, 200406, NULL, 1, 'SEQUENCE', NULL);
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, notes, text) VALUES (2050090, 200406, 2050089, 1, 'LITERAL', NULL, 'SAVE');
INSERT INTO firmware_command (id, firmware_id, position, name, syntax, description, evidence) VALUES (200407, 200004, 7, 'Replace', 'REPLACE', 'Saves the current program, erasing the saved program with the same name.', 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280039, 'firmware_command', 200407, 200004, '80', NULL);
INSERT INTO firmware_command_action (firmware_command_id, action_id, coverage, notes, evidence) SELECT 200407, id, 'PARTIAL', 'Replaces the saved copy', 'MANUAL' FROM action WHERE code = 'DISK_PROG_SAVE';
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, notes) VALUES (2050091, 200407, NULL, 1, 'SEQUENCE', NULL);
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, notes, text) VALUES (2050092, 200407, 2050091, 1, 'LITERAL', NULL, 'REPLACE');
INSERT INTO firmware_command (id, firmware_id, position, name, syntax, description, evidence) VALUES (200408, 200004, 8, 'Unsave', 'UNSAVE', 'Erases a saved program from memory.', 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280040, 'firmware_command', 200408, 200004, '81', NULL);
INSERT INTO firmware_command_action (firmware_command_id, action_id, coverage, notes, evidence) SELECT 200408, id, 'FULL', NULL, 'MANUAL' FROM action WHERE code = 'DOS_DELETE';
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, notes) VALUES (2050093, 200408, NULL, 1, 'SEQUENCE', NULL);
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, notes, text) VALUES (2050094, 200408, 2050093, 1, 'LITERAL', NULL, 'UNSAVE');
INSERT INTO firmware_command (id, firmware_id, position, name, syntax, description, evidence) VALUES (200409, 200004, 9, 'Catalog', 'CATALOG', 'Types the names of all the programs saved by the user.', 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280041, 'firmware_command', 200409, 200004, '80', NULL);
INSERT INTO firmware_command_action (firmware_command_id, action_id, coverage, notes, evidence) SELECT 200409, id, 'FULL', NULL, 'MANUAL' FROM action WHERE code = 'DOS_DIRECTORY';
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, notes) VALUES (2050095, 200409, NULL, 1, 'SEQUENCE', NULL);
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, notes, text) VALUES (2050096, 200409, 2050095, 1, 'LITERAL', NULL, 'CATALOG');
INSERT INTO firmware_command (id, firmware_id, position, name, syntax, description, evidence) VALUES (200410, 200004, 10, 'New problem', 'NEW', 'Erases the program being worked on and asks for a {{NEW PROBLEM NAME}}.', 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280042, 'firmware_command', 200410, 200004, '80', NULL);
INSERT INTO firmware_command_action (firmware_command_id, action_id, coverage, notes, evidence) SELECT 200410, id, 'FULL', NULL, 'MANUAL' FROM action WHERE code = 'PROG_NEW';
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, notes) VALUES (2050097, 200410, NULL, 1, 'SEQUENCE', NULL);
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, notes, text) VALUES (2050098, 200410, 2050097, 1, 'LITERAL', NULL, 'NEW');
INSERT INTO firmware_command (id, firmware_id, position, name, syntax, description, evidence) VALUES (200411, 200004, 11, 'Old problem', 'OLD', 'Erases the program being worked on and asks for an {{OLD PROBLEM NAME}}; the name must be exact.', 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280043, 'firmware_command', 200411, 200004, '80', NULL);
INSERT INTO firmware_command_action (firmware_command_id, action_id, coverage, notes, evidence) SELECT 200411, id, 'FULL', 'From the disk of the time-sharing system', 'MANUAL' FROM action WHERE code = 'DISK_PROG_LOAD';
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, notes) VALUES (2050099, 200411, NULL, 1, 'SEQUENCE', NULL);
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, notes, text) VALUES (2050100, 200411, 2050099, 1, 'LITERAL', NULL, 'OLD');
INSERT INTO firmware_command (id, firmware_id, position, name, syntax, description, evidence) VALUES (200412, 200004, 12, 'Scratch', 'SCRATCH', 'Destroys the problem being worked on but leaves the user number and the problem name.', 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280044, 'firmware_command', 200412, 200004, '80', NULL);
INSERT INTO firmware_command_action (firmware_command_id, action_id, coverage, notes, evidence) SELECT 200412, id, 'PARTIAL', 'Keeps the user number and the problem name', 'MANUAL' FROM action WHERE code = 'PROG_NEW';
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, notes) VALUES (2050101, 200412, NULL, 1, 'SEQUENCE', NULL);
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, notes, text) VALUES (2050102, 200412, 2050101, 1, 'LITERAL', NULL, 'SCRATCH');
INSERT INTO firmware_command (id, firmware_id, position, name, syntax, description, evidence) VALUES (200413, 200004, 13, 'Rename', 'RENAME', 'Changes the problem name of the program being worked on without destroying it.', 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280045, 'firmware_command', 200413, 200004, '80', NULL);
INSERT INTO firmware_command_action (firmware_command_id, action_id, coverage, notes, evidence) SELECT 200413, id, 'FULL', NULL, 'MANUAL' FROM action WHERE code = 'DOS_RENAME';
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, notes) VALUES (2050103, 200413, NULL, 1, 'SEQUENCE', NULL);
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, notes, text) VALUES (2050104, 200413, 2050103, 1, 'LITERAL', NULL, 'RENAME');
INSERT INTO firmware_command (id, firmware_id, position, name, syntax, description, evidence) VALUES (200414, 200004, 14, 'Length', 'LENGTH', 'Gives the length of the program by printing the number of characters (section 2.9 of [4]).', 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280046, 'firmware_command', 200414, 200004, '80', NULL);
INSERT INTO firmware_command_action (firmware_command_id, action_id, coverage, notes, evidence) SELECT 200414, id, 'FULL', NULL, 'MANUAL' FROM action WHERE code = 'PROG_LENGTH';
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, notes) VALUES (2050105, 200414, NULL, 1, 'SEQUENCE', NULL);
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, notes, text) VALUES (2050106, 200414, 2050105, 1, 'LITERAL', NULL, 'LENGTH');
INSERT INTO firmware_command (id, firmware_id, position, name, syntax, description, evidence) VALUES (200415, 200004, 15, 'Change system', 'SYSTEM', 'Changes the system (BASIC, ALGOL...).', 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280047, 'firmware_command', 200415, 200004, '81', NULL);
INSERT INTO firmware_command_action (firmware_command_id, action_id, coverage, notes, evidence) SELECT 200415, id, 'FULL', NULL, 'MANUAL' FROM action WHERE code = 'SYSTEM_SELECT';
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, notes) VALUES (2050107, 200415, NULL, 1, 'SEQUENCE', NULL);
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, notes, text) VALUES (2050108, 200415, 2050107, 1, 'LITERAL', NULL, 'SYSTEM');
INSERT INTO firmware_command (id, firmware_id, position, name, syntax, description, evidence) VALUES (200416, 200004, 16, 'End the session', '< GOODBYE | BYE >', 'Disconnects: the computer types the time and advances the paper.', 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280048, 'firmware_command', 200416, 200004, '26, 78-79', NULL);
INSERT INTO firmware_command_action (firmware_command_id, action_id, coverage, notes, evidence) SELECT 200416, id, 'FULL', NULL, 'MANUAL' FROM action WHERE code = 'SESSION_END';
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, notes) VALUES (2050109, 200416, NULL, 1, 'SEQUENCE', NULL);
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, notes) VALUES (2050110, 200416, 2050109, 1, 'CHOICE', NULL);
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, notes, text) VALUES (2050111, 200416, 2050110, 1, 'LITERAL', NULL, 'GOODBYE');
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, notes, text) VALUES (2050112, 200416, 2050110, 2, 'LITERAL', NULL, 'BYE');
INSERT INTO firmware_command (id, firmware_id, position, name, syntax, description, evidence) VALUES (200417, 200004, 17, 'Paper tape', 'TAPE', 'Type `TAPE` and turn on the tape unit: the program is read from punched paper tape.', 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280049, 'firmware_command', 200417, 200004, '81', NULL);
INSERT INTO firmware_command_action (firmware_command_id, action_id, coverage, notes, evidence) SELECT 200417, id, 'PARTIAL', 'A program from the paper tape reader of the Teletype', 'MANUAL' FROM action WHERE code = 'TAPE_PROG_LOAD';
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, notes) VALUES (2050113, 200417, NULL, 1, 'SEQUENCE', NULL);
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, notes, text) VALUES (2050114, 200417, 2050113, 1, 'LITERAL', NULL, 'TAPE');
INSERT INTO firmware_command (id, firmware_id, position, name, syntax, description, evidence) VALUES (200418, 200004, 18, 'Keyboard', 'KEY', 'Returns the control to the keyboard after `TAPE`.', 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280050, 'firmware_command', 200418, 200004, '81', NULL);
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, notes) VALUES (2050115, 200418, NULL, 1, 'SEQUENCE', NULL);
INSERT INTO syntax_node (id, firmware_command_id, parent_id, position, kind, notes, text) VALUES (2050116, 200418, 2050115, 1, 'LITERAL', NULL, 'KEY');
INSERT INTO procedure (id, code, name, dialect_id, machine_id, detail, description, verified, evidence) VALUES (200001, 'DTSS_1964_CORRECT', 'Correct a program', NULL, 200001, 'STEPS', 'Corrections are made at the Teletype, before the next RUN, by three rules [1] pp. 19-20:', 0, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280051, 'procedure', 200001, 200001, '19-20', NULL);
INSERT INTO procedure_step (procedure_id, position, kind, text, firmware_command_id, entry_id, expected_result, evidence) VALUES (200001, 1, 'TEXT', 'Retype a line with the same line number: it replaces the old one.', NULL, NULL, NULL, 'MANUAL');
INSERT INTO procedure_step (procedure_id, position, kind, text, firmware_command_id, entry_id, expected_result, evidence) VALUES (200001, 2, 'TEXT', 'Type a line with a new line number: it is put in its place in the program.', NULL, NULL, NULL, 'MANUAL');
INSERT INTO procedure_step (procedure_id, position, kind, text, firmware_command_id, entry_id, expected_result, evidence) VALUES (200001, 3, 'TEXT', 'Type a line number alone, then RETURN: that line is deleted.', NULL, NULL, NULL, 'MANUAL');
INSERT INTO procedure_action (procedure_id, action_id, coverage, notes, evidence) SELECT 200001, id, 'PARTIAL', 'One line at a time: its number alone', 'MANUAL' FROM action WHERE code = 'PROG_DELETE';
INSERT INTO procedure (id, code, name, dialect_id, machine_id, detail, description, verified, evidence) VALUES (200002, 'DTSS_OCT1964_NEW_PROGRAM', 'Write and run a new program', NULL, 200002, 'STEPS', 'The session of [2] pp. 17-19 (the answers after the dashes are typed by the user):', 0, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280052, 'procedure', 200002, 200002, '17-19', NULL);
INSERT INTO procedure_step (procedure_id, position, kind, text, firmware_command_id, entry_id, expected_result, evidence) VALUES (200002, 1, 'FIRMWARE', 'HELLO', 200201, NULL, 'USER NUMBER--', 'MANUAL');
INSERT INTO procedure_step (procedure_id, position, kind, text, firmware_command_id, entry_id, expected_result, evidence) VALUES (200002, 2, 'TEXT', 'Answer the questions: the user number (999999), the system (BASIC), NEW, the problem name (LINEAR).', NULL, NULL, 'READY.', 'MANUAL');
INSERT INTO procedure_step (procedure_id, position, kind, text, firmware_command_id, entry_id, expected_result, evidence) VALUES (200002, 3, 'TEXT', 'Type the program, each line starting with its line number (at most five digits, no spaces, at the very beginning of the line).', NULL, NULL, NULL, 'MANUAL');
INSERT INTO procedure_step (procedure_id, position, kind, text, firmware_command_id, entry_id, expected_result, evidence) VALUES (200002, 4, 'FIRMWARE', 'RUN', 200202, NULL, 'A heading with the user number, the problem name, the date and the time; the answers; TIME: 1 SECS.', 'MANUAL');
INSERT INTO procedure (id, code, name, dialect_id, machine_id, detail, description, verified, evidence) VALUES (200003, 'DTSS_OCT1964_CORRECT', 'Correct a program', NULL, 200002, 'STEPS', 'The three kinds of correction of [2] p. 21 (changing, inserting and deleting a line):', 0, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280053, 'procedure', 200003, 200002, '21', NULL);
INSERT INTO procedure_step (procedure_id, position, kind, text, firmware_command_id, entry_id, expected_result, evidence) VALUES (200003, 1, 'TEXT', 'Retype a line with the same line number: it replaces the old one.', NULL, NULL, NULL, 'MANUAL');
INSERT INTO procedure_step (procedure_id, position, kind, text, firmware_command_id, entry_id, expected_result, evidence) VALUES (200003, 2, 'TEXT', 'Type a line with a new line number: it is put in its place in the program.', NULL, NULL, NULL, 'MANUAL');
INSERT INTO procedure_step (procedure_id, position, kind, text, firmware_command_id, entry_id, expected_result, evidence) VALUES (200003, 3, 'TEXT', 'Type a line number alone, then RETURN: that line is deleted.', NULL, NULL, NULL, 'MANUAL');
INSERT INTO procedure_action (procedure_id, action_id, coverage, notes, evidence) SELECT 200003, id, 'PARTIAL', 'One line at a time: its number alone', 'MANUAL' FROM action WHERE code = 'PROG_DELETE';
INSERT INTO procedure (id, code, name, dialect_id, machine_id, detail, description, verified, evidence) VALUES (200004, 'DTSS_OCT1964_CONTINUE_SAVED', 'Go on with a saved program', NULL, 200002, 'STEPS', 'A program saved in one session is taken up again in a later one [2] p. 20:', 0, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280054, 'procedure', 200004, 200002, '20', NULL);
INSERT INTO procedure_step (procedure_id, position, kind, text, firmware_command_id, entry_id, expected_result, evidence) VALUES (200004, 1, 'FIRMWARE', 'SAVE', 200205, NULL, NULL, 'MANUAL');
INSERT INTO procedure_step (procedure_id, position, kind, text, firmware_command_id, entry_id, expected_result, evidence) VALUES (200004, 2, 'TEXT', 'Later, in a new session:', NULL, NULL, NULL, 'MANUAL');
INSERT INTO procedure_step (procedure_id, position, kind, text, firmware_command_id, entry_id, expected_result, evidence) VALUES (200004, 3, 'FIRMWARE', 'HELLO', 200201, NULL, 'USER NUMBER--', 'MANUAL');
INSERT INTO procedure_step (procedure_id, position, kind, text, firmware_command_id, entry_id, expected_result, evidence) VALUES (200004, 4, 'TEXT', 'Answer OLD to NEW OR OLD, and type the problem name exactly as when it was saved (or type OLD at any time).', NULL, NULL, 'READY.', 'MANUAL');
INSERT INTO procedure (id, code, name, dialect_id, machine_id, detail, description, verified, evidence) VALUES (200005, 'DTSS_GE635_PAPER_TAPE', 'Enter a program from paper tape', NULL, 200003, 'STEPS', 'A program punched on paper tape is read by the tape reader of the Teletype [4] p. 81:', 0, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280055, 'procedure', 200005, 200004, '81', NULL);
INSERT INTO procedure_step (procedure_id, position, kind, text, firmware_command_id, entry_id, expected_result, evidence) VALUES (200005, 1, 'FIRMWARE', 'TAPE', 200417, NULL, NULL, 'MANUAL');
INSERT INTO procedure_step (procedure_id, position, kind, text, firmware_command_id, entry_id, expected_result, evidence) VALUES (200005, 2, 'KEYS', 'Turn on the tape unit: the program is read.', NULL, NULL, NULL, 'MANUAL');
INSERT INTO procedure_step (procedure_id, position, kind, text, firmware_command_id, entry_id, expected_result, evidence) VALUES (200005, 3, 'FIRMWARE', 'KEY', 200418, NULL, 'The control is back to the keyboard.', 'MANUAL');

-- ================= layer DARTMOUTH_1ED_core
INSERT INTO key_code (id, layer_id, key, modifier, code, is_modifier, notes, layout_x, layout_y, is_keycap, evidence) VALUES (203000, 200001, 'A', NULL, 65, 0, NULL, 1.25, 2, 1, 'MANUAL');
INSERT INTO key_code (id, layer_id, key, modifier, code, is_modifier, notes, layout_x, layout_y, evidence) VALUES (203001, 200001, 'A', 'CTRL', 1, 0, '[[CTRL]] + a letter: control code 1.', 1.25, 2, 'MANUAL');
INSERT INTO key_code (id, layer_id, key, modifier, code, is_modifier, notes, layout_x, layout_y, is_keycap, evidence) VALUES (203002, 200001, 'B', NULL, 66, 0, NULL, 5.75, 3, 1, 'MANUAL');
INSERT INTO key_code (id, layer_id, key, modifier, code, is_modifier, notes, layout_x, layout_y, evidence) VALUES (203003, 200001, 'B', 'CTRL', 2, 0, '[[CTRL]] + a letter: control code 2.', 5.75, 3, 'MANUAL');
INSERT INTO key_code (id, layer_id, key, modifier, code, is_modifier, notes, layout_x, layout_y, is_keycap, evidence) VALUES (203004, 200001, 'C', NULL, 67, 0, NULL, 3.75, 3, 1, 'MANUAL');
INSERT INTO key_code (id, layer_id, key, modifier, code, is_modifier, notes, layout_x, layout_y, evidence) VALUES (203005, 200001, 'C', 'CTRL', 3, 0, '[[CTRL]] + a letter: control code 3.', 3.75, 3, 'MANUAL');
INSERT INTO key_code (id, layer_id, key, modifier, code, is_modifier, notes, layout_x, layout_y, is_keycap, evidence) VALUES (203006, 200001, 'D', NULL, 68, 0, NULL, 3.25, 2, 1, 'MANUAL');
INSERT INTO key_code (id, layer_id, key, modifier, code, is_modifier, notes, layout_x, layout_y, evidence) VALUES (203007, 200001, 'D', 'CTRL', 4, 0, '[[CTRL]] + a letter: control code 4. Keytop of 1963: EOT printed above the key. [15] Fig. 7-12', 3.25, 2, 'MANUAL');
INSERT INTO key_code (id, layer_id, key, modifier, code, is_modifier, notes, layout_x, layout_y, is_keycap, evidence) VALUES (203008, 200001, 'E', NULL, 69, 0, NULL, 3.0, 1, 1, 'MANUAL');
INSERT INTO key_code (id, layer_id, key, modifier, code, is_modifier, notes, layout_x, layout_y, evidence) VALUES (203009, 200001, 'E', 'CTRL', 5, 0, '[[CTRL]] + a letter: control code 5. Keytop of 1963: WRU printed above the key. [15] Fig. 7-12', 3.0, 1, 'MANUAL');
INSERT INTO key_code (id, layer_id, key, modifier, code, is_modifier, notes, layout_x, layout_y, is_keycap, evidence) VALUES (203010, 200001, 'F', NULL, 70, 0, NULL, 4.25, 2, 1, 'MANUAL');
INSERT INTO key_code (id, layer_id, key, modifier, code, is_modifier, notes, layout_x, layout_y, evidence) VALUES (203011, 200001, 'F', 'CTRL', 6, 0, '[[CTRL]] + a letter: control code 6. Keytop of 1963: RU printed above the key. [15] Fig. 7-12', 4.25, 2, 'MANUAL');
INSERT INTO key_code (id, layer_id, key, modifier, code, is_modifier, notes, layout_x, layout_y, is_keycap, evidence) VALUES (203012, 200001, 'G', NULL, 71, 0, NULL, 5.25, 2, 1, 'MANUAL');
INSERT INTO key_code (id, layer_id, key, modifier, code, is_modifier, notes, layout_x, layout_y, evidence) VALUES (203013, 200001, 'G', 'CTRL', 7, 0, '[[CTRL]] + a letter: control code 7. Keytop of 1963: BELL printed above the key. [15] Fig. 7-12', 5.25, 2, 'MANUAL');
INSERT INTO key_code (id, layer_id, key, modifier, code, is_modifier, notes, layout_x, layout_y, is_keycap, evidence) VALUES (203014, 200001, 'H', NULL, 72, 0, NULL, 6.25, 2, 1, 'MANUAL');
INSERT INTO key_code (id, layer_id, key, modifier, code, is_modifier, notes, layout_x, layout_y, evidence) VALUES (203015, 200001, 'H', 'CTRL', 8, 0, '[[CTRL]] + a letter: control code 8.', 6.25, 2, 'MANUAL');
INSERT INTO key_code (id, layer_id, key, modifier, code, is_modifier, notes, layout_x, layout_y, is_keycap, evidence) VALUES (203016, 200001, 'I', NULL, 73, 0, NULL, 8.0, 1, 1, 'MANUAL');
INSERT INTO key_code (id, layer_id, key, modifier, code, is_modifier, notes, layout_x, layout_y, evidence) VALUES (203017, 200001, 'I', 'CTRL', 9, 0, '[[CTRL]] + a letter: control code 9. Keytop of 1963: TAB printed above the key. [15] Fig. 7-12', 8.0, 1, 'MANUAL');
INSERT INTO key_code (id, layer_id, key, modifier, code, is_modifier, notes, layout_x, layout_y, is_keycap, evidence) VALUES (203018, 200001, 'J', NULL, 74, 0, NULL, 7.25, 2, 1, 'MANUAL');
INSERT INTO key_code (id, layer_id, key, modifier, code, is_modifier, notes, layout_x, layout_y, evidence) VALUES (203019, 200001, 'J', 'CTRL', 10, 0, '[[CTRL]] + a letter: control code 10.', 7.25, 2, 'MANUAL');
INSERT INTO key_code (id, layer_id, key, modifier, code, is_modifier, notes, layout_x, layout_y, is_keycap, evidence) VALUES (203020, 200001, 'K', NULL, 75, 0, NULL, 8.25, 2, 1, 'MANUAL');
INSERT INTO key_code (id, layer_id, key, modifier, code, is_modifier, notes, layout_x, layout_y, evidence) VALUES (203021, 200001, 'K', 'CTRL', 11, 0, '[[CTRL]] + a letter: control code 11. Keytop of 1963: VT printed above the key. [15] Fig. 7-12', 8.25, 2, 'MANUAL');
INSERT INTO key_code (id, layer_id, key, modifier, code, is_modifier, notes, layout_x, layout_y, evidence) VALUES (203022, 200001, 'K', 'SHIFT', 91, 0, '[[SHIFT]] + [[K]] gives the character printed above the key. To verify for the keyboard of 1963: the figure has no legend above the key; the code is that of the figure of 1974. [15] Fig. 7-12', 8.25, 2, 'MANUAL');
INSERT INTO key_code (id, layer_id, key, modifier, code, is_modifier, notes, layout_x, layout_y, evidence) VALUES (203023, 200001, 'K', 'SHIFT + CTRL', 27, 0, 'Note 7: [[SHIFT]] + [[CTRL]] + [[K]]. To verify for the keyboard of 1963: the figure has no legend above the key; the code is that of the figure of 1974. [15] Fig. 7-12', 8.25, 2, 'MANUAL');
INSERT INTO key_code (id, layer_id, key, modifier, code, is_modifier, notes, layout_x, layout_y, is_keycap, evidence) VALUES (203024, 200001, 'L', NULL, 76, 0, NULL, 9.25, 2, 1, 'MANUAL');
INSERT INTO key_code (id, layer_id, key, modifier, code, is_modifier, notes, layout_x, layout_y, evidence) VALUES (203025, 200001, 'L', 'CTRL', 12, 0, '[[CTRL]] + a letter: control code 12. Keytop of 1963: FORM printed above the key. [15] Fig. 7-12', 9.25, 2, 'MANUAL');
INSERT INTO key_code (id, layer_id, key, modifier, code, is_modifier, notes, layout_x, layout_y, evidence) VALUES (203026, 200001, 'L', 'SHIFT', 92, 0, '[[SHIFT]] + [[L]] gives the character printed above the key. To verify for the keyboard of 1963: the figure has no legend above the key; the code is that of the figure of 1974. [15] Fig. 7-12', 9.25, 2, 'MANUAL');
INSERT INTO key_code (id, layer_id, key, modifier, code, is_modifier, notes, layout_x, layout_y, evidence) VALUES (203027, 200001, 'L', 'SHIFT + CTRL', 28, 0, 'Note 7: [[SHIFT]] + [[CTRL]] + [[L]]. To verify for the keyboard of 1963: the figure has no legend above the key; the code is that of the figure of 1974. [15] Fig. 7-12', 9.25, 2, 'MANUAL');
INSERT INTO key_code (id, layer_id, key, modifier, code, is_modifier, notes, layout_x, layout_y, is_keycap, evidence) VALUES (203028, 200001, 'M', NULL, 77, 0, NULL, 7.75, 3, 1, 'MANUAL');
INSERT INTO key_code (id, layer_id, key, modifier, code, is_modifier, notes, layout_x, layout_y, evidence) VALUES (203029, 200001, 'M', 'CTRL', 13, 0, '[[CTRL]] + a letter: control code 13.', 7.75, 3, 'MANUAL');
INSERT INTO key_code (id, layer_id, key, modifier, code, is_modifier, notes, layout_x, layout_y, evidence) VALUES (203030, 200001, 'M', 'SHIFT', 93, 0, '[[SHIFT]] + [[M]] gives the character printed above the key. To verify for the keyboard of 1963: the figure has no legend above the key; the code is that of the figure of 1974. [15] Fig. 7-12', 7.75, 3, 'MANUAL');
INSERT INTO key_code (id, layer_id, key, modifier, code, is_modifier, notes, layout_x, layout_y, evidence) VALUES (203031, 200001, 'M', 'SHIFT + CTRL', 29, 0, 'Note 7: [[SHIFT]] + [[CTRL]] + [[M]]. To verify for the keyboard of 1963: the figure has no legend above the key; the code is that of the figure of 1974. [15] Fig. 7-12', 7.75, 3, 'MANUAL');
INSERT INTO key_code (id, layer_id, key, modifier, code, is_modifier, notes, layout_x, layout_y, is_keycap, evidence) VALUES (203032, 200001, 'N', NULL, 78, 0, 'Keytop of 1963: ↑ printed above the key. [15] Fig. 7-12', 6.75, 3, 1, 'MANUAL');
INSERT INTO key_code (id, layer_id, key, modifier, code, is_modifier, notes, layout_x, layout_y, evidence) VALUES (203033, 200001, 'N', 'CTRL', 14, 0, '[[CTRL]] + a letter: control code 14.', 6.75, 3, 'MANUAL');
INSERT INTO key_code (id, layer_id, key, modifier, code, is_modifier, notes, layout_x, layout_y, evidence) VALUES (203034, 200001, 'N', 'SHIFT', 94, 0, '[[SHIFT]] + [[N]] gives the character printed above the key.', 6.75, 3, 'MANUAL');
INSERT INTO key_code (id, layer_id, key, modifier, code, is_modifier, notes, layout_x, layout_y, evidence) VALUES (203035, 200001, 'N', 'SHIFT + CTRL', 30, 0, 'Note 7: [[SHIFT]] + [[CTRL]] + [[N]].', 6.75, 3, 'MANUAL');
INSERT INTO key_code (id, layer_id, key, modifier, code, is_modifier, notes, layout_x, layout_y, is_keycap, evidence) VALUES (203036, 200001, 'O', NULL, 79, 0, 'Keytop of 1963: ← printed above the key. [15] Fig. 7-12', 9.0, 1, 1, 'MANUAL');
INSERT INTO key_code (id, layer_id, key, modifier, code, is_modifier, notes, layout_x, layout_y, evidence) VALUES (203037, 200001, 'O', 'CTRL', 15, 0, '[[CTRL]] + a letter: control code 15.', 9.0, 1, 'MANUAL');
INSERT INTO key_code (id, layer_id, key, modifier, code, is_modifier, notes, layout_x, layout_y, evidence) VALUES (203038, 200001, 'O', 'SHIFT', 95, 0, '[[SHIFT]] + [[O]] gives the character printed above the key.', 9.0, 1, 'MANUAL');
INSERT INTO key_code (id, layer_id, key, modifier, code, is_modifier, notes, layout_x, layout_y, evidence) VALUES (203039, 200001, 'O', 'SHIFT + CTRL', 31, 0, 'Note 7: [[SHIFT]] + [[CTRL]] + [[O]].', 9.0, 1, 'MANUAL');
INSERT INTO key_code (id, layer_id, key, modifier, code, is_modifier, notes, layout_x, layout_y, is_keycap, evidence) VALUES (203040, 200001, 'P', NULL, 80, 0, 'Keytop of 1963: @ printed above the key. [15] Fig. 7-12', 10.0, 1, 1, 'MANUAL');
INSERT INTO key_code (id, layer_id, key, modifier, code, is_modifier, notes, layout_x, layout_y, evidence) VALUES (203041, 200001, 'P', 'CTRL', 16, 0, '[[CTRL]] + a letter: control code 16.', 10.0, 1, 'MANUAL');
INSERT INTO key_code (id, layer_id, key, modifier, code, is_modifier, notes, layout_x, layout_y, evidence) VALUES (203042, 200001, 'P', 'SHIFT', 64, 0, '[[SHIFT]] + [[P]] gives the character printed above the key.', 10.0, 1, 'MANUAL');
INSERT INTO key_code (id, layer_id, key, modifier, code, is_modifier, notes, layout_x, layout_y, evidence) VALUES (203043, 200001, 'P', 'SHIFT + CTRL', 0, 0, 'Note 7: [[SHIFT]] + [[CTRL]] + [[P]].', 10.0, 1, 'MANUAL');
INSERT INTO key_code (id, layer_id, key, modifier, code, is_modifier, notes, layout_x, layout_y, is_keycap, evidence) VALUES (203044, 200001, 'Q', NULL, 81, 0, NULL, 1.0, 1, 1, 'MANUAL');
INSERT INTO key_code (id, layer_id, key, modifier, code, is_modifier, notes, layout_x, layout_y, evidence) VALUES (203045, 200001, 'Q', 'CTRL', 17, 0, '[[CTRL]] + a letter: control code 17.', 1.0, 1, 'MANUAL');
INSERT INTO key_code (id, layer_id, key, modifier, code, is_modifier, notes, layout_x, layout_y, is_keycap, evidence) VALUES (203046, 200001, 'R', NULL, 82, 0, NULL, 4.0, 1, 1, 'MANUAL');
INSERT INTO key_code (id, layer_id, key, modifier, code, is_modifier, notes, layout_x, layout_y, evidence) VALUES (203047, 200001, 'R', 'CTRL', 18, 0, '[[CTRL]] + a letter: control code 18. Keytop of 1963: TAPE printed above the key. [15] Fig. 7-12', 4.0, 1, 'MANUAL');
INSERT INTO key_code (id, layer_id, key, modifier, code, is_modifier, notes, layout_x, layout_y, is_keycap, evidence) VALUES (203048, 200001, 'S', NULL, 83, 0, NULL, 2.25, 2, 1, 'MANUAL');
INSERT INTO key_code (id, layer_id, key, modifier, code, is_modifier, notes, layout_x, layout_y, evidence) VALUES (203049, 200001, 'S', 'CTRL', 19, 0, '[[CTRL]] + a letter: control code 19. Keytop of 1963: X OFF printed above the key. [15] Fig. 7-12', 2.25, 2, 'MANUAL');
INSERT INTO key_code (id, layer_id, key, modifier, code, is_modifier, notes, layout_x, layout_y, is_keycap, evidence) VALUES (203050, 200001, 'T', NULL, 84, 0, NULL, 5.0, 1, 1, 'MANUAL');
INSERT INTO key_code (id, layer_id, key, modifier, code, is_modifier, notes, layout_x, layout_y, evidence) VALUES (203051, 200001, 'T', 'CTRL', 20, 0, '[[CTRL]] + a letter: control code 20. Keytop of 1963: TAPE struck through printed above the key. [15] Fig. 7-12', 5.0, 1, 'MANUAL');
INSERT INTO key_code (id, layer_id, key, modifier, code, is_modifier, notes, layout_x, layout_y, is_keycap, evidence) VALUES (203052, 200001, 'U', NULL, 85, 0, NULL, 7.0, 1, 1, 'MANUAL');
INSERT INTO key_code (id, layer_id, key, modifier, code, is_modifier, notes, layout_x, layout_y, evidence) VALUES (203053, 200001, 'U', 'CTRL', 21, 0, '[[CTRL]] + a letter: control code 21.', 7.0, 1, 'MANUAL');
INSERT INTO key_code (id, layer_id, key, modifier, code, is_modifier, notes, layout_x, layout_y, is_keycap, evidence) VALUES (203054, 200001, 'V', NULL, 86, 0, NULL, 4.75, 3, 1, 'MANUAL');
INSERT INTO key_code (id, layer_id, key, modifier, code, is_modifier, notes, layout_x, layout_y, evidence) VALUES (203055, 200001, 'V', 'CTRL', 22, 0, '[[CTRL]] + a letter: control code 22.', 4.75, 3, 'MANUAL');
INSERT INTO key_code (id, layer_id, key, modifier, code, is_modifier, notes, layout_x, layout_y, is_keycap, evidence) VALUES (203056, 200001, 'W', NULL, 87, 0, NULL, 2.0, 1, 1, 'MANUAL');
INSERT INTO key_code (id, layer_id, key, modifier, code, is_modifier, notes, layout_x, layout_y, evidence) VALUES (203057, 200001, 'W', 'CTRL', 23, 0, '[[CTRL]] + a letter: control code 23.', 2.0, 1, 'MANUAL');
INSERT INTO key_code (id, layer_id, key, modifier, code, is_modifier, notes, layout_x, layout_y, is_keycap, evidence) VALUES (203058, 200001, 'X', NULL, 88, 0, NULL, 2.75, 3, 1, 'MANUAL');
INSERT INTO key_code (id, layer_id, key, modifier, code, is_modifier, notes, layout_x, layout_y, evidence) VALUES (203059, 200001, 'X', 'CTRL', 24, 0, '[[CTRL]] + a letter: control code 24.', 2.75, 3, 'MANUAL');
INSERT INTO key_code (id, layer_id, key, modifier, code, is_modifier, notes, layout_x, layout_y, is_keycap, evidence) VALUES (203060, 200001, 'Y', NULL, 89, 0, NULL, 6.0, 1, 1, 'MANUAL');
INSERT INTO key_code (id, layer_id, key, modifier, code, is_modifier, notes, layout_x, layout_y, evidence) VALUES (203061, 200001, 'Y', 'CTRL', 25, 0, '[[CTRL]] + a letter: control code 25.', 6.0, 1, 'MANUAL');
INSERT INTO key_code (id, layer_id, key, modifier, code, is_modifier, notes, layout_x, layout_y, is_keycap, evidence) VALUES (203062, 200001, 'Z', NULL, 90, 0, NULL, 1.75, 3, 1, 'MANUAL');
INSERT INTO key_code (id, layer_id, key, modifier, code, is_modifier, notes, layout_x, layout_y, evidence) VALUES (203063, 200001, 'Z', 'CTRL', 26, 0, '[[CTRL]] + a letter: control code 26.', 1.75, 3, 'MANUAL');
INSERT INTO key_code (id, layer_id, key, modifier, code, is_modifier, notes, layout_x, layout_y, is_keycap, evidence) VALUES (203064, 200001, '1', NULL, 49, 0, 'Keytop of 1963: ! printed above the key. [15] Fig. 7-12', 0.5, 0, 1, 'MANUAL');
INSERT INTO key_code (id, layer_id, key, modifier, code, is_modifier, notes, layout_x, layout_y, evidence) VALUES (203065, 200001, '1', 'SHIFT', 33, 0, NULL, 0.5, 0, 'MANUAL');
INSERT INTO key_code (id, layer_id, key, modifier, code, is_modifier, notes, layout_x, layout_y, is_keycap, evidence) VALUES (203066, 200001, '2', NULL, 50, 0, 'Keytop of 1963: " printed above the key. [15] Fig. 7-12', 1.5, 0, 1, 'MANUAL');
INSERT INTO key_code (id, layer_id, key, modifier, code, is_modifier, notes, layout_x, layout_y, evidence) VALUES (203067, 200001, '2', 'SHIFT', 34, 0, NULL, 1.5, 0, 'MANUAL');
INSERT INTO key_code (id, layer_id, key, modifier, code, is_modifier, notes, layout_x, layout_y, is_keycap, evidence) VALUES (203068, 200001, '3', NULL, 51, 0, 'Keytop of 1963: # printed above the key. [15] Fig. 7-12', 2.5, 0, 1, 'MANUAL');
INSERT INTO key_code (id, layer_id, key, modifier, code, is_modifier, notes, layout_x, layout_y, evidence) VALUES (203069, 200001, '3', 'SHIFT', 35, 0, NULL, 2.5, 0, 'MANUAL');
INSERT INTO key_code (id, layer_id, key, modifier, code, is_modifier, notes, layout_x, layout_y, is_keycap, evidence) VALUES (203070, 200001, '4', NULL, 52, 0, 'Keytop of 1963: $ printed above the key. [15] Fig. 7-12', 3.5, 0, 1, 'MANUAL');
INSERT INTO key_code (id, layer_id, key, modifier, code, is_modifier, notes, layout_x, layout_y, evidence) VALUES (203071, 200001, '4', 'SHIFT', 36, 0, NULL, 3.5, 0, 'MANUAL');
INSERT INTO key_code (id, layer_id, key, modifier, code, is_modifier, notes, layout_x, layout_y, is_keycap, evidence) VALUES (203072, 200001, '5', NULL, 53, 0, 'Keytop of 1963: % printed above the key. [15] Fig. 7-12', 4.5, 0, 1, 'MANUAL');
INSERT INTO key_code (id, layer_id, key, modifier, code, is_modifier, notes, layout_x, layout_y, evidence) VALUES (203073, 200001, '5', 'SHIFT', 37, 0, NULL, 4.5, 0, 'MANUAL');
INSERT INTO key_code (id, layer_id, key, modifier, code, is_modifier, notes, layout_x, layout_y, is_keycap, evidence) VALUES (203074, 200001, '6', NULL, 54, 0, 'Keytop of 1963: & printed above the key. [15] Fig. 7-12', 5.5, 0, 1, 'MANUAL');
INSERT INTO key_code (id, layer_id, key, modifier, code, is_modifier, notes, layout_x, layout_y, evidence) VALUES (203075, 200001, '6', 'SHIFT', 38, 0, NULL, 5.5, 0, 'MANUAL');
INSERT INTO key_code (id, layer_id, key, modifier, code, is_modifier, notes, layout_x, layout_y, is_keycap, evidence) VALUES (203076, 200001, '7', NULL, 55, 0, 'Keytop of 1963: '' printed above the key. [15] Fig. 7-12', 6.5, 0, 1, 'MANUAL');
INSERT INTO key_code (id, layer_id, key, modifier, code, is_modifier, notes, layout_x, layout_y, evidence) VALUES (203077, 200001, '7', 'SHIFT', 39, 0, NULL, 6.5, 0, 'MANUAL');
INSERT INTO key_code (id, layer_id, key, modifier, code, is_modifier, notes, layout_x, layout_y, is_keycap, evidence) VALUES (203078, 200001, '8', NULL, 56, 0, 'Keytop of 1963: ( printed above the key. [15] Fig. 7-12', 7.5, 0, 1, 'MANUAL');
INSERT INTO key_code (id, layer_id, key, modifier, code, is_modifier, notes, layout_x, layout_y, evidence) VALUES (203079, 200001, '8', 'SHIFT', 40, 0, NULL, 7.5, 0, 'MANUAL');
INSERT INTO key_code (id, layer_id, key, modifier, code, is_modifier, notes, layout_x, layout_y, is_keycap, evidence) VALUES (203080, 200001, '9', NULL, 57, 0, 'Keytop of 1963: ) printed above the key. [15] Fig. 7-12', 8.5, 0, 1, 'MANUAL');
INSERT INTO key_code (id, layer_id, key, modifier, code, is_modifier, notes, layout_x, layout_y, evidence) VALUES (203081, 200001, '9', 'SHIFT', 41, 0, NULL, 8.5, 0, 'MANUAL');
INSERT INTO key_code (id, layer_id, key, modifier, code, is_modifier, notes, layout_x, layout_y, is_keycap, evidence) VALUES (203082, 200001, '0', NULL, 48, 0, 'SHIFT and CTRL are both locked out on this key. Keytop of 1963: a filled circle (no character) printed above the key. [15] Fig. 7-12', 9.5, 0, 1, 'MANUAL');
INSERT INTO key_code (id, layer_id, key, modifier, code, is_modifier, notes, layout_x, layout_y, is_keycap, evidence) VALUES (203083, 200001, ':', NULL, 58, 0, 'Keytop of 1963: * printed above the key. [15] Fig. 7-12', 10.5, 0, 1, 'MANUAL');
INSERT INTO key_code (id, layer_id, key, modifier, code, is_modifier, notes, layout_x, layout_y, evidence) VALUES (203084, 200001, ':', 'SHIFT', 42, 0, NULL, 10.5, 0, 'MANUAL');
INSERT INTO key_code (id, layer_id, key, modifier, code, is_modifier, notes, layout_x, layout_y, is_keycap, evidence) VALUES (203085, 200001, '-', NULL, 45, 0, 'Keytop of 1963: = printed above the key. [15] Fig. 7-12', 11.5, 0, 1, 'MANUAL');
INSERT INTO key_code (id, layer_id, key, modifier, code, is_modifier, notes, layout_x, layout_y, evidence) VALUES (203086, 200001, '-', 'SHIFT', 61, 0, NULL, 11.5, 0, 'MANUAL');
INSERT INTO key_code (id, layer_id, key, modifier, code, is_modifier, notes, layout_x, layout_y, is_keycap, evidence) VALUES (203087, 200001, ';', NULL, 59, 0, 'Keytop of 1963: + printed above the key. [15] Fig. 7-12', 10.25, 2, 1, 'MANUAL');
INSERT INTO key_code (id, layer_id, key, modifier, code, is_modifier, notes, layout_x, layout_y, evidence) VALUES (203088, 200001, ';', 'SHIFT', 43, 0, NULL, 10.25, 2, 'MANUAL');
INSERT INTO key_code (id, layer_id, key, modifier, code, is_modifier, notes, layout_x, layout_y, is_keycap, evidence) VALUES (203089, 200001, ',', NULL, 44, 0, 'Keytop of 1963: < printed above the key. [15] Fig. 7-12', 8.75, 3, 1, 'MANUAL');
INSERT INTO key_code (id, layer_id, key, modifier, code, is_modifier, notes, layout_x, layout_y, evidence) VALUES (203090, 200001, ',', 'SHIFT', 60, 0, NULL, 8.75, 3, 'MANUAL');
INSERT INTO key_code (id, layer_id, key, modifier, code, is_modifier, notes, layout_x, layout_y, is_keycap, evidence) VALUES (203091, 200001, '.', NULL, 46, 0, 'Keytop of 1963: > printed above the key. [15] Fig. 7-12', 9.75, 3, 1, 'MANUAL');
INSERT INTO key_code (id, layer_id, key, modifier, code, is_modifier, notes, layout_x, layout_y, evidence) VALUES (203092, 200001, '.', 'SHIFT', 62, 0, NULL, 9.75, 3, 'MANUAL');
INSERT INTO key_code (id, layer_id, key, modifier, code, is_modifier, notes, layout_x, layout_y, is_keycap, evidence) VALUES (203093, 200001, '/', NULL, 47, 0, 'Keytop of 1963: ? printed above the key. [15] Fig. 7-12', 10.75, 3, 1, 'MANUAL');
INSERT INTO key_code (id, layer_id, key, modifier, code, is_modifier, notes, layout_x, layout_y, evidence) VALUES (203094, 200001, '/', 'SHIFT', 63, 0, NULL, 10.75, 3, 'MANUAL');
INSERT INTO key_code (id, layer_id, key, modifier, code, is_modifier, notes, layout_x, layout_y, layout_width, is_keycap, evidence) VALUES (203095, 200001, 'SPACE', NULL, 32, 0, 'SHIFT and CTRL are both locked out on this key.', 5.0, 4, 4, 1, 'MANUAL');
INSERT INTO key_code (id, layer_id, key, modifier, code, is_modifier, notes, layout_x, layout_y, is_keycap, evidence) VALUES (203096, 200001, 'RETURN', NULL, 13, 0, 'Dedicated key: the same code as [[CTRL]] + [[M]].', 12.0, 1, 1, 'MANUAL');
INSERT INTO key_code (id, layer_id, key, modifier, code, is_modifier, notes, layout_x, layout_y, is_keycap, evidence) VALUES (203097, 200001, 'LINE FEED', NULL, 10, 0, 'Dedicated key: the same code as [[CTRL]] + [[J]].', 11.0, 1, 1, 'MANUAL');
INSERT INTO key_code (id, layer_id, key, modifier, code, is_modifier, notes, evidence) VALUES (203098, 200001, 'ESC', NULL, 27, 0, 'Note 6: [[ESC]] is sent by the ESC key of the keyboard of 1974, or by [[SHIFT]] + [[CTRL]] + [[K]]. The keyboard of 1963 has no ESC key (ALT MODE is where the keyboard of 1974 has it): the code comes from [[SHIFT]] + [[CTRL]] + [[K]]; no position.', 'MANUAL');
INSERT INTO key_code (id, layer_id, key, modifier, code, is_modifier, notes, machine_id, layout_x, layout_y, is_keycap, evidence) VALUES (203099, 200001, 'ALT MODE', NULL, 125, 0, 'Note 5: on non-parity keyboards the ALT MODE key generates this code, which is not [[ESC]] ($1B). ALT MODE was the name of code $7D in ASCII-1963. The first key of the Q row on the keyboard of 1963. [15] Fig. 7-12', 200001, 0.0, 1, 1, 'MANUAL');
INSERT INTO key_code (id, layer_id, key, modifier, code, is_modifier, notes, machine_id, evidence) VALUES (203100, 200001, '←', NULL, 95, 0, 'The left arrow of the manuals [1] p. 16, [2] p. 16: the character printed above the O key, so the same code as [[SHIFT]] + [[O]]; it erases the last character typed.', 200001, 'MANUAL');
INSERT INTO key_code (id, layer_id, key, modifier, code, is_modifier, notes, machine_id, layout_x, layout_y, is_keycap, evidence) VALUES (203101, 200001, 'ALT MODE', NULL, 125, 0, 'Note 5: on non-parity keyboards the ALT MODE key generates this code, which is not [[ESC]] ($1B). ALT MODE was the name of code $7D in ASCII-1963. The first key of the Q row on the keyboard of 1963. [15] Fig. 7-12', 200002, 0.0, 1, 1, 'MANUAL');
INSERT INTO key_code (id, layer_id, key, modifier, code, is_modifier, notes, machine_id, evidence) VALUES (203102, 200001, '←', NULL, 95, 0, 'The left arrow of the manuals [1] p. 16, [2] p. 16: the character printed above the O key, so the same code as [[SHIFT]] + [[O]]; it erases the last character typed.', 200002, 'MANUAL');
INSERT INTO key_code (id, layer_id, key, modifier, code, is_modifier, notes, machine_id, layout_x, layout_y, is_keycap, evidence) VALUES (203103, 200001, 'ALT MODE', NULL, 125, 0, 'Note 5: on non-parity keyboards the ALT MODE key generates this code, which is not [[ESC]] ($1B). ALT MODE was the name of code $7D in ASCII-1963. The first key of the Q row on the keyboard of 1963. [15] Fig. 7-12', 200003, 0.0, 1, 1, 'MANUAL');
INSERT INTO key_code (id, layer_id, key, modifier, code, is_modifier, notes, machine_id, evidence) VALUES (203104, 200001, '←', NULL, 95, 0, 'The left arrow of the manuals [1] p. 16, [2] p. 16: the character printed above the O key, so the same code as [[SHIFT]] + [[O]]; it erases the last character typed.', 200003, 'MANUAL');
INSERT INTO key_code (id, layer_id, key, modifier, code, is_modifier, notes, layout_x, layout_y, is_keycap, evidence) VALUES (203105, 200001, 'RUB OUT', NULL, 127, 0, 'Blocked by CTRL. Printed RUB OUT on the keyboard of 1963, DELETE on the keyboard of 1974. [15] Fig. 7-12', 11.25, 2, 1, 'MANUAL');
INSERT INTO key_code (id, layer_id, key, modifier, code, is_modifier, notes, layout_x, layout_y, is_keycap, evidence) VALUES (203106, 200001, 'REPT', NULL, NULL, 0, 'Repeats the character being sent while it is held; no code of its own (5.16). Not drawn in the figure of the keyboard of 1963; seen on the photograph of an ALT MODE keyboard. [15] Fig. 7-12 [16]', 12.25, 2, 1, 'MANUAL');
INSERT INTO key_code (id, layer_id, key, modifier, code, is_modifier, notes, layout_x, layout_y, is_keycap, evidence) VALUES (203107, 200001, 'BREAK', NULL, NULL, 0, 'Opens the line (a long space), no code (5.15). Not drawn in the figure of the keyboard of 1963; seen on the photograph of an ALT MODE keyboard. [15] Fig. 7-12 [16]', 13.25, 2, 1, 'MANUAL');
INSERT INTO key_code (id, layer_id, key, modifier, code, is_modifier, notes, layout_x, layout_y, is_keycap, evidence) VALUES (203108, 200001, 'HERE IS', NULL, NULL, 0, 'Starts the local answerback of the typing unit; no code is sent by the keyboard (5.17). Not drawn in the figure of the keyboard of 1963; seen on the photograph of an ALT MODE keyboard. [15] Fig. 7-12 [16]', 12.5, 0, 1, 'MANUAL');
INSERT INTO key_code (id, layer_id, key, modifier, code, is_modifier, notes, key_instance, layout_x, layout_y, is_keycap, evidence) VALUES (203109, 200001, 'SHIFT', NULL, NULL, 1, 'Inverts code element 5. Two keys that work the same, a left one and a right one.', 'LEFT', 0.75, 3, 1, 'MANUAL');
INSERT INTO key_code (id, layer_id, key, modifier, code, is_modifier, notes, key_instance, layout_x, layout_y, is_keycap, evidence) VALUES (203110, 200001, 'SHIFT', NULL, NULL, 1, 'Inverts code element 5. Two keys that work the same, a left one and a right one.', 'RIGHT', 11.75, 3, 1, 'MANUAL');
INSERT INTO key_code (id, layer_id, key, modifier, code, is_modifier, notes, layout_x, layout_y, is_keycap, evidence) VALUES (203111, 200001, 'CTRL', NULL, NULL, 1, 'Clears code element 7 and blocks the keys with element 6 set.', 0.25, 2, 1, 'MANUAL');
INSERT INTO control_structure (id, layer_id, kind_id, storage, location, frame_size, depth_limit, max_depth, overflow_error, underflow_error, description, evidence, operation, redefines_id) VALUES (204001, 200001, 1, NULL, NULL, NULL, NULL, NULL, 'TOO_MANY_LOOPS', 'NOT_MATCH_WITH_FOR', 'Both checks are made while compiling: no more than 26 FOR statements in a program (TOO MANY LOOPS counts statements, not open loops), and loops nested, never crossed, each NEXT with the variable of its FOR (NOT MATCH WITH FOR, FOR WITHOUT NEXT) [2] pp. 53-55, from the 2nd edition manual. Where the loop is kept while the program runs is not documented.', 'MANUAL', 'ADD', NULL);
INSERT INTO control_structure (id, layer_id, kind_id, storage, location, frame_size, depth_limit, max_depth, overflow_error, underflow_error, description, evidence, operation, redefines_id) VALUES (204002, 200001, 2, NULL, NULL, NULL, 'FIXED', 1, NULL, 'ILLEGAL_RETURN', 'One level only: a GOSUB inside a subroutine "just won''t work", and no error is given for it [2] p. 43. RETURN before any GOSUB: ILLEGAL RETURN, found while compiling [2] App. A. Taken from the 2nd edition (Part II of [1] is missing). Kurtz [9] writes that GOSUB used a stack for the return address; the compiler of February 1965 (DTSS-Win) nests GOSUBs.', 'MANUAL', 'ADD', NULL);
INSERT INTO control_structure (id, layer_id, kind_id, storage, location, frame_size, depth_limit, max_depth, overflow_error, underflow_error, description, evidence, operation, redefines_id) VALUES (204003, 200001, 6, NULL, NULL, NULL, NULL, NULL, NULL, NULL, 'DEF FNA to FNZ: up to 26 functions of exactly one argument, on one line, anywhere in the program [1] p. 13, [9]. Where the argument is kept during the call is not documented.', 'MANUAL', 'ADD', NULL);
INSERT INTO table_status (table_kind_id, layer_id, status, notes) SELECT id, 200001, 'NOT_APPLICABLE', 'No statement names a device: the output goes to the Teletype, or to the high-speed printer in Card BASIC [2] p. 50, and the input comes from the keyboard or from the cards.' FROM table_kind WHERE code = 'DEVICE_CODES';
INSERT INTO table_status (table_kind_id, layer_id, status, notes) SELECT id, 200001, 'COMPLETE', 'The codes of the Teletype ASR-33 terminal, a firmware shared with the Altair (data/asr33.py) (ASCII-1963, 64 printable characters, upper case only [10]; DTSS-Win accepts the commands OLD, NEW, LIST and RUN typed in lower case, but a program line typed in lower case loses its letters: `10 pRINT 5` is compiled as `10 RINT 5` and gives ILLEGAL INSTRUCTION IN 10, `10 print 1+12` becomes line 101 with the statement `+12` (log of 2026-11-29; deduced: the lower case letters reach the compiler with codes that the table s2 deletes, like the blanks)), as the terminal handles them: the printer decodes eight control codes (ENQ, BEL, LF, CR, DC1-DC4) with its function levers and ignores the others; NUL and RUB-OUT are punched on tape (information supplied by the editor). The table of CHANGE in the 4th edition [4] p. 68 gives the same codes. The internal code of the GE-235 is not entered. DTSS-Win keeps statements typed in lower case in the listing but rejects them at RUN (`ILLEGAL INSTRUCTION IN 10`); it prints ( and [ of a label alike, as [.' FROM table_kind WHERE code = 'CHARACTER_CODES';
INSERT INTO table_status (table_kind_id, layer_id, status, notes) SELECT id, 200001, 'COMPLETE', 'The keyboard of the Teletype Model 33 (non-parity), which the GE machines used as terminal: planes none, [[SHIFT]], [[CTRL]], [[SHIFT]] + [[CTRL]]. Only the combinations that send a code have a row (the others are locked out); the code is the 7-bit one, the eighth bit is always marking. [[ALT MODE]] ($7D) and [[ESC]] ($1B) are two keys. No statement reads the keyboard: INPUT reads whole lines. Card BASIC has no keyboard (cards): this table does not apply to it. [Teletype 33 Keyboard 574-121-100TC]' FROM table_kind WHERE code = 'KEYBOARD_CODES';
INSERT INTO table_status (table_kind_id, layer_id, status, notes) SELECT id, 200001, 'PARTIAL', 'Printed with the line number: `ILLEGAL FORMULA IN 30` [1] p. 19 (some messages without it, e.g. `NO DATA`). The May manual shows five messages; the others are from [2]. No statement traps errors. Deduced from the lists of statements [1] [2] [3] [4].' FROM table_kind WHERE code = 'ERRORS';
INSERT INTO table_status (table_kind_id, layer_id, status, notes) SELECT id, 200001, 'COMPLETE', 'Parentheses, then the change of sign (before the power, source [6]), the power, * and /, + and -, left to right at the same level [2] p. 10.' FROM table_kind WHERE code = 'OPERATOR_PRECEDENCE';
INSERT INTO table_status (table_kind_id, layer_id, status, notes) SELECT id, 200001, 'TO_DO', 'Compiled program: to be taken from the listings [7]. The manuals do not describe the memory of the time-sharing system: no memory areas or pointers are entered.' FROM table_kind WHERE code = 'VARIABLE_LAYOUT';
INSERT INTO table_status (table_kind_id, layer_id, status, notes) SELECT id, 200001, 'TO_DO', 'The program is kept as text; its format on the disk is to be taken from the listings [7].' FROM table_kind WHERE code = 'PROGRAM_LAYOUT';
INSERT INTO table_status (table_kind_id, layer_id, status, notes) SELECT id, 200001, 'NOT_APPLICABLE', 'No sound.' FROM table_kind WHERE code = 'MUSICAL_NOTES';
INSERT INTO table_status (table_kind_id, layer_id, status, notes) SELECT id, 200001, 'PARTIAL', 'FOR, GOSUB and DEF FN with their errors and depth, from the manuals ([2] for what Part II of [1] would have said). Compiled program: where the state is kept is not documented (the listings [7] may say).' FROM table_kind WHERE code = 'CONTROL_STRUCTURES';
INSERT INTO table_status (table_kind_id, layer_id, status, notes) SELECT id, 200001, 'COMPLETE', 'Class NONE: the line is retyped whole. Keys of the Teletype [1] p. 16.' FROM table_kind WHERE code = 'EDITING';
INSERT INTO editor_config (id, layer_id, code, name, editor_class, edit_entry_id, is_default, position, notes, evidence, operation, redefines_id) VALUES (207000, 200001, 'TELETYPE', 'Teletype line', 'NONE', NULL, 1, 1, NULL, 'INFERRED', 'ADD', NULL);
INSERT INTO editor_row (id, config_id, part, operation_id, position, key_code_id, notes, evidence) SELECT 2070001, 207000, 'ENTRY', id, 1, 203100, 'Pushed several times, one character each.', 'MANUAL' FROM editor_operation WHERE code = 'DELETE_CHAR';
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280056, 'editor_row', 2070001, 200001, '16', NULL);
INSERT INTO editor_row (id, config_id, part, operation_id, position, key_code_id, notes, evidence) SELECT 2070002, 207000, 'ENTRY', id, 2, 203099, 'Pushed instead of RETURN.', 'MANUAL' FROM editor_operation WHERE code = 'CANCEL_LINE';
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280057, 'editor_row', 2070002, 200001, '16', NULL);
INSERT INTO editor_row (id, config_id, part, operation_id, position, key_code_id, notes, evidence) SELECT 2070003, 207000, 'ENTRY', id, 3, 203096, 'The computer ignores a line until it is pushed.', 'MANUAL' FROM editor_operation WHERE code = 'END_LINE';
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280058, 'editor_row', 2070003, 200001, '16', NULL);
INSERT INTO data_type (id, layer_id, code, name, suffix, standard_type_id, is_bcd, variable_use, type_class_id, minimum, maximum, max_length, precision, operation, redefines_id, notes, evidence) VALUES (200001, 200001, 'LONG', 'Long integer', NULL, 4, 0, 'NONE', 2, NULL, NULL, NULL, NULL, 'ADD', NULL, 'Not a type of variables: the type of the line numbers, which go up to 99999 and so do not fit 16 bits (more than 65535).', 'MANUAL');
INSERT INTO data_type (id, layer_id, code, name, suffix, standard_type_id, is_bcd, point_kind, mantissa_bits, exponent_bits, exponent_min, exponent_max, is_signed, signed_evidence, type_class_id, minimum, maximum, max_length, precision, operation, redefines_id, notes, evidence) VALUES (200002, 200001, 'REAL', 'Number', NULL, 6, 0, 'FLOATING', 30, 9, -256, 255, 1, 'MANUAL', 3, -5.7896e+76, 5.7896e+76, NULL, NULL, 'ADD', NULL, 'Floating point on the GE-225/235: about 30 bits of mantissa (DTSS-Win, 2026-12-18: 2^29 + 1 differs from 2^29 but 2^30 + 1 does not differ from 2^30, tests T515-T516; 5.78E76 is accepted and 5.79E76 gives OVERFLOW, T507-T510) (up to 9 digits, "the limit of accuracy of the computer"), binary exponent from -256 to 255 [6], so magnitudes from about 4.31809E-78 to 5.78960E76 (the limits as printed). [3] p. 37 A constant has up to 9 digits, a decimal point and a minus sign, and can be followed by E and a power of ten: `5E1`, `2.39E-12` [1] p. 5.', 'MANUAL');
INSERT INTO variable_kind (id, layer_id, code, name, data_type_id, dimensions, name_rule, name_pattern, max_name_length, significant_chars, examples, notes, operation, role, redefines_id, evidence) VALUES (200001, 200001, 'NUMERIC', 'Variable', 200002, 0, 'one letter, or one letter followed by one digit', '^[A-Z][0-9]?$', 2, 0, 'A, X, N5, X0, K9', '286 names. Only capital letters exist on the Teletype [1] p. 5. The manual does not say what an unassigned variable holds; Kurtz [9] says that variables were first set to zero in the 4th edition.', 'ADD', 'GENERAL', NULL, 'MANUAL');
INSERT INTO variable_kind (id, layer_id, code, name, data_type_id, dimensions, name_rule, name_pattern, max_name_length, significant_chars, examples, notes, operation, role, redefines_id, evidence) VALUES (200002, 200001, 'LOOP_VAR', 'Control loop variable', 200002, 0, 'one letter, or one letter followed by one digit', '^[A-Z][0-9]?$', 2, 0, 'I, X, N5', 'The variable of FOR...NEXT: a simple variable, not a list or table element [1] p. 9.', 'ADD', 'LOOP_CONTROL', NULL, 'MANUAL');
INSERT INTO variable_kind (id, layer_id, code, name, data_type_id, dimensions, name_rule, name_pattern, max_name_length, significant_chars, examples, notes, operation, role, redefines_id, evidence) VALUES (200003, 200001, 'FN_PARAM', 'Formal parameter', 200002, 0, 'one letter, or one letter followed by one digit', '^[A-Z][0-9]?$', 2, 0, 'Z, X1', 'The dummy variable in DEF FN.', 'ADD', 'FORMAL_PARAMETER', NULL, 'MANUAL');
INSERT INTO variable_kind (id, layer_id, code, name, data_type_id, dimensions, name_rule, name_pattern, max_name_length, significant_chars, examples, notes, operation, role, redefines_id, evidence) VALUES (200004, 200001, 'FN_NAME', 'User function', 200002, 0, 'FN followed by one letter', '^FN[A-Z]$', 3, 0, 'FNA, FNZ', 'The name of a function defined by DEF: 26 functions at most.', 'ADD', 'USER_FUNCTION', NULL, 'MANUAL');
INSERT INTO variable_kind (id, layer_id, code, name, data_type_id, dimensions, name_rule, name_pattern, max_name_length, significant_chars, examples, notes, operation, role, redefines_id, evidence) VALUES (200005, 200001, 'LIST', 'List', 200002, 1, 'one letter followed by a subscript in parentheses', '^[A-Z]$', 1, 0, 'A(5), B(I+1)', 'A one-dimensional array (vector). Part II of the manual [1] is missing: from the 2nd edition manual [2] and from source [5]. Numbered **from 1** (subscript 0 came with the 2nd edition); Kurtz [9] confirms it.', 'ADD', 'GENERAL', NULL, 'MANUAL');
INSERT INTO variable_kind (id, layer_id, code, name, data_type_id, dimensions, name_rule, name_pattern, max_name_length, significant_chars, examples, notes, operation, role, redefines_id, evidence) VALUES (200006, 200001, 'TABLE', 'Table', 200002, 2, 'one letter followed by two subscripts in parentheses', '^[A-Z]$', 1, 0, 'B(1,1), M(I,J)', 'A two-dimensional array (matrix). Inferred from the 2nd edition manual [2] (Part II of [1] is missing): numbered from 1, as the lists.', 'ADD', 'GENERAL', NULL, 'MANUAL');
INSERT INTO parameter_kind (id, layer_id, code, name, nature, type_class_id, variable_kind_id, data_type_id, notes, evidence, is_line_number, minimum, maximum, condition_value, operation, redefines_id) VALUES (200001, 200001, 'NUM_LITERAL', 'Number', 'LITERAL', 1, NULL, NULL, 'Up to 9 digits, decimal point, sign, E and exponent.', 'MANUAL', 0, NULL, NULL, NULL, 'ADD', NULL);
INSERT INTO parameter_kind (id, layer_id, code, name, nature, type_class_id, variable_kind_id, data_type_id, notes, evidence, is_line_number, minimum, maximum, condition_value, operation, redefines_id) VALUES (200002, 200001, 'LINE_NUMBER', 'Line number', 'LITERAL', 2, NULL, 200001, 'Written as digits.', 'MANUAL', 1, 1, 99999, NULL, 'ADD', NULL);
INSERT INTO parameter_kind (id, layer_id, code, name, nature, type_class_id, variable_kind_id, data_type_id, notes, evidence, is_line_number, minimum, maximum, condition_value, operation, redefines_id) VALUES (200003, 200001, 'LABEL', 'Label', 'LITERAL', 4, NULL, NULL, 'Text in quotes, printed as it is.', 'MANUAL', 0, NULL, NULL, NULL, 'ADD', NULL);
INSERT INTO parameter_kind (id, layer_id, code, name, nature, type_class_id, variable_kind_id, data_type_id, notes, evidence, is_line_number, minimum, maximum, condition_value, operation, redefines_id) VALUES (200004, 200001, 'FN_LETTER', 'Function letter', 'FUNCTION_NAME', NULL, NULL, NULL, 'One letter A-Z, written right after FN: FNA to FNZ.', 'MANUAL', 0, NULL, NULL, NULL, 'ADD', NULL);
INSERT INTO parameter_kind (id, layer_id, code, name, nature, type_class_id, variable_kind_id, data_type_id, notes, evidence, is_line_number, minimum, maximum, condition_value, operation, redefines_id) VALUES (200005, 200001, 'NUM_EXPR', 'Formula', 'EXPRESSION', 1, NULL, NULL, 'Numbers, variables, list and table elements, functions and the operators + - * / ↑, with parentheses.', 'MANUAL', 0, NULL, NULL, NULL, 'ADD', NULL);
INSERT INTO parameter_kind (id, layer_id, code, name, nature, type_class_id, variable_kind_id, data_type_id, notes, evidence, is_line_number, minimum, maximum, condition_value, operation, redefines_id) VALUES (200006, 200001, 'NUM_VAR', 'Variable', 'VARIABLE', NULL, 200001, NULL, NULL, 'MANUAL', 0, NULL, NULL, NULL, 'ADD', NULL);
INSERT INTO parameter_kind (id, layer_id, code, name, nature, type_class_id, variable_kind_id, data_type_id, notes, evidence, is_line_number, minimum, maximum, condition_value, operation, redefines_id) VALUES (200007, 200001, 'LOOP_VAR', 'Loop variable', 'VARIABLE', NULL, 200002, NULL, 'The control variable of FOR and NEXT.', 'MANUAL', 0, NULL, NULL, NULL, 'ADD', NULL);
INSERT INTO parameter_kind (id, layer_id, code, name, nature, type_class_id, variable_kind_id, data_type_id, notes, evidence, is_line_number, minimum, maximum, condition_value, operation, redefines_id) VALUES (200008, 200001, 'FN_ARGUMENT', 'Formal parameter', 'VARIABLE', NULL, 200003, NULL, 'The dummy variable of DEF FN.', 'MANUAL', 0, NULL, NULL, NULL, 'ADD', NULL);
INSERT INTO parameter_kind (id, layer_id, code, name, nature, type_class_id, variable_kind_id, data_type_id, notes, evidence, is_line_number, minimum, maximum, condition_value, operation, redefines_id) VALUES (200009, 200001, 'LIST_ELEMENT', 'List element', 'ARRAY_ELEMENT', NULL, 200005, NULL, 'E.g. A(I).', 'MANUAL', 0, NULL, NULL, NULL, 'ADD', NULL);
INSERT INTO parameter_kind (id, layer_id, code, name, nature, type_class_id, variable_kind_id, data_type_id, notes, evidence, is_line_number, minimum, maximum, condition_value, operation, redefines_id) VALUES (200010, 200001, 'TABLE_ELEMENT', 'Table element', 'ARRAY_ELEMENT', NULL, 200006, NULL, 'E.g. B(I,J).', 'MANUAL', 0, NULL, NULL, NULL, 'ADD', NULL);
INSERT INTO parameter_kind (id, layer_id, code, name, nature, type_class_id, variable_kind_id, data_type_id, notes, evidence, is_line_number, minimum, maximum, condition_value, operation, redefines_id) VALUES (200011, 200001, 'ANY_VAR', 'Variable or element', 'VARIABLE', NULL, NULL, NULL, 'A variable or an element of a list or table.', 'MANUAL', 0, NULL, NULL, NULL, 'ADD', NULL);
INSERT INTO parameter_kind (id, layer_id, code, name, nature, type_class_id, variable_kind_id, data_type_id, notes, evidence, is_line_number, minimum, maximum, condition_value, operation, redefines_id) VALUES (200012, 200001, 'ARRAY_NAME', 'List or table name', 'ARRAY_NAME', NULL, NULL, NULL, 'One letter.', 'MANUAL', 0, NULL, NULL, NULL, 'ADD', NULL);
INSERT INTO parameter_kind (id, layer_id, code, name, nature, type_class_id, variable_kind_id, data_type_id, notes, evidence, is_line_number, minimum, maximum, condition_value, operation, redefines_id) VALUES (200013, 200001, 'CONDITION', 'Relation', 'CONDITION', 1, NULL, NULL, 'Two formulas joined by one relation: = < <= > >= <>. Only after IF; it produces no value.', 'MANUAL', 0, NULL, NULL, 'BOOLEAN', 'ADD', NULL);
INSERT INTO parameter_kind (id, layer_id, code, name, nature, type_class_id, variable_kind_id, data_type_id, notes, evidence, is_line_number, minimum, maximum, condition_value, operation, redefines_id) VALUES (200014, 200001, 'FREE_TEXT', 'Remark', 'FREE_TEXT', NULL, NULL, NULL, 'Any text up to the end of the line.', 'MANUAL', 0, NULL, NULL, NULL, 'ADD', NULL);
INSERT INTO feature (layer_id, feature_kind_id, value, verified, notes, operation, redefines_id, evidence) SELECT 200001, id, '1-99999', 0, 'Called instruction numbers; the statements run in the order of their numbers, whatever the order they were typed in. [1] p. 4 A line with the number of an existing one replaces it; a number alone deletes the line. [1] p. 19 DTSS-Win (compiler of February 1965, 2026-12-18): line numbers 10000, 10001 and 10999 are stored (T135, T136, T604), but a `GO TO`, `GOSUB` or `IF...THEN` whose target is 10000 or more gives ILLEGAL NUMBER IN 10, even when the line exists (T593-T604, T605-T612; the same for 99999 and 100000), while the targets 100, 999, 1000, 2000, 5000, 9000 and 9999 are accepted: the largest jump target is 9999. Stored lines go higher: a last line numbered 11000, 20000, 32767 and 99999 is accepted and the program runs (T613-T616). A jump to line 0 gives UNDEFINED NUMBER (T383, T387, T391). Lines of a file loaded with OLD (2026-12-30, T1014-T1021): a line numbered 0 or 1 or `00010` is accepted and runs, `10.5` gives ILLEGAL INSTRUCTION, a number of 100000 gives ILLEGAL NUMBER, a repeated number runs both lines, lines out of order run in the order of the file, not sorted. All on DTSS-Win, 2026-12-24; the limit of 9999 for the target is shown for the compiler of February 1965 only and is not entered as a limit of the parameter. Long lines: the source text of a line is stored whole (LIST shows it, the terminal wraps at 80 characters), but when the program is run (compiled) the characters 83 and 84 of the line, line number included, are replaced by `''0`: a PRINT label whose closing quote falls there never closes (72 or 73 letters after `10 PRINT "`: INCORRECT FORMAT IN 10), a pair after the closing quote gives ILLEGAL FORMULA (71 letters), otherwise the pair is printed in the text (T617-T638, T651-T655, T652 by hand; seen on DTSS-Win, the rule is deduced; whether it belongs to the original compiler of 1965 and to the other editions is not known; a REM line of 200 letters is unaffected).', 'ADD', NULL, 'MANUAL' FROM feature_kind WHERE code = 'LINE_NUMBERS';
INSERT INTO feature (layer_id, feature_kind_id, value, verified, notes, operation, redefines_id, evidence) SELECT 200001, id, 'NO', 0, NULL, 'ADD', NULL, 'INFERRED' FROM feature_kind WHERE code = 'MULTIPLE_STATEMENTS';
INSERT INTO feature (layer_id, feature_kind_id, value, verified, notes, operation, redefines_id, evidence) SELECT 200001, id, 'NONE', 0, NULL, 'ADD', NULL, 'INFERRED' FROM feature_kind WHERE code = 'STATEMENT_SEPARATOR';
INSERT INTO feature (layer_id, feature_kind_id, value, verified, notes, operation, redefines_id, evidence) SELECT 200001, id, 'MANDATORY', 0, '`10 A=5*5` is not a statement. [5]', 'ADD', NULL, 'MANUAL' FROM feature_kind WHERE code = 'LET';
INSERT INTO fact_source (id, table_name, row_id, source_id) SELECT 280059, 'feature', f.id, 200005 FROM feature f JOIN feature_kind k ON k.id = f.feature_kind_id WHERE f.layer_id = 200001 AND k.code = 'LET';
INSERT INTO feature (layer_id, feature_kind_id, value, verified, notes, operation, redefines_id, evidence) SELECT 200001, id, 'None', 0, 'A relation appears only in IF...THEN. [1] p. 12', 'ADD', NULL, 'MANUAL' FROM feature_kind WHERE code = 'TRUE_VALUE';
INSERT INTO feature (layer_id, feature_kind_id, value, verified, notes, operation, redefines_id, evidence) SELECT 200001, id, 'None', 0, NULL, 'ADD', NULL, 'INFERRED' FROM feature_kind WHERE code = 'FALSE_VALUE';
INSERT INTO feature (layer_id, feature_kind_id, value, verified, notes, operation, redefines_id, evidence) SELECT 200001, id, 'COMPARISON_ONLY', 0, 'A formula alone is not a condition.', 'ADD', NULL, 'INFERRED' FROM feature_kind WHERE code = 'TRUTH_TEST';
INSERT INTO feature (layer_id, feature_kind_id, value, verified, notes, operation, redefines_id, evidence) SELECT 200001, id, 'SEQUENCE', 0, '`<=`, `>=` and `<>` are two characters typed one after the other: there is no key for a single character. [1] p. 12 [2] The compiler of February 1965 reads the characters one at a time, after deleting the blanks, so `< =` is `<=` (object run on the emulator of the GE-235, 2026-12-04). [7] Not tried on the 1964 compiler nor on those of the 3rd and 4th editions: to verify.', 'ADD', NULL, 'MANUAL' FROM feature_kind WHERE code = 'RELATIONAL_COMPOUND';
INSERT INTO fact_source (id, table_name, row_id, source_id) SELECT 280060, 'feature', f.id, 200002 FROM feature f JOIN feature_kind k ON k.id = f.feature_kind_id WHERE f.layer_id = 200001 AND k.code = 'RELATIONAL_COMPOUND';
INSERT INTO fact_source (id, table_name, row_id, source_id) SELECT 280061, 'feature', f.id, 200007 FROM feature f JOIN feature_kind k ON k.id = f.feature_kind_id WHERE f.layer_id = 200001 AND k.code = 'RELATIONAL_COMPOUND';
INSERT INTO feature (layer_id, feature_kind_id, value, verified, notes, operation, redefines_id, evidence) SELECT 200001, id, 'NO', 0, '`=<`, `=>` and `><` give ILLEGAL FORMULA, not ILLEGAL RELATION, also with a blank between the characters (object run on the emulator of the GE-235, 2026-12-04). [7] DTSS-Win gives the same answers (tests T339-T350, 2026-12-18). The manuals show only `<=`, `>=` and `<>`. Not tried on the 1964 compiler nor on those of the 3rd and 4th editions: to verify.', 'ADD', NULL, 'MANUAL' FROM feature_kind WHERE code = 'RELATIONAL_REVERSED';
INSERT INTO fact_source (id, table_name, row_id, source_id) SELECT 280062, 'feature', f.id, 200007 FROM feature f JOIN feature_kind k ON k.id = f.feature_kind_id WHERE f.layer_id = 200001 AND k.code = 'RELATIONAL_REVERSED';
INSERT INTO feature (layer_id, feature_kind_id, value, verified, notes, operation, redefines_id, evidence) SELECT 200001, id, 'FLOATING_POINT', 0, 'The one type holds for variables, subscripts, FOR counters and constants. [1] p. 5 [2] [6] The compiler of February 1965 keeps every value in two words. [7]', 'ADD', NULL, 'MANUAL' FROM feature_kind WHERE code = 'DEFAULT_NUMERIC_TYPE';
INSERT INTO fact_source (id, table_name, row_id, source_id) SELECT 280063, 'feature', f.id, 200002 FROM feature f JOIN feature_kind k ON k.id = f.feature_kind_id WHERE f.layer_id = 200001 AND k.code = 'DEFAULT_NUMERIC_TYPE';
INSERT INTO fact_source (id, table_name, row_id, source_id) SELECT 280064, 'feature', f.id, 200006 FROM feature f JOIN feature_kind k ON k.id = f.feature_kind_id WHERE f.layer_id = 200001 AND k.code = 'DEFAULT_NUMERIC_TYPE';
INSERT INTO fact_source (id, table_name, row_id, source_id) SELECT 280065, 'feature', f.id, 200007 FROM feature f JOIN feature_kind k ON k.id = f.feature_kind_id WHERE f.layer_id = 200001 AND k.code = 'DEFAULT_NUMERIC_TYPE';
INSERT INTO feature (layer_id, feature_kind_id, value, verified, notes, operation, redefines_id, evidence) SELECT 200001, id, 'NONE', 0, 'The only declaration is DIM, which gives the size of a list or table, not a type. Read in the statement lists of the manuals and in the table of statements of the compiler of February 1965. [1] [2] [3] [4] [7]', 'ADD', NULL, 'MANUAL' FROM feature_kind WHERE code = 'TYPE_DECLARATION';
INSERT INTO fact_source (id, table_name, row_id, source_id) SELECT 280066, 'feature', f.id, 200001 FROM feature f JOIN feature_kind k ON k.id = f.feature_kind_id WHERE f.layer_id = 200001 AND k.code = 'TYPE_DECLARATION';
INSERT INTO fact_source (id, table_name, row_id, source_id) SELECT 280067, 'feature', f.id, 200002 FROM feature f JOIN feature_kind k ON k.id = f.feature_kind_id WHERE f.layer_id = 200001 AND k.code = 'TYPE_DECLARATION';
INSERT INTO fact_source (id, table_name, row_id, source_id) SELECT 280068, 'feature', f.id, 200003 FROM feature f JOIN feature_kind k ON k.id = f.feature_kind_id WHERE f.layer_id = 200001 AND k.code = 'TYPE_DECLARATION';
INSERT INTO fact_source (id, table_name, row_id, source_id) SELECT 280069, 'feature', f.id, 200004 FROM feature f JOIN feature_kind k ON k.id = f.feature_kind_id WHERE f.layer_id = 200001 AND k.code = 'TYPE_DECLARATION';
INSERT INTO fact_source (id, table_name, row_id, source_id) SELECT 280070, 'feature', f.id, 200007 FROM feature f JOIN feature_kind k ON k.id = f.feature_kind_id WHERE f.layer_id = 200001 AND k.code = 'TYPE_DECLARATION';
INSERT INTO feature (layer_id, feature_kind_id, value, verified, notes, operation, redefines_id, evidence) SELECT 200001, id, 'NOT_APPLICABLE', 0, NULL, 'ADD', NULL, 'INFERRED' FROM feature_kind WHERE code = 'MIXED_NUMERIC_MODES';
INSERT INTO feature (layer_id, feature_kind_id, value, verified, notes, operation, redefines_id, evidence) SELECT 200001, id, 'NOT_STATED', 0, 'No manual says what happens to a subscript that is not an integer.', 'ADD', NULL, 'INFERRED' FROM feature_kind WHERE code = 'INTEGER_CONVERSION';
INSERT INTO feature (layer_id, feature_kind_id, value, verified, notes, operation, redefines_id, evidence) SELECT 200001, id, 'NO', 0, 'Inferred from the 2nd edition: the May manual does not say. [2] pp. 13-14', 'ADD', NULL, 'INFERRED' FROM feature_kind WHERE code = 'FOR_RUNS_ONCE';
INSERT INTO feature (layer_id, feature_kind_id, value, verified, notes, operation, redefines_id, evidence) SELECT 200001, id, 'NOT_STATED', 0, NULL, 'ADD', NULL, 'INFERRED' FROM feature_kind WHERE code = 'FOR_VARIABLE_CHANGEABLE';
INSERT INTO feature (layer_id, feature_kind_id, value, verified, notes, operation, redefines_id, evidence) SELECT 200001, id, 'TYPED_IN_FULL', 0, 'Teletype keyboard: everything is typed letter by letter.', 'ADD', NULL, 'INFERRED' FROM feature_kind WHERE code = 'MODAL_KEYBOARD';
INSERT INTO feature (layer_id, feature_kind_id, value, verified, notes, operation, redefines_id, evidence) SELECT 200001, id, '15 columns', 0, 'From the 2nd edition manual; the May manual only shows that commas separate the printed values. [2] p. 31', 'ADD', NULL, 'MANUAL' FROM feature_kind WHERE code = 'TAB_ZONE_WIDTH';
INSERT INTO feature (layer_id, feature_kind_id, value, verified, notes, operation, redefines_id, evidence) SELECT 200001, id, 'NO', 0, NULL, 'ADD', NULL, 'INFERRED' FROM feature_kind WHERE code = 'VARIABLE_TAB_STOPS';
INSERT INTO feature (layer_id, feature_kind_id, value, verified, notes, operation, redefines_id, evidence) SELECT 200001, id, '1', 0, 'Part II of the May manual is missing: the rule is from source [5] and Kurtz [9]. Subscript 0 came with the 2nd edition.', 'ADD', NULL, 'MANUAL' FROM feature_kind WHERE code = 'ARRAY_BASE';
INSERT INTO fact_source (id, table_name, row_id, source_id) SELECT 280071, 'feature', f.id, 200005 FROM feature f JOIN feature_kind k ON k.id = f.feature_kind_id WHERE f.layer_id = 200001 AND k.code = 'ARRAY_BASE';
INSERT INTO fact_source (id, table_name, row_id, source_id) SELECT 280072, 'feature', f.id, 200009 FROM feature f JOIN feature_kind k ON k.id = f.feature_kind_id WHERE f.layer_id = 200001 AND k.code = 'ARRAY_BASE';
INSERT INTO feature (layer_id, feature_kind_id, value, verified, notes, operation, redefines_id, evidence) SELECT 200001, id, 'NONE', 0, 'Text appears only as labels in PRINT. Strings came with the 4th edition.', 'ADD', NULL, 'INFERRED' FROM feature_kind WHERE code = 'STRING_STORAGE';
INSERT INTO feature (layer_id, feature_kind_id, value, verified, notes, operation, redefines_id, evidence) SELECT 200001, id, 'Not applicable', 0, NULL, 'ADD', NULL, 'INFERRED' FROM feature_kind WHERE code = 'STRING_TERMINATOR';
INSERT INTO feature (layer_id, feature_kind_id, value, verified, notes, operation, redefines_id, evidence) SELECT 200001, id, 'YES', 0, 'STEP is optional: 1 when it is omitted. [1] pp. 9-10', 'ADD', NULL, 'MANUAL' FROM feature_kind WHERE code = 'FOR_STEP';
INSERT INTO feature (layer_id, feature_kind_id, value, verified, notes, operation, redefines_id, evidence) SELECT 200001, id, 'REQUIRED', 0, 'It must be "precisely the same one". [1] p. 9 [3] p. 21 [4] p. 36', 'ADD', NULL, 'MANUAL' FROM feature_kind WHERE code = 'NEXT_VARIABLE';
INSERT INTO feature (layer_id, feature_kind_id, value, verified, notes, operation, redefines_id, evidence) SELECT 200001, id, 'NOT_STATED', 0, NULL, 'ADD', NULL, 'INFERRED' FROM feature_kind WHERE code = 'FOR_LIMIT_EVALUATED';
INSERT INTO feature (layer_id, feature_kind_id, value, verified, notes, operation, redefines_id, evidence) SELECT 200001, id, 'NOT_STATED', 0, NULL, 'ADD', NULL, 'INFERRED' FROM feature_kind WHERE code = 'FOR_VALUE_AFTER_LOOP';
INSERT INTO feature (layer_id, feature_kind_id, value, verified, notes, operation, redefines_id, evidence) SELECT 200001, id, 'YES', 0, 'NOT MATCH WITH FOR is given while compiling, for a NEXT with another variable and for crossed loops. [2] App. A', 'ADD', NULL, 'MANUAL' FROM feature_kind WHERE code = 'FOR_NESTING_CHECK';
INSERT INTO feature (layer_id, feature_kind_id, value, verified, notes, operation, redefines_id, evidence) SELECT 200001, id, 'NOT_STATED', 0, NULL, 'ADD', NULL, 'INFERRED' FROM feature_kind WHERE code = 'FOR_REENTRY';
INSERT INTO feature (layer_id, feature_kind_id, value, verified, notes, operation, redefines_id, evidence) SELECT 200001, id, 'NO', 0, 'Part II of [1] is missing. A GOSUB inside a subroutine "just won''t work". [2] p. 43 Kurtz writes that GOSUB used a stack, and the compiler of February 1965 (DTSS-Win) nests them. [9]', 'ADD', NULL, 'MANUAL' FROM feature_kind WHERE code = 'GOSUB_NESTING';
INSERT INTO fact_source (id, table_name, row_id, source_id) SELECT 280073, 'feature', f.id, 200001 FROM feature f JOIN feature_kind k ON k.id = f.feature_kind_id WHERE f.layer_id = 200001 AND k.code = 'GOSUB_NESTING';
INSERT INTO fact_source (id, table_name, row_id, source_id) SELECT 280074, 'feature', f.id, 200009 FROM feature f JOIN feature_kind k ON k.id = f.feature_kind_id WHERE f.layer_id = 200001 AND k.code = 'GOSUB_NESTING';
INSERT INTO feature (layer_id, feature_kind_id, value, verified, notes, operation, redefines_id, evidence) SELECT 200001, id, 'NO', 0, 'The compiler of February 1965 (DTSS-Win) runs a recursive subroutine all the same (TESTF4). [2] p. 43', 'ADD', NULL, 'MANUAL' FROM feature_kind WHERE code = 'GOSUB_RECURSION';
INSERT INTO feature (layer_id, feature_kind_id, value, verified, notes, operation, redefines_id, evidence) SELECT 200001, id, 'ABOVE_SIZE', 0, 'The size is 10 elements in each dimension, numbered from 1. [5] [9]', 'ADD', NULL, 'MANUAL' FROM feature_kind WHERE code = 'DIM_REQUIREMENT';
INSERT INTO fact_source (id, table_name, row_id, source_id) SELECT 280075, 'feature', f.id, 200005 FROM feature f JOIN feature_kind k ON k.id = f.feature_kind_id WHERE f.layer_id = 200001 AND k.code = 'DIM_REQUIREMENT';
INSERT INTO fact_source (id, table_name, row_id, source_id) SELECT 280076, 'feature', f.id, 200009 FROM feature f JOIN feature_kind k ON k.id = f.feature_kind_id WHERE f.layer_id = 200001 AND k.code = 'DIM_REQUIREMENT';
INSERT INTO feature (layer_id, feature_kind_id, value, verified, notes, operation, redefines_id, evidence) SELECT 200001, id, '2', 0, NULL, 'ADD', NULL, 'INFERRED' FROM feature_kind WHERE code = 'MAX_ARRAY_DIMENSIONS';
INSERT INTO feature (layer_id, feature_kind_id, value, verified, notes, operation, redefines_id, evidence) SELECT 200001, id, 'NO', 0, NULL, 'ADD', NULL, 'INFERRED' FROM feature_kind WHERE code = 'STRINGS_AS_ARRAYS';
INSERT INTO feature (layer_id, feature_kind_id, value, verified, notes, operation, redefines_id, evidence) SELECT 200001, id, 'NO', 0, 'A simple variable and a list can have the same letter; a list and a table cannot. [5]', 'ADD', NULL, 'MANUAL' FROM feature_kind WHERE code = 'SHARED_NAME_SPACE';
INSERT INTO fact_source (id, table_name, row_id, source_id) SELECT 280077, 'feature', f.id, 200005 FROM feature f JOIN feature_kind k ON k.id = f.feature_kind_id WHERE f.layer_id = 200001 AND k.code = 'SHARED_NAME_SPACE';
INSERT INTO feature (layer_id, feature_kind_id, value, verified, notes, operation, redefines_id, evidence) SELECT 200001, id, 'LOCAL', 0, 'The manual says not to use the argument elsewhere in the program. [1] p. 13', 'ADD', NULL, 'MANUAL' FROM feature_kind WHERE code = 'FORMAL_PARAMETER_SCOPE';
INSERT INTO error (id, layer_id, code, message, operation, redefines_id, description, severity, behaviour, trappable, evidence) VALUES (200001, 200001, 'ILLEGAL_FORMULA', 'ILLEGAL FORMULA', 'ADD', NULL, 'The commonest error: missing parentheses, illegal variable names, missing multiplication signs, illegal numbers. Shown in [1] p. 19. DTSS-Win (compiler of February 1965, 2026-12-18) prints it for `PRINT (1+` and `PRINT FNA(1+)` but hangs, printing nothing, on a formula ending with an operator in PRINT, LET, DEF and FOR (`PRINT 1+`, tests T449-T459).', 'ERROR', NULL, NULL, 'MANUAL');
INSERT INTO error (id, layer_id, code, message, operation, redefines_id, description, severity, behaviour, trappable, evidence) VALUES (200002, 200001, 'INCORRECT_FORMAT', 'INCORRECT FORMAT', 'ADD', NULL, 'The form of the statement is wrong, especially IF...THEN and FOR. Shown in [1] p. 19.', 'ERROR', NULL, NULL, 'MANUAL');
INSERT INTO error (id, layer_id, code, message, operation, redefines_id, description, severity, behaviour, trappable, evidence) VALUES (200003, 200001, 'END_NOT_LAST', 'END IS NOT LAST', 'ADD', NULL, 'A statement has a number greater than END (also two END statements). Shown in [1] p. 19. DTSS-Win (compiler of February 1965, 2026-12-18) does not print it for `10 END` followed by `20 PRINT 5`: nothing is printed (test T506).', 'ERROR', NULL, NULL, 'MANUAL');
INSERT INTO error (id, layer_id, code, message, operation, redefines_id, description, severity, behaviour, trappable, evidence) VALUES (200004, 200001, 'UNDEFINED_NUMBER', 'UNDEFINED NUMBER', 'ADD', NULL, 'GO TO or IF...THEN names a line number that does not exist. Shown in [1] p. 19.', 'ERROR', NULL, NULL, 'MANUAL');
INSERT INTO error (id, layer_id, code, message, operation, redefines_id, description, severity, behaviour, trappable, evidence) VALUES (200005, 200001, 'NO_DATA', 'NO DATA', 'ADD', NULL, 'The program has READ but no DATA statement. Shown in [1] p. 19.', 'ERROR', NULL, NULL, 'MANUAL');
INSERT INTO error (id, layer_id, code, message, operation, redefines_id, description, severity, behaviour, trappable, evidence) VALUES (200006, 200001, 'DIMENSION_TOO_LARGE', 'DIMENSION TOO LARGE', 'ADD', NULL, 'From [2].', 'ERROR', NULL, NULL, 'MANUAL');
INSERT INTO error (id, layer_id, code, message, operation, redefines_id, description, severity, behaviour, trappable, evidence) VALUES (200007, 200001, 'ILLEGAL_CONSTANT', 'ILLEGAL CONSTANT', 'ADD', NULL, 'More than nine digits, or a number of the wrong form. From [2].', 'ERROR', NULL, NULL, 'MANUAL');
INSERT INTO error (id, layer_id, code, message, operation, redefines_id, description, severity, behaviour, trappable, evidence) VALUES (200008, 200001, 'ILLEGAL_RELATION', 'ILLEGAL RELATION', 'ADD', NULL, 'The relation of an IF...THEN is wrong. From [2].', 'ERROR', NULL, NULL, 'MANUAL');
INSERT INTO error (id, layer_id, code, message, operation, redefines_id, description, severity, behaviour, trappable, evidence) VALUES (200009, 200001, 'ILLEGAL_LINE_NUMBER', 'ILLEGAL LINE NUMBER', 'ADD', NULL, 'A line number of the wrong form or of more than five digits (the compiler of February 1965 [7] prints ILLEGAL NUMBER, BA-3 p. 91, as seen on DTSS-Win). From [2].', 'ERROR', NULL, NULL, 'MANUAL');
INSERT INTO error (id, layer_id, code, message, operation, redefines_id, description, severity, behaviour, trappable, evidence) VALUES (200010, 200001, 'ILLEGAL_INSTRUCTION', 'ILLEGAL INSTRUCTION', 'ADD', NULL, 'The word after the line number is not a statement. From [2].', 'ERROR', NULL, NULL, 'MANUAL');
INSERT INTO error (id, layer_id, code, message, operation, redefines_id, description, severity, behaviour, trappable, evidence) VALUES (200011, 200001, 'ILLEGAL_VARIABLE', 'ILLEGAL VARIABLE', 'ADD', NULL, 'From [2].', 'ERROR', NULL, NULL, 'MANUAL');
INSERT INTO error (id, layer_id, code, message, operation, redefines_id, description, severity, behaviour, trappable, evidence) VALUES (200012, 200001, 'NO_END', 'NO END INSTRUCTION', 'ADD', NULL, 'From [2]. In the compiler of February 1965 [7] it is printed by the routine lister (label lab11, BA-3 line 66) when the character translation meets the code EOM (-45 in s2). DTSS-Win does not print it: a program without END, run, gives ILLEGAL NUMBER ten times (log of 2026-11-29, `10 PRINT 5` and RUN). The eleven cases W1-W11 of 2026-12-18 (one line, a three-digit number, two or three lines, a bad line, a blank-only line, a long REM, trailing blanks, unordered numbers) all give the same ten messages and never NO END INSTRUCTION; the number after IN is empty for `1 PRINT 5`, 23 for `123 PRINT 5` and 0 for the others, and a wrong line is reported before the series (`ILLEGAL INSTRUCTION IN 10`, `INCORRECT FORMAT IN 20`). Deduced: the simulator does not send the code EOM, so the compiler reads past the last line, finds a CR where a line number should be and gives the message of the line-number routine until the limit of 10 messages is reached.', 'ERROR', NULL, NULL, 'MANUAL');
INSERT INTO error (id, layer_id, code, message, operation, redefines_id, description, severity, behaviour, trappable, evidence) VALUES (200013, 200001, 'UNDEFINED_FUNCTION', 'UNDEFINED FUNCTION', 'ADD', NULL, 'A function FN is used but never defined with DEF. From [2].', 'ERROR', NULL, NULL, 'MANUAL');
INSERT INTO error (id, layer_id, code, message, operation, redefines_id, description, severity, behaviour, trappable, evidence) VALUES (200014, 200001, 'PROGRAM_TOO_LONG', 'PROGRAM TOO LONG', 'ADD', NULL, 'From [2]. In the compiler of February 1965 [7]: more than 240 lines, or the object program reaching the source text (BA-1 pp. 4, 7). Seen on DTSS-Win (2026-12-01): up to 239 PRINT lines with the same constant (240 with END), the 240th PRINT gives it; with different constants the limit is 75 lines (the 76th gives it), so the limit is on lines and on distinct constants, not on length.', 'ERROR', NULL, NULL, 'MANUAL');
INSERT INTO error (id, layer_id, code, message, operation, redefines_id, description, severity, behaviour, trappable, evidence) VALUES (200015, 200001, 'TOO_MUCH_DATA', 'TOO MUCH DATA', 'ADD', NULL, 'From [2]. Not seen on DTSS-Win (compiler of February 1965): a program with more than 64 DATA values, distinct or repeated, gives NO END INSTRUCTION; 5000 values give ILLEGAL NUMBER repeated and 5200 print nothing (2026-12-01).', 'ERROR', NULL, NULL, 'MANUAL');
INSERT INTO error (id, layer_id, code, message, operation, redefines_id, description, severity, behaviour, trappable, evidence) VALUES (200016, 200001, 'TOO_MANY_LABELS', 'TOO MANY LABELS', 'ADD', NULL, 'The labels to print are too long altogether. From [2].', 'ERROR', NULL, NULL, 'MANUAL');
INSERT INTO error (id, layer_id, code, message, operation, redefines_id, description, severity, behaviour, trappable, evidence) VALUES (200017, 200001, 'TOO_MANY_LOOPS', 'TOO MANY LOOPS', 'ADD', NULL, 'More than 26 FOR loops. From [2]. The listing of February 1965 [7] gives it for the 27th FOR statement and also for a 14th loop open at once (BA-1 p. 19).', 'ERROR', NULL, NULL, 'MANUAL');
INSERT INTO error (id, layer_id, code, message, operation, redefines_id, description, severity, behaviour, trappable, evidence) VALUES (200018, 200001, 'NOT_MATCH_WITH_FOR', 'NOT MATCH WITH FOR', 'ADD', NULL, 'NEXT with the wrong variable, or loops not nested properly (the listing of February 1965 [7] spells it NOT MATCHED WITH FOR, BA-3 p. 93). From [2].', 'ERROR', NULL, NULL, 'MANUAL');
INSERT INTO error (id, layer_id, code, message, operation, redefines_id, description, severity, behaviour, trappable, evidence) VALUES (200019, 200001, 'FOR_WITHOUT_NEXT', 'FOR WITHOUT NEXT', 'ADD', NULL, 'From [2].', 'ERROR', NULL, NULL, 'MANUAL');
INSERT INTO error (id, layer_id, code, message, operation, redefines_id, description, severity, behaviour, trappable, evidence) VALUES (200020, 200001, 'CUT_PROGRAM_OR_DIMS', 'CUT PROGRAM OR DIMS', 'ADD', NULL, 'The program and the arrays do not fit together. From [2] (the same message in [3] and [4]).', 'ERROR', NULL, NULL, 'MANUAL');
INSERT INTO error (id, layer_id, code, message, operation, redefines_id, description, severity, behaviour, trappable, evidence) VALUES (200021, 200001, 'SUBSCRIPT_ERROR', 'SUBSCRIPT ERROR', 'ADD', NULL, 'A subscript outside the range given by DIM, or outside the default range without DIM. From [2].', 'ERROR', NULL, NULL, 'MANUAL');
INSERT INTO error (id, layer_id, code, message, operation, redefines_id, description, severity, behaviour, trappable, evidence) VALUES (200022, 200001, 'ILLEGAL_RETURN', 'ILLEGAL RETURN', 'ADD', NULL, 'RETURN before any GOSUB. From [2].', 'ERROR', NULL, NULL, 'MANUAL');
INSERT INTO error_rule (layer_id, selector, selector_value, error_code, cause, verified, evidence) VALUES (200001, 'PARAMETER_KIND', 'NUM_EXPR', 'ILLEGAL_FORMULA', 'The formula is not written correctly.', 0, 'INFERRED');
INSERT INTO error_rule (layer_id, selector, selector_value, error_code, cause, verified, evidence) VALUES (200001, 'PARAMETER_KIND', 'NUM_EXPR', 'UNDEFINED_FUNCTION', 'The formula uses an FN function that is never defined.', 0, 'INFERRED');
INSERT INTO error_rule (layer_id, selector, selector_value, error_code, cause, verified, evidence) VALUES (200001, 'PARAMETER_KIND', 'CONDITION', 'ILLEGAL_RELATION', 'The relation is not one of = < <= > >= <>.', 0, 'INFERRED');
INSERT INTO error_rule (layer_id, selector, selector_value, error_code, cause, verified, evidence) VALUES (200001, 'PARAMETER_KIND', 'LIST_ELEMENT', 'SUBSCRIPT_ERROR', 'The subscript is outside the range of the list.', 0, 'INFERRED');
INSERT INTO error_rule (layer_id, selector, selector_value, error_code, cause, verified, evidence) VALUES (200001, 'PARAMETER_KIND', 'TABLE_ELEMENT', 'SUBSCRIPT_ERROR', 'A subscript is outside the range of the table.', 0, 'INFERRED');
INSERT INTO error_rule (layer_id, selector, selector_value, error_code, cause, verified, evidence) VALUES (200001, 'PARAMETER_KIND', 'NUM_LITERAL', 'ILLEGAL_CONSTANT', 'More than nine digits, or a number of the wrong form.', 0, 'INFERRED');
INSERT INTO keyword (id, layer_id, text, notes, evidence) VALUES (200001, 200001, 'LET', NULL, 'MANUAL');
INSERT INTO keyword (id, layer_id, text, notes, evidence) VALUES (200002, 200001, 'PRINT', NULL, 'MANUAL');
INSERT INTO keyword (id, layer_id, text, notes, evidence) VALUES (200003, 200001, 'END', NULL, 'MANUAL');
INSERT INTO keyword (id, layer_id, text, notes, evidence) VALUES (200004, 200001, 'FOR', NULL, 'MANUAL');
INSERT INTO keyword (id, layer_id, text, notes, evidence) VALUES (200005, 200001, 'TO', NULL, 'MANUAL');
INSERT INTO keyword (id, layer_id, text, notes, evidence) VALUES (200006, 200001, 'STEP', NULL, 'MANUAL');
INSERT INTO keyword (id, layer_id, text, notes, evidence) VALUES (200007, 200001, 'NEXT', NULL, 'MANUAL');
INSERT INTO keyword (id, layer_id, text, notes, evidence) VALUES (200008, 200001, 'GO TO', 'Spaces do not count: also written GOTO, as in the examples of [1].', 'MANUAL');
INSERT INTO keyword (id, layer_id, text, notes, evidence) VALUES (200009, 200001, 'IF', NULL, 'MANUAL');
INSERT INTO keyword (id, layer_id, text, notes, evidence) VALUES (200010, 200001, 'THEN', NULL, 'MANUAL');
INSERT INTO keyword (id, layer_id, text, notes, evidence) VALUES (200011, 200001, 'DEF', NULL, 'MANUAL');
INSERT INTO keyword (id, layer_id, text, notes, evidence) VALUES (200012, 200001, 'FN', 'Followed by one letter: FNA to FNZ.', 'MANUAL');
INSERT INTO keyword (id, layer_id, text, notes, evidence) VALUES (200013, 200001, 'READ', NULL, 'MANUAL');
INSERT INTO keyword (id, layer_id, text, notes, evidence) VALUES (200014, 200001, 'DATA', NULL, 'MANUAL');
INSERT INTO keyword (id, layer_id, text, notes, evidence) VALUES (200015, 200001, 'GOSUB', NULL, 'MANUAL');
INSERT INTO keyword (id, layer_id, text, notes, evidence) VALUES (200016, 200001, 'RETURN', NULL, 'MANUAL');
INSERT INTO keyword (id, layer_id, text, notes, evidence) VALUES (200017, 200001, 'DIM', NULL, 'MANUAL');
INSERT INTO keyword (id, layer_id, text, notes, evidence) VALUES (200018, 200001, 'REM', NULL, 'MANUAL');
INSERT INTO keyword (id, layer_id, text, notes, evidence) VALUES (200019, 200001, 'SIN', NULL, 'MANUAL');
INSERT INTO keyword (id, layer_id, text, notes, evidence) VALUES (200020, 200001, 'COS', NULL, 'MANUAL');
INSERT INTO keyword (id, layer_id, text, notes, evidence) VALUES (200021, 200001, 'TAN', NULL, 'MANUAL');
INSERT INTO keyword (id, layer_id, text, notes, evidence) VALUES (200022, 200001, 'ATN', NULL, 'MANUAL');
INSERT INTO keyword (id, layer_id, text, notes, evidence) VALUES (200023, 200001, 'EXP', NULL, 'MANUAL');
INSERT INTO keyword (id, layer_id, text, notes, evidence) VALUES (200024, 200001, 'LOG', NULL, 'MANUAL');
INSERT INTO keyword (id, layer_id, text, notes, evidence) VALUES (200025, 200001, 'SQR', NULL, 'MANUAL');
INSERT INTO keyword (id, layer_id, text, notes, evidence) VALUES (200026, 200001, 'ABS', NULL, 'MANUAL');
INSERT INTO keyword (id, layer_id, text, notes, evidence) VALUES (200027, 200001, 'RND', NULL, 'MANUAL');
INSERT INTO keyword (id, layer_id, text, notes, evidence) VALUES (200028, 200001, 'INT', NULL, 'MANUAL');
INSERT INTO keyword (id, layer_id, text, notes, evidence) VALUES (200029, 200001, '+', NULL, 'MANUAL');
INSERT INTO keyword (id, layer_id, text, notes, evidence) VALUES (200030, 200001, '-', NULL, 'MANUAL');
INSERT INTO keyword (id, layer_id, text, notes, evidence) VALUES (200031, 200001, '*', NULL, 'MANUAL');
INSERT INTO keyword (id, layer_id, text, notes, evidence) VALUES (200032, 200001, '/', NULL, 'MANUAL');
INSERT INTO keyword (id, layer_id, text, notes, evidence) VALUES (200033, 200001, '↑', 'Power: an upward arrow on the Teletype (^ in ASCII).', 'MANUAL');
INSERT INTO keyword (id, layer_id, text, notes, evidence) VALUES (200034, 200001, '=', 'Assignment in LET, relation in IF.', 'MANUAL');
INSERT INTO keyword (id, layer_id, text, notes, evidence) VALUES (200035, 200001, '<', NULL, 'MANUAL');
INSERT INTO keyword (id, layer_id, text, notes, evidence) VALUES (200036, 200001, '<=', NULL, 'MANUAL');
INSERT INTO keyword (id, layer_id, text, notes, evidence) VALUES (200037, 200001, '>', NULL, 'MANUAL');
INSERT INTO keyword (id, layer_id, text, notes, evidence) VALUES (200038, 200001, '>=', NULL, 'MANUAL');
INSERT INTO keyword (id, layer_id, text, notes, evidence) VALUES (200039, 200001, '<>', 'Not equal ("less or greater").', 'MANUAL');

-- LET (STATEMENT)
INSERT INTO entry (id, layer_id, name, category_id, operation, redefines_id, description, difference_notes, notes, no_errors, usage_mode, evidence) VALUES (200001, 200001, 'LET', 1, 'ADD', NULL, 'Computes the value of a formula and gives it to a variable.', NULL, '`LET X = X + 2` increases X by 2: LET computes the formula and *calls the answer* V [1] p. 7.', 0, 'PROGRAM', 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280078, 'entry', 200001, 200001, '7', NULL);
INSERT INTO test_limit (id, machine_id, entry_id, ceiling, evidence, reason) VALUES (286001, 200001, 200001, 'MANUAL', 'INFERRED', 'DTSS-Win runs the compiler of February 1965 for the GE-235, not the 1964 compiler of the GE-225 (no copy of it is among the sources): the entry can be tested only through its identity with the 2nd edition.');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, return_min_inclusive, return_max_inclusive, precedence, associativity, operator_class_id, evidence) VALUES (200001, 200001, 1, NULL, NULL, 'LET V = F', NULL, NULL, NULL, 1, 1, NULL, NULL, NULL, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280079, 'syntax_form', 200001, 200001, '7', NULL);
INSERT INTO syntax_difference (form_id, kind, description, evidence) VALUES (200001, 'NOTATION', 'The manual prints a typical statement (`LET V = F`) instead of a general form: its letters, numbers or words stand for the parts that the rebuilt syntax names. Same statement, another notation; no behaviour differs.', 'INFERRED');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (200001, 200001, 'variable', 'NONE', NULL, NULL, 'Variable that receives the value.', 'MANUAL');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (200002, 200001, 'expression', 'NONE', NULL, NULL, 'Value assigned.', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (2000001, 200001, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (2000002, 200001, 2000001, 1, 'KEYWORD', 0, NULL, 200001);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (2000003, 200001, 2000001, 2, 'CHOICE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000004, 200001, 2000003, 1, 'PARAMETER', 0, NULL, 200001, 200006);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000005, 200001, 2000003, 2, 'PARAMETER', 0, NULL, 200001, 200009);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000006, 200001, 2000003, 3, 'PARAMETER', 0, NULL, 200001, 200010);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (2000007, 200001, 2000001, 3, 'KEYWORD', 0, NULL, 200034);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000008, 200001, 2000001, 4, 'PARAMETER', 0, NULL, 200002, 200005);
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 200001, id, 'FULL', NULL, 'MANUAL' FROM action WHERE code = 'VAR_LET';
INSERT INTO entry_error (entry_id, form_id, parameter_id, error_code, operation, cause, verified, position, evidence) VALUES (200001, NULL, NULL, 'ILLEGAL_VARIABLE', 'ADD', 'The name on the left is not a variable.', 0, 1, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280080, 'entry_error', last_insert_rowid(), 200001, NULL, NULL);
INSERT INTO entry_error (entry_id, form_id, parameter_id, error_code, operation, cause, verified, position, evidence) VALUES (200001, NULL, NULL, 'INCORRECT_FORMAT', 'ADD', 'The statement is not written in its form (compiler listing [7]).', 0, 2, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280081, 'entry_error', last_insert_rowid(), 200001, NULL, NULL);
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (200001, 200001, 1, 'Increase a variable', 'Adds 2 to X and prints the new value, 4.', '10 LET X = 2
20 LET X = X + 2
30 PRINT X
40 END', '4', 0, 'INFERRED');

-- PRINT (STATEMENT)
INSERT INTO entry (id, layer_id, name, category_id, operation, redefines_id, description, difference_notes, notes, no_errors, usage_mode, evidence) VALUES (200002, 200001, 'PRINT', 1, 'ADD', NULL, 'Types the values of formulas and labels on a line.', NULL, 'Five values fit on a line, in zones of 15 characters (from [2]); the May manual [1] shows the rule only by examples. Whether a final comma keeps the next PRINT on the same line is stated only in [2].

DTSS-Win (compiler of February 1965) prints the round brackets of a label as square ones: `PRINT "()"` and `PRINT "[]"` both print `[]`. The compiler listing of February 1965 [7] explains it (deduced): its translation table s2 (BA-3 lines 1284-1360) turns the codes of the round brackets into 61 and 62, the codes of the square brackets, so the label keeps square brackets and the Teletype prints them.', 0, 'PROGRAM', 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280082, 'entry', 200002, 200001, '7-8', NULL);
INSERT INTO test_limit (id, machine_id, entry_id, ceiling, evidence, reason) VALUES (286002, 200001, 200002, 'MANUAL', 'INFERRED', 'DTSS-Win runs the compiler of February 1965 for the GE-235, not the 1964 compiler of the GE-225 (no copy of it is among the sources): the entry can be tested only through its identity with the 2nd edition.');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, return_min_inclusive, return_max_inclusive, precedence, associativity, operator_class_id, evidence) VALUES (200002, 200002, 1, 'Items', 'Commas separate the items. PRINT alone skips a line.', 'PRINT', NULL, NULL, NULL, 1, 1, NULL, NULL, NULL, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280083, 'syntax_form', 200002, 200001, '7-8', NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (200003, 200002, 'item', 'NONE', NULL, NULL, 'Value or text to print; repeatable.', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (2000009, 200002, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (2000010, 200002, 2000009, 1, 'KEYWORD', 0, NULL, 200002);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (2000011, 200002, 2000009, 2, 'OPTIONAL', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (2000012, 200002, 2000011, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (2000013, 200002, 2000012, 1, 'CHOICE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000014, 200002, 2000013, 1, 'PARAMETER', 0, NULL, 200003, 200003);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000015, 200002, 2000013, 2, 'PARAMETER', 0, NULL, 200003, 200005);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, separator, min_occ, max_occ) VALUES (2000016, 200002, 2000012, 2, 'REPEAT', 0, NULL, NULL, 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (2000017, 200002, 2000016, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (2000018, 200002, 2000017, 1, 'LITERAL', 0, NULL, ',');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (2000019, 200002, 2000017, 2, 'CHOICE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000020, 200002, 2000019, 1, 'PARAMETER', 0, NULL, 200003, 200003);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000021, 200002, 2000019, 2, 'PARAMETER', 0, NULL, 200003, 200005);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (2000022, 200002, 2000012, 3, 'OPTIONAL', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (2000023, 200002, 2000022, 1, 'LITERAL', 0, NULL, ',');
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 200002, id, 'FULL', NULL, 'MANUAL' FROM action WHERE code = 'IO_PRINT';
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, return_min_inclusive, return_max_inclusive, precedence, associativity, operator_class_id, evidence) VALUES (200003, 200002, 2, 'Label and value', 'A label can be followed directly by a formula: `PRINT "ROOTS =" S+T` [1] p. 21; the separator is optional only between a literal string and an expression.', 'PRINT "TEXT" X', NULL, NULL, NULL, 1, 1, NULL, NULL, NULL, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280084, 'syntax_form', 200003, 200001, '7-8', NULL);
INSERT INTO syntax_difference (form_id, kind, description, evidence) VALUES (200003, 'EXAMPLE', 'The manual prints a worked example (`PRINT "TEXT" X`) instead of a general form; the rebuilt syntax names the parts of the statement. Same statement, no behaviour differs.', 'INFERRED');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (200004, 200003, 'text', 'NONE', NULL, NULL, 'Literal string printed before the value.', 'MANUAL');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (200005, 200003, 'item', 'NONE', NULL, NULL, 'Value or text to print; repeatable.', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (2000024, 200003, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (2000025, 200003, 2000024, 1, 'KEYWORD', 0, NULL, 200002);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000026, 200003, 2000024, 2, 'PARAMETER', 0, NULL, 200004, 200003);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000027, 200003, 2000024, 3, 'PARAMETER', 0, NULL, 200005, 200005);
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 200003, id, 'FULL', NULL, 'MANUAL' FROM action WHERE code = 'IO_PRINT';
INSERT INTO entry_error (entry_id, form_id, parameter_id, error_code, operation, cause, verified, position, evidence) VALUES (200002, NULL, NULL, 'TOO_MANY_LABELS', 'ADD', 'The labels of the program are too long altogether (from [2]).', 0, 1, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280085, 'entry_error', last_insert_rowid(), 200001, NULL, NULL);
INSERT INTO entry_error (entry_id, form_id, parameter_id, error_code, operation, cause, verified, position, evidence) VALUES (200002, NULL, NULL, 'INCORRECT_FORMAT', 'ADD', 'The statement is not written in its form (compiler listing [7]).', 0, 2, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280086, 'entry_error', last_insert_rowid(), 200001, NULL, NULL);
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (200002, 200002, 1, 'Values and a label', 'Prints a label, then three sines; the commas put each value in its own zone.', '5 PRINT "SINE OF 30, 60, 90 DEGREES."
10 LET P = 3.14159265
20 PRINT SIN(P/6), SIN(P/3), SIN(P/2)
30 END', 'SINE OF 30, 60, 90 DEGREES.
 .5            .866025       1.', 0, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280087, 'example', last_insert_rowid(), 200001, '8', NULL);
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (200002, 200003, 2, 'Label followed by a value', 'No separator is needed between a label and a formula: the program prints ROOTS = 3.', '10 LET S = 3
20 PRINT "ROOTS =" S
30 END', 'ROOTS = 3', 0, 'INFERRED');
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (200002, 200002, 3, 'Print an integer', 'Prints one integer constant; the number is preceded by a space for its sign.', '10 PRINT 3
20 END', ' 3', 0, 'TESTED');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280088, 'example', last_insert_rowid(), 200008, 'BASPRT', NULL);
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (200002, 200002, 4, 'Quadratic equation', 'SQR(D) with D = -8 prints the message and goes on with the root of the absolute value: the imaginary part is 1.41421.', '5 PRINT "QUADRATIC EQUATION"
6 PRINT
10 READ A, B, C
20 LET D = B * B -4 * A * C
30 LET S = - B / (2 * A )
40 LET T = SQR(D) / (2 * A)
50 IF D = 0 THEN 100
60 IF D < 0 THEN 200
70 PRINT A, B, C, "TWO REAL ROOTS"
80 PRINT "ROOTS = " S + T, S - T
90 GOTO 300
100 PRINT A, B, C, "ONE ROOT"
110 PRINT "ROOT =" S
120 GOTO 300
200 PRINT A, B, C, "COMPLEX ROOTS"
210 PRINT "REAL PART=" S, "IMAGINARY PART=" T
300 PRINT
310 GOTO 10
400 DATA 1, -2, -3, 1, -4, 4, 1, 0, 2
999 END', 'QUADRATIC EQUATION

 1             -2             -3             TWO REAL ROOTS
ROOTS =  3     -1

 1             -4              4             ONE ROOT
ROOT = 2


SQUARE ROOT OF NEGATIVE NUMBER IN  40
 1              0              2             COMPLEX ROOTS
REAL PART= 0                  IMAGINARY PART= 1.41421


OUT OF DATA IN  10', 0, 'TESTED');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280089, 'example', last_insert_rowid(), 200008, 'LIB/QUAD', NULL);

-- END (STATEMENT)
INSERT INTO entry (id, layer_id, name, category_id, operation, redefines_id, description, difference_notes, notes, no_errors, usage_mode, evidence) VALUES (200003, 200001, 'END', 1, 'ADD', NULL, 'Last statement of every program: it must have the highest number.', NULL, NULL, 0, 'PROGRAM', 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280090, 'entry', 200003, 200001, '4', NULL);
INSERT INTO test_limit (id, machine_id, entry_id, ceiling, evidence, reason) VALUES (286003, 200001, 200003, 'MANUAL', 'INFERRED', 'DTSS-Win runs the compiler of February 1965 for the GE-235, not the 1964 compiler of the GE-225 (no copy of it is among the sources): the entry can be tested only through its identity with the 2nd edition.');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, return_min_inclusive, return_max_inclusive, precedence, associativity, operator_class_id, evidence) VALUES (200004, 200003, 1, NULL, NULL, 'END', NULL, NULL, NULL, 1, 1, NULL, NULL, NULL, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280091, 'syntax_form', 200004, 200001, '4', NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (2000028, 200004, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (2000029, 200004, 2000028, 1, 'KEYWORD', 0, NULL, 200003);
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 200004, id, 'FULL', NULL, 'MANUAL' FROM action WHERE code = 'FLOW_END';
INSERT INTO entry_error (entry_id, form_id, parameter_id, error_code, operation, cause, verified, position, evidence) VALUES (200003, NULL, NULL, 'END_NOT_LAST', 'ADD', 'A statement has a higher number ([1] p. 19).', 0, 1, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280092, 'entry_error', last_insert_rowid(), 200001, NULL, NULL);
INSERT INTO entry_error (entry_id, form_id, parameter_id, error_code, operation, cause, verified, position, evidence) VALUES (200003, NULL, NULL, 'NO_END', 'ADD', 'The program has no END (from [2]).', 0, 2, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280093, 'entry_error', last_insert_rowid(), 200001, NULL, NULL);
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (200003, 200004, 1, 'The shortest program', 'The program has no line numbers, so DTSS-Win rejects it with ILLEGAL NUMBER.', 'LET X = (7+8)/3
PRINT X
END', '5', 0, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280094, 'example', last_insert_rowid(), 200001, '1', NULL);
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (200003, 200004, 2, 'The same with line numbers', 'The program of the previous example with the line numbers the compiler needs; it prints 5.', '10 LET X = (7+8)/3
20 PRINT X
30 END', '5', 0, 'INFERRED');

-- FOR...TO...STEP (STATEMENT)
INSERT INTO entry (id, layer_id, name, category_id, operation, redefines_id, description, difference_notes, notes, no_errors, usage_mode, evidence) VALUES (200004, 200001, 'FOR...TO...STEP', 1, 'ADD', NULL, 'Starts a loop: the variable goes from the first value to the second in steps of 1 or of the STEP value.', NULL, 'The loop is closed by NEXT with the same variable. Steps that are not integers worked because the GE-225 truncated its binary results: .1 was slightly less, so `FOR X = 1 TO 10 STEP .1` reached 10, while `FOR X = 10 TO 1 STEP -.1` did not reach 1 [9].', 0, 'PROGRAM', 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280095, 'entry', 200004, 200001, '9-10', NULL);
INSERT INTO test_limit (id, machine_id, entry_id, ceiling, evidence, reason) VALUES (286004, 200001, 200004, 'MANUAL', 'INFERRED', 'DTSS-Win runs the compiler of February 1965 for the GE-235, not the 1964 compiler of the GE-225 (no copy of it is among the sources): the entry can be tested only through its identity with the 2nd edition.');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, return_min_inclusive, return_max_inclusive, precedence, associativity, operator_class_id, evidence) VALUES (200005, 200004, 1, NULL, NULL, 'FOR V = F1 TO F2', NULL, NULL, NULL, 1, 1, NULL, NULL, NULL, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280096, 'syntax_form', 200005, 200001, '9-10', NULL);
INSERT INTO syntax_difference (form_id, kind, description, evidence) VALUES (200005, 'NOTATION', 'The manual prints a typical statement (`FOR V = F1 TO F2`) instead of a general form: its letters, numbers or words stand for the parts that the rebuilt syntax names. Same statement, another notation; no behaviour differs.', 'INFERRED');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (200006, 200005, 'var', 'NONE', NULL, NULL, 'Loop control variable.', 'MANUAL');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (200007, 200005, 'start', 'NONE', NULL, NULL, 'Initial value.', 'MANUAL');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (200008, 200005, 'limit', 'NONE', NULL, NULL, 'Final value.', 'MANUAL');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (200009, 200005, 'incr', 'NONE', NULL, NULL, 'Increment; defaults to 1 if STEP is omitted.', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (2000030, 200005, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (2000031, 200005, 2000030, 1, 'KEYWORD', 0, NULL, 200004);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000032, 200005, 2000030, 2, 'PARAMETER', 0, NULL, 200006, 200007);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (2000033, 200005, 2000030, 3, 'KEYWORD', 0, NULL, 200034);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000034, 200005, 2000030, 4, 'PARAMETER', 0, NULL, 200007, 200005);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (2000035, 200005, 2000030, 5, 'KEYWORD', 0, NULL, 200005);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000036, 200005, 2000030, 6, 'PARAMETER', 0, NULL, 200008, 200005);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (2000037, 200005, 2000030, 7, 'OPTIONAL', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (2000038, 200005, 2000037, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (2000039, 200005, 2000038, 1, 'KEYWORD', 0, NULL, 200006);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000040, 200005, 2000038, 2, 'PARAMETER', 0, NULL, 200009, 200005);
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 200005, id, 'FULL', NULL, 'MANUAL' FROM action WHERE code = 'FLOW_FOR';
INSERT INTO entry_error (entry_id, form_id, parameter_id, error_code, operation, cause, verified, position, evidence) VALUES (200004, NULL, NULL, 'INCORRECT_FORMAT', 'ADD', 'The FOR is not written in its form ([1] p. 19, [2]).', 0, 1, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280097, 'entry_error', last_insert_rowid(), 200001, NULL, NULL);
INSERT INTO entry_error (entry_id, form_id, parameter_id, error_code, operation, cause, verified, position, evidence) VALUES (200004, NULL, NULL, 'TOO_MANY_LOOPS', 'ADD', 'More than 26 FOR statements (from [2]).', 0, 2, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280098, 'entry_error', last_insert_rowid(), 200001, NULL, NULL);
INSERT INTO entry_error (entry_id, form_id, parameter_id, error_code, operation, cause, verified, position, evidence) VALUES (200004, NULL, NULL, 'FOR_WITHOUT_NEXT', 'ADD', 'No NEXT closes the loop (from [2]).', 0, 3, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280099, 'entry_error', last_insert_rowid(), 200001, NULL, NULL);
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (200004, 200005, 1, 'Sum of 100 fifth powers', 'Adds the fifth powers of 1 to 100 in a loop and prints the sum.', '10 PRINT "SUM OF 100 FIFTH POWERS."
20 LET S = 0
30 FOR N = 1 TO 100
40 LET S = S + N↑5
50 NEXT N
60 PRINT S
99 END', NULL, 0, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280100, 'example', last_insert_rowid(), 200001, '9', NULL);
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (200004, 200005, 2, 'Even numbers', 'STEP 2 adds the fifth powers of the even numbers from 2 to 100 only.', '20 LET S = 0
30 FOR N = 2 TO 100 STEP 2
40 LET S = S + N↑5
50 NEXT N
60 PRINT S
99 END', NULL, 0, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280101, 'example', last_insert_rowid(), 200001, '10', NULL);
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (200004, 200005, 3, 'Simple loop', 'Prints the loop variable for 1, 2 and 3.', '10 FOR I = 1 TO 3
20 PRINT I
30 NEXT I
40 END', ' 1
 2
 3', 0, 'TESTED');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280102, 'example', last_insert_rowid(), 200008, 'BASFOR', NULL);
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (200004, 200005, 4, 'Approximate pi', 'Approximates pi with polygons whose sides are halved at every pass of the loop.', '100 REM PIE
110 READ D
120 DATA 10
130 LET S = 1
140 LET N = 6
150 FOR I = 1 TO D
160 LET X = S/2
170 LET Y = 1 - SQR(1 - X*X)
180 LET S = SQR(X*X + Y*Y)
190 LET N = 2*N
200 LET P = N*S/2
210 PRINT I, P
220 NEXT I
230 END', ' 1              3.10583
 2              3.13263
 3              3.13935
 4              3.14103
 5              3.14145
 6              3.14156
 7              3.14158
 8              3.14159
 9              3.14159
 10             3.14159', 0, 'TESTED');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280103, 'example', last_insert_rowid(), 200008, 'LIB/PIE', NULL);

-- NEXT (STATEMENT)
INSERT INTO entry (id, layer_id, name, category_id, operation, redefines_id, description, difference_notes, notes, no_errors, usage_mode, evidence) VALUES (200005, 200001, 'NEXT', 1, 'ADD', NULL, 'Ends the loop of the FOR with the same variable.', NULL, NULL, 0, 'PROGRAM', 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280104, 'entry', 200005, 200001, '9', NULL);
INSERT INTO test_limit (id, machine_id, entry_id, ceiling, evidence, reason) VALUES (286005, 200001, 200005, 'MANUAL', 'INFERRED', 'DTSS-Win runs the compiler of February 1965 for the GE-235, not the 1964 compiler of the GE-225 (no copy of it is among the sources): the entry can be tested only through its identity with the 2nd edition.');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, return_min_inclusive, return_max_inclusive, precedence, associativity, operator_class_id, evidence) VALUES (200006, 200005, 1, NULL, NULL, 'NEXT V', NULL, NULL, NULL, 1, 1, NULL, NULL, NULL, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280105, 'syntax_form', 200006, 200001, '9', NULL);
INSERT INTO syntax_difference (form_id, kind, description, evidence) VALUES (200006, 'NOTATION', 'The manual prints a typical statement (`NEXT V`) instead of a general form: its letters, numbers or words stand for the parts that the rebuilt syntax names. Same statement, another notation; no behaviour differs.', 'INFERRED');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (200010, 200006, 'var', 'NONE', NULL, NULL, 'Loop control variable.', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (2000041, 200006, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (2000042, 200006, 2000041, 1, 'KEYWORD', 0, NULL, 200007);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000043, 200006, 2000041, 2, 'PARAMETER', 0, NULL, 200010, 200007);
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 200006, id, 'FULL', NULL, 'MANUAL' FROM action WHERE code = 'FLOW_NEXT';
INSERT INTO entry_error (entry_id, form_id, parameter_id, error_code, operation, cause, verified, position, evidence) VALUES (200005, NULL, NULL, 'NOT_MATCH_WITH_FOR', 'ADD', 'Another variable than the FOR''s, or loops crossed (from [2]).', 0, 1, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280106, 'entry_error', last_insert_rowid(), 200001, NULL, NULL);
INSERT INTO entry_error (entry_id, form_id, parameter_id, error_code, operation, cause, verified, position, evidence) VALUES (200005, NULL, NULL, 'INCORRECT_FORMAT', 'ADD', 'The statement is not written in its form (compiler listing [7]).', 0, 2, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280107, 'entry_error', last_insert_rowid(), 200001, NULL, NULL);
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (200005, 200006, 1, 'Table of exponentials', 'Prints a table of X and EXP(X) for X from 0 to 20.', '10 PRINT "X", "EXP(X)"
20 FOR X = 0 TO 20
30 PRINT X, EXP(X)
40 NEXT X
50 END', NULL, 0, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280108, 'example', last_insert_rowid(), 200001, '9', NULL);
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (200005, 200006, 2, 'Nested loops', 'An inner loop inside an outer one: each NEXT closes the variable it names, the inner loop first.', '10 FOR X = 1 TO 5 STEP 3
30 FOR Y = 1 TO X
40 PRINT X, Y
50 NEXT Y
60 NEXT X
70 END', ' 1              1
 4              1
 4              2
 4              3
 4              4', 0, 'TESTED');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280109, 'example', last_insert_rowid(), 200008, 'BASLOP', NULL);

-- GO TO (STATEMENT)
INSERT INTO entry (id, layer_id, name, category_id, operation, redefines_id, description, difference_notes, notes, no_errors, usage_mode, evidence) VALUES (200006, 200001, 'GO TO', 1, 'ADD', NULL, 'Jumps to a line.', NULL, NULL, 0, 'PROGRAM', 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280110, 'entry', 200006, 200001, '11', NULL);
INSERT INTO test_limit (id, machine_id, entry_id, ceiling, evidence, reason) VALUES (286006, 200001, 200006, 'MANUAL', 'INFERRED', 'DTSS-Win runs the compiler of February 1965 for the GE-235, not the 1964 compiler of the GE-225 (no copy of it is among the sources): the entry can be tested only through its identity with the 2nd edition.');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, return_min_inclusive, return_max_inclusive, precedence, associativity, operator_class_id, evidence) VALUES (200007, 200006, 1, NULL, NULL, 'GO TO N', NULL, NULL, NULL, 1, 1, NULL, NULL, NULL, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280111, 'syntax_form', 200007, 200001, '11', NULL);
INSERT INTO syntax_difference (form_id, kind, description, evidence) VALUES (200007, 'NOTATION', 'The manual prints a typical statement (`GO TO N`) instead of a general form: its letters, numbers or words stand for the parts that the rebuilt syntax names. Same statement, another notation; no behaviour differs.', 'INFERRED');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (200011, 200007, 'line', 'NONE', 'UNDEFINED_NUMBER', 'ERROR', 'Target line number.', 'MANUAL');
INSERT INTO parameter_limit (parameter_id, minimum, maximum, notes, min_inclusive, max_inclusive, evidence) VALUES (200011, 1, 99999, NULL, 1, 1, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id) SELECT 280112, 'parameter_limit', last_insert_rowid(), source_id FROM fact_source WHERE table_name = 'syntax_form' AND row_id = 200007;
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (2000044, 200007, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (2000045, 200007, 2000044, 1, 'KEYWORD', 0, NULL, 200008);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000046, 200007, 2000044, 2, 'PARAMETER', 0, NULL, 200011, 200002);
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 200007, id, 'FULL', NULL, 'MANUAL' FROM action WHERE code = 'FLOW_GOTO';
INSERT INTO entry_error (entry_id, form_id, parameter_id, error_code, operation, cause, verified, position, evidence) VALUES (200006, NULL, NULL, 'INCORRECT_FORMAT', 'ADD', 'The statement is not written in its form (compiler listing [7]).', 0, 1, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280113, 'entry_error', last_insert_rowid(), 200001, NULL, NULL);
INSERT INTO entry_error (entry_id, form_id, parameter_id, error_code, operation, cause, verified, position, evidence) VALUES (200006, NULL, NULL, 'ILLEGAL_LINE_NUMBER', 'ADD', 'The line number has the wrong form or more than five digits (compiler listing [7]).', 0, 2, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280114, 'entry_error', last_insert_rowid(), 200001, NULL, NULL);
INSERT INTO entry_error (entry_id, form_id, parameter_id, error_code, operation, cause, verified, position, evidence) VALUES (200006, NULL, NULL, 'UNDEFINED_NUMBER', 'ADD', 'The line does not exist ([1] p. 19).', 0, 3, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280115, 'entry_error', last_insert_rowid(), 200001, NULL, NULL);
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (200006, 200007, 1, 'Back to an earlier line', 'The program stops when the data are used up; the compiler of February 1965 also prints OUT OF DATA IN 10.', '10 READ X
20 PRINT X, X↑2
30 GO TO 10
40 DATA 1, 2, 3
99 END', '1             1
2             4
3             9
OUT OF DATA IN 10', 0, 'INFERRED');

-- IF...THEN (STATEMENT)
INSERT INTO entry (id, layer_id, name, category_id, operation, redefines_id, description, difference_notes, notes, no_errors, usage_mode, evidence) VALUES (200007, 200001, 'IF...THEN', 1, 'ADD', NULL, 'Jumps to a line if a relation between two formulas is true.', NULL, 'If the relation is false the program goes on with the next statement. GO TO and IF...THEN may transfer control to a REM or DATA line, which does nothing [2] p. 45.', 0, 'PROGRAM', 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280116, 'entry', 200007, 200001, '11-12', NULL);
INSERT INTO test_limit (id, machine_id, entry_id, ceiling, evidence, reason) VALUES (286007, 200001, 200007, 'MANUAL', 'INFERRED', 'DTSS-Win runs the compiler of February 1965 for the GE-235, not the 1964 compiler of the GE-225 (no copy of it is among the sources): the entry can be tested only through its identity with the 2nd edition.');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, return_min_inclusive, return_max_inclusive, precedence, associativity, operator_class_id, evidence) VALUES (200008, 200007, 1, NULL, NULL, 'IF F1 α F2 THEN N', NULL, NULL, NULL, 1, 1, NULL, NULL, NULL, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280117, 'syntax_form', 200008, 200001, '11-12', NULL);
INSERT INTO syntax_difference (form_id, kind, description, evidence) VALUES (200008, 'NOTATION', 'The manual prints a typical statement (`IF F1 α F2 THEN N`) instead of a general form: its letters, numbers or words stand for the parts that the rebuilt syntax names. Same statement, another notation; no behaviour differs.', 'INFERRED');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (200012, 200008, 'condition', 'NONE', NULL, NULL, 'Expression tested.', 'MANUAL');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (200013, 200008, 'line', 'NONE', 'UNDEFINED_NUMBER', 'ERROR', 'Line to jump to when the condition is true.', 'MANUAL');
INSERT INTO parameter_limit (parameter_id, minimum, maximum, notes, min_inclusive, max_inclusive, evidence) VALUES (200013, 1, 99999, NULL, 1, 1, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id) SELECT 280118, 'parameter_limit', last_insert_rowid(), source_id FROM fact_source WHERE table_name = 'syntax_form' AND row_id = 200008;
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (2000047, 200008, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (2000048, 200008, 2000047, 1, 'KEYWORD', 0, NULL, 200009);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000049, 200008, 2000047, 2, 'PARAMETER', 0, NULL, 200012, 200013);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (2000050, 200008, 2000047, 3, 'KEYWORD', 0, NULL, 200010);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000051, 200008, 2000047, 4, 'PARAMETER', 0, NULL, 200013, 200002);
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 200008, id, 'PARTIAL', 'Only a jump, no ELSE', 'MANUAL' FROM action WHERE code = 'FLOW_IF';
INSERT INTO entry_error (entry_id, form_id, parameter_id, error_code, operation, cause, verified, position, evidence) VALUES (200007, NULL, NULL, 'INCORRECT_FORMAT', 'ADD', 'The IF...THEN is not written in its form ([1] p. 19).', 0, 1, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280119, 'entry_error', last_insert_rowid(), 200001, NULL, NULL);
INSERT INTO entry_error (entry_id, form_id, parameter_id, error_code, operation, cause, verified, position, evidence) VALUES (200007, NULL, NULL, 'ILLEGAL_LINE_NUMBER', 'ADD', 'The line number after THEN has the wrong form (compiler listing [7]).', 0, 2, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280120, 'entry_error', last_insert_rowid(), 200001, NULL, NULL);
INSERT INTO entry_error (entry_id, form_id, parameter_id, error_code, operation, cause, verified, position, evidence) VALUES (200007, NULL, NULL, 'UNDEFINED_NUMBER', 'ADD', 'The line after THEN does not exist ([1] p. 19).', 0, 3, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280121, 'entry_error', last_insert_rowid(), 200001, NULL, NULL);
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (200007, 200008, 1, 'Largest value of the sine', 'Looks for the largest sine by keeping the larger value found at each step of the loop.', '10 LET X0 = 0
20 LET M = SIN(0)
30 FOR N = 1 TO 300
40 LET X = N/100
50 IF SIN(X) <= M THEN 100
60 LET X0 = X
70 LET M = SIN(X)
100 NEXT N
110 PRINT X0, M
999 END', NULL, 0, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280122, 'example', last_insert_rowid(), 200001, '12', NULL);
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (200007, 200008, 2, 'Jumps in a loop', 'At the first pass the IF jumps to line 50, so the loop prints ONE and then TWO.', '10 FOR I = 1 TO 2
20 IF I = 1 THEN 50
30 PRINT "TWO"
40 GOTO 60
50 PRINT "ONE"
60 NEXT I
70 END', 'ONE
TWO', 0, 'TESTED');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280123, 'example', last_insert_rowid(), 200008, 'BASNFO', NULL);

-- DEF (STATEMENT)
INSERT INTO entry (id, layer_id, name, category_id, operation, redefines_id, description, difference_notes, notes, no_errors, usage_mode, evidence) VALUES (200008, 200001, 'DEF', 1, 'ADD', NULL, 'Defines a function FNA to FNZ with one argument.', NULL, 'DEF may be anywhere in the program. `DEF FNS(Z) = SIN(Z*P/180)` gives a sine in degrees, `DEF FNL(Z) = LOG(Z)/LOG(10)` a common logarithm [1] p. 13.', 0, 'PROGRAM', 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280124, 'entry', 200008, 200001, '13', NULL);
INSERT INTO test_limit (id, machine_id, entry_id, ceiling, evidence, reason) VALUES (286008, 200001, 200008, 'MANUAL', 'INFERRED', 'DTSS-Win runs the compiler of February 1965 for the GE-235, not the 1964 compiler of the GE-225 (no copy of it is among the sources): the entry can be tested only through its identity with the 2nd edition.');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, return_min_inclusive, return_max_inclusive, precedence, associativity, operator_class_id, evidence) VALUES (200009, 200008, 1, NULL, NULL, 'DEF FNC(Z) = Z↑3 + 2.7*Z', NULL, NULL, NULL, 1, 1, NULL, NULL, NULL, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280125, 'syntax_form', 200009, 200001, '13', NULL);
INSERT INTO syntax_difference (form_id, kind, description, evidence) VALUES (200009, 'EXAMPLE', 'The manual prints a worked example (`DEF FNC(Z) = Z↑3 + 2.7*Z`) instead of a general form; the rebuilt syntax names the parts of the statement. Same statement, no behaviour differs.', 'INFERRED');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (200014, 200009, 'name', 'NONE', NULL, NULL, 'Name of the function.', 'MANUAL');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (200015, 200009, 'argument', 'NONE', NULL, NULL, 'Dummy argument.', 'MANUAL');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (200016, 200009, 'expression', 'NONE', NULL, NULL, 'Definition.', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (2000052, 200009, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (2000053, 200009, 2000052, 1, 'KEYWORD', 0, NULL, 200011);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (2000054, 200009, 2000052, 2, 'KEYWORD', 0, NULL, 200012);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000055, 200009, 2000052, 3, 'PARAMETER', 1, NULL, 200014, 200004);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (2000056, 200009, 2000052, 4, 'LITERAL', 1, NULL, '(');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000057, 200009, 2000052, 5, 'PARAMETER', 1, NULL, 200015, 200008);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (2000058, 200009, 2000052, 6, 'LITERAL', 1, NULL, ')');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (2000059, 200009, 2000052, 7, 'KEYWORD', 0, NULL, 200034);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000060, 200009, 2000052, 8, 'PARAMETER', 0, NULL, 200016, 200005);
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 200009, id, 'FULL', NULL, 'MANUAL' FROM action WHERE code = 'FN_DEFINE';
INSERT INTO entry_error (entry_id, form_id, parameter_id, error_code, operation, cause, verified, position, evidence) VALUES (200008, NULL, NULL, 'INCORRECT_FORMAT', 'ADD', 'The statement is not written in its form (compiler listing [7]).', 0, 1, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280126, 'entry_error', last_insert_rowid(), 200001, NULL, NULL);
INSERT INTO entry_error (entry_id, form_id, parameter_id, error_code, operation, cause, verified, position, evidence) VALUES (200008, NULL, NULL, 'ILLEGAL_VARIABLE', 'ADD', 'A name is not a variable (compiler listing [7]).', 0, 2, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280127, 'entry_error', last_insert_rowid(), 200001, NULL, NULL);
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (200008, 200009, 1, 'Sine in degrees and common logarithm', 'Defines the sine of an angle in degrees and the common logarithm, then calls both.', '10 LET P = 3.14159265
20 DEF FNS(Z) = SIN(Z*P/180)
30 DEF FNL(Z) = LOG(Z)/LOG(10)
40 PRINT FNS(30), FNL(100)
50 END', '.5            2', 0, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280128, 'example', last_insert_rowid(), 200001, '13', NULL);

-- READ (STATEMENT)
INSERT INTO entry (id, layer_id, name, category_id, operation, redefines_id, description, difference_notes, notes, no_errors, usage_mode, evidence) VALUES (200009, 200001, 'READ', 1, 'ADD', NULL, 'Gives the variables the next numbers of the DATA statements.', NULL, 'When there is no data left, the program stops, with no message [1] p. 15. The compiler of February 1965 (DTSS-Win) already prints `OUT OF DATA IN n` and stops.', 0, 'PROGRAM', 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280129, 'entry', 200009, 200001, '14-15', NULL);
INSERT INTO test_limit (id, machine_id, entry_id, ceiling, evidence, reason) VALUES (286009, 200001, 200009, 'MANUAL', 'INFERRED', 'DTSS-Win runs the compiler of February 1965 for the GE-235, not the 1964 compiler of the GE-225 (no copy of it is among the sources): the entry can be tested only through its identity with the 2nd edition.');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, return_min_inclusive, return_max_inclusive, precedence, associativity, operator_class_id, evidence) VALUES (200010, 200009, 1, NULL, NULL, 'READ A, B, C', NULL, NULL, NULL, 1, 1, NULL, NULL, NULL, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280130, 'syntax_form', 200010, 200001, '14-15', NULL);
INSERT INTO syntax_difference (form_id, kind, description, evidence) VALUES (200010, 'EXAMPLE', 'The manual prints a worked example (`READ A, B, C`) instead of a general form; the rebuilt syntax names the parts of the statement. Same statement, no behaviour differs.', 'INFERRED');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (200017, 200010, 'variable', 'NONE', NULL, NULL, 'Variable that receives the next DATA value.', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (2000061, 200010, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (2000062, 200010, 2000061, 1, 'KEYWORD', 0, NULL, 200013);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, separator, min_occ, max_occ) VALUES (2000063, 200010, 2000061, 2, 'REPEAT', 0, NULL, ',', 1, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000064, 200010, 2000063, 1, 'PARAMETER', 0, NULL, 200017, 200011);
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 200010, id, 'FULL', NULL, 'MANUAL' FROM action WHERE code = 'DATA_READ';
INSERT INTO entry_error (entry_id, form_id, parameter_id, error_code, operation, cause, verified, position, evidence) VALUES (200009, NULL, NULL, 'NO_DATA', 'ADD', 'The program has no DATA statement ([1] p. 19).', 0, 1, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280131, 'entry_error', last_insert_rowid(), 200001, NULL, NULL);
INSERT INTO entry_error (entry_id, form_id, parameter_id, error_code, operation, cause, verified, position, evidence) VALUES (200009, NULL, NULL, 'ILLEGAL_VARIABLE', 'ADD', 'An item of the list is not a variable.', 0, 2, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280132, 'entry_error', last_insert_rowid(), 200001, NULL, NULL);
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (200009, 200010, 1, 'Data for several runs', 'Stops after the fifth value, with no message.', '10 READ X
20 LET Y = X↑3 + X↑2 - X
30 PRINT X, Y
40 GO TO 10
50 DATA 1.23, -.2345, 12.3, 1E-17, 123456815
99 END', NULL, 0, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280133, 'example', last_insert_rowid(), 200001, '15', NULL);

-- DATA (STATEMENT)
INSERT INTO entry (id, layer_id, name, category_id, operation, redefines_id, description, difference_notes, notes, no_errors, usage_mode, evidence) VALUES (200010, 200001, 'DATA', 1, 'ADD', NULL, 'Numbers for READ, taken in the order of the DATA statements.', NULL, 'Never executed: it can be anywhere, usually just before END. Up to 200 numbers in all [1] p. 14.', 0, 'PROGRAM', 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280134, 'entry', 200010, 200001, '14', NULL);
INSERT INTO test_limit (id, machine_id, entry_id, ceiling, evidence, reason) VALUES (286010, 200001, 200010, 'MANUAL', 'INFERRED', 'DTSS-Win runs the compiler of February 1965 for the GE-235, not the 1964 compiler of the GE-225 (no copy of it is among the sources): the entry can be tested only through its identity with the 2nd edition.');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, return_min_inclusive, return_max_inclusive, precedence, associativity, operator_class_id, evidence) VALUES (200011, 200010, 1, NULL, NULL, 'DATA 1, 2, 3', NULL, NULL, NULL, 1, 1, NULL, NULL, NULL, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280135, 'syntax_form', 200011, 200001, '14', NULL);
INSERT INTO syntax_difference (form_id, kind, description, evidence) VALUES (200011, 'EXAMPLE', 'The manual prints a worked example (`DATA 1, 2, 3`) instead of a general form; the rebuilt syntax names the parts of the statement. Same statement, no behaviour differs.', 'INFERRED');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (200018, 200011, 'value', 'NONE', NULL, NULL, 'Constant stored for READ.', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (2000065, 200011, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (2000066, 200011, 2000065, 1, 'KEYWORD', 0, NULL, 200014);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, separator, min_occ, max_occ) VALUES (2000067, 200011, 2000065, 2, 'REPEAT', 0, NULL, ',', 1, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000068, 200011, 2000067, 1, 'PARAMETER', 0, NULL, 200018, 200001);
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 200011, id, 'FULL', NULL, 'MANUAL' FROM action WHERE code = 'DATA_DEFINE';
INSERT INTO entry_error (entry_id, form_id, parameter_id, error_code, operation, cause, verified, position, evidence) VALUES (200010, NULL, NULL, 'TOO_MUCH_DATA', 'ADD', 'More numbers than the limit (200 in [1] p. 14).', 0, 1, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280136, 'entry_error', last_insert_rowid(), 200001, NULL, NULL);
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (200010, 200011, 1, 'Order of the data', 'A = 1, B = 2, C = 3, D1 = 4, ..., D4 = 7.', '10 READ A, B, C
20 READ D1, D2, D3, D4
30 PRINT A, D4
80 DATA 1, 2, 3, 4, 5, 6
90 DATA 7, 8, 9, 10
99 END', '1             7', 0, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280137, 'example', last_insert_rowid(), 200001, '14', NULL);
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (200010, 200011, 2, 'Life of a mortgage', 'DATA lines interleaved with REM lines; the typing slip COMOPUTER is in the original. The run prints 291 lines (to 1988): only the first and last lines are shown, the dots stand for the rest.', '1 REM MORTGAGE COMOPUTER
2 REM YEARLY INTEREST RATE
10 DATA 0.05
15 REM INITIAL PRINCIPAL
20 DATA 28500
25 REM MONTHLY PAYMENT
30 DATA 170
35 REM STARTING MONTH AND YEAR
40 DATA 1, 1964
50 READ I, P, P1, M, Y
60 LET R = 1 + I/12
70 PRINT "YEAR", "PRINCIPAL"
80 PRINT Y, P
90 LET P = P*R - P1
100 IF P >= 0 THEN 120
110 LET P = 0
120 LET M = M + 1
130 IF M > 12 THEN 160
140 PRINT "       ",
150 GO TO 190
160 LET M = 1
170 LET Y = Y + 1
180 PRINT Y,
190 PRINT INT(P)
200 IF P > 0 THEN 90
210 END', 'YEAR           PRINCIPAL
 1964           28500
                28448
                28397
                28345
                28293
                28241
                28189
                28136
                28083
                28030
                27977
                27924
 1965           27870
...
                736
                569
                401
                233
 1988           64
                0', 0, 'TESTED');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280138, 'example', last_insert_rowid(), 200008, 'LIB/MORT', NULL);

-- GOSUB (STATEMENT)
INSERT INTO entry (id, layer_id, name, category_id, operation, redefines_id, description, difference_notes, notes, no_errors, usage_mode, evidence) VALUES (200011, 200001, 'GOSUB', 1, 'ADD', NULL, 'Calls a subroutine: RETURN goes back to the statement after the GOSUB.', NULL, 'Part II of the May manual [1] is missing: taken from the 2nd edition manual [2] pp. 42-43, which says that a GOSUB inside a subroutine "just won''t work": no nesting. The compiler of February 1965 (DTSS-Win) already runs nested GOSUBs correctly. Kurtz [9] writes that GOSUB "used a stack for the return address", which does not agree with [2].', 0, 'PROGRAM', 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280139, 'entry', 200011, 200002, '42-43', NULL);
INSERT INTO test_limit (id, machine_id, entry_id, ceiling, evidence, reason) VALUES (286011, 200001, 200011, 'MANUAL', 'INFERRED', 'DTSS-Win runs the compiler of February 1965 for the GE-235, not the 1964 compiler of the GE-225 (no copy of it is among the sources): the entry can be tested only through its identity with the 2nd edition.');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, return_min_inclusive, return_max_inclusive, precedence, associativity, operator_class_id, evidence) VALUES (200012, 200011, 1, NULL, NULL, 'GOSUB N', NULL, NULL, NULL, 1, 1, NULL, NULL, NULL, 'INFERRED');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280140, 'syntax_form', 200012, 200002, '42-43', NULL);
INSERT INTO syntax_difference (form_id, kind, description, evidence) VALUES (200012, 'NOTATION', 'The manual prints a typical statement (`GOSUB N`) instead of a general form: its letters, numbers or words stand for the parts that the rebuilt syntax names. Same statement, another notation; no behaviour differs.', 'INFERRED');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (200019, 200012, 'line', 'NONE', 'UNDEFINED_NUMBER', 'ERROR', 'Target line number.', 'INFERRED');
INSERT INTO parameter_limit (parameter_id, minimum, maximum, notes, min_inclusive, max_inclusive, evidence) VALUES (200019, 1, 99999, NULL, 1, 1, 'INFERRED');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (2000069, 200012, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (2000070, 200012, 2000069, 1, 'KEYWORD', 0, NULL, 200015);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000071, 200012, 2000069, 2, 'PARAMETER', 0, NULL, 200019, 200002);
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 200012, id, 'FULL', NULL, 'MANUAL' FROM action WHERE code = 'FLOW_GOSUB';
INSERT INTO entry_error (entry_id, form_id, parameter_id, error_code, operation, cause, verified, position, evidence) VALUES (200011, NULL, NULL, 'INCORRECT_FORMAT', 'ADD', 'The statement is not written in its form (compiler listing [7]).', 0, 1, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280141, 'entry_error', last_insert_rowid(), 200002, NULL, NULL);
INSERT INTO entry_error (entry_id, form_id, parameter_id, error_code, operation, cause, verified, position, evidence) VALUES (200011, NULL, NULL, 'ILLEGAL_LINE_NUMBER', 'ADD', 'The line number has the wrong form or more than five digits (compiler listing [7]).', 0, 2, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280142, 'entry_error', last_insert_rowid(), 200002, NULL, NULL);
INSERT INTO entry_error (entry_id, form_id, parameter_id, error_code, operation, cause, verified, position, evidence) VALUES (200011, NULL, NULL, 'UNDEFINED_NUMBER', 'ADD', 'The line does not exist (compiler listing [7]).', 0, 3, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280143, 'entry_error', last_insert_rowid(), 200002, NULL, NULL);
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (200011, 200012, 1, 'Call a subroutine', 'STOP comes with the 2nd edition: in the 1st write `40 GO TO 120`.', '10 LET X = 3
20 GOSUB 100
30 PRINT Y
40 STOP
100 LET Y = X*X
110 RETURN
120 END', '9', 0, 'INFERRED');
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (200011, 200012, 2, 'Greatest common divisor', 'GCD 30 for 60 and 90, 8 for 38456 and 64872; it stops when the data run out.', '10 PRINT "A", "B", "GCD"
20 READ A, B
30 LET X = A
40 LET Y = B
50 GOSUB 200
90 PRINT A, B, G
100 GOTO 20
110 DATA 60, 90
120 DATA 38456, 64872
200 LET Q = INT(X/Y)
210 LET R = X - Q*Y
220 IF R = 0 THEN 300
230 LET X = Y
240 LET Y = R
250 GOTO 200
300 LET G = Y
310 RETURN
999 END', 'A              B              GCD
 60             90             30
 38456          64872          8

OUT OF DATA IN  20', 0, 'TESTED');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280144, 'example', last_insert_rowid(), 200008, 'LIB/GCD', NULL);

-- RETURN (STATEMENT)
INSERT INTO entry (id, layer_id, name, category_id, operation, redefines_id, description, difference_notes, notes, no_errors, usage_mode, evidence) VALUES (200012, 200001, 'RETURN', 1, 'ADD', NULL, 'Goes back to the statement after the last GOSUB.', NULL, 'Taken from the 2nd edition manual [2] (Part II of [1] is missing).', 0, 'PROGRAM', 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280145, 'entry', 200012, 200002, '42-43', NULL);
INSERT INTO test_limit (id, machine_id, entry_id, ceiling, evidence, reason) VALUES (286012, 200001, 200012, 'MANUAL', 'INFERRED', 'DTSS-Win runs the compiler of February 1965 for the GE-235, not the 1964 compiler of the GE-225 (no copy of it is among the sources): the entry can be tested only through its identity with the 2nd edition.');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, return_min_inclusive, return_max_inclusive, precedence, associativity, operator_class_id, evidence) VALUES (200013, 200012, 1, NULL, NULL, 'RETURN', NULL, NULL, NULL, 1, 1, NULL, NULL, NULL, 'INFERRED');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280146, 'syntax_form', 200013, 200002, '42-43', NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (2000072, 200013, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (2000073, 200013, 2000072, 1, 'KEYWORD', 0, NULL, 200016);
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 200013, id, 'FULL', NULL, 'MANUAL' FROM action WHERE code = 'FLOW_RETURN';
INSERT INTO entry_error (entry_id, form_id, parameter_id, error_code, operation, cause, verified, position, evidence) VALUES (200012, NULL, NULL, 'ILLEGAL_RETURN', 'ADD', 'RETURN before any GOSUB (from [2]).', 0, 1, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280147, 'entry_error', last_insert_rowid(), 200002, NULL, NULL);
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (200012, 200013, 1, 'Two calls', 'The same subroutine is called twice; each RETURN goes back to the line after its own GOSUB.', '10 GOSUB 100
20 GOSUB 100
30 GO TO 999
100 PRINT "HELLO"
110 RETURN
999 END', 'HELLO
HELLO', 0, 'INFERRED');
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (200012, 200013, 2, 'GCD of three numbers', 'The same subroutine called twice: GCD 30, then 1.', '10 PRINT "A", "B", "C", "GCD"
20 READ A, B, C
30 LET X = A
40 LET Y = B
50 GOSUB 200
60 LET X = G
70 LET Y = C
80 GOSUB 200
90 PRINT A, B, C, G
100 GOTO 20
110 DATA 60, 90, 120
120 DATA 38456, 64872, 98765
200 LET Q = INT(X/Y)
210 LET R = X - Q*Y
220 IF R = 0 THEN 300
230 LET X = Y
240 LET Y = R
250 GOTO 200
300 LET G = Y
310 RETURN
999 END', 'A              B              C              GCD
 60             90             120            30
 38456          64872          98765          1

OUT OF DATA IN  20', 0, 'TESTED');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280148, 'example', last_insert_rowid(), 200008, 'LIB/GCD3NO', NULL);

-- DIM (STATEMENT)
INSERT INTO entry (id, layer_id, name, category_id, operation, redefines_id, description, difference_notes, notes, no_errors, usage_mode, evidence) VALUES (200013, 200001, 'DIM', 1, 'ADD', NULL, 'Gives lists and tables more elements than the default.', NULL, 'Taken from the 2nd edition manual [2] p. 38 (Part II of [1] is missing). According to source [5] the 1st edition needed DIM only for more than 10 elements, numbered from 1.', 0, 'PROGRAM', 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280149, 'entry', 200013, 200002, '38', NULL);
INSERT INTO test_limit (id, machine_id, entry_id, ceiling, evidence, reason) VALUES (286013, 200001, 200013, 'MANUAL', 'INFERRED', 'DTSS-Win runs the compiler of February 1965 for the GE-235, not the 1964 compiler of the GE-225 (no copy of it is among the sources): the entry can be tested only through its identity with the 2nd edition.');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, return_min_inclusive, return_max_inclusive, precedence, associativity, operator_class_id, evidence) VALUES (200014, 200013, 1, NULL, NULL, 'DIM A(17), B(15,20)', NULL, NULL, NULL, 1, 1, NULL, NULL, NULL, 'INFERRED');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280150, 'syntax_form', 200014, 200002, '38', NULL);
INSERT INTO syntax_difference (form_id, kind, description, evidence) VALUES (200014, 'EXAMPLE', 'The manual prints a worked example (`DIM A(17), B(15,20)`) instead of a general form; the rebuilt syntax names the parts of the statement. Same statement, no behaviour differs.', 'INFERRED');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (200020, 200014, 'array', 'NONE', NULL, NULL, 'Name of the array.', 'INFERRED');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (200021, 200014, 'size_1', 'NONE', NULL, NULL, 'Highest subscript of the dimension.', 'INFERRED');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (200022, 200014, 'size_2', 'NONE', NULL, NULL, 'Highest subscript of the dimension.', 'INFERRED');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (2000074, 200014, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (2000075, 200014, 2000074, 1, 'KEYWORD', 0, NULL, 200017);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, separator, min_occ, max_occ) VALUES (2000076, 200014, 2000074, 2, 'REPEAT', 0, NULL, ',', 1, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (2000077, 200014, 2000076, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000078, 200014, 2000077, 1, 'PARAMETER', 0, NULL, 200020, 200012);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (2000079, 200014, 2000077, 2, 'LITERAL', 1, NULL, '(');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000080, 200014, 2000077, 3, 'PARAMETER', 1, NULL, 200021, 200001);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (2000081, 200014, 2000077, 4, 'OPTIONAL', 1, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (2000082, 200014, 2000081, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (2000083, 200014, 2000082, 1, 'LITERAL', 1, NULL, ',');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000084, 200014, 2000082, 2, 'PARAMETER', 1, NULL, 200022, 200001);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (2000085, 200014, 2000077, 5, 'LITERAL', 1, NULL, ')');
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 200014, id, 'PARTIAL', 'Numeric arrays of one or two dimensions', 'MANUAL' FROM action WHERE code = 'VAR_DIM';
INSERT INTO entry_error (entry_id, form_id, parameter_id, error_code, operation, cause, verified, position, evidence) VALUES (200013, NULL, NULL, 'DIMENSION_TOO_LARGE', 'ADD', 'From [2].', 0, 1, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280151, 'entry_error', last_insert_rowid(), 200002, NULL, NULL);
INSERT INTO entry_error (entry_id, form_id, parameter_id, error_code, operation, cause, verified, position, evidence) VALUES (200013, NULL, NULL, 'CUT_PROGRAM_OR_DIMS', 'ADD', 'The arrays take too much room (from [2]).', 0, 2, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280152, 'entry_error', last_insert_rowid(), 200002, NULL, NULL);
INSERT INTO entry_error (entry_id, form_id, parameter_id, error_code, operation, cause, verified, position, evidence) VALUES (200013, NULL, NULL, 'INCORRECT_FORMAT', 'ADD', 'The statement is not written in its form (compiler listing [7]).', 0, 3, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280153, 'entry_error', last_insert_rowid(), 200002, NULL, NULL);
INSERT INTO entry_error (entry_id, form_id, parameter_id, error_code, operation, cause, verified, position, evidence) VALUES (200013, NULL, NULL, 'ILLEGAL_VARIABLE', 'ADD', 'The name of an array is not a letter (compiler listing [7]).', 0, 4, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280154, 'entry_error', last_insert_rowid(), 200002, NULL, NULL);
INSERT INTO entry_error (entry_id, form_id, parameter_id, error_code, operation, cause, verified, position, evidence) VALUES (200013, NULL, NULL, 'ILLEGAL_LINE_NUMBER', 'ADD', 'A size of the wrong form: the compiler reads it with the routine of the line numbers, so the message is ILLEGAL NUMBER (compiler listing [7]).', 0, 5, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280155, 'entry_error', last_insert_rowid(), 200002, NULL, NULL);
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (200013, 200014, 1, 'A longer list', 'DIM A(20) makes a list of 20 elements; the program fills it with squares and prints the last, 400.', '10 DIM A(20)
20 FOR I = 1 TO 20
30 LET A(I) = I*I
40 NEXT I
50 PRINT A(20)
60 END', '400', 0, 'INFERRED');

-- REM (STATEMENT)
INSERT INTO entry (id, layer_id, name, category_id, operation, redefines_id, description, difference_notes, notes, no_errors, usage_mode, evidence) VALUES (200014, 200001, 'REM', 1, 'ADD', NULL, 'Remark: does nothing.', NULL, 'Taken from the 2nd edition manual [2] p. 45 (Part II of [1] is missing). It takes any text up to the end of the line and cannot fail: DTSS-Win (compiler of February 1965) ran it as line 1, with no text, just before END, with 70 characters and as the target of a GO TO with no message (tests T354-T358).', 1, 'PROGRAM', 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280156, 'entry', 200014, 200002, '45', NULL);
INSERT INTO test_limit (id, machine_id, entry_id, ceiling, evidence, reason) VALUES (286014, 200001, 200014, 'MANUAL', 'INFERRED', 'DTSS-Win runs the compiler of February 1965 for the GE-235, not the 1964 compiler of the GE-225 (no copy of it is among the sources): the entry can be tested only through its identity with the 2nd edition.');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, return_min_inclusive, return_max_inclusive, precedence, associativity, operator_class_id, evidence) VALUES (200015, 200014, 1, NULL, NULL, 'REM', NULL, NULL, NULL, 1, 1, NULL, NULL, NULL, 'INFERRED');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280157, 'syntax_form', 200015, 200002, '45', NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (200023, 200015, 'text', 'NONE', NULL, NULL, 'Comment ignored by the interpreter.', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (2000086, 200015, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (2000087, 200015, 2000086, 1, 'KEYWORD', 0, NULL, 200018);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (2000088, 200015, 2000086, 2, 'OPTIONAL', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000089, 200015, 2000088, 1, 'PARAMETER', 0, NULL, 200023, 200014);
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 200015, id, 'FULL', NULL, 'MANUAL' FROM action WHERE code = 'PROG_REM';
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (200014, 200015, 1, 'A remark', 'The REM line is ignored: the program prints 9.', '10 REM SQUARES
20 PRINT 3↑2
30 END', '9', 0, 'INFERRED');

-- SIN (FUNCTION)
INSERT INTO entry (id, layer_id, name, category_id, operation, redefines_id, description, difference_notes, notes, no_errors, usage_mode, evidence) VALUES (200015, 200001, 'SIN', 3, 'ADD', NULL, 'Sine; the argument is in radians.', NULL, NULL, 0, 'PROGRAM', 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280158, 'entry', 200015, 200001, '5', NULL);
INSERT INTO test_limit (id, machine_id, entry_id, ceiling, evidence, reason) VALUES (286015, 200001, 200015, 'MANUAL', 'INFERRED', 'DTSS-Win runs the compiler of February 1965 for the GE-235, not the 1964 compiler of the GE-225 (no copy of it is among the sources): the entry can be tested only through its identity with the 2nd edition.');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, return_min_inclusive, return_max_inclusive, precedence, associativity, operator_class_id, evidence) VALUES (200016, 200015, 1, NULL, NULL, 'SIN(X)', 200002, -1, 1, 1, 1, NULL, NULL, NULL, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280159, 'syntax_form', 200016, 200001, '5', NULL);
INSERT INTO syntax_difference (form_id, kind, description, evidence) VALUES (200016, 'NOTATION', 'The manual prints a typical statement (`SIN(X)`) instead of a general form: its letters, numbers or words stand for the parts that the rebuilt syntax names. Same statement, another notation; no behaviour differs.', 'INFERRED');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (200024, 200016, 'angle', 'NONE', NULL, NULL, 'Angle, in radians.', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (2000090, 200016, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (2000091, 200016, 2000090, 1, 'KEYWORD', 0, NULL, 200019);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (2000092, 200016, 2000090, 2, 'LITERAL', 1, NULL, '(');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000093, 200016, 2000090, 3, 'PARAMETER', 1, NULL, 200024, 200005);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (2000094, 200016, 2000090, 4, 'LITERAL', 1, NULL, ')');
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 200016, id, 'FULL', NULL, 'MANUAL' FROM action WHERE code = 'MATH_SIN';
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (200015, 200016, 1, 'Sine of 30 degrees', 'The sine of an angle of pi/6 radians is .5.', '10 PRINT SIN(3.14159265/6)
20 END', '.5', 0, 'INFERRED');
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (200015, 200016, 2, 'Table of sines', 'Prints the sine of every 10 degrees from 0 to 180.', '10 LET P = 3.14159265
20 FOR D = 0 TO 180 STEP 10
30 PRINT D, SIN(D*P/180)
40 NEXT D
50 END', ' 0              0
 10             .173648
 20             .34202
 30             .5
 40             .642788
 50             .766044
 60             .866025
 70             .939693
 80             .984808
 90             1.
 100            .984808
 110            .939693
 120            .866025
 130            .766044
 140            .642788
 150            .5
 160            .34202
 170            .173648
 180            8.73115 E-9', 0, 'TESTED');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280160, 'example', last_insert_rowid(), 200008, 'BASSIN', NULL);

-- COS (FUNCTION)
INSERT INTO entry (id, layer_id, name, category_id, operation, redefines_id, description, difference_notes, notes, no_errors, usage_mode, evidence) VALUES (200016, 200001, 'COS', 3, 'ADD', NULL, 'Cosine; the argument is in radians.', NULL, NULL, 0, 'PROGRAM', 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280161, 'entry', 200016, 200001, '5', NULL);
INSERT INTO test_limit (id, machine_id, entry_id, ceiling, evidence, reason) VALUES (286016, 200001, 200016, 'MANUAL', 'INFERRED', 'DTSS-Win runs the compiler of February 1965 for the GE-235, not the 1964 compiler of the GE-225 (no copy of it is among the sources): the entry can be tested only through its identity with the 2nd edition.');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, return_min_inclusive, return_max_inclusive, precedence, associativity, operator_class_id, evidence) VALUES (200017, 200016, 1, NULL, NULL, 'COS(X)', 200002, -1, 1, 1, 1, NULL, NULL, NULL, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280162, 'syntax_form', 200017, 200001, '5', NULL);
INSERT INTO syntax_difference (form_id, kind, description, evidence) VALUES (200017, 'NOTATION', 'The manual prints a typical statement (`COS(X)`) instead of a general form: its letters, numbers or words stand for the parts that the rebuilt syntax names. Same statement, another notation; no behaviour differs.', 'INFERRED');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (200025, 200017, 'angle', 'NONE', NULL, NULL, 'Angle, in radians.', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (2000095, 200017, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (2000096, 200017, 2000095, 1, 'KEYWORD', 0, NULL, 200020);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (2000097, 200017, 2000095, 2, 'LITERAL', 1, NULL, '(');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000098, 200017, 2000095, 3, 'PARAMETER', 1, NULL, 200025, 200005);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (2000099, 200017, 2000095, 4, 'LITERAL', 1, NULL, ')');
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 200017, id, 'FULL', NULL, 'MANUAL' FROM action WHERE code = 'MATH_COS';
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (200016, 200017, 1, 'Cosine of 0', 'The cosine of 0 is 1.', '10 PRINT COS(0)
20 END', '1', 0, 'INFERRED');
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (200016, 200017, 2, 'Table of cosines', 'Prints the cosine of every 10 degrees from 0 to 180.', '10 LET P = 3.14159265
20 FOR D = 0 TO 180 STEP 10
30 PRINT D, COS(D*P/180)
40 NEXT D
50 END', ' 0              1
 10             .984808
 20             .939693
 30             .866025
 40             .766044
 50             .642788
 60             .5
 70             .34202
 80             .173648
 90             5.82077 E-9
 100           -.173648
 110           -.34202
 120           -.5
 130           -.642788
 140           -.766044
 150           -.866025
 160           -.939693
 170           -.984808
 180           -1.', 0, 'TESTED');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280163, 'example', last_insert_rowid(), 200008, 'BASCOS', NULL);

-- TAN (FUNCTION)
INSERT INTO entry (id, layer_id, name, category_id, operation, redefines_id, description, difference_notes, notes, no_errors, usage_mode, evidence) VALUES (200017, 200001, 'TAN', 3, 'ADD', NULL, 'Tangent; the argument is in radians.', NULL, NULL, 0, 'PROGRAM', 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280164, 'entry', 200017, 200001, '5', NULL);
INSERT INTO test_limit (id, machine_id, entry_id, ceiling, evidence, reason) VALUES (286017, 200001, 200017, 'MANUAL', 'INFERRED', 'DTSS-Win runs the compiler of February 1965 for the GE-235, not the 1964 compiler of the GE-225 (no copy of it is among the sources): the entry can be tested only through its identity with the 2nd edition.');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, return_min_inclusive, return_max_inclusive, precedence, associativity, operator_class_id, evidence) VALUES (200018, 200017, 1, NULL, NULL, 'TAN(X)', 200002, NULL, NULL, 1, 1, NULL, NULL, NULL, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280165, 'syntax_form', 200018, 200001, '5', NULL);
INSERT INTO syntax_difference (form_id, kind, description, evidence) VALUES (200018, 'NOTATION', 'The manual prints a typical statement (`TAN(X)`) instead of a general form: its letters, numbers or words stand for the parts that the rebuilt syntax names. Same statement, another notation; no behaviour differs.', 'INFERRED');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (200026, 200018, 'angle', 'NONE', NULL, NULL, 'Angle, in radians.', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (2000100, 200018, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (2000101, 200018, 2000100, 1, 'KEYWORD', 0, NULL, 200021);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (2000102, 200018, 2000100, 2, 'LITERAL', 1, NULL, '(');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000103, 200018, 2000100, 3, 'PARAMETER', 1, NULL, 200026, 200005);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (2000104, 200018, 2000100, 4, 'LITERAL', 1, NULL, ')');
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 200018, id, 'FULL', NULL, 'MANUAL' FROM action WHERE code = 'MATH_TAN';
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (200017, 200018, 1, 'Tangent', 'The value is just under 1, so it is printed as 1.', '10 PRINT TAN(.785398)
20 END', '1.', 0, 'INFERRED');
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (200017, 200018, 2, 'Table of tangents', 'Prints the tangent of every 10 degrees from 0 to 180.', '10 LET P = 3.14159265
20 FOR D = 0 TO 180 STEP 10
30 PRINT D, TAN(D*P/180)
40 NEXT D
50 END', ' 0              0
 10             .176327
 20             .36397
 30             .57735
 40             .8391
 50             1.19175
 60             1.73205
 70             2.74748
 80             5.67128
 90             1.71799 E 8
 100           -5.67128
 110           -2.74748
 120           -1.73205
 130           -1.19175
 140           -.8391
 150           -.57735
 160           -.36397
 170           -.176327
 180           -8.73115 E-9', 0, 'TESTED');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280166, 'example', last_insert_rowid(), 200008, 'BASTAN', NULL);

-- ATN (FUNCTION)
INSERT INTO entry (id, layer_id, name, category_id, operation, redefines_id, description, difference_notes, notes, no_errors, usage_mode, evidence) VALUES (200018, 200001, 'ATN', 3, 'ADD', NULL, 'Arc tangent, in radians.', NULL, NULL, 0, 'PROGRAM', 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280167, 'entry', 200018, 200001, '5', NULL);
INSERT INTO test_limit (id, machine_id, entry_id, ceiling, evidence, reason) VALUES (286018, 200001, 200018, 'MANUAL', 'INFERRED', 'DTSS-Win runs the compiler of February 1965 for the GE-235, not the 1964 compiler of the GE-225 (no copy of it is among the sources): the entry can be tested only through its identity with the 2nd edition.');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, return_min_inclusive, return_max_inclusive, precedence, associativity, operator_class_id, evidence) VALUES (200019, 200018, 1, NULL, NULL, 'ATN(X)', 200002, NULL, NULL, 1, 1, NULL, NULL, NULL, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280168, 'syntax_form', 200019, 200001, '5', NULL);
INSERT INTO syntax_difference (form_id, kind, description, evidence) VALUES (200019, 'NOTATION', 'The manual prints a typical statement (`ATN(X)`) instead of a general form: its letters, numbers or words stand for the parts that the rebuilt syntax names. Same statement, another notation; no behaviour differs.', 'INFERRED');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (200027, 200019, 'expr', 'NONE', NULL, NULL, 'Numeric expression the function is applied to.', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (2000105, 200019, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (2000106, 200019, 2000105, 1, 'KEYWORD', 0, NULL, 200022);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (2000107, 200019, 2000105, 2, 'LITERAL', 1, NULL, '(');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000108, 200019, 2000105, 3, 'PARAMETER', 1, NULL, 200027, 200005);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (2000109, 200019, 2000105, 4, 'LITERAL', 1, NULL, ')');
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 200019, id, 'FULL', NULL, 'MANUAL' FROM action WHERE code = 'MATH_ATN';
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (200018, 200019, 1, 'Arc tangent', 'Four times the arc tangent of 1 gives pi, printed as 3.14159.', '10 PRINT 4*ATN(1)
20 END', '3.14159', 0, 'INFERRED');
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (200018, 200019, 2, 'Arc tangent in degrees', 'Prints the arc tangent of the numbers from -5 to 5, converted to degrees.', '10 LET P1 = 3.14159265
20 FOR T = -5 TO 5
30 PRINT ATN(T)*180/P1
40 NEXT T
50 END', '-78.6901
-75.9638
-71.5651
-63.435
-45.
 0
 45
 63.4349
 71.5651
 75.9638
 78.6901', 0, 'TESTED');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280169, 'example', last_insert_rowid(), 200008, 'BASATN', NULL);

-- EXP (FUNCTION)
INSERT INTO entry (id, layer_id, name, category_id, operation, redefines_id, description, difference_notes, notes, no_errors, usage_mode, evidence) VALUES (200019, 200001, 'EXP', 3, 'ADD', NULL, 'e raised to the argument.', NULL, NULL, 0, 'PROGRAM', 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280170, 'entry', 200019, 200001, '5', NULL);
INSERT INTO test_limit (id, machine_id, entry_id, ceiling, evidence, reason) VALUES (286019, 200001, 200019, 'MANUAL', 'INFERRED', 'DTSS-Win runs the compiler of February 1965 for the GE-235, not the 1964 compiler of the GE-225 (no copy of it is among the sources): the entry can be tested only through its identity with the 2nd edition.');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, return_min_inclusive, return_max_inclusive, precedence, associativity, operator_class_id, evidence) VALUES (200020, 200019, 1, NULL, NULL, 'EXP(A)', 200002, 0, NULL, 1, 1, NULL, NULL, NULL, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280171, 'syntax_form', 200020, 200001, '5', NULL);
INSERT INTO syntax_difference (form_id, kind, description, evidence) VALUES (200020, 'NOTATION', 'The manual prints a typical statement (`EXP(A)`) instead of a general form: its letters, numbers or words stand for the parts that the rebuilt syntax names. Same statement, another notation; no behaviour differs.', 'INFERRED');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (200028, 200020, 'expr', 'NONE', NULL, NULL, 'Numeric expression the function is applied to.', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (2000110, 200020, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (2000111, 200020, 2000110, 1, 'KEYWORD', 0, NULL, 200023);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (2000112, 200020, 2000110, 2, 'LITERAL', 1, NULL, '(');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000113, 200020, 2000110, 3, 'PARAMETER', 1, NULL, 200028, 200005);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (2000114, 200020, 2000110, 4, 'LITERAL', 1, NULL, ')');
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 200020, id, 'FULL', NULL, 'MANUAL' FROM action WHERE code = 'MATH_EXP';
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (200019, 200020, 1, 'The number e', 'EXP(1) is the number e, 2.71828.', '10 PRINT EXP(1)
20 END', '2.71828', 0, 'INFERRED');
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (200019, 200020, 2, 'Table of exponentials', 'Prints EXP(X) for X from -1 to 1 in steps of .5.', '10 FOR X = -1 TO 1 STEP .5
20 PRINT X, EXP(X)
30 NEXT X
40 END', '-1              .367879
-.5             .606531
 0              1
 .5             1.64872
 1              2.71828', 0, 'TESTED');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280172, 'example', last_insert_rowid(), 200008, 'BASEXP', NULL);

-- LOG (FUNCTION)
INSERT INTO entry (id, layer_id, name, category_id, operation, redefines_id, description, difference_notes, notes, no_errors, usage_mode, evidence) VALUES (200020, 200001, 'LOG', 3, 'ADD', NULL, 'Natural logarithm.', NULL, 'The 2nd edition manual [2] says that the logarithm is taken of the absolute value of the argument, with no message.', 0, 'PROGRAM', 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280173, 'entry', 200020, 200001, '5', NULL);
INSERT INTO test_limit (id, machine_id, entry_id, ceiling, evidence, reason) VALUES (286020, 200001, 200020, 'MANUAL', 'INFERRED', 'DTSS-Win runs the compiler of February 1965 for the GE-235, not the 1964 compiler of the GE-225 (no copy of it is among the sources): the entry can be tested only through its identity with the 2nd edition.');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, return_min_inclusive, return_max_inclusive, precedence, associativity, operator_class_id, evidence) VALUES (200021, 200020, 1, NULL, NULL, 'LOG(A)', 200002, NULL, NULL, 1, 1, NULL, NULL, NULL, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280174, 'syntax_form', 200021, 200001, '5', NULL);
INSERT INTO syntax_difference (form_id, kind, description, evidence) VALUES (200021, 'NOTATION', 'The manual prints a typical statement (`LOG(A)`) instead of a general form: its letters, numbers or words stand for the parts that the rebuilt syntax names. Same statement, another notation; no behaviour differs.', 'INFERRED');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (200029, 200021, 'expr', 'NONE', NULL, NULL, 'Numeric expression the function is applied to.', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (2000115, 200021, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (2000116, 200021, 2000115, 1, 'KEYWORD', 0, NULL, 200024);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (2000117, 200021, 2000115, 2, 'LITERAL', 1, NULL, '(');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000118, 200021, 2000115, 3, 'PARAMETER', 1, NULL, 200029, 200005);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (2000119, 200021, 2000115, 4, 'LITERAL', 1, NULL, ')');
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 200021, id, 'FULL', NULL, 'MANUAL' FROM action WHERE code = 'MATH_LN';
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (200020, 200021, 1, 'Average of 100 logarithms', 'Averages the common logarithms of the integers 1 to 100 with a DEF function; the result is 1.5797.', '10 PRINT "AVERAGE OF 100 LOGS"
20 LET S = 0
30 FOR N = 1 TO 100
40 LET S = S + FNL(N)
50 NEXT N
60 LET S = S/100
70 PRINT S
80 DEF FNL(Z) = LOG(Z)/LOG(10)
99 END', 'AVERAGE OF 100 LOGS
1.5797', 0, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280175, 'example', last_insert_rowid(), 200001, '21', NULL);
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (200020, 200021, 2, 'Natural and common logarithms', 'Prints the natural and the common logarithm of the numbers from 1 to 10.', '10 FOR X = 1 TO 10
20 PRINT X, LOG(X), LOG(X)/LOG(10)
30 NEXT X
40 END', ' 1              0              0
 2              .693147        .30103
 3              1.09861        .477121
 4              1.38629        .60206
 5              1.60944        .69897
 6              1.79176        .778151
 7              1.94591        .845098
 8              2.07944        .90309
 9              2.19722        .954243
 10             2.30259        1', 0, 'TESTED');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280176, 'example', last_insert_rowid(), 200008, 'BASLOG', NULL);

-- SQR (FUNCTION)
INSERT INTO entry (id, layer_id, name, category_id, operation, redefines_id, description, difference_notes, notes, no_errors, usage_mode, evidence) VALUES (200021, 200001, 'SQR', 3, 'ADD', NULL, 'Square root of the absolute value of the argument.', NULL, 'The square root is always taken of the absolute value: `SQR(-4)` = 2, with no message [1] p. 5. The compiler of February 1965 (DTSS-Win) prints `SQUARE ROOT OF NEGATIVE NUMBER IN n`, then goes on with the root of the absolute value.', 0, 'PROGRAM', 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280177, 'entry', 200021, 200001, '5', NULL);
INSERT INTO test_limit (id, machine_id, entry_id, ceiling, evidence, reason) VALUES (286021, 200001, 200021, 'MANUAL', 'INFERRED', 'DTSS-Win runs the compiler of February 1965 for the GE-235, not the 1964 compiler of the GE-225 (no copy of it is among the sources): the entry can be tested only through its identity with the 2nd edition.');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, return_min_inclusive, return_max_inclusive, precedence, associativity, operator_class_id, evidence) VALUES (200022, 200021, 1, NULL, NULL, 'SQR(A)', 200002, 0, NULL, 1, 1, NULL, NULL, NULL, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280178, 'syntax_form', 200022, 200001, '5', NULL);
INSERT INTO syntax_difference (form_id, kind, description, evidence) VALUES (200022, 'NOTATION', 'The manual prints a typical statement (`SQR(A)`) instead of a general form: its letters, numbers or words stand for the parts that the rebuilt syntax names. Same statement, another notation; no behaviour differs.', 'INFERRED');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (200030, 200022, 'expr', 'NONE', NULL, NULL, 'Numeric expression the function is applied to.', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (2000120, 200022, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (2000121, 200022, 2000120, 1, 'KEYWORD', 0, NULL, 200025);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (2000122, 200022, 2000120, 2, 'LITERAL', 1, NULL, '(');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000123, 200022, 2000120, 3, 'PARAMETER', 1, NULL, 200030, 200005);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (2000124, 200022, 2000120, 4, 'LITERAL', 1, NULL, ')');
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 200022, id, 'FULL', NULL, 'MANUAL' FROM action WHERE code = 'MATH_SQR';
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (200021, 200022, 1, 'Root of a negative number', 'The square root of -4 uses the absolute value: DTSS-Win prints SQUARE ROOT OF NEGATIVE NUMBER IN 10 and then 2.', '10 PRINT SQR(-4)
20 END', 'SQUARE ROOT OF NEGATIVE NUMBER IN 10
2', 0, 'INFERRED');
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (200021, 200022, 2, 'Table of square roots', 'Prints the square root of the numbers from 0 to 10.', '10 FOR X = 0 TO 10
20 PRINT X, SQR(X)
30 NEXT X
40 END', ' 0              0
 1              1
 2              1.41421
 3              1.73205
 4              2
 5              2.23607
 6              2.44949
 7              2.64575
 8              2.82843
 9              3
 10             3.16228', 0, 'TESTED');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280179, 'example', last_insert_rowid(), 200008, 'BASSQR', NULL);

-- ABS (FUNCTION)
INSERT INTO entry (id, layer_id, name, category_id, operation, redefines_id, description, difference_notes, notes, no_errors, usage_mode, evidence) VALUES (200022, 200001, 'ABS', 3, 'ADD', NULL, 'Absolute value.', NULL, NULL, 0, 'PROGRAM', 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280180, 'entry', 200022, 200001, '6', NULL);
INSERT INTO test_limit (id, machine_id, entry_id, ceiling, evidence, reason) VALUES (286022, 200001, 200022, 'MANUAL', 'INFERRED', 'DTSS-Win runs the compiler of February 1965 for the GE-235, not the 1964 compiler of the GE-225 (no copy of it is among the sources): the entry can be tested only through its identity with the 2nd edition.');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, return_min_inclusive, return_max_inclusive, precedence, associativity, operator_class_id, evidence) VALUES (200023, 200022, 1, NULL, NULL, 'ABS(X)', 200002, 0, NULL, 1, 1, NULL, NULL, NULL, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280181, 'syntax_form', 200023, 200001, '6', NULL);
INSERT INTO syntax_difference (form_id, kind, description, evidence) VALUES (200023, 'NOTATION', 'The manual prints a typical statement (`ABS(X)`) instead of a general form: its letters, numbers or words stand for the parts that the rebuilt syntax names. Same statement, another notation; no behaviour differs.', 'INFERRED');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (200031, 200023, 'expr', 'NONE', NULL, NULL, 'Numeric expression the function is applied to.', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (2000125, 200023, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (2000126, 200023, 2000125, 1, 'KEYWORD', 0, NULL, 200026);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (2000127, 200023, 2000125, 2, 'LITERAL', 1, NULL, '(');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000128, 200023, 2000125, 3, 'PARAMETER', 1, NULL, 200031, 200005);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (2000129, 200023, 2000125, 4, 'LITERAL', 1, NULL, ')');
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 200023, id, 'FULL', NULL, 'MANUAL' FROM action WHERE code = 'MATH_ABS';
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (200022, 200023, 1, 'Absolute value', 'ABS drops the sign: the absolute value of -3.5 is 3.5.', '10 PRINT ABS(-3.5)
20 END', '3.5', 0, 'INFERRED');
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (200022, 200023, 2, 'Absolute values', 'Prints the thirds from -3.33333 to 3.33333 with their absolute values.', '10 FOR N = -10 TO 10 STEP 2
15 LET X = N/3
20 PRINT X, ABS(X)
30 NEXT N
40 END', '-3.33333        3.33333
-2.66667        2.66667
-2              2
-1.33333        1.33333
-.666667        .666667
 0              0
 .666667        .666667
 1.33333        1.33333
 2              2
 2.66667        2.66667
 3.33333        3.33333', 0, 'TESTED');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280182, 'example', last_insert_rowid(), 200008, 'BASABS', NULL);

-- RND (FUNCTION)
INSERT INTO entry (id, layer_id, name, category_id, operation, redefines_id, description, difference_notes, notes, no_errors, usage_mode, evidence) VALUES (200023, 200001, 'RND', 3, 'ADD', NULL, 'Random number between 0 and 1.', NULL, 'The May manual only names it ("see Part II"): taken from the 2nd edition manual [2] pp. 39-40. Every run gives the same sequence. DTSS-Win (compiler of February 1965) confirms it: in LIB/GUESS, `INT(100*RND(0)+1)` gives 75 at the start of every RUN, then 20. Kurtz [9] confirms the dummy argument in the 1st edition ("no doubt we were merely being lazy").', 0, 'PROGRAM', 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280183, 'entry', 200023, 200002, '39-40', NULL);
INSERT INTO test_limit (id, machine_id, entry_id, ceiling, evidence, reason) VALUES (286023, 200001, 200023, 'MANUAL', 'INFERRED', 'DTSS-Win runs the compiler of February 1965 for the GE-235, not the 1964 compiler of the GE-225 (no copy of it is among the sources): the entry can be tested only through its identity with the 2nd edition.');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, return_min_inclusive, return_max_inclusive, precedence, associativity, operator_class_id, evidence) VALUES (200024, 200023, 1, NULL, NULL, 'RND(X)', 200002, 0, 1, 1, 1, NULL, NULL, NULL, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280184, 'syntax_form', 200024, 200002, '39-40', NULL);
INSERT INTO syntax_difference (form_id, kind, description, evidence) VALUES (200024, 'NOTATION', 'The manual prints a typical statement (`RND(X)`) instead of a general form: its letters, numbers or words stand for the parts that the rebuilt syntax names. Same statement, another notation; no behaviour differs.', 'INFERRED');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (200032, 200024, 'dummy', 'NONE', NULL, NULL, 'Not used, the function ignores it.', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (2000130, 200024, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (2000131, 200024, 2000130, 1, 'KEYWORD', 0, NULL, 200027);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (2000132, 200024, 2000130, 2, 'LITERAL', 1, NULL, '(');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000133, 200024, 2000130, 3, 'PARAMETER', 1, NULL, 200032, 200005);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (2000134, 200024, 2000130, 4, 'LITERAL', 1, NULL, ')');
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 200024, id, 'PARTIAL', 'Only between 0 and 1', 'MANUAL' FROM action WHERE code = 'RND_VALUE';
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (200023, 200024, 1, 'Three random numbers', 'The same three numbers at every run.', '10 FOR I = 1 TO 3
20 PRINT RND(0),
30 NEXT I
40 END', NULL, 0, 'INFERRED');
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (200023, 200024, 2, 'Three random numbers', 'Prints three random numbers; the third is shown as 4.12519 E-2, the form used below .1.', '10 LET T = 3
15 FOR N = 1 TO T
20 PRINT RND(0)
30 NEXT N
40 END', ' .746478
 .196324
 4.12519 E-2', 0, 'TESTED');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280185, 'example', last_insert_rowid(), 200008, 'BASRND', NULL);

-- INT (FUNCTION)
INSERT INTO entry (id, layer_id, name, category_id, operation, redefines_id, description, difference_notes, notes, no_errors, usage_mode, evidence) VALUES (200024, 200001, 'INT', 3, 'ADD', NULL, 'Integer part, truncated towards zero.', NULL, 'The May manual only names it: taken from the 2nd edition manual [2] p. 39, where `INT(-7.8)` = -7. Rounding: `INT(X+.5)` for positive X, `INT(X-.5)` for negative X. Kurtz [9] quotes the complete 1st edition manual (June 1964, p. 31): `INT(3.45)` = 3, `INT(-34.567)` = -34.', 0, 'PROGRAM', 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280186, 'entry', 200024, 200002, '39', NULL);
INSERT INTO test_limit (id, machine_id, entry_id, ceiling, evidence, reason) VALUES (286024, 200001, 200024, 'MANUAL', 'INFERRED', 'DTSS-Win runs the compiler of February 1965 for the GE-235, not the 1964 compiler of the GE-225 (no copy of it is among the sources): the entry can be tested only through its identity with the 2nd edition.');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, return_min_inclusive, return_max_inclusive, precedence, associativity, operator_class_id, evidence) VALUES (200025, 200024, 1, NULL, NULL, 'INT(X)', 200002, NULL, NULL, 1, 1, NULL, NULL, NULL, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280187, 'syntax_form', 200025, 200002, '39', NULL);
INSERT INTO syntax_difference (form_id, kind, description, evidence) VALUES (200025, 'NOTATION', 'The manual prints a typical statement (`INT(X)`) instead of a general form: its letters, numbers or words stand for the parts that the rebuilt syntax names. Same statement, another notation; no behaviour differs.', 'INFERRED');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (200033, 200025, 'expr', 'NONE', NULL, NULL, 'Numeric expression the function is applied to.', 'MANUAL');
INSERT INTO form_conversion (form_id, from_standard_type_id, to_standard_type_id, mode, notes, evidence) VALUES (200025, 6, 6, 'TRUNCATE', 'The result is still a real number.', 'TESTED');
INSERT INTO fact_source (id, table_name, row_id, source_id) SELECT 280188, 'form_conversion', last_insert_rowid(), source_id FROM fact_source WHERE table_name = 'syntax_form' AND row_id = 200025;
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (2000135, 200025, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (2000136, 200025, 2000135, 1, 'KEYWORD', 0, NULL, 200028);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (2000137, 200025, 2000135, 2, 'LITERAL', 1, NULL, '(');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000138, 200025, 2000135, 3, 'PARAMETER', 1, NULL, 200033, 200005);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (2000139, 200025, 2000135, 4, 'LITERAL', 1, NULL, ')');
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 200025, id, 'PARTIAL', 'Truncation towards zero, not the floor', 'MANUAL' FROM action WHERE code = 'MATH_INT';
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (200024, 200025, 1, 'Truncation', 'INT cuts off the decimals in the first two editions: 7.8 gives 7 and -7.8 gives -7.', '10 PRINT INT(7.8), INT(-7.8)
20 END', '7            -7', 0, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280189, 'example', last_insert_rowid(), 200002, '39', NULL);
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (200024, 200025, 2, 'Integer part of thirds', 'Prints the thirds from -3.33333 to 3.33333 with their integer parts.', '10 FOR N = -10 TO 10 STEP 2
15 LET X = N/3
20 PRINT X, INT(X)
30 NEXT N
40 END', '-3.33333       -3
-2.66667       -2
-2             -2
-1.33333       -1
-.666667        0
 0              0
 .666667        0
 1.33333        1
 2              2
 2.66667        2
 3.33333        3', 0, 'TESTED');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280190, 'example', last_insert_rowid(), 200008, 'BASINT', NULL);

-- FN (FUNCTION)
INSERT INTO entry (id, layer_id, name, category_id, operation, redefines_id, description, difference_notes, notes, no_errors, usage_mode, evidence) VALUES (200025, 200001, 'FN', 3, 'ADD', NULL, 'Calls a function defined with DEF.', NULL, NULL, 0, 'PROGRAM', 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280191, 'entry', 200025, 200001, '13', NULL);
INSERT INTO test_limit (id, machine_id, entry_id, ceiling, evidence, reason) VALUES (286025, 200001, 200025, 'MANUAL', 'INFERRED', 'DTSS-Win runs the compiler of February 1965 for the GE-235, not the 1964 compiler of the GE-225 (no copy of it is among the sources): the entry can be tested only through its identity with the 2nd edition.');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, return_min_inclusive, return_max_inclusive, precedence, associativity, operator_class_id, evidence) VALUES (200026, 200025, 1, NULL, NULL, 'FNC(X)', 200002, NULL, NULL, 1, 1, NULL, NULL, NULL, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280192, 'syntax_form', 200026, 200001, '13', NULL);
INSERT INTO syntax_difference (form_id, kind, description, evidence) VALUES (200026, 'NOTATION', 'The manual prints a typical statement (`FNC(X)`) instead of a general form: its letters, numbers or words stand for the parts that the rebuilt syntax names. Same statement, another notation; no behaviour differs.', 'INFERRED');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (200034, 200026, 'name', 'NONE', NULL, NULL, 'Name of the function.', 'MANUAL');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (200035, 200026, 'argument', 'NONE', NULL, NULL, 'Value passed to the function.', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (2000140, 200026, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (2000141, 200026, 2000140, 1, 'KEYWORD', 0, NULL, 200012);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000142, 200026, 2000140, 2, 'PARAMETER', 1, NULL, 200034, 200004);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (2000143, 200026, 2000140, 3, 'LITERAL', 1, NULL, '(');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000144, 200026, 2000140, 4, 'PARAMETER', 1, NULL, 200035, 200005);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (2000145, 200026, 2000140, 5, 'LITERAL', 1, NULL, ')');
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 200026, id, 'FULL', NULL, 'MANUAL' FROM action WHERE code = 'FN_CALL';
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (200025, 200026, 1, 'Root of a function', 'Finds the root of a function by halving the step until the value is small enough: .837585.', '10 PRINT "ROOT OF FUNCTION."
30 DEF FNF(Z) = Z↑5 + Z↑3 - 1
40 LET X = 0
50 LET D = .5
60 LET Y = FNF(X)
70 IF Y = 0 THEN 200
80 IF Y > 0 THEN 150
90 LET X = X + D
100 GO TO 160
150 LET X = X - D
160 IF D < .0001 THEN 200
170 LET D = D/2
180 GO TO 60
200 PRINT "ROOT =" X
999 END', 'ROOT OF FUNCTION.
ROOT = .837585', 0, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280193, 'example', last_insert_rowid(), 200001, '22', NULL);

-- ↑ (OPERATOR)
INSERT INTO entry (id, layer_id, name, category_id, operation, redefines_id, description, difference_notes, notes, no_errors, usage_mode, evidence) VALUES (200026, 200001, '↑', 4, 'ADD', NULL, 'Raise to a power, of the absolute value of the base.', NULL, '`A↑B` is computed as |A|↑B: for a negative X write `X*X*X`, not `X↑3` [1] p. 5 (also [2] p. 9). `A↑B↑C` is `(A↑B)↑C` [2] p. 10. The DTSS-Win simulator, which runs a compiler of February 1965, gives `(-2)↑3` = -8: the sign was already kept by then.', 0, 'PROGRAM', 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280194, 'entry', 200026, 200001, '5', NULL);
INSERT INTO test_limit (id, machine_id, entry_id, ceiling, evidence, reason) VALUES (286026, 200001, 200026, 'MANUAL', 'INFERRED', 'DTSS-Win runs the compiler of February 1965 for the GE-235, not the 1964 compiler of the GE-225 (no copy of it is among the sources): the entry can be tested only through its identity with the 2nd edition.');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, return_min_inclusive, return_max_inclusive, precedence, associativity, operator_class_id, evidence) VALUES (200027, 200026, 1, NULL, NULL, 'X↑2', 200002, 0, NULL, 1, 1, 4, 'LEFT', 1, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280195, 'syntax_form', 200027, 200001, '5', NULL);
INSERT INTO syntax_difference (form_id, kind, description, evidence) VALUES (200027, 'EXAMPLE', 'The manual prints a worked example (`X↑2`) instead of a general form; the rebuilt syntax names the parts of the statement. Same statement, no behaviour differs.', 'INFERRED');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (200036, 200027, 'left', 'NONE', NULL, NULL, 'Base: its absolute value is used, so X↑3 of a negative X is positive.', 'MANUAL');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (200037, 200027, 'right', 'NONE', NULL, NULL, 'Right operand.', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (2000146, 200027, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000147, 200027, 2000146, 1, 'PARAMETER', 0, NULL, 200036, 200005);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (2000148, 200027, 2000146, 2, 'KEYWORD', 0, NULL, 200033);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000149, 200027, 2000146, 3, 'PARAMETER', 0, NULL, 200037, 200005);
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 200027, id, 'PARTIAL', 'Of the absolute value of the base', 'MANUAL' FROM action WHERE code = 'OP_POWER';
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (200026, 200027, 1, 'Power of a negative number', 'DTSS-Win keeps the sign of a negative base and prints -8.', '10 PRINT (-2)↑3
20 END', '8', 0, 'INFERRED');

-- - (OPERATOR)
INSERT INTO entry (id, layer_id, name, category_id, operation, redefines_id, description, difference_notes, notes, no_errors, usage_mode, evidence) VALUES (200027, 200001, '-', 4, 'ADD', NULL, 'Change of sign and subtraction.', NULL, 'A leading minus sign comes **before** the power: `-X↑2` is `(-X)↑2`. [6] Corrected in the 3rd edition.', 0, 'PROGRAM', 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280196, 'entry', 200027, 200001, '5', NULL);
INSERT INTO test_limit (id, machine_id, entry_id, ceiling, evidence, reason) VALUES (286027, 200001, 200027, 'MANUAL', 'INFERRED', 'DTSS-Win runs the compiler of February 1965 for the GE-235, not the 1964 compiler of the GE-225 (no copy of it is among the sources): the entry can be tested only through its identity with the 2nd edition.');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, return_min_inclusive, return_max_inclusive, precedence, associativity, operator_class_id, evidence) VALUES (200028, 200027, 1, 'Change of sign', NULL, NULL, 200002, NULL, NULL, 1, 1, 5, 'NONE', 9, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280197, 'syntax_form', 200028, 200001, '5', NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (200038, 200028, 'operand', 'NONE', NULL, NULL, 'Operand of a unary operator.', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (2000150, 200028, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (2000151, 200028, 2000150, 1, 'KEYWORD', 0, NULL, 200030);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000152, 200028, 2000150, 2, 'PARAMETER', 1, NULL, 200038, 200005);
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 200028, id, 'FULL', NULL, 'MANUAL' FROM action WHERE code = 'OP_NEG';
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, return_min_inclusive, return_max_inclusive, precedence, associativity, operator_class_id, evidence) VALUES (200029, 200027, 2, 'Subtraction', NULL, NULL, 200002, NULL, NULL, 1, 1, 2, 'LEFT', 1, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280198, 'syntax_form', 200029, 200001, '5', NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (200039, 200029, 'left', 'NONE', NULL, NULL, 'Left operand.', 'MANUAL');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (200040, 200029, 'right', 'NONE', NULL, NULL, 'Right operand.', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (2000153, 200029, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000154, 200029, 2000153, 1, 'PARAMETER', 0, NULL, 200039, 200005);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (2000155, 200029, 2000153, 2, 'KEYWORD', 0, NULL, 200030);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000156, 200029, 2000153, 3, 'PARAMETER', 0, NULL, 200040, 200005);
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 200029, id, 'FULL', NULL, 'MANUAL' FROM action WHERE code = 'OP_SUB';
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (200027, 200028, 1, 'Minus before the power', 'In the first two editions the minus sign is applied before the power: -X↑2 with X = 3 is (-X)↑2, 9.', '10 LET X = 3
20 PRINT -X↑2
30 END', '9', 0, 'INFERRED');
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (200027, 200029, 2, 'Subtraction', 'Subtracts 5 from 2 and prints -3.', '10 LET S = 2 - 5
20 PRINT S
30 END', '-3', 0, 'TESTED');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280199, 'example', last_insert_rowid(), 200008, 'BASSUB', NULL);

-- * (OPERATOR)
INSERT INTO entry (id, layer_id, name, category_id, operation, redefines_id, description, difference_notes, notes, no_errors, usage_mode, evidence) VALUES (200028, 200001, '*', 4, 'ADD', NULL, 'Multiplication; it must always be written.', NULL, NULL, 0, 'PROGRAM', 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280200, 'entry', 200028, 200001, '5', NULL);
INSERT INTO test_limit (id, machine_id, entry_id, ceiling, evidence, reason) VALUES (286028, 200001, 200028, 'MANUAL', 'INFERRED', 'DTSS-Win runs the compiler of February 1965 for the GE-235, not the 1964 compiler of the GE-225 (no copy of it is among the sources): the entry can be tested only through its identity with the 2nd edition.');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, return_min_inclusive, return_max_inclusive, precedence, associativity, operator_class_id, evidence) VALUES (200030, 200028, 1, NULL, NULL, NULL, 200002, NULL, NULL, 1, 1, 3, 'LEFT', 1, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280201, 'syntax_form', 200030, 200001, '5', NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (200041, 200030, 'left', 'NONE', NULL, NULL, 'Left operand.', 'MANUAL');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (200042, 200030, 'right', 'NONE', NULL, NULL, 'Right operand.', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (2000157, 200030, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000158, 200030, 2000157, 1, 'PARAMETER', 0, NULL, 200041, 200005);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (2000159, 200030, 2000157, 2, 'KEYWORD', 0, NULL, 200031);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000160, 200030, 2000157, 3, 'PARAMETER', 0, NULL, 200042, 200005);
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 200030, id, 'FULL', NULL, 'MANUAL' FROM action WHERE code = 'OP_MUL';
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (200028, 200030, 1, 'Product', 'Multiplies 6 by 7 and prints 42.', '10 PRINT 6*7
20 END', '42', 0, 'INFERRED');

-- / (OPERATOR)
INSERT INTO entry (id, layer_id, name, category_id, operation, redefines_id, description, difference_notes, notes, no_errors, usage_mode, evidence) VALUES (200029, 200001, '/', 4, 'ADD', NULL, 'Division.', NULL, '`A/B/C` is `(A/B)/C` [2] p. 10. Division by zero is not described in [1] or [2]; the compiler of February 1965 (DTSS-Win) prints 1 for `1/0`, with no message. The GE manual [3] p. 36 describes another behaviour: DIVISION BY ZERO is printed, the largest positive number is the result and the program goes on; DTSS-Win shows none of the trap messages (DIVISION BY ZERO, OVERFLOW, UNDERFLOW). The cause of the 1 is in the dossier docs/systems/ge235-compiler-analysis.md (2026-12-01).', 0, 'PROGRAM', 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280202, 'entry', 200029, 200001, '5', NULL);
INSERT INTO test_limit (id, machine_id, entry_id, ceiling, evidence, reason) VALUES (286029, 200001, 200029, 'MANUAL', 'INFERRED', 'DTSS-Win runs the compiler of February 1965 for the GE-235, not the 1964 compiler of the GE-225 (no copy of it is among the sources): the entry can be tested only through its identity with the 2nd edition.');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, return_min_inclusive, return_max_inclusive, precedence, associativity, operator_class_id, evidence) VALUES (200031, 200029, 1, NULL, NULL, NULL, 200002, NULL, NULL, 1, 1, 3, 'LEFT', 1, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280203, 'syntax_form', 200031, 200001, '5', NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (200043, 200031, 'left', 'NONE', NULL, NULL, 'Left operand.', 'MANUAL');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (200044, 200031, 'right', 'NONE', NULL, NULL, 'Right operand.', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (2000161, 200031, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000162, 200031, 2000161, 1, 'PARAMETER', 0, NULL, 200043, 200005);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (2000163, 200031, 2000161, 2, 'KEYWORD', 0, NULL, 200032);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000164, 200031, 2000161, 3, 'PARAMETER', 0, NULL, 200044, 200005);
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 200031, id, 'FULL', NULL, 'MANUAL' FROM action WHERE code = 'OP_DIV';
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (200029, 200031, 1, 'Division from the left', 'Divisions are done from the left: 24/4/2 is 3.', '10 PRINT 24/4/2
20 END', '3', 0, 'INFERRED');

-- + (OPERATOR)
INSERT INTO entry (id, layer_id, name, category_id, operation, redefines_id, description, difference_notes, notes, no_errors, usage_mode, evidence) VALUES (200030, 200001, '+', 4, 'ADD', NULL, 'Addition.', NULL, 'Unary plus on DTSS-Win (compiler of February 1965, 2026-12-24, T639-T650): accepted at the start of an expression (`PRINT +5` prints 5, `PRINT +2^2` prints 4, `LET A=+5`, `+(2+3)`, `+A`, `IF +1<2`); refused with ILLEGAL FORMULA after an operator or another sign (`3*+2`, `3++2`, `3-+2`, `-+2`, `+-2`, `-+2^2`) and before a string. The unary minus is refused after an operator too (`3*-2`, `3--2`). The manuals do not describe a unary plus, so it is not entered as a form.', 0, 'PROGRAM', 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280204, 'entry', 200030, 200001, '5', NULL);
INSERT INTO test_limit (id, machine_id, entry_id, ceiling, evidence, reason) VALUES (286030, 200001, 200030, 'MANUAL', 'INFERRED', 'DTSS-Win runs the compiler of February 1965 for the GE-235, not the 1964 compiler of the GE-225 (no copy of it is among the sources): the entry can be tested only through its identity with the 2nd edition.');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, return_min_inclusive, return_max_inclusive, precedence, associativity, operator_class_id, evidence) VALUES (200032, 200030, 1, NULL, NULL, NULL, 200002, NULL, NULL, 1, 1, 2, 'LEFT', 1, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280205, 'syntax_form', 200032, 200001, '5', NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (200045, 200032, 'left', 'NONE', NULL, NULL, 'Left operand.', 'MANUAL');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (200046, 200032, 'right', 'NONE', NULL, NULL, 'Right operand.', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (2000165, 200032, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000166, 200032, 2000165, 1, 'PARAMETER', 0, NULL, 200045, 200005);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (2000167, 200032, 2000165, 2, 'KEYWORD', 0, NULL, 200029);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000168, 200032, 2000165, 3, 'PARAMETER', 0, NULL, 200046, 200005);
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 200032, id, 'FULL', NULL, 'MANUAL' FROM action WHERE code = 'OP_ADD';
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (200030, 200032, 1, 'Sum', 'Adds two numbers and prints 1593.', '10 PRINT 741+852
20 END', '1593', 0, 'INFERRED');

-- ( ) (OPERATOR)
INSERT INTO entry (id, layer_id, name, category_id, operation, redefines_id, description, difference_notes, notes, no_errors, usage_mode, evidence) VALUES (200031, 200001, '( )', 4, 'ADD', NULL, 'Parentheses: the formula inside is computed first.', NULL, 'The compiler of February 1965 [7] translates round and square brackets to the same codes (table s2), so square brackets work in formulas too: `LET X = [2+3]*2` gives 10 (checked on DTSS-Win); round brackets in a label are printed square.', 0, 'PROGRAM', 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280206, 'entry', 200031, 200001, '6', NULL);
INSERT INTO test_limit (id, machine_id, entry_id, ceiling, evidence, reason) VALUES (286031, 200001, 200031, 'MANUAL', 'INFERRED', 'DTSS-Win runs the compiler of February 1965 for the GE-235, not the 1964 compiler of the GE-225 (no copy of it is among the sources): the entry can be tested only through its identity with the 2nd edition.');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, return_min_inclusive, return_max_inclusive, precedence, associativity, operator_class_id, evidence) VALUES (200033, 200031, 1, NULL, NULL, NULL, 200002, NULL, NULL, 1, 1, NULL, 'NONE', 8, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280207, 'syntax_form', 200033, 200001, '6', NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (200047, 200033, 'operand', 'NONE', NULL, NULL, 'Operand of a unary operator.', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (2000169, 200033, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (2000170, 200033, 2000169, 1, 'LITERAL', 0, NULL, '(');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000171, 200033, 2000169, 2, 'PARAMETER', 1, NULL, 200047, 200005);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (2000172, 200033, 2000169, 3, 'LITERAL', 1, NULL, ')');
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 200033, id, 'FULL', NULL, 'MANUAL' FROM action WHERE code = 'OP_GROUP';
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (200031, 200033, 1, 'Parentheses', 'Parentheses force the addition before the division: (7+8)/3 is 5.', '10 LET X = (7+8)/3
20 PRINT X
30 END', '5', 0, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280208, 'example', last_insert_rowid(), 200001, '1', NULL);
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (200031, 200033, 2, 'Square brackets', 'The compiler treats [ ] as ( ).', '10 LET X = [2+3]*2
20 PRINT X
30 END', '10', 0, 'INFERRED');

-- = (OPERATOR)
INSERT INTO entry (id, layer_id, name, category_id, operation, redefines_id, description, difference_notes, notes, no_errors, usage_mode, evidence) VALUES (200032, 200001, '=', 4, 'ADD', NULL, 'Equal: only in the relation of IF...THEN.', NULL, 'Numbers only: strings came with the 4th edition.', 0, 'PROGRAM', 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280209, 'entry', 200032, 200001, '12', NULL);
INSERT INTO test_limit (id, machine_id, entry_id, ceiling, evidence, reason) VALUES (286032, 200001, 200032, 'MANUAL', 'INFERRED', 'DTSS-Win runs the compiler of February 1965 for the GE-235, not the 1964 compiler of the GE-225 (no copy of it is among the sources): the entry can be tested only through its identity with the 2nd edition.');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, return_min_inclusive, return_max_inclusive, precedence, associativity, returns_value, operator_class_id, evidence) VALUES (200034, 200032, 1, NULL, NULL, NULL, NULL, NULL, NULL, 1, 1, 1, NULL, 0, 6, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280210, 'syntax_form', 200034, 200001, '12', NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (200048, 200034, 'left', 'NONE', NULL, NULL, 'Left operand.', 'MANUAL');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (200049, 200034, 'right', 'NONE', NULL, NULL, 'Right operand.', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (2000173, 200034, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000174, 200034, 2000173, 1, 'PARAMETER', 0, NULL, 200048, 200005);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (2000175, 200034, 2000173, 2, 'KEYWORD', 0, NULL, 200034);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000176, 200034, 2000173, 3, 'PARAMETER', 0, NULL, 200049, 200005);
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 200034, id, 'FULL', NULL, 'MANUAL' FROM action WHERE code = 'OP_EQ';
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (200032, 200034, 1, 'Equal', 'The relation is true when the two values are equal, so the program jumps to line 50 and prints YES.', '10 LET A = 2
20 IF A = 2 THEN 50
30 PRINT "NO"
40 GO TO 99
50 PRINT "YES"
99 END', 'YES', 0, 'INFERRED');

-- <> (OPERATOR)
INSERT INTO entry (id, layer_id, name, category_id, operation, redefines_id, description, difference_notes, notes, no_errors, usage_mode, evidence) VALUES (200033, 200001, '<>', 4, 'ADD', NULL, 'Not equal: only in the relation of IF...THEN.', NULL, 'Numbers only: strings came with the 4th edition. In the compiler of February 1965 the reversed form `><` gives ILLEGAL FORMULA (emulator).', 0, 'PROGRAM', 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280211, 'entry', 200033, 200001, '12', NULL);
INSERT INTO test_limit (id, machine_id, entry_id, ceiling, evidence, reason) VALUES (286033, 200001, 200033, 'MANUAL', 'INFERRED', 'DTSS-Win runs the compiler of February 1965 for the GE-235, not the 1964 compiler of the GE-225 (no copy of it is among the sources): the entry can be tested only through its identity with the 2nd edition.');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, return_min_inclusive, return_max_inclusive, precedence, associativity, returns_value, operator_class_id, evidence) VALUES (200035, 200033, 1, NULL, NULL, NULL, NULL, NULL, NULL, 1, 1, 1, NULL, 0, 6, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280212, 'syntax_form', 200035, 200001, '12', NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (200050, 200035, 'left', 'NONE', NULL, NULL, 'Left operand.', 'MANUAL');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (200051, 200035, 'right', 'NONE', NULL, NULL, 'Right operand.', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (2000177, 200035, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000178, 200035, 2000177, 1, 'PARAMETER', 0, NULL, 200050, 200005);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (2000179, 200035, 2000177, 2, 'KEYWORD', 0, NULL, 200039);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000180, 200035, 2000177, 3, 'PARAMETER', 0, NULL, 200051, 200005);
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 200035, id, 'FULL', NULL, 'MANUAL' FROM action WHERE code = 'OP_NE';
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (200033, 200035, 1, 'Not equal', 'The relation is true when the values differ: 1 <> 2 prints YES.', '10 IF 1 <> 2 THEN 40
20 PRINT "NO"
30 GO TO 99
40 PRINT "YES"
99 END', 'YES', 0, 'INFERRED');

-- > (OPERATOR)
INSERT INTO entry (id, layer_id, name, category_id, operation, redefines_id, description, difference_notes, notes, no_errors, usage_mode, evidence) VALUES (200034, 200001, '>', 4, 'ADD', NULL, 'Greater than: only in the relation of IF...THEN.', NULL, 'Numbers only: strings came with the 4th edition.', 0, 'PROGRAM', 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280213, 'entry', 200034, 200001, '12', NULL);
INSERT INTO test_limit (id, machine_id, entry_id, ceiling, evidence, reason) VALUES (286034, 200001, 200034, 'MANUAL', 'INFERRED', 'DTSS-Win runs the compiler of February 1965 for the GE-235, not the 1964 compiler of the GE-225 (no copy of it is among the sources): the entry can be tested only through its identity with the 2nd edition.');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, return_min_inclusive, return_max_inclusive, precedence, associativity, returns_value, operator_class_id, evidence) VALUES (200036, 200034, 1, NULL, NULL, NULL, NULL, NULL, NULL, 1, 1, 1, NULL, 0, 6, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280214, 'syntax_form', 200036, 200001, '12', NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (200052, 200036, 'left', 'NONE', NULL, NULL, 'Left operand.', 'MANUAL');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (200053, 200036, 'right', 'NONE', NULL, NULL, 'Right operand.', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (2000181, 200036, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000182, 200036, 2000181, 1, 'PARAMETER', 0, NULL, 200052, 200005);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (2000183, 200036, 2000181, 2, 'KEYWORD', 0, NULL, 200037);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000184, 200036, 2000181, 3, 'PARAMETER', 0, NULL, 200053, 200005);
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 200036, id, 'FULL', NULL, 'MANUAL' FROM action WHERE code = 'OP_GT';
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (200034, 200036, 1, 'Greater than', 'The relation is true when the first value is larger: 3 > 2 prints YES.', '10 IF 3 > 2 THEN 40
20 PRINT "NO"
30 GO TO 99
40 PRINT "YES"
99 END', 'YES', 0, 'INFERRED');

-- >= (OPERATOR)
INSERT INTO entry (id, layer_id, name, category_id, operation, redefines_id, description, difference_notes, notes, no_errors, usage_mode, evidence) VALUES (200035, 200001, '>=', 4, 'ADD', NULL, 'Greater than or equal: only in the relation of IF...THEN.', NULL, 'Numbers only: strings came with the 4th edition. In the compiler of February 1965 the reversed form `=>` gives ILLEGAL FORMULA (emulator).', 0, 'PROGRAM', 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280215, 'entry', 200035, 200001, '12', NULL);
INSERT INTO test_limit (id, machine_id, entry_id, ceiling, evidence, reason) VALUES (286035, 200001, 200035, 'MANUAL', 'INFERRED', 'DTSS-Win runs the compiler of February 1965 for the GE-235, not the 1964 compiler of the GE-225 (no copy of it is among the sources): the entry can be tested only through its identity with the 2nd edition.');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, return_min_inclusive, return_max_inclusive, precedence, associativity, returns_value, operator_class_id, evidence) VALUES (200037, 200035, 1, NULL, NULL, NULL, NULL, NULL, NULL, 1, 1, 1, NULL, 0, 6, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280216, 'syntax_form', 200037, 200001, '12', NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (200054, 200037, 'left', 'NONE', NULL, NULL, 'Left operand.', 'MANUAL');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (200055, 200037, 'right', 'NONE', NULL, NULL, 'Right operand.', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (2000185, 200037, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000186, 200037, 2000185, 1, 'PARAMETER', 0, NULL, 200054, 200005);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (2000187, 200037, 2000185, 2, 'KEYWORD', 0, NULL, 200038);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000188, 200037, 2000185, 3, 'PARAMETER', 0, NULL, 200055, 200005);
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 200037, id, 'FULL', NULL, 'MANUAL' FROM action WHERE code = 'OP_GE';
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (200035, 200037, 1, 'Greater than or equal', 'The relation is true when the first value is larger or equal: 2 >= 2 prints YES.', '10 IF 2 >= 2 THEN 40
20 PRINT "NO"
30 GO TO 99
40 PRINT "YES"
99 END', 'YES', 0, 'INFERRED');

-- < (OPERATOR)
INSERT INTO entry (id, layer_id, name, category_id, operation, redefines_id, description, difference_notes, notes, no_errors, usage_mode, evidence) VALUES (200036, 200001, '<', 4, 'ADD', NULL, 'Less than: only in the relation of IF...THEN.', NULL, 'Numbers only: strings came with the 4th edition.', 0, 'PROGRAM', 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280217, 'entry', 200036, 200001, '12', NULL);
INSERT INTO test_limit (id, machine_id, entry_id, ceiling, evidence, reason) VALUES (286036, 200001, 200036, 'MANUAL', 'INFERRED', 'DTSS-Win runs the compiler of February 1965 for the GE-235, not the 1964 compiler of the GE-225 (no copy of it is among the sources): the entry can be tested only through its identity with the 2nd edition.');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, return_min_inclusive, return_max_inclusive, precedence, associativity, returns_value, operator_class_id, evidence) VALUES (200038, 200036, 1, NULL, NULL, NULL, NULL, NULL, NULL, 1, 1, 1, NULL, 0, 6, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280218, 'syntax_form', 200038, 200001, '12', NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (200056, 200038, 'left', 'NONE', NULL, NULL, 'Left operand.', 'MANUAL');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (200057, 200038, 'right', 'NONE', NULL, NULL, 'Right operand.', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (2000189, 200038, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000190, 200038, 2000189, 1, 'PARAMETER', 0, NULL, 200056, 200005);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (2000191, 200038, 2000189, 2, 'KEYWORD', 0, NULL, 200035);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000192, 200038, 2000189, 3, 'PARAMETER', 0, NULL, 200057, 200005);
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 200038, id, 'FULL', NULL, 'MANUAL' FROM action WHERE code = 'OP_LT';
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (200036, 200038, 1, 'Less than', 'The relation is true when the first value is smaller, so the program prints YES.', '10 IF 1 < 2 THEN 40
20 PRINT "NO"
30 GO TO 99
40 PRINT "YES"
99 END', 'YES', 0, 'INFERRED');

-- <= (OPERATOR)
INSERT INTO entry (id, layer_id, name, category_id, operation, redefines_id, description, difference_notes, notes, no_errors, usage_mode, evidence) VALUES (200037, 200001, '<=', 4, 'ADD', NULL, 'Less than or equal: only in the relation of IF...THEN.', NULL, 'Numbers only: strings came with the 4th edition. In the compiler of February 1965 the reversed form `=<` gives ILLEGAL FORMULA (emulator).', 0, 'PROGRAM', 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280219, 'entry', 200037, 200001, '12', NULL);
INSERT INTO test_limit (id, machine_id, entry_id, ceiling, evidence, reason) VALUES (286037, 200001, 200037, 'MANUAL', 'INFERRED', 'DTSS-Win runs the compiler of February 1965 for the GE-235, not the 1964 compiler of the GE-225 (no copy of it is among the sources): the entry can be tested only through its identity with the 2nd edition.');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, return_min_inclusive, return_max_inclusive, precedence, associativity, returns_value, operator_class_id, evidence) VALUES (200039, 200037, 1, NULL, NULL, NULL, NULL, NULL, NULL, 1, 1, 1, NULL, 0, 6, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280220, 'syntax_form', 200039, 200001, '12', NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (200058, 200039, 'left', 'NONE', NULL, NULL, 'Left operand.', 'MANUAL');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (200059, 200039, 'right', 'NONE', NULL, NULL, 'Right operand.', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (2000193, 200039, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000194, 200039, 2000193, 1, 'PARAMETER', 0, NULL, 200058, 200005);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (2000195, 200039, 2000193, 2, 'KEYWORD', 0, NULL, 200036);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000196, 200039, 2000193, 3, 'PARAMETER', 0, NULL, 200059, 200005);
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 200039, id, 'FULL', NULL, 'MANUAL' FROM action WHERE code = 'OP_LE';
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (200037, 200039, 1, 'Less than or equal', 'The relation is true when the first value is smaller or equal: 2 <= 2 prints YES.', '10 IF 2 <= 2 THEN 40
20 PRINT "NO"
30 GO TO 99
40 PRINT "YES"
99 END', 'YES', 0, 'INFERRED');

INSERT INTO reference (entry_id, related_entry_id, kind) VALUES (200009, 200010, 'SEE_ALSO');
INSERT INTO reference (entry_id, related_entry_id, kind) VALUES (200008, 200025, 'SEE_ALSO');
INSERT INTO reference (entry_id, related_entry_id, kind) VALUES (200006, 200007, 'SEE_ALSO');
INSERT INTO block_structure (id, layer_id, code, name, kind_id, operation, redefines_id, evidence) SELECT 208001, 200001, 'FOR_NEXT', 'FOR...NEXT loop', id, 'ADD', NULL, 'MANUAL' FROM control_structure_kind WHERE code = 'FOR';
INSERT INTO block_structure_part (id, structure_id, position, role, entry_id, form_id, evidence) VALUES (208101, 208001, 1, 'OPEN', 200004, NULL, 'MANUAL');
INSERT INTO block_structure_part (id, structure_id, position, role, entry_id, form_id, evidence) VALUES (208102, 208001, 2, 'CLOSE', 200005, NULL, 'MANUAL');
INSERT INTO block_structure (id, layer_id, code, name, kind_id, operation, redefines_id, evidence) SELECT 208002, 200001, 'GOSUB_RETURN', 'GOSUB...RETURN subroutine call', id, 'ADD', NULL, 'MANUAL' FROM control_structure_kind WHERE code = 'GOSUB';
INSERT INTO block_structure_part (id, structure_id, position, role, entry_id, form_id, evidence) VALUES (208103, 208002, 1, 'OPEN', 200011, NULL, 'MANUAL');
INSERT INTO block_structure_part (id, structure_id, position, role, entry_id, form_id, evidence) VALUES (208104, 208002, 2, 'CLOSE', 200012, NULL, 'MANUAL');
INSERT INTO open_question (layer_id, position, question) VALUES (200001, 1, 'Part II of the May 1964 manual is missing: GOSUB, RETURN, DIM, REM, RND, INT and the arrays are taken from the October 1964 manual. Kurtz [9] answers part of it (the four statements are DIM, GOSUB, RETURN, REM; lists from 1 to 10 without DIM; INT truncates), quoting the complete manual of June 1964, which is still to be found.');
INSERT INTO open_question (layer_id, position, question) VALUES (200001, 2, 'GOSUB in the 1st edition: the October 1964 manual says a GOSUB inside a subroutine does not work, Kurtz [9] that GOSUB used a stack for the return address. Which one is right for 1964?');
INSERT INTO open_question (layer_id, position, question) VALUES (200001, 3, 'Errors: the May manual shows only five messages; the others come from the October 1964 manual. The simulator DTSS-Win runs a compiler of February 1965 that already has 3rd edition behaviours (nested GOSUB, OUT OF DATA, LOG OF NEGATIVE NUMBER, SQUARE ROOT OF NEGATIVE NUMBER, the sign of (-2)↑3), so it cannot confirm the 1964 behaviour.');
INSERT INTO open_question (layer_id, position, question) VALUES (200001, 4, 'FOR: the May manual wants a single letter, the October manual any unsubscripted variable (FOR X1): was the 1st edition really stricter? Does a loop whose start is past the end run zero times, as in the October manual?');

-- ================= layer DARTMOUTH_2ED_layer
INSERT INTO memory_pointer (layer_id, area, name, kind, fixed_value, points_to, notes, evidence) VALUES (200002, 'OTHER', 'exir', 'START', 2972, 'Slots of the FOR statements: 104 words, 4 per FOR (26).', 'Run-time area that starts at 4100 octal, after the 860-word output buffer `exo`.', 'INFERRED');
INSERT INTO memory_pointer (layer_id, area, name, kind, fixed_value, points_to, notes, evidence) VALUES (200002, 'OTHER', 'rst', 'START', 3248, 'Bottom of the GOSUB stack (word 0: address of the RETURN BEFORE GOSUB routine).', 'Run-time area, after exo, exir, exu (100), temp (22) and ws (50).', 'INFERRED');
INSERT INTO memory_pointer (layer_id, area, name, kind, fixed_value, points_to, notes, evidence) VALUES (200002, 'OTHER', 'xr21', 'CURRENT', NULL, 'Pointer of the GOSUB stack: index register X1 of group 2, starts at 1.', 'A register, not a memory location; it must be preserved during the whole run (BA-1 p. 0).', 'INFERRED');
INSERT INTO memory_pointer (layer_id, area, name, kind, fixed_value, points_to, notes, evidence) VALUES (200002, 'OTHER', 'exl', 'LIMIT', 3410, 'End of the GOSUB stack: 162 words after rst; the generated constants start here.', NULL, 'INFERRED');
INSERT INTO memory_pointer (layer_id, area, name, kind, fixed_value, points_to, notes, evidence) VALUES (200002, 'OTHER', 'd', 'START', 3712, 'Data region: 256 words (128 numbers) of the DATA numbers, read from the disk 128 words at a time; at most 20 records (1280 numbers).', 'Kept at a multiple of 64 words.', 'INFERRED');
INSERT INTO memory_pointer (layer_id, area, name, kind, fixed_value, points_to, notes, evidence) VALUES (200002, 'OTHER', 'dimx', 'START', 3998, 'Dimension table: one pair of words per array letter (location of the first element; columns and rows).', NULL, 'INFERRED');
INSERT INTO memory_pointer (layer_id, area, name, kind, fixed_value, points_to, notes, evidence) VALUES (200002, 'PROGRAM', 'p', 'START', 4052, 'Start of the object program, compiled upward from here, 3 words per line plus the code of the statement.', '`ploc`. The source text is translated, not kept here.', 'INFERRED');
INSERT INTO memory_pointer (layer_id, area, name, kind, fixed_value, points_to, notes, evidence) VALUES (200002, 'PROGRAM', 'uloc', 'START', NULL, 'Beginning of the source text, moved just below the symbol table (vartab) at start: three 6-bit characters per word.', 'Pointer kept in memory; its address is in the constants of BA-3.', 'INFERRED');
INSERT INTO memory_pointer (layer_id, area, name, kind, fixed_value, points_to, notes, evidence) VALUES (200002, 'VARIABLES', 'vartab', 'OTHER', 7894, 'Symbol table used while compiling; destroyed at run time.', '17326 to 17777 octal; `ds` (17764) is the part for $ variables (TEACH only).', 'INFERRED');
INSERT INTO memory_pointer (layer_id, area, name, kind, fixed_value, points_to, notes, evidence) VALUES (200002, 'VARIABLES', 'vinit', 'START', 8188, 'First location for variables: they are allocated downward from here.', NULL, 'INFERRED');
INSERT INTO memory_pointer (layer_id, area, name, kind, fixed_value, points_to, notes, evidence) VALUES (200002, 'VARIABLES', 'vavail', 'CURRENT', NULL, 'Next available location, going down: 2 words for a number, 2 per element of a list or table (22 words for a list without DIM, 242 for a table).', 'PROGRAM TOO LONG / DIMENSION TOO LARGE when it reaches the object program.', 'INFERRED');
INSERT INTO memory_pointer (layer_id, area, name, kind, fixed_value, points_to, notes, evidence) VALUES (200002, 'OTHER', 'top', 'LIMIT', 8191, 'Top of lower memory (8K words).', NULL, 'INFERRED');
INSERT INTO control_structure (id, layer_id, kind_id, storage, location, frame_size, depth_limit, max_depth, overflow_error, underflow_error, description, evidence, operation, redefines_id) VALUES (204051, 200002, 1, 'FIXED_TABLE', 'Table `exir` in the run-time area: 104 words, one slot of 4 words reserved for each FOR statement of the program (26 slots).', 4, 'FIXED', 13, 'TOO_MANY_LOOPS', 'NOT_MATCH_WITH_FOR', 'From the compiler listing of February 1965 [7] (BA-1 pp. 0, 19-21, 30), the compiler that DTSS-Win runs. The loop variable is an ordinary variable. Each FOR statement gets its own slot, at compile time, where FOR stores the limit and the step; NEXT, compiled in line, adds the step, compares with the limit and branches back. The 27th FOR statement gives TOO MANY LOOPS (no slot left). While compiling, a table of word triples (`n`, 42 words: the variable, the start of the loop, the slot) holds the open loops: NEXT must name the variable of the innermost one (NOT MATCHED WITH FOR), a 14th loop open at once gives TOO MANY LOOPS, and nothing checks whether the variable is already the variable of an open loop (so TESTF3 is accepted). No stack is used at run time. Tested on DTSS-Win: 13 nested loops run, the 14th gives `TOO MANY LOOPS IN 140` (TESTF6, TESTF7).', 'TESTED', 'REPLACE', 204001);
INSERT INTO control_structure_field (control_structure_id, position, name, offset, size, description, evidence) VALUES (204051, 1, 'Limit', 0, 2, 'Final value after TO, a floating-point number of two words, computed once by FOR.', 'INFERRED');
INSERT INTO control_structure_field (control_structure_id, position, name, offset, size, description, evidence) VALUES (204051, 2, 'Step', 2, 2, 'Value after STEP (1 when omitted), two words, computed once by FOR.', 'INFERRED');
INSERT INTO table_status (table_kind_id, layer_id, status, notes) SELECT id, 200002, 'COMPLETE', 'As in the 1st edition.' FROM table_kind WHERE code = 'CHARACTER_CODES';
INSERT INTO table_status (table_kind_id, layer_id, status, notes) SELECT id, 200002, 'COMPLETE', 'The same Teletype keyboard as the 1st edition: no rows of its own. No statement reads single keys.' FROM table_kind WHERE code = 'KEYBOARD_CODES';
INSERT INTO table_status (table_kind_id, layer_id, status, notes) SELECT id, 200002, 'COMPLETE', 'Appendix A of [2] pp. 53-54 (22 messages, found while compiling: the program does not run, checked on DTSS-Win with `ILLEGAL FORMULA IN 20`); printed with the line number: `INCORRECT FORMAT IN 5` [2] p. 24. No statement traps errors. The compiler of February 1965 (DTSS-Win) also has run-time messages that do **not** stop the program: `SQUARE ROOT OF NEGATIVE NUMBER IN 20` is printed and the run goes on. The compiler of February 1965 prints at most 10 compile-time messages per run: the routine error counts them and stops the list at 10 (BA-2, label error; checked on DTSS-Win, log of 2026-11-29: two lines with ILLEGAL INSTRUCTION gave 2 messages and 8 ILLEGAL NUMBER, 10 in all; the number of the line in the repeated messages is the start of the text after the last line, not a line of the program). Checked on DTSS-Win with the test suite of 2026-11-30 (tests/dartmouth/CHECKLIST.md): `UNDEFINED NUMBER 99` prints the missing number, with no `IN line`; NO DATA and FOR WITHOUT NEXT print no line number; a RETURN before any GOSUB prints `RETURN BEFORE GOSUB IN 10`; `GO TO A` and `GOSUB A` give ILLEGAL NUMBER IN 10; `NEXT 5` gives ILLEGAL VARIABLE; `DIM 5(3)` gives INCORRECT FORMAT; INPUT with no list gives ILLEGAL VARIABLE; `PRINT 1 2` prints 12 (the blank is deleted); a line after END gives no END IS NOT LAST; `EXP(1000)` prints 0 with no message; 21 DATA lines of ten numbers give NO END INSTRUCTION; DIM up to 2000 elements gives no message, DIM 5000 gives DIMENSION TOO LARGE and "CUT PROGRAM OR DIMS."; 230 PRINT labels give no TOO MANY LABELS; RESTORE and MAT give ILLEGAL INSTRUCTION; SGN is not a function (the program prints square roots); INT truncates. So the examples of the 3rd edition that use these cannot run on this compiler. Read in the listing [7] and in the object code run by DTSS-Win (file BASICCOMPILER.TRU, 2026-12-01; not verified by a test unless stated): the object contains all the message texts of the listing as fields of 20 characters; a statement is recognised from its first letter through the q-jump table (BA-1) and then only the letters that tell it apart are compared (DATA, DEF, DIM, FOR, GO TO, IF, INPUT, LET, NEXT, PRINT, READ, REM, STOP in full; END, RETURN and the B of GOSUB are not followed beyond their first letters, so ENDXYZ, RETXYZ and GOSUX may be accepted); limits found in the object code and the listing (2026-12-01, disassembly in tools/gecos/; the code from 20000 octal is word for word the listing): GOSUB: 162 words of stack (`rst` to `exl`, one word per level, `push` tests K = -162 with bxh; no test for a subroutine already active, so recursion runs); on DTSS-Win 161 nested GOSUB were accepted and the 162nd gave the error (word 0 of the stack holds the address of the RETURN BEFORE GOSUB routine, see CONTROL_STRUCTURES_3); FOR: 13 open loops (compile time, table n of 42 words, 3 per loop, bxh 39), the 14th FOR gives TOO MANY LOOPS (agrees with TESTF6/TESTF7); at run time 26 slots (irn grows by 4 for each FOR, refused above 100), so the 27th FOR statement is refused; numbered lines 240 (table f of 480 words, 2 per line; the comment of BA-1 says 241, not measured); DATA: at most 40 records (bxh 40 on dpnt), each of 128 numbers of 2 words, so 5120 numbers (NOT CONFIRMED, and not the limit in values: a later reading of the object by the disassembler chat gives 20 buffers of 64 values = 1280 values, TOO MUCH DATA with 1281; the 65th value fills the first buffer and causes the first call of the executive for the disk, which is where DTSS-Win stops at 64; NOT CONFIRMED: on DTSS-Win 64 values run and from 65 the answer is NO END INSTRUCTION, see the paragraph Final tests of 2026-12-01 below); a constant has at most 16 characters (ILLEGAL CONSTANT); DIM: each element takes 2 words and the arrays grow down from 8188 (vinit, octal 17774) until they meet the end of the program (ploc, at least 4052), so the limit is about (8190 - ploc) / 2 elements, at most about 2060 elements (4000 would be words, not elements); DTSS-Win (tests T244-T290, 2026-12-06): a short program accepts up to 2063 elements and refuses from 2064 (also 2500, 3000, 3500, 4000 and 5000), a program with 40 more lines of PRINT 1 accepts up to 1946, so the formula agrees; DTSS-Win (tests T308-T338 and T472-T495, 2026-12-18): the refused size falls by 3 elements for each extra line of PRINT 1 (up to A(2033) with 10 extra lines, A(1823) with 80, A(1583) with 160); a table is accepted up to (rows+1)(columns+1) = 2064 elements (A(42,47) runs, A(34,58) and A(43,46) are refused); the refusal prints CUT PROGRAM OR DIMS. alone up to 2068 and DIMENSION TOO LARGE IN 10 before it from 2069; A(30,60) runs, A(44,45) and A(40,50) are refused; the limits of each single dimension are a separate matter, not studied. Each statement tests only the letters it needs (END = E, N, D) and the rest of the word is not read. Run-time behaviour obtained by running the routines of the object on an emulator of the GE-235 and its floating-point unit (2026-12-01; tools/gecos/emu235.py, which agrees with what DTSS-Win shows: RND 75 then 20, 5.82077 E-9, 1.71799 E 8, TAN(.785398) = 1., -44.9999997 = -45., EXP(1000) = 0, INT(-7.8) = -7): RND is x = (33 * x + 604042784) mod 2^30 with the value x / 2^30 in [0,1), period 2^25, and the seed of the object (the listing would give another one): INT(100*RND(1))+1 gives 75, 20, 5, 93, 6, 23, 87, 7, 59, 94 and the first values are .746478 .196324 4.12519 E-2 .92387 5.02632 E-2 (as printed by DTSS-Win). Printing: an integer below 2^30 prints with all its digits and no point; any other number is rounded to 6 significant digits, plain form from 0.1 to 10^6 (below 0.1 the plain form is kept while the value fits in six decimal places: .000001, .099999; 4.12519 E-2 does not fit and prints in E form on DTSS-Win, tests T142, B08) without trailing zeros, otherwise the E form `d.ddddd E sn` (1.00000 E 6, 9.99999 E-2, 5.82077 E-9); a non-integer that rounds to an integer keeps the point (1., -45., 123457.); 999999.5 prints 1.00000 E 6; the zones of PRINT are 15 characters wide, 5 per line. Functions: SQR and LOG of a negative number print their message and go on with the absolute value; LOG(0) gives its message and a very large negative number (DTSS-Win: -5.78960 E 76); INT truncates toward zero; there is no SGN (SGN(-3), SGN(0) and SGN(5) print the message of SQR and 1.73205, 0 and 2.23607: the compiler reads SGN as SQR, tests T011 and T404); 0^0 = 1, 0^(-1) gives its message and a very large number (DTSS-Win: 5.78960 E 76), (-2)^3 = -8, (-2)^.5 gives its message and continues with 2^.5; 1/0 leaves the dividend in the accumulator (DTSS-Win prints 1 with no message; the trap that would print DIVISION BY ZERO seems not active there); underflow gives 0 with no message (1E-38 squared prints 0 although 1E-76 is above 4.3E-78: not understood, test T352); OVERFLOW: see the final tests. DIM: the first bound is packed as (rows+1)*512 + (columns+1), so a bound above 511 does not fit the packing, yet DTSS-Win accepts DIM A(512,1) with no message (test T168); a repeated DIM is not checked (new allocation, the old one is lost). Map of the messages (listing + object, emulator): run time (routine rmess, flag Q: below 0 ends the run, above 0 goes on, 0 prints no IN): OUT OF DATA (ends), SQUARE ROOT OF NEGATIVE NUMBER, LOG OF NEGATIVE NUMBER and LOG OF ZERO (go on), PROGRAM OVER TIME LIMIT (64 seconds, TEACH, ends), RETURN BEFORE GOSUB (ends), SUBSCRIPT ERROR (the subscript is truncated, 0 is allowed, negative or above the declared limit is an error, ends), DIVISION BY ZERO, OVERFLOW and UNDERFLOW (trap, go on; not shown by DTSS-Win), ZERO TO A NEGATIVE POWER and ABSOLUTE VALUE RAISED TO POWER (go on), GOSUBS NESTED TOO DEEPLY (ends), INPUT DATA NOT IN CORRECT FORMAT (no IN, the statement starts again; seen on DTSS-Win in its form `INPUT DATA NOT IN CORRECT FORMAT. RETYPE IT.` and a new question mark, for an empty answer, too few or too many numbers and a number per line for two targets, tests T998-T1002; an answer with letters, ABC, is not an error there: it is read as a number and prints 1.12271 E-5). Compile time (printed with IN nnn, at most 10, the run does not start if there is one): ILLEGAL INSTRUCTION (a word not in the q table), ILLEGAL CONSTANT (DATA), ILLEGAL NUMBER (line numbers), ILLEGAL VARIABLE, DIMENSION TOO LARGE, INCORRECT FORMAT (LET), ILLEGAL RELATION (IF), ILLEGAL FORMULA, TOO MANY LOOPS, NOT MATCHED WITH FOR, END IS NOT LAST, NO END INSTRUCTION (printed at the end of the message, EOM), UNDEFINED NUMBER, UNDEFINED FUNCTION; without IN and ending the run: NO DATA, FOR WITHOUT NEXT, PROGRAM TOO LONG (DTSS-Win: 240 lines with one constant, 75 lines with different constants), TOO MUCH DATA, CUT PROGRAM OR DIMS (when the program meets the variables). Seen on DTSS-Win and explained by the code: the limit of 10 messages (counter er, cab ten); the carriage return at the start of the message (err20 and rmess write it into the first word of the buffer); no END gives ILLEGAL NUMBER again and again because DTSS-Win does not send the end-of-message code (-45) that the object waits for; no IN for the messages that end the run; lower case letters: table s2 has no entry for them, blanks and tabs are deleted (-48), the quote is copied (-12), so the deletion of lower case letters seen on DTSS-Win comes from the front end of the simulator. Differences between the object and the listing that change the behaviour: BA-3 line 400 stores the blank in the output buffer (exo) and not in exc, `bxh exl-rst,1` has K = -162, one more pair in table mstab; every other routine and constant of the zone 1400-3667 behaves as in the listing. Limits behind them, appendix B p. 55: about two feet of Teletype paper of program, 175 constants and printed labels, 300 data numbers, printed labels slightly under 600 characters in all, 26 FOR, 80 GO TO and IF-THEN, 1500 list and table elements. Messages about the whole program or line, not tied to one statement: ILLEGAL INSTRUCTION (checked on DTSS-Win: a statement typed in lower case), ILLEGAL LINE NUMBER, PROGRAM TOO LONG. Final tests of 2026-12-01 (on DTSS-Win, tests T001-T267: 83 PASS, 2 FAIL, 8 NOT TESTABLE, 174 observed; not verified by the user): PROGRAM TOO LONG at the 240th PRINT of the same constant (the table-f reading, 240 lines, holds; the reading with 81 lines and 150 constants does not) and at the 76th line with different constants; DATA: 64 values run, 65 or more give NO END INSTRUCTION (cause not understood; the 5120 inferred from the object is wrong or is not the limit reached first); TOO MANY LOOPS at the 14th nested FOR and at the 27th FOR in sequence (as inferred); GOSUB: the counter test prints 1 to 162 and then the error, so 161 nested GOSUB succeeded and the 162nd failed, as inferred (162 is the main level plus 161); DIM 2000 runs, from 2500 DIMENSION TOO LARGE and CUT PROGRAM OR DIMS; TOO MANY LABELS at about 175 labels in PRINT; 0^-1 gives ZERO TO A NEGATIVE POWER and 5.78960 E 76, LOG(0) gives LOG OF ZERO and -5.78960 E 76 (the largest number of the machine, not infinity); EXP(88) = 1.65164 E 38, EXP(89) = 4.48961 E 38, EXP(-90) = 8.19401 E-40; LET X=1.2.3 gives no ILLEGAL CONSTANT, it loops on OVERFLOW IN 0 (96 times); a program without END gives ten ILLEGAL NUMBER; with more than 64 DATA values only NO END INSTRUCTION is printed, even if other lines have errors (the compile messages, at most 10, are collected and printed after END; what DTSS-Win does with that call is unknown); a program without END prints ten ILLEGAL NUMBER whose number after IN is the line number of the text without its first character (75 PRINT 7 gives 5, 10 PRINT gives 0), mechanism unknown (emulator comparison of 2026-12-01); under TEST a loop ends with PROGRAM OVER TIME LIMIT. TEST ABORTED IN 10 after 1 MINS. 4 SECS. (64 s), and a correct library program prints CONGRATULATIONS. YOUR PROGRAM WORKS.' FROM table_kind WHERE code = 'ERRORS';
INSERT INTO table_status (table_kind_id, layer_id, status, notes) SELECT id, 200002, 'COMPLETE', 'As in the 1st edition [2] p. 10.' FROM table_kind WHERE code = 'OPERATOR_PRECEDENCE';
INSERT INTO table_status (table_kind_id, layer_id, status, notes) SELECT id, 200002, 'PARTIAL', 'From the compiler listing of February 1965 [7] (BA-1 pp. 0-1, 17-18, 45; deduced): every number takes 2 words (floating point); variables are allocated downward from 17774 octal; a list without DIM takes 11 elements (22 words), a table 11 by 11 (242 words), subscripts from 0; the dimension table dimx holds, for each array letter, the location of the first element and the numbers of columns and rows. A number is two 20-bit words in the floating-point format of the GE-235: the exponent in the 9 high bits of the first word (bits 19-11, signed: -256 to 255; the mask mexp is 3774000 octal, BA-3 line 1045), the mantissa in the other 11 bits of the first word and the whole second word (31 bits with its sign; numbers are kept normalized); from the routines intchk (BA-2 lines 1470-1500: a negative exponent means not an integer, an exponent over 30 too) and con (BA-1 line 2219). The rows are not entered: the size of the fields of variable_layout_field is in bytes, and the GE-235 has 20-bit words. Pointers: see memory_pointer.' FROM table_kind WHERE code = 'VARIABLE_LAYOUT';
INSERT INTO table_status (table_kind_id, layer_id, status, notes) SELECT id, 200002, 'PARTIAL', 'From the compiler listing of February 1965 [7] (BA-1 pp. 0-7): the source is kept as text, three 6-bit characters of the GE-235 per word, each line ending with a carriage return; at most 240 lines and five-digit line numbers. The compiler deletes the blanks, translates the characters through its table s2 and compiles each line into object code that starts with 3 words (SPB, the binary line number, STX) followed by the code of the statement. The fields of a line are not entered as rows. The table s2 (BA-3 lines 1284-1360) gives the internal 6-bit codes: digits 0-9, letters A-I 17-25, J-R 33-41, S-Z 50-57; the blank and the tab are deleted (outside quotes, which are copied exactly), carriage return ends the line and starts the compilation, the round brackets become 61 and 62, the codes of the square brackets; question mark, bell, line feed and fill are marked -63 and deleted from the line (bell and line feed "never input"); checked on the scan, where positions 18 and 44 are B and * (the transcription has "a" and "+").' FROM table_kind WHERE code = 'PROGRAM_LAYOUT';
INSERT INTO table_status (table_kind_id, layer_id, status, notes) SELECT id, 200002, 'NOT_APPLICABLE', 'No sound.' FROM table_kind WHERE code = 'MUSICAL_NOTES';
INSERT INTO table_status (table_kind_id, layer_id, status, notes) SELECT id, 200002, 'PARTIAL', 'FOR from the compiler listing of February 1965 [7]: a slot of 4 words for each FOR statement, 13 loops open at once at most (tested on DTSS-Win). GOSUB and DEF FN as in the 1st edition.' FROM table_kind WHERE code = 'CONTROL_STRUCTURES';
INSERT INTO table_status (table_kind_id, layer_id, status, notes) SELECT id, 200002, 'COMPLETE', 'As in the 1st edition, with the notes of [2] p. 16.' FROM table_kind WHERE code = 'EDITING';
INSERT INTO editor_config (id, layer_id, code, name, editor_class, edit_entry_id, is_default, position, notes, evidence, operation, redefines_id) VALUES (207001, 200002, 'TELETYPE', 'Teletype line', 'NONE', NULL, 1, 1, NULL, 'INFERRED', 'REPLACE', 207000);
INSERT INTO editor_row (id, config_id, part, operation_id, position, key_code_id, notes, evidence) SELECT 2070011, 207001, 'ENTRY', id, 1, 203102, 'Only back to the start of the line.', 'MANUAL' FROM editor_operation WHERE code = 'DELETE_CHAR';
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280221, 'editor_row', 2070011, 200002, '16', NULL);
INSERT INTO editor_row (id, config_id, part, operation_id, position, key_code_id, notes, evidence) SELECT 2070012, 207001, 'ENTRY', id, 2, 203101, 'At any time before RETURN.', 'MANUAL' FROM editor_operation WHERE code = 'CANCEL_LINE';
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280222, 'editor_row', 2070012, 200002, '16', NULL);
INSERT INTO editor_row (id, config_id, part, operation_id, position, key_code_id, notes, evidence) SELECT 2070013, 207001, 'ENTRY', id, 3, 203096, NULL, 'MANUAL' FROM editor_operation WHERE code = 'END_LINE';
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280223, 'editor_row', 2070013, 200002, '16', NULL);
INSERT INTO variable_kind (id, layer_id, code, name, data_type_id, dimensions, name_rule, name_pattern, max_name_length, significant_chars, examples, notes, operation, role, redefines_id, evidence) VALUES (200007, 200002, 'LIST', 'List', 200002, 1, 'one letter followed by a subscript in parentheses', '^[A-Z]$', 1, 0, 'A(5), B(I+1)', 'Subscripts from **0**. Up to 1500 elements in all lists and tables [2] pp. 36-38.', 'REPLACE', 'GENERAL', 200005, 'MANUAL');
INSERT INTO variable_kind (id, layer_id, code, name, data_type_id, dimensions, name_rule, name_pattern, max_name_length, significant_chars, examples, notes, operation, role, redefines_id, evidence) VALUES (200008, 200002, 'TABLE', 'Table', 200002, 2, 'one letter followed by two subscripts in parentheses', '^[A-Z]$', 1, 0, 'B(0,0), M(I,J)', 'Subscripts from 0 [2] p. 37.', 'REPLACE', 'GENERAL', 200006, 'MANUAL');
INSERT INTO feature (layer_id, feature_kind_id, value, verified, notes, operation, redefines_id, evidence) SELECT 200002, id, 'NO', 0, 'The variable is left at the first value minus one step: after `FOR Z = 2 TO -2` Z is 1. [2] p. 30 Checked on DTSS-Win (compiler of February 1965).', 'REPLACE', (SELECT f.id FROM feature f JOIN feature_kind k ON k.id = f.feature_kind_id WHERE f.layer_id = 200001 AND k.code = 'FOR_RUNS_ONCE'), 'TESTED' FROM feature_kind WHERE code = 'FOR_RUNS_ONCE';
INSERT INTO feature (layer_id, feature_kind_id, value, verified, notes, operation, redefines_id, evidence) SELECT 200002, id, '15 columns', 0, 'Five zones on a 75-character line. [2] p. 31', 'REPLACE', (SELECT f.id FROM feature f JOIN feature_kind k ON k.id = f.feature_kind_id WHERE f.layer_id = 200001 AND k.code = 'TAB_ZONE_WIDTH'), 'MANUAL' FROM feature_kind WHERE code = 'TAB_ZONE_WIDTH';
INSERT INTO feature (layer_id, feature_kind_id, value, verified, notes, operation, redefines_id, evidence) SELECT 200002, id, '0', 0, 'Subscripts go up to 10 without DIM. [2] pp. 36-37 Checked on DTSS-Win (compiler of February 1965): `LET A(0) = 1` works.', 'REPLACE', (SELECT f.id FROM feature f JOIN feature_kind k ON k.id = f.feature_kind_id WHERE f.layer_id = 200001 AND k.code = 'ARRAY_BASE'), 'TESTED' FROM feature_kind WHERE code = 'ARRAY_BASE';
INSERT INTO feature (layer_id, feature_kind_id, value, verified, notes, operation, redefines_id, evidence) SELECT 200002, id, 'LAST_PASSAGE', 0, '9.25 after `FOR X4 = 6 TO 9.486 STEP 1/4`, 3 after `FOR X = 8 TO 3 STEP -1`; a loop that is not run leaves the first value minus the step. [2] p. 30 Checked on DTSS-Win (compiler of February 1965): 2 after `FOR X = 1 TO 2 STEP .5`, 3 after `FOR I = 1 TO 3` (TESTF1). [3] and [4] do not say.', 'REPLACE', (SELECT f.id FROM feature f JOIN feature_kind k ON k.id = f.feature_kind_id WHERE f.layer_id = 200001 AND k.code = 'FOR_VALUE_AFTER_LOOP'), 'TESTED' FROM feature_kind WHERE code = 'FOR_VALUE_AFTER_LOOP';
INSERT INTO feature (layer_id, feature_kind_id, value, verified, notes, operation, redefines_id, evidence) SELECT 200002, id, 'ONCE_AT_FOR', 0, '[2] does not say. Checked on DTSS-Win (compiler of February 1965): changing N inside `FOR I = 1 TO N` does not change the number of passages (TESTF2).', 'REPLACE', (SELECT f.id FROM feature f JOIN feature_kind k ON k.id = f.feature_kind_id WHERE f.layer_id = 200001 AND k.code = 'FOR_LIMIT_EVALUATED'), 'TESTED' FROM feature_kind WHERE code = 'FOR_LIMIT_EVALUATED';
INSERT INTO feature (layer_id, feature_kind_id, value, verified, notes, operation, redefines_id, evidence) SELECT 200002, id, 'Not applicable', 0, 'The compiler of February 1965 reads the line one character per word into a line buffer (blanks outside quotes are deleted, the characters go through a translation table) and decodes the statement from its first letters with a jump table: no token is made, so no limit in tokens applies ([7] Ln. 195-215, 335-470 of BA-1). The source text of the line is kept whole: LIST shows it as typed. Checked on DTSS-Win (compiler of February 1965): T617-T638.', 'ADD', NULL, 'TESTED' FROM feature_kind WHERE code = 'LINE_MAX_TOKENS';
INSERT INTO feature (layer_id, feature_kind_id, value, verified, notes, operation, redefines_id, evidence) SELECT 200002, id, 'NESTED', 0, 'Checked on DTSS-Win (compiler of February 1965): `FOR I = 1 TO 2` with `FOR I = 1 TO 3` inside it is accepted, with no error; the inner loop shares the variable, so the outer one ends after one passage (TESTF3). The manuals do not say.', 'REPLACE', (SELECT f.id FROM feature f JOIN feature_kind k ON k.id = f.feature_kind_id WHERE f.layer_id = 200001 AND k.code = 'FOR_REENTRY'), 'TESTED' FROM feature_kind WHERE code = 'FOR_REENTRY';
INSERT INTO keyword (id, layer_id, text, notes, evidence) VALUES (200040, 200002, 'STOP', NULL, 'MANUAL');
INSERT INTO keyword (id, layer_id, text, notes, evidence) VALUES (200041, 200002, ';', 'Packed output in PRINT.', 'MANUAL');

-- FOR...TO...STEP (STATEMENT)
INSERT INTO entry (id, layer_id, name, category_id, operation, redefines_id, description, difference_notes, notes, no_errors, usage_mode, evidence) VALUES (200038, 200002, 'FOR...TO...STEP', 1, 'REPLACE', 200004, 'Starts a loop: the variable goes from the first value to the second in steps of 1 or of the STEP value.', 'The loop variable can be any unsubscripted variable (FOR X1).', 'If the first value is already past the final one the body is skipped: after `50 FOR Z = 2 TO -2` Z is 1, the first value minus the step [2] p. 30. At most 26 FOR in a program [2] p. 55.', 0, 'PROGRAM', 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280224, 'entry', 200038, 200002, '29-30, 56', NULL);
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, return_min_inclusive, return_max_inclusive, precedence, associativity, operator_class_id, evidence) VALUES (200040, 200038, 1, NULL, NULL, 'FOR <unsubscripted variable> = <expression> TO <expression> STEP <expression>', NULL, NULL, NULL, 1, 1, NULL, NULL, NULL, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280225, 'syntax_form', 200040, 200002, '29-30, 56', NULL);
INSERT INTO syntax_difference (form_id, kind, description, evidence) VALUES (200040, 'NOTATION', 'The manual names the parts of the statement between angle brackets (`FOR <unsubscripted variable> = <expression> TO <expression> STEP <expression>`); the rebuilt syntax names them in its own words. Same statement, another notation.', 'INFERRED');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (200060, 200040, 'var', 'NONE', NULL, NULL, 'Loop control variable.', 'MANUAL');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (200061, 200040, 'start', 'NONE', NULL, NULL, 'Initial value.', 'MANUAL');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (200062, 200040, 'limit', 'NONE', NULL, NULL, 'Final value.', 'MANUAL');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (200063, 200040, 'incr', 'NONE', NULL, NULL, 'Increment; defaults to 1 if STEP is omitted.', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (2000197, 200040, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (2000198, 200040, 2000197, 1, 'KEYWORD', 0, NULL, 200004);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000199, 200040, 2000197, 2, 'PARAMETER', 0, NULL, 200060, 200007);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (2000200, 200040, 2000197, 3, 'KEYWORD', 0, NULL, 200034);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000201, 200040, 2000197, 4, 'PARAMETER', 0, NULL, 200061, 200005);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (2000202, 200040, 2000197, 5, 'KEYWORD', 0, NULL, 200005);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000203, 200040, 2000197, 6, 'PARAMETER', 0, NULL, 200062, 200005);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (2000204, 200040, 2000197, 7, 'OPTIONAL', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (2000205, 200040, 2000204, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (2000206, 200040, 2000205, 1, 'KEYWORD', 0, NULL, 200006);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000207, 200040, 2000205, 2, 'PARAMETER', 0, NULL, 200063, 200005);
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 200040, id, 'FULL', NULL, 'MANUAL' FROM action WHERE code = 'FLOW_FOR';
INSERT INTO entry_error (entry_id, form_id, parameter_id, error_code, operation, cause, verified, position, evidence) VALUES (200038, NULL, NULL, 'INCORRECT_FORMAT', 'ADD', 'The FOR is not written in its form ([1] p. 19, [2]).', 0, 1, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280226, 'entry_error', last_insert_rowid(), 200002, NULL, NULL);
INSERT INTO entry_error (entry_id, form_id, parameter_id, error_code, operation, cause, verified, position, evidence) VALUES (200038, NULL, NULL, 'TOO_MANY_LOOPS', 'ADD', 'More than 26 FOR statements (from [2]).', 0, 2, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280227, 'entry_error', last_insert_rowid(), 200002, NULL, NULL);
INSERT INTO entry_error (entry_id, form_id, parameter_id, error_code, operation, cause, verified, position, evidence) VALUES (200038, NULL, NULL, 'FOR_WITHOUT_NEXT', 'ADD', 'No NEXT closes the loop (from [2]).', 0, 3, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280228, 'entry_error', last_insert_rowid(), 200002, NULL, NULL);
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (200038, 200040, 1, 'A loop run zero times', 'The loop body never runs; afterwards Z holds the first value minus the step, 1.', '10 FOR Z = 2 TO -2
20 NEXT Z
30 PRINT Z
40 END', '1', 0, 'INFERRED');
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (200038, 200040, 2, 'Loop variable with a digit', 'From the 2nd edition the loop variable can be a letter followed by a digit, like X1.', '10 FOR X1 = 1 TO 2
20 PRINT X1
30 NEXT X1
40 END', '1
2', 0, 'INFERRED');
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (200038, 200040, 3, 'Value after the loop', 'After the loop the variable keeps the value of its last pass.', '10 FOR X = 1 TO 2 STEP .5
20 PRINT X
30 NEXT X
40 PRINT "AFTER", X
50 FOR I = 1 TO 3
60 NEXT I
70 PRINT "AFTER", I
80 END', ' 1
 1.5
 2
AFTER           2
AFTER           3', 0, 'INFERRED');
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (200038, 200040, 4, 'Fourteen nested loops', 'The 14th open loop is refused while compiling, and the program does not run; 13 open loops are accepted.', '10 FOR A = 1 TO 1
20 FOR B = 1 TO 1
30 FOR C = 1 TO 1
40 FOR D = 1 TO 1
50 FOR E = 1 TO 1
60 FOR F = 1 TO 1
70 FOR G = 1 TO 1
80 FOR H = 1 TO 1
90 FOR I = 1 TO 1
100 FOR J = 1 TO 1
110 FOR K = 1 TO 1
120 FOR L = 1 TO 1
130 FOR M = 1 TO 1
140 FOR N = 1 TO 1
150 PRINT "INSIDE"
160 NEXT N
170 NEXT M
180 NEXT L
190 NEXT K
200 NEXT J
210 NEXT I
220 NEXT H
230 NEXT G
240 NEXT F
250 NEXT E
260 NEXT D
270 NEXT C
280 NEXT B
290 NEXT A
300 END', 'TOO  MANY  LOOPS     IN 140
NOT MATCHED WITH FOR IN 160', 0, 'INFERRED');

-- NEXT (STATEMENT)
INSERT INTO entry (id, layer_id, name, category_id, operation, redefines_id, description, difference_notes, notes, no_errors, usage_mode, evidence) VALUES (200039, 200002, 'NEXT', 1, 'REPLACE', 200005, 'Ends the loop of the FOR with the same variable.', 'Any unsubscripted variable.', NULL, 0, 'PROGRAM', 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280229, 'entry', 200039, 200002, '29, 56', NULL);
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, return_min_inclusive, return_max_inclusive, precedence, associativity, operator_class_id, evidence) VALUES (200041, 200039, 1, NULL, NULL, 'NEXT <unsubscripted variable>', NULL, NULL, NULL, 1, 1, NULL, NULL, NULL, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280230, 'syntax_form', 200041, 200002, '29, 56', NULL);
INSERT INTO syntax_difference (form_id, kind, description, evidence) VALUES (200041, 'NOTATION', 'The manual names the parts of the statement between angle brackets (`NEXT <unsubscripted variable>`); the rebuilt syntax names them in its own words. Same statement, another notation.', 'INFERRED');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (200064, 200041, 'var', 'NONE', NULL, NULL, 'Loop control variable.', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (2000208, 200041, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (2000209, 200041, 2000208, 1, 'KEYWORD', 0, NULL, 200007);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000210, 200041, 2000208, 2, 'PARAMETER', 0, NULL, 200064, 200007);
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 200041, id, 'FULL', NULL, 'MANUAL' FROM action WHERE code = 'FLOW_NEXT';
INSERT INTO entry_error (entry_id, form_id, parameter_id, error_code, operation, cause, verified, position, evidence) VALUES (200039, NULL, NULL, 'NOT_MATCH_WITH_FOR', 'ADD', 'Another variable than the FOR''s, or loops crossed (from [2]).', 0, 1, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280231, 'entry_error', last_insert_rowid(), 200002, NULL, NULL);
INSERT INTO entry_error (entry_id, form_id, parameter_id, error_code, operation, cause, verified, position, evidence) VALUES (200039, NULL, NULL, 'INCORRECT_FORMAT', 'ADD', 'The statement is not written in its form (compiler listing [7]).', 0, 2, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280232, 'entry_error', last_insert_rowid(), 200002, NULL, NULL);
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (200039, 200041, 1, 'Table of exponentials', 'Prints a table of X and EXP(X) for X from 0 to 20.', '10 PRINT "X", "EXP(X)"
20 FOR X = 0 TO 20
30 PRINT X, EXP(X)
40 NEXT X
50 END', NULL, 0, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280233, 'example', last_insert_rowid(), 200001, '9', NULL);
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (200039, 200041, 2, 'Nested loops', 'An inner loop inside an outer one: each NEXT closes the variable it names, the inner loop first.', '10 FOR X = 1 TO 5 STEP 3
30 FOR Y = 1 TO X
40 PRINT X, Y
50 NEXT Y
60 NEXT X
70 END', ' 1              1
 4              1
 4              2
 4              3
 4              4', 0, 'TESTED');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280234, 'example', last_insert_rowid(), 200008, 'BASLOP', NULL);

-- DATA (STATEMENT)
INSERT INTO entry (id, layer_id, name, category_id, operation, redefines_id, description, difference_notes, notes, no_errors, usage_mode, evidence) VALUES (200040, 200002, 'DATA', 1, 'REPLACE', 200010, 'Numbers for READ, taken in the order of the DATA statements.', 'Up to 300 numbers.', 'Never executed: it can be anywhere. Up to 300 numbers in all [2] p. 55.', 0, 'PROGRAM', 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280235, 'entry', 200040, 200002, '27, 56', NULL);
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, return_min_inclusive, return_max_inclusive, precedence, associativity, operator_class_id, evidence) VALUES (200042, 200040, 1, NULL, NULL, 'DATA 1, 2, 3', NULL, NULL, NULL, 1, 1, NULL, NULL, NULL, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280236, 'syntax_form', 200042, 200002, '27, 56', NULL);
INSERT INTO syntax_difference (form_id, kind, description, evidence) VALUES (200042, 'EXAMPLE', 'The manual prints a worked example (`DATA 1, 2, 3`) instead of a general form; the rebuilt syntax names the parts of the statement. Same statement, no behaviour differs.', 'INFERRED');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (200065, 200042, 'value', 'NONE', NULL, NULL, 'Constant stored for READ.', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (2000211, 200042, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (2000212, 200042, 2000211, 1, 'KEYWORD', 0, NULL, 200014);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, separator, min_occ, max_occ) VALUES (2000213, 200042, 2000211, 2, 'REPEAT', 0, NULL, ',', 1, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000214, 200042, 2000213, 1, 'PARAMETER', 0, NULL, 200065, 200001);
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 200042, id, 'FULL', NULL, 'MANUAL' FROM action WHERE code = 'DATA_DEFINE';
INSERT INTO entry_error (entry_id, form_id, parameter_id, error_code, operation, cause, verified, position, evidence) VALUES (200040, NULL, NULL, 'TOO_MUCH_DATA', 'ADD', 'More numbers than the limit (200 in [1] p. 14).', 0, 1, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280237, 'entry_error', last_insert_rowid(), 200002, NULL, NULL);
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (200040, 200042, 1, 'Order of the data', 'A = 1, B = 2, C = 3, D1 = 4, ..., D4 = 7.', '10 READ A, B, C
20 READ D1, D2, D3, D4
30 PRINT A, D4
80 DATA 1, 2, 3, 4, 5, 6
90 DATA 7, 8, 9, 10
99 END', '1             7', 0, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280238, 'example', last_insert_rowid(), 200001, '14', NULL);
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (200040, 200042, 2, 'Life of a mortgage', 'DATA lines interleaved with REM lines; the typing slip COMOPUTER is in the original. The run prints 291 lines (to 1988): only the first and last lines are shown, the dots stand for the rest.', '1 REM MORTGAGE COMOPUTER
2 REM YEARLY INTEREST RATE
10 DATA 0.05
15 REM INITIAL PRINCIPAL
20 DATA 28500
25 REM MONTHLY PAYMENT
30 DATA 170
35 REM STARTING MONTH AND YEAR
40 DATA 1, 1964
50 READ I, P, P1, M, Y
60 LET R = 1 + I/12
70 PRINT "YEAR", "PRINCIPAL"
80 PRINT Y, P
90 LET P = P*R - P1
100 IF P >= 0 THEN 120
110 LET P = 0
120 LET M = M + 1
130 IF M > 12 THEN 160
140 PRINT "       ",
150 GO TO 190
160 LET M = 1
170 LET Y = Y + 1
180 PRINT Y,
190 PRINT INT(P)
200 IF P > 0 THEN 90
210 END', 'YEAR           PRINCIPAL
 1964           28500
                28448
                28397
                28345
                28293
                28241
                28189
                28136
                28083
                28030
                27977
                27924
 1965           27870
...
                736
                569
                401
                233
 1988           64
                0', 0, 'TESTED');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280239, 'example', last_insert_rowid(), 200008, 'LIB/MORT', NULL);

-- STOP (STATEMENT)
INSERT INTO entry (id, layer_id, name, category_id, operation, redefines_id, description, difference_notes, notes, no_errors, usage_mode, evidence) VALUES (200041, 200002, 'STOP', 1, 'ADD', NULL, 'Stops the program.', NULL, 'It can replace a GO TO the END line where a program has several ends [2] p. 45. The command STOP typed at the Teletype, which stops whatever is going on, belongs to the time-sharing system (see the firmware of the machine). It has no parameter and cannot fail: DTSS-Win (compiler of February 1965) stops silently, as line 1, in the middle of the program and as the only statement before END (tests T359, T360, T362); inside a subroutine it ends the run at once, with no message (T568: only the 1 before the STOP is printed).', 1, 'PROGRAM', 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280240, 'entry', 200041, 200002, '45', NULL);
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, return_min_inclusive, return_max_inclusive, precedence, associativity, operator_class_id, evidence) VALUES (200043, 200041, 1, NULL, NULL, 'STOP', NULL, NULL, NULL, 1, 1, NULL, NULL, NULL, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280241, 'syntax_form', 200043, 200002, '45', NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (2000215, 200043, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (2000216, 200043, 2000215, 1, 'KEYWORD', 0, NULL, 200040);
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 200043, id, 'FULL', NULL, 'MANUAL' FROM action WHERE code = 'FLOW_STOP';
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (200041, 200043, 1, 'Two ends', 'STOP ends the run in the middle of the program: it prints 4 and not NEGATIVE.', '10 READ X
20 IF X < 0 THEN 50
30 PRINT SQR(X)
40 STOP
50 PRINT "NEGATIVE"
60 DATA 16
99 END', '4', 0, 'INFERRED');
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (200041, 200043, 2, 'Compiling long expressions', 'A test of the compiler: STOP ends the run before the long LETs, which are only compiled. Output checked on DTSS-Win (compiler of February 1965): it prints nothing.', '005 STOP
010 LET X = X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X
020 LET X = X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X
030 LET X = X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X
040 LET X = X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X
999 END', NULL, 0, 'TESTED');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280242, 'example', last_insert_rowid(), 200008, 'BASTIM', NULL);

-- PRINT (STATEMENT)
INSERT INTO entry (id, layer_id, name, category_id, operation, redefines_id, description, difference_notes, notes, no_errors, usage_mode, evidence) VALUES (200042, 200002, 'PRINT', 1, 'REPLACE', 200002, 'Types the values of formulas and labels on a line.', 'The semicolon packs the output: the next item starts at the next multiple of three characters.', 'Numbers: up to six significant digits, integers in full up to nine digits, no trailing zeros, numbers below 0.1 as `X.XXXXXE-Y` unless they fit in six decimal places; integers without a decimal point [2] pp. 31-35. On DTSS-Win (compiler of February 1965) the exponent is printed after a space (`5.82077 E-9`, `1.71799 E 8`), and a value that rounds to an integer without being one keeps the point (`1.`, `-45.`). The object of that compiler prints an integer in full up to 2^30 - 1 = 1073741823 (ten digits, not nine) and rounds every other number to six significant digits (deduced from the emulator of the GE-235, 2026-12-01). Tested on DTSS-Win on 2026-12-01 (tests T001-T267): 999999999 prints; a constant of ten digits or more typed in the program (1000000000, 1073741823, 123456789012) does not run, it loops on `OVERFLOW IN 0`, so the 2^30 - 1 limit holds only for computed values; `PRINT 1E6` gives 1000000, `PRINT 1E-7` gives `1.00000 E-7`; the values of RND below 0.1 print in E form (`4.12519 E-2`, `5.02632 E-2`), so a number below 0.1 is not printed in plain form here.', 0, 'PROGRAM', 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280243, 'entry', 200042, 200002, '31-35', NULL);
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, return_min_inclusive, return_max_inclusive, precedence, associativity, operator_class_id, evidence) VALUES (200044, 200042, 1, 'Items', ''','' moves to the next zone of 15 characters (after the fifth, to the next line); '';'' moves to the next multiple of three characters, at least six per number. A PRINT ending with a comma or semicolon does not end the line; PRINT alone skips a line.', 'PRINT', NULL, NULL, NULL, 1, 1, NULL, NULL, NULL, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280244, 'syntax_form', 200044, 200002, '31-35', NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (200066, 200044, 'item', 'NONE', NULL, NULL, 'Value or text to print; repeatable.', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (2000217, 200044, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (2000218, 200044, 2000217, 1, 'KEYWORD', 0, NULL, 200002);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (2000219, 200044, 2000217, 2, 'OPTIONAL', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (2000220, 200044, 2000219, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (2000221, 200044, 2000220, 1, 'CHOICE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000222, 200044, 2000221, 1, 'PARAMETER', 0, NULL, 200066, 200003);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000223, 200044, 2000221, 2, 'PARAMETER', 0, NULL, 200066, 200005);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, separator, min_occ, max_occ) VALUES (2000224, 200044, 2000220, 2, 'REPEAT', 0, NULL, NULL, 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (2000225, 200044, 2000224, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (2000226, 200044, 2000225, 1, 'CHOICE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (2000227, 200044, 2000226, 1, 'LITERAL', 0, NULL, ',');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (2000228, 200044, 2000226, 2, 'LITERAL', 0, NULL, ';');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (2000229, 200044, 2000225, 2, 'CHOICE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000230, 200044, 2000229, 1, 'PARAMETER', 0, NULL, 200066, 200003);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000231, 200044, 2000229, 2, 'PARAMETER', 0, NULL, 200066, 200005);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (2000232, 200044, 2000220, 3, 'OPTIONAL', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (2000233, 200044, 2000232, 1, 'CHOICE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (2000234, 200044, 2000233, 1, 'LITERAL', 0, NULL, ',');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (2000235, 200044, 2000233, 2, 'LITERAL', 0, NULL, ';');
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 200044, id, 'FULL', NULL, 'MANUAL' FROM action WHERE code = 'IO_PRINT';
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, return_min_inclusive, return_max_inclusive, precedence, associativity, operator_class_id, evidence) VALUES (200045, 200042, 2, 'Label and value', 'The separator is optional between a literal string and an expression, and DTSS-Win also accepts two literals with none: `PRINT "A" "B"` prints AB (T671); `PRINT "A"+1` prints A 1 (T681).', 'PRINT "TEXT" X', NULL, NULL, NULL, 1, 1, NULL, NULL, NULL, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280245, 'syntax_form', 200045, 200002, '31-35', NULL);
INSERT INTO syntax_difference (form_id, kind, description, evidence) VALUES (200045, 'EXAMPLE', 'The manual prints a worked example (`PRINT "TEXT" X`) instead of a general form; the rebuilt syntax names the parts of the statement. Same statement, no behaviour differs.', 'INFERRED');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (200067, 200045, 'text', 'NONE', NULL, NULL, 'Literal string printed before the value.', 'MANUAL');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (200068, 200045, 'item', 'NONE', NULL, NULL, 'Value or text to print; repeatable.', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (2000236, 200045, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (2000237, 200045, 2000236, 1, 'KEYWORD', 0, NULL, 200002);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000238, 200045, 2000236, 2, 'PARAMETER', 0, NULL, 200067, 200003);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000239, 200045, 2000236, 3, 'PARAMETER', 0, NULL, 200068, 200005);
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 200045, id, 'FULL', NULL, 'MANUAL' FROM action WHERE code = 'IO_PRINT';
INSERT INTO entry_error (entry_id, form_id, parameter_id, error_code, operation, cause, verified, position, evidence) VALUES (200042, NULL, NULL, 'TOO_MANY_LABELS', 'ADD', 'The labels of the program are too long altogether (from [2]).', 0, 1, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280246, 'entry_error', last_insert_rowid(), 200002, NULL, NULL);
INSERT INTO entry_error (entry_id, form_id, parameter_id, error_code, operation, cause, verified, position, evidence) VALUES (200042, NULL, NULL, 'INCORRECT_FORMAT', 'ADD', 'The statement is not written in its form (compiler listing [7]).', 0, 2, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280247, 'entry_error', last_insert_rowid(), 200002, NULL, NULL);
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (200042, 200044, 1, 'Zones and packed output', 'Comma: zones of 15; semicolon: multiples of 3.', '10 PRINT 1, 2, 3
20 PRINT 1; 2; 3
30 END', ' 1             2             3
 1    2    3', 0, 'INFERRED');
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (200042, 200044, 2, 'Element 0 of a list', 'Subscripts start at 0 from the 2nd edition.', '10 DIM A(5)
20 LET A(0) = 1
30 PRINT A(0)
40 END', '1', 0, 'INFERRED');
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (200042, 200044, 3, 'Semicolon', 'A semicolon prints the two values close together.', '10 PRINT 2; 3
20 END', ' 2     3', 0, 'TESTED');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280248, 'example', last_insert_rowid(), 200008, 'BASSEM', NULL);
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (200042, 200044, 4, 'Plot of the normal curve', 'Plots the normal curve with one asterisk for each value of X, using a function defined by DEF.', '100 REM PLOT A NORMAL DISTRIBUTION CURVE
110
120 DEF FNN(X) = EXP(-(X↑2/2))/SQR(2*3.14159265)
130
140 FOR X = -2 TO 2 STEP .1
150 LET Y = FNN(X)
160 LET Y = INT(100*Y)
170 FOR Z = 1 TO Y
180 PRINT " ";
190 NEXT Z
200 PRINT "*"
210 NEXT X
220 END', '     *
      *
       *
         *
           *
            *
              *
                 *
                   *
                     *
                        *
                          *
                            *
                               *
                                 *
                                   *
                                    *
                                      *
                                       *
                                       *
                                       *
                                       *
                                       *
                                      *
                                    *
                                   *
                                 *
                               *
                            *
                          *
                        *
                     *
                   *
                 *
              *
            *
           *
         *
       *
      *', 0, 'TESTED');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280249, 'example', last_insert_rowid(), 200008, 'LIB/NORMAL', NULL);
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (200042, 200045, 5, 'Label and value', 'A label followed directly by a variable needs no separator.', '10 LET T = 7
20 PRINT "TOTAL =" T
30 END', 'TOTAL = 7', 0, 'INFERRED');

INSERT INTO reference (entry_id, related_entry_id, kind) VALUES (200041, 200003, 'SEE_ALSO');
INSERT INTO block_structure (id, layer_id, code, name, kind_id, operation, redefines_id, evidence) SELECT 208003, 200002, 'FOR_NEXT', 'FOR...NEXT loop', id, 'REPLACE', 208001, 'MANUAL' FROM control_structure_kind WHERE code = 'FOR';
INSERT INTO block_structure_part (id, structure_id, position, role, entry_id, form_id, evidence) VALUES (208105, 208003, 1, 'OPEN', 200038, NULL, 'MANUAL');
INSERT INTO block_structure_part (id, structure_id, position, role, entry_id, form_id, evidence) VALUES (208106, 208003, 2, 'CLOSE', 200039, NULL, 'MANUAL');

-- ================= layer DARTMOUTH_3ED_layer
INSERT INTO control_structure (id, layer_id, kind_id, storage, location, frame_size, depth_limit, max_depth, overflow_error, underflow_error, description, evidence, operation, redefines_id) VALUES (204102, 200003, 2, 'BASIC_STACK', 'Stack `rst` in the run-time area, from `rst` to `exl` (the generated constants): 162 words, pointer in index register X1 of group 2 (`xr21`).', 1, 'FIXED', 161, 'GOSUB_TOO_DEEP', 'RETURN_BEFORE_GOSUB', 'A subroutine may call another [3] p. 28. Too many GOSUB without RETURN: GOSUB NESTED TOO DEEPLY; a RETURN with no GOSUB: RETURN BEFORE GOSUB, both while the program runs [3] p. 36. The depth is not given by [3]: on DTSS-Win (compiler of February 1965) the 162nd nested GOSUB gives `GOSUBS NESTED TOO DEEPLY IN 120` (TESTF5), so 161 levels. The listing of February 1965 [7] explains it (BA-1 p. 0, BA-2 p. 46, BA-3 p. 105): word 0 of the stack holds the address of the RETURN BEFORE GOSUB routine and the pointer starts at 1; GOSUB pushes the return address unless the pointer has reached 162 (GOSUBS NESTED TOO DEEPLY); RETURN pops a word and jumps to it, so with nothing pushed it jumps to the error routine. Nothing checks whether a subroutine is already active, which is why recursion works on DTSS-Win. A subroutine must be left only by RETURN, and it must not call a subroutine already entered: "Recursion is not allowed!" [3] p. 28.', 'TESTED', 'REPLACE', 204002);
INSERT INTO control_structure_field (control_structure_id, position, name, offset, size, description, evidence) VALUES (204102, 1, 'Return address', 0, 1, 'Location in the object program to go back to.', 'INFERRED');
INSERT INTO table_status (table_kind_id, layer_id, status, notes) SELECT id, 200003, 'COMPLETE', 'As in the 1st edition.' FROM table_kind WHERE code = 'CHARACTER_CODES';
INSERT INTO table_status (table_kind_id, layer_id, status, notes) SELECT id, 200003, 'COMPLETE', 'The same Teletype keyboard as the 1st edition: no rows of its own. INPUT reads whole lines, not single keys.' FROM table_kind WHERE code = 'KEYBOARD_CODES';
INSERT INTO table_status (table_kind_id, layer_id, status, notes) SELECT id, 200003, 'COMPLETE', 'Compile-time messages and run-time messages; some run-time errors only print a message and the program goes on. Printed with the line number, as in the 2nd edition. No statement traps errors. [3] App. A' FROM table_kind WHERE code = 'ERRORS';
INSERT INTO table_status (table_kind_id, layer_id, status, notes) SELECT id, 200003, 'COMPLETE', 'The change of sign now comes after the power. [5]' FROM table_kind WHERE code = 'OPERATOR_PRECEDENCE';
INSERT INTO table_status (table_kind_id, layer_id, status, notes) SELECT id, 200003, 'TO_DO', 'Not documented.' FROM table_kind WHERE code = 'VARIABLE_LAYOUT';
INSERT INTO table_status (table_kind_id, layer_id, status, notes) SELECT id, 200003, 'TO_DO', 'Not documented.' FROM table_kind WHERE code = 'PROGRAM_LAYOUT';
INSERT INTO table_status (table_kind_id, layer_id, status, notes) SELECT id, 200003, 'NOT_APPLICABLE', 'No sound.' FROM table_kind WHERE code = 'MUSICAL_NOTES';
INSERT INTO table_status (table_kind_id, layer_id, status, notes) SELECT id, 200003, 'PARTIAL', 'GOSUB can now be nested [3] pp. 28, 36: a stack of 161 return addresses, from the listing [7] and tested on DTSS-Win. DEF FN still from the manuals.' FROM table_kind WHERE code = 'CONTROL_STRUCTURES';
INSERT INTO table_status (table_kind_id, layer_id, status, notes) SELECT id, 200003, 'COMPLETE', 'Keys of the GE manual [3] p. 39: [[CTRL]] + [[X]] cancels the line.' FROM table_kind WHERE code = 'EDITING';
INSERT INTO editor_config (id, layer_id, code, name, editor_class, edit_entry_id, is_default, position, notes, evidence, operation, redefines_id) VALUES (207002, 200003, 'TELETYPE', 'Teletype line', 'NONE', NULL, 1, 1, NULL, 'INFERRED', 'REPLACE', 207001);
INSERT INTO editor_row (id, config_id, part, operation_id, position, key_code_id, notes, evidence) SELECT 2070021, 207002, 'ENTRY', id, 1, 203102, 'Typed N times, the N characters before it.', 'MANUAL' FROM editor_operation WHERE code = 'DELETE_CHAR';
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280250, 'editor_row', 2070021, 200003, '39', NULL);
INSERT INTO editor_row (id, config_id, part, operation_id, position, key_code_id, notes, evidence) SELECT 2070022, 207002, 'ENTRY', id, 2, 203059, 'Also acts as a carriage return. [[ALT MODE]] is not listed in [3]: to verify.', 'MANUAL' FROM editor_operation WHERE code = 'CANCEL_LINE';
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280251, 'editor_row', 2070022, 200003, '39', NULL);
INSERT INTO editor_row (id, config_id, part, operation_id, position, key_code_id, notes, evidence) SELECT 2070023, 207002, 'ENTRY', id, 3, 203096, NULL, 'MANUAL' FROM editor_operation WHERE code = 'END_LINE';
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280252, 'editor_row', 2070023, 200003, '39', NULL);
INSERT INTO parameter_kind (id, layer_id, code, name, nature, type_class_id, variable_kind_id, data_type_id, notes, evidence, is_line_number, minimum, maximum, condition_value, operation, redefines_id) VALUES (200015, 200003, 'MATRIX_NAME', 'Matrix name', 'ARRAY_NAME', NULL, NULL, NULL, 'A list (vector) or table (matrix): one letter.', 'MANUAL', 0, NULL, NULL, NULL, 'ADD', NULL);
INSERT INTO feature (layer_id, feature_kind_id, value, verified, notes, operation, redefines_id, evidence) SELECT 200003, id, 'NOT_STATED', 0, 'INT now gives the largest integer not greater than the argument. [3] p. 25', 'REPLACE', (SELECT f.id FROM feature f JOIN feature_kind k ON k.id = f.feature_kind_id WHERE f.layer_id = 200001 AND k.code = 'INTEGER_CONVERSION'), 'INFERRED' FROM feature_kind WHERE code = 'INTEGER_CONVERSION';
INSERT INTO feature (layer_id, feature_kind_id, value, verified, notes, operation, redefines_id, evidence) SELECT 200003, id, 'ONCE_AT_FOR', 0, 'The formulas are "evaluated once and for all upon entering the FOR statement". [3] p. 21 [4] p. 37 Also checked on DTSS-Win (TESTF2).', 'REPLACE', (SELECT f.id FROM feature f JOIN feature_kind k ON k.id = f.feature_kind_id WHERE f.layer_id = 200002 AND k.code = 'FOR_LIMIT_EVALUATED'), 'TESTED' FROM feature_kind WHERE code = 'FOR_LIMIT_EVALUATED';
INSERT INTO feature (layer_id, feature_kind_id, value, verified, notes, operation, redefines_id, evidence) SELECT 200003, id, 'YES', 0, 'A subroutine may call another. [3] p. 28 [4] p. 49 Checked on DTSS-Win (compiler of February 1965).', 'REPLACE', (SELECT f.id FROM feature f JOIN feature_kind k ON k.id = f.feature_kind_id WHERE f.layer_id = 200001 AND k.code = 'GOSUB_NESTING'), 'TESTED' FROM feature_kind WHERE code = 'GOSUB_NESTING';
INSERT INTO feature (layer_id, feature_kind_id, value, verified, notes, operation, redefines_id, evidence) SELECT 200003, id, 'NO', 0, 'A GOSUB inside a subroutine must not call a subroutine already entered: "Recursion is not allowed!" [3] p. 28 (read by the editor on the scan). [4] does not address it. The compiler of February 1965 (DTSS-Win) runs a recursive subroutine all the same (TESTF4: 3 2 1 DONE).', 'REPLACE', (SELECT f.id FROM feature f JOIN feature_kind k ON k.id = f.feature_kind_id WHERE f.layer_id = 200001 AND k.code = 'GOSUB_RECURSION'), 'MANUAL' FROM feature_kind WHERE code = 'GOSUB_RECURSION';
INSERT INTO fact_source (id, table_name, row_id, source_id) SELECT 280253, 'feature', f.id, 200004 FROM feature f JOIN feature_kind k ON k.id = f.feature_kind_id WHERE f.layer_id = 200003 AND k.code = 'GOSUB_RECURSION';
INSERT INTO feature (layer_id, feature_kind_id, value, verified, notes, operation, redefines_id, evidence) SELECT 200003, id, 'Not applicable', 0, 'The compiler of February 1965 reads the line one character per word into a line buffer (blanks outside quotes are deleted, the characters go through a translation table) and decodes the statement from its first letters with a jump table: no token is made, so no limit in tokens applies ([7] Ln. 195-215, 335-470 of BA-1). The source text of the line is kept whole: LIST shows it as typed. Checked on DTSS-Win (compiler of February 1965): T617-T638.', 'REPLACE', (SELECT f.id FROM feature f JOIN feature_kind k ON k.id = f.feature_kind_id WHERE f.layer_id = 200002 AND k.code = 'LINE_MAX_TOKENS'), 'TESTED' FROM feature_kind WHERE code = 'LINE_MAX_TOKENS';
INSERT INTO error (id, layer_id, code, message, operation, redefines_id, description, severity, behaviour, trappable, evidence) VALUES (200023, 200003, 'OUT_OF_DATA', 'OUT OF DATA', 'ADD', NULL, 'READ finds no data left: the program stops [3] p. 36.', 'ERROR', NULL, NULL, 'MANUAL');
INSERT INTO error (id, layer_id, code, message, operation, redefines_id, description, severity, behaviour, trappable, evidence) VALUES (200024, 200003, 'RETURN_BEFORE_GOSUB', 'RETURN BEFORE GOSUB', 'ADD', NULL, 'RETURN with no GOSUB to go back to [3] p. 36.', 'ERROR', NULL, NULL, 'MANUAL');
INSERT INTO error (id, layer_id, code, message, operation, redefines_id, trappable, evidence) VALUES (200025, 200003, 'ILLEGAL_RETURN', 'ILLEGAL RETURN', 'REMOVE', 200022, NULL, 'INFERRED');
INSERT INTO error (id, layer_id, code, message, operation, redefines_id, trappable, evidence) VALUES (200026, 200003, 'TOO_MANY_LABELS', 'TOO MANY LABELS', 'REMOVE', 200016, NULL, 'INFERRED');
INSERT INTO error (id, layer_id, code, message, operation, redefines_id, description, severity, behaviour, trappable, evidence) VALUES (200027, 200003, 'GOSUB_TOO_DEEP', 'GOSUB NESTED TOO DEEPLY', 'ADD', NULL, 'Too many GOSUB without RETURN [3] p. 36. DTSS-Win (compiler of February 1965) prints `GOSUBS NESTED TOO DEEPLY IN 120` after 161 levels.', 'ERROR', NULL, NULL, 'MANUAL');
INSERT INTO error (id, layer_id, code, message, operation, redefines_id, description, severity, behaviour, trappable, evidence) VALUES (200028, 200003, 'DIVISION_BY_ZERO', 'DIVISION BY ZERO', 'ADD', NULL, 'The program goes on with the largest number as the result [3] p. 36.', 'ERROR', NULL, NULL, 'MANUAL');
INSERT INTO error (id, layer_id, code, message, operation, redefines_id, description, severity, behaviour, trappable, evidence) VALUES (200029, 200003, 'DIMENSION_ERROR', 'DIMENSION ERROR', 'ADD', NULL, 'Dimensions of the matrices of a MAT statement that do not agree [3] p. 36.', 'ERROR', NULL, NULL, 'MANUAL');
INSERT INTO error (id, layer_id, code, message, operation, redefines_id, description, severity, behaviour, trappable, evidence) VALUES (200030, 200003, 'NEARLY_SINGULAR', 'NEARLY SINGULAR MATRIX', 'ADD', NULL, 'MAT INV of a matrix that has (almost) no inverse [3] p. 37.', 'ERROR', NULL, NULL, 'MANUAL');
INSERT INTO error (id, layer_id, code, message, operation, redefines_id, description, severity, behaviour, trappable, evidence) VALUES (200031, 200003, 'ZERO_NEGATIVE_POWER', 'ZERO TO A NEGATIVE POWER', 'ADD', NULL, '[3] p. 37.', 'ERROR', NULL, NULL, 'MANUAL');
INSERT INTO error (id, layer_id, code, message, operation, redefines_id, description, severity, behaviour, trappable, evidence) VALUES (200032, 200003, 'ABS_RAISED_TO_POWER', 'ABSOLUTE VALUE RAISED TO POWER', 'ADD', NULL, 'A negative base with a non-integer exponent: the absolute value is used and the program goes on [3] p. 37.', 'ERROR', NULL, NULL, 'MANUAL');
INSERT INTO error (id, layer_id, code, message, operation, redefines_id, description, severity, behaviour, trappable, evidence) VALUES (200033, 200003, 'OVERFLOW', 'OVERFLOW', 'ADD', NULL, 'A result of about 5.78960E76 or more [3] p. 37. DTSS-Win (compiler of February 1965, 2026-12-18) prints no message and the value printed is not the result: 1E38 squared is 1.00000 E 76 and ten times that prints 0, 2^255 and 2^256 print 0, `1E40*1E40` prints 0, `5E76+5E76` and `5E76-(-5E76)` print 5.00000 E 76 (the first operand), `1E40/1E-40` prints 1.00000 E 40 (the dividend) (tests T351, T353, T569-T572). The user judges it most likely an inexactness of the simulator DTSS-Win (2026-12-18), so the rule of the manual stands: the message OVERFLOW; the emulator of the object gives other values (T351: 7.45834 E-78).', 'ERROR', NULL, NULL, 'MANUAL');
INSERT INTO error (id, layer_id, code, message, operation, redefines_id, description, severity, behaviour, trappable, evidence) VALUES (200034, 200003, 'UNDERFLOW', 'UNDERFLOW', 'ADD', NULL, 'A result smaller than about 4.31809E-78: it becomes 0 [3] p. 37.', 'ERROR', NULL, NULL, 'MANUAL');
INSERT INTO error (id, layer_id, code, message, operation, redefines_id, description, severity, behaviour, trappable, evidence) VALUES (200035, 200003, 'EXP_TOO_LARGE', 'EXP TOO LARGE', 'ADD', NULL, '[3] p. 37.', 'ERROR', NULL, NULL, 'MANUAL');
INSERT INTO error (id, layer_id, code, message, operation, redefines_id, description, severity, behaviour, trappable, evidence) VALUES (200036, 200003, 'LOG_NEGATIVE', 'LOG OF NEGATIVE NUMBER', 'ADD', NULL, 'The logarithm of the absolute value is used [3] p. 37.', 'ERROR', NULL, NULL, 'MANUAL');
INSERT INTO error (id, layer_id, code, message, operation, redefines_id, description, severity, behaviour, trappable, evidence) VALUES (200037, 200003, 'LOG_ZERO', 'LOG OF ZERO', 'ADD', NULL, '[3] p. 37.', 'ERROR', NULL, NULL, 'MANUAL');
INSERT INTO error (id, layer_id, code, message, operation, redefines_id, description, severity, behaviour, trappable, evidence) VALUES (200038, 200003, 'SQR_NEGATIVE', 'SQUARE ROOT OF A NEGATIVE NUMBER', 'ADD', NULL, 'The root of the absolute value is used [3] p. 37.', 'ERROR', NULL, NULL, 'MANUAL');
INSERT INTO error_rule (layer_id, selector, selector_value, error_code, cause, verified, evidence) VALUES (200003, 'OPERATOR_CLASS', 'ARITHMETIC', 'OVERFLOW', 'The result is too large. The compiler of February 1965 (DTSS-Win) prints no message and a wrong value, probably an inexactness of the simulator: see the error OVERFLOW.', 0, 'TESTED');
INSERT INTO error_rule (layer_id, selector, selector_value, error_code, cause, verified, evidence) VALUES (200003, 'OPERATOR_CLASS', 'ARITHMETIC', 'UNDERFLOW', 'The result is too small: it becomes 0.', 0, 'INFERRED');
INSERT INTO keyword (id, layer_id, text, notes, evidence) VALUES (200042, 200003, 'INPUT', NULL, 'MANUAL');
INSERT INTO keyword (id, layer_id, text, notes, evidence) VALUES (200043, 200003, 'RESTORE', NULL, 'MANUAL');
INSERT INTO keyword (id, layer_id, text, notes, evidence) VALUES (200044, 200003, 'SGN', NULL, 'MANUAL');
INSERT INTO keyword (id, layer_id, text, notes, evidence) VALUES (200045, 200003, 'MAT', 'Starts every matrix statement.', 'MANUAL');
INSERT INTO keyword (id, layer_id, text, notes, evidence) VALUES (200046, 200003, 'ZER', NULL, 'MANUAL');
INSERT INTO keyword (id, layer_id, text, notes, evidence) VALUES (200047, 200003, 'CON', NULL, 'MANUAL');
INSERT INTO keyword (id, layer_id, text, notes, evidence) VALUES (200048, 200003, 'IDN', NULL, 'MANUAL');
INSERT INTO keyword (id, layer_id, text, notes, evidence) VALUES (200049, 200003, 'TRN', NULL, 'MANUAL');
INSERT INTO keyword (id, layer_id, text, notes, evidence) VALUES (200050, 200003, 'INV', NULL, 'MANUAL');

-- INPUT (STATEMENT)
INSERT INTO entry (id, layer_id, name, category_id, operation, redefines_id, description, difference_notes, notes, no_errors, usage_mode, evidence) VALUES (200043, 200003, 'INPUT', 1, 'ADD', NULL, 'Types a question mark and waits for values typed at the Teletype.', NULL, 'New in the 3rd edition [5]: for the first time a program can ask for data while it runs. The listings of February 1965 [7] already have it. DTSS-Win (compiler of February 1965) answers a value it cannot read with `INPUT DATA NOT IN CORRECT FORMAT. RETYPE IT.` and a new question mark (seen in LIB/GUESS).', 0, 'PROGRAM', 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280254, 'entry', 200043, 200003, '29-30', NULL);
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, return_min_inclusive, return_max_inclusive, precedence, associativity, operator_class_id, evidence) VALUES (200046, 200043, 1, NULL, NULL, 'INPUT X, Y', NULL, NULL, NULL, 1, 1, NULL, NULL, NULL, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280255, 'syntax_form', 200046, 200003, '29-30', NULL);
INSERT INTO syntax_difference (form_id, kind, description, evidence) VALUES (200046, 'EXAMPLE', 'The manual prints a worked example (`INPUT X, Y`) instead of a general form; the rebuilt syntax names the parts of the statement. Same statement, no behaviour differs.', 'INFERRED');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (200069, 200046, 'variable', 'NONE', NULL, NULL, 'Variable that receives the typed value; repeatable.', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (2000240, 200046, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (2000241, 200046, 2000240, 1, 'KEYWORD', 0, NULL, 200042);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, separator, min_occ, max_occ) VALUES (2000242, 200046, 2000240, 2, 'REPEAT', 0, NULL, ',', 1, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000243, 200046, 2000242, 1, 'PARAMETER', 0, NULL, 200069, 200011);
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 200046, id, 'FULL', NULL, 'MANUAL' FROM action WHERE code = 'IO_INPUT';
INSERT INTO entry_error (entry_id, form_id, parameter_id, error_code, operation, cause, verified, position, evidence) VALUES (200043, NULL, NULL, 'ILLEGAL_VARIABLE', 'ADD', 'An item of the list is not a variable.', 0, 1, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280256, 'entry_error', last_insert_rowid(), 200003, NULL, NULL);
INSERT INTO entry_error (entry_id, form_id, parameter_id, error_code, operation, cause, verified, position, evidence) VALUES (200043, NULL, NULL, 'INCORRECT_FORMAT', 'ADD', 'The statement is not written in its form (compiler listing [7]).', 0, 2, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280257, 'entry_error', last_insert_rowid(), 200003, NULL, NULL);
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (200043, 200046, 1, 'Ask for two numbers', 'Type 2, 3 and RETURN: 5 is printed.', '10 INPUT A, B
20 PRINT A+B
30 END', '?', 0, 'INFERRED');
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (200043, 200046, 2, 'Ask for a move', 'A prompt ending in a semicolon is followed by the question mark; the typed 42 is then printed.', '10 PRINT "YOUR MOVE";
20 INPUT N
30 PRINT N
40 END', 'YOUR MOVE? 42

 42', 0, 'TESTED');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280258, 'example', last_insert_rowid(), 200008, 'BASINP', NULL);
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (200043, 200046, 3, 'Guess a number', 'A guessing game: the computer picks a number and answers TOO SMALL or TOO LARGE; the run shown stops at the last INPUT.', '100 REM GUESSING GAME
110
120 PRINT "GUESS THE NUMBER BETWEEN 1 AND 100."
130
140 LET X = INT(100*RND(0)+1)
150 LET N = 0
160 PRINT "YOUR GUESS";
170 INPUT G
180 LET N = N+1
190 IF G = X THEN 300
200 IF G < X THEN 250
210 PRINT "TOO LARGE, GUESS AGAIN"
220 GOTO 160
230
250 PRINT "TOO SMALL, GUESS AGAIN"
260 GOTO 160
270
300 PRINT "YOU GUESSED IT, IN"; N; "TRIES"
310 PRINT "ANOTHER GAME (YES = 1, NO = 0)";
320 INPUT A
330 IF A = 1 THEN 140
340 PRINT "THANKS FOR PLAYING"
350 END', 'GUESS THE NUMBER BETWEEN 1 AND 100.
YOUR GUESS? 50

TOO SMALL, GUESS AGAIN
YOUR GUESS? 75

YOU GUESSED IT, IN 2    TRIES
ANOTHER GAME [YES = 1, NO = 0]?', 0, 'TESTED');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280259, 'example', last_insert_rowid(), 200008, 'LIB/GUESS', NULL);

-- RESTORE (STATEMENT)
INSERT INTO entry (id, layer_id, name, category_id, operation, redefines_id, description, difference_notes, notes, no_errors, usage_mode, evidence) VALUES (200044, 200003, 'RESTORE', 1, 'ADD', NULL, 'Starts the data list again: the next READ takes the first number.', NULL, NULL, 0, 'PROGRAM', 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280260, 'entry', 200044, 200003, '30', NULL);
INSERT INTO test_limit (id, machine_id, entry_id, ceiling, evidence, reason) VALUES (286038, 200002, 200044, 'MANUAL', 'TESTED', 'DTSS-Win (compiler of February 1965) rejects RESTORE with ILLEGAL INSTRUCTION (tests of 2026-12-30, T1054-T1094 and the Rule T battery): the entry cannot be tested on it.');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, return_min_inclusive, return_max_inclusive, precedence, associativity, operator_class_id, evidence) VALUES (200047, 200044, 1, NULL, NULL, 'RESTORE', NULL, NULL, NULL, 1, 1, NULL, NULL, NULL, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280261, 'syntax_form', 200047, 200003, '30', NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (2000244, 200047, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (2000245, 200047, 2000244, 1, 'KEYWORD', 0, NULL, 200043);
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 200047, id, 'FULL', NULL, 'MANUAL' FROM action WHERE code = 'DATA_RESTORE';
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (200044, 200047, 1, 'Read the data twice', 'RESTORE makes READ start again from the first number: C is 1.', '10 READ A, B
20 RESTORE
30 READ C
40 PRINT A, B, C
50 DATA 1, 2
60 END', '1             2             1', 0, 'INFERRED');

-- SGN (FUNCTION)
INSERT INTO entry (id, layer_id, name, category_id, operation, redefines_id, description, difference_notes, notes, no_errors, usage_mode, evidence) VALUES (200045, 200003, 'SGN', 3, 'ADD', NULL, 'Sign of the argument: 1, 0 or -1.', NULL, 'Added in the 3rd edition according to source [5]; the GE manual [3] does not list it.', 0, 'PROGRAM', 'INFERRED');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280262, 'entry', 200045, 200005, NULL, NULL);
INSERT INTO test_limit (id, machine_id, entry_id, ceiling, evidence, reason) VALUES (286039, 200002, 200045, 'MANUAL', 'TESTED', 'DTSS-Win (compiler of February 1965) has no SGN: it reads SGN as SQR (SGN(3) prints 1.73205, test T162): the entry cannot be tested on it.');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, return_min_inclusive, return_max_inclusive, precedence, associativity, operator_class_id, evidence) VALUES (200048, 200045, 1, NULL, NULL, 'SGN(X)', 200002, -1, 1, 1, 1, NULL, NULL, NULL, 'INFERRED');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280263, 'syntax_form', 200048, 200005, NULL, NULL);
INSERT INTO syntax_difference (form_id, kind, description, evidence) VALUES (200048, 'NOTATION', 'The manual prints a typical statement (`SGN(X)`) instead of a general form: its letters, numbers or words stand for the parts that the rebuilt syntax names. Same statement, another notation; no behaviour differs.', 'INFERRED');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (200070, 200048, 'expr', 'NONE', NULL, NULL, 'Numeric expression the function is applied to.', 'INFERRED');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (2000246, 200048, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (2000247, 200048, 2000246, 1, 'KEYWORD', 0, NULL, 200044);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (2000248, 200048, 2000246, 2, 'LITERAL', 1, NULL, '(');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000249, 200048, 2000246, 3, 'PARAMETER', 1, NULL, 200070, 200005);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (2000250, 200048, 2000246, 4, 'LITERAL', 1, NULL, ')');
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 200048, id, 'FULL', NULL, 'INFERRED' FROM action WHERE code = 'MATH_SGN';
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (200045, 200048, 1, 'Signs', 'SGN gives -1, 0 or 1 for a negative number, zero or a positive number.', '10 PRINT SGN(-5), SGN(0), SGN(3)
20 END', '-1            0             1', 0, 'INFERRED');

-- MAT READ (STATEMENT)
INSERT INTO entry (id, layer_id, name, category_id, operation, redefines_id, description, difference_notes, notes, no_errors, usage_mode, evidence) VALUES (200046, 200003, 'MAT READ', 1, 'ADD', NULL, 'Reads matrices from the data list, row by row.', NULL, 'The matrices must have a DIM. Their subscript 0 can be used [5]. Eleven MAT statements in [3] pp. 31-34 (from Card BASIC of the 2nd edition). According to Kurtz [9], in the 3rd edition MAT counts from row and column 0, so `CON(3,4)` is 4 × 5; `MAT A = B` is not allowed (write `MAT A = (1)*B`); in MAT PRINT the semicolon packs and the comma uses the zones.', 0, 'PROGRAM', 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280264, 'entry', 200046, 200003, '31', NULL);
INSERT INTO test_limit (id, machine_id, entry_id, ceiling, evidence, reason) VALUES (286040, 200002, 200046, 'MANUAL', 'TESTED', 'DTSS-Win (compiler of February 1965) rejects MAT READ with ILLEGAL INSTRUCTION (tests of 2026-12-30, T1054-T1094 and the Rule T battery): the entry cannot be tested on it.');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, return_min_inclusive, return_max_inclusive, precedence, associativity, operator_class_id, evidence) VALUES (200049, 200046, 1, NULL, NULL, 'MAT READ A, B', NULL, NULL, NULL, 1, 1, NULL, NULL, NULL, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280265, 'syntax_form', 200049, 200003, '31', NULL);
INSERT INTO syntax_difference (form_id, kind, description, evidence) VALUES (200049, 'EXAMPLE', 'The manual prints a worked example (`MAT READ A, B`) instead of a general form; the rebuilt syntax names the parts of the statement. Same statement, no behaviour differs.', 'INFERRED');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (200071, 200049, 'matrix', 'NONE', NULL, NULL, 'Matrices with a DIM.', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (2000251, 200049, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (2000252, 200049, 2000251, 1, 'KEYWORD', 0, NULL, 200045);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (2000253, 200049, 2000251, 2, 'KEYWORD', 0, NULL, 200013);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, separator, min_occ, max_occ) VALUES (2000254, 200049, 2000251, 3, 'REPEAT', 0, NULL, ',', 1, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000255, 200049, 2000254, 1, 'PARAMETER', 0, NULL, 200071, 200015);
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 200049, id, 'FULL', NULL, 'MANUAL' FROM action WHERE code = 'MAT_READ';
INSERT INTO entry_error (entry_id, form_id, parameter_id, error_code, operation, cause, verified, position, evidence) VALUES (200046, NULL, NULL, 'OUT_OF_DATA', 'ADD', 'No data left.', 0, 1, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280266, 'entry_error', last_insert_rowid(), 200003, NULL, NULL);
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (200046, 200049, 1, 'Read and print a matrix', 'Reads six numbers into a matrix of 2 rows and 3 columns and prints it.', '10 DIM A(2,3)
20 MAT READ A
30 MAT PRINT A
40 DATA 1,2,3,4,5,6
50 END', ' 1             2             3

 4             5             6', 0, 'INFERRED');

-- MAT PRINT (STATEMENT)
INSERT INTO entry (id, layer_id, name, category_id, operation, redefines_id, description, difference_notes, notes, no_errors, usage_mode, evidence) VALUES (200047, 200003, 'MAT PRINT', 1, 'ADD', NULL, 'Prints matrices, one row per line; a list is printed as a column.', NULL, 'The matrices must have a DIM. Their subscript 0 can be used [5]. Eleven MAT statements in [3] pp. 31-34 (from Card BASIC of the 2nd edition). According to Kurtz [9], in the 3rd edition MAT counts from row and column 0, so `CON(3,4)` is 4 × 5; `MAT A = B` is not allowed (write `MAT A = (1)*B`); in MAT PRINT the semicolon packs and the comma uses the zones.', 0, 'PROGRAM', 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280267, 'entry', 200047, 200003, '31', NULL);
INSERT INTO test_limit (id, machine_id, entry_id, ceiling, evidence, reason) VALUES (286041, 200002, 200047, 'MANUAL', 'TESTED', 'DTSS-Win (compiler of February 1965) rejects MAT PRINT with ILLEGAL INSTRUCTION (tests of 2026-12-30, T1054-T1094 and the Rule T battery): the entry cannot be tested on it.');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, return_min_inclusive, return_max_inclusive, precedence, associativity, operator_class_id, evidence) VALUES (200050, 200047, 1, NULL, NULL, 'MAT PRINT A', NULL, NULL, NULL, 1, 1, NULL, NULL, NULL, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280268, 'syntax_form', 200050, 200003, '31', NULL);
INSERT INTO syntax_difference (form_id, kind, description, evidence) VALUES (200050, 'EXAMPLE', 'The manual prints a worked example (`MAT PRINT A`) instead of a general form; the rebuilt syntax names the parts of the statement. Same statement, no behaviour differs.', 'INFERRED');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (200072, 200050, 'matrix', 'NONE', NULL, NULL, 'Matrices; after '';'' a matrix is printed packed.', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (2000256, 200050, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (2000257, 200050, 2000256, 1, 'KEYWORD', 0, NULL, 200045);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (2000258, 200050, 2000256, 2, 'KEYWORD', 0, NULL, 200002);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000259, 200050, 2000256, 3, 'PARAMETER', 0, NULL, 200072, 200015);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, separator, min_occ, max_occ) VALUES (2000260, 200050, 2000256, 4, 'REPEAT', 0, NULL, NULL, 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (2000261, 200050, 2000260, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (2000262, 200050, 2000261, 1, 'CHOICE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (2000263, 200050, 2000262, 1, 'LITERAL', 0, NULL, ',');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (2000264, 200050, 2000262, 2, 'LITERAL', 0, NULL, ';');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000265, 200050, 2000261, 2, 'PARAMETER', 0, NULL, 200072, 200015);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (2000266, 200050, 2000256, 5, 'OPTIONAL', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (2000267, 200050, 2000266, 1, 'CHOICE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (2000268, 200050, 2000267, 1, 'LITERAL', 0, NULL, ',');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (2000269, 200050, 2000267, 2, 'LITERAL', 0, NULL, ';');
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 200050, id, 'FULL', NULL, 'MANUAL' FROM action WHERE code = 'MAT_PRINT';
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (200047, 200050, 1, 'Packed', 'A semicolon after the matrix name prints the elements close together.', '10 DIM A(2,2)
20 MAT A = IDN
30 MAT PRINT A;
40 END', NULL, 0, 'INFERRED');

-- MAT (STATEMENT)
INSERT INTO entry (id, layer_id, name, category_id, operation, redefines_id, description, difference_notes, notes, no_errors, usage_mode, evidence) VALUES (200048, 200003, 'MAT', 1, 'ADD', NULL, 'Matrix arithmetic: sum, difference, product, multiple, zero, ones, identity, transpose, inverse.', NULL, 'The matrices must have a DIM. Their subscript 0 can be used [5]. Eleven MAT statements in [3] pp. 31-34 (from Card BASIC of the 2nd edition). According to Kurtz [9], in the 3rd edition MAT counts from row and column 0, so `CON(3,4)` is 4 × 5; `MAT A = B` is not allowed (write `MAT A = (1)*B`); in MAT PRINT the semicolon packs and the comma uses the zones. One operation per statement. Dimensions can be given in parentheses after ZER, CON and IDN.', 0, 'PROGRAM', 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280269, 'entry', 200048, 200003, '32-34', NULL);
INSERT INTO test_limit (id, machine_id, entry_id, ceiling, evidence, reason) VALUES (286042, 200002, 200048, 'MANUAL', 'TESTED', 'DTSS-Win (compiler of February 1965) rejects the MAT statements with ILLEGAL INSTRUCTION (tests of 2026-12-30, T1054-T1094 and the Rule T battery): the entry cannot be tested on it.');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, return_min_inclusive, return_max_inclusive, precedence, associativity, operator_class_id, evidence) VALUES (200051, 200048, 1, 'Sum', NULL, 'MAT C = A + B', NULL, NULL, NULL, 1, 1, NULL, NULL, NULL, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280270, 'syntax_form', 200051, 200003, '32-34', NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (200073, 200051, 'c', 'NONE', NULL, NULL, 'Matrix that receives the result.', 'MANUAL');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (200074, 200051, 'a', 'NONE', NULL, NULL, 'Matrix used as the first operand.', 'MANUAL');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (200075, 200051, 'b', 'NONE', NULL, NULL, 'Matrix used as the second operand.', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (2000270, 200051, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (2000271, 200051, 2000270, 1, 'KEYWORD', 0, NULL, 200045);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000272, 200051, 2000270, 2, 'PARAMETER', 0, NULL, 200073, 200015);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (2000273, 200051, 2000270, 3, 'KEYWORD', 0, NULL, 200034);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000274, 200051, 2000270, 4, 'PARAMETER', 0, NULL, 200074, 200015);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (2000275, 200051, 2000270, 5, 'KEYWORD', 0, NULL, 200029);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000276, 200051, 2000270, 6, 'PARAMETER', 0, NULL, 200075, 200015);
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 200051, id, 'FULL', NULL, 'MANUAL' FROM action WHERE code = 'MAT_ADD';
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, return_min_inclusive, return_max_inclusive, precedence, associativity, operator_class_id, evidence) VALUES (200052, 200048, 2, 'Difference', NULL, 'MAT C = A - B', NULL, NULL, NULL, 1, 1, NULL, NULL, NULL, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280271, 'syntax_form', 200052, 200003, '32-34', NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (200076, 200052, 'c', 'NONE', NULL, NULL, 'Matrix that receives the result.', 'MANUAL');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (200077, 200052, 'a', 'NONE', NULL, NULL, 'Matrix used as the first operand.', 'MANUAL');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (200078, 200052, 'b', 'NONE', NULL, NULL, 'Matrix used as the second operand.', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (2000277, 200052, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (2000278, 200052, 2000277, 1, 'KEYWORD', 0, NULL, 200045);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000279, 200052, 2000277, 2, 'PARAMETER', 0, NULL, 200076, 200015);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (2000280, 200052, 2000277, 3, 'KEYWORD', 0, NULL, 200034);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000281, 200052, 2000277, 4, 'PARAMETER', 0, NULL, 200077, 200015);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (2000282, 200052, 2000277, 5, 'KEYWORD', 0, NULL, 200030);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000283, 200052, 2000277, 6, 'PARAMETER', 0, NULL, 200078, 200015);
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 200052, id, 'FULL', NULL, 'MANUAL' FROM action WHERE code = 'MAT_SUB';
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, return_min_inclusive, return_max_inclusive, precedence, associativity, operator_class_id, evidence) VALUES (200053, 200048, 3, 'Product', NULL, 'MAT C = A * B', NULL, NULL, NULL, 1, 1, NULL, NULL, NULL, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280272, 'syntax_form', 200053, 200003, '32-34', NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (200079, 200053, 'c', 'NONE', NULL, NULL, 'Matrix that receives the result.', 'MANUAL');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (200080, 200053, 'a', 'NONE', NULL, NULL, 'Matrix used as the first operand.', 'MANUAL');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (200081, 200053, 'b', 'NONE', NULL, NULL, 'Matrix used as the second operand.', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (2000284, 200053, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (2000285, 200053, 2000284, 1, 'KEYWORD', 0, NULL, 200045);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000286, 200053, 2000284, 2, 'PARAMETER', 0, NULL, 200079, 200015);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (2000287, 200053, 2000284, 3, 'KEYWORD', 0, NULL, 200034);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000288, 200053, 2000284, 4, 'PARAMETER', 0, NULL, 200080, 200015);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (2000289, 200053, 2000284, 5, 'KEYWORD', 0, NULL, 200031);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000290, 200053, 2000284, 6, 'PARAMETER', 0, NULL, 200081, 200015);
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 200053, id, 'FULL', NULL, 'MANUAL' FROM action WHERE code = 'MAT_MUL';
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, return_min_inclusive, return_max_inclusive, precedence, associativity, operator_class_id, evidence) VALUES (200054, 200048, 4, 'Multiple', NULL, 'MAT C = (K) * A', NULL, NULL, NULL, 1, 1, NULL, NULL, NULL, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280273, 'syntax_form', 200054, 200003, '32-34', NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (200082, 200054, 'c', 'NONE', NULL, NULL, 'Matrix that receives the result.', 'MANUAL');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (200083, 200054, 'k', 'NONE', NULL, NULL, 'Any formula, in parentheses.', 'MANUAL');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (200084, 200054, 'a', 'NONE', NULL, NULL, 'Matrix used as the first operand.', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (2000291, 200054, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (2000292, 200054, 2000291, 1, 'KEYWORD', 0, NULL, 200045);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000293, 200054, 2000291, 2, 'PARAMETER', 0, NULL, 200082, 200015);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (2000294, 200054, 2000291, 3, 'KEYWORD', 0, NULL, 200034);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (2000295, 200054, 2000291, 4, 'LITERAL', 0, NULL, '(');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000296, 200054, 2000291, 5, 'PARAMETER', 1, NULL, 200083, 200005);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (2000297, 200054, 2000291, 6, 'LITERAL', 1, NULL, ')');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (2000298, 200054, 2000291, 7, 'KEYWORD', 0, NULL, 200031);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000299, 200054, 2000291, 8, 'PARAMETER', 0, NULL, 200084, 200015);
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 200054, id, 'FULL', NULL, 'MANUAL' FROM action WHERE code = 'MAT_SCALAR';
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, return_min_inclusive, return_max_inclusive, precedence, associativity, operator_class_id, evidence) VALUES (200055, 200048, 5, 'Zero matrix', NULL, 'MAT C = ZER(M,N)', NULL, NULL, NULL, 1, 1, NULL, NULL, NULL, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280274, 'syntax_form', 200055, 200003, '32-34', NULL);
INSERT INTO syntax_difference (form_id, kind, description, evidence) VALUES (200055, 'EXAMPLE', 'The manual prints a worked example (`MAT C = ZER(M,N)`) instead of a general form; the rebuilt syntax names the parts of the statement. Same statement, no behaviour differs.', 'INFERRED');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (200085, 200055, 'c', 'NONE', NULL, NULL, 'Matrix that receives the result.', 'MANUAL');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (200086, 200055, 'm', 'NONE', NULL, NULL, 'Rows (a formula).', 'MANUAL');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (200087, 200055, 'n', 'NONE', NULL, NULL, 'Columns (a formula).', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (2000300, 200055, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (2000301, 200055, 2000300, 1, 'KEYWORD', 0, NULL, 200045);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000302, 200055, 2000300, 2, 'PARAMETER', 0, NULL, 200085, 200015);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (2000303, 200055, 2000300, 3, 'KEYWORD', 0, NULL, 200034);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (2000304, 200055, 2000300, 4, 'KEYWORD', 0, NULL, 200046);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (2000305, 200055, 2000300, 5, 'OPTIONAL', 1, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (2000306, 200055, 2000305, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (2000307, 200055, 2000306, 1, 'LITERAL', 1, NULL, '(');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000308, 200055, 2000306, 2, 'PARAMETER', 1, NULL, 200086, 200005);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (2000309, 200055, 2000306, 3, 'OPTIONAL', 1, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (2000310, 200055, 2000309, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (2000311, 200055, 2000310, 1, 'LITERAL', 1, NULL, ',');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000312, 200055, 2000310, 2, 'PARAMETER', 1, NULL, 200087, 200005);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (2000313, 200055, 2000306, 4, 'LITERAL', 1, NULL, ')');
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 200055, id, 'FULL', NULL, 'MANUAL' FROM action WHERE code = 'MAT_ZERO';
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, return_min_inclusive, return_max_inclusive, precedence, associativity, operator_class_id, evidence) VALUES (200056, 200048, 6, 'Ones', NULL, 'MAT C = CON(M,N)', NULL, NULL, NULL, 1, 1, NULL, NULL, NULL, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280275, 'syntax_form', 200056, 200003, '32-34', NULL);
INSERT INTO syntax_difference (form_id, kind, description, evidence) VALUES (200056, 'EXAMPLE', 'The manual prints a worked example (`MAT C = CON(M,N)`) instead of a general form; the rebuilt syntax names the parts of the statement. Same statement, no behaviour differs.', 'INFERRED');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (200088, 200056, 'c', 'NONE', NULL, NULL, 'Matrix that receives the result.', 'MANUAL');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (200089, 200056, 'm', 'NONE', NULL, NULL, 'Rows (a formula).', 'MANUAL');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (200090, 200056, 'n', 'NONE', NULL, NULL, 'Columns (a formula).', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (2000314, 200056, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (2000315, 200056, 2000314, 1, 'KEYWORD', 0, NULL, 200045);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000316, 200056, 2000314, 2, 'PARAMETER', 0, NULL, 200088, 200015);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (2000317, 200056, 2000314, 3, 'KEYWORD', 0, NULL, 200034);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (2000318, 200056, 2000314, 4, 'KEYWORD', 0, NULL, 200047);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (2000319, 200056, 2000314, 5, 'OPTIONAL', 1, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (2000320, 200056, 2000319, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (2000321, 200056, 2000320, 1, 'LITERAL', 1, NULL, '(');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000322, 200056, 2000320, 2, 'PARAMETER', 1, NULL, 200089, 200005);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (2000323, 200056, 2000320, 3, 'OPTIONAL', 1, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (2000324, 200056, 2000323, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (2000325, 200056, 2000324, 1, 'LITERAL', 1, NULL, ',');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000326, 200056, 2000324, 2, 'PARAMETER', 1, NULL, 200090, 200005);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (2000327, 200056, 2000320, 4, 'LITERAL', 1, NULL, ')');
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 200056, id, 'FULL', NULL, 'MANUAL' FROM action WHERE code = 'MAT_ONES';
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, return_min_inclusive, return_max_inclusive, precedence, associativity, operator_class_id, evidence) VALUES (200057, 200048, 7, 'Identity', NULL, 'MAT C = IDN(N)', NULL, NULL, NULL, 1, 1, NULL, NULL, NULL, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280276, 'syntax_form', 200057, 200003, '32-34', NULL);
INSERT INTO syntax_difference (form_id, kind, description, evidence) VALUES (200057, 'EXAMPLE', 'The manual prints a worked example (`MAT C = IDN(N)`) instead of a general form; the rebuilt syntax names the parts of the statement. Same statement, no behaviour differs.', 'INFERRED');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (200091, 200057, 'c', 'NONE', NULL, NULL, 'Matrix that receives the result.', 'MANUAL');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (200092, 200057, 'n', 'NONE', NULL, NULL, 'Order of the square matrix.', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (2000328, 200057, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (2000329, 200057, 2000328, 1, 'KEYWORD', 0, NULL, 200045);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000330, 200057, 2000328, 2, 'PARAMETER', 0, NULL, 200091, 200015);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (2000331, 200057, 2000328, 3, 'KEYWORD', 0, NULL, 200034);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (2000332, 200057, 2000328, 4, 'KEYWORD', 0, NULL, 200048);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (2000333, 200057, 2000328, 5, 'OPTIONAL', 1, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (2000334, 200057, 2000333, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (2000335, 200057, 2000334, 1, 'LITERAL', 1, NULL, '(');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000336, 200057, 2000334, 2, 'PARAMETER', 1, NULL, 200092, 200005);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (2000337, 200057, 2000334, 3, 'LITERAL', 1, NULL, ')');
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 200057, id, 'FULL', NULL, 'MANUAL' FROM action WHERE code = 'MAT_IDENTITY';
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, return_min_inclusive, return_max_inclusive, precedence, associativity, operator_class_id, evidence) VALUES (200058, 200048, 8, 'Transpose', NULL, 'MAT C = TRN(A)', NULL, NULL, NULL, 1, 1, NULL, NULL, NULL, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280277, 'syntax_form', 200058, 200003, '32-34', NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (200093, 200058, 'c', 'NONE', NULL, NULL, 'Matrix that receives the result.', 'MANUAL');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (200094, 200058, 'a', 'NONE', NULL, NULL, 'Matrix to transform.', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (2000338, 200058, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (2000339, 200058, 2000338, 1, 'KEYWORD', 0, NULL, 200045);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000340, 200058, 2000338, 2, 'PARAMETER', 0, NULL, 200093, 200015);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (2000341, 200058, 2000338, 3, 'KEYWORD', 0, NULL, 200034);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (2000342, 200058, 2000338, 4, 'KEYWORD', 0, NULL, 200049);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (2000343, 200058, 2000338, 5, 'LITERAL', 1, NULL, '(');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000344, 200058, 2000338, 6, 'PARAMETER', 1, NULL, 200094, 200015);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (2000345, 200058, 2000338, 7, 'LITERAL', 1, NULL, ')');
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 200058, id, 'FULL', NULL, 'MANUAL' FROM action WHERE code = 'MAT_TRANSPOSE';
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, return_min_inclusive, return_max_inclusive, precedence, associativity, operator_class_id, evidence) VALUES (200059, 200048, 9, 'Inverse', NULL, 'MAT C = INV(A)', NULL, NULL, NULL, 1, 1, NULL, NULL, NULL, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280278, 'syntax_form', 200059, 200003, '32-34', NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (200095, 200059, 'c', 'NONE', NULL, NULL, 'Matrix that receives the result.', 'MANUAL');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (200096, 200059, 'a', 'NONE', NULL, NULL, 'Matrix to transform.', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (2000346, 200059, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (2000347, 200059, 2000346, 1, 'KEYWORD', 0, NULL, 200045);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000348, 200059, 2000346, 2, 'PARAMETER', 0, NULL, 200095, 200015);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (2000349, 200059, 2000346, 3, 'KEYWORD', 0, NULL, 200034);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (2000350, 200059, 2000346, 4, 'KEYWORD', 0, NULL, 200050);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (2000351, 200059, 2000346, 5, 'LITERAL', 1, NULL, '(');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000352, 200059, 2000346, 6, 'PARAMETER', 1, NULL, 200096, 200015);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (2000353, 200059, 2000346, 7, 'LITERAL', 1, NULL, ')');
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 200059, id, 'FULL', NULL, 'MANUAL' FROM action WHERE code = 'MAT_INVERSE';
INSERT INTO entry_error (entry_id, form_id, parameter_id, error_code, operation, cause, verified, position, evidence) VALUES (200048, NULL, NULL, 'DIMENSION_ERROR', 'ADD', 'The dimensions of the matrices do not agree.', 0, 1, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280279, 'entry_error', last_insert_rowid(), 200003, NULL, NULL);
INSERT INTO entry_error (entry_id, form_id, parameter_id, error_code, operation, cause, verified, position, evidence) VALUES (200048, 200059, NULL, 'NEARLY_SINGULAR', 'ADD', 'The matrix has no inverse.', 0, 2, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280280, 'entry_error', last_insert_rowid(), 200003, NULL, NULL);
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (200048, 200053, 1, 'Product', 'Multiplies two 2 by 2 matrices read from DATA and prints the product.', '10 DIM A(2,2), B(2,2), C(2,2)
20 MAT READ A, B
30 MAT C = A * B
40 MAT PRINT C
50 DATA 1,2,3,4, 1,0,0,1
60 END', ' 1             2

 3             4', 0, 'INFERRED');
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (200048, 200059, 2, 'Inverse', 'The inverse of a diagonal matrix has the inverse of each element on the diagonal.', '10 DIM A(2,2), B(2,2)
20 MAT READ A
30 MAT B = INV(A)
40 MAT PRINT B
50 DATA 2,0,0,4
60 END', ' .5            0

 0             .25', 0, 'INFERRED');
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (200048, 200051, 3, 'Sum', 'Adds two 2 by 2 matrices read from the data and prints the sum.', '10 DIM A(2,2), B(2,2), C(2,2)
20 MAT READ A, B
30 MAT C = A + B
40 MAT PRINT C
50 DATA 1,2,3,4,10,20,30,40
60 END', ' 11             22

 33             44', 0, 'INFERRED');
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (200048, 200052, 4, 'Difference', 'Subtracts the first matrix from the second element by element and prints the difference.', '10 DIM A(2,2), B(2,2), C(2,2)
20 MAT READ A, B
30 MAT C = B - A
40 MAT PRINT C
50 DATA 1,2,3,4,10,20,30,40
60 END', ' 9              18

 27             36', 0, 'INFERRED');
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (200048, 200054, 5, 'Multiple', 'Multiplies every element of the matrix by 2 with MAT C = (2) * A.', '10 DIM A(2,2), C(2,2)
20 MAT READ A
30 MAT C = (2) * A
40 MAT PRINT C
50 DATA 1,2,3,4
60 END', ' 2              4

 6              8', 0, 'INFERRED');
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (200048, 200055, 6, 'Zero matrix', 'ZER(2,3) fills a matrix of 2 rows and 3 columns with zeros.', '10 DIM C(2,3)
20 MAT C = ZER(2,3)
30 MAT PRINT C
40 END', ' 0              0              0

 0              0              0', 0, 'INFERRED');
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (200048, 200056, 7, 'Ones', 'CON(2,2) fills a 2 by 2 matrix with ones.', '10 DIM C(2,2)
20 MAT C = CON(2,2)
30 MAT PRINT C
40 END', ' 1              1

 1              1', 0, 'INFERRED');
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (200048, 200057, 8, 'Identity', 'IDN(3) makes the 3 by 3 identity matrix: ones on the diagonal, zeros elsewhere.', '10 DIM C(3,3)
20 MAT C = IDN(3)
30 MAT PRINT C
40 END', ' 1              0              0

 0              1              0

 0              0              1', 0, 'INFERRED');
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (200048, 200058, 9, 'Transpose', 'TRN turns the 2 by 3 matrix into a 3 by 2 one: the rows become columns.', '10 DIM A(2,3), C(3,2)
20 MAT READ A
30 MAT C = TRN(A)
40 MAT PRINT C
50 DATA 1,2,3,4,5,6
60 END', ' 1              4

 2              5

 3              6', 0, 'INFERRED');

-- INT (FUNCTION)
INSERT INTO entry (id, layer_id, name, category_id, operation, redefines_id, description, difference_notes, notes, no_errors, usage_mode, evidence) VALUES (200049, 200003, 'INT', 3, 'REPLACE', 200024, 'Largest integer not greater than the argument.', 'Floor instead of truncation: INT(-2.35) = -3.', '`INT(-2.35)` = -3 [3] p. 25; rounding can now be written `INT(X+.5)` for every X.', 0, 'PROGRAM', 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280281, 'entry', 200049, 200003, '25', NULL);
INSERT INTO test_limit (id, machine_id, entry_id, ceiling, evidence, reason) VALUES (286043, 200002, 200049, 'MANUAL', 'TESTED', 'DTSS-Win (compiler of February 1965) truncates toward zero (INT(-2.5) = -2, tests T154, B09), the 2nd-edition behaviour: the floor of the 3rd edition cannot be tested on it.');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, return_min_inclusive, return_max_inclusive, precedence, associativity, operator_class_id, evidence) VALUES (200060, 200049, 1, NULL, NULL, 'INT(X)', 200002, NULL, NULL, 1, 1, NULL, NULL, NULL, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280282, 'syntax_form', 200060, 200003, '25', NULL);
INSERT INTO syntax_difference (form_id, kind, description, evidence) VALUES (200060, 'NOTATION', 'The manual prints a typical statement (`INT(X)`) instead of a general form: its letters, numbers or words stand for the parts that the rebuilt syntax names. Same statement, another notation; no behaviour differs.', 'INFERRED');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (200097, 200060, 'expr', 'NONE', NULL, NULL, 'Numeric expression the function is applied to.', 'MANUAL');
INSERT INTO form_conversion (form_id, from_standard_type_id, to_standard_type_id, mode, notes, evidence) VALUES (200060, 6, 6, 'FLOOR', 'The result is still a real number.', 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id) SELECT 280283, 'form_conversion', last_insert_rowid(), source_id FROM fact_source WHERE table_name = 'syntax_form' AND row_id = 200060;
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (2000354, 200060, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (2000355, 200060, 2000354, 1, 'KEYWORD', 0, NULL, 200028);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (2000356, 200060, 2000354, 2, 'LITERAL', 1, NULL, '(');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000357, 200060, 2000354, 3, 'PARAMETER', 1, NULL, 200097, 200005);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (2000358, 200060, 2000354, 4, 'LITERAL', 1, NULL, ')');
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 200060, id, 'FULL', NULL, 'MANUAL' FROM action WHERE code = 'MATH_INT';
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (200049, 200060, 1, 'Floor', 'From the 3rd edition INT gives the largest integer not above the number: -2.35 gives -3.', '10 PRINT INT(7.8), INT(-2.35)
20 END', '7            -3', 0, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280284, 'example', last_insert_rowid(), 200003, '25', NULL);

-- - (OPERATOR)
INSERT INTO entry (id, layer_id, name, category_id, operation, redefines_id, description, difference_notes, notes, no_errors, usage_mode, evidence) VALUES (200050, 200003, '-', 4, 'REPLACE', 200027, 'Change of sign and subtraction.', 'The change of sign comes after the power: -X↑2 = -(X↑2).', 'A leading minus is now applied after the power: `-X↑2` is `-(X↑2)`. [5]', 0, 'PROGRAM', 'INFERRED');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280285, 'entry', 200050, 200005, NULL, NULL);
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, return_min_inclusive, return_max_inclusive, precedence, associativity, operator_class_id, evidence) VALUES (200061, 200050, 1, 'Change of sign', NULL, NULL, 200002, NULL, NULL, 1, 1, 2, 'NONE', 9, 'INFERRED');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280286, 'syntax_form', 200061, 200005, NULL, NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (200098, 200061, 'operand', 'NONE', NULL, NULL, 'Operand of a unary operator.', 'INFERRED');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (2000359, 200061, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (2000360, 200061, 2000359, 1, 'KEYWORD', 0, NULL, 200030);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000361, 200061, 2000359, 2, 'PARAMETER', 1, NULL, 200098, 200005);
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 200061, id, 'FULL', NULL, 'INFERRED' FROM action WHERE code = 'OP_NEG';
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, return_min_inclusive, return_max_inclusive, precedence, associativity, operator_class_id, evidence) VALUES (200062, 200050, 2, 'Subtraction', NULL, NULL, 200002, NULL, NULL, 1, 1, 2, 'LEFT', 1, 'INFERRED');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280287, 'syntax_form', 200062, 200005, NULL, NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (200099, 200062, 'left', 'NONE', NULL, NULL, 'Left operand.', 'INFERRED');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (200100, 200062, 'right', 'NONE', NULL, NULL, 'Right operand.', 'INFERRED');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (2000362, 200062, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000363, 200062, 2000362, 1, 'PARAMETER', 0, NULL, 200099, 200005);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (2000364, 200062, 2000362, 2, 'KEYWORD', 0, NULL, 200030);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000365, 200062, 2000362, 3, 'PARAMETER', 0, NULL, 200100, 200005);
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 200062, id, 'FULL', NULL, 'INFERRED' FROM action WHERE code = 'OP_SUB';
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (200050, 200061, 1, 'Minus after the power', 'In the 3rd edition the power comes first: -X↑2 with X = 3 is -9.', '10 LET X = 3
20 PRINT -X↑2
30 END', '-9', 0, 'INFERRED');
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (200050, 200062, 2, 'Subtraction', 'Subtracts 5 from 2 and prints -3, as in the 1st edition.', '10 LET S = 2 - 5
20 PRINT S
30 END', '-3', 0, 'INFERRED');

-- ↑ (OPERATOR)
INSERT INTO entry (id, layer_id, name, category_id, operation, redefines_id, description, difference_notes, notes, no_errors, usage_mode, evidence) VALUES (200051, 200003, '↑', 4, 'REPLACE', 200026, 'Raise to a power.', 'A negative base with an integer exponent gives the right result.', '`(-3)↑3` = -27 [3] p. 37. `A↑B↑C` is `(A↑B)↑C`.', 0, 'PROGRAM', 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280288, 'entry', 200051, 200003, '37', NULL);
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, return_min_inclusive, return_max_inclusive, precedence, associativity, operator_class_id, evidence) VALUES (200063, 200051, 1, NULL, NULL, 'X↑2', 200002, NULL, NULL, 1, 1, 4, 'LEFT', 1, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280289, 'syntax_form', 200063, 200003, '37', NULL);
INSERT INTO syntax_difference (form_id, kind, description, evidence) VALUES (200063, 'EXAMPLE', 'The manual prints a worked example (`X↑2`) instead of a general form; the rebuilt syntax names the parts of the statement. Same statement, no behaviour differs.', 'INFERRED');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (200101, 200063, 'left', 'NONE', NULL, NULL, 'Base: negative only with an integer exponent; otherwise its absolute value is used, with a message.', 'MANUAL');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (200102, 200063, 'right', 'NONE', NULL, NULL, 'Right operand.', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (2000366, 200063, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000367, 200063, 2000366, 1, 'PARAMETER', 0, NULL, 200101, 200005);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (2000368, 200063, 2000366, 2, 'KEYWORD', 0, NULL, 200033);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000369, 200063, 2000366, 3, 'PARAMETER', 0, NULL, 200102, 200005);
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 200063, id, 'FULL', NULL, 'MANUAL' FROM action WHERE code = 'OP_POWER';
INSERT INTO entry_error (entry_id, form_id, parameter_id, error_code, operation, cause, verified, position, evidence) VALUES (200051, NULL, NULL, 'ZERO_NEGATIVE_POWER', 'ADD', '0 raised to a negative power.', 0, 1, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280290, 'entry_error', last_insert_rowid(), 200003, NULL, NULL);
INSERT INTO entry_error (entry_id, form_id, parameter_id, error_code, operation, cause, verified, position, evidence) VALUES (200051, NULL, NULL, 'ABS_RAISED_TO_POWER', 'ADD', 'A negative base with a non-integer exponent.', 0, 2, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280291, 'entry_error', last_insert_rowid(), 200003, NULL, NULL);
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (200051, 200063, 1, 'Negative base, integer exponent', 'A negative base with an integer exponent keeps the sign: (-3)↑3 is -27.', '10 PRINT (-3)↑3
20 END', '-27', 0, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280292, 'example', last_insert_rowid(), 200003, '37', NULL);

-- / (OPERATOR)
INSERT INTO entry (id, layer_id, name, category_id, operation, redefines_id, description, difference_notes, notes, no_errors, usage_mode, evidence) VALUES (200052, 200003, '/', 4, 'REPLACE', 200029, 'Division.', 'Division by zero gives a message and the largest number.', '`A/B/C` is `(A/B)/C`. Division by zero prints DIVISION BY ZERO and goes on with the largest number [3] p. 36.', 0, 'PROGRAM', 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280293, 'entry', 200052, 200003, '36', NULL);
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, return_min_inclusive, return_max_inclusive, precedence, associativity, operator_class_id, evidence) VALUES (200064, 200052, 1, NULL, NULL, NULL, 200002, NULL, NULL, 1, 1, 3, 'LEFT', 1, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280294, 'syntax_form', 200064, 200003, '36', NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (200103, 200064, 'left', 'NONE', NULL, NULL, 'Left operand.', 'MANUAL');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (200104, 200064, 'right', 'NONE', NULL, NULL, 'Right operand.', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (2000370, 200064, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000371, 200064, 2000370, 1, 'PARAMETER', 0, NULL, 200103, 200005);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (2000372, 200064, 2000370, 2, 'KEYWORD', 0, NULL, 200032);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000373, 200064, 2000370, 3, 'PARAMETER', 0, NULL, 200104, 200005);
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 200064, id, 'FULL', NULL, 'MANUAL' FROM action WHERE code = 'OP_DIV';
INSERT INTO entry_error (entry_id, form_id, parameter_id, error_code, operation, cause, verified, position, evidence) VALUES (200052, NULL, NULL, 'DIVISION_BY_ZERO', 'ADD', 'The divisor is 0: the program goes on with the largest number.', 0, 1, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280295, 'entry_error', last_insert_rowid(), 200003, NULL, NULL);
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (200052, 200064, 1, 'Division by zero', 'Then the largest number is printed.', '10 PRINT 1/0
20 END', 'DIVISION BY ZERO IN 10', 0, 'INFERRED');

-- SQR (FUNCTION)
INSERT INTO entry (id, layer_id, name, category_id, operation, redefines_id, description, difference_notes, notes, no_errors, usage_mode, evidence) VALUES (200053, 200003, 'SQR', 3, 'REPLACE', 200021, 'Square root of the absolute value of the argument.', 'A negative argument gives a message.', 'The root of the absolute value is used, with the message SQUARE ROOT OF A NEGATIVE NUMBER [3] p. 37.', 0, 'PROGRAM', 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280296, 'entry', 200053, 200003, '25', NULL);
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, return_min_inclusive, return_max_inclusive, precedence, associativity, operator_class_id, evidence) VALUES (200065, 200053, 1, NULL, NULL, 'SQR(A)', 200002, 0, NULL, 1, 1, NULL, NULL, NULL, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280297, 'syntax_form', 200065, 200003, '25', NULL);
INSERT INTO syntax_difference (form_id, kind, description, evidence) VALUES (200065, 'NOTATION', 'The manual prints a typical statement (`SQR(A)`) instead of a general form: its letters, numbers or words stand for the parts that the rebuilt syntax names. Same statement, another notation; no behaviour differs.', 'INFERRED');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (200105, 200065, 'expr', 'NONE', NULL, NULL, 'Numeric expression the function is applied to.', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (2000374, 200065, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (2000375, 200065, 2000374, 1, 'KEYWORD', 0, NULL, 200025);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (2000376, 200065, 2000374, 2, 'LITERAL', 1, NULL, '(');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000377, 200065, 2000374, 3, 'PARAMETER', 1, NULL, 200105, 200005);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (2000378, 200065, 2000374, 4, 'LITERAL', 1, NULL, ')');
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 200065, id, 'FULL', NULL, 'MANUAL' FROM action WHERE code = 'MATH_SQR';
INSERT INTO entry_error (entry_id, form_id, parameter_id, error_code, operation, cause, verified, position, evidence) VALUES (200053, NULL, NULL, 'SQR_NEGATIVE', 'ADD', 'The argument is negative: the root of its absolute value is used.', 0, 1, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280298, 'entry_error', last_insert_rowid(), 200003, NULL, NULL);
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (200053, 200065, 1, 'Root of a negative number', 'The square root of -4 uses the absolute value: DTSS-Win prints SQUARE ROOT OF NEGATIVE NUMBER IN 10 and then 2.', '10 PRINT SQR(-4)
20 END', 'SQUARE ROOT OF NEGATIVE NUMBER IN 10
2', 0, 'INFERRED');
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (200053, 200065, 2, 'Table of square roots', 'Prints the square root of the numbers from 0 to 10.', '10 FOR X = 0 TO 10
20 PRINT X, SQR(X)
30 NEXT X
40 END', ' 0              0
 1              1
 2              1.41421
 3              1.73205
 4              2
 5              2.23607
 6              2.44949
 7              2.64575
 8              2.82843
 9              3
 10             3.16228', 0, 'TESTED');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280299, 'example', last_insert_rowid(), 200008, 'BASSQR', NULL);

-- LOG (FUNCTION)
INSERT INTO entry (id, layer_id, name, category_id, operation, redefines_id, description, difference_notes, notes, no_errors, usage_mode, evidence) VALUES (200054, 200003, 'LOG', 3, 'REPLACE', 200020, 'Natural logarithm.', 'A negative or zero argument gives a message.', 'The logarithm of the absolute value is used, with the message LOG OF NEGATIVE NUMBER; LOG(0) gives LOG OF ZERO [3] p. 37.', 0, 'PROGRAM', 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280300, 'entry', 200054, 200003, '25', NULL);
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, return_min_inclusive, return_max_inclusive, precedence, associativity, operator_class_id, evidence) VALUES (200066, 200054, 1, NULL, NULL, 'LOG(A)', 200002, NULL, NULL, 1, 1, NULL, NULL, NULL, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280301, 'syntax_form', 200066, 200003, '25', NULL);
INSERT INTO syntax_difference (form_id, kind, description, evidence) VALUES (200066, 'NOTATION', 'The manual prints a typical statement (`LOG(A)`) instead of a general form: its letters, numbers or words stand for the parts that the rebuilt syntax names. Same statement, another notation; no behaviour differs.', 'INFERRED');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (200106, 200066, 'expr', 'NONE', NULL, NULL, 'Numeric expression the function is applied to.', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (2000379, 200066, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (2000380, 200066, 2000379, 1, 'KEYWORD', 0, NULL, 200024);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (2000381, 200066, 2000379, 2, 'LITERAL', 1, NULL, '(');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000382, 200066, 2000379, 3, 'PARAMETER', 1, NULL, 200106, 200005);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (2000383, 200066, 2000379, 4, 'LITERAL', 1, NULL, ')');
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 200066, id, 'FULL', NULL, 'MANUAL' FROM action WHERE code = 'MATH_LN';
INSERT INTO entry_error (entry_id, form_id, parameter_id, error_code, operation, cause, verified, position, evidence) VALUES (200054, NULL, NULL, 'LOG_NEGATIVE', 'ADD', 'The argument is negative: the logarithm of its absolute value is used.', 0, 1, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280302, 'entry_error', last_insert_rowid(), 200003, NULL, NULL);
INSERT INTO entry_error (entry_id, form_id, parameter_id, error_code, operation, cause, verified, position, evidence) VALUES (200054, NULL, NULL, 'LOG_ZERO', 'ADD', 'The argument is 0.', 0, 2, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280303, 'entry_error', last_insert_rowid(), 200003, NULL, NULL);
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (200054, 200066, 1, 'Average of 100 logarithms', 'Averages the common logarithms of the integers 1 to 100 with a DEF function; the result is 1.5797.', '10 PRINT "AVERAGE OF 100 LOGS"
20 LET S = 0
30 FOR N = 1 TO 100
40 LET S = S + FNL(N)
50 NEXT N
60 LET S = S/100
70 PRINT S
80 DEF FNL(Z) = LOG(Z)/LOG(10)
99 END', 'AVERAGE OF 100 LOGS
1.5797', 0, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280304, 'example', last_insert_rowid(), 200003, '21', NULL);
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (200054, 200066, 2, 'Logarithm of a negative number', 'The logarithm of the absolute value is printed and the program goes on.', '10 PRINT LOG(-1)
20 END', 'LOG OF NEGATIVE NUMBER IN 10
 0', 0, 'INFERRED');

-- EXP (FUNCTION)
INSERT INTO entry (id, layer_id, name, category_id, operation, redefines_id, description, difference_notes, notes, no_errors, usage_mode, evidence) VALUES (200055, 200003, 'EXP', 3, 'REPLACE', 200019, 'e raised to the argument.', 'A result too large gives a message.', 'EXP TOO LARGE when the result is out of range [3] p. 37.', 0, 'PROGRAM', 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280305, 'entry', 200055, 200003, '25', NULL);
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, return_min_inclusive, return_max_inclusive, precedence, associativity, operator_class_id, evidence) VALUES (200067, 200055, 1, NULL, NULL, 'EXP(A)', 200002, 0, NULL, 1, 1, NULL, NULL, NULL, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280306, 'syntax_form', 200067, 200003, '25', NULL);
INSERT INTO syntax_difference (form_id, kind, description, evidence) VALUES (200067, 'NOTATION', 'The manual prints a typical statement (`EXP(A)`) instead of a general form: its letters, numbers or words stand for the parts that the rebuilt syntax names. Same statement, another notation; no behaviour differs.', 'INFERRED');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (200107, 200067, 'expr', 'NONE', NULL, NULL, 'Numeric expression the function is applied to.', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (2000384, 200067, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (2000385, 200067, 2000384, 1, 'KEYWORD', 0, NULL, 200023);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (2000386, 200067, 2000384, 2, 'LITERAL', 1, NULL, '(');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000387, 200067, 2000384, 3, 'PARAMETER', 1, NULL, 200107, 200005);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (2000388, 200067, 2000384, 4, 'LITERAL', 1, NULL, ')');
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 200067, id, 'FULL', NULL, 'MANUAL' FROM action WHERE code = 'MATH_EXP';
INSERT INTO entry_error (entry_id, form_id, parameter_id, error_code, operation, cause, verified, position, evidence) VALUES (200055, NULL, NULL, 'EXP_TOO_LARGE', 'ADD', 'The result is out of range.', 0, 1, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280307, 'entry_error', last_insert_rowid(), 200003, NULL, NULL);
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (200055, 200067, 1, 'The number e', 'EXP(1) is the number e, 2.71828.', '10 PRINT EXP(1)
20 END', '2.71828', 0, 'INFERRED');
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (200055, 200067, 2, 'Table of exponentials', 'Prints EXP(X) for X from -1 to 1 in steps of .5.', '10 FOR X = -1 TO 1 STEP .5
20 PRINT X, EXP(X)
30 NEXT X
40 END', '-1              .367879
-.5             .606531
 0              1
 .5             1.64872
 1              2.71828', 0, 'TESTED');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280308, 'example', last_insert_rowid(), 200008, 'BASEXP', NULL);

-- READ (STATEMENT)
INSERT INTO entry (id, layer_id, name, category_id, operation, redefines_id, description, difference_notes, notes, no_errors, usage_mode, evidence) VALUES (200056, 200003, 'READ', 1, 'REPLACE', 200009, 'Gives the variables the next numbers of the DATA statements.', 'Running out of data prints OUT OF DATA.', 'When there is no data left the program stops with the message OUT OF DATA [3] p. 36 (which can be a normal end).', 0, 'PROGRAM', 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280309, 'entry', 200056, 200003, '19', NULL);
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, return_min_inclusive, return_max_inclusive, precedence, associativity, operator_class_id, evidence) VALUES (200068, 200056, 1, NULL, NULL, 'READ A, B, C', NULL, NULL, NULL, 1, 1, NULL, NULL, NULL, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280310, 'syntax_form', 200068, 200003, '19', NULL);
INSERT INTO syntax_difference (form_id, kind, description, evidence) VALUES (200068, 'EXAMPLE', 'The manual prints a worked example (`READ A, B, C`) instead of a general form; the rebuilt syntax names the parts of the statement. Same statement, no behaviour differs.', 'INFERRED');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (200108, 200068, 'variable', 'NONE', NULL, NULL, 'Variable that receives the next DATA value.', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (2000389, 200068, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (2000390, 200068, 2000389, 1, 'KEYWORD', 0, NULL, 200013);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, separator, min_occ, max_occ) VALUES (2000391, 200068, 2000389, 2, 'REPEAT', 0, NULL, ',', 1, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000392, 200068, 2000391, 1, 'PARAMETER', 0, NULL, 200108, 200011);
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 200068, id, 'FULL', NULL, 'MANUAL' FROM action WHERE code = 'DATA_READ';
INSERT INTO entry_error (entry_id, form_id, parameter_id, error_code, operation, cause, verified, position, evidence) VALUES (200056, NULL, NULL, 'OUT_OF_DATA', 'ADD', 'No data left: the program stops.', 0, 1, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280311, 'entry_error', last_insert_rowid(), 200003, NULL, NULL);
INSERT INTO entry_error (entry_id, form_id, parameter_id, error_code, operation, cause, verified, position, evidence) VALUES (200056, NULL, NULL, 'NO_DATA', 'ADD', 'The program has no DATA statement.', 0, 2, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280312, 'entry_error', last_insert_rowid(), 200003, NULL, NULL);
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (200056, 200068, 1, 'Out of data', 'The program stops: AFTER is not printed. Checked on DTSS-Win (compiler of February 1965), with the same lines numbered 50-90.', '10 READ A
20 PRINT A
30 READ B
40 PRINT "AFTER"
50 DATA 5
99 END', '5

OUT OF DATA IN 30', 0, 'INFERRED');

-- GOSUB (STATEMENT)
INSERT INTO entry (id, layer_id, name, category_id, operation, redefines_id, description, difference_notes, notes, no_errors, usage_mode, evidence) VALUES (200057, 200003, 'GOSUB', 1, 'REPLACE', 200011, 'Calls a subroutine: RETURN goes back to the statement after the GOSUB.', 'Subroutines can call other subroutines.', 'GOSUB can be nested; the depth limit is not given (GOSUB NESTED TOO DEEPLY). A subroutine should be left only with RETURN [3] p. 28.', 0, 'PROGRAM', 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280313, 'entry', 200057, 200003, '28', NULL);
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, return_min_inclusive, return_max_inclusive, precedence, associativity, operator_class_id, evidence) VALUES (200069, 200057, 1, NULL, NULL, 'GOSUB N', NULL, NULL, NULL, 1, 1, NULL, NULL, NULL, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280314, 'syntax_form', 200069, 200003, '28', NULL);
INSERT INTO syntax_difference (form_id, kind, description, evidence) VALUES (200069, 'NOTATION', 'The manual prints a typical statement (`GOSUB N`) instead of a general form: its letters, numbers or words stand for the parts that the rebuilt syntax names. Same statement, another notation; no behaviour differs.', 'INFERRED');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (200109, 200069, 'line', 'NONE', 'UNDEFINED_NUMBER', 'ERROR', 'Target line number.', 'MANUAL');
INSERT INTO parameter_limit (parameter_id, minimum, maximum, notes, min_inclusive, max_inclusive, evidence) VALUES (200109, 1, 99999, NULL, 1, 1, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id) SELECT 280315, 'parameter_limit', last_insert_rowid(), source_id FROM fact_source WHERE table_name = 'syntax_form' AND row_id = 200069;
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (2000393, 200069, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (2000394, 200069, 2000393, 1, 'KEYWORD', 0, NULL, 200015);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000395, 200069, 2000393, 2, 'PARAMETER', 0, NULL, 200109, 200002);
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 200069, id, 'FULL', NULL, 'MANUAL' FROM action WHERE code = 'FLOW_GOSUB';
INSERT INTO entry_error (entry_id, form_id, parameter_id, error_code, operation, cause, verified, position, evidence) VALUES (200057, NULL, NULL, 'GOSUB_TOO_DEEP', 'ADD', 'Too many nested GOSUB.', 0, 1, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280316, 'entry_error', last_insert_rowid(), 200003, NULL, NULL);
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (200057, 200069, 1, 'Nested subroutines', 'One subroutine calls another; the program prints DEEP.', '10 GOSUB 100
20 STOP
100 GOSUB 200
110 RETURN
200 PRINT "DEEP"
210 RETURN
999 END', 'DEEP', 0, 'INFERRED');
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (200057, 200069, 2, 'Nested subroutines, checked', 'The outer subroutine calls the inner one; each prints a line and the returns go back in order to the main program.', '10 GOSUB 100
20 PRINT "BACK IN MAIN"
30 STOP
100 PRINT "OUTER"
110 GOSUB 200
120 PRINT "BACK IN OUTER"
130 RETURN
200 PRINT "INNER"
210 RETURN
220 END', 'OUTER
INNER
BACK IN OUTER
BACK IN MAIN', 0, 'INFERRED');
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (200057, 200069, 3, 'A recursive subroutine', 'The compiler runs a subroutine that calls itself, counting down 3, 2, 1.', '10 LET N = 3
20 GOSUB 100
30 PRINT "DONE"
40 STOP
100 PRINT N;
110 LET N = N - 1
120 IF N = 0 THEN 140
130 GOSUB 100
140 RETURN
150 END', ' 3     2     1    DONE', 0, 'INFERRED');
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (200057, 200069, 4, 'Depth of GOSUB', 'A subroutine that calls itself without end stops with an error after 161 levels; only the start of the output is shown.', '10 LET N = 0
20 GOSUB 100
30 STOP
100 LET N = N + 1
110 PRINT N;
120 GOSUB 100
130 RETURN
140 END', ' 1     2     3     4     5     6     7     8     9     10    11
...
 155   156   157   158   159   160   161
GOSUBS NESTED TOO DEEPLY IN  120', 0, 'INFERRED');

-- RETURN (STATEMENT)
INSERT INTO entry (id, layer_id, name, category_id, operation, redefines_id, description, difference_notes, notes, no_errors, usage_mode, evidence) VALUES (200058, 200003, 'RETURN', 1, 'REPLACE', 200012, 'Goes back to the statement after the last GOSUB.', 'The error is now RETURN BEFORE GOSUB, at run time.', NULL, 0, 'PROGRAM', 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280317, 'entry', 200058, 200003, '28', NULL);
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, return_min_inclusive, return_max_inclusive, precedence, associativity, operator_class_id, evidence) VALUES (200070, 200058, 1, NULL, NULL, 'RETURN', NULL, NULL, NULL, 1, 1, NULL, NULL, NULL, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280318, 'syntax_form', 200070, 200003, '28', NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (2000396, 200070, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (2000397, 200070, 2000396, 1, 'KEYWORD', 0, NULL, 200016);
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 200070, id, 'FULL', NULL, 'MANUAL' FROM action WHERE code = 'FLOW_RETURN';
INSERT INTO entry_error (entry_id, form_id, parameter_id, error_code, operation, cause, verified, position, evidence) VALUES (200058, NULL, NULL, 'RETURN_BEFORE_GOSUB', 'ADD', 'RETURN with no GOSUB to go back to.', 0, 1, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280319, 'entry_error', last_insert_rowid(), 200003, NULL, NULL);
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (200058, 200070, 1, 'Two calls', 'The same subroutine is called twice; each RETURN goes back to the line after its own GOSUB.', '10 GOSUB 100
20 GOSUB 100
30 GO TO 999
100 PRINT "HELLO"
110 RETURN
999 END', 'HELLO
HELLO', 0, 'INFERRED');
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (200058, 200070, 2, 'GCD of three numbers', 'The same subroutine called twice: GCD 30, then 1.', '10 PRINT "A", "B", "C", "GCD"
20 READ A, B, C
30 LET X = A
40 LET Y = B
50 GOSUB 200
60 LET X = G
70 LET Y = C
80 GOSUB 200
90 PRINT A, B, C, G
100 GOTO 20
110 DATA 60, 90, 120
120 DATA 38456, 64872, 98765
200 LET Q = INT(X/Y)
210 LET R = X - Q*Y
220 IF R = 0 THEN 300
230 LET X = Y
240 LET Y = R
250 GOTO 200
300 LET G = Y
310 RETURN
999 END', 'A              B              C              GCD
 60             90             120            30
 38456          64872          98765          1

OUT OF DATA IN  20', 0, 'TESTED');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280320, 'example', last_insert_rowid(), 200008, 'LIB/GCD3NO', NULL);

-- PRINT (STATEMENT)
INSERT INTO entry (id, layer_id, name, category_id, operation, redefines_id, description, difference_notes, notes, no_errors, usage_mode, evidence) VALUES (200059, 200003, 'PRINT', 1, 'REPLACE', 200042, 'Types the values of formulas and labels on a line.', 'Packed zones of 6, 9 or 12 characters.', ''';'' gives packed zones of 6, 9 or 12 characters; a final comma or semicolon keeps the line open [3] pp. 23-24.', 0, 'PROGRAM', 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280321, 'entry', 200059, 200003, '23-24', NULL);
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, return_min_inclusive, return_max_inclusive, precedence, associativity, operator_class_id, evidence) VALUES (200071, 200059, 1, 'Items', ''','' moves to the next zone of 15 characters (after the fifth, to the next line); '';'' moves to the next multiple of three characters, at least six per number. A PRINT ending with a comma or semicolon does not end the line; PRINT alone skips a line.', 'PRINT', NULL, NULL, NULL, 1, 1, NULL, NULL, NULL, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280322, 'syntax_form', 200071, 200003, '23-24', NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (200110, 200071, 'item', 'NONE', NULL, NULL, 'Value or text to print; repeatable.', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (2000398, 200071, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (2000399, 200071, 2000398, 1, 'KEYWORD', 0, NULL, 200002);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (2000400, 200071, 2000398, 2, 'OPTIONAL', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (2000401, 200071, 2000400, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (2000402, 200071, 2000401, 1, 'CHOICE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000403, 200071, 2000402, 1, 'PARAMETER', 0, NULL, 200110, 200003);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000404, 200071, 2000402, 2, 'PARAMETER', 0, NULL, 200110, 200005);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, separator, min_occ, max_occ) VALUES (2000405, 200071, 2000401, 2, 'REPEAT', 0, NULL, NULL, 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (2000406, 200071, 2000405, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (2000407, 200071, 2000406, 1, 'CHOICE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (2000408, 200071, 2000407, 1, 'LITERAL', 0, NULL, ',');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (2000409, 200071, 2000407, 2, 'LITERAL', 0, NULL, ';');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (2000410, 200071, 2000406, 2, 'CHOICE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000411, 200071, 2000410, 1, 'PARAMETER', 0, NULL, 200110, 200003);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000412, 200071, 2000410, 2, 'PARAMETER', 0, NULL, 200110, 200005);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (2000413, 200071, 2000401, 3, 'OPTIONAL', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (2000414, 200071, 2000413, 1, 'CHOICE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (2000415, 200071, 2000414, 1, 'LITERAL', 0, NULL, ',');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (2000416, 200071, 2000414, 2, 'LITERAL', 0, NULL, ';');
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 200071, id, 'FULL', NULL, 'MANUAL' FROM action WHERE code = 'IO_PRINT';
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, return_min_inclusive, return_max_inclusive, precedence, associativity, operator_class_id, evidence) VALUES (200072, 200059, 2, 'Label and value', 'The separator is optional between a literal string and an expression, and DTSS-Win also accepts two literals with none: `PRINT "A" "B"` prints AB (T671); `PRINT "A"+1` prints A 1 (T681).', 'PRINT "TEXT" X', NULL, NULL, NULL, 1, 1, NULL, NULL, NULL, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280323, 'syntax_form', 200072, 200003, '23-24', NULL);
INSERT INTO syntax_difference (form_id, kind, description, evidence) VALUES (200072, 'EXAMPLE', 'The manual prints a worked example (`PRINT "TEXT" X`) instead of a general form; the rebuilt syntax names the parts of the statement. Same statement, no behaviour differs.', 'INFERRED');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (200111, 200072, 'text', 'NONE', NULL, NULL, 'Literal string printed before the value.', 'MANUAL');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (200112, 200072, 'item', 'NONE', NULL, NULL, 'Value or text to print; repeatable.', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (2000417, 200072, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (2000418, 200072, 2000417, 1, 'KEYWORD', 0, NULL, 200002);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000419, 200072, 2000417, 2, 'PARAMETER', 0, NULL, 200111, 200003);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000420, 200072, 2000417, 3, 'PARAMETER', 0, NULL, 200112, 200005);
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 200072, id, 'FULL', NULL, 'MANUAL' FROM action WHERE code = 'IO_PRINT';
INSERT INTO entry_error (entry_id, form_id, parameter_id, error_code, operation, cause, verified, position, evidence) VALUES (200059, NULL, NULL, 'INCORRECT_FORMAT', 'ADD', 'The statement is not written in its form (compiler listing [7]).', 0, 2, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280324, 'entry_error', last_insert_rowid(), 200003, NULL, NULL);
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (200059, 200071, 1, 'Zones and packed output', 'Comma: zones of 15; semicolon: multiples of 3.', '10 PRINT 1, 2, 3
20 PRINT 1; 2; 3
30 END', ' 1             2             3
 1    2    3', 0, 'INFERRED');
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (200059, 200071, 2, 'Element 0 of a list', 'Subscripts start at 0 from the 2nd edition.', '10 DIM A(5)
20 LET A(0) = 1
30 PRINT A(0)
40 END', '1', 0, 'INFERRED');
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (200059, 200071, 3, 'Semicolon', 'A semicolon prints the two values close together.', '10 PRINT 2; 3
20 END', ' 2     3', 0, 'TESTED');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280325, 'example', last_insert_rowid(), 200008, 'BASSEM', NULL);
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (200059, 200071, 4, 'Plot of the normal curve', 'Plots the normal curve with one asterisk for each value of X, using a function defined by DEF.', '100 REM PLOT A NORMAL DISTRIBUTION CURVE
110
120 DEF FNN(X) = EXP(-(X↑2/2))/SQR(2*3.14159265)
130
140 FOR X = -2 TO 2 STEP .1
150 LET Y = FNN(X)
160 LET Y = INT(100*Y)
170 FOR Z = 1 TO Y
180 PRINT " ";
190 NEXT Z
200 PRINT "*"
210 NEXT X
220 END', '     *
      *
       *
         *
           *
            *
              *
                 *
                   *
                     *
                        *
                          *
                            *
                               *
                                 *
                                   *
                                    *
                                      *
                                       *
                                       *
                                       *
                                       *
                                       *
                                      *
                                    *
                                   *
                                 *
                               *
                            *
                          *
                        *
                     *
                   *
                 *
              *
            *
           *
         *
       *
      *', 0, 'TESTED');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280326, 'example', last_insert_rowid(), 200008, 'LIB/NORMAL', NULL);
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (200059, 200072, 5, 'Label and value', 'A label followed directly by a variable needs no separator.', '10 LET T = 7
20 PRINT "TOTAL =" T
30 END', 'TOTAL = 7', 0, 'INFERRED');

-- DATA (STATEMENT)
INSERT INTO entry (id, layer_id, name, category_id, operation, redefines_id, description, difference_notes, notes, no_errors, usage_mode, evidence) VALUES (200060, 200003, 'DATA', 1, 'REPLACE', 200040, 'Numbers for READ, taken in the order of the DATA statements.', 'Up to 1280 numbers.', 'Never executed: it can be anywhere. Up to 1280 numbers in all [3] p. 38.', 0, 'PROGRAM', 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280327, 'entry', 200060, 200003, '20', NULL);
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, return_min_inclusive, return_max_inclusive, precedence, associativity, operator_class_id, evidence) VALUES (200073, 200060, 1, NULL, NULL, 'DATA 1, 2, 3', NULL, NULL, NULL, 1, 1, NULL, NULL, NULL, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280328, 'syntax_form', 200073, 200003, '20', NULL);
INSERT INTO syntax_difference (form_id, kind, description, evidence) VALUES (200073, 'EXAMPLE', 'The manual prints a worked example (`DATA 1, 2, 3`) instead of a general form; the rebuilt syntax names the parts of the statement. Same statement, no behaviour differs.', 'INFERRED');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (200113, 200073, 'value', 'NONE', NULL, NULL, 'Constant stored for READ.', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (2000421, 200073, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (2000422, 200073, 2000421, 1, 'KEYWORD', 0, NULL, 200014);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, separator, min_occ, max_occ) VALUES (2000423, 200073, 2000421, 2, 'REPEAT', 0, NULL, ',', 1, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000424, 200073, 2000423, 1, 'PARAMETER', 0, NULL, 200113, 200001);
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 200073, id, 'FULL', NULL, 'MANUAL' FROM action WHERE code = 'DATA_DEFINE';
INSERT INTO entry_error (entry_id, form_id, parameter_id, error_code, operation, cause, verified, position, evidence) VALUES (200060, NULL, NULL, 'TOO_MUCH_DATA', 'ADD', 'More numbers than the limit (200 in [1] p. 14).', 0, 1, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280329, 'entry_error', last_insert_rowid(), 200003, NULL, NULL);
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (200060, 200073, 1, 'Order of the data', 'A = 1, B = 2, C = 3, D1 = 4, ..., D4 = 7.', '10 READ A, B, C
20 READ D1, D2, D3, D4
30 PRINT A, D4
80 DATA 1, 2, 3, 4, 5, 6
90 DATA 7, 8, 9, 10
99 END', '1             7', 0, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280330, 'example', last_insert_rowid(), 200001, '14', NULL);
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (200060, 200073, 2, 'Life of a mortgage', 'DATA lines interleaved with REM lines; the typing slip COMOPUTER is in the original. The run prints 291 lines (to 1988): only the first and last lines are shown, the dots stand for the rest.', '1 REM MORTGAGE COMOPUTER
2 REM YEARLY INTEREST RATE
10 DATA 0.05
15 REM INITIAL PRINCIPAL
20 DATA 28500
25 REM MONTHLY PAYMENT
30 DATA 170
35 REM STARTING MONTH AND YEAR
40 DATA 1, 1964
50 READ I, P, P1, M, Y
60 LET R = 1 + I/12
70 PRINT "YEAR", "PRINCIPAL"
80 PRINT Y, P
90 LET P = P*R - P1
100 IF P >= 0 THEN 120
110 LET P = 0
120 LET M = M + 1
130 IF M > 12 THEN 160
140 PRINT "       ",
150 GO TO 190
160 LET M = 1
170 LET Y = Y + 1
180 PRINT Y,
190 PRINT INT(P)
200 IF P > 0 THEN 90
210 END', 'YEAR           PRINCIPAL
 1964           28500
                28448
                28397
                28345
                28293
                28241
                28189
                28136
                28083
                28030
                27977
                27924
 1965           27870
...
                736
                569
                401
                233
 1988           64
                0', 0, 'TESTED');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280331, 'example', last_insert_rowid(), 200008, 'LIB/MORT', NULL);

INSERT INTO reference (entry_id, related_entry_id, kind) VALUES (200056, 200044, 'SEE_ALSO');
INSERT INTO reference (entry_id, related_entry_id, kind) VALUES (200043, 200056, 'SEE_ALSO');
INSERT INTO reference (entry_id, related_entry_id, kind) VALUES (200046, 200048, 'SEE_ALSO');
INSERT INTO reference (entry_id, related_entry_id, kind) VALUES (200047, 200048, 'SEE_ALSO');
INSERT INTO reference (entry_id, related_entry_id, kind) VALUES (200045, 200022, 'SEE_ALSO');
INSERT INTO block_structure (id, layer_id, code, name, kind_id, operation, redefines_id, evidence) SELECT 208004, 200003, 'GOSUB_RETURN', 'GOSUB...RETURN subroutine call', id, 'REPLACE', 208002, 'MANUAL' FROM control_structure_kind WHERE code = 'GOSUB';
INSERT INTO block_structure_part (id, structure_id, position, role, entry_id, form_id, evidence) VALUES (208107, 208004, 1, 'OPEN', 200057, NULL, 'MANUAL');
INSERT INTO block_structure_part (id, structure_id, position, role, entry_id, form_id, evidence) VALUES (208108, 208004, 2, 'CLOSE', 200058, NULL, 'MANUAL');
INSERT INTO open_question (layer_id, position, question) VALUES (200003, 1, 'The 3rd edition is built from the GE manual of January 1967 and from Wikipedia: check it against the Dartmouth 3rd edition manual (1 January 1966) if it can be found. SGN, the unary minus after the power and INT as floor are now confirmed by Kurtz [9].');

-- ================= layer DARTMOUTH_4ED_layer
INSERT INTO control_structure (id, layer_id, kind_id, storage, location, frame_size, depth_limit, max_depth, overflow_error, underflow_error, description, evidence, operation, redefines_id) VALUES (204201, 200004, 1, NULL, NULL, NULL, NULL, NULL, 'FORS_TOO_DEEP', 'NOT_MATCH_WITH_FOR', 'The limit of 26 FOR statements is gone. Too many FOR before their NEXT: FORS NESTED TOO DEEPLY [4] p. 71 (the depth is not given); NEXT WITHOUT FOR and FOR WITHOUT NEXT [4] p. 71. Loops must be nested and must not cross [4] p. 20. Where the loop is kept is not documented.', 'MANUAL', 'REPLACE', 204051);
INSERT INTO control_structure (id, layer_id, kind_id, storage, location, frame_size, depth_limit, max_depth, overflow_error, underflow_error, description, evidence, operation, redefines_id) VALUES (204202, 200004, 2, NULL, NULL, NULL, NULL, NULL, 'GOSUB_TOO_DEEP', 'RETURN_BEFORE_GOSUB', 'A GOSUB may be used inside a subroutine [4] p. 49. GOSUB NESTED TOO DEEPLY (too many GOSUB without RETURN, perhaps subroutines left by GO TO or IF-THEN) and RETURN BEFORE GOSUB (a RETURN before a corresponding GOSUB has been performed; the GOSUB need not have a lower line number) stop the program [4] p. 73. The depth is not given.', 'MANUAL', 'REPLACE', 204102);
INSERT INTO control_structure (id, layer_id, kind_id, storage, location, frame_size, depth_limit, max_depth, overflow_error, underflow_error, description, evidence, operation, redefines_id) VALUES (204203, 200004, 6, NULL, NULL, NULL, NULL, NULL, NULL, NULL, 'DEF FNA to FNZ on one line, with zero, one, two or more arguments [4] p. 46; a call with the wrong number: INCORRECT NUMBER OF ARGUMENTS [4] p. 70. Where the arguments are kept is not documented.', 'MANUAL', 'REPLACE', 204003);
INSERT INTO control_structure (id, layer_id, kind_id, storage, location, frame_size, depth_limit, max_depth, overflow_error, underflow_error, description, evidence, operation, redefines_id) VALUES (204204, 200004, 7, NULL, NULL, NULL, NULL, NULL, NULL, NULL, 'Multi-line DEF FNx(...) ... FNEND, numeric arguments and value [4] pp. 46-48. Not nested (NESTED DEF), no jump into or out of it (ILLEGAL LINE REFERENCE), FNEND required (UNFINISHED DEF), all found while compiling [4] pp. 71-72. A variable that is not an argument is the program''s own: no local variables [4] p. 48. Recursion is not addressed. Where the arguments are kept is not documented.', 'MANUAL', 'ADD', NULL);
INSERT INTO control_structure (id, layer_id, kind_id, storage, location, frame_size, depth_limit, max_depth, overflow_error, underflow_error, description, evidence, operation, redefines_id) VALUES (204205, 200004, 10, NULL, NULL, NULL, NULL, NULL, NULL, NULL, 'ON ... GO TO (or THEN): the integer part of the formula picks the line; out of range, ON EVALUATED OUT OF RANGE stops the program [4] p. 36, [9].', 'MANUAL', 'ADD', NULL);
INSERT INTO table_status (table_kind_id, layer_id, status, notes) SELECT id, 200004, 'COMPLETE', 'The table of CHANGE [4] p. 68: printable characters 32-94, the back arrow 95 ("useful on output"), EOT 4, BELL 7, LF 10, CR 13, RUB-OUT 127 (tape only); 128 codes in all, the others duplicates, lower case for other Teletypes, or useless.' FROM table_kind WHERE code = 'CHARACTER_CODES';
INSERT INTO table_status (table_kind_id, layer_id, status, notes) SELECT id, 200004, 'COMPLETE', 'The same Teletype keyboard as the 1st edition: no rows of its own. INPUT reads whole lines, not single keys.' FROM table_kind WHERE code = 'KEYBOARD_CODES';
INSERT INTO table_status (table_kind_id, layer_id, status, notes) SELECT id, 200004, 'COMPLETE', 'Section 2.8 of [4] pp. 70-73: compile-time messages, run-time messages that stop the program or let it go on, input messages. Printed with the line: `OUT OF DATA IN 20`. Messages about the whole program or line, not tied to one statement (so no statement lists them): ILLEGAL INSTRUCTION, ILLEGAL CHARACTER, ILLEGAL LINE NUMBER, TOO MANY CONSTANTS, USELESS LOOP, OUT OF ROOM, TIME UP, SYSTEM ERROR. No statement traps errors.' FROM table_kind WHERE code = 'ERRORS';
INSERT INTO table_status (table_kind_id, layer_id, status, notes) SELECT id, 200004, 'COMPLETE', 'As in the 3rd edition [4] p. 12.' FROM table_kind WHERE code = 'OPERATOR_PRECEDENCE';
INSERT INTO table_status (table_kind_id, layer_id, status, notes) SELECT id, 200004, 'TO_DO', 'Not documented. Size rule of thumb: C/4 + M + S < 8000 (C characters of the program, M array elements, S strings) [4] p. 74.' FROM table_kind WHERE code = 'VARIABLE_LAYOUT';
INSERT INTO table_status (table_kind_id, layer_id, status, notes) SELECT id, 200004, 'TO_DO', 'Not documented.' FROM table_kind WHERE code = 'PROGRAM_LAYOUT';
INSERT INTO table_status (table_kind_id, layer_id, status, notes) SELECT id, 200004, 'NOT_APPLICABLE', 'No sound.' FROM table_kind WHERE code = 'MUSICAL_NOTES';
INSERT INTO table_status (table_kind_id, layer_id, status, notes) SELECT id, 200004, 'PARTIAL', 'FOR and GOSUB with the errors of [4]; adds multi-line DEF (procedure) and ON...GO TO (case). Storage not documented.' FROM table_kind WHERE code = 'CONTROL_STRUCTURES';
INSERT INTO table_status (table_kind_id, layer_id, status, notes) SELECT id, 200004, 'PARTIAL', 'The keys of the 4th edition are not listed in the sources read, and the EDIT command (appendix C of [4]) is not read: to verify.' FROM table_kind WHERE code = 'EDITING';
INSERT INTO data_type (id, layer_id, code, name, suffix, standard_type_id, is_bcd, point_kind, is_signed, signed_evidence, type_class_id, minimum, maximum, max_length, precision, operation, redefines_id, notes, evidence) VALUES (200003, 200004, 'REAL', 'Number', NULL, 6, 0, 'FLOATING', 1, 'MANUAL', 3, -1.70141e+38, 1.70141e+38, NULL, NULL, 'REPLACE', 200002, 'Floating point of the GE-635. Constants of up to nine digits, with E and an exponent: `1E7`, `.123456789E-2` [4] p. 14. The largest value is inferred from EXP TOO LARGE (an argument above 88.029 [4] p. 72): about 1.70141E38.', 'MANUAL');
INSERT INTO data_type (id, layer_id, code, name, suffix, standard_type_id, type_class_id, minimum, maximum, max_length, precision, operation, redefines_id, notes, evidence) VALUES (200004, 200004, 'STRING', 'String', '$', 9, 4, NULL, NULL, NULL, NULL, 'ADD', NULL, 'No fixed maximum length: a string longer than 60 characters needs a DIM, e.g. `DIM A$(1000)` [4] p. 75. Only assignment, READ, INPUT, PRINT, comparison and CHANGE: no joining or substrings.', 'MANUAL');
INSERT INTO variable_kind (id, layer_id, code, name, data_type_id, dimensions, name_rule, name_pattern, max_name_length, significant_chars, examples, notes, operation, role, redefines_id, evidence) VALUES (200009, 200004, 'NUMERIC', 'Variable', 200003, 0, 'one letter, or one letter followed by one digit', '^[A-Z][0-9]?$', 2, 0, 'A, X, N5, X0, K9', 'All variables are 0 when the program starts [4] p. 15.', 'REPLACE', 'GENERAL', 200001, 'MANUAL');
INSERT INTO variable_kind (id, layer_id, code, name, data_type_id, dimensions, name_rule, name_pattern, max_name_length, significant_chars, examples, notes, operation, role, redefines_id, evidence) VALUES (200010, 200004, 'LOOP_VAR', 'Control loop variable', 200003, 0, 'one letter, or one letter followed by one digit', '^[A-Z][0-9]?$', 2, 0, 'I, X, N5', 'The variable of FOR...NEXT.', 'REPLACE', 'LOOP_CONTROL', 200002, 'MANUAL');
INSERT INTO variable_kind (id, layer_id, code, name, data_type_id, dimensions, name_rule, name_pattern, max_name_length, significant_chars, examples, notes, operation, role, redefines_id, evidence) VALUES (200011, 200004, 'FN_PARAM', 'Formal parameter', 200003, 0, 'one letter, or one letter followed by one digit', '^[A-Z][0-9]?$', 2, 0, 'Z, X1', 'The dummy variable in DEF FN.', 'REPLACE', 'FORMAL_PARAMETER', 200003, 'MANUAL');
INSERT INTO variable_kind (id, layer_id, code, name, data_type_id, dimensions, name_rule, name_pattern, max_name_length, significant_chars, examples, notes, operation, role, redefines_id, evidence) VALUES (200012, 200004, 'FN_NAME', 'User function', 200003, 0, 'FN followed by one letter', '^FN[A-Z]$', 3, 0, 'FNA, FNZ', 'The name of a function defined by DEF.', 'REPLACE', 'USER_FUNCTION', 200004, 'MANUAL');
INSERT INTO variable_kind (id, layer_id, code, name, data_type_id, dimensions, name_rule, name_pattern, max_name_length, significant_chars, examples, notes, operation, role, redefines_id, evidence) VALUES (200013, 200004, 'STRING', 'String variable', 200004, 0, 'a variable name followed by $', '^[A-Z][0-9]?\$$', 2, 0, 'A$, C7$', 'Empty when the program starts (not stated).', 'ADD', 'GENERAL', NULL, 'MANUAL');
INSERT INTO variable_kind (id, layer_id, code, name, data_type_id, dimensions, name_rule, name_pattern, max_name_length, significant_chars, examples, notes, operation, role, redefines_id, evidence) VALUES (200014, 200004, 'STRING_LIST', 'String list', 200004, 1, 'one letter followed by $ and a subscript in parentheses', '^[A-Z]\$$', 1, 0, 'V$(3)', 'One dimension only: there are no string tables [4] p. 63.', 'ADD', 'GENERAL', NULL, 'MANUAL');
INSERT INTO variable_kind (id, layer_id, code, name, data_type_id, dimensions, name_rule, name_pattern, max_name_length, significant_chars, examples, notes, operation, role, redefines_id, evidence) VALUES (200015, 200004, 'LIST', 'List', 200003, 1, 'one letter followed by a subscript in parentheses', '^[A-Z]$', 1, 0, 'A(5), B(I+1)', 'As in the earlier editions.', 'REPLACE', 'GENERAL', 200007, 'MANUAL');
INSERT INTO variable_kind (id, layer_id, code, name, data_type_id, dimensions, name_rule, name_pattern, max_name_length, significant_chars, examples, notes, operation, role, redefines_id, evidence) VALUES (200016, 200004, 'TABLE', 'Table', 200003, 2, 'one letter followed by two subscripts in parentheses', '^[A-Z]$', 1, 0, 'B(1,1), M(I,J)', 'As in the earlier editions.', 'REPLACE', 'GENERAL', 200008, 'MANUAL');
INSERT INTO parameter_kind (id, layer_id, code, name, nature, type_class_id, variable_kind_id, data_type_id, notes, evidence, is_line_number, minimum, maximum, condition_value, operation, redefines_id) VALUES (200016, 200004, 'STR_LITERAL', 'String', 'LITERAL', 4, NULL, NULL, 'In quotes; in DATA and INPUT also without quotes if it starts with a letter and has no comma [4] p. 64.', 'MANUAL', 0, NULL, NULL, NULL, 'ADD', NULL);
INSERT INTO parameter_kind (id, layer_id, code, name, nature, type_class_id, variable_kind_id, data_type_id, notes, evidence, is_line_number, minimum, maximum, condition_value, operation, redefines_id) VALUES (200017, 200004, 'STR_EXPR', 'String value', 'EXPRESSION', 4, NULL, NULL, 'A string in quotes, a string variable or a list element.', 'MANUAL', 0, NULL, NULL, NULL, 'ADD', NULL);
INSERT INTO parameter_kind (id, layer_id, code, name, nature, type_class_id, variable_kind_id, data_type_id, notes, evidence, is_line_number, minimum, maximum, condition_value, operation, redefines_id) VALUES (200018, 200004, 'STR_VAR', 'String variable', 'VARIABLE', NULL, 200013, NULL, NULL, 'MANUAL', 0, NULL, NULL, NULL, 'ADD', NULL);
INSERT INTO parameter_kind (id, layer_id, code, name, nature, type_class_id, variable_kind_id, data_type_id, notes, evidence, is_line_number, minimum, maximum, condition_value, operation, redefines_id) VALUES (200019, 200004, 'STR_LIST_ELEMENT', 'String list element', 'ARRAY_ELEMENT', NULL, 200014, NULL, 'E.g. V$(3).', 'MANUAL', 0, NULL, NULL, NULL, 'ADD', NULL);
INSERT INTO parameter_kind (id, layer_id, code, name, nature, type_class_id, variable_kind_id, data_type_id, notes, evidence, is_line_number, minimum, maximum, condition_value, operation, redefines_id) VALUES (200020, 200004, 'ANY_VAR', 'Variable or element', 'VARIABLE', NULL, NULL, NULL, 'A numeric or string variable, or an element of a list or table.', 'MANUAL', 0, NULL, NULL, NULL, 'REPLACE', 200011);
INSERT INTO parameter_kind (id, layer_id, code, name, nature, type_class_id, variable_kind_id, data_type_id, notes, evidence, is_line_number, minimum, maximum, condition_value, operation, redefines_id) VALUES (200021, 200004, 'CONDITION', 'Relation', 'CONDITION', 5, NULL, NULL, 'Two formulas, or two strings, joined by one relation: = < <= > >= <>. Strings are compared in alphabetical order, trailing blanks ignored [4] p. 65.', 'MANUAL', 0, NULL, NULL, 'BOOLEAN', 'REPLACE', 200013);
INSERT INTO parameter_kind (id, layer_id, code, name, nature, type_class_id, variable_kind_id, data_type_id, notes, evidence, is_line_number, minimum, maximum, condition_value, operation, redefines_id) VALUES (200022, 200004, 'LINE_LIST', 'Line numbers', 'LITERAL', 2, NULL, 200001, 'Line numbers separated by commas.', 'MANUAL', 1, 1, 99999, NULL, 'ADD', NULL);
INSERT INTO parameter_kind (id, layer_id, code, name, nature, type_class_id, variable_kind_id, data_type_id, notes, evidence, is_line_number, minimum, maximum, condition_value, operation, redefines_id) VALUES (200023, 200004, 'CODE_LIST', 'Numeric list', 'ARRAY_NAME', NULL, 200015, NULL, 'The list of character codes of CHANGE...TO: one letter.', 'MANUAL', 0, NULL, NULL, NULL, 'ADD', NULL);
INSERT INTO feature (layer_id, feature_kind_id, value, verified, notes, operation, redefines_id, evidence) SELECT 200004, id, 'NOT_STATED', 0, 'ON and TAB use "the integer part" of their formula [4] pp. 36, 40; the manual does not say whether a negative value is truncated or floored (to verify; INT, the function, is another matter).', 'REPLACE', (SELECT f.id FROM feature f JOIN feature_kind k ON k.id = f.feature_kind_id WHERE f.layer_id = 200003 AND k.code = 'INTEGER_CONVERSION'), 'INFERRED' FROM feature_kind WHERE code = 'INTEGER_CONVERSION';
INSERT INTO feature (layer_id, feature_kind_id, value, verified, notes, operation, redefines_id, evidence) SELECT 200004, id, 'YES', 0, 'The start, limit and step are computed once, and the end test uses the current value of the variable. [4] p. 37', 'REPLACE', (SELECT f.id FROM feature f JOIN feature_kind k ON k.id = f.feature_kind_id WHERE f.layer_id = 200001 AND k.code = 'FOR_VARIABLE_CHANGEABLE'), 'MANUAL' FROM feature_kind WHERE code = 'FOR_VARIABLE_CHANGEABLE';
INSERT INTO feature (layer_id, feature_kind_id, value, verified, notes, operation, redefines_id, evidence) SELECT 200004, id, 'NO', 0, 'TAB(n) in PRINT moves to column n (0-74). [4] p. 40', 'REPLACE', (SELECT f.id FROM feature f JOIN feature_kind k ON k.id = f.feature_kind_id WHERE f.layer_id = 200001 AND k.code = 'VARIABLE_TAB_STOPS'), 'MANUAL' FROM feature_kind WHERE code = 'VARIABLE_TAB_STOPS';
INSERT INTO feature (layer_id, feature_kind_id, value, verified, notes, operation, redefines_id, evidence) SELECT 200004, id, '0', 0, 'As in the 2nd and 3rd editions, but the MAT statements ignore row and column 0, which still take room: for MAT the first element is (1,1). [4] pp. 53-61 [9] In the 3rd edition MAT counted from 0.', 'REPLACE', (SELECT f.id FROM feature f JOIN feature_kind k ON k.id = f.feature_kind_id WHERE f.layer_id = 200002 AND k.code = 'ARRAY_BASE'), 'MANUAL' FROM feature_kind WHERE code = 'ARRAY_BASE';
INSERT INTO fact_source (id, table_name, row_id, source_id) SELECT 280332, 'feature', f.id, 200009 FROM feature f JOIN feature_kind k ON k.id = f.feature_kind_id WHERE f.layer_id = 200004 AND k.code = 'ARRAY_BASE';
INSERT INTO feature (layer_id, feature_kind_id, value, verified, notes, operation, redefines_id, evidence) SELECT 200004, id, 'DYNAMIC', 0, 'No fixed maximum length; a string longer than 60 characters needs a DIM, e.g. `DIM A$(1000)`. [4] p. 75', 'REPLACE', (SELECT f.id FROM feature f JOIN feature_kind k ON k.id = f.feature_kind_id WHERE f.layer_id = 200001 AND k.code = 'STRING_STORAGE'), 'MANUAL' FROM feature_kind WHERE code = 'STRING_STORAGE';
INSERT INTO feature (layer_id, feature_kind_id, value, verified, notes, operation, redefines_id, evidence) SELECT 200004, id, '(removed)', 0, 'No source read says how a string ends in memory.', 'REMOVE', (SELECT f.id FROM feature f JOIN feature_kind k ON k.id = f.feature_kind_id WHERE f.layer_id = 200001 AND k.code = 'STRING_TERMINATOR'), 'INFERRED' FROM feature_kind WHERE code = 'STRING_TERMINATOR';
INSERT INTO feature (layer_id, feature_kind_id, value, verified, notes, operation, redefines_id, evidence) SELECT 200004, id, 'NO', 0, 'Strings cannot be joined or sliced; CHANGE...TO converts a string to a list of codes and back. [4] p. 75', 'REPLACE', (SELECT f.id FROM feature f JOIN feature_kind k ON k.id = f.feature_kind_id WHERE f.layer_id = 200001 AND k.code = 'STRINGS_AS_ARRAYS'), 'MANUAL' FROM feature_kind WHERE code = 'STRINGS_AS_ARRAYS';
INSERT INTO error (id, layer_id, code, message, operation, redefines_id, description, severity, behaviour, trappable, evidence) VALUES (200039, 200004, 'INCORRECT_FORMAT', 'ILLEGAL FORMAT', 'REPLACE', 200002, 'The form of the statement is wrong [4] p. 70.', 'ERROR', NULL, NULL, 'MANUAL');
INSERT INTO error (id, layer_id, code, message, operation, redefines_id, trappable, evidence) VALUES (200040, 200004, 'NO_DATA', 'NO DATA', 'REMOVE', 200005, NULL, 'INFERRED');
INSERT INTO error (id, layer_id, code, message, operation, redefines_id, description, severity, behaviour, trappable, evidence) VALUES (200041, 200004, 'NO_NUMERIC_DATA', 'NO NUMERIC DATA', 'ADD', NULL, 'READ of a number, but no number in DATA [4] p. 70.', 'ERROR', NULL, NULL, 'MANUAL');
INSERT INTO error (id, layer_id, code, message, operation, redefines_id, description, severity, behaviour, trappable, evidence) VALUES (200042, 200004, 'NO_STRING_DATA', 'NO STRING DATA', 'ADD', NULL, 'READ of a string, but no string in DATA [4] p. 70.', 'ERROR', NULL, NULL, 'MANUAL');
INSERT INTO error (id, layer_id, code, message, operation, redefines_id, description, severity, behaviour, trappable, evidence) VALUES (200043, 200004, 'UNDEFINED_FUNCTION', 'UNDEFINED FUNCTION FN', 'REPLACE', 200013, 'A function FN is used but never defined [4] p. 70.', 'ERROR', NULL, NULL, 'MANUAL');
INSERT INTO error (id, layer_id, code, message, operation, redefines_id, description, severity, behaviour, trappable, evidence) VALUES (200044, 200004, 'UNDEFINED_NUMBER', 'UNDEFINED LINE NUMBER', 'REPLACE', 200004, 'A jump to a line that does not exist: `UNDEFINED LINE NUMBER 50 IN 20` [4] p. 31.', 'ERROR', NULL, NULL, 'MANUAL');
INSERT INTO error (id, layer_id, code, message, operation, redefines_id, description, severity, behaviour, trappable, evidence) VALUES (200045, 200004, 'NOT_MATCH_WITH_FOR', 'NEXT WITHOUT FOR', 'REPLACE', 200018, 'NEXT with no FOR, or loops crossed [4] p. 30.', 'ERROR', NULL, NULL, 'MANUAL');
INSERT INTO error (id, layer_id, code, message, operation, redefines_id, trappable, evidence) VALUES (200046, 200004, 'PROGRAM_TOO_LONG', 'PROGRAM TOO LONG', 'REMOVE', 200014, NULL, 'INFERRED');
INSERT INTO error (id, layer_id, code, message, operation, redefines_id, trappable, evidence) VALUES (200047, 200004, 'TOO_MUCH_DATA', 'TOO MUCH DATA', 'REMOVE', 200015, NULL, 'INFERRED');
INSERT INTO error (id, layer_id, code, message, operation, redefines_id, trappable, evidence) VALUES (200048, 200004, 'TOO_MANY_LOOPS', 'TOO MANY LOOPS', 'REMOVE', 200017, NULL, 'INFERRED');
INSERT INTO error (id, layer_id, code, message, operation, redefines_id, trappable, evidence) VALUES (200049, 200004, 'NEARLY_SINGULAR', 'NEARLY SINGULAR MATRIX', 'REMOVE', 200030, NULL, 'INFERRED');
INSERT INTO error (id, layer_id, code, message, operation, redefines_id, description, severity, behaviour, trappable, evidence) VALUES (200050, 200004, 'SQR_NEGATIVE', 'SQUARE ROOT OF NEGATIVE NUMBER', 'REPLACE', 200038, 'The root of the absolute value is used [4] p. 72.', 'ERROR', NULL, NULL, 'MANUAL');
INSERT INTO error (id, layer_id, code, message, operation, redefines_id, description, severity, behaviour, trappable, evidence) VALUES (200051, 200004, 'ILLEGAL_CHARACTER', 'ILLEGAL CHARACTER', 'ADD', NULL, '[4] p. 70.', 'ERROR', NULL, NULL, 'MANUAL');
INSERT INTO error (id, layer_id, code, message, operation, redefines_id, description, severity, behaviour, trappable, evidence) VALUES (200052, 200004, 'WRONG_ARGUMENTS', 'INCORRECT NUMBER OF ARGUMENTS', 'ADD', NULL, '[4] p. 70.', 'ERROR', NULL, NULL, 'MANUAL');
INSERT INTO error (id, layer_id, code, message, operation, redefines_id, description, severity, behaviour, trappable, evidence) VALUES (200053, 200004, 'WRONG_SUBSCRIPTS', 'INCORRECT NUMBER OF SUBSCRIPTS', 'ADD', NULL, '[4] p. 70.', 'ERROR', NULL, NULL, 'MANUAL');
INSERT INTO error (id, layer_id, code, message, operation, redefines_id, description, severity, behaviour, trappable, evidence) VALUES (200054, 200004, 'FORS_TOO_DEEP', 'FORS NESTED TOO DEEPLY', 'ADD', NULL, '[4] p. 71.', 'ERROR', NULL, NULL, 'MANUAL');
INSERT INTO error (id, layer_id, code, message, operation, redefines_id, description, severity, behaviour, trappable, evidence) VALUES (200055, 200004, 'ILLEGAL_LINE_REFERENCE', 'ILLEGAL LINE REFERENCE', 'ADD', NULL, 'A character other than a number where the line number of a transfer (e.g. GO TO) should be [4] p. 71.', 'ERROR', NULL, NULL, 'MANUAL');
INSERT INTO error (id, layer_id, code, message, operation, redefines_id, description, severity, behaviour, trappable, evidence) VALUES (200056, 200004, 'UNFINISHED_DEF', 'UNFINISHED DEF', 'ADD', NULL, 'A multi-line DEF without FNEND [4] p. 71.', 'ERROR', NULL, NULL, 'MANUAL');
INSERT INTO error (id, layer_id, code, message, operation, redefines_id, description, severity, behaviour, trappable, evidence) VALUES (200057, 200004, 'NESTED_DEF', 'NESTED DEF', 'ADD', NULL, 'A DEF inside a multi-line DEF [4] p. 71.', 'ERROR', NULL, NULL, 'MANUAL');
INSERT INTO error (id, layer_id, code, message, operation, redefines_id, description, severity, behaviour, trappable, evidence) VALUES (200058, 200004, 'TOO_COMPLICATED', 'EXPRESSION TOO COMPLICATED', 'ADD', NULL, '[4] p. 71.', 'ERROR', NULL, NULL, 'MANUAL');
INSERT INTO error (id, layer_id, code, message, operation, redefines_id, description, severity, behaviour, trappable, evidence) VALUES (200059, 200004, 'TOO_MANY_CONSTANTS', 'TOO MANY CONSTANTS', 'ADD', NULL, 'More than 100 constants (small integers do not count) [4] p. 75.', 'ERROR', NULL, NULL, 'MANUAL');
INSERT INTO error (id, layer_id, code, message, operation, redefines_id, description, severity, behaviour, trappable, evidence) VALUES (200060, 200004, 'ILLEGAL_MAT_TRANSPOSE', 'ILLEGAL MAT TRANSPOSE', 'ADD', NULL, 'E.g. MAT A = TRN(A) [4] p. 71.', 'ERROR', NULL, NULL, 'MANUAL');
INSERT INTO error (id, layer_id, code, message, operation, redefines_id, description, severity, behaviour, trappable, evidence) VALUES (200061, 200004, 'ILLEGAL_MAT_FUNCTION', 'ILLEGAL MAT FUNCTION', 'ADD', NULL, '[4] p. 71.', 'ERROR', NULL, NULL, 'MANUAL');
INSERT INTO error (id, layer_id, code, message, operation, redefines_id, description, severity, behaviour, trappable, evidence) VALUES (200062, 200004, 'ILLEGAL_MAT_MULTIPLE', 'ILLEGAL MAT MULTIPLE', 'ADD', NULL, 'E.g. MAT A = A * B [4] p. 71.', 'ERROR', NULL, NULL, 'MANUAL');
INSERT INTO error (id, layer_id, code, message, operation, redefines_id, description, severity, behaviour, trappable, evidence) VALUES (200063, 200004, 'MISMATCHED_STRING', 'MISMATCHED STRING OPERATION', 'ADD', NULL, 'A string where a number is wanted, or the other way round [4] p. 71.', 'ERROR', NULL, NULL, 'MANUAL');
INSERT INTO error (id, layer_id, code, message, operation, redefines_id, description, severity, behaviour, trappable, evidence) VALUES (200064, 200004, 'SYSTEM_ERROR', 'SYSTEM ERROR', 'ADD', NULL, '[4] p. 71.', 'ERROR', NULL, NULL, 'MANUAL');
INSERT INTO error (id, layer_id, code, message, operation, redefines_id, description, severity, behaviour, trappable, evidence) VALUES (200065, 200004, 'ON_OUT_OF_RANGE', 'ON EVALUATED OUT OF RANGE', 'ADD', NULL, 'The formula of ON is below 1 or beyond the list [4] p. 72.', 'ERROR', NULL, NULL, 'MANUAL');
INSERT INTO error (id, layer_id, code, message, operation, redefines_id, description, severity, behaviour, trappable, evidence) VALUES (200066, 200004, 'USELESS_LOOP', 'USELESS LOOP', 'ADD', NULL, '[4] p. 72.', 'ERROR', NULL, NULL, 'MANUAL');
INSERT INTO error (id, layer_id, code, message, operation, redefines_id, description, severity, behaviour, trappable, evidence) VALUES (200067, 200004, 'OUT_OF_ROOM', 'OUT OF ROOM', 'ADD', NULL, '[4] p. 72.', 'ERROR', NULL, NULL, 'MANUAL');
INSERT INTO error (id, layer_id, code, message, operation, redefines_id, description, severity, behaviour, trappable, evidence) VALUES (200068, 200004, 'TIME_UP', 'TIME UP - LOOPING', 'ADD', NULL, 'Only in TEACH programs [4] p. 72.', 'ERROR', NULL, NULL, 'MANUAL');
INSERT INTO error (id, layer_id, code, message, operation, redefines_id, description, severity, behaviour, trappable, evidence) VALUES (200069, 200004, 'INPUT_FORMAT', 'INPUT DATA NOT IN CORRECT FORMAT--RETYPE IT', 'ADD', NULL, '[4] p. 73.', 'ERROR', NULL, NULL, 'MANUAL');
INSERT INTO error (id, layer_id, code, message, operation, redefines_id, description, severity, behaviour, trappable, evidence) VALUES (200070, 200004, 'NOT_ENOUGH_INPUT', 'NOT ENOUGH INPUT--ADD MORE', 'ADD', NULL, '[4] p. 73.', 'ERROR', NULL, NULL, 'MANUAL');
INSERT INTO error (id, layer_id, code, message, operation, redefines_id, description, severity, behaviour, trappable, evidence) VALUES (200071, 200004, 'TOO_MUCH_INPUT', 'TOO MUCH INPUT--EXCESS IGNORED', 'ADD', NULL, 'Printed when a line typed for INPUT holds more values than the statement has variables: the extra values are ignored and the program goes on. [4] p. 73.', 'WARNING', 'ONCE', NULL, 'MANUAL');
INSERT INTO error_rule (layer_id, selector, selector_value, error_code, cause, verified, evidence) VALUES (200004, 'PARAMETER_KIND', 'STR_EXPR', 'MISMATCHED_STRING', 'A number where a string is wanted.', 0, 'INFERRED');
INSERT INTO error_rule (layer_id, selector, selector_value, error_code, cause, verified, evidence) VALUES (200004, 'PARAMETER_KIND', 'NUM_EXPR', 'MISMATCHED_STRING', 'A string where a number is wanted.', 0, 'INFERRED');
INSERT INTO error_rule (layer_id, selector, selector_value, error_code, cause, verified, evidence) VALUES (200004, 'PARAMETER_KIND', 'LIST_ELEMENT', 'WRONG_SUBSCRIPTS', 'Two subscripts for a list.', 0, 'INFERRED');
INSERT INTO error_rule (layer_id, selector, selector_value, error_code, cause, verified, evidence) VALUES (200004, 'PARAMETER_KIND', 'TABLE_ELEMENT', 'WRONG_SUBSCRIPTS', 'One subscript for a table.', 0, 'INFERRED');
INSERT INTO error_rule (layer_id, selector, selector_value, error_code, cause, verified, evidence) VALUES (200004, 'ACTION', 'FLOW_FOR', 'FORS_TOO_DEEP', 'Too many FOR statements before the necessary NEXT statements [4] p. 71.', 0, 'MANUAL');
INSERT INTO error_rule (layer_id, selector, selector_value, error_code, cause, verified, evidence) VALUES (200004, 'PARAMETER_KIND', 'LINE_NUMBER', 'ILLEGAL_LINE_REFERENCE', 'Some character other than a number where the line number of a transfer (e.g. GO TO) should be [4] p. 71.', 0, 'MANUAL');
INSERT INTO error_rule (layer_id, selector, selector_value, error_code, cause, verified, evidence) VALUES (200004, 'ACTION', 'FN_CALL', 'WRONG_ARGUMENTS', 'The function is called with another number of arguments than in its DEF [4] p. 71.', 0, 'MANUAL');
INSERT INTO error_rule (layer_id, selector, selector_value, error_code, cause, verified, evidence) VALUES (200004, 'PARAMETER_KIND', 'NUM_EXPR', 'TOO_COMPLICATED', 'Probably too many parentheses: use two statements instead of one [4] p. 72.', 0, 'MANUAL');
INSERT INTO keyword (id, layer_id, text, notes, evidence) VALUES (200051, 200004, 'ON', NULL, 'MANUAL');
INSERT INTO keyword (id, layer_id, text, notes, evidence) VALUES (200052, 200004, 'TAB', NULL, 'MANUAL');
INSERT INTO keyword (id, layer_id, text, notes, evidence) VALUES (200053, 200004, 'RANDOMIZE', 'RANDOM also accepted [4] p. 45.', 'MANUAL');
INSERT INTO keyword (id, layer_id, text, notes, evidence) VALUES (200054, 200004, 'CHANGE', NULL, 'MANUAL');
INSERT INTO keyword (id, layer_id, text, notes, evidence) VALUES (200055, 200004, 'FNEND', NULL, 'MANUAL');
INSERT INTO keyword (id, layer_id, text, notes, evidence) VALUES (200056, 200004, 'COT', NULL, 'MANUAL');
INSERT INTO keyword (id, layer_id, text, notes, evidence) VALUES (200057, 200004, 'NUM', NULL, 'MANUAL');
INSERT INTO keyword (id, layer_id, text, notes, evidence) VALUES (200058, 200004, 'DET', NULL, 'MANUAL');
INSERT INTO keyword (id, layer_id, text, notes, evidence) VALUES (200059, 200004, 'RESTORE*', NULL, 'MANUAL');
INSERT INTO keyword (id, layer_id, text, notes, evidence) VALUES (200060, 200004, 'RESTORE$', NULL, 'MANUAL');
INSERT INTO keyword (id, layer_id, text, notes, evidence) VALUES (200061, 200004, '''', 'Remark to the end of the line.', 'MANUAL');

-- LET (STATEMENT)
INSERT INTO entry (id, layer_id, name, category_id, operation, redefines_id, description, difference_notes, notes, no_errors, usage_mode, evidence) VALUES (200061, 200004, 'LET', 1, 'REPLACE', 200001, 'Computes the value of a formula and gives it to a variable.', 'Strings, and several variables in one LET.', '`LET X = Y = A(3,1) = 1` gives all three the value 1 [4] p. 33.', 0, 'PROGRAM', 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280333, 'entry', 200061, 200004, '32-33', NULL);
INSERT INTO test_limit (id, machine_id, entry_id, ceiling, evidence, reason) VALUES (286044, 200003, 200061, 'MANUAL', 'INFERRED', 'DTSS-Win runs the compiler of February 1965, older than the 4th edition (January 1968) of the GE-635: the entry cannot be tested on it.');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, return_min_inclusive, return_max_inclusive, precedence, associativity, operator_class_id, evidence) VALUES (200074, 200061, 1, NULL, NULL, 'LET X = Y = A(3,1) = 1', NULL, NULL, NULL, 1, 1, NULL, NULL, NULL, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280334, 'syntax_form', 200074, 200004, '32-33', NULL);
INSERT INTO syntax_difference (form_id, kind, description, evidence) VALUES (200074, 'EXAMPLE', 'The manual prints a worked example (`LET X = Y = A(3,1) = 1`) instead of a general form; the rebuilt syntax names the parts of the statement. Same statement, no behaviour differs.', 'INFERRED');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (200114, 200074, 'variable', 'NONE', NULL, NULL, 'Variable that receives the value.', 'MANUAL');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (200115, 200074, 'expression', 'NONE', NULL, NULL, 'Value assigned.', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (2000425, 200074, NULL, 1, 'CHOICE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (2000426, 200074, 2000425, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (2000427, 200074, 2000426, 1, 'KEYWORD', 0, NULL, 200001);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, separator, min_occ, max_occ) VALUES (2000428, 200074, 2000426, 2, 'REPEAT', 0, NULL, NULL, 1, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (2000429, 200074, 2000428, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (2000430, 200074, 2000429, 1, 'CHOICE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000431, 200074, 2000430, 1, 'PARAMETER', 0, NULL, 200114, 200006);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000432, 200074, 2000430, 2, 'PARAMETER', 0, NULL, 200114, 200009);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000433, 200074, 2000430, 3, 'PARAMETER', 0, NULL, 200114, 200010);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (2000434, 200074, 2000429, 2, 'KEYWORD', 0, NULL, 200034);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000435, 200074, 2000426, 3, 'PARAMETER', 0, NULL, 200115, 200005);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (2000436, 200074, 2000425, 2, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (2000437, 200074, 2000436, 1, 'KEYWORD', 0, NULL, 200001);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, separator, min_occ, max_occ) VALUES (2000438, 200074, 2000436, 2, 'REPEAT', 0, NULL, NULL, 1, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (2000439, 200074, 2000438, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (2000440, 200074, 2000439, 1, 'CHOICE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000441, 200074, 2000440, 1, 'PARAMETER', 0, NULL, 200114, 200018);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000442, 200074, 2000440, 2, 'PARAMETER', 0, NULL, 200114, 200019);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (2000443, 200074, 2000439, 2, 'KEYWORD', 0, NULL, 200034);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000444, 200074, 2000436, 3, 'PARAMETER', 0, NULL, 200115, 200017);
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 200074, id, 'FULL', NULL, 'MANUAL' FROM action WHERE code = 'VAR_LET';
INSERT INTO entry_error (entry_id, form_id, parameter_id, error_code, operation, cause, verified, position, evidence) VALUES (200061, NULL, NULL, 'ILLEGAL_VARIABLE', 'ADD', 'The name on the left is not a variable.', 0, 1, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280335, 'entry_error', last_insert_rowid(), 200004, NULL, NULL);
INSERT INTO entry_error (entry_id, form_id, parameter_id, error_code, operation, cause, verified, position, evidence) VALUES (200061, NULL, NULL, 'INCORRECT_FORMAT', 'ADD', 'The statement is not written in its form (compiler listing [7]).', 0, 2, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280336, 'entry_error', last_insert_rowid(), 200004, NULL, NULL);
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (200061, 200074, 1, 'Several at once', 'One LET gives the same value to X and Y; the string variable A$ takes a quoted text.', '10 LET X = Y = 1
20 LET A$ = "YES"
30 PRINT X; Y; A$
40 END', ' 1  1 YES', 0, 'INFERRED');

-- PRINT (STATEMENT)
INSERT INTO entry (id, layer_id, name, category_id, operation, redefines_id, description, difference_notes, notes, no_errors, usage_mode, evidence) VALUES (200062, 200004, 'PRINT', 1, 'REPLACE', 200059, 'Types the values of formulas and labels on a line.', 'Strings and TAB(n).', 'Integers of more than eight digits are printed as `1.34218 E+8`; other numbers with up to six significant digits, below 0.1 in E form unless they fit in six decimal places [4] p. 41.', 0, 'PROGRAM', 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280337, 'entry', 200062, 200004, '34, 38-42', NULL);
INSERT INTO test_limit (id, machine_id, entry_id, ceiling, evidence, reason) VALUES (286045, 200003, 200062, 'MANUAL', 'INFERRED', 'DTSS-Win runs the compiler of February 1965, older than the 4th edition (January 1968) of the GE-635: the entry cannot be tested on it.');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, return_min_inclusive, return_max_inclusive, precedence, associativity, operator_class_id, evidence) VALUES (200075, 200062, 1, 'Items', ''','' moves to the next of five zones of 15 columns; '';'' packs: a number is printed as its sign (minus or space), the digits and one space. A final '','' or '';'' keeps the line open.', 'PRINT', NULL, NULL, NULL, 1, 1, NULL, NULL, NULL, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280338, 'syntax_form', 200075, 200004, '34, 38-42', NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (200116, 200075, 'item', 'NONE', NULL, NULL, 'Value or text to print; repeatable.', 'MANUAL');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (200117, 200075, 'column', 'TRUNCATE', NULL, NULL, 'Column to move to.', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (2000445, 200075, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (2000446, 200075, 2000445, 1, 'KEYWORD', 0, NULL, 200002);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (2000447, 200075, 2000445, 2, 'OPTIONAL', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (2000448, 200075, 2000447, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (2000449, 200075, 2000448, 1, 'CHOICE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000450, 200075, 2000449, 1, 'PARAMETER', 0, NULL, 200116, 200003);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000451, 200075, 2000449, 2, 'PARAMETER', 0, NULL, 200116, 200005);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000452, 200075, 2000449, 3, 'PARAMETER', 0, NULL, 200116, 200017);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (2000453, 200075, 2000449, 4, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (2000454, 200075, 2000453, 1, 'KEYWORD', 0, NULL, 200052);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (2000455, 200075, 2000453, 2, 'LITERAL', 1, NULL, '(');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000456, 200075, 2000453, 3, 'PARAMETER', 1, NULL, 200117, 200005);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (2000457, 200075, 2000453, 4, 'LITERAL', 1, NULL, ')');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, separator, min_occ, max_occ) VALUES (2000458, 200075, 2000448, 2, 'REPEAT', 0, NULL, NULL, 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (2000459, 200075, 2000458, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (2000460, 200075, 2000459, 1, 'CHOICE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (2000461, 200075, 2000460, 1, 'LITERAL', 0, NULL, ',');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (2000462, 200075, 2000460, 2, 'LITERAL', 0, NULL, ';');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (2000463, 200075, 2000459, 2, 'CHOICE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000464, 200075, 2000463, 1, 'PARAMETER', 0, NULL, 200116, 200003);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000465, 200075, 2000463, 2, 'PARAMETER', 0, NULL, 200116, 200005);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000466, 200075, 2000463, 3, 'PARAMETER', 0, NULL, 200116, 200017);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (2000467, 200075, 2000463, 4, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (2000468, 200075, 2000467, 1, 'KEYWORD', 0, NULL, 200052);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (2000469, 200075, 2000467, 2, 'LITERAL', 1, NULL, '(');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000470, 200075, 2000467, 3, 'PARAMETER', 1, NULL, 200117, 200005);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (2000471, 200075, 2000467, 4, 'LITERAL', 1, NULL, ')');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (2000472, 200075, 2000448, 3, 'OPTIONAL', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (2000473, 200075, 2000472, 1, 'CHOICE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (2000474, 200075, 2000473, 1, 'LITERAL', 0, NULL, ',');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (2000475, 200075, 2000473, 2, 'LITERAL', 0, NULL, ';');
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 200075, id, 'FULL', NULL, 'MANUAL' FROM action WHERE code = 'IO_PRINT';
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 200075, id, 'FULL', 'TAB(n)', 'MANUAL' FROM action WHERE code = 'IO_POSITION';
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, return_min_inclusive, return_max_inclusive, precedence, associativity, operator_class_id, evidence) VALUES (200076, 200062, 2, 'Label and value', 'The separator is optional between a literal string and an expression, and DTSS-Win also accepts two literals with none: `PRINT "A" "B"` prints AB (T671).', 'PRINT "TEXT" X', NULL, NULL, NULL, 1, 1, NULL, NULL, NULL, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280339, 'syntax_form', 200076, 200004, '34, 38-42', NULL);
INSERT INTO syntax_difference (form_id, kind, description, evidence) VALUES (200076, 'EXAMPLE', 'The manual prints a worked example (`PRINT "TEXT" X`) instead of a general form; the rebuilt syntax names the parts of the statement. Same statement, no behaviour differs.', 'INFERRED');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (200118, 200076, 'text', 'NONE', NULL, NULL, 'Literal string printed before the value.', 'MANUAL');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (200119, 200076, 'item', 'NONE', NULL, NULL, 'Value or text to print; repeatable.', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (2000476, 200076, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (2000477, 200076, 2000476, 1, 'KEYWORD', 0, NULL, 200002);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000478, 200076, 2000476, 2, 'PARAMETER', 0, NULL, 200118, 200003);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (2000479, 200076, 2000476, 3, 'CHOICE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000480, 200076, 2000479, 1, 'PARAMETER', 0, NULL, 200119, 200005);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000481, 200076, 2000479, 2, 'PARAMETER', 0, NULL, 200119, 200017);
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 200076, id, 'FULL', NULL, 'MANUAL' FROM action WHERE code = 'IO_PRINT';
INSERT INTO entry_error (entry_id, form_id, parameter_id, error_code, operation, cause, verified, position, evidence) VALUES (200062, NULL, NULL, 'INCORRECT_FORMAT', 'ADD', 'The statement is not written in its form (compiler listing [7]).', 0, 2, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280340, 'entry_error', last_insert_rowid(), 200004, NULL, NULL);
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (200062, 200075, 1, 'Columns', 'B in column 10.', '10 PRINT "A"; TAB(10); "B"
20 END', 'A         B', 0, 'INFERRED');
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (200062, 200076, 2, 'Label and string', 'A label followed directly by a string variable needs no separator.', '10 LET N$ = "ANN"
20 PRINT "HELLO" N$
30 END', 'HELLO ANN', 0, 'INFERRED');

-- INPUT (STATEMENT)
INSERT INTO entry (id, layer_id, name, category_id, operation, redefines_id, description, difference_notes, notes, no_errors, usage_mode, evidence) VALUES (200063, 200004, 'INPUT', 1, 'REPLACE', 200043, 'Types a question mark and waits for values typed at the Teletype.', 'Strings, and messages for wrong input.', 'Types `?`; the values are separated by commas. A PRINT ending with '';'' keeps the question mark on its line. Strings can be typed without quotes if they start with a letter [4] pp. 50-51, 64.', 0, 'PROGRAM', 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280341, 'entry', 200063, 200004, '50-51', NULL);
INSERT INTO test_limit (id, machine_id, entry_id, ceiling, evidence, reason) VALUES (286046, 200003, 200063, 'MANUAL', 'INFERRED', 'DTSS-Win runs the compiler of February 1965, older than the 4th edition (January 1968) of the GE-635: the entry cannot be tested on it.');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, return_min_inclusive, return_max_inclusive, precedence, associativity, operator_class_id, evidence) VALUES (200077, 200063, 1, NULL, NULL, 'INPUT X, Y', NULL, NULL, NULL, 1, 1, NULL, NULL, NULL, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280342, 'syntax_form', 200077, 200004, '50-51', NULL);
INSERT INTO syntax_difference (form_id, kind, description, evidence) VALUES (200077, 'EXAMPLE', 'The manual prints a worked example (`INPUT X, Y`) instead of a general form; the rebuilt syntax names the parts of the statement. Same statement, no behaviour differs.', 'INFERRED');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (200120, 200077, 'variable', 'NONE', NULL, NULL, 'Variable that receives the typed value; repeatable.', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (2000482, 200077, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (2000483, 200077, 2000482, 1, 'KEYWORD', 0, NULL, 200042);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, separator, min_occ, max_occ) VALUES (2000484, 200077, 2000482, 2, 'REPEAT', 0, NULL, ',', 1, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000485, 200077, 2000484, 1, 'PARAMETER', 0, NULL, 200120, 200020);
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 200077, id, 'FULL', NULL, 'MANUAL' FROM action WHERE code = 'IO_INPUT';
INSERT INTO entry_error (entry_id, form_id, parameter_id, error_code, operation, cause, verified, position, evidence) VALUES (200063, NULL, NULL, 'INPUT_FORMAT', 'ADD', 'The values typed are not in the right form.', 0, 1, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280343, 'entry_error', last_insert_rowid(), 200004, NULL, NULL);
INSERT INTO entry_error (entry_id, form_id, parameter_id, error_code, operation, cause, verified, position, evidence) VALUES (200063, NULL, NULL, 'NOT_ENOUGH_INPUT', 'ADD', 'Fewer values than variables.', 0, 2, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280344, 'entry_error', last_insert_rowid(), 200004, NULL, NULL);
INSERT INTO entry_error (entry_id, form_id, parameter_id, error_code, operation, cause, verified, position, evidence) VALUES (200063, NULL, NULL, 'TOO_MUCH_INPUT', 'ADD', 'More values than variables.', 0, 3, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280345, 'entry_error', last_insert_rowid(), 200004, NULL, NULL);
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (200063, 200077, 1, 'A name', 'A string variable asks for text: the program greets the name typed by the user.', '10 PRINT "NAME";
20 INPUT N$
30 PRINT "HELLO "; N$
40 END', 'NAME?', 0, 'INFERRED');

-- READ (STATEMENT)
INSERT INTO entry (id, layer_id, name, category_id, operation, redefines_id, description, difference_notes, notes, no_errors, usage_mode, evidence) VALUES (200064, 200004, 'READ', 1, 'REPLACE', 200056, 'Gives the variables the next numbers of the DATA statements.', 'Strings; the data are two separate lists.', 'Numbers and strings of the DATA statements form two separate lists: a numeric READ takes the next number, a string READ the next string [4] p. 66. When the data run out: OUT OF DATA [4] p. 33.', 0, 'PROGRAM', 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280346, 'entry', 200064, 200004, '33, 66', NULL);
INSERT INTO test_limit (id, machine_id, entry_id, ceiling, evidence, reason) VALUES (286047, 200003, 200064, 'MANUAL', 'INFERRED', 'DTSS-Win runs the compiler of February 1965, older than the 4th edition (January 1968) of the GE-635: the entry cannot be tested on it.');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, return_min_inclusive, return_max_inclusive, precedence, associativity, operator_class_id, evidence) VALUES (200078, 200064, 1, NULL, NULL, 'READ A, B, C', NULL, NULL, NULL, 1, 1, NULL, NULL, NULL, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280347, 'syntax_form', 200078, 200004, '33, 66', NULL);
INSERT INTO syntax_difference (form_id, kind, description, evidence) VALUES (200078, 'EXAMPLE', 'The manual prints a worked example (`READ A, B, C`) instead of a general form; the rebuilt syntax names the parts of the statement. Same statement, no behaviour differs.', 'INFERRED');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (200121, 200078, 'variable', 'NONE', NULL, NULL, 'Variable that receives the next DATA value.', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (2000486, 200078, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (2000487, 200078, 2000486, 1, 'KEYWORD', 0, NULL, 200013);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, separator, min_occ, max_occ) VALUES (2000488, 200078, 2000486, 2, 'REPEAT', 0, NULL, ',', 1, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000489, 200078, 2000488, 1, 'PARAMETER', 0, NULL, 200121, 200020);
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 200078, id, 'FULL', NULL, 'MANUAL' FROM action WHERE code = 'DATA_READ';
INSERT INTO entry_error (entry_id, form_id, parameter_id, error_code, operation, cause, verified, position, evidence) VALUES (200064, NULL, NULL, 'OUT_OF_DATA', 'ADD', 'No data left.', 0, 1, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280348, 'entry_error', last_insert_rowid(), 200004, NULL, NULL);
INSERT INTO entry_error (entry_id, form_id, parameter_id, error_code, operation, cause, verified, position, evidence) VALUES (200064, NULL, NULL, 'NO_NUMERIC_DATA', 'ADD', 'A number is read but DATA holds none.', 0, 2, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280349, 'entry_error', last_insert_rowid(), 200004, NULL, NULL);
INSERT INTO entry_error (entry_id, form_id, parameter_id, error_code, operation, cause, verified, position, evidence) VALUES (200064, NULL, NULL, 'NO_STRING_DATA', 'ADD', 'A string is read but DATA holds none.', 0, 3, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280350, 'entry_error', last_insert_rowid(), 200004, NULL, NULL);
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (200064, 200078, 1, 'Numbers and strings', 'READ takes a string and a number from the same DATA line.', '10 READ A$, N
20 PRINT A$; N
30 DATA "TEN", 10
40 END', 'TEN 10', 0, 'INFERRED');

-- DATA (STATEMENT)
INSERT INTO entry (id, layer_id, name, category_id, operation, redefines_id, description, difference_notes, notes, no_errors, usage_mode, evidence) VALUES (200065, 200004, 'DATA', 1, 'REPLACE', 200060, 'Numbers for READ, taken in the order of the DATA statements.', 'Strings too.', 'Never executed; all DATA statements form one list, in the order of their numbers [4] p. 33-34.', 0, 'PROGRAM', 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280351, 'entry', 200065, 200004, '33-34', NULL);
INSERT INTO test_limit (id, machine_id, entry_id, ceiling, evidence, reason) VALUES (286048, 200003, 200065, 'MANUAL', 'INFERRED', 'DTSS-Win runs the compiler of February 1965, older than the 4th edition (January 1968) of the GE-635: the entry cannot be tested on it.');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, return_min_inclusive, return_max_inclusive, precedence, associativity, operator_class_id, evidence) VALUES (200079, 200065, 1, NULL, NULL, 'DATA', NULL, NULL, NULL, 1, 1, NULL, NULL, NULL, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280352, 'syntax_form', 200079, 200004, '33-34', NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (200122, 200079, 'value', 'NONE', NULL, NULL, 'Constant stored for READ.', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (2000490, 200079, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (2000491, 200079, 2000490, 1, 'KEYWORD', 0, NULL, 200014);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, separator, min_occ, max_occ) VALUES (2000492, 200079, 2000490, 2, 'REPEAT', 0, NULL, ',', 1, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (2000493, 200079, 2000492, 1, 'CHOICE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000494, 200079, 2000493, 1, 'PARAMETER', 0, NULL, 200122, 200001);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000495, 200079, 2000493, 2, 'PARAMETER', 0, NULL, 200122, 200016);
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 200079, id, 'FULL', NULL, 'MANUAL' FROM action WHERE code = 'DATA_DEFINE';
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (200065, 200079, 1, 'Unquoted string', 'A string in DATA needs no quotes unless it holds a comma.', '10 READ A$
20 PRINT A$
30 DATA HELLO
40 END', 'HELLO', 0, 'INFERRED');

-- RESTORE (STATEMENT)
INSERT INTO entry (id, layer_id, name, category_id, operation, redefines_id, description, difference_notes, notes, no_errors, usage_mode, evidence) VALUES (200066, 200004, 'RESTORE', 1, 'REPLACE', 200044, 'Starts the data list again: the next READ takes the first number.', 'RESTORE* and RESTORE$ restart only one of the two data lists.', NULL, 0, 'PROGRAM', 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280353, 'entry', 200066, 200004, '52, 66', NULL);
INSERT INTO test_limit (id, machine_id, entry_id, ceiling, evidence, reason) VALUES (286049, 200003, 200066, 'MANUAL', 'INFERRED', 'DTSS-Win runs the compiler of February 1965, older than the 4th edition (January 1968) of the GE-635: the entry cannot be tested on it.');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, return_min_inclusive, return_max_inclusive, precedence, associativity, operator_class_id, evidence) VALUES (200080, 200066, 1, 'Both lists', NULL, 'RESTORE', NULL, NULL, NULL, 1, 1, NULL, NULL, NULL, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280354, 'syntax_form', 200080, 200004, '52, 66', NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (2000496, 200080, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (2000497, 200080, 2000496, 1, 'KEYWORD', 0, NULL, 200043);
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 200080, id, 'FULL', NULL, 'MANUAL' FROM action WHERE code = 'DATA_RESTORE';
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, return_min_inclusive, return_max_inclusive, precedence, associativity, operator_class_id, evidence) VALUES (200081, 200066, 2, 'Numbers', NULL, 'RESTORE*', NULL, NULL, NULL, 1, 1, NULL, NULL, NULL, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280355, 'syntax_form', 200081, 200004, '52, 66', NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (2000498, 200081, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (2000499, 200081, 2000498, 1, 'KEYWORD', 0, NULL, 200059);
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 200081, id, 'PARTIAL', 'Only the numbers', 'MANUAL' FROM action WHERE code = 'DATA_RESTORE';
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, return_min_inclusive, return_max_inclusive, precedence, associativity, operator_class_id, evidence) VALUES (200082, 200066, 3, 'Strings', NULL, 'RESTORE$', NULL, NULL, NULL, 1, 1, NULL, NULL, NULL, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280356, 'syntax_form', 200082, 200004, '52, 66', NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (2000500, 200082, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (2000501, 200082, 2000500, 1, 'KEYWORD', 0, NULL, 200060);
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 200082, id, 'PARTIAL', 'Only the strings', 'MANUAL' FROM action WHERE code = 'DATA_RESTORE';
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (200066, 200082, 1, 'Only the strings', 'RESTORE$ rewinds only the strings: C$ is X again while the numbers go on, so N is 5.', '10 READ A$, B$, N
20 RESTORE$
30 READ C$
40 PRINT C$; N
50 DATA "X", "Y", 5
60 END', 'X 5', 0, 'INFERRED');
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (200066, 200080, 2, 'Both lists', 'RESTORE rewinds the numbers and the strings together, so B and B$ read the first values again.', '10 READ A, A$
20 RESTORE
30 READ B, B$
40 PRINT B; B$
50 DATA 5, "Z"
60 END', ' 5 Z', 0, 'INFERRED');
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (200066, 200081, 3, 'Numbers', 'RESTORE* rewinds only the numbers: C reads 1 again while B$ keeps the string it read.', '10 READ A, B$
20 RESTORE*
30 READ C
40 PRINT A; C; B$
50 DATA 1, "X"
60 END', ' 1  1 X', 0, 'INFERRED');

-- IF...THEN (STATEMENT)
INSERT INTO entry (id, layer_id, name, category_id, operation, redefines_id, description, difference_notes, notes, no_errors, usage_mode, evidence) VALUES (200067, 200004, 'IF...THEN', 1, 'REPLACE', 200007, 'Jumps to a line if a relation between two formulas is true.', 'Strings can be compared; GO TO can replace THEN.', 'If the relation is false the program goes on with the next statement. GO TO and IF...THEN may transfer control to a REM or DATA line, which does nothing [2] p. 45.', 0, 'PROGRAM', 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280357, 'entry', 200067, 200004, '35-36', NULL);
INSERT INTO test_limit (id, machine_id, entry_id, ceiling, evidence, reason) VALUES (286050, 200003, 200067, 'MANUAL', 'INFERRED', 'DTSS-Win runs the compiler of February 1965, older than the 4th edition (January 1968) of the GE-635: the entry cannot be tested on it.');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, return_min_inclusive, return_max_inclusive, precedence, associativity, operator_class_id, evidence) VALUES (200083, 200067, 1, NULL, NULL, 'IF ... THEN line', NULL, NULL, NULL, 1, 1, NULL, NULL, NULL, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280358, 'syntax_form', 200083, 200004, '35-36', NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (200123, 200083, 'condition', 'NONE', NULL, NULL, 'Expression tested.', 'MANUAL');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (200124, 200083, 'line', 'NONE', 'UNDEFINED_NUMBER', 'ERROR', 'Line to jump to when the condition is true.', 'MANUAL');
INSERT INTO parameter_limit (parameter_id, minimum, maximum, notes, min_inclusive, max_inclusive, evidence) VALUES (200124, 1, 99999, NULL, 1, 1, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id) SELECT 280359, 'parameter_limit', last_insert_rowid(), source_id FROM fact_source WHERE table_name = 'syntax_form' AND row_id = 200083;
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (2000502, 200083, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (2000503, 200083, 2000502, 1, 'KEYWORD', 0, NULL, 200009);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000504, 200083, 2000502, 2, 'PARAMETER', 0, NULL, 200123, 200021);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (2000505, 200083, 2000502, 3, 'CHOICE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (2000506, 200083, 2000505, 1, 'KEYWORD', 0, NULL, 200010);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (2000507, 200083, 2000505, 2, 'KEYWORD', 0, NULL, 200008);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000508, 200083, 2000502, 4, 'PARAMETER', 0, NULL, 200124, 200002);
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 200083, id, 'PARTIAL', 'Only a jump, no ELSE', 'MANUAL' FROM action WHERE code = 'FLOW_IF';
INSERT INTO entry_error (entry_id, form_id, parameter_id, error_code, operation, cause, verified, position, evidence) VALUES (200067, NULL, NULL, 'INCORRECT_FORMAT', 'ADD', 'The IF...THEN is not written in its form ([1] p. 19).', 0, 1, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280360, 'entry_error', last_insert_rowid(), 200004, NULL, NULL);
INSERT INTO entry_error (entry_id, form_id, parameter_id, error_code, operation, cause, verified, position, evidence) VALUES (200067, NULL, NULL, 'ILLEGAL_LINE_NUMBER', 'ADD', 'The line number after THEN has the wrong form (compiler listing [7]).', 0, 2, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280361, 'entry_error', last_insert_rowid(), 200004, NULL, NULL);
INSERT INTO entry_error (entry_id, form_id, parameter_id, error_code, operation, cause, verified, position, evidence) VALUES (200067, NULL, NULL, 'UNDEFINED_NUMBER', 'ADD', 'The line after THEN does not exist ([1] p. 19).', 0, 3, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280362, 'entry_error', last_insert_rowid(), 200004, NULL, NULL);
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (200067, 200083, 1, 'Strings', 'Trailing blanks do not count: "YES " = "YES".', '10 INPUT A$
20 IF A$ = "YES" THEN 50
30 PRINT "NO"
40 STOP
50 PRINT "OK"
60 END', NULL, 0, 'INFERRED');

-- ON...GO TO (STATEMENT)
INSERT INTO entry (id, layer_id, name, category_id, operation, redefines_id, description, difference_notes, notes, no_errors, usage_mode, evidence) VALUES (200068, 200004, 'ON...GO TO', 1, 'ADD', NULL, 'Jumps to the first, second, ... line of the list, according to the value of a formula.', NULL, 'THEN can be written instead of GO TO [4] p. 36.', 0, 'PROGRAM', 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280363, 'entry', 200068, 200004, '36', NULL);
INSERT INTO test_limit (id, machine_id, entry_id, ceiling, evidence, reason) VALUES (286051, 200003, 200068, 'MANUAL', 'INFERRED', 'DTSS-Win runs the compiler of February 1965, older than the 4th edition (January 1968) of the GE-635: the entry cannot be tested on it.');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, return_min_inclusive, return_max_inclusive, precedence, associativity, operator_class_id, evidence) VALUES (200084, 200068, 1, NULL, NULL, 'ON expr GO TO l1, l2, ...', NULL, NULL, NULL, 1, 1, NULL, NULL, NULL, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280364, 'syntax_form', 200084, 200004, '36', NULL);
INSERT INTO syntax_difference (form_id, kind, description, evidence) VALUES (200084, 'NOTATION', 'The manual prints a typical statement (`ON expr GO TO l1, l2, ...`) instead of a general form: its letters, numbers or words stand for the parts that the rebuilt syntax names. Same statement, another notation; no behaviour differs.', 'INFERRED');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (200125, 200084, 'index', 'TRUNCATE', NULL, NULL, 'Expression that selects the line.', 'MANUAL');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (200126, 200084, 'line_list', 'NONE', 'UNDEFINED_NUMBER', 'ERROR', 'List of target line numbers.', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (2000509, 200084, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (2000510, 200084, 2000509, 1, 'KEYWORD', 0, NULL, 200051);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000511, 200084, 2000509, 2, 'PARAMETER', 0, NULL, 200125, 200005);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (2000512, 200084, 2000509, 3, 'CHOICE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (2000513, 200084, 2000512, 1, 'KEYWORD', 0, NULL, 200008);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (2000514, 200084, 2000512, 2, 'KEYWORD', 0, NULL, 200010);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000515, 200084, 2000509, 4, 'PARAMETER', 0, NULL, 200126, 200022);
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 200084, id, 'FULL', NULL, 'MANUAL' FROM action WHERE code = 'FLOW_ON_GOTO';
INSERT INTO entry_error (entry_id, form_id, parameter_id, error_code, operation, cause, verified, position, evidence) VALUES (200068, NULL, NULL, 'ON_OUT_OF_RANGE', 'ADD', 'The integer part is below 1 or beyond the number of lines.', 0, 1, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280365, 'entry_error', last_insert_rowid(), 200004, NULL, NULL);
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (200068, 200084, 1, 'Three ways', 'Type 2: TWO is printed.', '10 INPUT K
20 ON K GO TO 100, 200, 300
100 PRINT "ONE"
110 STOP
200 PRINT "TWO"
210 STOP
300 PRINT "THREE"
999 END', NULL, 0, 'INFERRED');

-- RANDOMIZE (STATEMENT)
INSERT INTO entry (id, layer_id, name, category_id, operation, redefines_id, description, difference_notes, notes, no_errors, usage_mode, evidence) VALUES (200069, 200004, 'RANDOMIZE', 1, 'ADD', NULL, 'Starts RND from an unpredictable point.', NULL, 'Without it RND gives the same numbers at every run: leave it out while debugging [4] p. 45.', 0, 'PROGRAM', 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280366, 'entry', 200069, 200004, '45', NULL);
INSERT INTO test_limit (id, machine_id, entry_id, ceiling, evidence, reason) VALUES (286052, 200003, 200069, 'MANUAL', 'INFERRED', 'DTSS-Win runs the compiler of February 1965, older than the 4th edition (January 1968) of the GE-635: the entry cannot be tested on it.');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, return_min_inclusive, return_max_inclusive, precedence, associativity, operator_class_id, evidence) VALUES (200085, 200069, 1, NULL, NULL, 'RANDOMIZE', NULL, NULL, NULL, 1, 1, NULL, NULL, NULL, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280367, 'syntax_form', 200085, 200004, '45', NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (2000516, 200085, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (2000517, 200085, 2000516, 1, 'KEYWORD', 0, NULL, 200053);
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 200085, id, 'PARTIAL', 'No seed value: an unpredictable start', 'MANUAL' FROM action WHERE code = 'RND_SEED';
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (200069, 200085, 1, 'Dice', 'Different numbers at every run.', '10 RANDOMIZE
20 FOR I = 1 TO 5
30 PRINT INT(6*RND+1);
40 NEXT I
50 END', NULL, 0, 'INFERRED');

-- CHANGE...TO (STATEMENT)
INSERT INTO entry (id, layer_id, name, category_id, operation, redefines_id, description, difference_notes, notes, no_errors, usage_mode, evidence) VALUES (200070, 200004, 'CHANGE...TO', 1, 'ADD', NULL, 'Turns a string into a list of character codes, or a list of codes into a string.', NULL, 'The codes are those of the table of [4] pp. 67-68 (ASCII: A = 65).', 0, 'PROGRAM', 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280368, 'entry', 200070, 200004, '67-69', NULL);
INSERT INTO test_limit (id, machine_id, entry_id, ceiling, evidence, reason) VALUES (286053, 200003, 200070, 'MANUAL', 'INFERRED', 'DTSS-Win runs the compiler of February 1965, older than the 4th edition (January 1968) of the GE-635: the entry cannot be tested on it.');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, return_min_inclusive, return_max_inclusive, precedence, associativity, operator_class_id, evidence) VALUES (200086, 200070, 1, 'String to codes', NULL, 'CHANGE A$ TO A', NULL, NULL, NULL, 1, 1, NULL, NULL, NULL, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280369, 'syntax_form', 200086, 200004, '67-69', NULL);
INSERT INTO syntax_difference (form_id, kind, description, evidence) VALUES (200086, 'EXAMPLE', 'The manual prints a worked example (`CHANGE A$ TO A`) instead of a general form; the rebuilt syntax names the parts of the statement. Same statement, no behaviour differs.', 'INFERRED');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (200127, 200086, 'string', 'NONE', NULL, NULL, 'String converted.', 'MANUAL');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (200128, 200086, 'array', 'NONE', NULL, NULL, 'Array that holds or receives the character codes.', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (2000518, 200086, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (2000519, 200086, 2000518, 1, 'KEYWORD', 0, NULL, 200054);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000520, 200086, 2000518, 2, 'PARAMETER', 0, NULL, 200127, 200018);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (2000521, 200086, 2000518, 3, 'KEYWORD', 0, NULL, 200005);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000522, 200086, 2000518, 4, 'PARAMETER', 0, NULL, 200128, 200023);
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 200086, id, 'FULL', NULL, 'MANUAL' FROM action WHERE code = 'STR_TO_CODES';
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, return_min_inclusive, return_max_inclusive, precedence, associativity, operator_class_id, evidence) VALUES (200087, 200070, 2, 'Codes to string', NULL, 'CHANGE A TO A$', NULL, NULL, NULL, 1, 1, NULL, NULL, NULL, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280370, 'syntax_form', 200087, 200004, '67-69', NULL);
INSERT INTO syntax_difference (form_id, kind, description, evidence) VALUES (200087, 'EXAMPLE', 'The manual prints a worked example (`CHANGE A TO A$`) instead of a general form; the rebuilt syntax names the parts of the statement. Same statement, no behaviour differs.', 'INFERRED');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (200129, 200087, 'array', 'NONE', NULL, NULL, 'Array that holds or receives the character codes.', 'MANUAL');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (200130, 200087, 'string', 'NONE', NULL, NULL, 'String converted.', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (2000523, 200087, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (2000524, 200087, 2000523, 1, 'KEYWORD', 0, NULL, 200054);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000525, 200087, 2000523, 2, 'PARAMETER', 0, NULL, 200129, 200023);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (2000526, 200087, 2000523, 3, 'KEYWORD', 0, NULL, 200005);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000527, 200087, 2000523, 4, 'PARAMETER', 0, NULL, 200130, 200018);
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 200087, id, 'FULL', NULL, 'MANUAL' FROM action WHERE code = 'STR_FROM_CODES';
INSERT INTO entry_error (entry_id, form_id, parameter_id, error_code, operation, cause, verified, position, evidence) VALUES (200070, NULL, NULL, 'MISMATCHED_STRING', 'ADD', 'The two sides are not a string and a list.', 0, 1, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280371, 'entry_error', last_insert_rowid(), 200004, NULL, NULL);
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (200070, 200087, 1, 'Codes to string', 'Turns a list of character codes into a string: the codes 65 to 69 give ABCDE.', '10 DIM A(5)
20 FOR I = 0 TO 5
30 READ A(I)
40 NEXT I
50 CHANGE A TO A$
60 PRINT A$
70 DATA 5, 65, 66, 67, 68, 69
80 END', 'ABCDE', 0, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280372, 'example', last_insert_rowid(), 200004, '68-69', NULL);
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (200070, 200086, 2, 'String to codes', 'Turns a string into a list of codes: element 0 holds the length, 1, and element 1 the code 65.', '10 DIM A(10)
20 LET A$ = "A"
30 CHANGE A$ TO A
40 PRINT A(0); A(1)
50 END', ' 1  65', 0, 'INFERRED');

-- DEF (STATEMENT)
INSERT INTO entry (id, layer_id, name, category_id, operation, redefines_id, description, difference_notes, notes, no_errors, usage_mode, evidence) VALUES (200071, 200004, 'DEF', 1, 'REPLACE', 200008, 'Defines a function FNA to FNZ with one argument.', 'Functions without argument, and functions of several lines ended by FNEND.', 'Multi-line DEFs cannot be nested, and no jump may enter or leave them [4] p. 48. Whether a function can have more than one argument is to be checked in the manual.', 0, 'PROGRAM', 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280373, 'entry', 200071, 200004, '46-48', NULL);
INSERT INTO test_limit (id, machine_id, entry_id, ceiling, evidence, reason) VALUES (286054, 200003, 200071, 'MANUAL', 'INFERRED', 'DTSS-Win runs the compiler of February 1965, older than the 4th edition (January 1968) of the GE-635: the entry cannot be tested on it.');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, return_min_inclusive, return_max_inclusive, precedence, associativity, operator_class_id, evidence) VALUES (200088, 200071, 1, 'One line', NULL, 'DEF FNA(X) = formula', NULL, NULL, NULL, 1, 1, NULL, NULL, NULL, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280374, 'syntax_form', 200088, 200004, '46-48', NULL);
INSERT INTO syntax_difference (form_id, kind, description, evidence) VALUES (200088, 'NOTATION', 'The manual prints a typical statement (`DEF FNA(X) = formula`) instead of a general form: its letters, numbers or words stand for the parts that the rebuilt syntax names. Same statement, another notation; no behaviour differs.', 'INFERRED');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (200131, 200088, 'name', 'NONE', NULL, NULL, 'Name of the function.', 'MANUAL');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (200132, 200088, 'argument', 'NONE', NULL, NULL, 'Dummy argument.', 'MANUAL');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (200133, 200088, 'expression', 'NONE', NULL, NULL, 'Definition.', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (2000528, 200088, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (2000529, 200088, 2000528, 1, 'KEYWORD', 0, NULL, 200011);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (2000530, 200088, 2000528, 2, 'KEYWORD', 0, NULL, 200012);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000531, 200088, 2000528, 3, 'PARAMETER', 1, NULL, 200131, 200004);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (2000532, 200088, 2000528, 4, 'OPTIONAL', 1, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (2000533, 200088, 2000532, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (2000534, 200088, 2000533, 1, 'LITERAL', 1, NULL, '(');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000535, 200088, 2000533, 2, 'PARAMETER', 1, NULL, 200132, 200008);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (2000536, 200088, 2000533, 3, 'LITERAL', 1, NULL, ')');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (2000537, 200088, 2000528, 5, 'KEYWORD', 0, NULL, 200034);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000538, 200088, 2000528, 6, 'PARAMETER', 0, NULL, 200133, 200005);
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 200088, id, 'FULL', NULL, 'MANUAL' FROM action WHERE code = 'FN_DEFINE';
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, return_min_inclusive, return_max_inclusive, precedence, associativity, operator_class_id, evidence) VALUES (200089, 200071, 2, 'Several lines', 'The lines that follow compute the result and give it to FNx (`LET FNA = ...`); FNEND ends the definition.', 'DEF FNA(X)', NULL, NULL, NULL, 1, 1, NULL, NULL, NULL, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280375, 'syntax_form', 200089, 200004, '46-48', NULL);
INSERT INTO syntax_difference (form_id, kind, description, evidence) VALUES (200089, 'NOTATION', 'The manual prints a typical statement (`DEF FNA(X)`) instead of a general form: its letters, numbers or words stand for the parts that the rebuilt syntax names. Same statement, another notation; no behaviour differs.', 'INFERRED');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (200134, 200089, 'name', 'NONE', NULL, NULL, 'Name of the function.', 'MANUAL');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (200135, 200089, 'argument', 'NONE', NULL, NULL, 'Dummy argument.', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (2000539, 200089, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (2000540, 200089, 2000539, 1, 'KEYWORD', 0, NULL, 200011);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (2000541, 200089, 2000539, 2, 'KEYWORD', 0, NULL, 200012);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000542, 200089, 2000539, 3, 'PARAMETER', 1, NULL, 200134, 200004);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (2000543, 200089, 2000539, 4, 'OPTIONAL', 1, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (2000544, 200089, 2000543, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (2000545, 200089, 2000544, 1, 'LITERAL', 1, NULL, '(');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000546, 200089, 2000544, 2, 'PARAMETER', 1, NULL, 200135, 200008);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (2000547, 200089, 2000544, 3, 'LITERAL', 1, NULL, ')');
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 200089, id, 'FULL', 'Several lines, ended by FNEND', 'MANUAL' FROM action WHERE code = 'FN_DEFINE';
INSERT INTO entry_error (entry_id, form_id, parameter_id, error_code, operation, cause, verified, position, evidence) VALUES (200071, 200089, NULL, 'NESTED_DEF', 'ADD', 'A DEF inside a function of several lines.', 0, 1, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280376, 'entry_error', last_insert_rowid(), 200004, NULL, NULL);
INSERT INTO entry_error (entry_id, form_id, parameter_id, error_code, operation, cause, verified, position, evidence) VALUES (200071, 200089, NULL, 'UNFINISHED_DEF', 'ADD', 'No FNEND.', 0, 2, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280377, 'entry_error', last_insert_rowid(), 200004, NULL, NULL);
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (200071, 200089, 1, 'Several lines', 'A function of several lines ends with FNEND and returns the value given to its name: ABS of -4 is 4.', '10 DEF FNM(X)
20 LET FNM = X
30 IF X >= 0 THEN 50
40 LET FNM = -X
50 FNEND
60 PRINT FNM(-4)
70 END', '4', 0, 'INFERRED');
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (200071, 200088, 2, 'No argument', 'A function can have no argument: FNA gives the area of a circle with the current R.', '10 LET R = 2
20 DEF FNA = 3.1416*R↑2
30 PRINT FNA
40 END', '12.5664', 0, 'INFERRED');

-- FNEND (STATEMENT)
INSERT INTO entry (id, layer_id, name, category_id, operation, redefines_id, description, difference_notes, notes, no_errors, usage_mode, evidence) VALUES (200072, 200004, 'FNEND', 1, 'ADD', NULL, 'Ends a function of several lines.', NULL, NULL, 0, 'PROGRAM', 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280378, 'entry', 200072, 200004, '47', NULL);
INSERT INTO test_limit (id, machine_id, entry_id, ceiling, evidence, reason) VALUES (286055, 200003, 200072, 'MANUAL', 'INFERRED', 'DTSS-Win runs the compiler of February 1965, older than the 4th edition (January 1968) of the GE-635: the entry cannot be tested on it.');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, return_min_inclusive, return_max_inclusive, precedence, associativity, operator_class_id, evidence) VALUES (200090, 200072, 1, NULL, NULL, 'FNEND', NULL, NULL, NULL, 1, 1, NULL, NULL, NULL, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280379, 'syntax_form', 200090, 200004, '47', NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (2000548, 200090, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (2000549, 200090, 2000548, 1, 'KEYWORD', 0, NULL, 200055);
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 200090, id, 'FULL', NULL, 'MANUAL' FROM action WHERE code = 'FN_END';
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (200072, 200090, 1, 'End of a function', 'FNEND closes a function of several lines: FNS(3) is 9.', '10 DEF FNS(X)
20 LET FNS = X*X
30 FNEND
40 PRINT FNS(3)
50 END', '9', 0, 'INFERRED');

-- ' (STATEMENT)
INSERT INTO entry (id, layer_id, name, category_id, operation, redefines_id, description, difference_notes, notes, no_errors, usage_mode, evidence) VALUES (200073, 200004, '''', 1, 'ADD', NULL, 'Remark after an apostrophe, also at the end of a statement.', NULL, 'It does not work on a line ending with a string in quotes [4] p. 52.', 0, 'PROGRAM', 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280380, 'entry', 200073, 200004, '52', NULL);
INSERT INTO test_limit (id, machine_id, entry_id, ceiling, evidence, reason) VALUES (286056, 200003, 200073, 'MANUAL', 'INFERRED', 'DTSS-Win runs the compiler of February 1965, older than the 4th edition (January 1968) of the GE-635: the entry cannot be tested on it.');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, return_min_inclusive, return_max_inclusive, precedence, associativity, operator_class_id, evidence) VALUES (200091, 200073, 1, NULL, NULL, '''', NULL, NULL, NULL, 1, 1, NULL, NULL, NULL, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280381, 'syntax_form', 200091, 200004, '52', NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (200136, 200091, 'text', 'NONE', NULL, NULL, 'Comment ignored by the interpreter.', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (2000550, 200091, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (2000551, 200091, 2000550, 1, 'KEYWORD', 0, NULL, 200061);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (2000552, 200091, 2000550, 2, 'OPTIONAL', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000553, 200091, 2000552, 1, 'PARAMETER', 1, NULL, 200136, 200014);
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 200091, id, 'FULL', NULL, 'MANUAL' FROM action WHERE code = 'PROG_REM';
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (200073, 200091, 1, 'Remark at the end', 'An apostrophe starts a remark at the end of a line.', '10 LET P = 3.14159 '' PI
20 PRINT P
30 END', '3.14159', 0, 'INFERRED');

-- RND (FUNCTION)
INSERT INTO entry (id, layer_id, name, category_id, operation, redefines_id, description, difference_notes, notes, no_errors, usage_mode, evidence) VALUES (200074, 200004, 'RND', 3, 'REPLACE', 200023, 'Random number between 0 and 1.', 'No argument.', '`INT(A*RND+B)` gives integers from B to A+B-1 [4] p. 44. The same sequence at every run unless RANDOMIZE is used.', 0, 'PROGRAM', 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280382, 'entry', 200074, 200004, '43-44', NULL);
INSERT INTO test_limit (id, machine_id, entry_id, ceiling, evidence, reason) VALUES (286057, 200003, 200074, 'MANUAL', 'INFERRED', 'DTSS-Win runs the compiler of February 1965, older than the 4th edition (January 1968) of the GE-635: the entry cannot be tested on it.');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, return_min_inclusive, return_max_inclusive, precedence, associativity, operator_class_id, evidence) VALUES (200092, 200074, 1, NULL, NULL, 'RND', 200003, 0, 1, 1, 1, NULL, NULL, NULL, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280383, 'syntax_form', 200092, 200004, '43-44', NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (2000554, 200092, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (2000555, 200092, 2000554, 1, 'KEYWORD', 0, NULL, 200027);
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 200092, id, 'PARTIAL', 'Only between 0 and 1', 'MANUAL' FROM action WHERE code = 'RND_VALUE';
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (200074, 200092, 1, 'Integers 1 to 6', 'INT(6*RND+1) gives a whole number from 1 to 6, like a die; the number changes at every run.', '10 PRINT INT(6*RND+1)
20 END', NULL, 0, 'INFERRED');

-- COT (FUNCTION)
INSERT INTO entry (id, layer_id, name, category_id, operation, redefines_id, description, difference_notes, notes, no_errors, usage_mode, evidence) VALUES (200075, 200004, 'COT', 3, 'ADD', NULL, 'Cotangent; the argument is in radians.', NULL, NULL, 0, 'PROGRAM', 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280384, 'entry', 200075, 200004, '13', NULL);
INSERT INTO test_limit (id, machine_id, entry_id, ceiling, evidence, reason) VALUES (286058, 200003, 200075, 'MANUAL', 'INFERRED', 'DTSS-Win runs the compiler of February 1965, older than the 4th edition (January 1968) of the GE-635: the entry cannot be tested on it.');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, return_min_inclusive, return_max_inclusive, precedence, associativity, operator_class_id, evidence) VALUES (200093, 200075, 1, NULL, NULL, 'COT(X)', 200003, NULL, NULL, 1, 1, NULL, NULL, NULL, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280385, 'syntax_form', 200093, 200004, '13', NULL);
INSERT INTO syntax_difference (form_id, kind, description, evidence) VALUES (200093, 'NOTATION', 'The manual prints a typical statement (`COT(X)`) instead of a general form: its letters, numbers or words stand for the parts that the rebuilt syntax names. Same statement, another notation; no behaviour differs.', 'INFERRED');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (200137, 200093, 'angle', 'NONE', NULL, NULL, 'Angle, in radians.', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (2000556, 200093, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (2000557, 200093, 2000556, 1, 'KEYWORD', 0, NULL, 200056);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (2000558, 200093, 2000556, 2, 'LITERAL', 1, NULL, '(');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000559, 200093, 2000556, 3, 'PARAMETER', 1, NULL, 200137, 200005);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (2000560, 200093, 2000556, 4, 'LITERAL', 1, NULL, ')');
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 200093, id, 'FULL', NULL, 'MANUAL' FROM action WHERE code = 'MATH_COT';
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (200075, 200093, 1, 'Cotangent', 'The cotangent of an angle of .785398 radians (45 degrees) is 1.', '10 PRINT COT(.785398)
20 END', '1', 0, 'INFERRED');

-- TAB (FUNCTION)
INSERT INTO entry (id, layer_id, name, category_id, operation, redefines_id, description, difference_notes, notes, no_errors, usage_mode, evidence) VALUES (200076, 200004, 'TAB', 3, 'ADD', NULL, 'In PRINT: moves to a column.', NULL, 'Ignored if the print position has already passed the column [4] pp. 40-41.', 0, 'PROGRAM', 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280386, 'entry', 200076, 200004, '40-41', NULL);
INSERT INTO test_limit (id, machine_id, entry_id, ceiling, evidence, reason) VALUES (286059, 200003, 200076, 'MANUAL', 'INFERRED', 'DTSS-Win runs the compiler of February 1965, older than the 4th edition (January 1968) of the GE-635: the entry cannot be tested on it.');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, return_min_inclusive, return_max_inclusive, precedence, associativity, returns_value, operator_class_id, evidence) VALUES (200094, 200076, 1, NULL, NULL, 'TAB(N)', NULL, NULL, NULL, 1, 1, NULL, NULL, 0, NULL, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280387, 'syntax_form', 200094, 200004, '40-41', NULL);
INSERT INTO syntax_difference (form_id, kind, description, evidence) VALUES (200094, 'NOTATION', 'The manual prints a typical statement (`TAB(N)`) instead of a general form: its letters, numbers or words stand for the parts that the rebuilt syntax names. Same statement, another notation; no behaviour differs.', 'INFERRED');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (200138, 200094, 'column', 'TRUNCATE', NULL, NULL, 'Column to move to.', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (2000561, 200094, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (2000562, 200094, 2000561, 1, 'KEYWORD', 0, NULL, 200052);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (2000563, 200094, 2000561, 2, 'LITERAL', 1, NULL, '(');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000564, 200094, 2000561, 3, 'PARAMETER', 1, NULL, 200138, 200005);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (2000565, 200094, 2000561, 4, 'LITERAL', 1, NULL, ')');
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 200094, id, 'FULL', NULL, 'MANUAL' FROM action WHERE code = 'IO_POSITION';
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (200076, 200094, 1, 'Column 20', 'TAB(20) moves the printing position to column 20 before the asterisk.', '10 PRINT TAB(20); "*"
20 END', '                    *', 0, 'INFERRED');

-- NUM (FUNCTION)
INSERT INTO entry (id, layer_id, name, category_id, operation, redefines_id, description, difference_notes, notes, no_errors, usage_mode, evidence) VALUES (200077, 200004, 'NUM', 3, 'ADD', NULL, 'Number of values read by the last MAT INPUT.', NULL, NULL, 0, 'PROGRAM', 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280388, 'entry', 200077, 200004, '57', NULL);
INSERT INTO test_limit (id, machine_id, entry_id, ceiling, evidence, reason) VALUES (286060, 200003, 200077, 'MANUAL', 'INFERRED', 'DTSS-Win runs the compiler of February 1965, older than the 4th edition (January 1968) of the GE-635: the entry cannot be tested on it.');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, return_min_inclusive, return_max_inclusive, precedence, associativity, operator_class_id, evidence) VALUES (200095, 200077, 1, NULL, NULL, 'NUM', 200003, 0, NULL, 1, 1, NULL, NULL, NULL, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280389, 'syntax_form', 200095, 200004, '57', NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (2000566, 200095, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (2000567, 200095, 2000566, 1, 'KEYWORD', 0, NULL, 200057);
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 200095, id, 'FULL', NULL, 'MANUAL' FROM action WHERE code = 'MAT_INPUT_COUNT';
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (200077, 200095, 1, 'Average of the typed values', 'NUM tells how many values were typed with the last MAT INPUT, so the program can average them.', '10 MAT INPUT V
20 LET N = NUM
30 IF N = 0 THEN 99
40 LET S = 0
50 FOR I = 1 TO N
60 LET S = S + V(I)
70 NEXT I
80 PRINT S/N
99 END', NULL, 0, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280390, 'example', last_insert_rowid(), 200004, '53', NULL);

-- DET (FUNCTION)
INSERT INTO entry (id, layer_id, name, category_id, operation, redefines_id, description, difference_notes, notes, no_errors, usage_mode, evidence) VALUES (200078, 200004, 'DET', 3, 'ADD', NULL, 'Determinant of the matrix inverted by the last MAT INV.', NULL, '0 if the matrix had no inverse: the program goes on [4] pp. 59-60.', 0, 'PROGRAM', 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280391, 'entry', 200078, 200004, '59-61', NULL);
INSERT INTO test_limit (id, machine_id, entry_id, ceiling, evidence, reason) VALUES (286061, 200003, 200078, 'MANUAL', 'INFERRED', 'DTSS-Win runs the compiler of February 1965, older than the 4th edition (January 1968) of the GE-635: the entry cannot be tested on it.');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, return_min_inclusive, return_max_inclusive, precedence, associativity, operator_class_id, evidence) VALUES (200096, 200078, 1, NULL, NULL, 'DET', 200003, NULL, NULL, 1, 1, NULL, NULL, NULL, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280392, 'syntax_form', 200096, 200004, '59-61', NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (2000568, 200096, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (2000569, 200096, 2000568, 1, 'KEYWORD', 0, NULL, 200058);
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 200096, id, 'FULL', NULL, 'MANUAL' FROM action WHERE code = 'MAT_DET';
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (200078, 200096, 1, 'Determinant', 'After MAT INV, DET holds the determinant of the matrix that was inverted: -2.', '10 DIM A(2,2), B(2,2)
20 MAT READ A
30 MAT B = INV(A)
40 PRINT DET
50 DATA 1,2,3,4
60 END', '-2', 0, 'INFERRED');

-- MAT INPUT (STATEMENT)
INSERT INTO entry (id, layer_id, name, category_id, operation, redefines_id, description, difference_notes, notes, no_errors, usage_mode, evidence) VALUES (200079, 200004, 'MAT INPUT', 1, 'ADD', NULL, 'Reads a list from the Teletype; its length need not be given.', NULL, 'NUM gives the number of values typed; `&` before RETURN continues on the next line [4] p. 57.', 0, 'PROGRAM', 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280393, 'entry', 200079, 200004, '57-58', NULL);
INSERT INTO test_limit (id, machine_id, entry_id, ceiling, evidence, reason) VALUES (286062, 200003, 200079, 'MANUAL', 'INFERRED', 'DTSS-Win runs the compiler of February 1965, older than the 4th edition (January 1968) of the GE-635: the entry cannot be tested on it.');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, return_min_inclusive, return_max_inclusive, precedence, associativity, operator_class_id, evidence) VALUES (200097, 200079, 1, NULL, NULL, 'MAT INPUT V', NULL, NULL, NULL, 1, 1, NULL, NULL, NULL, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280394, 'syntax_form', 200097, 200004, '57-58', NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (200139, 200097, 'v', 'NONE', NULL, NULL, 'A list.', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (2000570, 200097, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (2000571, 200097, 2000570, 1, 'KEYWORD', 0, NULL, 200045);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (2000572, 200097, 2000570, 2, 'KEYWORD', 0, NULL, 200042);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000573, 200097, 2000570, 3, 'PARAMETER', 0, NULL, 200139, 200015);
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 200097, id, 'FULL', NULL, 'MANUAL' FROM action WHERE code = 'MAT_INPUT';
INSERT INTO entry_error (entry_id, form_id, parameter_id, error_code, operation, cause, verified, position, evidence) VALUES (200079, NULL, NULL, 'INPUT_FORMAT', 'ADD', 'The values typed are not in the right form.', 0, 1, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280395, 'entry_error', last_insert_rowid(), 200004, NULL, NULL);
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (200079, 200097, 1, 'A list from the keyboard', 'Type 1,2,3: 3 is printed.', '10 MAT INPUT V
20 PRINT NUM
30 END', '?', 0, 'INFERRED');

-- MAT (STATEMENT)
INSERT INTO entry (id, layer_id, name, category_id, operation, redefines_id, description, difference_notes, notes, no_errors, usage_mode, evidence) VALUES (200080, 200004, 'MAT', 1, 'REPLACE', 200048, 'Matrix arithmetic: sum, difference, product, multiple, zero, ones, identity, transpose, inverse.', 'Copy of a matrix (MAT B = A); INV sets DET.', 'Default dimensions: 10 for a list, 10 × 10 for a table; row and column 0 are ignored by MAT but take room. `MAT A = A * B` and `MAT A = TRN(A)` are not allowed. A matrix with no inverse does not stop the program: DET is 0 [4] pp. 53-61.', 0, 'PROGRAM', 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280396, 'entry', 200080, 200004, '53-61', NULL);
INSERT INTO test_limit (id, machine_id, entry_id, ceiling, evidence, reason) VALUES (286063, 200003, 200080, 'MANUAL', 'INFERRED', 'DTSS-Win runs the compiler of February 1965, older than the 4th edition (January 1968) of the GE-635: the entry cannot be tested on it.');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, return_min_inclusive, return_max_inclusive, precedence, associativity, operator_class_id, evidence) VALUES (200098, 200080, 1, 'Sum', NULL, 'MAT C = A + B', NULL, NULL, NULL, 1, 1, NULL, NULL, NULL, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280397, 'syntax_form', 200098, 200004, '53-61', NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (200140, 200098, 'c', 'NONE', NULL, NULL, 'Matrix that receives the result.', 'MANUAL');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (200141, 200098, 'a', 'NONE', NULL, NULL, 'Matrix used as the first operand.', 'MANUAL');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (200142, 200098, 'b', 'NONE', NULL, NULL, 'Matrix used as the second operand.', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (2000574, 200098, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (2000575, 200098, 2000574, 1, 'KEYWORD', 0, NULL, 200045);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000576, 200098, 2000574, 2, 'PARAMETER', 0, NULL, 200140, 200015);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (2000577, 200098, 2000574, 3, 'KEYWORD', 0, NULL, 200034);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000578, 200098, 2000574, 4, 'PARAMETER', 0, NULL, 200141, 200015);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (2000579, 200098, 2000574, 5, 'KEYWORD', 0, NULL, 200029);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000580, 200098, 2000574, 6, 'PARAMETER', 0, NULL, 200142, 200015);
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 200098, id, 'FULL', NULL, 'MANUAL' FROM action WHERE code = 'MAT_ADD';
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, return_min_inclusive, return_max_inclusive, precedence, associativity, operator_class_id, evidence) VALUES (200099, 200080, 2, 'Difference', NULL, 'MAT C = A - B', NULL, NULL, NULL, 1, 1, NULL, NULL, NULL, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280398, 'syntax_form', 200099, 200004, '53-61', NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (200143, 200099, 'c', 'NONE', NULL, NULL, 'Matrix that receives the result.', 'MANUAL');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (200144, 200099, 'a', 'NONE', NULL, NULL, 'Matrix used as the first operand.', 'MANUAL');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (200145, 200099, 'b', 'NONE', NULL, NULL, 'Matrix used as the second operand.', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (2000581, 200099, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (2000582, 200099, 2000581, 1, 'KEYWORD', 0, NULL, 200045);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000583, 200099, 2000581, 2, 'PARAMETER', 0, NULL, 200143, 200015);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (2000584, 200099, 2000581, 3, 'KEYWORD', 0, NULL, 200034);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000585, 200099, 2000581, 4, 'PARAMETER', 0, NULL, 200144, 200015);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (2000586, 200099, 2000581, 5, 'KEYWORD', 0, NULL, 200030);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000587, 200099, 2000581, 6, 'PARAMETER', 0, NULL, 200145, 200015);
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 200099, id, 'FULL', NULL, 'MANUAL' FROM action WHERE code = 'MAT_SUB';
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, return_min_inclusive, return_max_inclusive, precedence, associativity, operator_class_id, evidence) VALUES (200100, 200080, 3, 'Product', NULL, 'MAT C = A * B', NULL, NULL, NULL, 1, 1, NULL, NULL, NULL, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280399, 'syntax_form', 200100, 200004, '53-61', NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (200146, 200100, 'c', 'NONE', NULL, NULL, 'Matrix that receives the result.', 'MANUAL');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (200147, 200100, 'a', 'NONE', NULL, NULL, 'Matrix used as the first operand.', 'MANUAL');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (200148, 200100, 'b', 'NONE', NULL, NULL, 'Matrix used as the second operand.', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (2000588, 200100, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (2000589, 200100, 2000588, 1, 'KEYWORD', 0, NULL, 200045);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000590, 200100, 2000588, 2, 'PARAMETER', 0, NULL, 200146, 200015);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (2000591, 200100, 2000588, 3, 'KEYWORD', 0, NULL, 200034);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000592, 200100, 2000588, 4, 'PARAMETER', 0, NULL, 200147, 200015);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (2000593, 200100, 2000588, 5, 'KEYWORD', 0, NULL, 200031);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000594, 200100, 2000588, 6, 'PARAMETER', 0, NULL, 200148, 200015);
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 200100, id, 'FULL', NULL, 'MANUAL' FROM action WHERE code = 'MAT_MUL';
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, return_min_inclusive, return_max_inclusive, precedence, associativity, operator_class_id, evidence) VALUES (200101, 200080, 4, 'Multiple', NULL, 'MAT C = (K) * A', NULL, NULL, NULL, 1, 1, NULL, NULL, NULL, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280400, 'syntax_form', 200101, 200004, '53-61', NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (200149, 200101, 'c', 'NONE', NULL, NULL, 'Matrix that receives the result.', 'MANUAL');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (200150, 200101, 'k', 'NONE', NULL, NULL, 'Any formula, in parentheses.', 'MANUAL');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (200151, 200101, 'a', 'NONE', NULL, NULL, 'Matrix used as the first operand.', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (2000595, 200101, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (2000596, 200101, 2000595, 1, 'KEYWORD', 0, NULL, 200045);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000597, 200101, 2000595, 2, 'PARAMETER', 0, NULL, 200149, 200015);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (2000598, 200101, 2000595, 3, 'KEYWORD', 0, NULL, 200034);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (2000599, 200101, 2000595, 4, 'LITERAL', 0, NULL, '(');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000600, 200101, 2000595, 5, 'PARAMETER', 1, NULL, 200150, 200005);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (2000601, 200101, 2000595, 6, 'LITERAL', 1, NULL, ')');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (2000602, 200101, 2000595, 7, 'KEYWORD', 0, NULL, 200031);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000603, 200101, 2000595, 8, 'PARAMETER', 0, NULL, 200151, 200015);
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 200101, id, 'FULL', NULL, 'MANUAL' FROM action WHERE code = 'MAT_SCALAR';
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, return_min_inclusive, return_max_inclusive, precedence, associativity, operator_class_id, evidence) VALUES (200102, 200080, 5, 'Zero matrix', NULL, 'MAT C = ZER(M,N)', NULL, NULL, NULL, 1, 1, NULL, NULL, NULL, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280401, 'syntax_form', 200102, 200004, '53-61', NULL);
INSERT INTO syntax_difference (form_id, kind, description, evidence) VALUES (200102, 'EXAMPLE', 'The manual prints a worked example (`MAT C = ZER(M,N)`) instead of a general form; the rebuilt syntax names the parts of the statement. Same statement, no behaviour differs.', 'INFERRED');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (200152, 200102, 'c', 'NONE', NULL, NULL, 'Matrix that receives the result.', 'MANUAL');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (200153, 200102, 'm', 'NONE', NULL, NULL, 'Rows (a formula).', 'MANUAL');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (200154, 200102, 'n', 'NONE', NULL, NULL, 'Columns (a formula).', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (2000604, 200102, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (2000605, 200102, 2000604, 1, 'KEYWORD', 0, NULL, 200045);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000606, 200102, 2000604, 2, 'PARAMETER', 0, NULL, 200152, 200015);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (2000607, 200102, 2000604, 3, 'KEYWORD', 0, NULL, 200034);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (2000608, 200102, 2000604, 4, 'KEYWORD', 0, NULL, 200046);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (2000609, 200102, 2000604, 5, 'OPTIONAL', 1, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (2000610, 200102, 2000609, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (2000611, 200102, 2000610, 1, 'LITERAL', 1, NULL, '(');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000612, 200102, 2000610, 2, 'PARAMETER', 1, NULL, 200153, 200005);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (2000613, 200102, 2000610, 3, 'OPTIONAL', 1, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (2000614, 200102, 2000613, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (2000615, 200102, 2000614, 1, 'LITERAL', 1, NULL, ',');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000616, 200102, 2000614, 2, 'PARAMETER', 1, NULL, 200154, 200005);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (2000617, 200102, 2000610, 4, 'LITERAL', 1, NULL, ')');
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 200102, id, 'FULL', NULL, 'MANUAL' FROM action WHERE code = 'MAT_ZERO';
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, return_min_inclusive, return_max_inclusive, precedence, associativity, operator_class_id, evidence) VALUES (200103, 200080, 6, 'Ones', NULL, 'MAT C = CON(M,N)', NULL, NULL, NULL, 1, 1, NULL, NULL, NULL, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280402, 'syntax_form', 200103, 200004, '53-61', NULL);
INSERT INTO syntax_difference (form_id, kind, description, evidence) VALUES (200103, 'EXAMPLE', 'The manual prints a worked example (`MAT C = CON(M,N)`) instead of a general form; the rebuilt syntax names the parts of the statement. Same statement, no behaviour differs.', 'INFERRED');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (200155, 200103, 'c', 'NONE', NULL, NULL, 'Matrix that receives the result.', 'MANUAL');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (200156, 200103, 'm', 'NONE', NULL, NULL, 'Rows (a formula).', 'MANUAL');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (200157, 200103, 'n', 'NONE', NULL, NULL, 'Columns (a formula).', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (2000618, 200103, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (2000619, 200103, 2000618, 1, 'KEYWORD', 0, NULL, 200045);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000620, 200103, 2000618, 2, 'PARAMETER', 0, NULL, 200155, 200015);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (2000621, 200103, 2000618, 3, 'KEYWORD', 0, NULL, 200034);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (2000622, 200103, 2000618, 4, 'KEYWORD', 0, NULL, 200047);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (2000623, 200103, 2000618, 5, 'OPTIONAL', 1, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (2000624, 200103, 2000623, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (2000625, 200103, 2000624, 1, 'LITERAL', 1, NULL, '(');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000626, 200103, 2000624, 2, 'PARAMETER', 1, NULL, 200156, 200005);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (2000627, 200103, 2000624, 3, 'OPTIONAL', 1, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (2000628, 200103, 2000627, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (2000629, 200103, 2000628, 1, 'LITERAL', 1, NULL, ',');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000630, 200103, 2000628, 2, 'PARAMETER', 1, NULL, 200157, 200005);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (2000631, 200103, 2000624, 4, 'LITERAL', 1, NULL, ')');
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 200103, id, 'FULL', NULL, 'MANUAL' FROM action WHERE code = 'MAT_ONES';
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, return_min_inclusive, return_max_inclusive, precedence, associativity, operator_class_id, evidence) VALUES (200104, 200080, 7, 'Identity', NULL, 'MAT C = IDN(N)', NULL, NULL, NULL, 1, 1, NULL, NULL, NULL, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280403, 'syntax_form', 200104, 200004, '53-61', NULL);
INSERT INTO syntax_difference (form_id, kind, description, evidence) VALUES (200104, 'EXAMPLE', 'The manual prints a worked example (`MAT C = IDN(N)`) instead of a general form; the rebuilt syntax names the parts of the statement. Same statement, no behaviour differs.', 'INFERRED');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (200158, 200104, 'c', 'NONE', NULL, NULL, 'Matrix that receives the result.', 'MANUAL');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (200159, 200104, 'n', 'NONE', NULL, NULL, 'Order of the square matrix.', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (2000632, 200104, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (2000633, 200104, 2000632, 1, 'KEYWORD', 0, NULL, 200045);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000634, 200104, 2000632, 2, 'PARAMETER', 0, NULL, 200158, 200015);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (2000635, 200104, 2000632, 3, 'KEYWORD', 0, NULL, 200034);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (2000636, 200104, 2000632, 4, 'KEYWORD', 0, NULL, 200048);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (2000637, 200104, 2000632, 5, 'OPTIONAL', 1, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (2000638, 200104, 2000637, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (2000639, 200104, 2000638, 1, 'LITERAL', 1, NULL, '(');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000640, 200104, 2000638, 2, 'PARAMETER', 1, NULL, 200159, 200005);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (2000641, 200104, 2000638, 3, 'LITERAL', 1, NULL, ')');
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 200104, id, 'FULL', NULL, 'MANUAL' FROM action WHERE code = 'MAT_IDENTITY';
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, return_min_inclusive, return_max_inclusive, precedence, associativity, operator_class_id, evidence) VALUES (200105, 200080, 8, 'Transpose', NULL, 'MAT C = TRN(A)', NULL, NULL, NULL, 1, 1, NULL, NULL, NULL, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280404, 'syntax_form', 200105, 200004, '53-61', NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (200160, 200105, 'c', 'NONE', NULL, NULL, 'Matrix that receives the result.', 'MANUAL');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (200161, 200105, 'a', 'NONE', NULL, NULL, 'Matrix to transform.', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (2000642, 200105, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (2000643, 200105, 2000642, 1, 'KEYWORD', 0, NULL, 200045);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000644, 200105, 2000642, 2, 'PARAMETER', 0, NULL, 200160, 200015);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (2000645, 200105, 2000642, 3, 'KEYWORD', 0, NULL, 200034);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (2000646, 200105, 2000642, 4, 'KEYWORD', 0, NULL, 200049);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (2000647, 200105, 2000642, 5, 'LITERAL', 1, NULL, '(');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000648, 200105, 2000642, 6, 'PARAMETER', 1, NULL, 200161, 200015);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (2000649, 200105, 2000642, 7, 'LITERAL', 1, NULL, ')');
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 200105, id, 'FULL', NULL, 'MANUAL' FROM action WHERE code = 'MAT_TRANSPOSE';
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, return_min_inclusive, return_max_inclusive, precedence, associativity, operator_class_id, evidence) VALUES (200106, 200080, 9, 'Inverse', NULL, 'MAT C = INV(A)', NULL, NULL, NULL, 1, 1, NULL, NULL, NULL, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280405, 'syntax_form', 200106, 200004, '53-61', NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (200162, 200106, 'c', 'NONE', NULL, NULL, 'Matrix that receives the result.', 'MANUAL');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (200163, 200106, 'a', 'NONE', NULL, NULL, 'Matrix to transform.', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (2000650, 200106, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (2000651, 200106, 2000650, 1, 'KEYWORD', 0, NULL, 200045);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000652, 200106, 2000650, 2, 'PARAMETER', 0, NULL, 200162, 200015);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (2000653, 200106, 2000650, 3, 'KEYWORD', 0, NULL, 200034);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (2000654, 200106, 2000650, 4, 'KEYWORD', 0, NULL, 200050);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (2000655, 200106, 2000650, 5, 'LITERAL', 1, NULL, '(');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000656, 200106, 2000650, 6, 'PARAMETER', 1, NULL, 200163, 200015);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (2000657, 200106, 2000650, 7, 'LITERAL', 1, NULL, ')');
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 200106, id, 'FULL', NULL, 'MANUAL' FROM action WHERE code = 'MAT_INVERSE';
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, return_min_inclusive, return_max_inclusive, precedence, associativity, operator_class_id, evidence) VALUES (200107, 200080, 10, 'Copy', NULL, 'MAT B = A', NULL, NULL, NULL, 1, 1, NULL, NULL, NULL, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280406, 'syntax_form', 200107, 200004, '53-61', NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (200164, 200107, 'b', 'NONE', NULL, NULL, 'Matrix used as the second operand.', 'MANUAL');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (200165, 200107, 'a', 'NONE', NULL, NULL, 'Matrix used as the first operand.', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (2000658, 200107, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (2000659, 200107, 2000658, 1, 'KEYWORD', 0, NULL, 200045);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000660, 200107, 2000658, 2, 'PARAMETER', 0, NULL, 200164, 200015);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (2000661, 200107, 2000658, 3, 'KEYWORD', 0, NULL, 200034);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000662, 200107, 2000658, 4, 'PARAMETER', 0, NULL, 200165, 200015);
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 200107, id, 'FULL', NULL, 'MANUAL' FROM action WHERE code = 'MAT_COPY';
INSERT INTO entry_error (entry_id, form_id, parameter_id, error_code, operation, cause, verified, position, evidence) VALUES (200080, NULL, NULL, 'DIMENSION_ERROR', 'ADD', 'The dimensions of the matrices do not agree.', 0, 1, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280407, 'entry_error', last_insert_rowid(), 200004, NULL, NULL);
INSERT INTO entry_error (entry_id, form_id, parameter_id, error_code, operation, cause, verified, position, evidence) VALUES (200080, 200100, NULL, 'ILLEGAL_MAT_MULTIPLE', 'ADD', 'The result is also a factor: MAT A = A * B.', 0, 2, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280408, 'entry_error', last_insert_rowid(), 200004, NULL, NULL);
INSERT INTO entry_error (entry_id, form_id, parameter_id, error_code, operation, cause, verified, position, evidence) VALUES (200080, 200105, NULL, 'ILLEGAL_MAT_TRANSPOSE', 'ADD', 'MAT A = TRN(A).', 0, 3, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280409, 'entry_error', last_insert_rowid(), 200004, NULL, NULL);
INSERT INTO entry_error (entry_id, form_id, parameter_id, error_code, operation, cause, verified, position, evidence) VALUES (200080, NULL, NULL, 'ILLEGAL_MAT_FUNCTION', 'ADD', 'A MAT function other than the legal ones. [4] p. 72; ch. 2', 0, 4, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280410, 'entry_error', last_insert_rowid(), 200004, NULL, NULL);
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (200080, 200100, 1, 'Product', 'Multiplies two 2 by 2 matrices read from DATA and prints the product.', '10 DIM A(2,2), B(2,2), C(2,2)
20 MAT READ A, B
30 MAT C = A * B
40 MAT PRINT C
50 DATA 1,2,3,4, 1,0,0,1
60 END', ' 1             2

 3             4', 0, 'INFERRED');
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (200080, 200106, 2, 'Inverse', 'The inverse of a diagonal matrix has the inverse of each element on the diagonal.', '10 DIM A(2,2), B(2,2)
20 MAT READ A
30 MAT B = INV(A)
40 MAT PRINT B
50 DATA 2,0,0,4
60 END', ' .5            0

 0             .25', 0, 'INFERRED');
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (200080, 200098, 3, 'Sum', 'Adds two 2 by 2 matrices read from the data and prints the sum.', '10 DIM A(2,2), B(2,2), C(2,2)
20 MAT READ A, B
30 MAT C = A + B
40 MAT PRINT C
50 DATA 1,2,3,4,10,20,30,40
60 END', ' 11             22

 33             44', 0, 'INFERRED');
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (200080, 200099, 4, 'Difference', 'Subtracts the first matrix from the second element by element and prints the difference.', '10 DIM A(2,2), B(2,2), C(2,2)
20 MAT READ A, B
30 MAT C = B - A
40 MAT PRINT C
50 DATA 1,2,3,4,10,20,30,40
60 END', ' 9              18

 27             36', 0, 'INFERRED');
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (200080, 200101, 5, 'Multiple', 'Multiplies every element of the matrix by 2 with MAT C = (2) * A.', '10 DIM A(2,2), C(2,2)
20 MAT READ A
30 MAT C = (2) * A
40 MAT PRINT C
50 DATA 1,2,3,4
60 END', ' 2              4

 6              8', 0, 'INFERRED');
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (200080, 200102, 6, 'Zero matrix', 'ZER(2,3) fills a matrix of 2 rows and 3 columns with zeros.', '10 DIM C(2,3)
20 MAT C = ZER(2,3)
30 MAT PRINT C
40 END', ' 0              0              0

 0              0              0', 0, 'INFERRED');
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (200080, 200103, 7, 'Ones', 'CON(2,2) fills a 2 by 2 matrix with ones.', '10 DIM C(2,2)
20 MAT C = CON(2,2)
30 MAT PRINT C
40 END', ' 1              1

 1              1', 0, 'INFERRED');
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (200080, 200104, 8, 'Identity', 'IDN(3) makes the 3 by 3 identity matrix: ones on the diagonal, zeros elsewhere.', '10 DIM C(3,3)
20 MAT C = IDN(3)
30 MAT PRINT C
40 END', ' 1              0              0

 0              1              0

 0              0              1', 0, 'INFERRED');
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (200080, 200105, 9, 'Transpose', 'TRN turns the 2 by 3 matrix into a 3 by 2 one: the rows become columns.', '10 DIM A(2,3), C(3,2)
20 MAT READ A
30 MAT C = TRN(A)
40 MAT PRINT C
50 DATA 1,2,3,4,5,6
60 END', ' 1              4

 2              5

 3              6', 0, 'INFERRED');
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (200080, 200107, 10, 'Copy', 'MAT B = A copies every element of A into B.', '10 DIM A(2,2), B(2,2)
20 MAT READ A
30 MAT B = A
40 MAT PRINT B
50 DATA 1,2,3,4
60 END', ' 1              2

 3              4', 0, 'INFERRED');

-- = (OPERATOR)
INSERT INTO entry (id, layer_id, name, category_id, operation, redefines_id, description, difference_notes, notes, no_errors, usage_mode, evidence) VALUES (200081, 200004, '=', 4, 'REPLACE', 200032, 'Equal: only in the relation of IF...THEN.', 'Also between two strings.', 'Strings are compared in alphabetical order, trailing blanks ignored [4] p. 65.', 0, 'PROGRAM', 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280411, 'entry', 200081, 200004, '12, 65', NULL);
INSERT INTO test_limit (id, machine_id, entry_id, ceiling, evidence, reason) VALUES (286064, 200003, 200081, 'MANUAL', 'INFERRED', 'DTSS-Win runs the compiler of February 1965, older than the 4th edition (January 1968) of the GE-635: the entry cannot be tested on it.');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, return_min_inclusive, return_max_inclusive, precedence, associativity, returns_value, operator_class_id, evidence) VALUES (200108, 200081, 1, 'Between numbers', NULL, NULL, NULL, NULL, NULL, 1, 1, 1, NULL, 0, 6, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280412, 'syntax_form', 200108, 200004, '12, 65', NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (200166, 200108, 'left', 'NONE', NULL, NULL, 'Left operand.', 'MANUAL');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (200167, 200108, 'right', 'NONE', NULL, NULL, 'Right operand.', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (2000663, 200108, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000664, 200108, 2000663, 1, 'PARAMETER', 0, NULL, 200166, 200005);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (2000665, 200108, 2000663, 2, 'KEYWORD', 0, NULL, 200034);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000666, 200108, 2000663, 3, 'PARAMETER', 0, NULL, 200167, 200005);
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 200108, id, 'FULL', NULL, 'MANUAL' FROM action WHERE code = 'OP_EQ';
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, return_min_inclusive, return_max_inclusive, precedence, associativity, returns_value, operator_class_id, evidence) VALUES (200109, 200081, 2, 'Between strings', NULL, NULL, NULL, NULL, NULL, 1, 1, 1, NULL, 0, 6, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280413, 'syntax_form', 200109, 200004, '65', NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (200168, 200109, 'left', 'NONE', NULL, NULL, 'Left operand.', 'MANUAL');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (200169, 200109, 'right', 'NONE', NULL, NULL, 'Right operand.', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (2000667, 200109, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000668, 200109, 2000667, 1, 'PARAMETER', 0, NULL, 200168, 200017);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (2000669, 200109, 2000667, 2, 'KEYWORD', 0, NULL, 200034);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000670, 200109, 2000667, 3, 'PARAMETER', 0, NULL, 200169, 200017);
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 200109, id, 'FULL', NULL, 'MANUAL' FROM action WHERE code = 'OP_STR_EQ';
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (200081, 200108, 1, 'Equal', 'The relation holds between the numbers 2 and 2, so the program prints YES.', '10 IF 2 = 2 THEN 40
20 PRINT "NO"
30 GO TO 99
40 PRINT "YES"
99 END', 'YES', 0, 'INFERRED');
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (200081, 200109, 2, 'Equal, strings', 'Trailing blanks do not count, so "ABC " equals "ABC" and the program prints YES.', '10 LET A$ = "ABC "
20 LET B$ = "ABC"
30 IF A$ = B$ THEN 60
40 PRINT "NO"
50 GO TO 99
60 PRINT "YES"
99 END', 'YES', 0, 'INFERRED');

-- <> (OPERATOR)
INSERT INTO entry (id, layer_id, name, category_id, operation, redefines_id, description, difference_notes, notes, no_errors, usage_mode, evidence) VALUES (200082, 200004, '<>', 4, 'REPLACE', 200033, 'Not equal: only in the relation of IF...THEN.', 'Also between two strings.', 'Strings are compared in alphabetical order, trailing blanks ignored [4] p. 65.', 0, 'PROGRAM', 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280414, 'entry', 200082, 200004, '12, 65', NULL);
INSERT INTO test_limit (id, machine_id, entry_id, ceiling, evidence, reason) VALUES (286065, 200003, 200082, 'MANUAL', 'INFERRED', 'DTSS-Win runs the compiler of February 1965, older than the 4th edition (January 1968) of the GE-635: the entry cannot be tested on it.');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, return_min_inclusive, return_max_inclusive, precedence, associativity, returns_value, operator_class_id, evidence) VALUES (200110, 200082, 1, 'Between numbers', NULL, NULL, NULL, NULL, NULL, 1, 1, 1, NULL, 0, 6, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280415, 'syntax_form', 200110, 200004, '12, 65', NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (200170, 200110, 'left', 'NONE', NULL, NULL, 'Left operand.', 'MANUAL');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (200171, 200110, 'right', 'NONE', NULL, NULL, 'Right operand.', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (2000671, 200110, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000672, 200110, 2000671, 1, 'PARAMETER', 0, NULL, 200170, 200005);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (2000673, 200110, 2000671, 2, 'KEYWORD', 0, NULL, 200039);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000674, 200110, 2000671, 3, 'PARAMETER', 0, NULL, 200171, 200005);
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 200110, id, 'FULL', NULL, 'MANUAL' FROM action WHERE code = 'OP_NE';
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, return_min_inclusive, return_max_inclusive, precedence, associativity, returns_value, operator_class_id, evidence) VALUES (200111, 200082, 2, 'Between strings', NULL, NULL, NULL, NULL, NULL, 1, 1, 1, NULL, 0, 6, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280416, 'syntax_form', 200111, 200004, '65', NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (200172, 200111, 'left', 'NONE', NULL, NULL, 'Left operand.', 'MANUAL');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (200173, 200111, 'right', 'NONE', NULL, NULL, 'Right operand.', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (2000675, 200111, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000676, 200111, 2000675, 1, 'PARAMETER', 0, NULL, 200172, 200017);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (2000677, 200111, 2000675, 2, 'KEYWORD', 0, NULL, 200039);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000678, 200111, 2000675, 3, 'PARAMETER', 0, NULL, 200173, 200017);
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 200111, id, 'FULL', NULL, 'MANUAL' FROM action WHERE code = 'OP_STR_NE';
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (200082, 200110, 1, 'Not equal', 'The relation holds between the numbers 1 and 2, so the program prints YES.', '10 IF 1 <> 2 THEN 40
20 PRINT "NO"
30 GO TO 99
40 PRINT "YES"
99 END', 'YES', 0, 'INFERRED');
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (200082, 200111, 2, 'Not equal, strings', 'Strings that differ in the last letter are not equal, so the program prints YES.', '10 LET A$ = "ABC"
20 LET B$ = "ABD"
30 IF A$ <> B$ THEN 60
40 PRINT "NO"
50 GO TO 99
60 PRINT "YES"
99 END', 'YES', 0, 'INFERRED');

-- > (OPERATOR)
INSERT INTO entry (id, layer_id, name, category_id, operation, redefines_id, description, difference_notes, notes, no_errors, usage_mode, evidence) VALUES (200083, 200004, '>', 4, 'REPLACE', 200034, 'Greater than: only in the relation of IF...THEN.', 'Also between two strings.', 'Strings are compared in alphabetical order, trailing blanks ignored [4] p. 65.', 0, 'PROGRAM', 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280417, 'entry', 200083, 200004, '12, 65', NULL);
INSERT INTO test_limit (id, machine_id, entry_id, ceiling, evidence, reason) VALUES (286066, 200003, 200083, 'MANUAL', 'INFERRED', 'DTSS-Win runs the compiler of February 1965, older than the 4th edition (January 1968) of the GE-635: the entry cannot be tested on it.');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, return_min_inclusive, return_max_inclusive, precedence, associativity, returns_value, operator_class_id, evidence) VALUES (200112, 200083, 1, 'Between numbers', NULL, NULL, NULL, NULL, NULL, 1, 1, 1, NULL, 0, 6, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280418, 'syntax_form', 200112, 200004, '12, 65', NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (200174, 200112, 'left', 'NONE', NULL, NULL, 'Left operand.', 'MANUAL');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (200175, 200112, 'right', 'NONE', NULL, NULL, 'Right operand.', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (2000679, 200112, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000680, 200112, 2000679, 1, 'PARAMETER', 0, NULL, 200174, 200005);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (2000681, 200112, 2000679, 2, 'KEYWORD', 0, NULL, 200037);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000682, 200112, 2000679, 3, 'PARAMETER', 0, NULL, 200175, 200005);
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 200112, id, 'FULL', NULL, 'MANUAL' FROM action WHERE code = 'OP_GT';
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, return_min_inclusive, return_max_inclusive, precedence, associativity, returns_value, operator_class_id, evidence) VALUES (200113, 200083, 2, 'Between strings', NULL, NULL, NULL, NULL, NULL, 1, 1, 1, NULL, 0, 6, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280419, 'syntax_form', 200113, 200004, '65', NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (200176, 200113, 'left', 'NONE', NULL, NULL, 'Left operand.', 'MANUAL');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (200177, 200113, 'right', 'NONE', NULL, NULL, 'Right operand.', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (2000683, 200113, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000684, 200113, 2000683, 1, 'PARAMETER', 0, NULL, 200176, 200017);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (2000685, 200113, 2000683, 2, 'KEYWORD', 0, NULL, 200037);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000686, 200113, 2000683, 3, 'PARAMETER', 0, NULL, 200177, 200017);
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 200113, id, 'FULL', NULL, 'MANUAL' FROM action WHERE code = 'OP_STR_GT';
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (200083, 200112, 1, 'Greater than', 'The relation holds between the numbers 3 and 2, so the program prints YES.', '10 IF 3 > 2 THEN 40
20 PRINT "NO"
30 GO TO 99
40 PRINT "YES"
99 END', 'YES', 0, 'INFERRED');
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (200083, 200113, 2, 'Greater than, strings', 'B comes after A in alphabetical order, so A$ > B$ is true and the program prints YES.', '10 LET A$ = "B"
20 LET B$ = "A"
30 IF A$ > B$ THEN 60
40 PRINT "NO"
50 GO TO 99
60 PRINT "YES"
99 END', 'YES', 0, 'INFERRED');

-- >= (OPERATOR)
INSERT INTO entry (id, layer_id, name, category_id, operation, redefines_id, description, difference_notes, notes, no_errors, usage_mode, evidence) VALUES (200084, 200004, '>=', 4, 'REPLACE', 200035, 'Greater than or equal: only in the relation of IF...THEN.', 'Also between two strings.', 'Strings are compared in alphabetical order, trailing blanks ignored [4] p. 65.', 0, 'PROGRAM', 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280420, 'entry', 200084, 200004, '12, 65', NULL);
INSERT INTO test_limit (id, machine_id, entry_id, ceiling, evidence, reason) VALUES (286067, 200003, 200084, 'MANUAL', 'INFERRED', 'DTSS-Win runs the compiler of February 1965, older than the 4th edition (January 1968) of the GE-635: the entry cannot be tested on it.');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, return_min_inclusive, return_max_inclusive, precedence, associativity, returns_value, operator_class_id, evidence) VALUES (200114, 200084, 1, 'Between numbers', NULL, NULL, NULL, NULL, NULL, 1, 1, 1, NULL, 0, 6, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280421, 'syntax_form', 200114, 200004, '12, 65', NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (200178, 200114, 'left', 'NONE', NULL, NULL, 'Left operand.', 'MANUAL');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (200179, 200114, 'right', 'NONE', NULL, NULL, 'Right operand.', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (2000687, 200114, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000688, 200114, 2000687, 1, 'PARAMETER', 0, NULL, 200178, 200005);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (2000689, 200114, 2000687, 2, 'KEYWORD', 0, NULL, 200038);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000690, 200114, 2000687, 3, 'PARAMETER', 0, NULL, 200179, 200005);
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 200114, id, 'FULL', NULL, 'MANUAL' FROM action WHERE code = 'OP_GE';
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, return_min_inclusive, return_max_inclusive, precedence, associativity, returns_value, operator_class_id, evidence) VALUES (200115, 200084, 2, 'Between strings', NULL, NULL, NULL, NULL, NULL, 1, 1, 1, NULL, 0, 6, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280422, 'syntax_form', 200115, 200004, '65', NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (200180, 200115, 'left', 'NONE', NULL, NULL, 'Left operand.', 'MANUAL');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (200181, 200115, 'right', 'NONE', NULL, NULL, 'Right operand.', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (2000691, 200115, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000692, 200115, 2000691, 1, 'PARAMETER', 0, NULL, 200180, 200017);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (2000693, 200115, 2000691, 2, 'KEYWORD', 0, NULL, 200038);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000694, 200115, 2000691, 3, 'PARAMETER', 0, NULL, 200181, 200017);
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 200115, id, 'FULL', NULL, 'MANUAL' FROM action WHERE code = 'OP_STR_GE';
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (200084, 200114, 1, 'Greater than or equal', 'The relation holds between the numbers 2 and 2, so the program prints YES.', '10 IF 2 >= 2 THEN 40
20 PRINT "NO"
30 GO TO 99
40 PRINT "YES"
99 END', 'YES', 0, 'INFERRED');
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (200084, 200115, 2, 'Greater than or equal, strings', 'Equal strings satisfy >=, so the program prints YES.', '10 LET A$ = "B"
20 LET B$ = "B"
30 IF A$ >= B$ THEN 60
40 PRINT "NO"
50 GO TO 99
60 PRINT "YES"
99 END', 'YES', 0, 'INFERRED');

-- < (OPERATOR)
INSERT INTO entry (id, layer_id, name, category_id, operation, redefines_id, description, difference_notes, notes, no_errors, usage_mode, evidence) VALUES (200085, 200004, '<', 4, 'REPLACE', 200036, 'Less than: only in the relation of IF...THEN.', 'Also between two strings.', 'Strings are compared in alphabetical order, trailing blanks ignored [4] p. 65.', 0, 'PROGRAM', 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280423, 'entry', 200085, 200004, '12, 65', NULL);
INSERT INTO test_limit (id, machine_id, entry_id, ceiling, evidence, reason) VALUES (286068, 200003, 200085, 'MANUAL', 'INFERRED', 'DTSS-Win runs the compiler of February 1965, older than the 4th edition (January 1968) of the GE-635: the entry cannot be tested on it.');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, return_min_inclusive, return_max_inclusive, precedence, associativity, returns_value, operator_class_id, evidence) VALUES (200116, 200085, 1, 'Between numbers', NULL, NULL, NULL, NULL, NULL, 1, 1, 1, NULL, 0, 6, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280424, 'syntax_form', 200116, 200004, '12, 65', NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (200182, 200116, 'left', 'NONE', NULL, NULL, 'Left operand.', 'MANUAL');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (200183, 200116, 'right', 'NONE', NULL, NULL, 'Right operand.', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (2000695, 200116, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000696, 200116, 2000695, 1, 'PARAMETER', 0, NULL, 200182, 200005);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (2000697, 200116, 2000695, 2, 'KEYWORD', 0, NULL, 200035);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000698, 200116, 2000695, 3, 'PARAMETER', 0, NULL, 200183, 200005);
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 200116, id, 'FULL', NULL, 'MANUAL' FROM action WHERE code = 'OP_LT';
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, return_min_inclusive, return_max_inclusive, precedence, associativity, returns_value, operator_class_id, evidence) VALUES (200117, 200085, 2, 'Between strings', NULL, NULL, NULL, NULL, NULL, 1, 1, 1, NULL, 0, 6, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280425, 'syntax_form', 200117, 200004, '65', NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (200184, 200117, 'left', 'NONE', NULL, NULL, 'Left operand.', 'MANUAL');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (200185, 200117, 'right', 'NONE', NULL, NULL, 'Right operand.', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (2000699, 200117, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000700, 200117, 2000699, 1, 'PARAMETER', 0, NULL, 200184, 200017);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (2000701, 200117, 2000699, 2, 'KEYWORD', 0, NULL, 200035);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000702, 200117, 2000699, 3, 'PARAMETER', 0, NULL, 200185, 200017);
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 200117, id, 'FULL', NULL, 'MANUAL' FROM action WHERE code = 'OP_STR_LT';
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (200085, 200116, 1, 'Less than', 'The relation holds between the numbers 1 and 2, so the program prints YES.', '10 IF 1 < 2 THEN 40
20 PRINT "NO"
30 GO TO 99
40 PRINT "YES"
99 END', 'YES', 0, 'INFERRED');
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (200085, 200117, 2, 'Less than, strings', 'A comes before B in alphabetical order, so A$ < B$ is true and the program prints YES.', '10 LET A$ = "A"
20 LET B$ = "B"
30 IF A$ < B$ THEN 60
40 PRINT "NO"
50 GO TO 99
60 PRINT "YES"
99 END', 'YES', 0, 'INFERRED');

-- <= (OPERATOR)
INSERT INTO entry (id, layer_id, name, category_id, operation, redefines_id, description, difference_notes, notes, no_errors, usage_mode, evidence) VALUES (200086, 200004, '<=', 4, 'REPLACE', 200037, 'Less than or equal: only in the relation of IF...THEN.', 'Also between two strings.', 'Strings are compared in alphabetical order, trailing blanks ignored [4] p. 65.', 0, 'PROGRAM', 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280426, 'entry', 200086, 200004, '12, 65', NULL);
INSERT INTO test_limit (id, machine_id, entry_id, ceiling, evidence, reason) VALUES (286069, 200003, 200086, 'MANUAL', 'INFERRED', 'DTSS-Win runs the compiler of February 1965, older than the 4th edition (January 1968) of the GE-635: the entry cannot be tested on it.');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, return_min_inclusive, return_max_inclusive, precedence, associativity, returns_value, operator_class_id, evidence) VALUES (200118, 200086, 1, 'Between numbers', NULL, NULL, NULL, NULL, NULL, 1, 1, 1, NULL, 0, 6, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280427, 'syntax_form', 200118, 200004, '12, 65', NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (200186, 200118, 'left', 'NONE', NULL, NULL, 'Left operand.', 'MANUAL');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (200187, 200118, 'right', 'NONE', NULL, NULL, 'Right operand.', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (2000703, 200118, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000704, 200118, 2000703, 1, 'PARAMETER', 0, NULL, 200186, 200005);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (2000705, 200118, 2000703, 2, 'KEYWORD', 0, NULL, 200036);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000706, 200118, 2000703, 3, 'PARAMETER', 0, NULL, 200187, 200005);
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 200118, id, 'FULL', NULL, 'MANUAL' FROM action WHERE code = 'OP_LE';
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, return_min_inclusive, return_max_inclusive, precedence, associativity, returns_value, operator_class_id, evidence) VALUES (200119, 200086, 2, 'Between strings', NULL, NULL, NULL, NULL, NULL, 1, 1, 1, NULL, 0, 6, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280428, 'syntax_form', 200119, 200004, '65', NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (200188, 200119, 'left', 'NONE', NULL, NULL, 'Left operand.', 'MANUAL');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (200189, 200119, 'right', 'NONE', NULL, NULL, 'Right operand.', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (2000707, 200119, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000708, 200119, 2000707, 1, 'PARAMETER', 0, NULL, 200188, 200017);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (2000709, 200119, 2000707, 2, 'KEYWORD', 0, NULL, 200036);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000710, 200119, 2000707, 3, 'PARAMETER', 0, NULL, 200189, 200017);
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 200119, id, 'FULL', NULL, 'MANUAL' FROM action WHERE code = 'OP_STR_LE';
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (200086, 200118, 1, 'Less than or equal', 'The relation holds between the numbers 2 and 2, so the program prints YES.', '10 IF 2 <= 2 THEN 40
20 PRINT "NO"
30 GO TO 99
40 PRINT "YES"
99 END', 'YES', 0, 'INFERRED');
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (200086, 200119, 2, 'Less than or equal, strings', 'Equal strings satisfy <=, so the program prints YES.', '10 LET A$ = "A"
20 LET B$ = "A"
30 IF A$ <= B$ THEN 60
40 PRINT "NO"
50 GO TO 99
60 PRINT "YES"
99 END', 'YES', 0, 'INFERRED');

INSERT INTO reference (entry_id, related_entry_id, kind) VALUES (200068, 200006, 'SEE_ALSO');
INSERT INTO reference (entry_id, related_entry_id, kind) VALUES (200069, 200074, 'SEE_ALSO');
INSERT INTO reference (entry_id, related_entry_id, kind) VALUES (200076, 200062, 'SEE_ALSO');
INSERT INTO reference (entry_id, related_entry_id, kind) VALUES (200079, 200077, 'SEE_ALSO');
INSERT INTO reference (entry_id, related_entry_id, kind) VALUES (200080, 200078, 'SEE_ALSO');
INSERT INTO reference (entry_id, related_entry_id, kind) VALUES (200073, 200014, 'SEE_ALSO');
INSERT INTO reference (entry_id, related_entry_id, kind) VALUES (200075, 200017, 'SEE_ALSO');
INSERT INTO block_structure (id, layer_id, code, name, kind_id, operation, redefines_id, evidence) SELECT 208005, 200004, 'DEF_FNEND', 'DEF...FNEND multi-line function', id, 'ADD', NULL, 'MANUAL' FROM control_structure_kind WHERE code = 'USER_FUNCTION';
INSERT INTO block_structure_part (id, structure_id, position, role, entry_id, form_id, evidence) VALUES (208109, 208005, 1, 'OPEN', 200071, 200089, 'MANUAL');
INSERT INTO block_structure_part (id, structure_id, position, role, entry_id, form_id, evidence) VALUES (208110, 208005, 2, 'CLOSE', 200072, NULL, 'MANUAL');
INSERT INTO open_question (layer_id, position, question) VALUES (200004, 1, 'DEF: can a function have more than one argument in the 4th edition? Maximum string length (strings over 60 characters need a DIM)? GOSUB and FOR nesting limits?');

-- ================= layer DARTMOUTH_CARD_layer
INSERT INTO key_code (id, layer_id, key, modifier, operation, redefines_id, evidence) VALUES (203500, 200005, 'A', NULL, 'REMOVE', 203000, 'MANUAL');
INSERT INTO key_code (id, layer_id, key, modifier, operation, redefines_id, evidence) VALUES (203501, 200005, 'A', 'CTRL', 'REMOVE', 203001, 'MANUAL');
INSERT INTO key_code (id, layer_id, key, modifier, operation, redefines_id, evidence) VALUES (203502, 200005, 'B', NULL, 'REMOVE', 203002, 'MANUAL');
INSERT INTO key_code (id, layer_id, key, modifier, operation, redefines_id, evidence) VALUES (203503, 200005, 'B', 'CTRL', 'REMOVE', 203003, 'MANUAL');
INSERT INTO key_code (id, layer_id, key, modifier, operation, redefines_id, evidence) VALUES (203504, 200005, 'C', NULL, 'REMOVE', 203004, 'MANUAL');
INSERT INTO key_code (id, layer_id, key, modifier, operation, redefines_id, evidence) VALUES (203505, 200005, 'C', 'CTRL', 'REMOVE', 203005, 'MANUAL');
INSERT INTO key_code (id, layer_id, key, modifier, operation, redefines_id, evidence) VALUES (203506, 200005, 'D', NULL, 'REMOVE', 203006, 'MANUAL');
INSERT INTO key_code (id, layer_id, key, modifier, operation, redefines_id, evidence) VALUES (203507, 200005, 'D', 'CTRL', 'REMOVE', 203007, 'MANUAL');
INSERT INTO key_code (id, layer_id, key, modifier, operation, redefines_id, evidence) VALUES (203508, 200005, 'E', NULL, 'REMOVE', 203008, 'MANUAL');
INSERT INTO key_code (id, layer_id, key, modifier, operation, redefines_id, evidence) VALUES (203509, 200005, 'E', 'CTRL', 'REMOVE', 203009, 'MANUAL');
INSERT INTO key_code (id, layer_id, key, modifier, operation, redefines_id, evidence) VALUES (203510, 200005, 'F', NULL, 'REMOVE', 203010, 'MANUAL');
INSERT INTO key_code (id, layer_id, key, modifier, operation, redefines_id, evidence) VALUES (203511, 200005, 'F', 'CTRL', 'REMOVE', 203011, 'MANUAL');
INSERT INTO key_code (id, layer_id, key, modifier, operation, redefines_id, evidence) VALUES (203512, 200005, 'G', NULL, 'REMOVE', 203012, 'MANUAL');
INSERT INTO key_code (id, layer_id, key, modifier, operation, redefines_id, evidence) VALUES (203513, 200005, 'G', 'CTRL', 'REMOVE', 203013, 'MANUAL');
INSERT INTO key_code (id, layer_id, key, modifier, operation, redefines_id, evidence) VALUES (203514, 200005, 'H', NULL, 'REMOVE', 203014, 'MANUAL');
INSERT INTO key_code (id, layer_id, key, modifier, operation, redefines_id, evidence) VALUES (203515, 200005, 'H', 'CTRL', 'REMOVE', 203015, 'MANUAL');
INSERT INTO key_code (id, layer_id, key, modifier, operation, redefines_id, evidence) VALUES (203516, 200005, 'I', NULL, 'REMOVE', 203016, 'MANUAL');
INSERT INTO key_code (id, layer_id, key, modifier, operation, redefines_id, evidence) VALUES (203517, 200005, 'I', 'CTRL', 'REMOVE', 203017, 'MANUAL');
INSERT INTO key_code (id, layer_id, key, modifier, operation, redefines_id, evidence) VALUES (203518, 200005, 'J', NULL, 'REMOVE', 203018, 'MANUAL');
INSERT INTO key_code (id, layer_id, key, modifier, operation, redefines_id, evidence) VALUES (203519, 200005, 'J', 'CTRL', 'REMOVE', 203019, 'MANUAL');
INSERT INTO key_code (id, layer_id, key, modifier, operation, redefines_id, evidence) VALUES (203520, 200005, 'K', NULL, 'REMOVE', 203020, 'MANUAL');
INSERT INTO key_code (id, layer_id, key, modifier, operation, redefines_id, evidence) VALUES (203521, 200005, 'K', 'CTRL', 'REMOVE', 203021, 'MANUAL');
INSERT INTO key_code (id, layer_id, key, modifier, operation, redefines_id, evidence) VALUES (203522, 200005, 'K', 'SHIFT', 'REMOVE', 203022, 'MANUAL');
INSERT INTO key_code (id, layer_id, key, modifier, operation, redefines_id, evidence) VALUES (203523, 200005, 'K', 'SHIFT + CTRL', 'REMOVE', 203023, 'MANUAL');
INSERT INTO key_code (id, layer_id, key, modifier, operation, redefines_id, evidence) VALUES (203524, 200005, 'L', NULL, 'REMOVE', 203024, 'MANUAL');
INSERT INTO key_code (id, layer_id, key, modifier, operation, redefines_id, evidence) VALUES (203525, 200005, 'L', 'CTRL', 'REMOVE', 203025, 'MANUAL');
INSERT INTO key_code (id, layer_id, key, modifier, operation, redefines_id, evidence) VALUES (203526, 200005, 'L', 'SHIFT', 'REMOVE', 203026, 'MANUAL');
INSERT INTO key_code (id, layer_id, key, modifier, operation, redefines_id, evidence) VALUES (203527, 200005, 'L', 'SHIFT + CTRL', 'REMOVE', 203027, 'MANUAL');
INSERT INTO key_code (id, layer_id, key, modifier, operation, redefines_id, evidence) VALUES (203528, 200005, 'M', NULL, 'REMOVE', 203028, 'MANUAL');
INSERT INTO key_code (id, layer_id, key, modifier, operation, redefines_id, evidence) VALUES (203529, 200005, 'M', 'CTRL', 'REMOVE', 203029, 'MANUAL');
INSERT INTO key_code (id, layer_id, key, modifier, operation, redefines_id, evidence) VALUES (203530, 200005, 'M', 'SHIFT', 'REMOVE', 203030, 'MANUAL');
INSERT INTO key_code (id, layer_id, key, modifier, operation, redefines_id, evidence) VALUES (203531, 200005, 'M', 'SHIFT + CTRL', 'REMOVE', 203031, 'MANUAL');
INSERT INTO key_code (id, layer_id, key, modifier, operation, redefines_id, evidence) VALUES (203532, 200005, 'N', NULL, 'REMOVE', 203032, 'MANUAL');
INSERT INTO key_code (id, layer_id, key, modifier, operation, redefines_id, evidence) VALUES (203533, 200005, 'N', 'CTRL', 'REMOVE', 203033, 'MANUAL');
INSERT INTO key_code (id, layer_id, key, modifier, operation, redefines_id, evidence) VALUES (203534, 200005, 'N', 'SHIFT', 'REMOVE', 203034, 'MANUAL');
INSERT INTO key_code (id, layer_id, key, modifier, operation, redefines_id, evidence) VALUES (203535, 200005, 'N', 'SHIFT + CTRL', 'REMOVE', 203035, 'MANUAL');
INSERT INTO key_code (id, layer_id, key, modifier, operation, redefines_id, evidence) VALUES (203536, 200005, 'O', NULL, 'REMOVE', 203036, 'MANUAL');
INSERT INTO key_code (id, layer_id, key, modifier, operation, redefines_id, evidence) VALUES (203537, 200005, 'O', 'CTRL', 'REMOVE', 203037, 'MANUAL');
INSERT INTO key_code (id, layer_id, key, modifier, operation, redefines_id, evidence) VALUES (203538, 200005, 'O', 'SHIFT', 'REMOVE', 203038, 'MANUAL');
INSERT INTO key_code (id, layer_id, key, modifier, operation, redefines_id, evidence) VALUES (203539, 200005, 'O', 'SHIFT + CTRL', 'REMOVE', 203039, 'MANUAL');
INSERT INTO key_code (id, layer_id, key, modifier, operation, redefines_id, evidence) VALUES (203540, 200005, 'P', NULL, 'REMOVE', 203040, 'MANUAL');
INSERT INTO key_code (id, layer_id, key, modifier, operation, redefines_id, evidence) VALUES (203541, 200005, 'P', 'CTRL', 'REMOVE', 203041, 'MANUAL');
INSERT INTO key_code (id, layer_id, key, modifier, operation, redefines_id, evidence) VALUES (203542, 200005, 'P', 'SHIFT', 'REMOVE', 203042, 'MANUAL');
INSERT INTO key_code (id, layer_id, key, modifier, operation, redefines_id, evidence) VALUES (203543, 200005, 'P', 'SHIFT + CTRL', 'REMOVE', 203043, 'MANUAL');
INSERT INTO key_code (id, layer_id, key, modifier, operation, redefines_id, evidence) VALUES (203544, 200005, 'Q', NULL, 'REMOVE', 203044, 'MANUAL');
INSERT INTO key_code (id, layer_id, key, modifier, operation, redefines_id, evidence) VALUES (203545, 200005, 'Q', 'CTRL', 'REMOVE', 203045, 'MANUAL');
INSERT INTO key_code (id, layer_id, key, modifier, operation, redefines_id, evidence) VALUES (203546, 200005, 'R', NULL, 'REMOVE', 203046, 'MANUAL');
INSERT INTO key_code (id, layer_id, key, modifier, operation, redefines_id, evidence) VALUES (203547, 200005, 'R', 'CTRL', 'REMOVE', 203047, 'MANUAL');
INSERT INTO key_code (id, layer_id, key, modifier, operation, redefines_id, evidence) VALUES (203548, 200005, 'S', NULL, 'REMOVE', 203048, 'MANUAL');
INSERT INTO key_code (id, layer_id, key, modifier, operation, redefines_id, evidence) VALUES (203549, 200005, 'S', 'CTRL', 'REMOVE', 203049, 'MANUAL');
INSERT INTO key_code (id, layer_id, key, modifier, operation, redefines_id, evidence) VALUES (203550, 200005, 'T', NULL, 'REMOVE', 203050, 'MANUAL');
INSERT INTO key_code (id, layer_id, key, modifier, operation, redefines_id, evidence) VALUES (203551, 200005, 'T', 'CTRL', 'REMOVE', 203051, 'MANUAL');
INSERT INTO key_code (id, layer_id, key, modifier, operation, redefines_id, evidence) VALUES (203552, 200005, 'U', NULL, 'REMOVE', 203052, 'MANUAL');
INSERT INTO key_code (id, layer_id, key, modifier, operation, redefines_id, evidence) VALUES (203553, 200005, 'U', 'CTRL', 'REMOVE', 203053, 'MANUAL');
INSERT INTO key_code (id, layer_id, key, modifier, operation, redefines_id, evidence) VALUES (203554, 200005, 'V', NULL, 'REMOVE', 203054, 'MANUAL');
INSERT INTO key_code (id, layer_id, key, modifier, operation, redefines_id, evidence) VALUES (203555, 200005, 'V', 'CTRL', 'REMOVE', 203055, 'MANUAL');
INSERT INTO key_code (id, layer_id, key, modifier, operation, redefines_id, evidence) VALUES (203556, 200005, 'W', NULL, 'REMOVE', 203056, 'MANUAL');
INSERT INTO key_code (id, layer_id, key, modifier, operation, redefines_id, evidence) VALUES (203557, 200005, 'W', 'CTRL', 'REMOVE', 203057, 'MANUAL');
INSERT INTO key_code (id, layer_id, key, modifier, operation, redefines_id, evidence) VALUES (203558, 200005, 'X', NULL, 'REMOVE', 203058, 'MANUAL');
INSERT INTO key_code (id, layer_id, key, modifier, operation, redefines_id, evidence) VALUES (203559, 200005, 'X', 'CTRL', 'REMOVE', 203059, 'MANUAL');
INSERT INTO key_code (id, layer_id, key, modifier, operation, redefines_id, evidence) VALUES (203560, 200005, 'Y', NULL, 'REMOVE', 203060, 'MANUAL');
INSERT INTO key_code (id, layer_id, key, modifier, operation, redefines_id, evidence) VALUES (203561, 200005, 'Y', 'CTRL', 'REMOVE', 203061, 'MANUAL');
INSERT INTO key_code (id, layer_id, key, modifier, operation, redefines_id, evidence) VALUES (203562, 200005, 'Z', NULL, 'REMOVE', 203062, 'MANUAL');
INSERT INTO key_code (id, layer_id, key, modifier, operation, redefines_id, evidence) VALUES (203563, 200005, 'Z', 'CTRL', 'REMOVE', 203063, 'MANUAL');
INSERT INTO key_code (id, layer_id, key, modifier, operation, redefines_id, evidence) VALUES (203564, 200005, '1', NULL, 'REMOVE', 203064, 'MANUAL');
INSERT INTO key_code (id, layer_id, key, modifier, operation, redefines_id, evidence) VALUES (203565, 200005, '1', 'SHIFT', 'REMOVE', 203065, 'MANUAL');
INSERT INTO key_code (id, layer_id, key, modifier, operation, redefines_id, evidence) VALUES (203566, 200005, '2', NULL, 'REMOVE', 203066, 'MANUAL');
INSERT INTO key_code (id, layer_id, key, modifier, operation, redefines_id, evidence) VALUES (203567, 200005, '2', 'SHIFT', 'REMOVE', 203067, 'MANUAL');
INSERT INTO key_code (id, layer_id, key, modifier, operation, redefines_id, evidence) VALUES (203568, 200005, '3', NULL, 'REMOVE', 203068, 'MANUAL');
INSERT INTO key_code (id, layer_id, key, modifier, operation, redefines_id, evidence) VALUES (203569, 200005, '3', 'SHIFT', 'REMOVE', 203069, 'MANUAL');
INSERT INTO key_code (id, layer_id, key, modifier, operation, redefines_id, evidence) VALUES (203570, 200005, '4', NULL, 'REMOVE', 203070, 'MANUAL');
INSERT INTO key_code (id, layer_id, key, modifier, operation, redefines_id, evidence) VALUES (203571, 200005, '4', 'SHIFT', 'REMOVE', 203071, 'MANUAL');
INSERT INTO key_code (id, layer_id, key, modifier, operation, redefines_id, evidence) VALUES (203572, 200005, '5', NULL, 'REMOVE', 203072, 'MANUAL');
INSERT INTO key_code (id, layer_id, key, modifier, operation, redefines_id, evidence) VALUES (203573, 200005, '5', 'SHIFT', 'REMOVE', 203073, 'MANUAL');
INSERT INTO key_code (id, layer_id, key, modifier, operation, redefines_id, evidence) VALUES (203574, 200005, '6', NULL, 'REMOVE', 203074, 'MANUAL');
INSERT INTO key_code (id, layer_id, key, modifier, operation, redefines_id, evidence) VALUES (203575, 200005, '6', 'SHIFT', 'REMOVE', 203075, 'MANUAL');
INSERT INTO key_code (id, layer_id, key, modifier, operation, redefines_id, evidence) VALUES (203576, 200005, '7', NULL, 'REMOVE', 203076, 'MANUAL');
INSERT INTO key_code (id, layer_id, key, modifier, operation, redefines_id, evidence) VALUES (203577, 200005, '7', 'SHIFT', 'REMOVE', 203077, 'MANUAL');
INSERT INTO key_code (id, layer_id, key, modifier, operation, redefines_id, evidence) VALUES (203578, 200005, '8', NULL, 'REMOVE', 203078, 'MANUAL');
INSERT INTO key_code (id, layer_id, key, modifier, operation, redefines_id, evidence) VALUES (203579, 200005, '8', 'SHIFT', 'REMOVE', 203079, 'MANUAL');
INSERT INTO key_code (id, layer_id, key, modifier, operation, redefines_id, evidence) VALUES (203580, 200005, '9', NULL, 'REMOVE', 203080, 'MANUAL');
INSERT INTO key_code (id, layer_id, key, modifier, operation, redefines_id, evidence) VALUES (203581, 200005, '9', 'SHIFT', 'REMOVE', 203081, 'MANUAL');
INSERT INTO key_code (id, layer_id, key, modifier, operation, redefines_id, evidence) VALUES (203582, 200005, '0', NULL, 'REMOVE', 203082, 'MANUAL');
INSERT INTO key_code (id, layer_id, key, modifier, operation, redefines_id, evidence) VALUES (203583, 200005, ':', NULL, 'REMOVE', 203083, 'MANUAL');
INSERT INTO key_code (id, layer_id, key, modifier, operation, redefines_id, evidence) VALUES (203584, 200005, ':', 'SHIFT', 'REMOVE', 203084, 'MANUAL');
INSERT INTO key_code (id, layer_id, key, modifier, operation, redefines_id, evidence) VALUES (203585, 200005, '-', NULL, 'REMOVE', 203085, 'MANUAL');
INSERT INTO key_code (id, layer_id, key, modifier, operation, redefines_id, evidence) VALUES (203586, 200005, '-', 'SHIFT', 'REMOVE', 203086, 'MANUAL');
INSERT INTO key_code (id, layer_id, key, modifier, operation, redefines_id, evidence) VALUES (203587, 200005, ';', NULL, 'REMOVE', 203087, 'MANUAL');
INSERT INTO key_code (id, layer_id, key, modifier, operation, redefines_id, evidence) VALUES (203588, 200005, ';', 'SHIFT', 'REMOVE', 203088, 'MANUAL');
INSERT INTO key_code (id, layer_id, key, modifier, operation, redefines_id, evidence) VALUES (203589, 200005, ',', NULL, 'REMOVE', 203089, 'MANUAL');
INSERT INTO key_code (id, layer_id, key, modifier, operation, redefines_id, evidence) VALUES (203590, 200005, ',', 'SHIFT', 'REMOVE', 203090, 'MANUAL');
INSERT INTO key_code (id, layer_id, key, modifier, operation, redefines_id, evidence) VALUES (203591, 200005, '.', NULL, 'REMOVE', 203091, 'MANUAL');
INSERT INTO key_code (id, layer_id, key, modifier, operation, redefines_id, evidence) VALUES (203592, 200005, '.', 'SHIFT', 'REMOVE', 203092, 'MANUAL');
INSERT INTO key_code (id, layer_id, key, modifier, operation, redefines_id, evidence) VALUES (203593, 200005, '/', NULL, 'REMOVE', 203093, 'MANUAL');
INSERT INTO key_code (id, layer_id, key, modifier, operation, redefines_id, evidence) VALUES (203594, 200005, '/', 'SHIFT', 'REMOVE', 203094, 'MANUAL');
INSERT INTO key_code (id, layer_id, key, modifier, operation, redefines_id, evidence) VALUES (203595, 200005, 'SPACE', NULL, 'REMOVE', 203095, 'MANUAL');
INSERT INTO key_code (id, layer_id, key, modifier, operation, redefines_id, evidence) VALUES (203596, 200005, 'RETURN', NULL, 'REMOVE', 203096, 'MANUAL');
INSERT INTO key_code (id, layer_id, key, modifier, operation, redefines_id, evidence) VALUES (203597, 200005, 'LINE FEED', NULL, 'REMOVE', 203097, 'MANUAL');
INSERT INTO key_code (id, layer_id, key, modifier, operation, redefines_id, evidence) VALUES (203598, 200005, 'ESC', NULL, 'REMOVE', 203098, 'MANUAL');
INSERT INTO key_code (id, layer_id, key, modifier, operation, redefines_id, evidence) VALUES (203599, 200005, 'ALT MODE', NULL, 'REMOVE', 203099, 'MANUAL');
INSERT INTO key_code (id, layer_id, key, modifier, operation, redefines_id, evidence) VALUES (203600, 200005, '←', NULL, 'REMOVE', 203100, 'MANUAL');
INSERT INTO key_code (id, layer_id, key, modifier, operation, redefines_id, evidence) VALUES (203601, 200005, 'ALT MODE', NULL, 'REMOVE', 203101, 'MANUAL');
INSERT INTO key_code (id, layer_id, key, modifier, operation, redefines_id, evidence) VALUES (203602, 200005, '←', NULL, 'REMOVE', 203102, 'MANUAL');
INSERT INTO key_code (id, layer_id, key, modifier, operation, redefines_id, evidence) VALUES (203603, 200005, 'ALT MODE', NULL, 'REMOVE', 203103, 'MANUAL');
INSERT INTO key_code (id, layer_id, key, modifier, operation, redefines_id, evidence) VALUES (203604, 200005, '←', NULL, 'REMOVE', 203104, 'MANUAL');
INSERT INTO key_code (id, layer_id, key, modifier, operation, redefines_id, evidence) VALUES (203605, 200005, 'RUB OUT', NULL, 'REMOVE', 203105, 'MANUAL');
INSERT INTO key_code (id, layer_id, key, modifier, operation, redefines_id, evidence) VALUES (203606, 200005, 'REPT', NULL, 'REMOVE', 203106, 'MANUAL');
INSERT INTO key_code (id, layer_id, key, modifier, operation, redefines_id, evidence) VALUES (203607, 200005, 'BREAK', NULL, 'REMOVE', 203107, 'MANUAL');
INSERT INTO key_code (id, layer_id, key, modifier, operation, redefines_id, evidence) VALUES (203608, 200005, 'HERE IS', NULL, 'REMOVE', 203108, 'MANUAL');
INSERT INTO key_code (id, layer_id, key, modifier, operation, redefines_id, key_instance, evidence) VALUES (203609, 200005, 'SHIFT', NULL, 'REMOVE', 203109, 'LEFT', 'MANUAL');
INSERT INTO key_code (id, layer_id, key, modifier, operation, redefines_id, key_instance, evidence) VALUES (203610, 200005, 'SHIFT', NULL, 'REMOVE', 203110, 'RIGHT', 'MANUAL');
INSERT INTO key_code (id, layer_id, key, modifier, operation, redefines_id, evidence) VALUES (203611, 200005, 'CTRL', NULL, 'REMOVE', 203111, 'MANUAL');
INSERT INTO card_code (id, layer_id, machine_id, character, name, punches, value, char_code, bcd_code, notes, evidence) VALUES (206001, 200005, 200002, '0', NULL, '0', 0, 48, '00', NULL, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280429, 'card_code', 206001, 200014, NULL, 'App. E-1');
INSERT INTO card_code (id, layer_id, machine_id, character, name, punches, value, char_code, bcd_code, notes, evidence) VALUES (206002, 200005, 200002, '1', NULL, '1', 1, 49, '01', NULL, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280430, 'card_code', 206002, 200014, NULL, 'App. E-1');
INSERT INTO card_code (id, layer_id, machine_id, character, name, punches, value, char_code, bcd_code, notes, evidence) VALUES (206003, 200005, 200002, '2', NULL, '2', 2, 50, '02', NULL, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280431, 'card_code', 206003, 200014, NULL, 'App. E-1');
INSERT INTO card_code (id, layer_id, machine_id, character, name, punches, value, char_code, bcd_code, notes, evidence) VALUES (206004, 200005, 200002, '3', NULL, '3', 3, 51, '03', NULL, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280432, 'card_code', 206004, 200014, NULL, 'App. E-1');
INSERT INTO card_code (id, layer_id, machine_id, character, name, punches, value, char_code, bcd_code, notes, evidence) VALUES (206005, 200005, 200002, '4', NULL, '4', 4, 52, '04', NULL, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280433, 'card_code', 206005, 200014, NULL, 'App. E-1');
INSERT INTO card_code (id, layer_id, machine_id, character, name, punches, value, char_code, bcd_code, notes, evidence) VALUES (206006, 200005, 200002, '5', NULL, '5', 5, 53, '05', NULL, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280434, 'card_code', 206006, 200014, NULL, 'App. E-1');
INSERT INTO card_code (id, layer_id, machine_id, character, name, punches, value, char_code, bcd_code, notes, evidence) VALUES (206007, 200005, 200002, '6', NULL, '6', 6, 54, '06', NULL, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280435, 'card_code', 206007, 200014, NULL, 'App. E-1');
INSERT INTO card_code (id, layer_id, machine_id, character, name, punches, value, char_code, bcd_code, notes, evidence) VALUES (206008, 200005, 200002, '7', NULL, '7', 7, 55, '07', NULL, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280436, 'card_code', 206008, 200014, NULL, 'App. E-1');
INSERT INTO card_code (id, layer_id, machine_id, character, name, punches, value, char_code, bcd_code, notes, evidence) VALUES (206009, 200005, 200002, '8', NULL, '8', 8, 56, '10', NULL, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280437, 'card_code', 206009, 200014, NULL, 'App. E-1');
INSERT INTO card_code (id, layer_id, machine_id, character, name, punches, value, char_code, bcd_code, notes, evidence) VALUES (206010, 200005, 200002, '9', NULL, '9', 9, 57, '11', NULL, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280438, 'card_code', 206010, 200014, NULL, 'App. E-1');
INSERT INTO card_code (id, layer_id, machine_id, character, name, punches, value, char_code, bcd_code, notes, evidence) VALUES (206011, 200005, 200002, '/', 'Slash', '8-2', 10, 47, '12', 's2 has two slashes, at 10 and at 49 (0-1, the usual card code of /). The table of the machine gives 2-8 (code 10) as the Index action of the console typewriter, with no character on cards or printer, so the slash at 10 is the comment of the listing; DTSS-Win reads the apostrophe there.', 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280439, 'card_code', 206011, 200014, NULL, 'App. E-1');
INSERT INTO card_code (id, layer_id, machine_id, character, name, punches, value, char_code, bcd_code, notes, evidence) VALUES (206012, 200005, 200002, ':', 'Colon', '8-3', 11, 58, '13', 'The table of the machine shows # (3-8) here on the printer; the colon is the Teletype reading of the code.', 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280440, 'card_code', 206012, 200014, NULL, 'App. E-1');
INSERT INTO card_code (id, layer_id, machine_id, character, name, punches, value, char_code, bcd_code, notes, evidence) VALUES (206013, 200005, 200002, '(', 'Left paren', '8-4', 12, 40, '14', 'The compiler gives it the internal code 61, that of the square bracket, so round and square brackets are the same character for BASIC. The table of the machine shows @ (4-8) on cards and printer.', 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280441, 'card_code', 206013, 200014, NULL, 'App. E-1');
INSERT INTO card_code (id, layer_id, machine_id, character, name, punches, value, char_code, bcd_code, notes, evidence) VALUES (206014, 200005, 200002, ';', 'Semicolon', '5-8', 13, 59, '15', 'It is called a 5-8 multiple punch.', 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280442, 'card_code', 206014, 200014, NULL, 'App. E-1');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280443, 'card_code', 206014, 200002, '50', NULL);
INSERT INTO card_code (id, layer_id, machine_id, character, name, punches, value, char_code, bcd_code, notes, evidence) VALUES (206015, 200005, 200002, '=', 'Equal', '8-6', 14, 61, '16', NULL, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280444, 'card_code', 206015, 200014, NULL, 'App. E-1');
INSERT INTO card_code (id, layer_id, machine_id, character, name, punches, value, char_code, bcd_code, notes, evidence) VALUES (206016, 200005, 200002, '\', 'Reverse slash', '8-7', 15, 92, '17', 'The table of the machine shows the square root sign (7-8) on the console typewriter.', 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280445, 'card_code', 206016, 200014, NULL, 'App. E-1');
INSERT INTO card_code (id, layer_id, machine_id, character, name, punches, value, char_code, bcd_code, notes, evidence) VALUES (206017, 200005, 200002, '+', 'Plus', '12', 16, 43, '20', NULL, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280446, 'card_code', 206017, 200014, NULL, 'App. E-1');
INSERT INTO card_code (id, layer_id, machine_id, character, name, punches, value, char_code, bcd_code, notes, evidence) VALUES (206018, 200005, 200002, 'A', NULL, '12-1', 17, 65, '21', NULL, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280447, 'card_code', 206018, 200014, NULL, 'App. E-1');
INSERT INTO card_code (id, layer_id, machine_id, character, name, punches, value, char_code, bcd_code, notes, evidence) VALUES (206019, 200005, 200002, 'B', NULL, '12-2', 18, 66, '22', NULL, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280448, 'card_code', 206019, 200014, NULL, 'App. E-1');
INSERT INTO card_code (id, layer_id, machine_id, character, name, punches, value, char_code, bcd_code, notes, evidence) VALUES (206020, 200005, 200002, 'C', NULL, '12-3', 19, 67, '23', NULL, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280449, 'card_code', 206020, 200014, NULL, 'App. E-1');
INSERT INTO card_code (id, layer_id, machine_id, character, name, punches, value, char_code, bcd_code, notes, evidence) VALUES (206021, 200005, 200002, 'D', NULL, '12-4', 20, 68, '24', NULL, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280450, 'card_code', 206021, 200014, NULL, 'App. E-1');
INSERT INTO card_code (id, layer_id, machine_id, character, name, punches, value, char_code, bcd_code, notes, evidence) VALUES (206022, 200005, 200002, 'E', NULL, '12-5', 21, 69, '25', NULL, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280451, 'card_code', 206022, 200014, NULL, 'App. E-1');
INSERT INTO card_code (id, layer_id, machine_id, character, name, punches, value, char_code, bcd_code, notes, evidence) VALUES (206023, 200005, 200002, 'F', NULL, '12-6', 22, 70, '26', NULL, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280452, 'card_code', 206023, 200014, NULL, 'App. E-1');
INSERT INTO card_code (id, layer_id, machine_id, character, name, punches, value, char_code, bcd_code, notes, evidence) VALUES (206024, 200005, 200002, 'G', NULL, '12-7', 23, 71, '27', NULL, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280453, 'card_code', 206024, 200014, NULL, 'App. E-1');
INSERT INTO card_code (id, layer_id, machine_id, character, name, punches, value, char_code, bcd_code, notes, evidence) VALUES (206025, 200005, 200002, 'H', NULL, '12-8', 24, 72, '30', NULL, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280454, 'card_code', 206025, 200014, NULL, 'App. E-1');
INSERT INTO card_code (id, layer_id, machine_id, character, name, punches, value, char_code, bcd_code, notes, evidence) VALUES (206026, 200005, 200002, 'I', NULL, '12-9', 25, 73, '31', NULL, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280455, 'card_code', 206026, 200014, NULL, 'App. E-1');
INSERT INTO card_code (id, layer_id, machine_id, character, name, punches, value, char_code, bcd_code, notes, evidence) VALUES (206027, 200005, 200002, '.', 'Period', '12-8-3', 27, 46, '33', NULL, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280456, 'card_code', 206027, 200014, NULL, 'App. E-1');
INSERT INTO card_code (id, layer_id, machine_id, character, name, punches, value, char_code, bcd_code, notes, evidence) VALUES (206028, 200005, 200002, '''', 'Quote', '12-8-4', 28, NULL, '34', 'The quote: in s2 it is copied as it is and starts or ends a label. On the cards the labels are between single quotes; on the Teletype the same code is the double quote (DTSS-Win maps the double quote to it). The table of the machine shows its own symbol, a currency sign (12-4-8).', 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280457, 'card_code', 206028, 200014, NULL, 'App. E-1');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280458, 'card_code', 206028, 200002, '50', NULL);
INSERT INTO card_code (id, layer_id, machine_id, character, name, punches, value, char_code, bcd_code, notes, evidence) VALUES (206029, 200005, 200002, '?', 'Question mark', '12-8-5', 29, 63, '35', 'Marked -63 in s2: deleted from the line, like the blanks (the header of s2).', 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280459, 'card_code', 206029, 200014, NULL, 'App. E-1');
INSERT INTO card_code (id, layer_id, machine_id, character, name, punches, value, char_code, bcd_code, notes, evidence) VALUES (206030, 200005, 200002, '<', 'Less than', '12-8-6', 30, 60, '36', NULL, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280460, 'card_code', 206030, 200014, NULL, 'App. E-1');
INSERT INTO card_code (id, layer_id, machine_id, character, name, punches, value, char_code, bcd_code, notes, evidence) VALUES (206031, 200005, 200002, '-', 'Minus', '11', 32, 45, '40', NULL, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280461, 'card_code', 206031, 200014, NULL, 'App. E-1');
INSERT INTO card_code (id, layer_id, machine_id, character, name, punches, value, char_code, bcd_code, notes, evidence) VALUES (206032, 200005, 200002, 'J', NULL, '11-1', 33, 74, '41', NULL, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280462, 'card_code', 206032, 200014, NULL, 'App. E-1');
INSERT INTO card_code (id, layer_id, machine_id, character, name, punches, value, char_code, bcd_code, notes, evidence) VALUES (206033, 200005, 200002, 'K', NULL, '11-2', 34, 75, '42', NULL, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280463, 'card_code', 206033, 200014, NULL, 'App. E-1');
INSERT INTO card_code (id, layer_id, machine_id, character, name, punches, value, char_code, bcd_code, notes, evidence) VALUES (206034, 200005, 200002, 'L', NULL, '11-3', 35, 76, '43', NULL, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280464, 'card_code', 206034, 200014, NULL, 'App. E-1');
INSERT INTO card_code (id, layer_id, machine_id, character, name, punches, value, char_code, bcd_code, notes, evidence) VALUES (206035, 200005, 200002, 'M', NULL, '11-4', 36, 77, '44', NULL, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280465, 'card_code', 206035, 200014, NULL, 'App. E-1');
INSERT INTO card_code (id, layer_id, machine_id, character, name, punches, value, char_code, bcd_code, notes, evidence) VALUES (206036, 200005, 200002, 'N', NULL, '11-5', 37, 78, '45', NULL, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280466, 'card_code', 206036, 200014, NULL, 'App. E-1');
INSERT INTO card_code (id, layer_id, machine_id, character, name, punches, value, char_code, bcd_code, notes, evidence) VALUES (206037, 200005, 200002, 'O', NULL, '11-6', 38, 79, '46', NULL, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280467, 'card_code', 206037, 200014, NULL, 'App. E-1');
INSERT INTO card_code (id, layer_id, machine_id, character, name, punches, value, char_code, bcd_code, notes, evidence) VALUES (206038, 200005, 200002, 'P', NULL, '11-7', 39, 80, '47', NULL, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280468, 'card_code', 206038, 200014, NULL, 'App. E-1');
INSERT INTO card_code (id, layer_id, machine_id, character, name, punches, value, char_code, bcd_code, notes, evidence) VALUES (206039, 200005, 200002, 'Q', NULL, '11-8', 40, 81, '50', NULL, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280469, 'card_code', 206039, 200014, NULL, 'App. E-1');
INSERT INTO card_code (id, layer_id, machine_id, character, name, punches, value, char_code, bcd_code, notes, evidence) VALUES (206040, 200005, 200002, 'R', NULL, '11-9', 41, 82, '51', NULL, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280470, 'card_code', 206040, 200014, NULL, 'App. E-1');
INSERT INTO card_code (id, layer_id, machine_id, character, name, punches, value, char_code, bcd_code, notes, evidence) VALUES (206041, 200005, 200002, '$', 'Dollar', '11-8-3', 43, 36, '53', NULL, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280471, 'card_code', 206041, 200014, NULL, 'App. E-1');
INSERT INTO card_code (id, layer_id, machine_id, character, name, punches, value, char_code, bcd_code, notes, evidence) VALUES (206042, 200005, 200002, '*', 'Asterisk', '11-8-4', 44, 42, '54', NULL, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280472, 'card_code', 206042, 200014, NULL, 'App. E-1');
INSERT INTO card_code (id, layer_id, machine_id, character, name, punches, value, char_code, bcd_code, notes, evidence) VALUES (206043, 200005, 200002, '>', 'Greater than', '11-8-6', 46, 62, '56', NULL, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280473, 'card_code', 206043, 200014, NULL, 'App. E-1');
INSERT INTO card_code (id, layer_id, machine_id, character, name, punches, value, char_code, bcd_code, notes, evidence) VALUES (206044, 200005, 200002, '↑', 'Up arrow', '11-8-7', 47, 94, '57', 'The power: s2 has the up arrow, so it can be punched; the manual does not say how.', 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280474, 'card_code', 206044, 200014, NULL, 'App. E-1');
INSERT INTO card_code (id, layer_id, machine_id, character, name, punches, value, char_code, bcd_code, notes, evidence) VALUES (206045, 200005, 200002, '/', 'Slash', '0-1', 49, 47, '61', 's2 has two slashes, at 10 and at 49 (0-1, the usual card code of /). The table of the machine gives 2-8 (code 10) as the Index action of the console typewriter, with no character on cards or printer, so the slash at 10 is the comment of the listing; DTSS-Win reads the apostrophe there.', 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280475, 'card_code', 206045, 200014, NULL, 'App. E-1');
INSERT INTO card_code (id, layer_id, machine_id, character, name, punches, value, char_code, bcd_code, notes, evidence) VALUES (206046, 200005, 200002, 'S', NULL, '0-2', 50, 83, '62', NULL, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280476, 'card_code', 206046, 200014, NULL, 'App. E-1');
INSERT INTO card_code (id, layer_id, machine_id, character, name, punches, value, char_code, bcd_code, notes, evidence) VALUES (206047, 200005, 200002, 'T', NULL, '0-3', 51, 84, '63', NULL, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280477, 'card_code', 206047, 200014, NULL, 'App. E-1');
INSERT INTO card_code (id, layer_id, machine_id, character, name, punches, value, char_code, bcd_code, notes, evidence) VALUES (206048, 200005, 200002, 'U', NULL, '0-4', 52, 85, '64', NULL, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280478, 'card_code', 206048, 200014, NULL, 'App. E-1');
INSERT INTO card_code (id, layer_id, machine_id, character, name, punches, value, char_code, bcd_code, notes, evidence) VALUES (206049, 200005, 200002, 'V', NULL, '0-5', 53, 86, '65', NULL, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280479, 'card_code', 206049, 200014, NULL, 'App. E-1');
INSERT INTO card_code (id, layer_id, machine_id, character, name, punches, value, char_code, bcd_code, notes, evidence) VALUES (206050, 200005, 200002, 'W', NULL, '0-6', 54, 87, '66', NULL, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280480, 'card_code', 206050, 200014, NULL, 'App. E-1');
INSERT INTO card_code (id, layer_id, machine_id, character, name, punches, value, char_code, bcd_code, notes, evidence) VALUES (206051, 200005, 200002, 'X', NULL, '0-7', 55, 88, '67', NULL, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280481, 'card_code', 206051, 200014, NULL, 'App. E-1');
INSERT INTO card_code (id, layer_id, machine_id, character, name, punches, value, char_code, bcd_code, notes, evidence) VALUES (206052, 200005, 200002, 'Y', NULL, '0-8', 56, 89, '70', NULL, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280482, 'card_code', 206052, 200014, NULL, 'App. E-1');
INSERT INTO card_code (id, layer_id, machine_id, character, name, punches, value, char_code, bcd_code, notes, evidence) VALUES (206053, 200005, 200002, 'Z', NULL, '0-9', 57, 90, '71', NULL, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280483, 'card_code', 206053, 200014, NULL, 'App. E-1');
INSERT INTO card_code (id, layer_id, machine_id, character, name, punches, value, char_code, bcd_code, notes, evidence) VALUES (206054, 200005, 200002, ',', 'Comma', '0-8-3', 59, 44, '73', NULL, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280484, 'card_code', 206054, 200014, NULL, 'App. E-1');
INSERT INTO card_code (id, layer_id, machine_id, character, name, punches, value, char_code, bcd_code, notes, evidence) VALUES (206055, 200005, 200002, ')', 'Right paren', '0-8-4', 60, 41, '74', 'The compiler gives it the internal code 62, that of the square bracket, so round and square brackets are the same character for BASIC.', 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280485, 'card_code', 206055, 200014, NULL, 'App. E-1');
INSERT INTO card_code (id, layer_id, machine_id, character, name, punches, value, char_code, bcd_code, notes, evidence) VALUES (206056, 200005, 200002, '[', 'Left bracket', '0-8-5', 61, 91, '75', NULL, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280486, 'card_code', 206056, 200014, NULL, 'App. E-1');
INSERT INTO card_code (id, layer_id, machine_id, character, name, punches, value, char_code, bcd_code, notes, evidence) VALUES (206057, 200005, 200002, ']', 'Right bracket', '0-8-6', 62, 93, '76', NULL, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280487, 'card_code', 206057, 200014, NULL, 'App. E-1');
INSERT INTO table_status (table_kind_id, layer_id, status, notes) SELECT id, 200005, 'TO_DO', 'The rows shown are those of the Teletype terminal. On the cards: single quote for the double quote, multiple punch 5-8 for the semicolon [2] p. 50. The card codes are in card_code (from the table s2 of the compiler [7], punches deduced); the codes of the printer are not entered (no source).' FROM table_kind WHERE code = 'CHARACTER_CODES';
INSERT INTO table_status (table_kind_id, layer_id, status, notes) SELECT id, 200005, 'NOT_APPLICABLE', 'No keyboard: punched cards. The keyboard rows of the core are REMOVEd.' FROM table_kind WHERE code = 'KEYBOARD_CODES';
INSERT INTO table_status (table_kind_id, layer_id, status, notes) SELECT id, 200005, 'COMPLETE', 'The messages; none is marked as Card BASIC only. Not tied to a statement: ILLEGAL INSTRUCTION, ILLEGAL LINE NUMBER, PROGRAM TOO LONG, and TOO MUCH DATA (there is no DATA statement: the data are a deck of cards). No statement traps errors. [2] pp. 53-54; App. A' FROM table_kind WHERE code = 'ERRORS';
INSERT INTO table_status (table_kind_id, layer_id, status, notes) SELECT id, 200005, 'COMPLETE', 'As in the 2nd edition; relations as three-letter words.' FROM table_kind WHERE code = 'OPERATOR_PRECEDENCE';
INSERT INTO table_status (table_kind_id, layer_id, status, notes) SELECT id, 200005, 'TO_DO', 'Not documented.' FROM table_kind WHERE code = 'VARIABLE_LAYOUT';
INSERT INTO table_status (table_kind_id, layer_id, status, notes) SELECT id, 200005, 'TO_DO', 'A deck of cards, one statement per card.' FROM table_kind WHERE code = 'PROGRAM_LAYOUT';
INSERT INTO table_status (table_kind_id, layer_id, status, notes) SELECT id, 200005, 'NOT_APPLICABLE', 'No sound.' FROM table_kind WHERE code = 'MUSICAL_NOTES';
INSERT INTO table_status (table_kind_id, layer_id, status, notes) SELECT id, 200005, 'PARTIAL', 'As in the 2nd edition, whose FOR comes from the listing of the Teletype compiler [7]: the Card BASIC compiler itself is not documented.' FROM table_kind WHERE code = 'CONTROL_STRUCTURES';
INSERT INTO table_status (table_kind_id, layer_id, status, notes) SELECT id, 200005, 'NOT_APPLICABLE', 'No keyboard: punched cards.' FROM table_kind WHERE code = 'EDITING';
INSERT INTO editor_config (id, layer_id, code, name, editor_class, edit_entry_id, is_default, position, notes, evidence, operation, redefines_id) VALUES (207003, 200005, 'TELETYPE', 'Teletype line', 'NONE', NULL, 1, 1, NULL, 'INFERRED', 'REMOVE', 207001);
INSERT INTO variable_kind (id, layer_id, code, name, data_type_id, dimensions, name_rule, name_pattern, max_name_length, significant_chars, examples, notes, operation, role, redefines_id, evidence) VALUES (200017, 200005, 'LIST', 'List', 200002, 1, 'one letter followed by a subscript in parentheses', '^[A-Z]$', 1, 0, 'A(5), B(I+1)', 'At most 1000 elements in a list; at most 4000 elements in all lists and tables. Matrices start with element 1, not 0 [2] p. 51.', 'REPLACE', 'GENERAL', 200007, 'MANUAL');
INSERT INTO variable_kind (id, layer_id, code, name, data_type_id, dimensions, name_rule, name_pattern, max_name_length, significant_chars, examples, notes, operation, role, redefines_id, evidence) VALUES (200018, 200005, 'TABLE', 'Table', 200002, 2, 'one letter followed by two subscripts in parentheses', '^[A-Z]$', 1, 0, 'B(1,1), M(I,J)', 'No dimension above 500; at most 4000 elements in all lists and tables. Matrices start with element 1, not 0 [2] p. 51.', 'REPLACE', 'GENERAL', 200008, 'MANUAL');
INSERT INTO parameter_kind (id, layer_id, code, name, nature, type_class_id, variable_kind_id, data_type_id, notes, evidence, is_line_number, minimum, maximum, condition_value, operation, redefines_id) VALUES (200024, 200005, 'LABEL', 'Label', 'LITERAL', 4, NULL, NULL, 'Text between single quotes (''), which replace the double quotes on the cards [2] p. 50.', 'MANUAL', 0, NULL, NULL, NULL, 'REPLACE', 200003);
INSERT INTO parameter_kind (id, layer_id, code, name, nature, type_class_id, variable_kind_id, data_type_id, notes, evidence, is_line_number, minimum, maximum, condition_value, operation, redefines_id) VALUES (200025, 200005, 'MATRIX_NAME', 'Matrix name', 'ARRAY_NAME', NULL, NULL, NULL, 'A list (vector) or table (matrix) with a DIM.', 'MANUAL', 0, NULL, NULL, NULL, 'ADD', NULL);
INSERT INTO feature (layer_id, feature_kind_id, value, verified, notes, operation, redefines_id, evidence) SELECT 200005, id, '1', 0, 'The manual says "matrices" for both lists and tables. [2] p. 51 Reading confirmed by the editor.', 'REPLACE', (SELECT f.id FROM feature f JOIN feature_kind k ON k.id = f.feature_kind_id WHERE f.layer_id = 200002 AND k.code = 'ARRAY_BASE'), 'MANUAL' FROM feature_kind WHERE code = 'ARRAY_BASE';
INSERT INTO feature (layer_id, feature_kind_id, value, verified, notes, operation, redefines_id, evidence) SELECT 200005, id, '8 zones per line', 0, 'The printer prints 8 numbers per line, up to 18 in packed format; the width of a zone is not given. [2] p. 50', 'REPLACE', (SELECT f.id FROM feature f JOIN feature_kind k ON k.id = f.feature_kind_id WHERE f.layer_id = 200002 AND k.code = 'TAB_ZONE_WIDTH'), 'MANUAL' FROM feature_kind WHERE code = 'TAB_ZONE_WIDTH';
INSERT INTO keyword (id, layer_id, text, notes, evidence) VALUES (200062, 200005, 'EQU', NULL, 'MANUAL');
INSERT INTO keyword (id, layer_id, text, notes, evidence) VALUES (200063, 200005, 'NQU', NULL, 'MANUAL');
INSERT INTO keyword (id, layer_id, text, notes, evidence) VALUES (200064, 200005, 'LSS', NULL, 'MANUAL');
INSERT INTO keyword (id, layer_id, text, notes, evidence) VALUES (200065, 200005, 'LQU', NULL, 'MANUAL');
INSERT INTO keyword (id, layer_id, text, notes, evidence) VALUES (200066, 200005, 'GRT', 'Greater than, on the cards [2] p. 50.', 'MANUAL');
INSERT INTO keyword (id, layer_id, text, notes, evidence) VALUES (200067, 200005, 'GQU', NULL, 'MANUAL');
INSERT INTO keyword (id, layer_id, text, notes, evidence) VALUES (200068, 200005, 'PAGE', NULL, 'MANUAL');
INSERT INTO keyword (id, layer_id, text, notes, evidence) VALUES (200069, 200005, 'MAT', 'Starts every matrix statement.', 'MANUAL');
INSERT INTO keyword (id, layer_id, text, notes, evidence) VALUES (200070, 200005, 'ZER', NULL, 'MANUAL');
INSERT INTO keyword (id, layer_id, text, notes, evidence) VALUES (200071, 200005, 'CON', NULL, 'MANUAL');
INSERT INTO keyword (id, layer_id, text, notes, evidence) VALUES (200072, 200005, 'IDN', NULL, 'MANUAL');
INSERT INTO keyword (id, layer_id, text, notes, evidence) VALUES (200073, 200005, 'TRN', NULL, 'MANUAL');
INSERT INTO keyword (id, layer_id, text, notes, evidence) VALUES (200074, 200005, 'INV', NULL, 'MANUAL');

INSERT INTO entry (id, layer_id, name, category_id, operation, redefines_id, difference_notes, evidence) VALUES (200087, 200005, '=', 4, 'REMOVE', 200032, 'Relations are written as three-letter words on the cards [2] p. 50.', 'INFERRED');
INSERT INTO entry (id, layer_id, name, category_id, operation, redefines_id, difference_notes, evidence) VALUES (200088, 200005, '<>', 4, 'REMOVE', 200033, 'Relations are written as three-letter words on the cards [2] p. 50.', 'INFERRED');
INSERT INTO entry (id, layer_id, name, category_id, operation, redefines_id, difference_notes, evidence) VALUES (200089, 200005, '<', 4, 'REMOVE', 200036, 'Relations are written as three-letter words on the cards [2] p. 50.', 'INFERRED');
INSERT INTO entry (id, layer_id, name, category_id, operation, redefines_id, difference_notes, evidence) VALUES (200090, 200005, '<=', 4, 'REMOVE', 200037, 'Relations are written as three-letter words on the cards [2] p. 50.', 'INFERRED');
INSERT INTO entry (id, layer_id, name, category_id, operation, redefines_id, difference_notes, evidence) VALUES (200091, 200005, '>', 4, 'REMOVE', 200034, 'Relations are written as three-letter words on the cards [2] p. 50.', 'INFERRED');
INSERT INTO entry (id, layer_id, name, category_id, operation, redefines_id, difference_notes, evidence) VALUES (200092, 200005, '>=', 4, 'REMOVE', 200035, 'Relations are written as three-letter words on the cards [2] p. 50.', 'INFERRED');
-- EQU (OPERATOR)
INSERT INTO entry (id, layer_id, name, category_id, operation, redefines_id, description, difference_notes, notes, no_errors, usage_mode, evidence) VALUES (200093, 200005, 'EQU', 4, 'ADD', NULL, 'Equal: only in the relation of IF...THEN; written = on the Teletype.', NULL, 'Card equivalent of =: the key-punch has fewer symbols [2] p. 50.', 0, 'PROGRAM', 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280488, 'entry', 200093, 200002, '50', NULL);
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, return_min_inclusive, return_max_inclusive, precedence, associativity, returns_value, operator_class_id, evidence) VALUES (200120, 200093, 1, NULL, NULL, 'A EQU B', NULL, NULL, NULL, 1, 1, 1, NULL, 0, 6, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280489, 'syntax_form', 200120, 200002, '50', NULL);
INSERT INTO syntax_difference (form_id, kind, description, evidence) VALUES (200120, 'NOTATION', 'The manual prints a typical statement (`A EQU B`) instead of a general form: its letters, numbers or words stand for the parts that the rebuilt syntax names. Same statement, another notation; no behaviour differs.', 'INFERRED');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (200190, 200120, 'left', 'NONE', NULL, NULL, 'Left operand.', 'MANUAL');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (200191, 200120, 'right', 'NONE', NULL, NULL, 'Right operand.', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (2000711, 200120, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000712, 200120, 2000711, 1, 'PARAMETER', 0, NULL, 200190, 200005);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (2000713, 200120, 2000711, 2, 'KEYWORD', 0, NULL, 200062);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000714, 200120, 2000711, 3, 'PARAMETER', 0, NULL, 200191, 200005);
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 200120, id, 'FULL', NULL, 'MANUAL' FROM action WHERE code = 'OP_EQ';
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (200093, 200120, 1, 'Equal', 'Reads A from the data card and jumps to line 50 when A EQU 2, so the program prints YES.', '10 READ A
20 IF A EQU 2 THEN 50
30 PRINT ''NO''
40 STOP
50 PRINT ''YES''
60 END
2', 'YES', 0, 'INFERRED');

-- NQU (OPERATOR)
INSERT INTO entry (id, layer_id, name, category_id, operation, redefines_id, description, difference_notes, notes, no_errors, usage_mode, evidence) VALUES (200094, 200005, 'NQU', 4, 'ADD', NULL, 'Not equal: only in the relation of IF...THEN; written <> on the Teletype.', NULL, 'Card equivalent of <>: the key-punch has fewer symbols [2] p. 50.', 0, 'PROGRAM', 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280490, 'entry', 200094, 200002, '50', NULL);
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, return_min_inclusive, return_max_inclusive, precedence, associativity, returns_value, operator_class_id, evidence) VALUES (200121, 200094, 1, NULL, NULL, 'A NQU B', NULL, NULL, NULL, 1, 1, 1, NULL, 0, 6, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280491, 'syntax_form', 200121, 200002, '50', NULL);
INSERT INTO syntax_difference (form_id, kind, description, evidence) VALUES (200121, 'NOTATION', 'The manual prints a typical statement (`A NQU B`) instead of a general form: its letters, numbers or words stand for the parts that the rebuilt syntax names. Same statement, another notation; no behaviour differs.', 'INFERRED');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (200192, 200121, 'left', 'NONE', NULL, NULL, 'Left operand.', 'MANUAL');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (200193, 200121, 'right', 'NONE', NULL, NULL, 'Right operand.', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (2000715, 200121, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000716, 200121, 2000715, 1, 'PARAMETER', 0, NULL, 200192, 200005);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (2000717, 200121, 2000715, 2, 'KEYWORD', 0, NULL, 200063);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000718, 200121, 2000715, 3, 'PARAMETER', 0, NULL, 200193, 200005);
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 200121, id, 'FULL', NULL, 'MANUAL' FROM action WHERE code = 'OP_NE';
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (200094, 200121, 1, 'Not equal', 'NQU is the relation not equal: 1 NQU 2 is true and the program prints YES.', '10 IF 1 NQU 2 THEN 40
20 PRINT ''NO''
30 STOP
40 PRINT ''YES''
50 END', 'YES', 0, 'INFERRED');

-- LSS (OPERATOR)
INSERT INTO entry (id, layer_id, name, category_id, operation, redefines_id, description, difference_notes, notes, no_errors, usage_mode, evidence) VALUES (200095, 200005, 'LSS', 4, 'ADD', NULL, 'Less than: only in the relation of IF...THEN; written < on the Teletype.', NULL, 'Card equivalent of <: the key-punch has fewer symbols [2] p. 50.', 0, 'PROGRAM', 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280492, 'entry', 200095, 200002, '50', NULL);
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, return_min_inclusive, return_max_inclusive, precedence, associativity, returns_value, operator_class_id, evidence) VALUES (200122, 200095, 1, NULL, NULL, 'A LSS B', NULL, NULL, NULL, 1, 1, 1, NULL, 0, 6, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280493, 'syntax_form', 200122, 200002, '50', NULL);
INSERT INTO syntax_difference (form_id, kind, description, evidence) VALUES (200122, 'NOTATION', 'The manual prints a typical statement (`A LSS B`) instead of a general form: its letters, numbers or words stand for the parts that the rebuilt syntax names. Same statement, another notation; no behaviour differs.', 'INFERRED');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (200194, 200122, 'left', 'NONE', NULL, NULL, 'Left operand.', 'MANUAL');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (200195, 200122, 'right', 'NONE', NULL, NULL, 'Right operand.', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (2000719, 200122, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000720, 200122, 2000719, 1, 'PARAMETER', 0, NULL, 200194, 200005);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (2000721, 200122, 2000719, 2, 'KEYWORD', 0, NULL, 200064);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000722, 200122, 2000719, 3, 'PARAMETER', 0, NULL, 200195, 200005);
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 200122, id, 'FULL', NULL, 'MANUAL' FROM action WHERE code = 'OP_LT';
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (200095, 200122, 1, 'Less than', 'LSS is the relation less than: 1 LSS 2 is true and the program prints YES.', '10 IF 1 LSS 2 THEN 40
20 PRINT ''NO''
30 STOP
40 PRINT ''YES''
50 END', 'YES', 0, 'INFERRED');

-- LQU (OPERATOR)
INSERT INTO entry (id, layer_id, name, category_id, operation, redefines_id, description, difference_notes, notes, no_errors, usage_mode, evidence) VALUES (200096, 200005, 'LQU', 4, 'ADD', NULL, 'Less than or equal: only in the relation of IF...THEN; written <= on the Teletype.', NULL, 'Card equivalent of <=: the key-punch has fewer symbols [2] p. 50.', 0, 'PROGRAM', 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280494, 'entry', 200096, 200002, '50', NULL);
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, return_min_inclusive, return_max_inclusive, precedence, associativity, returns_value, operator_class_id, evidence) VALUES (200123, 200096, 1, NULL, NULL, 'A LQU B', NULL, NULL, NULL, 1, 1, 1, NULL, 0, 6, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280495, 'syntax_form', 200123, 200002, '50', NULL);
INSERT INTO syntax_difference (form_id, kind, description, evidence) VALUES (200123, 'NOTATION', 'The manual prints a typical statement (`A LQU B`) instead of a general form: its letters, numbers or words stand for the parts that the rebuilt syntax names. Same statement, another notation; no behaviour differs.', 'INFERRED');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (200196, 200123, 'left', 'NONE', NULL, NULL, 'Left operand.', 'MANUAL');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (200197, 200123, 'right', 'NONE', NULL, NULL, 'Right operand.', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (2000723, 200123, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000724, 200123, 2000723, 1, 'PARAMETER', 0, NULL, 200196, 200005);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (2000725, 200123, 2000723, 2, 'KEYWORD', 0, NULL, 200065);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000726, 200123, 2000723, 3, 'PARAMETER', 0, NULL, 200197, 200005);
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 200123, id, 'FULL', NULL, 'MANUAL' FROM action WHERE code = 'OP_LE';
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (200096, 200123, 1, 'Less than or equal', 'LQU is the relation less than or equal: 2 LQU 2 is true and the program prints YES.', '10 IF 2 LQU 2 THEN 40
20 PRINT ''NO''
30 STOP
40 PRINT ''YES''
50 END', 'YES', 0, 'INFERRED');

-- GRT (OPERATOR)
INSERT INTO entry (id, layer_id, name, category_id, operation, redefines_id, description, difference_notes, notes, no_errors, usage_mode, evidence) VALUES (200097, 200005, 'GRT', 4, 'ADD', NULL, 'Greater than: only in the relation of IF...THEN; written > on the Teletype.', NULL, 'Card equivalent of >: the key-punch has fewer symbols [2] p. 50.', 0, 'PROGRAM', 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280496, 'entry', 200097, 200002, '50', NULL);
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, return_min_inclusive, return_max_inclusive, precedence, associativity, returns_value, operator_class_id, evidence) VALUES (200124, 200097, 1, NULL, NULL, 'A GRT B', NULL, NULL, NULL, 1, 1, 1, NULL, 0, 6, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280497, 'syntax_form', 200124, 200002, '50', NULL);
INSERT INTO syntax_difference (form_id, kind, description, evidence) VALUES (200124, 'NOTATION', 'The manual prints a typical statement (`A GRT B`) instead of a general form: its letters, numbers or words stand for the parts that the rebuilt syntax names. Same statement, another notation; no behaviour differs.', 'INFERRED');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (200198, 200124, 'left', 'NONE', NULL, NULL, 'Left operand.', 'MANUAL');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (200199, 200124, 'right', 'NONE', NULL, NULL, 'Right operand.', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (2000727, 200124, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000728, 200124, 2000727, 1, 'PARAMETER', 0, NULL, 200198, 200005);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (2000729, 200124, 2000727, 2, 'KEYWORD', 0, NULL, 200066);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000730, 200124, 2000727, 3, 'PARAMETER', 0, NULL, 200199, 200005);
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 200124, id, 'FULL', NULL, 'MANUAL' FROM action WHERE code = 'OP_GT';
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (200097, 200124, 1, 'Greater than', 'GRT is the relation greater than: 3 GRT 2 is true and the program prints YES.', '10 IF 3 GRT 2 THEN 40
20 PRINT ''NO''
30 STOP
40 PRINT ''YES''
50 END', 'YES', 0, 'INFERRED');

-- GQU (OPERATOR)
INSERT INTO entry (id, layer_id, name, category_id, operation, redefines_id, description, difference_notes, notes, no_errors, usage_mode, evidence) VALUES (200098, 200005, 'GQU', 4, 'ADD', NULL, 'Greater than or equal: only in the relation of IF...THEN; written >= on the Teletype.', NULL, 'Card equivalent of >=: the key-punch has fewer symbols [2] p. 50.', 0, 'PROGRAM', 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280498, 'entry', 200098, 200002, '50', NULL);
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, return_min_inclusive, return_max_inclusive, precedence, associativity, returns_value, operator_class_id, evidence) VALUES (200125, 200098, 1, NULL, NULL, 'A GQU B', NULL, NULL, NULL, 1, 1, 1, NULL, 0, 6, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280499, 'syntax_form', 200125, 200002, '50', NULL);
INSERT INTO syntax_difference (form_id, kind, description, evidence) VALUES (200125, 'NOTATION', 'The manual prints a typical statement (`A GQU B`) instead of a general form: its letters, numbers or words stand for the parts that the rebuilt syntax names. Same statement, another notation; no behaviour differs.', 'INFERRED');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (200200, 200125, 'left', 'NONE', NULL, NULL, 'Left operand.', 'MANUAL');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (200201, 200125, 'right', 'NONE', NULL, NULL, 'Right operand.', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (2000731, 200125, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000732, 200125, 2000731, 1, 'PARAMETER', 0, NULL, 200200, 200005);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (2000733, 200125, 2000731, 2, 'KEYWORD', 0, NULL, 200067);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000734, 200125, 2000731, 3, 'PARAMETER', 0, NULL, 200201, 200005);
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 200125, id, 'FULL', NULL, 'MANUAL' FROM action WHERE code = 'OP_GE';
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (200098, 200125, 1, 'Greater than or equal', 'GQU is the relation greater than or equal: 2 GQU 2 is true and the program prints YES.', '10 IF 2 GQU 2 THEN 40
20 PRINT ''NO''
30 STOP
40 PRINT ''YES''
50 END', 'YES', 0, 'INFERRED');

-- PRINT (STATEMENT)
INSERT INTO entry (id, layer_id, name, category_id, operation, redefines_id, description, difference_notes, notes, no_errors, usage_mode, evidence) VALUES (200099, 200005, 'PRINT', 1, 'REPLACE', 200042, 'Types the values of formulas and labels on a line.', 'Labels between single quotes; the semicolon is punched as a multiple punch 5-8; 8 numbers per line on the printer.', 'Single quotes replace the double quotes; the semicolon is a 5-8 multiple punch [2] p. 50. The high-speed printer prints 8 numbers per line, up to 18 in packed format.', 0, 'PROGRAM', 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280500, 'entry', 200099, 200002, '50', NULL);
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, return_min_inclusive, return_max_inclusive, precedence, associativity, operator_class_id, evidence) VALUES (200126, 200099, 1, 'Items', ''','' moves to the next zone of 15 characters (after the fifth, to the next line); '';'' moves to the next multiple of three characters, at least six per number. A PRINT ending with a comma or semicolon does not end the line; PRINT alone skips a line.', 'PRINT', NULL, NULL, NULL, 1, 1, NULL, NULL, NULL, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280501, 'syntax_form', 200126, 200002, '50', NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (200202, 200126, 'item', 'NONE', NULL, NULL, 'Value or text to print; repeatable.', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (2000735, 200126, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (2000736, 200126, 2000735, 1, 'KEYWORD', 0, NULL, 200002);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (2000737, 200126, 2000735, 2, 'OPTIONAL', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (2000738, 200126, 2000737, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (2000739, 200126, 2000738, 1, 'CHOICE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000740, 200126, 2000739, 1, 'PARAMETER', 0, NULL, 200202, 200024);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000741, 200126, 2000739, 2, 'PARAMETER', 0, NULL, 200202, 200005);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, separator, min_occ, max_occ) VALUES (2000742, 200126, 2000738, 2, 'REPEAT', 0, NULL, NULL, 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (2000743, 200126, 2000742, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (2000744, 200126, 2000743, 1, 'CHOICE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (2000745, 200126, 2000744, 1, 'LITERAL', 0, NULL, ',');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (2000746, 200126, 2000744, 2, 'LITERAL', 0, NULL, ';');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (2000747, 200126, 2000743, 2, 'CHOICE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000748, 200126, 2000747, 1, 'PARAMETER', 0, NULL, 200202, 200024);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000749, 200126, 2000747, 2, 'PARAMETER', 0, NULL, 200202, 200005);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (2000750, 200126, 2000738, 3, 'OPTIONAL', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (2000751, 200126, 2000750, 1, 'CHOICE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (2000752, 200126, 2000751, 1, 'LITERAL', 0, NULL, ',');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (2000753, 200126, 2000751, 2, 'LITERAL', 0, NULL, ';');
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 200126, id, 'FULL', NULL, 'MANUAL' FROM action WHERE code = 'IO_PRINT';
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, return_min_inclusive, return_max_inclusive, precedence, associativity, operator_class_id, evidence) VALUES (200127, 200099, 2, 'Label and value', 'The separator is optional between a literal string and an expression, and DTSS-Win also accepts two literals with none: `PRINT "A" "B"` prints AB (T671); `PRINT "A"+1` prints A 1 (T681).', 'PRINT "TEXT" X', NULL, NULL, NULL, 1, 1, NULL, NULL, NULL, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280502, 'syntax_form', 200127, 200002, '50', NULL);
INSERT INTO syntax_difference (form_id, kind, description, evidence) VALUES (200127, 'EXAMPLE', 'The manual prints a worked example (`PRINT "TEXT" X`) instead of a general form; the rebuilt syntax names the parts of the statement. Same statement, no behaviour differs.', 'INFERRED');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (200203, 200127, 'text', 'NONE', NULL, NULL, 'Literal string printed before the value.', 'MANUAL');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (200204, 200127, 'item', 'NONE', NULL, NULL, 'Value or text to print; repeatable.', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (2000754, 200127, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (2000755, 200127, 2000754, 1, 'KEYWORD', 0, NULL, 200002);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000756, 200127, 2000754, 2, 'PARAMETER', 0, NULL, 200203, 200024);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000757, 200127, 2000754, 3, 'PARAMETER', 0, NULL, 200204, 200005);
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 200127, id, 'FULL', NULL, 'MANUAL' FROM action WHERE code = 'IO_PRINT';
INSERT INTO entry_error (entry_id, form_id, parameter_id, error_code, operation, cause, verified, position, evidence) VALUES (200099, NULL, NULL, 'TOO_MANY_LABELS', 'ADD', 'The labels of the program are too long altogether (from [2]).', 0, 1, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280503, 'entry_error', last_insert_rowid(), 200002, NULL, NULL);
INSERT INTO entry_error (entry_id, form_id, parameter_id, error_code, operation, cause, verified, position, evidence) VALUES (200099, NULL, NULL, 'INCORRECT_FORMAT', 'ADD', 'The statement is not written in its form (compiler listing [7]).', 0, 2, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280504, 'entry_error', last_insert_rowid(), 200002, NULL, NULL);
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (200099, 200126, 1, 'Items on a card', 'A comma moves the second number to the next zone of 15 columns.', '10 PRINT 1, 2
20 END', ' 1             2', 0, 'INFERRED');
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (200099, 200127, 2, 'Label in single quotes', 'On cards a label is written between single quotes; the program prints it followed by the square root of 2.', '10 PRINT ''SQUARE ROOT OF 2 ='' SQR(2)
20 END', 'SQUARE ROOT OF 2 = 1.41421', 0, 'INFERRED');

INSERT INTO entry (id, layer_id, name, category_id, operation, redefines_id, difference_notes, evidence) VALUES (200100, 200005, 'DATA', 1, 'REMOVE', 200040, 'No DATA statement: the numbers are punched on a data deck after the END card [2] p. 50.', 'INFERRED');
-- READ (STATEMENT)
INSERT INTO entry (id, layer_id, name, category_id, operation, redefines_id, description, difference_notes, notes, no_errors, usage_mode, evidence) VALUES (200101, 200005, 'READ', 1, 'REPLACE', 200009, 'Gives the variables the next numbers of the DATA statements.', 'The numbers come from the data deck after the END card, with no limit.', 'The data deck follows the END card: numbers separated by commas, as many per card as wanted, without line numbers or the word DATA; there is no limit on the data [2] pp. 50-51.', 0, 'PROGRAM', 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280505, 'entry', 200101, 200002, '50-51', NULL);
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, return_min_inclusive, return_max_inclusive, precedence, associativity, operator_class_id, evidence) VALUES (200128, 200101, 1, NULL, NULL, 'READ A, B, C', NULL, NULL, NULL, 1, 1, NULL, NULL, NULL, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280506, 'syntax_form', 200128, 200002, '50-51', NULL);
INSERT INTO syntax_difference (form_id, kind, description, evidence) VALUES (200128, 'EXAMPLE', 'The manual prints a worked example (`READ A, B, C`) instead of a general form; the rebuilt syntax names the parts of the statement. Same statement, no behaviour differs.', 'INFERRED');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (200205, 200128, 'variable', 'NONE', NULL, NULL, 'Variable that receives the next DATA value.', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (2000758, 200128, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (2000759, 200128, 2000758, 1, 'KEYWORD', 0, NULL, 200013);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, separator, min_occ, max_occ) VALUES (2000760, 200128, 2000758, 2, 'REPEAT', 0, NULL, ',', 1, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000761, 200128, 2000760, 1, 'PARAMETER', 0, NULL, 200205, 200011);
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 200128, id, 'FULL', NULL, 'MANUAL' FROM action WHERE code = 'DATA_READ';
INSERT INTO entry_error (entry_id, form_id, parameter_id, error_code, operation, cause, verified, position, evidence) VALUES (200101, NULL, NULL, 'NO_DATA', 'ADD', 'No data deck after the END card.', 0, 1, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280507, 'entry_error', last_insert_rowid(), 200002, NULL, NULL);
INSERT INTO entry_error (entry_id, form_id, parameter_id, error_code, operation, cause, verified, position, evidence) VALUES (200101, NULL, NULL, 'ILLEGAL_VARIABLE', 'ADD', 'An item is not a variable.', 0, 2, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280508, 'entry_error', last_insert_rowid(), 200002, NULL, NULL);
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (200101, 200128, 1, 'Data deck', 'The data card after END holds 3 and 4; READ takes them and the program prints 7.', '10 READ A, B
20 PRINT A + B
30 END
3, 4', '7', 0, 'INFERRED');

-- PAGE (STATEMENT)
INSERT INTO entry (id, layer_id, name, category_id, operation, redefines_id, description, difference_notes, notes, no_errors, usage_mode, evidence) VALUES (200102, 200005, 'PAGE', 1, 'ADD', NULL, 'Starts a new page of the printed output.', NULL, 'No other detail is given. [2] p. 50', 0, 'PROGRAM', 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280509, 'entry', 200102, 200002, '50', NULL);
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, return_min_inclusive, return_max_inclusive, precedence, associativity, operator_class_id, evidence) VALUES (200129, 200102, 1, NULL, NULL, 'PAGE', NULL, NULL, NULL, 1, 1, NULL, NULL, NULL, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280510, 'syntax_form', 200129, 200002, '50', NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (2000762, 200129, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (2000763, 200129, 2000762, 1, 'KEYWORD', 0, NULL, 200068);
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 200129, id, 'FULL', NULL, 'MANUAL' FROM action WHERE code = 'IO_NEW_PAGE';
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (200102, 200129, 1, 'Two pages', 'PAGE ends the first page of the printer: FIRST is on one page and SECOND on the next.', '10 PRINT ''FIRST''
20 PAGE
30 PRINT ''SECOND''
40 END', NULL, 0, 'INFERRED');

-- MAT READ (STATEMENT)
INSERT INTO entry (id, layer_id, name, category_id, operation, redefines_id, description, difference_notes, notes, no_errors, usage_mode, evidence) VALUES (200103, 200005, 'MAT READ', 1, 'ADD', NULL, 'Reads one matrix of the dimensions shown from the data.', NULL, 'The dimensions can be formulas: `DIM A(20,20)`, `READ M`, `MAT READ A(M,M)` reads a square matrix of any size up to 20 × 20 [2] p. 52. A matrix must be first used in a MAT statement.', 0, 'PROGRAM', 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280511, 'entry', 200103, 200002, '51-52', NULL);
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, return_min_inclusive, return_max_inclusive, precedence, associativity, operator_class_id, evidence) VALUES (200130, 200103, 1, NULL, NULL, 'MAT READ A(M,N)', NULL, NULL, NULL, 1, 1, NULL, NULL, NULL, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280512, 'syntax_form', 200130, 200002, '51-52', NULL);
INSERT INTO syntax_difference (form_id, kind, description, evidence) VALUES (200130, 'EXAMPLE', 'The manual prints a worked example (`MAT READ A(M,N)`) instead of a general form; the rebuilt syntax names the parts of the statement. Same statement, no behaviour differs.', 'INFERRED');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (200206, 200130, 'matrix', 'NONE', NULL, NULL, 'A matrix with a DIM.', 'MANUAL');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (200207, 200130, 'm', 'NONE', NULL, NULL, 'Rows: a formula, at most the DIM.', 'MANUAL');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (200208, 200130, 'n', 'NONE', NULL, NULL, 'Columns; without it a column vector.', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (2000764, 200130, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (2000765, 200130, 2000764, 1, 'KEYWORD', 0, NULL, 200069);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (2000766, 200130, 2000764, 2, 'KEYWORD', 0, NULL, 200013);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000767, 200130, 2000764, 3, 'PARAMETER', 0, NULL, 200206, 200025);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (2000768, 200130, 2000764, 4, 'LITERAL', 1, NULL, '(');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000769, 200130, 2000764, 5, 'PARAMETER', 1, NULL, 200207, 200005);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (2000770, 200130, 2000764, 6, 'OPTIONAL', 1, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (2000771, 200130, 2000770, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (2000772, 200130, 2000771, 1, 'LITERAL', 1, NULL, ',');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000773, 200130, 2000771, 2, 'PARAMETER', 1, NULL, 200208, 200005);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (2000774, 200130, 2000764, 7, 'LITERAL', 1, NULL, ')');
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 200130, id, 'FULL', NULL, 'MANUAL' FROM action WHERE code = 'MAT_READ';
INSERT INTO entry_error (entry_id, form_id, parameter_id, error_code, operation, cause, verified, position, evidence) VALUES (200103, NULL, NULL, 'DIMENSION_TOO_LARGE', 'ADD', 'More than the limits of [2] p. 51.', 0, 1, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280513, 'entry_error', last_insert_rowid(), 200002, NULL, NULL);
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (200103, 200130, 1, 'Square matrix of any size', 'The first data number sets the size M; MAT READ A(M,M) then reads the 2 by 2 matrix from the data deck.', '10 DIM A(20,20)
20 READ M
30 MAT READ A(M,M)
40 MAT PRINT A
50 END
2, 1, 2, 3, 4', NULL, 0, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280514, 'example', last_insert_rowid(), 200002, '52', NULL);

-- MAT PRINT (STATEMENT)
INSERT INTO entry (id, layer_id, name, category_id, operation, redefines_id, description, difference_notes, notes, no_errors, usage_mode, evidence) VALUES (200104, 200005, 'MAT PRINT', 1, 'ADD', NULL, 'Prints one matrix; vectors are printed as rows.', NULL, NULL, 0, 'PROGRAM', 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280515, 'entry', 200104, 200002, '51-52', NULL);
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, return_min_inclusive, return_max_inclusive, precedence, associativity, operator_class_id, evidence) VALUES (200131, 200104, 1, NULL, 'Followed by the 5-8 punch (;) the matrix is printed packed.', 'MAT PRINT A', NULL, NULL, NULL, 1, 1, NULL, NULL, NULL, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280516, 'syntax_form', 200131, 200002, '51-52', NULL);
INSERT INTO syntax_difference (form_id, kind, description, evidence) VALUES (200131, 'EXAMPLE', 'The manual prints a worked example (`MAT PRINT A`) instead of a general form; the rebuilt syntax names the parts of the statement. Same statement, no behaviour differs.', 'INFERRED');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (200209, 200131, 'matrix', 'NONE', NULL, NULL, 'A matrix or vector.', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (2000775, 200131, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (2000776, 200131, 2000775, 1, 'KEYWORD', 0, NULL, 200069);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (2000777, 200131, 2000775, 2, 'KEYWORD', 0, NULL, 200002);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000778, 200131, 2000775, 3, 'PARAMETER', 0, NULL, 200209, 200025);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (2000779, 200131, 2000775, 4, 'OPTIONAL', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (2000780, 200131, 2000779, 1, 'LITERAL', 0, NULL, ';');
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 200131, id, 'FULL', NULL, 'MANUAL' FROM action WHERE code = 'MAT_PRINT';
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (200104, 200131, 1, 'Packed', 'A semicolon after the matrix name prints the elements of the 3 by 3 identity matrix close together.', '10 DIM A(3,3)
20 MAT A = IDN(3)
30 MAT PRINT A;
40 END', NULL, 0, 'INFERRED');

-- MAT (STATEMENT)
INSERT INTO entry (id, layer_id, name, category_id, operation, redefines_id, description, difference_notes, notes, no_errors, usage_mode, evidence) VALUES (200105, 200005, 'MAT', 1, 'ADD', NULL, 'Matrix arithmetic: sum, difference, product, multiple, zero, ones, identity, transpose, inverse.', NULL, 'The matrices must have a DIM and start with element 1; a vector can stand for a matrix [2] pp. 51-52.', 0, 'PROGRAM', 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280517, 'entry', 200105, 200002, '51-52', NULL);
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, return_min_inclusive, return_max_inclusive, precedence, associativity, operator_class_id, evidence) VALUES (200132, 200105, 1, 'Sum', NULL, 'MAT C = A + B', NULL, NULL, NULL, 1, 1, NULL, NULL, NULL, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280518, 'syntax_form', 200132, 200002, '51-52', NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (200210, 200132, 'c', 'NONE', NULL, NULL, 'Matrix that receives the result.', 'MANUAL');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (200211, 200132, 'a', 'NONE', NULL, NULL, 'Matrix used as the first operand.', 'MANUAL');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (200212, 200132, 'b', 'NONE', NULL, NULL, 'Matrix used as the second operand.', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (2000781, 200132, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (2000782, 200132, 2000781, 1, 'KEYWORD', 0, NULL, 200069);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000783, 200132, 2000781, 2, 'PARAMETER', 0, NULL, 200210, 200025);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (2000784, 200132, 2000781, 3, 'KEYWORD', 0, NULL, 200034);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000785, 200132, 2000781, 4, 'PARAMETER', 0, NULL, 200211, 200025);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (2000786, 200132, 2000781, 5, 'KEYWORD', 0, NULL, 200029);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000787, 200132, 2000781, 6, 'PARAMETER', 0, NULL, 200212, 200025);
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 200132, id, 'FULL', NULL, 'MANUAL' FROM action WHERE code = 'MAT_ADD';
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, return_min_inclusive, return_max_inclusive, precedence, associativity, operator_class_id, evidence) VALUES (200133, 200105, 2, 'Difference', NULL, 'MAT C = A - B', NULL, NULL, NULL, 1, 1, NULL, NULL, NULL, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280519, 'syntax_form', 200133, 200002, '51-52', NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (200213, 200133, 'c', 'NONE', NULL, NULL, 'Matrix that receives the result.', 'MANUAL');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (200214, 200133, 'a', 'NONE', NULL, NULL, 'Matrix used as the first operand.', 'MANUAL');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (200215, 200133, 'b', 'NONE', NULL, NULL, 'Matrix used as the second operand.', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (2000788, 200133, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (2000789, 200133, 2000788, 1, 'KEYWORD', 0, NULL, 200069);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000790, 200133, 2000788, 2, 'PARAMETER', 0, NULL, 200213, 200025);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (2000791, 200133, 2000788, 3, 'KEYWORD', 0, NULL, 200034);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000792, 200133, 2000788, 4, 'PARAMETER', 0, NULL, 200214, 200025);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (2000793, 200133, 2000788, 5, 'KEYWORD', 0, NULL, 200030);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000794, 200133, 2000788, 6, 'PARAMETER', 0, NULL, 200215, 200025);
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 200133, id, 'FULL', NULL, 'MANUAL' FROM action WHERE code = 'MAT_SUB';
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, return_min_inclusive, return_max_inclusive, precedence, associativity, operator_class_id, evidence) VALUES (200134, 200105, 3, 'Product', NULL, 'MAT C = A * B', NULL, NULL, NULL, 1, 1, NULL, NULL, NULL, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280520, 'syntax_form', 200134, 200002, '51-52', NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (200216, 200134, 'c', 'NONE', NULL, NULL, 'Matrix that receives the result.', 'MANUAL');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (200217, 200134, 'a', 'NONE', NULL, NULL, 'Matrix used as the first operand.', 'MANUAL');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (200218, 200134, 'b', 'NONE', NULL, NULL, 'Matrix used as the second operand.', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (2000795, 200134, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (2000796, 200134, 2000795, 1, 'KEYWORD', 0, NULL, 200069);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000797, 200134, 2000795, 2, 'PARAMETER', 0, NULL, 200216, 200025);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (2000798, 200134, 2000795, 3, 'KEYWORD', 0, NULL, 200034);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000799, 200134, 2000795, 4, 'PARAMETER', 0, NULL, 200217, 200025);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (2000800, 200134, 2000795, 5, 'KEYWORD', 0, NULL, 200031);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000801, 200134, 2000795, 6, 'PARAMETER', 0, NULL, 200218, 200025);
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 200134, id, 'FULL', NULL, 'MANUAL' FROM action WHERE code = 'MAT_MUL';
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, return_min_inclusive, return_max_inclusive, precedence, associativity, operator_class_id, evidence) VALUES (200135, 200105, 4, 'Multiple', NULL, 'MAT C = (K) * A', NULL, NULL, NULL, 1, 1, NULL, NULL, NULL, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280521, 'syntax_form', 200135, 200002, '51-52', NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (200219, 200135, 'c', 'NONE', NULL, NULL, 'Matrix that receives the result.', 'MANUAL');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (200220, 200135, 'k', 'NONE', NULL, NULL, 'Any formula, in parentheses.', 'MANUAL');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (200221, 200135, 'a', 'NONE', NULL, NULL, 'Matrix used as the first operand.', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (2000802, 200135, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (2000803, 200135, 2000802, 1, 'KEYWORD', 0, NULL, 200069);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000804, 200135, 2000802, 2, 'PARAMETER', 0, NULL, 200219, 200025);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (2000805, 200135, 2000802, 3, 'KEYWORD', 0, NULL, 200034);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (2000806, 200135, 2000802, 4, 'LITERAL', 0, NULL, '(');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000807, 200135, 2000802, 5, 'PARAMETER', 1, NULL, 200220, 200005);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (2000808, 200135, 2000802, 6, 'LITERAL', 1, NULL, ')');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (2000809, 200135, 2000802, 7, 'KEYWORD', 0, NULL, 200031);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000810, 200135, 2000802, 8, 'PARAMETER', 0, NULL, 200221, 200025);
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 200135, id, 'FULL', NULL, 'MANUAL' FROM action WHERE code = 'MAT_SCALAR';
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, return_min_inclusive, return_max_inclusive, precedence, associativity, operator_class_id, evidence) VALUES (200136, 200105, 5, 'Zero matrix', NULL, 'MAT C = ZER(M,N)', NULL, NULL, NULL, 1, 1, NULL, NULL, NULL, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280522, 'syntax_form', 200136, 200002, '51-52', NULL);
INSERT INTO syntax_difference (form_id, kind, description, evidence) VALUES (200136, 'EXAMPLE', 'The manual prints a worked example (`MAT C = ZER(M,N)`) instead of a general form; the rebuilt syntax names the parts of the statement. Same statement, no behaviour differs.', 'INFERRED');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (200222, 200136, 'c', 'NONE', NULL, NULL, 'Matrix that receives the result.', 'MANUAL');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (200223, 200136, 'm', 'NONE', NULL, NULL, 'Rows (a formula).', 'MANUAL');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (200224, 200136, 'n', 'NONE', NULL, NULL, 'Columns (a formula).', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (2000811, 200136, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (2000812, 200136, 2000811, 1, 'KEYWORD', 0, NULL, 200069);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000813, 200136, 2000811, 2, 'PARAMETER', 0, NULL, 200222, 200025);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (2000814, 200136, 2000811, 3, 'KEYWORD', 0, NULL, 200034);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (2000815, 200136, 2000811, 4, 'KEYWORD', 0, NULL, 200070);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (2000816, 200136, 2000811, 5, 'OPTIONAL', 1, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (2000817, 200136, 2000816, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (2000818, 200136, 2000817, 1, 'LITERAL', 1, NULL, '(');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000819, 200136, 2000817, 2, 'PARAMETER', 1, NULL, 200223, 200005);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (2000820, 200136, 2000817, 3, 'OPTIONAL', 1, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (2000821, 200136, 2000820, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (2000822, 200136, 2000821, 1, 'LITERAL', 1, NULL, ',');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000823, 200136, 2000821, 2, 'PARAMETER', 1, NULL, 200224, 200005);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (2000824, 200136, 2000817, 4, 'LITERAL', 1, NULL, ')');
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 200136, id, 'FULL', NULL, 'MANUAL' FROM action WHERE code = 'MAT_ZERO';
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, return_min_inclusive, return_max_inclusive, precedence, associativity, operator_class_id, evidence) VALUES (200137, 200105, 6, 'Ones', NULL, 'MAT C = CON(M,N)', NULL, NULL, NULL, 1, 1, NULL, NULL, NULL, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280523, 'syntax_form', 200137, 200002, '51-52', NULL);
INSERT INTO syntax_difference (form_id, kind, description, evidence) VALUES (200137, 'EXAMPLE', 'The manual prints a worked example (`MAT C = CON(M,N)`) instead of a general form; the rebuilt syntax names the parts of the statement. Same statement, no behaviour differs.', 'INFERRED');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (200225, 200137, 'c', 'NONE', NULL, NULL, 'Matrix that receives the result.', 'MANUAL');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (200226, 200137, 'm', 'NONE', NULL, NULL, 'Rows (a formula).', 'MANUAL');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (200227, 200137, 'n', 'NONE', NULL, NULL, 'Columns (a formula).', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (2000825, 200137, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (2000826, 200137, 2000825, 1, 'KEYWORD', 0, NULL, 200069);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000827, 200137, 2000825, 2, 'PARAMETER', 0, NULL, 200225, 200025);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (2000828, 200137, 2000825, 3, 'KEYWORD', 0, NULL, 200034);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (2000829, 200137, 2000825, 4, 'KEYWORD', 0, NULL, 200071);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (2000830, 200137, 2000825, 5, 'OPTIONAL', 1, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (2000831, 200137, 2000830, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (2000832, 200137, 2000831, 1, 'LITERAL', 1, NULL, '(');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000833, 200137, 2000831, 2, 'PARAMETER', 1, NULL, 200226, 200005);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (2000834, 200137, 2000831, 3, 'OPTIONAL', 1, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (2000835, 200137, 2000834, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (2000836, 200137, 2000835, 1, 'LITERAL', 1, NULL, ',');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000837, 200137, 2000835, 2, 'PARAMETER', 1, NULL, 200227, 200005);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (2000838, 200137, 2000831, 4, 'LITERAL', 1, NULL, ')');
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 200137, id, 'FULL', NULL, 'MANUAL' FROM action WHERE code = 'MAT_ONES';
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, return_min_inclusive, return_max_inclusive, precedence, associativity, operator_class_id, evidence) VALUES (200138, 200105, 7, 'Identity', NULL, 'MAT C = IDN(N)', NULL, NULL, NULL, 1, 1, NULL, NULL, NULL, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280524, 'syntax_form', 200138, 200002, '51-52', NULL);
INSERT INTO syntax_difference (form_id, kind, description, evidence) VALUES (200138, 'EXAMPLE', 'The manual prints a worked example (`MAT C = IDN(N)`) instead of a general form; the rebuilt syntax names the parts of the statement. Same statement, no behaviour differs.', 'INFERRED');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (200228, 200138, 'c', 'NONE', NULL, NULL, 'Matrix that receives the result.', 'MANUAL');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (200229, 200138, 'n', 'NONE', NULL, NULL, 'Order of the square matrix.', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (2000839, 200138, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (2000840, 200138, 2000839, 1, 'KEYWORD', 0, NULL, 200069);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000841, 200138, 2000839, 2, 'PARAMETER', 0, NULL, 200228, 200025);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (2000842, 200138, 2000839, 3, 'KEYWORD', 0, NULL, 200034);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (2000843, 200138, 2000839, 4, 'KEYWORD', 0, NULL, 200072);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (2000844, 200138, 2000839, 5, 'OPTIONAL', 1, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (2000845, 200138, 2000844, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (2000846, 200138, 2000845, 1, 'LITERAL', 1, NULL, '(');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000847, 200138, 2000845, 2, 'PARAMETER', 1, NULL, 200229, 200005);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (2000848, 200138, 2000845, 3, 'LITERAL', 1, NULL, ')');
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 200138, id, 'FULL', NULL, 'MANUAL' FROM action WHERE code = 'MAT_IDENTITY';
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, return_min_inclusive, return_max_inclusive, precedence, associativity, operator_class_id, evidence) VALUES (200139, 200105, 8, 'Transpose', NULL, 'MAT C = TRN(A)', NULL, NULL, NULL, 1, 1, NULL, NULL, NULL, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280525, 'syntax_form', 200139, 200002, '51-52', NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (200230, 200139, 'c', 'NONE', NULL, NULL, 'Matrix that receives the result.', 'MANUAL');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (200231, 200139, 'a', 'NONE', NULL, NULL, 'Matrix to transform.', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (2000849, 200139, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (2000850, 200139, 2000849, 1, 'KEYWORD', 0, NULL, 200069);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000851, 200139, 2000849, 2, 'PARAMETER', 0, NULL, 200230, 200025);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (2000852, 200139, 2000849, 3, 'KEYWORD', 0, NULL, 200034);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (2000853, 200139, 2000849, 4, 'KEYWORD', 0, NULL, 200073);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (2000854, 200139, 2000849, 5, 'LITERAL', 1, NULL, '(');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000855, 200139, 2000849, 6, 'PARAMETER', 1, NULL, 200231, 200025);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (2000856, 200139, 2000849, 7, 'LITERAL', 1, NULL, ')');
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 200139, id, 'FULL', NULL, 'MANUAL' FROM action WHERE code = 'MAT_TRANSPOSE';
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, return_min_inclusive, return_max_inclusive, precedence, associativity, operator_class_id, evidence) VALUES (200140, 200105, 9, 'Inverse', NULL, 'MAT C = INV(A)', NULL, NULL, NULL, 1, 1, NULL, NULL, NULL, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280526, 'syntax_form', 200140, 200002, '51-52', NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (200232, 200140, 'c', 'NONE', NULL, NULL, 'Matrix that receives the result.', 'MANUAL');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (200233, 200140, 'a', 'NONE', NULL, NULL, 'Matrix to transform.', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (2000857, 200140, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (2000858, 200140, 2000857, 1, 'KEYWORD', 0, NULL, 200069);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000859, 200140, 2000857, 2, 'PARAMETER', 0, NULL, 200232, 200025);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (2000860, 200140, 2000857, 3, 'KEYWORD', 0, NULL, 200034);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (2000861, 200140, 2000857, 4, 'KEYWORD', 0, NULL, 200074);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (2000862, 200140, 2000857, 5, 'LITERAL', 1, NULL, '(');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000863, 200140, 2000857, 6, 'PARAMETER', 1, NULL, 200233, 200025);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (2000864, 200140, 2000857, 7, 'LITERAL', 1, NULL, ')');
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 200140, id, 'FULL', NULL, 'MANUAL' FROM action WHERE code = 'MAT_INVERSE';
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (200105, 200140, 1, 'Inverse', 'Reads a 2 by 2 diagonal matrix from the data deck and prints its inverse.', '10 DIM A(2,2), B(2,2)
20 MAT READ A(2,2)
30 MAT B = INV(A)
40 MAT PRINT B
50 END
2, 0, 0, 4', NULL, 0, 'INFERRED');
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (200105, 200132, 2, 'Sum', 'Adds two 2 by 2 matrices read from the data and prints the sum.', '10 DIM A(2,2), B(2,2), C(2,2)
20 MAT READ A(2,2), B(2,2)
30 MAT C = A + B
40 MAT PRINT C
50 END
1,2,3,4,10,20,30,40', ' 11             22

 33             44', 0, 'INFERRED');
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (200105, 200133, 3, 'Difference', 'Subtracts the first matrix from the second element by element and prints the difference.', '10 DIM A(2,2), B(2,2), C(2,2)
20 MAT READ A(2,2), B(2,2)
30 MAT C = B - A
40 MAT PRINT C
50 END
1,2,3,4,10,20,30,40', ' 9              18

 27             36', 0, 'INFERRED');
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (200105, 200135, 4, 'Multiple', 'Multiplies every element of the matrix by 2 with MAT C = (2) * A.', '10 DIM A(2,2), C(2,2)
20 MAT READ A(2,2)
30 MAT C = (2) * A
40 MAT PRINT C
50 END
1,2,3,4', ' 2              4

 6              8', 0, 'INFERRED');
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (200105, 200136, 5, 'Zero matrix', 'ZER(2,3) fills a matrix of 2 rows and 3 columns with zeros.', '10 DIM C(2,3)
20 MAT C = ZER(2,3)
30 MAT PRINT C
40 END', ' 0              0              0

 0              0              0', 0, 'INFERRED');
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (200105, 200137, 6, 'Ones', 'CON(2,2) fills a 2 by 2 matrix with ones.', '10 DIM C(2,2)
20 MAT C = CON(2,2)
30 MAT PRINT C
40 END', ' 1              1

 1              1', 0, 'INFERRED');
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (200105, 200138, 7, 'Identity', 'IDN(3) makes the 3 by 3 identity matrix: ones on the diagonal, zeros elsewhere.', '10 DIM C(3,3)
20 MAT C = IDN(3)
30 MAT PRINT C
40 END', ' 1              0              0

 0              1              0

 0              0              1', 0, 'INFERRED');
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (200105, 200139, 8, 'Transpose', 'TRN turns the 2 by 3 matrix into a 3 by 2 one: the rows become columns.', '10 DIM A(2,3), C(3,2)
20 MAT READ A(2,3)
30 MAT C = TRN(A)
40 MAT PRINT C
50 END
1,2,3,4,5,6', ' 1              4

 2              5

 3              6', 0, 'INFERRED');
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (200105, 200134, 9, 'Product', 'Multiplies a 2 by 2 matrix by the matrix that swaps its columns and prints the product.', '10 DIM A(2,2), B(2,2), C(2,2)
20 MAT READ A(2,2), B(2,2)
30 MAT C = A * B
40 MAT PRINT C
50 END
1,2,3,4,0,1,1,0', ' 2              1

 4              3', 0, 'INFERRED');

-- GO TO (STATEMENT)
INSERT INTO entry (id, layer_id, name, category_id, operation, redefines_id, description, difference_notes, notes, no_errors, usage_mode, evidence) VALUES (200106, 200005, 'GO TO', 1, 'REPLACE', 200006, 'Jumps to a line.', 'Unchanged on the cards: only the examples are rewritten in card form (single quotes, relations as words, data deck after END).', NULL, 0, 'PROGRAM', 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280527, 'entry', 200106, 200002, '11', NULL);
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, return_min_inclusive, return_max_inclusive, precedence, associativity, operator_class_id, evidence) VALUES (200141, 200106, 1, NULL, NULL, 'GO TO N', NULL, NULL, NULL, 1, 1, NULL, NULL, NULL, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280528, 'syntax_form', 200141, 200002, '11', NULL);
INSERT INTO syntax_difference (form_id, kind, description, evidence) VALUES (200141, 'NOTATION', 'The manual prints a typical statement (`GO TO N`) instead of a general form: its letters, numbers or words stand for the parts that the rebuilt syntax names. Same statement, another notation; no behaviour differs.', 'INFERRED');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (200234, 200141, 'line', 'NONE', 'UNDEFINED_NUMBER', 'ERROR', 'Target line number.', 'MANUAL');
INSERT INTO parameter_limit (parameter_id, minimum, maximum, notes, min_inclusive, max_inclusive, evidence) VALUES (200234, 1, 99999, NULL, 1, 1, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id) SELECT 280529, 'parameter_limit', last_insert_rowid(), source_id FROM fact_source WHERE table_name = 'syntax_form' AND row_id = 200141;
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (2000865, 200141, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (2000866, 200141, 2000865, 1, 'KEYWORD', 0, NULL, 200008);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000867, 200141, 2000865, 2, 'PARAMETER', 0, NULL, 200234, 200002);
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 200141, id, 'FULL', NULL, 'MANUAL' FROM action WHERE code = 'FLOW_GOTO';
INSERT INTO entry_error (entry_id, form_id, parameter_id, error_code, operation, cause, verified, position, evidence) VALUES (200106, NULL, NULL, 'INCORRECT_FORMAT', 'ADD', 'The statement is not written in its form (compiler listing [7]).', 0, 1, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280530, 'entry_error', last_insert_rowid(), 200002, NULL, NULL);
INSERT INTO entry_error (entry_id, form_id, parameter_id, error_code, operation, cause, verified, position, evidence) VALUES (200106, NULL, NULL, 'ILLEGAL_LINE_NUMBER', 'ADD', 'The line number has the wrong form or more than five digits (compiler listing [7]).', 0, 2, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280531, 'entry_error', last_insert_rowid(), 200002, NULL, NULL);
INSERT INTO entry_error (entry_id, form_id, parameter_id, error_code, operation, cause, verified, position, evidence) VALUES (200106, NULL, NULL, 'UNDEFINED_NUMBER', 'ADD', 'The line does not exist ([1] p. 19).', 0, 3, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280532, 'entry_error', last_insert_rowid(), 200002, NULL, NULL);
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (200106, 200141, 1, 'Back to an earlier line', 'In card form: The program stops when the data are used up; the compiler of February 1965 also prints OUT OF DATA IN 10.', '10 READ X
20 PRINT X, X↑2
30 GO TO 10
99 END
1, 2, 3', NULL, 0, 'INFERRED');

-- IF...THEN (STATEMENT)
INSERT INTO entry (id, layer_id, name, category_id, operation, redefines_id, description, difference_notes, notes, no_errors, usage_mode, evidence) VALUES (200107, 200005, 'IF...THEN', 1, 'REPLACE', 200007, 'Jumps to a line if a relation between two formulas is true.', 'Unchanged on the cards: only the examples are rewritten in card form (single quotes, relations as words, data deck after END).', 'If the relation is false the program goes on with the next statement. GO TO and IF...THEN may transfer control to a REM or DATA line, which does nothing [2] p. 45.', 0, 'PROGRAM', 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280533, 'entry', 200107, 200002, '11-12', NULL);
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, return_min_inclusive, return_max_inclusive, precedence, associativity, operator_class_id, evidence) VALUES (200142, 200107, 1, NULL, NULL, 'IF F1 α F2 THEN N', NULL, NULL, NULL, 1, 1, NULL, NULL, NULL, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280534, 'syntax_form', 200142, 200002, '11-12', NULL);
INSERT INTO syntax_difference (form_id, kind, description, evidence) VALUES (200142, 'NOTATION', 'The manual prints a typical statement (`IF F1 α F2 THEN N`) instead of a general form: its letters, numbers or words stand for the parts that the rebuilt syntax names. Same statement, another notation; no behaviour differs.', 'INFERRED');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (200235, 200142, 'condition', 'NONE', NULL, NULL, 'Expression tested.', 'MANUAL');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (200236, 200142, 'line', 'NONE', 'UNDEFINED_NUMBER', 'ERROR', 'Line to jump to when the condition is true.', 'MANUAL');
INSERT INTO parameter_limit (parameter_id, minimum, maximum, notes, min_inclusive, max_inclusive, evidence) VALUES (200236, 1, 99999, NULL, 1, 1, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id) SELECT 280535, 'parameter_limit', last_insert_rowid(), source_id FROM fact_source WHERE table_name = 'syntax_form' AND row_id = 200142;
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (2000868, 200142, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (2000869, 200142, 2000868, 1, 'KEYWORD', 0, NULL, 200009);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000870, 200142, 2000868, 2, 'PARAMETER', 0, NULL, 200235, 200013);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (2000871, 200142, 2000868, 3, 'KEYWORD', 0, NULL, 200010);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000872, 200142, 2000868, 4, 'PARAMETER', 0, NULL, 200236, 200002);
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 200142, id, 'PARTIAL', 'Only a jump, no ELSE', 'MANUAL' FROM action WHERE code = 'FLOW_IF';
INSERT INTO entry_error (entry_id, form_id, parameter_id, error_code, operation, cause, verified, position, evidence) VALUES (200107, NULL, NULL, 'INCORRECT_FORMAT', 'ADD', 'The IF...THEN is not written in its form ([1] p. 19).', 0, 1, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280536, 'entry_error', last_insert_rowid(), 200002, NULL, NULL);
INSERT INTO entry_error (entry_id, form_id, parameter_id, error_code, operation, cause, verified, position, evidence) VALUES (200107, NULL, NULL, 'ILLEGAL_LINE_NUMBER', 'ADD', 'The line number after THEN has the wrong form (compiler listing [7]).', 0, 2, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280537, 'entry_error', last_insert_rowid(), 200002, NULL, NULL);
INSERT INTO entry_error (entry_id, form_id, parameter_id, error_code, operation, cause, verified, position, evidence) VALUES (200107, NULL, NULL, 'UNDEFINED_NUMBER', 'ADD', 'The line after THEN does not exist ([1] p. 19).', 0, 3, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280538, 'entry_error', last_insert_rowid(), 200002, NULL, NULL);
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (200107, 200142, 1, 'Largest value of the sine', 'In card form: Looks for the largest sine by keeping the larger value found at each step of the loop.', '10 LET X0 = 0
20 LET M = SIN(0)
30 FOR N = 1 TO 300
40 LET X = N/100
50 IF SIN(X) LQU M THEN 100
60 LET X0 = X
70 LET M = SIN(X)
100 NEXT N
110 PRINT X0, M
999 END', NULL, 0, 'INFERRED');
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (200107, 200142, 2, 'Jumps in a loop', 'In card form: At the first pass the IF jumps to line 50, so the loop prints ONE and then TWO.', '10 FOR I = 1 TO 2
20 IF I EQU 1 THEN 50
30 PRINT ''TWO''
40 GOTO 60
50 PRINT ''ONE''
60 NEXT I
70 END', 'ONE
TWO', 0, 'INFERRED');

-- GOSUB (STATEMENT)
INSERT INTO entry (id, layer_id, name, category_id, operation, redefines_id, description, difference_notes, notes, no_errors, usage_mode, evidence) VALUES (200108, 200005, 'GOSUB', 1, 'REPLACE', 200011, 'Calls a subroutine: RETURN goes back to the statement after the GOSUB.', 'Unchanged on the cards: only the examples are rewritten in card form (single quotes, relations as words, data deck after END).', 'Part II of the May manual [1] is missing: taken from the 2nd edition manual [2] pp. 42-43, which says that a GOSUB inside a subroutine "just won''t work": no nesting. The compiler of February 1965 (DTSS-Win) already runs nested GOSUBs correctly. Kurtz [9] writes that GOSUB "used a stack for the return address", which does not agree with [2].', 0, 'PROGRAM', 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280539, 'entry', 200108, 200002, '42-43', NULL);
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, return_min_inclusive, return_max_inclusive, precedence, associativity, operator_class_id, evidence) VALUES (200143, 200108, 1, NULL, NULL, 'GOSUB N', NULL, NULL, NULL, 1, 1, NULL, NULL, NULL, 'INFERRED');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280540, 'syntax_form', 200143, 200002, '42-43', NULL);
INSERT INTO syntax_difference (form_id, kind, description, evidence) VALUES (200143, 'NOTATION', 'The manual prints a typical statement (`GOSUB N`) instead of a general form: its letters, numbers or words stand for the parts that the rebuilt syntax names. Same statement, another notation; no behaviour differs.', 'INFERRED');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (200237, 200143, 'line', 'NONE', 'UNDEFINED_NUMBER', 'ERROR', 'Target line number.', 'INFERRED');
INSERT INTO parameter_limit (parameter_id, minimum, maximum, notes, min_inclusive, max_inclusive, evidence) VALUES (200237, 1, 99999, NULL, 1, 1, 'INFERRED');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (2000873, 200143, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (2000874, 200143, 2000873, 1, 'KEYWORD', 0, NULL, 200015);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000875, 200143, 2000873, 2, 'PARAMETER', 0, NULL, 200237, 200002);
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 200143, id, 'FULL', NULL, 'MANUAL' FROM action WHERE code = 'FLOW_GOSUB';
INSERT INTO entry_error (entry_id, form_id, parameter_id, error_code, operation, cause, verified, position, evidence) VALUES (200108, NULL, NULL, 'INCORRECT_FORMAT', 'ADD', 'The statement is not written in its form (compiler listing [7]).', 0, 1, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280541, 'entry_error', last_insert_rowid(), 200002, NULL, NULL);
INSERT INTO entry_error (entry_id, form_id, parameter_id, error_code, operation, cause, verified, position, evidence) VALUES (200108, NULL, NULL, 'ILLEGAL_LINE_NUMBER', 'ADD', 'The line number has the wrong form or more than five digits (compiler listing [7]).', 0, 2, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280542, 'entry_error', last_insert_rowid(), 200002, NULL, NULL);
INSERT INTO entry_error (entry_id, form_id, parameter_id, error_code, operation, cause, verified, position, evidence) VALUES (200108, NULL, NULL, 'UNDEFINED_NUMBER', 'ADD', 'The line does not exist (compiler listing [7]).', 0, 3, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280543, 'entry_error', last_insert_rowid(), 200002, NULL, NULL);
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (200108, 200143, 1, 'Call a subroutine', 'In card form: STOP comes with the 2nd edition: in the 1st write `40 GO TO 120`.', '10 LET X = 3
20 GOSUB 100
30 PRINT Y
40 STOP
100 LET Y = X*X
110 RETURN
120 END', '9', 0, 'INFERRED');
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (200108, 200143, 2, 'Greatest common divisor', 'In card form: GCD 30 for 60 and 90, 8 for 38456 and 64872; it stops when the data run out.', '10 PRINT ''A'', ''B'', ''GCD''
20 READ A, B
30 LET X = A
40 LET Y = B
50 GOSUB 200
90 PRINT A, B, G
100 GOTO 20
200 LET Q = INT(X/Y)
210 LET R = X - Q*Y
220 IF R EQU 0 THEN 300
230 LET X = Y
240 LET Y = R
250 GOTO 200
300 LET G = Y
310 RETURN
999 END
60, 90
38456, 64872', NULL, 0, 'INFERRED');

-- RETURN (STATEMENT)
INSERT INTO entry (id, layer_id, name, category_id, operation, redefines_id, description, difference_notes, notes, no_errors, usage_mode, evidence) VALUES (200109, 200005, 'RETURN', 1, 'REPLACE', 200012, 'Goes back to the statement after the last GOSUB.', 'Unchanged on the cards: only the examples are rewritten in card form (single quotes, relations as words, data deck after END).', 'Taken from the 2nd edition manual [2] (Part II of [1] is missing).', 0, 'PROGRAM', 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280544, 'entry', 200109, 200002, '42-43', NULL);
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, return_min_inclusive, return_max_inclusive, precedence, associativity, operator_class_id, evidence) VALUES (200144, 200109, 1, NULL, NULL, 'RETURN', NULL, NULL, NULL, 1, 1, NULL, NULL, NULL, 'INFERRED');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280545, 'syntax_form', 200144, 200002, '42-43', NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (2000876, 200144, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (2000877, 200144, 2000876, 1, 'KEYWORD', 0, NULL, 200016);
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 200144, id, 'FULL', NULL, 'MANUAL' FROM action WHERE code = 'FLOW_RETURN';
INSERT INTO entry_error (entry_id, form_id, parameter_id, error_code, operation, cause, verified, position, evidence) VALUES (200109, NULL, NULL, 'ILLEGAL_RETURN', 'ADD', 'RETURN before any GOSUB (from [2]).', 0, 1, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280546, 'entry_error', last_insert_rowid(), 200002, NULL, NULL);
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (200109, 200144, 1, 'Two calls', 'In card form: The same subroutine is called twice; each RETURN goes back to the line after its own GOSUB.', '10 GOSUB 100
20 GOSUB 100
30 GO TO 999
100 PRINT ''HELLO''
110 RETURN
999 END', 'HELLO
HELLO', 0, 'INFERRED');
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (200109, 200144, 2, 'GCD of three numbers', 'In card form: The same subroutine called twice: GCD 30, then 1.', '10 PRINT ''A'', ''B'', ''C'', ''GCD''
20 READ A, B, C
30 LET X = A
40 LET Y = B
50 GOSUB 200
60 LET X = G
70 LET Y = C
80 GOSUB 200
90 PRINT A, B, C, G
100 GOTO 20
200 LET Q = INT(X/Y)
210 LET R = X - Q*Y
220 IF R EQU 0 THEN 300
230 LET X = Y
240 LET Y = R
250 GOTO 200
300 LET G = Y
310 RETURN
999 END
60, 90, 120
38456, 64872, 98765', NULL, 0, 'INFERRED');

-- LOG (FUNCTION)
INSERT INTO entry (id, layer_id, name, category_id, operation, redefines_id, description, difference_notes, notes, no_errors, usage_mode, evidence) VALUES (200110, 200005, 'LOG', 3, 'REPLACE', 200020, 'Natural logarithm.', 'Unchanged on the cards: only the examples are rewritten in card form (single quotes, relations as words, data deck after END).', 'The 2nd edition manual [2] says that the logarithm is taken of the absolute value of the argument, with no message.', 0, 'PROGRAM', 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280547, 'entry', 200110, 200002, '5', NULL);
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, return_min_inclusive, return_max_inclusive, precedence, associativity, operator_class_id, evidence) VALUES (200145, 200110, 1, NULL, NULL, 'LOG(A)', 200002, NULL, NULL, 1, 1, NULL, NULL, NULL, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280548, 'syntax_form', 200145, 200002, '5', NULL);
INSERT INTO syntax_difference (form_id, kind, description, evidence) VALUES (200145, 'NOTATION', 'The manual prints a typical statement (`LOG(A)`) instead of a general form: its letters, numbers or words stand for the parts that the rebuilt syntax names. Same statement, another notation; no behaviour differs.', 'INFERRED');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (200238, 200145, 'expr', 'NONE', NULL, NULL, 'Numeric expression the function is applied to.', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (2000878, 200145, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (2000879, 200145, 2000878, 1, 'KEYWORD', 0, NULL, 200024);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (2000880, 200145, 2000878, 2, 'LITERAL', 1, NULL, '(');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000881, 200145, 2000878, 3, 'PARAMETER', 1, NULL, 200238, 200005);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (2000882, 200145, 2000878, 4, 'LITERAL', 1, NULL, ')');
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 200145, id, 'FULL', NULL, 'MANUAL' FROM action WHERE code = 'MATH_LN';
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (200110, 200145, 1, 'Average of 100 logarithms', 'In card form: Averages the common logarithms of the integers 1 to 100 with a DEF function; the result is 1.5797.', '10 PRINT ''AVERAGE OF 100 LOGS''
20 LET S = 0
30 FOR N = 1 TO 100
40 LET S = S + FNL(N)
50 NEXT N
60 LET S = S/100
70 PRINT S
80 DEF FNL(Z) = LOG(Z)/LOG(10)
99 END', 'AVERAGE OF 100 LOGS
1.5797', 0, 'INFERRED');
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (200110, 200145, 2, 'Natural and common logarithms', 'In card form: Prints the natural and the common logarithm of the numbers from 1 to 10.', '10 FOR X = 1 TO 10
20 PRINT X, LOG(X), LOG(X)/LOG(10)
30 NEXT X
40 END', NULL, 0, 'INFERRED');

-- FN (FUNCTION)
INSERT INTO entry (id, layer_id, name, category_id, operation, redefines_id, description, difference_notes, notes, no_errors, usage_mode, evidence) VALUES (200111, 200005, 'FN', 3, 'REPLACE', 200025, 'Calls a function defined with DEF.', 'Unchanged on the cards: only the examples are rewritten in card form (single quotes, relations as words, data deck after END).', NULL, 0, 'PROGRAM', 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280549, 'entry', 200111, 200002, '13', NULL);
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, return_min_inclusive, return_max_inclusive, precedence, associativity, operator_class_id, evidence) VALUES (200146, 200111, 1, NULL, NULL, 'FNC(X)', 200002, NULL, NULL, 1, 1, NULL, NULL, NULL, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280550, 'syntax_form', 200146, 200002, '13', NULL);
INSERT INTO syntax_difference (form_id, kind, description, evidence) VALUES (200146, 'NOTATION', 'The manual prints a typical statement (`FNC(X)`) instead of a general form: its letters, numbers or words stand for the parts that the rebuilt syntax names. Same statement, another notation; no behaviour differs.', 'INFERRED');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (200239, 200146, 'name', 'NONE', NULL, NULL, 'Name of the function.', 'MANUAL');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (200240, 200146, 'argument', 'NONE', NULL, NULL, 'Value passed to the function.', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (2000883, 200146, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (2000884, 200146, 2000883, 1, 'KEYWORD', 0, NULL, 200012);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000885, 200146, 2000883, 2, 'PARAMETER', 1, NULL, 200239, 200004);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (2000886, 200146, 2000883, 3, 'LITERAL', 1, NULL, '(');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000887, 200146, 2000883, 4, 'PARAMETER', 1, NULL, 200240, 200005);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (2000888, 200146, 2000883, 5, 'LITERAL', 1, NULL, ')');
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 200146, id, 'FULL', NULL, 'MANUAL' FROM action WHERE code = 'FN_CALL';
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (200111, 200146, 1, 'Root of a function', 'In card form: Finds the root of a function by halving the step until the value is small enough: .837585.', '10 PRINT ''ROOT OF FUNCTION.''
30 DEF FNF(Z) = Z↑5 + Z↑3 - 1
40 LET X = 0
50 LET D = .5
60 LET Y = FNF(X)
70 IF Y EQU 0 THEN 200
80 IF Y GRT 0 THEN 150
90 LET X = X + D
100 GO TO 160
150 LET X = X - D
160 IF D LSS .0001 THEN 200
170 LET D = D/2
180 GO TO 60
200 PRINT ''ROOT ='' X
999 END', 'ROOT OF FUNCTION.
ROOT = .837585', 0, 'INFERRED');

-- FOR...TO...STEP (STATEMENT)
INSERT INTO entry (id, layer_id, name, category_id, operation, redefines_id, description, difference_notes, notes, no_errors, usage_mode, evidence) VALUES (200112, 200005, 'FOR...TO...STEP', 1, 'REPLACE', 200038, 'Starts a loop: the variable goes from the first value to the second in steps of 1 or of the STEP value.', 'Unchanged on the cards: only the examples are rewritten in card form (single quotes, relations as words, data deck after END).', 'If the first value is already past the final one the body is skipped: after `50 FOR Z = 2 TO -2` Z is 1, the first value minus the step [2] p. 30. At most 26 FOR in a program [2] p. 55.', 0, 'PROGRAM', 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280551, 'entry', 200112, 200002, '29-30, 56', NULL);
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, return_min_inclusive, return_max_inclusive, precedence, associativity, operator_class_id, evidence) VALUES (200147, 200112, 1, NULL, NULL, 'FOR <unsubscripted variable> = <expression> TO <expression> STEP <expression>', NULL, NULL, NULL, 1, 1, NULL, NULL, NULL, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280552, 'syntax_form', 200147, 200002, '29-30, 56', NULL);
INSERT INTO syntax_difference (form_id, kind, description, evidence) VALUES (200147, 'NOTATION', 'The manual names the parts of the statement between angle brackets (`FOR <unsubscripted variable> = <expression> TO <expression> STEP <expression>`); the rebuilt syntax names them in its own words. Same statement, another notation.', 'INFERRED');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (200241, 200147, 'var', 'NONE', NULL, NULL, 'Loop control variable.', 'MANUAL');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (200242, 200147, 'start', 'NONE', NULL, NULL, 'Initial value.', 'MANUAL');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (200243, 200147, 'limit', 'NONE', NULL, NULL, 'Final value.', 'MANUAL');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (200244, 200147, 'incr', 'NONE', NULL, NULL, 'Increment; defaults to 1 if STEP is omitted.', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (2000889, 200147, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (2000890, 200147, 2000889, 1, 'KEYWORD', 0, NULL, 200004);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000891, 200147, 2000889, 2, 'PARAMETER', 0, NULL, 200241, 200007);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (2000892, 200147, 2000889, 3, 'KEYWORD', 0, NULL, 200034);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000893, 200147, 2000889, 4, 'PARAMETER', 0, NULL, 200242, 200005);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (2000894, 200147, 2000889, 5, 'KEYWORD', 0, NULL, 200005);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000895, 200147, 2000889, 6, 'PARAMETER', 0, NULL, 200243, 200005);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (2000896, 200147, 2000889, 7, 'OPTIONAL', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (2000897, 200147, 2000896, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (2000898, 200147, 2000897, 1, 'KEYWORD', 0, NULL, 200006);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000899, 200147, 2000897, 2, 'PARAMETER', 0, NULL, 200244, 200005);
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 200147, id, 'FULL', NULL, 'MANUAL' FROM action WHERE code = 'FLOW_FOR';
INSERT INTO entry_error (entry_id, form_id, parameter_id, error_code, operation, cause, verified, position, evidence) VALUES (200112, NULL, NULL, 'INCORRECT_FORMAT', 'ADD', 'The FOR is not written in its form ([1] p. 19, [2]).', 0, 1, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280553, 'entry_error', last_insert_rowid(), 200002, NULL, NULL);
INSERT INTO entry_error (entry_id, form_id, parameter_id, error_code, operation, cause, verified, position, evidence) VALUES (200112, NULL, NULL, 'TOO_MANY_LOOPS', 'ADD', 'More than 26 FOR statements (from [2]).', 0, 2, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280554, 'entry_error', last_insert_rowid(), 200002, NULL, NULL);
INSERT INTO entry_error (entry_id, form_id, parameter_id, error_code, operation, cause, verified, position, evidence) VALUES (200112, NULL, NULL, 'FOR_WITHOUT_NEXT', 'ADD', 'No NEXT closes the loop (from [2]).', 0, 3, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280555, 'entry_error', last_insert_rowid(), 200002, NULL, NULL);
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (200112, 200147, 1, 'A loop run zero times', 'In card form: The loop body never runs; afterwards Z holds the first value minus the step, 1.', '10 FOR Z = 2 TO -2
20 NEXT Z
30 PRINT Z
40 END', '1', 0, 'INFERRED');
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (200112, 200147, 2, 'Loop variable with a digit', 'In card form: From the 2nd edition the loop variable can be a letter followed by a digit, like X1.', '10 FOR X1 = 1 TO 2
20 PRINT X1
30 NEXT X1
40 END', '1
2', 0, 'INFERRED');
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (200112, 200147, 3, 'Value after the loop', 'In card form: After the loop the variable keeps the value of its last pass.', '10 FOR X = 1 TO 2 STEP .5
20 PRINT X
30 NEXT X
40 PRINT ''AFTER'', X
50 FOR I = 1 TO 3
60 NEXT I
70 PRINT ''AFTER'', I
80 END', NULL, 0, 'INFERRED');
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (200112, 200147, 4, 'Limit computed once', 'In card form: Changing N inside the loop changes nothing.', '10 LET N = 3
20 FOR I = 1 TO N
30 LET N = 10
40 PRINT I;
50 NEXT I
60 END', NULL, 0, 'INFERRED');

-- NEXT (STATEMENT)
INSERT INTO entry (id, layer_id, name, category_id, operation, redefines_id, description, difference_notes, notes, no_errors, usage_mode, evidence) VALUES (200113, 200005, 'NEXT', 1, 'REPLACE', 200039, 'Ends the loop of the FOR with the same variable.', 'Unchanged on the cards: only the examples are rewritten in card form (single quotes, relations as words, data deck after END).', NULL, 0, 'PROGRAM', 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280556, 'entry', 200113, 200002, '29, 56', NULL);
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, return_min_inclusive, return_max_inclusive, precedence, associativity, operator_class_id, evidence) VALUES (200148, 200113, 1, NULL, NULL, 'NEXT <unsubscripted variable>', NULL, NULL, NULL, 1, 1, NULL, NULL, NULL, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280557, 'syntax_form', 200148, 200002, '29, 56', NULL);
INSERT INTO syntax_difference (form_id, kind, description, evidence) VALUES (200148, 'NOTATION', 'The manual names the parts of the statement between angle brackets (`NEXT <unsubscripted variable>`); the rebuilt syntax names them in its own words. Same statement, another notation.', 'INFERRED');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (200245, 200148, 'var', 'NONE', NULL, NULL, 'Loop control variable.', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (2000900, 200148, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (2000901, 200148, 2000900, 1, 'KEYWORD', 0, NULL, 200007);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (2000902, 200148, 2000900, 2, 'PARAMETER', 0, NULL, 200245, 200007);
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 200148, id, 'FULL', NULL, 'MANUAL' FROM action WHERE code = 'FLOW_NEXT';
INSERT INTO entry_error (entry_id, form_id, parameter_id, error_code, operation, cause, verified, position, evidence) VALUES (200113, NULL, NULL, 'NOT_MATCH_WITH_FOR', 'ADD', 'Another variable than the FOR''s, or loops crossed (from [2]).', 0, 1, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280558, 'entry_error', last_insert_rowid(), 200002, NULL, NULL);
INSERT INTO entry_error (entry_id, form_id, parameter_id, error_code, operation, cause, verified, position, evidence) VALUES (200113, NULL, NULL, 'INCORRECT_FORMAT', 'ADD', 'The statement is not written in its form (compiler listing [7]).', 0, 2, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280559, 'entry_error', last_insert_rowid(), 200002, NULL, NULL);
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (200113, 200148, 1, 'Table of exponentials', 'In card form: Prints a table of X and EXP(X) for X from 0 to 20.', '10 PRINT ''X'', ''EXP(X)''
20 FOR X = 0 TO 20
30 PRINT X, EXP(X)
40 NEXT X
50 END', NULL, 0, 'INFERRED');
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (200113, 200148, 2, 'Nested loops', 'In card form: An inner loop inside an outer one: each NEXT closes the variable it names, the inner loop first.', '10 FOR X = 1 TO 5 STEP 3
30 FOR Y = 1 TO X
40 PRINT X, Y
50 NEXT Y
60 NEXT X
70 END', NULL, 0, 'INFERRED');

-- STOP (STATEMENT)
INSERT INTO entry (id, layer_id, name, category_id, operation, redefines_id, description, difference_notes, notes, no_errors, usage_mode, evidence) VALUES (200114, 200005, 'STOP', 1, 'REPLACE', 200041, 'Stops the program.', 'Unchanged on the cards: only the examples are rewritten in card form (single quotes, relations as words, data deck after END).', 'It can replace a GO TO the END line where a program has several ends [2] p. 45. The command STOP typed at the Teletype, which stops whatever is going on, belongs to the time-sharing system (see the firmware of the machine). It has no parameter and cannot fail: DTSS-Win (compiler of February 1965) stops silently, as line 1, in the middle of the program and as the only statement before END (tests T359, T360, T362); inside a subroutine it ends the run at once, with no message (T568: only the 1 before the STOP is printed).', 1, 'PROGRAM', 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280560, 'entry', 200114, 200002, '45', NULL);
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, return_min_inclusive, return_max_inclusive, precedence, associativity, operator_class_id, evidence) VALUES (200149, 200114, 1, NULL, NULL, 'STOP', NULL, NULL, NULL, 1, 1, NULL, NULL, NULL, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280561, 'syntax_form', 200149, 200002, '45', NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (2000903, 200149, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (2000904, 200149, 2000903, 1, 'KEYWORD', 0, NULL, 200040);
INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) SELECT 200149, id, 'FULL', NULL, 'MANUAL' FROM action WHERE code = 'FLOW_STOP';
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (200114, 200149, 1, 'Two ends', 'In card form: STOP ends the run in the middle of the program: it prints 4 and not NEGATIVE.', '10 READ X
20 IF X LSS 0 THEN 50
30 PRINT SQR(X)
40 STOP
50 PRINT ''NEGATIVE''
99 END
16', '4', 0, 'INFERRED');

INSERT INTO reference (entry_id, related_entry_id, kind) VALUES (200103, 200105, 'SEE_ALSO');
INSERT INTO reference (entry_id, related_entry_id, kind) VALUES (200104, 200105, 'SEE_ALSO');
INSERT INTO reference (entry_id, related_entry_id, kind) VALUES (200102, 200099, 'SEE_ALSO');
INSERT INTO block_structure (id, layer_id, code, name, kind_id, operation, redefines_id, evidence) SELECT 208006, 200005, 'FOR_NEXT', 'FOR...NEXT loop', id, 'REPLACE', 208003, 'MANUAL' FROM control_structure_kind WHERE code = 'FOR';
INSERT INTO block_structure_part (id, structure_id, position, role, entry_id, form_id, evidence) VALUES (208111, 208006, 1, 'OPEN', 200112, NULL, 'MANUAL');
INSERT INTO block_structure_part (id, structure_id, position, role, entry_id, form_id, evidence) VALUES (208112, 208006, 2, 'CLOSE', 200113, NULL, 'MANUAL');
INSERT INTO block_structure (id, layer_id, code, name, kind_id, operation, redefines_id, evidence) SELECT 208007, 200005, 'GOSUB_RETURN', 'GOSUB...RETURN subroutine call', id, 'REPLACE', 208002, 'MANUAL' FROM control_structure_kind WHERE code = 'GOSUB';
INSERT INTO block_structure_part (id, structure_id, position, role, entry_id, form_id, evidence) VALUES (208113, 208007, 1, 'OPEN', 200108, NULL, 'MANUAL');
INSERT INTO block_structure_part (id, structure_id, position, role, entry_id, form_id, evidence) VALUES (208114, 208007, 2, 'CLOSE', 200109, NULL, 'MANUAL');
INSERT INTO open_question (layer_id, position, question) VALUES (200005, 1, 'Card BASIC: how is the power written on the cards? The table s2 of the compiler [7] has the up arrow (code 47, 11-8-7 by the zone + row reading), but the manual does not say. Are the other limits (constants, GO TO) those of the Teletype version?');

UPDATE parameter_kind SET data_type_id = 200001, is_line_number = 1, minimum = 1, maximum = 99999 WHERE firmware_id IS NOT NULL AND code = 'LINE_NUMBER' AND id BETWEEN 200000 AND 209999;
COMMIT;
INSERT INTO fact_source (id, table_name, row_id, source_id, location) SELECT 262000 + (id - 203500), 'key_code', id, 200002, 'ch. IV' FROM key_code WHERE layer_id = 200005 AND operation = 'REMOVE';
INSERT INTO fact_source (id, table_name, row_id, source_id) SELECT 270000 + ROW_NUMBER() OVER (ORDER BY id) + 100, 'keyword', id, 200001 FROM keyword WHERE layer_id = 200001 AND evidence = 'MANUAL';
INSERT INTO fact_source (id, table_name, row_id, source_id) SELECT 270000 + ROW_NUMBER() OVER (ORDER BY id) + 200, 'keyword', id, 200002 FROM keyword WHERE layer_id = 200002 AND evidence = 'MANUAL';
INSERT INTO fact_source (id, table_name, row_id, source_id) SELECT 270000 + ROW_NUMBER() OVER (ORDER BY id) + 300, 'keyword', id, 200003 FROM keyword WHERE layer_id = 200003 AND evidence = 'MANUAL';
INSERT INTO fact_source (id, table_name, row_id, source_id) SELECT 270000 + ROW_NUMBER() OVER (ORDER BY id) + 400, 'keyword', id, 200004 FROM keyword WHERE layer_id = 200004 AND evidence = 'MANUAL';
INSERT INTO fact_source (id, table_name, row_id, source_id) SELECT 270000 + ROW_NUMBER() OVER (ORDER BY id) + 500, 'keyword', id, 200002 FROM keyword WHERE layer_id = 200005 AND evidence = 'MANUAL';
INSERT INTO fact_source (id, table_name, row_id, source_id) SELECT 271000 + ROW_NUMBER() OVER (ORDER BY id) + 100, 'parameter_kind', id, 200001 FROM parameter_kind WHERE layer_id = 200001 AND evidence = 'MANUAL';
INSERT INTO fact_source (id, table_name, row_id, source_id) SELECT 271000 + ROW_NUMBER() OVER (ORDER BY id) + 200, 'parameter_kind', id, 200002 FROM parameter_kind WHERE layer_id = 200002 AND evidence = 'MANUAL';
INSERT INTO fact_source (id, table_name, row_id, source_id) SELECT 271000 + ROW_NUMBER() OVER (ORDER BY id) + 300, 'parameter_kind', id, 200003 FROM parameter_kind WHERE layer_id = 200003 AND evidence = 'MANUAL';
INSERT INTO fact_source (id, table_name, row_id, source_id) SELECT 271000 + ROW_NUMBER() OVER (ORDER BY id) + 400, 'parameter_kind', id, 200004 FROM parameter_kind WHERE layer_id = 200004 AND evidence = 'MANUAL';
INSERT INTO fact_source (id, table_name, row_id, source_id) SELECT 271000 + ROW_NUMBER() OVER (ORDER BY id) + 500, 'parameter_kind', id, 200002 FROM parameter_kind WHERE layer_id = 200005 AND evidence = 'MANUAL';
INSERT INTO fact_source (id, table_name, row_id, source_id) SELECT 272000 + ROW_NUMBER() OVER (ORDER BY id) + 100, 'error', id, 200001 FROM error WHERE layer_id = 200001 AND evidence = 'MANUAL';
INSERT INTO fact_source (id, table_name, row_id, source_id) SELECT 272000 + ROW_NUMBER() OVER (ORDER BY id) + 200, 'error', id, 200002 FROM error WHERE layer_id = 200002 AND evidence = 'MANUAL';
INSERT INTO fact_source (id, table_name, row_id, source_id) SELECT 272000 + ROW_NUMBER() OVER (ORDER BY id) + 300, 'error', id, 200003 FROM error WHERE layer_id = 200003 AND evidence = 'MANUAL';
INSERT INTO fact_source (id, table_name, row_id, source_id) SELECT 272000 + ROW_NUMBER() OVER (ORDER BY id) + 400, 'error', id, 200004 FROM error WHERE layer_id = 200004 AND evidence = 'MANUAL';
INSERT INTO fact_source (id, table_name, row_id, source_id) SELECT 272000 + ROW_NUMBER() OVER (ORDER BY id) + 500, 'error', id, 200002 FROM error WHERE layer_id = 200005 AND evidence = 'MANUAL';
INSERT INTO fact_source (id, table_name, row_id, source_id) SELECT 273000 + ROW_NUMBER() OVER (ORDER BY id) + 100, 'variable_kind', id, 200001 FROM variable_kind WHERE layer_id = 200001 AND evidence = 'MANUAL';
INSERT INTO fact_source (id, table_name, row_id, source_id) SELECT 273000 + ROW_NUMBER() OVER (ORDER BY id) + 200, 'variable_kind', id, 200002 FROM variable_kind WHERE layer_id = 200002 AND evidence = 'MANUAL';
INSERT INTO fact_source (id, table_name, row_id, source_id) SELECT 273000 + ROW_NUMBER() OVER (ORDER BY id) + 300, 'variable_kind', id, 200003 FROM variable_kind WHERE layer_id = 200003 AND evidence = 'MANUAL';
INSERT INTO fact_source (id, table_name, row_id, source_id) SELECT 273000 + ROW_NUMBER() OVER (ORDER BY id) + 400, 'variable_kind', id, 200004 FROM variable_kind WHERE layer_id = 200004 AND evidence = 'MANUAL';
INSERT INTO fact_source (id, table_name, row_id, source_id) SELECT 273000 + ROW_NUMBER() OVER (ORDER BY id) + 500, 'variable_kind', id, 200002 FROM variable_kind WHERE layer_id = 200005 AND evidence = 'MANUAL';
INSERT INTO fact_source (id, table_name, row_id, source_id) SELECT 274000 + ROW_NUMBER() OVER (ORDER BY id) + 100, 'data_type', id, 200001 FROM data_type WHERE layer_id = 200001 AND evidence = 'MANUAL';
INSERT INTO fact_source (id, table_name, row_id, source_id) SELECT 274000 + ROW_NUMBER() OVER (ORDER BY id) + 200, 'data_type', id, 200002 FROM data_type WHERE layer_id = 200002 AND evidence = 'MANUAL';
INSERT INTO fact_source (id, table_name, row_id, source_id) SELECT 274000 + ROW_NUMBER() OVER (ORDER BY id) + 300, 'data_type', id, 200003 FROM data_type WHERE layer_id = 200003 AND evidence = 'MANUAL';
INSERT INTO fact_source (id, table_name, row_id, source_id) SELECT 274000 + ROW_NUMBER() OVER (ORDER BY id) + 400, 'data_type', id, 200004 FROM data_type WHERE layer_id = 200004 AND evidence = 'MANUAL';
INSERT INTO fact_source (id, table_name, row_id, source_id) SELECT 274000 + ROW_NUMBER() OVER (ORDER BY id) + 500, 'data_type', id, 200002 FROM data_type WHERE layer_id = 200005 AND evidence = 'MANUAL';
INSERT INTO fact_source (id, table_name, row_id, source_id) SELECT 275000 + ROW_NUMBER() OVER (ORDER BY id) + 100, 'block_structure', id, 200001 FROM block_structure WHERE layer_id = 200001 AND evidence = 'MANUAL';
INSERT INTO fact_source (id, table_name, row_id, source_id) SELECT 275000 + ROW_NUMBER() OVER (ORDER BY id) + 200, 'block_structure', id, 200002 FROM block_structure WHERE layer_id = 200002 AND evidence = 'MANUAL';
INSERT INTO fact_source (id, table_name, row_id, source_id) SELECT 275000 + ROW_NUMBER() OVER (ORDER BY id) + 300, 'block_structure', id, 200003 FROM block_structure WHERE layer_id = 200003 AND evidence = 'MANUAL';
INSERT INTO fact_source (id, table_name, row_id, source_id) SELECT 275000 + ROW_NUMBER() OVER (ORDER BY id) + 400, 'block_structure', id, 200004 FROM block_structure WHERE layer_id = 200004 AND evidence = 'MANUAL';
INSERT INTO fact_source (id, table_name, row_id, source_id) SELECT 275000 + ROW_NUMBER() OVER (ORDER BY id) + 500, 'block_structure', id, 200002 FROM block_structure WHERE layer_id = 200005 AND evidence = 'MANUAL';
INSERT INTO fact_source (id, table_name, row_id, source_id) SELECT 276000 + ROW_NUMBER() OVER (ORDER BY p.id), 'block_structure_part', p.id, f.source_id FROM block_structure_part p JOIN block_structure b ON b.id = p.structure_id JOIN fact_source f ON f.table_name = 'block_structure' AND f.row_id = b.id WHERE p.evidence = 'MANUAL';
INSERT INTO fact_source (id, table_name, row_id, source_id) SELECT 277000 + ROW_NUMBER() OVER (ORDER BY p.id), 'parameter', p.id, f.source_id FROM parameter p JOIN fact_source f ON f.table_name = 'syntax_form' AND f.row_id = p.form_id WHERE p.id BETWEEN 200000 AND 299999 AND p.evidence = 'MANUAL';
INSERT INTO fact_source (id, table_name, row_id, source_id) SELECT 277500 + ROW_NUMBER() OVER (ORDER BY p.id), 'parameter', p.id, f.source_id FROM parameter p JOIN fact_source f ON f.table_name = 'firmware_command' AND f.row_id = p.firmware_command_id WHERE p.id BETWEEN 200000 AND 299999 AND p.evidence = 'MANUAL';
INSERT INTO fact_source (id, table_name, row_id, source_id, page) SELECT 278500 + ROW_NUMBER() OVER (ORDER BY id), 'character_code', id, 200004, '68' FROM character_code WHERE id BETWEEN 291000 AND 292999 AND kind = 'PRINTABLE' AND code BETWEEN 32 AND 94 AND evidence = 'MANUAL' AND name IS NULL;
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280562, 'hardware_module', 290001, 200015, NULL, NULL);
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280563, 'hardware_module', 290002, 200011, NULL, NULL);
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280564, 'firmware', 290001, 200015, NULL, NULL);
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280565, 'firmware', 290002, 200011, NULL, NULL);
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280566, 'machine', 200001, 200005, NULL, NULL);
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280567, 'machine', 200002, 200006, NULL, NULL);
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280568, 'machine', 200002, 200008, NULL, NULL);
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280569, 'machine', 200002, 200009, NULL, NULL);
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) VALUES (280570, 'machine', 200003, 200009, NULL, NULL);
INSERT INTO fact_source (id, table_name, row_id, source_id) SELECT 279000 + ROW_NUMBER() OVER (ORDER BY pk.id), 'parameter_kind', pk.id, MIN(f.source_id) FROM parameter_kind pk JOIN firmware_command c ON c.firmware_id = pk.firmware_id JOIN fact_source f ON f.table_name = 'firmware_command' AND f.row_id = c.id WHERE pk.id BETWEEN 200000 AND 299999 AND pk.evidence = 'MANUAL' AND pk.firmware_id IS NOT NULL GROUP BY pk.id;
INSERT INTO fact_source (id, table_name, row_id, source_id) SELECT 279500 + ROW_NUMBER() OVER (ORDER BY id), 'character_code', id, 200010 FROM character_code WHERE id BETWEEN 291000 AND 292999 AND notes LIKE '%[10]%';
INSERT INTO fact_source (id, table_name, row_id, source_id) SELECT 279600 + ROW_NUMBER() OVER (ORDER BY id), 'key_code', id, 200016 FROM key_code WHERE id BETWEEN 200000 AND 299999 AND notes LIKE '%[16]%';
INSERT INTO fact_source (id, table_name, row_id, source_id) SELECT 279700 + ROW_NUMBER() OVER (ORDER BY id), 'firmware', id, 200013 FROM firmware WHERE id BETWEEN 200000 AND 299999 AND notes LIKE '%[13]%';
INSERT INTO fact_source (id, table_name, row_id, source_id, page) SELECT 278000 + ROW_NUMBER() OVER (ORDER BY id), 'character_code', id, CASE WHEN id < 292000 THEN 200017 ELSE 200018 END, CASE WHEN id < 292000 THEN '5-6' ELSE '7' END FROM character_code WHERE id BETWEEN 291000 AND 292999 AND evidence = 'MANUAL' AND name IS NOT NULL;
INSERT INTO entry_review (id, entry_id, property, outcome, reviewed_on, source_id, notes) SELECT 287001, id, 'SYNTAX', 'CONFIRMED', '2026-12-30', NULL, 'Cases T730-T740.' FROM entry WHERE layer_id = 200002 AND name = 'NEXT' AND operation != 'REMOVE';
INSERT INTO entry_review (id, entry_id, property, outcome, reviewed_on, source_id, notes) SELECT 287002, id, 'LIMITS', 'NOT_COVERED', '2026-12-30', NULL, 'No case of the battery covers it.' FROM entry WHERE layer_id = 200002 AND name = 'NEXT' AND operation != 'REMOVE';
INSERT INTO entry_review (id, entry_id, property, outcome, reviewed_on, source_id, notes) SELECT 287003, id, 'PARAMETER_TYPES', 'CONFIRMED', '2026-12-30', NULL, 'A literal, a number or no variable gives ILLEGAL VARIABLE; two variables or a formula give INCORRECT FORMAT.' FROM entry WHERE layer_id = 200002 AND name = 'NEXT' AND operation != 'REMOVE';
INSERT INTO entry_review (id, entry_id, property, outcome, reviewed_on, source_id, notes) SELECT 287004, id, 'VARIABLE_TYPES', 'CONFIRMED', '2026-12-30', NULL, 'The variable keeps the last value of the loop (T734).' FROM entry WHERE layer_id = 200002 AND name = 'NEXT' AND operation != 'REMOVE';
INSERT INTO entry_review (id, entry_id, property, outcome, reviewed_on, source_id, notes) SELECT 287005, id, 'RETURN_TYPE', 'NOT_COVERED', '2026-12-30', NULL, 'No case of the battery covers it.' FROM entry WHERE layer_id = 200002 AND name = 'NEXT' AND operation != 'REMOVE';
INSERT INTO entry_review (id, entry_id, property, outcome, reviewed_on, source_id, notes) SELECT 287006, id, 'ERRORS', 'CONFIRMED', '2026-12-30', NULL, 'NEXT before FOR gives NOT MATCHED WITH FOR (T730).' FROM entry WHERE layer_id = 200002 AND name = 'NEXT' AND operation != 'REMOVE';
INSERT INTO entry_review (id, entry_id, property, outcome, reviewed_on, source_id, notes) SELECT 287007, id, 'EFFECT', 'CONFIRMED', '2026-12-30', NULL, 'Cases T731-T740.' FROM entry WHERE layer_id = 200002 AND name = 'NEXT' AND operation != 'REMOVE';
INSERT INTO entry_review (id, entry_id, property, outcome, reviewed_on, source_id, notes) SELECT 287008, id, 'VERSION_DIFFERENCES', 'NOT_COVERED', '2026-12-30', NULL, 'Only the compiler of February 1965 was run.' FROM entry WHERE layer_id = 200002 AND name = 'NEXT' AND operation != 'REMOVE';
INSERT INTO entry_review (id, entry_id, property, outcome, reviewed_on, source_id, notes) SELECT 287009, id, 'SYNTAX', 'CONFIRMED', '2026-12-30', NULL, 'Cases T766-T773: empty fields and leading or trailing commas accepted.' FROM entry WHERE layer_id = 200002 AND name = 'DATA' AND operation != 'REMOVE';
INSERT INTO entry_review (id, entry_id, property, outcome, reviewed_on, source_id, notes) SELECT 287010, id, 'LIMITS', 'CONFIRMED', '2026-12-30', NULL, 'Cases T779-T782: 16-digit constants loop, 17 digits ILLEGAL CONSTANT; 64 values.' FROM entry WHERE layer_id = 200002 AND name = 'DATA' AND operation != 'REMOVE';
INSERT INTO entry_review (id, entry_id, property, outcome, reviewed_on, source_id, notes) SELECT 287011, id, 'PARAMETER_TYPES', 'CONFIRMED', '2026-12-30', NULL, 'A label or a formula loops on OVERFLOW IN 0 (T771, T773); DATA A reads 0 (T772).' FROM entry WHERE layer_id = 200002 AND name = 'DATA' AND operation != 'REMOVE';
INSERT INTO entry_review (id, entry_id, property, outcome, reviewed_on, source_id, notes) SELECT 287012, id, 'VARIABLE_TYPES', 'NOT_COVERED', '2026-12-30', NULL, 'No case of the battery covers it.' FROM entry WHERE layer_id = 200002 AND name = 'DATA' AND operation != 'REMOVE';
INSERT INTO entry_review (id, entry_id, property, outcome, reviewed_on, source_id, notes) SELECT 287013, id, 'RETURN_TYPE', 'NOT_COVERED', '2026-12-30', NULL, 'No case of the battery covers it.' FROM entry WHERE layer_id = 200002 AND name = 'DATA' AND operation != 'REMOVE';
INSERT INTO entry_review (id, entry_id, property, outcome, reviewed_on, source_id, notes) SELECT 287014, id, 'ERRORS', 'CONFIRMED', '2026-12-30', NULL, 'No DATA value gives NO DATA at READ (T766); DATA after END is ignored (T783).' FROM entry WHERE layer_id = 200002 AND name = 'DATA' AND operation != 'REMOVE';
INSERT INTO entry_review (id, entry_id, property, outcome, reviewed_on, source_id, notes) SELECT 287015, id, 'EFFECT', 'CONFIRMED', '2026-12-30', NULL, 'Cases T767-T770.' FROM entry WHERE layer_id = 200002 AND name = 'DATA' AND operation != 'REMOVE';
INSERT INTO entry_review (id, entry_id, property, outcome, reviewed_on, source_id, notes) SELECT 287016, id, 'VERSION_DIFFERENCES', 'NOT_COVERED', '2026-12-30', NULL, 'Only the compiler of February 1965 was run.' FROM entry WHERE layer_id = 200002 AND name = 'DATA' AND operation != 'REMOVE';
INSERT INTO entry_review (id, entry_id, property, outcome, reviewed_on, source_id, notes) SELECT 287017, id, 'SYNTAX', 'CONFIRMED', '2026-12-30', NULL, 'STOP 1 and STOP, are accepted and the argument is ignored (T816, T817).' FROM entry WHERE layer_id = 200002 AND name = 'STOP' AND operation != 'REMOVE';
INSERT INTO entry_review (id, entry_id, property, outcome, reviewed_on, source_id, notes) SELECT 287018, id, 'LIMITS', 'NOT_COVERED', '2026-12-30', NULL, 'No case of the battery covers it.' FROM entry WHERE layer_id = 200002 AND name = 'STOP' AND operation != 'REMOVE';
INSERT INTO entry_review (id, entry_id, property, outcome, reviewed_on, source_id, notes) SELECT 287019, id, 'PARAMETER_TYPES', 'NOT_COVERED', '2026-12-30', NULL, 'No case of the battery covers it.' FROM entry WHERE layer_id = 200002 AND name = 'STOP' AND operation != 'REMOVE';
INSERT INTO entry_review (id, entry_id, property, outcome, reviewed_on, source_id, notes) SELECT 287020, id, 'VARIABLE_TYPES', 'NOT_COVERED', '2026-12-30', NULL, 'No case of the battery covers it.' FROM entry WHERE layer_id = 200002 AND name = 'STOP' AND operation != 'REMOVE';
INSERT INTO entry_review (id, entry_id, property, outcome, reviewed_on, source_id, notes) SELECT 287021, id, 'RETURN_TYPE', 'NOT_COVERED', '2026-12-30', NULL, 'No case of the battery covers it.' FROM entry WHERE layer_id = 200002 AND name = 'STOP' AND operation != 'REMOVE';
INSERT INTO entry_review (id, entry_id, property, outcome, reviewed_on, source_id, notes) SELECT 287022, id, 'ERRORS', 'CONFIRMED', '2026-12-30', NULL, 'A program with STOP and no END prints a series of ILLEGAL NUMBER lines (T819).' FROM entry WHERE layer_id = 200002 AND name = 'STOP' AND operation != 'REMOVE';
INSERT INTO entry_review (id, entry_id, property, outcome, reviewed_on, source_id, notes) SELECT 287023, id, 'EFFECT', 'CONFIRMED', '2026-12-30', NULL, 'Cases T815-T819.' FROM entry WHERE layer_id = 200002 AND name = 'STOP' AND operation != 'REMOVE';
INSERT INTO entry_review (id, entry_id, property, outcome, reviewed_on, source_id, notes) SELECT 287024, id, 'VERSION_DIFFERENCES', 'NOT_COVERED', '2026-12-30', NULL, 'Only the compiler of February 1965 was run.' FROM entry WHERE layer_id = 200002 AND name = 'STOP' AND operation != 'REMOVE';
INSERT INTO entry_review (id, entry_id, property, outcome, reviewed_on, source_id, notes) SELECT 287025, id, 'SYNTAX', 'CORRECTED', '2026-12-30', NULL, 'The label form also accepts two literals with no separator (T671) and a literal plus a formula (T681); the description of the form says so now.' FROM entry WHERE layer_id = 200002 AND name = 'PRINT' AND operation != 'REMOVE';
INSERT INTO entry_review (id, entry_id, property, outcome, reviewed_on, source_id, notes) SELECT 287026, id, 'LIMITS', 'CONFIRMED', '2026-12-30', NULL, 'Five zones per line (T686, T687); a label of 100 characters is garbled at characters 83-84 (known).' FROM entry WHERE layer_id = 200002 AND name = 'PRINT' AND operation != 'REMOVE';
INSERT INTO entry_review (id, entry_id, property, outcome, reviewed_on, source_id, notes) SELECT 287027, id, 'PARAMETER_TYPES', 'CONFIRMED', '2026-12-30', NULL, 'A$, 1+"A", (1,2) and A B give ILLEGAL FORMULA; blanks inside a number are ignored (T669).' FROM entry WHERE layer_id = 200002 AND name = 'PRINT' AND operation != 'REMOVE';
INSERT INTO entry_review (id, entry_id, property, outcome, reviewed_on, source_id, notes) SELECT 287028, id, 'VARIABLE_TYPES', 'NOT_COVERED', '2026-12-30', NULL, 'No case of the battery covers it.' FROM entry WHERE layer_id = 200002 AND name = 'PRINT' AND operation != 'REMOVE';
INSERT INTO entry_review (id, entry_id, property, outcome, reviewed_on, source_id, notes) SELECT 287029, id, 'RETURN_TYPE', 'NOT_COVERED', '2026-12-30', NULL, 'No case of the battery covers it.' FROM entry WHERE layer_id = 200002 AND name = 'PRINT' AND operation != 'REMOVE';
INSERT INTO entry_review (id, entry_id, property, outcome, reviewed_on, source_id, notes) SELECT 287030, id, 'ERRORS', 'CONFIRMED', '2026-12-30', NULL, 'An unclosed label gives INCORRECT FORMAT.' FROM entry WHERE layer_id = 200002 AND name = 'PRINT' AND operation != 'REMOVE';
INSERT INTO entry_review (id, entry_id, property, outcome, reviewed_on, source_id, notes) SELECT 287031, id, 'EFFECT', 'CONFIRMED', '2026-12-30', NULL, 'Cases T669-T687: leading and double commas accepted (T676, T677), a trailing comma or semicolon keeps the line (T674, T675).' FROM entry WHERE layer_id = 200002 AND name = 'PRINT' AND operation != 'REMOVE';
INSERT INTO entry_review (id, entry_id, property, outcome, reviewed_on, source_id, notes) SELECT 287032, id, 'VERSION_DIFFERENCES', 'NOT_COVERED', '2026-12-30', NULL, 'Only the compiler of February 1965 was run.' FROM entry WHERE layer_id = 200002 AND name = 'PRINT' AND operation != 'REMOVE';
INSERT INTO entry_review (id, entry_id, property, outcome, reviewed_on, source_id, notes) SELECT 287033, id, 'SYNTAX', 'CONFIRMED', '2026-12-30', NULL, 'Cases T995-T1013: a trailing comma is accepted, two targets with no comma give INCORRECT FORMAT.' FROM entry WHERE layer_id = 200003 AND name = 'INPUT' AND operation != 'REMOVE';
INSERT INTO entry_review (id, entry_id, property, outcome, reviewed_on, source_id, notes) SELECT 287034, id, 'LIMITS', 'NOT_COVERED', '2026-12-30', NULL, 'No case of the battery covers it.' FROM entry WHERE layer_id = 200003 AND name = 'INPUT' AND operation != 'REMOVE';
INSERT INTO entry_review (id, entry_id, property, outcome, reviewed_on, source_id, notes) SELECT 287035, id, 'PARAMETER_TYPES', 'CONFIRMED', '2026-12-30', NULL, 'INPUT A$ gives INCORRECT FORMAT, then ILLEGAL FORMULA.' FROM entry WHERE layer_id = 200003 AND name = 'INPUT' AND operation != 'REMOVE';
INSERT INTO entry_review (id, entry_id, property, outcome, reviewed_on, source_id, notes) SELECT 287036, id, 'VARIABLE_TYPES', 'NOT_COVERED', '2026-12-30', NULL, 'No case of the battery covers it.' FROM entry WHERE layer_id = 200003 AND name = 'INPUT' AND operation != 'REMOVE';
INSERT INTO entry_review (id, entry_id, property, outcome, reviewed_on, source_id, notes) SELECT 287037, id, 'RETURN_TYPE', 'NOT_COVERED', '2026-12-30', NULL, 'No case of the battery covers it.' FROM entry WHERE layer_id = 200003 AND name = 'INPUT' AND operation != 'REMOVE';
INSERT INTO entry_review (id, entry_id, property, outcome, reviewed_on, source_id, notes) SELECT 287038, id, 'ERRORS', 'CONFIRMED', '2026-12-30', NULL, 'INPUT alone gives ILLEGAL VARIABLE; INPUT DATA NOT IN CORRECT FORMAT. RETYPE IT. for an empty answer or the wrong number of values (T998-T1002).' FROM entry WHERE layer_id = 200003 AND name = 'INPUT' AND operation != 'REMOVE';
INSERT INTO entry_review (id, entry_id, property, outcome, reviewed_on, source_id, notes) SELECT 287039, id, 'EFFECT', 'CONFIRMED', '2026-12-30', NULL, 'The prompt is `? ` (T995-T997).' FROM entry WHERE layer_id = 200003 AND name = 'INPUT' AND operation != 'REMOVE';
INSERT INTO entry_review (id, entry_id, property, outcome, reviewed_on, source_id, notes) SELECT 287040, id, 'VERSION_DIFFERENCES', 'NOT_COVERED', '2026-12-30', NULL, 'Only the compiler of February 1965 was run.' FROM entry WHERE layer_id = 200003 AND name = 'INPUT' AND operation != 'REMOVE';
INSERT INTO entry_review (id, entry_id, property, outcome, reviewed_on, source_id, notes) SELECT 287041, id, 'SYNTAX', 'CONFIRMED', '2026-12-30', NULL, 'SQR (1) with a space is accepted.' FROM entry WHERE layer_id = 200003 AND name = 'SQR' AND operation != 'REMOVE';
INSERT INTO entry_review (id, entry_id, property, outcome, reviewed_on, source_id, notes) SELECT 287042, id, 'LIMITS', 'CONFIRMED', '2026-12-30', NULL, 'SQR(1E-39) prints 3.16228 E-20.' FROM entry WHERE layer_id = 200003 AND name = 'SQR' AND operation != 'REMOVE';
INSERT INTO entry_review (id, entry_id, property, outcome, reviewed_on, source_id, notes) SELECT 287043, id, 'PARAMETER_TYPES', 'CONFIRMED', '2026-12-30', NULL, 'Every malformed call gives ILLEGAL FORMULA IN n.' FROM entry WHERE layer_id = 200003 AND name = 'SQR' AND operation != 'REMOVE';
INSERT INTO entry_review (id, entry_id, property, outcome, reviewed_on, source_id, notes) SELECT 287044, id, 'VARIABLE_TYPES', 'NOT_COVERED', '2026-12-30', NULL, 'No case of the battery covers it.' FROM entry WHERE layer_id = 200003 AND name = 'SQR' AND operation != 'REMOVE';
INSERT INTO entry_review (id, entry_id, property, outcome, reviewed_on, source_id, notes) SELECT 287045, id, 'RETURN_TYPE', 'NOT_COVERED', '2026-12-30', NULL, 'No case of the battery covers it.' FROM entry WHERE layer_id = 200003 AND name = 'SQR' AND operation != 'REMOVE';
INSERT INTO entry_review (id, entry_id, property, outcome, reviewed_on, source_id, notes) SELECT 287046, id, 'ERRORS', 'CONFIRMED', '2026-12-30', NULL, 'SQR(-1) prints SQUARE ROOT OF NEGATIVE NUMBER IN n (the manual [3] words it with A) and goes on with the root of the absolute value.' FROM entry WHERE layer_id = 200003 AND name = 'SQR' AND operation != 'REMOVE';
INSERT INTO entry_review (id, entry_id, property, outcome, reviewed_on, source_id, notes) SELECT 287047, id, 'EFFECT', 'CONFIRMED', '2026-12-30', NULL, 'Root of the absolute value.' FROM entry WHERE layer_id = 200003 AND name = 'SQR' AND operation != 'REMOVE';
INSERT INTO entry_review (id, entry_id, property, outcome, reviewed_on, source_id, notes) SELECT 287048, id, 'VERSION_DIFFERENCES', 'NOT_COVERED', '2026-12-30', NULL, 'Only the compiler of February 1965 was run.' FROM entry WHERE layer_id = 200003 AND name = 'SQR' AND operation != 'REMOVE';
INSERT INTO entry_review (id, entry_id, property, outcome, reviewed_on, source_id, notes) SELECT 287049, id, 'SYNTAX', 'CONFIRMED', '2026-12-30', NULL, 'EXP (1) with a space is accepted.' FROM entry WHERE layer_id = 200003 AND name = 'EXP' AND operation != 'REMOVE';
INSERT INTO entry_review (id, entry_id, property, outcome, reviewed_on, source_id, notes) SELECT 287050, id, 'LIMITS', 'CONFIRMED', '2026-12-30', NULL, 'EXP(88) = 1.65164 E 38, EXP(89) = 4.48961 E 38; EXP(176.7) is 5.49332 E 76 and EXP(176.8) to EXP(177.4) print small wrong numbers (.524306 to .955348; T1123, T1130), EXP(177.5) to EXP(178) print 0; EXP(-169) = 4.02006 E-74, EXP(-170) prints 0.00000 E-74, below -169.5 a bare 0. (T1131): observations, no EXP TOO LARGE message was seen.' FROM entry WHERE layer_id = 200003 AND name = 'EXP' AND operation != 'REMOVE';
INSERT INTO entry_review (id, entry_id, property, outcome, reviewed_on, source_id, notes) SELECT 287051, id, 'PARAMETER_TYPES', 'CONFIRMED', '2026-12-30', NULL, 'Malformed calls give ILLEGAL FORMULA.' FROM entry WHERE layer_id = 200003 AND name = 'EXP' AND operation != 'REMOVE';
INSERT INTO entry_review (id, entry_id, property, outcome, reviewed_on, source_id, notes) SELECT 287052, id, 'VARIABLE_TYPES', 'NOT_COVERED', '2026-12-30', NULL, 'No case of the battery covers it.' FROM entry WHERE layer_id = 200003 AND name = 'EXP' AND operation != 'REMOVE';
INSERT INTO entry_review (id, entry_id, property, outcome, reviewed_on, source_id, notes) SELECT 287053, id, 'RETURN_TYPE', 'NOT_COVERED', '2026-12-30', NULL, 'No case of the battery covers it.' FROM entry WHERE layer_id = 200003 AND name = 'EXP' AND operation != 'REMOVE';
INSERT INTO entry_review (id, entry_id, property, outcome, reviewed_on, source_id, notes) SELECT 287054, id, 'ERRORS', 'NOT_COVERED', '2026-12-30', NULL, 'EXP TOO LARGE (from [3]) was not seen on DTSS-Win.' FROM entry WHERE layer_id = 200003 AND name = 'EXP' AND operation != 'REMOVE';
INSERT INTO entry_review (id, entry_id, property, outcome, reviewed_on, source_id, notes) SELECT 287055, id, 'EFFECT', 'CONFIRMED', '2026-12-30', NULL, 'Values of the battery agree.' FROM entry WHERE layer_id = 200003 AND name = 'EXP' AND operation != 'REMOVE';
INSERT INTO entry_review (id, entry_id, property, outcome, reviewed_on, source_id, notes) SELECT 287056, id, 'VERSION_DIFFERENCES', 'NOT_COVERED', '2026-12-30', NULL, 'Only the compiler of February 1965 was run.' FROM entry WHERE layer_id = 200003 AND name = 'EXP' AND operation != 'REMOVE';
INSERT INTO entry_review (id, entry_id, property, outcome, reviewed_on, source_id, notes) SELECT 287057, id, 'SYNTAX', 'CONFIRMED', '2026-12-30', NULL, 'RETURN 20 and RETURN, are accepted silently (T810, T811).' FROM entry WHERE layer_id = 200003 AND name = 'RETURN' AND operation != 'REMOVE';
INSERT INTO entry_review (id, entry_id, property, outcome, reviewed_on, source_id, notes) SELECT 287058, id, 'LIMITS', 'CONFIRMED', '2026-12-30', NULL, 'A GOSUB to its own line gives GOSUBS NESTED TOO DEEPLY IN 10 (T807).' FROM entry WHERE layer_id = 200003 AND name = 'RETURN' AND operation != 'REMOVE';
INSERT INTO entry_review (id, entry_id, property, outcome, reviewed_on, source_id, notes) SELECT 287059, id, 'PARAMETER_TYPES', 'NOT_COVERED', '2026-12-30', NULL, 'No case of the battery covers it.' FROM entry WHERE layer_id = 200003 AND name = 'RETURN' AND operation != 'REMOVE';
INSERT INTO entry_review (id, entry_id, property, outcome, reviewed_on, source_id, notes) SELECT 287060, id, 'VARIABLE_TYPES', 'NOT_COVERED', '2026-12-30', NULL, 'No case of the battery covers it.' FROM entry WHERE layer_id = 200003 AND name = 'RETURN' AND operation != 'REMOVE';
INSERT INTO entry_review (id, entry_id, property, outcome, reviewed_on, source_id, notes) SELECT 287061, id, 'RETURN_TYPE', 'NOT_COVERED', '2026-12-30', NULL, 'No case of the battery covers it.' FROM entry WHERE layer_id = 200003 AND name = 'RETURN' AND operation != 'REMOVE';
INSERT INTO entry_review (id, entry_id, property, outcome, reviewed_on, source_id, notes) SELECT 287062, id, 'ERRORS', 'CONFIRMED', '2026-12-30', NULL, 'RETURN first gives RETURN BEFORE GOSUB IN 10 (T809, T814).' FROM entry WHERE layer_id = 200003 AND name = 'RETURN' AND operation != 'REMOVE';
INSERT INTO entry_review (id, entry_id, property, outcome, reviewed_on, source_id, notes) SELECT 287063, id, 'EFFECT', 'CONFIRMED', '2026-12-30', NULL, 'Cases T793-T814.' FROM entry WHERE layer_id = 200003 AND name = 'RETURN' AND operation != 'REMOVE';
INSERT INTO entry_review (id, entry_id, property, outcome, reviewed_on, source_id, notes) SELECT 287064, id, 'VERSION_DIFFERENCES', 'NOT_COVERED', '2026-12-30', NULL, 'Only the compiler of February 1965 was run.' FROM entry WHERE layer_id = 200003 AND name = 'RETURN' AND operation != 'REMOVE';
INSERT INTO entry_review (id, entry_id, property, outcome, reviewed_on, source_id, notes) SELECT 287065, id, 'SYNTAX', 'CORRECTED', '2026-12-30', NULL, 'As in the 2nd edition: two literals with no separator are accepted (T671); the description of the form says so now.' FROM entry WHERE layer_id = 200003 AND name = 'PRINT' AND operation != 'REMOVE';
INSERT INTO entry_review (id, entry_id, property, outcome, reviewed_on, source_id, notes) SELECT 287066, id, 'LIMITS', 'CONFIRMED', '2026-12-30', NULL, 'Five zones per line (T686, T687).' FROM entry WHERE layer_id = 200003 AND name = 'PRINT' AND operation != 'REMOVE';
INSERT INTO entry_review (id, entry_id, property, outcome, reviewed_on, source_id, notes) SELECT 287067, id, 'PARAMETER_TYPES', 'CONFIRMED', '2026-12-30', NULL, '1+"A", A$ and (1,2) give ILLEGAL FORMULA.' FROM entry WHERE layer_id = 200003 AND name = 'PRINT' AND operation != 'REMOVE';
INSERT INTO entry_review (id, entry_id, property, outcome, reviewed_on, source_id, notes) SELECT 287068, id, 'VARIABLE_TYPES', 'NOT_COVERED', '2026-12-30', NULL, 'No case of the battery covers it.' FROM entry WHERE layer_id = 200003 AND name = 'PRINT' AND operation != 'REMOVE';
INSERT INTO entry_review (id, entry_id, property, outcome, reviewed_on, source_id, notes) SELECT 287069, id, 'RETURN_TYPE', 'NOT_COVERED', '2026-12-30', NULL, 'No case of the battery covers it.' FROM entry WHERE layer_id = 200003 AND name = 'PRINT' AND operation != 'REMOVE';
INSERT INTO entry_review (id, entry_id, property, outcome, reviewed_on, source_id, notes) SELECT 287070, id, 'ERRORS', 'CONFIRMED', '2026-12-30', NULL, 'An unclosed label gives INCORRECT FORMAT.' FROM entry WHERE layer_id = 200003 AND name = 'PRINT' AND operation != 'REMOVE';
INSERT INTO entry_review (id, entry_id, property, outcome, reviewed_on, source_id, notes) SELECT 287071, id, 'EFFECT', 'CONFIRMED', '2026-12-30', NULL, 'Cases T669-T687.' FROM entry WHERE layer_id = 200003 AND name = 'PRINT' AND operation != 'REMOVE';
INSERT INTO entry_review (id, entry_id, property, outcome, reviewed_on, source_id, notes) SELECT 287072, id, 'VERSION_DIFFERENCES', 'NOT_COVERED', '2026-12-30', NULL, 'Only the compiler of February 1965 was run.' FROM entry WHERE layer_id = 200003 AND name = 'PRINT' AND operation != 'REMOVE';
INSERT INTO entry_review (id, entry_id, property, outcome, reviewed_on, source_id, notes) SELECT 287073, id, 'SYNTAX', 'CONFIRMED', '2026-12-30', NULL, 'Cases T766-T773.' FROM entry WHERE layer_id = 200003 AND name = 'DATA' AND operation != 'REMOVE';
INSERT INTO entry_review (id, entry_id, property, outcome, reviewed_on, source_id, notes) SELECT 287074, id, 'LIMITS', 'CONFIRMED', '2026-12-30', NULL, '64 values run, 65 give NO END INSTRUCTION; 17-digit constants ILLEGAL CONSTANT (T779-T782).' FROM entry WHERE layer_id = 200003 AND name = 'DATA' AND operation != 'REMOVE';
INSERT INTO entry_review (id, entry_id, property, outcome, reviewed_on, source_id, notes) SELECT 287075, id, 'PARAMETER_TYPES', 'CONFIRMED', '2026-12-30', NULL, 'A label or a formula loops on OVERFLOW IN 0 (T771, T773).' FROM entry WHERE layer_id = 200003 AND name = 'DATA' AND operation != 'REMOVE';
INSERT INTO entry_review (id, entry_id, property, outcome, reviewed_on, source_id, notes) SELECT 287076, id, 'VARIABLE_TYPES', 'NOT_COVERED', '2026-12-30', NULL, 'No case of the battery covers it.' FROM entry WHERE layer_id = 200003 AND name = 'DATA' AND operation != 'REMOVE';
INSERT INTO entry_review (id, entry_id, property, outcome, reviewed_on, source_id, notes) SELECT 287077, id, 'RETURN_TYPE', 'NOT_COVERED', '2026-12-30', NULL, 'No case of the battery covers it.' FROM entry WHERE layer_id = 200003 AND name = 'DATA' AND operation != 'REMOVE';
INSERT INTO entry_review (id, entry_id, property, outcome, reviewed_on, source_id, notes) SELECT 287078, id, 'ERRORS', 'CONFIRMED', '2026-12-30', NULL, 'NO DATA at READ (T766); DATA after END is ignored (T783).' FROM entry WHERE layer_id = 200003 AND name = 'DATA' AND operation != 'REMOVE';
INSERT INTO entry_review (id, entry_id, property, outcome, reviewed_on, source_id, notes) SELECT 287079, id, 'EFFECT', 'CONFIRMED', '2026-12-30', NULL, 'Cases T767-T770.' FROM entry WHERE layer_id = 200003 AND name = 'DATA' AND operation != 'REMOVE';
INSERT INTO entry_review (id, entry_id, property, outcome, reviewed_on, source_id, notes) SELECT 287080, id, 'VERSION_DIFFERENCES', 'NOT_COVERED', '2026-12-30', NULL, 'Only the compiler of February 1965 was run.' FROM entry WHERE layer_id = 200003 AND name = 'DATA' AND operation != 'REMOVE';
-- AFTER_LINEAGE
INSERT INTO layer_party (layer_id, party_id, role, position) SELECT 200001, id, 'DEVELOPER', 1 FROM party WHERE code = 'P_JOHN_G_KEMENY';
INSERT INTO layer_party (layer_id, party_id, role, position) SELECT 200001, id, 'DEVELOPER', 2 FROM party WHERE code = 'P_THOMAS_E_KURTZ';
INSERT INTO layer_party (layer_id, party_id, role, position) SELECT 200002, id, 'DEVELOPER', 1 FROM party WHERE code = 'P_JOHN_G_KEMENY';
INSERT INTO layer_party (layer_id, party_id, role, position) SELECT 200002, id, 'DEVELOPER', 2 FROM party WHERE code = 'P_THOMAS_E_KURTZ';
INSERT INTO layer_party (layer_id, party_id, role, position) SELECT 200003, id, 'DEVELOPER', 1 FROM party WHERE code = 'P_JOHN_G_KEMENY';
INSERT INTO layer_party (layer_id, party_id, role, position) SELECT 200003, id, 'DEVELOPER', 2 FROM party WHERE code = 'P_THOMAS_E_KURTZ';
INSERT INTO layer_party (layer_id, party_id, role, position) SELECT 200004, id, 'DEVELOPER', 1 FROM party WHERE code = 'O_DARTMOUTH_COLLEGE';
INSERT INTO layer_party (layer_id, party_id, role, position) SELECT 200005, id, 'DEVELOPER', 1 FROM party WHERE code = 'P_JOHN_G_KEMENY';
INSERT INTO layer_party (layer_id, party_id, role, position) SELECT 200005, id, 'DEVELOPER', 2 FROM party WHERE code = 'P_THOMAS_E_KURTZ';
