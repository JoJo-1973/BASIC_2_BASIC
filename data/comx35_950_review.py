"""BASIC 2 BASIC - COMX-35: Rule T reviews (entry_review), notes and errors from the battery, 2026-12-27.

Generates data/comx35_950_review.sql:   python data/comx35_950_review.py
Source: data/sources/comx35/coverage_rulet.csv (Test, battery B30-rulet on Emma 02, COMX BASIC V1.03 bare PAL; DOS cases
also on the box). A property with at least one case is CONFIRMED when the data already said it and CORRECTED when this
file (or the generator of the entry) changed the data after the battery; a property with no case is NOT_COVERED (never
omitted). VERSION_DIFFERENCES is NOT_COVERED everywhere: only V1.03 (and DOS V1.4 on the box) was run.
Nothing here sets verified.
"""
import csv
import os

from comx35_text import clean_text

HERE = os.path.dirname(os.path.abspath(__file__))
DATE = "2026-12-27"
CORE = 500001
PROPS = ["SYNTAX", "LIMITS", "PARAMETER_TYPES", "VARIABLE_TYPES", "RETURN_TYPE", "ERRORS", "EFFECT", "VERSION_DIFFERENCES"]
RUN = "Emma 02, V1.03 bare PAL (TESTED)"

REL = "Relational operators work only inside IF: PRINT 1=1 gives error 30. A chain such as 1=2=3, 1>2>3 or 1>=2>=3 is accepted and the THEN part is not run; 1<>2<>3 and 1<2<3 give error 42. A string literal on the left gives error 9. The cases with an integer variable and string variables on one line all stopped with error 54 (the line `I%=5` itself gives error 27 in direct mode): not conclusive, to be rerun with string variables only."

# entry -> (corrected properties, text appended to the notes of the entry, [(error number, cause, position)])
ENTRIES = {
    "FORMAT": (["SYNTAX", "ERRORS", "LIMITS", "EFFECT"],
        "Battery B30: 1 to 6 print the asterisks for 1/3 (the number does not fit), 7 and above print .333334 right-aligned in the field; 0 turns the format off; 16, 255, 256, 257 and -1 give error 6 and keep the previous format; `FORMAT \"3\"` error 9; `FORMAT 3,4` error 42 (the format stays); `FORMAT (3)` and `FORMAT 3.5` are accepted (3.5 acts as 3); a string is never cut; NEW restores the default format.",
        [(42, "More than one argument, `FORMAT 3,4`; the format stays.", 3)]),
    "CALL": (["SYNTAX", "ERRORS", "LIMITS", "PARAMETER_TYPES", "EFFECT"],
        "Battery B30: the parentheses are required (`CALL`, `CALL @C000` and `CALL (@C000` give error 5; `CALL (@C000 1 2)` error 5; `CALL ()` and `CALL (\"A\")` error 9); with five arguments after the address error 36 (two were accepted; three and four not tested). No range check: 0, -1, 65536, @FFFF, 49152.5 and a variable holding 49152 all end in the restart of the machine (V1.03 banner; the next typed character is lost). In a program the restart happens at the CALL: the next line is not run.",
        [(9, "`CALL ()` or a string argument, `CALL (\"A\")`.", 2), (36, "Five arguments after the address.", 3)]),
    "USR": (["SYNTAX", "ERRORS", "LIMITS", "PARAMETER_TYPES", "EFFECT"],
        "Battery B30: as CALL. The parentheses are required (`PRINT USR` and `USR @C000` give error 5; `USR()` and `USR(\"A\")` error 9); an extra argument is accepted (`USR(@C000,1)`). No range check: 0, -1, 65536, @FFFF and a variable all restart the machine; in a program the next line is not run.",
        [(5, "`USR` without argument or without parentheses.", 1), (9, "`USR()` or a string argument.", 2)]),
    "MEM": (["SYNTAX", "ERRORS", "EFFECT"],
        "Battery B30: MEM is a function: `MEM` alone and `MEM=1` give error 42; `MEM()` and `MEM(1)` print the value and then error 30; `A$=MEM` gives error 54. Costs measured: DIM A(10) 45 bytes, DIM B(100) 405 bytes, a 50-character string 54 bytes (a copy costs 54 again), a stored program line `10 PRINT 1` 10 bytes, NEW gives the bytes back. The value is the same on the bare machine and on the box.",
        [(42, "`MEM` as a statement, or `MEM=1`.", 2), (54, "`A$=MEM`: a number into a string variable.", 3)]),
    "TOUT": (["SYNTAX", "ERRORS"],
        "Battery B30: the bare form gives no output and no error; any argument (`TOUT 1`, `TOUT (1)`, `TOUT \"A\"`, `TOUT 1,2`) gives error 42. In a program, after the line `10 TOUT` the screen echoes nothing more.",
        [(42, "Any argument after TOUT.", 1)]),
    "POUT": (["SYNTAX"],
        "Battery B30: every form tested (`POUT`, `POUT 1`, `POUT \"A\"`) gives error 62 on the bare machine and error 21 on the box.",
        []),
    "STR$": (["SYNTAX", "ERRORS", "LIMITS", "PARAMETER_TYPES", "RETURN_TYPE"],
        "Battery B30: `STR$` alone, `STR$ 5` and `STR$(1,2)` give error 5; `STR$()` and `STR$(\"A\")` error 9. No limit at 32767, 32768, 65535, 65536, -32768 or -32769 (all printed in full); 1E10 gives .1E+11, 1E-10 gives .1E-09; `STR$(-12)` has length 3. `STR$(5)+STR$(6)` printed only the first part: to be re-checked against a variable before it is stated.",
        [(5, "`STR$` without argument, without parentheses or with two arguments.", 1), (9, "`STR$()` or a string argument.", 2)]),
    "DOS": (["SYNTAX", "ERRORS", "EFFECT"],
        "Battery B30: on the bare machine `DOS` with anything after it gives error 62. On the box the first DOS statement prints the banner (DOS V1.4) and then, for `DOS`, `DOS FOO`, `DOS,CAT` and `DOS 1`, error 126; `10 DOS CAT` in a program lists the disk, `10 DOS FOO` gives error 126 AT LINE 10.",
        [(62, "Without the DOS ROM (bare machine).", 1)]),
    "+": (["SYNTAX", "LIMITS", "ERRORS", "PARAMETER_TYPES"],
        "Battery B30: numbers add (32768+1=32769, 65536+1=65537: no 16-bit limit; 999999+1 prints .1E+07); strings concatenate (a 120-character string is accepted, 120+120 gives error 54); `1+\"A\"` gives error 9 and `\"A\"+1` error 54; `1+-2` and `1++1` give error 9 while `-1+2` and `+1` are accepted; 1E38+1E38 gives error 15.",
        [(9, "`1+\"A\"`, `1+-2` or `1++1`.", 2), (15, "Overflow: 1E38+1E38.", 3)]),
}
for op in ("=", "<>", "<", ">", "<=", ">="):
    ENTRIES[op] = (["SYNTAX", "ERRORS", "PARAMETER_TYPES"] if op in ("=", "<>") else ["SYNTAX", "ERRORS"], "Battery B30: " + REL, [])


def q(s):
    return "'" + clean_text(s).replace("'", "''") + "'"


def main():
    cases = {}
    path = os.path.join(HERE, "sources", "comx35", "coverage_rulet.csv")
    for r in csv.DictReader(open(path, encoding="utf-8", newline="")):
        cases.setdefault((r["entry"], r["property"]), []).append(r["case_id"])
    out = ["-- generated by data/comx35_950_review.py", "BEGIN;"]
    rid, eid = 598000, 598500
    for name, (corrected, note, errors) in ENTRIES.items():
        sel = "name = %s AND layer_id = %d AND id BETWEEN 500000 AND 599999" % (q(name), CORE)
        out.append("UPDATE entry SET notes = COALESCE(notes || ' ', '') || %s WHERE %s;" % (q(note), sel))
        for number, cause, pos in errors:
            eid += 1
            out.append(
                "INSERT INTO entry_error (id, entry_id, form_id, parameter_id, error_code, operation, cause, evidence, verified, position) "
                "SELECT %d, e.id, NULL, NULL, 'E%02d', 'ADD', %s, 'TESTED', 0, %d FROM entry e WHERE e.%s AND NOT EXISTS "
                "(SELECT 1 FROM entry_error x WHERE x.entry_id = e.id AND x.error_code = 'E%02d');"
                % (eid, number, q(cause + " (TESTED on the Emma 02, battery B30.)"), pos, sel.replace("name", "name", 1), number))
        for prop in PROPS:
            ids = sorted(cases.get((name, prop), []))
            if prop == "VERSION_DIFFERENCES":
                outcome, text = "NOT_COVERED", "Only V1.03 (bare) and DOS V1.4 (box) were run."
            elif not ids:
                outcome, text = "NOT_COVERED", "No case of the battery covers it."
            elif prop == "VARIABLE_TYPES" and name in ("=", "<>", "<", ">", "<=", ">="):
                outcome, text = "NOT_COVERED", "Cases %s inconclusive (mixed line gives error 54 at line 30); rerun asked." % ", ".join(ids)
            else:
                outcome = "CORRECTED" if prop in corrected else "CONFIRMED"
                text = "%s: cases %s." % (RUN, ", ".join(ids) if len(ids) < 6 else "%s to %s" % (ids[0], ids[-1]))
            rid += 1
            out.append(
                "INSERT INTO entry_review (id, entry_id, property, outcome, reviewed_on, source_id, notes) "
                "SELECT %d, id, %s, %s, %s, NULL, %s FROM entry WHERE %s;" % (rid, q(prop), q(outcome), q(DATE), q(text), sel))
    # Rule T: the examples run on Emma become TESTED when the entry has its 8 reviews (the entries of this file)
    path_ex = os.path.join(HERE, "sources", "comx35", "coverage_examples.csv")
    for r in csv.DictReader(open(path_ex, encoding="utf-8", newline="")):
        ev = (r.get("evidence_to_set") or "").strip()
        if r["entry"] in ENTRIES and r["layer"] == "COMX35_V100_core" and (r.get("emma_result") or "").strip() \
                and ev.upper().startswith("TESTED"):
            out.append("UPDATE example SET evidence = 'TESTED' WHERE entry_id IN (SELECT e.id FROM entry e WHERE e.name = %s "
                       "AND e.layer_id = %d AND e.id BETWEEN 500000 AND 599999) AND title = %s AND code = %s;"
                       % (q(r["entry"]), CORE, q(r["title"]), q(r["code"])))
    out.append("COMMIT;")
    path = os.path.join(HERE, "comx35_950_review.sql")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(out) + "\n")
    print("written", path)


main()
