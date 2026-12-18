"""BASIC 2 BASIC - COMX-35 core: errors and limits seen on the Emma 02 (Test chat, blocks B08-B10, 2026-12-18).

Generates data/comx35_zzzzerrors.sql:   python data/comx35_zzzzerrors.py
Loaded after comx35_zzzzmodel.sql. The rows added here are unverified (verified = 0); the machine is the Emma 02 with the
V1.00 ROM and the expansion box. Nothing recorded from the ROM is deleted: where the machine does not raise an error that
the ROM table lists, the note of that error says so.
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import comx35 as c
from comx35 import q

L = c.L_CORE
T = " (TESTED on the Emma 02)"

# entry, error number, cause
NEW_ERRORS = [
    ("+", 15, "The result is too large" + T + "."), ("-", 15, "The result is too large" + T + "."), ("*", 15, "The result is too large" + T + "."),
    ("OR", 15, "An operand of `1E10`" + T + "."), ("XOR", 15, "An operand of `1E10`" + T + "."),
    ("^", 9, "`0^-1`" + T + "."),
    ("PRINT", 30, "A comparison inside the list: the first operand is printed and then the error comes; comparisons work only after IF" + T + "."),
    ("PRINT", 9, "A list that ends with an operator, as in `PRINT 1+`" + T + "."),
    ("LET", 44, "An integer above 2147483647" + T + "."),
    ("LET", 15, "A floating point number above 1.7E38, as 1.8E38" + T + "."),
    ("TAB", 6, "A negative argument" + T + "."),
    ("ASC", 54, "A number instead of a string, as in `ASC(5)`" + T + "."),
    ("CHR$", 9, "No argument, as in `CHR$()`" + T + "."),
    ("FOR...TO...STEP", 11, "`FOR I=1` with no TO" + T + "."),
    ("FVAL", 42, "`FVAL(\"1\")`" + T + "."),
    ("LEN", 1, "No argument, as in `LEN()`" + T + "."),
    ("TIMOUT", 28, "`TIMOUT(1,2)`" + T + "."),
    ("READ", 32, "`READ` with no more data in a program" + T + "."),
    ("CLD", 42, "An argument after the statement, as in `CLD 1`" + T + "."),
    ("CLS", 42, "An argument after the statement, as in `CLS 1`" + T + "."),
    ("DEG", 42, "An argument after the statement, as in `DEG 1`" + T + "."),
    ("RAD", 42, "An argument after the statement, as in `RAD 1`" + T + "."),
    ("NEW", 42, "An argument after the statement, as in `NEW 1`" + T + "."),
    ("RESTORE", 42, "`RESTORE 999`" + T + "."),
    ("EOD", 42, "An argument after the statement: the address is printed and then the error comes" + T + "."),
    ("EOP", 42, "An argument after the statement: the address is printed and then the error comes" + T + "."),
]

# entry, error code, text to add to the cause of a row that already exists (the ROM lists it, the machine did not raise it)
NOT_RAISED = [
    ("SQR", "E15", "Not raised for `SQR(1E38)`: the machine prints .1E+20" + T + "."),
    ("LOG", "E15", "Not raised for `LOG(1E38)`: the machine prints 87.4982" + T + "."),
    ("DIM", "E03", "Not raised by `DIM B(5)` done twice" + T + "."),
    ("IF...THEN", "E47", "Not raised by `IF 1=1 REM`" + T + "."),
    ("LIST", "E23", "Not raised by `LIST A`" + T + "."),
    ("DATA", "E31", "Not raised by `DATA 1,,2`" + T + "."),
]

# entry, text added to the notes
NOTES = [
    ("SIN", "`SIN(1E38)` keeps the machine busy for more than a minute" + T + "."),
    ("COS", "`COS(1E38)` keeps the machine busy for more than a minute" + T + "."),
    ("CPOS", "Row 0 is the top row, row 1 the row of the logo and row 23 the last row; row 24 wraps to the top. Column 39 is the last and column 40 wraps to 0. A negative value gives no error: row -1 lands on row 7 and column -1 on column 23" + T + "."),
    ("FORMAT", "The values 0 to 15 are accepted; -1 and 16 give error 6" + T + "."),
    ("FIXED", "-1 gives error 6; 99 gives no error" + T + "."),
    ("MUSIC", "No range error was seen for any value tried" + T + "."), ("NOISE", "No range error was seen for any value tried" + T + "."),
    ("TONE", "No range error was seen for any value tried" + T + "."), ("VOLUME", "No range error was seen for any value tried" + T + "."),
    ("SCREEN", "No range error was seen for any value tried" + T + "."), ("COLOR", "No range error was seen for any value tried" + T + "."),
    ("CHR$", "No range error was seen for any value tried" + T + "."), ("POKE", "No range error was seen for any value tried" + T + "."),
    ("DEFUS", "`DEFUS 5` gives no error" + T + "."),
    ("EDIT", "`EDIT 9999` opens the editor on an empty line" + T + "."),
    ("IF...THEN", "`IF 1 PRINT 8` gives error 16: there are no true and false numbers, only the comparison after IF decides" + T + "."),
]

TYPE_NOTES = [
    ("FLOAT", " The largest value is 1.7E38 (printed .17E+39); 1.8E38 gives error 15. Six digits are printed and the number is cut, not rounded, and a number below 1 is printed without the zero before the point" + T + "."),
    ("INT32", " The largest value is 2147483647; the next number gives error 44" + T + "."),
]


def generate():
    out = ["-- " + "=" * 69, "--  BASIC 2 BASIC - COMX-35 core: errors and limits seen on the Emma 02",
           "--  GENERATED FILE from data/comx35_zzzzerrors.py: edit that file and regenerate.", "-- " + "=" * 69, "",
           "PRAGMA foreign_keys = ON;", "BEGIN;", ""]
    w = out.append
    ent = lambda n: f"(SELECT id FROM entry WHERE name = {q(n)} AND layer_id = {L})"
    for name, num, cause in NEW_ERRORS:
        code = "E%02d" % num
        w("INSERT INTO entry_error (entry_id, form_id, parameter_id, error_code, operation, cause, verified, position) "
          f"SELECT e.id, (SELECT MIN(f.id) FROM syntax_form f WHERE f.entry_id = e.id), NULL, {q(code)}, 'ADD', {q(cause)}, 0, "
          "COALESCE((SELECT MAX(x.position) FROM entry_error x WHERE x.entry_id = e.id), 0) + 1 "
          f"FROM entry e WHERE e.name = {q(name)} AND e.layer_id = {L} "
          f"AND NOT EXISTS (SELECT 1 FROM entry_error y WHERE y.entry_id = e.id AND y.error_code = {q(code)});")
    for name, code, text in NOT_RAISED:
        w(f"UPDATE entry_error SET cause = COALESCE(cause || ' ', '') || {q(text)} WHERE entry_id = {ent(name)} AND error_code = {q(code)};")
    for name, text in NOTES:
        w(f"UPDATE entry SET notes = COALESCE(notes || ' ', '') || {q(text)} WHERE name = {q(name)} AND layer_id = {L};")
    for code, text in TYPE_NOTES:
        w(f"UPDATE data_type SET notes = COALESCE(notes, '') || {q(text)} WHERE id = {c.DATA_TYPE_ID[code]};")
    # constants with a base mark: @ takes four hexadecimal digits, # two (a byte)
    w("UPDATE parameter_kind_base_mark SET min_digits = 4, max_digits = 4, evidence = 'TESTED', "
      "notes = 'Manual: @1F3, @1F23. Tested on the Emma 02: `@1F3` gives error 27 and `@01F3` is accepted, so four digits are needed.' "
      f"WHERE parameter_kind_id = {c.PARAMETER_KIND_ID['NUM_EXPR']} AND mark = '@';")
    w("UPDATE parameter_kind_base_mark SET notes = 'Manual 5.2-5.3: #F8. Tested on the Emma 02: `LET B=#F8` gives 248. Letter case not tested.' "
      f"WHERE parameter_kind_id = {c.PARAMETER_KIND_ID['NUM_EXPR']} AND mark = '#';")
    w("COMMIT;")
    return "\n".join(out) + "\n"


if __name__ == "__main__":
    path = os.path.join(HERE, "comx35_zzzzerrors.sql")
    text = generate()
    tmp = path + ".tmp"
    with open(tmp, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    os.replace(tmp, path)
    print("written", path)
