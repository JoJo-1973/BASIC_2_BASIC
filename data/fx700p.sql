-- =====================================================================
--  BASIC 2 BASIC - Casio FX-700P BASIC
--  GENERATED FILE from data/fx700p.py: edit that file and regenerate.
-- =====================================================================

PRAGMA foreign_keys = ON;
BEGIN;

INSERT INTO machine (id, code, name, manufacturer, year, char_encoding, video_kind, video_graphics, video_provided, sound_kind, cpu, notes) VALUES (2, 'FX700P', 'Casio FX-700P', 'Casio', NULL, 'PROPRIETARY', 'TERMINAL_BW', 'TEXT_ONLY', 'NATIVE', 'NONE', 'Hitachi HD61913A01 (4-bit, internal ROM) (source [4])', 'Programmable calculator: 12-position 5x7 dot matrix LCD, 1568 program steps with 26 memories (up to 222), 10 program areas P0-P9. Two HD61914A RAM chips at $0000-$07FF and $0800-$0FFF (source [4]). Options: FA-3 cassette interface, mini printer.');
INSERT INTO machine (id, code, name, manufacturer, year, char_encoding, video_kind, video_graphics, video_provided, sound_kind, cpu, notes) VALUES (100002, 'PB100', 'Casio PB-100', 'Casio', 1982, 'PROPRIETARY', 'TERMINAL_BW', 'TEXT_ONLY', 'NATIVE', 'NONE', 'Hitachi HD61913A01, as in the FX-700P (service manual, checked by the editor)', 'The FX-700P with less memory: 544 steps, 26 memories expandable to 94; with the OR-1 RAM pack as much as the FX-700P (222 memories, 1,568 steps: PB-100 manual, section on memory, and PC-4 service manual; the specifications page of the PB-100 manual reads 1,668 in its text layer). Keys with one or two operations ([[SHIFT]]); the functions have no [[F]] key and are typed letter by letter.');
INSERT INTO machine (id, code, name, manufacturer, char_encoding, video_kind, video_graphics, video_provided, sound_kind, year, cpu, notes) VALUES (100003, 'TRS80_PC4', 'Tandy Radio Shack TRS-80 PC-4', 'Tandy Radio Shack', 'PROPRIETARY', 'TERMINAL_BW', 'TEXT_ONLY', 'NATIVE', 'NONE', 1983, 'Hitachi HD61913A01, as in the FX-700P (service manual, checked by the editor)', 'The Casio PB-100 sold under the Radio Shack name.');
INSERT INTO machine_peripheral (machine_id, kind, provided, notes) VALUES (2, 'CASSETTE', 'EXPANSION', 'FA-3 cassette interface (option), selected by the CE2 line of the expansion port; a tape command that gets no answer gives ERR 9 (source [4]).');
INSERT INTO machine_peripheral (machine_id, kind, provided, notes) VALUES (2, 'PRINTER', 'EXPANSION', 'Mini printer (option); MODE 7 switches printing on. The data to print pass through the RAM locations $0132-$0133 (source [4]).');
INSERT INTO machine_peripheral (machine_id, kind, provided, notes) VALUES (100002, 'CASSETTE', 'EXPANSION', 'FA-3 cassette interface (option), as in the PB-100 manual (source [12]).');
INSERT INTO machine_peripheral (machine_id, kind, provided, notes) VALUES (100002, 'PRINTER', 'EXPANSION', 'Mini printer (option), as on the FX-700P; the manual names no model (sources [12], [13]).');
INSERT INTO machine_peripheral (machine_id, kind, provided, notes) VALUES (100003, 'CASSETTE', 'EXPANSION', 'PC-4 Cassette Interface, Cat. No. 26-3651 (option; sources [13], [15]).');
INSERT INTO machine_peripheral (machine_id, kind, provided, notes) VALUES (100003, 'PRINTER', 'EXPANSION', 'Mini printer (option), as on the FX-700P; the manual names no model (sources [12], [13]).');
INSERT INTO dialect (id, code, name, version, author, year, description, notes) VALUES (2, 'CASIO_FX700P', 'Casio FX-700P BASIC', NULL, 'Casio', NULL, 'The BASIC of the Casio FX-700P pocket computer, shared with the PB-100 and the TRS-80 PC-4: statements and functions are typed with the S and F keys, there is no LET, and comparisons are only possible inside IF.', 'BASIC of a programmable calculator: numeric variables A-Z, character variables A$-Z$ of up to 7 characters and the exclusive character variable $ of up to 30. The same BASIC runs on the Casio PB-100 (less memory, no F key for the functions) and on its rebrandings TRS-80 PC-4 and Olympia OP-544. Memory addresses in the tables are those of the FX-700P.');
INSERT INTO layer (id, code, name, kind, author, year) VALUES (2, 'FX700P_core', 'Casio FX-700P BASIC', 'CORE', 'Casio', NULL);
INSERT INTO dialect_layer (dialect_id, layer_id, position) VALUES (2, 2, 1);
INSERT INTO machine_dialect (machine_id, dialect_id, medium, is_default) VALUES (2, 2, 'ROM', 1);
INSERT INTO machine_dialect (machine_id, dialect_id, medium, is_default) VALUES (100002, 2, 'ROM', 1);
INSERT INTO machine_dialect (machine_id, dialect_id, medium, is_default) VALUES (100003, 2, 'ROM', 1);

INSERT INTO charset (machine_id, id, code, name, width, height, description) VALUES (2, 100001, 'FX700P_LCD', 'LCD character set', 5, 7, '128 characters of 5x7 dots: capital and small letters, digits, operators and symbols. The order of the glyphs is the internal character code, which is not ASCII.');
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100001, 0, '00000000000000', 'Space', ' ', 'SPACE', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100001, 1, '002020F8202000', NULL, '+', 'PLUS SIGN', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100001, 2, '000000F8000000', NULL, '-', 'HYPHEN-MINUS', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100001, 3, '0020A870A82000', NULL, '*', 'ASTERISK', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100001, 4, '00081020408000', NULL, '/', 'SOLIDUS', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100001, 5, '2070A820202020', NULL, '↑', 'UPWARDS ARROW', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100001, 6, '20202020200020', NULL, '!', 'EXCLAMATION MARK', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100001, 7, '50505000000000', NULL, '"', 'QUOTATION MARK', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100001, 8, '5050F850F85050', NULL, '#', 'NUMBER SIGN', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100001, 9, '2078A07028F020', NULL, '$', 'DOLLAR SIGN', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100001, 10, '40201008102040', NULL, '>', 'GREATER-THAN SIGN', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100001, 11, '80402010F800F8', NULL, '≥', 'GREATER-THAN OR EQUAL TO', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100001, 12, '0000F800F80000', NULL, '=', 'EQUALS SIGN', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100001, 13, '08102040F800F8', NULL, '≤', 'LESS-THAN OR EQUAL TO', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100001, 14, '10204080402010', NULL, '<', 'LESS-THAN SIGN', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100001, 15, '0040F820F81000', NULL, '≠', 'NOT EQUAL TO', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100001, 16, '708898A8C88870', NULL, '0', 'DIGIT ZERO', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100001, 17, '20602020202070', NULL, '1', 'DIGIT ONE', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100001, 18, '708808102040F8', NULL, '2', 'DIGIT TWO', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100001, 19, 'F8102010088870', NULL, '3', 'DIGIT THREE', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100001, 20, '10305090F81010', NULL, '4', 'DIGIT FOUR', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100001, 21, 'F880F008088870', NULL, '5', 'DIGIT FIVE', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100001, 22, '304080F0888870', NULL, '6', 'DIGIT SIX', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100001, 23, 'F8081020202020', NULL, '7', 'DIGIT SEVEN', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100001, 24, '70888870888870', NULL, '8', 'DIGIT EIGHT', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100001, 25, '70888878081060', NULL, '9', 'DIGIT NINE', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100001, 26, '00000000006060', NULL, '.', 'FULL STOP', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100001, 27, '0000F850505098', NULL, 'π', 'GREEK SMALL LETTER PI', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100001, 28, '40201010102040', NULL, ')', 'RIGHT PARENTHESIS', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100001, 29, '10204040402010', NULL, '(', 'LEFT PARENTHESIS', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode, notes, unicode_pua, pua_name) VALUES (100001, 30, '3800E080E080E0', 'Exponent sign, negative exponent', NULL, NULL, 1, 'Exponent sign for a negative exponent: a small capital E with a minus on the top right; it is one glyph and no code point (or single character) has this shape', '󰀀', 'B2B SMALL CAPITAL E WITH MINUS AT TOP RIGHT');
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100001, 31, '0000F080E080F0', 'Exponent sign', 'ᴇ', 'LATIN LETTER SMALL CAPITAL E', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100001, 32, '708888F8888888', NULL, 'A', 'LATIN CAPITAL LETTER A', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100001, 33, 'F08888F08888F0', NULL, 'B', 'LATIN CAPITAL LETTER B', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100001, 34, '70888080808870', NULL, 'C', 'LATIN CAPITAL LETTER C', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100001, 35, 'E09088888890E0', NULL, 'D', 'LATIN CAPITAL LETTER D', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100001, 36, 'F88080F08080F8', NULL, 'E', 'LATIN CAPITAL LETTER E', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100001, 37, 'F88080F0808080', NULL, 'F', 'LATIN CAPITAL LETTER F', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100001, 38, '708880B8888878', NULL, 'G', 'LATIN CAPITAL LETTER G', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100001, 39, '888888F8888888', NULL, 'H', 'LATIN CAPITAL LETTER H', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100001, 40, '70202020202070', NULL, 'I', 'LATIN CAPITAL LETTER I', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100001, 41, '38101010109060', NULL, 'J', 'LATIN CAPITAL LETTER J', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100001, 42, '8890A0C0A09088', NULL, 'K', 'LATIN CAPITAL LETTER K', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100001, 43, '808080808080F8', NULL, 'L', 'LATIN CAPITAL LETTER L', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100001, 44, '88D8A8A8888888', NULL, 'M', 'LATIN CAPITAL LETTER M', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100001, 45, '8888C8A8988888', NULL, 'N', 'LATIN CAPITAL LETTER N', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100001, 46, '70888888888870', NULL, 'O', 'LATIN CAPITAL LETTER O', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100001, 47, 'F08888F0808080', NULL, 'P', 'LATIN CAPITAL LETTER P', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100001, 48, '70888888A89068', NULL, 'Q', 'LATIN CAPITAL LETTER Q', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100001, 49, 'F08888F0A09088', NULL, 'R', 'LATIN CAPITAL LETTER R', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100001, 50, '788080700808F0', NULL, 'S', 'LATIN CAPITAL LETTER S', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100001, 51, 'F8202020202020', NULL, 'T', 'LATIN CAPITAL LETTER T', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100001, 52, '88888888888870', NULL, 'U', 'LATIN CAPITAL LETTER U', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100001, 53, '88888888885020', NULL, 'V', 'LATIN CAPITAL LETTER V', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100001, 54, '888888A8A8D888', NULL, 'W', 'LATIN CAPITAL LETTER W', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100001, 55, '88885020508888', NULL, 'X', 'LATIN CAPITAL LETTER X', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100001, 56, '88885020202020', NULL, 'Y', 'LATIN CAPITAL LETTER Y', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100001, 57, 'F80810204080F8', NULL, 'Z', 'LATIN CAPITAL LETTER Z', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode, notes) VALUES (100001, 58, '00000000000000', NULL, NULL, NULL, 1, 'Code with no character: blank in the table');
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode, notes) VALUES (100001, 59, '00000000000000', NULL, NULL, NULL, 1, 'Code with no character: blank in the table');
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode, notes) VALUES (100001, 60, '00000000000000', NULL, NULL, NULL, 1, 'Code with no character: blank in the table');
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode, notes) VALUES (100001, 61, '00000000000000', NULL, NULL, NULL, 1, 'Code with no character: blank in the table');
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode, notes) VALUES (100001, 62, '00000000000000', NULL, NULL, NULL, 1, 'Code with no character: blank in the table');
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode, notes) VALUES (100001, 63, '00000000000000', NULL, NULL, NULL, 1, 'Code with no character: blank in the table');
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100001, 64, '00007008788878', NULL, 'a', 'LATIN SMALL LETTER A', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100001, 65, '8080B0C8888870', NULL, 'b', 'LATIN SMALL LETTER B', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100001, 66, '00007080808870', NULL, 'c', 'LATIN SMALL LETTER C', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100001, 67, '08086898888878', NULL, 'd', 'LATIN SMALL LETTER D', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100001, 68, '00007088F88070', NULL, 'e', 'LATIN SMALL LETTER E', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100001, 69, '10282070202020', NULL, 'f', 'LATIN SMALL LETTER F', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100001, 70, '00007888780870', NULL, 'g', 'LATIN SMALL LETTER G', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100001, 71, '8080B0C8888888', NULL, 'h', 'LATIN SMALL LETTER H', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100001, 72, '20006020202070', NULL, 'i', 'LATIN SMALL LETTER I', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100001, 73, '10001010109060', NULL, 'j', 'LATIN SMALL LETTER J', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100001, 74, '40404850605048', NULL, 'k', 'LATIN SMALL LETTER K', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100001, 75, '60202020202070', NULL, 'l', 'LATIN SMALL LETTER L', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100001, 76, '0000D0A8A8A8A8', NULL, 'm', 'LATIN SMALL LETTER M', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100001, 77, '0000B0C8888888', NULL, 'n', 'LATIN SMALL LETTER N', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100001, 78, '00007088888870', NULL, 'o', 'LATIN SMALL LETTER O', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100001, 79, '0000F088F08080', NULL, 'p', 'LATIN SMALL LETTER P', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100001, 80, '00007888780808', NULL, 'q', 'LATIN SMALL LETTER Q', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100001, 81, '00005860404040', NULL, 'r', 'LATIN SMALL LETTER R', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100001, 82, '000078807008F0', NULL, 's', 'LATIN SMALL LETTER S', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100001, 83, '00207020202810', NULL, 't', 'LATIN SMALL LETTER T', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100001, 84, '00008888889868', NULL, 'u', 'LATIN SMALL LETTER U', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100001, 85, '00008888885020', NULL, 'v', 'LATIN SMALL LETTER V', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100001, 86, '00008888A8A850', NULL, 'w', 'LATIN SMALL LETTER W', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100001, 87, '0000C830206098', NULL, 'x', 'LATIN SMALL LETTER X', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100001, 88, '000088483020C0', NULL, 'y', 'LATIN SMALL LETTER Y', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100001, 89, '0000F8102040F8', NULL, 'z', 'LATIN SMALL LETTER Z', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode, notes) VALUES (100001, 90, '00000000000000', NULL, NULL, NULL, 1, 'Code with no character: blank in the table');
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode, notes) VALUES (100001, 91, '00000000000000', NULL, NULL, NULL, 1, 'Code with no character: blank in the table');
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100001, 92, '70880810200020', NULL, '?', 'QUESTION MARK', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100001, 93, '00000000602040', NULL, ',', 'COMMA', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100001, 94, '00606000602040', NULL, ';', 'SEMICOLON', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100001, 95, '00606000606000', NULL, ':', 'COLON', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100001, 96, '00708888887000', NULL, '○', 'WHITE CIRCLE', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100001, 97, 'F88840204088F8', NULL, 'Σ', 'GREEK CAPITAL LETTER SIGMA', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100001, 98, '60909060000000', NULL, '°', 'DEGREE SIGN', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100001, 99, '00002050F80000', NULL, '△', 'WHITE UP-POINTING TRIANGLE', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100001, 100, '70880868A8A870', NULL, '@', 'COMMERCIAL AT', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100001, 101, '00885020508800', NULL, '×', 'MULTIPLICATION SIGN', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100001, 102, '002000F8002000', NULL, '÷', 'DIVISION SIGN', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100001, 103, '2070F8F8A82070', NULL, '♠', 'BLACK SPADE SUIT', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100001, 104, '002040F8402000', NULL, '←', 'LEFTWARDS ARROW', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100001, 105, '0050F8F8702000', NULL, '♥', 'BLACK HEART SUIT', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100001, 106, '002070F8702000', NULL, '♦', 'BLACK DIAMOND SUIT', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100001, 107, '7020F8F8202070', NULL, '♣', 'BLACK CLUB SUIT', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100001, 108, '00009090E88080', NULL, 'μ', 'GREEK SMALL LETTER MU', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100001, 109, '708888885050D8', NULL, 'Ω', 'GREEK CAPITAL LETTER OMEGA', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100001, 110, '20202020A87020', NULL, '↓', 'DOWNWARDS ARROW', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100001, 111, '002010F8102000', NULL, '→', 'RIGHTWARDS ARROW', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100001, 112, 'C0C81020409818', NULL, '%', 'PERCENT SIGN', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100001, 113, '8850F820F82020', NULL, '¥', 'YEN SIGN', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100001, 114, '00F8888888F800', NULL, '□', 'WHITE SQUARE', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100001, 115, '70404040404070', NULL, '[', 'LEFT SQUARE BRACKET', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100001, 116, '6090A040A89068', NULL, '&', 'AMPERSAND', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100001, 117, '000000000000F8', NULL, '_', 'LOW LINE', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100001, 118, '60204000000000', NULL, '''', 'APOSTROPHE', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100001, 119, '00000060600000', NULL, '·', 'MIDDLE DOT', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100001, 120, '70101010101070', NULL, ']', 'RIGHT SQUARE BRACKET', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100001, 121, 'F8F8F8F8F8F8F8', NULL, '■', 'BLACK SQUARE', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode, notes) VALUES (100001, 122, '00000000000000', NULL, NULL, NULL, 1, 'Code with no character: blank in the table (bas2fx70 maps the backslash here: not confirmed)');
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode, notes) VALUES (100001, 123, '00000000000000', NULL, NULL, NULL, 1, 'Code with no character: blank in the table');
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode, notes) VALUES (100001, 124, '00000000000000', NULL, NULL, NULL, 1, 'Code with no character: blank in the table');
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode, notes) VALUES (100001, 125, '00000000000000', NULL, NULL, NULL, 1, 'Code with no character: blank in the table');
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode, notes) VALUES (100001, 126, '00000000000000', NULL, NULL, NULL, 1, 'Code with no character: blank in the table');
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode, notes) VALUES (100001, 127, '00000000000000', NULL, NULL, NULL, 1, 'Code with no character: blank in the table');
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (2, 0, 0);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (2, 1, 1);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (2, 2, 2);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (2, 3, 3);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (2, 4, 4);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (2, 5, 5);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (2, 6, 6);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (2, 7, 7);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (2, 8, 8);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (2, 9, 9);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (2, 10, 10);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (2, 11, 11);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (2, 12, 12);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (2, 13, 13);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (2, 14, 14);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (2, 15, 15);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (2, 16, 16);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (2, 17, 17);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (2, 18, 18);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (2, 19, 19);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (2, 20, 20);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (2, 21, 21);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (2, 22, 22);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (2, 23, 23);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (2, 24, 24);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (2, 25, 25);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (2, 26, 26);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (2, 27, 27);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (2, 28, 28);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (2, 29, 29);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (2, 30, 30);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (2, 31, 31);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (2, 32, 32);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (2, 33, 33);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (2, 34, 34);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (2, 35, 35);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (2, 36, 36);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (2, 37, 37);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (2, 38, 38);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (2, 39, 39);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (2, 40, 40);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (2, 41, 41);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (2, 42, 42);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (2, 43, 43);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (2, 44, 44);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (2, 45, 45);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (2, 46, 46);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (2, 47, 47);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (2, 48, 48);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (2, 49, 49);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (2, 50, 50);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (2, 51, 51);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (2, 52, 52);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (2, 53, 53);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (2, 54, 54);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (2, 55, 55);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (2, 56, 56);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (2, 57, 57);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (2, 58, 58);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (2, 59, 59);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (2, 60, 60);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (2, 61, 61);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (2, 62, 62);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (2, 63, 63);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (2, 64, 64);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (2, 65, 65);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (2, 66, 66);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (2, 67, 67);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (2, 68, 68);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (2, 69, 69);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (2, 70, 70);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (2, 71, 71);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (2, 72, 72);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (2, 73, 73);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (2, 74, 74);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (2, 75, 75);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (2, 76, 76);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (2, 77, 77);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (2, 78, 78);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (2, 79, 79);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (2, 80, 80);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (2, 81, 81);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (2, 82, 82);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (2, 83, 83);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (2, 84, 84);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (2, 85, 85);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (2, 86, 86);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (2, 87, 87);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (2, 88, 88);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (2, 89, 89);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (2, 90, 90);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (2, 91, 91);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (2, 92, 92);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (2, 93, 93);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (2, 94, 94);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (2, 95, 95);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (2, 96, 96);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (2, 97, 97);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (2, 98, 98);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (2, 99, 99);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (2, 100, 100);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (2, 101, 101);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (2, 102, 102);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (2, 103, 103);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (2, 104, 104);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (2, 105, 105);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (2, 106, 106);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (2, 107, 107);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (2, 108, 108);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (2, 109, 109);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (2, 110, 110);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (2, 111, 111);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (2, 112, 112);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (2, 113, 113);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (2, 114, 114);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (2, 115, 115);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (2, 116, 116);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (2, 117, 117);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (2, 118, 118);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (2, 119, 119);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (2, 120, 120);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (2, 121, 121);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (2, 122, 122);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (2, 123, 123);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (2, 124, 124);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (2, 125, 125);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (2, 126, 126);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (2, 127, 127);
INSERT INTO charset (machine_id, id, code, name, width, height, description) VALUES (100002, 100002, 'FX700P_LCD_PB100', 'LCD character set', 5, 7, '128 characters of 5x7 dots: capital and small letters, digits, operators and symbols. The order of the glyphs is the internal character code, which is not ASCII.');
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100002, 0, '00000000000000', 'Space', ' ', 'SPACE', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100002, 1, '002020F8202000', NULL, '+', 'PLUS SIGN', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100002, 2, '000000F8000000', NULL, '-', 'HYPHEN-MINUS', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100002, 3, '0020A870A82000', NULL, '*', 'ASTERISK', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100002, 4, '00081020408000', NULL, '/', 'SOLIDUS', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100002, 5, '2070A820202020', NULL, '↑', 'UPWARDS ARROW', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100002, 6, '20202020200020', NULL, '!', 'EXCLAMATION MARK', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100002, 7, '50505000000000', NULL, '"', 'QUOTATION MARK', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100002, 8, '5050F850F85050', NULL, '#', 'NUMBER SIGN', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100002, 9, '2078A07028F020', NULL, '$', 'DOLLAR SIGN', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100002, 10, '40201008102040', NULL, '>', 'GREATER-THAN SIGN', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100002, 11, '80402010F800F8', NULL, '≥', 'GREATER-THAN OR EQUAL TO', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100002, 12, '0000F800F80000', NULL, '=', 'EQUALS SIGN', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100002, 13, '08102040F800F8', NULL, '≤', 'LESS-THAN OR EQUAL TO', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100002, 14, '10204080402010', NULL, '<', 'LESS-THAN SIGN', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100002, 15, '0040F820F81000', NULL, '≠', 'NOT EQUAL TO', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100002, 16, '708898A8C88870', NULL, '0', 'DIGIT ZERO', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100002, 17, '20602020202070', NULL, '1', 'DIGIT ONE', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100002, 18, '708808102040F8', NULL, '2', 'DIGIT TWO', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100002, 19, 'F8102010088870', NULL, '3', 'DIGIT THREE', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100002, 20, '10305090F81010', NULL, '4', 'DIGIT FOUR', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100002, 21, 'F880F008088870', NULL, '5', 'DIGIT FIVE', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100002, 22, '304080F0888870', NULL, '6', 'DIGIT SIX', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100002, 23, 'F8081020202020', NULL, '7', 'DIGIT SEVEN', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100002, 24, '70888870888870', NULL, '8', 'DIGIT EIGHT', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100002, 25, '70888878081060', NULL, '9', 'DIGIT NINE', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100002, 26, '00000000006060', NULL, '.', 'FULL STOP', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100002, 27, '0000F850505098', NULL, 'π', 'GREEK SMALL LETTER PI', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100002, 28, '40201010102040', NULL, ')', 'RIGHT PARENTHESIS', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100002, 29, '10204040402010', NULL, '(', 'LEFT PARENTHESIS', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode, notes, unicode_pua, pua_name) VALUES (100002, 30, '3800E080E080E0', 'Exponent sign, negative exponent', NULL, NULL, 1, 'Exponent sign for a negative exponent: a small capital E with a minus on the top right; it is one glyph and no code point (or single character) has this shape', '󰀀', 'B2B SMALL CAPITAL E WITH MINUS AT TOP RIGHT');
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100002, 31, '0000F080E080F0', 'Exponent sign', 'ᴇ', 'LATIN LETTER SMALL CAPITAL E', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100002, 32, '708888F8888888', NULL, 'A', 'LATIN CAPITAL LETTER A', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100002, 33, 'F08888F08888F0', NULL, 'B', 'LATIN CAPITAL LETTER B', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100002, 34, '70888080808870', NULL, 'C', 'LATIN CAPITAL LETTER C', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100002, 35, 'E09088888890E0', NULL, 'D', 'LATIN CAPITAL LETTER D', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100002, 36, 'F88080F08080F8', NULL, 'E', 'LATIN CAPITAL LETTER E', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100002, 37, 'F88080F0808080', NULL, 'F', 'LATIN CAPITAL LETTER F', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100002, 38, '708880B8888878', NULL, 'G', 'LATIN CAPITAL LETTER G', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100002, 39, '888888F8888888', NULL, 'H', 'LATIN CAPITAL LETTER H', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100002, 40, '70202020202070', NULL, 'I', 'LATIN CAPITAL LETTER I', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100002, 41, '38101010109060', NULL, 'J', 'LATIN CAPITAL LETTER J', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100002, 42, '8890A0C0A09088', NULL, 'K', 'LATIN CAPITAL LETTER K', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100002, 43, '808080808080F8', NULL, 'L', 'LATIN CAPITAL LETTER L', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100002, 44, '88D8A8A8888888', NULL, 'M', 'LATIN CAPITAL LETTER M', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100002, 45, '8888C8A8988888', NULL, 'N', 'LATIN CAPITAL LETTER N', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100002, 46, '70888888888870', NULL, 'O', 'LATIN CAPITAL LETTER O', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100002, 47, 'F08888F0808080', NULL, 'P', 'LATIN CAPITAL LETTER P', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100002, 48, '70888888A89068', NULL, 'Q', 'LATIN CAPITAL LETTER Q', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100002, 49, 'F08888F0A09088', NULL, 'R', 'LATIN CAPITAL LETTER R', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100002, 50, '788080700808F0', NULL, 'S', 'LATIN CAPITAL LETTER S', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100002, 51, 'F8202020202020', NULL, 'T', 'LATIN CAPITAL LETTER T', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100002, 52, '88888888888870', NULL, 'U', 'LATIN CAPITAL LETTER U', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100002, 53, '88888888885020', NULL, 'V', 'LATIN CAPITAL LETTER V', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100002, 54, '888888A8A8D888', NULL, 'W', 'LATIN CAPITAL LETTER W', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100002, 55, '88885020508888', NULL, 'X', 'LATIN CAPITAL LETTER X', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100002, 56, '88885020202020', NULL, 'Y', 'LATIN CAPITAL LETTER Y', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100002, 57, 'F80810204080F8', NULL, 'Z', 'LATIN CAPITAL LETTER Z', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode, notes) VALUES (100002, 58, '00000000000000', NULL, NULL, NULL, 1, 'Code with no character: blank in the table');
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode, notes) VALUES (100002, 59, '00000000000000', NULL, NULL, NULL, 1, 'Code with no character: blank in the table');
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode, notes) VALUES (100002, 60, '00000000000000', NULL, NULL, NULL, 1, 'Code with no character: blank in the table');
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode, notes) VALUES (100002, 61, '00000000000000', NULL, NULL, NULL, 1, 'Code with no character: blank in the table');
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode, notes) VALUES (100002, 62, '00000000000000', NULL, NULL, NULL, 1, 'Code with no character: blank in the table');
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode, notes) VALUES (100002, 63, '00000000000000', NULL, NULL, NULL, 1, 'Code with no character: blank in the table');
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100002, 64, '00007008788878', NULL, 'a', 'LATIN SMALL LETTER A', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100002, 65, '8080B0C8888870', NULL, 'b', 'LATIN SMALL LETTER B', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100002, 66, '00007080808870', NULL, 'c', 'LATIN SMALL LETTER C', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100002, 67, '08086898888878', NULL, 'd', 'LATIN SMALL LETTER D', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100002, 68, '00007088F88070', NULL, 'e', 'LATIN SMALL LETTER E', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100002, 69, '10282070202020', NULL, 'f', 'LATIN SMALL LETTER F', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100002, 70, '00007888780870', NULL, 'g', 'LATIN SMALL LETTER G', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100002, 71, '8080B0C8888888', NULL, 'h', 'LATIN SMALL LETTER H', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100002, 72, '20006020202070', NULL, 'i', 'LATIN SMALL LETTER I', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100002, 73, '10001010109060', NULL, 'j', 'LATIN SMALL LETTER J', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100002, 74, '40404850605048', NULL, 'k', 'LATIN SMALL LETTER K', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100002, 75, '60202020202070', NULL, 'l', 'LATIN SMALL LETTER L', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100002, 76, '0000D0A8A8A8A8', NULL, 'm', 'LATIN SMALL LETTER M', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100002, 77, '0000B0C8888888', NULL, 'n', 'LATIN SMALL LETTER N', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100002, 78, '00007088888870', NULL, 'o', 'LATIN SMALL LETTER O', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100002, 79, '0000F088F08080', NULL, 'p', 'LATIN SMALL LETTER P', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100002, 80, '00007888780808', NULL, 'q', 'LATIN SMALL LETTER Q', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100002, 81, '00005860404040', NULL, 'r', 'LATIN SMALL LETTER R', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100002, 82, '000078807008F0', NULL, 's', 'LATIN SMALL LETTER S', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100002, 83, '00207020202810', NULL, 't', 'LATIN SMALL LETTER T', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100002, 84, '00008888889868', NULL, 'u', 'LATIN SMALL LETTER U', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100002, 85, '00008888885020', NULL, 'v', 'LATIN SMALL LETTER V', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100002, 86, '00008888A8A850', NULL, 'w', 'LATIN SMALL LETTER W', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100002, 87, '0000C830206098', NULL, 'x', 'LATIN SMALL LETTER X', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100002, 88, '000088483020C0', NULL, 'y', 'LATIN SMALL LETTER Y', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100002, 89, '0000F8102040F8', NULL, 'z', 'LATIN SMALL LETTER Z', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode, notes) VALUES (100002, 90, '00000000000000', NULL, NULL, NULL, 1, 'Code with no character: blank in the table');
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode, notes) VALUES (100002, 91, '00000000000000', NULL, NULL, NULL, 1, 'Code with no character: blank in the table');
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100002, 92, '70880810200020', NULL, '?', 'QUESTION MARK', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100002, 93, '00000000602040', NULL, ',', 'COMMA', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100002, 94, '00606000602040', NULL, ';', 'SEMICOLON', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100002, 95, '00606000606000', NULL, ':', 'COLON', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100002, 96, '00708888887000', NULL, '○', 'WHITE CIRCLE', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100002, 97, 'F88840204088F8', NULL, 'Σ', 'GREEK CAPITAL LETTER SIGMA', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100002, 98, '60909060000000', NULL, '°', 'DEGREE SIGN', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100002, 99, '00002050F80000', NULL, '△', 'WHITE UP-POINTING TRIANGLE', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100002, 100, '70880868A8A870', NULL, '@', 'COMMERCIAL AT', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100002, 101, '00885020508800', NULL, '×', 'MULTIPLICATION SIGN', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100002, 102, '002000F8002000', NULL, '÷', 'DIVISION SIGN', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100002, 103, '2070F8F8A82070', NULL, '♠', 'BLACK SPADE SUIT', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100002, 104, '002040F8402000', NULL, '←', 'LEFTWARDS ARROW', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100002, 105, '0050F8F8702000', NULL, '♥', 'BLACK HEART SUIT', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100002, 106, '002070F8702000', NULL, '♦', 'BLACK DIAMOND SUIT', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100002, 107, '7020F8F8202070', NULL, '♣', 'BLACK CLUB SUIT', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100002, 108, '00009090E88080', NULL, 'μ', 'GREEK SMALL LETTER MU', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100002, 109, '708888885050D8', NULL, 'Ω', 'GREEK CAPITAL LETTER OMEGA', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100002, 110, '20202020A87020', NULL, '↓', 'DOWNWARDS ARROW', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100002, 111, '002010F8102000', NULL, '→', 'RIGHTWARDS ARROW', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100002, 112, 'C0C81020409818', NULL, '%', 'PERCENT SIGN', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100002, 113, '8850F820F82020', NULL, '¥', 'YEN SIGN', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100002, 114, '00F8888888F800', NULL, '□', 'WHITE SQUARE', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100002, 115, '70404040404070', NULL, '[', 'LEFT SQUARE BRACKET', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100002, 116, '6090A040A89068', NULL, '&', 'AMPERSAND', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100002, 117, '000000000000F8', NULL, '_', 'LOW LINE', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100002, 118, '60204000000000', NULL, '''', 'APOSTROPHE', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100002, 119, '00000060600000', NULL, '·', 'MIDDLE DOT', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100002, 120, '70101010101070', NULL, ']', 'RIGHT SQUARE BRACKET', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100002, 121, 'F8F8F8F8F8F8F8', NULL, '■', 'BLACK SQUARE', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode, notes) VALUES (100002, 122, '00000000000000', NULL, NULL, NULL, 1, 'Code with no character: blank in the table (bas2fx70 maps the backslash here: not confirmed)');
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode, notes) VALUES (100002, 123, '00000000000000', NULL, NULL, NULL, 1, 'Code with no character: blank in the table');
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode, notes) VALUES (100002, 124, '00000000000000', NULL, NULL, NULL, 1, 'Code with no character: blank in the table');
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode, notes) VALUES (100002, 125, '00000000000000', NULL, NULL, NULL, 1, 'Code with no character: blank in the table');
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode, notes) VALUES (100002, 126, '00000000000000', NULL, NULL, NULL, 1, 'Code with no character: blank in the table');
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode, notes) VALUES (100002, 127, '00000000000000', NULL, NULL, NULL, 1, 'Code with no character: blank in the table');
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (100002, 0, 0);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (100002, 1, 1);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (100002, 2, 2);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (100002, 3, 3);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (100002, 4, 4);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (100002, 5, 5);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (100002, 6, 6);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (100002, 7, 7);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (100002, 8, 8);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (100002, 9, 9);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (100002, 10, 10);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (100002, 11, 11);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (100002, 12, 12);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (100002, 13, 13);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (100002, 14, 14);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (100002, 15, 15);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (100002, 16, 16);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (100002, 17, 17);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (100002, 18, 18);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (100002, 19, 19);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (100002, 20, 20);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (100002, 21, 21);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (100002, 22, 22);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (100002, 23, 23);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (100002, 24, 24);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (100002, 25, 25);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (100002, 26, 26);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (100002, 27, 27);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (100002, 28, 28);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (100002, 29, 29);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (100002, 30, 30);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (100002, 31, 31);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (100002, 32, 32);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (100002, 33, 33);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (100002, 34, 34);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (100002, 35, 35);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (100002, 36, 36);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (100002, 37, 37);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (100002, 38, 38);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (100002, 39, 39);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (100002, 40, 40);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (100002, 41, 41);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (100002, 42, 42);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (100002, 43, 43);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (100002, 44, 44);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (100002, 45, 45);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (100002, 46, 46);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (100002, 47, 47);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (100002, 48, 48);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (100002, 49, 49);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (100002, 50, 50);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (100002, 51, 51);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (100002, 52, 52);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (100002, 53, 53);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (100002, 54, 54);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (100002, 55, 55);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (100002, 56, 56);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (100002, 57, 57);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (100002, 58, 58);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (100002, 59, 59);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (100002, 60, 60);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (100002, 61, 61);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (100002, 62, 62);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (100002, 63, 63);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (100002, 64, 64);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (100002, 65, 65);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (100002, 66, 66);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (100002, 67, 67);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (100002, 68, 68);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (100002, 69, 69);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (100002, 70, 70);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (100002, 71, 71);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (100002, 72, 72);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (100002, 73, 73);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (100002, 74, 74);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (100002, 75, 75);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (100002, 76, 76);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (100002, 77, 77);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (100002, 78, 78);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (100002, 79, 79);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (100002, 80, 80);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (100002, 81, 81);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (100002, 82, 82);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (100002, 83, 83);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (100002, 84, 84);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (100002, 85, 85);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (100002, 86, 86);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (100002, 87, 87);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (100002, 88, 88);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (100002, 89, 89);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (100002, 90, 90);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (100002, 91, 91);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (100002, 92, 92);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (100002, 93, 93);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (100002, 94, 94);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (100002, 95, 95);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (100002, 96, 96);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (100002, 97, 97);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (100002, 98, 98);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (100002, 99, 99);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (100002, 100, 100);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (100002, 101, 101);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (100002, 102, 102);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (100002, 103, 103);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (100002, 104, 104);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (100002, 105, 105);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (100002, 106, 106);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (100002, 107, 107);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (100002, 108, 108);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (100002, 109, 109);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (100002, 110, 110);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (100002, 111, 111);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (100002, 112, 112);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (100002, 113, 113);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (100002, 114, 114);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (100002, 115, 115);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (100002, 116, 116);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (100002, 117, 117);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (100002, 118, 118);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (100002, 119, 119);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (100002, 120, 120);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (100002, 121, 121);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (100002, 122, 122);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (100002, 123, 123);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (100002, 124, 124);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (100002, 125, 125);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (100002, 126, 126);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (100002, 127, 127);
INSERT INTO charset (machine_id, id, code, name, width, height, description) VALUES (100003, 100003, 'FX700P_LCD_TRS80_PC4', 'LCD character set', 5, 7, '128 characters of 5x7 dots: capital and small letters, digits, operators and symbols. The order of the glyphs is the internal character code, which is not ASCII.');
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100003, 0, '00000000000000', 'Space', ' ', 'SPACE', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100003, 1, '002020F8202000', NULL, '+', 'PLUS SIGN', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100003, 2, '000000F8000000', NULL, '-', 'HYPHEN-MINUS', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100003, 3, '0020A870A82000', NULL, '*', 'ASTERISK', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100003, 4, '00081020408000', NULL, '/', 'SOLIDUS', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100003, 5, '2070A820202020', NULL, '↑', 'UPWARDS ARROW', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100003, 6, '20202020200020', NULL, '!', 'EXCLAMATION MARK', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100003, 7, '50505000000000', NULL, '"', 'QUOTATION MARK', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100003, 8, '5050F850F85050', NULL, '#', 'NUMBER SIGN', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100003, 9, '2078A07028F020', NULL, '$', 'DOLLAR SIGN', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100003, 10, '40201008102040', NULL, '>', 'GREATER-THAN SIGN', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100003, 11, '80402010F800F8', NULL, '≥', 'GREATER-THAN OR EQUAL TO', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100003, 12, '0000F800F80000', NULL, '=', 'EQUALS SIGN', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100003, 13, '08102040F800F8', NULL, '≤', 'LESS-THAN OR EQUAL TO', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100003, 14, '10204080402010', NULL, '<', 'LESS-THAN SIGN', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100003, 15, '0040F820F81000', NULL, '≠', 'NOT EQUAL TO', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100003, 16, '708898A8C88870', NULL, '0', 'DIGIT ZERO', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100003, 17, '20602020202070', NULL, '1', 'DIGIT ONE', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100003, 18, '708808102040F8', NULL, '2', 'DIGIT TWO', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100003, 19, 'F8102010088870', NULL, '3', 'DIGIT THREE', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100003, 20, '10305090F81010', NULL, '4', 'DIGIT FOUR', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100003, 21, 'F880F008088870', NULL, '5', 'DIGIT FIVE', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100003, 22, '304080F0888870', NULL, '6', 'DIGIT SIX', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100003, 23, 'F8081020202020', NULL, '7', 'DIGIT SEVEN', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100003, 24, '70888870888870', NULL, '8', 'DIGIT EIGHT', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100003, 25, '70888878081060', NULL, '9', 'DIGIT NINE', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100003, 26, '00000000006060', NULL, '.', 'FULL STOP', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100003, 27, '0000F850505098', NULL, 'π', 'GREEK SMALL LETTER PI', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100003, 28, '40201010102040', NULL, ')', 'RIGHT PARENTHESIS', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100003, 29, '10204040402010', NULL, '(', 'LEFT PARENTHESIS', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode, notes, unicode_pua, pua_name) VALUES (100003, 30, '3800E080E080E0', 'Exponent sign, negative exponent', NULL, NULL, 1, 'Exponent sign for a negative exponent: a small capital E with a minus on the top right; it is one glyph and no code point (or single character) has this shape', '󰀀', 'B2B SMALL CAPITAL E WITH MINUS AT TOP RIGHT');
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100003, 31, '0000F080E080F0', 'Exponent sign', 'ᴇ', 'LATIN LETTER SMALL CAPITAL E', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100003, 32, '708888F8888888', NULL, 'A', 'LATIN CAPITAL LETTER A', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100003, 33, 'F08888F08888F0', NULL, 'B', 'LATIN CAPITAL LETTER B', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100003, 34, '70888080808870', NULL, 'C', 'LATIN CAPITAL LETTER C', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100003, 35, 'E09088888890E0', NULL, 'D', 'LATIN CAPITAL LETTER D', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100003, 36, 'F88080F08080F8', NULL, 'E', 'LATIN CAPITAL LETTER E', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100003, 37, 'F88080F0808080', NULL, 'F', 'LATIN CAPITAL LETTER F', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100003, 38, '708880B8888878', NULL, 'G', 'LATIN CAPITAL LETTER G', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100003, 39, '888888F8888888', NULL, 'H', 'LATIN CAPITAL LETTER H', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100003, 40, '70202020202070', NULL, 'I', 'LATIN CAPITAL LETTER I', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100003, 41, '38101010109060', NULL, 'J', 'LATIN CAPITAL LETTER J', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100003, 42, '8890A0C0A09088', NULL, 'K', 'LATIN CAPITAL LETTER K', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100003, 43, '808080808080F8', NULL, 'L', 'LATIN CAPITAL LETTER L', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100003, 44, '88D8A8A8888888', NULL, 'M', 'LATIN CAPITAL LETTER M', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100003, 45, '8888C8A8988888', NULL, 'N', 'LATIN CAPITAL LETTER N', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100003, 46, '70888888888870', NULL, 'O', 'LATIN CAPITAL LETTER O', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100003, 47, 'F08888F0808080', NULL, 'P', 'LATIN CAPITAL LETTER P', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100003, 48, '70888888A89068', NULL, 'Q', 'LATIN CAPITAL LETTER Q', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100003, 49, 'F08888F0A09088', NULL, 'R', 'LATIN CAPITAL LETTER R', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100003, 50, '788080700808F0', NULL, 'S', 'LATIN CAPITAL LETTER S', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100003, 51, 'F8202020202020', NULL, 'T', 'LATIN CAPITAL LETTER T', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100003, 52, '88888888888870', NULL, 'U', 'LATIN CAPITAL LETTER U', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100003, 53, '88888888885020', NULL, 'V', 'LATIN CAPITAL LETTER V', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100003, 54, '888888A8A8D888', NULL, 'W', 'LATIN CAPITAL LETTER W', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100003, 55, '88885020508888', NULL, 'X', 'LATIN CAPITAL LETTER X', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100003, 56, '88885020202020', NULL, 'Y', 'LATIN CAPITAL LETTER Y', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100003, 57, 'F80810204080F8', NULL, 'Z', 'LATIN CAPITAL LETTER Z', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode, notes) VALUES (100003, 58, '00000000000000', NULL, NULL, NULL, 1, 'Code with no character: blank in the table');
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode, notes) VALUES (100003, 59, '00000000000000', NULL, NULL, NULL, 1, 'Code with no character: blank in the table');
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode, notes) VALUES (100003, 60, '00000000000000', NULL, NULL, NULL, 1, 'Code with no character: blank in the table');
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode, notes) VALUES (100003, 61, '00000000000000', NULL, NULL, NULL, 1, 'Code with no character: blank in the table');
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode, notes) VALUES (100003, 62, '00000000000000', NULL, NULL, NULL, 1, 'Code with no character: blank in the table');
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode, notes) VALUES (100003, 63, '00000000000000', NULL, NULL, NULL, 1, 'Code with no character: blank in the table');
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100003, 64, '00007008788878', NULL, 'a', 'LATIN SMALL LETTER A', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100003, 65, '8080B0C8888870', NULL, 'b', 'LATIN SMALL LETTER B', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100003, 66, '00007080808870', NULL, 'c', 'LATIN SMALL LETTER C', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100003, 67, '08086898888878', NULL, 'd', 'LATIN SMALL LETTER D', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100003, 68, '00007088F88070', NULL, 'e', 'LATIN SMALL LETTER E', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100003, 69, '10282070202020', NULL, 'f', 'LATIN SMALL LETTER F', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100003, 70, '00007888780870', NULL, 'g', 'LATIN SMALL LETTER G', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100003, 71, '8080B0C8888888', NULL, 'h', 'LATIN SMALL LETTER H', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100003, 72, '20006020202070', NULL, 'i', 'LATIN SMALL LETTER I', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100003, 73, '10001010109060', NULL, 'j', 'LATIN SMALL LETTER J', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100003, 74, '40404850605048', NULL, 'k', 'LATIN SMALL LETTER K', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100003, 75, '60202020202070', NULL, 'l', 'LATIN SMALL LETTER L', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100003, 76, '0000D0A8A8A8A8', NULL, 'm', 'LATIN SMALL LETTER M', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100003, 77, '0000B0C8888888', NULL, 'n', 'LATIN SMALL LETTER N', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100003, 78, '00007088888870', NULL, 'o', 'LATIN SMALL LETTER O', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100003, 79, '0000F088F08080', NULL, 'p', 'LATIN SMALL LETTER P', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100003, 80, '00007888780808', NULL, 'q', 'LATIN SMALL LETTER Q', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100003, 81, '00005860404040', NULL, 'r', 'LATIN SMALL LETTER R', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100003, 82, '000078807008F0', NULL, 's', 'LATIN SMALL LETTER S', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100003, 83, '00207020202810', NULL, 't', 'LATIN SMALL LETTER T', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100003, 84, '00008888889868', NULL, 'u', 'LATIN SMALL LETTER U', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100003, 85, '00008888885020', NULL, 'v', 'LATIN SMALL LETTER V', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100003, 86, '00008888A8A850', NULL, 'w', 'LATIN SMALL LETTER W', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100003, 87, '0000C830206098', NULL, 'x', 'LATIN SMALL LETTER X', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100003, 88, '000088483020C0', NULL, 'y', 'LATIN SMALL LETTER Y', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100003, 89, '0000F8102040F8', NULL, 'z', 'LATIN SMALL LETTER Z', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode, notes) VALUES (100003, 90, '00000000000000', NULL, NULL, NULL, 1, 'Code with no character: blank in the table');
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode, notes) VALUES (100003, 91, '00000000000000', NULL, NULL, NULL, 1, 'Code with no character: blank in the table');
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100003, 92, '70880810200020', NULL, '?', 'QUESTION MARK', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100003, 93, '00000000602040', NULL, ',', 'COMMA', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100003, 94, '00606000602040', NULL, ';', 'SEMICOLON', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100003, 95, '00606000606000', NULL, ':', 'COLON', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100003, 96, '00708888887000', NULL, '○', 'WHITE CIRCLE', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100003, 97, 'F88840204088F8', NULL, 'Σ', 'GREEK CAPITAL LETTER SIGMA', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100003, 98, '60909060000000', NULL, '°', 'DEGREE SIGN', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100003, 99, '00002050F80000', NULL, '△', 'WHITE UP-POINTING TRIANGLE', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100003, 100, '70880868A8A870', NULL, '@', 'COMMERCIAL AT', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100003, 101, '00885020508800', NULL, '×', 'MULTIPLICATION SIGN', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100003, 102, '002000F8002000', NULL, '÷', 'DIVISION SIGN', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100003, 103, '2070F8F8A82070', NULL, '♠', 'BLACK SPADE SUIT', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100003, 104, '002040F8402000', NULL, '←', 'LEFTWARDS ARROW', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100003, 105, '0050F8F8702000', NULL, '♥', 'BLACK HEART SUIT', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100003, 106, '002070F8702000', NULL, '♦', 'BLACK DIAMOND SUIT', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100003, 107, '7020F8F8202070', NULL, '♣', 'BLACK CLUB SUIT', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100003, 108, '00009090E88080', NULL, 'μ', 'GREEK SMALL LETTER MU', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100003, 109, '708888885050D8', NULL, 'Ω', 'GREEK CAPITAL LETTER OMEGA', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100003, 110, '20202020A87020', NULL, '↓', 'DOWNWARDS ARROW', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100003, 111, '002010F8102000', NULL, '→', 'RIGHTWARDS ARROW', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100003, 112, 'C0C81020409818', NULL, '%', 'PERCENT SIGN', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100003, 113, '8850F820F82020', NULL, '¥', 'YEN SIGN', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100003, 114, '00F8888888F800', NULL, '□', 'WHITE SQUARE', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100003, 115, '70404040404070', NULL, '[', 'LEFT SQUARE BRACKET', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100003, 116, '6090A040A89068', NULL, '&', 'AMPERSAND', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100003, 117, '000000000000F8', NULL, '_', 'LOW LINE', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100003, 118, '60204000000000', NULL, '''', 'APOSTROPHE', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100003, 119, '00000060600000', NULL, '·', 'MIDDLE DOT', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100003, 120, '70101010101070', NULL, ']', 'RIGHT SQUARE BRACKET', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode) VALUES (100003, 121, 'F8F8F8F8F8F8F8', NULL, '■', 'BLACK SQUARE', 0);
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode, notes) VALUES (100003, 122, '00000000000000', NULL, NULL, NULL, 1, 'Code with no character: blank in the table (bas2fx70 maps the backslash here: not confirmed)');
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode, notes) VALUES (100003, 123, '00000000000000', NULL, NULL, NULL, 1, 'Code with no character: blank in the table');
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode, notes) VALUES (100003, 124, '00000000000000', NULL, NULL, NULL, 1, 'Code with no character: blank in the table');
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode, notes) VALUES (100003, 125, '00000000000000', NULL, NULL, NULL, 1, 'Code with no character: blank in the table');
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode, notes) VALUES (100003, 126, '00000000000000', NULL, NULL, NULL, 1, 'Code with no character: blank in the table');
INSERT INTO glyph (charset_id, code, bitmap, name, unicode, unicode_name, no_unicode, notes) VALUES (100003, 127, '00000000000000', NULL, NULL, NULL, 1, 'Code with no character: blank in the table');
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (100003, 0, 0);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (100003, 1, 1);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (100003, 2, 2);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (100003, 3, 3);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (100003, 4, 4);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (100003, 5, 5);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (100003, 6, 6);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (100003, 7, 7);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (100003, 8, 8);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (100003, 9, 9);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (100003, 10, 10);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (100003, 11, 11);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (100003, 12, 12);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (100003, 13, 13);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (100003, 14, 14);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (100003, 15, 15);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (100003, 16, 16);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (100003, 17, 17);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (100003, 18, 18);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (100003, 19, 19);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (100003, 20, 20);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (100003, 21, 21);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (100003, 22, 22);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (100003, 23, 23);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (100003, 24, 24);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (100003, 25, 25);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (100003, 26, 26);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (100003, 27, 27);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (100003, 28, 28);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (100003, 29, 29);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (100003, 30, 30);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (100003, 31, 31);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (100003, 32, 32);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (100003, 33, 33);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (100003, 34, 34);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (100003, 35, 35);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (100003, 36, 36);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (100003, 37, 37);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (100003, 38, 38);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (100003, 39, 39);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (100003, 40, 40);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (100003, 41, 41);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (100003, 42, 42);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (100003, 43, 43);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (100003, 44, 44);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (100003, 45, 45);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (100003, 46, 46);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (100003, 47, 47);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (100003, 48, 48);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (100003, 49, 49);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (100003, 50, 50);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (100003, 51, 51);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (100003, 52, 52);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (100003, 53, 53);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (100003, 54, 54);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (100003, 55, 55);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (100003, 56, 56);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (100003, 57, 57);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (100003, 58, 58);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (100003, 59, 59);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (100003, 60, 60);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (100003, 61, 61);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (100003, 62, 62);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (100003, 63, 63);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (100003, 64, 64);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (100003, 65, 65);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (100003, 66, 66);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (100003, 67, 67);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (100003, 68, 68);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (100003, 69, 69);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (100003, 70, 70);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (100003, 71, 71);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (100003, 72, 72);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (100003, 73, 73);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (100003, 74, 74);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (100003, 75, 75);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (100003, 76, 76);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (100003, 77, 77);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (100003, 78, 78);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (100003, 79, 79);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (100003, 80, 80);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (100003, 81, 81);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (100003, 82, 82);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (100003, 83, 83);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (100003, 84, 84);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (100003, 85, 85);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (100003, 86, 86);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (100003, 87, 87);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (100003, 88, 88);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (100003, 89, 89);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (100003, 90, 90);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (100003, 91, 91);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (100003, 92, 92);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (100003, 93, 93);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (100003, 94, 94);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (100003, 95, 95);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (100003, 96, 96);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (100003, 97, 97);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (100003, 98, 98);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (100003, 99, 99);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (100003, 100, 100);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (100003, 101, 101);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (100003, 102, 102);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (100003, 103, 103);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (100003, 104, 104);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (100003, 105, 105);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (100003, 106, 106);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (100003, 107, 107);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (100003, 108, 108);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (100003, 109, 109);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (100003, 110, 110);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (100003, 111, 111);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (100003, 112, 112);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (100003, 113, 113);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (100003, 114, 114);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (100003, 115, 115);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (100003, 116, 116);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (100003, 117, 117);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (100003, 118, 118);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (100003, 119, 119);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (100003, 120, 120);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (100003, 121, 121);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (100003, 122, 122);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (100003, 123, 123);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (100003, 124, 124);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (100003, 125, 125);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (100003, 126, 126);
INSERT INTO screen_code (machine_id, code, glyph_code) VALUES (100003, 127, 127);
INSERT INTO character_code (layer_id, code, evidence, notes, kind, screen_code) VALUES (2, 0, 'MANUAL', NULL, 'PRINTABLE', 0);
INSERT INTO character_code (layer_id, code, evidence, notes, kind, screen_code) VALUES (2, 1, 'MANUAL', NULL, 'PRINTABLE', 1);
INSERT INTO character_code (layer_id, code, evidence, notes, kind, screen_code) VALUES (2, 2, 'MANUAL', NULL, 'PRINTABLE', 2);
INSERT INTO character_code (layer_id, code, evidence, notes, kind, screen_code) VALUES (2, 3, 'MANUAL', NULL, 'PRINTABLE', 3);
INSERT INTO character_code (layer_id, code, evidence, notes, kind, screen_code) VALUES (2, 4, 'MANUAL', NULL, 'PRINTABLE', 4);
INSERT INTO character_code (layer_id, code, evidence, notes, kind, screen_code) VALUES (2, 5, 'MANUAL', 'Power (^ in ASCII).', 'PRINTABLE', 5);
INSERT INTO character_code (layer_id, code, evidence, notes, kind, screen_code) VALUES (2, 6, 'MANUAL', NULL, 'PRINTABLE', 6);
INSERT INTO character_code (layer_id, code, evidence, notes, kind, screen_code) VALUES (2, 7, 'MANUAL', NULL, 'PRINTABLE', 7);
INSERT INTO character_code (layer_id, code, evidence, notes, kind, screen_code) VALUES (2, 8, 'MANUAL', NULL, 'PRINTABLE', 8);
INSERT INTO character_code (layer_id, code, evidence, notes, kind, screen_code) VALUES (2, 9, 'MANUAL', NULL, 'PRINTABLE', 9);
INSERT INTO character_code (layer_id, code, evidence, notes, kind, screen_code) VALUES (2, 10, 'MANUAL', NULL, 'PRINTABLE', 10);
INSERT INTO character_code (layer_id, code, evidence, notes, kind, screen_code) VALUES (2, 11, 'MANUAL', NULL, 'PRINTABLE', 11);
INSERT INTO character_code (layer_id, code, evidence, notes, kind, screen_code) VALUES (2, 12, 'MANUAL', NULL, 'PRINTABLE', 12);
INSERT INTO character_code (layer_id, code, evidence, notes, kind, screen_code) VALUES (2, 13, 'MANUAL', NULL, 'PRINTABLE', 13);
INSERT INTO character_code (layer_id, code, evidence, notes, kind, screen_code) VALUES (2, 14, 'MANUAL', NULL, 'PRINTABLE', 14);
INSERT INTO character_code (layer_id, code, evidence, notes, kind, screen_code) VALUES (2, 15, 'MANUAL', NULL, 'PRINTABLE', 15);
INSERT INTO character_code (layer_id, code, evidence, notes, kind, screen_code) VALUES (2, 16, 'MANUAL', NULL, 'PRINTABLE', 16);
INSERT INTO character_code (layer_id, code, evidence, notes, kind, screen_code) VALUES (2, 17, 'MANUAL', NULL, 'PRINTABLE', 17);
INSERT INTO character_code (layer_id, code, evidence, notes, kind, screen_code) VALUES (2, 18, 'MANUAL', NULL, 'PRINTABLE', 18);
INSERT INTO character_code (layer_id, code, evidence, notes, kind, screen_code) VALUES (2, 19, 'MANUAL', NULL, 'PRINTABLE', 19);
INSERT INTO character_code (layer_id, code, evidence, notes, kind, screen_code) VALUES (2, 20, 'MANUAL', NULL, 'PRINTABLE', 20);
INSERT INTO character_code (layer_id, code, evidence, notes, kind, screen_code) VALUES (2, 21, 'MANUAL', NULL, 'PRINTABLE', 21);
INSERT INTO character_code (layer_id, code, evidence, notes, kind, screen_code) VALUES (2, 22, 'MANUAL', NULL, 'PRINTABLE', 22);
INSERT INTO character_code (layer_id, code, evidence, notes, kind, screen_code) VALUES (2, 23, 'MANUAL', NULL, 'PRINTABLE', 23);
INSERT INTO character_code (layer_id, code, evidence, notes, kind, screen_code) VALUES (2, 24, 'MANUAL', NULL, 'PRINTABLE', 24);
INSERT INTO character_code (layer_id, code, evidence, notes, kind, screen_code) VALUES (2, 25, 'MANUAL', NULL, 'PRINTABLE', 25);
INSERT INTO character_code (layer_id, code, evidence, notes, kind, screen_code) VALUES (2, 26, 'MANUAL', NULL, 'PRINTABLE', 26);
INSERT INTO character_code (layer_id, code, evidence, notes, kind, screen_code) VALUES (2, 27, 'MANUAL', NULL, 'PRINTABLE', 27);
INSERT INTO character_code (layer_id, code, evidence, notes, kind, screen_code) VALUES (2, 28, 'MANUAL', NULL, 'PRINTABLE', 28);
INSERT INTO character_code (layer_id, code, evidence, notes, kind, screen_code) VALUES (2, 29, 'MANUAL', NULL, 'PRINTABLE', 29);
INSERT INTO character_code (layer_id, code, evidence, notes, kind, screen_code) VALUES (2, 30, 'MANUAL', NULL, 'PRINTABLE', 30);
INSERT INTO character_code (layer_id, code, evidence, notes, kind, screen_code) VALUES (2, 31, 'MANUAL', NULL, 'PRINTABLE', 31);
INSERT INTO character_code (layer_id, code, evidence, notes, kind, screen_code) VALUES (2, 32, 'MANUAL', NULL, 'PRINTABLE', 32);
INSERT INTO character_code (layer_id, code, evidence, notes, kind, screen_code) VALUES (2, 33, 'MANUAL', NULL, 'PRINTABLE', 33);
INSERT INTO character_code (layer_id, code, evidence, notes, kind, screen_code) VALUES (2, 34, 'MANUAL', NULL, 'PRINTABLE', 34);
INSERT INTO character_code (layer_id, code, evidence, notes, kind, screen_code) VALUES (2, 35, 'MANUAL', NULL, 'PRINTABLE', 35);
INSERT INTO character_code (layer_id, code, evidence, notes, kind, screen_code) VALUES (2, 36, 'MANUAL', NULL, 'PRINTABLE', 36);
INSERT INTO character_code (layer_id, code, evidence, notes, kind, screen_code) VALUES (2, 37, 'MANUAL', NULL, 'PRINTABLE', 37);
INSERT INTO character_code (layer_id, code, evidence, notes, kind, screen_code) VALUES (2, 38, 'MANUAL', NULL, 'PRINTABLE', 38);
INSERT INTO character_code (layer_id, code, evidence, notes, kind, screen_code) VALUES (2, 39, 'MANUAL', NULL, 'PRINTABLE', 39);
INSERT INTO character_code (layer_id, code, evidence, notes, kind, screen_code) VALUES (2, 40, 'MANUAL', NULL, 'PRINTABLE', 40);
INSERT INTO character_code (layer_id, code, evidence, notes, kind, screen_code) VALUES (2, 41, 'MANUAL', NULL, 'PRINTABLE', 41);
INSERT INTO character_code (layer_id, code, evidence, notes, kind, screen_code) VALUES (2, 42, 'MANUAL', NULL, 'PRINTABLE', 42);
INSERT INTO character_code (layer_id, code, evidence, notes, kind, screen_code) VALUES (2, 43, 'MANUAL', NULL, 'PRINTABLE', 43);
INSERT INTO character_code (layer_id, code, evidence, notes, kind, screen_code) VALUES (2, 44, 'MANUAL', NULL, 'PRINTABLE', 44);
INSERT INTO character_code (layer_id, code, evidence, notes, kind, screen_code) VALUES (2, 45, 'MANUAL', NULL, 'PRINTABLE', 45);
INSERT INTO character_code (layer_id, code, evidence, notes, kind, screen_code) VALUES (2, 46, 'MANUAL', NULL, 'PRINTABLE', 46);
INSERT INTO character_code (layer_id, code, evidence, notes, kind, screen_code) VALUES (2, 47, 'MANUAL', NULL, 'PRINTABLE', 47);
INSERT INTO character_code (layer_id, code, evidence, notes, kind, screen_code) VALUES (2, 48, 'MANUAL', NULL, 'PRINTABLE', 48);
INSERT INTO character_code (layer_id, code, evidence, notes, kind, screen_code) VALUES (2, 49, 'MANUAL', NULL, 'PRINTABLE', 49);
INSERT INTO character_code (layer_id, code, evidence, notes, kind, screen_code) VALUES (2, 50, 'MANUAL', NULL, 'PRINTABLE', 50);
INSERT INTO character_code (layer_id, code, evidence, notes, kind, screen_code) VALUES (2, 51, 'MANUAL', NULL, 'PRINTABLE', 51);
INSERT INTO character_code (layer_id, code, evidence, notes, kind, screen_code) VALUES (2, 52, 'MANUAL', NULL, 'PRINTABLE', 52);
INSERT INTO character_code (layer_id, code, evidence, notes, kind, screen_code) VALUES (2, 53, 'MANUAL', NULL, 'PRINTABLE', 53);
INSERT INTO character_code (layer_id, code, evidence, notes, kind, screen_code) VALUES (2, 54, 'MANUAL', NULL, 'PRINTABLE', 54);
INSERT INTO character_code (layer_id, code, evidence, notes, kind, screen_code) VALUES (2, 55, 'MANUAL', NULL, 'PRINTABLE', 55);
INSERT INTO character_code (layer_id, code, evidence, notes, kind, screen_code) VALUES (2, 56, 'MANUAL', NULL, 'PRINTABLE', 56);
INSERT INTO character_code (layer_id, code, evidence, notes, kind, screen_code) VALUES (2, 57, 'MANUAL', NULL, 'PRINTABLE', 57);
INSERT INTO character_code (layer_id, code, evidence, notes, kind) VALUES (2, 58, 'INFERRED', 'Blank in the image of the glyphs: probably not used.', 'UNUSED');
INSERT INTO character_code (layer_id, code, evidence, notes, kind) VALUES (2, 59, 'INFERRED', 'Blank in the image of the glyphs: probably not used.', 'UNUSED');
INSERT INTO character_code (layer_id, code, evidence, notes, kind) VALUES (2, 60, 'INFERRED', 'Blank in the image of the glyphs: probably not used.', 'UNUSED');
INSERT INTO character_code (layer_id, code, evidence, notes, kind) VALUES (2, 61, 'INFERRED', 'Blank in the image of the glyphs: probably not used.', 'UNUSED');
INSERT INTO character_code (layer_id, code, evidence, notes, kind) VALUES (2, 62, 'INFERRED', 'Blank in the image of the glyphs: probably not used.', 'UNUSED');
INSERT INTO character_code (layer_id, code, evidence, notes, kind) VALUES (2, 63, 'INFERRED', 'Blank in the image of the glyphs: probably not used.', 'UNUSED');
INSERT INTO character_code (layer_id, code, evidence, notes, kind, screen_code) VALUES (2, 64, 'MANUAL', NULL, 'PRINTABLE', 64);
INSERT INTO character_code (layer_id, code, evidence, notes, kind, screen_code) VALUES (2, 65, 'MANUAL', NULL, 'PRINTABLE', 65);
INSERT INTO character_code (layer_id, code, evidence, notes, kind, screen_code) VALUES (2, 66, 'MANUAL', NULL, 'PRINTABLE', 66);
INSERT INTO character_code (layer_id, code, evidence, notes, kind, screen_code) VALUES (2, 67, 'MANUAL', NULL, 'PRINTABLE', 67);
INSERT INTO character_code (layer_id, code, evidence, notes, kind, screen_code) VALUES (2, 68, 'MANUAL', NULL, 'PRINTABLE', 68);
INSERT INTO character_code (layer_id, code, evidence, notes, kind, screen_code) VALUES (2, 69, 'MANUAL', NULL, 'PRINTABLE', 69);
INSERT INTO character_code (layer_id, code, evidence, notes, kind, screen_code) VALUES (2, 70, 'MANUAL', NULL, 'PRINTABLE', 70);
INSERT INTO character_code (layer_id, code, evidence, notes, kind, screen_code) VALUES (2, 71, 'MANUAL', NULL, 'PRINTABLE', 71);
INSERT INTO character_code (layer_id, code, evidence, notes, kind, screen_code) VALUES (2, 72, 'MANUAL', NULL, 'PRINTABLE', 72);
INSERT INTO character_code (layer_id, code, evidence, notes, kind, screen_code) VALUES (2, 73, 'MANUAL', NULL, 'PRINTABLE', 73);
INSERT INTO character_code (layer_id, code, evidence, notes, kind, screen_code) VALUES (2, 74, 'MANUAL', NULL, 'PRINTABLE', 74);
INSERT INTO character_code (layer_id, code, evidence, notes, kind, screen_code) VALUES (2, 75, 'MANUAL', NULL, 'PRINTABLE', 75);
INSERT INTO character_code (layer_id, code, evidence, notes, kind, screen_code) VALUES (2, 76, 'MANUAL', NULL, 'PRINTABLE', 76);
INSERT INTO character_code (layer_id, code, evidence, notes, kind, screen_code) VALUES (2, 77, 'MANUAL', NULL, 'PRINTABLE', 77);
INSERT INTO character_code (layer_id, code, evidence, notes, kind, screen_code) VALUES (2, 78, 'MANUAL', NULL, 'PRINTABLE', 78);
INSERT INTO character_code (layer_id, code, evidence, notes, kind, screen_code) VALUES (2, 79, 'MANUAL', NULL, 'PRINTABLE', 79);
INSERT INTO character_code (layer_id, code, evidence, notes, kind, screen_code) VALUES (2, 80, 'MANUAL', NULL, 'PRINTABLE', 80);
INSERT INTO character_code (layer_id, code, evidence, notes, kind, screen_code) VALUES (2, 81, 'MANUAL', NULL, 'PRINTABLE', 81);
INSERT INTO character_code (layer_id, code, evidence, notes, kind, screen_code) VALUES (2, 82, 'MANUAL', NULL, 'PRINTABLE', 82);
INSERT INTO character_code (layer_id, code, evidence, notes, kind, screen_code) VALUES (2, 83, 'MANUAL', NULL, 'PRINTABLE', 83);
INSERT INTO character_code (layer_id, code, evidence, notes, kind, screen_code) VALUES (2, 84, 'MANUAL', NULL, 'PRINTABLE', 84);
INSERT INTO character_code (layer_id, code, evidence, notes, kind, screen_code) VALUES (2, 85, 'MANUAL', NULL, 'PRINTABLE', 85);
INSERT INTO character_code (layer_id, code, evidence, notes, kind, screen_code) VALUES (2, 86, 'MANUAL', NULL, 'PRINTABLE', 86);
INSERT INTO character_code (layer_id, code, evidence, notes, kind, screen_code) VALUES (2, 87, 'MANUAL', NULL, 'PRINTABLE', 87);
INSERT INTO character_code (layer_id, code, evidence, notes, kind, screen_code) VALUES (2, 88, 'MANUAL', NULL, 'PRINTABLE', 88);
INSERT INTO character_code (layer_id, code, evidence, notes, kind, screen_code) VALUES (2, 89, 'MANUAL', NULL, 'PRINTABLE', 89);
INSERT INTO character_code (layer_id, code, evidence, notes, kind) VALUES (2, 90, 'INFERRED', 'Blank in the image of the glyphs: probably not used.', 'UNUSED');
INSERT INTO character_code (layer_id, code, evidence, notes, kind) VALUES (2, 91, 'INFERRED', 'Blank in the image of the glyphs: probably not used.', 'UNUSED');
INSERT INTO character_code (layer_id, code, evidence, notes, kind, screen_code) VALUES (2, 92, 'MANUAL', NULL, 'PRINTABLE', 92);
INSERT INTO character_code (layer_id, code, evidence, notes, kind, screen_code) VALUES (2, 93, 'MANUAL', NULL, 'PRINTABLE', 93);
INSERT INTO character_code (layer_id, code, evidence, notes, kind, screen_code) VALUES (2, 94, 'MANUAL', NULL, 'PRINTABLE', 94);
INSERT INTO character_code (layer_id, code, evidence, notes, kind, screen_code) VALUES (2, 95, 'MANUAL', NULL, 'PRINTABLE', 95);
INSERT INTO character_code (layer_id, code, evidence, notes, kind, screen_code) VALUES (2, 96, 'MANUAL', NULL, 'PRINTABLE', 96);
INSERT INTO character_code (layer_id, code, evidence, notes, kind, screen_code) VALUES (2, 97, 'MANUAL', NULL, 'PRINTABLE', 97);
INSERT INTO character_code (layer_id, code, evidence, notes, kind, screen_code) VALUES (2, 98, 'MANUAL', NULL, 'PRINTABLE', 98);
INSERT INTO character_code (layer_id, code, evidence, notes, kind, screen_code) VALUES (2, 99, 'MANUAL', NULL, 'PRINTABLE', 99);
INSERT INTO character_code (layer_id, code, evidence, notes, kind, screen_code) VALUES (2, 100, 'MANUAL', 'bas2fx70 maps @ to $65, where the image shows ×: to be checked.', 'PRINTABLE', 100);
INSERT INTO character_code (layer_id, code, evidence, notes, kind, screen_code) VALUES (2, 101, 'MANUAL', 'bas2fx70 maps @ here; in the image @ is $64: to be checked.', 'PRINTABLE', 101);
INSERT INTO character_code (layer_id, code, evidence, notes, kind, screen_code) VALUES (2, 102, 'MANUAL', NULL, 'PRINTABLE', 102);
INSERT INTO character_code (layer_id, code, evidence, notes, kind, screen_code) VALUES (2, 103, 'MANUAL', NULL, 'PRINTABLE', 103);
INSERT INTO character_code (layer_id, code, evidence, notes, kind, screen_code) VALUES (2, 104, 'MANUAL', NULL, 'PRINTABLE', 104);
INSERT INTO character_code (layer_id, code, evidence, notes, kind, screen_code) VALUES (2, 105, 'MANUAL', NULL, 'PRINTABLE', 105);
INSERT INTO character_code (layer_id, code, evidence, notes, kind, screen_code) VALUES (2, 106, 'MANUAL', NULL, 'PRINTABLE', 106);
INSERT INTO character_code (layer_id, code, evidence, notes, kind, screen_code) VALUES (2, 107, 'MANUAL', NULL, 'PRINTABLE', 107);
INSERT INTO character_code (layer_id, code, evidence, notes, kind, screen_code) VALUES (2, 108, 'MANUAL', NULL, 'PRINTABLE', 108);
INSERT INTO character_code (layer_id, code, evidence, notes, kind, screen_code) VALUES (2, 109, 'MANUAL', NULL, 'PRINTABLE', 109);
INSERT INTO character_code (layer_id, code, evidence, notes, kind, screen_code) VALUES (2, 110, 'MANUAL', NULL, 'PRINTABLE', 110);
INSERT INTO character_code (layer_id, code, evidence, notes, kind, screen_code) VALUES (2, 111, 'MANUAL', NULL, 'PRINTABLE', 111);
INSERT INTO character_code (layer_id, code, evidence, notes, kind, screen_code) VALUES (2, 112, 'MANUAL', NULL, 'PRINTABLE', 112);
INSERT INTO character_code (layer_id, code, evidence, notes, kind, screen_code) VALUES (2, 113, 'MANUAL', NULL, 'PRINTABLE', 113);
INSERT INTO character_code (layer_id, code, evidence, notes, kind, screen_code) VALUES (2, 114, 'MANUAL', NULL, 'PRINTABLE', 114);
INSERT INTO character_code (layer_id, code, evidence, notes, kind, screen_code) VALUES (2, 115, 'MANUAL', NULL, 'PRINTABLE', 115);
INSERT INTO character_code (layer_id, code, evidence, notes, kind, screen_code) VALUES (2, 116, 'MANUAL', NULL, 'PRINTABLE', 116);
INSERT INTO character_code (layer_id, code, evidence, notes, kind, screen_code) VALUES (2, 117, 'MANUAL', NULL, 'PRINTABLE', 117);
INSERT INTO character_code (layer_id, code, evidence, notes, kind, screen_code) VALUES (2, 118, 'MANUAL', 'bas2fx70 maps both '' and ` here.', 'PRINTABLE', 118);
INSERT INTO character_code (layer_id, code, evidence, notes, kind, screen_code) VALUES (2, 119, 'MANUAL', NULL, 'PRINTABLE', 119);
INSERT INTO character_code (layer_id, code, evidence, notes, kind, screen_code) VALUES (2, 120, 'MANUAL', NULL, 'PRINTABLE', 120);
INSERT INTO character_code (layer_id, code, evidence, notes, kind, screen_code) VALUES (2, 121, 'MANUAL', NULL, 'PRINTABLE', 121);
INSERT INTO character_code (layer_id, code, evidence, notes, kind) VALUES (2, 122, 'INFERRED', 'Blank in the image; bas2fx70 maps \ here (the ¥ sign is $71): to be checked.', 'UNUSED');
INSERT INTO character_code (layer_id, code, evidence, notes, kind) VALUES (2, 123, 'INFERRED', 'Blank in the image of the glyphs: probably not used.', 'UNUSED');
INSERT INTO character_code (layer_id, code, evidence, notes, kind) VALUES (2, 124, 'INFERRED', 'Blank in the image of the glyphs: probably not used.', 'UNUSED');
INSERT INTO character_code (layer_id, code, evidence, notes, kind) VALUES (2, 125, 'INFERRED', 'Blank in the image of the glyphs: probably not used.', 'UNUSED');
INSERT INTO character_code (layer_id, code, evidence, notes, kind) VALUES (2, 126, 'INFERRED', 'Blank in the image of the glyphs: probably not used.', 'UNUSED');
INSERT INTO character_code (layer_id, code, evidence, notes, kind) VALUES (2, 127, 'INFERRED', 'Blank in the image of the glyphs: probably not used.', 'UNUSED');
INSERT INTO character_code (layer_id, code, evidence, notes, kind, name) VALUES (2, 128, 'MANUAL', NULL, 'TOKEN', 'SIN');
INSERT INTO character_code (layer_id, code, evidence, notes, kind, name) VALUES (2, 129, 'MANUAL', NULL, 'TOKEN', 'COS');
INSERT INTO character_code (layer_id, code, evidence, notes, kind, name) VALUES (2, 130, 'MANUAL', NULL, 'TOKEN', 'TAN');
INSERT INTO character_code (layer_id, code, evidence, notes, kind, name) VALUES (2, 131, 'MANUAL', NULL, 'TOKEN', 'ASN');
INSERT INTO character_code (layer_id, code, evidence, notes, kind, name) VALUES (2, 132, 'MANUAL', NULL, 'TOKEN', 'ACS');
INSERT INTO character_code (layer_id, code, evidence, notes, kind, name) VALUES (2, 133, 'MANUAL', NULL, 'TOKEN', 'ATN');
INSERT INTO character_code (layer_id, code, evidence, notes, kind, name) VALUES (2, 134, 'MANUAL', NULL, 'TOKEN', 'LOG');
INSERT INTO character_code (layer_id, code, evidence, notes, kind, name) VALUES (2, 135, 'MANUAL', NULL, 'TOKEN', 'LN');
INSERT INTO character_code (layer_id, code, evidence, notes, kind, name) VALUES (2, 136, 'MANUAL', NULL, 'TOKEN', 'EXP');
INSERT INTO character_code (layer_id, code, evidence, notes, kind, name) VALUES (2, 137, 'MANUAL', NULL, 'TOKEN', 'SQR');
INSERT INTO character_code (layer_id, code, evidence, notes, kind, name) VALUES (2, 138, 'MANUAL', NULL, 'TOKEN', 'INT');
INSERT INTO character_code (layer_id, code, evidence, notes, kind, name) VALUES (2, 139, 'MANUAL', NULL, 'TOKEN', 'FRAC');
INSERT INTO character_code (layer_id, code, evidence, notes, kind, name) VALUES (2, 140, 'MANUAL', NULL, 'TOKEN', 'ABS');
INSERT INTO character_code (layer_id, code, evidence, notes, kind, name) VALUES (2, 141, 'MANUAL', NULL, 'TOKEN', 'SGN');
INSERT INTO character_code (layer_id, code, evidence, notes, kind, name) VALUES (2, 142, 'MANUAL', NULL, 'TOKEN', 'RND(');
INSERT INTO character_code (layer_id, code, evidence, notes, kind, name) VALUES (2, 143, 'MANUAL', NULL, 'TOKEN', 'RAN#');
INSERT INTO character_code (layer_id, code, evidence, notes, kind, name) VALUES (2, 144, 'MANUAL', NULL, 'TOKEN', 'LEN(');
INSERT INTO character_code (layer_id, code, evidence, notes, kind, name) VALUES (2, 145, 'MANUAL', NULL, 'TOKEN', 'VAL(');
INSERT INTO character_code (layer_id, code, evidence, notes, kind, name) VALUES (2, 146, 'MANUAL', NULL, 'TOKEN', 'MID(');
INSERT INTO character_code (layer_id, code, evidence, notes, kind, name) VALUES (2, 147, 'MANUAL', NULL, 'TOKEN', 'KEY');
INSERT INTO character_code (layer_id, code, evidence, notes, kind, name) VALUES (2, 148, 'MANUAL', NULL, 'TOKEN', 'CSR');
INSERT INTO character_code (layer_id, code, evidence, notes, kind, name) VALUES (2, 149, 'MANUAL', NULL, 'TOKEN', 'TO');
INSERT INTO character_code (layer_id, code, evidence, notes, kind, name) VALUES (2, 150, 'MANUAL', NULL, 'TOKEN', 'STEP');
INSERT INTO character_code (layer_id, code, evidence, notes, kind, name) VALUES (2, 151, 'MANUAL', NULL, 'TOKEN', 'THEN');
INSERT INTO character_code (layer_id, code, evidence, notes, kind) VALUES (2, 152, 'INFERRED', 'Not used by bas2fx70.', 'UNUSED');
INSERT INTO character_code (layer_id, code, evidence, notes, kind) VALUES (2, 153, 'INFERRED', 'Not used by bas2fx70.', 'UNUSED');
INSERT INTO character_code (layer_id, code, evidence, notes, kind) VALUES (2, 154, 'INFERRED', 'Not used by bas2fx70.', 'UNUSED');
INSERT INTO character_code (layer_id, code, evidence, notes, kind) VALUES (2, 155, 'INFERRED', 'Not used by bas2fx70.', 'UNUSED');
INSERT INTO character_code (layer_id, code, evidence, notes, kind) VALUES (2, 156, 'INFERRED', 'Not used by bas2fx70.', 'UNUSED');
INSERT INTO character_code (layer_id, code, evidence, notes, kind) VALUES (2, 157, 'INFERRED', 'Not used by bas2fx70.', 'UNUSED');
INSERT INTO character_code (layer_id, code, evidence, notes, kind) VALUES (2, 158, 'INFERRED', 'Not used by bas2fx70.', 'UNUSED');
INSERT INTO character_code (layer_id, code, evidence, notes, kind) VALUES (2, 159, 'INFERRED', 'Not used by bas2fx70.', 'UNUSED');
INSERT INTO character_code (layer_id, code, evidence, notes, kind, name) VALUES (2, 160, 'MANUAL', NULL, 'TOKEN', 'FOR');
INSERT INTO character_code (layer_id, code, evidence, notes, kind, name) VALUES (2, 161, 'MANUAL', NULL, 'TOKEN', 'NEXT');
INSERT INTO character_code (layer_id, code, evidence, notes, kind, name) VALUES (2, 162, 'MANUAL', NULL, 'TOKEN', 'GOTO');
INSERT INTO character_code (layer_id, code, evidence, notes, kind, name) VALUES (2, 163, 'MANUAL', NULL, 'TOKEN', 'GOSUB');
INSERT INTO character_code (layer_id, code, evidence, notes, kind, name) VALUES (2, 164, 'MANUAL', NULL, 'TOKEN', 'RETURN');
INSERT INTO character_code (layer_id, code, evidence, notes, kind, name) VALUES (2, 165, 'MANUAL', NULL, 'TOKEN', 'IF');
INSERT INTO character_code (layer_id, code, evidence, notes, kind, name) VALUES (2, 166, 'MANUAL', NULL, 'TOKEN', 'PRINT');
INSERT INTO character_code (layer_id, code, evidence, notes, kind, name) VALUES (2, 167, 'MANUAL', NULL, 'TOKEN', 'INPUT');
INSERT INTO character_code (layer_id, code, evidence, notes, kind, name) VALUES (2, 168, 'MANUAL', NULL, 'TOKEN', 'MODE');
INSERT INTO character_code (layer_id, code, evidence, notes, kind, name) VALUES (2, 169, 'MANUAL', NULL, 'TOKEN', 'STOP');
INSERT INTO character_code (layer_id, code, evidence, notes, kind, name) VALUES (2, 170, 'MANUAL', NULL, 'TOKEN', 'END');
INSERT INTO character_code (layer_id, code, evidence, notes, kind) VALUES (2, 171, 'INFERRED', 'Not used by bas2fx70.', 'UNUSED');
INSERT INTO character_code (layer_id, code, evidence, notes, kind) VALUES (2, 172, 'INFERRED', 'Not used by bas2fx70.', 'UNUSED');
INSERT INTO character_code (layer_id, code, evidence, notes, kind) VALUES (2, 173, 'INFERRED', 'Not used by bas2fx70.', 'UNUSED');
INSERT INTO character_code (layer_id, code, evidence, notes, kind) VALUES (2, 174, 'INFERRED', 'Not used by bas2fx70.', 'UNUSED');
INSERT INTO character_code (layer_id, code, evidence, notes, kind) VALUES (2, 175, 'INFERRED', 'Not used by bas2fx70.', 'UNUSED');
INSERT INTO character_code (layer_id, code, evidence, notes, kind, name) VALUES (2, 176, 'MANUAL', NULL, 'TOKEN', 'VAC');
INSERT INTO character_code (layer_id, code, evidence, notes, kind, name) VALUES (2, 177, 'MANUAL', NULL, 'TOKEN', 'SET');
INSERT INTO character_code (layer_id, code, evidence, notes, kind, name) VALUES (2, 178, 'MANUAL', NULL, 'TOKEN', 'PUT');
INSERT INTO character_code (layer_id, code, evidence, notes, kind, name) VALUES (2, 179, 'MANUAL', NULL, 'TOKEN', 'GET');
INSERT INTO character_code (layer_id, code, evidence, notes, kind) VALUES (2, 180, 'INFERRED', 'Not used by bas2fx70.', 'UNUSED');
INSERT INTO character_code (layer_id, code, evidence, notes, kind) VALUES (2, 181, 'INFERRED', 'Not used by bas2fx70.', 'UNUSED');
INSERT INTO character_code (layer_id, code, evidence, notes, kind) VALUES (2, 182, 'INFERRED', 'Not used by bas2fx70.', 'UNUSED');
INSERT INTO character_code (layer_id, code, evidence, notes, kind) VALUES (2, 183, 'INFERRED', 'Not used by bas2fx70.', 'UNUSED');
INSERT INTO character_code (layer_id, code, evidence, notes, kind) VALUES (2, 184, 'INFERRED', 'Not used by bas2fx70.', 'UNUSED');
INSERT INTO character_code (layer_id, code, evidence, notes, kind) VALUES (2, 185, 'INFERRED', 'Not used by bas2fx70.', 'UNUSED');
INSERT INTO character_code (layer_id, code, evidence, notes, kind) VALUES (2, 186, 'INFERRED', 'Not used by bas2fx70.', 'UNUSED');
INSERT INTO character_code (layer_id, code, evidence, notes, kind) VALUES (2, 187, 'INFERRED', 'Not used by bas2fx70.', 'UNUSED');
INSERT INTO character_code (layer_id, code, evidence, notes, kind) VALUES (2, 188, 'INFERRED', 'Not used by bas2fx70.', 'UNUSED');
INSERT INTO character_code (layer_id, code, evidence, notes, kind) VALUES (2, 189, 'INFERRED', 'Not used by bas2fx70.', 'UNUSED');
INSERT INTO character_code (layer_id, code, evidence, notes, kind) VALUES (2, 190, 'INFERRED', 'Not used by bas2fx70.', 'UNUSED');
INSERT INTO character_code (layer_id, code, evidence, notes, kind) VALUES (2, 191, 'INFERRED', 'Not used by bas2fx70.', 'UNUSED');
INSERT INTO character_code (layer_id, code, evidence, notes, kind, name) VALUES (2, 192, 'MANUAL', NULL, 'TOKEN', 'DEFM');
INSERT INTO character_code (layer_id, code, evidence, notes, kind, name) VALUES (2, 193, 'MANUAL', NULL, 'TOKEN', 'SAVE');
INSERT INTO character_code (layer_id, code, evidence, notes, kind, name) VALUES (2, 194, 'MANUAL', NULL, 'TOKEN', 'LOAD');
INSERT INTO character_code (layer_id, code, evidence, notes, kind, name) VALUES (2, 195, 'MANUAL', NULL, 'TOKEN', 'VER');
INSERT INTO character_code (layer_id, code, evidence, notes, kind, name) VALUES (2, 196, 'MANUAL', NULL, 'TOKEN', 'LIST');
INSERT INTO character_code (layer_id, code, evidence, notes, kind, name) VALUES (2, 197, 'MANUAL', NULL, 'TOKEN', 'RUN');
INSERT INTO character_code (layer_id, code, evidence, notes, kind, name) VALUES (2, 198, 'MANUAL', NULL, 'TOKEN', 'CLEAR');
INSERT INTO character_code (layer_id, code, evidence, notes, kind) VALUES (2, 199, 'INFERRED', 'Not used by bas2fx70.', 'UNUSED');
INSERT INTO character_code (layer_id, code, evidence, notes, kind) VALUES (2, 200, 'INFERRED', 'Not used by bas2fx70.', 'UNUSED');
INSERT INTO character_code (layer_id, code, evidence, notes, kind) VALUES (2, 201, 'INFERRED', 'Not used by bas2fx70.', 'UNUSED');
INSERT INTO character_code (layer_id, code, evidence, notes, kind) VALUES (2, 202, 'INFERRED', 'Not used by bas2fx70.', 'UNUSED');
INSERT INTO character_code (layer_id, code, evidence, notes, kind) VALUES (2, 203, 'INFERRED', 'Not used by bas2fx70.', 'UNUSED');
INSERT INTO character_code (layer_id, code, evidence, notes, kind) VALUES (2, 204, 'INFERRED', 'Not used by bas2fx70.', 'UNUSED');
INSERT INTO character_code (layer_id, code, evidence, notes, kind) VALUES (2, 205, 'INFERRED', 'Not used by bas2fx70.', 'UNUSED');
INSERT INTO character_code (layer_id, code, evidence, notes, kind) VALUES (2, 206, 'INFERRED', 'Not used by bas2fx70.', 'UNUSED');
INSERT INTO character_code (layer_id, code, evidence, notes, kind) VALUES (2, 207, 'INFERRED', 'Not used by bas2fx70.', 'UNUSED');
INSERT INTO character_code (layer_id, code, evidence, notes, kind) VALUES (2, 208, 'INFERRED', 'Not used by bas2fx70.', 'UNUSED');
INSERT INTO character_code (layer_id, code, evidence, notes, kind) VALUES (2, 209, 'INFERRED', 'Not used by bas2fx70.', 'UNUSED');
INSERT INTO character_code (layer_id, code, evidence, notes, kind) VALUES (2, 210, 'INFERRED', 'Not used by bas2fx70.', 'UNUSED');
INSERT INTO character_code (layer_id, code, evidence, notes, kind) VALUES (2, 211, 'INFERRED', 'Not used by bas2fx70.', 'UNUSED');
INSERT INTO character_code (layer_id, code, evidence, notes, kind) VALUES (2, 212, 'INFERRED', 'Not used by bas2fx70.', 'UNUSED');
INSERT INTO character_code (layer_id, code, evidence, notes, kind) VALUES (2, 213, 'INFERRED', 'Not used by bas2fx70.', 'UNUSED');
INSERT INTO character_code (layer_id, code, evidence, notes, kind) VALUES (2, 214, 'INFERRED', 'Not used by bas2fx70.', 'UNUSED');
INSERT INTO character_code (layer_id, code, evidence, notes, kind) VALUES (2, 215, 'INFERRED', 'Not used by bas2fx70.', 'UNUSED');
INSERT INTO character_code (layer_id, code, evidence, notes, kind) VALUES (2, 216, 'INFERRED', 'Not used by bas2fx70.', 'UNUSED');
INSERT INTO character_code (layer_id, code, evidence, notes, kind) VALUES (2, 217, 'INFERRED', 'Not used by bas2fx70.', 'UNUSED');
INSERT INTO character_code (layer_id, code, evidence, notes, kind) VALUES (2, 218, 'INFERRED', 'Not used by bas2fx70.', 'UNUSED');
INSERT INTO character_code (layer_id, code, evidence, notes, kind) VALUES (2, 219, 'INFERRED', 'Not used by bas2fx70.', 'UNUSED');
INSERT INTO character_code (layer_id, code, evidence, notes, kind) VALUES (2, 220, 'INFERRED', 'Not used by bas2fx70.', 'UNUSED');
INSERT INTO character_code (layer_id, code, evidence, notes, kind) VALUES (2, 221, 'INFERRED', 'Not used by bas2fx70.', 'UNUSED');
INSERT INTO character_code (layer_id, code, evidence, notes, kind) VALUES (2, 222, 'INFERRED', 'Not used by bas2fx70.', 'UNUSED');
INSERT INTO character_code (layer_id, code, evidence, notes, kind) VALUES (2, 223, 'INFERRED', 'Not used by bas2fx70.', 'UNUSED');
INSERT INTO character_code (layer_id, code, evidence, notes, kind) VALUES (2, 224, 'INFERRED', 'Not used by bas2fx70.', 'UNUSED');
INSERT INTO character_code (layer_id, code, evidence, notes, kind) VALUES (2, 225, 'INFERRED', 'Not used by bas2fx70.', 'UNUSED');
INSERT INTO character_code (layer_id, code, evidence, notes, kind) VALUES (2, 226, 'INFERRED', 'Not used by bas2fx70.', 'UNUSED');
INSERT INTO character_code (layer_id, code, evidence, notes, kind) VALUES (2, 227, 'INFERRED', 'Not used by bas2fx70.', 'UNUSED');
INSERT INTO character_code (layer_id, code, evidence, notes, kind) VALUES (2, 228, 'INFERRED', 'Not used by bas2fx70.', 'UNUSED');
INSERT INTO character_code (layer_id, code, evidence, notes, kind) VALUES (2, 229, 'INFERRED', 'Not used by bas2fx70.', 'UNUSED');
INSERT INTO character_code (layer_id, code, evidence, notes, kind) VALUES (2, 230, 'INFERRED', 'Not used by bas2fx70.', 'UNUSED');
INSERT INTO character_code (layer_id, code, evidence, notes, kind) VALUES (2, 231, 'INFERRED', 'Not used by bas2fx70.', 'UNUSED');
INSERT INTO character_code (layer_id, code, evidence, notes, kind) VALUES (2, 232, 'INFERRED', 'Not used by bas2fx70.', 'UNUSED');
INSERT INTO character_code (layer_id, code, evidence, notes, kind) VALUES (2, 233, 'INFERRED', 'Not used by bas2fx70.', 'UNUSED');
INSERT INTO character_code (layer_id, code, evidence, notes, kind) VALUES (2, 234, 'INFERRED', 'Not used by bas2fx70.', 'UNUSED');
INSERT INTO character_code (layer_id, code, evidence, notes, kind) VALUES (2, 235, 'INFERRED', 'Not used by bas2fx70.', 'UNUSED');
INSERT INTO character_code (layer_id, code, evidence, notes, kind) VALUES (2, 236, 'INFERRED', 'Not used by bas2fx70.', 'UNUSED');
INSERT INTO character_code (layer_id, code, evidence, notes, kind) VALUES (2, 237, 'INFERRED', 'Not used by bas2fx70.', 'UNUSED');
INSERT INTO character_code (layer_id, code, evidence, notes, kind) VALUES (2, 238, 'INFERRED', 'Not used by bas2fx70.', 'UNUSED');
INSERT INTO character_code (layer_id, code, evidence, notes, kind) VALUES (2, 239, 'INFERRED', 'Not used by bas2fx70.', 'UNUSED');
INSERT INTO character_code (layer_id, code, evidence, notes, kind) VALUES (2, 240, 'INFERRED', 'Not used by bas2fx70.', 'UNUSED');
INSERT INTO character_code (layer_id, code, evidence, notes, kind) VALUES (2, 241, 'INFERRED', 'Not used by bas2fx70.', 'UNUSED');
INSERT INTO character_code (layer_id, code, evidence, notes, kind) VALUES (2, 242, 'INFERRED', 'Not used by bas2fx70.', 'UNUSED');
INSERT INTO character_code (layer_id, code, evidence, notes, kind) VALUES (2, 243, 'INFERRED', 'Not used by bas2fx70.', 'UNUSED');
INSERT INTO character_code (layer_id, code, evidence, notes, kind) VALUES (2, 244, 'INFERRED', 'Not used by bas2fx70.', 'UNUSED');
INSERT INTO character_code (layer_id, code, evidence, notes, kind) VALUES (2, 245, 'INFERRED', 'Not used by bas2fx70.', 'UNUSED');
INSERT INTO character_code (layer_id, code, evidence, notes, kind) VALUES (2, 246, 'INFERRED', 'Not used by bas2fx70.', 'UNUSED');
INSERT INTO character_code (layer_id, code, evidence, notes, kind) VALUES (2, 247, 'INFERRED', 'Not used by bas2fx70.', 'UNUSED');
INSERT INTO character_code (layer_id, code, evidence, notes, kind) VALUES (2, 248, 'INFERRED', 'Not used by bas2fx70.', 'UNUSED');
INSERT INTO character_code (layer_id, code, evidence, notes, kind) VALUES (2, 249, 'INFERRED', 'Not used by bas2fx70.', 'UNUSED');
INSERT INTO character_code (layer_id, code, evidence, notes, kind) VALUES (2, 250, 'INFERRED', 'Not used by bas2fx70.', 'UNUSED');
INSERT INTO character_code (layer_id, code, evidence, notes, kind) VALUES (2, 251, 'INFERRED', 'Not used by bas2fx70.', 'UNUSED');
INSERT INTO character_code (layer_id, code, evidence, notes, kind) VALUES (2, 252, 'INFERRED', 'Not used by bas2fx70.', 'UNUSED');
INSERT INTO character_code (layer_id, code, evidence, notes, kind) VALUES (2, 253, 'INFERRED', 'Not used by bas2fx70.', 'UNUSED');
INSERT INTO character_code (layer_id, code, evidence, notes, kind, name, action) VALUES (2, 254, 'MANUAL', 'The colon of a multistatement; the printable colon is $5F.', 'CONTROL', 'Statement separator', 'Separates two statements on a line');
INSERT INTO character_code (layer_id, code, evidence, notes, kind, name, action) VALUES (2, 255, 'MANUAL', NULL, 'CONTROL', 'End of line', 'Ends a program line');

INSERT INTO memory_pointer (layer_id, area, name, kind, fixed_value, points_to, evidence) VALUES (2, 'PROGRAM', 'PROGRAM_START', 'START', 544, 'Start of the area of the programs P0-P9.', 'INFERRED');
INSERT INTO memory_pointer (layer_id, area, name, kind, fixed_value, points_to, evidence) VALUES (2, 'PROGRAM', 'PROGRAM_END', 'END', 3679, 'Last nibble of the program area; the memories expanded with DEFM take room from this end.', 'INFERRED');
INSERT INTO memory_pointer (layer_id, area, name, kind, fixed_value, points_to, evidence) VALUES (2, 'VARIABLES', 'STRING_START', 'START', 480, 'Start of the exclusive string variable $ (up to $021F).', 'INFERRED');
INSERT INTO memory_pointer (layer_id, area, name, kind, fixed_value, points_to, evidence) VALUES (2, 'VARIABLES', 'STRING_END', 'END', 543, 'Last nibble of $.', 'INFERRED');
INSERT INTO memory_pointer (layer_id, area, name, kind, fixed_value, points_to, evidence) VALUES (2, 'VARIABLES', 'MEMORY_Z', 'OTHER', 3680, 'Memory Z; the memories A-Z are 16 nibbles each and go down from A at $0FF0.', 'INFERRED');
INSERT INTO memory_pointer (layer_id, area, name, kind, fixed_value, points_to, evidence) VALUES (2, 'VARIABLES', 'MEMORY_A', 'START', 4080, 'Memory A, at the end of the RAM.', 'INFERRED');
INSERT INTO memory_pointer (layer_id, area, name, kind, fixed_value, points_to, evidence) VALUES (2, 'OTHER', 'BUFFER', 'START', 0, 'General purpose buffer, 256 nibbles ($0000-$00FF); a tape segment of up to 63 bytes is loaded into the first 64 bytes.', 'INFERRED');
INSERT INTO memory_pointer (layer_id, area, name, kind, fixed_value, points_to, evidence) VALUES (2, 'OTHER', 'ANS', 'OTHER', 256, 'Variable ANS (the last result), 16 nibbles ($0100-$010F).', 'INFERRED');
INSERT INTO memory_pointer (layer_id, area, name, kind, fixed_value, points_to, evidence) VALUES (2, 'OTHER', 'RAN_SEED', 'OTHER', 272, 'Seed of RAN#, 16 nibbles ($0110-$011F); initial value 0.43429448190.', 'INFERRED');
INSERT INTO memory_pointer (layer_id, area, name, kind, fixed_value, points_to, evidence) VALUES (2, 'OTHER', 'MID_POSITION', 'OTHER', 288, '16 nibbles ($0120-$012F): the character position selected by the MID( function.', 'INFERRED');
INSERT INTO memory_pointer (layer_id, area, name, kind, fixed_value, points_to, evidence) VALUES (2, 'OTHER', 'PRINTER_DATA', 'OTHER', 306, '2 nibbles ($0132-$0133): the data sent to the printer (source [4]).', 'INFERRED');
INSERT INTO memory_area (layer_id, area, prologue, epilogue, notes, evidence) VALUES (2, 'PROGRAM', '', '$E0 after each program area (assumed from the SAVE A files)', 'The programs P0-P9 occupy $0220-$0E5F (3136 nibbles = 1568 steps). Memories expanded with DEFM take their room from the end of this area, 8 steps each.', 'INFERRED');
INSERT INTO memory_area (layer_id, area, prologue, epilogue, notes, evidence) VALUES (2, 'VARIABLES', '', '', 'The memories occupy the end of the RAM, 16 nibbles each, going down: A at $0FF0, B at $0FE0, ..., Z at $0E60, then the expanded memories. The exclusive $ is apart, at $01E0-$021F.', 'INFERRED');
INSERT INTO program_layout_field (layer_id, position, name, offset, size, byte_order, description, evidence) VALUES (2, 1, 'Line number', 0, 2, 'LITTLE', 'Binary-coded decimal, lower two digits first: line 1234 is the bytes `$34 $12`, i.e. the nibbles 4 3 2 1 in memory.', 'MANUAL');
INSERT INTO program_layout_field (layer_id, position, name, offset, size, byte_order, description, evidence) VALUES (2, 2, 'Line text', 2, NULL, NULL, 'Tokens ($80-$C6) and character codes ($00-$7F). Numbers are written as characters (digits $10-$19, point $1A, exponent $1F or $1E for a negative one); the colon between two statements is $FE (inside quotes the colon is the character $5F). Spaces outside quotes are not stored.', 'MANUAL');
INSERT INTO program_layout_field (layer_id, position, name, offset, size, byte_order, description, evidence) VALUES (2, 3, 'End of line', NULL, 1, NULL, '$FF, written when [[EXE]] stores the line.', 'MANUAL');
INSERT INTO table_status (table_kind_id, layer_id, status, notes) SELECT id, 2, 'PARTIAL', 'From bas2fx70 [5] and the image of the glyphs [6]: the code of a character is the position of its glyph. $00-$7F characters, $80-$C6 tokens, $FE and $FF control codes. Codes with a blank glyph, and the @ and \ of bas2fx70, to be checked.' FROM table_kind WHERE code = 'CHARACTER_CODES';
INSERT INTO table_status (table_kind_id, layer_id, status, notes) SELECT id, 2, 'NOT_APPLICABLE', 'The printer and the tape recorder are not addressed by a name or number: MODE 7 and 8 switch the printer on and off, and SAVE, LOAD, VER, PUT and GET use the tape recorder.' FROM table_kind WHERE code = 'DEVICE_CODES';
INSERT INTO table_status (table_kind_id, layer_id, status, notes) SELECT id, 2, 'TO_DO', 'KEY gives the character of the key pressed; whether keys have codes is not known.' FROM table_kind WHERE code = 'KEYBOARD_CODES';
INSERT INTO table_status (table_kind_id, layer_id, status, notes) SELECT id, 2, 'COMPLETE', 'Shown as {{ERRn Pa-l}}: n = error code, a = program area, l = line number (in manual calculation only {{ERRn}}). There is no error 8.' FROM table_kind WHERE code = 'ERRORS';
INSERT INTO table_status (table_kind_id, layer_id, status, notes) SELECT id, 2, 'PARTIAL', 'From p. 10: functions, power, multiplication and division, addition and subtraction; left to right at the same level (the manual''s example `2+3*SIN(17+13)↑2` = 2.75 puts the function before the power). The change of sign is placed before the power as in the PokecomGO2 simulator, where `-2↑2` = 4. [9] Not tested on the real machine.' FROM table_kind WHERE code = 'OPERATOR_PRECEDENCE';
INSERT INTO table_status (table_kind_id, layer_id, status, notes) SELECT id, 2, 'COMPLETE', 'From source [7]. The RAM has 4-bit words, so the fields are given in nibbles. Each memory takes 16 nibbles (8 steps). Memory map of the FX-700P: $0000-$00FF buffers, $0100 ANS, $0110 seed of RAN#, $0120 position for MID, $0140-$01BF FOR stack (4 entries), $01C0-$01DF GOSUB stack (8 entries), $01E0-$021F $, $0220-$0E5F programs, $0E60-$0FFF memories Z to A.' FROM table_kind WHERE code = 'VARIABLE_LAYOUT';
INSERT INTO table_status (table_kind_id, layer_id, status, notes) SELECT id, 2, 'COMPLETE', 'From source [7], confirmed by bas2fx70 [5] and by the step counts of p. 22. The end of each program area ($E0) is assumed.' FROM table_kind WHERE code = 'PROGRAM_LAYOUT';
INSERT INTO table_status (table_kind_id, layer_id, status, notes) SELECT id, 2, 'NOT_APPLICABLE', 'The command list has no sound command.' FROM table_kind WHERE code = 'MUSICAL_NOTES';
INSERT INTO table_status (table_kind_id, layer_id, status, notes) SELECT id, 2, 'COMPLETE', 'FOR and GOSUB only, from the table layouts of source [7]. The order of the fields in the FOR entry and the details of how NEXT finds its entry are not stated.' FROM table_kind WHERE code = 'CONTROL_STRUCTURES';
INSERT INTO table_status (table_kind_id, machine_id, status, notes) SELECT id, 2, 'COMPLETE', '128 glyphs of 5x7 dots for the codes 0-127, from the image [6]; 14 of them are blank.' FROM table_kind WHERE code = 'GLYPHS';
INSERT INTO table_status (table_kind_id, machine_id, status, notes) SELECT id, 2, 'PARTIAL', 'Assumed: the display shows for each code 0-127 the glyph with the same number.' FROM table_kind WHERE code = 'SCREEN_CODES';
INSERT INTO table_status (table_kind_id, machine_id, status, notes) SELECT id, 2, 'NOT_APPLICABLE', 'Monochrome LCD.' FROM table_kind WHERE code = 'COLORS';
INSERT INTO table_status (table_kind_id, machine_id, status, notes) SELECT id, 2, 'NOT_APPLICABLE', 'No monitor: the machine runs BASIC only.' FROM table_kind WHERE code = 'FIRMWARE_COMMANDS';
INSERT INTO table_status (table_kind_id, machine_id, status, notes) SELECT id, 100002, 'COMPLETE', '128 glyphs of 5x7 dots for the codes 0-127, from the image [6]; 14 of them are blank.' FROM table_kind WHERE code = 'GLYPHS';
INSERT INTO table_status (table_kind_id, machine_id, status, notes) SELECT id, 100002, 'PARTIAL', 'Assumed: the display shows for each code 0-127 the glyph with the same number.' FROM table_kind WHERE code = 'SCREEN_CODES';
INSERT INTO table_status (table_kind_id, machine_id, status, notes) SELECT id, 100002, 'NOT_APPLICABLE', 'Monochrome LCD.' FROM table_kind WHERE code = 'COLORS';
INSERT INTO table_status (table_kind_id, machine_id, status, notes) SELECT id, 100002, 'NOT_APPLICABLE', 'No monitor: the machine runs BASIC only.' FROM table_kind WHERE code = 'FIRMWARE_COMMANDS';
INSERT INTO table_status (table_kind_id, machine_id, status, notes) SELECT id, 100003, 'COMPLETE', '128 glyphs of 5x7 dots for the codes 0-127, from the image [6]; 14 of them are blank.' FROM table_kind WHERE code = 'GLYPHS';
INSERT INTO table_status (table_kind_id, machine_id, status, notes) SELECT id, 100003, 'PARTIAL', 'Assumed: the display shows for each code 0-127 the glyph with the same number.' FROM table_kind WHERE code = 'SCREEN_CODES';
INSERT INTO table_status (table_kind_id, machine_id, status, notes) SELECT id, 100003, 'NOT_APPLICABLE', 'Monochrome LCD.' FROM table_kind WHERE code = 'COLORS';
INSERT INTO table_status (table_kind_id, machine_id, status, notes) SELECT id, 100003, 'NOT_APPLICABLE', 'No monitor: the machine runs BASIC only.' FROM table_kind WHERE code = 'FIRMWARE_COMMANDS';

INSERT INTO source (id, title, author, publisher, year, kind, url, notes) VALUES (100001, 'FX-700P Instruction Manual', NULL, 'Casio', NULL, 'MANUAL', NULL, 'Scanned English manual, 72 pages; the pages cited are the printed ones.');
INSERT INTO source (id, title, author, publisher, year, kind, url, notes) VALUES (100002, 'FX-730P Owner''s Manual, 4-8 Using a PB-100 Program', NULL, 'Casio', NULL, 'MANUAL', 'https://www.manualslib.com/manual/1058309/Casio-Fx-730p.html?page=93', 'Differences between the PB-100/FX-700P BASIC and the FX-730P one.');
INSERT INTO source (id, title, author, publisher, year, kind, url, notes) VALUES (100003, 'Casio utilities', 'Marcus von Cube', NULL, NULL, 'WEB', 'https://www.mvcsys.de/doc/casioutil.html', 'The FX-700P does not understand REM; the internal encoding is not ASCII.');
INSERT INTO source (id, title, author, publisher, year, kind, url, notes) VALUES (100004, 'Casio FX-700P - hardware', 'Piotr Piatek', NULL, NULL, 'WEB', 'https://calculators.pdp-11.ru/hardware.htm', 'Microprocessor and RAM chips.');
INSERT INTO source (id, title, author, publisher, year, kind, url, notes) VALUES (100005, 'bas2fx70.c', 'Piotr Piatek', NULL, NULL, 'WEB', 'https://mk.bs0dd.net/piotr433/programs.htm', 'C source of a converter from ASCII BASIC to the FX-700P tape image: keyword tokens, table from ASCII to the Casio character codes, format of a program line and of the tape file.');
INSERT INTO source (id, title, author, publisher, year, kind, url, notes) VALUES (100006, 'FX-700P character set (image)', NULL, NULL, NULL, 'WEB', NULL, 'The 128 glyphs, 5x7 pixels, in a 16x8 grid for the codes 0-127 (data/sources/fx700p/fx700p_charset.png).');
INSERT INTO source (id, title, author, publisher, year, kind, url, notes) VALUES (100007, 'Casio FX-700P - data formats', 'Piotr Piatek', NULL, NULL, 'WEB', 'https://mk.bs0dd.net/piotr433/formats.htm', 'Memory map, numeric and string variables, program lines, FOR and GOSUB stacks, tape file formats.');
INSERT INTO source (id, title, author, publisher, year, kind, url, notes) VALUES (100008, 'Model PC-4 Pocket Computer Programming Guide', NULL, 'Tandy / Radio Shack', NULL, 'MANUAL', 'https://archive.org/details/Model_PC-4_Pocket_Computer_Programming_Guide_19xx_Tandy', 'Tutorial for the TRS-80 PC-4 (the same BASIC; local copy data/sources/fx700p/Model_PC-4_Pocket_Computer_Programming_Guide_19xx_Tandy_text.pdf, 200 pages). Uses character arrays: K$(0) to K$(9) are the memories K to T.');
INSERT INTO source (id, title, author, publisher, year, kind, url, notes) VALUES (100009, 'PokecomGO2 (pokecom2)', 'digihori (Horiuchi)', NULL, NULL, 'WEB', 'https://github.com/digihori/pokecom2', 'Android PB-100 simulator: the BASIC is rewritten in Java (SBasic.java), the ROM is not used. Its results show what its author implemented, not what the machine does: the FOR stack has no limit, NEXT without FOR and RETURN without GOSUB give error 2, commands it does not run in a program (LIST, DEFM, VER, LOAD, SAVE, RUN) are skipped, CLEAR in a program works like VAC, READ/DATA/RESTORE/ON/BEEP/LET are added.');
INSERT INTO source (id, title, author, publisher, year, kind, url, notes) VALUES (100010, 'digihori - PB-100 (PokecomGO2 and tape tools)', 'digihori (Horiuchi)', NULL, NULL, 'WEB', 'https://digihori.jimdofree.com/index/pb100/', 'Page of the PokecomGO2 author. It calls the program a PB-100 simulator, not a true emulator. It describes how the simulator handles special characters (PB-SIM escape codes such as \LE, \NE, \GE, \PI), the READ-DATA limit it raised from 64 to 512 items, source files with [P0] sections, and the LOAD A sound data it produces (WAV 22,050 Hz, 8 bit, mono). It offers a Perl script, pbsavea.pl, that converts a .bas text file into a WAV file for a real PB-100, and modified bas730.c and list730.c from the CASsette IO Utilities (source [3]). These are the simulator author''s own conventions, not facts about the real machine.');
INSERT INTO source (id, title, author, publisher, year, kind, url, notes) VALUES (100011, 'BASIC Comparison Sheet', 'Marcus von Cube', NULL, NULL, 'WEB', 'http://www.mvcsys.de/doc/basic-compare.html', 'Table comparing the BASIC of Casio, Sharp, HP and other pocket computers (last history entry 2012; local copy data/sources/fx700p/basic-compare.ods). The column of the PB-100, PB-300, FX-700P and FX-710P is a secondary source: it was read against the generator on 2026-12-06 and agrees with it; it adds that FOR I=1 TO 2 STEP -1 runs the body once and leaves I=0, that rounding to d decimals is RND(x,-d-1), that character arrays A$(...) exist and that the printer is an FA-3 with an FP-12S (the manual, p. 64, names no model). It is not a test on the machine.');
INSERT INTO source (id, title, author, publisher, year, kind, url, notes) VALUES (100012, 'Casio PB-100 Instruction Manual', 'Casio', 'Casio', NULL, 'MANUAL', 'https://www.manualslib.com/manual/3495998/Casio-Pb-100.html', '67 pages (local copy data/sources/fx700p/Casio-PB-100-Instruction-Manual.pdf, text layer). 544 steps and 26 memories, expandable to 94 (222 with the OR-1 RAM pack, 1,568 steps; the specifications page reads 1,668 in the text layer); cassette interface FA-3; "an exclusive mini printer" with no model named (year not stated).');
INSERT INTO source (id, title, author, publisher, year, kind, url, notes) VALUES (100013, 'TRS-80 PC-4 Owner''s Manual (Cat. No. 26-3650A)', 'Tandy / Radio Shack', 'Tandy / Radio Shack', NULL, 'MANUAL', NULL, 'Local copy data/sources/fx700p/PC-4_Owners_Manual_19xx_Tandy_text.pdf (72 pages, text layer). The PB-100 manual under the Radio Shack name: Shift In and Shift Out modes, numeric arrays only, RAM Expansion Pack Cat. No. 26-3653A, "exclusive mini printer" with no model named. The character arrays K$(0)-K$(9) are not in it (see source [8]) (year not stated).');
INSERT INTO source (id, title, author, publisher, year, kind, url, notes) VALUES (100014, 'TRS-80 PC-4 Computer and Cassette Service Manual', NULL, 'Tandy / Radio Shack', NULL, 'MANUAL', NULL, 'Local copy data/sources/fx700p/PC-4_Computer_and_Cassette_Service_Manual_19xx_Tandy_text.pdf (34 pages). CPU HD61913 (100,864 bits of ROM, 400 kHz clock), RAM HD61914 of 1 K byte each, memory map: system $000-$21F, user area $220-$7FF (RAM 1) and $800-$FFF (RAM 2, optional pack); 544 steps, 1,568 with the pack.');
INSERT INTO source (id, title, author, publisher, year, kind, url, notes) VALUES (100015, 'TRS-80 PC-4 Cassette Interface Owner''s Manual (Cat. No. 26-3651)', 'Tandy / Radio Shack', 'Tandy / Radio Shack', NULL, 'MANUAL', NULL, 'Local copy data/sources/fx700p/PC-4_Cassette_Interface_Owners_Manual_19xx_Tandy_text.pdf (24 pages). The cassette interface sold with the PC-4 (year not stated).');

INSERT INTO data_type (id, layer_id, code, name, suffix, type_class_id, minimum, maximum, bytes, notes, standard_type_id, point_kind, is_bcd, mantissa_digits, is_signed, signed_evidence) VALUES (100001, 2, 'REAL', 'Real number', NULL, 3, -9.999999999e+99, 9.999999999e+99, NULL, 'Absolute values from 1E-99 to 9.999999999E99, and 0; calculations use 12 mantissa digits [1], stored as 12 decimal digits [7]; the display has 10 mantissa positions, minus sign included (8 with an exponent) [1]. Below 1E-99 the result becomes 0; above the range: error 3. A memory takes the place of 8 program steps. In a program a number is stored as its characters; the exponent is a character of its own: ᴇ (code $1F), or ᴇ- ($1E) for a negative exponent [5].', 6, 'FLOATING', 1, 12, 1, 'MANUAL');
INSERT INTO data_type (id, layer_id, code, name, suffix, type_class_id, minimum, maximum, bytes, notes, standard_type_id) VALUES (100002, 2, 'STRING', 'Character string', '$', 4, NULL, NULL, NULL, 'Up to 7 characters in a character variable (A$-Z$), up to 30 in the exclusive character variable $. Only joining (+) and comparison are possible.', 8);

INSERT INTO variable_kind (id, layer_id, code, name, data_type_id, dimensions, name_rule, name_pattern, max_name_length, significant_chars, examples, notes, role) VALUES (100001, 2, 'NUMERIC', 'Numeric variable', 100001, 0, 'one letter', '^[A-Z]$', 1, 0, 'A, Z', 'The 26 memories A-Z. A memory holds either a number or a string: the same letter cannot be used as numeric and character variable at the same time (error 6).', 'GENERAL');
INSERT INTO variable_kind (id, layer_id, code, name, data_type_id, dimensions, name_rule, name_pattern, max_name_length, significant_chars, examples, notes, role) VALUES (100002, 2, 'STRING', 'Character variable', 100002, 0, 'one letter followed by $', '^[A-Z]\$$', 1, 0, 'A$, X$', 'Up to 7 characters. Uses the memory of the numeric variable with the same letter.', 'GENERAL');
INSERT INTO variable_kind (id, layer_id, code, name, data_type_id, dimensions, name_rule, name_pattern, max_name_length, significant_chars, examples, notes, role) VALUES (100003, 2, 'EXCLUSIVE_STRING', 'Exclusive character variable', 100002, 0, 'the sign $ alone', '^\$$', NULL, NULL, '$', 'Up to 30 characters, in a special memory not counted by DEFM. MID works on it only.', 'OTHER');
INSERT INTO variable_kind (id, layer_id, code, name, data_type_id, dimensions, name_rule, name_pattern, max_name_length, significant_chars, examples, notes, role) VALUES (100004, 2, 'NUMERIC_ARRAY', 'Numeric array', 100001, 1, 'one letter followed by a subscript in parentheses', '^[A-Z]$', 1, 0, 'A(5), Z(10)', 'There is no DIM: an array is a view of the memories. A(0) = A, A(1) = B, ..., A(25) = Z; in general the element X(i) is the memory i places after X, so B(24) = Z and Z(1) is the first expanded memory (A(221) = Z(196) with all 222 memories). Expand the memories with DEFM before using elements beyond Z.', 'GENERAL');
INSERT INTO variable_kind (id, layer_id, code, name, data_type_id, dimensions, name_rule, name_pattern, max_name_length, significant_chars, examples, notes, role) VALUES (100005, 2, 'STRING_ARRAY', 'Character array', 100002, 1, 'one letter followed by $ and a subscript in parentheses', '^[A-Z]\$$', 1, 0, 'A$(5), K$(9)', 'Like the numeric array, a view of the memories: A$(0) = A$, A$(1) = B$, ...; an element uses the memory of the numeric element with the same letter and subscript, and holds up to 7 characters. Source [8] (PC-4 guide): `K$(0)` to `K$(9)` are the memories K to T, so they cannot be used together with K(0)-K(9). The FX-700P manual shows numeric arrays only: not tested.', 'GENERAL');
INSERT INTO variable_layout_field (variable_kind_id, position, name, offset, size, description, evidence) VALUES (100001, 1, 'Exponent', 0, 1, 'Nibbles 0-1: the last two digits of the exponent plus 100, units first (exponent 2 → 102 → nibbles 2, 0).', 'MANUAL');
INSERT INTO variable_layout_field (variable_kind_id, position, name, offset, size, description, evidence) VALUES (100001, 2, 'Sign and first exponent digit', NULL, NULL, 'Nibble 2: the first digit of the exponent plus 100, plus 5 if the mantissa is negative: 0 = positive mantissa and negative exponent, 1 = positive and positive, 5 = negative and negative, 6 = negative and positive.', 'MANUAL');
INSERT INTO variable_layout_field (variable_kind_id, position, name, offset, size, description, evidence) VALUES (100001, 3, 'Mantissa', NULL, NULL, 'Nibbles 3-14: the 12 digits of the mantissa (1.00000000000 to 9.99999999999), last digit first.', 'MANUAL');
INSERT INTO variable_layout_field (variable_kind_id, position, name, offset, size, description, evidence) VALUES (100001, 4, 'Type', NULL, NULL, 'Nibble 15: 0 for a number. Zero is stored as 8 bytes $00 (also the empty string).', 'MANUAL');
INSERT INTO variable_layout_field (variable_kind_id, position, name, offset, size, description, evidence) VALUES (100004, 1, 'Exponent', 0, 1, 'Nibbles 0-1: the last two digits of the exponent plus 100, units first (exponent 2 → 102 → nibbles 2, 0).', 'MANUAL');
INSERT INTO variable_layout_field (variable_kind_id, position, name, offset, size, description, evidence) VALUES (100004, 2, 'Sign and first exponent digit', NULL, NULL, 'Nibble 2: the first digit of the exponent plus 100, plus 5 if the mantissa is negative: 0 = positive mantissa and negative exponent, 1 = positive and positive, 5 = negative and negative, 6 = negative and positive.', 'MANUAL');
INSERT INTO variable_layout_field (variable_kind_id, position, name, offset, size, description, evidence) VALUES (100004, 3, 'Mantissa', NULL, NULL, 'Nibbles 3-14: the 12 digits of the mantissa (1.00000000000 to 9.99999999999), last digit first.', 'MANUAL');
INSERT INTO variable_layout_field (variable_kind_id, position, name, offset, size, description, evidence) VALUES (100004, 4, 'Type', NULL, NULL, 'Nibble 15: 0 for a number. Zero is stored as 8 bytes $00 (also the empty string).', 'MANUAL');
INSERT INTO variable_layout_field (variable_kind_id, position, name, offset, size, description, evidence) VALUES (100002, 1, 'Characters', 0, 7, 'Nibbles 0-13: up to 7 character codes, each low nibble first; unused places $00.', 'MANUAL');
INSERT INTO variable_layout_field (variable_kind_id, position, name, offset, size, description, evidence) VALUES (100002, 2, 'Separator', NULL, NULL, 'Nibble 14: 0.', 'MANUAL');
INSERT INTO variable_layout_field (variable_kind_id, position, name, offset, size, description, evidence) VALUES (100002, 3, 'Length', NULL, NULL, 'Nibble 15: number of characters, 1-7. Not being 0, it tells a string from a number.', 'MANUAL');
INSERT INTO variable_layout_field (variable_kind_id, position, name, offset, size, description, evidence) VALUES (100005, 1, 'Characters', 0, 7, 'Nibbles 0-13: up to 7 character codes, each low nibble first; unused places $00.', 'MANUAL');
INSERT INTO variable_layout_field (variable_kind_id, position, name, offset, size, description, evidence) VALUES (100005, 2, 'Separator', NULL, NULL, 'Nibble 14: 0.', 'MANUAL');
INSERT INTO variable_layout_field (variable_kind_id, position, name, offset, size, description, evidence) VALUES (100005, 3, 'Length', NULL, NULL, 'Nibble 15: number of characters, 1-7. Not being 0, it tells a string from a number.', 'MANUAL');
INSERT INTO variable_layout_field (variable_kind_id, position, name, offset, size, description, evidence) VALUES (100003, 1, 'Length', 0, 1, 'Number of characters, 0-30.', 'MANUAL');
INSERT INTO variable_layout_field (variable_kind_id, position, name, offset, size, description, evidence) VALUES (100003, 2, 'Characters', 1, NULL, 'The character codes.', 'MANUAL');
INSERT INTO variable_layout_field (variable_kind_id, position, name, offset, size, description, evidence) VALUES (100003, 3, 'End', NULL, 1, '$FF.', 'MANUAL');

INSERT INTO parameter_kind (id, layer_id, code, name, nature, type_class_id, variable_kind_id, notes) VALUES (100001, 2, 'NUM_LITERAL', 'Numeric literal', 'LITERAL', 1, NULL, NULL);
INSERT INTO parameter_kind (id, layer_id, code, name, nature, type_class_id, variable_kind_id, notes) VALUES (100002, 2, 'STR_LITERAL', 'String literal', 'LITERAL', 4, NULL, 'Enclosed in quotes.');
INSERT INTO parameter_kind (id, layer_id, code, name, nature, type_class_id, variable_kind_id, notes) VALUES (100003, 2, 'NUM_EXPR', 'Numeric expression', 'EXPRESSION', 1, NULL, NULL);
INSERT INTO parameter_kind (id, layer_id, code, name, nature, type_class_id, variable_kind_id, notes) VALUES (100004, 2, 'STR_EXPR', 'Character expression', 'EXPRESSION', 4, NULL, 'String literal, character variable, character array element, $, MID or KEY, or a sum of them.');
INSERT INTO parameter_kind (id, layer_id, code, name, nature, type_class_id, variable_kind_id, notes) VALUES (100005, 2, 'NUM_VAR', 'Numeric variable', 'VARIABLE', NULL, 100001, NULL);
INSERT INTO parameter_kind (id, layer_id, code, name, nature, type_class_id, variable_kind_id, notes) VALUES (100006, 2, 'STR_VAR', 'Character variable', 'VARIABLE', NULL, 100002, 'A$-Z$ or the exclusive $.');
INSERT INTO parameter_kind (id, layer_id, code, name, nature, type_class_id, variable_kind_id, notes) VALUES (100007, 2, 'ARRAY_ELEMENT', 'Array element', 'ARRAY_ELEMENT', NULL, 100004, 'E.g. A(5).');
INSERT INTO parameter_kind (id, layer_id, code, name, nature, type_class_id, variable_kind_id, notes) VALUES (100011, 2, 'STR_ARRAY_ELEMENT', 'Character array element', 'ARRAY_ELEMENT', NULL, 100005, 'E.g. K$(3). Source [8] (PDF pages 125-138: K$(0)-K$(9) are the memories K-T, A(0)-A(9) are A-J); a PC-4 guide, not tested on the FX-700P.');
INSERT INTO parameter_kind (id, layer_id, code, name, nature, type_class_id, variable_kind_id, notes) VALUES (100008, 2, 'ANY_VAR', 'Any variable', 'VARIABLE', NULL, NULL, 'Numeric or character variable, $ or array element (numeric or character).');
INSERT INTO parameter_kind (id, layer_id, code, name, nature, type_class_id, variable_kind_id, notes) VALUES (100009, 2, 'CONDITION', 'Comparison', 'CONDITION', 1, NULL, 'Two numeric expressions, or two character expressions, joined by = ≠ > ≥ < ≤. Strings are compared by their character codes; numbers and strings cannot be compared.');
INSERT INTO parameter_kind (id, layer_id, code, name, nature, type_class_id, variable_kind_id, notes) VALUES (100010, 2, 'STATEMENT', 'Statement', 'STATEMENT', NULL, NULL, NULL);
INSERT INTO parameter_kind (id, layer_id, code, name, nature, type_class_id, variable_kind_id, notes) VALUES (100012, 2, 'PROGRAM_AREA', 'Program area', 'PROGRAM_AREA', NULL, NULL, 'The digit 0-9 of a program area P0-P9, written after #.');

INSERT INTO control_structure (layer_id, kind_id, storage, location, frame_size, depth_limit, max_depth, overflow_error, underflow_error, variable_kind_id, description, evidence) SELECT 2, id, 'FIXED_TABLE', '$0140-$01BF (128 nibbles).', 32, 'FIXED', 4, 'NESTING', 'NESTING', NULL, 'A table of 4 entries of 32 nibbles, with no stack pointer: FOR scans the table for the first free entry (status F) and fills it; the entry is marked free again when the loop ends. Sizes are in nibbles.', 'INFERRED' FROM control_structure_kind WHERE code = 'FOR';
INSERT INTO control_structure_field (control_structure_id, position, name, offset, size, byte_order, description, evidence) SELECT cs.id, 1, 'TO value', 0, 13, NULL, 'The limit, in the format of a number: 2 nibbles last two exponent digits, 1 nibble first exponent digit and sign, 10 nibbles mantissa.', 'INFERRED' FROM control_structure cs JOIN control_structure_kind sk ON sk.id = cs.kind_id WHERE cs.layer_id = 2 AND sk.code = 'FOR';
INSERT INTO control_structure_field (control_structure_id, position, name, offset, size, byte_order, description, evidence) SELECT cs.id, 2, 'Control variable', 13, 2, NULL, 'Index of the memory: 00 = A, 10 = B, and so on.', 'INFERRED' FROM control_structure cs JOIN control_structure_kind sk ON sk.id = cs.kind_id WHERE cs.layer_id = 2 AND sk.code = 'FOR';
INSERT INTO control_structure_field (control_structure_id, position, name, offset, size, byte_order, description, evidence) SELECT cs.id, 3, 'Status', 15, 1, NULL, 'F = free, 2 = occupied.', 'INFERRED' FROM control_structure cs JOIN control_structure_kind sk ON sk.id = cs.kind_id WHERE cs.layer_id = 2 AND sk.code = 'FOR';
INSERT INTO control_structure_field (control_structure_id, position, name, offset, size, byte_order, description, evidence) SELECT cs.id, 4, 'STEP value', 16, 13, NULL, 'The step, in the same format as the TO value.', 'INFERRED' FROM control_structure cs JOIN control_structure_kind sk ON sk.id = cs.kind_id WHERE cs.layer_id = 2 AND sk.code = 'FOR';
INSERT INTO control_structure_field (control_structure_id, position, name, offset, size, byte_order, description, evidence) SELECT cs.id, 5, 'Resume address', 29, 3, NULL, 'Address of the first character after the FOR statement, where NEXT resumes the loop.', 'INFERRED' FROM control_structure cs JOIN control_structure_kind sk ON sk.id = cs.kind_id WHERE cs.layer_id = 2 AND sk.code = 'FOR';
INSERT INTO control_structure (layer_id, kind_id, storage, location, frame_size, depth_limit, max_depth, overflow_error, underflow_error, variable_kind_id, description, evidence) SELECT 2, id, 'FIXED_TABLE', '$01C0-$01DF (32 nibbles).', 4, 'FIXED', 8, 'NESTING', 'NESTING', NULL, 'A table of 8 entries of 4 nibbles, with no stack pointer like the FOR table. RETURN frees the top entry by marking it F. Sizes are in nibbles.', 'INFERRED' FROM control_structure_kind WHERE code = 'GOSUB';
INSERT INTO control_structure_field (control_structure_id, position, name, offset, size, byte_order, description, evidence) SELECT cs.id, 1, 'Return address', 0, 3, NULL, 'Address of the first character after the GOSUB statement.', 'INFERRED' FROM control_structure cs JOIN control_structure_kind sk ON sk.id = cs.kind_id WHERE cs.layer_id = 2 AND sk.code = 'GOSUB';
INSERT INTO control_structure_field (control_structure_id, position, name, offset, size, byte_order, description, evidence) SELECT cs.id, 2, 'Status', 3, 1, NULL, 'F = free, 3 = occupied.', 'INFERRED' FROM control_structure cs JOIN control_structure_kind sk ON sk.id = cs.kind_id WHERE cs.layer_id = 2 AND sk.code = 'GOSUB';
INSERT INTO feature (layer_id, feature_kind_id, value, verified, notes) SELECT 2, id, '1-9999', 0, 'A line with the same number as an existing one replaces it.' FROM feature_kind WHERE code = 'LINE_NUMBERS';
INSERT INTO feature (layer_id, feature_kind_id, value, verified, notes) SELECT 2, id, 'Yes', 0, 'A line holds up to 62 characters, line number included. VAC and EXP cannot be used in a multistatement.' FROM feature_kind WHERE code = 'MULTIPLE_STATEMENTS';
INSERT INTO feature (layer_id, feature_kind_id, value, verified, notes) SELECT 2, id, ':', 0, NULL FROM feature_kind WHERE code = 'STATEMENT_SEPARATOR';
INSERT INTO feature (layer_id, feature_kind_id, value, verified, notes) SELECT 2, id, 'Absent', 0, 'There is no LET keyword: an assignment is written `variable = expression`.' FROM feature_kind WHERE code = 'LET';
INSERT INTO feature (layer_id, feature_kind_id, value, verified, notes) SELECT 2, id, 'None', 0, 'Comparisons can only be written in IF: they produce no value.' FROM feature_kind WHERE code = 'TRUE_VALUE';
INSERT INTO feature (layer_id, feature_kind_id, value, verified, notes) SELECT 2, id, 'None', 0, 'Comparisons can only be written in IF: they produce no value.' FROM feature_kind WHERE code = 'FALSE_VALUE';
INSERT INTO feature (layer_id, feature_kind_id, value, verified, notes) SELECT 2, id, 'Comparison only', 0, 'IF needs a comparison; a number alone is not a condition.' FROM feature_kind WHERE code = 'TRUTH_TEST';
INSERT INTO feature (layer_id, feature_kind_id, value, verified, notes) SELECT 2, id, 'Truncation (the decimal part is cut off)', 0, 'Stated for the line and area numbers of GOTO and GOSUB, the position of CSR and the arguments of MID.' FROM feature_kind WHERE code = 'INTEGER_CONVERSION';
INSERT INTO feature (layer_id, feature_kind_id, value, verified, notes) SELECT 2, id, 'Both', 0, 'With S the alphabet keys give statements (one-key commands), with F functions; everything can also be typed letter by letter.' FROM feature_kind WHERE code = 'MODAL_KEYBOARD';
INSERT INTO feature (layer_id, feature_kind_id, value, verified, notes) SELECT 2, id, 'None', 0, 'No zones: after '','' the next item is shown on a cleared display, after '';'' it follows the previous one.' FROM feature_kind WHERE code = 'TAB_ZONE_WIDTH';
INSERT INTO feature (layer_id, feature_kind_id, value, verified, notes) SELECT 2, id, 'Yes', 0, 'CSR n (0-11) inside PRINT shows the next item from position n.' FROM feature_kind WHERE code = 'VARIABLE_TAB_STOPS';
INSERT INTO feature (layer_id, feature_kind_id, value, verified, notes) SELECT 2, id, 'Yes', 0, 'From the PokecomGO2 simulator (source [9]): `FOR I=5 TO 1` executes the body once. Weak evidence: in its code the test that should skip the loop always succeeds, so it never skips. Not tested on the real machine.' FROM feature_kind WHERE code = 'FOR_RUNS_ONCE';
INSERT INTO feature (layer_id, feature_kind_id, value, verified, notes) SELECT 2, id, 'Yes', 0, 'From the PokecomGO2 simulator (source [9]): `I=I+4` inside `FOR I=1 TO 10` gives 5, then 10, then the loop ends. Not tested on the real machine.' FROM feature_kind WHERE code = 'FOR_VARIABLE_CHANGEABLE';
INSERT INTO feature (layer_id, feature_kind_id, value, verified, notes) SELECT 2, id, '0', 0, 'There is no DIM: A(0) is the memory A, A(1) the memory B, and so on (manual).' FROM feature_kind WHERE code = 'ARRAY_BASE';
INSERT INTO feature (layer_id, feature_kind_id, value, verified, notes) SELECT 2, id, 'None', 0, 'A$-Z$ store their length in the last nibble of the memory, so no character ends them; the exclusive $ has a length byte and also ends with `$FF` (source [7]). Not tested.' FROM feature_kind WHERE code = 'STRING_TERMINATOR';
INSERT INTO feature (layer_id, feature_kind_id, value, verified, notes) SELECT 2, id, 'Fixed', 0, 'A$-Z$ hold up to 7 characters in the memory of the numeric variable; the exclusive $ up to 30 (manual).' FROM feature_kind WHERE code = 'STRING_STORAGE';
INSERT INTO feature (layer_id, feature_kind_id, value, verified, notes) SELECT 2, id, 'Yes', 0, 'FOR ... TO ... STEP (manual).' FROM feature_kind WHERE code = 'FOR_STEP';
INSERT INTO feature (layer_id, feature_kind_id, value, verified, notes) SELECT 2, id, 'Required', 0, 'NEXT is followed by the variable of the loop (manual).' FROM feature_kind WHERE code = 'NEXT_VARIABLE';
INSERT INTO feature (layer_id, feature_kind_id, value, verified, notes) SELECT 2, id, 'Once, at FOR', 0, 'The FOR stack entry holds the value of TO and the value of STEP (source [7]), so they are computed once.' FROM feature_kind WHERE code = 'FOR_LIMIT_EVALUATED';
INSERT INTO feature (layer_id, feature_kind_id, value, verified, notes) SELECT 2, id, 'Yes', 0, 'Up to 8 levels (manual; the GOSUB stack of source [7] has 8 places).' FROM feature_kind WHERE code = 'GOSUB_NESTING';
INSERT INTO feature (layer_id, feature_kind_id, value, verified, notes) SELECT 2, id, 'Yes', 0, 'Follows from the stack: a subroutine can call itself within the 8 levels. Not tested.' FROM feature_kind WHERE code = 'GOSUB_RECURSION';
INSERT INTO feature (layer_id, feature_kind_id, value, verified, notes) SELECT 2, id, 'One token each', 0, '≠, ≥ and ≤ are single characters with their own token ($0F, $0B, $0D), typed with [[SHIFT]] and a key.' FROM feature_kind WHERE code = 'RELATIONAL_COMPOUND';
INSERT INTO feature (layer_id, feature_kind_id, value, verified, notes) SELECT 2, id, 'Not applicable', 0, 'There are no multi-character forms to reverse.' FROM feature_kind WHERE code = 'RELATIONAL_REVERSED';
INSERT INTO feature (layer_id, feature_kind_id, value, verified, notes) SELECT 2, id, 'Floating point', 0, 'Numbers are 10-digit mantissa with an exponent (the memory format is in Variables in memory).' FROM feature_kind WHERE code = 'DEFAULT_NUMERIC_TYPE';
INSERT INTO feature (layer_id, feature_kind_id, value, verified, notes) SELECT 2, id, 'None', 0, NULL FROM feature_kind WHERE code = 'TYPE_DECLARATION';
INSERT INTO feature (layer_id, feature_kind_id, value, verified, notes) SELECT 2, id, 'Not applicable', 0, 'One numeric type; a number and a character string cannot be mixed (error 6 when the same memory is read both ways).' FROM feature_kind WHERE code = 'MIXED_NUMERIC_MODES';

INSERT INTO error (layer_id, code, number, message, description) VALUES (2, 'MEMORY_OVERFLOW', 1, 'ERR1', 'Memory overflow or system stack overflow: not enough program steps, or a formula too complex for the stack.');
INSERT INTO error (layer_id, code, number, message, description) VALUES (2, 'SYNTAX', 2, 'ERR2', 'Syntax error: format error in the program, different formats on the two sides of an assignment, etc.');
INSERT INTO error (layer_id, code, number, message, description) VALUES (2, 'MATHEMATICAL', 3, 'ERR3', 'Mathematical error: a result of 1E100 or more, an argument outside the range of a function, or a result that is indefinite or impossible.');
INSERT INTO error (layer_id, code, number, message, description) VALUES (2, 'UNDEFINED_LINE', 4, 'ERR4', 'Undefined line number: the line of a GOTO or GOSUB does not exist.');
INSERT INTO error (layer_id, code, number, message, description) VALUES (2, 'ARGUMENT', 5, 'ERR5', 'Argument error: the argument of a command or function is outside its range.');
INSERT INTO error (layer_id, code, number, message, description) VALUES (2, 'VARIABLE', 6, 'ERR6', 'Variable error: a memory that has not been expanded, or the same memory used as a numeric and as a character variable at the same time.');
INSERT INTO error (layer_id, code, number, message, description) VALUES (2, 'NESTING', 7, 'ERR7', 'Nesting error: RETURN without GOSUB, NEXT outside a FOR loop, more than 8 subroutine levels or more than 4 FOR loops.');
INSERT INTO error (layer_id, code, number, message, description) VALUES (2, 'OPTION', 9, 'ERR9', 'Option error: no printer or tape recorder connected when PRT mode or a tape command such as SAVE is used.');
INSERT INTO error_rule (layer_id, selector, selector_value, error_code, cause, verified) VALUES (2, 'PARAMETER_KIND', 'NUM_EXPR', 'MATHEMATICAL', 'A calculation in the expression goes out of range, or its result is indefinite or impossible.', 0);
INSERT INTO error_rule (layer_id, selector, selector_value, error_code, cause, verified) VALUES (2, 'PARAMETER_KIND', 'NUM_EXPR', 'VARIABLE', 'The expression uses a memory that has not been expanded, or a numeric and a character variable of the same letter.', 0);
INSERT INTO error_rule (layer_id, selector, selector_value, error_code, cause, verified) VALUES (2, 'PARAMETER_KIND', 'STR_EXPR', 'VARIABLE', 'The expression uses a memory that has not been expanded, or a numeric and a character variable of the same letter.', 0);
INSERT INTO error_rule (layer_id, selector, selector_value, error_code, cause, verified) VALUES (2, 'PARAMETER_KIND', 'CONDITION', 'MATHEMATICAL', 'A calculation in the expression goes out of range, or its result is indefinite or impossible.', 0);
INSERT INTO error_rule (layer_id, selector, selector_value, error_code, cause, verified) VALUES (2, 'PARAMETER_KIND', 'CONDITION', 'VARIABLE', 'The expression uses a memory that has not been expanded, or a numeric and a character variable of the same letter.', 0);
INSERT INTO error_rule (layer_id, selector, selector_value, error_code, cause, verified) VALUES (2, 'PARAMETER_KIND', 'ARRAY_ELEMENT', 'VARIABLE', 'The element is beyond the memories in use (expand them with DEFM).', 0);
INSERT INTO error_rule (layer_id, selector, selector_value, error_code, cause, verified) VALUES (2, 'PARAMETER_KIND', 'STR_ARRAY_ELEMENT', 'VARIABLE', 'The element is beyond the memories in use (expand them with DEFM), or its memory holds a number.', 0);
INSERT INTO error_rule (layer_id, selector, selector_value, error_code, cause, verified) VALUES (2, 'PARAMETER_KIND', 'NUM_VAR', 'VARIABLE', 'The letter is in use as a character variable.', 0);
INSERT INTO error_rule (layer_id, selector, selector_value, error_code, cause, verified) VALUES (2, 'PARAMETER_KIND', 'STR_VAR', 'VARIABLE', 'The letter is in use as a numeric variable.', 0);
INSERT INTO error_rule (layer_id, selector, selector_value, error_code, cause, verified) VALUES (2, 'OPERATOR_CLASS', 'ARITHMETIC', 'MATHEMATICAL', 'The result is 1E100 or more, or it is indefinite or impossible.', 0);
INSERT INTO error_rule (layer_id, selector, selector_value, error_code, cause, verified) VALUES (2, 'ACTION', 'TAPE_PROG_SAVE', 'OPTION', 'No tape recorder connected.', 0);
INSERT INTO error_rule (layer_id, selector, selector_value, error_code, cause, verified) VALUES (2, 'ACTION', 'TAPE_PROG_LOAD', 'OPTION', 'No tape recorder connected.', 0);
INSERT INTO error_rule (layer_id, selector, selector_value, error_code, cause, verified) VALUES (2, 'ACTION', 'TAPE_PROG_VERIFY', 'OPTION', 'No tape recorder connected.', 0);
INSERT INTO error_rule (layer_id, selector, selector_value, error_code, cause, verified) VALUES (2, 'ACTION', 'TAPE_DATA_SAVE', 'OPTION', 'No tape recorder connected.', 0);
INSERT INTO error_rule (layer_id, selector, selector_value, error_code, cause, verified) VALUES (2, 'ACTION', 'TAPE_DATA_LOAD', 'OPTION', 'No tape recorder connected.', 0);
INSERT INTO error_rule (layer_id, selector, selector_value, error_code, cause, verified) VALUES (2, 'ACTION', 'HW_PRINTER_ON', 'OPTION', 'No printer connected.', 0);
INSERT INTO error_rule (layer_id, selector, selector_value, error_code, cause, verified) VALUES (2, 'ACTION', 'HW_PRINTER_OFF', 'OPTION', 'No printer connected.', 0);

INSERT INTO keyword (id, layer_id, text, notes) VALUES (100001, 2, 'INPUT', NULL);
INSERT INTO abbreviation (keyword_id, machine_id, text) VALUES (100001, 2, '[[SHIFT]] + [[M]]');
INSERT INTO abbreviation (keyword_id, machine_id, text) VALUES (100001, 100002, '[[SHIFT]] + [[M]]');
INSERT INTO abbreviation (keyword_id, machine_id, text) VALUES (100001, 100003, '[[SHIFT]] + [[M]]');
INSERT INTO token (keyword_id, hex_value, notes) VALUES (100001, 'A7', NULL);
INSERT INTO keyword (id, layer_id, text, notes) VALUES (100002, 2, 'PRINT', NULL);
INSERT INTO abbreviation (keyword_id, machine_id, text) VALUES (100002, 2, '[[SHIFT]] + [[L]]');
INSERT INTO abbreviation (keyword_id, machine_id, text) VALUES (100002, 100002, '[[SHIFT]] + [[L]]');
INSERT INTO abbreviation (keyword_id, machine_id, text) VALUES (100002, 100003, '[[SHIFT]] + [[L]]');
INSERT INTO token (keyword_id, hex_value, notes) VALUES (100002, 'A6', NULL);
INSERT INTO keyword (id, layer_id, text, notes) VALUES (100003, 2, 'CSR', NULL);
INSERT INTO abbreviation (keyword_id, machine_id, text) VALUES (100003, 2, '[[F]] + [[M]]');
INSERT INTO abbreviation (keyword_id, machine_id, text) VALUES (100003, 100002, '');
INSERT INTO abbreviation (keyword_id, machine_id, text) VALUES (100003, 100003, '');
INSERT INTO token (keyword_id, hex_value, notes) VALUES (100003, '94', NULL);
INSERT INTO keyword (id, layer_id, text, notes) VALUES (100004, 2, 'GOTO', NULL);
INSERT INTO abbreviation (keyword_id, machine_id, text) VALUES (100004, 2, '[[SHIFT]] + [[H]]');
INSERT INTO abbreviation (keyword_id, machine_id, text) VALUES (100004, 100002, '[[SHIFT]] + [[H]]');
INSERT INTO abbreviation (keyword_id, machine_id, text) VALUES (100004, 100003, '[[SHIFT]] + [[H]]');
INSERT INTO token (keyword_id, hex_value, notes) VALUES (100004, 'A2', NULL);
INSERT INTO keyword (id, layer_id, text, notes) VALUES (100005, 2, 'IF', NULL);
INSERT INTO abbreviation (keyword_id, machine_id, text) VALUES (100005, 2, '[[SHIFT]] + [[J]]');
INSERT INTO abbreviation (keyword_id, machine_id, text) VALUES (100005, 100002, '[[SHIFT]] + [[J]]');
INSERT INTO abbreviation (keyword_id, machine_id, text) VALUES (100005, 100003, '[[SHIFT]] + [[J]]');
INSERT INTO token (keyword_id, hex_value, notes) VALUES (100005, 'A5', NULL);
INSERT INTO keyword (id, layer_id, text, notes) VALUES (100006, 2, 'THEN', NULL);
INSERT INTO abbreviation (keyword_id, machine_id, text) VALUES (100006, 2, '[[SHIFT]] + [[K]]');
INSERT INTO abbreviation (keyword_id, machine_id, text) VALUES (100006, 100002, '[[SHIFT]] + [[K]]');
INSERT INTO abbreviation (keyword_id, machine_id, text) VALUES (100006, 100003, '[[SHIFT]] + [[K]]');
INSERT INTO token (keyword_id, hex_value, notes) VALUES (100006, '97', NULL);
INSERT INTO keyword (id, layer_id, text, notes) VALUES (100007, 2, 'GOSUB', NULL);
INSERT INTO abbreviation (keyword_id, machine_id, text) VALUES (100007, 2, '[[SHIFT]] + [[A]]');
INSERT INTO abbreviation (keyword_id, machine_id, text) VALUES (100007, 100002, '[[SHIFT]] + [[A]]');
INSERT INTO abbreviation (keyword_id, machine_id, text) VALUES (100007, 100003, '[[SHIFT]] + [[A]]');
INSERT INTO token (keyword_id, hex_value, notes) VALUES (100007, 'A3', NULL);
INSERT INTO keyword (id, layer_id, text, notes) VALUES (100008, 2, 'RETURN', NULL);
INSERT INTO abbreviation (keyword_id, machine_id, text) VALUES (100008, 2, '[[SHIFT]] + [[Z]]');
INSERT INTO abbreviation (keyword_id, machine_id, text) VALUES (100008, 100002, '[[SHIFT]] + [[Z]]');
INSERT INTO abbreviation (keyword_id, machine_id, text) VALUES (100008, 100003, '[[SHIFT]] + [[Z]]');
INSERT INTO token (keyword_id, hex_value, notes) VALUES (100008, 'A4', NULL);
INSERT INTO keyword (id, layer_id, text, notes) VALUES (100009, 2, 'FOR', NULL);
INSERT INTO abbreviation (keyword_id, machine_id, text) VALUES (100009, 2, '[[SHIFT]] + [[S]]');
INSERT INTO abbreviation (keyword_id, machine_id, text) VALUES (100009, 100002, '[[SHIFT]] + [[S]]');
INSERT INTO abbreviation (keyword_id, machine_id, text) VALUES (100009, 100003, '[[SHIFT]] + [[S]]');
INSERT INTO token (keyword_id, hex_value, notes) VALUES (100009, 'A0', NULL);
INSERT INTO keyword (id, layer_id, text, notes) VALUES (100010, 2, 'TO', NULL);
INSERT INTO abbreviation (keyword_id, machine_id, text) VALUES (100010, 2, '[[SHIFT]] + [[D]]');
INSERT INTO abbreviation (keyword_id, machine_id, text) VALUES (100010, 100002, '[[SHIFT]] + [[D]]');
INSERT INTO abbreviation (keyword_id, machine_id, text) VALUES (100010, 100003, '[[SHIFT]] + [[D]]');
INSERT INTO token (keyword_id, hex_value, notes) VALUES (100010, '95', NULL);
INSERT INTO keyword (id, layer_id, text, notes) VALUES (100011, 2, 'STEP', NULL);
INSERT INTO abbreviation (keyword_id, machine_id, text) VALUES (100011, 2, '[[SHIFT]] + [[F]]');
INSERT INTO abbreviation (keyword_id, machine_id, text) VALUES (100011, 100002, '[[SHIFT]] + [[F]]');
INSERT INTO abbreviation (keyword_id, machine_id, text) VALUES (100011, 100003, '[[SHIFT]] + [[F]]');
INSERT INTO token (keyword_id, hex_value, notes) VALUES (100011, '96', NULL);
INSERT INTO keyword (id, layer_id, text, notes) VALUES (100012, 2, 'NEXT', NULL);
INSERT INTO abbreviation (keyword_id, machine_id, text) VALUES (100012, 2, '[[SHIFT]] + [[G]]');
INSERT INTO abbreviation (keyword_id, machine_id, text) VALUES (100012, 100002, '[[SHIFT]] + [[G]]');
INSERT INTO abbreviation (keyword_id, machine_id, text) VALUES (100012, 100003, '[[SHIFT]] + [[G]]');
INSERT INTO token (keyword_id, hex_value, notes) VALUES (100012, 'A1', NULL);
INSERT INTO keyword (id, layer_id, text, notes) VALUES (100013, 2, 'STOP', NULL);
INSERT INTO abbreviation (keyword_id, machine_id, text) VALUES (100013, 2, '[[SHIFT]] + [[X]]');
INSERT INTO abbreviation (keyword_id, machine_id, text) VALUES (100013, 100002, '[[SHIFT]] + [[X]]');
INSERT INTO abbreviation (keyword_id, machine_id, text) VALUES (100013, 100003, '[[SHIFT]] + [[X]]');
INSERT INTO token (keyword_id, hex_value, notes) VALUES (100013, 'A9', NULL);
INSERT INTO keyword (id, layer_id, text, notes) VALUES (100014, 2, 'END', NULL);
INSERT INTO abbreviation (keyword_id, machine_id, text) VALUES (100014, 2, '[[SHIFT]] + [[C]]');
INSERT INTO abbreviation (keyword_id, machine_id, text) VALUES (100014, 100002, '[[SHIFT]] + [[C]]');
INSERT INTO abbreviation (keyword_id, machine_id, text) VALUES (100014, 100003, '[[SHIFT]] + [[C]]');
INSERT INTO token (keyword_id, hex_value, notes) VALUES (100014, 'AA', NULL);
INSERT INTO keyword (id, layer_id, text, notes) VALUES (100015, 2, 'VAC', NULL);
INSERT INTO abbreviation (keyword_id, machine_id, text) VALUES (100015, 2, '');
INSERT INTO abbreviation (keyword_id, machine_id, text) VALUES (100015, 100002, '');
INSERT INTO abbreviation (keyword_id, machine_id, text) VALUES (100015, 100003, '');
INSERT INTO token (keyword_id, hex_value, notes) VALUES (100015, 'B0', NULL);
INSERT INTO keyword (id, layer_id, text, notes) VALUES (100016, 2, 'LIST', NULL);
INSERT INTO abbreviation (keyword_id, machine_id, text) VALUES (100016, 2, '[[SHIFT]] + [[N]]');
INSERT INTO abbreviation (keyword_id, machine_id, text) VALUES (100016, 100002, '[[SHIFT]] + [[N]]');
INSERT INTO abbreviation (keyword_id, machine_id, text) VALUES (100016, 100003, '[[SHIFT]] + [[N]]');
INSERT INTO token (keyword_id, hex_value, notes) VALUES (100016, 'C4', NULL);
INSERT INTO keyword (id, layer_id, text, notes) VALUES (100017, 2, 'RUN', NULL);
INSERT INTO abbreviation (keyword_id, machine_id, text) VALUES (100017, 2, '[[SHIFT]] + [[B]]');
INSERT INTO abbreviation (keyword_id, machine_id, text) VALUES (100017, 100002, '[[SHIFT]] + [[B]]');
INSERT INTO abbreviation (keyword_id, machine_id, text) VALUES (100017, 100003, '[[SHIFT]] + [[B]]');
INSERT INTO token (keyword_id, hex_value, notes) VALUES (100017, 'C5', NULL);
INSERT INTO keyword (id, layer_id, text, notes) VALUES (100018, 2, 'CLEAR', NULL);
INSERT INTO abbreviation (keyword_id, machine_id, text) VALUES (100018, 2, '');
INSERT INTO abbreviation (keyword_id, machine_id, text) VALUES (100018, 100002, '');
INSERT INTO abbreviation (keyword_id, machine_id, text) VALUES (100018, 100003, '');
INSERT INTO token (keyword_id, hex_value, notes) VALUES (100018, 'C6', NULL);
INSERT INTO keyword (id, layer_id, text, notes) VALUES (100019, 2, 'MODE', NULL);
INSERT INTO abbreviation (keyword_id, machine_id, text) VALUES (100019, 2, '');
INSERT INTO abbreviation (keyword_id, machine_id, text) VALUES (100019, 100002, '');
INSERT INTO abbreviation (keyword_id, machine_id, text) VALUES (100019, 100003, '');
INSERT INTO token (keyword_id, hex_value, notes) VALUES (100019, 'A8', NULL);
INSERT INTO keyword (id, layer_id, text, notes) VALUES (100020, 2, 'SET', NULL);
INSERT INTO abbreviation (keyword_id, machine_id, text) VALUES (100020, 2, '');
INSERT INTO abbreviation (keyword_id, machine_id, text) VALUES (100020, 100002, '');
INSERT INTO abbreviation (keyword_id, machine_id, text) VALUES (100020, 100003, '');
INSERT INTO token (keyword_id, hex_value, notes) VALUES (100020, 'B1', NULL);
INSERT INTO keyword (id, layer_id, text, notes) VALUES (100021, 2, 'DEFM', NULL);
INSERT INTO abbreviation (keyword_id, machine_id, text) VALUES (100021, 2, '[[SHIFT]] + [[V]]');
INSERT INTO abbreviation (keyword_id, machine_id, text) VALUES (100021, 100002, '[[SHIFT]] + [[V]]');
INSERT INTO abbreviation (keyword_id, machine_id, text) VALUES (100021, 100003, '[[SHIFT]] + [[V]]');
INSERT INTO token (keyword_id, hex_value, notes) VALUES (100021, 'C0', NULL);
INSERT INTO keyword (id, layer_id, text, notes) VALUES (100022, 2, 'KEY', NULL);
INSERT INTO abbreviation (keyword_id, machine_id, text) VALUES (100022, 2, '');
INSERT INTO abbreviation (keyword_id, machine_id, text) VALUES (100022, 100002, '');
INSERT INTO abbreviation (keyword_id, machine_id, text) VALUES (100022, 100003, '');
INSERT INTO token (keyword_id, hex_value, notes) VALUES (100022, '93', NULL);
INSERT INTO keyword (id, layer_id, text, notes) VALUES (100023, 2, 'LEN(', 'The token includes the opening parenthesis.');
INSERT INTO abbreviation (keyword_id, machine_id, text) VALUES (100023, 2, '');
INSERT INTO abbreviation (keyword_id, machine_id, text) VALUES (100023, 100002, '');
INSERT INTO abbreviation (keyword_id, machine_id, text) VALUES (100023, 100003, '');
INSERT INTO token (keyword_id, hex_value, notes) VALUES (100023, '90', NULL);
INSERT INTO keyword (id, layer_id, text, notes) VALUES (100024, 2, 'MID(', 'The token includes the opening parenthesis.');
INSERT INTO abbreviation (keyword_id, machine_id, text) VALUES (100024, 2, '');
INSERT INTO abbreviation (keyword_id, machine_id, text) VALUES (100024, 100002, '');
INSERT INTO abbreviation (keyword_id, machine_id, text) VALUES (100024, 100003, '');
INSERT INTO token (keyword_id, hex_value, notes) VALUES (100024, '92', NULL);
INSERT INTO keyword (id, layer_id, text, notes) VALUES (100025, 2, 'VAL(', 'The token includes the opening parenthesis.');
INSERT INTO abbreviation (keyword_id, machine_id, text) VALUES (100025, 2, '');
INSERT INTO abbreviation (keyword_id, machine_id, text) VALUES (100025, 100002, '');
INSERT INTO abbreviation (keyword_id, machine_id, text) VALUES (100025, 100003, '');
INSERT INTO token (keyword_id, hex_value, notes) VALUES (100025, '91', NULL);
INSERT INTO keyword (id, layer_id, text, notes) VALUES (100026, 2, 'SAVE', NULL);
INSERT INTO abbreviation (keyword_id, machine_id, text) VALUES (100026, 2, '');
INSERT INTO abbreviation (keyword_id, machine_id, text) VALUES (100026, 100002, '');
INSERT INTO abbreviation (keyword_id, machine_id, text) VALUES (100026, 100003, '');
INSERT INTO token (keyword_id, hex_value, notes) VALUES (100026, 'C1', NULL);
INSERT INTO keyword (id, layer_id, text, notes) VALUES (100027, 2, 'LOAD', NULL);
INSERT INTO abbreviation (keyword_id, machine_id, text) VALUES (100027, 2, '');
INSERT INTO abbreviation (keyword_id, machine_id, text) VALUES (100027, 100002, '');
INSERT INTO abbreviation (keyword_id, machine_id, text) VALUES (100027, 100003, '');
INSERT INTO token (keyword_id, hex_value, notes) VALUES (100027, 'C2', NULL);
INSERT INTO keyword (id, layer_id, text, notes) VALUES (100028, 2, 'PUT', NULL);
INSERT INTO abbreviation (keyword_id, machine_id, text) VALUES (100028, 2, '');
INSERT INTO abbreviation (keyword_id, machine_id, text) VALUES (100028, 100002, '');
INSERT INTO abbreviation (keyword_id, machine_id, text) VALUES (100028, 100003, '');
INSERT INTO token (keyword_id, hex_value, notes) VALUES (100028, 'B2', NULL);
INSERT INTO keyword (id, layer_id, text, notes) VALUES (100029, 2, 'GET', NULL);
INSERT INTO abbreviation (keyword_id, machine_id, text) VALUES (100029, 2, '');
INSERT INTO abbreviation (keyword_id, machine_id, text) VALUES (100029, 100002, '');
INSERT INTO abbreviation (keyword_id, machine_id, text) VALUES (100029, 100003, '');
INSERT INTO token (keyword_id, hex_value, notes) VALUES (100029, 'B3', NULL);
INSERT INTO keyword (id, layer_id, text, notes) VALUES (100030, 2, 'VER', NULL);
INSERT INTO abbreviation (keyword_id, machine_id, text) VALUES (100030, 2, '');
INSERT INTO abbreviation (keyword_id, machine_id, text) VALUES (100030, 100002, '');
INSERT INTO abbreviation (keyword_id, machine_id, text) VALUES (100030, 100003, '');
INSERT INTO token (keyword_id, hex_value, notes) VALUES (100030, 'C3', NULL);
INSERT INTO keyword (id, layer_id, text, notes) VALUES (100031, 2, 'SIN', NULL);
INSERT INTO abbreviation (keyword_id, machine_id, text) VALUES (100031, 2, '[[F]] + [[A]]');
INSERT INTO abbreviation (keyword_id, machine_id, text) VALUES (100031, 100002, '');
INSERT INTO abbreviation (keyword_id, machine_id, text) VALUES (100031, 100003, '');
INSERT INTO token (keyword_id, hex_value, notes) VALUES (100031, '80', NULL);
INSERT INTO keyword (id, layer_id, text, notes) VALUES (100032, 2, 'COS', NULL);
INSERT INTO abbreviation (keyword_id, machine_id, text) VALUES (100032, 2, '[[F]] + [[S]]');
INSERT INTO abbreviation (keyword_id, machine_id, text) VALUES (100032, 100002, '');
INSERT INTO abbreviation (keyword_id, machine_id, text) VALUES (100032, 100003, '');
INSERT INTO token (keyword_id, hex_value, notes) VALUES (100032, '81', NULL);
INSERT INTO keyword (id, layer_id, text, notes) VALUES (100033, 2, 'TAN', NULL);
INSERT INTO abbreviation (keyword_id, machine_id, text) VALUES (100033, 2, '[[F]] + [[D]]');
INSERT INTO abbreviation (keyword_id, machine_id, text) VALUES (100033, 100002, '');
INSERT INTO abbreviation (keyword_id, machine_id, text) VALUES (100033, 100003, '');
INSERT INTO token (keyword_id, hex_value, notes) VALUES (100033, '82', NULL);
INSERT INTO keyword (id, layer_id, text, notes) VALUES (100034, 2, 'ASN', NULL);
INSERT INTO abbreviation (keyword_id, machine_id, text) VALUES (100034, 2, '[[F]] + [[F]]');
INSERT INTO abbreviation (keyword_id, machine_id, text) VALUES (100034, 100002, '');
INSERT INTO abbreviation (keyword_id, machine_id, text) VALUES (100034, 100003, '');
INSERT INTO token (keyword_id, hex_value, notes) VALUES (100034, '83', NULL);
INSERT INTO keyword (id, layer_id, text, notes) VALUES (100035, 2, 'ACS', NULL);
INSERT INTO abbreviation (keyword_id, machine_id, text) VALUES (100035, 2, '[[F]] + [[G]]');
INSERT INTO abbreviation (keyword_id, machine_id, text) VALUES (100035, 100002, '');
INSERT INTO abbreviation (keyword_id, machine_id, text) VALUES (100035, 100003, '');
INSERT INTO token (keyword_id, hex_value, notes) VALUES (100035, '84', NULL);
INSERT INTO keyword (id, layer_id, text, notes) VALUES (100036, 2, 'ATN', NULL);
INSERT INTO abbreviation (keyword_id, machine_id, text) VALUES (100036, 2, '[[F]] + [[H]]');
INSERT INTO abbreviation (keyword_id, machine_id, text) VALUES (100036, 100002, '');
INSERT INTO abbreviation (keyword_id, machine_id, text) VALUES (100036, 100003, '');
INSERT INTO token (keyword_id, hex_value, notes) VALUES (100036, '85', NULL);
INSERT INTO keyword (id, layer_id, text, notes) VALUES (100037, 2, 'SQR', NULL);
INSERT INTO abbreviation (keyword_id, machine_id, text) VALUES (100037, 2, '[[F]] + [[Z]]');
INSERT INTO abbreviation (keyword_id, machine_id, text) VALUES (100037, 100002, '');
INSERT INTO abbreviation (keyword_id, machine_id, text) VALUES (100037, 100003, '');
INSERT INTO token (keyword_id, hex_value, notes) VALUES (100037, '89', NULL);
INSERT INTO keyword (id, layer_id, text, notes) VALUES (100038, 2, 'EXP', NULL);
INSERT INTO abbreviation (keyword_id, machine_id, text) VALUES (100038, 2, '[[F]] + [[L]]');
INSERT INTO abbreviation (keyword_id, machine_id, text) VALUES (100038, 100002, '');
INSERT INTO abbreviation (keyword_id, machine_id, text) VALUES (100038, 100003, '');
INSERT INTO token (keyword_id, hex_value, notes) VALUES (100038, '88', NULL);
INSERT INTO keyword (id, layer_id, text, notes) VALUES (100039, 2, 'LN', NULL);
INSERT INTO abbreviation (keyword_id, machine_id, text) VALUES (100039, 2, '[[F]] + [[K]]');
INSERT INTO abbreviation (keyword_id, machine_id, text) VALUES (100039, 100002, '');
INSERT INTO abbreviation (keyword_id, machine_id, text) VALUES (100039, 100003, '');
INSERT INTO token (keyword_id, hex_value, notes) VALUES (100039, '87', NULL);
INSERT INTO keyword (id, layer_id, text, notes) VALUES (100040, 2, 'LOG', NULL);
INSERT INTO abbreviation (keyword_id, machine_id, text) VALUES (100040, 2, '[[F]] + [[J]]');
INSERT INTO abbreviation (keyword_id, machine_id, text) VALUES (100040, 100002, '');
INSERT INTO abbreviation (keyword_id, machine_id, text) VALUES (100040, 100003, '');
INSERT INTO token (keyword_id, hex_value, notes) VALUES (100040, '86', NULL);
INSERT INTO keyword (id, layer_id, text, notes) VALUES (100041, 2, 'INT', NULL);
INSERT INTO abbreviation (keyword_id, machine_id, text) VALUES (100041, 2, '[[F]] + [[V]]');
INSERT INTO abbreviation (keyword_id, machine_id, text) VALUES (100041, 100002, '');
INSERT INTO abbreviation (keyword_id, machine_id, text) VALUES (100041, 100003, '');
INSERT INTO token (keyword_id, hex_value, notes) VALUES (100041, '8A', NULL);
INSERT INTO keyword (id, layer_id, text, notes) VALUES (100042, 2, 'FRAC', NULL);
INSERT INTO abbreviation (keyword_id, machine_id, text) VALUES (100042, 2, '[[F]] + [[B]]');
INSERT INTO abbreviation (keyword_id, machine_id, text) VALUES (100042, 100002, '');
INSERT INTO abbreviation (keyword_id, machine_id, text) VALUES (100042, 100003, '');
INSERT INTO token (keyword_id, hex_value, notes) VALUES (100042, '8B', NULL);
INSERT INTO keyword (id, layer_id, text, notes) VALUES (100043, 2, 'ABS', NULL);
INSERT INTO abbreviation (keyword_id, machine_id, text) VALUES (100043, 2, '[[F]] + [[X]]');
INSERT INTO abbreviation (keyword_id, machine_id, text) VALUES (100043, 100002, '');
INSERT INTO abbreviation (keyword_id, machine_id, text) VALUES (100043, 100003, '');
INSERT INTO token (keyword_id, hex_value, notes) VALUES (100043, '8C', NULL);
INSERT INTO keyword (id, layer_id, text, notes) VALUES (100044, 2, 'SGN', NULL);
INSERT INTO abbreviation (keyword_id, machine_id, text) VALUES (100044, 2, '[[F]] + [[C]]');
INSERT INTO abbreviation (keyword_id, machine_id, text) VALUES (100044, 100002, '');
INSERT INTO abbreviation (keyword_id, machine_id, text) VALUES (100044, 100003, '');
INSERT INTO token (keyword_id, hex_value, notes) VALUES (100044, '8D', NULL);
INSERT INTO keyword (id, layer_id, text, notes) VALUES (100045, 2, 'RND(', 'The token includes the opening parenthesis.');
INSERT INTO abbreviation (keyword_id, machine_id, text) VALUES (100045, 2, '');
INSERT INTO abbreviation (keyword_id, machine_id, text) VALUES (100045, 100002, '');
INSERT INTO abbreviation (keyword_id, machine_id, text) VALUES (100045, 100003, '');
INSERT INTO token (keyword_id, hex_value, notes) VALUES (100045, '8E', NULL);
INSERT INTO keyword (id, layer_id, text, notes) VALUES (100046, 2, 'RAN#', NULL);
INSERT INTO abbreviation (keyword_id, machine_id, text) VALUES (100046, 2, '[[F]] + [[N]]');
INSERT INTO abbreviation (keyword_id, machine_id, text) VALUES (100046, 100002, '');
INSERT INTO abbreviation (keyword_id, machine_id, text) VALUES (100046, 100003, '');
INSERT INTO token (keyword_id, hex_value, notes) VALUES (100046, '8F', NULL);
INSERT INTO keyword (id, layer_id, text, notes) VALUES (100047, 2, 'π', 'Constant pi: a character (code $1B), not a token.');
INSERT INTO abbreviation (keyword_id, machine_id, text) VALUES (100047, 2, '[[SHIFT]] + [[EE]]');
INSERT INTO abbreviation (keyword_id, machine_id, text) VALUES (100047, 100002, '[[SHIFT]] + [[EE]]');
INSERT INTO abbreviation (keyword_id, machine_id, text) VALUES (100047, 100003, '[[SHIFT]] + [[EE]]');
INSERT INTO token (keyword_id, hex_value, notes) VALUES (100047, '1B', 'Character code, not a token.');
INSERT INTO keyword (id, layer_id, text, notes) VALUES (100048, 2, '+', NULL);
INSERT INTO abbreviation (keyword_id, machine_id, text) VALUES (100048, 2, '');
INSERT INTO abbreviation (keyword_id, machine_id, text) VALUES (100048, 100002, '');
INSERT INTO abbreviation (keyword_id, machine_id, text) VALUES (100048, 100003, '');
INSERT INTO token (keyword_id, hex_value, notes) VALUES (100048, '01', 'Character code, not a token.');
INSERT INTO keyword (id, layer_id, text, notes) VALUES (100049, 2, '-', NULL);
INSERT INTO abbreviation (keyword_id, machine_id, text) VALUES (100049, 2, '');
INSERT INTO abbreviation (keyword_id, machine_id, text) VALUES (100049, 100002, '');
INSERT INTO abbreviation (keyword_id, machine_id, text) VALUES (100049, 100003, '');
INSERT INTO token (keyword_id, hex_value, notes) VALUES (100049, '02', 'Character code, not a token.');
INSERT INTO keyword (id, layer_id, text, notes) VALUES (100050, 2, '*', NULL);
INSERT INTO abbreviation (keyword_id, machine_id, text) VALUES (100050, 2, '');
INSERT INTO abbreviation (keyword_id, machine_id, text) VALUES (100050, 100002, '');
INSERT INTO abbreviation (keyword_id, machine_id, text) VALUES (100050, 100003, '');
INSERT INTO token (keyword_id, hex_value, notes) VALUES (100050, '03', 'Character code, not a token.');
INSERT INTO keyword (id, layer_id, text, notes) VALUES (100051, 2, '/', NULL);
INSERT INTO abbreviation (keyword_id, machine_id, text) VALUES (100051, 2, '');
INSERT INTO abbreviation (keyword_id, machine_id, text) VALUES (100051, 100002, '');
INSERT INTO abbreviation (keyword_id, machine_id, text) VALUES (100051, 100003, '');
INSERT INTO token (keyword_id, hex_value, notes) VALUES (100051, '04', 'Character code, not a token.');
INSERT INTO keyword (id, layer_id, text, notes) VALUES (100052, 2, '↑', 'Power: x↑y.');
INSERT INTO abbreviation (keyword_id, machine_id, text) VALUES (100052, 2, '[[SHIFT]] + [[.]]');
INSERT INTO abbreviation (keyword_id, machine_id, text) VALUES (100052, 100002, '[[SHIFT]] + [[.]]');
INSERT INTO abbreviation (keyword_id, machine_id, text) VALUES (100052, 100003, '[[SHIFT]] + [[.]]');
INSERT INTO token (keyword_id, hex_value, notes) VALUES (100052, '05', 'Character code, not a token.');
INSERT INTO keyword (id, layer_id, text, notes) VALUES (100053, 2, '=', 'Assignment and comparison.');
INSERT INTO abbreviation (keyword_id, machine_id, text) VALUES (100053, 2, '');
INSERT INTO abbreviation (keyword_id, machine_id, text) VALUES (100053, 100002, '');
INSERT INTO abbreviation (keyword_id, machine_id, text) VALUES (100053, 100003, '');
INSERT INTO token (keyword_id, hex_value, notes) VALUES (100053, '0C', 'Character code, not a token.');
INSERT INTO keyword (id, layer_id, text, notes) VALUES (100054, 2, '≠', 'Not equal (one character).');
INSERT INTO abbreviation (keyword_id, machine_id, text) VALUES (100054, 2, '[[SHIFT]] + [[=]]');
INSERT INTO abbreviation (keyword_id, machine_id, text) VALUES (100054, 100002, '[[SHIFT]] + [[=]]');
INSERT INTO abbreviation (keyword_id, machine_id, text) VALUES (100054, 100003, '[[SHIFT]] + [[=]]');
INSERT INTO token (keyword_id, hex_value, notes) VALUES (100054, '0F', 'Character code, not a token.');
INSERT INTO keyword (id, layer_id, text, notes) VALUES (100055, 2, '>', NULL);
INSERT INTO abbreviation (keyword_id, machine_id, text) VALUES (100055, 2, '[[SHIFT]] + [[*]]');
INSERT INTO abbreviation (keyword_id, machine_id, text) VALUES (100055, 100002, '[[SHIFT]] + [[*]]');
INSERT INTO abbreviation (keyword_id, machine_id, text) VALUES (100055, 100003, '[[SHIFT]] + [[*]]');
INSERT INTO token (keyword_id, hex_value, notes) VALUES (100055, '0A', 'Character code, not a token.');
INSERT INTO keyword (id, layer_id, text, notes) VALUES (100056, 2, '≥', 'One character.');
INSERT INTO abbreviation (keyword_id, machine_id, text) VALUES (100056, 2, '[[SHIFT]] + [[+]]');
INSERT INTO abbreviation (keyword_id, machine_id, text) VALUES (100056, 100002, '[[SHIFT]] + [[+]]');
INSERT INTO abbreviation (keyword_id, machine_id, text) VALUES (100056, 100003, '[[SHIFT]] + [[+]]');
INSERT INTO token (keyword_id, hex_value, notes) VALUES (100056, '0B', 'Character code, not a token.');
INSERT INTO keyword (id, layer_id, text, notes) VALUES (100057, 2, '<', NULL);
INSERT INTO abbreviation (keyword_id, machine_id, text) VALUES (100057, 2, '[[SHIFT]] + [[/]]');
INSERT INTO abbreviation (keyword_id, machine_id, text) VALUES (100057, 100002, '[[SHIFT]] + [[/]]');
INSERT INTO abbreviation (keyword_id, machine_id, text) VALUES (100057, 100003, '[[SHIFT]] + [[/]]');
INSERT INTO token (keyword_id, hex_value, notes) VALUES (100057, '0E', 'Character code, not a token.');
INSERT INTO keyword (id, layer_id, text, notes) VALUES (100058, 2, '≤', 'One character.');
INSERT INTO abbreviation (keyword_id, machine_id, text) VALUES (100058, 2, '[[SHIFT]] + [[-]]');
INSERT INTO abbreviation (keyword_id, machine_id, text) VALUES (100058, 100002, '[[SHIFT]] + [[-]]');
INSERT INTO abbreviation (keyword_id, machine_id, text) VALUES (100058, 100003, '[[SHIFT]] + [[-]]');
INSERT INTO token (keyword_id, hex_value, notes) VALUES (100058, '0D', 'Character code, not a token.');

-- RUN (COMMAND)
INSERT INTO entry (id, layer_id, name, category_id, description, notes, usage_mode, no_errors) VALUES (100001, 2, 'RUN', 1, 'Runs the program of the current area.', 'A program can also be started with S and the number of its area (S 0 to S 9) in RUN mode.

In a program: not known on the real machine. The PokecomGO2 simulator (source [9]) gives error 2 for `10 RUN 20`, probably because it skips RUN and then reads the 20 as a syntax error.', 'DIRECT', 0);
INSERT INTO entry_source (entry_id, source_id, page) VALUES (100001, 100001, '27');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, source_id, page, return_type_id, return_min, return_max, return_min_inclusive, return_max_inclusive, precedence, associativity, operator_class_id, evidence) VALUES (100001, 100001, 1, NULL, NULL, 'RUN [line number]', 100001, '27', NULL, NULL, NULL, 1, 1, NULL, NULL, NULL, NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (100001, 100001, 'line', 'NONE', NULL, NULL, 'Target line number.', 'MANUAL');
INSERT INTO parameter_limit (parameter_id, minimum, maximum, notes, min_inclusive, max_inclusive, evidence) VALUES (100001, 1, 9999, NULL, 1, 1, 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (1000001, 100001, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (1000002, 100001, 1000001, 1, 'KEYWORD', 0, NULL, 100017);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (1000003, 100001, 1000001, 2, 'OPTIONAL', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (1000004, 100001, 1000003, 1, 'PARAMETER', 0, NULL, 100001, 100001);
INSERT INTO form_action (form_id, action_id, coverage, notes) SELECT 100001, id, 'FULL', NULL FROM action WHERE code = 'PROG_RUN';
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, source_id, page) VALUES (100001, 100001, 1, 'Run from a line', 'Runs the program of the current area from line 30.', 'RUN 30', NULL, 0, NULL, NULL);

-- LIST (COMMAND)
INSERT INTO entry (id, layer_id, name, category_id, description, notes, usage_mode, no_errors) VALUES (100002, 2, 'LIST', 1, 'Lists the program of the current area, or (LIST A) the programs of all areas and the data in all memories.', 'The `A` of the "all areas" form is the letter A, not a keyword: it has no token of its own (the token tables of source [5] have only LIST, CLEAR, SAVE and LOAD).

In a program: not known on the real machine (the manual [12] says the tape commands work only manually). The PokecomGO2 simulator (source [9]) accepts the line and skips the command when it is reached, with no error. Tried with `10 LIST`.', 'DIRECT', 0);
INSERT INTO entry_source (entry_id, source_id, page) VALUES (100002, 100001, '28');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, source_id, page, return_type_id, return_min, return_max, return_min_inclusive, return_max_inclusive, precedence, associativity, operator_class_id, evidence) VALUES (100002, 100002, 1, 'Current area', NULL, 'LIST [line number]', 100001, '28', NULL, NULL, NULL, 1, 1, NULL, NULL, NULL, NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (100002, 100002, 'first', 'NONE', NULL, NULL, 'First line of the range.', 'MANUAL');
INSERT INTO parameter_limit (parameter_id, minimum, maximum, notes, min_inclusive, max_inclusive, evidence) VALUES (100002, 1, 9999, NULL, 1, 1, 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (1000005, 100002, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (1000006, 100002, 1000005, 1, 'KEYWORD', 0, NULL, 100016);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (1000007, 100002, 1000005, 2, 'OPTIONAL', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (1000008, 100002, 1000007, 1, 'PARAMETER', 0, NULL, 100002, 100001);
INSERT INTO form_action (form_id, action_id, coverage, notes) SELECT 100002, id, 'FULL', NULL FROM action WHERE code = 'PROG_LIST';
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, source_id, page, return_type_id, return_min, return_max, return_min_inclusive, return_max_inclusive, precedence, associativity, operator_class_id, evidence) VALUES (100003, 100002, 2, 'All areas', NULL, 'LIST A', 100001, '64', NULL, NULL, NULL, 1, 1, NULL, NULL, NULL, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (1000009, 100003, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (1000010, 100003, 1000009, 1, 'KEYWORD', 0, NULL, 100016);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (1000011, 100003, 1000009, 2, 'LITERAL', 0, 'All program areas P0-P9', 'A');
INSERT INTO form_action (form_id, action_id, coverage, notes) SELECT 100003, id, 'FULL', 'All areas, and the variables too' FROM action WHERE code = 'PROG_LIST';
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, source_id, page) VALUES (100002, 100002, 1, 'List from a line', 'Lists the current program one line at a time, starting from line 20.', 'LIST 20', NULL, 0, NULL, NULL);
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, source_id, page) VALUES (100002, 100003, 2, 'List everything', 'Lists all programs P0-P9 and the contents of the memories.', 'LIST A', NULL, 0, NULL, NULL);

-- CLEAR (COMMAND)
INSERT INTO entry (id, layer_id, name, category_id, description, notes, usage_mode, no_errors) VALUES (100003, 2, 'CLEAR', 1, 'Erases the program of the current area, or (CLEAR A) the programs of all areas P0-P9.', 'The `A` of the "all areas" form is the letter A, not a keyword: it has no token of its own (the token tables of source [5] have only LIST, CLEAR, SAVE and LOAD).

In a program: not known on the real machine. In the PokecomGO2 simulator (source [9]) CLEAR in a program clears the variables like VAC (a comment of its author in the source).', 'DIRECT', 0);
INSERT INTO entry_source (entry_id, source_id, page) VALUES (100003, 100001, '26');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, source_id, page, return_type_id, return_min, return_max, return_min_inclusive, return_max_inclusive, precedence, associativity, operator_class_id, evidence) VALUES (100004, 100003, 1, 'Current area', NULL, 'CLEAR', 100001, '26', NULL, NULL, NULL, 1, 1, NULL, NULL, NULL, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (1000012, 100004, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (1000013, 100004, 1000012, 1, 'KEYWORD', 0, NULL, 100018);
INSERT INTO form_action (form_id, action_id, coverage, notes) SELECT 100004, id, 'PARTIAL', 'Only the current program area' FROM action WHERE code = 'PROG_NEW';
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, source_id, page, return_type_id, return_min, return_max, return_min_inclusive, return_max_inclusive, precedence, associativity, operator_class_id, evidence) VALUES (100005, 100003, 2, 'All areas', NULL, 'CLEAR A', 100001, '26', NULL, NULL, NULL, 1, 1, NULL, NULL, NULL, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (1000014, 100005, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (1000015, 100005, 1000014, 1, 'KEYWORD', 0, NULL, 100018);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (1000016, 100005, 1000014, 2, 'LITERAL', 0, 'All program areas P0-P9', 'A');
INSERT INTO form_action (form_id, action_id, coverage, notes) SELECT 100005, id, 'FULL', NULL FROM action WHERE code = 'PROG_NEW';
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, source_id, page) VALUES (100003, 100004, 1, 'Erase the current area', 'Only the program of the current area is erased.', 'CLEAR', NULL, 0, 100001, '26');
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, source_id, page) VALUES (100003, 100005, 2, 'Erase all programs', 'The programs of P0-P9 are erased.', 'CLEAR A', NULL, 0, 100001, '26');

-- DEFM (COMMAND)
INSERT INTO entry (id, layer_id, name, category_id, description, notes, usage_mode, no_errors) VALUES (100004, 2, 'DEFM', 1, 'Turns program steps into memories (variables), or shows how many memories there are.', 'The answer is shown as {{***VAR:56}}. The exclusive character variable $ is not counted. According to source [2] DEFM can only be used manually on the PB-100 and FX-700P.

In a program: not known on the real machine (the manual [12] says the tape commands work only manually). The PokecomGO2 simulator (source [9]) accepts the line and skips the command when it is reached, with no error. Tried with `10 DEFM 5`.', 'DIRECT', 0);
INSERT INTO entry_source (entry_id, source_id, page) VALUES (100004, 100001, '8');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, source_id, page, return_type_id, return_min, return_max, return_min_inclusive, return_max_inclusive, precedence, associativity, operator_class_id, evidence) VALUES (100006, 100004, 1, NULL, NULL, NULL, 100001, '8', NULL, NULL, NULL, 1, 1, NULL, NULL, NULL, NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (100003, 100006, 'memories', 'NONE', NULL, NULL, 'Memories to add to the 26 of A-Z: DEFM 30 gives 56. Each memory takes 8 steps. Without it, the number of memories is shown.', 'MANUAL');
INSERT INTO parameter_limit (parameter_id, minimum, maximum, notes, min_inclusive, max_inclusive, evidence) VALUES (100003, 0, 196, NULL, 1, 1, 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (1000017, 100006, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (1000018, 100006, 1000017, 1, 'KEYWORD', 0, NULL, 100021);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (1000019, 100006, 1000017, 2, 'OPTIONAL', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (1000020, 100006, 1000019, 1, 'PARAMETER', 0, NULL, 100003, 100001);
INSERT INTO form_action (form_id, action_id, coverage, notes) SELECT 100006, id, 'FULL', NULL FROM action WHERE code = 'VAR_RESERVE';
INSERT INTO entry_error (entry_id, form_id, parameter_id, error_code, operation, cause, verified, position) VALUES (100004, NULL, NULL, 'MEMORY_OVERFLOW', 'ADD', 'Not enough free program steps for the memories asked for.', 0, 1);
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, source_id, page) VALUES (100004, 100006, 1, 'Expand the memories', '26 + 30 memories; 240 program steps are used.', 'DEFM 30', '***VAR:56', 0, 100001, '8');
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, source_id, page) VALUES (100004, 100006, 2, 'Show the memories', 'Without a number the display shows how many memories there are.', 'DEFM', '***VAR:56', 0, 100001, '8');

-- SAVE (COMMAND)
INSERT INTO entry (id, layer_id, name, category_id, description, notes, usage_mode, no_errors) VALUES (100005, 2, 'SAVE', 1, 'Records on tape the program of the current area, or (SAVE A) the programs of all areas.', 'The `A` of the "all areas" form is the letter A, not a keyword: it has no token of its own (the token tables of source [5] have only LIST, CLEAR, SAVE and LOAD).

Only manually. `SAVE A` records the ten programs in one file; an empty program is recorded as empty. The name has up to 8 characters, in quotes; without it, the first file found. The tape format is in the dossier (sources [5], [7]).', 'DIRECT', 0);
INSERT INTO entry_source (entry_id, source_id, page) VALUES (100005, 100001, '63');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, source_id, page, return_type_id, return_min, return_max, return_min_inclusive, return_max_inclusive, precedence, associativity, operator_class_id, evidence) VALUES (100007, 100005, 1, 'Current area', NULL, 'SAVE ["filename"]', 100001, '63', NULL, NULL, NULL, 1, 1, NULL, NULL, NULL, NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (100004, 100007, 'filename', 'NONE', NULL, NULL, 'Name of the file or program.', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (1000021, 100007, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (1000022, 100007, 1000021, 1, 'KEYWORD', 0, NULL, 100026);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (1000023, 100007, 1000021, 2, 'OPTIONAL', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (1000024, 100007, 1000023, 1, 'PARAMETER', 0, NULL, 100004, 100002);
INSERT INTO form_action (form_id, action_id, coverage, notes) SELECT 100007, id, 'PARTIAL', 'Only the current program area' FROM action WHERE code = 'TAPE_PROG_SAVE';
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, source_id, page, return_type_id, return_min, return_max, return_min_inclusive, return_max_inclusive, precedence, associativity, operator_class_id, evidence) VALUES (100008, 100005, 2, 'All areas', NULL, 'SAVE A ["filename"]', 100001, '63', NULL, NULL, NULL, 1, 1, NULL, NULL, NULL, NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (100005, 100008, 'filename', 'NONE', NULL, NULL, 'Name of the file or program.', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (1000025, 100008, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (1000026, 100008, 1000025, 1, 'KEYWORD', 0, NULL, 100026);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (1000027, 100008, 1000025, 2, 'LITERAL', 0, 'All program areas P0-P9', 'A');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (1000028, 100008, 1000025, 3, 'OPTIONAL', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (1000029, 100008, 1000028, 1, 'PARAMETER', 0, NULL, 100005, 100002);
INSERT INTO form_action (form_id, action_id, coverage, notes) SELECT 100008, id, 'FULL', NULL FROM action WHERE code = 'TAPE_PROG_SAVE';
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, source_id, page) VALUES (100005, 100007, 1, 'Record a program', 'The tape recorder must be recording.', 'SAVE "ABC"', NULL, 0, 100001, '63');
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, source_id, page) VALUES (100005, 100008, 2, 'Record all programs', 'Records the programs of all areas under the name FX-700P.', 'SAVE A "FX-700P"', NULL, 0, 100001, '63');

-- LOAD (COMMAND)
INSERT INTO entry (id, layer_id, name, category_id, description, notes, usage_mode, no_errors) VALUES (100006, 2, 'LOAD', 1, 'Loads from tape a program into the current area, or (LOAD A) the programs of all areas recorded with SAVE A.', 'The `A` of the "all areas" form is the letter A, not a keyword: it has no token of its own (the token tables of source [5] have only LIST, CLEAR, SAVE and LOAD).', 'DIRECT', 0);
INSERT INTO entry_source (entry_id, source_id, page) VALUES (100006, 100001, '63');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, source_id, page, return_type_id, return_min, return_max, return_min_inclusive, return_max_inclusive, precedence, associativity, operator_class_id, evidence) VALUES (100009, 100006, 1, 'Current area', 'The display shows {{PF:}} and the file name. The old program is erased from the first line number of the loaded one.', 'LOAD ["filename"]', 100001, '63', NULL, NULL, NULL, 1, 1, NULL, NULL, NULL, NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (100006, 100009, 'filename', 'NONE', NULL, NULL, 'Name of the file or program.', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (1000030, 100009, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (1000031, 100009, 1000030, 1, 'KEYWORD', 0, NULL, 100027);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (1000032, 100009, 1000030, 2, 'OPTIONAL', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (1000033, 100009, 1000032, 1, 'PARAMETER', 0, NULL, 100006, 100002);
INSERT INTO form_action (form_id, action_id, coverage, notes) SELECT 100009, id, 'FULL', NULL FROM action WHERE code = 'TAPE_PROG_LOAD';
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, source_id, page, return_type_id, return_min, return_max, return_min_inclusive, return_max_inclusive, precedence, associativity, operator_class_id, evidence) VALUES (100010, 100006, 2, 'All areas', 'Only manually. The display shows {{AF:}} and the file name; all the old programs are cleared.', 'LOAD A ["filename"]', 100001, '63', NULL, NULL, NULL, 1, 1, NULL, NULL, NULL, NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (100007, 100010, 'filename', 'NONE', NULL, NULL, 'Name of the file or program.', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (1000034, 100010, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (1000035, 100010, 1000034, 1, 'KEYWORD', 0, NULL, 100027);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (1000036, 100010, 1000034, 2, 'LITERAL', 0, 'All program areas P0-P9', 'A');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (1000037, 100010, 1000034, 3, 'OPTIONAL', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (1000038, 100010, 1000037, 1, 'PARAMETER', 0, NULL, 100007, 100002);
INSERT INTO form_action (form_id, action_id, coverage, notes) SELECT 100010, id, 'FULL', NULL FROM action WHERE code = 'TAPE_PROG_LOAD';
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, source_id, page) VALUES (100006, 100009, 1, 'Load a program', 'Shown while loading.', 'LOAD "ABC"', 'PF:ABC', 0, 100001, '63');
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, source_id, page) VALUES (100006, 100010, 2, 'Load all programs', 'Shown while loading.', 'LOAD A "FX-700P"', 'AF:FX-700P', 0, 100001, '63');

-- VER (COMMAND)
INSERT INTO entry (id, layer_id, name, category_id, description, notes, usage_mode, no_errors) VALUES (100007, 2, 'VER', 1, 'Checks that a program or data file has been recorded correctly on tape.', 'In a program: not known on the real machine (the manual [12] says the tape commands work only manually). The PokecomGO2 simulator (source [9]) accepts the line and skips the command when it is reached, with no error. Tried with `10 VER`.', 'DIRECT', 0);
INSERT INTO entry_source (entry_id, source_id, page) VALUES (100007, 100001, '64');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, source_id, page, return_type_id, return_min, return_max, return_min_inclusive, return_max_inclusive, precedence, associativity, operator_class_id, evidence) VALUES (100011, 100007, 1, NULL, NULL, 'VER ["filename"]', 100001, '64', NULL, NULL, NULL, 1, 1, NULL, NULL, NULL, NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (100008, 100011, 'filename', 'NONE', NULL, NULL, 'Name of the file or program.', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (1000039, 100011, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (1000040, 100011, 1000039, 1, 'KEYWORD', 0, NULL, 100030);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (1000041, 100011, 1000039, 2, 'OPTIONAL', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (1000042, 100011, 1000041, 1, 'PARAMETER', 0, NULL, 100008, 100002);
INSERT INTO form_action (form_id, action_id, coverage, notes) SELECT 100011, id, 'FULL', NULL FROM action WHERE code = 'TAPE_PROG_VERIFY';
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, source_id, page) VALUES (100007, 100011, 1, 'Check a recording', 'Works like LOAD, without changing the memory.', 'VER "ABC"', NULL, 0, NULL, NULL);

-- = (STATEMENT)
INSERT INTO entry (id, layer_id, name, category_id, description, notes, usage_mode, no_errors) VALUES (100008, 2, '=', 1, 'Assignment: gives a variable the value of an expression.', 'The expression must be of the same type as the variable. There is no LET keyword. `=` means "assign": `I=I+1` increases I by 1.', 'BOTH', 0);
INSERT INTO entry_source (entry_id, source_id, page) VALUES (100008, 100001, '25');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, source_id, page, return_type_id, return_min, return_max, return_min_inclusive, return_max_inclusive, precedence, associativity, operator_class_id, evidence) VALUES (100012, 100008, 1, NULL, NULL, 'Variable = Numeric Expression', 100001, '25', NULL, NULL, NULL, 1, 1, NULL, NULL, NULL, NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (100009, 100012, 'variable', 'NONE', NULL, NULL, 'Variable that receives the value.', 'MANUAL');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (100010, 100012, 'expression', 'NONE', NULL, NULL, 'Value assigned.', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (1000043, 100012, NULL, 1, 'CHOICE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (1000044, 100012, 1000043, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (1000045, 100012, 1000044, 1, 'CHOICE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (1000046, 100012, 1000045, 1, 'PARAMETER', 0, NULL, 100009, 100005);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (1000047, 100012, 1000045, 2, 'PARAMETER', 0, NULL, 100009, 100007);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (1000048, 100012, 1000044, 2, 'KEYWORD', 0, NULL, 100053);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (1000049, 100012, 1000044, 3, 'PARAMETER', 0, NULL, 100010, 100003);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (1000050, 100012, 1000043, 2, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (1000051, 100012, 1000050, 1, 'CHOICE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (1000052, 100012, 1000051, 1, 'PARAMETER', 0, NULL, 100009, 100006);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (1000053, 100012, 1000051, 2, 'PARAMETER', 0, NULL, 100009, 100011);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (1000054, 100012, 1000050, 2, 'KEYWORD', 0, NULL, 100053);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (1000055, 100012, 1000050, 3, 'PARAMETER', 0, NULL, 100010, 100004);
INSERT INTO form_action (form_id, action_id, coverage, notes) SELECT 100012, id, 'FULL', NULL FROM action WHERE code = 'VAR_LET';
INSERT INTO entry_error (entry_id, form_id, parameter_id, error_code, operation, cause, verified, position) VALUES (100008, NULL, NULL, 'SYNTAX', 'ADD', 'The two sides have different types (number and string).', 0, 1);
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, source_id, page) VALUES (100008, 100012, 1, 'Increase a variable', 'I=I+1 adds 1 to I, so the program prints 1.', '10 I=0
20 I=I+1
30 PRINT I', '1', 0, NULL, NULL);
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, source_id, page) VALUES (100008, 100012, 2, 'Join strings', 'The two strings are joined and the result is stored in C$.', '10 A$="123":B$="456"
20 C$=A$+B$
30 PRINT C$', '123456', 0, 100001, '24');
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, source_id, page) VALUES (100008, 100012, 3, 'Character array', 'K$(1) is the memory L, so L$ holds the same string (source [8]).', '10 K$(0)="ADA":K$(1)="BOB"
20 PRINT K$(1);L$', 'BOBBOB', 0, NULL, NULL);

-- INPUT (STATEMENT)
INSERT INTO entry (id, layer_id, name, category_id, description, notes, usage_mode, no_errors) VALUES (100009, 2, 'INPUT', 1, 'Stops the program and reads values from the keyboard.', '[[AC]] does not end the wait for input; [[MODE]] [[0]] stops the program.', 'PROGRAM', 0);
INSERT INTO entry_source (entry_id, source_id, page) VALUES (100009, 100001, '51');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, source_id, page, return_type_id, return_min, return_max, return_min_inclusive, return_max_inclusive, precedence, associativity, operator_class_id, evidence) VALUES (100013, 100009, 1, NULL, 'For a number an expression or a variable can be typed (`14*25`, `X`).', 'INPUT variable string', 100001, '51', NULL, NULL, NULL, 1, 1, NULL, NULL, NULL, NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (100011, 100013, 'prompt', 'NONE', NULL, NULL, 'Text shown before the question mark.', 'MANUAL');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (100012, 100013, 'variable', 'NONE', NULL, NULL, 'Variable that receives the typed value.', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (1000056, 100013, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (1000057, 100013, 1000056, 1, 'KEYWORD', 0, NULL, 100001);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, separator, min_occ, max_occ) VALUES (1000058, 100013, 1000056, 2, 'REPEAT', 0, NULL, ',', 1, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (1000059, 100013, 1000058, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (1000060, 100013, 1000059, 1, 'OPTIONAL', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (1000061, 100013, 1000060, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (1000062, 100013, 1000061, 1, 'PARAMETER', 0, NULL, 100011, 100002);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (1000063, 100013, 1000061, 2, 'LITERAL', 1, NULL, ',');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (1000064, 100013, 1000059, 2, 'CHOICE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (1000065, 100013, 1000064, 1, 'PARAMETER', 0, NULL, 100012, 100005);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (1000066, 100013, 1000064, 2, 'PARAMETER', 0, NULL, 100012, 100006);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (1000067, 100013, 1000064, 3, 'PARAMETER', 0, NULL, 100012, 100007);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (1000068, 100013, 1000064, 4, 'PARAMETER', 0, NULL, 100012, 100011);
INSERT INTO form_action (form_id, action_id, coverage, notes) SELECT 100013, id, 'FULL', NULL FROM action WHERE code = 'IO_INPUT';
INSERT INTO entry_error (entry_id, form_id, parameter_id, error_code, operation, cause, verified, position) VALUES (100009, NULL, NULL, 'SYNTAX', 'ADD', 'Characters typed for a numeric variable (inferred: the manual only says that an error occurs; [[AC]] returns to the question mark).', 0, 1);
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, source_id, page) VALUES (100009, 100013, 1, 'Input with a message', 'Type `21` and press [[EXE]]: {{42}} is shown.', '10 INPUT "A=",A
20 PRINT A*2', 'A=?', 0, 100001, '51');

-- PRINT (STATEMENT)
INSERT INTO entry (id, layer_id, name, category_id, description, notes, usage_mode, no_errors) VALUES (100010, 2, 'PRINT', 1, 'Shows numbers and strings on the display.', 'With the printer on (MODE 7) the output is also printed.', 'BOTH', 0);
INSERT INTO entry_source (entry_id, source_id, page) VALUES (100010, 100001, '52');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, source_id, page, return_type_id, return_min, return_max, return_min_inclusive, return_max_inclusive, precedence, associativity, operator_class_id, evidence) VALUES (100014, 100010, 1, NULL, ''';'' shows the next item after the previous one; '','' shows it after the display has been cleared. The program stops with {{STOP}} on the display until [[EXE]] is pressed. A number is shown with a sign position, so `PRINT "N=";N` shows {{N= 15}}.', 'PRINT output control function {;|,} output element [{;|,} ...]', 100001, '52', NULL, NULL, NULL, 1, 1, NULL, NULL, NULL, NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (100013, 100014, 'position', 'TRUNCATE', NULL, NULL, 'Display position where the next item starts.', 'MANUAL');
INSERT INTO parameter_limit (parameter_id, minimum, maximum, notes, min_inclusive, max_inclusive, evidence) VALUES (100013, 0, 11, NULL, 1, 1, 'MANUAL');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (100014, 100014, 'item', 'NONE', NULL, NULL, 'Value or text to print.', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (1000069, 100014, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (1000070, 100014, 1000069, 1, 'KEYWORD', 0, NULL, 100002);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (1000071, 100014, 1000069, 2, 'CHOICE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (1000072, 100014, 1000071, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (1000073, 100014, 1000072, 1, 'KEYWORD', 0, NULL, 100003);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (1000074, 100014, 1000072, 2, 'PARAMETER', 0, NULL, 100013, 100003);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (1000075, 100014, 1000071, 2, 'PARAMETER', 0, NULL, 100014, 100003);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (1000076, 100014, 1000071, 3, 'PARAMETER', 0, NULL, 100014, 100004);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, separator, min_occ, max_occ) VALUES (1000077, 100014, 1000069, 3, 'REPEAT', 0, NULL, NULL, 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (1000078, 100014, 1000077, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (1000079, 100014, 1000078, 1, 'CHOICE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (1000080, 100014, 1000079, 1, 'LITERAL', 0, NULL, ';');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (1000081, 100014, 1000079, 2, 'LITERAL', 0, NULL, ',');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (1000082, 100014, 1000078, 2, 'CHOICE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (1000083, 100014, 1000082, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (1000084, 100014, 1000083, 1, 'KEYWORD', 0, NULL, 100003);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (1000085, 100014, 1000083, 2, 'PARAMETER', 0, NULL, 100013, 100003);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (1000086, 100014, 1000082, 2, 'PARAMETER', 0, NULL, 100014, 100003);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (1000087, 100014, 1000082, 3, 'PARAMETER', 0, NULL, 100014, 100004);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (1000088, 100014, 1000069, 4, 'OPTIONAL', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (1000089, 100014, 1000088, 1, 'CHOICE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (1000090, 100014, 1000089, 1, 'LITERAL', 0, NULL, ';');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (1000091, 100014, 1000089, 2, 'LITERAL', 0, NULL, ',');
INSERT INTO form_action (form_id, action_id, coverage, notes) SELECT 100014, id, 'FULL', NULL FROM action WHERE code = 'IO_PRINT';
INSERT INTO form_action (form_id, action_id, coverage, notes) SELECT 100014, id, 'FULL', 'CSR n' FROM action WHERE code = 'IO_POSITION';
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, source_id, page) VALUES (100010, 100014, 1, 'Text and number', 'The space is the sign position.', '10 N=15
20 PRINT "N=";N', 'N= 15', 0, 100001, '40');
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, source_id, page) VALUES (100010, 100014, 2, 'Position on the display', '{{3}} is shown, then {{9}} from position 5.', '10 X=3
20 PRINT X;CSR 5;X↑2', NULL, 0, 100001, '53');

-- GOTO (STATEMENT)
INSERT INTO entry (id, layer_id, name, category_id, description, notes, usage_mode, no_errors) VALUES (100011, 2, 'GOTO', 1, 'Jumps to a line, or to the start of another program area.', NULL, 'PROGRAM', 0);
INSERT INTO entry_source (entry_id, source_id, page) VALUES (100011, 100001, '35');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, source_id, page, return_type_id, return_min, return_max, return_min_inclusive, return_max_inclusive, precedence, associativity, operator_class_id, evidence) VALUES (100015, 100011, 1, 'Line', NULL, 'GOTO {line number | variable}', 100001, '35', NULL, NULL, NULL, 1, 1, NULL, NULL, NULL, NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (100015, 100015, 'line', 'TRUNCATE', 'UNDEFINED_LINE', 'ERROR', 'Target line number.', 'MANUAL');
INSERT INTO parameter_limit (parameter_id, minimum, maximum, notes, min_inclusive, max_inclusive, evidence) VALUES (100015, 1, 9999, NULL, 1, 1, 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (1000092, 100015, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (1000093, 100015, 1000092, 1, 'KEYWORD', 0, NULL, 100004);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (1000094, 100015, 1000092, 2, 'PARAMETER', 0, NULL, 100015, 100003);
INSERT INTO form_action (form_id, action_id, coverage, notes) SELECT 100015, id, 'FULL', 'Accepts an expression' FROM action WHERE code = 'FLOW_GOTO';
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, source_id, page, return_type_id, return_min, return_max, return_min_inclusive, return_max_inclusive, precedence, associativity, operator_class_id, evidence) VALUES (100016, 100011, 2, 'Program area', NULL, NULL, 100001, '35', NULL, NULL, NULL, 1, 1, NULL, NULL, NULL, NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (100016, 100016, 'area', 'TRUNCATE', NULL, NULL, 'Program area whose first line is the target.', 'MANUAL');
INSERT INTO parameter_limit (parameter_id, minimum, maximum, notes, min_inclusive, max_inclusive, evidence) VALUES (100016, 0, 9, NULL, 1, 1, 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (1000095, 100016, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (1000096, 100016, 1000095, 1, 'KEYWORD', 0, NULL, 100004);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (1000097, 100016, 1000095, 2, 'LITERAL', 0, NULL, '#');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (1000098, 100016, 1000095, 3, 'PARAMETER', 1, NULL, 100016, 100012);
INSERT INTO form_action (form_id, action_id, coverage, notes) SELECT 100016, id, 'PARTIAL', 'To the first line of program area P0-P9' FROM action WHERE code = 'FLOW_GOTO';
INSERT INTO entry_error (entry_id, form_id, parameter_id, error_code, operation, cause, verified, position) VALUES (100011, 100016, NULL, 'ARGUMENT', 'ADD', 'Program area outside 0-9 (inferred).', 0, 1);
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, source_id, page) VALUES (100011, 100015, 1, 'Computed jump', 'With A = 1, 2 or 3 the program goes on at line 100, 200 or 300.', '10 INPUT A
20 GOTO A*100', NULL, 0, 100001, '38');
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, source_id, page) VALUES (100011, 100016, 2, 'Another program area', 'Jumps to the first line of P5.', 'GOTO #5', NULL, 0, 100001, '35');

-- IF (STATEMENT)
INSERT INTO entry (id, layer_id, name, category_id, description, notes, usage_mode, no_errors) VALUES (100012, 2, 'IF', 1, 'Conditional jump or statement: if the comparison is false, the program goes on with the next line.', 'When the comparison is false the rest of the line is skipped as well.', 'PROGRAM', 0);
INSERT INTO entry_source (entry_id, source_id, page) VALUES (100012, 100001, '40');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, source_id, page, return_type_id, return_min, return_max, return_min_inclusive, return_max_inclusive, precedence, associativity, operator_class_id, evidence) VALUES (100017, 100012, 1, 'Jump', 'The condition is one comparison.', 'IF comparison THEN line number', 100001, '40', NULL, NULL, NULL, 1, 1, NULL, NULL, NULL, NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (100017, 100017, 'condition', 'NONE', NULL, NULL, 'Expression tested.', 'MANUAL');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (100018, 100017, 'line', 'TRUNCATE', 'UNDEFINED_LINE', 'ERROR', 'Line to jump to when the condition is true.', 'MANUAL');
INSERT INTO parameter_limit (parameter_id, minimum, maximum, notes, min_inclusive, max_inclusive, evidence) VALUES (100018, 1, 9999, NULL, 1, 1, 'MANUAL');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (100019, 100017, 'area', 'TRUNCATE', NULL, NULL, 'Program area whose first line is the jump target when the condition is true.', 'MANUAL');
INSERT INTO parameter_limit (parameter_id, minimum, maximum, notes, min_inclusive, max_inclusive, evidence) VALUES (100019, 0, 9, NULL, 1, 1, 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (1000099, 100017, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (1000100, 100017, 1000099, 1, 'KEYWORD', 0, NULL, 100005);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (1000101, 100017, 1000099, 2, 'PARAMETER', 0, NULL, 100017, 100009);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (1000102, 100017, 1000099, 3, 'KEYWORD', 0, NULL, 100006);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (1000103, 100017, 1000099, 4, 'CHOICE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (1000104, 100017, 1000103, 1, 'PARAMETER', 0, NULL, 100018, 100003);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (1000105, 100017, 1000103, 2, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (1000106, 100017, 1000105, 1, 'LITERAL', 0, NULL, '#');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (1000107, 100017, 1000105, 2, 'PARAMETER', 1, NULL, 100019, 100012);
INSERT INTO form_action (form_id, action_id, coverage, notes) SELECT 100017, id, 'FULL', 'No ELSE' FROM action WHERE code = 'FLOW_IF';
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, source_id, page, return_type_id, return_min, return_max, return_min_inclusive, return_max_inclusive, precedence, associativity, operator_class_id, evidence) VALUES (100018, 100012, 2, 'Statement', 'The condition is one comparison; the statement is a command or an assignment.', 'IF comparison ; command', 100001, '40', NULL, NULL, NULL, 1, 1, NULL, NULL, NULL, NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (100020, 100018, 'condition', 'NONE', NULL, NULL, 'Expression tested.', 'MANUAL');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (100021, 100018, 'statement', 'NONE', NULL, NULL, 'Statement run when the condition is true.', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (1000108, 100018, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (1000109, 100018, 1000108, 1, 'KEYWORD', 0, NULL, 100005);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (1000110, 100018, 1000108, 2, 'PARAMETER', 0, NULL, 100020, 100009);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (1000111, 100018, 1000108, 3, 'LITERAL', 0, NULL, ';');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (1000112, 100018, 1000108, 4, 'PARAMETER', 0, NULL, 100021, 100010);
INSERT INTO form_action (form_id, action_id, coverage, notes) SELECT 100018, id, 'FULL', 'No ELSE' FROM action WHERE code = 'FLOW_IF';
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, source_id, page) VALUES (100012, 100017, 1, 'Conditional jump', 'Type 15: {{LARGE}} is shown.', '10 INPUT A
20 IF A>10 THEN 50
30 PRINT "SMALL"
40 END
50 PRINT "LARGE"', NULL, 0, NULL, NULL);
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, source_id, page) VALUES (100012, 100018, 2, 'Conditional statement', 'B gets the value of A when A is greater.', '70 IF A>B;B=A', NULL, 0, 100001, '41');

-- GOSUB (STATEMENT)
INSERT INTO entry (id, layer_id, name, category_id, description, notes, usage_mode, no_errors) VALUES (100013, 2, 'GOSUB', 1, 'Calls a subroutine; RETURN goes back to the statement after GOSUB.', 'Up to 8 levels.', 'PROGRAM', 0);
INSERT INTO entry_source (entry_id, source_id, page) VALUES (100013, 100001, '56');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, source_id, page, return_type_id, return_min, return_max, return_min_inclusive, return_max_inclusive, precedence, associativity, operator_class_id, evidence) VALUES (100019, 100013, 1, 'Line', NULL, 'GOSUB {line number | variable}', 100001, '56', NULL, NULL, NULL, 1, 1, NULL, NULL, NULL, NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (100022, 100019, 'line', 'TRUNCATE', 'UNDEFINED_LINE', 'ERROR', 'Target line number.', 'MANUAL');
INSERT INTO parameter_limit (parameter_id, minimum, maximum, notes, min_inclusive, max_inclusive, evidence) VALUES (100022, 1, 9999, NULL, 1, 1, 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (1000113, 100019, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (1000114, 100019, 1000113, 1, 'KEYWORD', 0, NULL, 100007);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (1000115, 100019, 1000113, 2, 'PARAMETER', 0, NULL, 100022, 100003);
INSERT INTO form_action (form_id, action_id, coverage, notes) SELECT 100019, id, 'FULL', 'Accepts an expression' FROM action WHERE code = 'FLOW_GOSUB';
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, source_id, page, return_type_id, return_min, return_max, return_min_inclusive, return_max_inclusive, precedence, associativity, operator_class_id, evidence) VALUES (100020, 100013, 2, 'Program area', NULL, NULL, 100001, '56', NULL, NULL, NULL, 1, 1, NULL, NULL, NULL, NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (100023, 100020, 'area', 'TRUNCATE', NULL, NULL, 'Program area whose first line is the target.', 'MANUAL');
INSERT INTO parameter_limit (parameter_id, minimum, maximum, notes, min_inclusive, max_inclusive, evidence) VALUES (100023, 0, 9, NULL, 1, 1, 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (1000116, 100020, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (1000117, 100020, 1000116, 1, 'KEYWORD', 0, NULL, 100007);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (1000118, 100020, 1000116, 2, 'LITERAL', 0, NULL, '#');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (1000119, 100020, 1000116, 3, 'PARAMETER', 1, NULL, 100023, 100012);
INSERT INTO form_action (form_id, action_id, coverage, notes) SELECT 100020, id, 'PARTIAL', 'Subroutine at the start of program area P0-P9' FROM action WHERE code = 'FLOW_GOSUB';
INSERT INTO entry_error (entry_id, form_id, parameter_id, error_code, operation, cause, verified, position) VALUES (100013, NULL, NULL, 'NESTING', 'ADD', 'More than 8 subroutine levels.', 0, 1);
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, source_id, page) VALUES (100013, 100019, 1, 'Call a subroutine', 'The subroutine at line 100 squares A, then line 30 prints 4.', '10 A=2
20 GOSUB 100
30 PRINT A
40 END
100 A=A*A
110 RETURN', '4', 0, NULL, NULL);
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, source_id, page) VALUES (100013, 100020, 2, 'Subroutine in another area', 'Calls the subroutine that starts at the first line of program area P1, which must end with RETURN.', '10 GOSUB #1
20 PRINT "BACK"
30 END', NULL, 0, NULL, NULL);

-- RETURN (STATEMENT)
INSERT INTO entry (id, layer_id, name, category_id, description, notes, usage_mode, no_errors) VALUES (100014, 2, 'RETURN', 1, 'Ends a subroutine and goes back to the statement after the GOSUB.', NULL, 'PROGRAM', 0);
INSERT INTO entry_source (entry_id, source_id, page) VALUES (100014, 100001, '56');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, source_id, page, return_type_id, return_min, return_max, return_min_inclusive, return_max_inclusive, precedence, associativity, operator_class_id, evidence) VALUES (100021, 100014, 1, NULL, NULL, 'RETURN', 100001, '56', NULL, NULL, NULL, 1, 1, NULL, NULL, NULL, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (1000120, 100021, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (1000121, 100021, 1000120, 1, 'KEYWORD', 0, NULL, 100008);
INSERT INTO form_action (form_id, action_id, coverage, notes) SELECT 100021, id, 'FULL', NULL FROM action WHERE code = 'FLOW_RETURN';
INSERT INTO entry_error (entry_id, form_id, parameter_id, error_code, operation, cause, verified, position) VALUES (100014, NULL, NULL, 'NESTING', 'ADD', 'RETURN without GOSUB (manual; the PokecomGO2 simulator gives error 2).', 0, 1);
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, source_id, page) VALUES (100014, 100021, 1, 'End of a subroutine', 'The subroutine prints SUB, then RETURN goes back to line 20, which prints BACK.', '10 GOSUB 100
20 PRINT "BACK"
30 END
100 PRINT "SUB"
110 RETURN', 'SUB
BACK', 0, NULL, NULL);

-- FOR...TO...STEP (STATEMENT)
INSERT INTO entry (id, layer_id, name, category_id, description, notes, usage_mode, no_errors) VALUES (100015, 2, 'FOR...TO...STEP', 1, 'Starts a loop: the variable goes from the start value to the end value in steps of the given increment.', 'The loop is repeated `[(e2-e1)/e3]+1` times. Up to 4 nested loops; a loop can be left with a jump but not entered. Numbers are decimal inside, so steps like 0.01 add up exactly.', 'PROGRAM', 0);
INSERT INTO entry_source (entry_id, source_id, page) VALUES (100015, 100001, '45');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, source_id, page, return_type_id, return_min, return_max, return_min_inclusive, return_max_inclusive, precedence, associativity, operator_class_id, evidence) VALUES (100022, 100015, 1, NULL, 'To count down the increment must be negative (`STEP -1`).', 'FOR v=e1 TO e2 [STEP e3]', 100001, '45', NULL, NULL, NULL, 1, 1, NULL, NULL, NULL, NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (100024, 100022, 'var', 'NONE', NULL, NULL, 'Loop control variable.', 'MANUAL');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (100025, 100022, 'start', 'NONE', NULL, NULL, 'Initial value.', 'MANUAL');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (100026, 100022, 'limit', 'NONE', NULL, NULL, 'Final value.', 'MANUAL');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (100027, 100022, 'incr', 'NONE', NULL, NULL, 'Increment; defaults to 1 if STEP is omitted.', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (1000122, 100022, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (1000123, 100022, 1000122, 1, 'KEYWORD', 0, NULL, 100009);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (1000124, 100022, 1000122, 2, 'PARAMETER', 0, NULL, 100024, 100005);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (1000125, 100022, 1000122, 3, 'KEYWORD', 0, NULL, 100053);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (1000126, 100022, 1000122, 4, 'PARAMETER', 0, NULL, 100025, 100003);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (1000127, 100022, 1000122, 5, 'KEYWORD', 0, NULL, 100010);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (1000128, 100022, 1000122, 6, 'PARAMETER', 0, NULL, 100026, 100003);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (1000129, 100022, 1000122, 7, 'OPTIONAL', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (1000130, 100022, 1000129, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (1000131, 100022, 1000130, 1, 'KEYWORD', 0, NULL, 100011);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (1000132, 100022, 1000130, 2, 'PARAMETER', 0, NULL, 100027, 100003);
INSERT INTO form_action (form_id, action_id, coverage, notes) SELECT 100022, id, 'FULL', NULL FROM action WHERE code = 'FLOW_FOR';
INSERT INTO entry_error (entry_id, form_id, parameter_id, error_code, operation, cause, verified, position) VALUES (100015, NULL, NULL, 'NESTING', 'ADD', 'More than 4 nested FOR loops (manual; the FOR stack of source [7] has 4 places). The PokecomGO2 simulator has no limit.', 0, 1);
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, source_id, page) VALUES (100015, 100022, 1, 'Sum of squares', 'Adds the squares of 1 to 10 and prints the total.', '10 B=0
20 FOR I=1 TO 10
30 B=B+I↑2
40 NEXT I
50 PRINT B', '385', 0, NULL, NULL);
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, source_id, page) VALUES (100015, 100022, 2, 'Count down', 'A negative increment counts down from 3 to 1.', '10 FOR I=3 TO 1 STEP -1
20 PRINT I
30 NEXT I', '3
2
1', 0, NULL, NULL);
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, source_id, page) VALUES (100015, 100022, 3, 'Body executed at least once', 'The end value is smaller than the start, but the body runs once (so in the PokecomGO2 simulator, source [9]).', '10 FOR I=5 TO 1
20 PRINT I
30 NEXT I
40 PRINT "FINE"', '5
FINE', 0, NULL, NULL);
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, source_id, page) VALUES (100015, 100022, 4, 'Changing the loop variable', 'NEXT adds 1 to the changed value; after 10 the loop ends (so in PokecomGO2 [9]).', '10 FOR I=1 TO 10
20 I=I+4
30 PRINT I
40 NEXT I', '5
10', 0, NULL, NULL);

-- NEXT (STATEMENT)
INSERT INTO entry (id, layer_id, name, category_id, description, notes, usage_mode, no_errors) VALUES (100016, 2, 'NEXT', 1, 'Ends a FOR loop: if the variable plus the increment does not pass the end value, the loop is repeated.', NULL, 'PROGRAM', 0);
INSERT INTO entry_source (entry_id, source_id, page) VALUES (100016, 100001, '45');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, source_id, page, return_type_id, return_min, return_max, return_min_inclusive, return_max_inclusive, precedence, associativity, operator_class_id, evidence) VALUES (100023, 100016, 1, NULL, NULL, 'NEXT v', 100001, '45', NULL, NULL, NULL, 1, 1, NULL, NULL, NULL, NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (100028, 100023, 'var', 'NONE', NULL, NULL, 'Loop control variable.', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (1000133, 100023, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (1000134, 100023, 1000133, 1, 'KEYWORD', 0, NULL, 100012);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (1000135, 100023, 1000133, 2, 'PARAMETER', 0, NULL, 100028, 100005);
INSERT INTO form_action (form_id, action_id, coverage, notes) SELECT 100023, id, 'FULL', NULL FROM action WHERE code = 'FLOW_NEXT';
INSERT INTO entry_error (entry_id, form_id, parameter_id, error_code, operation, cause, verified, position) VALUES (100016, NULL, NULL, 'NESTING', 'ADD', 'NEXT outside a FOR loop (manual; the PokecomGO2 simulator gives error 2).', 0, 1);
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, source_id, page) VALUES (100016, 100023, 1, 'Steps of 2', 'NEXT adds the increment of 2, so the odd numbers from 1 to 9 are printed.', '10 FOR I=1 TO 10 STEP 2
20 PRINT I;
30 NEXT I', '1 3 5 7 9', 0, NULL, NULL);

-- STOP (STATEMENT)
INSERT INTO entry (id, layer_id, name, category_id, description, notes, usage_mode, no_errors) VALUES (100017, 2, 'STOP', 1, 'Stops the program for a while: [[EXE]] continues it.', 'No error is known: it has no argument and the error list of the manual [12] gives no cause for it (inferred, not tested).', 'PROGRAM', 1);
INSERT INTO entry_source (entry_id, source_id, page) VALUES (100017, 100001, '33');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, source_id, page, return_type_id, return_min, return_max, return_min_inclusive, return_max_inclusive, precedence, associativity, operator_class_id, evidence) VALUES (100024, 100017, 1, NULL, NULL, 'STOP', 100001, '33', NULL, NULL, NULL, 1, 1, NULL, NULL, NULL, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (1000136, 100024, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (1000137, 100024, 1000136, 1, 'KEYWORD', 0, NULL, 100013);
INSERT INTO form_action (form_id, action_id, coverage, notes) SELECT 100024, id, 'FULL', NULL FROM action WHERE code = 'FLOW_STOP';
INSERT INTO form_action (form_id, action_id, coverage, notes) SELECT 100024, id, 'PARTIAL', 'With the [[EXE]] key' FROM action WHERE code = 'FLOW_CONTINUE';
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, source_id, page) VALUES (100017, 100024, 1, 'Pause', '[[EXE]] continues and shows {{B}}.', '10 PRINT "A"
20 STOP
30 PRINT "B"', 'A', 0, NULL, NULL);

-- END (STATEMENT)
INSERT INTO entry (id, layer_id, name, category_id, description, notes, usage_mode, no_errors) VALUES (100018, 2, 'END', 1, 'Ends the program; it cannot be continued with [[EXE]].', 'It can be omitted at the end of a program, but it marks where the subroutines begin.

No error is known: it has no argument and the error list of the manual [12] gives no cause for it (inferred, not tested).', 'PROGRAM', 1);
INSERT INTO entry_source (entry_id, source_id, page) VALUES (100018, 100001, '26');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, source_id, page, return_type_id, return_min, return_max, return_min_inclusive, return_max_inclusive, precedence, associativity, operator_class_id, evidence) VALUES (100025, 100018, 1, NULL, NULL, 'END', 100001, '26', NULL, NULL, NULL, 1, 1, NULL, NULL, NULL, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (1000138, 100025, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (1000139, 100025, 1000138, 1, 'KEYWORD', 0, NULL, 100014);
INSERT INTO form_action (form_id, action_id, coverage, notes) SELECT 100025, id, 'FULL', NULL FROM action WHERE code = 'FLOW_END';
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, source_id, page) VALUES (100018, 100025, 1, 'End before the subroutines', 'The subroutine prints 1 when called; END at line 20 keeps the program from running it a second time.', '10 GOSUB 100
20 END
100 PRINT 1
110 RETURN', '1', 0, NULL, NULL);

-- VAC (STATEMENT)
INSERT INTO entry (id, layer_id, name, category_id, description, notes, usage_mode, no_errors) VALUES (100019, 2, 'VAC', 1, 'Clears all variables (sets them to 0).', 'It cannot be used in a multistatement.', 'BOTH', 0);
INSERT INTO entry_source (entry_id, source_id, page) VALUES (100019, 100001, '38');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, source_id, page, return_type_id, return_min, return_max, return_min_inclusive, return_max_inclusive, precedence, associativity, operator_class_id, evidence) VALUES (100026, 100019, 1, NULL, NULL, 'VAC', 100001, '38', NULL, NULL, NULL, 1, 1, NULL, NULL, NULL, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (1000140, 100026, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (1000141, 100026, 1000140, 1, 'KEYWORD', 0, NULL, 100015);
INSERT INTO form_action (form_id, action_id, coverage, notes) SELECT 100026, id, 'FULL', NULL FROM action WHERE code = 'VAR_CLEAR';
INSERT INTO entry_error (entry_id, form_id, parameter_id, error_code, operation, cause, verified, position) VALUES (100019, NULL, NULL, 'SYNTAX', 'ADD', 'Written in a multistatement (the manual [1] says it cannot be used there; the error is inferred).', 0, 1);
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, source_id, page) VALUES (100019, 100026, 1, 'Clear the variables', 'VAC sets A back to 0, so the program prints 0.', '10 A=5
20 VAC
30 PRINT A', '0', 0, NULL, NULL);

-- MODE (STATEMENT)
INSERT INTO entry (id, layer_id, name, category_id, description, notes, usage_mode, no_errors) VALUES (100020, 2, 'MODE', 1, 'Chooses the angle unit, or switches the printer on and off.', 'With the [[MODE]] key, [[MODE]] [[0]] (RUN), [[1]] (WRT), [[2]] and [[3]] (trace on and off) and [[MODE]] [[.]] (extension, small letters and symbols) are key operations. After `MODE 7`, write `MODE 8` before the end of the program.', 'BOTH', 0);
INSERT INTO entry_source (entry_id, source_id, page) VALUES (100020, 100001, '47');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, source_id, page, return_type_id, return_min, return_max, return_min_inclusive, return_max_inclusive, precedence, associativity, operator_class_id, evidence) VALUES (100027, 100020, 1, 'Angle unit', NULL, 'MODE {4|5|6}', 100001, '47', NULL, NULL, NULL, 1, 1, NULL, NULL, NULL, NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (100029, 100027, 'unit', 'NONE', NULL, NULL, 'Number selecting the angle unit.', 'MANUAL');
INSERT INTO allowed_value (parameter_id, value, meaning, evidence) VALUES (100029, '4', 'degrees', 'MANUAL');
INSERT INTO allowed_value (parameter_id, value, meaning, evidence) VALUES (100029, '5', 'radians', 'MANUAL');
INSERT INTO allowed_value (parameter_id, value, meaning, evidence) VALUES (100029, '6', 'gradians', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (1000142, 100027, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (1000143, 100027, 1000142, 1, 'KEYWORD', 0, NULL, 100019);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (1000144, 100027, 1000142, 2, 'PARAMETER', 0, NULL, 100029, 100001);
INSERT INTO form_action (form_id, action_id, coverage, notes) SELECT 100027, id, 'FULL', NULL FROM action WHERE code = 'MATH_ANGLE_UNIT';
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, source_id, page, return_type_id, return_min, return_max, return_min_inclusive, return_max_inclusive, precedence, associativity, operator_class_id, evidence) VALUES (100028, 100020, 2, 'Printer', NULL, NULL, 100001, '47', NULL, NULL, NULL, 1, 1, NULL, NULL, NULL, NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (100030, 100028, 'printer', 'NONE', NULL, NULL, 'Number switching printing on or off.', 'MANUAL');
INSERT INTO allowed_value (parameter_id, value, meaning, evidence) VALUES (100030, '7', 'printing on (PRT)', 'MANUAL');
INSERT INTO allowed_value (parameter_id, value, meaning, evidence) VALUES (100030, '8', 'printing off', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (1000145, 100028, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (1000146, 100028, 1000145, 1, 'KEYWORD', 0, NULL, 100019);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (1000147, 100028, 1000145, 2, 'PARAMETER', 0, NULL, 100030, 100001);
INSERT INTO form_action (form_id, action_id, coverage, notes) SELECT 100028, id, 'FULL', 'MODE 7' FROM action WHERE code = 'HW_PRINTER_ON';
INSERT INTO form_action (form_id, action_id, coverage, notes) SELECT 100028, id, 'FULL', 'MODE 8' FROM action WHERE code = 'HW_PRINTER_OFF';
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, source_id, page) VALUES (100020, 100027, 1, 'Degrees', 'MODE 4 selects degrees, so SIN 30 is 0.5.', '10 MODE 4
20 PRINT SIN 30', '0.5', 0, 100001, '62');
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, source_id, page) VALUES (100020, 100028, 2, 'Print a result', 'A is printed too.', '100 MODE 7
110 PRINT A
120 MODE 8', NULL, 0, 100001, '64');

-- SET (STATEMENT)
INSERT INTO entry (id, layer_id, name, category_id, description, notes, usage_mode, no_errors) VALUES (100021, 2, 'SET', 1, 'Chooses how many significant digits or decimal places the numbers are shown with.', 'SET E n: n significant digits (SET E0 gives 8); SET F n: n decimal places; SET N: back to normal. Only the display is rounded: the value in memory does not change.', 'BOTH', 0);
INSERT INTO entry_source (entry_id, source_id, page) VALUES (100021, 100001, '54');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, source_id, page, return_type_id, return_min, return_max, return_min_inclusive, return_max_inclusive, precedence, associativity, operator_class_id, evidence) VALUES (100029, 100021, 1, NULL, NULL, 'SET {En|Fn|N}', 100001, '54', NULL, NULL, NULL, 1, 1, NULL, NULL, NULL, NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (100031, 100029, 'digits', 'NONE', NULL, NULL, 'Number of significant digits or decimal places.', 'MANUAL');
INSERT INTO parameter_limit (parameter_id, minimum, maximum, notes, min_inclusive, max_inclusive, evidence) VALUES (100031, 0, 9, NULL, 1, 1, 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (1000148, 100029, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (1000149, 100029, 1000148, 1, 'KEYWORD', 0, NULL, 100020);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (1000150, 100029, 1000148, 2, 'CHOICE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (1000151, 100029, 1000150, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (1000152, 100029, 1000151, 1, 'LITERAL', 0, NULL, 'E');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (1000153, 100029, 1000151, 2, 'PARAMETER', 1, NULL, 100031, 100001);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (1000154, 100029, 1000150, 2, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (1000155, 100029, 1000154, 1, 'LITERAL', 0, NULL, 'F');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (1000156, 100029, 1000154, 2, 'PARAMETER', 1, NULL, 100031, 100001);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (1000157, 100029, 1000150, 3, 'LITERAL', 0, NULL, 'N');
INSERT INTO form_action (form_id, action_id, coverage, notes) SELECT 100029, id, 'FULL', NULL FROM action WHERE code = 'IO_FORMAT';
INSERT INTO entry_error (entry_id, form_id, parameter_id, error_code, operation, cause, verified, position) VALUES (100021, NULL, NULL, 'ARGUMENT', 'ADD', 'digits outside 0-9 (inferred).', 0, 1);
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, source_id, page) VALUES (100021, 100029, 1, 'Significant digits', 'Shows 100/6 with 4 significant digits.', 'SET E4
100/6', '1.667E01', 0, 100001, '20');
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, source_id, page) VALUES (100021, 100029, 2, 'Decimal places', 'Shows 123/7 with 2 decimal places.', 'SET F2
123/7', '17.57', 0, 100001, '20');
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, source_id, page) VALUES (100021, 100029, 3, 'Back to normal', 'SET N goes back to the normal display of 1/3.', 'SET N
1/3', '0.3333333333', 0, 100001, '20');

-- PUT (STATEMENT)
INSERT INTO entry (id, layer_id, name, category_id, description, notes, usage_mode, no_errors) VALUES (100022, 2, 'PUT', 1, 'Records variables on tape.', 'The variables are recorded without their names. The tape format is in the dossier (source [7]).', 'BOTH', 0);
INSERT INTO entry_source (entry_id, source_id, page) VALUES (100022, 100001, '64');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, source_id, page, return_type_id, return_min, return_max, return_min_inclusive, return_max_inclusive, precedence, associativity, operator_class_id, evidence) VALUES (100030, 100022, 1, NULL, NULL, 'PUT ["filename"] variable', 100001, '64', NULL, NULL, NULL, 1, 1, NULL, NULL, NULL, NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (100032, 100030, 'filename', 'NONE', NULL, NULL, 'Name of the file or program.', 'MANUAL');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (100033, 100030, 'first', 'NONE', NULL, NULL, 'First variable; with $, write it first.', 'MANUAL');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (100034, 100030, 'last', 'NONE', NULL, NULL, 'Last variable: all the memories from the first to the last are recorded.', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (1000158, 100030, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (1000159, 100030, 1000158, 1, 'KEYWORD', 0, NULL, 100028);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (1000160, 100030, 1000158, 2, 'OPTIONAL', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (1000161, 100030, 1000160, 1, 'PARAMETER', 0, NULL, 100032, 100002);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (1000162, 100030, 1000158, 3, 'PARAMETER', 0, NULL, 100033, 100008);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (1000163, 100030, 1000158, 4, 'OPTIONAL', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (1000164, 100030, 1000163, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (1000165, 100030, 1000164, 1, 'LITERAL', 0, NULL, ',');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (1000166, 100030, 1000164, 2, 'PARAMETER', 0, NULL, 100034, 100008);
INSERT INTO form_action (form_id, action_id, coverage, notes) SELECT 100030, id, 'FULL', NULL FROM action WHERE code = 'TAPE_DATA_SAVE';
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, source_id, page) VALUES (100022, 100030, 1, 'Record variables', 'Records the variables from A to Z.', 'PUT "1-2" A,Z', NULL, 0, 100001, '64');
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, source_id, page) VALUES (100022, 100030, 2, 'Record $ and an array', '$ must come first.', 'PUT "DT" $,A,Z(10)', NULL, 0, 100001, '64');

-- GET (STATEMENT)
INSERT INTO entry (id, layer_id, name, category_id, description, notes, usage_mode, no_errors) VALUES (100023, 2, 'GET', 1, 'Loads variables from tape.', NULL, 'BOTH', 0);
INSERT INTO entry_source (entry_id, source_id, page) VALUES (100023, 100001, '64');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, source_id, page, return_type_id, return_min, return_max, return_min_inclusive, return_max_inclusive, precedence, associativity, operator_class_id, evidence) VALUES (100031, 100023, 1, NULL, NULL, 'GET ["filename"] variable', 100001, '64', NULL, NULL, NULL, 1, 1, NULL, NULL, NULL, NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (100035, 100031, 'filename', 'NONE', NULL, NULL, 'Name of the file or program.', 'MANUAL');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (100036, 100031, 'first', 'NONE', NULL, NULL, 'First variable that receives data.', 'MANUAL');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (100037, 100031, 'last', 'NONE', NULL, NULL, 'Last variable that receives data.', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (1000167, 100031, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (1000168, 100031, 1000167, 1, 'KEYWORD', 0, NULL, 100029);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (1000169, 100031, 1000167, 2, 'OPTIONAL', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (1000170, 100031, 1000169, 1, 'PARAMETER', 0, NULL, 100035, 100002);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (1000171, 100031, 1000167, 3, 'PARAMETER', 0, NULL, 100036, 100008);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (1000172, 100031, 1000167, 4, 'OPTIONAL', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (1000173, 100031, 1000172, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (1000174, 100031, 1000173, 1, 'LITERAL', 0, NULL, ',');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (1000175, 100031, 1000173, 2, 'PARAMETER', 0, NULL, 100037, 100008);
INSERT INTO form_action (form_id, action_id, coverage, notes) SELECT 100031, id, 'FULL', NULL FROM action WHERE code = 'TAPE_DATA_LOAD';
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, source_id, page) VALUES (100023, 100031, 1, 'Load variables', 'Loads the variables from A to Z.', 'GET "1-2" A,Z', NULL, 0, NULL, NULL);

-- KEY (FUNCTION)
INSERT INTO entry (id, layer_id, name, category_id, description, notes, usage_mode, no_errors) VALUES (100024, 2, 'KEY', 3, 'Character of the key being pressed, without waiting; empty if no key is pressed.', 'Used as `character variable = KEY`.

No error is known: it has no argument and the error list of the manual [12] gives no cause for it (inferred, not tested).', 'BOTH', 1);
INSERT INTO entry_source (entry_id, source_id, page) VALUES (100024, 100001, '52');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, source_id, page, return_type_id, return_min, return_max, return_min_inclusive, return_max_inclusive, precedence, associativity, operator_class_id, evidence) VALUES (100032, 100024, 1, NULL, NULL, 'Character variable = KEY', 100001, '52', 100002, NULL, NULL, 1, 1, NULL, NULL, NULL, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (1000176, 100032, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (1000177, 100032, 1000176, 1, 'KEYWORD', 0, NULL, 100022);
INSERT INTO form_action (form_id, action_id, coverage, notes) SELECT 100032, id, 'FULL', NULL FROM action WHERE code = 'IO_KEY';
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, source_id, page) VALUES (100024, 100032, 1, 'Wait for a key', 'Line 10 repeats until a key is pressed.', '10 A$=KEY:IF A$="" THEN 10
20 PRINT A$', NULL, 0, 100001, '52');

-- CSR (FUNCTION)
INSERT INTO entry (id, layer_id, name, category_id, description, notes, usage_mode, no_errors) VALUES (100025, 2, 'CSR', 3, 'Inside PRINT: shows the next item from the given position of the display.', 'After CSR n, '';'' shows the next item from position n; '','' shows nothing until the display is cleared.', 'BOTH', 0);
INSERT INTO entry_source (entry_id, source_id, page) VALUES (100025, 100001, '53');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, source_id, page, return_type_id, return_min, return_max, return_min_inclusive, return_max_inclusive, precedence, associativity, operator_class_id, evidence, returns_value) VALUES (100033, 100025, 1, NULL, NULL, 'CSR n {;|,}', 100001, '53', NULL, NULL, NULL, 1, 1, NULL, NULL, NULL, NULL, 0);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (100038, 100033, 'position', 'TRUNCATE', NULL, NULL, 'Display position where the next item starts.', 'MANUAL');
INSERT INTO parameter_limit (parameter_id, minimum, maximum, notes, min_inclusive, max_inclusive, evidence) VALUES (100038, 0, 11, NULL, 1, 1, 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (1000178, 100033, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (1000179, 100033, 1000178, 1, 'KEYWORD', 0, NULL, 100003);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (1000180, 100033, 1000178, 2, 'PARAMETER', 0, NULL, 100038, 100003);
INSERT INTO form_action (form_id, action_id, coverage, notes) SELECT 100033, id, 'FULL', NULL FROM action WHERE code = 'IO_POSITION';
INSERT INTO entry_error (entry_id, form_id, parameter_id, error_code, operation, cause, verified, position) VALUES (100025, NULL, NULL, 'ARGUMENT', 'ADD', 'Position outside 0-11 (inferred).', 0, 1);
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, source_id, page) VALUES (100025, 100033, 1, 'Position', '{{A}} is shown at position 5.', 'PRINT CSR 5;"A"', NULL, 0, NULL, NULL);

-- LEN (FUNCTION)
INSERT INTO entry (id, layer_id, name, category_id, description, notes, usage_mode, no_errors) VALUES (100026, 2, 'LEN', 3, 'Number of characters of a character variable.', NULL, 'BOTH', 0);
INSERT INTO entry_source (entry_id, source_id, page) VALUES (100026, 100001, '55');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, source_id, page, return_type_id, return_min, return_max, return_min_inclusive, return_max_inclusive, precedence, associativity, operator_class_id, evidence) VALUES (100034, 100026, 1, NULL, NULL, 'LEN (character variable)', 100001, '55', 100001, 0, 30, 1, 1, NULL, NULL, NULL, 'MANUAL');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (100039, 100034, 'string', 'NONE', NULL, NULL, 'String to examine.', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (1000181, 100034, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (1000182, 100034, 1000181, 1, 'KEYWORD', 0, NULL, 100023);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (1000183, 100034, 1000181, 2, 'PARAMETER', 1, NULL, 100039, 100006);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (1000184, 100034, 1000181, 3, 'LITERAL', 1, NULL, ')');
INSERT INTO form_action (form_id, action_id, coverage, notes) SELECT 100034, id, 'FULL', NULL FROM action WHERE code = 'STR_LEN';
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, source_id, page) VALUES (100026, 100034, 1, 'Length', 'LEN counts the 5 characters of C$.', '10 C$="ABCDE"
20 D=LEN(C$)
30 PRINT D', '5', 0, NULL, NULL);

-- MID (FUNCTION)
INSERT INTO entry (id, layer_id, name, category_id, description, notes, usage_mode, no_errors) VALUES (100027, 2, 'MID', 3, 'Part of the exclusive character variable $.', 'Without the count, all the characters up to the end are taken. With $="ABCDEFGHIJ": `MID(3,4)` = CDEF, `MID(1,2)` = AB, `MID(5)` = EFGHIJ.', 'BOTH', 0);
INSERT INTO entry_source (entry_id, source_id, page) VALUES (100027, 100001, '55');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, source_id, page, return_type_id, return_min, return_max, return_min_inclusive, return_max_inclusive, precedence, associativity, operator_class_id, evidence) VALUES (100035, 100027, 1, NULL, NULL, 'MID (m [, n])', 100001, '55', 100002, NULL, NULL, 1, 1, NULL, NULL, NULL, NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (100040, 100035, 'start', 'TRUNCATE', NULL, NULL, 'Position of the first character, counted from 1.', 'MANUAL');
INSERT INTO parameter_limit (parameter_id, minimum, maximum, notes, min_inclusive, max_inclusive, evidence) VALUES (100040, 1, 30, NULL, 1, 1, 'MANUAL');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (100041, 100035, 'count', 'TRUNCATE', NULL, NULL, 'Number of characters.', 'MANUAL');
INSERT INTO parameter_limit (parameter_id, minimum, maximum, notes, min_inclusive, max_inclusive, evidence) VALUES (100041, 1, 30, NULL, 1, 1, 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (1000185, 100035, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (1000186, 100035, 1000185, 1, 'KEYWORD', 0, NULL, 100024);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (1000187, 100035, 1000185, 2, 'PARAMETER', 1, NULL, 100040, 100003);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (1000188, 100035, 1000185, 3, 'OPTIONAL', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (1000189, 100035, 1000188, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (1000190, 100035, 1000189, 1, 'LITERAL', 1, NULL, ',');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (1000191, 100035, 1000189, 2, 'PARAMETER', 1, NULL, 100041, 100003);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (1000192, 100035, 1000185, 4, 'LITERAL', 1, NULL, ')');
INSERT INTO form_action (form_id, action_id, coverage, notes) SELECT 100035, id, 'PARTIAL', 'Only on the exclusive variable $' FROM action WHERE code = 'STR_SUBSTRING';
INSERT INTO entry_error (entry_id, form_id, parameter_id, error_code, operation, cause, verified, position) VALUES (100027, NULL, NULL, 'ARGUMENT', 'ADD', 'start or count outside 1-30, or start+count greater than the number of characters plus 1 (inferred).', 0, 1);
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, source_id, page) VALUES (100027, 100035, 1, 'Part of $', 'MID(3,4) takes 4 characters of $ starting from the third.', '10 $="ABCDEFGHIJ"
20 PRINT MID(3,4)', 'CDEF', 0, 100001, '55');
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, source_id, page) VALUES (100027, 100035, 2, 'To the end', 'MID(5) takes all the characters of $ from the fifth on.', '10 $="ABCDEFGHIJ"
20 PRINT MID(5)', 'EFGHIJ', 0, 100001, '55');

-- VAL (FUNCTION)
INSERT INTO entry (id, layer_id, name, category_id, description, notes, usage_mode, no_errors) VALUES (100028, 2, 'VAL', 3, 'Number written in a character variable.', NULL, 'BOTH', 0);
INSERT INTO entry_source (entry_id, source_id, page) VALUES (100028, 100001, '56');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, source_id, page, return_type_id, return_min, return_max, return_min_inclusive, return_max_inclusive, precedence, associativity, operator_class_id, evidence) VALUES (100036, 100028, 1, NULL, NULL, 'VAL (character variable)', 100001, '56', 100001, NULL, NULL, 1, 1, NULL, NULL, NULL, NULL);
INSERT INTO form_conversion (form_id, from_standard_type_id, to_standard_type_id, mode, notes, evidence) VALUES (100036, 8, 6, 'PARSE', NULL, 'MANUAL');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (100042, 100036, 'string', 'NONE', NULL, NULL, 'String to examine.', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (1000193, 100036, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (1000194, 100036, 1000193, 1, 'KEYWORD', 0, NULL, 100025);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (1000195, 100036, 1000193, 2, 'PARAMETER', 1, NULL, 100042, 100006);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (1000196, 100036, 1000193, 3, 'LITERAL', 1, NULL, ')');
INSERT INTO form_action (form_id, action_id, coverage, notes) SELECT 100036, id, 'FULL', NULL FROM action WHERE code = 'STR_TO_NUM';
INSERT INTO entry_error (entry_id, form_id, parameter_id, error_code, operation, cause, verified, position) VALUES (100028, NULL, NULL, 'SYNTAX', 'ADD', 'The string holds no number (e.g. "ABC"); in a program the message is {{ERR 2}} without program area and line.', 0, 1);
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, source_id, page) VALUES (100028, 100036, 1, 'Number from a string', 'VAL turns the string 78963 into a number.', '10 Z$="78963"
20 PRINT VAL(Z$)', '78963', 0, 100001, '56');

-- SIN (FUNCTION)
INSERT INTO entry (id, layer_id, name, category_id, description, notes, usage_mode, no_errors) VALUES (100029, 2, 'SIN', 3, 'Sine, in the current angle unit.', NULL, 'BOTH', 0);
INSERT INTO entry_source (entry_id, source_id, page) VALUES (100029, 100001, '61');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, source_id, page, return_type_id, return_min, return_max, return_min_inclusive, return_max_inclusive, precedence, associativity, operator_class_id, evidence) VALUES (100037, 100029, 1, NULL, 'The argument can be a constant, a variable or a numeric expression. Without parentheses only the number or variable that follows is the argument, since functions come first: `SIN A+B` is `(SIN A)+B`.', 'SIN x', 100001, '61', 100001, -1, 1, 1, 1, NULL, NULL, NULL, 'MANUAL');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (100043, 100037, 'angle', 'NONE', 'MATHEMATICAL', NULL, 'Angle, in current angle unit.', 'MANUAL');
INSERT INTO parameter_limit (parameter_id, minimum, maximum, notes, min_inclusive, max_inclusive, evidence) VALUES (100043, -1440, 1440, 'In degrees; 8π in radians, 1600 in gradians.', 0, 0, 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (1000197, 100037, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (1000198, 100037, 1000197, 1, 'KEYWORD', 0, NULL, 100031);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (1000199, 100037, 1000197, 2, 'PARAMETER', 0, NULL, 100043, 100003);
INSERT INTO form_action (form_id, action_id, coverage, notes) SELECT 100037, id, 'FULL', NULL FROM action WHERE code = 'MATH_SIN';
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, source_id, page) VALUES (100029, 100037, 1, 'Sine in degrees', 'The sine of 30 degrees is 0.5.', 'MODE 4
SIN 30', '0.5', 0, NULL, NULL);
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, source_id, page) VALUES (100029, 100037, 2, 'Function before power', 'The function is calculated first: (SIN 30)↑2, not SIN 900 (so in PokecomGO2 [9] and in the order of calculation of the manual [1]).', 'MODE 4
PRINT SIN 30↑2', '0.25', 0, NULL, NULL);

-- COS (FUNCTION)
INSERT INTO entry (id, layer_id, name, category_id, description, notes, usage_mode, no_errors) VALUES (100030, 2, 'COS', 3, 'Cosine, in the current angle unit.', NULL, 'BOTH', 0);
INSERT INTO entry_source (entry_id, source_id, page) VALUES (100030, 100001, '61');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, source_id, page, return_type_id, return_min, return_max, return_min_inclusive, return_max_inclusive, precedence, associativity, operator_class_id, evidence) VALUES (100038, 100030, 1, NULL, 'The argument can be a constant, a variable or a numeric expression. Without parentheses only the number or variable that follows is the argument, since functions come first: `SIN A+B` is `(SIN A)+B`.', 'COS x', 100001, '61', 100001, -1, 1, 1, 1, NULL, NULL, NULL, 'MANUAL');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (100044, 100038, 'angle', 'NONE', 'MATHEMATICAL', NULL, 'Angle, in current angle unit.', 'MANUAL');
INSERT INTO parameter_limit (parameter_id, minimum, maximum, notes, min_inclusive, max_inclusive, evidence) VALUES (100044, -1440, 1440, 'In degrees; 8π in radians, 1600 in gradians.', 0, 0, 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (1000200, 100038, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (1000201, 100038, 1000200, 1, 'KEYWORD', 0, NULL, 100032);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (1000202, 100038, 1000200, 2, 'PARAMETER', 0, NULL, 100044, 100003);
INSERT INTO form_action (form_id, action_id, coverage, notes) SELECT 100038, id, 'FULL', NULL FROM action WHERE code = 'MATH_COS';
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, source_id, page) VALUES (100030, 100038, 1, 'Cosine in degrees', 'The cosine of 60 degrees is 0.5.', 'MODE 4
COS 60', '0.5', 0, NULL, NULL);

-- TAN (FUNCTION)
INSERT INTO entry (id, layer_id, name, category_id, description, notes, usage_mode, no_errors) VALUES (100031, 2, 'TAN', 3, 'Tangent, in the current angle unit.', NULL, 'BOTH', 0);
INSERT INTO entry_source (entry_id, source_id, page) VALUES (100031, 100001, '61');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, source_id, page, return_type_id, return_min, return_max, return_min_inclusive, return_max_inclusive, precedence, associativity, operator_class_id, evidence) VALUES (100039, 100031, 1, NULL, 'The argument can be a constant, a variable or a numeric expression. Without parentheses only the number or variable that follows is the argument, since functions come first: `SIN A+B` is `(SIN A)+B`.', 'TAN x', 100001, '61', 100001, NULL, NULL, 1, 1, NULL, NULL, NULL, NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (100045, 100039, 'angle', 'NONE', 'MATHEMATICAL', NULL, 'Angle, in current angle unit.', 'MANUAL');
INSERT INTO parameter_limit (parameter_id, minimum, maximum, notes, min_inclusive, max_inclusive, evidence) VALUES (100045, -1440, 1440, 'In degrees; 8π in radians, 1600 in gradians.', 0, 0, 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (1000203, 100039, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (1000204, 100039, 1000203, 1, 'KEYWORD', 0, NULL, 100033);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (1000205, 100039, 1000203, 2, 'PARAMETER', 0, NULL, 100045, 100003);
INSERT INTO form_action (form_id, action_id, coverage, notes) SELECT 100039, id, 'FULL', NULL FROM action WHERE code = 'MATH_TAN';
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, source_id, page) VALUES (100031, 100039, 1, 'Tangent in degrees', 'The tangent of 45 degrees is 1.', 'MODE 4
TAN 45', '1', 0, NULL, NULL);

-- ASN (FUNCTION)
INSERT INTO entry (id, layer_id, name, category_id, description, notes, usage_mode, no_errors) VALUES (100032, 2, 'ASN', 3, 'Arc sine, in the current angle unit.', NULL, 'BOTH', 0);
INSERT INTO entry_source (entry_id, source_id, page) VALUES (100032, 100001, '61');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, source_id, page, return_type_id, return_min, return_max, return_min_inclusive, return_max_inclusive, precedence, associativity, operator_class_id, evidence) VALUES (100040, 100032, 1, NULL, 'The argument can be a constant, a variable or a numeric expression. Without parentheses only the number or variable that follows is the argument, since functions come first: `SIN A+B` is `(SIN A)+B`.', 'ASN x', 100001, '61', 100001, NULL, NULL, 1, 1, NULL, NULL, NULL, NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (100046, 100040, 'expr', 'NONE', 'MATHEMATICAL', NULL, 'Numeric expression the function is applied to.', 'MANUAL');
INSERT INTO parameter_limit (parameter_id, minimum, maximum, notes, min_inclusive, max_inclusive, evidence) VALUES (100046, -1, 1, NULL, 1, 1, 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (1000206, 100040, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (1000207, 100040, 1000206, 1, 'KEYWORD', 0, NULL, 100034);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (1000208, 100040, 1000206, 2, 'PARAMETER', 0, NULL, 100046, 100003);
INSERT INTO form_action (form_id, action_id, coverage, notes) SELECT 100040, id, 'FULL', NULL FROM action WHERE code = 'MATH_ASN';
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, source_id, page) VALUES (100032, 100040, 1, 'Arc sine', 'The angle whose sine is 0.5 is 30 degrees.', 'MODE 4
ASN 0.5', '30', 0, NULL, NULL);

-- ACS (FUNCTION)
INSERT INTO entry (id, layer_id, name, category_id, description, notes, usage_mode, no_errors) VALUES (100033, 2, 'ACS', 3, 'Arc cosine, in the current angle unit.', NULL, 'BOTH', 0);
INSERT INTO entry_source (entry_id, source_id, page) VALUES (100033, 100001, '61');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, source_id, page, return_type_id, return_min, return_max, return_min_inclusive, return_max_inclusive, precedence, associativity, operator_class_id, evidence) VALUES (100041, 100033, 1, NULL, 'The argument can be a constant, a variable or a numeric expression. Without parentheses only the number or variable that follows is the argument, since functions come first: `SIN A+B` is `(SIN A)+B`.', 'ACS x', 100001, '61', 100001, NULL, NULL, 1, 1, NULL, NULL, NULL, NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (100047, 100041, 'expr', 'NONE', 'MATHEMATICAL', NULL, 'Numeric expression the function is applied to.', 'MANUAL');
INSERT INTO parameter_limit (parameter_id, minimum, maximum, notes, min_inclusive, max_inclusive, evidence) VALUES (100047, -1, 1, NULL, 1, 1, 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (1000209, 100041, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (1000210, 100041, 1000209, 1, 'KEYWORD', 0, NULL, 100035);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (1000211, 100041, 1000209, 2, 'PARAMETER', 0, NULL, 100047, 100003);
INSERT INTO form_action (form_id, action_id, coverage, notes) SELECT 100041, id, 'FULL', NULL FROM action WHERE code = 'MATH_ACS';
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, source_id, page) VALUES (100033, 100041, 1, 'Arc cosine', 'The angle whose cosine is 0.5 is 60 degrees.', 'MODE 4
ACS 0.5', '60', 0, NULL, NULL);

-- ATN (FUNCTION)
INSERT INTO entry (id, layer_id, name, category_id, description, notes, usage_mode, no_errors) VALUES (100034, 2, 'ATN', 3, 'Arc tangent, in the current angle unit.', NULL, 'BOTH', 0);
INSERT INTO entry_source (entry_id, source_id, page) VALUES (100034, 100001, '61');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, source_id, page, return_type_id, return_min, return_max, return_min_inclusive, return_max_inclusive, precedence, associativity, operator_class_id, evidence) VALUES (100042, 100034, 1, NULL, 'The argument can be a constant, a variable or a numeric expression. Without parentheses only the number or variable that follows is the argument, since functions come first: `SIN A+B` is `(SIN A)+B`.', 'ATN x', 100001, '61', 100001, NULL, NULL, 1, 1, NULL, NULL, NULL, NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (100048, 100042, 'expr', 'NONE', NULL, NULL, 'Numeric expression the function is applied to.', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (1000212, 100042, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (1000213, 100042, 1000212, 1, 'KEYWORD', 0, NULL, 100036);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (1000214, 100042, 1000212, 2, 'PARAMETER', 0, NULL, 100048, 100003);
INSERT INTO form_action (form_id, action_id, coverage, notes) SELECT 100042, id, 'FULL', NULL FROM action WHERE code = 'MATH_ATN';
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, source_id, page) VALUES (100034, 100042, 1, 'Arc tangent', 'The angle whose tangent is 1 is 45 degrees.', 'MODE 4
ATN 1', '45', 0, NULL, NULL);

-- SQR (FUNCTION)
INSERT INTO entry (id, layer_id, name, category_id, description, notes, usage_mode, no_errors) VALUES (100035, 2, 'SQR', 3, 'Square root.', NULL, 'BOTH', 0);
INSERT INTO entry_source (entry_id, source_id, page) VALUES (100035, 100001, '61');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, source_id, page, return_type_id, return_min, return_max, return_min_inclusive, return_max_inclusive, precedence, associativity, operator_class_id, evidence) VALUES (100043, 100035, 1, NULL, 'The argument can be a constant, a variable or a numeric expression. Without parentheses only the number or variable that follows is the argument, since functions come first: `SIN A+B` is `(SIN A)+B`.', 'SQR x', 100001, '61', 100001, 0, NULL, 1, 1, NULL, NULL, NULL, 'MANUAL');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (100049, 100043, 'expr', 'NONE', 'MATHEMATICAL', NULL, 'Numeric expression the function is applied to.', 'MANUAL');
INSERT INTO parameter_limit (parameter_id, minimum, maximum, notes, min_inclusive, max_inclusive, evidence) VALUES (100049, 0, NULL, NULL, 1, 1, 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (1000215, 100043, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (1000216, 100043, 1000215, 1, 'KEYWORD', 0, NULL, 100037);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (1000217, 100043, 1000215, 2, 'PARAMETER', 0, NULL, 100049, 100003);
INSERT INTO form_action (form_id, action_id, coverage, notes) SELECT 100043, id, 'FULL', NULL FROM action WHERE code = 'MATH_SQR';
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, source_id, page) VALUES (100035, 100043, 1, 'Sum of roots', 'Adds the square roots of 2 and 5.', 'SQR 2+SQR 5', '3.65028154', 0, 100001, '20');

-- EXP (FUNCTION)
INSERT INTO entry (id, layer_id, name, category_id, description, notes, usage_mode, no_errors) VALUES (100036, 2, 'EXP', 3, 'The number e (2.718281828...).', 'The manual [1] calls it a command that calls out the value of the exponential table: the argument can only be 1. It cannot be used in a continuous calculation nor in a multistatement. For e↑x, assign EXP 1 to a variable and use ↑.', 'BOTH', 0);
INSERT INTO entry_source (entry_id, source_id, page) VALUES (100036, 100001, '61');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, source_id, page, return_type_id, return_min, return_max, return_min_inclusive, return_max_inclusive, precedence, associativity, operator_class_id, evidence) VALUES (100044, 100036, 1, NULL, NULL, 'EXP 1', 100001, '61', 100001, NULL, NULL, 1, 1, NULL, NULL, NULL, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (1000218, 100044, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (1000219, 100044, 1000218, 1, 'KEYWORD', 0, NULL, 100038);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (1000220, 100044, 1000218, 2, 'LITERAL', 0, NULL, '1');
INSERT INTO form_action (form_id, action_id, coverage, notes) SELECT 100044, id, 'PARTIAL', 'Only EXP 1, the constant e' FROM action WHERE code = 'MATH_EXP';
INSERT INTO entry_error (entry_id, form_id, parameter_id, error_code, operation, cause, verified, position) VALUES (100036, NULL, NULL, 'SYNTAX', 'ADD', 'An argument other than 1 (the manual [1] says it can only be 1; the error is inferred).', 0, 1);
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, source_id, page) VALUES (100036, 100044, 1, 'Power of e', 'e is put in E, then (A+e↑1.5)/B is calculated.', '10 E=EXP 1
20 INPUT A,B
30 C=(A+E↑1.5)/B
40 PRINT C', NULL, 0, 100001, '62');

-- LN (FUNCTION)
INSERT INTO entry (id, layer_id, name, category_id, description, notes, usage_mode, no_errors) VALUES (100037, 2, 'LN', 3, 'Natural logarithm.', NULL, 'BOTH', 0);
INSERT INTO entry_source (entry_id, source_id, page) VALUES (100037, 100001, '61');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, source_id, page, return_type_id, return_min, return_max, return_min_inclusive, return_max_inclusive, precedence, associativity, operator_class_id, evidence) VALUES (100045, 100037, 1, NULL, 'The argument can be a constant, a variable or a numeric expression. Without parentheses only the number or variable that follows is the argument, since functions come first: `SIN A+B` is `(SIN A)+B`.', 'LN x', 100001, '61', 100001, NULL, NULL, 1, 1, NULL, NULL, NULL, NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (100050, 100045, 'expr', 'NONE', 'MATHEMATICAL', NULL, 'Numeric expression the function is applied to.', 'MANUAL');
INSERT INTO parameter_limit (parameter_id, minimum, maximum, notes, min_inclusive, max_inclusive, evidence) VALUES (100050, 0, NULL, NULL, 0, 1, 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (1000221, 100045, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (1000222, 100045, 1000221, 1, 'KEYWORD', 0, NULL, 100039);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (1000223, 100045, 1000221, 2, 'PARAMETER', 0, NULL, 100050, 100003);
INSERT INTO form_action (form_id, action_id, coverage, notes) SELECT 100045, id, 'FULL', NULL FROM action WHERE code = 'MATH_LN';
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, source_id, page) VALUES (100037, 100045, 1, 'Natural logarithm', 'The natural logarithm of 90.', 'LN 90', '4.49980967', 0, 100001, '19');

-- LOG (FUNCTION)
INSERT INTO entry (id, layer_id, name, category_id, description, notes, usage_mode, no_errors) VALUES (100038, 2, 'LOG', 3, 'Common (base 10) logarithm.', NULL, 'BOTH', 0);
INSERT INTO entry_source (entry_id, source_id, page) VALUES (100038, 100001, '61');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, source_id, page, return_type_id, return_min, return_max, return_min_inclusive, return_max_inclusive, precedence, associativity, operator_class_id, evidence) VALUES (100046, 100038, 1, NULL, 'The argument can be a constant, a variable or a numeric expression. Without parentheses only the number or variable that follows is the argument, since functions come first: `SIN A+B` is `(SIN A)+B`.', 'LOG x', 100001, '61', 100001, NULL, NULL, 1, 1, NULL, NULL, NULL, NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (100051, 100046, 'expr', 'NONE', 'MATHEMATICAL', NULL, 'Numeric expression the function is applied to.', 'MANUAL');
INSERT INTO parameter_limit (parameter_id, minimum, maximum, notes, min_inclusive, max_inclusive, evidence) VALUES (100051, 0, NULL, NULL, 0, 1, 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (1000224, 100046, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (1000225, 100046, 1000224, 1, 'KEYWORD', 0, NULL, 100040);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (1000226, 100046, 1000224, 2, 'PARAMETER', 0, NULL, 100051, 100003);
INSERT INTO form_action (form_id, action_id, coverage, notes) SELECT 100046, id, 'FULL', NULL FROM action WHERE code = 'MATH_LOG';
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, source_id, page) VALUES (100038, 100046, 1, 'Gain in dB', 'Calculates a gain in decibels from the input value X and the output value Y.', '10 INPUT X,Y
20 Z=20*LOG (Y/X)
30 PRINT Z', NULL, 0, 100001, '62');

-- INT (FUNCTION)
INSERT INTO entry (id, layer_id, name, category_id, description, notes, usage_mode, no_errors) VALUES (100039, 2, 'INT', 3, 'Largest integer not greater than the argument.', NULL, 'BOTH', 0);
INSERT INTO entry_source (entry_id, source_id, page) VALUES (100039, 100001, '61');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, source_id, page, return_type_id, return_min, return_max, return_min_inclusive, return_max_inclusive, precedence, associativity, operator_class_id, evidence) VALUES (100047, 100039, 1, NULL, 'The argument can be a constant, a variable or a numeric expression. Without parentheses only the number or variable that follows is the argument, since functions come first: `SIN A+B` is `(SIN A)+B`.', 'INT x', 100001, '61', 100001, NULL, NULL, 1, 1, NULL, NULL, NULL, NULL);
INSERT INTO form_conversion (form_id, from_standard_type_id, to_standard_type_id, mode, notes, evidence) VALUES (100047, 6, 6, 'FLOOR', 'Largest integer not greater than the argument; the result is still a real number (no integer type).', 'MANUAL');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (100052, 100047, 'expr', 'NONE', NULL, NULL, 'Numeric expression the function is applied to.', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (1000227, 100047, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (1000228, 100047, 1000227, 1, 'KEYWORD', 0, NULL, 100041);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (1000229, 100047, 1000227, 2, 'PARAMETER', 0, NULL, 100052, 100003);
INSERT INTO form_action (form_id, action_id, coverage, notes) SELECT 100047, id, 'FULL', NULL FROM action WHERE code = 'MATH_INT';
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, source_id, page) VALUES (100039, 100047, 1, 'Integer part', 'INT drops the decimal part of 81.25.', 'INT (7800/96)', '81', 0, 100001, '20');

-- FRAC (FUNCTION)
INSERT INTO entry (id, layer_id, name, category_id, description, notes, usage_mode, no_errors) VALUES (100040, 2, 'FRAC', 3, 'The argument without its integer part.', NULL, 'BOTH', 0);
INSERT INTO entry_source (entry_id, source_id, page) VALUES (100040, 100001, '61');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, source_id, page, return_type_id, return_min, return_max, return_min_inclusive, return_max_inclusive, precedence, associativity, operator_class_id, evidence) VALUES (100048, 100040, 1, NULL, 'The argument can be a constant, a variable or a numeric expression. Without parentheses only the number or variable that follows is the argument, since functions come first: `SIN A+B` is `(SIN A)+B`.', 'FRAC x', 100001, '61', 100001, NULL, NULL, 1, 1, NULL, NULL, NULL, NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (100053, 100048, 'expr', 'NONE', NULL, NULL, 'Numeric expression the function is applied to.', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (1000230, 100048, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (1000231, 100048, 1000230, 1, 'KEYWORD', 0, NULL, 100042);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (1000232, 100048, 1000230, 2, 'PARAMETER', 0, NULL, 100053, 100003);
INSERT INTO form_action (form_id, action_id, coverage, notes) SELECT 100048, id, 'FULL', NULL FROM action WHERE code = 'MATH_FRAC';
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, source_id, page) VALUES (100040, 100048, 1, 'Fractional part', 'FRAC keeps only the decimal part of 81.25.', 'FRAC (7800/96)', '0.25', 0, 100001, '20');

-- ABS (FUNCTION)
INSERT INTO entry (id, layer_id, name, category_id, description, notes, usage_mode, no_errors) VALUES (100041, 2, 'ABS', 3, 'Absolute value.', NULL, 'BOTH', 0);
INSERT INTO entry_source (entry_id, source_id, page) VALUES (100041, 100001, '61');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, source_id, page, return_type_id, return_min, return_max, return_min_inclusive, return_max_inclusive, precedence, associativity, operator_class_id, evidence) VALUES (100049, 100041, 1, NULL, 'The argument can be a constant, a variable or a numeric expression. Without parentheses only the number or variable that follows is the argument, since functions come first: `SIN A+B` is `(SIN A)+B`.', 'ABS x', 100001, '61', 100001, 0, NULL, 1, 1, NULL, NULL, NULL, 'MANUAL');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (100054, 100049, 'expr', 'NONE', NULL, NULL, 'Numeric expression the function is applied to.', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (1000233, 100049, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (1000234, 100049, 1000233, 1, 'KEYWORD', 0, NULL, 100043);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (1000235, 100049, 1000233, 2, 'PARAMETER', 0, NULL, 100054, 100003);
INSERT INTO form_action (form_id, action_id, coverage, notes) SELECT 100049, id, 'FULL', NULL FROM action WHERE code = 'MATH_ABS';
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, source_id, page) VALUES (100041, 100049, 1, 'Absolute value', 'ABS removes the sign of -78.9/5.6.', 'ABS (-78.9/5.6)', '14.08928571', 0, 100001, '20');

-- SGN (FUNCTION)
INSERT INTO entry (id, layer_id, name, category_id, description, notes, usage_mode, no_errors) VALUES (100042, 2, 'SGN', 3, 'Sign: 1 if positive, 0 if zero, -1 if negative.', NULL, 'BOTH', 0);
INSERT INTO entry_source (entry_id, source_id, page) VALUES (100042, 100001, '61');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, source_id, page, return_type_id, return_min, return_max, return_min_inclusive, return_max_inclusive, precedence, associativity, operator_class_id, evidence) VALUES (100050, 100042, 1, NULL, 'The argument can be a constant, a variable or a numeric expression. Without parentheses only the number or variable that follows is the argument, since functions come first: `SIN A+B` is `(SIN A)+B`.', 'SGN x', 100001, '61', 100001, -1, 1, 1, 1, NULL, NULL, NULL, 'MANUAL');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (100055, 100050, 'expr', 'NONE', NULL, NULL, 'Numeric expression the function is applied to.', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (1000236, 100050, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (1000237, 100050, 1000236, 1, 'KEYWORD', 0, NULL, 100044);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (1000238, 100050, 1000236, 2, 'PARAMETER', 0, NULL, 100055, 100003);
INSERT INTO form_action (form_id, action_id, coverage, notes) SELECT 100050, id, 'FULL', NULL FROM action WHERE code = 'MATH_SGN';
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, source_id, page) VALUES (100042, 100050, 1, 'Sign', 'SGN gives -1 for a negative number.', 'SGN -2', '-1', 0, 100001, '20');

-- RND (FUNCTION)
INSERT INTO entry (id, layer_id, name, category_id, description, notes, usage_mode, no_errors) VALUES (100043, 2, 'RND', 3, 'Rounds x at the digit of 10 to the power y.', 'The parentheses are required. Not a random number: see RAN#. The manual [1] rounds 12.3*4.56 = 56.088 to 10^-2 and shows 56.1 (to be checked).', 'BOTH', 0);
INSERT INTO entry_source (entry_id, source_id, page) VALUES (100043, 100001, '61');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, source_id, page, return_type_id, return_min, return_max, return_min_inclusive, return_max_inclusive, precedence, associativity, operator_class_id, evidence) VALUES (100051, 100043, 1, NULL, NULL, 'RND (x, y)', 100001, '61', 100001, NULL, NULL, 1, 1, NULL, NULL, NULL, NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (100056, 100051, 'expr', 'NONE', NULL, NULL, 'Numeric expression the function is applied to.', 'MANUAL');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (100057, 100051, 'power', 'NONE', NULL, NULL, 'Power of 10 of the digit to keep: -2 rounds to hundredths.', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (1000239, 100051, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (1000240, 100051, 1000239, 1, 'KEYWORD', 0, NULL, 100045);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (1000241, 100051, 1000239, 2, 'PARAMETER', 1, NULL, 100056, 100003);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (1000242, 100051, 1000239, 3, 'LITERAL', 1, NULL, ',');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (1000243, 100051, 1000239, 4, 'PARAMETER', 1, NULL, 100057, 100003);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (1000244, 100051, 1000239, 5, 'LITERAL', 1, NULL, ')');
INSERT INTO form_action (form_id, action_id, coverage, notes) SELECT 100051, id, 'FULL', NULL FROM action WHERE code = 'MATH_ROUND';
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, source_id, page) VALUES (100043, 100051, 1, 'Round', 'As printed in the manual [1] (56.088 rounded).', 'RND (12.3*4.56,-2)', '56.1', 0, 100001, '20');

-- RAN# (FUNCTION)
INSERT INTO entry (id, layer_id, name, category_id, description, notes, usage_mode, no_errors) VALUES (100044, 2, 'RAN#', 3, 'Random number between 0 and 1.', '10 significant digits: `RND(RAN#,-4)*1000` gives a three-digit number.

No error is known: it has no argument and the error list of the manual [12] gives no cause for it (inferred, not tested).', 'BOTH', 1);
INSERT INTO entry_source (entry_id, source_id, page) VALUES (100044, 100001, '61');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, source_id, page, return_type_id, return_min, return_max, return_min_inclusive, return_max_inclusive, precedence, associativity, operator_class_id, evidence) VALUES (100052, 100044, 1, NULL, NULL, 'RAN #', 100001, '61', 100001, 0, 1, 0, 0, NULL, NULL, NULL, 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (1000245, 100052, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (1000246, 100052, 1000245, 1, 'KEYWORD', 0, NULL, 100046);
INSERT INTO form_action (form_id, action_id, coverage, notes) SELECT 100052, id, 'PARTIAL', 'Only between 0 and 1' FROM action WHERE code = 'RND_VALUE';
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, source_id, page) VALUES (100044, 100052, 1, 'Three-digit random number', 'Rounds a random number and scales it to get a three-digit number.', '10 N=RND(RAN#,-4)*1000
20 PRINT N
30 END', NULL, 0, 100001, '62');

-- π (FUNCTION)
INSERT INTO entry (id, layer_id, name, category_id, description, notes, usage_mode, no_errors) VALUES (100045, 2, 'π', 3, 'The number pi (3.141592654).', 'No error is known: it has no argument and the error list of the manual [12] gives no cause for it (inferred, not tested).', 'BOTH', 1);
INSERT INTO entry_source (entry_id, source_id, page) VALUES (100045, 100001, '23');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, source_id, page, return_type_id, return_min, return_max, return_min_inclusive, return_max_inclusive, precedence, associativity, operator_class_id, evidence) VALUES (100053, 100045, 1, NULL, NULL, NULL, 100001, '23', 100001, NULL, NULL, 1, 1, NULL, NULL, NULL, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (1000247, 100053, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (1000248, 100053, 1000247, 1, 'KEYWORD', 0, NULL, 100047);
INSERT INTO form_action (form_id, action_id, coverage, notes) SELECT 100053, id, 'FULL', NULL FROM action WHERE code = 'MATH_PI';
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, source_id, page) VALUES (100045, 100053, 1, 'Area of a circle', 'Type 2: {{12.56637061}}.', '10 INPUT R
20 S=π*R↑2
30 PRINT S', NULL, 0, 100001, '23');

-- ↑ (OPERATOR)
INSERT INTO entry (id, layer_id, name, category_id, description, notes, usage_mode, no_errors) VALUES (100046, 2, '↑', 4, 'Raise to a power.', 'The left operand can be negative only when the right operand is a natural number.', 'BOTH', 0);
INSERT INTO entry_source (entry_id, source_id, page) VALUES (100046, 100001, '12');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, source_id, page, return_type_id, return_min, return_max, return_min_inclusive, return_max_inclusive, precedence, associativity, operator_class_id, evidence) VALUES (100054, 100046, 1, NULL, NULL, 'x↑y', 100001, '12', 100001, NULL, NULL, 1, 1, 4, 'LEFT', 1, NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (100058, 100054, 'left', 'NONE', NULL, NULL, 'Left operand.', NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (100059, 100054, 'right', 'NONE', NULL, NULL, 'Right operand.', NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (1000249, 100054, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (1000250, 100054, 1000249, 1, 'PARAMETER', 0, NULL, 100058, 100003);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (1000251, 100054, 1000249, 2, 'KEYWORD', 0, NULL, 100052);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (1000252, 100054, 1000249, 3, 'PARAMETER', 0, NULL, 100059, 100003);
INSERT INTO form_action (form_id, action_id, coverage, notes) SELECT 100054, id, 'FULL', NULL FROM action WHERE code = 'OP_POWER';
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, source_id, page) VALUES (100046, 100054, 1, 'Power', 'Raises 2 to the tenth power.', '2↑10', '1024', 0, NULL, NULL);
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, source_id, page) VALUES (100046, 100054, 2, 'Negative exponent', 'The change of sign can follow the power sign (so in PokecomGO2 [9]).', '2↑-2', '0.25', 0, NULL, NULL);

-- - (OPERATOR)
INSERT INTO entry (id, layer_id, name, category_id, description, notes, usage_mode, no_errors) VALUES (100047, 2, '-', 4, 'Change of sign and subtraction.', 'The manual [1] does not say where the change of sign stands in the order of calculation. It is placed **before** the power as in the PokecomGO2 simulator (source [9]), where `-2↑2` gives 4, that is `(-2)↑2`, not -4; there it can also follow another operator (`2↑-2` = 0.25, `3--2` = 5, `-2*-3` = 6) or a function (`SIN -30` = -0.5 in MODE 4). Not tested on the real machine.', 'BOTH', 0);
INSERT INTO entry_source (entry_id, source_id, page) VALUES (100047, 100001, '10');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, source_id, page, return_type_id, return_min, return_max, return_min_inclusive, return_max_inclusive, precedence, associativity, operator_class_id, evidence) VALUES (100055, 100047, 1, 'Change of sign', NULL, NULL, 100001, '10', 100001, NULL, NULL, 1, 1, 5, NULL, 1, NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (100060, 100055, 'operand', 'NONE', NULL, NULL, 'Operand of a unary operator.', NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (1000253, 100055, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (1000254, 100055, 1000253, 1, 'KEYWORD', 0, NULL, 100049);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (1000255, 100055, 1000253, 2, 'PARAMETER', 1, NULL, 100060, 100003);
INSERT INTO form_action (form_id, action_id, coverage, notes) SELECT 100055, id, 'FULL', NULL FROM action WHERE code = 'OP_NEG';
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, source_id, page, return_type_id, return_min, return_max, return_min_inclusive, return_max_inclusive, precedence, associativity, operator_class_id, evidence) VALUES (100056, 100047, 2, 'Subtraction', NULL, NULL, 100001, '10', 100001, NULL, NULL, 1, 1, 2, 'LEFT', 1, NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (100061, 100056, 'left', 'NONE', NULL, NULL, 'Left operand.', NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (100062, 100056, 'right', 'NONE', NULL, NULL, 'Right operand.', NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (1000256, 100056, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (1000257, 100056, 1000256, 1, 'PARAMETER', 0, NULL, 100061, 100003);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (1000258, 100056, 1000256, 2, 'KEYWORD', 0, NULL, 100049);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (1000259, 100056, 1000256, 3, 'PARAMETER', 0, NULL, 100062, 100003);
INSERT INTO form_action (form_id, action_id, coverage, notes) SELECT 100056, id, 'FULL', NULL FROM action WHERE code = 'OP_SUB';
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, source_id, page) VALUES (100047, 100056, 1, 'Subtraction', 'Subtracts 1593 from 2431.', '2431-1593', '838', 0, 100001, '12');
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, source_id, page) VALUES (100047, 100055, 2, 'Change of sign and power', 'The change of sign is calculated first: (-2)↑2 (so in PokecomGO2 [9]).', '-2↑2', '4', 0, NULL, NULL);
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, source_id, page) VALUES (100047, 100056, 3, 'Minus after minus', 'Subtraction of a negative number (so in PokecomGO2 [9]).', '3--2', '5', 0, NULL, NULL);
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, source_id, page) VALUES (100047, 100055, 4, 'Minus after times', 'So in PokecomGO2 [9].', '-2*-3', '6', 0, NULL, NULL);

-- * (OPERATOR)
INSERT INTO entry (id, layer_id, name, category_id, description, notes, usage_mode, no_errors) VALUES (100048, 2, '*', 4, 'Multiplication.', NULL, 'BOTH', 0);
INSERT INTO entry_source (entry_id, source_id, page) VALUES (100048, 100001, '10');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, source_id, page, return_type_id, return_min, return_max, return_min_inclusive, return_max_inclusive, precedence, associativity, operator_class_id, evidence) VALUES (100057, 100048, 1, NULL, NULL, NULL, 100001, '10', 100001, NULL, NULL, 1, 1, 3, 'LEFT', 1, NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (100063, 100057, 'left', 'NONE', NULL, NULL, 'Left operand.', NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (100064, 100057, 'right', 'NONE', NULL, NULL, 'Right operand.', NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (1000260, 100057, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (1000261, 100057, 1000260, 1, 'PARAMETER', 0, NULL, 100063, 100003);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (1000262, 100057, 1000260, 2, 'KEYWORD', 0, NULL, 100050);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (1000263, 100057, 1000260, 3, 'PARAMETER', 0, NULL, 100064, 100003);
INSERT INTO form_action (form_id, action_id, coverage, notes) SELECT 100057, id, 'FULL', NULL FROM action WHERE code = 'OP_MUL';
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, source_id, page) VALUES (100048, 100057, 1, 'Multiplication', 'Multiplies 838 by 2.', '838*2', '1676', 0, 100001, '12');

-- / (OPERATOR)
INSERT INTO entry (id, layer_id, name, category_id, description, notes, usage_mode, no_errors) VALUES (100049, 2, '/', 4, 'Division.', NULL, 'BOTH', 0);
INSERT INTO entry_source (entry_id, source_id, page) VALUES (100049, 100001, '10');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, source_id, page, return_type_id, return_min, return_max, return_min_inclusive, return_max_inclusive, precedence, associativity, operator_class_id, evidence) VALUES (100058, 100049, 1, NULL, NULL, NULL, 100001, '10', 100001, NULL, NULL, 1, 1, 3, 'LEFT', 1, NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (100065, 100058, 'left', 'NONE', NULL, NULL, 'Left operand.', NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (100066, 100058, 'right', 'NONE', NULL, NULL, 'Right operand.', NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (1000264, 100058, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (1000265, 100058, 1000264, 1, 'PARAMETER', 0, NULL, 100065, 100003);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (1000266, 100058, 1000264, 2, 'KEYWORD', 0, NULL, 100051);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (1000267, 100058, 1000264, 3, 'PARAMETER', 0, NULL, 100066, 100003);
INSERT INTO form_action (form_id, action_id, coverage, notes) SELECT 100058, id, 'FULL', NULL FROM action WHERE code = 'OP_DIV';
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, source_id, page) VALUES (100049, 100058, 1, 'Division', 'Divides 100000 by 7.', '1E5/7', '14285.71429', 0, 100001, '10');

-- + (OPERATOR)
INSERT INTO entry (id, layer_id, name, category_id, description, notes, usage_mode, no_errors) VALUES (100050, 2, '+', 4, 'Addition, and joining of strings.', '`A$="123"`, `B$="456"`: `A$+B$` = "123456". The result must fit the variable (7 characters, 30 for $).', 'BOTH', 0);
INSERT INTO entry_source (entry_id, source_id, page) VALUES (100050, 100001, '24');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, source_id, page, return_type_id, return_min, return_max, return_min_inclusive, return_max_inclusive, precedence, associativity, operator_class_id, evidence) VALUES (100059, 100050, 1, 'Addition', NULL, NULL, 100001, '24', 100001, NULL, NULL, 1, 1, 2, 'LEFT', 1, NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (100067, 100059, 'left', 'NONE', NULL, NULL, 'Left operand.', NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (100068, 100059, 'right', 'NONE', NULL, NULL, 'Right operand.', NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (1000268, 100059, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (1000269, 100059, 1000268, 1, 'PARAMETER', 0, NULL, 100067, 100003);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (1000270, 100059, 1000268, 2, 'KEYWORD', 0, NULL, 100048);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (1000271, 100059, 1000268, 3, 'PARAMETER', 0, NULL, 100068, 100003);
INSERT INTO form_action (form_id, action_id, coverage, notes) SELECT 100059, id, 'FULL', NULL FROM action WHERE code = 'OP_ADD';
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, source_id, page, return_type_id, return_min, return_max, return_min_inclusive, return_max_inclusive, precedence, associativity, operator_class_id, evidence) VALUES (100060, 100050, 2, 'Joining', NULL, NULL, 100001, '24', 100002, NULL, NULL, 1, 1, 2, 'LEFT', 7, NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (100069, 100060, 'left', 'NONE', NULL, NULL, 'Left operand.', NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (100070, 100060, 'right', 'NONE', NULL, NULL, 'Right operand.', NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (1000272, 100060, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (1000273, 100060, 1000272, 1, 'PARAMETER', 0, NULL, 100069, 100004);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (1000274, 100060, 1000272, 2, 'KEYWORD', 0, NULL, 100048);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (1000275, 100060, 1000272, 3, 'PARAMETER', 0, NULL, 100070, 100004);
INSERT INTO form_action (form_id, action_id, coverage, notes) SELECT 100060, id, 'FULL', NULL FROM action WHERE code = 'STR_CONCAT';
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, source_id, page) VALUES (100050, 100059, 1, 'Addition', 'Adds 741 and 852.', '741+852', '1593', 0, 100001, '12');
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, source_id, page) VALUES (100050, 100060, 2, 'Joining strings', 'Joins the two strings into ABCD.', '10 A$="AB":B$="CD"
20 PRINT A$+B$', 'ABCD', 0, NULL, NULL);

-- ( ) (OPERATOR)
INSERT INTO entry (id, layer_id, name, category_id, description, notes, usage_mode, no_errors) VALUES (100051, 2, '( )', 4, 'Parentheses: the expression inside is calculated first.', NULL, 'BOTH', 0);
INSERT INTO entry_source (entry_id, source_id, page) VALUES (100051, 100001, '10');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, source_id, page, return_type_id, return_min, return_max, return_min_inclusive, return_max_inclusive, precedence, associativity, operator_class_id, evidence) VALUES (100061, 100051, 1, NULL, NULL, NULL, 100001, '10', 100001, NULL, NULL, 1, 1, NULL, NULL, 8, NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (100071, 100061, 'expression', 'NONE', NULL, NULL, 'Numeric expression calculated first.', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (1000276, 100061, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (1000277, 100061, 1000276, 1, 'LITERAL', 0, NULL, '(');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (1000278, 100061, 1000276, 2, 'PARAMETER', 1, NULL, 100071, 100003);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (1000279, 100061, 1000276, 3, 'LITERAL', 1, NULL, ')');
INSERT INTO form_action (form_id, action_id, coverage, notes) SELECT 100061, id, 'FULL', NULL FROM action WHERE code = 'OP_GROUP';
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, source_id, page) VALUES (100051, 100061, 1, 'Order of calculation', 'The parentheses make 17+13 the argument of SIN; the sine is squared, multiplied by 3 and added to 2.', 'MODE 4
2+3*SIN(17+13)↑2', '2.75', 0, 100001, '10');

-- = (OPERATOR)
INSERT INTO entry (id, layer_id, name, category_id, description, notes, usage_mode, no_errors) VALUES (100052, 2, '=', 4, 'Equal: only in the comparison of IF.', 'Strings are compared by their character codes (the manual [1] says ASCII); a number cannot be compared with a string.', 'BOTH', 0);
INSERT INTO entry_source (entry_id, source_id, page) VALUES (100052, 100001, '40');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, source_id, page, return_type_id, return_min, return_max, return_min_inclusive, return_max_inclusive, precedence, associativity, operator_class_id, evidence, returns_value) VALUES (100062, 100052, 1, 'Between numbers', NULL, NULL, 100001, '40', NULL, NULL, NULL, 1, 1, 1, NULL, 6, NULL, 0);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (100072, 100062, 'left', 'NONE', NULL, NULL, 'Left operand.', NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (100073, 100062, 'right', 'NONE', NULL, NULL, 'Right operand.', NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (1000280, 100062, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (1000281, 100062, 1000280, 1, 'PARAMETER', 0, NULL, 100072, 100003);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (1000282, 100062, 1000280, 2, 'KEYWORD', 0, NULL, 100053);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (1000283, 100062, 1000280, 3, 'PARAMETER', 0, NULL, 100073, 100003);
INSERT INTO form_action (form_id, action_id, coverage, notes) SELECT 100062, id, 'FULL', NULL FROM action WHERE code = 'OP_EQ';
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, source_id, page, return_type_id, return_min, return_max, return_min_inclusive, return_max_inclusive, precedence, associativity, operator_class_id, evidence, returns_value) VALUES (100063, 100052, 2, 'Between strings', NULL, NULL, 100001, '40', NULL, NULL, NULL, 1, 1, 1, NULL, 6, NULL, 0);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (100074, 100063, 'left', 'NONE', NULL, NULL, 'Left operand.', NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (100075, 100063, 'right', 'NONE', NULL, NULL, 'Right operand.', NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (1000284, 100063, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (1000285, 100063, 1000284, 1, 'PARAMETER', 0, NULL, 100074, 100004);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (1000286, 100063, 1000284, 2, 'KEYWORD', 0, NULL, 100053);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (1000287, 100063, 1000284, 3, 'PARAMETER', 0, NULL, 100075, 100004);
INSERT INTO form_action (form_id, action_id, coverage, notes) SELECT 100063, id, 'FULL', NULL FROM action WHERE code = 'OP_STR_EQ';
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, source_id, page) VALUES (100052, 100062, 1, 'Equal numbers', 'A holds 5, so the condition is true and line 40 prints SAME.', '10 A=5
20 IF A=5 THEN 40
30 END
40 PRINT "SAME"', 'SAME', 0, NULL, NULL);
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, source_id, page) VALUES (100052, 100063, 2, 'Equal strings', 'The two strings are equal, so the program jumps to line 40.', '10 A$="XYZ"
20 IF A$="XYZ" THEN 40
30 END
40 PRINT "SAME"', 'SAME', 0, NULL, NULL);

-- ≠ (OPERATOR)
INSERT INTO entry (id, layer_id, name, category_id, description, notes, usage_mode, no_errors) VALUES (100053, 2, '≠', 4, 'Not equal: only in the comparison of IF.', 'Strings are compared by their character codes (the manual [1] says ASCII); a number cannot be compared with a string.', 'BOTH', 0);
INSERT INTO entry_source (entry_id, source_id, page) VALUES (100053, 100001, '40');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, source_id, page, return_type_id, return_min, return_max, return_min_inclusive, return_max_inclusive, precedence, associativity, operator_class_id, evidence, returns_value) VALUES (100064, 100053, 1, 'Between numbers', NULL, NULL, 100001, '40', NULL, NULL, NULL, 1, 1, 1, NULL, 6, NULL, 0);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (100076, 100064, 'left', 'NONE', NULL, NULL, 'Left operand.', NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (100077, 100064, 'right', 'NONE', NULL, NULL, 'Right operand.', NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (1000288, 100064, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (1000289, 100064, 1000288, 1, 'PARAMETER', 0, NULL, 100076, 100003);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (1000290, 100064, 1000288, 2, 'KEYWORD', 0, NULL, 100054);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (1000291, 100064, 1000288, 3, 'PARAMETER', 0, NULL, 100077, 100003);
INSERT INTO form_action (form_id, action_id, coverage, notes) SELECT 100064, id, 'FULL', NULL FROM action WHERE code = 'OP_NE';
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, source_id, page, return_type_id, return_min, return_max, return_min_inclusive, return_max_inclusive, precedence, associativity, operator_class_id, evidence, returns_value) VALUES (100065, 100053, 2, 'Between strings', NULL, NULL, 100001, '40', NULL, NULL, NULL, 1, 1, 1, NULL, 6, NULL, 0);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (100078, 100065, 'left', 'NONE', NULL, NULL, 'Left operand.', NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (100079, 100065, 'right', 'NONE', NULL, NULL, 'Right operand.', NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (1000292, 100065, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (1000293, 100065, 1000292, 1, 'PARAMETER', 0, NULL, 100078, 100004);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (1000294, 100065, 1000292, 2, 'KEYWORD', 0, NULL, 100054);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (1000295, 100065, 1000292, 3, 'PARAMETER', 0, NULL, 100079, 100004);
INSERT INTO form_action (form_id, action_id, coverage, notes) SELECT 100065, id, 'FULL', NULL FROM action WHERE code = 'OP_STR_NE';
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, source_id, page) VALUES (100053, 100064, 1, 'Different numbers', '5 is not 6, so the program jumps to line 40.', '10 A=5
20 IF A≠6 THEN 40
30 END
40 PRINT "DIFF"', 'DIFF', 0, NULL, NULL);
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, source_id, page) VALUES (100053, 100065, 2, 'Different strings', 'The two strings differ, so the program jumps to line 40.', '10 P$="A":Q$="B"
20 IF P$≠Q$ THEN 40
30 END
40 PRINT "DIFF"', 'DIFF', 0, NULL, NULL);

-- > (OPERATOR)
INSERT INTO entry (id, layer_id, name, category_id, description, notes, usage_mode, no_errors) VALUES (100054, 2, '>', 4, 'Greater than: only in the comparison of IF.', 'Strings are compared by their character codes (the manual [1] says ASCII); a number cannot be compared with a string.', 'BOTH', 0);
INSERT INTO entry_source (entry_id, source_id, page) VALUES (100054, 100001, '40');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, source_id, page, return_type_id, return_min, return_max, return_min_inclusive, return_max_inclusive, precedence, associativity, operator_class_id, evidence, returns_value) VALUES (100066, 100054, 1, 'Between numbers', NULL, NULL, 100001, '40', NULL, NULL, NULL, 1, 1, 1, NULL, 6, NULL, 0);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (100080, 100066, 'left', 'NONE', NULL, NULL, 'Left operand.', NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (100081, 100066, 'right', 'NONE', NULL, NULL, 'Right operand.', NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (1000296, 100066, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (1000297, 100066, 1000296, 1, 'PARAMETER', 0, NULL, 100080, 100003);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (1000298, 100066, 1000296, 2, 'KEYWORD', 0, NULL, 100055);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (1000299, 100066, 1000296, 3, 'PARAMETER', 0, NULL, 100081, 100003);
INSERT INTO form_action (form_id, action_id, coverage, notes) SELECT 100066, id, 'FULL', NULL FROM action WHERE code = 'OP_GT';
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, source_id, page, return_type_id, return_min, return_max, return_min_inclusive, return_max_inclusive, precedence, associativity, operator_class_id, evidence, returns_value) VALUES (100067, 100054, 2, 'Between strings', NULL, NULL, 100001, '40', NULL, NULL, NULL, 1, 1, 1, NULL, 6, NULL, 0);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (100082, 100067, 'left', 'NONE', NULL, NULL, 'Left operand.', NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (100083, 100067, 'right', 'NONE', NULL, NULL, 'Right operand.', NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (1000300, 100067, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (1000301, 100067, 1000300, 1, 'PARAMETER', 0, NULL, 100082, 100004);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (1000302, 100067, 1000300, 2, 'KEYWORD', 0, NULL, 100055);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (1000303, 100067, 1000300, 3, 'PARAMETER', 0, NULL, 100083, 100004);
INSERT INTO form_action (form_id, action_id, coverage, notes) SELECT 100067, id, 'FULL', NULL FROM action WHERE code = 'OP_STR_GT';
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, source_id, page) VALUES (100054, 100066, 1, 'Greater', '12 is greater than 10, so the program prints YES.', '10 A=12
20 IF A>10 THEN 40
30 END
40 PRINT "YES"', 'YES', 0, NULL, NULL);
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, source_id, page) VALUES (100054, 100067, 2, 'Greater strings', 'B comes after A in the character codes, so the condition is true.', '10 A$="B":B$="A"
20 IF A$>B$ THEN 40
30 END
40 PRINT "YES"', 'YES', 0, NULL, NULL);

-- ≥ (OPERATOR)
INSERT INTO entry (id, layer_id, name, category_id, description, notes, usage_mode, no_errors) VALUES (100055, 2, '≥', 4, 'Greater than or equal: only in the comparison of IF.', 'Strings are compared by their character codes (the manual [1] says ASCII); a number cannot be compared with a string.', 'BOTH', 0);
INSERT INTO entry_source (entry_id, source_id, page) VALUES (100055, 100001, '40');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, source_id, page, return_type_id, return_min, return_max, return_min_inclusive, return_max_inclusive, precedence, associativity, operator_class_id, evidence, returns_value) VALUES (100068, 100055, 1, 'Between numbers', NULL, NULL, 100001, '40', NULL, NULL, NULL, 1, 1, 1, NULL, 6, NULL, 0);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (100084, 100068, 'left', 'NONE', NULL, NULL, 'Left operand.', NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (100085, 100068, 'right', 'NONE', NULL, NULL, 'Right operand.', NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (1000304, 100068, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (1000305, 100068, 1000304, 1, 'PARAMETER', 0, NULL, 100084, 100003);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (1000306, 100068, 1000304, 2, 'KEYWORD', 0, NULL, 100056);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (1000307, 100068, 1000304, 3, 'PARAMETER', 0, NULL, 100085, 100003);
INSERT INTO form_action (form_id, action_id, coverage, notes) SELECT 100068, id, 'FULL', NULL FROM action WHERE code = 'OP_GE';
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, source_id, page, return_type_id, return_min, return_max, return_min_inclusive, return_max_inclusive, precedence, associativity, operator_class_id, evidence, returns_value) VALUES (100069, 100055, 2, 'Between strings', NULL, NULL, 100001, '40', NULL, NULL, NULL, 1, 1, 1, NULL, 6, NULL, 0);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (100086, 100069, 'left', 'NONE', NULL, NULL, 'Left operand.', NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (100087, 100069, 'right', 'NONE', NULL, NULL, 'Right operand.', NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (1000308, 100069, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (1000309, 100069, 1000308, 1, 'PARAMETER', 0, NULL, 100086, 100004);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (1000310, 100069, 1000308, 2, 'KEYWORD', 0, NULL, 100056);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (1000311, 100069, 1000308, 3, 'PARAMETER', 0, NULL, 100087, 100004);
INSERT INTO form_action (form_id, action_id, coverage, notes) SELECT 100069, id, 'FULL', NULL FROM action WHERE code = 'OP_STR_GE';
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, source_id, page) VALUES (100055, 100068, 1, 'Greater or equal', '5 is equal to 5, so the condition is true.', '10 X=5:Y=5
20 IF X≥Y THEN 40
30 END
40 PRINT "YES"', 'YES', 0, NULL, NULL);
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, source_id, page) VALUES (100055, 100069, 2, 'Greater or equal strings', 'The two strings are equal, so the condition is true.', '10 A$="AB":B$="AB"
20 IF A$≥B$ THEN 40
30 END
40 PRINT "YES"', 'YES', 0, NULL, NULL);

-- < (OPERATOR)
INSERT INTO entry (id, layer_id, name, category_id, description, notes, usage_mode, no_errors) VALUES (100056, 2, '<', 4, 'Less than: only in the comparison of IF.', 'Strings are compared by their character codes (the manual [1] says ASCII); a number cannot be compared with a string.', 'BOTH', 0);
INSERT INTO entry_source (entry_id, source_id, page) VALUES (100056, 100001, '40');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, source_id, page, return_type_id, return_min, return_max, return_min_inclusive, return_max_inclusive, precedence, associativity, operator_class_id, evidence, returns_value) VALUES (100070, 100056, 1, 'Between numbers', NULL, NULL, 100001, '40', NULL, NULL, NULL, 1, 1, 1, NULL, 6, NULL, 0);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (100088, 100070, 'left', 'NONE', NULL, NULL, 'Left operand.', NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (100089, 100070, 'right', 'NONE', NULL, NULL, 'Right operand.', NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (1000312, 100070, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (1000313, 100070, 1000312, 1, 'PARAMETER', 0, NULL, 100088, 100003);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (1000314, 100070, 1000312, 2, 'KEYWORD', 0, NULL, 100057);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (1000315, 100070, 1000312, 3, 'PARAMETER', 0, NULL, 100089, 100003);
INSERT INTO form_action (form_id, action_id, coverage, notes) SELECT 100070, id, 'FULL', NULL FROM action WHERE code = 'OP_LT';
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, source_id, page, return_type_id, return_min, return_max, return_min_inclusive, return_max_inclusive, precedence, associativity, operator_class_id, evidence, returns_value) VALUES (100071, 100056, 2, 'Between strings', NULL, NULL, 100001, '40', NULL, NULL, NULL, 1, 1, 1, NULL, 6, NULL, 0);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (100090, 100071, 'left', 'NONE', NULL, NULL, 'Left operand.', NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (100091, 100071, 'right', 'NONE', NULL, NULL, 'Right operand.', NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (1000316, 100071, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (1000317, 100071, 1000316, 1, 'PARAMETER', 0, NULL, 100090, 100004);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (1000318, 100071, 1000316, 2, 'KEYWORD', 0, NULL, 100057);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (1000319, 100071, 1000316, 3, 'PARAMETER', 0, NULL, 100091, 100004);
INSERT INTO form_action (form_id, action_id, coverage, notes) SELECT 100071, id, 'FULL', NULL FROM action WHERE code = 'OP_STR_LT';
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, source_id, page) VALUES (100056, 100070, 1, 'Less', '3 is less than 10, so the program prints YES.', '10 A=3
20 IF A<10 THEN 40
30 END
40 PRINT "YES"', 'YES', 0, NULL, NULL);
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, source_id, page) VALUES (100056, 100071, 2, 'Less strings', 'A comes before B in the character codes, so the condition is true.', '10 A$="A":B$="B"
20 IF A$<B$ THEN 40
30 END
40 PRINT "YES"', 'YES', 0, NULL, NULL);

-- ≤ (OPERATOR)
INSERT INTO entry (id, layer_id, name, category_id, description, notes, usage_mode, no_errors) VALUES (100057, 2, '≤', 4, 'Less than or equal: only in the comparison of IF.', 'Strings are compared by their character codes (the manual [1] says ASCII); a number cannot be compared with a string.', 'BOTH', 0);
INSERT INTO entry_source (entry_id, source_id, page) VALUES (100057, 100001, '40');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, source_id, page, return_type_id, return_min, return_max, return_min_inclusive, return_max_inclusive, precedence, associativity, operator_class_id, evidence, returns_value) VALUES (100072, 100057, 1, 'Between numbers', NULL, NULL, 100001, '40', NULL, NULL, NULL, 1, 1, 1, NULL, 6, NULL, 0);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (100092, 100072, 'left', 'NONE', NULL, NULL, 'Left operand.', NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (100093, 100072, 'right', 'NONE', NULL, NULL, 'Right operand.', NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (1000320, 100072, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (1000321, 100072, 1000320, 1, 'PARAMETER', 0, NULL, 100092, 100003);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (1000322, 100072, 1000320, 2, 'KEYWORD', 0, NULL, 100058);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (1000323, 100072, 1000320, 3, 'PARAMETER', 0, NULL, 100093, 100003);
INSERT INTO form_action (form_id, action_id, coverage, notes) SELECT 100072, id, 'FULL', NULL FROM action WHERE code = 'OP_LE';
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, source_id, page, return_type_id, return_min, return_max, return_min_inclusive, return_max_inclusive, precedence, associativity, operator_class_id, evidence, returns_value) VALUES (100073, 100057, 2, 'Between strings', NULL, NULL, 100001, '40', NULL, NULL, NULL, 1, 1, 1, NULL, 6, NULL, 0);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (100094, 100073, 'left', 'NONE', NULL, NULL, 'Left operand.', NULL);
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (100095, 100073, 'right', 'NONE', NULL, NULL, 'Right operand.', NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (1000324, 100073, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (1000325, 100073, 1000324, 1, 'PARAMETER', 0, NULL, 100094, 100004);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (1000326, 100073, 1000324, 2, 'KEYWORD', 0, NULL, 100058);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (1000327, 100073, 1000324, 3, 'PARAMETER', 0, NULL, 100095, 100004);
INSERT INTO form_action (form_id, action_id, coverage, notes) SELECT 100073, id, 'FULL', NULL FROM action WHERE code = 'OP_STR_LE';
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, source_id, page) VALUES (100057, 100072, 1, 'Less or equal', '10 is equal to 10, so the condition is true.', '10 A=10
20 IF A≤10 THEN 40
30 END
40 PRINT "YES"', 'YES', 0, NULL, NULL);
INSERT INTO example (entry_id, form_id, position, title, description, code, expected_result, verified, source_id, page) VALUES (100057, 100073, 2, 'Less or equal strings', 'The two strings are equal, so the condition is true.', '10 A$="A":B$="A"
20 IF A$≤B$ THEN 40
30 END
40 PRINT "YES"', 'YES', 0, NULL, NULL);

INSERT INTO reference (entry_id, related_entry_id, kind) VALUES (100005, 100006, 'SEE_ALSO');
INSERT INTO reference (entry_id, related_entry_id, kind) VALUES (100022, 100023, 'SEE_ALSO');
INSERT INTO reference (entry_id, related_entry_id, kind) VALUES (100017, 100018, 'SEE_ALSO');
INSERT INTO reference (entry_id, related_entry_id, kind) VALUES (100027, 100026, 'SEE_ALSO');
INSERT INTO reference (entry_id, related_entry_id, kind) VALUES (100024, 100009, 'SEE_ALSO');
INSERT INTO reference (entry_id, related_entry_id, kind) VALUES (100043, 100044, 'SEE_ALSO');
INSERT INTO reference (entry_id, related_entry_id, kind) VALUES (100019, 100004, 'SEE_ALSO');
INSERT INTO reference (entry_id, related_entry_id, kind) VALUES (100025, 100010, 'SEE_ALSO');
INSERT INTO reference (entry_id, related_entry_id, kind) VALUES (100036, 100037, 'SEE_ALSO');
INSERT INTO block_structure (id, layer_id, code, name, kind_id, description) VALUES (100001, 2, 'FOR_NEXT', 'FOR...NEXT', (SELECT id FROM control_structure_kind WHERE code = 'FOR'), 'Counted loop with a control variable.');
INSERT INTO block_structure_part (id, structure_id, position, role, entry_id) VALUES (100001, 100001, 1, 'OPEN', 100015);
INSERT INTO block_structure_part (id, structure_id, position, role, entry_id) VALUES (100002, 100001, 2, 'CLOSE', 100016);
INSERT INTO block_structure (id, layer_id, code, name, kind_id, description) VALUES (100002, 2, 'GOSUB_RETURN', 'GOSUB...RETURN', (SELECT id FROM control_structure_kind WHERE code = 'GOSUB'), 'Subroutine call: jumps to a routine and comes back after the call.');
INSERT INTO block_structure_part (id, structure_id, position, role, entry_id) VALUES (100003, 100002, 1, 'OPEN', 100013);
INSERT INTO block_structure_part (id, structure_id, position, role, entry_id) VALUES (100004, 100002, 2, 'CLOSE', 100014);
INSERT INTO open_question (layer_id, position, question) VALUES (2, 1, 'Character codes $3A-$3F, $5A, $5B, $7A-$7F have a blank glyph: are they used? bas2fx70 maps @ to $65 (× in the image, @ is $64) and \ to $7A (blank): which is right? bas730.c (casutil.zip, source [3]; its comments refer to the format of Piotr, so it is not independent) maps @ to $64, as the image does, and \ to $7A, as bas2fx70 does; it also names $3A-$3F, $5A, $5B and $7A-$7E as characters, but for the whole PB-100 / FX-730P family, which does not show that the FX-700P has them.');
INSERT INTO open_question (layer_id, position, question) VALUES (2, 2, 'Does each program area end with $E0 in memory, as in the SAVE A files?');
INSERT INTO open_question (layer_id, position, question) VALUES (2, 3, 'RND: the manual rounds 56.088 to 10^-2 and shows 56.1; check what RND(x,y) really does. The BASIC Comparison Sheet (source [11]) gives RND(x,-d-1) to round to d decimals, which would make y the power of 10 minus one (RND(x,-2) rounds at 10^-1, giving 56.1): a secondary source, not a test.');
INSERT INTO open_question (layer_id, position, question) VALUES (2, 4, 'Commands in a program (LIST, CLEAR, DEFM, VER, RUN, LOAD, SAVE): what does the real machine do? The PokecomGO2 simulator skips them (CLEAR works like VAC) and is no evidence.');
INSERT INTO open_question (layer_id, position, question) VALUES (2, 5, 'FOR: body executed at least once (the BASIC Comparison Sheet, source [11], says FOR I=1 TO 2 STEP -1 runs once and leaves I=0: secondary source, not a test)? loop variable changeable inside? at most 4 nested loops (manual, source [7])? Error of NEXT without FOR and RETURN without GOSUB (7 in the manual, 2 in PokecomGO2)?');
INSERT INTO open_question (layer_id, position, question) VALUES (2, 6, 'Order of the change of sign against the power (`-2↑2`: 4 in PokecomGO2, not tested on the real machine).');
INSERT INTO open_question (layer_id, position, question) VALUES (2, 7, 'A memory holds a number or a string (nibble 15 tells which; error 6 if read the other way, manual). Piatek writes that zero is 8 bytes $00, "also the empty string": after A$="" does reading A give 0 with no error, and after A=0 does reading A$ give the empty string? Not stated by the manual; to test on the real machine.');

COMMIT;
