"""Test worklists and coverage report generated from the built database (read-only, D-0029). One run for all dialects.

  python tools/testsuite/gen_from_db.py            writes tests/coverage/<DIALECT>.json and tests/coverage/summary.csv
  python tools/testsuite/gen_from_db.py CODE...    only those dialect codes (dialect.code)
  python tools/testsuite/gen_from_db.py --print    prints the summary only, writes nothing

It never writes the database, data/*.py or the site. Items (one per fact to check) by task of docs/rules/test-suites.md:
  2 limit      parameter_limit: the ends and the values just outside, with the declared error
  3 return     syntax_form.return_min/return_max, and forms with returns_value = 0 (must be an error in an expression)
  4 error      each error of v_entry_error (number, message) for the dialect
  5 feature    each recorded feature value (v_dialect_feature_all)
  6 difference entries with difference_notes (a case on both versions)
  7 no_errors  entries marked no_errors = 1 (attack them) and entries with no recorded error (candidates)
  10 types     data types (range, width, signedness, precision, BCD, suffix), variable kinds (name rule, role, indices), parameter
               kinds (what the parameter accepts) and conversions: does the machine behave as the recorded type says?
An item is `covered` when a case of tests/<dir>/tests.json has its key in "covers" (list of item keys) or, for Dartmouth, an id
"E<edition> <entry>: <error code>". `probe` is a line derived from the syntax tree of the form (placeholders for the parameters):
it has NOT been run and may need review; where the form cannot be rendered it is null (write the case by hand).
Results of the cases stay INFERRED; only the user sets `verified`.
"""
import csv
import json
import os
import re
import sqlite3
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
DB = os.path.join(ROOT, "basic2basic.db")
OUT = os.path.join(ROOT, "tests", "coverage")
TESTDIR = {"SINCLAIR": "zx80", "CASIO": "fx700p", "DARTMOUTH": "dartmouth", "APPLE1": "apple1", "COMX35": "comx35"}
MANDATORY_TESTS = [("UNARY_PLUS", "Unary plus (+5, +A, -+5, +\"A\"): accepted or not, result, precedence")]   # user decision 20/12/2026
MANDATORY_FEATURES = [("STRINGS_AS_ARRAYS", "Strings as arrays of characters"), ("DIM_REQUIREMENT", "DIM requirement of arrays"),
                      ("MAX_ARRAY_DIMENSIONS", "Maximum array dimensions"), ("SHARED_NAME_SPACE", "Scalars, arrays and user functions share the name space"),
                      ("FORMAL_PARAMETER_SCOPE", "Scope of the formal parameters of a user function")]   # base.sql feature_kind 32-36

COMX_TESTED = ("COMX35_BASIC_V100", "COMX35_BASIC_V100_EXPBOX", "COMX35_BASIC_V104")   # the COMX-35 cases run on the box (BASIC V1.00): only these dialects count them as covered
PLACE = {"NUM_LITERAL": "1", "NUM_EXPR": "1", "STR_LITERAL": '"A"', "STR_EXPR": '"A"', "NUM_VAR": "A", "STR_VAR": "A$", "ARRAY_NAME": "A",
         "ARRAY_ELEMENT": "A(1)", "LOOP_VAR": "I", "FREE_TEXT": "X", "STATEMENT": "REM", "CONDITION": "1=1"}


def test_dir(code):
    for k, v in TESTDIR.items():
        if code.startswith(k):
            return v
    return None


class Db:
    def __init__(self):
        self.c = sqlite3.connect("file:%s?mode=ro" % DB, uri=True)
        self.c.row_factory = sqlite3.Row

    def q(self, sql, *a):
        return [dict(r) for r in self.c.execute(sql, a)]


def render(db, form_id, subst=None):
    """One line for a syntax form with placeholder parameters (`subst`: {parameter_id: text}); None if it cannot be rendered."""
    nodes = db.q("""select n.id, n.parent_id, n.position, n.kind, n.text, n.parameter_id, k.text as kw, pk.code as pk
                    from syntax_node n left join keyword k on k.id = n.keyword_id left join parameter_kind pk on pk.id = n.parameter_kind_id
                    where n.form_id = ? order by n.parent_id, n.position""", form_id)
    kids = {}
    for n in nodes:
        kids.setdefault(n["parent_id"], []).append(n)
    ok = [True]

    def go(n):
        k = n["kind"]
        if k == "KEYWORD":
            return n["kw"] or n["text"] or ""
        if k == "LITERAL":
            return n["text"] or ""
        if k == "PARAMETER":
            if subst and n["parameter_id"] in subst:
                return subst[n["parameter_id"]]
            if n["pk"] in PLACE:
                return PLACE[n["pk"]]
            ok[0] = False
            return "?"
        if k in ("OPTIONAL",):
            return ""
        if k == "CHOICE":
            c = kids.get(n["id"], [])
            return go(c[0]) if c else ""
        if k in ("SEQUENCE", "REPEAT", "COMMAND"):
            return " ".join(x for x in (go(c) for c in kids.get(n["id"], [])) if x)
        ok[0] = False
        return ""
    roots = kids.get(None, [])
    if not roots:
        return None
    text = " ".join(x for x in (go(r) for r in roots) if x).strip()
    return text if ok[0] and text else None


def machines_of(db, dialect_id):
    return [r["machine_id"] for r in db.q("select machine_id from machine_dialect where dialect_id=?", dialect_id)]


EXTRA = {}
_pe = os.path.join(ROOT, "tests", "comx35", "covers_extra.json")
if os.path.exists(_pe):
    EXTRA = json.load(open(_pe, encoding="utf-8"))


def case_keys(dirname, dcode):
    keys = set()
    if not dirname:
        return keys
    if dirname == "comx35" and dcode not in COMX_TESTED:
        return keys
    p = os.path.join(ROOT, "tests", dirname, "tests.json")
    if os.path.exists(p):
        for c in json.load(open(p, encoding="utf-8")):
            if dirname == "comx35" and (c.get("dialect") == "COMX35_BASIC_V104") != (dcode == "COMX35_BASIC_V104"):   # the V1.04 cases (ROM 1.04) count only for V1.04, the others only for the V1.00 dialects
                continue
            if dirname == "dartmouth" and dcode[-1] not in c.get("editions", c["machines"]):
                keys.update(k for k in c.get("covers", []) if k.startswith("error:"))   # error keys name the edition themselves                                     # a Dartmouth case covers the editions it is run on (Card BASIC and the 4th: none)
            else:
                keys.update(c.get("covers", []))
                if dirname == "comx35" and dcode != "COMX35_BASIC_V104":   # items the database got later (tests/comx35/covers_extra.json, made by make_covers_extra.py)
                    keys.update(EXTRA.get(c["id"], []))
            m = re.match(r"^E(\d) ([^:]+): (\w+)$", c["id"])       # Dartmouth: "E1 LET: ILLEGAL_VARIABLE"
            if m and dirname == "dartmouth":
                keys.add("error:%s:%s:%s" % (dcode[-1] if dcode[-1].isdigit() else "", m.group(2), m.group(3)))
    return keys


def items_for(db, d):
    did, dcode = d["id"], d["code"]
    ms = set(machines_of(db, did))
    out = []
    # 2 limits
    for r in db.q("""select e.name en, f.id fid, f.title ft, p.id pid, p.name pn, p.error_code ec, l.machine_id mid, l.minimum mi, l.maximum ma,
                            l.min_inclusive mii, l.max_inclusive mai, l.notes nt
                     from parameter_limit l join parameter p on p.id=l.parameter_id join syntax_form f on f.id=p.form_id
                     join entry e on e.id=f.entry_id join v_dialect_entry v on v.entry_id=e.id and v.dialect_id=?
                     order by e.name, p.id""", did):
        if r["mid"] is not None and r["mid"] not in ms:
            continue
        vals = []
        if r["mi"] is not None:
            vals += [("min", r["mi"] if r["mii"] else r["mi"] + 1), ("below min", r["mi"] - 1 if r["mii"] else r["mi"])]
        if r["ma"] is not None:
            vals += [("max", r["ma"] if r["mai"] else r["ma"] - 1), ("above max", r["ma"] + 1 if r["mai"] else r["ma"])]
        for what, v in vals:
            v = int(v) if float(v).is_integer() else v
            out.append({"task": 2, "key": "limit:%s:%s:%s" % (r["en"], r["pn"], what), "entry": r["en"], "parameter": r["pn"], "value": v,
                        "what": what, "expect": ("error " + r["ec"]) if (what.startswith(("below", "above")) and r["ec"]) else
                        ("an error (see notes)" if what.startswith(("below", "above")) else "accepted"),
                        "notes": r["nt"], "probe": render(db, r["fid"], {r["pid"]: str(v)})})
    # 3 returns
    for r in db.q("""select e.name en, f.id fid, f.returns_value rv, f.return_min mn, f.return_max mx
                     from syntax_form f join entry e on e.id=f.entry_id join v_dialect_entry v on v.entry_id=e.id and v.dialect_id=?
                     where f.return_min is not null or f.return_max is not null or f.returns_value=0""", did):
        if r["rv"] == 0:
            out.append({"task": 3, "key": "return:%s:expression" % r["en"], "entry": r["en"], "what": "returns_value = 0 used in an expression",
                        "expect": "error", "probe": render(db, r["fid"])})
        else:
            out.append({"task": 3, "key": "return:%s:range" % r["en"], "entry": r["en"], "what": "range of the returned value",
                        "expect": "within %s .. %s; one argument that leaves the range" % (r["mn"], r["mx"]), "probe": render(db, r["fid"])})
    # 4 errors
    for r in db.q("select * from v_entry_error where dialect_id=? ", did):
        en = db.q("select name from entry where id=?", r["entry_id"])[0]["name"]
        out.append({"task": 4, "key": "error:%s:%s:%s" % (dcode[-1] if dcode[-1].isdigit() else "", en, r["code"]), "entry": en, "error": r["code"],
                    "number": r["number"], "message": r["message"], "cause": r["cause"], "rule": r["rule"], "verified": r["verified"],
                    "probe": render(db, r["form_id"]) if r["form_id"] else None})
    # 5 features
    for r in db.q("select code, name, value, verified from v_dialect_feature_all where dialect_id=? and value is not null", did):
        out.append({"task": 5, "key": "feature:%s" % r["code"], "feature": r["name"], "recorded": r["value"], "verified": r["verified"]})
    # 5b mandatory checks (user decision 19/12/2026): characteristics tested for every dialect even when no value is recorded yet
    have = {o["key"] for o in out if o["task"] == 5}
    for code, name in MANDATORY_FEATURES:
        if "feature:%s" % code not in have:
            out.append({"task": 5, "key": "feature:%s" % code, "feature": name, "recorded": None, "verified": 0, "mandatory": True})
    for code, name in MANDATORY_TESTS:   # mandatory checks that are not a characteristic
        out.append({"task": 5, "key": "mandatory:%s" % code, "feature": name, "recorded": None, "verified": 0, "mandatory": True})
    # 6 differences
    for r in db.q("""select e.name en, e.difference_notes dn from entry e join v_dialect_entry v on v.entry_id=e.id and v.dialect_id=?
                     where e.difference_notes is not null and e.difference_notes <> ''""", did):
        out.append({"task": 6, "key": "difference:%s" % r["en"], "entry": r["en"], "notes": r["dn"]})
    # 7 no_errors
    for r in db.q("""select e.id eid, e.name en, e.no_errors ne from entry e join v_dialect_entry v on v.entry_id=e.id and v.dialect_id=?""", did):
        has = db.q("select count(*) n from v_entry_error where dialect_id=? and entry_id=?", did, r["eid"])[0]["n"]
        if r["ne"] == 1:
            out.append({"task": 7, "key": "no_errors:%s:marked" % r["en"], "entry": r["en"], "what": "marked no_errors = 1: try to make it fail (one error disproves the marker)"})
        elif has == 0:
            out.append({"task": 7, "key": "no_errors:%s:candidate" % r["en"], "entry": r["en"], "what": "no recorded error: try to make it fail; if it survives, no_errors = 1 with the test as source"})
    # 10 types (formal model of docs/schema/parameter-types-and-returns.md)
    for r in db.q("""select d.code c, d.name n, d.suffix sf, d.minimum mi, d.maximum ma, d.bytes b, d.is_signed sg, d.mantissa_bits mb, d.mantissa_digits md,
                            d.is_bcd bcd, d.point_kind pk, d.precision pr, st.code st
                     from data_type d join v_dialect_data_type v on v.data_type_id=d.id and v.dialect_id=?
                     left join standard_type st on st.id=d.standard_type_id""", did):
        base = {"task": 10, "datatype": r["c"], "standard": r["st"]}
        if r["mi"] is not None or r["ma"] is not None:
            out.append(dict(base, key="type:%s:range" % r["c"], what="the ends of the range %s .. %s and the value just outside each" % (r["mi"], r["ma"]),
                            expect="ends accepted; outside: the error or the wrap of the dialect (observe)"))
        if r["b"] is not None and r["sg"] is not None:
            bits = 8 * r["b"]
            lo, hi = (-(2 ** (bits - 1)), 2 ** (bits - 1) - 1) if r["sg"] else (0, 2 ** bits - 1)
            if r["st"] in ("INTEGER", "LONG", "LONGLONG", "CHAR", "BOOLEAN"):
                out.append(dict(base, key="type:%s:width" % r["c"], what="width %d bytes, %s: %s .. %s and one more at each end" % (r["b"], "signed" if r["sg"] else "unsigned", lo, hi),
                                expect="derived from bytes and is_signed; compare with the machine"))
        if r["mb"] or r["md"] or r["pr"]:
            out.append(dict(base, key="type:%s:precision" % r["c"], what="digits kept: mantissa %s bits / %s decimal digits / %s" % (r["mb"], r["md"], r["pr"]),
                            expect="PRINT 1/3, 2/3, 1+1E-n (find the last digit that changes the sum)"))
        if r["bcd"] is not None:
            out.append(dict(base, key="type:%s:bcd" % r["c"], what="stored as %s" % ("BCD" if r["bcd"] else "binary"),
                            expect="0.1+0.2 and 0.1*3 against 0.3 (a binary type shows the rounding of 0.1)"))
        if r["sf"]:
            out.append(dict(base, key="type:%s:suffix" % r["c"], what="the suffix '%s' makes a variable of this type" % r["sf"],
                            expect="a variable with the suffix is accepted and holds a value of the type; the wrong value is refused"))
    # 10 numeric constants in a base other than 10 (rule of 18/12/2026: every representation in a non decimal base that the dialect supports must be tested)
    for r in db.q("""select b.mark mk, b.side sd, b.radix rx, b.end_mark em, b.min_digits mn, b.max_digits mx, b.value_bits vb, b.error_code ec, pk.code pc
                     from parameter_kind_base_mark b join parameter_kind pk on pk.id=b.parameter_kind_id
                     join v_dialect_parameter_kind v on v.parameter_kind_id=pk.id and v.dialect_id=?""", did):
        b = {"task": 10, "base_mark": r["mk"], "parameter_kind": r["pc"]}
        nm = "%s%s" % (r["mk"], ("..." + r["em"]) if r["em"] else "")
        out.append(dict(b, key="base:%s:digits" % r["mk"], what="constant %s (radix %s): the number of digits (min %s, max %s): one digit, the maximum, one more than the maximum, none" % (nm, r["rx"], r["mn"], r["mx"]),
                        expect="the digits accepted by the dialect, and the error or the wrap beyond (observe)"))
        out.append(dict(b, key="base:%s:range" % r["mk"], what="constant %s: the value width %s bits: the largest value and one above" % (nm, r["vb"]), expect="the largest accepted; above: an error or a wrap (observe)"))
        out.append(dict(b, key="base:%s:invalid" % r["mk"], what="constant %s: a character that is not a digit of the base%s%s" % (nm, ", the closing mark missing" if r["em"] else "", " (recorded error %s)" % r["ec"] if r["ec"] else ""),
                        expect="the error of the dialect"))
        out.append(dict(b, key="base:%s:use" % r["mk"], what="constant %s used in an expression, in a variable and in a program line (LIST)" % nm, expect="the value; LIST shows what is stored"))
    for r in db.q("""select vk.code c, vk.dimensions dm, vk.name_rule nr, vk.name_pattern np, vk.max_name_length ml, vk.significant_chars sc, vk.role ro
                     from variable_kind vk join v_dialect_variable_kind v on v.variable_kind_id=vk.id and v.dialect_id=?""", did):
        out.append({"task": 10, "key": "variable:%s:name" % r["c"], "variable_kind": r["c"], "what": "name rule: %s %s; maximum length %s, significant characters %s" % (r["nr"], r["np"], r["ml"], r["sc"]),
                    "expect": "a name of the maximum length is accepted, one character more or an illegal one is refused; two names equal in the significant characters are one variable"})
        if r["dm"]:
            out.append({"task": 10, "key": "variable:%s:index" % r["c"], "variable_kind": r["c"], "what": "indexed variable of %s dimension(s)" % r["dm"],
                        "expect": "first and last index accepted, one outside refused (see also the array base feature)"})
        if r["ro"] and r["ro"] != "GENERAL":
            out.append({"task": 10, "key": "variable:%s:role" % r["c"], "variable_kind": r["c"], "what": "role %s" % r["ro"], "expect": "the variable can be used only where its role says"})
    for r in db.q("""select pk.code c, pk.nature nat, pk.data_type_id dt, pk.radix rx, pk.digits_kept dk
                     from parameter_kind pk join v_dialect_parameter_kind v on v.parameter_kind_id=pk.id and v.dialect_id=?""", did):
        what = {"LITERAL": "a literal is accepted, an expression is refused", "EXPRESSION": "an expression is accepted"}.get(r["nat"], "the nature %s" % r["nat"])
        out.append({"task": 10, "key": "parameter:%s:accepts" % r["c"], "parameter_kind": r["c"], "nature": r["nat"], "what": what + (" (radix %s)" % r["rx"] if r["rx"] else "") + (", %s digits kept" % r["dk"] if r["dk"] else ""),
                    "expect": "give the parameter an expression, a literal of the type and a literal of the other type; the result must follow the recorded nature"})
    for r in db.q("""select e.name en, a.code fr, b.code tt, fc.mode md from form_conversion fc join syntax_form f on f.id=fc.form_id join entry e on e.id=f.entry_id
                     join v_dialect_entry v on v.entry_id=e.id and v.dialect_id=? join standard_type a on a.id=fc.from_standard_type_id
                     join standard_type b on b.id=fc.to_standard_type_id""", did):
        out.append({"task": 10, "key": "conversion:%s:%s:%s" % (r["en"], r["fr"], r["tt"]), "entry": r["en"], "what": "%s -> %s, mode %s" % (r["fr"], r["tt"], r["md"]),
                    "expect": "values on both sides of the rounding rule (TRUNCATE/FLOOR/ROUND: 2.5, -2.5, 2.4, 0.5)"})
    return out


def main(argv):
    db = Db()
    only = [a for a in argv if not a.startswith("--")]
    dialects = [d for d in db.q("select id, code, name from dialect order by id") if not only or d["code"] in only]
    rows = []
    for d in dialects:
        dirname = test_dir(d["code"])
        keys = case_keys(dirname, d["code"])
        seen, its = set(), []
        for it in items_for(db, d):                       # one item per key (an error is listed once per form)
            if it["key"] not in seen:
                seen.add(it["key"])
                its.append(it)
        for it in its:
            it["covered"] = it["key"] in keys
        by = {}
        for it in its:
            s = by.setdefault(it["task"], [0, 0])
            s[0] += 1
            s[1] += it["covered"]
        rows.append([d["code"], dirname or "-"] + [x for t in (2, 3, 4, 5, 6, 7, 10) for x in (by.get(t, [0, 0])[1], by.get(t, [0, 0])[0])])
        if "--print" not in argv:
            os.makedirs(OUT, exist_ok=True)
            p = os.path.join(OUT, d["code"] + ".json")
            open(p + ".new", "w", encoding="utf-8", newline="\n").write(json.dumps({"dialect": d["code"], "tests_dir": dirname, "items": its}, indent=1, ensure_ascii=False) + "\n")
            os.replace(p + ".new", p)
    head = ["dialect", "tests_dir"] + ["t%d_%s" % (t, k) for t in (2, 3, 4, 5, 6, 7, 10) for k in ("covered", "items")]
    for r in rows:
        print(" ".join("%s" % x for x in r))
    if "--print" not in argv:
        p = os.path.join(OUT, "summary.csv")
        with open(p + ".new", "w", encoding="utf-8", newline="") as f:
            w = csv.writer(f, lineterminator="\n")
            w.writerow(head)
            w.writerows(rows)
        os.replace(p + ".new", p)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
