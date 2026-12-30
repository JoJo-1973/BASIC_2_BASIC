-- =====================================================================
--  BASIC 2 BASIC - Sinclair ZX80 BASIC (4K)
--  GENERATED FILE from data/zx80.py: edit that file and regenerate.
-- =====================================================================

PRAGMA foreign_keys = ON;
BEGIN;

CREATE TEMP TABLE zx80_before (tb TEXT NOT NULL, id INTEGER NOT NULL, PRIMARY KEY (tb, id));
INSERT INTO zx80_before SELECT 'block_structure', id FROM block_structure;
INSERT INTO zx80_before SELECT 'block_structure_part', id FROM block_structure_part;
INSERT INTO zx80_before SELECT 'character_code', id FROM character_code;
INSERT INTO zx80_before SELECT 'data_type', id FROM data_type;
INSERT INTO zx80_before SELECT 'editor_config', id FROM editor_config;
INSERT INTO zx80_before SELECT 'error', id FROM error;
INSERT INTO zx80_before SELECT 'feature', id FROM feature;
INSERT INTO zx80_before SELECT 'glyph', id FROM glyph;
INSERT INTO zx80_before SELECT 'key_read_method', id FROM key_read_method;
INSERT INTO zx80_before SELECT 'keyword', id FROM keyword;
INSERT INTO zx80_before SELECT 'machine', id FROM machine;
INSERT INTO zx80_before SELECT 'machine_peripheral', id FROM machine_peripheral;
INSERT INTO zx80_before SELECT 'memory_area', id FROM memory_area;
INSERT INTO zx80_before SELECT 'parameter', id FROM parameter;
INSERT INTO zx80_before SELECT 'parameter_kind', id FROM parameter_kind;
INSERT INTO zx80_before SELECT 'program_layout_field', id FROM program_layout_field;
INSERT INTO zx80_before SELECT 'screen_code', id FROM screen_code;
INSERT INTO zx80_before SELECT 'token', id FROM token;
INSERT INTO zx80_before SELECT 'variable_kind', id FROM variable_kind;
INSERT INTO zx80_before SELECT 'variable_layout_field', id FROM variable_layout_field;

INSERT INTO machine (id, source_block, test_means, code, name, manufacturer, char_encoding, video_kind, video_graphics, video_provided, sound_kind, year, cpu, notes) VALUES (1, 0, 'EMULATOR', 'ZX80', 'Sinclair ZX80', 'Science of Cambridge (Sinclair)', 'PROPRIETARY', 'TERMINAL_BW', 'TEXT_ONLY', 'NATIVE', 'NONE', 1980, 'Z80A (NEC µPD780C-1), 3.25 MHz', '1 KB of RAM as standard. The ZX81 8K ROM was available as an upgrade: it is a different dialect.');
INSERT INTO machine_peripheral (machine_id, kind, provided, notes) VALUES (1, 'CASSETTE', 'NATIVE', 'MIC and EAR sockets for a cassette recorder.');
INSERT INTO dialect (id, source_block, code, name, version, author, year, description, notes) VALUES (1, 0, 'SINCLAIR_ZX80_4K', 'Sinclair ZX80 BASIC', '(4K)', 'John Grant (Nine Tiles)', 1980, 'The 4K integer BASIC of the Sinclair ZX80, 1980: numbers are 16-bit integers, strings have one-letter names and whole keywords are typed with one key.', 'Integer-only BASIC: numbers are 16-bit signed integers and there is no floating point.');
INSERT INTO layer (id, code, name, kind, year, control_name_fallback) VALUES (1, 'ZX80_4K_core', 'Sinclair ZX80 BASIC (4K)', 'CORE', 1980, 'NONE');
INSERT INTO dialect_layer (dialect_id, layer_id, position) VALUES (1, 1, 1);
INSERT INTO machine_dialect (machine_id, dialect_id, medium, is_default) VALUES (1, 1, 'ROM', 1);

INSERT INTO charset (machine_id, id, code, name, width, height, is_default, description) VALUES (1, 1, 'ZX80_ROM', 'ROM character set', 8, 8, 1, '64 characters and their inverses; non-printable codes appear as ''?'' and tokens as their keyword.');
INSERT INTO glyph (charset_id, code, bitmap, inverse_of, unicode, unicode_name, unicode_evidence, no_unicode, unicode_pua, pua_name, name, notes, evidence) VALUES (1, 0, '0000000000000000', NULL, ' ', 'SPACE', 'MANUAL', 0, NULL, NULL, 'space', NULL, 'MANUAL');
INSERT INTO glyph (charset_id, code, bitmap, inverse_of, unicode, unicode_name, unicode_evidence, no_unicode, unicode_pua, pua_name, name, notes, evidence) VALUES (1, 1, '0014140000000000', NULL, '"', 'QUOTATION MARK', 'MANUAL', 0, NULL, NULL, 'quote', NULL, 'MANUAL');
INSERT INTO glyph (charset_id, code, bitmap, inverse_of, unicode, unicode_name, unicode_evidence, no_unicode, unicode_pua, pua_name, name, notes, evidence) VALUES (1, 2, 'F0F0F0F0F0F0F0F0', NULL, '▌', 'LEFT HALF BLOCK', 'MANUAL', 0, NULL, NULL, 'graphic', NULL, 'MANUAL');
INSERT INTO glyph (charset_id, code, bitmap, inverse_of, unicode, unicode_name, unicode_evidence, no_unicode, unicode_pua, pua_name, name, notes, evidence) VALUES (1, 3, '00000000FFFFFFFF', NULL, '▄', 'LOWER HALF BLOCK', 'MANUAL', 0, NULL, NULL, 'graphic', NULL, 'MANUAL');
INSERT INTO glyph (charset_id, code, bitmap, inverse_of, unicode, unicode_name, unicode_evidence, no_unicode, unicode_pua, pua_name, name, notes, evidence) VALUES (1, 4, 'F0F0F0F000000000', NULL, '▘', 'QUADRANT UPPER LEFT', 'MANUAL', 0, NULL, NULL, 'graphic', NULL, 'MANUAL');
INSERT INTO glyph (charset_id, code, bitmap, inverse_of, unicode, unicode_name, unicode_evidence, no_unicode, unicode_pua, pua_name, name, notes, evidence) VALUES (1, 5, '0F0F0F0F00000000', NULL, '▝', 'QUADRANT UPPER RIGHT', 'MANUAL', 0, NULL, NULL, 'graphic', NULL, 'MANUAL');
INSERT INTO glyph (charset_id, code, bitmap, inverse_of, unicode, unicode_name, unicode_evidence, no_unicode, unicode_pua, pua_name, name, notes, evidence) VALUES (1, 6, '00000000F0F0F0F0', NULL, '▖', 'QUADRANT LOWER LEFT', 'MANUAL', 0, NULL, NULL, 'graphic', NULL, 'MANUAL');
INSERT INTO glyph (charset_id, code, bitmap, inverse_of, unicode, unicode_name, unicode_evidence, no_unicode, unicode_pua, pua_name, name, notes, evidence) VALUES (1, 7, '000000000F0F0F0F', NULL, '▗', 'QUADRANT LOWER RIGHT', 'MANUAL', 0, NULL, NULL, 'graphic', NULL, 'MANUAL');
INSERT INTO glyph (charset_id, code, bitmap, inverse_of, unicode, unicode_name, unicode_evidence, no_unicode, unicode_pua, pua_name, name, notes, evidence) VALUES (1, 8, '0F0F0F0FF0F0F0F0', NULL, '▞', 'QUADRANT UPPER RIGHT AND LOWER LEFT', 'MANUAL', 0, NULL, NULL, 'graphic', NULL, 'MANUAL');
INSERT INTO glyph (charset_id, code, bitmap, inverse_of, unicode, unicode_name, unicode_evidence, no_unicode, unicode_pua, pua_name, name, notes, evidence) VALUES (1, 9, 'AA55AA55AA55AA55', NULL, '▒', 'MEDIUM SHADE', 'MANUAL', 0, NULL, NULL, 'graphic', NULL, 'MANUAL');
INSERT INTO glyph (charset_id, code, bitmap, inverse_of, unicode, unicode_name, unicode_evidence, no_unicode, unicode_pua, pua_name, name, notes, evidence) VALUES (1, 10, '00000000AA55AA55', NULL, '🮏', 'LOWER HALF MEDIUM SHADE', 'MANUAL', 0, NULL, NULL, 'graphic', NULL, 'MANUAL');
INSERT INTO glyph (charset_id, code, bitmap, inverse_of, unicode, unicode_name, unicode_evidence, no_unicode, unicode_pua, pua_name, name, notes, evidence) VALUES (1, 11, 'AA55AA5500000000', NULL, '🮎', 'UPPER HALF MEDIUM SHADE', 'MANUAL', 0, NULL, NULL, 'graphic', NULL, 'MANUAL');
INSERT INTO glyph (charset_id, code, bitmap, inverse_of, unicode, unicode_name, unicode_evidence, no_unicode, unicode_pua, pua_name, name, notes, evidence) VALUES (1, 12, '001E217820207F00', NULL, '£', 'POUND SIGN', 'MANUAL', 0, NULL, NULL, NULL, NULL, 'MANUAL');
INSERT INTO glyph (charset_id, code, bitmap, inverse_of, unicode, unicode_name, unicode_evidence, no_unicode, unicode_pua, pua_name, name, notes, evidence) VALUES (1, 13, '00083E483E093E08', NULL, '$', 'DOLLAR SIGN', 'MANUAL', 0, NULL, NULL, NULL, NULL, 'MANUAL');
INSERT INTO glyph (charset_id, code, bitmap, inverse_of, unicode, unicode_name, unicode_evidence, no_unicode, unicode_pua, pua_name, name, notes, evidence) VALUES (1, 14, '0000000800000800', NULL, ':', 'COLON', 'MANUAL', 0, NULL, NULL, NULL, NULL, 'MANUAL');
INSERT INTO glyph (charset_id, code, bitmap, inverse_of, unicode, unicode_name, unicode_evidence, no_unicode, unicode_pua, pua_name, name, notes, evidence) VALUES (1, 15, '003E410608000800', NULL, '?', 'QUESTION MARK', 'MANUAL', 0, NULL, NULL, NULL, NULL, 'MANUAL');
INSERT INTO glyph (charset_id, code, bitmap, inverse_of, unicode, unicode_name, unicode_evidence, no_unicode, unicode_pua, pua_name, name, notes, evidence) VALUES (1, 16, '0004080808080400', NULL, '(', 'LEFT PARENTHESIS', 'MANUAL', 0, NULL, NULL, NULL, NULL, 'MANUAL');
INSERT INTO glyph (charset_id, code, bitmap, inverse_of, unicode, unicode_name, unicode_evidence, no_unicode, unicode_pua, pua_name, name, notes, evidence) VALUES (1, 17, '0010080808081000', NULL, ')', 'RIGHT PARENTHESIS', 'MANUAL', 0, NULL, NULL, NULL, NULL, 'MANUAL');
INSERT INTO glyph (charset_id, code, bitmap, inverse_of, unicode, unicode_name, unicode_evidence, no_unicode, unicode_pua, pua_name, name, notes, evidence) VALUES (1, 18, '000000003E000000', NULL, '-', 'HYPHEN-MINUS', 'MANUAL', 0, NULL, NULL, NULL, NULL, 'MANUAL');
INSERT INTO glyph (charset_id, code, bitmap, inverse_of, unicode, unicode_name, unicode_evidence, no_unicode, unicode_pua, pua_name, name, notes, evidence) VALUES (1, 19, '000008083E080800', NULL, '+', 'PLUS SIGN', 'MANUAL', 0, NULL, NULL, NULL, NULL, 'MANUAL');
INSERT INTO glyph (charset_id, code, bitmap, inverse_of, unicode, unicode_name, unicode_evidence, no_unicode, unicode_pua, pua_name, name, notes, evidence) VALUES (1, 20, '00002A1C081C2A00', NULL, '*', 'ASTERISK', 'MANUAL', 0, NULL, NULL, NULL, NULL, 'MANUAL');
INSERT INTO glyph (charset_id, code, bitmap, inverse_of, unicode, unicode_name, unicode_evidence, no_unicode, unicode_pua, pua_name, name, notes, evidence) VALUES (1, 21, '0000020408102000', NULL, '/', 'SOLIDUS', 'MANUAL', 0, NULL, NULL, NULL, NULL, 'MANUAL');
INSERT INTO glyph (charset_id, code, bitmap, inverse_of, unicode, unicode_name, unicode_evidence, no_unicode, unicode_pua, pua_name, name, notes, evidence) VALUES (1, 22, '0000003E003E0000', NULL, '=', 'EQUALS SIGN', 'MANUAL', 0, NULL, NULL, NULL, NULL, 'MANUAL');
INSERT INTO glyph (charset_id, code, bitmap, inverse_of, unicode, unicode_name, unicode_evidence, no_unicode, unicode_pua, pua_name, name, notes, evidence) VALUES (1, 23, '0000100804081000', NULL, '>', 'GREATER-THAN SIGN', 'MANUAL', 0, NULL, NULL, NULL, NULL, 'MANUAL');
INSERT INTO glyph (charset_id, code, bitmap, inverse_of, unicode, unicode_name, unicode_evidence, no_unicode, unicode_pua, pua_name, name, notes, evidence) VALUES (1, 24, '0000040810080400', NULL, '<', 'LESS-THAN SIGN', 'MANUAL', 0, NULL, NULL, NULL, NULL, 'MANUAL');
INSERT INTO glyph (charset_id, code, bitmap, inverse_of, unicode, unicode_name, unicode_evidence, no_unicode, unicode_pua, pua_name, name, notes, evidence) VALUES (1, 25, '0000080000080810', NULL, ';', 'SEMICOLON', 'MANUAL', 0, NULL, NULL, NULL, NULL, 'MANUAL');
INSERT INTO glyph (charset_id, code, bitmap, inverse_of, unicode, unicode_name, unicode_evidence, no_unicode, unicode_pua, pua_name, name, notes, evidence) VALUES (1, 26, '0000000000080810', NULL, ',', 'COMMA', 'MANUAL', 0, NULL, NULL, NULL, NULL, 'MANUAL');
INSERT INTO glyph (charset_id, code, bitmap, inverse_of, unicode, unicode_name, unicode_evidence, no_unicode, unicode_pua, pua_name, name, notes, evidence) VALUES (1, 27, '00000000000C0C00', NULL, '.', 'FULL STOP', 'MANUAL', 0, NULL, NULL, NULL, NULL, 'MANUAL');
INSERT INTO glyph (charset_id, code, bitmap, inverse_of, unicode, unicode_name, unicode_evidence, no_unicode, unicode_pua, pua_name, name, notes, evidence) VALUES (1, 28, '001C224141221C00', NULL, '0', 'DIGIT ZERO', 'MANUAL', 0, NULL, NULL, NULL, NULL, 'MANUAL');
INSERT INTO glyph (charset_id, code, bitmap, inverse_of, unicode, unicode_name, unicode_evidence, no_unicode, unicode_pua, pua_name, name, notes, evidence) VALUES (1, 29, '000C140404041E00', NULL, '1', 'DIGIT ONE', 'MANUAL', 0, NULL, NULL, NULL, NULL, 'MANUAL');
INSERT INTO glyph (charset_id, code, bitmap, inverse_of, unicode, unicode_name, unicode_evidence, no_unicode, unicode_pua, pua_name, name, notes, evidence) VALUES (1, 30, '003E41013E407F00', NULL, '2', 'DIGIT TWO', 'MANUAL', 0, NULL, NULL, NULL, NULL, 'MANUAL');
INSERT INTO glyph (charset_id, code, bitmap, inverse_of, unicode, unicode_name, unicode_evidence, no_unicode, unicode_pua, pua_name, name, notes, evidence) VALUES (1, 31, '003E410601413E00', NULL, '3', 'DIGIT THREE', 'MANUAL', 0, NULL, NULL, NULL, NULL, 'MANUAL');
INSERT INTO glyph (charset_id, code, bitmap, inverse_of, unicode, unicode_name, unicode_evidence, no_unicode, unicode_pua, pua_name, name, notes, evidence) VALUES (1, 32, '000C1424447F0400', NULL, '4', 'DIGIT FOUR', 'MANUAL', 0, NULL, NULL, NULL, NULL, 'MANUAL');
INSERT INTO glyph (charset_id, code, bitmap, inverse_of, unicode, unicode_name, unicode_evidence, no_unicode, unicode_pua, pua_name, name, notes, evidence) VALUES (1, 33, '007F407E01413E00', NULL, '5', 'DIGIT FIVE', 'MANUAL', 0, NULL, NULL, NULL, NULL, 'MANUAL');
INSERT INTO glyph (charset_id, code, bitmap, inverse_of, unicode, unicode_name, unicode_evidence, no_unicode, unicode_pua, pua_name, name, notes, evidence) VALUES (1, 34, '003E407E41413E00', NULL, '6', 'DIGIT SIX', 'MANUAL', 0, NULL, NULL, NULL, NULL, 'MANUAL');
INSERT INTO glyph (charset_id, code, bitmap, inverse_of, unicode, unicode_name, unicode_evidence, no_unicode, unicode_pua, pua_name, name, notes, evidence) VALUES (1, 35, '007F010204080800', NULL, '7', 'DIGIT SEVEN', 'MANUAL', 0, NULL, NULL, NULL, NULL, 'MANUAL');
INSERT INTO glyph (charset_id, code, bitmap, inverse_of, unicode, unicode_name, unicode_evidence, no_unicode, unicode_pua, pua_name, name, notes, evidence) VALUES (1, 36, '003E413E41413E00', NULL, '8', 'DIGIT EIGHT', 'MANUAL', 0, NULL, NULL, NULL, NULL, 'MANUAL');
INSERT INTO glyph (charset_id, code, bitmap, inverse_of, unicode, unicode_name, unicode_evidence, no_unicode, unicode_pua, pua_name, name, notes, evidence) VALUES (1, 37, '003E41413F013E00', NULL, '9', 'DIGIT NINE', 'MANUAL', 0, NULL, NULL, NULL, NULL, 'MANUAL');
INSERT INTO glyph (charset_id, code, bitmap, inverse_of, unicode, unicode_name, unicode_evidence, no_unicode, unicode_pua, pua_name, name, notes, evidence) VALUES (1, 38, '003E41417F414100', NULL, 'A', 'LATIN CAPITAL LETTER A', 'MANUAL', 0, NULL, NULL, NULL, NULL, 'MANUAL');
INSERT INTO glyph (charset_id, code, bitmap, inverse_of, unicode, unicode_name, unicode_evidence, no_unicode, unicode_pua, pua_name, name, notes, evidence) VALUES (1, 39, '007E417E41417E00', NULL, 'B', 'LATIN CAPITAL LETTER B', 'MANUAL', 0, NULL, NULL, NULL, NULL, 'MANUAL');
INSERT INTO glyph (charset_id, code, bitmap, inverse_of, unicode, unicode_name, unicode_evidence, no_unicode, unicode_pua, pua_name, name, notes, evidence) VALUES (1, 40, '001E214040211E00', NULL, 'C', 'LATIN CAPITAL LETTER C', 'MANUAL', 0, NULL, NULL, NULL, NULL, 'MANUAL');
INSERT INTO glyph (charset_id, code, bitmap, inverse_of, unicode, unicode_name, unicode_evidence, no_unicode, unicode_pua, pua_name, name, notes, evidence) VALUES (1, 41, '007C424141427C00', NULL, 'D', 'LATIN CAPITAL LETTER D', 'MANUAL', 0, NULL, NULL, NULL, NULL, 'MANUAL');
INSERT INTO glyph (charset_id, code, bitmap, inverse_of, unicode, unicode_name, unicode_evidence, no_unicode, unicode_pua, pua_name, name, notes, evidence) VALUES (1, 42, '007F407C40407F00', NULL, 'E', 'LATIN CAPITAL LETTER E', 'MANUAL', 0, NULL, NULL, NULL, NULL, 'MANUAL');
INSERT INTO glyph (charset_id, code, bitmap, inverse_of, unicode, unicode_name, unicode_evidence, no_unicode, unicode_pua, pua_name, name, notes, evidence) VALUES (1, 43, '007F407C40404000', NULL, 'F', 'LATIN CAPITAL LETTER F', 'MANUAL', 0, NULL, NULL, NULL, NULL, 'MANUAL');
INSERT INTO glyph (charset_id, code, bitmap, inverse_of, unicode, unicode_name, unicode_evidence, no_unicode, unicode_pua, pua_name, name, notes, evidence) VALUES (1, 44, '001E214047211E00', NULL, 'G', 'LATIN CAPITAL LETTER G', 'MANUAL', 0, NULL, NULL, NULL, NULL, 'MANUAL');
INSERT INTO glyph (charset_id, code, bitmap, inverse_of, unicode, unicode_name, unicode_evidence, no_unicode, unicode_pua, pua_name, name, notes, evidence) VALUES (1, 45, '0041417F41414100', NULL, 'H', 'LATIN CAPITAL LETTER H', 'MANUAL', 0, NULL, NULL, NULL, NULL, 'MANUAL');
INSERT INTO glyph (charset_id, code, bitmap, inverse_of, unicode, unicode_name, unicode_evidence, no_unicode, unicode_pua, pua_name, name, notes, evidence) VALUES (1, 46, '003E080808083E00', NULL, 'I', 'LATIN CAPITAL LETTER I', 'MANUAL', 0, NULL, NULL, NULL, NULL, 'MANUAL');
INSERT INTO glyph (charset_id, code, bitmap, inverse_of, unicode, unicode_name, unicode_evidence, no_unicode, unicode_pua, pua_name, name, notes, evidence) VALUES (1, 47, '0002020242221C00', NULL, 'J', 'LATIN CAPITAL LETTER J', 'MANUAL', 0, NULL, NULL, NULL, NULL, 'MANUAL');
INSERT INTO glyph (charset_id, code, bitmap, inverse_of, unicode, unicode_name, unicode_evidence, no_unicode, unicode_pua, pua_name, name, notes, evidence) VALUES (1, 48, '0042447844424100', NULL, 'K', 'LATIN CAPITAL LETTER K', 'MANUAL', 0, NULL, NULL, NULL, NULL, 'MANUAL');
INSERT INTO glyph (charset_id, code, bitmap, inverse_of, unicode, unicode_name, unicode_evidence, no_unicode, unicode_pua, pua_name, name, notes, evidence) VALUES (1, 49, '0040404040407F00', NULL, 'L', 'LATIN CAPITAL LETTER L', 'MANUAL', 0, NULL, NULL, NULL, NULL, 'MANUAL');
INSERT INTO glyph (charset_id, code, bitmap, inverse_of, unicode, unicode_name, unicode_evidence, no_unicode, unicode_pua, pua_name, name, notes, evidence) VALUES (1, 50, '0041635549414100', NULL, 'M', 'LATIN CAPITAL LETTER M', 'MANUAL', 0, NULL, NULL, NULL, NULL, 'MANUAL');
INSERT INTO glyph (charset_id, code, bitmap, inverse_of, unicode, unicode_name, unicode_evidence, no_unicode, unicode_pua, pua_name, name, notes, evidence) VALUES (1, 51, '0061514945434100', NULL, 'N', 'LATIN CAPITAL LETTER N', 'MANUAL', 0, NULL, NULL, NULL, NULL, 'MANUAL');
INSERT INTO glyph (charset_id, code, bitmap, inverse_of, unicode, unicode_name, unicode_evidence, no_unicode, unicode_pua, pua_name, name, notes, evidence) VALUES (1, 52, '003E414141413E00', NULL, 'O', 'LATIN CAPITAL LETTER O', 'MANUAL', 0, NULL, NULL, NULL, NULL, 'MANUAL');
INSERT INTO glyph (charset_id, code, bitmap, inverse_of, unicode, unicode_name, unicode_evidence, no_unicode, unicode_pua, pua_name, name, notes, evidence) VALUES (1, 53, '007E41417E404000', NULL, 'P', 'LATIN CAPITAL LETTER P', 'MANUAL', 0, NULL, NULL, NULL, NULL, 'MANUAL');
INSERT INTO glyph (charset_id, code, bitmap, inverse_of, unicode, unicode_name, unicode_evidence, no_unicode, unicode_pua, pua_name, name, notes, evidence) VALUES (1, 54, '003E414149453E00', NULL, 'Q', 'LATIN CAPITAL LETTER Q', 'MANUAL', 0, NULL, NULL, NULL, NULL, 'MANUAL');
INSERT INTO glyph (charset_id, code, bitmap, inverse_of, unicode, unicode_name, unicode_evidence, no_unicode, unicode_pua, pua_name, name, notes, evidence) VALUES (1, 55, '007E41417E444200', NULL, 'R', 'LATIN CAPITAL LETTER R', 'MANUAL', 0, NULL, NULL, NULL, NULL, 'MANUAL');
INSERT INTO glyph (charset_id, code, bitmap, inverse_of, unicode, unicode_name, unicode_evidence, no_unicode, unicode_pua, pua_name, name, notes, evidence) VALUES (1, 56, '003E403E01413E00', NULL, 'S', 'LATIN CAPITAL LETTER S', 'MANUAL', 0, NULL, NULL, NULL, NULL, 'MANUAL');
INSERT INTO glyph (charset_id, code, bitmap, inverse_of, unicode, unicode_name, unicode_evidence, no_unicode, unicode_pua, pua_name, name, notes, evidence) VALUES (1, 57, '007F080808080800', NULL, 'T', 'LATIN CAPITAL LETTER T', 'MANUAL', 0, NULL, NULL, NULL, NULL, 'MANUAL');
INSERT INTO glyph (charset_id, code, bitmap, inverse_of, unicode, unicode_name, unicode_evidence, no_unicode, unicode_pua, pua_name, name, notes, evidence) VALUES (1, 58, '0041414141413E00', NULL, 'U', 'LATIN CAPITAL LETTER U', 'MANUAL', 0, NULL, NULL, NULL, NULL, 'MANUAL');
INSERT INTO glyph (charset_id, code, bitmap, inverse_of, unicode, unicode_name, unicode_evidence, no_unicode, unicode_pua, pua_name, name, notes, evidence) VALUES (1, 59, '0041414122140800', NULL, 'V', 'LATIN CAPITAL LETTER V', 'MANUAL', 0, NULL, NULL, NULL, NULL, 'MANUAL');
INSERT INTO glyph (charset_id, code, bitmap, inverse_of, unicode, unicode_name, unicode_evidence, no_unicode, unicode_pua, pua_name, name, notes, evidence) VALUES (1, 60, '0041414149552200', NULL, 'W', 'LATIN CAPITAL LETTER W', 'MANUAL', 0, NULL, NULL, NULL, NULL, 'MANUAL');
INSERT INTO glyph (charset_id, code, bitmap, inverse_of, unicode, unicode_name, unicode_evidence, no_unicode, unicode_pua, pua_name, name, notes, evidence) VALUES (1, 61, '0021120C0C122100', NULL, 'X', 'LATIN CAPITAL LETTER X', 'MANUAL', 0, NULL, NULL, NULL, NULL, 'MANUAL');
INSERT INTO glyph (charset_id, code, bitmap, inverse_of, unicode, unicode_name, unicode_evidence, no_unicode, unicode_pua, pua_name, name, notes, evidence) VALUES (1, 62, '0041221C08080800', NULL, 'Y', 'LATIN CAPITAL LETTER Y', 'MANUAL', 0, NULL, NULL, NULL, NULL, 'MANUAL');
INSERT INTO glyph (charset_id, code, bitmap, inverse_of, unicode, unicode_name, unicode_evidence, no_unicode, unicode_pua, pua_name, name, notes, evidence) VALUES (1, 63, '007F020408107F00', NULL, 'Z', 'LATIN CAPITAL LETTER Z', 'MANUAL', 0, NULL, NULL, NULL, NULL, 'MANUAL');
INSERT INTO glyph (charset_id, code, bitmap, inverse_of, unicode, unicode_name, unicode_evidence, no_unicode, unicode_pua, pua_name, name, notes, evidence) VALUES (1, 128, 'FFFFFFFFFFFFFFFF', 0, '█', 'FULL BLOCK', 'MANUAL', 0, NULL, NULL, 'inverse space', NULL, 'MANUAL');
INSERT INTO glyph (charset_id, code, bitmap, inverse_of, unicode, unicode_name, unicode_evidence, no_unicode, unicode_pua, pua_name, name, notes, evidence) VALUES (1, 129, 'FFEBEBFFFFFFFFFF', 1, NULL, NULL, 'INFERRED', 1, '󰀗', 'B2B INVERSE QUOTATION MARK', NULL, 'Video-inverse copy of 0x01 (the exact complement of its bitmap): no character has this shape; the approximation table gives U+0022', 'MANUAL');
INSERT INTO glyph (charset_id, code, bitmap, inverse_of, unicode, unicode_name, unicode_evidence, no_unicode, unicode_pua, pua_name, name, notes, evidence) VALUES (1, 130, '0F0F0F0F0F0F0F0F', 2, '▐', 'RIGHT HALF BLOCK', 'MANUAL', 0, NULL, NULL, 'inverse graphic', NULL, 'MANUAL');
INSERT INTO glyph (charset_id, code, bitmap, inverse_of, unicode, unicode_name, unicode_evidence, no_unicode, unicode_pua, pua_name, name, notes, evidence) VALUES (1, 131, 'FFFFFFFF00000000', 3, '▀', 'UPPER HALF BLOCK', 'MANUAL', 0, NULL, NULL, 'inverse graphic', NULL, 'MANUAL');
INSERT INTO glyph (charset_id, code, bitmap, inverse_of, unicode, unicode_name, unicode_evidence, no_unicode, unicode_pua, pua_name, name, notes, evidence) VALUES (1, 132, '0F0F0F0FFFFFFFFF', 4, '▟', 'QUADRANT UPPER RIGHT AND LOWER LEFT AND LOWER RIGHT', 'MANUAL', 0, NULL, NULL, 'inverse graphic', NULL, 'MANUAL');
INSERT INTO glyph (charset_id, code, bitmap, inverse_of, unicode, unicode_name, unicode_evidence, no_unicode, unicode_pua, pua_name, name, notes, evidence) VALUES (1, 133, 'F0F0F0F0FFFFFFFF', 5, '▙', 'QUADRANT UPPER LEFT AND LOWER LEFT AND LOWER RIGHT', 'MANUAL', 0, NULL, NULL, 'inverse graphic', NULL, 'MANUAL');
INSERT INTO glyph (charset_id, code, bitmap, inverse_of, unicode, unicode_name, unicode_evidence, no_unicode, unicode_pua, pua_name, name, notes, evidence) VALUES (1, 134, 'FFFFFFFF0F0F0F0F', 6, '▜', 'QUADRANT UPPER LEFT AND UPPER RIGHT AND LOWER RIGHT', 'MANUAL', 0, NULL, NULL, 'inverse graphic', NULL, 'MANUAL');
INSERT INTO glyph (charset_id, code, bitmap, inverse_of, unicode, unicode_name, unicode_evidence, no_unicode, unicode_pua, pua_name, name, notes, evidence) VALUES (1, 135, 'FFFFFFFFF0F0F0F0', 7, '▛', 'QUADRANT UPPER LEFT AND UPPER RIGHT AND LOWER LEFT', 'MANUAL', 0, NULL, NULL, 'inverse graphic', NULL, 'MANUAL');
INSERT INTO glyph (charset_id, code, bitmap, inverse_of, unicode, unicode_name, unicode_evidence, no_unicode, unicode_pua, pua_name, name, notes, evidence) VALUES (1, 136, 'F0F0F0F00F0F0F0F', 8, '▚', 'QUADRANT UPPER LEFT AND LOWER RIGHT', 'MANUAL', 0, NULL, NULL, 'inverse graphic', NULL, 'MANUAL');
INSERT INTO glyph (charset_id, code, bitmap, inverse_of, unicode, unicode_name, unicode_evidence, no_unicode, unicode_pua, pua_name, name, notes, evidence) VALUES (1, 137, '55AA55AA55AA55AA', 9, '🮐', 'INVERSE MEDIUM SHADE', 'MANUAL', 0, NULL, NULL, 'inverse graphic', NULL, 'MANUAL');
INSERT INTO glyph (charset_id, code, bitmap, inverse_of, unicode, unicode_name, unicode_evidence, no_unicode, unicode_pua, pua_name, name, notes, evidence) VALUES (1, 138, 'FFFFFFFF55AA55AA', 10, '🮑', 'UPPER HALF BLOCK AND LOWER HALF INVERSE MEDIUM SHADE', 'MANUAL', 0, NULL, NULL, 'inverse graphic', NULL, 'MANUAL');
INSERT INTO glyph (charset_id, code, bitmap, inverse_of, unicode, unicode_name, unicode_evidence, no_unicode, unicode_pua, pua_name, name, notes, evidence) VALUES (1, 139, '55AA55AAFFFFFFFF', 11, '🮒', 'UPPER HALF INVERSE MEDIUM SHADE AND LOWER HALF BLOCK', 'MANUAL', 0, NULL, NULL, 'inverse graphic', NULL, 'MANUAL');
INSERT INTO glyph (charset_id, code, bitmap, inverse_of, unicode, unicode_name, unicode_evidence, no_unicode, unicode_pua, pua_name, name, notes, evidence) VALUES (1, 140, 'FFE1DE87DFDF80FF', 12, NULL, NULL, 'INFERRED', 1, '󰀘', 'B2B INVERSE POUND SIGN', NULL, 'Video-inverse copy of 0x0C (the exact complement of its bitmap): no character has this shape; the approximation table gives U+00A3', 'MANUAL');
INSERT INTO glyph (charset_id, code, bitmap, inverse_of, unicode, unicode_name, unicode_evidence, no_unicode, unicode_pua, pua_name, name, notes, evidence) VALUES (1, 141, 'FFF7C1B7C1F6C1F7', 13, NULL, NULL, 'INFERRED', 1, '󰀙', 'B2B INVERSE DOLLAR SIGN', NULL, 'Video-inverse copy of 0x0D (the exact complement of its bitmap): no character has this shape; the approximation table gives U+0024', 'MANUAL');
INSERT INTO glyph (charset_id, code, bitmap, inverse_of, unicode, unicode_name, unicode_evidence, no_unicode, unicode_pua, pua_name, name, notes, evidence) VALUES (1, 142, 'FFFFFFF7FFFFF7FF', 14, NULL, NULL, 'INFERRED', 1, '󰀚', 'B2B INVERSE COLON', NULL, 'Video-inverse copy of 0x0E (the exact complement of its bitmap): no character has this shape; the approximation table gives U+003A', 'MANUAL');
INSERT INTO glyph (charset_id, code, bitmap, inverse_of, unicode, unicode_name, unicode_evidence, no_unicode, unicode_pua, pua_name, name, notes, evidence) VALUES (1, 143, 'FFC1BEF9F7FFF7FF', 15, NULL, NULL, 'INFERRED', 1, '󰀛', 'B2B INVERSE QUESTION MARK', NULL, 'Video-inverse copy of 0x0F (the exact complement of its bitmap): no character has this shape; the approximation table gives U+003F', 'MANUAL');
INSERT INTO glyph (charset_id, code, bitmap, inverse_of, unicode, unicode_name, unicode_evidence, no_unicode, unicode_pua, pua_name, name, notes, evidence) VALUES (1, 144, 'FFFBF7F7F7F7FBFF', 16, NULL, NULL, 'INFERRED', 1, '󰀜', 'B2B INVERSE LEFT PARENTHESIS', NULL, 'Video-inverse copy of 0x10 (the exact complement of its bitmap): no character has this shape; the approximation table gives U+0028', 'MANUAL');
INSERT INTO glyph (charset_id, code, bitmap, inverse_of, unicode, unicode_name, unicode_evidence, no_unicode, unicode_pua, pua_name, name, notes, evidence) VALUES (1, 145, 'FFEFF7F7F7F7EFFF', 17, NULL, NULL, 'INFERRED', 1, '󰀝', 'B2B INVERSE RIGHT PARENTHESIS', NULL, 'Video-inverse copy of 0x11 (the exact complement of its bitmap): no character has this shape; the approximation table gives U+0029', 'MANUAL');
INSERT INTO glyph (charset_id, code, bitmap, inverse_of, unicode, unicode_name, unicode_evidence, no_unicode, unicode_pua, pua_name, name, notes, evidence) VALUES (1, 146, 'FFFFFFFFC1FFFFFF', 18, NULL, NULL, 'INFERRED', 1, '󰀞', 'B2B INVERSE HYPHEN-MINUS', NULL, 'Video-inverse copy of 0x12 (the exact complement of its bitmap): no character has this shape; the approximation table gives U+002D', 'MANUAL');
INSERT INTO glyph (charset_id, code, bitmap, inverse_of, unicode, unicode_name, unicode_evidence, no_unicode, unicode_pua, pua_name, name, notes, evidence) VALUES (1, 147, 'FFFFF7F7C1F7F7FF', 19, NULL, NULL, 'INFERRED', 1, '󰀟', 'B2B INVERSE PLUS SIGN', NULL, 'Video-inverse copy of 0x13 (the exact complement of its bitmap): no character has this shape; the approximation table gives U+002B', 'MANUAL');
INSERT INTO glyph (charset_id, code, bitmap, inverse_of, unicode, unicode_name, unicode_evidence, no_unicode, unicode_pua, pua_name, name, notes, evidence) VALUES (1, 148, 'FFFFD5E3F7E3D5FF', 20, NULL, NULL, 'INFERRED', 1, '󰀠', 'B2B INVERSE ASTERISK', NULL, 'Video-inverse copy of 0x14 (the exact complement of its bitmap): no character has this shape; the approximation table gives U+002A', 'MANUAL');
INSERT INTO glyph (charset_id, code, bitmap, inverse_of, unicode, unicode_name, unicode_evidence, no_unicode, unicode_pua, pua_name, name, notes, evidence) VALUES (1, 149, 'FFFFFDFBF7EFDFFF', 21, NULL, NULL, 'INFERRED', 1, '󰀡', 'B2B INVERSE SOLIDUS', NULL, 'Video-inverse copy of 0x15 (the exact complement of its bitmap): no character has this shape; the approximation table gives U+002F', 'MANUAL');
INSERT INTO glyph (charset_id, code, bitmap, inverse_of, unicode, unicode_name, unicode_evidence, no_unicode, unicode_pua, pua_name, name, notes, evidence) VALUES (1, 150, 'FFFFFFC1FFC1FFFF', 22, NULL, NULL, 'INFERRED', 1, '󰀢', 'B2B INVERSE EQUALS SIGN', NULL, 'Video-inverse copy of 0x16 (the exact complement of its bitmap): no character has this shape; the approximation table gives U+003D', 'MANUAL');
INSERT INTO glyph (charset_id, code, bitmap, inverse_of, unicode, unicode_name, unicode_evidence, no_unicode, unicode_pua, pua_name, name, notes, evidence) VALUES (1, 151, 'FFFFEFF7FBF7EFFF', 23, NULL, NULL, 'INFERRED', 1, '󰀣', 'B2B INVERSE GREATER-THAN SIGN', NULL, 'Video-inverse copy of 0x17 (the exact complement of its bitmap): no character has this shape; the approximation table gives U+003E', 'MANUAL');
INSERT INTO glyph (charset_id, code, bitmap, inverse_of, unicode, unicode_name, unicode_evidence, no_unicode, unicode_pua, pua_name, name, notes, evidence) VALUES (1, 152, 'FFFFFBF7EFF7FBFF', 24, NULL, NULL, 'INFERRED', 1, '󰀤', 'B2B INVERSE LESS-THAN SIGN', NULL, 'Video-inverse copy of 0x18 (the exact complement of its bitmap): no character has this shape; the approximation table gives U+003C', 'MANUAL');
INSERT INTO glyph (charset_id, code, bitmap, inverse_of, unicode, unicode_name, unicode_evidence, no_unicode, unicode_pua, pua_name, name, notes, evidence) VALUES (1, 153, 'FFFFF7FFFFF7F7EF', 25, NULL, NULL, 'INFERRED', 1, '󰀥', 'B2B INVERSE SEMICOLON', NULL, 'Video-inverse copy of 0x19 (the exact complement of its bitmap): no character has this shape; the approximation table gives U+003B', 'MANUAL');
INSERT INTO glyph (charset_id, code, bitmap, inverse_of, unicode, unicode_name, unicode_evidence, no_unicode, unicode_pua, pua_name, name, notes, evidence) VALUES (1, 154, 'FFFFFFFFFFF7F7EF', 26, NULL, NULL, 'INFERRED', 1, '󰀦', 'B2B INVERSE COMMA', NULL, 'Video-inverse copy of 0x1A (the exact complement of its bitmap): no character has this shape; the approximation table gives U+002C', 'MANUAL');
INSERT INTO glyph (charset_id, code, bitmap, inverse_of, unicode, unicode_name, unicode_evidence, no_unicode, unicode_pua, pua_name, name, notes, evidence) VALUES (1, 155, 'FFFFFFFFFFF3F3FF', 27, NULL, NULL, 'INFERRED', 1, '󰀧', 'B2B INVERSE FULL STOP', NULL, 'Video-inverse copy of 0x1B (the exact complement of its bitmap): no character has this shape; the approximation table gives U+002E', 'MANUAL');
INSERT INTO glyph (charset_id, code, bitmap, inverse_of, unicode, unicode_name, unicode_evidence, no_unicode, unicode_pua, pua_name, name, notes, evidence) VALUES (1, 156, 'FFE3DDBEBEDDE3FF', 28, NULL, NULL, 'INFERRED', 1, '󰀨', 'B2B INVERSE DIGIT ZERO', NULL, 'Video-inverse copy of 0x1C (the exact complement of its bitmap): no character has this shape; the approximation table gives U+0030', 'MANUAL');
INSERT INTO glyph (charset_id, code, bitmap, inverse_of, unicode, unicode_name, unicode_evidence, no_unicode, unicode_pua, pua_name, name, notes, evidence) VALUES (1, 157, 'FFF3EBFBFBFBE1FF', 29, NULL, NULL, 'INFERRED', 1, '󰀩', 'B2B INVERSE DIGIT ONE', NULL, 'Video-inverse copy of 0x1D (the exact complement of its bitmap): no character has this shape; the approximation table gives U+0031', 'MANUAL');
INSERT INTO glyph (charset_id, code, bitmap, inverse_of, unicode, unicode_name, unicode_evidence, no_unicode, unicode_pua, pua_name, name, notes, evidence) VALUES (1, 158, 'FFC1BEFEC1BF80FF', 30, NULL, NULL, 'INFERRED', 1, '󰀪', 'B2B INVERSE DIGIT TWO', NULL, 'Video-inverse copy of 0x1E (the exact complement of its bitmap): no character has this shape; the approximation table gives U+0032', 'MANUAL');
INSERT INTO glyph (charset_id, code, bitmap, inverse_of, unicode, unicode_name, unicode_evidence, no_unicode, unicode_pua, pua_name, name, notes, evidence) VALUES (1, 159, 'FFC1BEF9FEBEC1FF', 31, NULL, NULL, 'INFERRED', 1, '󰀫', 'B2B INVERSE DIGIT THREE', NULL, 'Video-inverse copy of 0x1F (the exact complement of its bitmap): no character has this shape; the approximation table gives U+0033', 'MANUAL');
INSERT INTO glyph (charset_id, code, bitmap, inverse_of, unicode, unicode_name, unicode_evidence, no_unicode, unicode_pua, pua_name, name, notes, evidence) VALUES (1, 160, 'FFF3EBDBBB80FBFF', 32, NULL, NULL, 'INFERRED', 1, '󰀬', 'B2B INVERSE DIGIT FOUR', NULL, 'Video-inverse copy of 0x20 (the exact complement of its bitmap): no character has this shape; the approximation table gives U+0034', 'MANUAL');
INSERT INTO glyph (charset_id, code, bitmap, inverse_of, unicode, unicode_name, unicode_evidence, no_unicode, unicode_pua, pua_name, name, notes, evidence) VALUES (1, 161, 'FF80BF81FEBEC1FF', 33, NULL, NULL, 'INFERRED', 1, '󰀭', 'B2B INVERSE DIGIT FIVE', NULL, 'Video-inverse copy of 0x21 (the exact complement of its bitmap): no character has this shape; the approximation table gives U+0035', 'MANUAL');
INSERT INTO glyph (charset_id, code, bitmap, inverse_of, unicode, unicode_name, unicode_evidence, no_unicode, unicode_pua, pua_name, name, notes, evidence) VALUES (1, 162, 'FFC1BF81BEBEC1FF', 34, NULL, NULL, 'INFERRED', 1, '󰀮', 'B2B INVERSE DIGIT SIX', NULL, 'Video-inverse copy of 0x22 (the exact complement of its bitmap): no character has this shape; the approximation table gives U+0036', 'MANUAL');
INSERT INTO glyph (charset_id, code, bitmap, inverse_of, unicode, unicode_name, unicode_evidence, no_unicode, unicode_pua, pua_name, name, notes, evidence) VALUES (1, 163, 'FF80FEFDFBF7F7FF', 35, NULL, NULL, 'INFERRED', 1, '󰀯', 'B2B INVERSE DIGIT SEVEN', NULL, 'Video-inverse copy of 0x23 (the exact complement of its bitmap): no character has this shape; the approximation table gives U+0037', 'MANUAL');
INSERT INTO glyph (charset_id, code, bitmap, inverse_of, unicode, unicode_name, unicode_evidence, no_unicode, unicode_pua, pua_name, name, notes, evidence) VALUES (1, 164, 'FFC1BEC1BEBEC1FF', 36, NULL, NULL, 'INFERRED', 1, '󰀰', 'B2B INVERSE DIGIT EIGHT', NULL, 'Video-inverse copy of 0x24 (the exact complement of its bitmap): no character has this shape; the approximation table gives U+0038', 'MANUAL');
INSERT INTO glyph (charset_id, code, bitmap, inverse_of, unicode, unicode_name, unicode_evidence, no_unicode, unicode_pua, pua_name, name, notes, evidence) VALUES (1, 165, 'FFC1BEBEC0FEC1FF', 37, NULL, NULL, 'INFERRED', 1, '󰀱', 'B2B INVERSE DIGIT NINE', NULL, 'Video-inverse copy of 0x25 (the exact complement of its bitmap): no character has this shape; the approximation table gives U+0039', 'MANUAL');
INSERT INTO glyph (charset_id, code, bitmap, inverse_of, unicode, unicode_name, unicode_evidence, no_unicode, unicode_pua, pua_name, name, notes, evidence) VALUES (1, 166, 'FFC1BEBE80BEBEFF', 38, NULL, NULL, 'INFERRED', 1, '󰀲', 'B2B INVERSE LATIN CAPITAL LETTER A', NULL, 'Video-inverse copy of 0x26 (the exact complement of its bitmap): no character has this shape; the approximation table gives U+0041', 'MANUAL');
INSERT INTO glyph (charset_id, code, bitmap, inverse_of, unicode, unicode_name, unicode_evidence, no_unicode, unicode_pua, pua_name, name, notes, evidence) VALUES (1, 167, 'FF81BE81BEBE81FF', 39, NULL, NULL, 'INFERRED', 1, '󰀳', 'B2B INVERSE LATIN CAPITAL LETTER B', NULL, 'Video-inverse copy of 0x27 (the exact complement of its bitmap): no character has this shape; the approximation table gives U+0042', 'MANUAL');
INSERT INTO glyph (charset_id, code, bitmap, inverse_of, unicode, unicode_name, unicode_evidence, no_unicode, unicode_pua, pua_name, name, notes, evidence) VALUES (1, 168, 'FFE1DEBFBFDEE1FF', 40, NULL, NULL, 'INFERRED', 1, '󰀴', 'B2B INVERSE LATIN CAPITAL LETTER C', NULL, 'Video-inverse copy of 0x28 (the exact complement of its bitmap): no character has this shape; the approximation table gives U+0043', 'MANUAL');
INSERT INTO glyph (charset_id, code, bitmap, inverse_of, unicode, unicode_name, unicode_evidence, no_unicode, unicode_pua, pua_name, name, notes, evidence) VALUES (1, 169, 'FF83BDBEBEBD83FF', 41, NULL, NULL, 'INFERRED', 1, '󰀵', 'B2B INVERSE LATIN CAPITAL LETTER D', NULL, 'Video-inverse copy of 0x29 (the exact complement of its bitmap): no character has this shape; the approximation table gives U+0044', 'MANUAL');
INSERT INTO glyph (charset_id, code, bitmap, inverse_of, unicode, unicode_name, unicode_evidence, no_unicode, unicode_pua, pua_name, name, notes, evidence) VALUES (1, 170, 'FF80BF83BFBF80FF', 42, NULL, NULL, 'INFERRED', 1, '󰀶', 'B2B INVERSE LATIN CAPITAL LETTER E', NULL, 'Video-inverse copy of 0x2A (the exact complement of its bitmap): no character has this shape; the approximation table gives U+0045', 'MANUAL');
INSERT INTO glyph (charset_id, code, bitmap, inverse_of, unicode, unicode_name, unicode_evidence, no_unicode, unicode_pua, pua_name, name, notes, evidence) VALUES (1, 171, 'FF80BF83BFBFBFFF', 43, NULL, NULL, 'INFERRED', 1, '󰀷', 'B2B INVERSE LATIN CAPITAL LETTER F', NULL, 'Video-inverse copy of 0x2B (the exact complement of its bitmap): no character has this shape; the approximation table gives U+0046', 'MANUAL');
INSERT INTO glyph (charset_id, code, bitmap, inverse_of, unicode, unicode_name, unicode_evidence, no_unicode, unicode_pua, pua_name, name, notes, evidence) VALUES (1, 172, 'FFE1DEBFB8DEE1FF', 44, NULL, NULL, 'INFERRED', 1, '󰀸', 'B2B INVERSE LATIN CAPITAL LETTER G', NULL, 'Video-inverse copy of 0x2C (the exact complement of its bitmap): no character has this shape; the approximation table gives U+0047', 'MANUAL');
INSERT INTO glyph (charset_id, code, bitmap, inverse_of, unicode, unicode_name, unicode_evidence, no_unicode, unicode_pua, pua_name, name, notes, evidence) VALUES (1, 173, 'FFBEBE80BEBEBEFF', 45, NULL, NULL, 'INFERRED', 1, '󰀹', 'B2B INVERSE LATIN CAPITAL LETTER H', NULL, 'Video-inverse copy of 0x2D (the exact complement of its bitmap): no character has this shape; the approximation table gives U+0048', 'MANUAL');
INSERT INTO glyph (charset_id, code, bitmap, inverse_of, unicode, unicode_name, unicode_evidence, no_unicode, unicode_pua, pua_name, name, notes, evidence) VALUES (1, 174, 'FFC1F7F7F7F7C1FF', 46, NULL, NULL, 'INFERRED', 1, '󰀺', 'B2B INVERSE LATIN CAPITAL LETTER I', NULL, 'Video-inverse copy of 0x2E (the exact complement of its bitmap): no character has this shape; the approximation table gives U+0049', 'MANUAL');
INSERT INTO glyph (charset_id, code, bitmap, inverse_of, unicode, unicode_name, unicode_evidence, no_unicode, unicode_pua, pua_name, name, notes, evidence) VALUES (1, 175, 'FFFDFDFDBDDDE3FF', 47, NULL, NULL, 'INFERRED', 1, '󰀻', 'B2B INVERSE LATIN CAPITAL LETTER J', NULL, 'Video-inverse copy of 0x2F (the exact complement of its bitmap): no character has this shape; the approximation table gives U+004A', 'MANUAL');
INSERT INTO glyph (charset_id, code, bitmap, inverse_of, unicode, unicode_name, unicode_evidence, no_unicode, unicode_pua, pua_name, name, notes, evidence) VALUES (1, 176, 'FFBDBB87BBBDBEFF', 48, NULL, NULL, 'INFERRED', 1, '󰀼', 'B2B INVERSE LATIN CAPITAL LETTER K', NULL, 'Video-inverse copy of 0x30 (the exact complement of its bitmap): no character has this shape; the approximation table gives U+004B', 'MANUAL');
INSERT INTO glyph (charset_id, code, bitmap, inverse_of, unicode, unicode_name, unicode_evidence, no_unicode, unicode_pua, pua_name, name, notes, evidence) VALUES (1, 177, 'FFBFBFBFBFBF80FF', 49, NULL, NULL, 'INFERRED', 1, '󰀽', 'B2B INVERSE LATIN CAPITAL LETTER L', NULL, 'Video-inverse copy of 0x31 (the exact complement of its bitmap): no character has this shape; the approximation table gives U+004C', 'MANUAL');
INSERT INTO glyph (charset_id, code, bitmap, inverse_of, unicode, unicode_name, unicode_evidence, no_unicode, unicode_pua, pua_name, name, notes, evidence) VALUES (1, 178, 'FFBE9CAAB6BEBEFF', 50, NULL, NULL, 'INFERRED', 1, '󰀾', 'B2B INVERSE LATIN CAPITAL LETTER M', NULL, 'Video-inverse copy of 0x32 (the exact complement of its bitmap): no character has this shape; the approximation table gives U+004D', 'MANUAL');
INSERT INTO glyph (charset_id, code, bitmap, inverse_of, unicode, unicode_name, unicode_evidence, no_unicode, unicode_pua, pua_name, name, notes, evidence) VALUES (1, 179, 'FF9EAEB6BABCBEFF', 51, NULL, NULL, 'INFERRED', 1, '󰀿', 'B2B INVERSE LATIN CAPITAL LETTER N', NULL, 'Video-inverse copy of 0x33 (the exact complement of its bitmap): no character has this shape; the approximation table gives U+004E', 'MANUAL');
INSERT INTO glyph (charset_id, code, bitmap, inverse_of, unicode, unicode_name, unicode_evidence, no_unicode, unicode_pua, pua_name, name, notes, evidence) VALUES (1, 180, 'FFC1BEBEBEBEC1FF', 52, NULL, NULL, 'INFERRED', 1, '󰁀', 'B2B INVERSE LATIN CAPITAL LETTER O', NULL, 'Video-inverse copy of 0x34 (the exact complement of its bitmap): no character has this shape; the approximation table gives U+004F', 'MANUAL');
INSERT INTO glyph (charset_id, code, bitmap, inverse_of, unicode, unicode_name, unicode_evidence, no_unicode, unicode_pua, pua_name, name, notes, evidence) VALUES (1, 181, 'FF81BEBE81BFBFFF', 53, NULL, NULL, 'INFERRED', 1, '󰁁', 'B2B INVERSE LATIN CAPITAL LETTER P', NULL, 'Video-inverse copy of 0x35 (the exact complement of its bitmap): no character has this shape; the approximation table gives U+0050', 'MANUAL');
INSERT INTO glyph (charset_id, code, bitmap, inverse_of, unicode, unicode_name, unicode_evidence, no_unicode, unicode_pua, pua_name, name, notes, evidence) VALUES (1, 182, 'FFC1BEBEB6BAC1FF', 54, NULL, NULL, 'INFERRED', 1, '󰁂', 'B2B INVERSE LATIN CAPITAL LETTER Q', NULL, 'Video-inverse copy of 0x36 (the exact complement of its bitmap): no character has this shape; the approximation table gives U+0051', 'MANUAL');
INSERT INTO glyph (charset_id, code, bitmap, inverse_of, unicode, unicode_name, unicode_evidence, no_unicode, unicode_pua, pua_name, name, notes, evidence) VALUES (1, 183, 'FF81BEBE81BBBDFF', 55, NULL, NULL, 'INFERRED', 1, '󰁃', 'B2B INVERSE LATIN CAPITAL LETTER R', NULL, 'Video-inverse copy of 0x37 (the exact complement of its bitmap): no character has this shape; the approximation table gives U+0052', 'MANUAL');
INSERT INTO glyph (charset_id, code, bitmap, inverse_of, unicode, unicode_name, unicode_evidence, no_unicode, unicode_pua, pua_name, name, notes, evidence) VALUES (1, 184, 'FFC1BFC1FEBEC1FF', 56, NULL, NULL, 'INFERRED', 1, '󰁄', 'B2B INVERSE LATIN CAPITAL LETTER S', NULL, 'Video-inverse copy of 0x38 (the exact complement of its bitmap): no character has this shape; the approximation table gives U+0053', 'MANUAL');
INSERT INTO glyph (charset_id, code, bitmap, inverse_of, unicode, unicode_name, unicode_evidence, no_unicode, unicode_pua, pua_name, name, notes, evidence) VALUES (1, 185, 'FF80F7F7F7F7F7FF', 57, NULL, NULL, 'INFERRED', 1, '󰁅', 'B2B INVERSE LATIN CAPITAL LETTER T', NULL, 'Video-inverse copy of 0x39 (the exact complement of its bitmap): no character has this shape; the approximation table gives U+0054', 'MANUAL');
INSERT INTO glyph (charset_id, code, bitmap, inverse_of, unicode, unicode_name, unicode_evidence, no_unicode, unicode_pua, pua_name, name, notes, evidence) VALUES (1, 186, 'FFBEBEBEBEBEC1FF', 58, NULL, NULL, 'INFERRED', 1, '󰁆', 'B2B INVERSE LATIN CAPITAL LETTER U', NULL, 'Video-inverse copy of 0x3A (the exact complement of its bitmap): no character has this shape; the approximation table gives U+0055', 'MANUAL');
INSERT INTO glyph (charset_id, code, bitmap, inverse_of, unicode, unicode_name, unicode_evidence, no_unicode, unicode_pua, pua_name, name, notes, evidence) VALUES (1, 187, 'FFBEBEBEDDEBF7FF', 59, NULL, NULL, 'INFERRED', 1, '󰁇', 'B2B INVERSE LATIN CAPITAL LETTER V', NULL, 'Video-inverse copy of 0x3B (the exact complement of its bitmap): no character has this shape; the approximation table gives U+0056', 'MANUAL');
INSERT INTO glyph (charset_id, code, bitmap, inverse_of, unicode, unicode_name, unicode_evidence, no_unicode, unicode_pua, pua_name, name, notes, evidence) VALUES (1, 188, 'FFBEBEBEB6AADDFF', 60, NULL, NULL, 'INFERRED', 1, '󰁈', 'B2B INVERSE LATIN CAPITAL LETTER W', NULL, 'Video-inverse copy of 0x3C (the exact complement of its bitmap): no character has this shape; the approximation table gives U+0057', 'MANUAL');
INSERT INTO glyph (charset_id, code, bitmap, inverse_of, unicode, unicode_name, unicode_evidence, no_unicode, unicode_pua, pua_name, name, notes, evidence) VALUES (1, 189, 'FFDEEDF3F3EDDEFF', 61, NULL, NULL, 'INFERRED', 1, '󰁉', 'B2B INVERSE LATIN CAPITAL LETTER X', NULL, 'Video-inverse copy of 0x3D (the exact complement of its bitmap): no character has this shape; the approximation table gives U+0058', 'MANUAL');
INSERT INTO glyph (charset_id, code, bitmap, inverse_of, unicode, unicode_name, unicode_evidence, no_unicode, unicode_pua, pua_name, name, notes, evidence) VALUES (1, 190, 'FFBEDDE3F7F7F7FF', 62, NULL, NULL, 'INFERRED', 1, '󰁊', 'B2B INVERSE LATIN CAPITAL LETTER Y', NULL, 'Video-inverse copy of 0x3E (the exact complement of its bitmap): no character has this shape; the approximation table gives U+0059', 'MANUAL');
INSERT INTO glyph (charset_id, code, bitmap, inverse_of, unicode, unicode_name, unicode_evidence, no_unicode, unicode_pua, pua_name, name, notes, evidence) VALUES (1, 191, 'FF80FDFBF7EF80FF', 63, NULL, NULL, 'INFERRED', 1, '󰁋', 'B2B INVERSE LATIN CAPITAL LETTER Z', NULL, 'Video-inverse copy of 0x3F (the exact complement of its bitmap): no character has this shape; the approximation table gives U+005A', 'MANUAL');
INSERT INTO screen_code (machine_id, code, glyph_code, evidence) VALUES (1, 0, 0, 'MANUAL');
INSERT INTO screen_code (machine_id, code, glyph_code, evidence) VALUES (1, 1, 1, 'MANUAL');
INSERT INTO screen_code (machine_id, code, glyph_code, evidence) VALUES (1, 2, 2, 'MANUAL');
INSERT INTO screen_code (machine_id, code, glyph_code, evidence) VALUES (1, 3, 3, 'MANUAL');
INSERT INTO screen_code (machine_id, code, glyph_code, evidence) VALUES (1, 4, 4, 'MANUAL');
INSERT INTO screen_code (machine_id, code, glyph_code, evidence) VALUES (1, 5, 5, 'MANUAL');
INSERT INTO screen_code (machine_id, code, glyph_code, evidence) VALUES (1, 6, 6, 'MANUAL');
INSERT INTO screen_code (machine_id, code, glyph_code, evidence) VALUES (1, 7, 7, 'MANUAL');
INSERT INTO screen_code (machine_id, code, glyph_code, evidence) VALUES (1, 8, 8, 'MANUAL');
INSERT INTO screen_code (machine_id, code, glyph_code, evidence) VALUES (1, 9, 9, 'MANUAL');
INSERT INTO screen_code (machine_id, code, glyph_code, evidence) VALUES (1, 10, 10, 'MANUAL');
INSERT INTO screen_code (machine_id, code, glyph_code, evidence) VALUES (1, 11, 11, 'MANUAL');
INSERT INTO screen_code (machine_id, code, glyph_code, evidence) VALUES (1, 12, 12, 'MANUAL');
INSERT INTO screen_code (machine_id, code, glyph_code, evidence) VALUES (1, 13, 13, 'MANUAL');
INSERT INTO screen_code (machine_id, code, glyph_code, evidence) VALUES (1, 14, 14, 'MANUAL');
INSERT INTO screen_code (machine_id, code, glyph_code, primary_character_code, evidence) VALUES (1, 15, 15, 15, 'MANUAL');
INSERT INTO screen_code (machine_id, code, glyph_code, evidence) VALUES (1, 16, 16, 'MANUAL');
INSERT INTO screen_code (machine_id, code, glyph_code, evidence) VALUES (1, 17, 17, 'MANUAL');
INSERT INTO screen_code (machine_id, code, glyph_code, evidence) VALUES (1, 18, 18, 'MANUAL');
INSERT INTO screen_code (machine_id, code, glyph_code, evidence) VALUES (1, 19, 19, 'MANUAL');
INSERT INTO screen_code (machine_id, code, glyph_code, evidence) VALUES (1, 20, 20, 'MANUAL');
INSERT INTO screen_code (machine_id, code, glyph_code, evidence) VALUES (1, 21, 21, 'MANUAL');
INSERT INTO screen_code (machine_id, code, glyph_code, evidence) VALUES (1, 22, 22, 'MANUAL');
INSERT INTO screen_code (machine_id, code, glyph_code, evidence) VALUES (1, 23, 23, 'MANUAL');
INSERT INTO screen_code (machine_id, code, glyph_code, evidence) VALUES (1, 24, 24, 'MANUAL');
INSERT INTO screen_code (machine_id, code, glyph_code, evidence) VALUES (1, 25, 25, 'MANUAL');
INSERT INTO screen_code (machine_id, code, glyph_code, evidence) VALUES (1, 26, 26, 'MANUAL');
INSERT INTO screen_code (machine_id, code, glyph_code, evidence) VALUES (1, 27, 27, 'MANUAL');
INSERT INTO screen_code (machine_id, code, glyph_code, evidence) VALUES (1, 28, 28, 'MANUAL');
INSERT INTO screen_code (machine_id, code, glyph_code, evidence) VALUES (1, 29, 29, 'MANUAL');
INSERT INTO screen_code (machine_id, code, glyph_code, evidence) VALUES (1, 30, 30, 'MANUAL');
INSERT INTO screen_code (machine_id, code, glyph_code, evidence) VALUES (1, 31, 31, 'MANUAL');
INSERT INTO screen_code (machine_id, code, glyph_code, evidence) VALUES (1, 32, 32, 'MANUAL');
INSERT INTO screen_code (machine_id, code, glyph_code, evidence) VALUES (1, 33, 33, 'MANUAL');
INSERT INTO screen_code (machine_id, code, glyph_code, evidence) VALUES (1, 34, 34, 'MANUAL');
INSERT INTO screen_code (machine_id, code, glyph_code, evidence) VALUES (1, 35, 35, 'MANUAL');
INSERT INTO screen_code (machine_id, code, glyph_code, evidence) VALUES (1, 36, 36, 'MANUAL');
INSERT INTO screen_code (machine_id, code, glyph_code, evidence) VALUES (1, 37, 37, 'MANUAL');
INSERT INTO screen_code (machine_id, code, glyph_code, evidence) VALUES (1, 38, 38, 'MANUAL');
INSERT INTO screen_code (machine_id, code, glyph_code, evidence) VALUES (1, 39, 39, 'MANUAL');
INSERT INTO screen_code (machine_id, code, glyph_code, evidence) VALUES (1, 40, 40, 'MANUAL');
INSERT INTO screen_code (machine_id, code, glyph_code, evidence) VALUES (1, 41, 41, 'MANUAL');
INSERT INTO screen_code (machine_id, code, glyph_code, evidence) VALUES (1, 42, 42, 'MANUAL');
INSERT INTO screen_code (machine_id, code, glyph_code, evidence) VALUES (1, 43, 43, 'MANUAL');
INSERT INTO screen_code (machine_id, code, glyph_code, evidence) VALUES (1, 44, 44, 'MANUAL');
INSERT INTO screen_code (machine_id, code, glyph_code, evidence) VALUES (1, 45, 45, 'MANUAL');
INSERT INTO screen_code (machine_id, code, glyph_code, evidence) VALUES (1, 46, 46, 'MANUAL');
INSERT INTO screen_code (machine_id, code, glyph_code, evidence) VALUES (1, 47, 47, 'MANUAL');
INSERT INTO screen_code (machine_id, code, glyph_code, evidence) VALUES (1, 48, 48, 'MANUAL');
INSERT INTO screen_code (machine_id, code, glyph_code, evidence) VALUES (1, 49, 49, 'MANUAL');
INSERT INTO screen_code (machine_id, code, glyph_code, evidence) VALUES (1, 50, 50, 'MANUAL');
INSERT INTO screen_code (machine_id, code, glyph_code, evidence) VALUES (1, 51, 51, 'MANUAL');
INSERT INTO screen_code (machine_id, code, glyph_code, evidence) VALUES (1, 52, 52, 'MANUAL');
INSERT INTO screen_code (machine_id, code, glyph_code, evidence) VALUES (1, 53, 53, 'MANUAL');
INSERT INTO screen_code (machine_id, code, glyph_code, evidence) VALUES (1, 54, 54, 'MANUAL');
INSERT INTO screen_code (machine_id, code, glyph_code, evidence) VALUES (1, 55, 55, 'MANUAL');
INSERT INTO screen_code (machine_id, code, glyph_code, evidence) VALUES (1, 56, 56, 'MANUAL');
INSERT INTO screen_code (machine_id, code, glyph_code, evidence) VALUES (1, 57, 57, 'MANUAL');
INSERT INTO screen_code (machine_id, code, glyph_code, evidence) VALUES (1, 58, 58, 'MANUAL');
INSERT INTO screen_code (machine_id, code, glyph_code, evidence) VALUES (1, 59, 59, 'MANUAL');
INSERT INTO screen_code (machine_id, code, glyph_code, evidence) VALUES (1, 60, 60, 'MANUAL');
INSERT INTO screen_code (machine_id, code, glyph_code, evidence) VALUES (1, 61, 61, 'MANUAL');
INSERT INTO screen_code (machine_id, code, glyph_code, evidence) VALUES (1, 62, 62, 'MANUAL');
INSERT INTO screen_code (machine_id, code, glyph_code, evidence) VALUES (1, 63, 63, 'MANUAL');
INSERT INTO screen_code (machine_id, code, glyph_code, evidence) VALUES (1, 128, 128, 'MANUAL');
INSERT INTO screen_code (machine_id, code, glyph_code, evidence) VALUES (1, 129, 129, 'MANUAL');
INSERT INTO screen_code (machine_id, code, glyph_code, evidence) VALUES (1, 130, 130, 'MANUAL');
INSERT INTO screen_code (machine_id, code, glyph_code, evidence) VALUES (1, 131, 131, 'MANUAL');
INSERT INTO screen_code (machine_id, code, glyph_code, evidence) VALUES (1, 132, 132, 'MANUAL');
INSERT INTO screen_code (machine_id, code, glyph_code, evidence) VALUES (1, 133, 133, 'MANUAL');
INSERT INTO screen_code (machine_id, code, glyph_code, evidence) VALUES (1, 134, 134, 'MANUAL');
INSERT INTO screen_code (machine_id, code, glyph_code, evidence) VALUES (1, 135, 135, 'MANUAL');
INSERT INTO screen_code (machine_id, code, glyph_code, evidence) VALUES (1, 136, 136, 'MANUAL');
INSERT INTO screen_code (machine_id, code, glyph_code, evidence) VALUES (1, 137, 137, 'MANUAL');
INSERT INTO screen_code (machine_id, code, glyph_code, evidence) VALUES (1, 138, 138, 'MANUAL');
INSERT INTO screen_code (machine_id, code, glyph_code, evidence) VALUES (1, 139, 139, 'MANUAL');
INSERT INTO screen_code (machine_id, code, glyph_code, evidence) VALUES (1, 140, 140, 'MANUAL');
INSERT INTO screen_code (machine_id, code, glyph_code, evidence) VALUES (1, 141, 141, 'MANUAL');
INSERT INTO screen_code (machine_id, code, glyph_code, evidence) VALUES (1, 142, 142, 'MANUAL');
INSERT INTO screen_code (machine_id, code, glyph_code, evidence) VALUES (1, 143, 143, 'MANUAL');
INSERT INTO screen_code (machine_id, code, glyph_code, evidence) VALUES (1, 144, 144, 'MANUAL');
INSERT INTO screen_code (machine_id, code, glyph_code, evidence) VALUES (1, 145, 145, 'MANUAL');
INSERT INTO screen_code (machine_id, code, glyph_code, evidence) VALUES (1, 146, 146, 'MANUAL');
INSERT INTO screen_code (machine_id, code, glyph_code, evidence) VALUES (1, 147, 147, 'MANUAL');
INSERT INTO screen_code (machine_id, code, glyph_code, evidence) VALUES (1, 148, 148, 'MANUAL');
INSERT INTO screen_code (machine_id, code, glyph_code, evidence) VALUES (1, 149, 149, 'MANUAL');
INSERT INTO screen_code (machine_id, code, glyph_code, evidence) VALUES (1, 150, 150, 'MANUAL');
INSERT INTO screen_code (machine_id, code, glyph_code, evidence) VALUES (1, 151, 151, 'MANUAL');
INSERT INTO screen_code (machine_id, code, glyph_code, evidence) VALUES (1, 152, 152, 'MANUAL');
INSERT INTO screen_code (machine_id, code, glyph_code, evidence) VALUES (1, 153, 153, 'MANUAL');
INSERT INTO screen_code (machine_id, code, glyph_code, evidence) VALUES (1, 154, 154, 'MANUAL');
INSERT INTO screen_code (machine_id, code, glyph_code, evidence) VALUES (1, 155, 155, 'MANUAL');
INSERT INTO screen_code (machine_id, code, glyph_code, evidence) VALUES (1, 156, 156, 'MANUAL');
INSERT INTO screen_code (machine_id, code, glyph_code, evidence) VALUES (1, 157, 157, 'MANUAL');
INSERT INTO screen_code (machine_id, code, glyph_code, evidence) VALUES (1, 158, 158, 'MANUAL');
INSERT INTO screen_code (machine_id, code, glyph_code, evidence) VALUES (1, 159, 159, 'MANUAL');
INSERT INTO screen_code (machine_id, code, glyph_code, evidence) VALUES (1, 160, 160, 'MANUAL');
INSERT INTO screen_code (machine_id, code, glyph_code, evidence) VALUES (1, 161, 161, 'MANUAL');
INSERT INTO screen_code (machine_id, code, glyph_code, evidence) VALUES (1, 162, 162, 'MANUAL');
INSERT INTO screen_code (machine_id, code, glyph_code, evidence) VALUES (1, 163, 163, 'MANUAL');
INSERT INTO screen_code (machine_id, code, glyph_code, evidence) VALUES (1, 164, 164, 'MANUAL');
INSERT INTO screen_code (machine_id, code, glyph_code, evidence) VALUES (1, 165, 165, 'MANUAL');
INSERT INTO screen_code (machine_id, code, glyph_code, evidence) VALUES (1, 166, 166, 'MANUAL');
INSERT INTO screen_code (machine_id, code, glyph_code, evidence) VALUES (1, 167, 167, 'MANUAL');
INSERT INTO screen_code (machine_id, code, glyph_code, evidence) VALUES (1, 168, 168, 'MANUAL');
INSERT INTO screen_code (machine_id, code, glyph_code, evidence) VALUES (1, 169, 169, 'MANUAL');
INSERT INTO screen_code (machine_id, code, glyph_code, evidence) VALUES (1, 170, 170, 'MANUAL');
INSERT INTO screen_code (machine_id, code, glyph_code, evidence) VALUES (1, 171, 171, 'MANUAL');
INSERT INTO screen_code (machine_id, code, glyph_code, evidence) VALUES (1, 172, 172, 'MANUAL');
INSERT INTO screen_code (machine_id, code, glyph_code, evidence) VALUES (1, 173, 173, 'MANUAL');
INSERT INTO screen_code (machine_id, code, glyph_code, evidence) VALUES (1, 174, 174, 'MANUAL');
INSERT INTO screen_code (machine_id, code, glyph_code, evidence) VALUES (1, 175, 175, 'MANUAL');
INSERT INTO screen_code (machine_id, code, glyph_code, evidence) VALUES (1, 176, 176, 'MANUAL');
INSERT INTO screen_code (machine_id, code, glyph_code, evidence) VALUES (1, 177, 177, 'MANUAL');
INSERT INTO screen_code (machine_id, code, glyph_code, evidence) VALUES (1, 178, 178, 'MANUAL');
INSERT INTO screen_code (machine_id, code, glyph_code, evidence) VALUES (1, 179, 179, 'MANUAL');
INSERT INTO screen_code (machine_id, code, glyph_code, evidence) VALUES (1, 180, 180, 'MANUAL');
INSERT INTO screen_code (machine_id, code, glyph_code, evidence) VALUES (1, 181, 181, 'MANUAL');
INSERT INTO screen_code (machine_id, code, glyph_code, evidence) VALUES (1, 182, 182, 'MANUAL');
INSERT INTO screen_code (machine_id, code, glyph_code, evidence) VALUES (1, 183, 183, 'MANUAL');
INSERT INTO screen_code (machine_id, code, glyph_code, evidence) VALUES (1, 184, 184, 'MANUAL');
INSERT INTO screen_code (machine_id, code, glyph_code, evidence) VALUES (1, 185, 185, 'MANUAL');
INSERT INTO screen_code (machine_id, code, glyph_code, evidence) VALUES (1, 186, 186, 'MANUAL');
INSERT INTO screen_code (machine_id, code, glyph_code, evidence) VALUES (1, 187, 187, 'MANUAL');
INSERT INTO screen_code (machine_id, code, glyph_code, evidence) VALUES (1, 188, 188, 'MANUAL');
INSERT INTO screen_code (machine_id, code, glyph_code, evidence) VALUES (1, 189, 189, 'MANUAL');
INSERT INTO screen_code (machine_id, code, glyph_code, evidence) VALUES (1, 190, 190, 'MANUAL');
INSERT INTO screen_code (machine_id, code, glyph_code, evidence) VALUES (1, 191, 191, 'MANUAL');
INSERT INTO screen_code (machine_id, code, glyph_code, name, hw_interpreted, hw_effect, evidence) VALUES (1, 118, NULL, 'NEWLINE', 1, 'NEWLINE: ends a line of the display file; the rest of the screen line stays blank.', 'MANUAL');

INSERT INTO memory_pointer (layer_id, area, name, kind, address, size, byte_order, fixed_value, points_to, notes, evidence) VALUES (1, 'PROGRAM', 'PROGRAM_START', 'START', NULL, NULL, NULL, 16424, 'First byte of the first line.', 'The program follows the 40 ($28) system variables; the start is fixed.', 'INFERRED');
INSERT INTO memory_pointer (layer_id, area, name, kind, address, size, byte_order, fixed_value, points_to, notes, evidence) VALUES (1, 'PROGRAM', 'VARS', 'END', 16392, 2, 'LITTLE', NULL, 'First byte after the last program line (= start of the variables).', 'No end marker in the program: the end is the start of the variables.', 'INFERRED');
INSERT INTO memory_pointer (layer_id, area, name, kind, address, size, byte_order, fixed_value, points_to, notes, evidence) VALUES (1, 'PROGRAM', 'CH_ADD', 'CURRENT', 16422, 2, 'LITTLE', NULL, 'Address of the next character to be interpreted.', NULL, 'INFERRED');
INSERT INTO memory_pointer (layer_id, area, name, kind, address, size, byte_order, fixed_value, points_to, notes, evidence) VALUES (1, 'PROGRAM', 'PPC', 'CURRENT', 16386, 2, 'LITTLE', NULL, 'Line number (not an address) of the current line.', NULL, 'INFERRED');
INSERT INTO memory_pointer (layer_id, area, name, kind, address, size, byte_order, fixed_value, points_to, notes, evidence) VALUES (1, 'VARIABLES', 'VARS', 'START', 16392, 2, 'LITTLE', NULL, 'First byte of the variables area.', 'Numbers, strings, arrays and loop variables are in the same area, one after the other.', 'INFERRED');
INSERT INTO memory_pointer (layer_id, area, name, kind, address, size, byte_order, fixed_value, points_to, notes, evidence) VALUES (1, 'VARIABLES', 'E_LINE', 'END', 16394, 2, 'LITTLE', NULL, 'First byte after the end marker $80 (= start of the edit line).', NULL, 'INFERRED');
INSERT INTO memory_pointer (layer_id, area, name, kind, address, size, byte_order, fixed_value, points_to, notes, evidence) VALUES (1, 'OTHER', 'D_FILE', 'START', 16396, 2, 'LITTLE', NULL, 'Start of the display file.', NULL, 'INFERRED');
INSERT INTO memory_pointer (layer_id, area, name, kind, address, size, byte_order, fixed_value, points_to, notes, evidence) VALUES (1, 'OTHER', 'DF_EA', 'OTHER', 16398, 2, 'LITTLE', NULL, 'Start of the lower screen.', NULL, 'INFERRED');
INSERT INTO memory_pointer (layer_id, area, name, kind, address, size, byte_order, fixed_value, points_to, notes, evidence) VALUES (1, 'OTHER', 'DF_END', 'END', 16400, 2, 'LITTLE', NULL, 'End of the display file.', NULL, 'INFERRED');
INSERT INTO memory_area (layer_id, area, prologue, epilogue, notes, evidence) VALUES (1, 'PROGRAM', '', '$00, $00', NULL, 'MANUAL');
INSERT INTO memory_area (layer_id, area, prologue, epilogue, notes, evidence) VALUES (1, 'VARIABLES', '', '$80', NULL, 'MANUAL');
INSERT INTO program_layout_field (layer_id, position, name, offset, size, byte_order, description, evidence) VALUES (1, 1, 'Line number', 0, 2, 'BIG', NULL, 'MANUAL');
INSERT INTO program_layout_field (layer_id, position, name, offset, size, byte_order, description, evidence) VALUES (1, 2, 'Line text', 2, NULL, NULL, 'Tokenized text of the line.', 'MANUAL');
INSERT INTO program_layout_field (layer_id, position, name, offset, size, byte_order, description, evidence) VALUES (1, 3, 'NEWLINE', NULL, 1, NULL, '$76.', 'MANUAL');
INSERT INTO table_status (table_kind_id, layer_id, status, notes) SELECT id, 1, 'COMPLETE', NULL FROM table_kind WHERE code = 'CHARACTER_CODES';
INSERT INTO table_status (table_kind_id, layer_id, status, notes) SELECT id, 1, 'PARTIAL', 'The ZX80 BASIC has no INKEY$: the codes are those the editor receives from the keyboard routine (table MAIN-KEYS of the ROM listing), entered for the whole keyboard: planes K mode, L mode and SHIFT and the position in the matrix. The unshifted key codes of the other planes and the way a program can read the keys (the routine at $013F, or IN on port $FE) are not entered. [2] @ $006C' FROM table_kind WHERE code = 'KEYBOARD_CODES';
INSERT INTO table_status (table_kind_id, layer_id, status, notes) SELECT id, 1, 'COMPLETE', 'FOR and GOSUB only: the ZX80 has no other loops or user functions. [2] @ $08C4; @ $08F9' FROM table_kind WHERE code = 'CONTROL_STRUCTURES';
INSERT INTO table_status (table_kind_id, layer_id, status, notes) SELECT id, 1, 'COMPLETE', 'Reports are shown as n/m: n = error code (0 = no error), m = line number (-1 or -2 for a direct command). No statement traps errors.' FROM table_kind WHERE code = 'ERRORS';
INSERT INTO table_status (table_kind_id, layer_id, status, notes) SELECT id, 1, 'COMPLETE', NULL FROM table_kind WHERE code = 'OPERATOR_PRECEDENCE';
INSERT INTO table_status (table_kind_id, layer_id, status, notes) SELECT id, 1, 'COMPLETE', 'Checked against the ROM listing (FOR, NEXT, DIM, LOOK-VARS, NEXT-ONE). [2] @ $08C4; @ $08F9; @ $0AAD; @ $0CD3; @ $0624' FROM table_kind WHERE code = 'VARIABLE_LAYOUT';
INSERT INTO table_status (table_kind_id, layer_id, status, notes) SELECT id, 1, 'COMPLETE', 'Checked against the ROM listing (MAIN-ADD, LINE-ADDR, NEXT-ONE). [2] @ $04BA; @ $060A; @ $0624' FROM table_kind WHERE code = 'PROGRAM_LAYOUT';
INSERT INTO table_status (table_kind_id, layer_id, status, notes) SELECT id, 1, 'NOT_APPLICABLE', 'The ZX80 has no sound.' FROM table_kind WHERE code = 'MUSICAL_NOTES';
INSERT INTO table_status (table_kind_id, layer_id, status, notes) SELECT id, 1, 'PARTIAL', 'Find, replace, copy, undo and deletion of a whole line with one key are not found in the sources: to verify with tests.' FROM table_kind WHERE code = 'EDITING';
INSERT INTO table_status (table_kind_id, layer_id, status, notes) SELECT id, 1, 'NOT_APPLICABLE', 'No statement addresses a device by name or number: SAVE and LOAD use the tape sockets with no file name and there is no printer or disk command.' FROM table_kind WHERE code = 'DEVICE_CODES';
INSERT INTO table_status (table_kind_id, machine_id, status, notes) SELECT id, 1, 'COMPLETE', NULL FROM table_kind WHERE code = 'GLYPHS';
INSERT INTO table_status (table_kind_id, machine_id, status, notes) SELECT id, 1, 'COMPLETE', NULL FROM table_kind WHERE code = 'SCREEN_CODES';
INSERT INTO table_status (table_kind_id, machine_id, status, notes) SELECT id, 1, 'NOT_APPLICABLE', 'Black and white display.' FROM table_kind WHERE code = 'COLORS';
INSERT INTO table_status (table_kind_id, machine_id, status, notes) SELECT id, 1, 'NOT_APPLICABLE', 'No monitor: the ROM starts BASIC at power-on.' FROM table_kind WHERE code = 'FIRMWARE_COMMANDS';


INSERT INTO source (id, title, author, publisher, year, kind, url, notes) VALUES (1, 'Sinclair ZX80 Operating Manual - A Course in BASIC Programming', 'Hugo Davenport', 'Science of Cambridge Ltd', 1980, 'MANUAL', NULL, 'Second edition');
INSERT INTO source (id, title, author, publisher, year, kind, url, notes) VALUES (2, 'An Assembly Listing of the ROM of the Sinclair ZX80', 'Geoff Wearmouth', NULL, 2002, 'LISTING', NULL, 'Commented disassembly of the 4K ROM, kept locally (no address recorded); file Sinclair-ZX80.asm md5 50e1e1891c9ec7981ba7bcf4024d8f24; assembled it equals the ROM image');
INSERT INTO source (id, title, author, publisher, year, kind, url, notes) VALUES (3, 'ZX80 character set', 'Wikipedia', NULL, NULL, 'WEB', 'https://en.wikipedia.org/wiki/ZX80_character_set', NULL);
INSERT INTO source (id, title, author, publisher, year, kind, url, notes) VALUES (5, 'ZX80 ROM image (zx80.rom)', 'Sinclair (ROM of the machine)', 'EightyOne and ZEsarUX emulators (identical files)', NULL, 'OTHER', NULL, '4096 bytes, md5 e03bd725f98be45aac39c85f7fd41ce4; files tools/emulators/external/EightyOne/ROMs/zx80.rom and tools/emulators/external/ZEsarUX/zx80.rom (not published). The listing assembled with tools/z80/asm_z80.py equals it byte by byte; the char-set table is at $0E00');
INSERT INTO source (id, title, author, publisher, year, kind, url, notes) VALUES (4, 'Sinclair ZX80 (photograph of the keyboard)', 'Sinclair Collection Site', NULL, NULL, 'IMAGE', 'https://www.sinclaircollection.site/?page_id=1477', 'Photograph of the ZX80 with its keyboard (original file 000zx80uk.jpg), kept as data/sources/zx80/zx80_keyboard.jpg (local file, not published). Legends and positions of the keys are read from it.');

INSERT INTO data_type (id, layer_id, code, name, suffix, type_class_id, minimum, maximum, bytes, notes, standard_type_id, is_bcd, is_signed, signed_evidence, variable_use) VALUES (1, 1, 'INT16', 'Integer', NULL, 2, -32768, 32767, 2, 'The only numeric type.', 3, 0, 1, 'MANUAL', 'SCALAR_AND_INDEXED');
INSERT INTO data_type (id, layer_id, code, name, suffix, type_class_id, minimum, maximum, bytes, notes, standard_type_id, is_bcd, is_signed, signed_evidence, variable_use) VALUES (2, 1, 'STRING', 'String', '$', 4, NULL, NULL, NULL, 'Any length, including empty, limited only by memory. The character with code 1 acts as terminator.', 9, NULL, NULL, NULL, 'SCALAR_ONLY');

INSERT INTO variable_kind (id, layer_id, code, name, data_type_id, dimensions, name_rule, name_pattern, max_name_length, significant_chars, examples, notes, role) VALUES (1, 1, 'NUMERIC', 'Numeric variable', 1, 0, 'letter followed by letters or digits', '^[A-Z][A-Z0-9]*$', 0, 0, 'A, AB3', NULL, 'GENERAL');
INSERT INTO variable_kind (id, layer_id, code, name, data_type_id, dimensions, name_rule, name_pattern, max_name_length, significant_chars, examples, notes, role) VALUES (2, 1, 'STRING', 'String variable', 2, 0, 'one letter followed by $', '^[A-Z]\$$', 1, 0, 'A$, Z$', NULL, 'GENERAL');
INSERT INTO variable_kind (id, layer_id, code, name, data_type_id, dimensions, name_rule, name_pattern, max_name_length, significant_chars, examples, notes, role) VALUES (3, 1, 'NUMERIC_ARRAY', 'Numeric array', 1, 1, 'one letter; an element is written with one integer subscript in parentheses', '^[A-Z]$', 1, 0, 'B(5), F(12)', 'An array can have the same name as a variable (not recommended).', 'GENERAL');
INSERT INTO variable_kind (id, layer_id, code, name, data_type_id, dimensions, name_rule, name_pattern, max_name_length, significant_chars, examples, notes, role) VALUES (4, 1, 'LOOP_CONTROL', 'Loop control variable', 1, 0, 'one letter', '^[A-Z]$', 1, 0, 'I', NULL, 'LOOP_CONTROL');
INSERT INTO variable_layout_field (variable_kind_id, layout, layout_name, position, name, offset, size, byte_order, description, evidence) VALUES (1, 1, 'Name of one character', 1, 'Name', 0, 1, NULL, 'Character code of the letter OR $60.', 'MANUAL');
INSERT INTO variable_layout_field (variable_kind_id, layout, layout_name, position, name, offset, size, byte_order, description, evidence) VALUES (1, 1, 'Name of one character', 2, 'Value', 1, 2, 'LITTLE', NULL, 'MANUAL');
INSERT INTO variable_layout_field (variable_kind_id, layout, layout_name, position, name, offset, size, byte_order, description, evidence) VALUES (1, 2, 'Name of more than one character', 1, 'First letter', 0, 1, NULL, 'Character code of the first letter AND $1F OR $40.', 'MANUAL');
INSERT INTO variable_layout_field (variable_kind_id, layout, layout_name, position, name, offset, size, byte_order, description, evidence) VALUES (1, 2, 'Name of more than one character', 2, 'Following letters', 1, NULL, NULL, 'Character codes of the letters from the second to the last but one.', 'MANUAL');
INSERT INTO variable_layout_field (variable_kind_id, layout, layout_name, position, name, offset, size, byte_order, description, evidence) VALUES (1, 2, 'Name of more than one character', 3, 'Last letter', NULL, 1, NULL, 'Character code of the last letter AND $1F OR $80.', 'MANUAL');
INSERT INTO variable_layout_field (variable_kind_id, layout, layout_name, position, name, offset, size, byte_order, description, evidence) VALUES (1, 2, 'Name of more than one character', 4, 'Value', NULL, 2, 'LITTLE', NULL, 'MANUAL');
INSERT INTO variable_layout_field (variable_kind_id, layout, layout_name, position, name, offset, size, byte_order, description, evidence) VALUES (2, 1, NULL, 1, 'Name', 0, 1, NULL, 'Character code of the letter AND $1F OR $80.', 'MANUAL');
INSERT INTO variable_layout_field (variable_kind_id, layout, layout_name, position, name, offset, size, byte_order, description, evidence) VALUES (2, 1, NULL, 2, 'Characters', 1, NULL, NULL, 'Character codes of the string, from the first to the last.', 'MANUAL');
INSERT INTO variable_layout_field (variable_kind_id, layout, layout_name, position, name, offset, size, byte_order, description, evidence) VALUES (2, 1, NULL, 3, 'Terminator', NULL, 1, NULL, '$01.', 'MANUAL');
INSERT INTO variable_layout_field (variable_kind_id, layout, layout_name, position, name, offset, size, byte_order, description, evidence) VALUES (3, 1, NULL, 1, 'Name', 0, 1, NULL, 'Character code of the letter AND $1F OR $A0.', 'MANUAL');
INSERT INTO variable_layout_field (variable_kind_id, layout, layout_name, position, name, offset, size, byte_order, description, evidence) VALUES (3, 1, NULL, 2, 'Size', 1, 1, NULL, 'Size of the array, n.', 'MANUAL');
INSERT INTO variable_layout_field (variable_kind_id, layout, layout_name, position, name, offset, size, byte_order, description, evidence) VALUES (3, 1, NULL, 3, 'Elements', 2, NULL, 'LITTLE', 'Elements from 0 to n, 2 bytes each: element k at offset 2*(k+1).', 'MANUAL');
INSERT INTO variable_layout_field (variable_kind_id, layout, layout_name, position, name, offset, size, byte_order, description, evidence) VALUES (4, 1, NULL, 1, 'Name', 0, 1, NULL, 'Character code of the letter AND $1F OR $E0.', 'MANUAL');
INSERT INTO variable_layout_field (variable_kind_id, layout, layout_name, position, name, offset, size, byte_order, description, evidence) VALUES (4, 1, NULL, 2, 'Value', 1, 2, 'LITTLE', NULL, 'MANUAL');
INSERT INTO variable_layout_field (variable_kind_id, layout, layout_name, position, name, offset, size, byte_order, description, evidence) VALUES (4, 1, NULL, 3, 'Upper limit', 3, 2, 'LITTLE', 'End value of the FOR loop.', 'MANUAL');
INSERT INTO variable_layout_field (variable_kind_id, layout, layout_name, position, name, offset, size, byte_order, description, evidence) VALUES (4, 1, NULL, 4, 'FOR line', 5, 2, 'LITTLE', 'Number of the line where the FOR loop is defined, plus 1.', 'MANUAL');

INSERT INTO parameter_kind (id, layer_id, code, name, nature, type_class_id, variable_kind_id, notes, is_line_number, minimum, maximum, condition_value) VALUES (1, 1, 'NUM_LITERAL', 'Numeric literal', 'LITERAL', 1, NULL, NULL, 0, NULL, NULL, NULL);
INSERT INTO parameter_kind (id, layer_id, code, name, nature, type_class_id, variable_kind_id, notes, is_line_number, minimum, maximum, condition_value) VALUES (2, 1, 'STR_LITERAL', 'String literal', 'LITERAL', 4, NULL, 'Enclosed in quotes.', 0, NULL, NULL, NULL);
INSERT INTO parameter_kind (id, layer_id, code, name, nature, type_class_id, variable_kind_id, notes, is_line_number, minimum, maximum, condition_value) VALUES (3, 1, 'NUM_EXPR', 'Numeric expression', 'EXPRESSION', 1, NULL, NULL, 0, NULL, NULL, NULL);
INSERT INTO parameter_kind (id, layer_id, code, name, nature, type_class_id, variable_kind_id, notes, is_line_number, minimum, maximum, condition_value) VALUES (4, 1, 'STR_EXPR', 'String expression', 'EXPRESSION', 4, NULL, NULL, 0, NULL, NULL, NULL);
INSERT INTO parameter_kind (id, layer_id, code, name, nature, type_class_id, variable_kind_id, notes, is_line_number, minimum, maximum, condition_value) VALUES (5, 1, 'NUM_VAR', 'Numeric variable name', 'VARIABLE', NULL, 1, NULL, 0, NULL, NULL, NULL);
INSERT INTO parameter_kind (id, layer_id, code, name, nature, type_class_id, variable_kind_id, notes, is_line_number, minimum, maximum, condition_value) VALUES (6, 1, 'STR_VAR', 'String variable name', 'VARIABLE', NULL, 2, NULL, 0, NULL, NULL, NULL);
INSERT INTO parameter_kind (id, layer_id, code, name, nature, type_class_id, variable_kind_id, notes, is_line_number, minimum, maximum, condition_value) VALUES (7, 1, 'ARRAY_NAME', 'Numeric array name', 'ARRAY_NAME', NULL, 3, NULL, 0, NULL, NULL, NULL);
INSERT INTO parameter_kind (id, layer_id, code, name, nature, type_class_id, variable_kind_id, notes, is_line_number, minimum, maximum, condition_value) VALUES (8, 1, 'ARRAY_ELEMENT', 'Numeric array element', 'ARRAY_ELEMENT', NULL, 3, 'E.g. B(3).', 0, NULL, NULL, NULL);
INSERT INTO parameter_kind (id, layer_id, code, name, nature, type_class_id, variable_kind_id, notes, is_line_number, minimum, maximum, condition_value) VALUES (9, 1, 'LOOP_VAR', 'Loop control variable name', 'VARIABLE', NULL, 4, NULL, 0, NULL, NULL, NULL);
INSERT INTO parameter_kind (id, layer_id, code, name, nature, type_class_id, variable_kind_id, notes, is_line_number, minimum, maximum, condition_value) VALUES (10, 1, 'FREE_TEXT', 'Free text', 'FREE_TEXT', NULL, NULL, NULL, 0, NULL, NULL, NULL);
INSERT INTO parameter_kind (id, layer_id, code, name, nature, type_class_id, variable_kind_id, notes, is_line_number, minimum, maximum, condition_value) VALUES (11, 1, 'STATEMENT', 'Statement', 'STATEMENT', NULL, NULL, NULL, 0, NULL, NULL, NULL);
INSERT INTO parameter_kind (id, layer_id, code, name, nature, type_class_id, variable_kind_id, notes, is_line_number, minimum, maximum, condition_value) VALUES (12, 1, 'CONDITION', 'Condition', 'CONDITION', 1, NULL, 'Usually a relational expression, whose terms can also be strings (A$="Y").', 0, NULL, NULL, 'NUMERIC');
INSERT INTO parameter_kind (id, layer_id, code, name, nature, type_class_id, variable_kind_id, notes, is_line_number, minimum, maximum, condition_value) VALUES (13, 1, 'LINE_NUM', 'Line number', 'EXPRESSION', 1, NULL, 'An expression is accepted.', 1, 1, 9999, NULL);

INSERT INTO control_structure (layer_id, kind_id, storage, location, frame_size, depth_limit, max_depth, overflow_error, underflow_error, variable_kind_id, description, evidence) SELECT 1, id, 'VARIABLES_AREA', 'In the variables area: the loop variable itself.', 7, NULL, NULL, 'OUT_OF_MEMORY', 'NEXT_WITHOUT_FOR', 4, 'There is no loop stack. FOR turns the variable into a loop variable (bit 7 of the letter byte set: pattern 111xxxxx) holding the current value, the limit and the line to go back to. If the letter was already a plain variable, FOR makes room for 4 more bytes. NEXT finds the variable, reports 1 (NEXT without FOR) when bit 7 is not set, adds 1, compares with the limit and goes back to the stored line while the limit is not exceeded. The body always runs at least once.', 'INFERRED' FROM control_structure_kind WHERE code = 'FOR';
INSERT INTO control_structure_field (control_structure_id, position, name, offset, size, byte_order, description, evidence) SELECT cs.id, 1, 'Value', 1, 2, 'LITTLE', 'Current value of the counter.', 'INFERRED' FROM control_structure cs JOIN control_structure_kind sk ON sk.id = cs.kind_id WHERE cs.layer_id = 1 AND sk.code = 'FOR';
INSERT INTO control_structure_field (control_structure_id, position, name, offset, size, byte_order, description, evidence) SELECT cs.id, 2, 'Limit', 3, 2, 'LITTLE', 'Limit given after TO.', 'INFERRED' FROM control_structure cs JOIN control_structure_kind sk ON sk.id = cs.kind_id WHERE cs.layer_id = 1 AND sk.code = 'FOR';
INSERT INTO control_structure_field (control_structure_id, position, name, offset, size, byte_order, description, evidence) SELECT cs.id, 3, 'Line', 5, 2, 'LITTLE', 'Line after the FOR line, where NEXT goes back (PPC+1).', 'INFERRED' FROM control_structure cs JOIN control_structure_kind sk ON sk.id = cs.kind_id WHERE cs.layer_id = 1 AND sk.code = 'FOR';
INSERT INTO control_structure (layer_id, kind_id, storage, location, frame_size, depth_limit, max_depth, overflow_error, underflow_error, variable_kind_id, description, evidence) SELECT 1, id, 'MACHINE_STACK', 'The Z80 stack, below the return address of the command routine.', 2, 'MEMORY', NULL, 'OUT_OF_MEMORY', 'RETURN_WITHOUT_GOSUB', NULL, 'GOSUB pushes the number of the next line (a line holds one statement) and goes to the line; it then checks that 6 bytes are free (TEST-ROOM), otherwise reports 4. RETURN pops the number: if its high byte is $3F (the marker pushed at start-up) it reports 7, otherwise it goes to that line. Only memory limits the depth. CLEAR and RUN do not empty the stack.', 'INFERRED' FROM control_structure_kind WHERE code = 'GOSUB';
INSERT INTO control_structure_field (control_structure_id, position, name, offset, size, byte_order, description, evidence) SELECT cs.id, 1, 'Return line', 0, 2, 'LITTLE', 'Line number to go back to.', 'INFERRED' FROM control_structure cs JOIN control_structure_kind sk ON sk.id = cs.kind_id WHERE cs.layer_id = 1 AND sk.code = 'GOSUB';
INSERT INTO feature (id, layer_id, feature_kind_id, value, evidence, verified, notes) SELECT 90001, 1, id, '1-9999', 'INFERRED', 0, 'Line 0 is not stored: what follows the number runs as a direct command (`0 PRINT 1` prints {{1}} and ends with report {{0/-2}}). A number above 9999 (e.g. `10000 PRINT 1`) is rejected by the syntax check (run on an emulator with the ROM).' FROM feature_kind WHERE code = 'LINE_NUMBERS';
INSERT INTO feature (id, layer_id, feature_kind_id, value, evidence, verified, notes) SELECT 90002, 1, id, 'NO', 'MANUAL', 0, NULL FROM feature_kind WHERE code = 'MULTIPLE_STATEMENTS';
INSERT INTO feature (id, layer_id, feature_kind_id, value, evidence, verified, notes) SELECT 90003, 1, id, 'NONE', 'MANUAL', 0, NULL FROM feature_kind WHERE code = 'STATEMENT_SEPARATOR';
INSERT INTO feature (id, layer_id, feature_kind_id, value, evidence, verified, notes) SELECT 90004, 1, id, 'MANDATORY', 'MANUAL', 0, 'Every statement starts with a keyword.' FROM feature_kind WHERE code = 'LET';
INSERT INTO feature (id, layer_id, feature_kind_id, value, evidence, verified, notes) SELECT 90005, 1, id, '-1', 'INFERRED', 0, NULL FROM feature_kind WHERE code = 'TRUE_VALUE';
INSERT INTO feature (id, layer_id, feature_kind_id, value, evidence, verified, notes) SELECT 90006, 1, id, '0', 'INFERRED', 0, NULL FROM feature_kind WHERE code = 'FALSE_VALUE';
INSERT INTO feature (id, layer_id, feature_kind_id, value, evidence, verified, notes) SELECT 90007, 1, id, 'NONZERO', 'INFERRED', 0, 'AND, OR and NOT work bit by bit: NOT 1 = -2, which is true.' FROM feature_kind WHERE code = 'TRUTH_TEST';
INSERT INTO feature (id, layer_id, feature_kind_id, value, evidence, verified, notes) SELECT 90008, 1, id, 'NOT_STATED', 'INFERRED', 0, 'There are no floating-point values: no parameter ever receives one.' FROM feature_kind WHERE code = 'INTEGER_CONVERSION';
INSERT INTO feature (id, layer_id, feature_kind_id, value, evidence, verified, notes) SELECT 90009, 1, id, 'YES', 'INFERRED', 0, NULL FROM feature_kind WHERE code = 'FOR_RUNS_ONCE';
INSERT INTO feature (id, layer_id, feature_kind_id, value, evidence, verified, notes) SELECT 90010, 1, id, 'YES', 'INFERRED', 0, NULL FROM feature_kind WHERE code = 'FOR_VARIABLE_CHANGEABLE';
INSERT INTO feature (id, layer_id, feature_kind_id, value, evidence, verified, notes) SELECT 90011, 1, id, 'KEY_ENTERS_KEYWORD', 'MANUAL', 0, 'With the K cursor a key enters the whole keyword; functions are typed letter by letter.' FROM feature_kind WHERE code = 'MODAL_KEYBOARD';
INSERT INTO feature (id, layer_id, feature_kind_id, value, evidence, verified, notes) SELECT 90012, 1, id, 'TYPED_IN_FULL', 'MANUAL', 0, 'With the K cursor a key enters the whole keyword; functions are typed letter by letter.' FROM feature_kind WHERE code = 'MODAL_KEYBOARD';
INSERT INTO feature (id, layer_id, feature_kind_id, value, evidence, verified, notes) SELECT 90013, 1, id, '8 columns', 'INFERRED', 0, NULL FROM feature_kind WHERE code = 'TAB_ZONE_WIDTH';
INSERT INTO feature (id, layer_id, feature_kind_id, value, evidence, verified, notes) SELECT 90014, 1, id, 'NO', 'INFERRED', 0, NULL FROM feature_kind WHERE code = 'VARIABLE_TAB_STOPS';
INSERT INTO feature (id, layer_id, feature_kind_id, value, evidence, verified, notes) SELECT 90015, 1, id, '0', 'INFERRED', 0, NULL FROM feature_kind WHERE code = 'ARRAY_BASE';
INSERT INTO feature (id, layer_id, feature_kind_id, value, evidence, verified, notes) SELECT 90016, 1, id, 'ALWAYS', 'INFERRED', 0, NULL FROM feature_kind WHERE code = 'DIM_REQUIREMENT';
INSERT INTO feature (id, layer_id, feature_kind_id, value, evidence, verified, notes) SELECT 90017, 1, id, '1', 'INFERRED', 0, NULL FROM feature_kind WHERE code = 'MAX_ARRAY_DIMENSIONS';
INSERT INTO feature (id, layer_id, feature_kind_id, value, evidence, verified, notes) SELECT 90018, 1, id, 'NO', 'INFERRED', 0, NULL FROM feature_kind WHERE code = 'STRINGS_AS_ARRAYS';
INSERT INTO feature (id, layer_id, feature_kind_id, value, evidence, verified, notes) SELECT 90019, 1, id, 'NO', 'INFERRED', 0, 'An array can have the same name as a variable: they are different variables.' FROM feature_kind WHERE code = 'SHARED_NAME_SPACE';
INSERT INTO feature (id, layer_id, feature_kind_id, value, evidence, verified, notes) SELECT 90020, 1, id, 'DYNAMIC', 'INFERRED', 0, 'The empty string is allowed; there is no DIM for strings.' FROM feature_kind WHERE code = 'STRING_STORAGE';
INSERT INTO feature (id, layer_id, feature_kind_id, value, evidence, verified, notes) SELECT 90021, 1, id, 'Code 1', 'MANUAL', 0, 'The empty string is just the terminator.' FROM feature_kind WHERE code = 'STRING_TERMINATOR';
INSERT INTO feature (id, layer_id, feature_kind_id, value, evidence, verified, notes) SELECT 90022, 1, id, 'NO', 'INFERRED', 0, NULL FROM feature_kind WHERE code = 'FOR_STEP';
INSERT INTO feature (id, layer_id, feature_kind_id, value, evidence, verified, notes) SELECT 90023, 1, id, 'REQUIRED', 'INFERRED', 0, NULL FROM feature_kind WHERE code = 'NEXT_VARIABLE';
INSERT INTO feature (id, layer_id, feature_kind_id, value, evidence, verified, notes) SELECT 90024, 1, id, 'ONCE_AT_FOR', 'INFERRED', 0, 'The limit is stored in the loop variable when FOR runs.' FROM feature_kind WHERE code = 'FOR_LIMIT_EVALUATED';
INSERT INTO feature (id, layer_id, feature_kind_id, value, evidence, verified, notes) SELECT 90025, 1, id, 'FIRST_PAST_LIMIT', 'INFERRED', 0, NULL FROM feature_kind WHERE code = 'FOR_VALUE_AFTER_LOOP';
INSERT INTO feature (id, layer_id, feature_kind_id, value, evidence, verified, notes) SELECT 90026, 1, id, 'NO', 'INFERRED', 0, 'NEXT looks only at the variable it names; the nesting of loops is not checked.' FROM feature_kind WHERE code = 'FOR_NESTING_CHECK';
INSERT INTO feature (id, layer_id, feature_kind_id, value, evidence, verified, notes) SELECT 90027, 1, id, 'RESTARTS', 'INFERRED', 0, 'A second FOR on the same letter rewrites the same variable (value, limit and line).' FROM feature_kind WHERE code = 'FOR_REENTRY';
INSERT INTO feature (id, layer_id, feature_kind_id, value, evidence, verified, notes) SELECT 90028, 1, id, 'YES', 'INFERRED', 0, NULL FROM feature_kind WHERE code = 'GOSUB_NESTING';
INSERT INTO feature (id, layer_id, feature_kind_id, value, evidence, verified, notes) SELECT 90029, 1, id, 'YES', 'INFERRED', 0, NULL FROM feature_kind WHERE code = 'GOSUB_RECURSION';
INSERT INTO feature (id, layer_id, feature_kind_id, value, evidence, verified, notes) SELECT 90030, 1, id, 'NONE', 'MANUAL', 0, 'Only `=`, `>` and `<` exist.' FROM feature_kind WHERE code = 'RELATIONAL_COMPOUND';
INSERT INTO feature (id, layer_id, feature_kind_id, value, evidence, verified, notes) SELECT 90031, 1, id, 'NOT_APPLICABLE', 'INFERRED', 0, NULL FROM feature_kind WHERE code = 'RELATIONAL_REVERSED';
INSERT INTO feature (id, layer_id, feature_kind_id, value, evidence, verified, notes) SELECT 90032, 1, id, 'INTEGER_16', 'MANUAL', 0, NULL FROM feature_kind WHERE code = 'DEFAULT_NUMERIC_TYPE';
INSERT INTO feature (id, layer_id, feature_kind_id, value, evidence, verified, notes) SELECT 90033, 1, id, 'NONE', 'MANUAL', 0, NULL FROM feature_kind WHERE code = 'TYPE_DECLARATION';
INSERT INTO feature (id, layer_id, feature_kind_id, value, evidence, verified, notes) SELECT 90034, 1, id, 'NOT_APPLICABLE', 'MANUAL', 0, NULL FROM feature_kind WHERE code = 'MIXED_NUMERIC_MODES';

INSERT INTO error (layer_id, code, number, message, description, trappable, evidence) VALUES (1, 'OK', 0, '0/m', 'No error: command executed, end of program, [[BREAK]] pressed, or GO TO a line beyond the end of the program.', NULL, 'MANUAL');
INSERT INTO error (layer_id, code, number, message, description, trappable, evidence) VALUES (1, 'NEXT_WITHOUT_FOR', 1, '1/m', 'NEXT with a variable that is not the counter of an active FOR loop.', NULL, 'MANUAL');
INSERT INTO error (layer_id, code, number, message, description, trappable, evidence) VALUES (1, 'VARIABLE_NOT_FOUND', 2, '2/m', 'Undefined variable (also an array that has not been dimensioned).', NULL, 'MANUAL');
INSERT INTO error (layer_id, code, number, message, description, trappable, evidence) VALUES (1, 'SUBSCRIPT_OUT_OF_RANGE', 3, '3/m', 'Array subscript out of range, or error while computing the subscript.', NULL, 'MANUAL');
INSERT INTO error (layer_id, code, number, message, description, trappable, evidence) VALUES (1, 'OUT_OF_MEMORY', 4, '4/m', 'Out of memory for a new variable, a longer string or the screen.', NULL, 'MANUAL');
INSERT INTO error (layer_id, code, number, message, description, trappable, evidence) VALUES (1, 'SCREEN_FULL', 5, '5/m', 'No more room on the screen (PRINT).', NULL, 'MANUAL');
INSERT INTO error (layer_id, code, number, message, description, trappable, evidence) VALUES (1, 'OVERFLOW', 6, '6/m', 'Result outside the range from -32768 to 32767.', NULL, 'MANUAL');
INSERT INTO error (layer_id, code, number, message, description, trappable, evidence) VALUES (1, 'RETURN_WITHOUT_GOSUB', 7, '7/m', 'RETURN without a matching GO SUB.', NULL, 'MANUAL');
INSERT INTO error (layer_id, code, number, message, description, trappable, evidence) VALUES (1, 'INPUT_AS_COMMAND', 8, '8/m', 'INPUT can only be used in a program.', NULL, 'MANUAL');
INSERT INTO error (layer_id, code, number, message, description, trappable, evidence) VALUES (1, 'STOP', 9, '9/m', 'STOP statement executed; CONTINUE resumes from the next line.', NULL, 'MANUAL');
INSERT INTO error_rule (id, layer_id, selector, selector_value, error_code, cause, verified) VALUES (90001, 1, 'PARAMETER_KIND', 'NUM_EXPR', 'VARIABLE_NOT_FOUND', 'A variable in the expression is not defined.', 0);
INSERT INTO error_rule (id, layer_id, selector, selector_value, error_code, cause, verified) VALUES (90002, 1, 'PARAMETER_KIND', 'NUM_EXPR', 'SUBSCRIPT_OUT_OF_RANGE', 'An array element in the expression has a subscript out of range.', 0);
INSERT INTO error_rule (id, layer_id, selector, selector_value, error_code, cause, verified) VALUES (90003, 1, 'PARAMETER_KIND', 'NUM_EXPR', 'OVERFLOW', 'A calculation in the expression goes outside the range from -32768 to 32767.', 0);
INSERT INTO error_rule (id, layer_id, selector, selector_value, error_code, cause, verified) VALUES (90004, 1, 'PARAMETER_KIND', 'LINE_NUM', 'VARIABLE_NOT_FOUND', 'A variable in the expression is not defined.', 0);
INSERT INTO error_rule (id, layer_id, selector, selector_value, error_code, cause, verified) VALUES (90005, 1, 'PARAMETER_KIND', 'LINE_NUM', 'SUBSCRIPT_OUT_OF_RANGE', 'An array element in the expression has a subscript out of range.', 0);
INSERT INTO error_rule (id, layer_id, selector, selector_value, error_code, cause, verified) VALUES (90006, 1, 'PARAMETER_KIND', 'LINE_NUM', 'OVERFLOW', 'A calculation in the expression goes outside the range from -32768 to 32767.', 0);
INSERT INTO error_rule (id, layer_id, selector, selector_value, error_code, cause, verified) VALUES (90007, 1, 'PARAMETER_KIND', 'STR_EXPR', 'VARIABLE_NOT_FOUND', 'A variable in the expression is not defined.', 0);
INSERT INTO error_rule (id, layer_id, selector, selector_value, error_code, cause, verified) VALUES (90008, 1, 'PARAMETER_KIND', 'STR_EXPR', 'SUBSCRIPT_OUT_OF_RANGE', 'An array element in the expression has a subscript out of range.', 0);
INSERT INTO error_rule (id, layer_id, selector, selector_value, error_code, cause, verified) VALUES (90009, 1, 'PARAMETER_KIND', 'STR_EXPR', 'OVERFLOW', 'A calculation in the expression goes outside the range from -32768 to 32767.', 0);
INSERT INTO error_rule (id, layer_id, selector, selector_value, error_code, cause, verified) VALUES (90010, 1, 'PARAMETER_KIND', 'CONDITION', 'VARIABLE_NOT_FOUND', 'A variable in the expression is not defined.', 0);
INSERT INTO error_rule (id, layer_id, selector, selector_value, error_code, cause, verified) VALUES (90011, 1, 'PARAMETER_KIND', 'CONDITION', 'SUBSCRIPT_OUT_OF_RANGE', 'An array element in the expression has a subscript out of range.', 0);
INSERT INTO error_rule (id, layer_id, selector, selector_value, error_code, cause, verified) VALUES (90012, 1, 'PARAMETER_KIND', 'CONDITION', 'OVERFLOW', 'A calculation in the expression goes outside the range from -32768 to 32767.', 0);
INSERT INTO error_rule (id, layer_id, selector, selector_value, error_code, cause, verified) VALUES (90013, 1, 'PARAMETER_KIND', 'ARRAY_ELEMENT', 'VARIABLE_NOT_FOUND', 'The array has not been dimensioned.', 0);
INSERT INTO error_rule (id, layer_id, selector, selector_value, error_code, cause, verified) VALUES (90014, 1, 'PARAMETER_KIND', 'ARRAY_ELEMENT', 'SUBSCRIPT_OUT_OF_RANGE', 'Subscript out of range, or an error while computing it.', 0);
INSERT INTO error_rule (id, layer_id, selector, selector_value, error_code, cause, verified) VALUES (90015, 1, 'OPERATOR_CLASS', 'ARITHMETIC', 'OVERFLOW', 'The result is outside the range from -32768 to 32767.', 0);
INSERT INTO error_rule (id, layer_id, selector, selector_value, error_code, cause, verified) VALUES (90016, 1, 'OPERATOR_CLASS', 'UNARY_ARITHMETIC', 'OVERFLOW', 'The result is outside the range from -32768 to 32767.', 0);

INSERT INTO keyword (id, layer_id, text, notes, evidence) VALUES (1, 1, '"', 'String delimiter. A typed quote is stored in the program as $01 (on an emulator: 10 PRINT "ABC" is stored as $00 $0A $F4 $01 $26 $27 $28 $01 $76), although the token table of the manual lists $D4. $01 is not printable; the printable quote is code $D4.', 'INFERRED');
INSERT INTO token (keyword_id, hex_value, evidence) VALUES (1, '01', 'INFERRED');
INSERT INTO keyword (id, layer_id, text, notes, evidence) VALUES (2, 1, 'THEN', NULL, 'MANUAL');
INSERT INTO token (keyword_id, hex_value, evidence) VALUES (2, 'D5', 'MANUAL');
INSERT INTO keyword (id, layer_id, text, notes, evidence) VALUES (3, 1, 'TO', NULL, 'MANUAL');
INSERT INTO token (keyword_id, hex_value, evidence) VALUES (3, 'D6', 'MANUAL');
INSERT INTO keyword (id, layer_id, text, notes, evidence) VALUES (4, 1, ';', NULL, 'MANUAL');
INSERT INTO token (keyword_id, hex_value, evidence) VALUES (4, 'D7', 'MANUAL');
INSERT INTO keyword (id, layer_id, text, notes, evidence) VALUES (5, 1, ',', NULL, 'MANUAL');
INSERT INTO token (keyword_id, hex_value, evidence) VALUES (5, 'D8', 'MANUAL');
INSERT INTO keyword (id, layer_id, text, notes, evidence) VALUES (6, 1, ')', NULL, 'MANUAL');
INSERT INTO token (keyword_id, hex_value, evidence) VALUES (6, 'D9', 'MANUAL');
INSERT INTO keyword (id, layer_id, text, notes, evidence) VALUES (7, 1, '(', NULL, 'MANUAL');
INSERT INTO token (keyword_id, hex_value, evidence) VALUES (7, 'DA', 'MANUAL');
INSERT INTO keyword (id, layer_id, text, notes, evidence) VALUES (8, 1, 'NOT', NULL, 'MANUAL');
INSERT INTO token (keyword_id, hex_value, evidence) VALUES (8, 'DB', 'MANUAL');
INSERT INTO keyword (id, layer_id, text, notes, evidence) VALUES (9, 1, '-', NULL, 'MANUAL');
INSERT INTO token (keyword_id, hex_value, evidence) VALUES (9, 'DC', 'MANUAL');
INSERT INTO keyword (id, layer_id, text, notes, evidence) VALUES (10, 1, '+', NULL, 'MANUAL');
INSERT INTO token (keyword_id, hex_value, evidence) VALUES (10, 'DD', 'MANUAL');
INSERT INTO keyword (id, layer_id, text, notes, evidence) VALUES (11, 1, '*', NULL, 'MANUAL');
INSERT INTO token (keyword_id, hex_value, evidence) VALUES (11, 'DE', 'MANUAL');
INSERT INTO keyword (id, layer_id, text, notes, evidence) VALUES (12, 1, '/', NULL, 'MANUAL');
INSERT INTO token (keyword_id, hex_value, evidence) VALUES (12, 'DF', 'MANUAL');
INSERT INTO keyword (id, layer_id, text, notes, evidence) VALUES (13, 1, 'AND', NULL, 'MANUAL');
INSERT INTO token (keyword_id, hex_value, evidence) VALUES (13, 'E0', 'MANUAL');
INSERT INTO keyword (id, layer_id, text, notes, evidence) VALUES (14, 1, 'OR', NULL, 'MANUAL');
INSERT INTO token (keyword_id, hex_value, evidence) VALUES (14, 'E1', 'MANUAL');
INSERT INTO keyword (id, layer_id, text, notes, evidence) VALUES (15, 1, '**', 'Multi-character operator reduced to a single code.', 'MANUAL');
INSERT INTO token (keyword_id, hex_value, evidence) VALUES (15, 'E2', 'MANUAL');
INSERT INTO keyword (id, layer_id, text, notes, evidence) VALUES (16, 1, '=', NULL, 'MANUAL');
INSERT INTO token (keyword_id, hex_value, evidence) VALUES (16, 'E3', 'MANUAL');
INSERT INTO keyword (id, layer_id, text, notes, evidence) VALUES (17, 1, '>', 'The printed table lists the two codes swapped. [1] App. II', 'MANUAL');
INSERT INTO token (keyword_id, hex_value, evidence) VALUES (17, 'E4', 'MANUAL');
INSERT INTO keyword (id, layer_id, text, notes, evidence) VALUES (18, 1, '<', 'The printed table lists the two codes swapped. [1] App. II', 'MANUAL');
INSERT INTO token (keyword_id, hex_value, evidence) VALUES (18, 'E5', 'MANUAL');
INSERT INTO keyword (id, layer_id, text, notes, evidence) VALUES (19, 1, 'LIST', NULL, 'MANUAL');
INSERT INTO token (keyword_id, hex_value, evidence) VALUES (19, 'E6', 'MANUAL');
INSERT INTO keyword (id, layer_id, text, notes, evidence) VALUES (20, 1, 'RETURN', NULL, 'MANUAL');
INSERT INTO token (keyword_id, hex_value, evidence) VALUES (20, 'E7', 'MANUAL');
INSERT INTO keyword (id, layer_id, text, notes, evidence) VALUES (21, 1, 'CLS', NULL, 'MANUAL');
INSERT INTO token (keyword_id, hex_value, evidence) VALUES (21, 'E8', 'MANUAL');
INSERT INTO keyword (id, layer_id, text, notes, evidence) VALUES (22, 1, 'DIM', NULL, 'MANUAL');
INSERT INTO token (keyword_id, hex_value, evidence) VALUES (22, 'E9', 'MANUAL');
INSERT INTO keyword (id, layer_id, text, notes, evidence) VALUES (23, 1, 'SAVE', NULL, 'MANUAL');
INSERT INTO token (keyword_id, hex_value, evidence) VALUES (23, 'EA', 'MANUAL');
INSERT INTO keyword (id, layer_id, text, notes, evidence) VALUES (24, 1, 'FOR', NULL, 'MANUAL');
INSERT INTO token (keyword_id, hex_value, evidence) VALUES (24, 'EB', 'MANUAL');
INSERT INTO keyword (id, layer_id, text, notes, evidence) VALUES (25, 1, 'GO TO', NULL, 'MANUAL');
INSERT INTO token (keyword_id, hex_value, evidence) VALUES (25, 'EC', 'MANUAL');
INSERT INTO keyword (id, layer_id, text, notes, evidence) VALUES (26, 1, 'POKE', NULL, 'MANUAL');
INSERT INTO token (keyword_id, hex_value, evidence) VALUES (26, 'ED', 'MANUAL');
INSERT INTO keyword (id, layer_id, text, notes, evidence) VALUES (27, 1, 'INPUT', NULL, 'MANUAL');
INSERT INTO token (keyword_id, hex_value, evidence) VALUES (27, 'EE', 'MANUAL');
INSERT INTO keyword (id, layer_id, text, notes, evidence) VALUES (28, 1, 'RANDOMISE', NULL, 'MANUAL');
INSERT INTO token (keyword_id, hex_value, evidence) VALUES (28, 'EF', 'MANUAL');
INSERT INTO keyword (id, layer_id, text, notes, evidence) VALUES (29, 1, 'LET', NULL, 'MANUAL');
INSERT INTO token (keyword_id, hex_value, evidence) VALUES (29, 'F0', 'MANUAL');
INSERT INTO keyword (id, layer_id, text, notes, evidence) VALUES (30, 1, 'NEXT', NULL, 'MANUAL');
INSERT INTO token (keyword_id, hex_value, evidence) VALUES (30, 'F3', 'MANUAL');
INSERT INTO keyword (id, layer_id, text, notes, evidence) VALUES (31, 1, 'PRINT', NULL, 'MANUAL');
INSERT INTO token (keyword_id, hex_value, evidence) VALUES (31, 'F4', 'MANUAL');
INSERT INTO keyword (id, layer_id, text, notes, evidence) VALUES (32, 1, 'NEW', NULL, 'MANUAL');
INSERT INTO token (keyword_id, hex_value, evidence) VALUES (32, 'F6', 'MANUAL');
INSERT INTO keyword (id, layer_id, text, notes, evidence) VALUES (33, 1, 'RUN', NULL, 'MANUAL');
INSERT INTO token (keyword_id, hex_value, evidence) VALUES (33, 'F7', 'MANUAL');
INSERT INTO keyword (id, layer_id, text, notes, evidence) VALUES (34, 1, 'STOP', NULL, 'MANUAL');
INSERT INTO token (keyword_id, hex_value, evidence) VALUES (34, 'F8', 'MANUAL');
INSERT INTO keyword (id, layer_id, text, notes, evidence) VALUES (35, 1, 'CONTINUE', NULL, 'MANUAL');
INSERT INTO token (keyword_id, hex_value, evidence) VALUES (35, 'F9', 'MANUAL');
INSERT INTO keyword (id, layer_id, text, notes, evidence) VALUES (36, 1, 'IF', NULL, 'MANUAL');
INSERT INTO token (keyword_id, hex_value, evidence) VALUES (36, 'FA', 'MANUAL');
INSERT INTO keyword (id, layer_id, text, notes, evidence) VALUES (37, 1, 'GO SUB', NULL, 'MANUAL');
INSERT INTO token (keyword_id, hex_value, evidence) VALUES (37, 'FB', 'MANUAL');
INSERT INTO keyword (id, layer_id, text, notes, evidence) VALUES (38, 1, 'LOAD', NULL, 'MANUAL');
INSERT INTO token (keyword_id, hex_value, evidence) VALUES (38, 'FC', 'MANUAL');
INSERT INTO keyword (id, layer_id, text, notes, evidence) VALUES (39, 1, 'CLEAR', NULL, 'MANUAL');
INSERT INTO token (keyword_id, hex_value, evidence) VALUES (39, 'FD', 'MANUAL');
INSERT INTO keyword (id, layer_id, text, notes, evidence) VALUES (40, 1, 'REM', NULL, 'MANUAL');
INSERT INTO token (keyword_id, hex_value, evidence) VALUES (40, 'FE', 'MANUAL');
INSERT INTO keyword (id, layer_id, text, notes, evidence) VALUES (41, 1, 'ABS', NULL, 'MANUAL');
INSERT INTO keyword (id, layer_id, text, notes, evidence) VALUES (42, 1, 'CHR$', NULL, 'MANUAL');
INSERT INTO keyword (id, layer_id, text, notes, evidence) VALUES (43, 1, 'CODE', NULL, 'MANUAL');
INSERT INTO keyword (id, layer_id, text, notes, evidence) VALUES (44, 1, 'PEEK', NULL, 'MANUAL');
INSERT INTO keyword (id, layer_id, text, notes, evidence) VALUES (45, 1, 'RND', NULL, 'MANUAL');
INSERT INTO keyword (id, layer_id, text, notes, evidence) VALUES (46, 1, 'STR$', NULL, 'MANUAL');
INSERT INTO keyword (id, layer_id, text, notes, evidence) VALUES (47, 1, 'TL$', NULL, 'MANUAL');
INSERT INTO keyword (id, layer_id, text, notes, evidence) VALUES (48, 1, 'USR', NULL, 'MANUAL');
INSERT INTO character_code (layer_id, code, evidence, kind, screen_code) VALUES (1, 0, 'INFERRED', 'PRINTABLE', 0);
INSERT INTO character_code (layer_id, code, evidence, kind, name, action, notes) VALUES (1, 1, 'INFERRED', 'CONTROL', 'QUOTE', 'Ends a string', 'PRINT CHR$(1) prints nothing. It is also the byte with which typed quotes are stored in the program. The printable quote is code $D4.');
INSERT INTO character_code (layer_id, code, evidence, kind, screen_code) VALUES (1, 2, 'INFERRED', 'PRINTABLE', 2);
INSERT INTO character_code (layer_id, code, evidence, kind, screen_code) VALUES (1, 3, 'INFERRED', 'PRINTABLE', 3);
INSERT INTO character_code (layer_id, code, evidence, kind, screen_code) VALUES (1, 4, 'INFERRED', 'PRINTABLE', 4);
INSERT INTO character_code (layer_id, code, evidence, kind, screen_code) VALUES (1, 5, 'INFERRED', 'PRINTABLE', 5);
INSERT INTO character_code (layer_id, code, evidence, kind, screen_code) VALUES (1, 6, 'INFERRED', 'PRINTABLE', 6);
INSERT INTO character_code (layer_id, code, evidence, kind, screen_code) VALUES (1, 7, 'INFERRED', 'PRINTABLE', 7);
INSERT INTO character_code (layer_id, code, evidence, kind, screen_code) VALUES (1, 8, 'INFERRED', 'PRINTABLE', 8);
INSERT INTO character_code (layer_id, code, evidence, kind, screen_code) VALUES (1, 9, 'INFERRED', 'PRINTABLE', 9);
INSERT INTO character_code (layer_id, code, evidence, kind, screen_code) VALUES (1, 10, 'INFERRED', 'PRINTABLE', 10);
INSERT INTO character_code (layer_id, code, evidence, kind, screen_code) VALUES (1, 11, 'INFERRED', 'PRINTABLE', 11);
INSERT INTO character_code (layer_id, code, evidence, kind, screen_code) VALUES (1, 12, 'INFERRED', 'PRINTABLE', 12);
INSERT INTO character_code (layer_id, code, evidence, kind, screen_code) VALUES (1, 13, 'INFERRED', 'PRINTABLE', 13);
INSERT INTO character_code (layer_id, code, evidence, kind, screen_code) VALUES (1, 14, 'INFERRED', 'PRINTABLE', 14);
INSERT INTO character_code (layer_id, code, evidence, kind, screen_code) VALUES (1, 15, 'INFERRED', 'PRINTABLE', 15);
INSERT INTO character_code (layer_id, code, evidence, kind, screen_code) VALUES (1, 16, 'INFERRED', 'PRINTABLE', 16);
INSERT INTO character_code (layer_id, code, evidence, kind, screen_code) VALUES (1, 17, 'INFERRED', 'PRINTABLE', 17);
INSERT INTO character_code (layer_id, code, evidence, kind, screen_code) VALUES (1, 18, 'INFERRED', 'PRINTABLE', 18);
INSERT INTO character_code (layer_id, code, evidence, kind, screen_code) VALUES (1, 19, 'INFERRED', 'PRINTABLE', 19);
INSERT INTO character_code (layer_id, code, evidence, kind, screen_code) VALUES (1, 20, 'INFERRED', 'PRINTABLE', 20);
INSERT INTO character_code (layer_id, code, evidence, kind, screen_code) VALUES (1, 21, 'INFERRED', 'PRINTABLE', 21);
INSERT INTO character_code (layer_id, code, evidence, kind, screen_code) VALUES (1, 22, 'INFERRED', 'PRINTABLE', 22);
INSERT INTO character_code (layer_id, code, evidence, kind, screen_code) VALUES (1, 23, 'INFERRED', 'PRINTABLE', 23);
INSERT INTO character_code (layer_id, code, evidence, kind, screen_code) VALUES (1, 24, 'INFERRED', 'PRINTABLE', 24);
INSERT INTO character_code (layer_id, code, evidence, kind, screen_code) VALUES (1, 25, 'INFERRED', 'PRINTABLE', 25);
INSERT INTO character_code (layer_id, code, evidence, kind, screen_code) VALUES (1, 26, 'INFERRED', 'PRINTABLE', 26);
INSERT INTO character_code (layer_id, code, evidence, kind, screen_code) VALUES (1, 27, 'INFERRED', 'PRINTABLE', 27);
INSERT INTO character_code (layer_id, code, evidence, kind, screen_code) VALUES (1, 28, 'INFERRED', 'PRINTABLE', 28);
INSERT INTO character_code (layer_id, code, evidence, kind, screen_code) VALUES (1, 29, 'INFERRED', 'PRINTABLE', 29);
INSERT INTO character_code (layer_id, code, evidence, kind, screen_code) VALUES (1, 30, 'INFERRED', 'PRINTABLE', 30);
INSERT INTO character_code (layer_id, code, evidence, kind, screen_code) VALUES (1, 31, 'INFERRED', 'PRINTABLE', 31);
INSERT INTO character_code (layer_id, code, evidence, kind, screen_code) VALUES (1, 32, 'INFERRED', 'PRINTABLE', 32);
INSERT INTO character_code (layer_id, code, evidence, kind, screen_code) VALUES (1, 33, 'INFERRED', 'PRINTABLE', 33);
INSERT INTO character_code (layer_id, code, evidence, kind, screen_code) VALUES (1, 34, 'INFERRED', 'PRINTABLE', 34);
INSERT INTO character_code (layer_id, code, evidence, kind, screen_code) VALUES (1, 35, 'INFERRED', 'PRINTABLE', 35);
INSERT INTO character_code (layer_id, code, evidence, kind, screen_code) VALUES (1, 36, 'INFERRED', 'PRINTABLE', 36);
INSERT INTO character_code (layer_id, code, evidence, kind, screen_code) VALUES (1, 37, 'INFERRED', 'PRINTABLE', 37);
INSERT INTO character_code (layer_id, code, evidence, kind, screen_code) VALUES (1, 38, 'INFERRED', 'PRINTABLE', 38);
INSERT INTO character_code (layer_id, code, evidence, kind, screen_code) VALUES (1, 39, 'INFERRED', 'PRINTABLE', 39);
INSERT INTO character_code (layer_id, code, evidence, kind, screen_code) VALUES (1, 40, 'INFERRED', 'PRINTABLE', 40);
INSERT INTO character_code (layer_id, code, evidence, kind, screen_code) VALUES (1, 41, 'INFERRED', 'PRINTABLE', 41);
INSERT INTO character_code (layer_id, code, evidence, kind, screen_code) VALUES (1, 42, 'INFERRED', 'PRINTABLE', 42);
INSERT INTO character_code (layer_id, code, evidence, kind, screen_code) VALUES (1, 43, 'INFERRED', 'PRINTABLE', 43);
INSERT INTO character_code (layer_id, code, evidence, kind, screen_code) VALUES (1, 44, 'INFERRED', 'PRINTABLE', 44);
INSERT INTO character_code (layer_id, code, evidence, kind, screen_code) VALUES (1, 45, 'INFERRED', 'PRINTABLE', 45);
INSERT INTO character_code (layer_id, code, evidence, kind, screen_code) VALUES (1, 46, 'INFERRED', 'PRINTABLE', 46);
INSERT INTO character_code (layer_id, code, evidence, kind, screen_code) VALUES (1, 47, 'INFERRED', 'PRINTABLE', 47);
INSERT INTO character_code (layer_id, code, evidence, kind, screen_code) VALUES (1, 48, 'INFERRED', 'PRINTABLE', 48);
INSERT INTO character_code (layer_id, code, evidence, kind, screen_code) VALUES (1, 49, 'INFERRED', 'PRINTABLE', 49);
INSERT INTO character_code (layer_id, code, evidence, kind, screen_code) VALUES (1, 50, 'INFERRED', 'PRINTABLE', 50);
INSERT INTO character_code (layer_id, code, evidence, kind, screen_code) VALUES (1, 51, 'INFERRED', 'PRINTABLE', 51);
INSERT INTO character_code (layer_id, code, evidence, kind, screen_code) VALUES (1, 52, 'INFERRED', 'PRINTABLE', 52);
INSERT INTO character_code (layer_id, code, evidence, kind, screen_code) VALUES (1, 53, 'INFERRED', 'PRINTABLE', 53);
INSERT INTO character_code (layer_id, code, evidence, kind, screen_code) VALUES (1, 54, 'INFERRED', 'PRINTABLE', 54);
INSERT INTO character_code (layer_id, code, evidence, kind, screen_code) VALUES (1, 55, 'INFERRED', 'PRINTABLE', 55);
INSERT INTO character_code (layer_id, code, evidence, kind, screen_code) VALUES (1, 56, 'INFERRED', 'PRINTABLE', 56);
INSERT INTO character_code (layer_id, code, evidence, kind, screen_code) VALUES (1, 57, 'INFERRED', 'PRINTABLE', 57);
INSERT INTO character_code (layer_id, code, evidence, kind, screen_code) VALUES (1, 58, 'INFERRED', 'PRINTABLE', 58);
INSERT INTO character_code (layer_id, code, evidence, kind, screen_code) VALUES (1, 59, 'INFERRED', 'PRINTABLE', 59);
INSERT INTO character_code (layer_id, code, evidence, kind, screen_code) VALUES (1, 60, 'INFERRED', 'PRINTABLE', 60);
INSERT INTO character_code (layer_id, code, evidence, kind, screen_code) VALUES (1, 61, 'INFERRED', 'PRINTABLE', 61);
INSERT INTO character_code (layer_id, code, evidence, kind, screen_code) VALUES (1, 62, 'INFERRED', 'PRINTABLE', 62);
INSERT INTO character_code (layer_id, code, evidence, kind, screen_code) VALUES (1, 63, 'INFERRED', 'PRINTABLE', 63);
INSERT INTO character_code (layer_id, code, evidence, kind, unused_behaviour, screen_code) VALUES (1, 64, 'INFERRED', 'UNUSED', 'DEFAULT_GLYPH', 15);
INSERT INTO character_code (layer_id, code, evidence, kind, unused_behaviour, screen_code) VALUES (1, 65, 'INFERRED', 'UNUSED', 'DEFAULT_GLYPH', 15);
INSERT INTO character_code (layer_id, code, evidence, kind, unused_behaviour, screen_code) VALUES (1, 66, 'INFERRED', 'UNUSED', 'DEFAULT_GLYPH', 15);
INSERT INTO character_code (layer_id, code, evidence, kind, unused_behaviour, screen_code) VALUES (1, 67, 'INFERRED', 'UNUSED', 'DEFAULT_GLYPH', 15);
INSERT INTO character_code (layer_id, code, evidence, kind, unused_behaviour, screen_code) VALUES (1, 68, 'INFERRED', 'UNUSED', 'DEFAULT_GLYPH', 15);
INSERT INTO character_code (layer_id, code, evidence, kind, unused_behaviour, screen_code) VALUES (1, 69, 'INFERRED', 'UNUSED', 'DEFAULT_GLYPH', 15);
INSERT INTO character_code (layer_id, code, evidence, kind, unused_behaviour, screen_code) VALUES (1, 70, 'INFERRED', 'UNUSED', 'DEFAULT_GLYPH', 15);
INSERT INTO character_code (layer_id, code, evidence, kind, unused_behaviour, screen_code) VALUES (1, 71, 'INFERRED', 'UNUSED', 'DEFAULT_GLYPH', 15);
INSERT INTO character_code (layer_id, code, evidence, kind, unused_behaviour, screen_code) VALUES (1, 72, 'INFERRED', 'UNUSED', 'DEFAULT_GLYPH', 15);
INSERT INTO character_code (layer_id, code, evidence, kind, unused_behaviour, screen_code) VALUES (1, 73, 'INFERRED', 'UNUSED', 'DEFAULT_GLYPH', 15);
INSERT INTO character_code (layer_id, code, evidence, kind, unused_behaviour, screen_code) VALUES (1, 74, 'INFERRED', 'UNUSED', 'DEFAULT_GLYPH', 15);
INSERT INTO character_code (layer_id, code, evidence, kind, unused_behaviour, screen_code) VALUES (1, 75, 'INFERRED', 'UNUSED', 'DEFAULT_GLYPH', 15);
INSERT INTO character_code (layer_id, code, evidence, kind, unused_behaviour, screen_code) VALUES (1, 76, 'INFERRED', 'UNUSED', 'DEFAULT_GLYPH', 15);
INSERT INTO character_code (layer_id, code, evidence, kind, unused_behaviour, screen_code) VALUES (1, 77, 'INFERRED', 'UNUSED', 'DEFAULT_GLYPH', 15);
INSERT INTO character_code (layer_id, code, evidence, kind, unused_behaviour, screen_code) VALUES (1, 78, 'INFERRED', 'UNUSED', 'DEFAULT_GLYPH', 15);
INSERT INTO character_code (layer_id, code, evidence, kind, unused_behaviour, screen_code) VALUES (1, 79, 'INFERRED', 'UNUSED', 'DEFAULT_GLYPH', 15);
INSERT INTO character_code (layer_id, code, evidence, kind, unused_behaviour, screen_code) VALUES (1, 80, 'INFERRED', 'UNUSED', 'DEFAULT_GLYPH', 15);
INSERT INTO character_code (layer_id, code, evidence, kind, unused_behaviour, screen_code) VALUES (1, 81, 'INFERRED', 'UNUSED', 'DEFAULT_GLYPH', 15);
INSERT INTO character_code (layer_id, code, evidence, kind, unused_behaviour, screen_code) VALUES (1, 82, 'INFERRED', 'UNUSED', 'DEFAULT_GLYPH', 15);
INSERT INTO character_code (layer_id, code, evidence, kind, unused_behaviour, screen_code) VALUES (1, 83, 'INFERRED', 'UNUSED', 'DEFAULT_GLYPH', 15);
INSERT INTO character_code (layer_id, code, evidence, kind, unused_behaviour, screen_code) VALUES (1, 84, 'INFERRED', 'UNUSED', 'DEFAULT_GLYPH', 15);
INSERT INTO character_code (layer_id, code, evidence, kind, unused_behaviour, screen_code) VALUES (1, 85, 'INFERRED', 'UNUSED', 'DEFAULT_GLYPH', 15);
INSERT INTO character_code (layer_id, code, evidence, kind, unused_behaviour, screen_code) VALUES (1, 86, 'INFERRED', 'UNUSED', 'DEFAULT_GLYPH', 15);
INSERT INTO character_code (layer_id, code, evidence, kind, unused_behaviour, screen_code) VALUES (1, 87, 'INFERRED', 'UNUSED', 'DEFAULT_GLYPH', 15);
INSERT INTO character_code (layer_id, code, evidence, kind, unused_behaviour, screen_code) VALUES (1, 88, 'INFERRED', 'UNUSED', 'DEFAULT_GLYPH', 15);
INSERT INTO character_code (layer_id, code, evidence, kind, unused_behaviour, screen_code) VALUES (1, 89, 'INFERRED', 'UNUSED', 'DEFAULT_GLYPH', 15);
INSERT INTO character_code (layer_id, code, evidence, kind, unused_behaviour, screen_code) VALUES (1, 90, 'INFERRED', 'UNUSED', 'DEFAULT_GLYPH', 15);
INSERT INTO character_code (layer_id, code, evidence, kind, unused_behaviour, screen_code) VALUES (1, 91, 'INFERRED', 'UNUSED', 'DEFAULT_GLYPH', 15);
INSERT INTO character_code (layer_id, code, evidence, kind, unused_behaviour, screen_code) VALUES (1, 92, 'INFERRED', 'UNUSED', 'DEFAULT_GLYPH', 15);
INSERT INTO character_code (layer_id, code, evidence, kind, unused_behaviour, screen_code) VALUES (1, 93, 'INFERRED', 'UNUSED', 'DEFAULT_GLYPH', 15);
INSERT INTO character_code (layer_id, code, evidence, kind, unused_behaviour, screen_code) VALUES (1, 94, 'INFERRED', 'UNUSED', 'DEFAULT_GLYPH', 15);
INSERT INTO character_code (layer_id, code, evidence, kind, unused_behaviour, screen_code) VALUES (1, 95, 'INFERRED', 'UNUSED', 'DEFAULT_GLYPH', 15);
INSERT INTO character_code (layer_id, code, evidence, kind, unused_behaviour, screen_code) VALUES (1, 96, 'INFERRED', 'UNUSED', 'DEFAULT_GLYPH', 15);
INSERT INTO character_code (layer_id, code, evidence, kind, unused_behaviour, screen_code) VALUES (1, 97, 'INFERRED', 'UNUSED', 'DEFAULT_GLYPH', 15);
INSERT INTO character_code (layer_id, code, evidence, kind, unused_behaviour, screen_code) VALUES (1, 98, 'INFERRED', 'UNUSED', 'DEFAULT_GLYPH', 15);
INSERT INTO character_code (layer_id, code, evidence, kind, unused_behaviour, screen_code) VALUES (1, 99, 'INFERRED', 'UNUSED', 'DEFAULT_GLYPH', 15);
INSERT INTO character_code (layer_id, code, evidence, kind, unused_behaviour, screen_code) VALUES (1, 100, 'INFERRED', 'UNUSED', 'DEFAULT_GLYPH', 15);
INSERT INTO character_code (layer_id, code, evidence, kind, unused_behaviour, screen_code) VALUES (1, 101, 'INFERRED', 'UNUSED', 'DEFAULT_GLYPH', 15);
INSERT INTO character_code (layer_id, code, evidence, kind, unused_behaviour, screen_code) VALUES (1, 102, 'INFERRED', 'UNUSED', 'DEFAULT_GLYPH', 15);
INSERT INTO character_code (layer_id, code, evidence, kind, unused_behaviour, screen_code) VALUES (1, 103, 'INFERRED', 'UNUSED', 'DEFAULT_GLYPH', 15);
INSERT INTO character_code (layer_id, code, evidence, kind, unused_behaviour, screen_code) VALUES (1, 104, 'INFERRED', 'UNUSED', 'DEFAULT_GLYPH', 15);
INSERT INTO character_code (layer_id, code, evidence, kind, unused_behaviour, screen_code) VALUES (1, 105, 'INFERRED', 'UNUSED', 'DEFAULT_GLYPH', 15);
INSERT INTO character_code (layer_id, code, evidence, kind, unused_behaviour, screen_code) VALUES (1, 106, 'INFERRED', 'UNUSED', 'DEFAULT_GLYPH', 15);
INSERT INTO character_code (layer_id, code, evidence, kind, unused_behaviour, screen_code) VALUES (1, 107, 'INFERRED', 'UNUSED', 'DEFAULT_GLYPH', 15);
INSERT INTO character_code (layer_id, code, evidence, kind, unused_behaviour, screen_code) VALUES (1, 108, 'INFERRED', 'UNUSED', 'DEFAULT_GLYPH', 15);
INSERT INTO character_code (layer_id, code, evidence, kind, unused_behaviour, screen_code) VALUES (1, 109, 'INFERRED', 'UNUSED', 'DEFAULT_GLYPH', 15);
INSERT INTO character_code (layer_id, code, evidence, kind, unused_behaviour, screen_code) VALUES (1, 110, 'INFERRED', 'UNUSED', 'DEFAULT_GLYPH', 15);
INSERT INTO character_code (layer_id, code, evidence, kind, unused_behaviour, screen_code) VALUES (1, 111, 'INFERRED', 'UNUSED', 'DEFAULT_GLYPH', 15);
INSERT INTO character_code (layer_id, code, evidence, kind, name, action, full_name) VALUES (1, 112, 'MANUAL', 'CONTROL', '↑', 'Line editor: chooses the preceding line', 'Cursor up');
INSERT INTO character_code (layer_id, code, evidence, kind, name, action, full_name) VALUES (1, 113, 'MANUAL', 'CONTROL', '↓', 'Line editor: chooses the next line', 'Cursor down');
INSERT INTO character_code (layer_id, code, evidence, kind, name, action, full_name) VALUES (1, 114, 'MANUAL', 'CONTROL', '←', 'Line editor: moves the cursor left', 'Cursor left');
INSERT INTO character_code (layer_id, code, evidence, kind, name, action, full_name) VALUES (1, 115, 'MANUAL', 'CONTROL', '→', 'Line editor: moves the cursor right', 'Cursor right');
INSERT INTO character_code (layer_id, code, evidence, kind, name, action, full_name) VALUES (1, 116, 'MANUAL', 'CONTROL', 'HOME', 'Line editor: chooses no line (line 0)', NULL);
INSERT INTO character_code (layer_id, code, evidence, kind, name, action, full_name) VALUES (1, 117, 'MANUAL', 'CONTROL', 'EDIT', 'Line editor: brings the chosen line back for editing', NULL);
INSERT INTO character_code (layer_id, code, evidence, kind, name, action, screen_code, notes) VALUES (1, 118, 'INFERRED', 'CONTROL', 'NEWLINE', 'Ends a program line', 118, 'PRINT CHR$(118) does not end the screen line: like the codes 112-117 and 119 it prints `?` (screen code $0F), because PRINT sends every code with bit 6 set below $D4 to the token routine, which prints `?`. The code ends a line only in the display file and in the program text. [2] @ $070C; @ $0584');
INSERT INTO character_code (layer_id, code, evidence, kind, name, action, full_name) VALUES (1, 119, 'MANUAL', 'CONTROL', 'RUBOUT', 'Line editor: deletes the symbol to the left of the cursor', NULL);
INSERT INTO character_code (layer_id, code, evidence, kind, unused_behaviour, screen_code) VALUES (1, 120, 'INFERRED', 'UNUSED', 'DEFAULT_GLYPH', 15);
INSERT INTO character_code (layer_id, code, evidence, kind, unused_behaviour, screen_code) VALUES (1, 121, 'INFERRED', 'UNUSED', 'DEFAULT_GLYPH', 15);
INSERT INTO character_code (layer_id, code, evidence, kind, unused_behaviour, screen_code) VALUES (1, 122, 'INFERRED', 'UNUSED', 'DEFAULT_GLYPH', 15);
INSERT INTO character_code (layer_id, code, evidence, kind, unused_behaviour, screen_code) VALUES (1, 123, 'INFERRED', 'UNUSED', 'DEFAULT_GLYPH', 15);
INSERT INTO character_code (layer_id, code, evidence, kind, unused_behaviour, screen_code) VALUES (1, 124, 'INFERRED', 'UNUSED', 'DEFAULT_GLYPH', 15);
INSERT INTO character_code (layer_id, code, evidence, kind, unused_behaviour, screen_code) VALUES (1, 125, 'INFERRED', 'UNUSED', 'DEFAULT_GLYPH', 15);
INSERT INTO character_code (layer_id, code, evidence, kind, unused_behaviour, screen_code) VALUES (1, 126, 'INFERRED', 'UNUSED', 'DEFAULT_GLYPH', 15);
INSERT INTO character_code (layer_id, code, evidence, kind, unused_behaviour, screen_code) VALUES (1, 127, 'INFERRED', 'UNUSED', 'DEFAULT_GLYPH', 15);
INSERT INTO character_code (layer_id, code, evidence, kind, screen_code) VALUES (1, 128, 'INFERRED', 'PRINTABLE', 128);
INSERT INTO character_code (layer_id, code, evidence, kind, screen_code) VALUES (1, 129, 'INFERRED', 'PRINTABLE', 129);
INSERT INTO character_code (layer_id, code, evidence, kind, screen_code) VALUES (1, 130, 'INFERRED', 'PRINTABLE', 130);
INSERT INTO character_code (layer_id, code, evidence, kind, screen_code) VALUES (1, 131, 'INFERRED', 'PRINTABLE', 131);
INSERT INTO character_code (layer_id, code, evidence, kind, screen_code) VALUES (1, 132, 'INFERRED', 'PRINTABLE', 132);
INSERT INTO character_code (layer_id, code, evidence, kind, screen_code) VALUES (1, 133, 'INFERRED', 'PRINTABLE', 133);
INSERT INTO character_code (layer_id, code, evidence, kind, screen_code) VALUES (1, 134, 'INFERRED', 'PRINTABLE', 134);
INSERT INTO character_code (layer_id, code, evidence, kind, screen_code) VALUES (1, 135, 'INFERRED', 'PRINTABLE', 135);
INSERT INTO character_code (layer_id, code, evidence, kind, screen_code) VALUES (1, 136, 'INFERRED', 'PRINTABLE', 136);
INSERT INTO character_code (layer_id, code, evidence, kind, screen_code) VALUES (1, 137, 'INFERRED', 'PRINTABLE', 137);
INSERT INTO character_code (layer_id, code, evidence, kind, screen_code) VALUES (1, 138, 'INFERRED', 'PRINTABLE', 138);
INSERT INTO character_code (layer_id, code, evidence, kind, screen_code) VALUES (1, 139, 'INFERRED', 'PRINTABLE', 139);
INSERT INTO character_code (layer_id, code, evidence, kind, screen_code) VALUES (1, 140, 'INFERRED', 'PRINTABLE', 140);
INSERT INTO character_code (layer_id, code, evidence, kind, screen_code) VALUES (1, 141, 'INFERRED', 'PRINTABLE', 141);
INSERT INTO character_code (layer_id, code, evidence, kind, screen_code) VALUES (1, 142, 'INFERRED', 'PRINTABLE', 142);
INSERT INTO character_code (layer_id, code, evidence, kind, screen_code) VALUES (1, 143, 'INFERRED', 'PRINTABLE', 143);
INSERT INTO character_code (layer_id, code, evidence, kind, screen_code) VALUES (1, 144, 'INFERRED', 'PRINTABLE', 144);
INSERT INTO character_code (layer_id, code, evidence, kind, screen_code) VALUES (1, 145, 'INFERRED', 'PRINTABLE', 145);
INSERT INTO character_code (layer_id, code, evidence, kind, screen_code) VALUES (1, 146, 'INFERRED', 'PRINTABLE', 146);
INSERT INTO character_code (layer_id, code, evidence, kind, screen_code) VALUES (1, 147, 'INFERRED', 'PRINTABLE', 147);
INSERT INTO character_code (layer_id, code, evidence, kind, screen_code) VALUES (1, 148, 'INFERRED', 'PRINTABLE', 148);
INSERT INTO character_code (layer_id, code, evidence, kind, screen_code) VALUES (1, 149, 'INFERRED', 'PRINTABLE', 149);
INSERT INTO character_code (layer_id, code, evidence, kind, screen_code) VALUES (1, 150, 'INFERRED', 'PRINTABLE', 150);
INSERT INTO character_code (layer_id, code, evidence, kind, screen_code) VALUES (1, 151, 'INFERRED', 'PRINTABLE', 151);
INSERT INTO character_code (layer_id, code, evidence, kind, screen_code) VALUES (1, 152, 'INFERRED', 'PRINTABLE', 152);
INSERT INTO character_code (layer_id, code, evidence, kind, screen_code) VALUES (1, 153, 'INFERRED', 'PRINTABLE', 153);
INSERT INTO character_code (layer_id, code, evidence, kind, screen_code) VALUES (1, 154, 'INFERRED', 'PRINTABLE', 154);
INSERT INTO character_code (layer_id, code, evidence, kind, screen_code) VALUES (1, 155, 'INFERRED', 'PRINTABLE', 155);
INSERT INTO character_code (layer_id, code, evidence, kind, screen_code) VALUES (1, 156, 'INFERRED', 'PRINTABLE', 156);
INSERT INTO character_code (layer_id, code, evidence, kind, screen_code) VALUES (1, 157, 'INFERRED', 'PRINTABLE', 157);
INSERT INTO character_code (layer_id, code, evidence, kind, screen_code) VALUES (1, 158, 'INFERRED', 'PRINTABLE', 158);
INSERT INTO character_code (layer_id, code, evidence, kind, screen_code) VALUES (1, 159, 'INFERRED', 'PRINTABLE', 159);
INSERT INTO character_code (layer_id, code, evidence, kind, screen_code) VALUES (1, 160, 'INFERRED', 'PRINTABLE', 160);
INSERT INTO character_code (layer_id, code, evidence, kind, screen_code) VALUES (1, 161, 'INFERRED', 'PRINTABLE', 161);
INSERT INTO character_code (layer_id, code, evidence, kind, screen_code) VALUES (1, 162, 'INFERRED', 'PRINTABLE', 162);
INSERT INTO character_code (layer_id, code, evidence, kind, screen_code) VALUES (1, 163, 'INFERRED', 'PRINTABLE', 163);
INSERT INTO character_code (layer_id, code, evidence, kind, screen_code) VALUES (1, 164, 'INFERRED', 'PRINTABLE', 164);
INSERT INTO character_code (layer_id, code, evidence, kind, screen_code) VALUES (1, 165, 'INFERRED', 'PRINTABLE', 165);
INSERT INTO character_code (layer_id, code, evidence, kind, screen_code) VALUES (1, 166, 'INFERRED', 'PRINTABLE', 166);
INSERT INTO character_code (layer_id, code, evidence, kind, screen_code) VALUES (1, 167, 'INFERRED', 'PRINTABLE', 167);
INSERT INTO character_code (layer_id, code, evidence, kind, screen_code) VALUES (1, 168, 'INFERRED', 'PRINTABLE', 168);
INSERT INTO character_code (layer_id, code, evidence, kind, screen_code) VALUES (1, 169, 'INFERRED', 'PRINTABLE', 169);
INSERT INTO character_code (layer_id, code, evidence, kind, screen_code) VALUES (1, 170, 'INFERRED', 'PRINTABLE', 170);
INSERT INTO character_code (layer_id, code, evidence, kind, screen_code) VALUES (1, 171, 'INFERRED', 'PRINTABLE', 171);
INSERT INTO character_code (layer_id, code, evidence, kind, screen_code) VALUES (1, 172, 'INFERRED', 'PRINTABLE', 172);
INSERT INTO character_code (layer_id, code, evidence, kind, screen_code) VALUES (1, 173, 'INFERRED', 'PRINTABLE', 173);
INSERT INTO character_code (layer_id, code, evidence, kind, screen_code) VALUES (1, 174, 'INFERRED', 'PRINTABLE', 174);
INSERT INTO character_code (layer_id, code, evidence, kind, screen_code) VALUES (1, 175, 'INFERRED', 'PRINTABLE', 175);
INSERT INTO character_code (layer_id, code, evidence, kind, screen_code) VALUES (1, 176, 'INFERRED', 'PRINTABLE', 176);
INSERT INTO character_code (layer_id, code, evidence, kind, screen_code) VALUES (1, 177, 'INFERRED', 'PRINTABLE', 177);
INSERT INTO character_code (layer_id, code, evidence, kind, screen_code) VALUES (1, 178, 'INFERRED', 'PRINTABLE', 178);
INSERT INTO character_code (layer_id, code, evidence, kind, screen_code) VALUES (1, 179, 'INFERRED', 'PRINTABLE', 179);
INSERT INTO character_code (layer_id, code, evidence, kind, screen_code) VALUES (1, 180, 'INFERRED', 'PRINTABLE', 180);
INSERT INTO character_code (layer_id, code, evidence, kind, screen_code) VALUES (1, 181, 'INFERRED', 'PRINTABLE', 181);
INSERT INTO character_code (layer_id, code, evidence, kind, screen_code) VALUES (1, 182, 'INFERRED', 'PRINTABLE', 182);
INSERT INTO character_code (layer_id, code, evidence, kind, screen_code) VALUES (1, 183, 'INFERRED', 'PRINTABLE', 183);
INSERT INTO character_code (layer_id, code, evidence, kind, screen_code) VALUES (1, 184, 'INFERRED', 'PRINTABLE', 184);
INSERT INTO character_code (layer_id, code, evidence, kind, screen_code) VALUES (1, 185, 'INFERRED', 'PRINTABLE', 185);
INSERT INTO character_code (layer_id, code, evidence, kind, screen_code) VALUES (1, 186, 'INFERRED', 'PRINTABLE', 186);
INSERT INTO character_code (layer_id, code, evidence, kind, screen_code) VALUES (1, 187, 'INFERRED', 'PRINTABLE', 187);
INSERT INTO character_code (layer_id, code, evidence, kind, screen_code) VALUES (1, 188, 'INFERRED', 'PRINTABLE', 188);
INSERT INTO character_code (layer_id, code, evidence, kind, screen_code) VALUES (1, 189, 'INFERRED', 'PRINTABLE', 189);
INSERT INTO character_code (layer_id, code, evidence, kind, screen_code) VALUES (1, 190, 'INFERRED', 'PRINTABLE', 190);
INSERT INTO character_code (layer_id, code, evidence, kind, screen_code) VALUES (1, 191, 'INFERRED', 'PRINTABLE', 191);
INSERT INTO character_code (layer_id, code, evidence, kind, unused_behaviour, screen_code) VALUES (1, 192, 'INFERRED', 'UNUSED', 'DEFAULT_GLYPH', 15);
INSERT INTO character_code (layer_id, code, evidence, kind, unused_behaviour, screen_code) VALUES (1, 193, 'INFERRED', 'UNUSED', 'DEFAULT_GLYPH', 15);
INSERT INTO character_code (layer_id, code, evidence, kind, unused_behaviour, screen_code) VALUES (1, 194, 'INFERRED', 'UNUSED', 'DEFAULT_GLYPH', 15);
INSERT INTO character_code (layer_id, code, evidence, kind, unused_behaviour, screen_code) VALUES (1, 195, 'INFERRED', 'UNUSED', 'DEFAULT_GLYPH', 15);
INSERT INTO character_code (layer_id, code, evidence, kind, unused_behaviour, screen_code) VALUES (1, 196, 'INFERRED', 'UNUSED', 'DEFAULT_GLYPH', 15);
INSERT INTO character_code (layer_id, code, evidence, kind, unused_behaviour, screen_code) VALUES (1, 197, 'INFERRED', 'UNUSED', 'DEFAULT_GLYPH', 15);
INSERT INTO character_code (layer_id, code, evidence, kind, unused_behaviour, screen_code) VALUES (1, 198, 'INFERRED', 'UNUSED', 'DEFAULT_GLYPH', 15);
INSERT INTO character_code (layer_id, code, evidence, kind, unused_behaviour, screen_code) VALUES (1, 199, 'INFERRED', 'UNUSED', 'DEFAULT_GLYPH', 15);
INSERT INTO character_code (layer_id, code, evidence, kind, unused_behaviour, screen_code) VALUES (1, 200, 'INFERRED', 'UNUSED', 'DEFAULT_GLYPH', 15);
INSERT INTO character_code (layer_id, code, evidence, kind, unused_behaviour, screen_code) VALUES (1, 201, 'INFERRED', 'UNUSED', 'DEFAULT_GLYPH', 15);
INSERT INTO character_code (layer_id, code, evidence, kind, unused_behaviour, screen_code) VALUES (1, 202, 'INFERRED', 'UNUSED', 'DEFAULT_GLYPH', 15);
INSERT INTO character_code (layer_id, code, evidence, kind, unused_behaviour, screen_code) VALUES (1, 203, 'INFERRED', 'UNUSED', 'DEFAULT_GLYPH', 15);
INSERT INTO character_code (layer_id, code, evidence, kind, unused_behaviour, screen_code) VALUES (1, 204, 'INFERRED', 'UNUSED', 'DEFAULT_GLYPH', 15);
INSERT INTO character_code (layer_id, code, evidence, kind, unused_behaviour, screen_code) VALUES (1, 205, 'INFERRED', 'UNUSED', 'DEFAULT_GLYPH', 15);
INSERT INTO character_code (layer_id, code, evidence, kind, unused_behaviour, screen_code) VALUES (1, 206, 'INFERRED', 'UNUSED', 'DEFAULT_GLYPH', 15);
INSERT INTO character_code (layer_id, code, evidence, kind, unused_behaviour, screen_code) VALUES (1, 207, 'INFERRED', 'UNUSED', 'DEFAULT_GLYPH', 15);
INSERT INTO character_code (layer_id, code, evidence, kind, unused_behaviour, screen_code) VALUES (1, 208, 'INFERRED', 'UNUSED', 'DEFAULT_GLYPH', 15);
INSERT INTO character_code (layer_id, code, evidence, kind, unused_behaviour, screen_code) VALUES (1, 209, 'INFERRED', 'UNUSED', 'DEFAULT_GLYPH', 15);
INSERT INTO character_code (layer_id, code, evidence, kind, unused_behaviour, screen_code) VALUES (1, 210, 'INFERRED', 'UNUSED', 'DEFAULT_GLYPH', 15);
INSERT INTO character_code (layer_id, code, evidence, kind, unused_behaviour, screen_code) VALUES (1, 211, 'INFERRED', 'UNUSED', 'DEFAULT_GLYPH', 15);
INSERT INTO character_code (layer_id, code, evidence, kind, screen_code, notes) VALUES (1, 212, 'INFERRED', 'PRINTABLE', 1, 'Printable quote: cannot be typed from the keyboard, but can be put in string variables.');
INSERT INTO character_code (layer_id, code, evidence, kind, is_token, keyword_id) VALUES (1, 213, 'INFERRED', 'PRINTABLE', 1, 2);
INSERT INTO character_code (layer_id, code, evidence, kind, is_token, keyword_id) VALUES (1, 214, 'INFERRED', 'PRINTABLE', 1, 3);
INSERT INTO character_code (layer_id, code, evidence, kind, is_token, keyword_id) VALUES (1, 215, 'INFERRED', 'PRINTABLE', 1, 4);
INSERT INTO character_code (layer_id, code, evidence, kind, is_token, keyword_id) VALUES (1, 216, 'INFERRED', 'PRINTABLE', 1, 5);
INSERT INTO character_code (layer_id, code, evidence, kind, is_token, keyword_id) VALUES (1, 217, 'INFERRED', 'PRINTABLE', 1, 6);
INSERT INTO character_code (layer_id, code, evidence, kind, is_token, keyword_id) VALUES (1, 218, 'INFERRED', 'PRINTABLE', 1, 7);
INSERT INTO character_code (layer_id, code, evidence, kind, is_token, keyword_id) VALUES (1, 219, 'INFERRED', 'PRINTABLE', 1, 8);
INSERT INTO character_code (layer_id, code, evidence, kind, is_token, keyword_id) VALUES (1, 220, 'INFERRED', 'PRINTABLE', 1, 9);
INSERT INTO character_code (layer_id, code, evidence, kind, is_token, keyword_id) VALUES (1, 221, 'INFERRED', 'PRINTABLE', 1, 10);
INSERT INTO character_code (layer_id, code, evidence, kind, is_token, keyword_id) VALUES (1, 222, 'INFERRED', 'PRINTABLE', 1, 11);
INSERT INTO character_code (layer_id, code, evidence, kind, is_token, keyword_id) VALUES (1, 223, 'INFERRED', 'PRINTABLE', 1, 12);
INSERT INTO character_code (layer_id, code, evidence, kind, is_token, keyword_id) VALUES (1, 224, 'INFERRED', 'PRINTABLE', 1, 13);
INSERT INTO character_code (layer_id, code, evidence, kind, is_token, keyword_id) VALUES (1, 225, 'INFERRED', 'PRINTABLE', 1, 14);
INSERT INTO character_code (layer_id, code, evidence, kind, is_token, keyword_id) VALUES (1, 226, 'INFERRED', 'PRINTABLE', 1, 15);
INSERT INTO character_code (layer_id, code, evidence, kind, is_token, keyword_id) VALUES (1, 227, 'INFERRED', 'PRINTABLE', 1, 16);
INSERT INTO character_code (layer_id, code, evidence, kind, is_token, keyword_id) VALUES (1, 228, 'INFERRED', 'PRINTABLE', 1, 17);
INSERT INTO character_code (layer_id, code, evidence, kind, is_token, keyword_id) VALUES (1, 229, 'INFERRED', 'PRINTABLE', 1, 18);
INSERT INTO character_code (layer_id, code, evidence, kind, is_token, keyword_id) VALUES (1, 230, 'INFERRED', 'PRINTABLE', 1, 19);
INSERT INTO character_code (layer_id, code, evidence, kind, is_token, keyword_id) VALUES (1, 231, 'INFERRED', 'PRINTABLE', 1, 20);
INSERT INTO character_code (layer_id, code, evidence, kind, is_token, keyword_id) VALUES (1, 232, 'INFERRED', 'PRINTABLE', 1, 21);
INSERT INTO character_code (layer_id, code, evidence, kind, is_token, keyword_id) VALUES (1, 233, 'INFERRED', 'PRINTABLE', 1, 22);
INSERT INTO character_code (layer_id, code, evidence, kind, is_token, keyword_id) VALUES (1, 234, 'INFERRED', 'PRINTABLE', 1, 23);
INSERT INTO character_code (layer_id, code, evidence, kind, is_token, keyword_id) VALUES (1, 235, 'INFERRED', 'PRINTABLE', 1, 24);
INSERT INTO character_code (layer_id, code, evidence, kind, is_token, keyword_id) VALUES (1, 236, 'INFERRED', 'PRINTABLE', 1, 25);
INSERT INTO character_code (layer_id, code, evidence, kind, is_token, keyword_id) VALUES (1, 237, 'INFERRED', 'PRINTABLE', 1, 26);
INSERT INTO character_code (layer_id, code, evidence, kind, is_token, keyword_id) VALUES (1, 238, 'INFERRED', 'PRINTABLE', 1, 27);
INSERT INTO character_code (layer_id, code, evidence, kind, is_token, keyword_id) VALUES (1, 239, 'INFERRED', 'PRINTABLE', 1, 28);
INSERT INTO character_code (layer_id, code, evidence, kind, is_token, keyword_id) VALUES (1, 240, 'INFERRED', 'PRINTABLE', 1, 29);
INSERT INTO character_code (layer_id, code, evidence, kind, unused_behaviour, screen_code) VALUES (1, 241, 'INFERRED', 'UNUSED', 'DEFAULT_GLYPH', 15);
INSERT INTO character_code (layer_id, code, evidence, kind, unused_behaviour, screen_code) VALUES (1, 242, 'INFERRED', 'UNUSED', 'DEFAULT_GLYPH', 15);
INSERT INTO character_code (layer_id, code, evidence, kind, is_token, keyword_id) VALUES (1, 243, 'INFERRED', 'PRINTABLE', 1, 30);
INSERT INTO character_code (layer_id, code, evidence, kind, is_token, keyword_id) VALUES (1, 244, 'INFERRED', 'PRINTABLE', 1, 31);
INSERT INTO character_code (layer_id, code, evidence, kind, unused_behaviour, screen_code) VALUES (1, 245, 'INFERRED', 'UNUSED', 'DEFAULT_GLYPH', 15);
INSERT INTO character_code (layer_id, code, evidence, kind, is_token, keyword_id) VALUES (1, 246, 'INFERRED', 'PRINTABLE', 1, 32);
INSERT INTO character_code (layer_id, code, evidence, kind, is_token, keyword_id) VALUES (1, 247, 'INFERRED', 'PRINTABLE', 1, 33);
INSERT INTO character_code (layer_id, code, evidence, kind, is_token, keyword_id) VALUES (1, 248, 'INFERRED', 'PRINTABLE', 1, 34);
INSERT INTO character_code (layer_id, code, evidence, kind, is_token, keyword_id) VALUES (1, 249, 'INFERRED', 'PRINTABLE', 1, 35);
INSERT INTO character_code (layer_id, code, evidence, kind, is_token, keyword_id) VALUES (1, 250, 'INFERRED', 'PRINTABLE', 1, 36);
INSERT INTO character_code (layer_id, code, evidence, kind, is_token, keyword_id) VALUES (1, 251, 'INFERRED', 'PRINTABLE', 1, 37);
INSERT INTO character_code (layer_id, code, evidence, kind, is_token, keyword_id) VALUES (1, 252, 'INFERRED', 'PRINTABLE', 1, 38);
INSERT INTO character_code (layer_id, code, evidence, kind, is_token, keyword_id) VALUES (1, 253, 'INFERRED', 'PRINTABLE', 1, 39);
INSERT INTO character_code (layer_id, code, evidence, kind, is_token, keyword_id) VALUES (1, 254, 'INFERRED', 'PRINTABLE', 1, 40);
INSERT INTO character_code (layer_id, code, evidence, kind, unused_behaviour, screen_code) VALUES (1, 255, 'INFERRED', 'UNUSED', 'DEFAULT_GLYPH', 15);
INSERT INTO key_position_evidence (machine_id, evidence, notes) VALUES (1, 'PHOTO', 'Photograph of the keyboard; positions measured on the picture (left edge of each keycap, one key = 107 pixels), in quarter-unit steps: the second row starts 0.5 key from the left, the third 0.75, the SHIFT row 0.25.');
INSERT INTO fact_source (id, table_name, row_id, row_key, source_id, page, location) VALUES (40001, 'key_position_evidence', NULL, '1', 4, NULL, NULL);
INSERT INTO key_code (layer_id, machine_id, operation, evidence, key, modifier, code, keyword_id, hw_x, hw_y, is_modifier, decoded_by, notes, layout_x, layout_y, is_keycap) VALUES (1, 1, 'ADD', 'INFERRED', 'SHIFT', NULL, NULL, NULL, 0, 0, 1, 'ROM', 'Bit 0 of the first half-row (port $FEFE). The routine folds it into the result: it selects the second half of the key table. [2] @ $013F; @ $006C', 0.25, 3, 1);
INSERT INTO key_code (layer_id, machine_id, operation, evidence, key, hw_x, hw_y, is_modifier, decoded_by, modifier, plane_state, code, keyword_id, notes, layout_x, layout_y, is_keycap) VALUES (1, 1, 'ADD', 'INFERRED', 'Z', 1, 0, 0, 'ROM', NULL, 'L_MODE', 63, NULL, NULL, 1.25, 3, 1);
INSERT INTO key_code (layer_id, machine_id, operation, evidence, key, hw_x, hw_y, is_modifier, decoded_by, modifier, plane_state, code, keyword_id, notes, layout_x, layout_y, is_keycap) VALUES (1, 1, 'ADD', 'INFERRED', 'Z', 1, 0, 0, 'ROM', NULL, 'K_MODE', 255, NULL, NULL, 1.25, 3, 0);
INSERT INTO key_code (layer_id, machine_id, operation, evidence, key, hw_x, hw_y, is_modifier, decoded_by, modifier, code, keyword_id, notes, layout_x, layout_y, is_keycap) VALUES (1, 1, 'ADD', 'INFERRED', 'Z', 1, 0, 0, 'ROM', 'SHIFT', 14, NULL, NULL, 1.25, 3, 0);
INSERT INTO key_code (layer_id, machine_id, operation, evidence, key, hw_x, hw_y, is_modifier, decoded_by, modifier, plane_state, code, keyword_id, notes, layout_x, layout_y, is_keycap) VALUES (1, 1, 'ADD', 'INFERRED', 'X', 2, 0, 0, 'ROM', NULL, 'L_MODE', 61, NULL, NULL, 2.25, 3, 1);
INSERT INTO key_code (layer_id, machine_id, operation, evidence, key, hw_x, hw_y, is_modifier, decoded_by, modifier, plane_state, code, keyword_id, notes, layout_x, layout_y, is_keycap) VALUES (1, 1, 'ADD', 'INFERRED', 'X', 2, 0, 0, 'ROM', NULL, 'K_MODE', 253, 39, NULL, 2.25, 3, 0);
INSERT INTO key_code (layer_id, machine_id, operation, evidence, key, hw_x, hw_y, is_modifier, decoded_by, modifier, code, keyword_id, notes, layout_x, layout_y, is_keycap) VALUES (1, 1, 'ADD', 'INFERRED', 'X', 2, 0, 0, 'ROM', 'SHIFT', 215, 4, NULL, 2.25, 3, 0);
INSERT INTO key_code (layer_id, machine_id, operation, evidence, key, hw_x, hw_y, is_modifier, decoded_by, modifier, plane_state, code, keyword_id, notes, layout_x, layout_y, is_keycap) VALUES (1, 1, 'ADD', 'INFERRED', 'C', 3, 0, 0, 'ROM', NULL, 'L_MODE', 40, NULL, NULL, 3.25, 3, 1);
INSERT INTO key_code (layer_id, machine_id, operation, evidence, key, hw_x, hw_y, is_modifier, decoded_by, modifier, plane_state, code, keyword_id, notes, layout_x, layout_y, is_keycap) VALUES (1, 1, 'ADD', 'INFERRED', 'C', 3, 0, 0, 'ROM', NULL, 'K_MODE', 232, 21, NULL, 3.25, 3, 0);
INSERT INTO key_code (layer_id, machine_id, operation, evidence, key, hw_x, hw_y, is_modifier, decoded_by, modifier, code, keyword_id, notes, layout_x, layout_y, is_keycap) VALUES (1, 1, 'ADD', 'INFERRED', 'C', 3, 0, 0, 'ROM', 'SHIFT', 15, NULL, NULL, 3.25, 3, 0);
INSERT INTO key_code (layer_id, machine_id, operation, evidence, key, hw_x, hw_y, is_modifier, decoded_by, modifier, plane_state, code, keyword_id, notes, layout_x, layout_y, is_keycap) VALUES (1, 1, 'ADD', 'INFERRED', 'V', 4, 0, 0, 'ROM', NULL, 'L_MODE', 59, NULL, NULL, 4.25, 3, 1);
INSERT INTO key_code (layer_id, machine_id, operation, evidence, key, hw_x, hw_y, is_modifier, decoded_by, modifier, plane_state, code, keyword_id, notes, layout_x, layout_y, is_keycap) VALUES (1, 1, 'ADD', 'INFERRED', 'V', 4, 0, 0, 'ROM', NULL, 'K_MODE', 251, 37, NULL, 4.25, 3, 0);
INSERT INTO key_code (layer_id, machine_id, operation, evidence, key, hw_x, hw_y, is_modifier, decoded_by, modifier, code, keyword_id, notes, layout_x, layout_y, is_keycap) VALUES (1, 1, 'ADD', 'INFERRED', 'V', 4, 0, 0, 'ROM', 'SHIFT', 223, 12, NULL, 4.25, 3, 0);
INSERT INTO key_code (layer_id, machine_id, operation, evidence, key, hw_x, hw_y, is_modifier, decoded_by, modifier, plane_state, code, keyword_id, notes, layout_x, layout_y, is_keycap) VALUES (1, 1, 'ADD', 'INFERRED', 'A', 0, 1, 0, 'ROM', NULL, 'L_MODE', 38, NULL, NULL, 0.75, 2, 1);
INSERT INTO key_code (layer_id, machine_id, operation, evidence, key, hw_x, hw_y, is_modifier, decoded_by, modifier, plane_state, code, keyword_id, notes, layout_x, layout_y, is_keycap) VALUES (1, 1, 'ADD', 'INFERRED', 'A', 0, 1, 0, 'ROM', NULL, 'K_MODE', 230, 19, NULL, 0.75, 2, 0);
INSERT INTO key_code (layer_id, machine_id, operation, evidence, key, hw_x, hw_y, is_modifier, decoded_by, modifier, code, keyword_id, notes, layout_x, layout_y, is_keycap) VALUES (1, 1, 'ADD', 'INFERRED', 'A', 0, 1, 0, 'ROM', 'SHIFT', 9, NULL, 'Graphic character.', 0.75, 2, 0);
INSERT INTO key_code (layer_id, machine_id, operation, evidence, key, hw_x, hw_y, is_modifier, decoded_by, modifier, plane_state, code, keyword_id, notes, layout_x, layout_y, is_keycap) VALUES (1, 1, 'ADD', 'INFERRED', 'S', 1, 1, 0, 'ROM', NULL, 'L_MODE', 56, NULL, NULL, 1.75, 2, 1);
INSERT INTO key_code (layer_id, machine_id, operation, evidence, key, hw_x, hw_y, is_modifier, decoded_by, modifier, plane_state, code, keyword_id, notes, layout_x, layout_y, is_keycap) VALUES (1, 1, 'ADD', 'INFERRED', 'S', 1, 1, 0, 'ROM', NULL, 'K_MODE', 248, 34, NULL, 1.75, 2, 0);
INSERT INTO key_code (layer_id, machine_id, operation, evidence, key, hw_x, hw_y, is_modifier, decoded_by, modifier, code, keyword_id, notes, layout_x, layout_y, is_keycap) VALUES (1, 1, 'ADD', 'INFERRED', 'S', 1, 1, 0, 'ROM', 'SHIFT', 8, NULL, 'Graphic character.', 1.75, 2, 0);
INSERT INTO key_code (layer_id, machine_id, operation, evidence, key, hw_x, hw_y, is_modifier, decoded_by, modifier, plane_state, code, keyword_id, notes, layout_x, layout_y, is_keycap) VALUES (1, 1, 'ADD', 'INFERRED', 'D', 2, 1, 0, 'ROM', NULL, 'L_MODE', 41, NULL, NULL, 2.75, 2, 1);
INSERT INTO key_code (layer_id, machine_id, operation, evidence, key, hw_x, hw_y, is_modifier, decoded_by, modifier, plane_state, code, keyword_id, notes, layout_x, layout_y, is_keycap) VALUES (1, 1, 'ADD', 'INFERRED', 'D', 2, 1, 0, 'ROM', NULL, 'K_MODE', 233, 22, NULL, 2.75, 2, 0);
INSERT INTO key_code (layer_id, machine_id, operation, evidence, key, hw_x, hw_y, is_modifier, decoded_by, modifier, code, keyword_id, notes, layout_x, layout_y, is_keycap) VALUES (1, 1, 'ADD', 'INFERRED', 'D', 2, 1, 0, 'ROM', 'SHIFT', 6, NULL, 'Graphic character.', 2.75, 2, 0);
INSERT INTO key_code (layer_id, machine_id, operation, evidence, key, hw_x, hw_y, is_modifier, decoded_by, modifier, plane_state, code, keyword_id, notes, layout_x, layout_y, is_keycap) VALUES (1, 1, 'ADD', 'INFERRED', 'F', 3, 1, 0, 'ROM', NULL, 'L_MODE', 43, NULL, NULL, 3.75, 2, 1);
INSERT INTO key_code (layer_id, machine_id, operation, evidence, key, hw_x, hw_y, is_modifier, decoded_by, modifier, plane_state, code, keyword_id, notes, layout_x, layout_y, is_keycap) VALUES (1, 1, 'ADD', 'INFERRED', 'F', 3, 1, 0, 'ROM', NULL, 'K_MODE', 235, 24, NULL, 3.75, 2, 0);
INSERT INTO key_code (layer_id, machine_id, operation, evidence, key, hw_x, hw_y, is_modifier, decoded_by, modifier, code, keyword_id, notes, layout_x, layout_y, is_keycap) VALUES (1, 1, 'ADD', 'INFERRED', 'F', 3, 1, 0, 'ROM', 'SHIFT', 7, NULL, 'Graphic character.', 3.75, 2, 0);
INSERT INTO key_code (layer_id, machine_id, operation, evidence, key, hw_x, hw_y, is_modifier, decoded_by, modifier, plane_state, code, keyword_id, notes, layout_x, layout_y, is_keycap) VALUES (1, 1, 'ADD', 'INFERRED', 'G', 4, 1, 0, 'ROM', NULL, 'L_MODE', 44, NULL, NULL, 4.75, 2, 1);
INSERT INTO key_code (layer_id, machine_id, operation, evidence, key, hw_x, hw_y, is_modifier, decoded_by, modifier, plane_state, code, keyword_id, notes, layout_x, layout_y, is_keycap) VALUES (1, 1, 'ADD', 'INFERRED', 'G', 4, 1, 0, 'ROM', NULL, 'K_MODE', 236, 25, NULL, 4.75, 2, 0);
INSERT INTO key_code (layer_id, machine_id, operation, evidence, key, hw_x, hw_y, is_modifier, decoded_by, modifier, code, keyword_id, notes, layout_x, layout_y, is_keycap) VALUES (1, 1, 'ADD', 'INFERRED', 'G', 4, 1, 0, 'ROM', 'SHIFT', 11, NULL, 'Graphic character.', 4.75, 2, 0);
INSERT INTO key_code (layer_id, machine_id, operation, evidence, key, hw_x, hw_y, is_modifier, decoded_by, modifier, plane_state, code, keyword_id, notes, layout_x, layout_y, is_keycap) VALUES (1, 1, 'ADD', 'INFERRED', 'Q', 0, 2, 0, 'ROM', NULL, 'L_MODE', 54, NULL, NULL, 0.5, 1, 1);
INSERT INTO key_code (layer_id, machine_id, operation, evidence, key, hw_x, hw_y, is_modifier, decoded_by, modifier, plane_state, code, keyword_id, notes, layout_x, layout_y, is_keycap) VALUES (1, 1, 'ADD', 'INFERRED', 'Q', 0, 2, 0, 'ROM', NULL, 'K_MODE', 246, 32, NULL, 0.5, 1, 0);
INSERT INTO key_code (layer_id, machine_id, operation, evidence, key, hw_x, hw_y, is_modifier, decoded_by, modifier, code, keyword_id, notes, layout_x, layout_y, is_keycap) VALUES (1, 1, 'ADD', 'INFERRED', 'Q', 0, 2, 0, 'ROM', 'SHIFT', 2, NULL, 'Graphic character.', 0.5, 1, 0);
INSERT INTO key_code (layer_id, machine_id, operation, evidence, key, hw_x, hw_y, is_modifier, decoded_by, modifier, plane_state, code, keyword_id, notes, layout_x, layout_y, is_keycap) VALUES (1, 1, 'ADD', 'INFERRED', 'W', 1, 2, 0, 'ROM', NULL, 'L_MODE', 60, NULL, NULL, 1.5, 1, 1);
INSERT INTO key_code (layer_id, machine_id, operation, evidence, key, hw_x, hw_y, is_modifier, decoded_by, modifier, plane_state, code, keyword_id, notes, layout_x, layout_y, is_keycap) VALUES (1, 1, 'ADD', 'INFERRED', 'W', 1, 2, 0, 'ROM', NULL, 'K_MODE', 252, 38, NULL, 1.5, 1, 0);
INSERT INTO key_code (layer_id, machine_id, operation, evidence, key, hw_x, hw_y, is_modifier, decoded_by, modifier, code, keyword_id, notes, layout_x, layout_y, is_keycap) VALUES (1, 1, 'ADD', 'INFERRED', 'W', 1, 2, 0, 'ROM', 'SHIFT', 3, NULL, 'Graphic character.', 1.5, 1, 0);
INSERT INTO key_code (layer_id, machine_id, operation, evidence, key, hw_x, hw_y, is_modifier, decoded_by, modifier, plane_state, code, keyword_id, notes, layout_x, layout_y, is_keycap) VALUES (1, 1, 'ADD', 'INFERRED', 'E', 2, 2, 0, 'ROM', NULL, 'L_MODE', 42, NULL, NULL, 2.5, 1, 1);
INSERT INTO key_code (layer_id, machine_id, operation, evidence, key, hw_x, hw_y, is_modifier, decoded_by, modifier, plane_state, code, keyword_id, notes, layout_x, layout_y, is_keycap) VALUES (1, 1, 'ADD', 'INFERRED', 'E', 2, 2, 0, 'ROM', NULL, 'K_MODE', 234, 23, NULL, 2.5, 1, 0);
INSERT INTO key_code (layer_id, machine_id, operation, evidence, key, hw_x, hw_y, is_modifier, decoded_by, modifier, code, keyword_id, notes, layout_x, layout_y, is_keycap) VALUES (1, 1, 'ADD', 'INFERRED', 'E', 2, 2, 0, 'ROM', 'SHIFT', 4, NULL, 'Graphic character.', 2.5, 1, 0);
INSERT INTO key_code (layer_id, machine_id, operation, evidence, key, hw_x, hw_y, is_modifier, decoded_by, modifier, plane_state, code, keyword_id, notes, layout_x, layout_y, is_keycap) VALUES (1, 1, 'ADD', 'INFERRED', 'R', 3, 2, 0, 'ROM', NULL, 'L_MODE', 55, NULL, NULL, 3.5, 1, 1);
INSERT INTO key_code (layer_id, machine_id, operation, evidence, key, hw_x, hw_y, is_modifier, decoded_by, modifier, plane_state, code, keyword_id, notes, layout_x, layout_y, is_keycap) VALUES (1, 1, 'ADD', 'INFERRED', 'R', 3, 2, 0, 'ROM', NULL, 'K_MODE', 247, 33, NULL, 3.5, 1, 0);
INSERT INTO key_code (layer_id, machine_id, operation, evidence, key, hw_x, hw_y, is_modifier, decoded_by, modifier, code, keyword_id, notes, layout_x, layout_y, is_keycap) VALUES (1, 1, 'ADD', 'INFERRED', 'R', 3, 2, 0, 'ROM', 'SHIFT', 5, NULL, 'Graphic character.', 3.5, 1, 0);
INSERT INTO key_code (layer_id, machine_id, operation, evidence, key, hw_x, hw_y, is_modifier, decoded_by, modifier, plane_state, code, keyword_id, notes, layout_x, layout_y, is_keycap) VALUES (1, 1, 'ADD', 'INFERRED', 'T', 4, 2, 0, 'ROM', NULL, 'L_MODE', 57, NULL, NULL, 4.5, 1, 1);
INSERT INTO key_code (layer_id, machine_id, operation, evidence, key, hw_x, hw_y, is_modifier, decoded_by, modifier, plane_state, code, keyword_id, notes, layout_x, layout_y, is_keycap) VALUES (1, 1, 'ADD', 'INFERRED', 'T', 4, 2, 0, 'ROM', NULL, 'K_MODE', 249, 35, NULL, 4.5, 1, 0);
INSERT INTO key_code (layer_id, machine_id, operation, evidence, key, hw_x, hw_y, is_modifier, decoded_by, modifier, code, keyword_id, notes, layout_x, layout_y, is_keycap) VALUES (1, 1, 'ADD', 'INFERRED', 'T', 4, 2, 0, 'ROM', 'SHIFT', 10, NULL, 'Graphic character.', 4.5, 1, 0);
INSERT INTO key_code (layer_id, machine_id, operation, evidence, key, hw_x, hw_y, is_modifier, decoded_by, modifier, code, keyword_id, notes, layout_x, layout_y, is_keycap) VALUES (1, 1, 'ADD', 'INFERRED', '1', 0, 3, 0, 'ROM', NULL, 29, NULL, NULL, 0, 0, 1);
INSERT INTO key_code (layer_id, machine_id, operation, evidence, key, hw_x, hw_y, is_modifier, decoded_by, modifier, code, keyword_id, notes, layout_x, layout_y, is_keycap) VALUES (1, 1, 'ADD', 'INFERRED', '1', 0, 3, 0, 'ROM', 'SHIFT', 219, 8, NULL, 0, 0, 0);
INSERT INTO key_code (layer_id, machine_id, operation, evidence, key, hw_x, hw_y, is_modifier, decoded_by, modifier, code, keyword_id, notes, layout_x, layout_y, is_keycap) VALUES (1, 1, 'ADD', 'INFERRED', '2', 1, 3, 0, 'ROM', NULL, 30, NULL, NULL, 1, 0, 1);
INSERT INTO key_code (layer_id, machine_id, operation, evidence, key, hw_x, hw_y, is_modifier, decoded_by, modifier, code, keyword_id, notes, layout_x, layout_y, is_keycap) VALUES (1, 1, 'ADD', 'INFERRED', '2', 1, 3, 0, 'ROM', 'SHIFT', 224, 13, NULL, 1, 0, 0);
INSERT INTO key_code (layer_id, machine_id, operation, evidence, key, hw_x, hw_y, is_modifier, decoded_by, modifier, code, keyword_id, notes, layout_x, layout_y, is_keycap) VALUES (1, 1, 'ADD', 'INFERRED', '3', 2, 3, 0, 'ROM', NULL, 31, NULL, NULL, 2, 0, 1);
INSERT INTO key_code (layer_id, machine_id, operation, evidence, key, hw_x, hw_y, is_modifier, decoded_by, modifier, code, keyword_id, notes, layout_x, layout_y, is_keycap) VALUES (1, 1, 'ADD', 'INFERRED', '3', 2, 3, 0, 'ROM', 'SHIFT', 213, 2, NULL, 2, 0, 0);
INSERT INTO key_code (layer_id, machine_id, operation, evidence, key, hw_x, hw_y, is_modifier, decoded_by, modifier, code, keyword_id, notes, layout_x, layout_y, is_keycap) VALUES (1, 1, 'ADD', 'INFERRED', '4', 3, 3, 0, 'ROM', NULL, 32, NULL, NULL, 3, 0, 1);
INSERT INTO key_code (layer_id, machine_id, operation, evidence, key, hw_x, hw_y, is_modifier, decoded_by, modifier, code, keyword_id, notes, layout_x, layout_y, is_keycap) VALUES (1, 1, 'ADD', 'INFERRED', '4', 3, 3, 0, 'ROM', 'SHIFT', 214, 3, NULL, 3, 0, 0);
INSERT INTO key_code (layer_id, machine_id, operation, evidence, key, hw_x, hw_y, is_modifier, decoded_by, modifier, code, keyword_id, notes, layout_x, layout_y, is_keycap) VALUES (1, 1, 'ADD', 'INFERRED', '5', 4, 3, 0, 'ROM', NULL, 33, NULL, NULL, 4, 0, 1);
INSERT INTO key_code (layer_id, machine_id, operation, evidence, key, hw_x, hw_y, is_modifier, decoded_by, modifier, code, keyword_id, notes, layout_x, layout_y, is_keycap) VALUES (1, 1, 'ADD', 'INFERRED', '5', 4, 3, 0, 'ROM', 'SHIFT', 114, NULL, 'Editing key: cursor left.', 4, 0, 0);
INSERT INTO key_code (layer_id, machine_id, operation, evidence, key, hw_x, hw_y, is_modifier, decoded_by, modifier, code, keyword_id, notes, layout_x, layout_y, is_keycap) VALUES (1, 1, 'ADD', 'INFERRED', '0', 0, 4, 0, 'ROM', NULL, 28, NULL, NULL, 9, 0, 1);
INSERT INTO key_code (layer_id, machine_id, operation, evidence, key, hw_x, hw_y, is_modifier, decoded_by, modifier, code, keyword_id, notes, layout_x, layout_y, is_keycap) VALUES (1, 1, 'ADD', 'INFERRED', '0', 0, 4, 0, 'ROM', 'SHIFT', 119, NULL, 'Editing key: rubout.', 9, 0, 0);
INSERT INTO key_code (layer_id, machine_id, operation, evidence, key, hw_x, hw_y, is_modifier, decoded_by, modifier, code, keyword_id, notes, layout_x, layout_y, is_keycap) VALUES (1, 1, 'ADD', 'INFERRED', '9', 1, 4, 0, 'ROM', NULL, 37, NULL, NULL, 8, 0, 1);
INSERT INTO key_code (layer_id, machine_id, operation, evidence, key, hw_x, hw_y, is_modifier, decoded_by, modifier, code, keyword_id, notes, layout_x, layout_y, is_keycap) VALUES (1, 1, 'ADD', 'INFERRED', '9', 1, 4, 0, 'ROM', 'SHIFT', 116, NULL, 'Editing key: home.', 8, 0, 0);
INSERT INTO key_code (layer_id, machine_id, operation, evidence, key, hw_x, hw_y, is_modifier, decoded_by, modifier, code, keyword_id, notes, layout_x, layout_y, is_keycap) VALUES (1, 1, 'ADD', 'INFERRED', '8', 2, 4, 0, 'ROM', NULL, 36, NULL, NULL, 7, 0, 1);
INSERT INTO key_code (layer_id, machine_id, operation, evidence, key, hw_x, hw_y, is_modifier, decoded_by, modifier, code, keyword_id, notes, layout_x, layout_y, is_keycap) VALUES (1, 1, 'ADD', 'INFERRED', '8', 2, 4, 0, 'ROM', 'SHIFT', 115, NULL, 'Editing key: cursor right.', 7, 0, 0);
INSERT INTO key_code (layer_id, machine_id, operation, evidence, key, hw_x, hw_y, is_modifier, decoded_by, modifier, code, keyword_id, notes, layout_x, layout_y, is_keycap) VALUES (1, 1, 'ADD', 'INFERRED', '7', 3, 4, 0, 'ROM', NULL, 35, NULL, NULL, 6, 0, 1);
INSERT INTO key_code (layer_id, machine_id, operation, evidence, key, hw_x, hw_y, is_modifier, decoded_by, modifier, code, keyword_id, notes, layout_x, layout_y, is_keycap) VALUES (1, 1, 'ADD', 'INFERRED', '7', 3, 4, 0, 'ROM', 'SHIFT', 112, NULL, 'Editing key: cursor up.', 6, 0, 0);
INSERT INTO key_code (layer_id, machine_id, operation, evidence, key, hw_x, hw_y, is_modifier, decoded_by, modifier, code, keyword_id, notes, layout_x, layout_y, is_keycap) VALUES (1, 1, 'ADD', 'INFERRED', '6', 4, 4, 0, 'ROM', NULL, 34, NULL, NULL, 5, 0, 1);
INSERT INTO key_code (layer_id, machine_id, operation, evidence, key, hw_x, hw_y, is_modifier, decoded_by, modifier, code, keyword_id, notes, layout_x, layout_y, is_keycap) VALUES (1, 1, 'ADD', 'INFERRED', '6', 4, 4, 0, 'ROM', 'SHIFT', 113, NULL, 'Editing key: cursor down.', 5, 0, 0);
INSERT INTO key_code (layer_id, machine_id, operation, evidence, key, hw_x, hw_y, is_modifier, decoded_by, modifier, plane_state, code, keyword_id, notes, layout_x, layout_y, is_keycap) VALUES (1, 1, 'ADD', 'INFERRED', 'P', 0, 5, 0, 'ROM', NULL, 'L_MODE', 53, NULL, NULL, 9.5, 1, 1);
INSERT INTO key_code (layer_id, machine_id, operation, evidence, key, hw_x, hw_y, is_modifier, decoded_by, modifier, plane_state, code, keyword_id, notes, layout_x, layout_y, is_keycap) VALUES (1, 1, 'ADD', 'INFERRED', 'P', 0, 5, 0, 'ROM', NULL, 'K_MODE', 245, NULL, NULL, 9.5, 1, 0);
INSERT INTO key_code (layer_id, machine_id, operation, evidence, key, hw_x, hw_y, is_modifier, decoded_by, modifier, code, keyword_id, notes, layout_x, layout_y, is_keycap) VALUES (1, 1, 'ADD', 'INFERRED', 'P', 0, 5, 0, 'ROM', 'SHIFT', 222, 11, NULL, 9.5, 1, 0);
INSERT INTO key_code (layer_id, machine_id, operation, evidence, key, hw_x, hw_y, is_modifier, decoded_by, modifier, plane_state, code, keyword_id, notes, layout_x, layout_y, is_keycap) VALUES (1, 1, 'ADD', 'INFERRED', 'O', 1, 5, 0, 'ROM', NULL, 'L_MODE', 52, NULL, NULL, 8.5, 1, 1);
INSERT INTO key_code (layer_id, machine_id, operation, evidence, key, hw_x, hw_y, is_modifier, decoded_by, modifier, plane_state, code, keyword_id, notes, layout_x, layout_y, is_keycap) VALUES (1, 1, 'ADD', 'INFERRED', 'O', 1, 5, 0, 'ROM', NULL, 'K_MODE', 244, 31, NULL, 8.5, 1, 0);
INSERT INTO key_code (layer_id, machine_id, operation, evidence, key, hw_x, hw_y, is_modifier, decoded_by, modifier, code, keyword_id, notes, layout_x, layout_y, is_keycap) VALUES (1, 1, 'ADD', 'INFERRED', 'O', 1, 5, 0, 'ROM', 'SHIFT', 217, 6, NULL, 8.5, 1, 0);
INSERT INTO key_code (layer_id, machine_id, operation, evidence, key, hw_x, hw_y, is_modifier, decoded_by, modifier, plane_state, code, keyword_id, notes, layout_x, layout_y, is_keycap) VALUES (1, 1, 'ADD', 'INFERRED', 'I', 2, 5, 0, 'ROM', NULL, 'L_MODE', 46, NULL, NULL, 7.5, 1, 1);
INSERT INTO key_code (layer_id, machine_id, operation, evidence, key, hw_x, hw_y, is_modifier, decoded_by, modifier, plane_state, code, keyword_id, notes, layout_x, layout_y, is_keycap) VALUES (1, 1, 'ADD', 'INFERRED', 'I', 2, 5, 0, 'ROM', NULL, 'K_MODE', 238, 27, NULL, 7.5, 1, 0);
INSERT INTO key_code (layer_id, machine_id, operation, evidence, key, hw_x, hw_y, is_modifier, decoded_by, modifier, code, keyword_id, notes, layout_x, layout_y, is_keycap) VALUES (1, 1, 'ADD', 'INFERRED', 'I', 2, 5, 0, 'ROM', 'SHIFT', 218, 7, NULL, 7.5, 1, 0);
INSERT INTO key_code (layer_id, machine_id, operation, evidence, key, hw_x, hw_y, is_modifier, decoded_by, modifier, plane_state, code, keyword_id, notes, layout_x, layout_y, is_keycap) VALUES (1, 1, 'ADD', 'INFERRED', 'U', 3, 5, 0, 'ROM', NULL, 'L_MODE', 58, NULL, NULL, 6.5, 1, 1);
INSERT INTO key_code (layer_id, machine_id, operation, evidence, key, hw_x, hw_y, is_modifier, decoded_by, modifier, plane_state, code, keyword_id, notes, layout_x, layout_y, is_keycap) VALUES (1, 1, 'ADD', 'INFERRED', 'U', 3, 5, 0, 'ROM', NULL, 'K_MODE', 250, 36, NULL, 6.5, 1, 0);
INSERT INTO key_code (layer_id, machine_id, operation, evidence, key, hw_x, hw_y, is_modifier, decoded_by, modifier, code, keyword_id, notes, layout_x, layout_y, is_keycap) VALUES (1, 1, 'ADD', 'INFERRED', 'U', 3, 5, 0, 'ROM', 'SHIFT', 13, NULL, NULL, 6.5, 1, 0);
INSERT INTO key_code (layer_id, machine_id, operation, evidence, key, hw_x, hw_y, is_modifier, decoded_by, modifier, plane_state, code, keyword_id, notes, layout_x, layout_y, is_keycap) VALUES (1, 1, 'ADD', 'INFERRED', 'Y', 4, 5, 0, 'ROM', NULL, 'L_MODE', 62, NULL, NULL, 5.5, 1, 1);
INSERT INTO key_code (layer_id, machine_id, operation, evidence, key, hw_x, hw_y, is_modifier, decoded_by, modifier, plane_state, code, keyword_id, notes, layout_x, layout_y, is_keycap) VALUES (1, 1, 'ADD', 'INFERRED', 'Y', 4, 5, 0, 'ROM', NULL, 'K_MODE', 254, 40, NULL, 5.5, 1, 0);
INSERT INTO key_code (layer_id, machine_id, operation, evidence, key, hw_x, hw_y, is_modifier, decoded_by, modifier, code, keyword_id, notes, layout_x, layout_y, is_keycap) VALUES (1, 1, 'ADD', 'INFERRED', 'Y', 4, 5, 0, 'ROM', 'SHIFT', 1, 1, NULL, 5.5, 1, 0);
INSERT INTO key_code (layer_id, machine_id, operation, evidence, key, hw_x, hw_y, is_modifier, decoded_by, modifier, code, keyword_id, notes, layout_x, layout_y, is_keycap) VALUES (1, 1, 'ADD', 'INFERRED', 'NEWLINE', 0, 6, 0, 'ROM', NULL, 118, NULL, 'NEWLINE: ends and enters the line.', 9.75, 2, 1);
INSERT INTO key_code (layer_id, machine_id, operation, evidence, key, hw_x, hw_y, is_modifier, decoded_by, modifier, code, keyword_id, notes, layout_x, layout_y, is_keycap) VALUES (1, 1, 'ADD', 'INFERRED', 'NEWLINE', 0, 6, 0, 'ROM', 'SHIFT', 117, NULL, 'Editing key: edit.', 9.75, 2, 0);
INSERT INTO key_code (layer_id, machine_id, operation, evidence, key, hw_x, hw_y, is_modifier, decoded_by, modifier, plane_state, code, keyword_id, notes, layout_x, layout_y, is_keycap) VALUES (1, 1, 'ADD', 'INFERRED', 'L', 1, 6, 0, 'ROM', NULL, 'L_MODE', 49, NULL, NULL, 8.75, 2, 1);
INSERT INTO key_code (layer_id, machine_id, operation, evidence, key, hw_x, hw_y, is_modifier, decoded_by, modifier, plane_state, code, keyword_id, notes, layout_x, layout_y, is_keycap) VALUES (1, 1, 'ADD', 'INFERRED', 'L', 1, 6, 0, 'ROM', NULL, 'K_MODE', 241, NULL, NULL, 8.75, 2, 0);
INSERT INTO key_code (layer_id, machine_id, operation, evidence, key, hw_x, hw_y, is_modifier, decoded_by, modifier, code, keyword_id, notes, layout_x, layout_y, is_keycap) VALUES (1, 1, 'ADD', 'INFERRED', 'L', 1, 6, 0, 'ROM', 'SHIFT', 227, 16, NULL, 8.75, 2, 0);
INSERT INTO key_code (layer_id, machine_id, operation, evidence, key, hw_x, hw_y, is_modifier, decoded_by, modifier, plane_state, code, keyword_id, notes, layout_x, layout_y, is_keycap) VALUES (1, 1, 'ADD', 'INFERRED', 'K', 2, 6, 0, 'ROM', NULL, 'L_MODE', 48, NULL, NULL, 7.75, 2, 1);
INSERT INTO key_code (layer_id, machine_id, operation, evidence, key, hw_x, hw_y, is_modifier, decoded_by, modifier, plane_state, code, keyword_id, notes, layout_x, layout_y, is_keycap) VALUES (1, 1, 'ADD', 'INFERRED', 'K', 2, 6, 0, 'ROM', NULL, 'K_MODE', 240, 29, NULL, 7.75, 2, 0);
INSERT INTO key_code (layer_id, machine_id, operation, evidence, key, hw_x, hw_y, is_modifier, decoded_by, modifier, code, keyword_id, notes, layout_x, layout_y, is_keycap) VALUES (1, 1, 'ADD', 'INFERRED', 'K', 2, 6, 0, 'ROM', 'SHIFT', 221, 10, NULL, 7.75, 2, 0);
INSERT INTO key_code (layer_id, machine_id, operation, evidence, key, hw_x, hw_y, is_modifier, decoded_by, modifier, plane_state, code, keyword_id, notes, layout_x, layout_y, is_keycap) VALUES (1, 1, 'ADD', 'INFERRED', 'J', 3, 6, 0, 'ROM', NULL, 'L_MODE', 47, NULL, NULL, 6.75, 2, 1);
INSERT INTO key_code (layer_id, machine_id, operation, evidence, key, hw_x, hw_y, is_modifier, decoded_by, modifier, plane_state, code, keyword_id, notes, layout_x, layout_y, is_keycap) VALUES (1, 1, 'ADD', 'INFERRED', 'J', 3, 6, 0, 'ROM', NULL, 'K_MODE', 239, 28, NULL, 6.75, 2, 0);
INSERT INTO key_code (layer_id, machine_id, operation, evidence, key, hw_x, hw_y, is_modifier, decoded_by, modifier, code, keyword_id, notes, layout_x, layout_y, is_keycap) VALUES (1, 1, 'ADD', 'INFERRED', 'J', 3, 6, 0, 'ROM', 'SHIFT', 220, 9, NULL, 6.75, 2, 0);
INSERT INTO key_code (layer_id, machine_id, operation, evidence, key, hw_x, hw_y, is_modifier, decoded_by, modifier, plane_state, code, keyword_id, notes, layout_x, layout_y, is_keycap) VALUES (1, 1, 'ADD', 'INFERRED', 'H', 4, 6, 0, 'ROM', NULL, 'L_MODE', 45, NULL, NULL, 5.75, 2, 1);
INSERT INTO key_code (layer_id, machine_id, operation, evidence, key, hw_x, hw_y, is_modifier, decoded_by, modifier, plane_state, code, keyword_id, notes, layout_x, layout_y, is_keycap) VALUES (1, 1, 'ADD', 'INFERRED', 'H', 4, 6, 0, 'ROM', NULL, 'K_MODE', 237, 26, NULL, 5.75, 2, 0);
INSERT INTO key_code (layer_id, machine_id, operation, evidence, key, hw_x, hw_y, is_modifier, decoded_by, modifier, code, keyword_id, notes, layout_x, layout_y, is_keycap) VALUES (1, 1, 'ADD', 'INFERRED', 'H', 4, 6, 0, 'ROM', 'SHIFT', 226, 15, NULL, 5.75, 2, 0);
INSERT INTO key_code (layer_id, machine_id, operation, evidence, key, hw_x, hw_y, is_modifier, decoded_by, modifier, code, keyword_id, notes, layout_x, layout_y, is_keycap) VALUES (1, 1, 'ADD', 'INFERRED', 'SPACE', 0, 7, 0, 'ROM', NULL, 0, NULL, 'Space.', 9.25, 3, 1);
INSERT INTO key_code (layer_id, machine_id, operation, evidence, key, hw_x, hw_y, is_modifier, decoded_by, modifier, code, keyword_id, notes, layout_x, layout_y, is_keycap) VALUES (1, 1, 'ADD', 'INFERRED', 'SPACE', 0, 7, 0, 'ROM', 'SHIFT', 12, NULL, 'UK currency symbol (pound sign).', 9.25, 3, 0);
INSERT INTO key_code (layer_id, machine_id, operation, evidence, key, hw_x, hw_y, is_modifier, decoded_by, modifier, code, keyword_id, notes, layout_x, layout_y, is_keycap) VALUES (1, 1, 'ADD', 'INFERRED', '.', 1, 7, 0, 'ROM', NULL, 27, NULL, NULL, 8.25, 3, 1);
INSERT INTO key_code (layer_id, machine_id, operation, evidence, key, hw_x, hw_y, is_modifier, decoded_by, modifier, code, keyword_id, notes, layout_x, layout_y, is_keycap) VALUES (1, 1, 'ADD', 'INFERRED', '.', 1, 7, 0, 'ROM', 'SHIFT', 216, 5, NULL, 8.25, 3, 0);
INSERT INTO key_code (layer_id, machine_id, operation, evidence, key, hw_x, hw_y, is_modifier, decoded_by, modifier, plane_state, code, keyword_id, notes, layout_x, layout_y, is_keycap) VALUES (1, 1, 'ADD', 'INFERRED', 'M', 2, 7, 0, 'ROM', NULL, 'L_MODE', 50, NULL, NULL, 7.25, 3, 1);
INSERT INTO key_code (layer_id, machine_id, operation, evidence, key, hw_x, hw_y, is_modifier, decoded_by, modifier, plane_state, code, keyword_id, notes, layout_x, layout_y, is_keycap) VALUES (1, 1, 'ADD', 'INFERRED', 'M', 2, 7, 0, 'ROM', NULL, 'K_MODE', 242, NULL, NULL, 7.25, 3, 0);
INSERT INTO key_code (layer_id, machine_id, operation, evidence, key, hw_x, hw_y, is_modifier, decoded_by, modifier, code, keyword_id, notes, layout_x, layout_y, is_keycap) VALUES (1, 1, 'ADD', 'INFERRED', 'M', 2, 7, 0, 'ROM', 'SHIFT', 228, 17, NULL, 7.25, 3, 0);
INSERT INTO key_code (layer_id, machine_id, operation, evidence, key, hw_x, hw_y, is_modifier, decoded_by, modifier, plane_state, code, keyword_id, notes, layout_x, layout_y, is_keycap) VALUES (1, 1, 'ADD', 'INFERRED', 'N', 3, 7, 0, 'ROM', NULL, 'L_MODE', 51, NULL, NULL, 6.25, 3, 1);
INSERT INTO key_code (layer_id, machine_id, operation, evidence, key, hw_x, hw_y, is_modifier, decoded_by, modifier, plane_state, code, keyword_id, notes, layout_x, layout_y, is_keycap) VALUES (1, 1, 'ADD', 'INFERRED', 'N', 3, 7, 0, 'ROM', NULL, 'K_MODE', 243, 30, NULL, 6.25, 3, 0);
INSERT INTO key_code (layer_id, machine_id, operation, evidence, key, hw_x, hw_y, is_modifier, decoded_by, modifier, code, keyword_id, notes, layout_x, layout_y, is_keycap) VALUES (1, 1, 'ADD', 'INFERRED', 'N', 3, 7, 0, 'ROM', 'SHIFT', 229, 18, NULL, 6.25, 3, 0);
INSERT INTO key_code (layer_id, machine_id, operation, evidence, key, hw_x, hw_y, is_modifier, decoded_by, modifier, plane_state, code, keyword_id, notes, layout_x, layout_y, is_keycap) VALUES (1, 1, 'ADD', 'INFERRED', 'B', 4, 7, 0, 'ROM', NULL, 'L_MODE', 39, NULL, NULL, 5.25, 3, 1);
INSERT INTO key_code (layer_id, machine_id, operation, evidence, key, hw_x, hw_y, is_modifier, decoded_by, modifier, plane_state, code, keyword_id, notes, layout_x, layout_y, is_keycap) VALUES (1, 1, 'ADD', 'INFERRED', 'B', 4, 7, 0, 'ROM', NULL, 'K_MODE', 231, 20, NULL, 5.25, 3, 0);
INSERT INTO key_code (layer_id, machine_id, operation, evidence, key, hw_x, hw_y, is_modifier, decoded_by, modifier, code, keyword_id, notes, layout_x, layout_y, is_keycap) VALUES (1, 1, 'ADD', 'INFERRED', 'B', 4, 7, 0, 'ROM', 'SHIFT', 225, 14, NULL, 5.25, 3, 0);

INSERT INTO editor_config (layer_id, position, evidence, code, name, editor_class, is_default, notes) VALUES (1, 1, 'MANUAL', 'LINE_EDITOR', 'Line editor', 'RECALL', 1, 'The same editor works in the input area for a command and for a program line.');
INSERT INTO editor_row (config_id, part, operation_id, position, key_code_id, key_text, notes, evidence) SELECT (SELECT id FROM editor_config WHERE layer_id = 1 AND code = 'LINE_EDITOR'), 'ENTRY', id, 1, (SELECT id FROM key_code WHERE layer_id = 1 AND key = '0' AND modifier = 'SHIFT'), NULL, 'RUBOUT.', 'MANUAL' FROM editor_operation WHERE code = 'DELETE_CHAR';
INSERT INTO fact_source (id, table_name, row_id, row_key, source_id, page, location) VALUES (40002, 'editor_row', last_insert_rowid(), NULL, 1, '104', NULL);
INSERT INTO editor_row (config_id, part, operation_id, position, key_code_id, key_text, notes, evidence) SELECT (SELECT id FROM editor_config WHERE layer_id = 1 AND code = 'LINE_EDITOR'), 'ENTRY', id, 2, (SELECT id FROM key_code WHERE layer_id = 1 AND key = 'NEWLINE' AND modifier = 'SHIFT'), '[[SHIFT]] + [[NEWLINE]], [[NEWLINE]]', 'EDIT replaces the input line with a program line, or with an empty one if there is no program; NEWLINE then submits it.', 'MANUAL' FROM editor_operation WHERE code = 'CANCEL_LINE';
INSERT INTO fact_source (id, table_name, row_id, row_key, source_id, page, location) VALUES (40003, 'editor_row', last_insert_rowid(), NULL, 1, '105', NULL);
INSERT INTO editor_row (config_id, part, operation_id, position, key_code_id, key_text, notes, evidence) SELECT (SELECT id FROM editor_config WHERE layer_id = 1 AND code = 'LINE_EDITOR'), 'ENTRY', id, 3, (SELECT id FROM key_code WHERE layer_id = 1 AND key = 'NEWLINE' AND modifier IS NULL), NULL, 'Ignored while the inverse S symbol (syntax error) is shown.', 'MANUAL' FROM editor_operation WHERE code = 'END_LINE';
INSERT INTO fact_source (id, table_name, row_id, row_key, source_id, page, location) VALUES (40004, 'editor_row', last_insert_rowid(), NULL, 1, '105', NULL);
INSERT INTO editor_row (config_id, part, operation_id, position, key_code_id, key_text, notes, evidence) SELECT (SELECT id FROM editor_config WHERE layer_id = 1 AND code = 'LINE_EDITOR'), 'EDIT', id, 4, (SELECT id FROM key_code WHERE layer_id = 1 AND key = 'NEWLINE' AND modifier = 'SHIFT'), NULL, 'EDIT.', 'MANUAL' FROM editor_operation WHERE code = 'RECALL_LINE';
INSERT INTO fact_source (id, table_name, row_id, row_key, source_id, page, location) VALUES (40005, 'editor_row', last_insert_rowid(), NULL, 1, '104', NULL);
INSERT INTO editor_row (config_id, part, operation_id, position, key_code_id, key_text, notes, evidence) SELECT (SELECT id FROM editor_config WHERE layer_id = 1 AND code = 'LINE_EDITOR'), 'EDIT', id, 5, (SELECT id FROM key_code WHERE layer_id = 1 AND key = '7' AND modifier = 'SHIFT'), NULL, 'Cursor up: the preceding line.', 'MANUAL' FROM editor_operation WHERE code = 'CHOOSE_LINE';
INSERT INTO fact_source (id, table_name, row_id, row_key, source_id, page, location) VALUES (40006, 'editor_row', last_insert_rowid(), NULL, 1, '103', NULL);
INSERT INTO editor_row (config_id, part, operation_id, position, key_code_id, key_text, notes, evidence) SELECT (SELECT id FROM editor_config WHERE layer_id = 1 AND code = 'LINE_EDITOR'), 'EDIT', id, 6, (SELECT id FROM key_code WHERE layer_id = 1 AND key = '6' AND modifier = 'SHIFT'), NULL, 'Cursor down: the next line.', 'MANUAL' FROM editor_operation WHERE code = 'CHOOSE_LINE';
INSERT INTO fact_source (id, table_name, row_id, row_key, source_id, page, location) VALUES (40007, 'editor_row', last_insert_rowid(), NULL, 1, '103', NULL);
INSERT INTO editor_row (config_id, part, operation_id, position, key_code_id, key_text, notes, evidence) SELECT (SELECT id FROM editor_config WHERE layer_id = 1 AND code = 'LINE_EDITOR'), 'EDIT', id, 7, (SELECT id FROM key_code WHERE layer_id = 1 AND key = '9' AND modifier = 'SHIFT'), NULL, 'HOME: no line is chosen (line 0).', 'MANUAL' FROM editor_operation WHERE code = 'CHOOSE_LINE';
INSERT INTO fact_source (id, table_name, row_id, row_key, source_id, page, location) VALUES (40008, 'editor_row', last_insert_rowid(), NULL, 1, '103', NULL);
INSERT INTO editor_row (config_id, part, operation_id, position, key_code_id, key_text, notes, evidence) SELECT (SELECT id FROM editor_config WHERE layer_id = 1 AND code = 'LINE_EDITOR'), 'EDIT', id, 8, (SELECT id FROM key_code WHERE layer_id = 1 AND key = '5' AND modifier = 'SHIFT'), NULL, 'Cursor left, over one symbol or token.', 'MANUAL' FROM editor_operation WHERE code = 'MOVE_CURSOR';
INSERT INTO fact_source (id, table_name, row_id, row_key, source_id, page, location) VALUES (40009, 'editor_row', last_insert_rowid(), NULL, 1, '104', NULL);
INSERT INTO editor_row (config_id, part, operation_id, position, key_code_id, key_text, notes, evidence) SELECT (SELECT id FROM editor_config WHERE layer_id = 1 AND code = 'LINE_EDITOR'), 'EDIT', id, 9, (SELECT id FROM key_code WHERE layer_id = 1 AND key = '8' AND modifier = 'SHIFT'), NULL, 'Cursor right, over one symbol or token.', 'MANUAL' FROM editor_operation WHERE code = 'MOVE_CURSOR';
INSERT INTO fact_source (id, table_name, row_id, row_key, source_id, page, location) VALUES (40010, 'editor_row', last_insert_rowid(), NULL, 1, '104', NULL);
INSERT INTO editor_row (config_id, part, operation_id, position, key_code_id, key_text, notes, evidence) SELECT (SELECT id FROM editor_config WHERE layer_id = 1 AND code = 'LINE_EDITOR'), 'EDIT', id, 10, NULL, 'any character or keyword key', 'Inserted to the left of the cursor.', 'MANUAL' FROM editor_operation WHERE code = 'INSERT';
INSERT INTO fact_source (id, table_name, row_id, row_key, source_id, page, location) VALUES (40011, 'editor_row', last_insert_rowid(), NULL, 1, '104', NULL);
INSERT INTO editor_row (config_id, part, operation_id, position, key_code_id, key_text, notes, evidence) SELECT (SELECT id FROM editor_config WHERE layer_id = 1 AND code = 'LINE_EDITOR'), 'EDIT', id, 11, (SELECT id FROM key_code WHERE layer_id = 1 AND key = '0' AND modifier = 'SHIFT'), NULL, 'RUBOUT: the symbol or token to the left of the cursor.', 'MANUAL' FROM editor_operation WHERE code = 'DELETE_CHAR';
INSERT INTO fact_source (id, table_name, row_id, row_key, source_id, page, location) VALUES (40012, 'editor_row', last_insert_rowid(), NULL, 1, '104', NULL);
INSERT INTO editor_row (config_id, part, operation_id, position, key_code_id, key_text, notes, evidence) SELECT (SELECT id FROM editor_config WHERE layer_id = 1 AND code = 'LINE_EDITOR'), 'EDIT', id, 12, (SELECT id FROM key_code WHERE layer_id = 1 AND key = 'NEWLINE' AND modifier = 'SHIFT'), '[[SHIFT]] + [[NEWLINE]], [[NEWLINE]]', 'Throws away the input line.', 'MANUAL' FROM editor_operation WHERE code = 'CANCEL_LINE';
INSERT INTO fact_source (id, table_name, row_id, row_key, source_id, page, location) VALUES (40013, 'editor_row', last_insert_rowid(), NULL, 1, '105', NULL);
INSERT INTO editor_row (config_id, part, operation_id, position, key_code_id, key_text, notes, evidence) SELECT (SELECT id FROM editor_config WHERE layer_id = 1 AND code = 'LINE_EDITOR'), 'EDIT', id, 13, (SELECT id FROM key_code WHERE layer_id = 1 AND key = 'NEWLINE' AND modifier IS NULL), NULL, 'The whole line is submitted, not only the part left of the cursor; a line with the same number is replaced.', 'MANUAL' FROM editor_operation WHERE code = 'PUT_BACK';
INSERT INTO fact_source (id, table_name, row_id, row_key, source_id, page, location) VALUES (40014, 'editor_row', last_insert_rowid(), NULL, 1, '105', NULL);
INSERT INTO editor_row (config_id, part, operation_id, position, key_code_id, key_text, notes, evidence) SELECT (SELECT id FROM editor_config WHERE layer_id = 1 AND code = 'LINE_EDITOR'), 'EDIT', id, 14, (SELECT id FROM key_code WHERE layer_id = 1 AND key = 'NEWLINE' AND modifier IS NULL), NULL, 'Ignored while the inverse S symbol is shown.', 'MANUAL' FROM editor_operation WHERE code = 'END_LINE';
INSERT INTO fact_source (id, table_name, row_id, row_key, source_id, page, location) VALUES (40015, 'editor_row', last_insert_rowid(), NULL, 1, '105', NULL);
INSERT INTO editor_row (config_id, part, operation_id, position, key_code_id, key_text, notes, evidence) SELECT (SELECT id FROM editor_config WHERE layer_id = 1 AND code = 'LINE_EDITOR'), 'EDIT', id, 15, NULL, 'line number alone, [[NEWLINE]]', NULL, 'MANUAL' FROM editor_operation WHERE code = 'DELETE_LINE';
INSERT INTO fact_source (id, table_name, row_id, row_key, source_id, page, location) VALUES (40016, 'editor_row', last_insert_rowid(), NULL, 1, '105', NULL);
-- LIST
INSERT INTO entry (id, layer_id, name, category_id, description, notes, usage_mode, no_errors, evidence) VALUES (1, 1, 'LIST', 1, 'Makes a line the current line and lists the program on the upper screen.', 'Can also be used in a program. It is a system command: in a program it is executed and the run then stops, with no report. LIST n does not start the listing at line n: the automatic listing starts at the top line of the screen, unless the current line comes before it; if the current line does not appear on the screen, the top line moves down one line at a time until it does (for short programs, on our emulator).', 'BOTH', 0, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, row_key, source_id, page, location) VALUES (40017, 'entry', 1, NULL, 1, NULL, 'App. II');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence) VALUES (1, 1, 1, NULL, 'The current line is shown with an inverse > after its number in the listing; without an argument it is 0. If there is no such line, no line is marked. It is not the first line listed: it is not a range.', 'LIST n', NULL, NULL, NULL, NULL, NULL, NULL, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, row_key, source_id, page, location) VALUES (40018, 'syntax_form', 1, NULL, 1, NULL, 'App. II');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (1, 1, 'line', 'NONE', NULL, NULL, 'Line that becomes the current line.', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (1, 1, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (2, 1, 1, 1, 'KEYWORD', 0, NULL, 19);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (3, 1, 1, 2, 'OPTIONAL', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (4, 1, 3, 1, 'PARAMETER', 0, NULL, 1, 13);
INSERT INTO form_action (form_id, action_id, coverage, notes) SELECT 1, id, 'FULL', NULL FROM action WHERE code = 'PROG_LIST';
INSERT INTO entry_error (id, entry_id, form_id, parameter_id, error_code, operation, cause, verified, position) VALUES (90001, 1, 1, 1, 'VARIABLE_NOT_FOUND', 'REMOVE', 'An error while computing n is not reported.', 0, 1);
INSERT INTO entry_error (id, entry_id, form_id, parameter_id, error_code, operation, cause, verified, position) VALUES (90002, 1, 1, 1, 'SUBSCRIPT_OUT_OF_RANGE', 'REMOVE', 'An error while computing n is not reported.', 0, 2);
INSERT INTO entry_error (id, entry_id, form_id, parameter_id, error_code, operation, cause, verified, position) VALUES (90003, 1, 1, 1, 'OVERFLOW', 'REMOVE', 'An error while computing n is not reported.', 0, 3);
INSERT INTO entry_error (id, entry_id, form_id, parameter_id, error_code, operation, cause, verified, position) VALUES (90004, 1, NULL, NULL, 'OUT_OF_MEMORY', 'ADD', 'No room to add a character to the display file (PRINT-A tests the room for every character).', 0, 4);
INSERT INTO example (id, entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (90001, 1, 1, 1, 'Make a line current', 'LIST 20 makes line 20 the current line. The listing starts at the top of the program, not at line 20. With LIST 15 (no such line) the same listing appears with no line marked.', '10 PRINT 1
20 PRINT 2
30 PRINT 3
LIST 20', 'All three lines are listed; line 20 is marked with > after its number.', 0, 'INFERRED');

-- RUN
INSERT INTO entry (id, layer_id, name, category_id, description, notes, usage_mode, no_errors, evidence) VALUES (2, 1, 'RUN', 1, 'Runs the program: same as CLEAR followed by GO TO n.', 'Can also be used in a program.', 'BOTH', 0, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, row_key, source_id, page, location) VALUES (40019, 'entry', 2, NULL, 1, NULL, 'App. II');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence) VALUES (2, 2, 1, NULL, 'Without an argument it starts from line 1.', 'RUN n', NULL, NULL, NULL, NULL, NULL, NULL, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, row_key, source_id, page, location) VALUES (40020, 'syntax_form', 2, NULL, 1, NULL, 'App. II');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (2, 2, 'line', 'NONE', NULL, 'NEXT_LINE', 'Target line number.', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (5, 2, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (6, 2, 5, 1, 'KEYWORD', 0, NULL, 33);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (7, 2, 5, 2, 'OPTIONAL', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (8, 2, 7, 1, 'PARAMETER', 0, NULL, 2, 13);
INSERT INTO form_action (form_id, action_id, coverage, notes) SELECT 2, id, 'FULL', 'Also clears the variables' FROM action WHERE code = 'PROG_RUN';
INSERT INTO example (id, entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (90002, 2, 2, 1, 'Run the program', 'Clears the variables and runs the program from the first line.', 'RUN', NULL, 0, 'INFERRED');
INSERT INTO example (id, entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (90003, 2, 2, 2, 'Run from a line', 'Clears the variables and runs the program from line 100.', 'RUN 100', NULL, 0, 'INFERRED');

-- NEW
INSERT INTO entry (id, layer_id, name, category_id, description, notes, usage_mode, no_errors, evidence) VALUES (3, 1, 'NEW', 1, 'Returns the computer to its power-on state: erases program and variables.', 'Can also be used in a program: it erases everything, program and variables, and the program stops. NEW is no more than a reset: it clears all the memory, so the line kept for CONTINUE is 0 again.', 'BOTH', 1, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, row_key, source_id, page, location) VALUES (40021, 'entry', 3, NULL, 1, NULL, 'App. II');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence) VALUES (3, 3, 1, NULL, NULL, 'NEW', NULL, NULL, NULL, NULL, NULL, NULL, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, row_key, source_id, page, location) VALUES (40022, 'syntax_form', 3, NULL, 1, NULL, 'App. II');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (9, 3, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (10, 3, 9, 1, 'KEYWORD', 0, NULL, 32);
INSERT INTO form_action (form_id, action_id, coverage, notes) SELECT 3, id, 'FULL', NULL FROM action WHERE code = 'PROG_NEW';
INSERT INTO example (id, entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (90004, 3, 3, 1, 'Erase everything', 'Program and variables are erased, as at power-on.', 'NEW', 'An empty screen.', 0, 'INFERRED');
INSERT INTO example (id, entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (90005, 3, 3, 2, 'NEW in a program', 'Line 10 prints its text, then NEW erases program and variables and clears the screen, so line 30 never runs.', '10 PRINT "NOW YOU SEE ME..."
20 NEW
30 PRINT "AND NOW YOU DONT"', 'A blank screen with only the cursor; no program is left.', 0, 'INFERRED');

-- CONTINUE
INSERT INTO entry (id, layer_id, name, category_id, description, notes, usage_mode, no_errors, evidence) VALUES (4, 1, 'CONTINUE', 1, 'Resumes execution from the line of the last {{n/m}} report; after STOP ({{9/m}}) from line m+1.', 'Can also be used in a program. CONTINUE resumes from the line kept after the last report other than 0 (normal end of a program): the line where the error happened or, after STOP (report 9), the next line; a normal end (report 0) leaves it unchanged. Switching on and NEW clear all the memory, so before any interruption the kept line is 0 and CONTINUE acts like GO TO 0: the program starts again and loops until the screen is full (report {{5/20}} in the example). The kept line stays until the next interruption, and RUN and CLEAR do not reset it, so a later direct CONTINUE, or a new RUN reaching CONTINUE, resumes from the same line (see the examples).

It is not a system command, but it can be used in a program.', 'BOTH', 1, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, row_key, source_id, page, location) VALUES (40023, 'entry', 4, NULL, 1, NULL, 'App. II');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence) VALUES (4, 4, 1, NULL, NULL, 'CONTINUE', NULL, NULL, NULL, NULL, NULL, NULL, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, row_key, source_id, page, location) VALUES (40024, 'syntax_form', 4, NULL, 1, NULL, 'App. II');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (11, 4, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (12, 4, 11, 1, 'KEYWORD', 0, NULL, 35);
INSERT INTO form_action (form_id, action_id, coverage, notes) SELECT 4, id, 'FULL', NULL FROM action WHERE code = 'FLOW_CONTINUE';
INSERT INTO example (id, entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (90006, 4, 4, 1, 'CONTINUE in a program', 'Run it right after switching on (no earlier interruption): CONTINUE at line 30 acts like GO TO 0. Program written by the editor.', '10 PRINT "LINE1"
20 PRINT "LINE2"
30 CONTINUE
40 PRINT "LINE3"', 'LINE1 and LINE2 alternate until the screen is full: report 5/20.', 0, 'INFERRED');
INSERT INTO example (id, entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (90007, 4, 4, 2, 'CONTINUE after that run', 'Typed after the previous example: the system variable still holds the line of the last interruption.', 'CONTINUE', 'A screen full of LINE2.', 0, 'INFERRED');
INSERT INTO example (id, entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (90008, 4, 4, 3, 'RUN after that run', 'Same program, run again: the system variable is not reset, so CONTINUE at line 30 no longer goes back to the start.', 'RUN', 'LINE1 once, then LINE2 until the screen is full.', 0, 'INFERRED');
INSERT INTO example (id, entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (90009, 4, 4, 4, 'Resume after STOP', 'RUN stops at line 10 with report {{9/10}}; CONTINUE resumes from line 20.', '10 STOP
20 PRINT "AGAIN"
RUN
CONTINUE', '9/10
AGAIN', 0, 'INFERRED');

-- SAVE
INSERT INTO entry (id, layer_id, name, category_id, description, notes, usage_mode, no_errors, evidence) VALUES (5, 1, 'SAVE', 1, 'Saves system variables, program and variables to tape, preceded by 5 seconds of silence.', 'Can also be used in a program. It is a system command: in a program it is executed and the run then stops, with no report.', 'BOTH', 1, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, row_key, source_id, page, location) VALUES (40025, 'entry', 5, NULL, 1, NULL, 'App. II');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence) VALUES (5, 5, 1, NULL, NULL, 'SAVE', NULL, NULL, NULL, NULL, NULL, NULL, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, row_key, source_id, page, location) VALUES (40026, 'syntax_form', 5, NULL, 1, NULL, 'App. II');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (13, 5, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (14, 5, 13, 1, 'KEYWORD', 0, NULL, 23);
INSERT INTO form_action (form_id, action_id, coverage, notes) SELECT 5, id, 'FULL', 'No file name: it also saves the variables' FROM action WHERE code = 'TAPE_PROG_SAVE';
INSERT INTO example (id, entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (90010, 5, 5, 1, 'Save to tape', 'Start the tape recorder in record before pressing [[NEWLINE]]: system variables, program and variables are saved.', 'SAVE', NULL, 0, 'INFERRED');

-- LOAD
INSERT INTO entry (id, layer_id, name, category_id, description, notes, usage_mode, no_errors, evidence) VALUES (6, 1, 'LOAD', 1, 'Loads from tape system variables, program and variables saved with SAVE.', '[[BREAK]] during the leader keeps the program in memory; [[BREAK]] after the data has started is the same as NEW.

Can also be used in a program. It is a system command: in a program it is executed and the run then stops, with no report.', 'BOTH', 1, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, row_key, source_id, page, location) VALUES (40027, 'entry', 6, NULL, 1, NULL, 'App. II');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence) VALUES (6, 6, 1, NULL, NULL, 'LOAD', NULL, NULL, NULL, NULL, NULL, NULL, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, row_key, source_id, page, location) VALUES (40028, 'syntax_form', 6, NULL, 1, NULL, 'App. II');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (15, 6, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (16, 6, 15, 1, 'KEYWORD', 0, NULL, 38);
INSERT INTO form_action (form_id, action_id, coverage, notes) SELECT 6, id, 'FULL', 'No file name: it loads the first program found' FROM action WHERE code = 'TAPE_PROG_LOAD';
INSERT INTO example (id, entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (90011, 6, 6, 1, 'Load from tape', 'Start the tape recorder in play: the first program found is loaded with its variables.', 'LOAD', NULL, 0, 'INFERRED');

-- LET
INSERT INTO entry (id, layer_id, name, category_id, description, notes, usage_mode, no_errors, evidence) VALUES (7, 1, 'LET', 1, 'Assigns a value to a variable.', 'An empty string is made only of the name byte and the terminator $01.', 'BOTH', 0, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, row_key, source_id, page, location) VALUES (40029, 'entry', 7, NULL, 1, NULL, 'App. II');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence) VALUES (7, 7, 1, NULL, 'The variable is numeric, string or an array element; the expression has the same type as the variable.', 'LET variable = expression', NULL, NULL, NULL, NULL, NULL, NULL, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, row_key, source_id, page, location) VALUES (40030, 'syntax_form', 7, NULL, 1, NULL, 'App. II');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (3, 7, 'variable', 'NONE', NULL, NULL, 'Variable that receives the value.', 'MANUAL');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (4, 7, 'expression', 'NONE', NULL, NULL, 'Value assigned.', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (17, 7, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (18, 7, 17, 1, 'KEYWORD', 0, NULL, 29);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (19, 7, 17, 2, 'CHOICE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (20, 7, 19, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (21, 7, 20, 1, 'CHOICE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (22, 7, 21, 1, 'PARAMETER', 0, NULL, 3, 5);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (23, 7, 21, 2, 'PARAMETER', 0, NULL, 3, 8);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (24, 7, 20, 2, 'KEYWORD', 0, NULL, 16);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (25, 7, 20, 3, 'PARAMETER', 0, NULL, 4, 3);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (26, 7, 19, 2, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (27, 7, 26, 1, 'PARAMETER', 0, NULL, 3, 6);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (28, 7, 26, 2, 'KEYWORD', 0, NULL, 16);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (29, 7, 26, 3, 'PARAMETER', 0, NULL, 4, 4);
INSERT INTO form_action (form_id, action_id, coverage, notes) SELECT 7, id, 'FULL', NULL FROM action WHERE code = 'VAR_LET';
INSERT INTO entry_error (id, entry_id, form_id, parameter_id, error_code, operation, cause, verified, position) VALUES (90005, 7, NULL, NULL, 'OUT_OF_MEMORY', 'ADD', 'No room for a new variable or for a longer string (BC-SPACES).', 0, 1);
INSERT INTO example (id, entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (90012, 7, 7, 1, 'Numeric variable', 'A holds 5 and the program prints twice its value.', '10 LET A=5
20 PRINT A*2', '10', 0, 'INFERRED');
INSERT INTO example (id, entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (90013, 7, 7, 2, 'String variable', 'N$ holds the text ZX80 and the program prints it.', '10 LET N$="ZX80"
20 PRINT N$', 'ZX80', 0, 'INFERRED');
INSERT INTO example (id, entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (90014, 7, 7, 3, 'Array element', 'An element of an array dimensioned with DIM receives a value and is read back.', '10 DIM B(3)
20 LET B(2)=7
30 PRINT B(2)', '7', 0, 'INFERRED');

-- PRINT
INSERT INTO entry (id, layer_id, name, category_id, description, notes, usage_mode, no_errors, evidence) VALUES (8, 1, 'PRINT', 1, 'Writes on the upper part of the screen.', NULL, 'BOTH', 0, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, row_key, source_id, page, location) VALUES (40031, 'entry', 8, NULL, 1, NULL, 'App. II');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence) VALUES (8, 8, 1, NULL, 'Strings appear without quotes, numbers as with STR$. '';'' joins the items; '','' moves to the next zone (columns 9, 17, 25). A trailing separator suppresses the new line.', 'PRINT <list>', NULL, NULL, NULL, NULL, NULL, NULL, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, row_key, source_id, page, location) VALUES (40032, 'syntax_form', 8, NULL, 1, NULL, 'App. II');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (5, 8, 'item', 'NONE', NULL, NULL, 'Value or text to print.', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (30, 8, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (31, 8, 30, 1, 'KEYWORD', 0, NULL, 31);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (32, 8, 30, 2, 'OPTIONAL', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (33, 8, 32, 1, 'CHOICE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (34, 8, 33, 1, 'PARAMETER', 0, NULL, 5, 3);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (35, 8, 33, 2, 'PARAMETER', 0, NULL, 5, 4);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, separator, min_occ, max_occ) VALUES (36, 8, 30, 3, 'REPEAT', 1, NULL, NULL, 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (37, 8, 36, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (38, 8, 37, 1, 'CHOICE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (39, 8, 38, 1, 'KEYWORD', 0, NULL, 4);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (40, 8, 38, 2, 'KEYWORD', 0, NULL, 5);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (41, 8, 37, 2, 'OPTIONAL', 1, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (42, 8, 41, 1, 'CHOICE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (43, 8, 42, 1, 'PARAMETER', 0, NULL, 5, 3);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (44, 8, 42, 2, 'PARAMETER', 0, NULL, 5, 4);
INSERT INTO form_action (form_id, action_id, coverage, notes) SELECT 8, id, 'FULL', NULL FROM action WHERE code = 'IO_PRINT';
INSERT INTO entry_error (id, entry_id, form_id, parameter_id, error_code, operation, cause, verified, position) VALUES (90006, 8, NULL, NULL, 'SCREEN_FULL', 'ADD', 'No more room on the upper part of the screen.', 0, 1);
INSERT INTO entry_error (id, entry_id, form_id, parameter_id, error_code, operation, cause, verified, position) VALUES (90007, 8, NULL, NULL, 'OUT_OF_MEMORY', 'ADD', 'No room to add a character to the display file (PRINT-A tests the room for every character).', 0, 2);
INSERT INTO example (id, entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (90015, 8, 8, 1, 'String and number together', 'Prints a string followed by the value of A, without spaces.', 'PRINT "A=";A', NULL, 0, 'INFERRED');
INSERT INTO example (id, entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (90016, 8, 8, 2, 'Print zones', 'The comma moves to the next zone (columns 9, 17, 25).', 'PRINT 1,2,3,4', 'Four numbers in the four 8-column zones of the line.', 0, 'INFERRED');

-- INPUT
INSERT INTO entry (id, layer_id, name, category_id, description, notes, usage_mode, no_errors, evidence) VALUES (9, 1, 'INPUT', 1, 'Reads a value from the keyboard and assigns it to a variable.', 'Only inside a program: as a command it gives error 8. For a string the quotes appear, and they can be deleted.', 'PROGRAM', 0, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, row_key, source_id, page, location) VALUES (40033, 'entry', 9, NULL, 1, NULL, 'App. II');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence) VALUES (9, 9, 1, NULL, 'The variable is numeric, string or an array element; an expression can be typed as the value.', 'INPUT dest', NULL, NULL, NULL, NULL, NULL, NULL, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, row_key, source_id, page, location) VALUES (40034, 'syntax_form', 9, NULL, 1, NULL, 'App. II');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (6, 9, 'variable', 'NONE', NULL, NULL, 'Variable that receives the typed value.', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (45, 9, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (46, 9, 45, 1, 'KEYWORD', 0, NULL, 27);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (47, 9, 45, 2, 'CHOICE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (48, 9, 47, 1, 'PARAMETER', 0, NULL, 6, 5);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (49, 9, 47, 2, 'PARAMETER', 0, NULL, 6, 6);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (50, 9, 47, 3, 'PARAMETER', 0, NULL, 6, 8);
INSERT INTO form_action (form_id, action_id, coverage, notes) SELECT 9, id, 'PARTIAL', 'One variable only, no prompt' FROM action WHERE code = 'IO_INPUT';
INSERT INTO entry_error (id, entry_id, form_id, parameter_id, error_code, operation, cause, verified, position) VALUES (90008, 9, NULL, NULL, 'INPUT_AS_COMMAND', 'ADD', 'Used as a command, outside a program.', 0, 1);
INSERT INTO entry_error (id, entry_id, form_id, parameter_id, error_code, operation, cause, verified, position) VALUES (90009, 9, NULL, NULL, 'OUT_OF_MEMORY', 'ADD', 'No room for the input line, or for a new variable or a longer string.', 0, 2);
INSERT INTO example (id, entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (90017, 9, 9, 1, 'Read a number', 'Run the program, type `21` and press [[NEWLINE]].', '10 INPUT N
20 PRINT N*2', '42', 0, 'INFERRED');
INSERT INTO example (id, entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (90018, 9, 9, 2, 'Read a string', 'Run the program, type `HELLO` and press [[NEWLINE]] (the quotes appear by themselves).', '10 INPUT A$
20 PRINT A$', 'HELLO', 0, 'INFERRED');

-- IF...THEN
INSERT INTO entry (id, layer_id, name, category_id, description, notes, usage_mode, no_errors, evidence) VALUES (10, 1, 'IF...THEN', 1, 'Executes the statement after THEN if the condition is not zero.', NULL, 'BOTH', 0, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, row_key, source_id, page, location) VALUES (40035, 'entry', 10, NULL, 1, NULL, 'App. II');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence) VALUES (10, 10, 1, NULL, 'The condition is false if 0, true otherwise; comparisons give -1 or 0. The statement is any statement, with its keyword.', 'IF n THEN statement', NULL, NULL, NULL, NULL, NULL, NULL, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, row_key, source_id, page, location) VALUES (40036, 'syntax_form', 10, NULL, 1, NULL, 'App. II');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (7, 10, 'condition', 'NONE', NULL, NULL, 'Expression tested.', 'MANUAL');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (8, 10, 'statement', 'NONE', NULL, NULL, 'Statement run when the condition is true.', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (51, 10, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (52, 10, 51, 1, 'KEYWORD', 0, NULL, 36);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (53, 10, 51, 2, 'PARAMETER', 0, NULL, 7, 12);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (54, 10, 51, 3, 'KEYWORD', 0, NULL, 2);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (55, 10, 51, 4, 'PARAMETER', 0, NULL, 8, 11);
INSERT INTO form_action (form_id, action_id, coverage, notes) SELECT 10, id, 'FULL', 'No ELSE' FROM action WHERE code = 'FLOW_IF';
INSERT INTO example (id, entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (90019, 10, 10, 1, 'Conditional jump', 'Jumps to line 60 if J is 152.', 'IF J = 152 THEN GO TO 60', NULL, 0, 'INFERRED');
INSERT INTO fact_source (id, table_name, row_id, row_key, source_id, page, location) VALUES (40037, 'example', last_insert_rowid(), NULL, 1, NULL, NULL);
INSERT INTO example (id, entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (90020, 10, 10, 2, 'Comparing strings', 'Run the program, type `Y` and press [[NEWLINE]].', '10 INPUT A$
20 IF A$="Y" THEN PRINT "YES"', 'YES', 0, 'INFERRED');

-- GO TO
INSERT INTO entry (id, layer_id, name, category_id, description, notes, usage_mode, no_errors, evidence) VALUES (11, 1, 'GO TO', 1, 'Jumps to the given line.', NULL, 'BOTH', 0, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, row_key, source_id, page, location) VALUES (40038, 'entry', 11, NULL, 1, NULL, 'App. II');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence) VALUES (11, 11, 1, NULL, 'The line can be an expression. If there is no such line, the next line with a higher number is used; beyond the end of the program the execution stops with {{0/m}}.', 'GO TO n', NULL, NULL, NULL, NULL, NULL, NULL, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, row_key, source_id, page, location) VALUES (40039, 'syntax_form', 11, NULL, 1, NULL, 'App. II');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (9, 11, 'line', 'NONE', NULL, 'NEXT_LINE', 'Target line number.', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (56, 11, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (57, 11, 56, 1, 'KEYWORD', 0, NULL, 25);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (58, 11, 56, 2, 'PARAMETER', 0, NULL, 9, 13);
INSERT INTO form_action (form_id, action_id, coverage, notes) SELECT 11, id, 'FULL', 'Accepts an expression' FROM action WHERE code = 'FLOW_GOTO';
INSERT INTO example (id, entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (90021, 11, 11, 1, 'Endless loop', 'Report 5 means the screen is full.', '10 PRINT "LOOP"
20 GO TO 10', 'LOOP on every line until the screen is full, then 5/10.', 0, 'INFERRED');
INSERT INTO example (id, entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (90022, 11, 11, 2, 'Missing line', 'Line 15 does not exist: execution goes on from the next line, 20.', '10 GO TO 15
20 PRINT "HERE"', 'HERE', 0, 'INFERRED');

-- GO SUB
INSERT INTO entry (id, layer_id, name, category_id, description, notes, usage_mode, no_errors, evidence) VALUES (12, 1, 'GO SUB', 1, 'Calls the subroutine that starts at the given line; RETURN goes back to the next line.', 'Subroutines can call themselves.', 'BOTH', 0, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, row_key, source_id, page, location) VALUES (40040, 'entry', 12, NULL, 1, NULL, 'App. II');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence) VALUES (12, 12, 1, NULL, 'The line can be an expression. If there is no such line, the next line with a higher number is used; beyond the end of the program the execution stops with {{0/m}}.', 'GO SUB n', NULL, NULL, NULL, NULL, NULL, NULL, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, row_key, source_id, page, location) VALUES (40041, 'syntax_form', 12, NULL, 1, NULL, 'App. II');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (10, 12, 'line', 'NONE', NULL, 'NEXT_LINE', 'Target line number.', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (59, 12, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (60, 12, 59, 1, 'KEYWORD', 0, NULL, 37);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (61, 12, 59, 2, 'PARAMETER', 0, NULL, 10, 13);
INSERT INTO form_action (form_id, action_id, coverage, notes) SELECT 12, id, 'FULL', 'Accepts an expression' FROM action WHERE code = 'FLOW_GOSUB';
INSERT INTO entry_error (id, entry_id, form_id, parameter_id, error_code, operation, cause, verified, position) VALUES (90010, 12, NULL, NULL, 'OUT_OF_MEMORY', 'ADD', 'Fewer than 6 bytes free after the return address is stacked.', 0, 1);
INSERT INTO example (id, entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (90023, 12, 12, 1, 'Call a subroutine', 'The subroutine at line 100 prints its text; after RETURN, STOP at line 20 ends the run with {{9/20}}.', '10 GO SUB 100
20 STOP
100 PRINT "SUB"
110 RETURN', 'SUB
9/20', 0, 'INFERRED');

-- RETURN
INSERT INTO entry (id, layer_id, name, category_id, description, notes, usage_mode, no_errors, evidence) VALUES (13, 1, 'RETURN', 1, 'Goes back to the line after the last GO SUB executed.', 'Without a matching GO SUB: error 7.', 'BOTH', 0, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, row_key, source_id, page, location) VALUES (40042, 'entry', 13, NULL, 1, NULL, 'App. II');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence) VALUES (13, 13, 1, NULL, NULL, 'RETURN', NULL, NULL, NULL, NULL, NULL, NULL, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, row_key, source_id, page, location) VALUES (40043, 'syntax_form', 13, NULL, 1, NULL, 'App. II');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (62, 13, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (63, 13, 62, 1, 'KEYWORD', 0, NULL, 20);
INSERT INTO form_action (form_id, action_id, coverage, notes) SELECT 13, id, 'FULL', NULL FROM action WHERE code = 'FLOW_RETURN';
INSERT INTO entry_error (id, entry_id, form_id, parameter_id, error_code, operation, cause, verified, position) VALUES (90011, 13, NULL, NULL, 'RETURN_WITHOUT_GOSUB', 'ADD', 'No GO SUB to go back to.', 0, 1);
INSERT INTO example (id, entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (90024, 13, 13, 1, 'Return from a subroutine', 'RETURN goes back to the line after the GO SUB, so BACK is printed before STOP.', '10 GO SUB 100
20 PRINT "BACK"
30 STOP
100 RETURN', 'BACK
9/30', 0, 'INFERRED');
INSERT INTO example (id, entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (90025, 13, 13, 2, 'RETURN without GO SUB', 'Report 7: RETURN without a matching GO SUB.', '10 RETURN', '7/10', 0, 'INFERRED');

-- FOR...TO
INSERT INTO entry (id, layer_id, name, category_id, description, notes, usage_mode, no_errors, evidence) VALUES (14, 1, 'FOR...TO', 1, 'Starts a loop: the counter goes from the start value to the end value in steps of 1.', 'At the end of the loop the counter is end+1. NEXT is matched dynamically. Since the line to return to is not kept on a stack, FOR loops that are not nested can be written without causing errors.', 'BOTH', 0, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, row_key, source_id, page, location) VALUES (40044, 'entry', 14, NULL, 1, NULL, 'App. II');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence) VALUES (14, 14, 1, NULL, 'The control variable is a single letter; there is no STEP, the counter goes up by 1.', 'FOR a = n TO n', NULL, NULL, NULL, NULL, NULL, NULL, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, row_key, source_id, page, location) VALUES (40045, 'syntax_form', 14, NULL, 1, NULL, 'App. II');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (11, 14, 'var', 'NONE', NULL, NULL, 'Loop control variable.', 'MANUAL');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (12, 14, 'start', 'NONE', NULL, NULL, 'Initial value.', 'MANUAL');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (13, 14, 'limit', 'NONE', NULL, NULL, 'Final value.', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (64, 14, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (65, 14, 64, 1, 'KEYWORD', 0, NULL, 24);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (66, 14, 64, 2, 'PARAMETER', 0, NULL, 11, 9);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (67, 14, 64, 3, 'KEYWORD', 0, NULL, 16);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (68, 14, 64, 4, 'PARAMETER', 0, NULL, 12, 3);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (69, 14, 64, 5, 'KEYWORD', 0, NULL, 3);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (70, 14, 64, 6, 'PARAMETER', 0, NULL, 13, 3);
INSERT INTO form_action (form_id, action_id, coverage, notes) SELECT 14, id, 'PARTIAL', 'Step fixed at 1: there is no STEP' FROM action WHERE code = 'FLOW_FOR';
INSERT INTO entry_error (id, entry_id, form_id, parameter_id, error_code, operation, cause, verified, position) VALUES (90012, 14, NULL, NULL, 'OUT_OF_MEMORY', 'ADD', 'No room for a new control variable (done by LET). The 4 bytes added to a variable that already exists are not covered.', 0, 1);
INSERT INTO example (id, entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (90026, 14, 14, 1, 'Expressions as limits', 'Start and end can be expressions.', 'FOR I = D*10 TO D*200', NULL, 0, 'INFERRED');
INSERT INTO fact_source (id, table_name, row_id, row_key, source_id, page, location) VALUES (40046, 'example', last_insert_rowid(), NULL, 1, NULL, NULL);
INSERT INTO example (id, entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (90027, 14, 14, 2, 'Count from 1 to 3', 'The loop runs three times and prints the counter each time.', '10 FOR I=1 TO 3
20 PRINT I
30 NEXT I', '1
2
3', 0, 'INFERRED');

-- NEXT
INSERT INTO entry (id, layer_id, name, category_id, description, notes, usage_mode, no_errors, evidence) VALUES (15, 1, 'NEXT', 1, 'Increments the counter and goes back to the statement after FOR if it has not passed the end value.', 'Since the line to return to of a FOR loop is not kept on a stack, FOR loops that are not nested can be written without causing errors.', 'BOTH', 0, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, row_key, source_id, page, location) VALUES (40047, 'entry', 15, NULL, 1, NULL, 'App. II');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence) VALUES (15, 15, 1, NULL, NULL, 'NEXT a', NULL, NULL, NULL, NULL, NULL, NULL, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, row_key, source_id, page, location) VALUES (40048, 'syntax_form', 15, NULL, 1, NULL, 'App. II');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (14, 15, 'var', 'NONE', 'NEXT_WITHOUT_FOR', NULL, 'Loop control variable.', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (71, 15, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (72, 15, 71, 1, 'KEYWORD', 0, NULL, 30);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (73, 15, 71, 2, 'PARAMETER', 0, NULL, 14, 9);
INSERT INTO form_action (form_id, action_id, coverage, notes) SELECT 15, id, 'FULL', NULL FROM action WHERE code = 'FLOW_NEXT';
INSERT INTO entry_error (id, entry_id, form_id, parameter_id, error_code, operation, cause, verified, position) VALUES (90013, 15, NULL, NULL, 'VARIABLE_NOT_FOUND', 'ADD', 'The variable does not exist (LV-FIND).', 0, 1);
INSERT INTO example (id, entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (90028, 15, 15, 1, 'End of the loop', 'After the loop the counter is end+1.', '10 FOR I=1 TO 3
20 PRINT I
30 NEXT I
40 PRINT I', '1
2
3
4', 0, 'INFERRED');
INSERT INTO example (id, entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (90029, 15, 15, 2, 'NEXT without FOR', 'Report 1: I exists but is not the counter of an active FOR loop. If I did not exist at all the report would be 2 (variable not found).', '10 LET I=1
20 NEXT I', '1/20', 0, 'INFERRED');

-- STOP
INSERT INTO entry (id, layer_id, name, category_id, description, notes, usage_mode, no_errors, evidence) VALUES (16, 1, 'STOP', 1, 'Stops the program with code 9; CONTINUE resumes from the next line.', NULL, 'BOTH', 0, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, row_key, source_id, page, location) VALUES (40049, 'entry', 16, NULL, 1, NULL, 'App. II');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence) VALUES (16, 16, 1, NULL, NULL, 'STOP', NULL, NULL, NULL, NULL, NULL, NULL, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, row_key, source_id, page, location) VALUES (40050, 'syntax_form', 16, NULL, 1, NULL, 'App. II');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (74, 16, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (75, 16, 74, 1, 'KEYWORD', 0, NULL, 34);
INSERT INTO form_action (form_id, action_id, coverage, notes) SELECT 16, id, 'FULL', NULL FROM action WHERE code = 'FLOW_STOP';
INSERT INTO entry_error (id, entry_id, form_id, parameter_id, error_code, operation, cause, verified, position) VALUES (90014, 16, NULL, NULL, 'STOP', 'ADD', 'Always: it is the report STOP gives.', 0, 1);
INSERT INTO example (id, entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (90030, 16, 16, 1, 'Stop the program', 'CONTINUE would print {{B}}.', '10 PRINT "A"
20 STOP
30 PRINT "B"', 'A
9/20', 0, 'INFERRED');

-- DIM
INSERT INTO entry (id, layer_id, name, category_id, description, notes, usage_mode, no_errors, evidence) VALUES (17, 1, 'DIM', 1, 'Creates an array with subscripts from 0 to n.', 'If the array already exists, the new space is reserved but the old array is still used.', 'BOTH', 0, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, row_key, source_id, page, location) VALUES (40051, 'entry', 17, NULL, 1, NULL, 'App. II');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence) VALUES (17, 17, 1, NULL, 'The array name is a single letter; the array has size + 1 elements.', 'DIM a(n)', NULL, NULL, NULL, NULL, NULL, NULL, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, row_key, source_id, page, location) VALUES (40052, 'syntax_form', 17, NULL, 1, NULL, 'App. II');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (15, 17, 'array', 'NONE', NULL, NULL, 'Name of the array.', 'MANUAL');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (16, 17, 'size', 'NONE', NULL, NULL, 'Highest subscript of the dimension.', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (76, 17, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (77, 17, 76, 1, 'KEYWORD', 0, NULL, 22);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (78, 17, 76, 2, 'PARAMETER', 0, NULL, 15, 7);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (79, 17, 76, 3, 'KEYWORD', 1, NULL, 7);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (80, 17, 76, 4, 'PARAMETER', 1, NULL, 16, 3);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (81, 17, 76, 5, 'KEYWORD', 1, NULL, 6);
INSERT INTO form_action (form_id, action_id, coverage, notes) SELECT 17, id, 'PARTIAL', 'One dimension only, integers only' FROM action WHERE code = 'VAR_DIM';
INSERT INTO entry_error (id, entry_id, form_id, parameter_id, error_code, operation, cause, verified, position) VALUES (90015, 17, NULL, NULL, 'OUT_OF_MEMORY', 'ADD', 'No room for the array.', 0, 1);
INSERT INTO entry_error (id, entry_id, form_id, parameter_id, error_code, operation, cause, verified, position) VALUES (90016, 17, NULL, NULL, 'SUBSCRIPT_OUT_OF_RANGE', 'ADD', 'Size above 255 or negative (the high byte of the size must be 0).', 0, 2);
INSERT INTO example (id, entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (90031, 17, 17, 1, 'Array with a variable size', 'Creates array A with elements from A(0) to A(B).', 'DIM A(B)', NULL, 0, 'INFERRED');
INSERT INTO fact_source (id, table_name, row_id, row_key, source_id, page, location) VALUES (40053, 'example', last_insert_rowid(), NULL, 1, NULL, NULL);
INSERT INTO example (id, entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (90032, 17, 17, 2, 'Use an array', 'DIM A(5) gives the elements 0 to 5; the first and the last are set and added.', '10 DIM A(5)
20 LET A(0)=1
30 LET A(5)=6
40 PRINT A(0)+A(5)', '7', 0, 'INFERRED');
INSERT INTO example (id, entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (90033, 17, 17, 3, 'Negative size', 'Subscript out of range.', 'DIM A(-10)', '3/-2', 0, 'INFERRED');

-- CLEAR
INSERT INTO entry (id, layer_id, name, category_id, description, notes, usage_mode, no_errors, evidence) VALUES (18, 1, 'CLEAR', 1, 'Clears all variables.', NULL, 'BOTH', 1, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, row_key, source_id, page, location) VALUES (40054, 'entry', 18, NULL, 1, NULL, 'App. II');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence) VALUES (18, 18, 1, NULL, NULL, 'CLEAR', NULL, NULL, NULL, NULL, NULL, NULL, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, row_key, source_id, page, location) VALUES (40055, 'syntax_form', 18, NULL, 1, NULL, 'App. II');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (82, 18, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (83, 18, 82, 1, 'KEYWORD', 0, NULL, 39);
INSERT INTO form_action (form_id, action_id, coverage, notes) SELECT 18, id, 'FULL', NULL FROM action WHERE code = 'VAR_CLEAR';
INSERT INTO example (id, entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (90034, 18, 18, 1, 'Variables are lost', 'After CLEAR, A no longer exists: report 2, variable not found.', '10 LET A=5
20 CLEAR
30 PRINT A', '2/30', 0, 'INFERRED');

-- CLS
INSERT INTO entry (id, layer_id, name, category_id, description, notes, usage_mode, no_errors, evidence) VALUES (19, 1, 'CLS', 1, 'Clears the upper part of the screen.', NULL, 'BOTH', 1, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, row_key, source_id, page, location) VALUES (40056, 'entry', 19, NULL, 1, NULL, 'App. II');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence) VALUES (19, 19, 1, NULL, NULL, 'CLS', NULL, NULL, NULL, NULL, NULL, NULL, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, row_key, source_id, page, location) VALUES (40057, 'syntax_form', 19, NULL, 1, NULL, 'App. II');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (84, 19, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (85, 19, 84, 1, 'KEYWORD', 0, NULL, 21);
INSERT INTO form_action (form_id, action_id, coverage, notes) SELECT 19, id, 'FULL', NULL FROM action WHERE code = 'SCREEN_CLS';
INSERT INTO example (id, entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (90035, 19, 19, 1, 'Clear the screen', 'HELLO is printed and then cleared.', '10 PRINT "HELLO"
20 CLS', 'An empty screen.', 0, 'INFERRED');

-- POKE
INSERT INTO entry (id, layer_id, name, category_id, description, notes, usage_mode, no_errors, evidence) VALUES (20, 1, 'POKE', 1, 'Writes a byte to memory.', NULL, 'BOTH', 0, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, row_key, source_id, page, location) VALUES (40058, 'entry', 20, NULL, 1, NULL, 'App. II');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence) VALUES (20, 20, 1, NULL, 'The value is taken modulo 256.', 'POKE n,n', NULL, NULL, NULL, NULL, NULL, NULL, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, row_key, source_id, page, location) VALUES (40059, 'syntax_form', 20, NULL, 1, NULL, 'App. II');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (17, 20, 'address', 'NONE', NULL, NULL, 'Memory address.', 'MANUAL');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (18, 20, 'value', 'NONE', NULL, NULL, 'Byte to store.', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (86, 20, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (87, 20, 86, 1, 'KEYWORD', 0, NULL, 26);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (88, 20, 86, 2, 'PARAMETER', 0, NULL, 17, 3);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (89, 20, 86, 3, 'KEYWORD', 1, NULL, 5);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (90, 20, 86, 4, 'PARAMETER', 1, NULL, 18, 3);
INSERT INTO form_action (form_id, action_id, coverage, notes) SELECT 20, id, 'FULL', NULL FROM action WHERE code = 'MEM_POKE';
INSERT INTO example (id, entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (90036, 20, 20, 1, 'Write and read back a byte', 'A must be the address of a free memory location: 17000 is free with a short program and a small screen, but it depends on the memory fitted and on the program.', '10 LET A=17000
20 POKE A,123
30 PRINT PEEK(A)', '123', 0, 'INFERRED');

-- RANDOMISE
INSERT INTO entry (id, layer_id, name, category_id, description, notes, usage_mode, no_errors, evidence) VALUES (21, 1, 'RANDOMISE', 1, 'Seeds the random number generator.', 'Sets the seed n of the pseudo-random generator used by RND (the algorithm is in the notes of RND). A negative seed is read as an unsigned 16-bit number: RANDOMISE -5 is the same as a seed of 65531.', 'BOTH', 0, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, row_key, source_id, page, location) VALUES (40060, 'entry', 21, NULL, 1, NULL, 'App. II');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence) VALUES (21, 21, 1, NULL, 'Without an argument, or with 0, the video frame counter is used.', 'RANDOMISE n', NULL, NULL, NULL, NULL, NULL, NULL, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, row_key, source_id, page, location) VALUES (40061, 'syntax_form', 21, NULL, 1, NULL, 'App. II');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (19, 21, 'seed', 'NONE', NULL, NULL, 'Value that starts the random sequence.', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (91, 21, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (92, 21, 91, 1, 'KEYWORD', 0, NULL, 28);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (93, 21, 91, 2, 'OPTIONAL', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (94, 21, 93, 1, 'PARAMETER', 0, NULL, 19, 3);
INSERT INTO form_action (form_id, action_id, coverage, notes) SELECT 21, id, 'FULL', NULL FROM action WHERE code = 'RND_SEED';
INSERT INTO example (id, entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (90037, 21, 21, 1, 'Same numbers every time', 'The same seed gives the same sequence of random numbers at every run.', '10 RANDOMISE 1
20 PRINT RND(100)', 'The same number every time the program is run.', 0, 'INFERRED');
INSERT INTO example (id, entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (90038, 21, 21, 2, 'Different numbers', 'Without an argument the seed comes from the video frame counter.', '10 RANDOMISE
20 PRINT RND(100)', 'A different number at each run.', 0, 'INFERRED');
INSERT INTO example (id, entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (90039, 21, 21, 3, 'Negative seed', '-5 is used as the seed 65531.', '10 RANDOMISE -5
20 PRINT RND(100)
30 GO TO 20', '100
46
21
70
30
36
43
71
…', 0, 'INFERRED');

-- REM
INSERT INTO entry (id, layer_id, name, category_id, description, notes, usage_mode, no_errors, evidence) VALUES (22, 1, 'REM', 1, 'Comment: it has no effect.', '**Bug**: a REM with no text after it swallows the next line. The first character met after REM, here the end of the line, is skipped without being compared, and the search for the end of the comment goes on through the next program line, whose line number is skipped too (seen on the machine). The next line is therefore never executed (and not even syntax-checked as a line of its own). The search stops early only if the value 118 is met in that line number, i.e. when its low byte is 118 (lines 118, 374, 630...). With text after REM the bug does not appear (run on our emulator, not on a real machine).', 'BOTH', 1, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, row_key, source_id, page, location) VALUES (40062, 'entry', 22, NULL, 1, NULL, 'App. II');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence) VALUES (22, 22, 1, NULL, NULL, 'REM any text', NULL, NULL, NULL, NULL, NULL, NULL, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, row_key, source_id, page, location) VALUES (40063, 'syntax_form', 22, NULL, 1, NULL, 'App. II');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (20, 22, 'text', 'NONE', NULL, NULL, 'Comment ignored by the interpreter.', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (95, 22, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (96, 22, 95, 1, 'KEYWORD', 0, NULL, 40);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (97, 22, 95, 2, 'OPTIONAL', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (98, 22, 97, 1, 'PARAMETER', 0, NULL, 20, 10);
INSERT INTO form_action (form_id, action_id, coverage, notes) SELECT 22, id, 'FULL', NULL FROM action WHERE code = 'PROG_REM';
INSERT INTO example (id, entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (90040, 22, 22, 1, 'Comment', 'The line has no effect.', '10 REM GUESS THE NUMBER', NULL, 0, 'INFERRED');
INSERT INTO example (id, entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (90041, 22, 22, 2, 'REM with no text', 'Only {{A}} is printed: the empty REM at line 20 swallows line 30 (ROM bug, see the notes). By the ROM, with `20 REM X` the program prints {{A}} and {{B}}. Program written by the editor.', '10 PRINT "A"
20 REM
30 PRINT "B"', 'A
0/20', 0, 'INFERRED');

-- ABS
INSERT INTO entry (id, layer_id, name, category_id, description, notes, usage_mode, no_errors, evidence) VALUES (23, 1, 'ABS', 3, 'Absolute value.', '`ABS(-32768)` cannot be typed, because the syntax check rejects the number 32768, but an expression can reach that value: `ABS(-32767-1)` wrongly gives -32768, without any error. This is a bug of the ROM: the returned value stays 0 to 32767 for every other argument.', 'BOTH', 0, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, row_key, source_id, page, location) VALUES (40064, 'entry', 23, NULL, 1, NULL, 'App. II');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence) VALUES (23, 23, 1, NULL, NULL, 'ABS(n)', 1, 0, 32767, NULL, NULL, NULL, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, row_key, source_id, page, location) VALUES (40065, 'syntax_form', 23, NULL, 1, NULL, 'App. II');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (21, 23, 'expr', 'NONE', NULL, NULL, 'Numeric expression the function is applied to.', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (99, 23, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (100, 23, 99, 1, 'KEYWORD', 0, NULL, 41);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (101, 23, 99, 2, 'KEYWORD', 1, NULL, 7);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (102, 23, 99, 3, 'PARAMETER', 1, NULL, 21, 3);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (103, 23, 99, 4, 'KEYWORD', 1, NULL, 6);
INSERT INTO form_action (form_id, action_id, coverage, notes) SELECT 23, id, 'FULL', NULL FROM action WHERE code = 'MATH_ABS';
INSERT INTO example (id, entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (90042, 23, 23, 1, 'Absolute value', 'The absolute value of -5 is 5.', 'PRINT ABS(-5)', '5', 0, 'INFERRED');
INSERT INTO example (id, entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (90043, 23, 23, 2, 'The value -32768', 'Wrong result, without any error.', 'PRINT ABS(-32767-1)', '-32768', 0, 'INFERRED');

-- CHR$
INSERT INTO entry (id, layer_id, name, category_id, description, notes, usage_mode, no_errors, evidence) VALUES (24, 1, 'CHR$', 3, 'Character with the given code.', NULL, 'BOTH', 0, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, row_key, source_id, page, location) VALUES (40066, 'entry', 24, NULL, 1, NULL, 'App. II');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence) VALUES (24, 24, 1, NULL, 'The code is taken modulo 256: `CHR$(256+38)` is `CHR$(38)`. CHR$(1) gives the empty string; CHR$(212) gives the quote.', 'CHR$(n)', 2, NULL, NULL, NULL, NULL, NULL, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, row_key, source_id, page, location) VALUES (40067, 'syntax_form', 24, NULL, 1, NULL, 'App. II');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (22, 24, 'code', 'NONE', NULL, NULL, 'Character code.', 'INFERRED');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (104, 24, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (105, 24, 104, 1, 'KEYWORD', 0, NULL, 42);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (106, 24, 104, 2, 'KEYWORD', 1, NULL, 7);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (107, 24, 104, 3, 'PARAMETER', 1, NULL, 22, 3);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (108, 24, 104, 4, 'KEYWORD', 1, NULL, 6);
INSERT INTO form_conversion (form_id, from_standard_type_id, to_standard_type_id, mode, notes, evidence) VALUES (24, 3, 9, 'CODE', 'The ZX80 character set, not ASCII; the code is taken modulo 256.', 'INFERRED');
INSERT INTO form_action (form_id, action_id, coverage, notes) SELECT 24, id, 'FULL', 'The ZX80''s own character set, not ASCII' FROM action WHERE code = 'STR_CHR';
INSERT INTO entry_error (id, entry_id, form_id, parameter_id, error_code, operation, cause, verified, position) VALUES (90017, 24, NULL, NULL, 'OUT_OF_MEMORY', 'ADD', 'No room in the workspace for the result: the function returns the empty string and the report is given when the statement ends.', 0, 1);
INSERT INTO example (id, entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (90044, 24, 24, 1, 'Character from its code', 'In the ZX80 character set A has code 38.', 'PRINT CHR$(38)', 'A', 0, 'INFERRED');
INSERT INTO example (id, entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (90045, 24, 24, 2, 'Codes above 255', 'The code is taken modulo 256.', 'PRINT CHR$(256+38)', 'A', 0, 'INFERRED');

-- CODE
INSERT INTO entry (id, layer_id, name, category_id, description, notes, usage_mode, no_errors, evidence) VALUES (25, 1, 'CODE', 3, 'Code of the first character of a string.', '`CODE("")` gives 1, the code of the string terminator.', 'BOTH', 0, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, row_key, source_id, page, location) VALUES (40068, 'entry', 25, NULL, 1, NULL, 'App. II');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence) VALUES (25, 25, 1, NULL, NULL, 'CODE(s)', 1, 0, 255, NULL, NULL, NULL, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, row_key, source_id, page, location) VALUES (40069, 'syntax_form', 25, NULL, 1, NULL, 'App. II');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (23, 25, 'string', 'NONE', NULL, NULL, 'String to examine.', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (109, 25, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (110, 25, 109, 1, 'KEYWORD', 0, NULL, 43);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (111, 25, 109, 2, 'KEYWORD', 1, NULL, 7);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (112, 25, 109, 3, 'PARAMETER', 1, NULL, 23, 4);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (113, 25, 109, 4, 'KEYWORD', 1, NULL, 6);
INSERT INTO form_conversion (form_id, from_standard_type_id, to_standard_type_id, mode, notes, evidence) VALUES (25, 9, 3, 'CODE', 'Code of the first character in the ZX80 character set; the empty string gives 1.', 'INFERRED');
INSERT INTO form_action (form_id, action_id, coverage, notes) SELECT 25, id, 'FULL', 'The ZX80''s own character set, not ASCII' FROM action WHERE code = 'STR_CODE';
INSERT INTO example (id, entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (90046, 25, 25, 1, 'Code of a character', 'The letter A has code 38 in the ZX80 character set, which is not ASCII.', 'PRINT CODE("A")', '38', 0, 'INFERRED');
INSERT INTO example (id, entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (90047, 25, 25, 2, 'Only the first character counts', 'Z has code 63.', 'PRINT CODE("ZX80")', '63', 0, 'INFERRED');
INSERT INTO example (id, entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (90048, 25, 25, 3, 'Empty string', 'The code of the string terminator.', 'PRINT CODE("")', '1', 0, 'INFERRED');

-- PEEK
INSERT INTO entry (id, layer_id, name, category_id, description, notes, usage_mode, no_errors, evidence) VALUES (26, 1, 'PEEK', 3, 'Byte stored at the given address.', NULL, 'BOTH', 0, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, row_key, source_id, page, location) VALUES (40070, 'entry', 26, NULL, 1, NULL, 'App. II');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence) VALUES (26, 26, 1, NULL, NULL, 'PEEK(n)', 1, 0, 255, NULL, NULL, NULL, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, row_key, source_id, page, location) VALUES (40071, 'syntax_form', 26, NULL, 1, NULL, 'App. II');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (24, 26, 'address', 'NONE', NULL, NULL, 'Memory address read.', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (114, 26, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (115, 26, 114, 1, 'KEYWORD', 0, NULL, 44);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (116, 26, 114, 2, 'KEYWORD', 1, NULL, 7);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (117, 26, 114, 3, 'PARAMETER', 1, NULL, 24, 3);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (118, 26, 114, 4, 'KEYWORD', 1, NULL, 6);
INSERT INTO form_action (form_id, action_id, coverage, notes) SELECT 26, id, 'FULL', NULL FROM action WHERE code = 'MEM_PEEK';
INSERT INTO example (id, entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (90049, 26, 26, 1, 'Read a byte', '16384 is the first address of the RAM, where the system variables are.', 'PRINT PEEK(16384)', 'A number from 0 to 255.', 0, 'INFERRED');

-- RND
INSERT INTO entry (id, layer_id, name, category_id, description, notes, usage_mode, no_errors, evidence) VALUES (27, 1, 'RND', 3, 'Random integer.', 'Algorithm (compared with the sequences of `RANDOMISE 5` with `RND(100)` and `RND(-10)`, and of `RANDOMISE -5`):

1. Let n be the seed of the pseudo-random generator (a negative seed is read as an unsigned 16-bit number: -5 becomes 65531).
2. If n = 0, let n = 65536.
3. Let `m = (n*77) MOD 65537`.
4. If m = 65536, let m = 0.
5. `RND(x)` gives `u*m/65536 + 1` (integer division), where u is x read as an unsigned 16-bit number (`x AND 65535`: -10 becomes 65526); the result is read as a signed 16-bit integer.
6. Let n = m and go back to step 2.', 'BOTH', 0, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, row_key, source_id, page, location) VALUES (40072, 'entry', 27, NULL, 1, NULL, 'App. II');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence) VALUES (27, 27, 1, NULL, 'With n>0 the result goes from 1 to n; with n<0 it goes from 1 to 32767 or from -32768 to n (see the algorithm in the notes); with n=0 it is 1.', 'RND(n)', 1, NULL, NULL, NULL, NULL, NULL, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, row_key, source_id, page, location) VALUES (40073, 'syntax_form', 27, NULL, 1, NULL, 'App. II');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (25, 27, 'expr', 'NONE', NULL, NULL, 'Numeric expression the function is applied to.', 'INFERRED');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (119, 27, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (120, 27, 119, 1, 'KEYWORD', 0, NULL, 45);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (121, 27, 119, 2, 'KEYWORD', 1, NULL, 7);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (122, 27, 119, 3, 'PARAMETER', 1, NULL, 25, 3);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (123, 27, 119, 4, 'KEYWORD', 1, NULL, 6);
INSERT INTO form_action (form_id, action_id, coverage, notes) SELECT 27, id, 'FULL', 'Integer from 1 to n' FROM action WHERE code = 'RND_VALUE';
INSERT INTO example (id, entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (90050, 27, 27, 1, 'Throw a die', 'RND(6) gives a whole number from 1 to 6, like a die.', 'PRINT RND(6)', 'A number from 1 to 6.', 0, 'INFERRED');
INSERT INTO example (id, entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (90051, 27, 27, 2, 'A known sequence', 'With the same seed the sequence is always the same; it follows the algorithm in the notes.', '10 RANDOMISE 5
20 PRINT RND(100)
30 GO TO 20', '1
46
84
93
10
4
82
59
69
86
16
90
54
27
69
97
94
97
62
45
92
54
52
…', 0, 'INFERRED');
INSERT INTO example (id, entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (90052, 27, 27, 3, 'Negative argument', '-10 is used as 65526: the results go from 1 to 32767 or from -32768 to -10.', '10 RANDOMISE 5
20 PRINT RND(-10)
30 GO TO 20', '385
29641
-11137
-5037
5989
2394
-12280
-27507
-20552
-9238
10119
-7211
-30416
17606
-20466
-2617
-4290
-2037
-25164
28863
-5507
-30205
-31686
…', 0, 'INFERRED');

-- STR$
INSERT INTO entry (id, layer_id, name, category_id, description, notes, usage_mode, no_errors, evidence) VALUES (28, 1, 'STR$', 3, 'Number converted to a decimal string (1 to 6 characters, including any minus sign).', NULL, 'BOTH', 0, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, row_key, source_id, page, location) VALUES (40074, 'entry', 28, NULL, 1, NULL, 'App. II');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence) VALUES (28, 28, 1, NULL, NULL, 'STR$(n)', 2, NULL, NULL, NULL, NULL, NULL, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, row_key, source_id, page, location) VALUES (40075, 'syntax_form', 28, NULL, 1, NULL, 'App. II');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (26, 28, 'number', 'NONE', NULL, NULL, 'Number to convert.', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (124, 28, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (125, 28, 124, 1, 'KEYWORD', 0, NULL, 46);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (126, 28, 124, 2, 'KEYWORD', 1, NULL, 7);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (127, 28, 124, 3, 'PARAMETER', 1, NULL, 26, 3);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (128, 28, 124, 4, 'KEYWORD', 1, NULL, 6);
INSERT INTO form_conversion (form_id, from_standard_type_id, to_standard_type_id, mode, notes, evidence) VALUES (28, 3, 9, 'FORMAT', 'Decimal digits, with a minus sign for a negative number.', 'INFERRED');
INSERT INTO form_action (form_id, action_id, coverage, notes) SELECT 28, id, 'FULL', NULL FROM action WHERE code = 'STR_FROM_NUM';
INSERT INTO entry_error (id, entry_id, form_id, parameter_id, error_code, operation, cause, verified, position) VALUES (90018, 28, NULL, NULL, 'OUT_OF_MEMORY', 'ADD', 'No room in the workspace for the result: the function returns the empty string and the report is given when the statement ends.', 0, 1);
INSERT INTO example (id, entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (90053, 28, 28, 1, 'Number to string', 'Gives the string "1234".', 'STR$(1234)', NULL, 0, 'INFERRED');
INSERT INTO fact_source (id, table_name, row_id, row_key, source_id, page, location) VALUES (40076, 'example', last_insert_rowid(), NULL, 1, NULL, NULL);
INSERT INTO example (id, entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (90054, 28, 28, 2, 'Negative number', 'The minus sign is part of the string.', 'PRINT STR$(-56)', '-56', 0, 'INFERRED');

-- TL$
INSERT INTO entry (id, layer_id, name, category_id, description, notes, usage_mode, no_errors, evidence) VALUES (29, 1, 'TL$', 3, 'The string without its first character.', '`TL$("")` gives the empty string, without any error.', 'BOTH', 0, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, row_key, source_id, page, location) VALUES (40077, 'entry', 29, NULL, 1, NULL, 'App. II');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence) VALUES (29, 29, 1, NULL, NULL, 'TL$(s)', 2, NULL, NULL, NULL, NULL, NULL, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, row_key, source_id, page, location) VALUES (40078, 'syntax_form', 29, NULL, 1, NULL, 'App. II');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (27, 29, 'string', 'NONE', NULL, NULL, 'String whose first character is removed.', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (129, 29, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (130, 29, 129, 1, 'KEYWORD', 0, NULL, 47);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (131, 29, 129, 2, 'KEYWORD', 1, NULL, 7);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (132, 29, 129, 3, 'PARAMETER', 1, NULL, 27, 4);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (133, 29, 129, 4, 'KEYWORD', 1, NULL, 6);
INSERT INTO form_action (form_id, action_id, coverage, notes) SELECT 29, id, 'PARTIAL', 'Only removes the first character' FROM action WHERE code = 'STR_SUBSTRING';
INSERT INTO example (id, entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (90055, 29, 29, 1, 'Remove the first character', 'TL$ returns the string without its first character.', 'PRINT TL$("ZX80")', 'X80', 0, 'INFERRED');
INSERT INTO example (id, entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (90056, 29, 29, 2, 'Empty string', 'The result is the empty string.', 'PRINT TL$("")', 'An empty line.', 0, 'INFERRED');

-- USR
INSERT INTO entry (id, layer_id, name, category_id, description, notes, usage_mode, no_errors, evidence) VALUES (30, 1, 'USR', 3, 'Calls a machine code routine and returns its value.', NULL, 'BOTH', 0, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, row_key, source_id, page, location) VALUES (40079, 'entry', 30, NULL, 1, NULL, 'App. II');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence) VALUES (30, 30, 1, NULL, NULL, 'USR(n)', 1, NULL, NULL, NULL, NULL, NULL, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, row_key, source_id, page, location) VALUES (40080, 'syntax_form', 30, NULL, 1, NULL, 'App. II');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (28, 30, 'address', 'NONE', NULL, NULL, 'Address of the machine-code routine.', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (134, 30, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (135, 30, 134, 1, 'KEYWORD', 0, NULL, 48);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (136, 30, 134, 2, 'KEYWORD', 1, NULL, 7);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (137, 30, 134, 3, 'PARAMETER', 1, NULL, 28, 3);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (138, 30, 134, 4, 'KEYWORD', 1, NULL, 6);
INSERT INTO form_action (form_id, action_id, coverage, notes) SELECT 30, id, 'FULL', 'Returns HL, or n if HL does not change' FROM action WHERE code = 'MEM_CALL';
INSERT INTO example (id, entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (90057, 30, 30, 1, 'Call machine code', 'The four bytes are the routine LD HL,100 and RET, and USR returns the value left in HL, here 100.', '10 POKE 17000,33
20 POKE 17001,100
30 POKE 17002,0
40 POKE 17003,201
50 PRINT USR(17000)', '100', 0, 'INFERRED');

-- **
INSERT INTO entry (id, layer_id, name, category_id, description, notes, usage_mode, no_errors, evidence) VALUES (31, 1, '**', 4, 'Raise to a power.', NULL, 'BOTH', 0, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, row_key, source_id, page, location) VALUES (40081, 'entry', 31, NULL, 1, NULL, 'App. II');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence) VALUES (31, 31, 1, NULL, NULL, NULL, 1, NULL, NULL, 10, 'LEFT', 1, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, row_key, source_id, page, location) VALUES (40082, 'syntax_form', 31, NULL, 1, NULL, 'App. II');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (29, 31, 'left', 'NONE', NULL, NULL, 'Left operand.', 'MANUAL');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (30, 31, 'right', 'NONE', NULL, NULL, 'Right operand.', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (139, 31, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (140, 31, 139, 1, 'PARAMETER', 0, NULL, 29, 3);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (141, 31, 139, 2, 'KEYWORD', 0, NULL, 15);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (142, 31, 139, 3, 'PARAMETER', 0, NULL, 30, 3);
INSERT INTO form_action (form_id, action_id, coverage, notes) SELECT 31, id, 'FULL', NULL FROM action WHERE code = 'OP_POWER';
INSERT INTO entry_error (id, entry_id, form_id, parameter_id, error_code, operation, cause, verified, position) VALUES (90019, 31, NULL, NULL, 'OVERFLOW', 'ADD', 'Negative exponent (even 1 ** -1), or a partial product outside the range.', 0, 1);
INSERT INTO example (id, entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (90058, 31, 31, 1, 'Power', 'Two to the power of ten.', 'PRINT 2**10', '1024', 0, 'INFERRED');
INSERT INTO example (id, entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (90059, 31, 31, 2, 'Overflow', '32768 is out of range: report 6, overflow.', '10 PRINT 2**15', '6/10', 0, 'INFERRED');

-- -
INSERT INTO entry (id, layer_id, name, category_id, description, notes, usage_mode, no_errors, evidence) VALUES (32, 1, '-', 4, 'Change of sign and subtraction.', NULL, 'BOTH', 0, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, row_key, source_id, page, location) VALUES (40083, 'entry', 32, NULL, 1, NULL, 'App. II');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence) VALUES (32, 32, 1, 'Change of sign', NULL, NULL, 1, NULL, NULL, 9, 'NONE', 9, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, row_key, source_id, page, location) VALUES (40084, 'syntax_form', 32, NULL, 1, NULL, 'App. II');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (31, 32, 'operand', 'NONE', NULL, NULL, 'Operand of a unary operator.', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (143, 32, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (144, 32, 143, 1, 'KEYWORD', 0, NULL, 9);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (145, 32, 143, 2, 'PARAMETER', 1, NULL, 31, 3);
INSERT INTO form_action (form_id, action_id, coverage, notes) SELECT 32, id, 'FULL', NULL FROM action WHERE code = 'OP_NEG';
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence) VALUES (33, 32, 2, 'Subtraction', NULL, NULL, 1, NULL, NULL, 6, 'LEFT', 1, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, row_key, source_id, page, location) VALUES (40085, 'syntax_form', 33, NULL, 1, NULL, 'App. II');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (32, 33, 'left', 'NONE', NULL, NULL, 'Left operand.', 'MANUAL');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (33, 33, 'right', 'NONE', NULL, NULL, 'Right operand.', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (146, 33, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (147, 33, 146, 1, 'PARAMETER', 0, NULL, 32, 3);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (148, 33, 146, 2, 'KEYWORD', 0, NULL, 9);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (149, 33, 146, 3, 'PARAMETER', 0, NULL, 33, 3);
INSERT INTO form_action (form_id, action_id, coverage, notes) SELECT 33, id, 'FULL', NULL FROM action WHERE code = 'OP_SUB';
INSERT INTO example (id, entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (90060, 32, 32, 1, 'Change of sign', 'The minus sign before a number changes its sign.', 'PRINT -5', '-5', 0, 'INFERRED');
INSERT INTO example (id, entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (90061, 32, 33, 2, 'Subtraction', 'Ten minus three.', 'PRINT 10-3', '7', 0, 'INFERRED');

-- *
INSERT INTO entry (id, layer_id, name, category_id, description, notes, usage_mode, no_errors, evidence) VALUES (33, 1, '*', 4, 'Multiplication.', NULL, 'BOTH', 0, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, row_key, source_id, page, location) VALUES (40086, 'entry', 33, NULL, 1, NULL, 'App. II');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence) VALUES (34, 33, 1, NULL, NULL, NULL, 1, NULL, NULL, 8, 'LEFT', 1, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, row_key, source_id, page, location) VALUES (40087, 'syntax_form', 34, NULL, 1, NULL, 'App. II');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (34, 34, 'left', 'NONE', NULL, NULL, 'Left operand.', 'MANUAL');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (35, 34, 'right', 'NONE', NULL, NULL, 'Right operand.', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (150, 34, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (151, 34, 150, 1, 'PARAMETER', 0, NULL, 34, 3);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (152, 34, 150, 2, 'KEYWORD', 0, NULL, 11);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (153, 34, 150, 3, 'PARAMETER', 0, NULL, 35, 3);
INSERT INTO form_action (form_id, action_id, coverage, notes) SELECT 34, id, 'FULL', NULL FROM action WHERE code = 'OP_MUL';
INSERT INTO example (id, entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (90062, 33, 34, 1, 'Multiplication', 'Six times seven.', 'PRINT 6*7', '42', 0, 'INFERRED');

-- /
INSERT INTO entry (id, layer_id, name, category_id, description, notes, usage_mode, no_errors, evidence) VALUES (34, 1, '/', 4, 'Integer division, truncated towards zero.', NULL, 'BOTH', 0, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, row_key, source_id, page, location) VALUES (40088, 'entry', 34, NULL, 1, NULL, 'App. II');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence) VALUES (35, 34, 1, NULL, NULL, NULL, 1, NULL, NULL, 7, 'LEFT', 1, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, row_key, source_id, page, location) VALUES (40089, 'syntax_form', 35, NULL, 1, NULL, 'App. II');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (36, 35, 'left', 'NONE', NULL, NULL, 'Left operand.', 'MANUAL');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (37, 35, 'right', 'NONE', NULL, NULL, 'Right operand.', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (154, 35, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (155, 35, 154, 1, 'PARAMETER', 0, NULL, 36, 3);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (156, 35, 154, 2, 'KEYWORD', 0, NULL, 12);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (157, 35, 154, 3, 'PARAMETER', 0, NULL, 37, 3);
INSERT INTO form_action (form_id, action_id, coverage, notes) SELECT 35, id, 'PARTIAL', 'Integer division only' FROM action WHERE code = 'OP_DIV';
INSERT INTO entry_error (id, entry_id, form_id, parameter_id, error_code, operation, cause, verified, position) VALUES (90020, 34, NULL, NULL, 'OVERFLOW', 'ADD', 'Division by zero.', 0, 1);
INSERT INTO example (id, entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (90063, 34, 35, 1, 'Integer division', 'The result is truncated.', 'PRINT 7/2', '3', 0, 'INFERRED');
INSERT INTO example (id, entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (90064, 34, 35, 2, 'Truncated towards zero', 'The quotient -3.5 is cut towards zero, not rounded down.', 'PRINT -7/2', '-3', 0, 'INFERRED');
INSERT INTO example (id, entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (90065, 34, 35, 3, 'Division by zero', 'Overflow.', 'PRINT 1/0', '6/-2', 0, 'INFERRED');

-- +
INSERT INTO entry (id, layer_id, name, category_id, description, notes, usage_mode, no_errors, evidence) VALUES (35, 1, '+', 4, 'Addition.', NULL, 'BOTH', 0, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, row_key, source_id, page, location) VALUES (40090, 'entry', 35, NULL, 1, NULL, 'App. II');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence) VALUES (36, 35, 1, NULL, NULL, NULL, 1, NULL, NULL, 6, 'LEFT', 1, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, row_key, source_id, page, location) VALUES (40091, 'syntax_form', 36, NULL, 1, NULL, 'App. II');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (38, 36, 'left', 'NONE', NULL, NULL, 'Left operand.', 'MANUAL');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (39, 36, 'right', 'NONE', NULL, NULL, 'Right operand.', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (158, 36, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (159, 36, 158, 1, 'PARAMETER', 0, NULL, 38, 3);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (160, 36, 158, 2, 'KEYWORD', 0, NULL, 10);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (161, 36, 158, 3, 'PARAMETER', 0, NULL, 39, 3);
INSERT INTO form_action (form_id, action_id, coverage, notes) SELECT 36, id, 'FULL', NULL FROM action WHERE code = 'OP_ADD';
INSERT INTO example (id, entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (90066, 35, 36, 1, 'Addition', 'Two plus three.', 'PRINT 2+3', '5', 0, 'INFERRED');

-- =
INSERT INTO entry (id, layer_id, name, category_id, description, notes, usage_mode, no_errors, evidence) VALUES (36, 1, '=', 4, 'Equal: -1 if true, 0 if false.', NULL, 'BOTH', 0, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, row_key, source_id, page, location) VALUES (40092, 'entry', 36, NULL, 1, NULL, 'App. II');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence) VALUES (37, 36, 1, 'Between numbers', NULL, NULL, 1, -1, 0, 5, 'LEFT', 6, 'INFERRED');
INSERT INTO fact_source (id, table_name, row_id, row_key, source_id, page, location) VALUES (40093, 'syntax_form', 37, NULL, 1, NULL, 'App. II');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (40, 37, 'left', 'NONE', NULL, NULL, 'Left operand.', 'MANUAL');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (41, 37, 'right', 'NONE', NULL, NULL, 'Right operand.', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (162, 37, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (163, 37, 162, 1, 'PARAMETER', 0, NULL, 40, 3);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (164, 37, 162, 2, 'KEYWORD', 0, NULL, 16);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (165, 37, 162, 3, 'PARAMETER', 0, NULL, 41, 3);
INSERT INTO form_action (form_id, action_id, coverage, notes) SELECT 37, id, 'FULL', NULL FROM action WHERE code = 'OP_EQ';
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence) VALUES (38, 36, 2, 'Between strings', NULL, 's=s', 1, -1, 0, 5, 'LEFT', 6, 'INFERRED');
INSERT INTO fact_source (id, table_name, row_id, row_key, source_id, page, location) VALUES (40094, 'syntax_form', 38, NULL, 1, NULL, 'App. II');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (42, 38, 'left', 'NONE', NULL, NULL, 'Left operand.', 'MANUAL');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (43, 38, 'right', 'NONE', NULL, NULL, 'Right operand.', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (166, 38, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (167, 38, 166, 1, 'PARAMETER', 0, NULL, 42, 4);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (168, 38, 166, 2, 'KEYWORD', 0, NULL, 16);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (169, 38, 166, 3, 'PARAMETER', 0, NULL, 43, 4);
INSERT INTO form_action (form_id, action_id, coverage, notes) SELECT 38, id, 'FULL', NULL FROM action WHERE code = 'OP_STR_EQ';
INSERT INTO example (id, entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (90067, 36, 37, 1, 'Equal numbers', 'True gives -1.', 'PRINT 2=2', '-1', 0, 'INFERRED');
INSERT INTO example (id, entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (90068, 36, 38, 2, 'Equal strings', 'Two equal strings give -1, which stands for true.', '10 LET A$="YES"
20 PRINT A$="YES"', '-1', 0, 'INFERRED');

-- >
INSERT INTO entry (id, layer_id, name, category_id, description, notes, usage_mode, no_errors, evidence) VALUES (37, 1, '>', 4, 'Greater than: -1 if true, 0 if false.', NULL, 'BOTH', 0, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, row_key, source_id, page, location) VALUES (40095, 'entry', 37, NULL, 1, NULL, 'App. II');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence) VALUES (39, 37, 1, 'Between numbers', NULL, NULL, 1, -1, 0, 5, 'LEFT', 6, 'INFERRED');
INSERT INTO fact_source (id, table_name, row_id, row_key, source_id, page, location) VALUES (40096, 'syntax_form', 39, NULL, 1, NULL, 'App. II');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (44, 39, 'left', 'NONE', NULL, NULL, 'Left operand.', 'MANUAL');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (45, 39, 'right', 'NONE', NULL, NULL, 'Right operand.', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (170, 39, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (171, 39, 170, 1, 'PARAMETER', 0, NULL, 44, 3);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (172, 39, 170, 2, 'KEYWORD', 0, NULL, 17);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (173, 39, 170, 3, 'PARAMETER', 0, NULL, 45, 3);
INSERT INTO form_action (form_id, action_id, coverage, notes) SELECT 39, id, 'FULL', NULL FROM action WHERE code = 'OP_GT';
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence) VALUES (40, 37, 2, 'Between strings', NULL, 's>s', 1, -1, 0, 5, 'LEFT', 6, 'INFERRED');
INSERT INTO fact_source (id, table_name, row_id, row_key, source_id, page, location) VALUES (40097, 'syntax_form', 40, NULL, 1, NULL, 'App. II');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (46, 40, 'left', 'NONE', NULL, NULL, 'Left operand.', 'MANUAL');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (47, 40, 'right', 'NONE', NULL, NULL, 'Right operand.', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (174, 40, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (175, 40, 174, 1, 'PARAMETER', 0, NULL, 46, 4);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (176, 40, 174, 2, 'KEYWORD', 0, NULL, 17);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (177, 40, 174, 3, 'PARAMETER', 0, NULL, 47, 4);
INSERT INTO form_action (form_id, action_id, coverage, notes) SELECT 40, id, 'FULL', NULL FROM action WHERE code = 'OP_STR_GT';
INSERT INTO example (id, entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (90069, 37, 39, 1, 'Greater than', 'True gives -1.', 'PRINT 3>2', '-1', 0, 'INFERRED');
INSERT INTO example (id, entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (90070, 37, 39, 2, 'Chained comparisons', '(3>2)>1 means -1>1, which is false.', 'PRINT 3>2>1', '0', 0, 'INFERRED');
INSERT INTO example (id, entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (90071, 37, 40, 3, 'Between strings', 'B comes after A in the character set, so the comparison is true.', '10 LET A$="B"
20 PRINT A$>"A"', '-1', 0, 'INFERRED');

-- <
INSERT INTO entry (id, layer_id, name, category_id, description, notes, usage_mode, no_errors, evidence) VALUES (38, 1, '<', 4, 'Less than: -1 if true, 0 if false.', NULL, 'BOTH', 0, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, row_key, source_id, page, location) VALUES (40098, 'entry', 38, NULL, 1, NULL, 'App. II');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence) VALUES (41, 38, 1, 'Between numbers', NULL, NULL, 1, -1, 0, 5, 'LEFT', 6, 'INFERRED');
INSERT INTO fact_source (id, table_name, row_id, row_key, source_id, page, location) VALUES (40099, 'syntax_form', 41, NULL, 1, NULL, 'App. II');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (48, 41, 'left', 'NONE', NULL, NULL, 'Left operand.', 'MANUAL');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (49, 41, 'right', 'NONE', NULL, NULL, 'Right operand.', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (178, 41, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (179, 41, 178, 1, 'PARAMETER', 0, NULL, 48, 3);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (180, 41, 178, 2, 'KEYWORD', 0, NULL, 18);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (181, 41, 178, 3, 'PARAMETER', 0, NULL, 49, 3);
INSERT INTO form_action (form_id, action_id, coverage, notes) SELECT 41, id, 'FULL', NULL FROM action WHERE code = 'OP_LT';
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence) VALUES (42, 38, 2, 'Between strings', NULL, 's<s', 1, -1, 0, 5, 'LEFT', 6, 'INFERRED');
INSERT INTO fact_source (id, table_name, row_id, row_key, source_id, page, location) VALUES (40100, 'syntax_form', 42, NULL, 1, NULL, 'App. II');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (50, 42, 'left', 'NONE', NULL, NULL, 'Left operand.', 'MANUAL');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (51, 42, 'right', 'NONE', NULL, NULL, 'Right operand.', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (182, 42, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (183, 42, 182, 1, 'PARAMETER', 0, NULL, 50, 4);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (184, 42, 182, 2, 'KEYWORD', 0, NULL, 18);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (185, 42, 182, 3, 'PARAMETER', 0, NULL, 51, 4);
INSERT INTO form_action (form_id, action_id, coverage, notes) SELECT 42, id, 'FULL', NULL FROM action WHERE code = 'OP_STR_LT';
INSERT INTO example (id, entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (90072, 38, 41, 1, 'Less than', 'False gives 0.', 'PRINT 3<2', '0', 0, 'INFERRED');
INSERT INTO example (id, entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (90073, 38, 42, 2, 'Between strings', 'A comes before B in the character set, so the comparison is true.', '10 LET A$="A"
20 PRINT A$<"B"', '-1', 0, 'INFERRED');

-- NOT
INSERT INTO entry (id, layer_id, name, category_id, description, notes, usage_mode, no_errors, evidence) VALUES (39, 1, 'NOT', 4, 'Bitwise negation: NOT n is -n-1.', 'Each bit of the result:

| a | `NOT a` |
|---|---|
| 0 | 1 |
| 1 | 0 |

With truth values (comparisons give -1 if true, 0 if false) it also behaves as a conditional operator: this is a side effect of working bit by bit on signed 16-bit integers, the only numeric type.', 'BOTH', 0, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, row_key, source_id, page, location) VALUES (40101, 'entry', 39, NULL, 1, NULL, 'App. II');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence) VALUES (43, 39, 1, NULL, NULL, NULL, 1, NULL, NULL, 4, 'NONE', 2, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, row_key, source_id, page, location) VALUES (40102, 'syntax_form', 43, NULL, 1, NULL, 'App. II');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (52, 43, 'operand', 'NONE', NULL, NULL, 'Operand of a unary operator.', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (186, 43, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (187, 43, 186, 1, 'KEYWORD', 0, NULL, 8);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (188, 43, 186, 2, 'PARAMETER', 0, NULL, 52, 3);
INSERT INTO form_action (form_id, action_id, coverage, notes) SELECT 43, id, 'FULL', 'Bitwise' FROM action WHERE code = 'OP_NOT';
INSERT INTO example (id, entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (90074, 39, 43, 1, 'NOT of zero', 'Prints -1.', 'PRINT NOT 0', '-1', 0, 'INFERRED');
INSERT INTO example (id, entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (90075, 39, 43, 2, 'NOT of a number', 'Prints -6: NOT n is -n-1.', 'PRINT NOT 5', '-6', 0, 'INFERRED');

-- AND
INSERT INTO entry (id, layer_id, name, category_id, description, notes, usage_mode, no_errors, evidence) VALUES (40, 1, 'AND', 4, 'Bitwise conjunction.', 'Each bit of the result:

| a | b | `a AND b` |
|---|---|---|
| 0 | 0 | 0 |
| 0 | 1 | 0 |
| 1 | 0 | 0 |
| 1 | 1 | 1 |

With truth values (comparisons give -1 if true, 0 if false) it also behaves as a conditional operator: this is a side effect of working bit by bit on signed 16-bit integers, the only numeric type.', 'BOTH', 0, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, row_key, source_id, page, location) VALUES (40103, 'entry', 40, NULL, 1, NULL, 'App. II');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence) VALUES (44, 40, 1, NULL, NULL, NULL, 1, NULL, NULL, 3, 'LEFT', 2, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, row_key, source_id, page, location) VALUES (40104, 'syntax_form', 44, NULL, 1, NULL, 'App. II');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (53, 44, 'left', 'NONE', NULL, NULL, 'Left operand.', 'MANUAL');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (54, 44, 'right', 'NONE', NULL, NULL, 'Right operand.', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (189, 44, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (190, 44, 189, 1, 'PARAMETER', 0, NULL, 53, 3);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (191, 44, 189, 2, 'KEYWORD', 0, NULL, 13);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (192, 44, 189, 3, 'PARAMETER', 0, NULL, 54, 3);
INSERT INTO form_action (form_id, action_id, coverage, notes) SELECT 44, id, 'FULL', 'Bitwise' FROM action WHERE code = 'OP_AND';
INSERT INTO example (id, entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (90076, 40, 44, 1, 'No bits in common', 'Prints 0: no bits in common.', 'PRINT 85 AND 170', '0', 0, 'INFERRED');
INSERT INTO example (id, entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (90077, 40, 44, 2, 'As a condition', '-1 AND -1 is -1: true.', 'PRINT (3>2) AND (2>1)', '-1', 0, 'INFERRED');

-- OR
INSERT INTO entry (id, layer_id, name, category_id, description, notes, usage_mode, no_errors, evidence) VALUES (41, 1, 'OR', 4, 'Bitwise disjunction.', 'Each bit of the result:

| a | b | `a OR b` |
|---|---|---|
| 0 | 0 | 0 |
| 0 | 1 | 1 |
| 1 | 0 | 1 |
| 1 | 1 | 1 |

With truth values (comparisons give -1 if true, 0 if false) it also behaves as a conditional operator: this is a side effect of working bit by bit on signed 16-bit integers, the only numeric type.', 'BOTH', 0, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, row_key, source_id, page, location) VALUES (40105, 'entry', 41, NULL, 1, NULL, 'App. II');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence) VALUES (45, 41, 1, NULL, NULL, NULL, 1, NULL, NULL, 2, 'LEFT', 2, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, row_key, source_id, page, location) VALUES (40106, 'syntax_form', 45, NULL, 1, NULL, 'App. II');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (55, 45, 'left', 'NONE', NULL, NULL, 'Left operand.', 'MANUAL');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (56, 45, 'right', 'NONE', NULL, NULL, 'Right operand.', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (193, 45, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (194, 45, 193, 1, 'PARAMETER', 0, NULL, 55, 3);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, keyword_id) VALUES (195, 45, 193, 2, 'KEYWORD', 0, NULL, 14);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (196, 45, 193, 3, 'PARAMETER', 0, NULL, 56, 3);
INSERT INTO form_action (form_id, action_id, coverage, notes) SELECT 45, id, 'FULL', 'Bitwise' FROM action WHERE code = 'OP_OR';
INSERT INTO example (id, entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (90078, 41, 45, 1, 'All the bits', 'Prints 255.', 'PRINT 85 OR 170', '255', 0, 'INFERRED');

-- ( )
INSERT INTO entry (id, layer_id, name, category_id, description, notes, usage_mode, no_errors, evidence) VALUES (42, 1, '( )', 4, 'Parentheses: the expression inside is evaluated before what surrounds it.', NULL, 'BOTH', 0, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, row_key, source_id, page, location) VALUES (40107, 'entry', 42, NULL, 1, NULL, 'App. II');
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence) VALUES (46, 42, 1, 'Numeric expression', NULL, NULL, 1, NULL, NULL, NULL, 'NONE', 8, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, row_key, source_id, page, location) VALUES (40108, 'syntax_form', 46, NULL, 1, NULL, 'App. II');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (57, 46, 'expression', 'NONE', NULL, NULL, 'Numeric expression to evaluate first.', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (197, 46, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (198, 46, 197, 1, 'LITERAL', 0, NULL, '(');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (199, 46, 197, 2, 'PARAMETER', 1, NULL, 57, 3);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (200, 46, 197, 3, 'LITERAL', 1, NULL, ')');
INSERT INTO form_action (form_id, action_id, coverage, notes) SELECT 46, id, 'FULL', NULL FROM action WHERE code = 'OP_GROUP';
INSERT INTO syntax_form (id, entry_id, position, title, description, original_syntax, return_type_id, return_min, return_max, precedence, associativity, operator_class_id, evidence) VALUES (47, 42, 2, 'String expression', NULL, NULL, 2, NULL, NULL, NULL, 'NONE', 8, 'MANUAL');
INSERT INTO fact_source (id, table_name, row_id, row_key, source_id, page, location) VALUES (40109, 'syntax_form', 47, NULL, 1, NULL, 'App. II');
INSERT INTO parameter (id, form_id, name, conversion, error_code, missing_line, description, evidence) VALUES (58, 47, 'expression', 'NONE', NULL, NULL, 'String expression to evaluate first.', 'MANUAL');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning) VALUES (201, 47, NULL, 1, 'SEQUENCE', 0, NULL);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (202, 47, 201, 1, 'LITERAL', 0, NULL, '(');
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, parameter_id, parameter_kind_id) VALUES (203, 47, 201, 2, 'PARAMETER', 1, NULL, 58, 4);
INSERT INTO syntax_node (id, form_id, parent_id, position, kind, attached, meaning, text) VALUES (204, 47, 201, 3, 'LITERAL', 1, NULL, ')');
INSERT INTO form_action (form_id, action_id, coverage, notes) SELECT 47, id, 'FULL', NULL FROM action WHERE code = 'OP_GROUP';
INSERT INTO example (id, entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (90079, 42, 46, 1, 'Change the order', 'Without parentheses, 2+3*4 gives 14.', 'PRINT (2+3)*4', '20', 0, 'INFERRED');
INSERT INTO example (id, entry_id, form_id, position, title, description, code, expected_result, verified, evidence) VALUES (90080, 42, 47, 2, 'Parenthesised string', 'A string in parentheses is the same string.', 'PRINT ("AB")', 'AB', 0, 'INFERRED');

INSERT INTO open_question (layer_id, position, question) VALUES (1, 1, 'Compare the `original_syntax` headings with the printed manual: they come from an OCR transcription.');
INSERT INTO block_structure (id, layer_id, code, name, kind_id, description, operation, redefines_id) VALUES (1, 1, 'FOR_NEXT', 'FOR...NEXT loop', (SELECT id FROM control_structure_kind WHERE code = 'FOR'), 'Counted loop with a control variable.', 'ADD', NULL);
UPDATE block_structure SET evidence = 'MANUAL' WHERE id = 1;
INSERT INTO block_structure_part (id, structure_id, position, role, entry_id, form_id, optional, repeatable, evidence) VALUES (1, 1, 1, 'OPEN', 14, NULL, 0, 0, 'MANUAL');
INSERT INTO block_structure_part (id, structure_id, position, role, entry_id, form_id, optional, repeatable, evidence) VALUES (2, 1, 2, 'CLOSE', 15, NULL, 0, 0, 'MANUAL');
INSERT INTO block_structure (id, layer_id, code, name, kind_id, description, operation, redefines_id) VALUES (2, 1, 'GOSUB_RETURN', 'GO SUB...RETURN subroutine call', (SELECT id FROM control_structure_kind WHERE code = 'GOSUB'), 'Subroutine call: jumps to a routine and comes back after the call.', 'ADD', NULL);
UPDATE block_structure SET evidence = 'MANUAL' WHERE id = 2;
INSERT INTO block_structure_part (id, structure_id, position, role, entry_id, form_id, optional, repeatable, evidence) VALUES (3, 2, 1, 'OPEN', 12, NULL, 0, 0, 'MANUAL');
INSERT INTO block_structure_part (id, structure_id, position, role, entry_id, form_id, optional, repeatable, evidence) VALUES (4, 2, 2, 'CLOSE', 13, NULL, 0, 0, 'MANUAL');
INSERT INTO reference (entry_id, related_entry_id, kind) VALUES (16, 4, 'SEE_ALSO');
INSERT INTO reference (entry_id, related_entry_id, kind) VALUES (2, 18, 'SEE_ALSO');
INSERT INTO reference (entry_id, related_entry_id, kind) VALUES (24, 25, 'SEE_ALSO');
INSERT INTO reference (entry_id, related_entry_id, kind) VALUES (26, 20, 'SEE_ALSO');
INSERT INTO reference (entry_id, related_entry_id, kind) VALUES (27, 21, 'SEE_ALSO');
INSERT INTO reference (entry_id, related_entry_id, kind) VALUES (5, 6, 'SEE_ALSO');
INSERT INTO procedure (id, code, name, dialect_id, machine_id, detail, description, verified, evidence) VALUES (1, 'ZX80_INKEY', 'INKEY$ emulation (read one key without waiting)', 1, NULL, 'STEPS', 'The ZX80 has no INKEY$: the keyboard is read only by the editor, which waits for a key. This routine of 80 bytes scans the keyboard **once** and returns at once, so a BASIC loop can poll the keys (games, menus). It is hidden in a REM line (the program text is never moved, so the address is fixed) and called with `USR`.

**Result** (a number, the ZX80 takes the result of USR from the HL register): the code of the key as in the ROM key table (L mode, with the SHIFT plane if [[SHIFT]] is held: letters 38-63, digits 28-37, and so on); **-1** = no key; **-2** = more than one key. [[SHIFT]] alone counts as no key. The code is the same that `CODE` gives for the character.

**Caveats.** (1) While the BASIC loops, the screen goes blank: the ZX80 builds the picture only inside the keyboard routine and the editor; a game must accept this or show the picture another way. A variant that waits for a key and keeps the display (calling the ROM keyboard routine at $013F, result also in HL) is possible but is not INKEY$. (2) The routine uses no system variable and preserves IY, as USR requires. (3) Line 1 must stay: if the REM line is edited, deleted, or the program is moved, the address changes.', 0, 'INFERRED');
INSERT INTO procedure_step (procedure_id, position, kind, text, entry_id, expected_result) VALUES (1, 1, 'BASIC', '1 REM X X X X X X X X X X X X X X X X X X X X X X X X X X X X X X X X X X X X X X X X', 22, 'The line is listed with the 80 characters.');
INSERT INTO procedure_step (procedure_id, position, kind, text, entry_id, expected_result) VALUES (1, 2, 'TEXT', 'Type the 80 POKE commands, one by one as direct commands (the ZX80 has no DATA and no multi-statement line):
POKE 16427,33
POKE 16428,255
POKE 16429,255
POKE 16430,6
POKE 16431,254
POKE 16432,72
POKE 16433,237
POKE 16434,120
POKE 16435,246
POKE 16436,1
POKE 16437,246
POKE 16438,224
POKE 16439,87
POKE 16440,47
POKE 16441,254
POKE 16442,1
POKE 16443,159
POKE 16444,176
POKE 16445,165
POKE 16446,111
POKE 16447,124
POKE 16448,162
POKE 16449,103
POKE 16450,203
POKE 16451,0
POKE 16452,237
POKE 16453,120
POKE 16454,56
POKE 16455,237
POKE 16456,31
POKE 16457,203
POKE 16458,20
POKE 16459,68
POKE 16460,77
POKE 16461,121
POKE 16462,60
POKE 16463,40
POKE 16464,38
POKE 16465,203
POKE 16466,40
POKE 16467,159
POKE 16468,246
POKE 16469,38
POKE 16470,46
POKE 16471,5
POKE 16472,149
POKE 16473,133
POKE 16474,55
POKE 16475,203
POKE 16476,25
POKE 16477,56
POKE 16478,250
POKE 16479,12
POKE 16480,32
POKE 16481,17
POKE 16482,72
POKE 16483,45
POKE 16484,46
POKE 16485,1
POKE 16486,32
POKE 16487,241
POKE 16488,95
POKE 16489,22
POKE 16490,0
POKE 16491,33
POKE 16492,107
POKE 16493,0
POKE 16494,25
POKE 16495,110
POKE 16496,38
POKE 16497,0
POKE 16498,201
POKE 16499,33
POKE 16500,254
POKE 16501,255
POKE 16502,201
POKE 16503,33
POKE 16504,255
POKE 16505,255
POKE 16506,201
This writes the machine code over the REM text.', NULL, 'No report is printed for POKE; line 1 now lists as garbage (the bytes are shown as characters), which is normal.');
INSERT INTO procedure_step (procedure_id, position, kind, text, entry_id, expected_result) VALUES (1, 3, 'BASIC', 'LET K=USR(16427)', 30, 'K = -1 with no key pressed (take care to release every key), the key code otherwise. In a program, repeat this line in a loop: `20 LET K=USR(16427)` / `30 IF K=-1 THEN GOTO 20`.');
INSERT INTO procedure_step (procedure_id, position, kind, text, entry_id, expected_result) VALUES (1, 4, 'BASIC', 'PRINT K', 8, 'Shows the value: with the key [[A]] held while the line runs (from a program), K = 38, the character code of A; with no key, -1.');
INSERT INTO procedure_action (procedure_id, action_id, coverage, notes) SELECT 1, id, 'PARTIAL', 'Returns a number (-1 = no key), not a string; the screen is blank while a loop runs.' FROM action WHERE code = 'IO_KEY';

INSERT INTO key_plane_state (machine_id, code, text) VALUES (1, 'K_MODE', 'K mode'), (1, 'L_MODE', 'L mode');
UPDATE entry_error SET evidence = 'INFERRED' WHERE entry_id IN (SELECT id FROM entry WHERE layer_id = 1);
UPDATE error_rule SET evidence = 'INFERRED' WHERE layer_id = 1;
UPDATE parameter_kind SET evidence = 'MANUAL' WHERE layer_id = 1;
UPDATE data_type SET evidence = 'MANUAL' WHERE layer_id = 1;
UPDATE variable_kind SET evidence = 'MANUAL' WHERE layer_id = 1;
UPDATE form_action SET evidence = 'INFERRED' WHERE form_id IN (SELECT f.id FROM syntax_form f JOIN entry e ON e.id = f.entry_id WHERE e.layer_id = 1);
UPDATE procedure_action SET evidence = 'INFERRED' WHERE procedure_id IN (SELECT id FROM procedure WHERE dialect_id = 1);
UPDATE procedure_step SET evidence = 'INFERRED' WHERE procedure_id IN (SELECT id FROM procedure WHERE dialect_id = 1);
UPDATE machine SET evidence = 'MANUAL' WHERE id = 1;
UPDATE machine_peripheral SET evidence = 'MANUAL' WHERE machine_id = 1;
UPDATE machine_dialect SET evidence = 'MANUAL' WHERE machine_id = 1;
INSERT INTO key_read_method (machine_id, code, text, notes, evidence) VALUES (1, 'INPUT', 'INPUT', 'The only statement that reads the keyboard: a typed line ended by NEWLINE; there is no INKEY$ or GET.', 'MANUAL');
INSERT INTO key_code_read (key_code_id, method_id) SELECT k.id, m.id FROM key_code k, key_read_method m WHERE k.machine_id = 1 AND k.layer_id = 1 AND m.machine_id = 1 AND m.code = 'INPUT' AND k.is_modifier = 0 AND (k.plane_state IS NULL OR k.plane_state = 'L_MODE') AND k.code NOT IN (112, 113, 114, 115, 116, 117, 119);
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) SELECT 10000 + ROW_NUMBER() OVER (ORDER BY t.id), 'glyph', t.id, 2, NULL, '@ $0E00-$0FFF' FROM glyph t WHERE t.evidence = 'MANUAL' AND t.id NOT IN (SELECT id FROM zx80_before WHERE tb = 'glyph') AND t.id NOT IN (SELECT row_id FROM fact_source WHERE table_name = 'glyph' AND source_id = 2);
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) SELECT 11000 + ROW_NUMBER() OVER (ORDER BY t.id), 'glyph', t.id, 5, NULL, '@ $0E00-$0FFF' FROM glyph t WHERE t.evidence = 'MANUAL' AND t.id NOT IN (SELECT id FROM zx80_before WHERE tb = 'glyph') AND t.id NOT IN (SELECT row_id FROM fact_source WHERE table_name = 'glyph' AND source_id = 5);
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) SELECT 12000 + ROW_NUMBER() OVER (ORDER BY t.id), 'screen_code', t.id, 3, NULL, NULL FROM screen_code t WHERE t.evidence = 'MANUAL' AND t.id NOT IN (SELECT id FROM zx80_before WHERE tb = 'screen_code') AND t.id NOT IN (SELECT row_id FROM fact_source WHERE table_name = 'screen_code' AND source_id = 3);
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) SELECT 13000 + ROW_NUMBER() OVER (ORDER BY t.id), 'character_code', t.id, 1, '103-105', NULL FROM character_code t WHERE t.evidence = 'MANUAL' AND t.id NOT IN (SELECT id FROM zx80_before WHERE tb = 'character_code') AND t.id NOT IN (SELECT row_id FROM fact_source WHERE table_name = 'character_code' AND source_id = 1);
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) SELECT 14000 + ROW_NUMBER() OVER (ORDER BY t.id), 'keyword', t.id, 1, NULL, 'App. II' FROM keyword t WHERE t.evidence = 'MANUAL' AND t.id NOT IN (SELECT id FROM zx80_before WHERE tb = 'keyword') AND t.id NOT IN (SELECT row_id FROM fact_source WHERE table_name = 'keyword' AND source_id = 1);
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) SELECT 15000 + ROW_NUMBER() OVER (ORDER BY t.id), 'token', t.id, 1, NULL, 'App. II' FROM token t WHERE t.evidence = 'MANUAL' AND t.id NOT IN (SELECT id FROM zx80_before WHERE tb = 'token') AND t.id NOT IN (SELECT row_id FROM fact_source WHERE table_name = 'token' AND source_id = 1);
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) SELECT 16000 + ROW_NUMBER() OVER (ORDER BY t.id), 'block_structure', t.id, 1, NULL, NULL FROM block_structure t WHERE t.evidence = 'MANUAL' AND t.id NOT IN (SELECT id FROM zx80_before WHERE tb = 'block_structure') AND t.id NOT IN (SELECT row_id FROM fact_source WHERE table_name = 'block_structure' AND source_id = 1);
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) SELECT 17000 + ROW_NUMBER() OVER (ORDER BY t.id), 'block_structure_part', t.id, 1, NULL, NULL FROM block_structure_part t WHERE t.evidence = 'MANUAL' AND t.id NOT IN (SELECT id FROM zx80_before WHERE tb = 'block_structure_part') AND t.id NOT IN (SELECT row_id FROM fact_source WHERE table_name = 'block_structure_part' AND source_id = 1);
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) SELECT 18000 + ROW_NUMBER() OVER (ORDER BY t.id), 'data_type', t.id, 1, NULL, NULL FROM data_type t WHERE t.evidence = 'MANUAL' AND t.id NOT IN (SELECT id FROM zx80_before WHERE tb = 'data_type') AND t.id NOT IN (SELECT row_id FROM fact_source WHERE table_name = 'data_type' AND source_id = 1);
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) SELECT 19000 + ROW_NUMBER() OVER (ORDER BY t.id), 'editor_config', t.id, 1, NULL, NULL FROM editor_config t WHERE t.evidence = 'MANUAL' AND t.id NOT IN (SELECT id FROM zx80_before WHERE tb = 'editor_config') AND t.id NOT IN (SELECT row_id FROM fact_source WHERE table_name = 'editor_config' AND source_id = 1);
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) SELECT 20000 + ROW_NUMBER() OVER (ORDER BY t.id), 'key_read_method', t.id, 1, NULL, NULL FROM key_read_method t WHERE t.evidence = 'MANUAL' AND t.id NOT IN (SELECT id FROM zx80_before WHERE tb = 'key_read_method') AND t.id NOT IN (SELECT row_id FROM fact_source WHERE table_name = 'key_read_method' AND source_id = 1);
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) SELECT 21000 + ROW_NUMBER() OVER (ORDER BY t.id), 'machine', t.id, 1, NULL, NULL FROM machine t WHERE t.evidence = 'MANUAL' AND t.id NOT IN (SELECT id FROM zx80_before WHERE tb = 'machine') AND t.id NOT IN (SELECT row_id FROM fact_source WHERE table_name = 'machine' AND source_id = 1);
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) SELECT 22000 + ROW_NUMBER() OVER (ORDER BY t.id), 'machine_peripheral', t.id, 1, NULL, NULL FROM machine_peripheral t WHERE t.evidence = 'MANUAL' AND t.id NOT IN (SELECT id FROM zx80_before WHERE tb = 'machine_peripheral') AND t.id NOT IN (SELECT row_id FROM fact_source WHERE table_name = 'machine_peripheral' AND source_id = 1);
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) SELECT 23000 + ROW_NUMBER() OVER (ORDER BY t.id), 'error', t.id, 1, '99', NULL FROM error t WHERE t.evidence = 'MANUAL' AND t.id NOT IN (SELECT id FROM zx80_before WHERE tb = 'error') AND t.id NOT IN (SELECT row_id FROM fact_source WHERE table_name = 'error' AND source_id = 1);
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) SELECT 24000 + ROW_NUMBER() OVER (ORDER BY t.id), 'memory_area', t.id, 1, '106-109', NULL FROM memory_area t WHERE t.evidence = 'MANUAL' AND t.id NOT IN (SELECT id FROM zx80_before WHERE tb = 'memory_area') AND t.id NOT IN (SELECT row_id FROM fact_source WHERE table_name = 'memory_area' AND source_id = 1);
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) SELECT 25000 + ROW_NUMBER() OVER (ORDER BY t.id), 'program_layout_field', t.id, 1, '106-109', NULL FROM program_layout_field t WHERE t.evidence = 'MANUAL' AND t.id NOT IN (SELECT id FROM zx80_before WHERE tb = 'program_layout_field') AND t.id NOT IN (SELECT row_id FROM fact_source WHERE table_name = 'program_layout_field' AND source_id = 1);
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) SELECT 26000 + ROW_NUMBER() OVER (ORDER BY t.id), 'variable_kind', t.id, 1, '106-109', NULL FROM variable_kind t WHERE t.evidence = 'MANUAL' AND t.id NOT IN (SELECT id FROM zx80_before WHERE tb = 'variable_kind') AND t.id NOT IN (SELECT row_id FROM fact_source WHERE table_name = 'variable_kind' AND source_id = 1);
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) SELECT 27000 + ROW_NUMBER() OVER (ORDER BY t.id), 'variable_layout_field', t.id, 1, '106-109', NULL FROM variable_layout_field t WHERE t.evidence = 'MANUAL' AND t.id NOT IN (SELECT id FROM zx80_before WHERE tb = 'variable_layout_field') AND t.id NOT IN (SELECT row_id FROM fact_source WHERE table_name = 'variable_layout_field' AND source_id = 1);
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) SELECT 28000 + ROW_NUMBER() OVER (ORDER BY t.id), 'parameter', t.id, 1, NULL, 'App. II' FROM parameter t WHERE t.evidence = 'MANUAL' AND t.id NOT IN (SELECT id FROM zx80_before WHERE tb = 'parameter') AND t.id NOT IN (SELECT row_id FROM fact_source WHERE table_name = 'parameter' AND source_id = 1);
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) SELECT 29000 + ROW_NUMBER() OVER (ORDER BY t.id), 'parameter_kind', t.id, 1, NULL, 'App. II' FROM parameter_kind t WHERE t.evidence = 'MANUAL' AND t.id NOT IN (SELECT id FROM zx80_before WHERE tb = 'parameter_kind') AND t.id NOT IN (SELECT row_id FROM fact_source WHERE table_name = 'parameter_kind' AND source_id = 1);
INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) SELECT 30000 + ROW_NUMBER() OVER (ORDER BY t.id), 'feature', t.id, 1, NULL, NULL FROM feature t WHERE t.evidence = 'MANUAL' AND t.id NOT IN (SELECT id FROM zx80_before WHERE tb = 'feature') AND t.id NOT IN (SELECT row_id FROM fact_source WHERE table_name = 'feature' AND source_id = 1);
INSERT INTO fact_source (id, table_name, row_key, source_id) SELECT 90001, 'machine_dialect', machine_id || '/' || dialect_id, 1 FROM machine_dialect WHERE machine_id = 1;
INSERT INTO syntax_difference (form_id, kind, description, evidence, verified) SELECT f.id, 'NOTATION', 'The printed syntax gives `LIST n` and says in a separate line that LIST alone is the same as LIST 0; the rebuilt syntax shows the optional line number. [1] p. 114', 'MANUAL', 0 FROM syntax_form f JOIN entry e ON e.id = f.entry_id WHERE e.layer_id = 1 AND e.name = 'LIST' AND f.title IS NULL;
INSERT INTO syntax_difference (form_id, kind, description, evidence, verified) SELECT f.id, 'NOTATION', 'The printed syntax gives `RUN n` and says in a separate line that RUN alone is the same as RUN 1; the rebuilt syntax shows the optional line number. [1] p. 113', 'MANUAL', 0 FROM syntax_form f JOIN entry e ON e.id = f.entry_id WHERE e.layer_id = 1 AND e.name = 'RUN' AND f.title IS NULL;
INSERT INTO syntax_difference (form_id, kind, description, evidence, verified) SELECT f.id, 'NOTATION', 'The printed syntax writes `PRINT <list>` and defines the list in a grammar of its own; the rebuilt syntax expands the list into items separated by semicolon or comma. [1] p. 114', 'MANUAL', 0 FROM syntax_form f JOIN entry e ON e.id = f.entry_id WHERE e.layer_id = 1 AND e.name = 'PRINT' AND f.title IS NULL;
INSERT INTO syntax_difference (form_id, kind, description, evidence, verified) SELECT f.id, 'NOTATION', 'The printed syntax calls the target `dest` (an integer variable, an array element or a string variable); the rebuilt syntax says variable. [1] p. 113', 'MANUAL', 0 FROM syntax_form f JOIN entry e ON e.id = f.entry_id WHERE e.layer_id = 1 AND e.name = 'INPUT' AND f.title IS NULL;
INSERT INTO syntax_difference (form_id, kind, description, evidence, verified) SELECT f.id, 'NOTATION', 'The printed syntax names a parameter by its type (n integer expression, s string expression), the rebuilt syntax by its role. The condition is an integer expression, true unless it is zero. [1] p. 113', 'MANUAL', 0 FROM syntax_form f JOIN entry e ON e.id = f.entry_id WHERE e.layer_id = 1 AND e.name = 'IF...THEN' AND f.title IS NULL;
INSERT INTO syntax_difference (form_id, kind, description, evidence, verified) SELECT f.id, 'NOTATION', 'The printed syntax names a parameter by its type (n integer expression, s string expression), the rebuilt syntax by its role. The line number is an integer expression. [1] p. 115', 'MANUAL', 0 FROM syntax_form f JOIN entry e ON e.id = f.entry_id WHERE e.layer_id = 1 AND e.name = 'GO TO' AND f.title IS NULL;
INSERT INTO syntax_difference (form_id, kind, description, evidence, verified) SELECT f.id, 'NOTATION', 'The printed syntax names a parameter by its type (n integer expression, s string expression), the rebuilt syntax by its role. The line number is an integer expression. [1] p. 115', 'MANUAL', 0 FROM syntax_form f JOIN entry e ON e.id = f.entry_id WHERE e.layer_id = 1 AND e.name = 'GO SUB' AND f.title IS NULL;
INSERT INTO syntax_difference (form_id, kind, description, evidence, verified) SELECT f.id, 'NOTATION', 'The printed syntax names a parameter by its type (n integer expression, s string expression), the rebuilt syntax by its role. The control variable `a` is an integer variable with a single-character name. [1] p. 115', 'MANUAL', 0 FROM syntax_form f JOIN entry e ON e.id = f.entry_id WHERE e.layer_id = 1 AND e.name = 'FOR...TO' AND f.title IS NULL;
INSERT INTO syntax_difference (form_id, kind, description, evidence, verified) SELECT f.id, 'NOTATION', 'The printed syntax calls the variable `a`, an integer variable with a single-character name; the rebuilt syntax says var. [1] p. 115', 'MANUAL', 0 FROM syntax_form f JOIN entry e ON e.id = f.entry_id WHERE e.layer_id = 1 AND e.name = 'NEXT' AND f.title IS NULL;
INSERT INTO syntax_difference (form_id, kind, description, evidence, verified) SELECT f.id, 'NOTATION', 'The printed syntax names a parameter by its type (n integer expression, s string expression), the rebuilt syntax by its role. The array name is written `a`. [1] p. 115', 'MANUAL', 0 FROM syntax_form f JOIN entry e ON e.id = f.entry_id WHERE e.layer_id = 1 AND e.name = 'DIM' AND f.title IS NULL;
INSERT INTO syntax_difference (form_id, kind, description, evidence, verified) SELECT f.id, 'NOTATION', 'The printed syntax names a parameter by its type (n integer expression, s string expression), the rebuilt syntax by its role. Both parameters are integer expressions: an address and a value. [1] p. 115', 'MANUAL', 0 FROM syntax_form f JOIN entry e ON e.id = f.entry_id WHERE e.layer_id = 1 AND e.name = 'POKE' AND f.title IS NULL;
INSERT INTO syntax_difference (form_id, kind, description, evidence, verified) SELECT f.id, 'NOTATION', 'The printed syntax gives `RANDOMISE n` and says in a separate line that RANDOMISE alone uses the number of frames displayed; the rebuilt syntax shows the optional seed. [1] p. 115', 'MANUAL', 0 FROM syntax_form f JOIN entry e ON e.id = f.entry_id WHERE e.layer_id = 1 AND e.name = 'RANDOMISE' AND f.title IS NULL;
INSERT INTO syntax_difference (form_id, kind, description, evidence, verified) SELECT f.id, 'NOTATION', 'The printed syntax writes `REM any text`; the rebuilt syntax writes the optional text. [1] p. 113', 'MANUAL', 0 FROM syntax_form f JOIN entry e ON e.id = f.entry_id WHERE e.layer_id = 1 AND e.name = 'REM' AND f.title IS NULL;
INSERT INTO syntax_difference (form_id, kind, description, evidence, verified) SELECT f.id, 'NOTATION', 'The printed syntax names a parameter by its type (n integer expression, s string expression), the rebuilt syntax by its role. [1] p. 112', 'MANUAL', 0 FROM syntax_form f JOIN entry e ON e.id = f.entry_id WHERE e.layer_id = 1 AND e.name = 'ABS' AND f.title IS NULL;
INSERT INTO syntax_difference (form_id, kind, description, evidence, verified) SELECT f.id, 'NOTATION', 'The printed syntax names a parameter by its type (n integer expression, s string expression), the rebuilt syntax by its role. [1] p. 110', 'MANUAL', 0 FROM syntax_form f JOIN entry e ON e.id = f.entry_id WHERE e.layer_id = 1 AND e.name = 'CHR$' AND f.title IS NULL;
INSERT INTO syntax_difference (form_id, kind, description, evidence, verified) SELECT f.id, 'NOTATION', 'The printed syntax names a parameter by its type (n integer expression, s string expression), the rebuilt syntax by its role. [1] p. 111', 'MANUAL', 0 FROM syntax_form f JOIN entry e ON e.id = f.entry_id WHERE e.layer_id = 1 AND e.name = 'CODE' AND f.title IS NULL;
INSERT INTO syntax_difference (form_id, kind, description, evidence, verified) SELECT f.id, 'NOTATION', 'The printed syntax names a parameter by its type (n integer expression, s string expression), the rebuilt syntax by its role. [1] p. 111', 'MANUAL', 0 FROM syntax_form f JOIN entry e ON e.id = f.entry_id WHERE e.layer_id = 1 AND e.name = 'PEEK' AND f.title IS NULL;
INSERT INTO syntax_difference (form_id, kind, description, evidence, verified) SELECT f.id, 'NOTATION', 'The printed syntax names a parameter by its type (n integer expression, s string expression), the rebuilt syntax by its role. [1] p. 112', 'MANUAL', 0 FROM syntax_form f JOIN entry e ON e.id = f.entry_id WHERE e.layer_id = 1 AND e.name = 'RND' AND f.title IS NULL;
INSERT INTO syntax_difference (form_id, kind, description, evidence, verified) SELECT f.id, 'NOTATION', 'The printed syntax names a parameter by its type (n integer expression, s string expression), the rebuilt syntax by its role. [1] p. 110', 'MANUAL', 0 FROM syntax_form f JOIN entry e ON e.id = f.entry_id WHERE e.layer_id = 1 AND e.name = 'STR$' AND f.title IS NULL;
INSERT INTO syntax_difference (form_id, kind, description, evidence, verified) SELECT f.id, 'NOTATION', 'The printed syntax names a parameter by its type (n integer expression, s string expression), the rebuilt syntax by its role. [1] p. 110', 'MANUAL', 0 FROM syntax_form f JOIN entry e ON e.id = f.entry_id WHERE e.layer_id = 1 AND e.name = 'TL$' AND f.title IS NULL;
INSERT INTO syntax_difference (form_id, kind, description, evidence, verified) SELECT f.id, 'NOTATION', 'The printed syntax names a parameter by its type (n integer expression, s string expression), the rebuilt syntax by its role. [1] p. 112', 'MANUAL', 0 FROM syntax_form f JOIN entry e ON e.id = f.entry_id WHERE e.layer_id = 1 AND e.name = 'USR' AND f.title IS NULL;
INSERT INTO syntax_difference (form_id, kind, description, evidence, verified) SELECT f.id, 'NOTATION', 'The printed syntax names a parameter by its type (n integer expression, s string expression), the rebuilt syntax by its role. The printed syntax writes the operands as `s`. [1] p. 111', 'MANUAL', 0 FROM syntax_form f JOIN entry e ON e.id = f.entry_id WHERE e.layer_id = 1 AND e.name = '=' AND f.title = 'Between strings';
INSERT INTO syntax_difference (form_id, kind, description, evidence, verified) SELECT f.id, 'NOTATION', 'The printed syntax names a parameter by its type (n integer expression, s string expression), the rebuilt syntax by its role. The printed syntax writes the operands as `s`. [1] p. 111', 'MANUAL', 0 FROM syntax_form f JOIN entry e ON e.id = f.entry_id WHERE e.layer_id = 1 AND e.name = '>' AND f.title = 'Between strings';
INSERT INTO syntax_difference (form_id, kind, description, evidence, verified) SELECT f.id, 'NOTATION', 'The printed syntax names a parameter by its type (n integer expression, s string expression), the rebuilt syntax by its role. The printed syntax writes the operands as `s`. [1] p. 111', 'MANUAL', 0 FROM syntax_form f JOIN entry e ON e.id = f.entry_id WHERE e.layer_id = 1 AND e.name = '<' AND f.title = 'Between strings';
INSERT INTO test_limit (id, machine_id, entry_id, ceiling, reason, evidence, verified) SELECT 1, 1, id, 'MANUAL', 'The emulators used as reference (EightyOne, MAME) do not show the loading of a cassette (the .o tape format). [1] p. 112', 'INFERRED', 0 FROM entry WHERE layer_id = 1 AND name = 'LOAD';
INSERT INTO test_limit (id, machine_id, entry_id, ceiling, reason, evidence, verified) SELECT 2, 1, id, 'MANUAL', 'The emulators used as reference (EightyOne, MAME) do not show the saving of a cassette (the .o tape format). [1] p. 113', 'INFERRED', 0 FROM entry WHERE layer_id = 1 AND name = 'SAVE';
INSERT INTO test_limit (id, machine_id, area, ceiling, reason, evidence, verified) VALUES (3, 1, 'Memory and hardware', 'MANUAL', 'The emulators used as reference (EightyOne, MAME) do not show the timing and flicker of the display (the ZX80 builds the picture only while the ROM waits for a key) or any difference from a real ZX80; the RAM size checks stop at the stack values for 1K and 16K.', 'INFERRED', 0);
INSERT INTO test_limit (id, machine_id, area, ceiling, reason, evidence, verified) VALUES (4, 1, 'Keyboard', 'MANUAL', 'The keys are set by the test tool at the level of the keyboard matrix: bounce, held keys and the feel of a real keyboard are not shown.', 'INFERRED', 0);
DROP TABLE zx80_before;
COMMIT;

-- AFTER_LINEAGE
INSERT INTO layer_party (layer_id, party_id, role, position) SELECT 1, id, 'DEVELOPER', 1 FROM party WHERE code = 'P_JOHN_GRANT';
INSERT INTO layer_party (layer_id, party_id, role, position) SELECT 1, id, 'DEVELOPER', 2 FROM party WHERE code = 'O_NINE_TILES';
INSERT INTO layer_party (layer_id, party_id, role, position) SELECT 1, id, 'PRODUCER', 1 FROM party WHERE code = 'O_SCIENCE_OF_CAMBRIDGE_LTD';
