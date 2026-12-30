"""BASIC 2 BASIC - COMX-35 core: errors and limits seen on the Emma 02 (Test chat, blocks B08-B10, 2026-12-18).

Generates data/comx35_170_errors.sql:   python data/comx35_170_errors.py
Loaded after comx35_180_model.sql. The rows added here are unverified (verified = 0); the machine is the Emma 02 with the
V1.00 ROM and the expansion box. Nothing recorded from the ROM is deleted: where the machine does not raise an error that
the ROM table lists, the note of that error says so.
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import comx35 as c
from comx35 import q as _q
from comx35_text import clean_text


def q(v):   # free texts carry no evidence word; the evidence values are written as literals, not through q
    return _q(clean_text(v))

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
    ("CALL", 5, "`CALL` or `CALL \"A\"`" + T + "."),
    ("USR", 5, "`PRINT USR` with no argument" + T + "."),
    ("USR", 9, "`PRINT USR(\"A\")`" + T + "."),
    ("TOUT", 42, "`TOUT \"A\"`: an argument after the statement" + T + "."),
    ("PSAVE", 42, "`PSAVE 1`: an argument after the statement" + T + "."),
    ("DSAVE", 42, "`DSAVE 1`: an argument after the statement" + T + "."),
    ("PLOAD", 57, "The tape was written by DSAVE" + T + "."),
    ("DLOAD", 58, "The tape was written by PSAVE (the machine gives 58, not 57)" + T + "."),
    ("POUT", 21, "No printer connected" + T + "."),
    ("MID$", 25, "`MID$(5,1,1)`" + T + "."),
    ("LET", 54, "`A$=5`" + T + "."),
    ("LET", 9, "`LET A=\"\"`" + T + "."),
    ("INPUT", 19, "A text typed for a numeric variable" + T + "."),
    ("READ", 19, "A text read into a numeric variable" + T + "."),
    ("RENUMBER", 64, "A missing target; the program is unchanged" + T + "."),
    ("DIM", 5, "A name of more than one letter, as `DIM AB(2)` or `DIM A1(2)`" + T + "."),
    ("DIM", 3, "`DIM 1A(2)` or `DIM 5(3)`" + T + "."),
    ("GOSUB", 13, "Recursion without end" + T + "."),
    ("NEXT", 26, "`NEXT I` while J is the innermost loop" + T + "."),
    ("<", 30, "In a PRINT list: the first operand is printed and then the error comes" + T + "."),
    ("<", 9, "After IF, text against text or against a number" + T + "."),
    ("<=", 30, "In a PRINT list: the first operand is printed and then the error comes" + T + "."),
    ("<=", 9, "After IF, text against text or against a number" + T + "."),
    ("<>", 30, "In a PRINT list: the first operand is printed and then the error comes" + T + "."),
    ("<>", 9, "After IF, text against text or against a number" + T + "."),
    ("=", 30, "In a PRINT list: the first operand is printed and then the error comes" + T + "."),
    ("=", 9, "After IF, text against text or against a number" + T + "."),
    (">", 30, "In a PRINT list: the first operand is printed and then the error comes" + T + "."),
    (">", 9, "After IF, text against text or against a number" + T + "."),
    (">=", 30, "In a PRINT list: the first operand is printed and then the error comes" + T + "."),
    (">=", 9, "After IF, text against text or against a number" + T + "."),
    ("AND", 30, "A text operand, as `\"A\" AND 1`: the text is printed and then the error comes" + T + "."),
    ("AND", 9, "A missing first operand, as `AND 1`" + T + "."),
    ("NOT", 5, "`NOT` with no parentheses, as `NOT 0`" + T + "."),
    ("NOT", 9, "`NOT(\"A\")`, `NOT(\"\")` or `NOT()`" + T + "."),
    ("NOT", 15, "`NOT(1E38)` or `NOT(-1E38)`" + T + "."),
    ("ABS", 9, "A text or an empty argument" + T + "."), ("ABS", 5, "No parentheses or two arguments" + T + "."),
    ("INT", 9, "A text or an empty argument" + T + "."), ("INT", 5, "No parentheses" + T + "."),
    ("SGN", 9, "A text or an empty argument" + T + "."), ("SGN", 5, "No parentheses" + T + "."),
    ("RND", 8, "`RND(0)`" + T + "."), ("RND", 9, "A text or an empty argument" + T + "."), ("RND", 15, "`RND(1E38)`" + T + "."),
    ("PI", 30, "An argument after PI: the value is printed and then the error comes" + T + "."),
    ("PEEK", 9, "A text or an empty argument" + T + "."), ("PEEK", 5, "No parentheses" + T + "."),
    ("FNUM", 9, "A text, an empty string or an empty argument" + T + "."), ("FNUM", 5, "No parentheses" + T + "."), ("FNUM", 15, "`FNUM(1E38)`" + T + "."),
    ("KEY", 30, "An argument after KEY: the value 0 is printed and then the error comes" + T + "."),
    ("MEM", 30, "An argument after MEM: the value is printed and then the error comes" + T + "."),
    ("DEFUS", 9, "A text or no argument" + T + "."),
    ("TRACE", 9, "A text or no argument" + T + "."),
    ("RESTORE", 42, "`RESTORE 999`" + T + "."),
    ("EOD", 42, "An argument after the statement: the address is printed and then the error comes" + T + "."),
    ("EOP", 42, "An argument after the statement: the address is printed and then the error comes" + T + "."),
]

# entry, error code, text to add to the cause of a row that already exists (the ROM lists it, the machine did not raise it)
NOT_RAISED = [
    ("POUT", "E62", "Not raised with no printer: error 21 comes" + T + "."),
    ("INPUT", "E33", "Not raised by an empty answer to `INPUT A$`: it is accepted and LEN gives 0" + T + "."),
    ("SQR", "E15", "Not raised for `SQR(1E38)`: the machine prints .1E+20" + T + "."),
    ("LOG", "E15", "Not raised for `LOG(1E38)`: the machine prints 87.4982" + T + "."),
    ("DIM", "E03", "Not raised by `DIM B(5)` done twice" + T + "."),
    ("IF...THEN", "E47", "Not raised by `IF 1=1 REM`" + T + "."),
    ("LIST", "E23", "Not raised by `LIST A`" + T + "."),
    ("DATA", "E31", "Not raised by `DATA 1,,2`" + T + "."),
]

# entry, text added to the notes
NOTES = [
    ("NOT", "The result is 255 minus the low byte of the argument (`NOT(0)` 255, `NOT(5)` 250, `NOT(256)` 255, `NOT(-1)` 0); 1.5 is rounded to 2 first (INFERRED from the values). `IF NOT(0) THEN ...` gives error 9" + T + "."),
    ("AND", "`256 AND 1` gives 0 and `32768 AND 1` gives 0: only the low byte counts" + T + "."),
    ("ABS", "`ABS(1E38)` prints .1E+39 with no error" + T + "."),
    ("INT", "`INT(-2.5)` gives -3 and `INT(1E38)` prints .1E+39 with no error" + T + "."),
    ("PEEK", "The address wraps modulo 65536: `PEEK(65536)` equals `PEEK(0)` and `PEEK(-1)` equals `PEEK(65535)`; no range error" + T + ". A fractional address is rounded: `PEEK(20000.9)` reads address 20001" + T + "."),
    ("FNUM", "`FNUM(2.5)` gives 3 and `FNUM(-2.5)` gives -3" + T + "."),
    ("RND", "`RND` alone gives a value below 1; `RND(1)` gave 0, `RND(10)` gave 2 and `RND(-1)` gave 0" + T + "."),
    ("DEFUS", "No range error: `DEFUS -1`, `DEFUS 65536`, `DEFUS 4399` and `DEFUS 5000` were accepted; `DEFUS 4400` raises the free memory (MEM 30934 to 43990)" + T + "."),
    ("TRACE", "In a program `TRACE 1` shows `TR [line]` before each next line until `TRACE 0`" + T + "."),
    ("END", "No error with an argument (`END 5`), as the last line, inside a loop (the program stops) or typed alone" + T + "."),
    ("RETURN", "No error without GOSUB, with an argument or alone" + T + "."),
    ("EDIT", "No error for a missing line or for no argument: the editor opens (with no argument it shows line 10); the keys typed afterwards go into the editor line" + T + "."),
    ("FOR...TO...STEP", "The loop variable can be changed inside the loop; the limit is evaluated once; the same variable in two nested loops runs with no error" + T + "."),
    ("GOSUB", "Nested and recursive calls work" + T + "."),
    ("DEFINT", "An integer variable rounds: `A=5.7` gives 6" + T + "."),
    ("DIM", "Names are one letter. `DIM A(1+1)` is accepted; an index outside the dimension, also 0, gives error 2; `DIM A$(2)` gave error 3 on a fresh machine and A$(1) worked afterwards (not explained)" + T + "."),
    ("PRINT", "The comma zones start at columns 0, 8 and 16; TAB moves to any column" + T + "."),
    ("CHR$", "`CHR$(13)` ends a string (LEN gives 2)" + T + "."),
    ("DATA", "`DATA 1+1` is evaluated: READ gives 2" + T + "."),
    ("PSAVE", "With no program the tape is still written (29.0 s)" + T + "."),
    ("DSAVE", "With no variables the tape is still written (25.4 s)" + T + "."),
    ("RENUMBER", "Error 63 (memory) not tried."),
    ("SIN", "`SIN(1E38)` keeps the machine busy for more than a minute" + T + "."),
    ("COS", "`COS(1E38)` keeps the machine busy for more than a minute" + T + "."),
    ("CPOS", "Row 0 is the top row, row 1 the row of the logo and row 23 the last row; row 24 wraps to the top. Column 39 is the last and column 40 wraps to 0. A negative value gives no error: row -1 lands on row 7 and column -1 on column 23" + T + "."),
    ("FORMAT", "The values 0 to 15 are accepted; -1 and 16 give error 6" + T + ". A fractional value is rounded to the nearest integer: 0.5 acts as 0 (12345 prints *), 5.9 as 5 (12345 prints with one leading space), -0.5 and 15.5 give error 6" + T + "."),
    ("STR$", "`PRINT STR$(5)+STR$(6)` prints 5 and `A$=STR$(5)+STR$(6)` gives a string of length 1: the second operand is not appended" + T + "."),
    ("LIST", "Line numbers: 0, 1 and 65534 are accepted and run; 65536 wraps to line 0; -1 gives error 27 and nothing is stored; 1.5 resets the machine (the COMX logo and copyright screen appear); line 65535 fills the screen with dotted garbage and the machine hangs when it is listed or reached by GOTO" + T + ". `GOTO 0` with no line 0 gives error 46" + T + "."),
    ("FIXED", "-1 gives error 6; 99 gives no error" + T + "."),
    ("MUSIC", "No range error was seen for any value tried" + T + "."), ("NOISE", "No range error was seen for any value tried" + T + "."),
    ("TONE", "No range error was seen for any value tried" + T + "."), ("VOLUME", "No range error was seen for any value tried" + T + "."),
    ("SCREEN", "No range error was seen for any value tried" + T + "."), ("COLOR", "No range error was seen for any value tried" + T + "."),
    ("CHR$", "No range error was seen for any value tried" + T + "."), ("POKE", "No range error was seen for any value tried" + T + ". With the parentheses form `POKE (20000,v)` a value is rounded to the nearest integer (halves away from zero) and the byte wraps modulo 256: 255.9 gives 0, -0.5 gives 255, 0.5 gives 1, 254.5 gives 255, 256.1 gives 0" + T + "."),
    ("DEFUS", "`DEFUS 5` gives no error" + T + "."),
    ("DSAVE", "Arrays are saved and come back with DLOAD; simple variables do not: after DLOAD, A and B set to 5 and 7 stay 0, also when set to 0 before and when saved together with an array" + T + ". String variables are saved and come back" + T + ". The manual says numbers, strings and/or arrays are saved."),
    ("DLOAD", "Arrays and string variables come back; simple numeric variables stay 0" + T + ". DLOAD dimensions the saved array itself, also with no DIM before; with `DIM A(5)` before, a saved array of 3 elements replaces it and `A(4)` gives error 2; two arrays and a two-dimensional array come back too" + T + ". The manual says numbers, strings and/or arrays are loaded."),
    ("PSAVE", "A program saved with PSAVE comes back with PLOAD, LIST shows it and RUN works" + T + "."),
    ("INPUT", "The prompt text is followed by a space, as in `INPUT \"NAME\" A$`; a `;` or a `,` after the text gives error 21" + T + "."),
    ("EDIT", "`EDIT 9999` opens the editor on an empty line" + T + "."),
    ("IF...THEN", "`IF 1 PRINT 8` gives error 16: there are no true and false numbers, only the comparison after IF decides" + T + "."),
]

TYPE_NOTES = [
    ("FLOAT", " The largest value is 1.7E38 (printed .17E+39); 1.8E38 gives error 15. Six digits are printed and the number is cut, not rounded, and a number below 1 is printed without the zero before the point" + T + "."),
    ("INT32", " The largest value is 2147483647; the next number gives error 44" + T + "."),
]


NO_ERRORS_TESTED = ["END", "RETURN", "EDIT"]


def generate():
    out = ["-- " + "=" * 69, "--  BASIC 2 BASIC - COMX-35 core: errors and limits seen on the Emma 02",
           "--  GENERATED FILE from data/comx35_170_errors.py: edit that file and regenerate.", "-- " + "=" * 69, "",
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
        w(f"UPDATE data_type SET notes = COALESCE(notes || ' ', '') || {q(text)} WHERE id = {c.DATA_TYPE_ID[code]};")
    # constants with a base mark: @ takes four hexadecimal digits, # two (a byte)
    w("UPDATE parameter_kind_base_mark SET min_digits = 4, max_digits = 4, evidence = 'TESTED', "
      "notes = 'Manual: @1F3, @1F23. Tested on the Emma 02: `@1F3` gives error 27 and `@01F3` is accepted, so four digits are needed. The prefix is code $40, typed with [[SHIFT]] + [[0]]: the keyboard diagram of the quick reference guide shows the solid block as the upper legend of the key 0 (INFERRED; not tested yet). [3] p. 139 The COMX-35 has no @ glyph: the character at $40 is a solid block, so the manual prints the prefix as a block and the screen shows a block.' "
      f"WHERE parameter_kind_id = {c.PARAMETER_KIND_ID['NUM_EXPR']} AND mark = '@';")
    w("UPDATE parameter_kind_base_mark SET notes = '[2] sec. 5.2-5.3: #F8. Tested on the Emma 02: `LET B=#F8` gives 248. Letter case not tested.' "
      f"WHERE parameter_kind_id = {c.PARAMETER_KIND_ID['NUM_EXPR']} AND mark = '#';")
    for name in NO_ERRORS_TESTED:
        w(f"UPDATE entry SET no_errors = 1, notes = COALESCE(notes || ' ', '') || 'No error was seen for any text tried (on the Emma 02).' WHERE name = {q(name)} AND layer_id = {L};")
    w("COMMIT;")
    return "\n".join(out) + "\n"


if __name__ == "__main__":
    path = os.path.join(HERE, "comx35_170_errors.sql")
    text = generate()
    tmp = path + ".tmp"
    with open(tmp, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    os.replace(tmp, path)
    print("written", path)
