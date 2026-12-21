"""BASIC 2 BASIC - COMX-35: formal model of types (migration of 2026-12-14) and device codes.

Generates data/comx35_zzzzmodel.sql:   python data/comx35_zzzzmodel.py
Loaded last (name order): it updates rows written by the other generators of the COMX-35 block.
Everything written here is unverified (verified stays 0). is_signed is set only on the user's word (2026-12-17).
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import comx35 as c
from comx35 import q, row

ID = c.ID
L_CORE, L_DOS = c.L_CORE, ID + 50001
SRC_FDDNL = ID + 50004

STD = dict(BOOLEAN=1, CHAR=2, INTEGER=3, LONG=4, LONGLONG=5, SINGLE=6, DOUBLE=7, STRING_FIXED=8, STRING_DYNAMIC=9)


def entry_form(name):
    return f"(SELECT MIN(f.id) FROM syntax_form f JOIN entry e ON e.id = f.entry_id WHERE e.name = {q(name)} AND e.layer_id = {L_CORE})"


# word, from, to, mode, evidence, note
CONVERSIONS = [
    ("INT", "SINGLE", "SINGLE", "TRUNCATE", "MANUAL", "The integer part of the number; the result stays floating point."),
    ("INUM", "SINGLE", "LONG", "ROUND", "MANUAL", "Rounds to the nearest whole number and converts to integer mode."),
    ("FNUM", "SINGLE", "SINGLE", "ROUND", "MANUAL", "Rounds to the nearest whole number and converts to floating point; the description of the manual does not say which type the argument has."),
    ("ASC", "STRING_DYNAMIC", "SINGLE", "CODE", "MANUAL", "Code of the first character."),
    ("CHR$", "SINGLE", "STRING_DYNAMIC", "CODE", "MANUAL", "The character of a code."),
    ("FVAL", "STRING_DYNAMIC", "SINGLE", "PARSE", "MANUAL", "Evaluates the expression held in the string."),
    ("STR$", "SINGLE", "STRING_DYNAMIC", "FORMAT", "INFERRED", "Number to string; the word is not in the Introduction manual."),
]

# parameter kinds that take a literal and no expression: generic numeric literal (type class NUMERIC = 1), no specific data type
GENERIC_LITERALS = (530900, 540901, 540902, 540903, ID + 50802, ID + 50803, ID + 70801, ID + 70802, ID + 70803, ID + 70804)

DEVICES = [  # device, code, description, page, evidence
    ("Disk drive 1", "/1", "The first disk drive: `DOS CAT /1` and the other disk commands name the drive with a slash and its number; drive 1 is the default.", "p. 6-7", "MANUAL"),
    ("Disk drive 2", "/2", "The second disk drive, named with `/2` in the same way as drive 1.", "p. 6-7", "MANUAL"),
]


def generate():
    out = ["-- " + "=" * 69, "--  BASIC 2 BASIC - COMX-35: formal model of types and device codes",
           "--  GENERATED FILE from data/comx35_zzzzmodel.py: edit that file and regenerate.", "-- " + "=" * 69, "",
           "PRAGMA foreign_keys = ON;", "BEGIN;", ""]
    w = out.append
    dt = c.DATA_TYPE_ID
    # data types: INT32 is LONG; FLOAT is SINGLE (a binary float: the range 0.170141E39 is 2^127; mantissa width to confirm); STRING is dynamic
    w(f"UPDATE data_type SET standard_type_id = {STD['LONG']}, is_bcd = 0 WHERE id = {dt['INT32']};")
    w(f"UPDATE data_type SET standard_type_id = {STD['SINGLE']}, point_kind = 'FLOATING', is_bcd = 0, mantissa_bits = 23, exponent_bits = 8, exponent_min = -127, exponent_max = 126, "
      f"notes = notes || ' Binary, in four bytes: the first is the exponent, in excess 128 (value = 1.f x 2^(e-129)); the other three hold the sign bit and a 23-bit fraction with an implicit leading 1; the fraction is rounded, not cut (TESTED on the Emma 02 by reading the variable table: 1 is 129 0 0 0, 0.5 is 128 0 0 0, -1 is 129 128 0 0, 0.1 is 125 76 204 205, 1E38 is 255 22 118 153). The 24th bit of an integer is lost: 16777217 is stored as 2^24. The smallest value is about 1E-38 (1E-39 gives error 15).' WHERE id = {dt['FLOAT']};")
    w(f"UPDATE data_type SET standard_type_id = {STD['STRING_DYNAMIC']} WHERE id = {dt['STRING']};")
    # signed: the user's decision of 2026-12-17 (both numeric types); the manual gives negative limits for both (section 5.2)
    w(f"UPDATE data_type SET is_signed = 1, signed_evidence = 'MANUAL' WHERE id IN ({dt['INT32']}, {dt['FLOAT']});")
    # parameter kinds: generic numeric literal
    w("UPDATE parameter_kind SET type_class_id = %d, data_type_id = NULL WHERE id IN (%s);" % (c.TYPE_CLASS["NUMERIC"], ", ".join(str(i) for i in GENERIC_LITERALS)))
    # conversion functions
    for word, frm, to, mode, ev, note in CONVERSIONS:
        w(row("form_conversion", dict(id=None, form_id=None, from_standard_type_id=STD[frm], to_standard_type_id=STD[to], mode=mode, notes=note, evidence=ev)).replace(
            "NULL, NULL,", "NULL, " + entry_form(word) + ",", 1))
    # device codes of the DOS layer
    for k, (dev, code, descr, page, ev) in enumerate(DEVICES, start=1):
        w(row("device_code", dict(id=ID + 50700 + k, layer_id=L_DOS, device=dev, code=code, description=descr, source_id=SRC_FDDNL, page=page,
                                  evidence=ev, operation="ADD", redefines_id=None)))
    # table status of DEVICE_CODES: every layer of the block
    st = [(L_DOS, "COMPLETE", "The drives are named `/1` and `/2` in the commands of the Dutch disk manual."),
          (L_CORE, "NOT_APPLICABLE", "The statements of the core BASIC name no device by a code."),
          (ID + 10002, "NOT_APPLICABLE", "The serial link has no device code."),
          (ID + 30003, "NOT_APPLICABLE", "The printer card is driven by its own statements, not by device codes."),
          (ID + 50002, "NOT_APPLICABLE", "The USB statements name no device by a code."),
          (ID + 60001, "NOT_APPLICABLE", "The 80-column board adds no device code."),
          (ID + 70001, "NOT_APPLICABLE", "The card statements select cards by slot, not by device code."),
          (ID + 80001, "NOT_APPLICABLE", "The printer card is driven by its own statements, not by device codes."),
          (ID + 90001, "NOT_APPLICABLE", "The F&M words name no device by a code.")]
    for lid, status, note in st:
        w("INSERT INTO table_status (table_kind_id, layer_id, status, notes) SELECT id, %d, %s, %s FROM table_kind WHERE code = 'DEVICE_CODES';"
          % (lid, q(status), q(note)))
    w("COMMIT;")
    return "\n".join(out) + "\n"


if __name__ == "__main__":
    path = os.path.join(HERE, "comx35_zzzzmodel.sql")
    text = generate()
    tmp = path + ".tmp"
    with open(tmp, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    os.replace(tmp, path)
    print("written", path)
