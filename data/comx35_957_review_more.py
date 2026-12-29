"""BASIC 2 BASIC - COMX-35: Rule T reviews of the V1.04 serial commands and of USB AIBO / USB CLS, battery B33, 2026-12-27.

Generates data/comx35_957_review_more.sql:   python data/comx35_957_review_more.py
Source: data/sources/comx35/coverage_rulet_more.csv (Test, battery B33 on Emma 02: V1.04 on the HSDC configuration without a serial signal,
V1.04 ROM in the expansion box, Super Board V1.2). A property with cases is CORRECTED here (this file adds the result to the notes or the
errors of the entry); a property with no case is NOT_COVERED, never omitted. Cases that do not show the loading itself (PLOAD and DLOAD
from a tape file) are named as such in the notes. Nothing here sets verified.
"""
import csv
import os

from comx35_text import clean_text

HERE = os.path.dirname(os.path.abspath(__file__))
DATE = "2026-12-27"
V104, SB = 510002, 550002
PROPS = ["SYNTAX", "LIMITS", "PARAMETER_TYPES", "VARIABLE_TYPES", "RETURN_TYPE", "ERRORS", "EFFECT", "VERSION_DIFFERENCES"]
RUN = {V104: "Emma 02, V1.04 on the HSDC configuration without a serial signal and on the box with the V1.04 ROM",
       SB: "Emma 02, Super Board V1.2"}

# (entry, layer) -> (note, [(error number, cause, position)], statement to replace in the notes or None)
E = {
    ("BAUD", V104): (
        "Battery B33: with no serial signal every form (`BAUD`, `BAUD 1`, `BAUD 1,2`, `BAUD \"A\"`, `BAUD ()`) shows the command line and never returns: "
        "no error and no READY. In a program the statement after `BAUD` is not reached.", [], None),
    ("PSAVE", V104): (
        "Battery B33: on the HSDC configuration without a tape file `PSAVE` returns at once, with or without a program, and in a program the next line runs. "
        "`PSAVE 1` gives error 52, `PSAVE \"A\"` and `PSAVE ()` error 9, `PSAVE A$` error 54. On the expansion box with the V1.04 ROM `PSAVE`, `PSAVE 1` and `PSAVE` "
        "with no program complete without error and without the file dialog; whether the tape file was written was not checked.",
        [(52, "`PSAVE 1`.", 1), (9, "`PSAVE \"A\"` or `PSAVE ()`.", 2), (54, "`PSAVE A$`.", 3)], None),
    ("PLOAD", V104): (
        "Battery B33: on the HSDC configuration with no serial signal `PLOAD` shows the command line and waits, and in a program the next line is not reached. "
        "`PLOAD 1`, `PLOAD \"A\"` and `PLOAD ()` give error 42. On the box with the V1.04 ROM `PLOAD` ends with a yellow screen, the banner BASIC V1.00 and READY; "
        "`PLOAD 1` waits and `PLOAD \"A\"` gives error 21. With a tape file mounted the results are the same and no program is loaded: these cases do not show the "
        "loading itself.", [(42, "`PLOAD 1`, `PLOAD \"A\"` or `PLOAD ()` (HSDC configuration).", 1), (21, "`PLOAD \"A\"` on the box with the V1.04 ROM.", 2)], None),
    ("DSAVE", V104): (
        "Battery B33: on the HSDC configuration `DSAVE` returns at once when there are no variables or only a string (`A$`). With numeric variables or an array Emma opens "
        "the file dialog of the operating system; with a tape file set it returns and the next line runs. `DSAVE 1` and `DSAVE \"A\"` give error 42. `I%=3` gives error 27, "
        "so an integer variable cannot be created and saved. On the box with the V1.04 ROM every form tried completes without the dialog; whether the tape file was "
        "written was not checked.", [(42, "`DSAVE 1` or `DSAVE \"A\"`.", 1)], None),
    ("DLOAD", V104): (
        "Battery B33: on the HSDC configuration with no serial signal `DLOAD` shows the command line and waits, and in a program the next line is not reached. "
        "`DLOAD 1`, `DLOAD \"A\"` and `DLOAD ()` give error 42. On the box with the V1.04 ROM `DLOAD` gives error 21 and A and B stay 0; with an array it gives error 21 "
        "and then error 2 for `PRINT A(1),A(2)`; `DLOAD 1` and `DLOAD \"A\"` wait. With a tape file mounted the results are the same and no data is loaded: these cases do "
        "not show the loading itself.", [(42, "`DLOAD 1`, `DLOAD \"A\"` or `DLOAD ()` (HSDC configuration).", 1), (21, "`DLOAD` on the box with the V1.04 ROM.", 2)], None),
    ("USB AIBO", SB): (
        "Battery B33: `USB AIBO` prints the dedication text, also from a program. Any argument (`X`, `1`, `()`, `1,2`) gives the message INVALID PARAMETER, which has no "
        "error number.", [], None),
    ("USB CLS", SB): (
        "Battery B33: `USB CLS` clears the screen, also from a program (only the output after the clear remains). Any argument (`X`, `1`, `()`, `1,2`) gives the message "
        "UNACCEPTABLE LINE END OR NON-EXECUTABLE STATEMENT, which has no error number; the screen is cleared first and the next statement works.", [],
        ("the effect is from the name and the start-up code, da verificare", "the effect was run on Emma 02")),
}


def q(s):
    return "'" + clean_text(s).replace("'", "''") + "'"


def main():
    cases = {}
    for r in csv.DictReader(open(os.path.join(HERE, "sources", "comx35", "coverage_rulet_more.csv"), encoding="utf-8", newline="")):
        cases.setdefault(r["entry"], []).append(r)
    out = ["-- generated by data/comx35_957_review_more.py", "BEGIN;"]
    rid, eid = 598400, 598800
    for (name, layer), (note, errors, repl) in E.items():
        sel = "name = %s AND layer_id = %d AND id BETWEEN 500000 AND 599999" % (q(name), layer)
        rows = cases[name]
        if repl:
            out.append("UPDATE entry SET notes = replace(notes, %s, %s) WHERE %s;" % ("'" + repl[0] + "'", "'" + repl[1] + "'", sel))   # raw strings: q() capitalises
        out.append("UPDATE entry SET notes = COALESCE(notes || ' ', '') || %s WHERE %s;" % (q(note), sel))
        for number, cause, pos in errors:
            eid += 1
            out.append("INSERT INTO entry_error (id, entry_id, form_id, parameter_id, error_code, operation, cause, evidence, verified, position) "
                       "SELECT %d, e.id, NULL, NULL, 'E%02d', 'ADD', %s, 'TESTED', 0, %d FROM entry e WHERE e.%s AND NOT EXISTS "
                       "(SELECT 1 FROM entry_error x WHERE x.entry_id = e.id AND x.error_code = 'E%02d');" % (eid, number, q(cause), pos, sel, number))
        for prop in PROPS:
            ids = sorted(r["case_id"] for r in rows if r["property"] == prop)
            if prop == "ERRORS":
                ids = sorted(set(ids) | {r["case_id"] for r in rows if r["error"].strip()})
            if prop == "VERSION_DIFFERENCES":
                outcome, text = "NOT_COVERED", "Only the V1.04 ROM was run (HSDC configuration and box); no comparison with other versions."
            elif not ids:
                outcome, text = "NOT_COVERED", "No case of the battery covers it."
            else:
                outcome = "CORRECTED"
                text = "%s: cases %s." % (RUN[layer], ", ".join(ids) if len(ids) < 6 else "%s to %s" % (ids[0], ids[-1]))
            rid += 1
            out.append("INSERT INTO entry_review (id, entry_id, property, outcome, reviewed_on, source_id, notes) "
                       "SELECT %d, id, %s, %s, %s, NULL, %s FROM entry WHERE %s;" % (rid, q(prop), q(outcome), q(DATE), q(text), sel))
    # entries that are not TESTED (no review row): the results go to the notes
    extra = {
        ("USB SHAPE", SB): "Battery B33: every hexadecimal string tried (10, 16 and 18 digits, codes 0, 65 and 255) gives UNACCEPTABLE CHARACTER IN HEXADECIMAL NUMBER, which has no error number, "
                           "and the character keeps its shape; without parentheses the message is PARENTHESES MISSING IN ARGUMENT. "
                           "The example of the manual, `USB SHAPE (65,\"00112233445566778899AABBCCDDEEFF\")`, is accepted and the character changes shape (cases C2462-C2474): 32 hexadecimal digits are needed; 30 digits, 31 digits and the empty string give UNACCEPTABLE CHARACTER IN HEXADECIMAL NUMBER; 34 digits are accepted and the extra digits are ignored. "
                           "Code 255 is accepted; code 0 is accepted but a later `PRINT CHR$(0)` gives LINE BUFFER OVERFLOW AT LINE 0 and garbage on the screen; code 256 acts like 0; code -1 gives ARGUMENT OUT OF RANGE. A string variable as pattern is accepted without message but the character does not change; a number gives STRING VARIABLE NOT DEFINED. It works in a program. Lower case digits were not tried (the keyboard of Emma gives capitals only).",
        ("CARD", 570001): "Battery B33: `CARD S1` is accepted; `S0`, `S5`, `S9`, `S`, `X`, `1`, `()` and `S(1)` give SYNTAX ERROR; `S4` selects the 80-column board; `S1 S2` and `S1,2` give error 42. "
                          "On the thermal card configuration (FDC, thermal printer, 32K RAM and joy card): `T0`, `T1`, `T4` and `T7` are accepted without message; `T2` and `T6` are accepted and the next typed line shows no output and no READY (it waits); `T3` is accepted and PRINT leaves a blank line before the result; `T5` asks OUTPUT TO SCREEN(S) OR PRINTER(P) and waits; `T8` gives WRONG SELECT CODE (the ROM selector accepts only the codes 0, 1, 3, 5, 8, 9 and 11, so the graphic dump body is not reached); `T9` and `T` give SYNTAX ERROR; after `CARD T3` PRINT \"HELLO\" prints HELLO on the screen and no printer file is written (cases C2475-C2486). `CARD T5` answered with `S` dumps the memory on the screen in hexadecimal with the ASCII on the right, scrolling, and no address prompt appears; with `P` nothing more is shown and READY does not return (the dump goes to the printer); with `X` the question is repeated. `CALL (@C0F0)` gives WRONG SELECT CODE like `T8` (without `CARD T3` before it no message and READY). After `CARD T2` or `CARD T6` the typed lines are echoed with no READY and no output until `CARD T1` restores READY (cases C2487-C2493). Printer window of Emma (COMX Thermal Printer Output): `T7` prints a sheet with the logo COMX 35 in large blocks, THERMAL PRINTER underlined, eight rows of the letters and eight rows of the digits each between two boxes, a rule and the line SERIAL NO. DATE TESTED BY (the counters (ROM)= and (COUNTER) were not printed); `T2`, `T3` and `T6` print the whole dialogue (the typed line, the result and READY); `T3` with LIST prints the program lines; `PRINT \"A\",\"B\";\"C\"` prints A, eight columns of space, then BC; `T5` answered with `P` prints a dump from address 0200 with 8 bytes per row, the address on the left and the ASCII on the right, and no start or end is asked (the same layout as on the screen); `T2` and `T6` show no difference in the window (cases C2486-C2497). On the box without the card `T0`, `T8`, `T9` and `T` print NO THERMAL PRINTER CARD; `P0` prints <NO-SUCH-COMMAND>, `P11` is accepted, `P12` and `P` give SYNTAX ERROR; `B0` and `B3` are accepted, "
                          "`B4` gives SYNTAX ERROR and `B` prints 0; `V` prints MEMORY NOT MATCH; `Q` is accepted silently and `CARD M` prints O.K.",
        ("PSAVE", 510002): "Tape test on the box with the V1.04 ROM: PSAVE returns at once and the tape file holds only silence, so the command does not write audio to the tape (it sends the bytes to the serial line, from the code).",
        ("DSAVE", 510002): "Tape test on the box with the V1.04 ROM: DSAVE returns at once and the tape file holds only silence; PLOAD and DLOAD from that file load nothing.",
    }
    for (name, layer), note in extra.items():
        out.append("UPDATE entry SET notes = COALESCE(notes || ' ', '') || %s WHERE name = %s AND layer_id = %d AND id BETWEEN 500000 AND 599999;" % (q(note), q(name), layer))
    out.append("COMMIT;")
    with open(os.path.join(HERE, "comx35_957_review_more.sql"), "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(out) + "\n")
    print("written")


main()
