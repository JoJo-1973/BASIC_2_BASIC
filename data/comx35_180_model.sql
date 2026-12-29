-- =====================================================================
--  BASIC 2 BASIC - COMX-35: formal model of types and device codes
--  GENERATED FILE from data/comx35_180_model.py: edit that file and regenerate.
-- =====================================================================

PRAGMA foreign_keys = ON;
BEGIN;

UPDATE data_type SET standard_type_id = 4, is_bcd = 0 WHERE id = 500701;
UPDATE data_type SET standard_type_id = 6, point_kind = 'FLOATING', is_bcd = 0, mantissa_bits = 23, exponent_bits = 8, exponent_min = -127, exponent_max = 126, notes = notes || ' Binary, in four bytes: the first is the exponent, in excess 128 (value = 1.f x 2^(e-129)); the other three hold the sign bit and a 23-bit fraction with an implicit leading 1; the fraction is rounded, not cut (on the Emma 02, by reading the variable table: 1 is 129 0 0 0, 0.5 is 128 0 0 0, -1 is 129 128 0 0, 0.1 is 125 76 204 205, 1E38 is 255 22 118 153). The 24th bit of an integer is lost: 16777217 is stored as 2^24. The smallest value is about 1E-38 (1E-39 gives error 15).' WHERE id = 500702;
UPDATE data_type SET standard_type_id = 9 WHERE id = 500703;
UPDATE data_type SET is_signed = 1, signed_evidence = 'MANUAL' WHERE id IN (500701, 500702);
UPDATE parameter_kind SET type_class_id = 1, data_type_id = NULL WHERE id IN (530900, 540901, 540902, 540903, 550802, 550803, 570801, 570802, 570803, 570804);
INSERT INTO form_conversion (id, form_id, from_standard_type_id, to_standard_type_id, mode, notes, evidence) VALUES (NULL, (SELECT MIN(f.id) FROM syntax_form f JOIN entry e ON e.id = f.entry_id WHERE e.name = 'INT' AND e.layer_id = 500001), 6, 6, 'TRUNCATE', 'The integer part of the number; the result stays floating point.', 'MANUAL');
INSERT INTO form_conversion (id, form_id, from_standard_type_id, to_standard_type_id, mode, notes, evidence) VALUES (NULL, (SELECT MIN(f.id) FROM syntax_form f JOIN entry e ON e.id = f.entry_id WHERE e.name = 'INUM' AND e.layer_id = 500001), 6, 4, 'ROUND', 'Rounds to the nearest whole number and converts to integer mode.', 'MANUAL');
INSERT INTO form_conversion (id, form_id, from_standard_type_id, to_standard_type_id, mode, notes, evidence) VALUES (NULL, (SELECT MIN(f.id) FROM syntax_form f JOIN entry e ON e.id = f.entry_id WHERE e.name = 'FNUM' AND e.layer_id = 500001), 6, 6, 'ROUND', 'Rounds to the nearest whole number and converts to floating point; the description of the source does not say which type the argument has. [2]', 'MANUAL');
INSERT INTO form_conversion (id, form_id, from_standard_type_id, to_standard_type_id, mode, notes, evidence) VALUES (NULL, (SELECT MIN(f.id) FROM syntax_form f JOIN entry e ON e.id = f.entry_id WHERE e.name = 'ASC' AND e.layer_id = 500001), 9, 6, 'CODE', 'Code of the first character.', 'MANUAL');
INSERT INTO form_conversion (id, form_id, from_standard_type_id, to_standard_type_id, mode, notes, evidence) VALUES (NULL, (SELECT MIN(f.id) FROM syntax_form f JOIN entry e ON e.id = f.entry_id WHERE e.name = 'CHR$' AND e.layer_id = 500001), 6, 9, 'CODE', 'The character of a code.', 'MANUAL');
INSERT INTO form_conversion (id, form_id, from_standard_type_id, to_standard_type_id, mode, notes, evidence) VALUES (NULL, (SELECT MIN(f.id) FROM syntax_form f JOIN entry e ON e.id = f.entry_id WHERE e.name = 'FVAL' AND e.layer_id = 500001), 9, 6, 'PARSE', 'Evaluates the expression held in the string.', 'MANUAL');
INSERT INTO form_conversion (id, form_id, from_standard_type_id, to_standard_type_id, mode, notes, evidence) VALUES (NULL, (SELECT MIN(f.id) FROM syntax_form f JOIN entry e ON e.id = f.entry_id WHERE e.name = 'STR$' AND e.layer_id = 500001), 6, 9, 'FORMAT', 'Number to string; the word is not in the source. [2]', 'INFERRED');
INSERT INTO device_code (id, layer_id, device, code, description, evidence, operation, redefines_id) VALUES (550701, 550001, 'Disk drive 1', '/1', 'The first disk drive: `DOS CAT /1` and the other disk commands name the drive with a slash and its number; drive 1 is the default.', 'MANUAL', 'ADD', NULL);
INSERT INTO fact_source (table_name, row_id, source_id, page, location, notes) VALUES ('device_code', 550701, 550004, '6-7', NULL, NULL);
INSERT INTO device_code (id, layer_id, device, code, description, evidence, operation, redefines_id) VALUES (550702, 550001, 'Disk drive 2', '/2', 'The second disk drive, named with `/2` in the same way as drive 1.', 'MANUAL', 'ADD', NULL);
INSERT INTO fact_source (table_name, row_id, source_id, page, location, notes) VALUES ('device_code', 550702, 550004, '6-7', NULL, NULL);
INSERT INTO table_status (table_kind_id, layer_id, status, notes) SELECT id, 550001, 'COMPLETE', 'The drives are named `/1` and `/2` in the commands of the Dutch disk manual.' FROM table_kind WHERE code = 'DEVICE_CODES';
INSERT INTO table_status (table_kind_id, layer_id, status, notes) SELECT id, 500001, 'NOT_APPLICABLE', 'The statements of the core BASIC name no device by a code.' FROM table_kind WHERE code = 'DEVICE_CODES';
INSERT INTO table_status (table_kind_id, layer_id, status, notes) SELECT id, 510002, 'NOT_APPLICABLE', 'The serial link has no device code.' FROM table_kind WHERE code = 'DEVICE_CODES';
INSERT INTO table_status (table_kind_id, layer_id, status, notes) SELECT id, 530003, 'NOT_APPLICABLE', 'The printer card is driven by its own statements, not by device codes.' FROM table_kind WHERE code = 'DEVICE_CODES';
INSERT INTO table_status (table_kind_id, layer_id, status, notes) SELECT id, 550002, 'NOT_APPLICABLE', 'The USB statements name no device by a code.' FROM table_kind WHERE code = 'DEVICE_CODES';
INSERT INTO table_status (table_kind_id, layer_id, status, notes) SELECT id, 560001, 'NOT_APPLICABLE', 'The 80-column board adds no device code.' FROM table_kind WHERE code = 'DEVICE_CODES';
INSERT INTO table_status (table_kind_id, layer_id, status, notes) SELECT id, 570001, 'NOT_APPLICABLE', 'The card statements select cards by slot, not by device code.' FROM table_kind WHERE code = 'DEVICE_CODES';
INSERT INTO table_status (table_kind_id, layer_id, status, notes) SELECT id, 580001, 'NOT_APPLICABLE', 'The printer card is driven by its own statements, not by device codes.' FROM table_kind WHERE code = 'DEVICE_CODES';
INSERT INTO table_status (table_kind_id, layer_id, status, notes) SELECT id, 590001, 'NOT_APPLICABLE', 'The F&M words name no device by a code.' FROM table_kind WHERE code = 'DEVICE_CODES';
COMMIT;
