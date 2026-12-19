"""BASIC 2 BASIC - data source for Dartmouth BASIC, editions 1 to 4 (1964-1968).

Generates data/dartmouth.sql:   python data/dartmouth.py

The four editions are layers of one stack:
    DARTMOUTH_1ED_core   1st edition, May 1964      (GE-225, then GE-235)
    DARTMOUTH_2ED_layer  2nd edition, October 1964  (GE-235)
    DARTMOUTH_3ED_layer  3rd edition, 1966          (GE-235)
    DARTMOUTH_4ED_layer  4th edition, January 1968  (GE-635)
and there is one dialect per edition (1 = core; 2 = core + 2nd; ...). A fifth layer,
    DARTMOUTH_CARD_layer Card BASIC, October 1964   (GE-235, punched cards)
sits on the 2nd edition (core + 2nd + Card): a branch of the stack, so the generator
keeps the state of each layer and starts every layer from the state of the one below.

Syntax trees use the same small language as data/zx80.py and data/fx700p.py:
    S(...)  sequence          C(...)  choice            O(x)  optional
    R(x, sep=",", min=1)      repeat
    K("PRINT")  keyword       L(",")  literal           P("name", "NUM_EXPR")  parameter
Common options: att=True (attached to the previous item), meaning="...".

Sources (see SOURCES): [1] the May 1964 manual is Part I only: the four statements of
Part II (GOSUB, RETURN, DIM, REM), RND, INT and the arrays are taken from the October
1964 manual [2] and marked INFERRED ("ev": parameters and forms; notes elsewhere).
The 3rd edition manual is not available: its layer comes from the GE manual [3]
(Dartmouth's BASIC as sold by GE on the GE-235, rev. January 1967) and from
Wikipedia [5]; facts found only in one of them say so. The 4th edition comes
from the Dartmouth manual [4]. Nothing has been tested: features, errors and
examples are all to verify (the DTSS-Win simulator [8] can be used for that).

Every explicit id is ID + n, so that the rows never collide with those of the
other dialects (zx80: 1, 2, 3...; fx700p: 100000 + n).
"""

import copy
import os

ID = 200000                       # offset of every explicit id of this dialect

# ---------------------------------------------------------------------
# References to the base data (data/base.sql)
# ---------------------------------------------------------------------
# formal model of types (D-0230 and following): standard type, BCD flag, fixed/floating point, mantissa width.
# is_signed 1 for the numbers (negative numbers are supported, user 2026-12-17); NULL for LONG (line numbers). Key: (layer id, data type code). Filled after the layers are defined.
TYPE_FORMAL_SPEC = {
    ("L1", "REAL"): dict(standard_type_id=6, is_bcd=0, point_kind="FLOATING", mantissa_bits=30, exponent_bits=9, exponent_min=-256, exponent_max=255, is_signed=1, signed_evidence="MANUAL"),
    ("L4", "REAL"): dict(standard_type_id=6, is_bcd=0, point_kind="FLOATING", is_signed=1, signed_evidence="MANUAL"),
    ("L4", "STRING"): dict(standard_type_id=9),
    ("L1", "LONG"): dict(standard_type_id=4, is_bcd=0),
}
PKIND_TYPE = {"LINE_NUMBER": "LONG", "LINE_LIST": "LONG"}
VARIABLE_ROLE = {"LOOP_VAR": "LOOP_CONTROL", "FN_PARAM": "FORMAL_PARAMETER", "FN_NAME": "USER_FUNCTION"}
# line-number kinds (is_line_number, minimum, maximum) and the value of the conditions
PKIND_LINE = {"LINE_NUMBER": (1, 99999), "LINE_LIST": (1, 99999)}
PKIND_CONDITION = {"CONDITION": "BOOLEAN"}
TYPE_CLASS = {"NUMERIC": 1, "INTEGER": 2, "REAL": 3, "STRING": 4, "ANY": 5, "BOOLEAN": 6}
CATEGORY = {"STATEMENT": 1, "FUNCTION": 3, "OPERATOR": 4, "SYSTEM_VARIABLE": 5, "RESERVED_VARIABLE": 6}


def category_id(cat):
    """The category COMMAND is no longer used (2026-11-27): an entry written here as a COMMAND is
    stored as a STATEMENT with usage_mode DIRECT (see usage_mode())."""
    return CATEGORY["STATEMENT" if cat == "COMMAND" else cat]


def usage_mode(e, explicit=None):
    """entry.usage_mode: an explicit value, else DIRECT for the commands typed at the terminal to manage the
    system (written as COMMAND), PROGRAM for every other statement: in Dartmouth BASIC (a compiler) the line
    between the two is sharp (decision of the editor, 2026-11-27). Since 2026-11-29 the commands of the
    time-sharing system are no longer entries: they are the firmware of the machines (FIRMWARE_DTSS)."""
    if explicit or e.get("usage"):
        return explicit or e["usage"]
    return "DIRECT" if e["cat"] == "COMMAND" else "PROGRAM"      # functions and operators are used in programs too
OPERATOR_CLASS = {"ARITHMETIC": 1, "BITWISE": 2, "CONDITIONAL": 3, "LOGICAL": 4, "MEMORY": 5,
                  "RELATIONAL": 6, "STRING": 7, "GROUPING": 8}

# ---------------------------------------------------------------------
# Sources
# ---------------------------------------------------------------------
SRC_MAY64, SRC_OCT64, SRC_GE67, SRC_4ED, SRC_WIKI, SRC_KURTZ, SRC_LISTINGS, SRC_DTSSWIN, SRC_HOPL, SRC_TTY33 = (
    ID + k for k in range(1, 11))
SRC_TTYKB = ID + 11
SRC_D30 = ID + 12
SRC_DTSSCMD = ID + 13
SRC_GE235 = ID + 14
SOURCES = [
    (SRC_MAY64, "BASIC Instruction Manual, May 1964 (First Draft)", "John G. Kemeny, Thomas E. Kurtz",
     "Dartmouth College Computation Center", 1964, "MANUAL", "https://www.dartmouth.edu/basicfifty/basicmanual_1964.pdf",
     "The first manual, Part I \"For beginners\" only (pages 1-22): 9 statements besides END; Part II (four more "
     "statements, RND, INT, vectors and matrices) is not in the reprint. Facsimile published by T. E. Kurtz in 2000. "
     "Local copy: data/sources/dartmouth/basicmanual_1964.pdf (scan; the pages cited are the printed ones)."),
    (SRC_OCT64, "BASIC (1 October 1964)", "John G. Kemeny, Thomas E. Kurtz", "Dartmouth College Computation Center",
     1964, "MANUAL", "https://bitsavers.org/pdf/dartmouth/dtss/196410_BASIC.pdf",
     "The 2nd edition manual, 57 pages: 15 statements, error stops (appendix A), limitations (appendix B); "
     "chapter IV describes Card BASIC with MAT."),
    (SRC_GE67, "BASIC Language Reference Manual (June 1965, rev. January 1967)", "General Electric",
     "General Electric Information Service Department", 1967, "MANUAL",
     "https://ftp.mirrorservice.org/sites/www.bitsavers.org/pdf/ge/MarkI_Timesharing/202026A_BASIC_Language_Reference_Manual_Jan1967.pdf",
     "Dartmouth's BASIC on the GE-235 as sold by GE (publication IPC-202026A). Used for the 3rd edition, whose "
     "Dartmouth manual is not available: INPUT, RESTORE, MAT, INT as floor, run-time error messages, limitations."),
    (SRC_4ED, "BASIC, 4th Edition (January 1968)", "Dartmouth College", "Dartmouth Publications", 1968, "MANUAL",
     "https://archive.org/stream/bitsavers_dartmouthB_3679804/BASIC_4th_Edition_Jan68_djvu.txt",
     "GE-635 version. Read in the text version; local copy of the scan: data/sources/dartmouth/BASIC_4th_Edition_Jan68.pdf."),
    (SRC_WIKI, "Dartmouth BASIC", "Wikipedia contributors", "Wikipedia", None, "WEB", "https://en.wikipedia.org/wiki/Dartmouth_BASIC",
     "History of the editions: what each one added."),
    (SRC_KURTZ, "Dartmouth BASIC: summary of language and commands", "Thomas E. Kurtz", "Dartmouth College", 2005,
     "WEB", "https://www.dartmouth.edu/basicfifty/commands.html",
     "Summary of the original BASIC as run by the DTSS simulator: 15 statements, precision of the GE-225/235, "
     "unary minus before the power."),
    (SRC_LISTINGS, "Dartmouth BASIC compiler listings (BA-1, BA-2, BA-3)", "transcribed by Thomas E. Kurtz", None, 1965,
     "WEB", "https://dtss.dartmouth.edu/proofed/BASIC/",
     "GE-235 assembly source headed \"telebasic rev. 1, basic and teach combined, 8 feb 65\": between the 2nd and "
     "the 3rd edition (it already has INPUT). Local copy: data/sources/dartmouth/BA-1.txt, BA-2.txt, BA-3.txt (the "
     "\"Page\" numbers cited are those of the transcription). Scan of the printed listing: "
     "data/sources/dartmouth/BASIC Compiler.pdf (134 pages, from https://dtss.dartmouth.edu/scans/BASIC/; PDF page = "
     "listing page + 6, e.g. table s2 on PDF pages 125-126) and Basic_Rescans.pdf (4 pages). "
     "In the lineage tree (taxonomy chat, 2026-12-01) this compiler is the node \"Telebasic rev. 1\" (code DARTMOUTH_TELEBASIC_REV_1, level VERSION, "
     "between the 2nd and the 3rd edition, placement inferred from functions and date, reservation 21: Kurtz says work on the 3rd edition stopped in 1965, "
     "so it may be an unfinished state of the 3rd edition rather than its ancestor). The TEACH difference is only a note, not a separate node. "
     "No dialect row exists for it in this database."),
    (SRC_DTSSWIN, "DTSS-Win simulator", "Thomas E. Kurtz", "Dartmouth College", 2007, "WEB",
     "https://dtss.dartmouth.edu/DTSS-Win.zip",
     "True BASIC simulation of the GE-235 running the original BASIC compiler (BASICCOMPILER.TRU, machine code) "
     "and Algol. DTSS.EXE is the True BASIC Gold 5.5 runtime with the compiled program of the simulator as an overlay (checked on 2026-12-01). Local copy kept by the editor. The compiler is the original; the commands (OLD, NEW, SAVE...) are those "
     "of a shell of its own, described in [13] and tested on 2026-11-30."),
    (SRC_HOPL, "BASIC (in History of Programming Languages, ed. R. L. Wexelblat)", "Thomas E. Kurtz", "Academic Press",
     1981, "BOOK", "https://doi.org/10.1145/800025.1198404",
     "Kurtz's paper for the ACM HOPL conference of 1978, pp. 515-537: the design of each edition from the 1st to the "
     "6th. It quotes the complete 1st edition manual (June 1964, with Part II: pages 25, 31, 37, 39), the 3rd "
     "edition manual (1966) and its Supplement (1967). Local copy: data/sources/dartmouth/Kurtz.pdf."),
    (SRC_TTY33, "Teletype Model 33", "Wikipedia contributors", "Wikipedia", None, "WEB", "https://en.wikipedia.org/wiki/Teletype_Model_33",
     "Typewheel of 64 characters; the keyboard sends 7-bit ASCII but only its upper-case subset: no lower case, no "
     "` { | } ~."),
    (SRC_TTYKB, "33 Keyboard: general description and principles of operation (Section 574-121-100TC, issue 4, "
                "June 1974)", None, "Teletype Corporation", 1974, "MANUAL", None,
     "Local copy: data/sources/dartmouth/574-121-100TC - Keyboard Operation.pdf. Figure 3 (the application of ASCII to the "
     "keyboard: SHIFT and CTRL characters, lockouts, notes 1-7), 5.21-5.28 (how SHIFT and CTRL change the code "
     "elements), figure 12 (typical keyboard). Read by the database chat. The Model 33 typewheel chart "
     "(data/sources/dartmouth/33-typewheel-chart_orig.jpg) gives the printing characters."),
    (SRC_D30, "Dartmouth Time-Sharing System, Datanet-30 executive program (updated 5 October 1965)",
     "Michael D. Busch", "Dartmouth College", 1965, "WEB", None,
     "Assembly listing of the program of the Datanet-30, the communications computer of the GE-235 that read the "
     "Teletype lines and recognized the commands (\"Phase four: forty Teletypes\"). Local copy: "
     "data/sources/dartmouth/D-30 Exec.txt (the line numbers cited are those of the file). Used for the firmware of "
     "the GE-235: what it states is INFERRED from the code."),
    (SRC_DTSSCMD, "DTSS Commands: the Original-Original Version", "Thomas E. Kurtz", "Dartmouth College", 2007, "WEB",
     "https://dtss.dartmouth.edu/DTSS-Win.zip",
     "Three-page guide to the commands of the DTSS-Win simulator [8] (HELLO, NEW, OLD, SAVE, REPLACE, RENAME, CAT, "
     "LIST, RUN, TEST, STOP, UNSAVE, SYSTEM, BYE, GOODBYE, SPEED), the program library (names ending in ***) and the "
     "TEACH system. It describes the simulator, not the firmware of the 1960s. Local copy: data/sources/dartmouth/DTSS-Win_Commands.pdf (the "
     "file that comes with DTSS-Win)."),
    (SRC_GE235, "GE-235 Central Processor Reference Manual (CPB-374, March 1964)", None, "General Electric", 1964,
     "MANUAL", None,
     "Scan of 350 pages. Appendix E-1 (PDF page 317) lists the characters of the GE-235 with their Hollerith "
     "punches and their BCD codes in memory (octal). Local copy: data/sources/dartmouth/235 CPU Reference.pdf."),
]

# ---------------------------------------------------------------------
# Machines, dialects, layers
# ---------------------------------------------------------------------
GE225, GE235, GE635 = ID + 1, ID + 2, ID + 3
MACHINES = [
    dict(id=GE225, code="GE225", name="General Electric GE-225", manufacturer="General Electric", year=None,
         cpu="GE-225 (20-bit words)", char_encoding="ASCII",
         notes="With a Datanet-30 communications computer handling the Teletype terminals (Model 33 and 35), the first "
               "Dartmouth Time-Sharing System: the first BASIC programs ran on it on 1 May 1964. Replaced by the "
               "faster GE-235 around June 1964. [5]"),
    dict(id=GE235, code="GE235", name="General Electric GE-235", manufacturer="General Electric", year=None,
         cpu="GE-235 (20-bit words: three 6-bit characters)", char_encoding="ASCII",
         notes="The faster GE-225, with the Datanet-30: the Dartmouth Time-Sharing System from mid-1964 to 1967 "
               "(Phase I). Floating point of about 30 bits of mantissa (nine to ten digits), binary exponent from "
               "-256 to 255. [6] The DTSS-Win simulator [8] emulates this machine. GE sold the GE-235 with the "
               "Datanet-30 as the GE-265, with a copy of the Dartmouth system, from early 1965 [9]."),
    dict(id=GE635, code="GE635", name="General Electric GE-635", manufacturer="General Electric", year=None,
         cpu="GE-635 (36-bit words)", char_encoding="ASCII",
         notes="Installed at Dartmouth in late 1966 and early 1967; GE's Phase I operating system ran on it from "
               "September 1967. Dartmouth wrote the compilers: the 4th edition, first an experimental version of "
               "spring 1967, was the BASIC of this machine [9]. The 3rd edition stayed on the GE-235."),
]
# Basic facts of the machine page (decision of 2026-12-05): the programs are typed on Teletype terminals (Model 33 and 35),
# printing terminals on a separate unit [5], [9]; the sources say nothing about sound, so sound_kind stays NULL.
for _m in MACHINES:
    _m.update(video_kind="TELEPRINTER", video_graphics="TEXT_ONLY", video_provided="EXPANSION")
# Peripherals (machine_peripheral): machine, kind, provided, notes. Only what the sources say: the high-speed printer of Card BASIC.
MACHINE_PERIPHERALS = [
    (GE235, "PRINTER", "EXPANSION",
     "High-speed printer: the output of Card BASIC, the batch version run from punched cards [2] p. 50. "
     "The Teletype terminals are the video of the machine, not a peripheral. Disk, paper tape and card reader: not checked."),
]
L1, L2, L3, L4, L5 = ID + 1, ID + 2, ID + 3, ID + 4, ID + 5
TYPE_FORMAL = {(globals()[a], c): v for (a, c), v in TYPE_FORMAL_SPEC.items()}
# statements that cannot cause an error (entry.no_errors): REM takes any text and STOP has no parameter; DTSS-Win ran
# REM in five cases and STOP in three with no message (tests T354-T360, T362, 2026-12-18); the Card compiler was not tried.
NO_ERRORS = {(L1, "REM"), (L2, "STOP"), (L5, "STOP")}
LAYERS = [
    dict(id=L1, code="DARTMOUTH_1ED_core", name="Dartmouth BASIC, 1st edition", kind="CORE",
         author="John G. Kemeny, Thomas E. Kurtz", year=1964,
         notes="May 1964. The manual [1] describes 9 statements besides END; GOSUB, RETURN, DIM, REM, RND, INT and "
               "the arrays (its Part II, not available) are taken from the October 1964 manual [2]. Kurtz [9], quoting the "
               "complete manual of June 1964, confirms the 14 statements (LET, PRINT, END, FOR, NEXT, GO TO, IF...THEN, "
               "DEF, READ, DATA, DIM, GOSUB, RETURN, REM) and the 10 functions."),
    dict(id=L2, code="DARTMOUTH_2ED_layer", name="Dartmouth BASIC, 2nd edition", kind="LAYER",
         author="John G. Kemeny, Thomas E. Kurtz", year=1964,
         notes="October 1964 [2]: STOP, the semicolon in PRINT, subscripts from 0. The new commands of the time-sharing system (NEW, OLD, CATALOG...) are in the firmware of the GE-235, not in the dialect.\n\n"
               "Some facts of this layer come from the compiler listing of February 1965 [7], the compiler run by "
               "DTSS-Win (INFERRED unless tested). It deletes the blanks of a line and chooses the statement by its "
               "first letter, then checks only part of the word: LET, DATA, DEF, DIM, END, FOR, IF, INPUT, NEXT, "
               "PRINT, READ, STOP in full, but RETURN only as RET, REM as REM (the rest is the remark), GO TO as GOTO "
               "and GOSUB as GOSU followed by any one letter (BA-1 pp. 8-12, 22-23). Addresses of the memory "
               "pointers assume that the listing writes LOC in octal, as it does EQO."),
    dict(id=L3, code="DARTMOUTH_3ED_layer", name="Dartmouth BASIC, 3rd edition", kind="LAYER",
         author="John G. Kemeny, Thomas E. Kurtz", year=1966,
         notes="1966. From the GE manual of January 1967 [3] and Wikipedia [5] (the Dartmouth manual is not "
               "available): INPUT, RESTORE, MAT, SGN, INT as floor, unary minus after the power, run-time "
               "messages, nested GOSUB. Kurtz [9] confirms INPUT, MAT, SGN, RESTORE, INT as floor and the unary "
               "minus (p. 40 of the 1966 manual), and says that Dartmouth stopped developing this version in 1965: "
               "this is why the compiler of February 1965 (DTSS-Win) already behaves like it."),
    dict(id=L4, code="DARTMOUTH_4ED_layer", name="Dartmouth BASIC, 4th edition", kind="LAYER",
         author="Dartmouth College", year=1968,
         notes="January 1968 [4], GE-635: strings, ON...GO TO, TAB, RANDOMIZE, CHANGE, multi-line DEF, MAT INPUT, "
               "NUM, DET, COT, RESTORE* and RESTORE$. According to Kurtz [9] most of it ran from spring 1967 on the "
               "GE-635, described in the Supplement to the 3rd edition manual; the manual of 1968 added only "
               "multi-line DEF and CHANGE. Designed with GE, which suggested the strings."),
    dict(id=L5, code="DARTMOUTH_CARD_layer", name="Card BASIC", kind="LAYER",
         author="John G. Kemeny, Thomas E. Kurtz", year=1964,
         notes="October 1964 [2] chapter IV, pp. 50-52: the 2nd edition run from punched cards, with the output on the "
               "high-speed printer. Relations written as three-letter words, labels between single quotes, data on "
               "cards after END, PAGE and MAT."),
]
DIALECTS = [
    # dialect, layers of its stack, machines (machine_id, is_default)
    (dict(id=ID + 1, code="DARTMOUTH_BASIC_1", description="The original Dartmouth BASIC of May 1964, compiled and run from Teletype terminals on the Dartmouth Time-Sharing System of the GE-225. It works on numbers only.", name="Dartmouth BASIC", version="1st Edition",
          author="John G. Kemeny, Thomas E. Kurtz", year=1964,
          notes="The original BASIC, compiled (compile and go) on the Dartmouth Time-Sharing System and used from "
                "Teletype terminals. Only numbers: strings can be printed as labels, not stored."),
     [L1], [(GE225, 1), (GE235, 0)]),
    (dict(id=ID + 2, code="DARTMOUTH_BASIC_2", description="The October 1964 revision of Dartmouth BASIC, running on the GE-235 time-sharing system. It is still numbers-only and is described in the same manual as Card BASIC.", name="Dartmouth BASIC", version="2nd Edition",
          author="John G. Kemeny, Thomas E. Kurtz", year=1964,
          notes="The October 1964 version. The same manual describes Card BASIC (batch, with MAT), entered as its own dialect."),
     [L1, L2], [(GE235, 1)]),
    (dict(id=ID + 3, code="DARTMOUTH_BASIC_3", description="The 1966 Dartmouth BASIC, the first version called an edition, running on the GE-235. Its INPUT statement makes programs interactive.", name="Dartmouth BASIC", version="3rd Edition",
          author="John G. Kemeny, Thomas E. Kurtz", year=1966,
          notes="The first version called an \"edition\"; INPUT makes programs interactive. GE-235 only: Dartmouth "
                "stopped developing it in 1965, knowing it would move to the GE-635, and it stayed in use until "
                "autumn 1967 [9]."),
     [L1, L2, L3], [(GE235, 1)]),
    (dict(id=ID + 4, code="DARTMOUTH_BASIC_4", description="The January 1968 Dartmouth BASIC for the GE-635, the version most later BASICs descend from. It adds string variables, ON...GO TO, TAB and RANDOMIZE.", name="Dartmouth BASIC", version="4th Edition",
          author="Dartmouth College", year=1968,
          notes="The version most later BASICs descend from: string variables, ON...GO TO, TAB, RANDOMIZE."),
     [L1, L2, L3, L4], [(GE635, 1)]),
    (dict(id=ID + 5, code="DARTMOUTH_CARD_BASIC", description="A parallel version of the 2nd edition for decks of punched cards on the GE-235, released in October 1964. It prints on the high-speed printer and adds matrix statements.", name="Dartmouth Card BASIC", version=None,
          author="John G. Kemeny, Thomas E. Kurtz", year=1964,
          notes="Released in October 1964. A parallel version of the 2nd edition for decks of punched cards: longer programs, no limit on the "
                "data, faster output on the high-speed printer, matrix statements [2] p. 50."),
     [L1, L2, L5], [(GE235, 1)]),
]

# ---------------------------------------------------------------------
# Small language for the syntax trees
# ---------------------------------------------------------------------
def _n(kind, children=(), **o):
    return dict(kind=kind, children=list(children), **o)


def S(*c, **o): return _n("SEQUENCE", c, **o)
def C(*c, **o): return _n("CHOICE", c, **o)
def O(x, **o): return _n("OPTIONAL", [x], **o)
def R(x, sep=None, min=1, max=None, **o): return _n("REPEAT", [x], separator=sep, min_occ=min, max_occ=max, **o)
def K(t, **o): return _n("KEYWORD", text=t, **o)
def L(t, **o): return _n("LITERAL", text=t, **o)
def P(name, kind="NUM_EXPR", **o): return _n("PARAMETER", name=name, pkind=kind, **o)


def fn(name, arg="x"):
    """Function with its argument in parentheses: SIN(X)."""
    return S(K(name), L("(", att=True), P(arg, att=True), L(")", att=True))


def binary(op, kind="NUM_EXPR"):
    return S(P("a", kind), K(op), P("b", kind))


LEFT = "LEFT"


# Parameters: name -> dict(descr, conversion, error, limit=(min, max, note, min_incl, max_incl),
#                          allowed=[(value, meaning)], missing_line, ev)
# Forms: F(tree, par, actions=[(code, coverage, note)], orig, title, ret=(type, min, max[, min_incl, max_incl]),
#          descr, prec, op, assoc, ev, page)
# Entries: E(name, cat, descr, forms, notes, page, src, diff); diff = difference_notes of a REPLACE.
def E(name, cat, descr, forms, notes=None, page=None, src=None, diff=None):
    return dict(name=name, cat=cat, descr=descr, forms=forms, notes=notes, page=page, src=src, diff=diff,
                remove=False)


def REMOVE(name, cat, diff):
    return dict(name=name, cat=cat, descr=None, forms=[], notes=None, page=None, src=None, diff=diff, remove=True)


def F(tree, par=None, actions=(), orig=None, title=None, ret=None, descr=None, prec=None, op=None, assoc=None,
      ev=None, page=None):
    return dict(tree=tree, par=par or {}, actions=list(actions), orig=orig, title=title, ret=ret, descr=descr,
                prec=prec, op=op, assoc=assoc, ev=ev, page=page)


def EE(code, cause=None, verified=False, form=None, par=None, remove=False):
    """Error of an entry. form = position of the form (None = every form); par = parameter name;
    remove=True: an error that a rule would give does not happen here."""
    return dict(code=code, cause=cause, verified=verified, form=form, par=par, remove=remove)


def X(title, code, expected=None, description=None, form=None, manual=False, page=None, verified=False, src=None):
    """Usage example. manual=True: taken from the manual of the layer (or src); always to verify."""
    return dict(title=title, code=code, expected=expected, description=description, form=form, manual=manual,
                page=page, verified=verified, src=src)


def redo(entry, diff, **changes):
    """Copy of an entry of a lower layer, for a REPLACE: the whole entry is copied, then changed."""
    e = copy.deepcopy(entry)
    e.update(changes)
    e["diff"] = diff
    return e


def find(entries, name, cat):
    for e in entries:
        if e["name"] == name and e["cat"] == cat:
            return e
    raise KeyError((name, cat))


# Shared parameter definitions
LINE = dict(descr="Line number: an integer of up to five digits, written as a number (not a formula).",
            limit=(1, 99999), missing_line="ERROR", error="UNDEFINED_NUMBER")
FN_ARG = dict(descr="Any formula.")
INF = "INFERRED"     # evidence of the facts taken from the October 1964 manual into the 1st edition

# =====================================================================
# 1st EDITION (core) - May 1964 [1]
# =====================================================================
DATA_TYPES_1 = [
    ("LONG", "Long integer", None, "INTEGER", None, None, None, None,
     "Not a type of variables: the type of the line numbers, which go up to 99999 and so do not fit 16 bits (more than "
     "65535)."),
    # code, name, suffix, class, minimum, maximum, max_length, precision, notes
    ("REAL", "Number", None, "REAL", -5.7896e76, 5.7896e76, None, None,
     "Floating point on the GE-225/235: about 30 bits of mantissa (DTSS-Win, 2026-12-18: 2^29 + 1 differs from 2^29 but 2^30 + 1 does not differ from 2^30, tests T515-T516; 5.78E76 is accepted and 5.79E76 gives OVERFLOW, T507-T510) (the manual says up to 9 digits, \"the limit of "
     "accuracy of the computer\"), binary exponent from -256 to 255 [6], so magnitudes from about "
     "4.31809E-78 to 5.78960E76 (the limits printed in the GE manual [3], p. 37). A constant has up to 9 digits, "
     "a decimal point and a minus sign, and can be followed by E and a power of ten: `5E1`, `2.39E-12` [1] p. 5."),
]

VARIABLE_KINDS_1 = [
    # code, name, data type, dimensions, naming rule, pattern, max length, significant, examples, notes
    ("NUMERIC", "Variable", "REAL", 0, "one letter, or one letter followed by one digit", r"^[A-Z][0-9]?$", 2, 0,
     "A, X, N5, X0, K9", "286 names. Only capital letters exist on the Teletype [1] p. 5. The manual does not say "
                         "what an unassigned variable holds; Kurtz [9] says that variables were first set to zero "
                         "in the 4th edition."),
    ("LOOP_VAR", "Control loop variable", "REAL", 0, "one letter, or one letter followed by one digit", r"^[A-Z][0-9]?$", 2, 0,
     "I, X, N5", "The variable of FOR...NEXT: a simple variable, not a list or table element [1] p. 9."),
    ("FN_PARAM", "Formal parameter", "REAL", 0, "one letter, or one letter followed by one digit", r"^[A-Z][0-9]?$", 2, 0,
     "Z, X1", "The dummy variable in DEF FN."),
    ("FN_NAME", "User function", "REAL", 0, "FN followed by one letter", r"^FN[A-Z]$", 3, 0,
     "FNA, FNZ", "The name of a function defined by DEF: 26 functions at most."),
    ("LIST", "List", "REAL", 1, "one letter followed by a subscript in parentheses", r"^[A-Z]$", 1, 0, "A(5), B(I+1)",
     "A one-dimensional array (vector). Part II of the manual [1] is missing: from the 2nd edition manual [2] and "
     "from source [5]. Numbered **from 1** (subscript 0 came with the 2nd edition); Kurtz [9] confirms it."),
    ("TABLE", "Table", "REAL", 2, "one letter followed by two subscripts in parentheses", r"^[A-Z]$", 1, 0,
     "B(1,1), M(I,J)",
     "A two-dimensional array (matrix). Inferred from the 2nd edition manual [2] (Part II of [1] is missing): "
     "numbered from 1, as the lists."),
]

PARAMETER_KINDS_1 = [
    # code, name, nature, type class, variable kind, notes
    ("NUM_LITERAL", "Number", "LITERAL", "NUMERIC", None, "Up to 9 digits, decimal point, sign, E and exponent."),
    ("LINE_NUMBER", "Line number", "LITERAL", "INTEGER", None, "Written as digits."),
    ("LABEL", "Label", "LITERAL", "STRING", None, "Text in quotes, printed as it is."),
    ("FN_LETTER", "Function letter", "FUNCTION_NAME", None, None, "One letter A-Z, written right after FN: FNA to FNZ."),
    ("NUM_EXPR", "Formula", "EXPRESSION", "NUMERIC", None,
     "Numbers, variables, list and table elements, functions and the operators + - * / ↑, with parentheses."),
    ("NUM_VAR", "Variable", "VARIABLE", None, "NUMERIC", None),
    ("LOOP_VAR", "Loop variable", "VARIABLE", None, "LOOP_VAR", "The control variable of FOR and NEXT."),
    ("FN_ARGUMENT", "Formal parameter", "VARIABLE", None, "FN_PARAM", "The dummy variable of DEF FN."),
    ("LIST_ELEMENT", "List element", "ARRAY_ELEMENT", None, "LIST", "E.g. A(I)."),
    ("TABLE_ELEMENT", "Table element", "ARRAY_ELEMENT", None, "TABLE", "E.g. B(I,J)."),
    ("ANY_VAR", "Variable or element", "VARIABLE", None, None, "A variable or an element of a list or table."),
    ("ARRAY_NAME", "List or table name", "ARRAY_NAME", None, None, "One letter."),
    ("CONDITION", "Relation", "CONDITION", "NUMERIC", None,
     "Two formulas joined by one relation: = < <= > >= <>. Only after IF; it produces no value."),
    ("FREE_TEXT", "Remark", "FREE_TEXT", None, None, "Any text up to the end of the line."),
]

REMOVED = "(removed)"      # value of a feature row that takes away the answer inherited from a lower layer
FEATURES_1 = [
    # code, value, verified, notes
    ("LINE_NUMBERS", "1-99999", False,
     "Called instruction numbers; statements are run in the order of their numbers, whatever the order they were "
     "typed in [1] p. 4. A line with the number of an existing one replaces it; a number alone deletes the line [1] p. 19. DTSS-Win (compiler of February 1965, OBSERVED, 2026-12-18): line numbers 10000, 10001 and 10999 are stored (T135, T136, T604), but a `GO TO`, `GOSUB` or `IF...THEN` whose target is 10002 or more gives ILLEGAL NUMBER IN 10, even when the line exists (T593-T604; the same for 99999 and 100000), and a jump to line 0 gives UNDEFINED NUMBER (T383, T387, T391): the largest target accepted and the largest line stored are being measured (T605-T616)."),
    ("MULTIPLE_STATEMENTS", "No", False, "One statement per line."),
    ("STATEMENT_SEPARATOR", "None", False, None),
    ("LET", "Mandatory", False, "Every assignment starts with LET: `10 A=5*5` is not a statement. [5]"),
    ("TRUE_VALUE", "None", False, "Relations can only be written in IF...THEN: they produce no value."),
    ("FALSE_VALUE", "None", False, "Relations can only be written in IF...THEN: they produce no value."),
    ("TRUTH_TEST", "Relation only", False, "IF needs a relation between two formulas; a formula alone is not a condition."),
    ("RELATIONAL_COMPOUND", "Sequence of the single tokens", False,
     "`<=`, `>=` and `<>` are two characters typed one after the other on the Teletype (there is no key for a single "
     "character) [1] p. 12, [2]. In the compiler of February 1965 [7] (object BASICCOMPILER.TRU run on the emulator of the "
     "GE-235, INFERRED, 2026-12-04) the relation is read as the characters `<`, `=` and `>` one at a time: `A<=B`, `A>=B` and "
     "`A<>B` give the right answers (2<=3, 3<=3 true, 4<=3 false, and so on). Blanks are deleted before the compiler reads the "
     "line, so `< =` is the same as `<=`. Not tried on the 1964 compiler, nor on the compilers of the 3rd and 4th editions "
     "(to verify)."),
    ("RELATIONAL_REVERSED", "No", False,
     "In the compiler of February 1965 [7] (object run on the emulator of the GE-235, INFERRED, 2026-12-04) `=<`, `=>` and `><` "
     "give ILLEGAL FORMULA IN the line of the IF (not ILLEGAL RELATION), with or without a blank between the characters "
     "(`= <`, `= >`, `> <` too); `<=`, `>=` and `<>` work, also with a blank in between (`< =`, `> =`, `< >`), because "
     "blanks are deleted first. The manuals show only `<=`, `>=` and `<>`. DTSS-Win itself gives the same answers (tests T339-T350, 2026-12-18). Not tried on the 1964 "
     "compiler or the compilers of the 3rd and 4th editions (to verify)."),
    ("DEFAULT_NUMERIC_TYPE", "Floating point", False,
     "The only numeric type is the floating-point number of the GE-225/235 (data type REAL), for variables, subscripts, "
     "FOR counters and constants alike [1] p. 5, [2], [6]: the compiler of February 1965 [7] keeps every value as a two-word "
     "floating-point number (an element of a list takes 2 words; an integer such as 5 is printed without a point only when "
     "printing). A name is one letter or a letter and a digit with no suffix; in the 4th edition a letter followed by $ names "
     "a string, which is not a numeric type."),
    ("TYPE_DECLARATION", "None", False,
     "No statement gives a type to variables (no DEFINT or the like): the only declaration is DIM, which gives the size of "
     "a list or table, not a type. Read in the statement list of the manuals [1], [2], [3], [4] and in the table of "
     "statements of the compiler of February 1965 [7] (DATA, DEF, DIM, END, FOR, GO TO, GOSUB, IF, INPUT, LET, NEXT, PRINT, "
     "READ, REM, RETURN, STOP). Table type_declaration: no row."),
    ("MIXED_NUMERIC_MODES", "Not applicable", False, "One numeric type only: the question does not arise."),
    ("INTEGER_CONVERSION", "Not stated", False,
     "The manuals do not say what happens to a subscript that is not an integer. INT truncates towards zero "
     "(see INT)."),
    ("FOR_RUNS_ONCE", "No", False,
     "Inferred from the 2nd edition manual [2] pp. 13-14: a loop whose start is already past the final value is "
     "not executed at all; the May manual does not say."),
    ("FOR_VARIABLE_CHANGEABLE", "Not stated", False, None),
    ("MODAL_KEYBOARD", "No", False, "Teletype keyboard: everything is typed letter by letter."),
    ("TAB_ZONE_WIDTH", "15 columns", False,
     "Five zones of 15 characters on a 75-character line: from the 2nd edition manual [2] p. 31; the May manual "
     "only shows that commas separate the printed values."),
    ("VARIABLE_TAB_STOPS", "No", False, None),
    ("ARRAY_BASE", "1", False,
     "Lists and tables numbered from 1 (1 to 10 without DIM): from source [5] and Kurtz [9], since Part II of the "
     "May manual is missing. Subscript 0 came with the 2nd edition."),
    ("STRING_STORAGE", "None", False, "No string variables: text appears only as labels in PRINT. Strings came with "
                                      "the 4th edition."),
    ("STRING_TERMINATOR", "Not applicable", False, "No string variables (see STRING_STORAGE)."),
    ("FOR_STEP", "Yes", False, "STEP is optional: 1 when it is omitted [1] pp. 9-10."),
    ("NEXT_VARIABLE", "Required", False, "NEXT names the variable of its FOR [1] p. 9; it must be \"precisely the same "
                                         "one\" [3] p. 21, [4] p. 36."),
    ("FOR_LIMIT_EVALUATED", "Not stated", False, None),
    ("FOR_VALUE_AFTER_LOOP", "Not stated", False, None),
    ("FOR_NESTING_CHECK", "Yes", False, "Checked while compiling: NOT MATCH WITH FOR for a NEXT with another variable or "
                                        "for crossed loops [2] appendix A (Part II of [1] is missing)."),
    ("FOR_REENTRY", "Not stated", False, None),
    ("GOSUB_NESTING", "No", False, "A GOSUB inside a subroutine \"just won't work\" [2] p. 43 (Part II of [1] is "
                                   "missing). Kurtz [9] writes that GOSUB used a stack; the compiler of February 1965 "
                                   "(DTSS-Win) nests them."),
    ("GOSUB_RECURSION", "No", False, "Not even nesting works [2] p. 43. The compiler of February 1965 (DTSS-Win) "
                                     "runs a recursive subroutine (TESTF4)."),
]

ERRORS_1 = [
    # code, message, description. The May manual [1] p. 19 shows five messages (marked); the others are the
    # error stops of the October 1964 manual [2] pp. 53-54, assumed to exist already.
    ("ILLEGAL_FORMULA", "ILLEGAL FORMULA", "The commonest error: missing parentheses, illegal variable names, "
                                           "missing multiplication signs, illegal numbers. Shown in [1] p. 19. DTSS-Win (compiler of February 1965, OBSERVED, "
                                           "2026-12-18) prints it for `PRINT (1+` and `PRINT FNA(1+)` but hangs, printing nothing, on a formula ending with "
                                           "an operator in PRINT, LET, DEF and FOR (`PRINT 1+`, tests T449-T459)."),
    ("INCORRECT_FORMAT", "INCORRECT FORMAT", "The form of the statement is wrong, especially IF...THEN and FOR. "
                                             "Shown in [1] p. 19."),
    ("END_NOT_LAST", "END IS NOT LAST", "A statement has a number greater than END (also two END statements). "
                                        "Shown in [1] p. 19. DTSS-Win (compiler of February 1965, OBSERVED, 2026-12-18) does not print it for "
                                        "`10 END` followed by `20 PRINT 5`: nothing is printed (test T506)."),
    ("UNDEFINED_NUMBER", "UNDEFINED NUMBER", "GO TO or IF...THEN names a line number that does not exist. Shown "
                                             "in [1] p. 19."),
    ("NO_DATA", "NO DATA", "The program has READ but no DATA statement. Shown in [1] p. 19."),
    ("DIMENSION_TOO_LARGE", "DIMENSION TOO LARGE", "From [2]."),
    ("ILLEGAL_CONSTANT", "ILLEGAL CONSTANT", "More than nine digits, or a number of the wrong form. From [2]."),
    ("ILLEGAL_RELATION", "ILLEGAL RELATION", "The relation of an IF...THEN is wrong. From [2]."),
    ("ILLEGAL_LINE_NUMBER", "ILLEGAL LINE NUMBER", "A line number of the wrong form or of more than five digits (the "
                                                   "compiler of February 1965 [7] prints ILLEGAL NUMBER, BA-3 p. 91, as "
                                                   "seen on DTSS-Win). "
                                                   "From [2]."),
    ("ILLEGAL_INSTRUCTION", "ILLEGAL INSTRUCTION", "The word after the line number is not a statement. From [2]."),
    ("ILLEGAL_VARIABLE", "ILLEGAL VARIABLE", "From [2]."),
    ("NO_END", "NO END INSTRUCTION", "From [2]. In the compiler of February 1965 [7] it is printed by the routine lister (label lab11, BA-3 line 66) when the character translation meets the code EOM (-45 in s2). DTSS-Win does not print it: a program without END, run, gives ILLEGAL NUMBER ten times (log of 2026-11-29, `10 PRINT 5` and RUN). The eleven cases W1-W11 of 2026-12-18 (one line, a three-digit number, two or three lines, a bad line, a blank-only line, a long REM, trailing blanks, unordered numbers) all give the same ten messages and never NO END INSTRUCTION; the number after IN is empty for `1 PRINT 5`, 23 for `123 PRINT 5` and 0 for the others, and a wrong line is reported before the series (`ILLEGAL INSTRUCTION IN 10`, `INCORRECT FORMAT IN 20`). INFERRED: the simulator does not send the code EOM, so the compiler reads past the last line, finds a CR where a line number should be and gives the message of the line-number routine until the limit of 10 messages is reached."),
    ("UNDEFINED_FUNCTION", "UNDEFINED FUNCTION", "A function FN is used but never defined with DEF. From [2]."),
    ("PROGRAM_TOO_LONG", "PROGRAM TOO LONG", "From [2]. In the compiler of February 1965 [7]: more than 240 lines, or "
                                             "the object program reaching the source text (BA-1 pp. 4, 7). Seen on DTSS-Win (OBSERVED, 2026-12-01): "
                                             "up to 239 PRINT lines with the same constant (240 with END), the 240th PRINT gives it; with different constants "
                                             "the limit is 75 lines (the 76th gives it), so the limit is on lines and on distinct constants, not on length."),
    ("TOO_MUCH_DATA", "TOO MUCH DATA", "From [2]. Not seen on DTSS-Win (compiler of February 1965): a program with more than 64 DATA values, "
     "distinct or repeated, gives NO END INSTRUCTION; 5000 values give ILLEGAL NUMBER repeated and 5200 print nothing (OBSERVED, 2026-12-01)."),
    ("TOO_MANY_LABELS", "TOO MANY LABELS", "The labels to print are too long altogether. From [2]."),
    ("TOO_MANY_LOOPS", "TOO MANY LOOPS", "More than 26 FOR loops. From [2]. The listing of February 1965 [7] gives it "
                                         "for the 27th FOR statement and also for a 14th loop open at once (BA-1 p. 19)."),
    ("NOT_MATCH_WITH_FOR", "NOT MATCH WITH FOR", "NEXT with the wrong variable, or loops not nested properly (the "
                                                 "listing of February 1965 [7] spells it NOT MATCHED WITH FOR, BA-3 p. 93). "
                                                 "From [2]."),
    ("FOR_WITHOUT_NEXT", "FOR WITHOUT NEXT", "From [2]."),
    ("CUT_PROGRAM_OR_DIMS", "CUT PROGRAM OR DIMS", "The program and the arrays do not fit together. From [2] (the "
                                                   "same message in [3] and [4])."),
    ("SUBSCRIPT_ERROR", "SUBSCRIPT ERROR", "A subscript outside the range given by DIM, or outside the default "
                                           "range without DIM. From [2]."),
    ("ILLEGAL_RETURN", "ILLEGAL RETURN", "RETURN before any GOSUB. From [2]."),
]

ERROR_RULES_1 = [
    # selector, value, error code, cause, verified
    ("PARAMETER_KIND", "NUM_EXPR", "ILLEGAL_FORMULA", "The formula is not written correctly.", True),
    ("PARAMETER_KIND", "NUM_EXPR", "UNDEFINED_FUNCTION", "The formula uses an FN function that is never defined.", True),
    ("PARAMETER_KIND", "CONDITION", "ILLEGAL_RELATION", "The relation is not one of = < <= > >= <>.", True),
    ("PARAMETER_KIND", "LIST_ELEMENT", "SUBSCRIPT_ERROR", "The subscript is outside the range of the list.", True),
    ("PARAMETER_KIND", "TABLE_ELEMENT", "SUBSCRIPT_ERROR", "A subscript is outside the range of the table.", True),
    ("PARAMETER_KIND", "NUM_LITERAL", "ILLEGAL_CONSTANT", "More than nine digits, or a number of the wrong form.", True),
]

KEYWORDS_1 = [
    ("LET", None), ("PRINT", None), ("END", None), ("FOR", None), ("TO", None), ("STEP", None), ("NEXT", None),
    ("GO TO", "Spaces do not count: also written GOTO, as in the examples of [1]."),
    ("IF", None), ("THEN", None), ("DEF", None), ("FN", "Followed by one letter: FNA to FNZ."),
    ("READ", None), ("DATA", None), ("GOSUB", None), ("RETURN", None), ("DIM", None), ("REM", None),
    ("SIN", None), ("COS", None), ("TAN", None), ("ATN", None), ("EXP", None), ("LOG", None), ("SQR", None),
    ("ABS", None), ("RND", None), ("INT", None),
    ("+", None), ("-", None), ("*", None), ("/", None), ("↑", "Power: an upward arrow on the Teletype (^ in ASCII)."),
    ("=", "Assignment in LET, relation in IF."), ("<", None), ("<=", None), (">", None), (">=", None),
    ("<>", "Not equal (\"less or greater\")."),
]

IF_NOTE = ("If the relation is false the program goes on with the next statement. GO TO and IF...THEN may "
           "transfer control to a REM or DATA line, which does nothing [2] p. 45.")
PRINT_ITEM_1 = C(P("item", "LABEL"), P("item"))
PRINT_ITEM_DESCR = "Value or text to print; repeatable."


def print_label_form(item_tree=None, descr=None):
    """Second form of PRINT: a literal string directly followed by an expression, with no separator."""
    return F(S(K("PRINT"), P("text", "LABEL"), item_tree or P("item")),
             {"text": dict(descr="Literal string printed before the value."), "item": dict(descr=PRINT_ITEM_DESCR)},
             [("IO_PRINT", "FULL", None)], orig='PRINT "TEXT" X', title="Label and value",
             descr=descr or "The separator is optional between a literal string and an expression only.")

ENTRIES_1 = [
    # ---------------------------------------------------------- statements
    E("LET", "STATEMENT", "Computes the value of a formula and gives it to a variable.", [
        F(S(K("LET"), C(P("variable", "NUM_VAR"), P("variable", "LIST_ELEMENT"), P("variable", "TABLE_ELEMENT")),
            K("="), P("formula")),
          {"variable": dict(descr="A variable or an element of a list or table."),
           "formula": dict(descr="Any formula.")},
          [("VAR_LET", "FULL", None)], orig="LET V = F")],
      notes="`LET X = X + 2` increases X by 2: LET computes the formula and *calls the answer* V [1] p. 7.",
      page="7"),
    E("PRINT", "STATEMENT", "Types the values of formulas and labels on a line.", [
        F(S(K("PRINT"), O(S(PRINT_ITEM_1, R(S(L(","), PRINT_ITEM_1), min=0), O(L(","))))),
          {"item": dict(descr=PRINT_ITEM_DESCR)},
          [("IO_PRINT", "FULL", None)], orig="PRINT", title="Items",
          descr="Commas separate the items. PRINT alone skips a line."),
        print_label_form(descr="A label can be followed directly by a formula: `PRINT \"ROOTS =\" S+T` [1] p. 21; "
                               "the separator is optional only between a literal string and an expression.")],
      notes="Five values fit on a line, in zones of 15 characters (from [2]); the May manual [1] shows the rule only "
            "by examples. Whether a final comma keeps the next PRINT on the same line is stated only in [2].\n\n"
            "DTSS-Win (compiler of February 1965) prints the round brackets of a label as square ones: "
            "`PRINT \"()\"` and `PRINT \"[]\"` both print `[]`. The compiler listing of February 1965 [7] explains it "
            "(INFERRED): its translation table s2 (BA-3 lines 1284-1360) turns the codes of the round brackets into "
            "61 and 62, the codes of the square brackets, so the label keeps square brackets and the Teletype prints "
            "them.",
      page="7-8"),
    E("END", "STATEMENT", "Last statement of every program: it must have the highest number.", [
        F(S(K("END")), {}, [("FLOW_END", "FULL", None)], orig="END")], page="4"),
    E("FOR...TO...STEP", "STATEMENT", "Starts a loop: the variable goes from the first value to the second in "
                                      "steps of 1 or of the STEP value.", [
        F(S(K("FOR"), P("var", "LOOP_VAR"), K("="), P("start"), K("TO"), P("limit"), O(S(K("STEP"), P("incr")))),
          {"var": dict(descr="Loop control variable."),
           "start": dict(descr="Initial value."), "limit": dict(descr="Final value."),
           "incr": dict(descr="Increment; defaults to 1 if STEP is omitted.")},
          [("FLOW_FOR", "FULL", None)], orig="FOR V = F1 TO F2")],
      notes="The loop is closed by NEXT with the same variable. Steps that are not integers worked because the "
            "GE-225 truncated its binary results: .1 was slightly less, so `FOR X = 1 TO 10 STEP .1` reached 10, "
            "while `FOR X = 10 TO 1 STEP -.1` did not reach 1 [9].", page="9-10"),
    E("NEXT", "STATEMENT", "Ends the loop of the FOR with the same variable.", [
        F(S(K("NEXT"), P("v", "LOOP_VAR")), {"v": dict(descr="The variable of the FOR.")},
          [("FLOW_NEXT", "FULL", None)], orig="NEXT V")], page="9"),
    E("GO TO", "STATEMENT", "Jumps to a line.", [
        F(S(K("GO TO"), P("n", "LINE_NUMBER")), {"n": LINE}, [("FLOW_GOTO", "FULL", None)], orig="GO TO N")],
      page="11"),
    E("IF...THEN", "STATEMENT", "Jumps to a line if a relation between two formulas is true.", [
        F(S(K("IF"), P("relation", "CONDITION"), K("THEN"), P("n", "LINE_NUMBER")),
          {"relation": dict(descr="F1 relation F2, with one of = > < >= <= <>."), "n": LINE},
          [("FLOW_IF", "PARTIAL", "Only a jump, no ELSE")], orig="IF F1 α F2 THEN N")],
      notes=IF_NOTE, page="11-12"),
    E("DEF", "STATEMENT", "Defines a function FNA to FNZ with one argument.", [
        F(S(K("DEF"), K("FN"), P("letter", "FN_LETTER", att=True), L("(", att=True), P("argument", "FN_ARGUMENT", att=True),
            L(")", att=True), K("="), P("formula")),
          {"letter": dict(descr="A to Z: up to 26 functions."),
           "argument": dict(descr="Used only for the definition; the manual says not to use it elsewhere in the "
                                  "program."),
           "formula": dict(descr="Any formula containing the argument; on one line.")},
          [("FN_DEFINE", "FULL", None)], orig="DEF FNC(Z) = Z↑3 + 2.7*Z")],
      notes="DEF may be anywhere in the program. `DEF FNS(Z) = SIN(Z*P/180)` gives a sine in degrees, "
            "`DEF FNL(Z) = LOG(Z)/LOG(10)` a common logarithm [1] p. 13.", page="13"),
    E("READ", "STATEMENT", "Gives the variables the next numbers of the DATA statements.", [
        F(S(K("READ"), R(P("variable", "ANY_VAR"), sep=",")),
          {"variable": dict(descr="Variables or elements, separated by commas.")},
          [("DATA_READ", "FULL", None)], orig="READ A, B, C")],
      notes="When there is no data left, the program stops, with no message [1] p. 15. The compiler of February "
            "1965 (DTSS-Win) already prints `OUT OF DATA IN n` and stops.", page="14-15"),
    E("DATA", "STATEMENT", "Numbers for READ, taken in the order of the DATA statements.", [
        F(S(K("DATA"), R(P("number", "NUM_LITERAL"), sep=",")),
          {"number": dict(descr="Numbers separated by commas, as many as fit on the line.")},
          [("DATA_DEFINE", "FULL", None)], orig="DATA 1, 2, 3")],
      notes="Never executed: it can be anywhere, usually just before END. Up to 200 numbers in all [1] p. 14.",
      page="14"),
    E("GOSUB", "STATEMENT", "Calls a subroutine: RETURN goes back to the statement after the GOSUB.", [
        F(S(K("GOSUB"), P("n", "LINE_NUMBER")), {"n": dict(LINE, ev=INF)}, [("FLOW_GOSUB", "FULL", None)],
          orig="GOSUB N", ev=INF)],
      notes="Part II of the May manual [1] is missing: taken from the 2nd edition manual [2] pp. 42-43, which says that "
            "a GOSUB inside a subroutine \"just won't work\": no nesting. The compiler of February 1965 (DTSS-Win) "
            "already runs nested GOSUBs correctly. Kurtz [9] writes that GOSUB \"used a stack for the return address\", "
            "which does not agree with [2].", src=SRC_OCT64, page="42-43"),
    E("RETURN", "STATEMENT", "Goes back to the statement after the last GOSUB.", [
        F(S(K("RETURN")), {}, [("FLOW_RETURN", "FULL", None)], orig="RETURN", ev=INF)],
      notes="Taken from the 2nd edition manual [2] (Part II of [1] is missing).", src=SRC_OCT64, page="42-43"),
    E("DIM", "STATEMENT", "Gives lists and tables more elements than the default.", [
        F(S(K("DIM"), R(S(P("array", "ARRAY_NAME"), L("(", att=True), P("n", "NUM_LITERAL", att=True),
                          O(S(L(",", att=True), P("m", "NUM_LITERAL", att=True)), att=True), L(")", att=True)), sep=",")),
          {"array": dict(descr="One letter.", ev=INF),
           "n": dict(descr="Largest subscript (of the rows, for a table).", ev=INF),
           "m": dict(descr="Largest column subscript of a table.", ev=INF)},
          [("VAR_DIM", "PARTIAL", "Numeric arrays of one or two dimensions")], orig="DIM A(17), B(15,20)", ev=INF)],
      notes="Taken from the 2nd edition manual [2] p. 38 (Part II of [1] is missing). According to source [5] the "
            "1st edition needed DIM only for more than 10 elements, numbered from 1.", src=SRC_OCT64, page="38"),
    E("REM", "STATEMENT", "Remark: does nothing.", [
        F(S(K("REM"), O(P("text", "FREE_TEXT"))), {"text": dict(descr="Any text.")},
          [("PROG_REM", "FULL", None)], orig="REM", ev=INF)],
      notes="Taken from the 2nd edition manual [2] p. 45 (Part II of [1] is missing). It takes any text up to the end of "
            "the line and cannot fail: DTSS-Win (compiler of February 1965) ran it as line 1, with no text, just before END, "
            "with 70 characters and as the target of a GO TO with no message (tests T354-T358, INFERRED).",
      src=SRC_OCT64, page="45"),
    # ----------------------------------------------------------- functions
    E("SIN", "FUNCTION", "Sine; the argument is in radians.", [
        F(fn("SIN"), {"x": FN_ARG}, [("MATH_SIN", "FULL", None)], orig="SIN(X)", ret=("REAL", -1, 1))], page="5"),
    E("COS", "FUNCTION", "Cosine; the argument is in radians.", [
        F(fn("COS"), {"x": FN_ARG}, [("MATH_COS", "FULL", None)], orig="COS(X)", ret=("REAL", -1, 1))], page="5"),
    E("TAN", "FUNCTION", "Tangent; the argument is in radians.", [
        F(fn("TAN"), {"x": FN_ARG}, [("MATH_TAN", "FULL", None)], orig="TAN(X)", ret=("REAL", None, None))], page="5"),
    E("ATN", "FUNCTION", "Arc tangent, in radians.", [
        F(fn("ATN"), {"x": FN_ARG}, [("MATH_ATN", "FULL", None)], orig="ATN(X)", ret=("REAL", None, None))], page="5"),
    E("EXP", "FUNCTION", "e raised to the argument.", [
        F(fn("EXP"), {"x": FN_ARG}, [("MATH_EXP", "FULL", None)], orig="EXP(A)", ret=("REAL", 0, None))], page="5"),
    E("LOG", "FUNCTION", "Natural logarithm.", [
        F(fn("LOG"), {"x": FN_ARG}, [("MATH_LN", "FULL", None)], orig="LOG(A)", ret=("REAL", None, None))],
      notes="The 2nd edition manual [2] says that the logarithm is taken of the absolute value of the argument, "
            "with no message.", page="5"),
    E("SQR", "FUNCTION", "Square root of the absolute value of the argument.", [
        F(fn("SQR"), {"x": FN_ARG}, [("MATH_SQR", "FULL", None)], orig="SQR(A)", ret=("REAL", 0, None))],
      notes="The square root is always taken of the absolute value: `SQR(-4)` = 2, with no message [1] p. 5. The "
            "compiler of February 1965 (DTSS-Win) prints `SQUARE ROOT OF NEGATIVE NUMBER IN n`, then goes on with "
            "the root of the absolute value.",
      page="5"),
    E("ABS", "FUNCTION", "Absolute value.", [
        F(fn("ABS"), {"x": FN_ARG}, [("MATH_ABS", "FULL", None)], orig="ABS(X)", ret=("REAL", 0, None))], page="6"),
    E("RND", "FUNCTION", "Random number between 0 and 1.", [
        F(fn("RND"), {"x": dict(descr="Has no significance, but must be written.")},
          [("RND_VALUE", "PARTIAL", "Only between 0 and 1")], orig="RND(X)", ret=("REAL", 0, 1))],
      notes="The May manual only names it (\"see Part II\"): taken from the 2nd edition manual [2] pp. 39-40. "
            "Every run gives the same sequence. DTSS-Win (compiler of February 1965) confirms it: in LIB/GUESS, "
            "`INT(100*RND(0)+1)` gives 75 at the start of every RUN, then 20. Kurtz [9] confirms the dummy argument in "
            "the 1st edition (\"no doubt we were merely being lazy\").", src=SRC_OCT64, page="39-40"),
    E("INT", "FUNCTION", "Integer part, truncated towards zero.", [
        F(fn("INT"), {"x": dict(FN_ARG)}, [("MATH_INT", "PARTIAL", "Truncation towards zero, not the floor")],
          orig="INT(X)", ret=("REAL", None, None))],
      notes="The May manual only names it: taken from the 2nd edition manual [2] p. 39, where `INT(-7.8)` = -7. "
            "Rounding: `INT(X+.5)` for positive X, `INT(X-.5)` for negative X. Kurtz [9] quotes the complete 1st "
            "edition manual (June 1964, p. 31): `INT(3.45)` = 3, `INT(-34.567)` = -34.", src=SRC_OCT64, page="39"),
    E("FN", "FUNCTION", "Calls a function defined with DEF.", [
        F(S(K("FN"), P("letter", "FN_LETTER", att=True), L("(", att=True), P("x", att=True), L(")", att=True)),
          {"letter": dict(descr="Letter of a function defined with DEF."), "x": FN_ARG},
          [("FN_CALL", "FULL", None)], orig="FNC(X)", ret=("REAL", None, None))], page="13"),
    # ----------------------------------------------------------- operators
    E("↑", "OPERATOR", "Raise to a power, of the absolute value of the base.", [
        F(binary("↑"), {"a": dict(descr="Base: its absolute value is used, so X↑3 of a negative X is positive.")},
          [("OP_POWER", "PARTIAL", "Of the absolute value of the base")], orig="X↑2", prec=4, assoc=LEFT,
          op="ARITHMETIC", ret=("REAL", 0, None))],
      notes="`A↑B` is computed as |A|↑B: for a negative X write `X*X*X`, not `X↑3` [1] p. 5 (also [2] p. 9). "
            "`A↑B↑C` is `(A↑B)↑C` [2] p. 10. The DTSS-Win simulator, which runs a compiler of February 1965, gives "
            "`(-2)↑3` = -8: the sign was already kept by then.", page="5"),
    E("-", "OPERATOR", "Change of sign and subtraction.", [
        F(S(K("-"), P("a", att=True)), {}, [("OP_NEG", "FULL", None)], prec=5, op="ARITHMETIC", title="Change of sign",
          ret=("REAL", None, None)),
        F(binary("-"), {}, [("OP_SUB", "FULL", None)], prec=2, assoc=LEFT, op="ARITHMETIC", title="Subtraction",
          ret=("REAL", None, None))],
      notes="A leading minus sign comes **before** the power: `-X↑2` is `(-X)↑2`. [6] Corrected in the "
            "3rd edition.", page="5"),
    E("*", "OPERATOR", "Multiplication; it must always be written.", [
        F(binary("*"), {}, [("OP_MUL", "FULL", None)], prec=3, assoc=LEFT, op="ARITHMETIC", ret=("REAL", None, None))],
      page="5"),
    E("/", "OPERATOR", "Division.", [
        F(binary("/"), {}, [("OP_DIV", "FULL", None)], prec=3, assoc=LEFT, op="ARITHMETIC", ret=("REAL", None, None))],
      notes="`A/B/C` is `(A/B)/C` [2] p. 10. Division by zero is not described in [1] or [2]; the compiler of "
            "February 1965 (DTSS-Win) prints 1 for `1/0`, with no message. The GE manual [3] p. 36 describes another "
            "behaviour: DIVISION BY ZERO is printed, the largest positive number is the result and the program goes "
            "on; DTSS-Win shows none of the trap messages (DIVISION BY ZERO, OVERFLOW, UNDERFLOW). The cause of the 1 "
            "is in the dossier docs/systems/ge235-compiler-analysis.md (INFERRED, 2026-12-01).", page="5"),
    E("+", "OPERATOR", "Addition.", [
        F(binary("+"), {}, [("OP_ADD", "FULL", None)], prec=2, assoc=LEFT, op="ARITHMETIC", ret=("REAL", None, None))],
      page="5"),
    E("( )", "OPERATOR", "Parentheses: the formula inside is computed first.", [
        F(S(L("("), P("f", att=True), L(")", att=True)), {"f": dict(descr="Any formula.")}, [("OP_GROUP", "FULL", None)],
          op="GROUPING", ret=("REAL", None, None))],
      notes="The compiler of February 1965 [7] translates round and square brackets to the same codes (table s2), so "
            "square brackets work in formulas too: `LET X = [2+3]*2` gives 10 (checked on DTSS-Win); round brackets "
            "in a label are printed square.",
      page="6"),
]

for _op, _action, _name in (("=", "OP_EQ", "Equal"), ("<>", "OP_NE", "Not equal"), (">", "OP_GT", "Greater than"),
                            (">=", "OP_GE", "Greater than or equal"), ("<", "OP_LT", "Less than"),
                            ("<=", "OP_LE", "Less than or equal")):
    ENTRIES_1.append(E(_op, "OPERATOR", f"{_name}: only in the relation of IF...THEN.", [
        F(binary(_op), {}, [(_action, "FULL", None)], prec=1, op="RELATIONAL")],
        notes="Numbers only: strings came with the 4th edition."
              + {"<>": " In the compiler of February 1965 the reversed form `><` gives ILLEGAL FORMULA (INFERRED, emulator).",
                 ">=": " In the compiler of February 1965 the reversed form `=>` gives ILLEGAL FORMULA (INFERRED, emulator).",
                 "<=": " In the compiler of February 1965 the reversed form `=<` gives ILLEGAL FORMULA (INFERRED, emulator)."}.get(_op, ""),
        page="12"))

# The links marked [7] come from the compiler listing of February 1965 (BA-1, BA-2; INFERRED, read 2026-11-29): each
# compile-time message is printed by one routine (leter INCORRECT FORMAT, inst8 ILLEGAL NUMBER, varer ILLEGAL
# VARIABLE, run8 UNDEFINED NUMBER...), and the branches to it show which statements can give it.
L7 = " (compiler listing [7])."
ENTRY_ERRORS_1 = {
    "LET": [EE("ILLEGAL_VARIABLE", "The name on the left is not a variable."),
            EE("INCORRECT_FORMAT", "The statement is not written in its form" + L7)],
    "DEF": [EE("INCORRECT_FORMAT", "The statement is not written in its form" + L7),
            EE("ILLEGAL_VARIABLE", "A name is not a variable" + L7)],
    "GO TO": [EE("INCORRECT_FORMAT", "The statement is not written in its form" + L7),
              EE("ILLEGAL_LINE_NUMBER", "The line number has the wrong form or more than five digits" + L7),
              EE("UNDEFINED_NUMBER", "The line does not exist ([1] p. 19).", verified=True)],
    "GOSUB": [EE("INCORRECT_FORMAT", "The statement is not written in its form" + L7),
              EE("ILLEGAL_LINE_NUMBER", "The line number has the wrong form or more than five digits" + L7),
              EE("UNDEFINED_NUMBER", "The line does not exist" + L7)],
    "FOR...TO...STEP": [EE("INCORRECT_FORMAT", "The FOR is not written in its form ([1] p. 19, [2]).", verified=True),
                        EE("TOO_MANY_LOOPS", "More than 26 FOR statements (from [2]).", verified=True),
                        EE("FOR_WITHOUT_NEXT", "No NEXT closes the loop (from [2]).", verified=True)],
    "NEXT": [EE("NOT_MATCH_WITH_FOR", "Another variable than the FOR's, or loops crossed (from [2]).", verified=True),
             EE("INCORRECT_FORMAT", "The statement is not written in its form" + L7)],
    "IF...THEN": [EE("INCORRECT_FORMAT", "The IF...THEN is not written in its form ([1] p. 19).", verified=True),
                  EE("ILLEGAL_LINE_NUMBER", "The line number after THEN has the wrong form" + L7),
                  EE("UNDEFINED_NUMBER", "The line after THEN does not exist ([1] p. 19).", verified=True)],
    "READ": [EE("NO_DATA", "The program has no DATA statement ([1] p. 19).", verified=True),
             EE("ILLEGAL_VARIABLE", "An item of the list is not a variable.")],
    "DATA": [EE("TOO_MUCH_DATA", "More numbers than the limit (200 in [1] p. 14).", verified=True)],
    "RETURN": [EE("ILLEGAL_RETURN", "RETURN before any GOSUB (from [2]).", verified=True)],
    "DIM": [EE("DIMENSION_TOO_LARGE", "From [2]."), EE("CUT_PROGRAM_OR_DIMS", "The arrays take too much room (from [2]).", verified=True),
            EE("INCORRECT_FORMAT", "The statement is not written in its form" + L7),
            EE("ILLEGAL_VARIABLE", "The name of an array is not a letter" + L7),
            EE("ILLEGAL_LINE_NUMBER", "A size of the wrong form: the compiler reads it with the routine of the line "
                                      "numbers, so the message is ILLEGAL NUMBER" + L7)],
    "END": [EE("END_NOT_LAST", "A statement has a higher number ([1] p. 19).", verified=True),
            EE("NO_END", "The program has no END (from [2]).", verified=True)],
    "PRINT": [EE("TOO_MANY_LABELS", "The labels of the program are too long altogether (from [2]).", verified=True),
              EE("INCORRECT_FORMAT", "The statement is not written in its form" + L7)],
}

EXAMPLES_1 = {
    "LET": [X("Increase a variable", "10 LET X = 2\n20 LET X = X + 2\n30 PRINT X\n40 END", "4")],
    "PRINT": [X("Values and a label", '5 PRINT "SINE OF 30, 60, 90 DEGREES."\n10 LET P = 3.14159265\n'
                                      '20 PRINT SIN(P/6), SIN(P/3), SIN(P/2)\n30 END',
                "SINE OF 30, 60, 90 DEGREES.\n .5            .866025       1.", manual=True, page="8"),
              X("Label followed by a value", '10 LET S = 3\n20 PRINT "ROOTS =" S\n30 END', "ROOTS = 3",
                "No separator is needed between a label and a formula (as in [1] p. 21).")],
    "END": [X("The shortest program", "LET X = (7+8)/3\nPRINT X\nEND", "5",
              "The first program of the manual, written without line numbers in the preface. DTSS-Win rejects it: without line "
              "numbers the compiler prints ILLEGAL NUMBER (test suite, 2026-11-30).", manual=True, page="1"),
            X("The same with line numbers", "10 LET X = (7+8)/3\n20 PRINT X\n30 END", "5",
              "Written by Claude from the program of the manual, with the line numbers the compiler needs.")],
    "FOR...TO...STEP": [X("Sum of 100 fifth powers", '10 PRINT "SUM OF 100 FIFTH POWERS."\n20 LET S = 0\n'
                                                     '30 FOR N = 1 TO 100\n40 LET S = S + N↑5\n50 NEXT N\n60 PRINT S\n99 END',
                          None, manual=True, page="9"),
                        X("Even numbers", "20 LET S = 0\n30 FOR N = 2 TO 100 STEP 2\n40 LET S = S + N↑5\n50 NEXT N\n"
                                          "60 PRINT S\n99 END", None, manual=True, page="10")],
    "NEXT": [X("Table of exponentials", '10 PRINT "X", "EXP(X)"\n20 FOR X = 0 TO 20\n30 PRINT X, EXP(X)\n'
                                        '40 NEXT X\n50 END', None, manual=True, page="9")],
    "GO TO": [X("Back to an earlier line", "10 READ X\n20 PRINT X, X↑2\n30 GO TO 10\n40 DATA 1, 2, 3\n99 END",
                "1             1\n2             4\n3             9\nOUT OF DATA IN 10", "The program stops when the data are used "
                "up; the compiler of February 1965 (DTSS-Win, test suite of 2026-11-30) also prints OUT OF DATA IN 10.")],
    "IF...THEN": [X("Largest value of the sine", "10 LET X0 = 0\n20 LET M = SIN(0)\n30 FOR N = 1 TO 300\n"
                                                  "40 LET X = N/100\n50 IF SIN(X) <= M THEN 100\n60 LET X0 = X\n"
                                                  "70 LET M = SIN(X)\n100 NEXT N\n110 PRINT X0, M\n999 END",
                    None, manual=True, page="12")],
    "DEF": [X("Sine in degrees and common logarithm", "10 LET P = 3.14159265\n20 DEF FNS(Z) = SIN(Z*P/180)\n"
                                                      "30 DEF FNL(Z) = LOG(Z)/LOG(10)\n40 PRINT FNS(30), FNL(100)\n50 END",
              ".5            2", "Lines 10-30 are in the manual.", manual=True, page="13")],
    "READ": [X("Data for several runs", "10 READ X\n20 LET Y = X↑3 + X↑2 - X\n30 PRINT X, Y\n40 GO TO 10\n"
                                        "50 DATA 1.23, -.2345, 12.3, 1E-17, 123456815\n99 END", None,
               "Stops after the fifth value, with no message.", manual=True, page="15")],
    "DATA": [X("Order of the data", "10 READ A, B, C\n20 READ D1, D2, D3, D4\n30 PRINT A, D4\n80 DATA 1, 2, 3, 4, 5, 6\n"
                                    "90 DATA 7, 8, 9, 10\n99 END", "1             7",
               "A = 1, B = 2, C = 3, D1 = 4, ..., D4 = 7.", manual=True, page="14")],
    "GOSUB": [X("Call a subroutine", "10 LET X = 3\n20 GOSUB 100\n30 PRINT Y\n40 STOP\n100 LET Y = X*X\n110 RETURN\n"
                                     "120 END", "9", "STOP comes with the 2nd edition: in the 1st write `40 GO TO 120`.")],
    "RETURN": [X("Two calls", "10 GOSUB 100\n20 GOSUB 100\n30 GO TO 999\n100 PRINT \"HELLO\"\n110 RETURN\n999 END",
                 "HELLO\nHELLO")],
    "DIM": [X("A longer list", "10 DIM A(20)\n20 FOR I = 1 TO 20\n30 LET A(I) = I*I\n40 NEXT I\n50 PRINT A(20)\n60 END",
              "400")],
    "REM": [X("A remark", "10 REM SQUARES\n20 PRINT 3↑2\n30 END", "9")],
    "SIN": [X("Sine of 30 degrees", "10 PRINT SIN(3.14159265/6)\n20 END", ".5")],
    "COS": [X("Cosine of 0", "10 PRINT COS(0)\n20 END", "1")],
    "TAN": [X("Tangent", "10 PRINT TAN(.785398)\n20 END", "1.",
              "The value is just under 1, so it is printed as 1. (DTSS-Win, test suite of 2026-11-30).")],
    "ATN": [X("Arc tangent", "10 PRINT 4*ATN(1)\n20 END", "3.14159")],
    "EXP": [X("The number e", "10 PRINT EXP(1)\n20 END", "2.71828")],
    "LOG": [X("Average of 100 logarithms", '10 PRINT "AVERAGE OF 100 LOGS"\n20 LET S = 0\n30 FOR N = 1 TO 100\n'
                                          '40 LET S = S + FNL(N)\n50 NEXT N\n60 LET S = S/100\n70 PRINT S\n'
                                          '80 DEF FNL(Z) = LOG(Z)/LOG(10)\n99 END',
              "AVERAGE OF 100 LOGS\n1.5797", manual=True, page="21")],
    "SQR": [X("Root of a negative number", "10 PRINT SQR(-4)\n20 END", "SQUARE ROOT OF NEGATIVE NUMBER IN 10\n2",
              "The absolute value is used, with no message according to [1]. DTSS-Win (compiler of February 1965) "
              "prints `SQUARE ROOT OF NEGATIVE NUMBER IN 10` and then 2; the expected text is that of DTSS-Win.")],
    "ABS": [X("Absolute value", "10 PRINT ABS(-3.5)\n20 END", "3.5")],
    "RND": [X("Three random numbers", "10 FOR I = 1 TO 3\n20 PRINT RND(0),\n30 NEXT I\n40 END", None,
              "The same three numbers at every run.")],
    "INT": [X("Truncation", "10 PRINT INT(7.8), INT(-7.8)\n20 END", "7            -7", "INT(-7.8) = -7 checked on "
              "DTSS-Win (compiler of February 1965).", verified=True, manual=True, src=SRC_OCT64,
              page="39")],
    "FN": [X("Root of a function", '10 PRINT "ROOT OF FUNCTION."\n30 DEF FNF(Z) = Z↑5 + Z↑3 - 1\n40 LET X = 0\n'
                                   '50 LET D = .5\n60 LET Y = FNF(X)\n70 IF Y = 0 THEN 200\n80 IF Y > 0 THEN 150\n'
                                   '90 LET X = X + D\n100 GO TO 160\n150 LET X = X - D\n160 IF D < .0001 THEN 200\n'
                                   '170 LET D = D/2\n180 GO TO 60\n200 PRINT "ROOT =" X\n999 END',
             "ROOT OF FUNCTION.\nROOT = .837585", manual=True, page="22")],
    "↑": [X("Power of a negative number", "10 PRINT (-2)↑3\n20 END", "8", "The absolute value of the base is used "
            "according to [1] p. 5 and [2] p. 9; DTSS-Win (compiler of February 1965) prints -8.")],
    "-": [X("Minus before the power", "10 LET X = 3\n20 PRINT -X↑2\n30 END", "9", "`(-X)↑2`. [6] "
            "checked on DTSS-Win (compiler of February 1965).", form=1, verified=True)],
    "*": [X("Product", "10 PRINT 6*7\n20 END", "42")],
    "/": [X("Division from the left", "10 PRINT 24/4/2\n20 END", "3")],
    "+": [X("Sum", "10 PRINT 741+852\n20 END", "1593")],
    "( )": [X("Parentheses", "10 LET X = (7+8)/3\n20 PRINT X\n30 END", "5", manual=True, page="1"),
            X("Square brackets", "10 LET X = [2+3]*2\n20 PRINT X\n30 END", "10",
              "The compiler treats [ ] as ( ). Checked on DTSS-Win (compiler of February 1965).", verified=True)],
    "=": [X("Equal", '10 LET A = 2\n20 IF A = 2 THEN 50\n30 PRINT "NO"\n40 GO TO 99\n50 PRINT "YES"\n99 END', "YES")],
    "<": [X("Less than", '10 IF 1 < 2 THEN 40\n20 PRINT "NO"\n30 GO TO 99\n40 PRINT "YES"\n99 END', "YES")],
    "<=": [X("Less than or equal", '10 IF 2 <= 2 THEN 40\n20 PRINT "NO"\n30 GO TO 99\n40 PRINT "YES"\n99 END', "YES",
        "Written by Claude from the rule of the relation, not run yet.")],
    ">": [X("Greater than", '10 IF 3 > 2 THEN 40\n20 PRINT "NO"\n30 GO TO 99\n40 PRINT "YES"\n99 END', "YES",
        "Written by Claude from the rule of the relation, not run yet.")],
    ">=": [X("Greater than or equal", '10 IF 2 >= 2 THEN 40\n20 PRINT "NO"\n30 GO TO 99\n40 PRINT "YES"\n99 END', "YES",
        "Written by Claude from the rule of the relation, not run yet.")],
    "<>": [X("Not equal", '10 IF 1 <> 2 THEN 40\n20 PRINT "NO"\n30 GO TO 99\n40 PRINT "YES"\n99 END', "YES",
        "Written by Claude from the rule of the relation, not run yet.")],
}

REFERENCES_1 = [("READ", "DATA", "SEE_ALSO"), ("DEF", "FN", "SEE_ALSO"), ("GO TO", "IF...THEN", "SEE_ALSO")]

OPEN_QUESTIONS_1 = [
    "Part II of the May 1964 manual is missing: GOSUB, RETURN, DIM, REM, RND, INT and the arrays are taken from the "
    "October 1964 manual. Kurtz [9] answers part of it (the four statements are DIM, GOSUB, RETURN, REM; lists from "
    "1 to 10 without DIM; INT truncates), quoting the complete manual of June 1964, which is still to be found.",
    "GOSUB in the 1st edition: the October 1964 manual says a GOSUB inside a subroutine does not work, Kurtz [9] "
    "that GOSUB used a stack for the return address. Which one is right for 1964?",
    "Errors: the May manual shows only five messages; the others come from the October 1964 manual. The simulator "
    "DTSS-Win runs a compiler of February 1965 that already has 3rd edition behaviours (nested GOSUB, OUT OF DATA, "
    "LOG OF NEGATIVE NUMBER, SQUARE ROOT OF NEGATIVE NUMBER, the sign of (-2)↑3), so it cannot confirm the 1964 "
    "behaviour.",
    "FOR: the May manual wants a single letter, the October manual any unsubscripted variable (FOR X1): was the "
    "1st edition really stricter? Does a loop whose start is past the end run zero times, as in the October manual?",
]

TABLES_1 = [
    # table kind, status, notes (DIALECT scope)
    ("DEVICE_CODES", "NOT_APPLICABLE", "No statement names a device: the output goes to the Teletype, or to the high-speed printer in Card BASIC [2] p. 50, and the input comes from the keyboard or from the cards."),
    ("CHARACTER_CODES", "COMPLETE", "The codes of the Teletype ASR-33 (ASCII-1963, 64 printable characters, upper case "
                                    "only [10]; DTSS-Win accepts the commands OLD, NEW, LIST and RUN typed in lower case, but a program line typed in lower case loses its letters: `10 pRINT 5` is compiled as `10 RINT 5` and gives ILLEGAL INSTRUCTION IN 10, `10 print 1+12` becomes line 101 with the statement `+12` (log of 2026-11-29; INFERRED: the lower case letters reach the compiler with codes that the table s2 deletes, like the blanks)), as the terminal handles them: the printer decodes eight control codes "
                                    "(ENQ, BEL, LF, CR, DC1-DC4) with its function levers and ignores the others; NUL "
                                    "and RUB-OUT are punched on tape (information supplied by the editor). The table "
                                    "of CHANGE in the 4th edition [4] p. 68 gives the same codes. The internal code of "
                                    "the GE-235 is not entered. DTSS-Win keeps statements typed in lower case in the listing but rejects "
                                    "them at RUN (`ILLEGAL INSTRUCTION IN 10`); it prints ( and [ of a label alike, "
                                    "as [."),
    ("KEYBOARD_CODES", "COMPLETE", "The keyboard of the Teletype Model 33 (non-parity), which the GE machines used as "
                                   "terminal: planes none, SHIFT, CTRL, SHIFT + CTRL. Only the combinations that send a "
                                   "code have a row (the others are locked out); the code is the 7-bit one, the eighth "
                                   "bit is always marking. ALT MODE ($7D) and ESC ($1B) are two keys. No statement "
                                   "reads the keyboard: INPUT reads whole lines. Card BASIC has no keyboard (cards): "
                                   "this table does not apply to it. [Teletype 33 Keyboard 574-121-100TC]"),
    ("ERRORS", "PARTIAL", "Printed with the line number: `ILLEGAL FORMULA IN 30` [1] p. 19 (some messages without "
                          "it, e.g. `NO DATA`). The May manual shows five messages; the others are from [2]."),
    ("OPERATOR_PRECEDENCE", "COMPLETE", "Parentheses, then the change of sign (before the power, source [6]), the "
                                        "power, * and /, + and -, left to right at the same level [2] p. 10."),
    ("VARIABLE_LAYOUT", "TO_DO", "Compiled program: to be taken from the listings [7]. The manuals do not describe the "
                                 "memory of the time-sharing system: no memory areas or pointers are entered."),
    ("PROGRAM_LAYOUT", "TO_DO", "The program is kept as text; its format on the disk is to be taken from the listings [7]."),
    ("MUSICAL_NOTES", "NOT_APPLICABLE", "No sound."),
    ("CONTROL_STRUCTURES", "PARTIAL", 'FOR, GOSUB and DEF FN with their errors and depth, from the manuals ([2] for what Part II of [1] would have said). Compiled program: where the state is kept is not documented (the listings [7] may say).'),
]
MACHINE_TABLES = [
    ("GLYPHS", "COMPLETE", "**Reconstruction**: the Teletype ASR-33 printed with a type cylinder, so there are no "
                           "original bitmaps. The 64 glyphs (US print head, with the UK variant that has the pound "
                           "sign in place of $) are rasterized from the TrueType font "
                           "\"TeleType ASR 33 UK\" (© 2015 David Bonham), drawn from photographs of Teletype listings."),
    ("SCREEN_CODES", "COMPLETE", "No screen: output on paper. These rows only link each printed code (32-95) to the "
                                 "glyph with the same number."),
    ("COLORS", "NOT_APPLICABLE", "Output on paper."),
]
# FIRMWARE_COMMANDS per machine: the commands of the time-sharing system (FIRMWARE_DTSS)
MACHINE_FW_STATUS = {
    GE225: ("PARTIAL", "The commands of the time-sharing system in May 1964 [1] pp. 16-18, the only ones the "
                       "manual names."),
    GE235: ("PARTIAL", "Two versions of the commands of the time-sharing system: October 1964 [2] pp. 17-21 and 1965 "
                       "(GE manual [3] appendix C and the Datanet-30 listing [12]). Only the commands that BASIC uses "
                       "are described; the others are named in the notes of the firmware."),
    GE635: ("PARTIAL", "The commands of the time-sharing system of the 4th edition [4] appendix A: only those that BASIC "
                       "uses; the others are named in the notes of the firmware."),
}

# ---------------------------------------------------------------------
# Commands of the time-sharing system, as firmware of the machines
# ---------------------------------------------------------------------
# HELLO, RUN, LIST, SAVE, STOP... are not statements of BASIC: they belong to the time-sharing system, which
# ran other languages too (SYSTEM--BASIC or ALGOL). They are entered as firmware of the machine, one per
# version of the system (decision of the editor, 2026-11-29). Only the commands that BASIC uses are
# described; the others are only named in the notes. A line that starts with a digit is a line of the program,
# any other line is a command. firmware_command id: ID + 100 * n + position (n = number of the firmware).
FW_MAY64, FW_OCT64, FW_1965, FW_1968 = ID + 1, ID + 2, ID + 3, ID + 4
S_KEY_STOP = "S typed while the Teletype is typing: stops at once, without [[RETURN]] (the `STOP` command)."


def C_(name, syntax, actions, descr, ev, src, page):
    """One command: actions = [(action code, coverage, notes)]."""
    return (name, syntax, actions, descr, ev, src, page)


FIRMWARE_DTSS = [
    dict(id=FW_MAY64, machine=GE225, code="DTSS_EXEC_MAY1964", name="Dartmouth Time-Sharing System (May 1964)",
         error_effect=None, prompt="READY. (at the end of the `HELLO` dialogue)",
         keys=[(13, "RETURN: the computer ignores a typed line until this key is pushed, after each line of the "
                    "program and after each command [1] p. 16."),
               (95, "← ([[SHIFT]] + [[O]]): erases the last character typed; pushed several times, several characters "
                    "[1] p. 16."),
               (125, "[[ALT MODE]] (code 125 on the non-parity keyboard): deletes the whole line typed; it is pushed "
                     "instead of [[RETURN]] [1] p. 16.")],
         notes="The time-sharing system that ran the first BASIC, as the manual of May 1964 describes it to the "
               "user [1] pp. 16-18. The commands are typed at the Teletype at the start of a line, without a line "
               "number, and followed by [[RETURN]]; a line that starts with a line number is a line of the program. "
               "The manual names only the five commands that a BASIC user needs; `HELLO` asks for the language "
               "system, so the system was not only for BASIC.",
         commands=[
             C_("Start a session", "HELLO", [("SESSION_START", "FULL", None),
                                             ("DISK_PROG_LOAD", "PARTIAL", "The answer {{OLD}} to {{TYPE OR OLD}}")],
                "Starts the dialogue in which the system asks for the user number, the problem name, the system "
                "and whether the program is new or old (the user's answers after the dashes):\n\n"
                "```dialogue\n{{USER NO.--}}446425\n{{PROBLEM NO.--}}M36-2\n{{SYSTEM--}}BASIC\n{{TYPE OR OLD--}}TYPE\n{{READY.}}\n```\n\n"
                "The problem name has up to 6 letters, digits or symbols. TYPE starts a new program, `OLD` brings back "
                "a saved one. `HELLO` is typed only to start a new problem, not to correct a program.",
                "MANUAL", SRC_MAY64, "16-18"),
             C_("Run", "RUN", [("PROG_RUN", "FULL", "Compiles and runs")],
                "Compiles and runs the program. The answers are preceded by the user number and the problem name, "
                "and followed by the time used, rounded to the second: {{TIME: 0 SECS.}} Errors found while compiling "
                "are printed instead of the answers.", "MANUAL", SRC_MAY64, "17"),
             C_("List", "LIST", [("PROG_LIST", "FULL", None)], "Types the current version of the program.",
                "MANUAL", SRC_MAY64, "18"),
             C_("Save", "SAVE", [("DISK_PROG_SAVE", "FULL", "On the disk of the time-sharing system")],
                "Keeps the program on the disk, under its problem name. A saved program stays available for about "
                "a month; it is called back with `HELLO` and the answer {{OLD}}.", "MANUAL", SRC_MAY64, "18"),
             C_("Stop", "STOP", [("PROG_BREAK", "FULL", None)],
                "Stops whatever is going on, even while the Teletype is typing at full speed. The letters do not "
                "show until the typing has stopped, but the command works.", "MANUAL", SRC_MAY64, "18"),
         ]),
    dict(id=FW_OCT64, machine=GE235, code="DTSS_EXEC_OCT1964", name="Dartmouth Time-Sharing System (October 1964)",
         error_effect=None, prompt="READY. (at the end of the `HELLO` dialogue)",
         keys=[(ord("S"), S_KEY_STOP),
               (95, "← ([[SHIFT]] + [[O]]): the computer ignores the character typed before it; pushed several times, as "
                    "many characters, but only back to the start of the line [2] p. 16."),
               (125, "[[ALT MODE]] (code 125 on the non-parity keyboard): deletes the whole line typed, at any time before "
                     "[[RETURN]] [2] p. 16.")],
         notes="The time-sharing system of the manual of October 1964 [2] pp. 17-21. A command is typed at the start "
               "of a new line and followed by [[RETURN]]. The `HELLO` dialogue now asks {{NEW OR OLD}} and the problem name "
               "after the language system. There is no command to end a session: when finished, the user only "
               "leaves the machine [2] p. 21.",
         commands=[
             C_("Start a session", "HELLO", [("SESSION_START", "FULL", None)],
                "Starts the `HELLO` sequence, which tells the computer who the user is and what he wishes to do "
                "(the answers after the dashes):\n\n"
                "```dialogue\n{{USER NUMBER--}}999999\n{{SYSTEM--}}BASIC\n{{NEW OR OLD--}}NEW\n{{NEW PROBLEM NAME--}}LINEAR\n{{READY.}}\n```\n\n"
                "The user number is the six-digit student number, or a letter and five digits given by the "
                "Computation Center. The problem name is any six letters, digits or characters; for an old program "
                "it must be typed exactly as when it was saved.", "MANUAL", SRC_OCT64, "17, 19"),
             C_("Run", "RUN", [("PROG_RUN", "FULL", "Compiles and runs")],
                "Analyzes and runs the program. It first prints a line with the user number, the problem name, the "
                "date and the time of day; then, if there are no errors of form, the answers; then the computing time "
                "of the run ({{TIME: 1 SECS.}}; 0 seconds is less than half a second).", "MANUAL", SRC_OCT64, "18-19"),
             C_("Stop", "STOP", [("PROG_BREAK", "FULL", None)],
                "Stops whatever the computer is doing with the program. While the computer is typing, the letter S "
                "alone is enough, without [[RETURN]]. The manual describes S as a key pressed while the computer is typing; it does "
                "not say whether a line with S alone is accepted as a command, so S is not listed as a reserved character "
                "of this firmware (not verified).", "MANUAL", SRC_OCT64, "18"),
             C_("List", "LIST [-line]", [("PROG_LIST", "FULL", None)],
                "Types a complete listing of the program with all the corrections; `LIST-70` starts at line 70 and "
                "goes on to the end. Typing S stops the listing.", "MANUAL", SRC_OCT64, "18, 20"),
             C_("Save", "SAVE", [("DISK_PROG_SAVE", "FULL", "On the disk of the time-sharing system")],
                "Saves the program; later `OLD` retrieves exactly what was saved.", "MANUAL", SRC_OCT64, "20"),
             C_("Unsave", "UNSAVE", [("DOS_DELETE", "FULL", None)],
                "Destroys the saved program, making room for other saved programs. Users are asked to unsave the "
                "programs they no longer need.", "MANUAL", SRC_OCT64, "20"),
             C_("Catalog", "CATALOG", [("DOS_DIRECTORY", "FULL", None)],
                "Lists the names of all the programs saved by the user.", "MANUAL", SRC_OCT64, "20"),
             C_("New problem", "NEW", [("PROG_NEW", "FULL", None)],
                "Starts a new problem at any time: erases the previous program (unless it was saved) and asks for the "
                "name of the new problem. `NEW` or `OLD` is also the answer in the `HELLO` sequence (typed by the user).",
                "MANUAL", SRC_OCT64, "20"),
             C_("Old problem", "OLD", [("DISK_PROG_LOAD", "FULL", "From the disk of the time-sharing system")],
                "Like `NEW`, but retrieves the named saved program, which can then be added to. The saved copy stays "
                "until it is unsaved or replaced by a new version saved under the same name.",
                "MANUAL", SRC_OCT64, "20"),
             C_("Scratch", "SCRATCH", [("PROG_NEW", "PARTIAL", "Keeps the problem name")],
                "Erases the previous work like `NEW`, but keeps the name of the problem instead of asking for a new "
                "one.", "MANUAL", SRC_OCT64, "20"),
             C_("Rename", "RENAME", [("DOS_RENAME", "FULL", None)],
                "Gives the current work a new problem name without erasing it: useful to save two versions of a "
                "program.", "MANUAL", SRC_OCT64, "20"),
         ]),
    dict(id=FW_1965, machine=GE235, code="DTSS_D30_EXEC_1965",
         name="Dartmouth Time-Sharing System, Datanet-30 Executive (1965)",
         error_effect="An unknown command is answered {{WHAT?}} (decoded from the listing [12] lines 2882-2886); a "
                      "command typed before the `HELLO` sequence is answered {{YOU HAVE FORGOTTEN TO TYPE -HELLO-...}} "
                      "([12] line 3421).",
         prompt="READY.",
         keys=[(13, "RETURN: the computer ignores the line being typed until this key is pushed [3] p. 39."),
               (24, "[[CTRL]] + [[X]]: deletes the whole line being typed; it also acts as a carriage return [3] p. 39."),
               (95, "← ([[SHIFT]] + [[O]]): deletes the character or space before it; typed N times, the N characters before "
                    "it [3] p. 39 (code 95 is the back arrow of the ASCII of 1963, the underscore later)."),
               (ord("S"), S_KEY_STOP + " The executive accepts S as a command of its own [12] line 1310.")],
         notes="The commands of the GE-235 system as in the GE manual [3] appendix C (pp. 39-42, \"Control "
               "commands\"), which matches the program of the Datanet-30 of October 1965 [12]: the communications "
               "computer that read the Teletype lines. Details from the listing are INFERRED. The executive "
               "treats a line whose first character is a digit as a line of the program and any other line as a "
               "command; it looks the command up by its first three characters in a sorted table (ICLST, lines "
               "1256-1325, binary search), so a longer word with the same start is accepted, except NEX, refused "
               "so that NEXT is not taken for `NEW` (lines 2735-2762). A command that needs the program to be "
               "stopped (`NEW`, `OLD`, RENAME, SCRATCH...) typed during a run only prints the running time, as RUN "
               "does [3] p. 41.\n\n"
               "Commands not used by BASIC, named only to say that they exist: EDIT (explains the EDIT commands), "
               "STATUS and TTY (state of the Teletype) [3] pp. 41-42; and in the table of the listing BOOTSTRAP, "
               "DIAL, DUMP, KEYBOARD, MONITOR, NOTICE, NUMBER, OCTAL, OFF, ON, RRF, `TAPE`, TEST, USERS, WARN and WRF "
               "(several of them only for the control Teletype of the operators).\n\n"
               "DTSS-Win [8] does not run this executive: its compiler is the original, but its commands are those of "
               "a shell of its own ([13] and tests typed on DTSS-Win on 2026-11-30, TESTED). The differences: the "
               "commands are abbreviated to three letters (`OL` is answered {{WHAT?}}); `NEW`, `OLD` and RENAME may be "
               "followed by the program name on the same line (`OLD T001`), otherwise the prompt is {{NEW PROGRAM "
               "NAME--}} or {{OLD PROGRAM NAME--}} (the listing has PROBLEM), and an empty answer repeats the prompt; "
               "`OLD` of a name that is not saved gives {{PROGRAM NOT SAVED--name}}; SAVE refuses a name already saved "
               "({{PROGRAM ALREADY SAVED, USE REPLACE}}) and REPLACE overwrites it without a message; UNSAVE name "
               "deletes a saved program; LIST of an empty program prints {{NO PROGRAM.}} (as the listing [12] line "
               "2358); CAT (CATALOG, which ignores arguments) prints {{SAVED PROGRAMS, USER NUMBER 999999}}, the date "
               "and the time, then the names in five columns, in alphabetical order; SYSTEM BASIC or SYSTEM ALGOL "
               "changes the language and keeps the program in memory; `HELLO` is ignored; BYE and GOODBYE print {{OFF AT}} "
               "and the date (the listing [12] prints the time) for a fraction of a second and close the "
               "simulator, so the text does not stay in the log; a line with nothing but [[RETURN]] prints a blank line and {{WHAT?}}. "
               "LENGTH and SCRATCH are not recognized ({{WHAT?}}), and LISTNH is the same as LIST, with its arguments "
               "ignored. The simulator adds REPLACE, TEST (the TEACH system), SPEED n and the library programs, "
               "whose names end in ***.\n\n"
               "Read in DTSS.EXE on 2026-12-01 (not tests): the file is the True BASIC Gold 5.5 runtime with the compiled "
               "program of the simulator appended, and the strings of that program are in clear. The shell knows 16 words, "
               "each taken by its first three letters: HEL, `NEW`, `OLD`, LIS, RUN, REN, SAV, REP, SYS, TES, CAT, STO, UNS, BYE, "
               "GOO, SPE. This is why LISTNH is read as LIST, and why LENGTH and SCRATCH (LEN, SCR) give {{WHAT?}}. "
               "Other messages: {{NO SUCH PROGRAM.}}, {{PLEASE SPECIFY A SYSTEM.}}, {{PROGRAM NOT YET SAVED, USE SAVE}} "
               "(RENAME of an unsaved program), {{TEACH TEST ONLY WITH BASIC.}}, {{NO TEST PROGRAM FOR name}}; the end of the "
               "session prints {{OFF AT:}} with the date (a table of month names JAN..DEC is in the program); CAT adds {{TIME:}} "
               "to its heading; the default user number is 999999. The compiler is read from BASICCompiler.tru and the "
               "TEACH programs from the folder TEACH. The simulator can write a trace of the registers (A, Q, index "
               "groups) to a file LoggingFile.tru; how to turn it on is not known.",
         commands=[
             C_("Start a session", "HELLO", [("SESSION_START", "FULL", None)],
                "Asks for the user number, the system, {{NEW OR OLD}} and the problem name [3] p. 40:\n\n"
                "```dialogue\n{{USER NUMBER--}}999999\n{{SYSTEM--}}BASIC\n{{NEW OR OLD--}}NEW\n{{NEW PROBLEM NAME--}}M36-2\n{{READY.}}\n```\n\n"
                "From the listing [12] lines 3200-3310: the user number must be a letter and five digits or six "
                "digits (not 000000), else {{ILLEGAL USER NUMBER/RETYPE IT--}}; of the system name the first three "
                "letters are kept, and EDI is refused; `HELLO` or `STOP` typed as an answer restarts or abandons the "
                "sequence.", "MANUAL", SRC_GE67, "39-40"),
             C_("Run", "RUN", [("PROG_RUN", "FULL", "Compiles and runs")],
                "Begins the computation of a program. Typed during a computation it tells that a program is running "
                "and how much machine time has elapsed since the run began ({{RUNNING TIME ... SECONDS}} in the "
                "listing [12] line 3523).", "MANUAL", SRC_GE67, "41"),
             C_("Stop", "< STOP | S >", [("PROG_BREAK", "FULL", None)],
                "Stops the computation at once. It can be typed even when the Teletype is typing at full speed. The "
                "executive answers {{STOP.}} and {{READY.}} ([12] line 5147); S alone does the same.",
                "MANUAL", SRC_GE67, "41"),
             C_("List", "LIST [-line]", [("PROG_LIST", "FULL", None)],
                "Types an up-to-date listing of the program; {{LIST--}}`xxxxx` (as printed in [3]) starts at line xxxxx "
                "and goes on to the end.", "MANUAL", SRC_GE67, "41"),
             C_("Save", "SAVE", [("DISK_PROG_SAVE", "FULL", "On the disk of the time-sharing system")],
                "Saves the program intact for later use (`OLD` retrieves it).", "MANUAL", SRC_GE67, "41"),
             C_("Unsave", "UNSAVE", [("DOS_DELETE", "FULL", None)],
                "Erases a saved program from memory, to free space for the programs of other users.",
                "MANUAL", SRC_GE67, "42"),
             C_("Catalog", "CATALOG", [("DOS_DIRECTORY", "FULL", None)],
                "Types the names of all the programs saved by the user.", "MANUAL", SRC_GE67, "41"),
             C_("New problem", "NEW", [("PROG_NEW", "FULL", None)],
                "Erases the program being worked on and asks {{NEW PROBLEM NAME--}}.", "MANUAL", SRC_GE67, "41"),
             C_("Old problem", "OLD", [("DISK_PROG_LOAD", "FULL", "From the disk of the time-sharing system")],
                "Erases the program being worked on and asks {{OLD PROBLEM NAME--}}.", "MANUAL", SRC_GE67, "41"),
             C_("Scratch", "SCRATCH", [("PROG_NEW", "PARTIAL", "Keeps the user number and the problem name")],
                "Destroys the problem being worked on but leaves the user number and the problem name: a clean "
                "sheet.", "MANUAL", SRC_GE67, "41"),
             C_("Rename", "RENAME", [("DOS_RENAME", "FULL", None)],
                "Changes the problem name of the program being worked on without destroying it.",
                "MANUAL", SRC_GE67, "41"),
             C_("Length", "LENGTH", [("PROG_LENGTH", "FULL", None)],
                "Gives the length of the program to the nearest 200 characters; a program can have at most 6400 "
                "characters.", "MANUAL", SRC_GE67, "41"),
             C_("Change system", "SYSTEM", [("SYSTEM_SELECT", "FULL", None)],
                "Changes the language system (BASIC, ALGOL...) without the sign-on sequence; it asks "
                "{{ENTER SYSTEM NAME--}} ([12] line 3395).", "MANUAL", SRC_GE67, "41"),
             C_("End the session", "< GOODBYE | BYE >", [("SESSION_END", "FULL", None)],
                "Disconnects from the computer; if that fails, push CLR [3] p. 40. The executive erases the user "
                "number and the problem name, types {{OFF AT}} and the time, and feeds 14 lines of paper ([12] lines "
                "3341-3370).", "MANUAL", SRC_GE67, "40"),
         ]),
    dict(id=FW_1968, machine=GE635, code="DTSS_GE635_1968", name="Dartmouth Time-Sharing System on the GE-635 (1968)",
         error_effect=None, prompt="READY.",
         keys=[(ord("S"), S_KEY_STOP + " The S is not printed [4] p. 26."),
               (0, "[[CTRL]] + [[SHIFT]] + [[P]] (code 0 on the ASR-33 keyboard): \"will always give you a new start\" when in "
                   "serious trouble [4].")],
         notes="The commands of the time-sharing system of the 4th edition [4] appendix A (\"Using the time-sharing "
               "system\", pp. 77-81; the table of control commands is on pp. 80-81). After connecting, the system "
               "types a heading ({{GE 600-LINE T/S FROM DARTMOUTH}}, the Teletype number and the time) before "
               "{{USER NUMBER--}}; it no longer asks for the system.\n\n"
               "Commands not used by BASIC, named only to say that they exist: EDIT (see appendix C of [4]), STATUS "
               "and TTY (state of the Teletype) [4] pp. 80-81.",
         commands=[
             C_("Start a session", "HELLO", [("SESSION_START", "FULL", None)],
                "To be typed when a new user takes over on a Teletype that is already connected [4] p. 80. The "
                "dialogue asks {{USER NUMBER--}}, {{NEW OR OLD--}} and {{NEW FILE NAME--}} (or {{OLD FILE NAME--}}), then types {{READY.}}; "
                "a file name has up to 8 characters.", "MANUAL", SRC_4ED, "24-25, 80"),
             C_("Run", "RUN", [("PROG_RUN", "FULL", "Compiles and runs")], "Begins the computation of a program.",
                "MANUAL", SRC_4ED, "10, 80"),
             C_("Stop", "STOP", [("PROG_BREAK", "FULL", None)],
                "Stops the computation at once, even when the Teletype is typing at full speed; the computer then "
                "types {{READY.}} While it is typing, pressing the S key gives an express stop. The manual does not say whether a "
                "line with S alone is accepted as a command, so S is not listed as a reserved character (not verified).", "MANUAL", SRC_4ED,
                "26, 81"),
             C_("List", "LIST [-line]", [("PROG_LIST", "FULL", None)],
                "Types an up-to-date listing of the program; `LIST-XXXXX` starts at line XXXXX and goes on to the end.",
                "MANUAL", SRC_4ED, "80"),
             C_("List without heading", "LISTNH [line]", [("PROG_LIST", "PARTIAL", "Without the heading")],
                "Types a listing without the heading; `LISTNHXXXXX` starts at line XXXXX.", "MANUAL", SRC_4ED, "80"),
             C_("Save", "SAVE", [("DISK_PROG_SAVE", "FULL", "On the disk of the time-sharing system")],
                "Saves the program intact for later use.", "MANUAL", SRC_4ED, "31, 80"),
             C_("Replace", "REPLACE", [("DISK_PROG_SAVE", "PARTIAL", "Replaces the saved copy")],
                "Saves the current program, erasing the saved program with the same name.", "MANUAL", SRC_4ED, "80"),
             C_("Unsave", "UNSAVE", [("DOS_DELETE", "FULL", None)], "Erases a saved program from memory.",
                "MANUAL", SRC_4ED, "81"),
             C_("Catalog", "CATALOG", [("DOS_DIRECTORY", "FULL", None)],
                "Types the names of all the programs saved by the user.", "MANUAL", SRC_4ED, "80"),
             C_("New problem", "NEW", [("PROG_NEW", "FULL", None)],
                "Erases the program being worked on and asks for a {{NEW PROBLEM NAME}}.", "MANUAL", SRC_4ED, "80"),
             C_("Old problem", "OLD", [("DISK_PROG_LOAD", "FULL", "From the disk of the time-sharing system")],
                "Erases the program being worked on and asks for an {{OLD PROBLEM NAME}}; the name must be exact.",
                "MANUAL", SRC_4ED, "80"),
             C_("Scratch", "SCRATCH", [("PROG_NEW", "PARTIAL", "Keeps the user number and the problem name")],
                "Destroys the problem being worked on but leaves the user number and the problem name.",
                "MANUAL", SRC_4ED, "80"),
             C_("Rename", "RENAME", [("DOS_RENAME", "FULL", None)],
                "Changes the problem name of the program being worked on without destroying it.",
                "MANUAL", SRC_4ED, "80"),
             C_("Length", "LENGTH", [("PROG_LENGTH", "FULL", None)],
                "Gives the length of the program by printing the number of characters (section 2.9 of [4]).",
                "MANUAL", SRC_4ED, "80"),
             C_("Change system", "SYSTEM", [("SYSTEM_SELECT", "FULL", None)],
                "Changes the system (BASIC, ALGOL...).", "MANUAL", SRC_4ED, "81"),
             C_("End the session", "< GOODBYE | BYE >", [("SESSION_END", "FULL", None)],
                "Disconnects: the computer types the time and advances the paper.", "MANUAL", SRC_4ED, "26, 78-79"),
             C_("Paper tape", "TAPE", [("TAPE_PROG_LOAD", "PARTIAL", "A program from the paper tape reader of the Teletype")],
                "Type `TAPE` and turn on the tape unit: the program is read from punched paper tape.",
                "MANUAL", SRC_4ED, "81"),
             C_("Keyboard", "KEY", [], "Returns the control to the keyboard after `TAPE`.", "MANUAL", SRC_4ED, "81"),
         ]),
]


FW_LINE_KIND_ID = ID + 5000         # + n: parameter kind LINE_NUMBER of firmware n
FW_DASH_NOTE = ("The manuals print the dash long (`LIST --XXXXX`), but their example is typed with one hyphen: "
                "`LIST-70` [2] p. 20.")
FW_D30_NOTE = "The executive compares only the first three characters of the line with its table [12] lines 2735-2758."


def fw_tree(fw_id, syntax):
    """Syntax tree of a firmware command, from its syntax text: WORD, < WORD | WORD >, WORD [-line], WORD [line].
    Returns (parameters [(name, description)], tree). Nodes: dict(kind, text, name, notes, children)."""
    def n(kind, *children, **kw):
        return dict(kind=kind, children=list(children), **kw)
    d30 = fw_id == FW_1965

    def word(w):
        note = FW_D30_NOTE if d30 and len(w) > 3 else None
        if w == "S":
            note = "S alone (the rest of the line blank): the executive's short form of STOP [12] line 1310."
        return n("LITERAL", text=w, notes=note)
    params = []
    if "|" in syntax:
        tree = n("SEQUENCE", n("CHOICE", *[word(w.strip()) for w in syntax.strip("<> ").split("|")]))
    elif syntax.endswith("[-line]"):
        params.append(("line", "The first line to list; the listing goes on to the end."))
        tree = n("SEQUENCE", word(syntax.split()[0]),
                 n("OPTIONAL", n("SEQUENCE", n("LITERAL", text="-", notes=FW_DASH_NOTE),
                                 n("PARAMETER", name="line"))))
    elif syntax.endswith("[line]"):
        params.append(("line", "The first line to list, typed right after the word: `LISTNH100`."))
        tree = n("SEQUENCE", word(syntax.split()[0]), n("OPTIONAL", n("PARAMETER", name="line")))
    else:
        assert syntax.isalpha(), syntax
        tree = n("SEQUENCE", word(syntax))
    return params, tree




def fw_command_id(fw_id, name):
    """Id of the command of a firmware, by its name (ids: ID + 100 * n + position)."""
    fw = next(f for f in FIRMWARE_DTSS if f["id"] == fw_id)
    pos = next(k for k, c in enumerate(fw["commands"], start=1) if c[0] == name)
    return ID + 100 * (fw_id - ID) + pos


CORRECT_STEPS = [("TEXT", "Retype a line with the same line number: it replaces the old one.", None, None),
                 ("TEXT", "Type a line with a new line number: it is put in its place in the program.", None, None),
                 ("TEXT", "Type a line number alone, then RETURN: that line is deleted.", None, None)]
# code, name, machine, description, source, page, steps [(kind, text, firmware command id, expected)], actions
PROCEDURES_DTSS = [
    dict(code="DTSS_1964_CORRECT", name="Correct a program", machine=GE225, source=SRC_MAY64, page="19-20",
         description="Corrections are made at the Teletype, before the next RUN, by three rules [1] pp. 19-20:",
         steps=CORRECT_STEPS, actions=[("PROG_DELETE", "PARTIAL", "One line at a time: its number alone")]),
    dict(code="DTSS_OCT1964_NEW_PROGRAM", name="Write and run a new program", machine=GE235, source=SRC_OCT64,
         page="17-19", description="The session of [2] pp. 17-19 (the answers after the dashes are typed by the user):",
         steps=[("FIRMWARE", "HELLO", fw_command_id(FW_OCT64, "Start a session"), "USER NUMBER--"),
                ("TEXT", "Answer the questions: the user number (999999), the system (BASIC), NEW, the problem name "
                         "(LINEAR).", None, "READY."),
                ("TEXT", "Type the program, each line starting with its line number (at most five digits, no spaces, at "
                         "the very beginning of the line).", None, None),
                ("FIRMWARE", "RUN", fw_command_id(FW_OCT64, "Run"),
                 "A heading with the user number, the problem name, the date and the time; the answers; TIME: 1 SECS.")],
         actions=[]),
    dict(code="DTSS_OCT1964_CORRECT", name="Correct a program", machine=GE235, source=SRC_OCT64, page="21",
         description="The three kinds of correction of [2] p. 21 (changing, inserting and deleting a line):",
         steps=CORRECT_STEPS, actions=[("PROG_DELETE", "PARTIAL", "One line at a time: its number alone")]),
    dict(code="DTSS_OCT1964_CONTINUE_SAVED", name="Go on with a saved program", machine=GE235, source=SRC_OCT64,
         page="20", description="A program saved in one session is taken up again in a later one [2] p. 20:",
         steps=[("FIRMWARE", "SAVE", fw_command_id(FW_OCT64, "Save"), None),
                ("TEXT", "Later, in a new session:", None, None),
                ("FIRMWARE", "HELLO", fw_command_id(FW_OCT64, "Start a session"), "USER NUMBER--"),
                ("TEXT", "Answer OLD to NEW OR OLD, and type the problem name exactly as when it was saved (or type OLD "
                         "at any time).", None, "READY.")],
         actions=[]),
    dict(code="DTSS_GE635_PAPER_TAPE", name="Enter a program from paper tape", machine=GE635, source=SRC_4ED,
         page="81", description="A program punched on paper tape is read by the tape reader of the Teletype [4] p. 81:",
         steps=[("FIRMWARE", "TAPE", fw_command_id(FW_1968, "Paper tape"), None),
                ("KEYS", "Turn on the tape unit: the program is read.", None, None),
                ("FIRMWARE", "KEY", fw_command_id(FW_1968, "Keyboard"), "The control is back to the keyboard.")],
         actions=[]),
]

# =====================================================================
# 2nd EDITION - October 1964 [2]
# =====================================================================
VARIABLE_KINDS_2 = [
    ("LIST", "List", "REAL", 1, "one letter followed by a subscript in parentheses", r"^[A-Z]$", 1, 0, "A(5), B(I+1)",
     "Subscripts from **0**. Up to 1500 elements in all lists and tables [2] pp. 36-38."),
    ("TABLE", "Table", "REAL", 2, "one letter followed by two subscripts in parentheses", r"^[A-Z]$", 1, 0,
     "B(0,0), M(I,J)", "Subscripts from 0 [2] p. 37."),
]
FEATURES_2 = [
    ("FOR_RUNS_ONCE", "No", True,
     "A loop whose start is already past the final value runs zero times; the variable is then left at the first "
     "value minus one step: after `FOR Z = 2 TO -2` Z is 1 [2] p. 30. Checked on DTSS-Win (compiler of February "
     "1965)."),
    ("TAB_ZONE_WIDTH", "15 columns", False, "Five zones of 15 characters on a 75-character line [2] p. 31."),
    ("ARRAY_BASE", "0", True, "Subscripts from 0 to 10 without DIM [2] pp. 36-37. Checked on DTSS-Win (compiler of "
                              "February 1965): `LET A(0) = 1` works."),
    ("FOR_VALUE_AFTER_LOOP", "Value of the last passage", True,
     "The variable keeps the value of the last passage through the loop: 9.25 after `FOR X4 = 6 TO 9.486 STEP 1/4`, "
     "3 after `FOR X = 8 TO 3 STEP -1`; a loop that is not run leaves the first value minus the step [2] p. 30. "
     "%s: 2 after `FOR X = 1 TO 2 STEP .5`, 3 after `FOR I = 1 TO 3` (TESTF1). [3] and [4] do not say." % "Checked on DTSS-Win (compiler of February 1965)"),
    ("FOR_LIMIT_EVALUATED", "Once, at FOR", True,
     "[2] does not say. Checked on DTSS-Win (compiler of February 1965): changing N inside `FOR I = 1 TO N` does not "
     "change the number of passages (TESTF2)."),
    ("FOR_REENTRY", "Opens a nested loop", True,
     "Checked on DTSS-Win (compiler of February 1965): `FOR I = 1 TO 2` with `FOR I = 1 TO 3` inside it is accepted, "
     "with no error; the inner loop shares the variable, so the outer one ends after one passage (TESTF3). The "
     "manuals do not say."),
]
KEYWORDS_2 = [("STOP", None), (";", "Packed output in PRINT.")]

_print1 = find(ENTRIES_1, "PRINT", "STATEMENT")
PRINT_SEP_2 = C(L(","), L(";"))
_for1, _next1 = find(ENTRIES_1, "FOR...TO...STEP", "STATEMENT"), find(ENTRIES_1, "NEXT", "STATEMENT")
ENTRIES_2 = [
    redo(_for1, "The loop variable can be any unsubscripted variable (FOR X1).",
         forms=[F(S(K("FOR"), P("var", "LOOP_VAR"), K("="), P("start"), K("TO"), P("limit"), O(S(K("STEP"), P("incr")))),
                  {"var": dict(descr="Loop control variable."),
                   "start": dict(descr="Initial value."),
                   "limit": dict(descr="Final value."),
                   "incr": dict(descr="Increment; defaults to 1 if STEP is omitted.")},
                  [("FLOW_FOR", "FULL", None)], orig="FOR <unsubscripted variable> = <expression> TO <expression> "
                                                     "STEP <expression>")],
         notes="If the first value is already past the final one the body is skipped: after `50 FOR Z = 2 TO -2` "
               "Z is 1, the first value minus the step [2] p. 30. At most 26 FOR in a program [2] p. 55.",
         page="29-30, 56", src=None),
    redo(_next1, "Any unsubscripted variable.",
         forms=[F(S(K("NEXT"), P("v", "LOOP_VAR")), {"v": dict(descr="The variable of the FOR: X, X1.")},
                  [("FLOW_NEXT", "FULL", None)], orig="NEXT <unsubscripted variable>")], page="29, 56", src=None),
    redo(find(ENTRIES_1, "DATA", "STATEMENT"), "Up to 300 numbers.",
         notes="Never executed: it can be anywhere. Up to 300 numbers in all [2] p. 55.", page="27, 56", src=None),
    # STOP: a statement from the 2nd edition. The STOP typed at the Teletype is a command of the time-sharing
    # system (firmware of the machine), not this entry (decision of the editor, 2026-11-29).
    E("STOP", "STATEMENT", "Stops the program.", [
        F(S(K("STOP")), {}, [("FLOW_STOP", "FULL", None)], orig="STOP")],
      notes="It can replace a GO TO the END line where a program has several ends [2] p. 45. The command STOP typed "
            "at the Teletype, which stops whatever is going on, belongs to the time-sharing system (see the firmware "
            "of the machine). It has no parameter and cannot fail: DTSS-Win (compiler of February 1965) stops silently, "
            "as line 1, in the middle of the program and as the only statement before END (tests T359, T360, T362, INFERRED); inside a subroutine it ends the run at once, with no "
            "message (T568: only the 1 before the STOP is printed).", page="45"),
    redo(_print1, "The semicolon packs the output: the next item starts at the next multiple of three characters.",
         forms=[F(S(K("PRINT"), O(S(PRINT_ITEM_1, R(S(PRINT_SEP_2, PRINT_ITEM_1), min=0), O(PRINT_SEP_2)))),
                  {"item": dict(descr=PRINT_ITEM_DESCR)},
                  [("IO_PRINT", "FULL", None)], orig="PRINT", title="Items",
                  descr="',' moves to the next zone of 15 characters (after the fifth, to the next line); ';' moves "
                        "to the next multiple of three characters, at least six per number. A PRINT ending with a "
                        "comma or semicolon does not end the line; PRINT alone skips a line."),
                print_label_form()],
         notes="Numbers: up to six significant digits, integers in full up to nine digits, no trailing zeros, "
               "numbers below 0.1 as `X.XXXXXE-Y` unless they fit in six decimal places; integers without a "
               "decimal point [2] pp. 31-35. On DTSS-Win (compiler of February 1965) the exponent is printed after a "
               "space (`5.82077 E-9`, `1.71799 E 8`), and a value that rounds to an integer without being one keeps "
               "the point (`1.`, `-45.`). The object of that compiler prints an integer in full up to 2^30 - 1 = 1073741823 "
               "(ten digits, not nine) and rounds every other number to six significant digits (INFERRED from the "
               "emulator of the GE-235, 2026-12-01). Tested on DTSS-Win on 2026-12-01 (OBSERVED, tests T001-T267): 999999999 prints; "
               "a constant of ten digits or more typed in the program (1000000000, 1073741823, 123456789012) does not run, it loops on `OVERFLOW IN 0`, "
               "so the 2^30 - 1 limit holds only for computed values; `PRINT 1E6` gives 1000000, `PRINT 1E-7` gives `1.00000 E-7`; "
               "the values of RND below 0.1 print in E form (`4.12519 E-2`, `5.02632 E-2`), so a number below 0.1 is not printed in plain form here.",
         page="31-35", src=None),
]
ENTRY_ERRORS_2 = {}
CHECKED = "Checked on DTSS-Win (compiler of February 1965)"
EXAMPLES_2 = {
    "FOR...TO...STEP": [X("A loop run zero times", "10 FOR Z = 2 TO -2\n20 NEXT Z\n30 PRINT Z\n40 END", "1",
                          "Z is the first value minus the step [2] p. 30. Checked on DTSS-Win (compiler of February "
                          "1965).", verified=True)],

    "STOP": [X("Two ends", '10 READ X\n20 IF X < 0 THEN 50\n30 PRINT SQR(X)\n40 STOP\n50 PRINT "NEGATIVE"\n'
                           '60 DATA 16\n99 END', "4")],
    "PRINT": [X("Zones and packed output", "10 PRINT 1, 2, 3\n20 PRINT 1; 2; 3\n30 END",
                " 1             2             3\n 1    2    3", "Comma: zones of 15; semicolon: multiples of 3.")],
}
EXAMPLES_2["FOR...TO...STEP"].append(X("Loop variable with a digit", "10 FOR X1 = 1 TO 2\n20 PRINT X1\n30 NEXT X1\n40 END",
                                        "1\n2", "Checked on DTSS-Win (compiler of February 1965).", verified=True))
EXAMPLES_2["FOR...TO...STEP"].extend([
    X("Value after the loop", "10 FOR X = 1 TO 2 STEP .5\n20 PRINT X\n30 NEXT X\n40 PRINT \"AFTER\", X\n"
      "50 FOR I = 1 TO 3\n60 NEXT I\n70 PRINT \"AFTER\", I\n80 END",
      " 1\n 1.5\n 2\nAFTER           2\nAFTER           3",
      "The variable keeps the value of the last passage [2] p. 30. %s (TESTF1)." % CHECKED, verified=True),
    X("Limit computed once", "10 LET N = 3\n20 FOR I = 1 TO N\n30 LET N = 10\n40 PRINT I;\n50 NEXT I\n60 END",
      " 1     2     3", "Changing N inside the loop changes nothing. %s (TESTF2)." % CHECKED, verified=True),
    X("A FOR inside a FOR on the same variable", "10 FOR I = 1 TO 2\n20 FOR I = 1 TO 3\n30 PRINT I;\n40 NEXT I\n"
      "50 NEXT I\n60 END", " 1     2     3",
      "No error: the inner loop takes the variable to 3, so the outer loop ends after one passage. %s (TESTF3)."
      % CHECKED, verified=True),
])
EXAMPLES_2["FOR...TO...STEP"].extend([
    X("Thirteen nested loops", "10 FOR A = 1 TO 1\n20 FOR B = 1 TO 1\n30 FOR C = 1 TO 1\n40 FOR D = 1 TO 1\n50 FOR E = 1 TO 1\n60 FOR F = 1 TO 1\n70 FOR G = 1 TO 1\n80 FOR H = 1 TO 1\n90 FOR I = 1 TO 1\n100 FOR J = 1 TO 1\n110 FOR K = 1 TO 1\n120 FOR L = 1 TO 1\n130 FOR M = 1 TO 1\n150 PRINT \"INSIDE\"\n170 NEXT M\n180 NEXT L\n190 NEXT K\n200 NEXT J\n210 NEXT I\n220 NEXT H\n230 NEXT G\n240 NEXT F\n250 NEXT E\n260 NEXT D\n270 NEXT C\n280 NEXT B\n290 NEXT A\n300 END", "INSIDE",
      "13 loops open at once are accepted. %s (TESTF7)." % CHECKED, verified=True),
    X("Fourteen nested loops", "10 FOR A = 1 TO 1\n20 FOR B = 1 TO 1\n30 FOR C = 1 TO 1\n40 FOR D = 1 TO 1\n50 FOR E = 1 TO 1\n60 FOR F = 1 TO 1\n70 FOR G = 1 TO 1\n80 FOR H = 1 TO 1\n90 FOR I = 1 TO 1\n100 FOR J = 1 TO 1\n110 FOR K = 1 TO 1\n120 FOR L = 1 TO 1\n130 FOR M = 1 TO 1\n140 FOR N = 1 TO 1\n150 PRINT \"INSIDE\"\n160 NEXT N\n170 NEXT M\n180 NEXT L\n190 NEXT K\n200 NEXT J\n210 NEXT I\n220 NEXT H\n230 NEXT G\n240 NEXT F\n250 NEXT E\n260 NEXT D\n270 NEXT C\n280 NEXT B\n290 NEXT A\n300 END",
      "TOO  MANY  LOOPS     IN 140\nNOT MATCHED WITH FOR IN 160",
      "The 14th open loop is refused while compiling (the table of open loops holds 13), and the NEXT of the refused "
      "loop then fails too; the program does not run. %s (TESTF6)." % CHECKED, verified=True),
])
EXAMPLES_2["PRINT"].append(X("Element 0 of a list", "10 DIM A(5)\n20 LET A(0) = 1\n30 PRINT A(0)\n40 END", "1",
                             "Subscripts start at 0 from the 2nd edition. Checked on DTSS-Win (compiler of February "
                             "1965).", verified=True))
REFERENCES_2 = [("STOP", "END", "SEE_ALSO")]
OPEN_QUESTIONS_2 = []
TABLES_2 = [
    ("CHARACTER_CODES", "COMPLETE", "As in the 1st edition."),
    ("KEYBOARD_CODES", "COMPLETE", "The same Teletype keyboard as the 1st edition: no rows of its own. No statement "
                                   "reads single keys."),
    ("ERRORS", "COMPLETE", "Appendix A of [2] pp. 53-54 (22 messages, found while compiling: the program does not "
                           "run, checked on DTSS-Win with `ILLEGAL FORMULA IN 20`); printed with the line number: `INCORRECT FORMAT IN 5` [2] p. 24. The compiler of "
                           "February 1965 (DTSS-Win) also has run-time messages that do **not** stop the program: "
                           "`SQUARE ROOT OF NEGATIVE NUMBER IN 20` is printed and the run goes on. The compiler of February 1965 prints at most 10 compile-time messages per run: the routine error counts them and stops the list at 10 (BA-2, label error; checked on DTSS-Win, log of 2026-11-29: two lines with ILLEGAL INSTRUCTION gave 2 messages and 8 ILLEGAL NUMBER, 10 in all; the number of the line in the repeated messages is the start of the text after the last line, not a line of the program). Checked on DTSS-Win with the test suite of 2026-11-30 (tests/dartmouth/CHECKLIST.md): `UNDEFINED NUMBER 99` prints the missing "
                           "number, with no `IN line`; NO DATA and FOR WITHOUT NEXT print no line number; a RETURN before any GOSUB prints "
                           "`RETURN BEFORE GOSUB IN 10`; `GO TO A` and `GOSUB A` give ILLEGAL NUMBER IN 10; `NEXT 5` gives ILLEGAL VARIABLE; "
                           "`DIM 5(3)` gives INCORRECT FORMAT; INPUT with no list gives ILLEGAL VARIABLE; `PRINT 1 2` prints 12 (the blank is deleted); "
                           "a line after END gives no END IS NOT LAST; `EXP(1000)` prints 0 with no message; 21 DATA lines of ten numbers give NO END "
                           "INSTRUCTION; DIM up to 2000 elements gives no message, DIM 5000 gives DIMENSION TOO LARGE and \"CUT PROGRAM OR DIMS.\"; 230 "
                           "PRINT labels give no TOO MANY LABELS; RESTORE and MAT give ILLEGAL INSTRUCTION; SGN is not a function (the program "
                           "prints square roots); INT truncates. So the examples of the 3rd edition that use these cannot run on this compiler. "
                           "Read in the listing [7] and in the object code run by DTSS-Win (file BASICCOMPILER.TRU, 2026-12-01; not verified by a test unless stated): "
                           "the object contains all the message texts of the listing as fields of 20 characters; a statement is recognised from its first letter through "
                           "the q-jump table (BA-1) and then only the letters that tell it apart are compared (DATA, DEF, DIM, FOR, GO TO, IF, INPUT, LET, NEXT, PRINT, READ, REM, STOP in full; "
                           "END, RETURN and the B of GOSUB are not followed beyond their first letters, so ENDXYZ, RETXYZ and GOSUX may be accepted); "
                           "limits found in the object code and the listing (INFERRED, 2026-12-01, disassembly in tools/gecos/; the code from 20000 octal is word for word the listing): "
                           "GOSUB: 162 words of stack (`rst` to `exl`, one word per level, `push` tests K = -162 with bxh; no test for a subroutine already active, so recursion runs); "
                           "on DTSS-Win 161 nested GOSUB were accepted and the 162nd gave the error (TESTED; word 0 of the stack holds the address of the RETURN BEFORE GOSUB routine, see CONTROL_STRUCTURES_3); "
                           "FOR: 13 open loops (compile time, table n of 42 words, 3 per loop, bxh 39), the 14th FOR gives TOO MANY LOOPS (agrees with TESTF6/TESTF7); at run time 26 slots "
                           "(irn grows by 4 for each FOR, refused above 100), so the 27th FOR statement is refused; numbered lines 240 (table f of 480 words, 2 per line; the comment of BA-1 says 241, not measured); "
                           "DATA: at most 40 records (bxh 40 on dpnt), each of 128 numbers of 2 words, so 5120 numbers (NOT CONFIRMED, and not the limit in values: a later reading of the object by the disassembler chat gives 20 buffers of 64 values = 1280 values, TOO MUCH DATA with 1281, INFERRED; the 65th value fills the first buffer and causes the first call of the executive for the disk, which is where DTSS-Win stops at 64; NOT CONFIRMED: on DTSS-Win 64 values run and from 65 the answer is NO END INSTRUCTION, see the paragraph Final tests of 2026-12-01 below); a constant has at most 16 characters (ILLEGAL CONSTANT); "
                           "DIM: each element takes 2 words and the arrays grow down from 8188 (vinit, octal 17774) until they meet the end of the program (ploc, at least 4052), so the limit is "
                           "about (8190 - ploc) / 2 elements, at most about 2060 elements (4000 would be words, not elements); DTSS-Win (tests T244-T290, 2026-12-06): a short program accepts up to 2063 elements and refuses from 2064 (also 2500, 3000, 3500, 4000 and 5000), a program with 40 more lines of PRINT 1 accepts up to 1946, so the formula agrees; DTSS-Win (tests T308-T338 and T472-T495, 2026-12-18): the refused size falls by 3 elements for each extra line of PRINT 1 (up to A(2033) with 10 extra lines, A(1823) with 80, A(1583) with 160); a table is accepted up to (rows+1)(columns+1) = 2064 elements (A(42,47) runs, A(34,58) and A(43,46) are refused); the refusal prints CUT PROGRAM OR DIMS. alone up to 2068 and DIMENSION TOO LARGE IN 10 before it from 2069; A(30,60) runs, A(44,45) and A(40,50) are refused; the limits of each "
                           "single dimension are a separate matter, not studied. Each statement tests only the letters it needs (END = E, N, D) and the rest of the word is not read. "
                           "Run-time behaviour obtained by running the routines of the object on an emulator of the GE-235 and its floating-point unit (INFERRED, 2026-12-01; tools/gecos/emu235.py, "
                           "which agrees with what DTSS-Win shows: RND 75 then 20, 5.82077 E-9, 1.71799 E 8, TAN(.785398) = 1., -44.9999997 = -45., EXP(1000) = 0, INT(-7.8) = -7): "
                           "RND is x = (33 * x + 604042784) mod 2^30 with the value x / 2^30 in [0,1), period 2^25, and the seed of the object (the listing would give another one): "
                           "INT(100*RND(1))+1 gives 75, 20, 5, 93, 6, 23, 87, 7, 59, 94 and the first values are .746478 .196324 4.12519 E-2 .92387 5.02632 E-2 (as printed by DTSS-Win). "
                           "Printing: an integer below 2^30 prints with all its digits and no point; any other number is rounded to 6 significant digits, plain form from 0.1 to 10^6 "
                           "(DTSS-Win prints values below 0.1 in E form, e.g. 4.12519 E-2) without trailing zeros, otherwise the E form `d.ddddd E sn` (1.00000 E 6, 9.99999 E-2, 5.82077 E-9); a non-integer that "
                           "rounds to an integer keeps the point (1., -45., 123457.); 999999.5 prints 1.00000 E 6; the zones of PRINT are 15 characters wide, 5 per line. "
                           "Functions: SQR and LOG of a negative number print their message and go on with the absolute value; LOG(0) gives its message and a very large negative number (DTSS-Win: -5.78960 E 76); INT truncates toward zero; there is no SGN (SGN(-3), SGN(0) and SGN(5) print the message of SQR and 1.73205, 0 and 2.23607: the compiler reads SGN as SQR, tests T011 and T404); "
                           "0^0 = 1, 0^(-1) gives its message and a very large number (DTSS-Win: 5.78960 E 76), (-2)^3 = -8, (-2)^.5 gives its message and continues with 2^.5; 1/0 leaves the dividend in the accumulator "
                           "(DTSS-Win prints 1 with no message; the trap that would print DIVISION BY ZERO seems not active there); underflow gives 0 with no message (1E-38 squared prints 0 although 1E-76 is above 4.3E-78: not understood, test T352); OVERFLOW: see the final tests. "
                           "DIM: the first bound is packed as (rows+1)*512 + (columns+1), so a bound above 511 does not fit; a repeated DIM is not checked (new allocation, the old one is lost). "
                           "Map of the messages (INFERRED, listing + object, emulator): run time (routine rmess, flag Q: below 0 ends the run, above 0 goes on, 0 prints no IN): "
                           "OUT OF DATA (ends), SQUARE ROOT OF NEGATIVE NUMBER, LOG OF NEGATIVE NUMBER and LOG OF ZERO (go on), PROGRAM OVER TIME LIMIT (64 seconds, TEACH, ends), "
                           "RETURN BEFORE GOSUB (ends), SUBSCRIPT ERROR (the subscript is truncated, 0 is allowed, negative or above the declared limit is an error, ends), "
                           "DIVISION BY ZERO, OVERFLOW and UNDERFLOW (trap, go on; not shown by DTSS-Win), ZERO TO A NEGATIVE POWER and ABSOLUTE VALUE RAISED TO POWER (go on), "
                           "GOSUBS NESTED TOO DEEPLY (ends), INPUT DATA NOT IN CORRECT FORMAT (no IN, the statement starts again; NOT seen on DTSS-Win: an answer with letters, ABC, is read as a number and prints 1.12271 E-5 with no message, so another kind of wrong answer is needed to trigger it). Compile time (printed with IN nnn, at most 10, "
                           "the run does not start if there is one): ILLEGAL INSTRUCTION (a word not in the q table), ILLEGAL CONSTANT (DATA), ILLEGAL NUMBER (line numbers), ILLEGAL VARIABLE, "
                           "DIMENSION TOO LARGE, INCORRECT FORMAT (LET), ILLEGAL RELATION (IF), ILLEGAL FORMULA, TOO MANY LOOPS, NOT MATCHED WITH FOR, END IS NOT LAST, NO END INSTRUCTION "
                           "(printed at the end of the message, EOM), UNDEFINED NUMBER, UNDEFINED FUNCTION; without IN and ending the run: NO DATA, FOR WITHOUT NEXT, PROGRAM TOO LONG "
                           "(DTSS-Win: 240 lines with one constant, 75 lines with different constants), TOO MUCH DATA, CUT PROGRAM OR DIMS (when the program meets the variables). "
                           "Seen on DTSS-Win and explained by the code: the limit of 10 messages (counter er, cab ten); the carriage return at the start of the message (err20 and rmess write "
                           "it into the first word of the buffer); no END gives ILLEGAL NUMBER again and again because DTSS-Win does not send the end-of-message code (-45) that the object waits for; "
                           "no IN for the messages that end the run; lower case letters: table s2 has no entry for them, blanks and tabs are deleted (-48), the quote is copied (-12), "
                           "so the deletion of lower case letters seen on DTSS-Win comes from the front end of the simulator (INFERRED). Differences between the object and the listing "
                           "that change the behaviour: BA-3 line 400 stores the blank in the output buffer (exo) and not in exc, `bxh exl-rst,1` has K = -162, one more pair in table mstab; "
                           "every other routine and constant of the zone 1400-3667 behaves as in the listing. "
                           "Limits behind them, appendix B p. 55: about two feet of "
                           "Teletype paper of program, 175 constants and printed labels, 300 data numbers, printed "
                           "labels slightly under 600 characters in all, 26 FOR, 80 GO TO and IF-THEN, 1500 list "
                           "and table elements. Messages about the whole program or line, not tied to one statement: "
                           "ILLEGAL INSTRUCTION (checked on DTSS-Win: a statement typed in lower case), ILLEGAL LINE "
                           "NUMBER, PROGRAM TOO LONG. "
                           "Final tests of 2026-12-01 (OBSERVED on DTSS-Win, tests T001-T267: 83 PASS, 2 FAIL, 8 NOT TESTABLE, 174 OBSERVED; not verified by the user): "
                           "PROGRAM TOO LONG at the 240th PRINT of the same constant (the table-f reading, 240 lines, holds; the reading with 81 lines and 150 constants does not) "
                           "and at the 76th line with different constants; DATA: 64 values run, 65 or more give NO END INSTRUCTION (cause not understood; the 5120 inferred from the object is wrong "
                           "or is not the limit reached first); TOO MANY LOOPS at the 14th nested FOR and at the 27th FOR in sequence (as inferred); GOSUB: the counter test prints 1 to 162 and then the error, "
                           "so 161 nested GOSUB succeeded and the 162nd failed, as inferred (162 is the main level plus 161); DIM 2000 runs, from 2500 DIMENSION TOO LARGE "
                           "and CUT PROGRAM OR DIMS; TOO MANY LABELS at about 175 labels in PRINT; 0^-1 gives ZERO TO A NEGATIVE POWER and 5.78960 E 76, LOG(0) gives LOG OF ZERO and -5.78960 E 76 "
                           "(the largest number of the machine, not infinity); EXP(88) = 1.65164 E 38, EXP(89) = 4.48961 E 38, EXP(-90) = 8.19401 E-40; "
                           "LET X=1.2.3 gives no ILLEGAL CONSTANT, it loops on OVERFLOW IN 0 (96 times); a program without END gives ten ILLEGAL NUMBER; "
                           "with more than 64 DATA values only NO END INSTRUCTION is printed, even if other lines have errors (the compile messages, at most 10, are collected and printed after END; what DTSS-Win does with that call is unknown); a program without END prints ten ILLEGAL NUMBER whose number after IN is the line number of the text without its first character (75 PRINT 7 gives 5, 10 PRINT gives 0), mechanism unknown (INFERRED, emulator comparison of 2026-12-01); under TEST a loop ends with PROGRAM OVER TIME LIMIT. TEST ABORTED IN 10 after 1 MINS. 4 SECS. (64 s), and a correct library program prints CONGRATULATIONS. YOUR PROGRAM WORKS."),
    ("OPERATOR_PRECEDENCE", "COMPLETE", "As in the 1st edition [2] p. 10."),
    ("VARIABLE_LAYOUT", "PARTIAL", "From the compiler listing of February 1965 [7] (BA-1 pp. 0-1, 17-18, 45; "
     "INFERRED): every number takes 2 words (floating point); variables are allocated downward from 17774 octal; a "
     "list without DIM takes 11 elements (22 words), a table 11 by 11 (242 words), subscripts from 0; the dimension "
     "table dimx holds, for each array letter, the location of the first element and the numbers of columns and rows. "
     "A number is two 20-bit words in the floating-point format of the GE-235: the exponent in the 9 high bits of the "
     "first word (bits 19-11, signed: -256 to 255; the mask mexp is 3774000 octal, BA-3 line 1045), the mantissa in the "
     "other 11 bits of the first word and the whole second word (31 bits with its sign; numbers are kept normalized); "
     "from the routines intchk (BA-2 lines 1470-1500: a negative exponent means not an integer, an exponent over 30 "
     "too) and con (BA-1 line 2219). The rows are not entered: the size of the fields of variable_layout_field is "
     "in bytes, and the GE-235 has 20-bit words. Pointers: see memory_pointer."),
    ("PROGRAM_LAYOUT", "PARTIAL", "From the compiler listing of February 1965 [7] (BA-1 pp. 0-7; INFERRED): the source "
     "is kept as text, three 6-bit characters of the GE-235 per word, each line ending with a carriage return; at "
     "most 240 lines and five-digit line numbers. The compiler deletes the blanks, translates the characters through "
     "its table s2 and compiles each line into object code that starts with 3 words (SPB, the binary line number, "
     "STX) followed by the code of the statement. The fields of a line are not entered as rows. The table s2 (BA-3 lines "
     "1284-1360) gives the internal 6-bit codes: digits 0-9, letters A-I 17-25, J-R 33-41, S-Z 50-57; the blank and "
     "the tab are deleted (outside quotes, which are copied exactly), carriage return ends the line and starts the "
     "compilation, the round brackets become 61 and 62, the codes of the square brackets; question mark, bell, line "
     "feed and fill are marked -63 and deleted from the line (bell and line feed \"never input\"); checked on the "
     "scan, where positions 18 and 44 are B and * (the transcription has \"a\" and \"+\")."),
    ("MUSICAL_NOTES", "NOT_APPLICABLE", "No sound."),
    ("CONTROL_STRUCTURES", "PARTIAL", 'FOR from the compiler listing of February 1965 [7]: a slot of 4 words for each FOR statement, 13 loops open at once at most (tested on DTSS-Win). GOSUB and DEF FN as in the 1st edition.'),
]

# =====================================================================
# 3rd EDITION - 1966: GE manual of January 1967 [3] and Wikipedia [5]
# =====================================================================
DATA_TYPES_3 = []
PARAMETER_KINDS_3 = [
    ("MATRIX_NAME", "Matrix name", "ARRAY_NAME", None, None, "A list (vector) or table (matrix): one letter."),
]
FEATURES_3 = [
    ("INTEGER_CONVERSION", "Not stated", False,
     "INT now gives the largest integer not greater than the argument (floor) [3] p. 25."),
    ("FOR_LIMIT_EVALUATED", "Once, at FOR", True,
     "The formulas \"are evaluated once and for all upon entering the FOR statement\" [3] p. 21; the same in [4] p. 37."
     " Also checked on DTSS-Win (TESTF2)."),
    ("GOSUB_NESTING", "Yes", True, "A subroutine may call another [3] p. 28, [4] p. 49. Checked on DTSS-Win (compiler "
                                   "of February 1965)."),
    ("GOSUB_RECURSION", "No", False,
     "A GOSUB inside a subroutine must not call a subroutine already entered: \"Recursion is not allowed!\" [3] p. 28 "
     "(read by the editor on the scan). [4] does not address it. The compiler of February 1965 (DTSS-Win) runs a "
     "recursive subroutine correctly all the same (TESTF4: 3 2 1 DONE): the manual forbids what the compiler "
     "happens to do."),
]
ERRORS_3 = [
    ("OUT_OF_DATA", "OUT OF DATA", "READ finds no data left: the program stops [3] p. 36.", None),
    ("RETURN_BEFORE_GOSUB", "RETURN BEFORE GOSUB", "RETURN with no GOSUB to go back to [3] p. 36.", None),
    ("ILLEGAL_RETURN", None, None, "REMOVE"),
    ("TOO_MANY_LABELS", None, None, "REMOVE"),
    ("GOSUB_TOO_DEEP", "GOSUB NESTED TOO DEEPLY", "Too many GOSUB without RETURN [3] p. 36. DTSS-Win (compiler of "
                                                  "February 1965) prints `GOSUBS NESTED TOO DEEPLY IN 120` after 161 "
                                                  "levels.", None),
    ("DIVISION_BY_ZERO", "DIVISION BY ZERO", "The program goes on with the largest number as the result [3] p. 36.",
     None),
    ("DIMENSION_ERROR", "DIMENSION ERROR", "Dimensions of the matrices of a MAT statement that do not agree [3] p. 36.",
     None),
    ("NEARLY_SINGULAR", "NEARLY SINGULAR MATRIX", "MAT INV of a matrix that has (almost) no inverse [3] p. 37.", None),
    ("ZERO_NEGATIVE_POWER", "ZERO TO A NEGATIVE POWER", "[3] p. 37.", None),
    ("ABS_RAISED_TO_POWER", "ABSOLUTE VALUE RAISED TO POWER", "A negative base with a non-integer exponent: the "
                                                             "absolute value is used and the program goes on [3] p. 37.",
     None),
    ("OVERFLOW", "OVERFLOW", "A result of about 5.78960E76 or more [3] p. 37. DTSS-Win (compiler of February 1965, OBSERVED, 2026-12-18) prints no message and the value printed is not the result: 1E38 squared is 1.00000 E 76 and ten times that prints 0, 2^255 and 2^256 print 0, `1E40*1E40` prints 0, `5E76+5E76` and `5E76-(-5E76)` print 5.00000 E 76 (the first operand), `1E40/1E-40` prints 1.00000 E 40 (the dividend) (tests T351, T353, T569-T572). The user judges it most likely an inexactness of the simulator DTSS-Win (2026-12-18), so the rule of the manual stands: the message OVERFLOW; the emulator of the object gives other values (T351: 7.45834 E-78).", None),
    ("UNDERFLOW", "UNDERFLOW", "A result smaller than about 4.31809E-78: it becomes 0 [3] p. 37.", None),
    ("EXP_TOO_LARGE", "EXP TOO LARGE", "[3] p. 37.", None),
    ("LOG_NEGATIVE", "LOG OF NEGATIVE NUMBER", "The logarithm of the absolute value is used [3] p. 37.", None),
    ("LOG_ZERO", "LOG OF ZERO", "[3] p. 37.", None),
    ("SQR_NEGATIVE", "SQUARE ROOT OF A NEGATIVE NUMBER", "The root of the absolute value is used [3] p. 37.", None),
]
ERROR_RULES_3 = [
    ("OPERATOR_CLASS", "ARITHMETIC", "OVERFLOW", "The result is too large. The compiler of February 1965 (DTSS-Win) prints no message and a wrong value, probably an inexactness of the simulator: see the error OVERFLOW.", True),
    ("OPERATOR_CLASS", "ARITHMETIC", "UNDERFLOW", "The result is too small: it becomes 0.", True),
]
KEYWORDS_3 = [("INPUT", None), ("RESTORE", None), ("SGN", None), ("MAT", "Starts every matrix statement."),
              ("ZER", None), ("CON", None), ("IDN", None), ("TRN", None), ("INV", None)]

MAT_NOTE_3 = ("The matrices must have a DIM. Their subscript 0 can be used [5]. Eleven MAT statements in [3] "
              "pp. 31-34 (from Card BASIC of the 2nd edition). According to Kurtz [9], in the 3rd edition MAT "
              "counts from row and column 0, so `CON(3,4)` is 4 × 5; `MAT A = B` is not allowed (write "
              "`MAT A = (1)*B`); in MAT PRINT the semicolon packs and the comma uses the zones.")
MAT_FORMS_3 = [
    F(S(K("MAT"), P("c", "MATRIX_NAME"), K("="), P("a", "MATRIX_NAME"), K("+"), P("b", "MATRIX_NAME")), {},
      [("MAT_ADD", "FULL", None)], orig="MAT C = A + B", title="Sum"),
    F(S(K("MAT"), P("c", "MATRIX_NAME"), K("="), P("a", "MATRIX_NAME"), K("-"), P("b", "MATRIX_NAME")), {},
      [("MAT_SUB", "FULL", None)], orig="MAT C = A - B", title="Difference"),
    F(S(K("MAT"), P("c", "MATRIX_NAME"), K("="), P("a", "MATRIX_NAME"), K("*"), P("b", "MATRIX_NAME")), {},
      [("MAT_MUL", "FULL", None)], orig="MAT C = A * B", title="Product"),
    F(S(K("MAT"), P("c", "MATRIX_NAME"), K("="), L("("), P("k", att=True), L(")", att=True), K("*"),
        P("a", "MATRIX_NAME")), {"k": dict(descr="Any formula, in parentheses.")},
      [("MAT_SCALAR", "FULL", None)], orig="MAT C = (K) * A", title="Multiple"),
    F(S(K("MAT"), P("c", "MATRIX_NAME"), K("="), K("ZER"), O(S(L("(", att=True), P("m", att=True),
                                                                 O(S(L(",", att=True), P("n", att=True)), att=True),
                                                                 L(")", att=True)), att=True)),
      {"m": dict(descr="Rows (a formula)."), "n": dict(descr="Columns (a formula).")},
      [("MAT_ZERO", "FULL", None)], orig="MAT C = ZER(M,N)", title="Zero matrix"),
    F(S(K("MAT"), P("c", "MATRIX_NAME"), K("="), K("CON"), O(S(L("(", att=True), P("m", att=True),
                                                                 O(S(L(",", att=True), P("n", att=True)), att=True),
                                                                 L(")", att=True)), att=True)),
      {"m": dict(descr="Rows (a formula)."), "n": dict(descr="Columns (a formula).")},
      [("MAT_ONES", "FULL", None)], orig="MAT C = CON(M,N)", title="Ones"),
    F(S(K("MAT"), P("c", "MATRIX_NAME"), K("="), K("IDN"), O(S(L("(", att=True), P("n", att=True), L(")", att=True)), att=True)),
      {"n": dict(descr="Order of the square matrix.")},
      [("MAT_IDENTITY", "FULL", None)], orig="MAT C = IDN(N)", title="Identity"),
    F(S(K("MAT"), P("c", "MATRIX_NAME"), K("="), K("TRN"), L("(", att=True), P("a", "MATRIX_NAME", att=True),
        L(")", att=True)), {}, [("MAT_TRANSPOSE", "FULL", None)], orig="MAT C = TRN(A)", title="Transpose"),
    F(S(K("MAT"), P("c", "MATRIX_NAME"), K("="), K("INV"), L("(", att=True), P("a", "MATRIX_NAME", att=True),
        L(")", att=True)), {}, [("MAT_INVERSE", "FULL", None)], orig="MAT C = INV(A)", title="Inverse"),
]

_minus1 = find(ENTRIES_1, "-", "OPERATOR")
ENTRIES_3 = [
    E("INPUT", "STATEMENT", "Types a question mark and waits for values typed at the Teletype.", [
        F(S(K("INPUT"), R(P("variable", "ANY_VAR"), sep=",")),
          {"variable": dict(descr="Variables or elements, separated by commas; the values are typed the same way.")},
          [("IO_INPUT", "FULL", None)], orig="INPUT X, Y")],
      notes="New in the 3rd edition [5]: for the first time a program can ask for data while it runs. The listings "
            "of February 1965 [7] already have it. DTSS-Win (compiler of February 1965) answers a value it cannot read "
            "with `INPUT DATA NOT IN CORRECT FORMAT. RETYPE IT.` and a new question mark (seen in LIB/GUESS).",
      page="29-30"),
    E("RESTORE", "STATEMENT", "Starts the data list again: the next READ takes the first number.", [
        F(S(K("RESTORE")), {}, [("DATA_RESTORE", "FULL", None)], orig="RESTORE")], page="30"),
    E("SGN", "FUNCTION", "Sign of the argument: 1, 0 or -1.", [
        F(fn("SGN"), {"x": FN_ARG}, [("MATH_SGN", "FULL", None)], orig="SGN(X)", ret=("REAL", -1, 1))],
      notes="Added in the 3rd edition according to source [5]; the GE manual [3] does not list it.", src=SRC_WIKI),
    E("MAT READ", "STATEMENT", "Reads matrices from the data list, row by row.", [
        F(S(K("MAT"), K("READ"), R(P("matrix", "MATRIX_NAME"), sep=",")),
          {"matrix": dict(descr="Matrices with a DIM.")}, [("MAT_READ", "FULL", None)], orig="MAT READ A, B")],
      notes=MAT_NOTE_3, page="31"),
    E("MAT PRINT", "STATEMENT", "Prints matrices, one row per line; a list is printed as a column.", [
        F(S(K("MAT"), K("PRINT"), P("matrix", "MATRIX_NAME"), R(S(C(L(","), L(";")), P("matrix", "MATRIX_NAME")), min=0),
            O(C(L(","), L(";")))),
          {"matrix": dict(descr="Matrices; after ';' a matrix is printed packed.")},
          [("MAT_PRINT", "FULL", None)], orig="MAT PRINT A")],
      notes=MAT_NOTE_3, page="31"),
    E("MAT", "STATEMENT", "Matrix arithmetic: sum, difference, product, multiple, zero, ones, identity, transpose, "
                          "inverse.", MAT_FORMS_3,
      notes=MAT_NOTE_3 + " One operation per statement. Dimensions can be given in parentheses after ZER, CON and IDN.",
      page="32-34"),
    redo(find(ENTRIES_1, "INT", "FUNCTION"), "Floor instead of truncation: INT(-2.35) = -3.",
         descr="Largest integer not greater than the argument.",
         forms=[F(fn("INT"), {"x": FN_ARG}, [("MATH_INT", "FULL", None)], orig="INT(X)", ret=("REAL", None, None))],
         notes="`INT(-2.35)` = -3 [3] p. 25; rounding can now be written `INT(X+.5)` for every X.", page="25",
         src=None),
    redo(_minus1, "The change of sign comes after the power: -X↑2 = -(X↑2).",
         forms=[F(S(K("-"), P("a", att=True)), {}, [("OP_NEG", "FULL", None)], prec=2, op="ARITHMETIC",
                  title="Change of sign", ret=("REAL", None, None)),
                F(binary("-"), {}, [("OP_SUB", "FULL", None)], prec=2, assoc=LEFT, op="ARITHMETIC", title="Subtraction",
                  ret=("REAL", None, None))],
         notes="A leading minus is now applied after the power: `-X↑2` is `-(X↑2)`. [5]", page=None,
         src=SRC_WIKI),
    redo(find(ENTRIES_1, "↑", "OPERATOR"), "A negative base with an integer exponent gives the right result.",
         descr="Raise to a power.",
         forms=[F(binary("↑"), {"a": dict(descr="Base: negative only with an integer exponent; otherwise its absolute "
                                                "value is used, with a message.")},
                  [("OP_POWER", "FULL", None)], orig="X↑2", prec=4, assoc=LEFT, op="ARITHMETIC", ret=("REAL", None, None))],
         notes="`(-3)↑3` = -27 [3] p. 37. `A↑B↑C` is `(A↑B)↑C`.", page="37", src=None),
    redo(find(ENTRIES_1, "/", "OPERATOR"), "Division by zero gives a message and the largest number.",
         notes="`A/B/C` is `(A/B)/C`. Division by zero prints DIVISION BY ZERO and goes on with the largest number "
               "[3] p. 36.", page="36", src=None),
    redo(find(ENTRIES_1, "SQR", "FUNCTION"), "A negative argument gives a message.",
         notes="The root of the absolute value is used, with the message SQUARE ROOT OF A NEGATIVE NUMBER [3] p. 37.",
         page="25", src=None),
    redo(find(ENTRIES_1, "LOG", "FUNCTION"), "A negative or zero argument gives a message.",
         notes="The logarithm of the absolute value is used, with the message LOG OF NEGATIVE NUMBER; LOG(0) gives "
               "LOG OF ZERO [3] p. 37.", page="25", src=None),
    redo(find(ENTRIES_1, "EXP", "FUNCTION"), "A result too large gives a message.",
         notes="EXP TOO LARGE when the result is out of range [3] p. 37.", page="25", src=None),
    redo(find(ENTRIES_1, "READ", "STATEMENT"), "Running out of data prints OUT OF DATA.",
         notes="When there is no data left the program stops with the message OUT OF DATA [3] p. 36 (which can be a "
               "normal end).", page="19", src=None),
    redo(find(ENTRIES_1, "GOSUB", "STATEMENT"), "Subroutines can call other subroutines.",
         forms=[F(S(K("GOSUB"), P("n", "LINE_NUMBER")), {"n": LINE}, [("FLOW_GOSUB", "FULL", None)], orig="GOSUB N")],
         notes="GOSUB can be nested; the depth limit is not given (GOSUB NESTED TOO DEEPLY). A subroutine should be "
               "left only with RETURN [3] p. 28.", page="28", src=None),
    redo(find(ENTRIES_1, "RETURN", "STATEMENT"), "The error is now RETURN BEFORE GOSUB, at run time.",
         forms=[F(S(K("RETURN")), {}, [("FLOW_RETURN", "FULL", None)], orig="RETURN")], notes=None, page="28", src=None),
    redo(find(ENTRIES_2, "PRINT", "STATEMENT"), "Packed zones of 6, 9 or 12 characters.",
         notes="';' gives packed zones of 6, 9 or 12 characters; a final comma or semicolon keeps the line open "
               "[3] pp. 23-24.", page="23-24", src=None),
    redo(find(ENTRIES_1, "DATA", "STATEMENT"), "Up to 1280 numbers.",
         notes="Never executed: it can be anywhere. Up to 1280 numbers in all [3] p. 38.", page="20", src=None),
]
ENTRY_ERRORS_3 = {
    "READ": [EE("OUT_OF_DATA", "No data left: the program stops.", verified=True), EE("NO_DATA", "The program has no DATA statement.", verified=True)],
    "RETURN": [EE("RETURN_BEFORE_GOSUB", "RETURN with no GOSUB to go back to.", verified=True)],
    "GOSUB": [EE("GOSUB_TOO_DEEP", "Too many nested GOSUB.", verified=True)],
    "/": [EE("DIVISION_BY_ZERO", "The divisor is 0: the program goes on with the largest number.", verified=True)],
    "↑": [EE("ZERO_NEGATIVE_POWER", "0 raised to a negative power.", verified=True),
          EE("ABS_RAISED_TO_POWER", "A negative base with a non-integer exponent.", verified=True)],
    "SQR": [EE("SQR_NEGATIVE", "The argument is negative: the root of its absolute value is used.", verified=True)],
    "LOG": [EE("LOG_NEGATIVE", "The argument is negative: the logarithm of its absolute value is used.", verified=True),
            EE("LOG_ZERO", "The argument is 0.", verified=True)],
    "EXP": [EE("EXP_TOO_LARGE", "The result is out of range.", verified=True)],
    "MAT": [EE("DIMENSION_ERROR", "The dimensions of the matrices do not agree.", verified=True),
            EE("NEARLY_SINGULAR", "The matrix has no inverse.", form=9, verified=True)],
    "MAT READ": [EE("OUT_OF_DATA", "No data left.")],
    "INPUT": [EE("ILLEGAL_VARIABLE", "An item of the list is not a variable."),
              EE("INCORRECT_FORMAT", "The statement is not written in its form (compiler listing [7]).")],
}
EXAMPLES_3 = {
    "INPUT": [X("Ask for two numbers", "10 INPUT A, B\n20 PRINT A+B\n30 END", "?", "Type 2, 3 and RETURN: 5 is printed.")],
    "RESTORE": [X("Read the data twice", "10 READ A, B\n20 RESTORE\n30 READ C\n40 PRINT A, B, C\n50 DATA 1, 2\n60 END",
                  "1             2             1")],
    "SGN": [X("Signs", "10 PRINT SGN(-5), SGN(0), SGN(3)\n20 END", "-1            0             1")],
    "MAT READ": [X("Read and print a matrix", "10 DIM A(2,3)\n20 MAT READ A\n30 MAT PRINT A\n40 DATA 1,2,3,4,5,6\n50 END",
                   " 1             2             3\n\n 4             5             6")],
    "MAT PRINT": [X("Packed", "10 DIM A(2,2)\n20 MAT A = IDN\n30 MAT PRINT A;\n40 END", None)],
    "MAT": [X("Product", "10 DIM A(2,2), B(2,2), C(2,2)\n20 MAT READ A, B\n30 MAT C = A * B\n40 MAT PRINT C\n"
                         "50 DATA 1,2,3,4, 1,0,0,1\n60 END", " 1             2\n\n 3             4", form=3),
            X("Inverse", "10 DIM A(2,2), B(2,2)\n20 MAT READ A\n30 MAT B = INV(A)\n40 MAT PRINT B\n50 DATA 2,0,0,4\n60 END",
              " .5            0\n\n 0             .25", form=9)],
    "INT": [X("Floor", "10 PRINT INT(7.8), INT(-2.35)\n20 END", "7            -3", manual=True, page="25")],
    "-": [X("Minus after the power", "10 LET X = 3\n20 PRINT -X↑2\n30 END", "-9", form=1)],
    "↑": [X("Negative base, integer exponent", "10 PRINT (-3)↑3\n20 END", "-27", manual=True, page="37")],
    "/": [X("Division by zero", "10 PRINT 1/0\n20 END", "DIVISION BY ZERO IN 10", "Then the largest number is printed.")],
    "GOSUB": [X("Nested subroutines", "10 GOSUB 100\n20 STOP\n100 GOSUB 200\n110 RETURN\n200 PRINT \"DEEP\"\n210 RETURN\n"
                                      "999 END", "DEEP")],
}
EXAMPLES_3["GOSUB"].append(X("Nested subroutines, checked", '10 GOSUB 100\n20 PRINT "BACK IN MAIN"\n30 STOP\n'
                              '100 PRINT "OUTER"\n110 GOSUB 200\n120 PRINT "BACK IN OUTER"\n130 RETURN\n200 PRINT "INNER"\n'
                              '210 RETURN\n220 END', "OUTER\nINNER\nBACK IN OUTER\nBACK IN MAIN",
                              "Checked on DTSS-Win (compiler of February 1965).", verified=True))
EXAMPLES_3["GOSUB"].extend([
    X("A recursive subroutine", "10 LET N = 3\n20 GOSUB 100\n30 PRINT \"DONE\"\n40 STOP\n100 PRINT N;\n"
      "110 LET N = N - 1\n120 IF N = 0 THEN 140\n130 GOSUB 100\n140 RETURN\n150 END", " 3     2     1    DONE",
      "[3] p. 28 says \"Recursion is not allowed!\", but the compiler runs it. %s (TESTF4)." % CHECKED, verified=True),
    X("Depth of GOSUB", "10 LET N = 0\n20 GOSUB 100\n30 STOP\n100 LET N = N + 1\n110 PRINT N;\n120 GOSUB 100\n"
      "130 RETURN\n140 END",
      " 1     2     3     4     5     6     7     8     9     10    11\n...\n 155   156   157   158   159   160   161\n"
      "GOSUBS NESTED TOO DEEPLY IN  120",
      "A subroutine that calls itself without end: 161 levels, then the error stops the program. The run prints 15 "
      "lines of numbers: only the first and last are shown, the dots stand for the rest. %s (TESTF5)." % CHECKED,
      verified=True),
])
EXAMPLES_3["READ"] = [X("Out of data", "10 READ A\n20 PRINT A\n30 READ B\n40 PRINT \"AFTER\"\n50 DATA 5\n99 END",
                        "5\n\nOUT OF DATA IN 30", "The program stops: AFTER is not printed. Checked on DTSS-Win "
                        "(compiler of February 1965), with the same lines numbered 50-90.", verified=True)]
EXAMPLES_3["LOG"] = EXAMPLES_1["LOG"] + [X("Logarithm of a negative number", "10 PRINT LOG(-1)\n20 END",
                                           "LOG OF NEGATIVE NUMBER IN 10\n 0", "The logarithm of the absolute value "
                                           "is printed and the program goes on. Checked on DTSS-Win (compiler of "
                                           "February 1965).", verified=True)]
REFERENCES_3 = [("READ", "RESTORE", "SEE_ALSO"), ("INPUT", "READ", "SEE_ALSO"), ("MAT READ", "MAT", "SEE_ALSO"),
                ("MAT PRINT", "MAT", "SEE_ALSO"), ("SGN", "ABS", "SEE_ALSO")]
OPEN_QUESTIONS_3 = [
    "The 3rd edition is built from the GE manual of January 1967 and from Wikipedia: check it against the Dartmouth "
    "3rd edition manual (1 January 1966) if it can be found. SGN, the unary minus after the power and INT as floor "
    "are now confirmed by Kurtz [9].",
]
TABLES_3 = [
    ("CHARACTER_CODES", "COMPLETE", "As in the 1st edition."),
    ("KEYBOARD_CODES", "COMPLETE", "The same Teletype keyboard as the 1st edition: no rows of its own. INPUT reads "
                                   "whole lines, not single keys."),
    ("ERRORS", "COMPLETE", "From the GE manual [3] appendix A: compile-time messages and run-time messages; some run-time "
                           "errors only print a message and the program goes on."),
    ("OPERATOR_PRECEDENCE", "COMPLETE", "The change of sign now comes after the power. [5]"),
    ("VARIABLE_LAYOUT", "TO_DO", "Not documented."),
    ("PROGRAM_LAYOUT", "TO_DO", "Not documented."),
    ("MUSICAL_NOTES", "NOT_APPLICABLE", "No sound."),
    ("CONTROL_STRUCTURES", "PARTIAL", 'GOSUB can now be nested [3] pp. 28, 36: a stack of 161 return addresses, from the listing [7] and tested on DTSS-Win. DEF FN still from the manuals.'),
]

# =====================================================================
# 4th EDITION - January 1968 [4]
# =====================================================================
DATA_TYPES_4 = [
    ("REAL", "Number", None, "REAL", -1.70141e38, 1.70141e38, None, None,
     "Floating point of the GE-635. Constants of up to nine digits, with E and an exponent: `1E7`, `.123456789E-2` "
     "[4] p. 14. The largest value is inferred from EXP TOO LARGE (an argument above 88.029 [4] p. 72): about "
     "1.70141E38."),
    ("STRING", "String", "$", "STRING", None, None, None, None,
     "No fixed maximum length: a string longer than 60 characters needs a DIM, e.g. `DIM A$(1000)` [4] p. 75. "
     "Only assignment, READ, INPUT, PRINT, comparison and CHANGE: no joining or substrings."),
]
VARIABLE_KINDS_4 = [
    ("NUMERIC", "Variable", "REAL", 0, "one letter, or one letter followed by one digit", r"^[A-Z][0-9]?$", 2, 0,
     "A, X, N5, X0, K9", "All variables are 0 when the program starts [4] p. 15."),
    ("LOOP_VAR", "Control loop variable", "REAL", 0, "one letter, or one letter followed by one digit", r"^[A-Z][0-9]?$", 2, 0,
     "I, X, N5", "The variable of FOR...NEXT."),
    ("FN_PARAM", "Formal parameter", "REAL", 0, "one letter, or one letter followed by one digit", r"^[A-Z][0-9]?$", 2, 0,
     "Z, X1", "The dummy variable in DEF FN."),
    ("FN_NAME", "User function", "REAL", 0, "FN followed by one letter", r"^FN[A-Z]$", 3, 0,
     "FNA, FNZ", "The name of a function defined by DEF."),
    ("STRING", "String variable", "STRING", 0, "a variable name followed by $", r"^[A-Z][0-9]?\$$", 2, 0, "A$, C7$",
     "Empty when the program starts (not stated)."),
    ("STRING_LIST", "String list", "STRING", 1, "one letter followed by $ and a subscript in parentheses", r"^[A-Z]\$$",
     1, 0, "V$(3)", "One dimension only: there are no string tables [4] p. 63."),
    # the numeric lists and tables point to the data type REAL of this layer
    *[k[:9] + ("As in the earlier editions.",) for k in VARIABLE_KINDS_1 if k[0] in ("LIST", "TABLE")],
]
PARAMETER_KINDS_4 = [
    ("STR_LITERAL", "String", "LITERAL", "STRING", None,
     "In quotes; in DATA and INPUT also without quotes if it starts with a letter and has no comma [4] p. 64."),
    ("STR_EXPR", "String value", "EXPRESSION", "STRING", None, "A string in quotes, a string variable or a list element."),
    ("STR_VAR", "String variable", "VARIABLE", None, "STRING", None),
    ("STR_LIST_ELEMENT", "String list element", "ARRAY_ELEMENT", None, "STRING_LIST", "E.g. V$(3)."),
    ("ANY_VAR", "Variable or element", "VARIABLE", None, None, "A numeric or string variable, or an element of a list or "
                                                                "table."),
    ("CONDITION", "Relation", "CONDITION", "ANY", None,
     "Two formulas, or two strings, joined by one relation: = < <= > >= <>. Strings are compared in alphabetical "
     "order, trailing blanks ignored [4] p. 65."),
    ("LINE_LIST", "Line numbers", "LITERAL", "INTEGER", None, "Line numbers separated by commas."),
    ("CODE_LIST", "Numeric list", "ARRAY_NAME", None, "LIST", "The list of character codes of CHANGE...TO: one letter."),
]
FEATURES_4 = [
    ("INTEGER_CONVERSION", "Integer part (floor)", False,
     "ON and TAB use the integer part of their formula [4] pp. 36, 40; INT is the floor."),
    ("FOR_VARIABLE_CHANGEABLE", "Yes", False,
     "The start, limit and step are computed once; the body may change the variable, and the end test uses its "
     "current value [4] p. 37."),
    ("VARIABLE_TAB_STOPS", "No", False, "TAB(n) in PRINT moves to column n (0-74), but there are no tab stops."),
    ("ARRAY_BASE", "0", False,
     "Subscripts start from 0, as in the 2nd and 3rd editions, but the MAT statements ignore row and column 0, which "
     "still take room: for MAT the first element is (1,1) [4] pp. 53-61, [9]. In the 3rd edition MAT counted from 0."),
    ("STRING_STORAGE", "Dynamic up to 60 characters, declared beyond", False,
     "No fixed maximum length; a string longer than 60 characters needs a DIM, e.g. `DIM A$(1000)` [4] p. 75."),
    ("STRING_TERMINATOR", REMOVED, False, "The 4th edition has string variables and no source read says how a string ends "
                                          "in memory: the answer of the 1st edition does not hold."),
]
ERRORS_4 = [
    ("INCORRECT_FORMAT", "ILLEGAL FORMAT", "The form of the statement is wrong [4] p. 70.", "REPLACE"),
    ("NO_DATA", None, None, "REMOVE"),
    ("NO_NUMERIC_DATA", "NO NUMERIC DATA", "READ of a number, but no number in DATA [4] p. 70.", None),
    ("NO_STRING_DATA", "NO STRING DATA", "READ of a string, but no string in DATA [4] p. 70.", None),
    ("UNDEFINED_FUNCTION", "UNDEFINED FUNCTION FN", "A function FN is used but never defined [4] p. 70.", "REPLACE"),
    ("UNDEFINED_NUMBER", "UNDEFINED LINE NUMBER", "A jump to a line that does not exist: `UNDEFINED LINE NUMBER 50 IN "
                                                  "20` [4] p. 31.", "REPLACE"),
    ("NOT_MATCH_WITH_FOR", "NEXT WITHOUT FOR", "NEXT with no FOR, or loops crossed [4] p. 30.", "REPLACE"),
    ("PROGRAM_TOO_LONG", None, None, "REMOVE"),
    ("TOO_MUCH_DATA", None, None, "REMOVE"),
    ("TOO_MANY_LOOPS", None, None, "REMOVE"),
    ("NEARLY_SINGULAR", None, None, "REMOVE"),
    ("SQR_NEGATIVE", "SQUARE ROOT OF NEGATIVE NUMBER", "The root of the absolute value is used [4] p. 72.", "REPLACE"),
    ("ILLEGAL_CHARACTER", "ILLEGAL CHARACTER", "[4] p. 70.", None),
    ("WRONG_ARGUMENTS", "INCORRECT NUMBER OF ARGUMENTS", "[4] p. 70.", None),
    ("WRONG_SUBSCRIPTS", "INCORRECT NUMBER OF SUBSCRIPTS", "[4] p. 70.", None),
    ("FORS_TOO_DEEP", "FORS NESTED TOO DEEPLY", "[4] p. 71.", None),
    ("ILLEGAL_LINE_REFERENCE", "ILLEGAL LINE REFERENCE", "A character other than a number where the line number of a "
                                                         "transfer (e.g. GO TO) should be [4] p. 71.", None),
    ("UNFINISHED_DEF", "UNFINISHED DEF", "A multi-line DEF without FNEND [4] p. 71.", None),
    ("NESTED_DEF", "NESTED DEF", "A DEF inside a multi-line DEF [4] p. 71.", None),
    ("TOO_COMPLICATED", "EXPRESSION TOO COMPLICATED", "[4] p. 71.", None),
    ("TOO_MANY_CONSTANTS", "TOO MANY CONSTANTS", "More than 100 constants (small integers do not count) [4] p. 75.",
     None),
    ("ILLEGAL_MAT_TRANSPOSE", "ILLEGAL MAT TRANSPOSE", "E.g. MAT A = TRN(A) [4] p. 71.", None),
    ("ILLEGAL_MAT_FUNCTION", "ILLEGAL MAT FUNCTION", "[4] p. 71.", None),
    ("ILLEGAL_MAT_MULTIPLE", "ILLEGAL MAT MULTIPLE", "E.g. MAT A = A * B [4] p. 71.", None),
    ("MISMATCHED_STRING", "MISMATCHED STRING OPERATION", "A string where a number is wanted, or the other way round "
                                                         "[4] p. 71.", None),
    ("SYSTEM_ERROR", "SYSTEM ERROR", "[4] p. 71.", None),
    ("ON_OUT_OF_RANGE", "ON EVALUATED OUT OF RANGE", "The formula of ON is below 1 or beyond the list [4] p. 72.", None),
    ("USELESS_LOOP", "USELESS LOOP", "[4] p. 72.", None),
    ("OUT_OF_ROOM", "OUT OF ROOM", "[4] p. 72.", None),
    ("TIME_UP", "TIME UP - LOOPING", "Only in TEACH programs [4] p. 72.", None),
    ("INPUT_FORMAT", "INPUT DATA NOT IN CORRECT FORMAT--RETYPE IT", "[4] p. 73.", None),
    ("NOT_ENOUGH_INPUT", "NOT ENOUGH INPUT--ADD MORE", "[4] p. 73.", None),
    ("TOO_MUCH_INPUT", "TOO MUCH INPUT--EXCESS IGNORED", "[4] p. 73.", None),
]
ERROR_RULES_4 = [
    ("PARAMETER_KIND", "STR_EXPR", "MISMATCHED_STRING", "A number where a string is wanted.", True),
    ("PARAMETER_KIND", "NUM_EXPR", "MISMATCHED_STRING", "A string where a number is wanted.", True),
    ("PARAMETER_KIND", "LIST_ELEMENT", "WRONG_SUBSCRIPTS", "Two subscripts for a list.", True),
    ("PARAMETER_KIND", "TABLE_ELEMENT", "WRONG_SUBSCRIPTS", "One subscript for a table.", True),
    ("ACTION", "FLOW_FOR", "FORS_TOO_DEEP", "Too many FOR statements before the necessary NEXT statements [4] p. 71.",
     True),
    ("PARAMETER_KIND", "LINE_NUMBER", "ILLEGAL_LINE_REFERENCE",
     "Some character other than a number where the line number of a transfer (e.g. GO TO) should be [4] p. 71.", True),
    ("ACTION", "FN_CALL", "WRONG_ARGUMENTS",
     "The function is called with another number of arguments than in its DEF [4] p. 71.", True),
    ("PARAMETER_KIND", "NUM_EXPR", "TOO_COMPLICATED",
     "Probably too many parentheses: use two statements instead of one [4] p. 72.", True),
]
KEYWORDS_4 = [("ON", None), ("TAB", None), ("RANDOMIZE", "RANDOM also accepted [4] p. 45."), ("CHANGE", None),
              ("FNEND", None), ("COT", None), ("NUM", None), ("DET", None), ("RESTORE*", None), ("RESTORE$", None),
              ("'", "Remark to the end of the line.")]

_input3 = find(ENTRIES_3, "INPUT", "STATEMENT")
PRINT_ITEM_4 = C(P("item", "LABEL"), P("item"), P("item", "STR_EXPR"), S(K("TAB"), L("(", att=True),
                                                                                P("n", att=True), L(")", att=True)))
ENTRIES_4 = [
    redo(find(ENTRIES_1, "LET", "STATEMENT"), "Strings, and several variables in one LET.",
         forms=[F(C(S(K("LET"), R(S(C(P("variable", "NUM_VAR"), P("variable", "LIST_ELEMENT"),
                                       P("variable", "TABLE_ELEMENT")), K("="))), P("formula")),
                    S(K("LET"), R(S(C(P("variable", "STR_VAR"), P("variable", "STR_LIST_ELEMENT")), K("="))),
                      P("formula", "STR_EXPR"))),
                  {"variable": dict(descr="Numeric or string variables or elements; several can get the same value."),
                   "formula": dict(descr="A formula, or a string for string variables.")},
                  [("VAR_LET", "FULL", None)], orig="LET X = Y = A(3,1) = 1")],
         notes="`LET X = Y = A(3,1) = 1` gives all three the value 1 [4] p. 33.", page="32-33", src=None),
    redo(find(ENTRIES_3, "PRINT", "STATEMENT"), "Strings and TAB(n).",
         forms=[F(S(K("PRINT"), O(S(PRINT_ITEM_4, R(S(PRINT_SEP_2, PRINT_ITEM_4), min=0), O(PRINT_SEP_2)))),
                  {"item": dict(descr=PRINT_ITEM_DESCR),
                   "n": dict(descr="Column 0 to 74: integer part, taken modulo 75.", conversion="TRUNCATE")},
                  [("IO_PRINT", "FULL", None), ("IO_POSITION", "FULL", "TAB(n)")], orig="PRINT", title="Items",
                  descr="',' moves to the next of five zones of 15 columns; ';' packs: a number is printed as its sign "
                        "(minus or space), the digits and one space. A final ',' or ';' keeps the line open."),
                print_label_form(C(P("item"), P("item", "STR_EXPR")))],
         notes="Integers of more than eight digits are printed as `1.34218 E+8`; other numbers with up to six "
               "significant digits, below 0.1 in E form unless they fit in six decimal places [4] p. 41.",
         page="34, 38-42", src=None),
    redo(_input3, "Strings, and messages for wrong input.",
         notes="Types `?`; the values are separated by commas. A PRINT ending with ';' keeps the question mark on its "
               "line. Strings can be typed without quotes if they start with a letter [4] pp. 50-51, 64.",
         page="50-51", src=None),
    redo(find(ENTRIES_3, "READ", "STATEMENT"), "Strings; the data are two separate lists.",
         notes="Numbers and strings of the DATA statements form two separate lists: a numeric READ takes the next "
               "number, a string READ the next string [4] p. 66. When the data run out: OUT OF DATA [4] p. 33.",
         page="33, 66", src=None),
    redo(find(ENTRIES_3, "DATA", "STATEMENT"), "Strings too.",
         forms=[F(S(K("DATA"), R(C(P("item", "NUM_LITERAL"), P("item", "STR_LITERAL")), sep=",")),
                  {"item": dict(descr="Numbers (not formulas) and strings, separated by commas.")},
                  [("DATA_DEFINE", "FULL", None)], orig="DATA")],
         notes="Never executed; all DATA statements form one list, in the order of their numbers [4] p. 33-34.",
         page="33-34", src=None),
    redo(find(ENTRIES_3, "RESTORE", "STATEMENT"), "RESTORE* and RESTORE$ restart only one of the two data lists.",
         forms=[F(S(K("RESTORE")), {}, [("DATA_RESTORE", "FULL", None)], orig="RESTORE", title="Both lists"),
                F(S(K("RESTORE*")), {}, [("DATA_RESTORE", "PARTIAL", "Only the numbers")], orig="RESTORE*",
                  title="Numbers"),
                F(S(K("RESTORE$")), {}, [("DATA_RESTORE", "PARTIAL", "Only the strings")], orig="RESTORE$",
                  title="Strings")],
         notes=None, page="52, 66", src=None),
    redo(find(ENTRIES_1, "IF...THEN", "STATEMENT"), "Strings can be compared; GO TO can replace THEN.",
         forms=[F(S(K("IF"), P("relation", "CONDITION"), C(K("THEN"), K("GO TO")), P("n", "LINE_NUMBER")),
                  {"relation": dict(descr="Two formulas or two strings joined by a relation."), "n": LINE},
                  [("FLOW_IF", "PARTIAL", "Only a jump, no ELSE")], orig="IF ... THEN line")],
         notes=IF_NOTE, page="35-36", src=None),
    E("ON...GO TO", "STATEMENT", "Jumps to the first, second, ... line of the list, according to the value of a formula.", [
        F(S(K("ON"), P("f"), C(K("GO TO"), K("THEN")), P("lines", "LINE_LIST")),
          {"f": dict(descr="Integer part 1 selects the first line, 2 the second, ...", conversion="TRUNCATE"),
           "lines": dict(descr="Line numbers separated by commas.", missing_line="ERROR", error="UNDEFINED_NUMBER")},
          [("FLOW_ON_GOTO", "FULL", None)], orig="ON expr GO TO l1, l2, ...")],
      notes="THEN can be written instead of GO TO [4] p. 36.", page="36"),
    E("RANDOMIZE", "STATEMENT", "Starts RND from an unpredictable point.", [
        F(S(K("RANDOMIZE")), {}, [("RND_SEED", "PARTIAL", "No seed value: an unpredictable start")], orig="RANDOMIZE")],
      notes="Without it RND gives the same numbers at every run: leave it out while debugging [4] p. 45.", page="45"),
    E("CHANGE...TO", "STATEMENT", "Turns a string into a list of character codes, or a list of codes into a string.", [
        F(S(K("CHANGE"), P("s", "STR_VAR"), K("TO"), P("v", "CODE_LIST")),
          {"s": dict(descr="A string variable."), "v": dict(descr="A numeric list: element 0 gets the length, the "
                                                                  "others the codes.")},
          [("STR_TO_CODES", "FULL", None)], orig="CHANGE A$ TO A", title="String to codes"),
        F(S(K("CHANGE"), P("v", "CODE_LIST"), K("TO"), P("s", "STR_VAR")),
          {"v": dict(descr="A numeric list: element 0 holds the number of characters."), "s": dict(descr="A string variable.")},
          [("STR_FROM_CODES", "FULL", None)], orig="CHANGE A TO A$", title="Codes to string")],
      notes="The codes are those of the table of [4] pp. 67-68 (ASCII: A = 65).", page="67-69"),
    redo(find(ENTRIES_1, "DEF", "STATEMENT"), "Functions without argument, and functions of several lines ended by "
                                              "FNEND.",
         forms=[F(S(K("DEF"), K("FN"), P("letter", "FN_LETTER", att=True),
                    O(S(L("(", att=True), P("argument", "FN_ARGUMENT", att=True), L(")", att=True)), att=True), K("="), P("formula")),
                  {"letter": dict(descr="A to Z."), "argument": dict(descr="Optional: `DEF FNA = 3.1416*R↑2`."),
                   "formula": dict(descr="Any formula; other variables take their values at the time of the call.")},
                  [("FN_DEFINE", "FULL", None)], orig="DEF FNA(X) = formula", title="One line"),
                F(S(K("DEF"), K("FN"), P("letter", "FN_LETTER", att=True),
                    O(S(L("(", att=True), P("argument", "FN_ARGUMENT", att=True), L(")", att=True)), att=True)),
                  {"letter": dict(descr="A to Z."), "argument": dict(descr="Optional.")},
                  [("FN_DEFINE", "FULL", "Several lines, ended by FNEND")], orig="DEF FNA(X)", title="Several lines",
                  descr="The lines that follow compute the result and give it to FNx (`LET FNA = ...`); FNEND ends "
                        "the definition.")],
         notes="Multi-line DEFs cannot be nested, and no jump may enter or leave them [4] p. 48. Whether a function "
               "can have more than one argument is to be checked in the manual.", page="46-48", src=None),
    E("FNEND", "STATEMENT", "Ends a function of several lines.", [
        F(S(K("FNEND")), {}, [("FN_END", "FULL", None)], orig="FNEND")], page="47"),
    E("'", "STATEMENT", "Remark after an apostrophe, also at the end of a statement.", [
        F(S(K("'"), O(P("text", "FREE_TEXT", att=True))), {"text": dict(descr="Any text.")},
          [("PROG_REM", "FULL", None)], orig="'")],
      notes="It does not work on a line ending with a string in quotes [4] p. 52.", page="52"),
    redo(find(ENTRIES_1, "RND", "FUNCTION"), "No argument.",
         forms=[F(S(K("RND")), {}, [("RND_VALUE", "PARTIAL", "Only between 0 and 1")], orig="RND", ret=("REAL", 0, 1))],
         notes="`INT(A*RND+B)` gives integers from B to A+B-1 [4] p. 44. The same sequence at every run unless "
               "RANDOMIZE is used.", page="43-44", src=None),
    E("COT", "FUNCTION", "Cotangent; the argument is in radians.", [
        F(fn("COT"), {"x": FN_ARG}, [("MATH_COT", "FULL", None)], orig="COT(X)", ret=("REAL", None, None))], page="13"),
    E("TAB", "FUNCTION", "In PRINT: moves to a column.", [
        F(S(K("TAB"), L("(", att=True), P("n", att=True), L(")", att=True)),
          {"n": dict(descr="Column 0 to 74: integer part, modulo 75.", conversion="TRUNCATE")},
          [("IO_POSITION", "FULL", None)], orig="TAB(N)")],
      notes="Ignored if the print position has already passed the column [4] pp. 40-41.", page="40-41"),
    E("NUM", "FUNCTION", "Number of values read by the last MAT INPUT.", [
        F(S(K("NUM")), {}, [("MAT_INPUT_COUNT", "FULL", None)], orig="NUM", ret=("REAL", 0, None))], page="57"),
    E("DET", "FUNCTION", "Determinant of the matrix inverted by the last MAT INV.", [
        F(S(K("DET")), {}, [("MAT_DET", "FULL", None)], orig="DET", ret=("REAL", None, None))],
      notes="0 if the matrix had no inverse: the program goes on [4] pp. 59-60.", page="59-61"),
    E("MAT INPUT", "STATEMENT", "Reads a list from the Teletype; its length need not be given.", [
        F(S(K("MAT"), K("INPUT"), P("v", "MATRIX_NAME")), {"v": dict(descr="A list.")},
          [("MAT_INPUT", "FULL", None)], orig="MAT INPUT V")],
      notes="NUM gives the number of values typed; `&` before RETURN continues on the next line [4] p. 57.",
      page="57-58"),
    redo(find(ENTRIES_3, "MAT", "STATEMENT"), "Copy of a matrix (MAT B = A); INV sets DET.",
         forms=MAT_FORMS_3 + [F(S(K("MAT"), P("b", "MATRIX_NAME"), K("="), P("a", "MATRIX_NAME")), {},
                                [("MAT_COPY", "FULL", None)], orig="MAT B = A", title="Copy")],
         notes="Default dimensions: 10 for a list, 10 × 10 for a table; row and column 0 are ignored by MAT but take "
               "room. `MAT A = A * B` and `MAT A = TRN(A)` are not allowed. A matrix with no inverse does not stop the "
               "program: DET is 0 [4] pp. 53-61.", page="53-61", src=None),
]
# Relations between strings (4th edition): the six operators get a second form.
for _op, _action in (("=", "OP_EQ"), ("<>", "OP_NE"), (">", "OP_GT"), (">=", "OP_GE"), ("<", "OP_LT"), ("<=", "OP_LE")):
    _e = find(ENTRIES_1, _op, "OPERATOR")
    _num = copy.deepcopy(_e["forms"][0])
    _num["title"] = "Between numbers"
    ENTRIES_4.append(redo(_e, "Also between two strings.", forms=[
        _num,
        F(binary(_op, "STR_EXPR"), {}, [(_action.replace("OP_", "OP_STR_"), "FULL", None)], prec=1, op="RELATIONAL",
          title="Between strings", page="65")],
        notes="Strings are compared in alphabetical order, trailing blanks ignored [4] p. 65.", page="12, 65"))

ENTRY_ERRORS_4 = {
    "ON...GO TO": [EE("ON_OUT_OF_RANGE", "The integer part is below 1 or beyond the number of lines.", verified=True)],
    "DEF": [EE("NESTED_DEF", "A DEF inside a function of several lines.", form=2, verified=True),
            EE("UNFINISHED_DEF", "No FNEND.", form=2, verified=True)],
    "READ": [EE("OUT_OF_DATA", "No data left.", verified=True), EE("NO_NUMERIC_DATA", "A number is read but DATA holds none.", verified=True),
             EE("NO_STRING_DATA", "A string is read but DATA holds none.", verified=True)],
    "INPUT": [EE("INPUT_FORMAT", "The values typed are not in the right form.", verified=True),
              EE("NOT_ENOUGH_INPUT", "Fewer values than variables.", verified=True), EE("TOO_MUCH_INPUT", "More values than variables.", verified=True)],
    "MAT": [EE("DIMENSION_ERROR", "The dimensions of the matrices do not agree.", verified=True),
            EE("ILLEGAL_MAT_MULTIPLE", "The result is also a factor: MAT A = A * B.", form=3, verified=True),
            EE("ILLEGAL_MAT_TRANSPOSE", "MAT A = TRN(A).", form=8, verified=True),
            EE("ILLEGAL_MAT_FUNCTION", "A MAT function other than the legal ones of chapter 2 [4] p. 72.", verified=True)],
    "MAT INPUT": [EE("INPUT_FORMAT", "The values typed are not in the right form.")],
    "CHANGE...TO": [EE("MISMATCHED_STRING", "The two sides are not a string and a list.")],
}
EXAMPLES_4 = {
    "LET": [X("Several at once", "10 LET X = Y = 1\n20 LET A$ = \"YES\"\n30 PRINT X; Y; A$\n40 END", " 1  1 YES")],
    "PRINT": [X("Columns", '10 PRINT "A"; TAB(10); "B"\n20 END', "A         B", "B in column 10.")],
    "INPUT": [X("A name", '10 PRINT "NAME";\n20 INPUT N$\n30 PRINT "HELLO "; N$\n40 END', "NAME?")],
    "READ": [X("Numbers and strings", '10 READ A$, N\n20 PRINT A$; N\n30 DATA "TEN", 10\n40 END', "TEN 10")],
    "DATA": [X("Unquoted string", "10 READ A$\n20 PRINT A$\n30 DATA HELLO\n40 END", "HELLO")],
    "RESTORE": [X("Only the strings", '10 READ A$, B$, N\n20 RESTORE$\n30 READ C$\n40 PRINT C$; N\n'
                                      '50 DATA "X", "Y", 5\n60 END', "X 5", form=3)],
    "IF...THEN": [X("Strings", '10 INPUT A$\n20 IF A$ = "YES" THEN 50\n30 PRINT "NO"\n40 STOP\n50 PRINT "OK"\n60 END',
                    None, "Trailing blanks do not count: \"YES \" = \"YES\".")],
    "ON...GO TO": [X("Three ways", '10 INPUT K\n20 ON K GO TO 100, 200, 300\n100 PRINT "ONE"\n110 STOP\n'
                                   '200 PRINT "TWO"\n210 STOP\n300 PRINT "THREE"\n999 END', None,
                     "Type 2: TWO is printed.")],
    "RANDOMIZE": [X("Dice", "10 RANDOMIZE\n20 FOR I = 1 TO 5\n30 PRINT INT(6*RND+1);\n40 NEXT I\n50 END", None,
                    "Different numbers at every run.")],
    "CHANGE...TO": [X("Codes to string", "10 DIM A(5)\n20 FOR I = 0 TO 5\n30 READ A(I)\n40 NEXT I\n50 CHANGE A TO A$\n"
                                    "60 PRINT A$\n70 DATA 5, 65, 66, 67, 68, 69\n80 END", "ABCDE", form=2, manual=True,
                 page="68-69"),
               X("String to codes", '10 DIM A(10)\n20 LET A$ = "A"\n30 CHANGE A$ TO A\n40 PRINT A(0); A(1)\n50 END',
                 " 1  65", form=1)],
    "DEF": [X("Several lines", "10 DEF FNM(X)\n20 LET FNM = X\n30 IF X >= 0 THEN 50\n40 LET FNM = -X\n50 FNEND\n"
                               "60 PRINT FNM(-4)\n70 END", "4", form=2),
            X("No argument", "10 LET R = 2\n20 DEF FNA = 3.1416*R↑2\n30 PRINT FNA\n40 END", "12.5664", form=1)],
    "FNEND": [X("End of a function", "10 DEF FNS(X)\n20 LET FNS = X*X\n30 FNEND\n40 PRINT FNS(3)\n50 END", "9")],
    "'": [X("Remark at the end", "10 LET P = 3.14159 ' PI\n20 PRINT P\n30 END", "3.14159")],
    "RND": [X("Integers 1 to 6", "10 PRINT INT(6*RND+1)\n20 END", None)],
    "COT": [X("Cotangent", "10 PRINT COT(.785398)\n20 END", "1")],
    "TAB": [X("Column 20", '10 PRINT TAB(20); "*"\n20 END', "                    *")],
    "NUM": [X("Average of the typed values", "10 MAT INPUT V\n20 LET N = NUM\n30 IF N = 0 THEN 99\n40 LET S = 0\n"
                                             "50 FOR I = 1 TO N\n60 LET S = S + V(I)\n70 NEXT I\n80 PRINT S/N\n99 END",
              None, manual=True, page="53")],
    "DET": [X("Determinant", "10 DIM A(2,2), B(2,2)\n20 MAT READ A\n30 MAT B = INV(A)\n40 PRINT DET\n50 DATA 1,2,3,4\n"
                             "60 END", "-2")],
    "MAT INPUT": [X("A list from the keyboard", "10 MAT INPUT V\n20 PRINT NUM\n30 END", "?", "Type 1,2,3: 3 is printed.")],
}
REFERENCES_4 = [("ON...GO TO", "GO TO", "SEE_ALSO"), ("RANDOMIZE", "RND", "SEE_ALSO"), ("TAB", "PRINT", "SEE_ALSO"),
                ("MAT INPUT", "NUM", "SEE_ALSO"), ("MAT", "DET", "SEE_ALSO"),
                ("'", "REM", "SEE_ALSO"), ("COT", "TAN", "SEE_ALSO")]
OPEN_QUESTIONS_4 = [
    "DEF: can a function have more than one argument in the 4th edition? Maximum string length (strings over 60 "
    "characters need a DIM)? GOSUB and FOR nesting limits?",
]
TABLES_4 = [
    ("CHARACTER_CODES", "COMPLETE", "The table of CHANGE [4] p. 68: printable characters 32-94, the back arrow 95 "
                                    "(\"useful on output\"), EOT 4, BELL 7, LF 10, CR 13, RUB-OUT 127 (tape only); "
                                    "128 codes in all, the others duplicates, lower case for other Teletypes, or useless."),
    ("KEYBOARD_CODES", "COMPLETE", "The same Teletype keyboard as the 1st edition: no rows of its own. INPUT reads "
                                   "whole lines, not single keys."),
    ("ERRORS", "COMPLETE", "Section 2.8 of [4] pp. 70-73: compile-time messages, run-time messages that stop the "
                           "program or let it go on, input messages. Printed with the line: `OUT OF DATA IN 20`. "
                           "Messages about the whole program or line, not tied to one statement (so no statement "
                           "lists them): ILLEGAL INSTRUCTION, ILLEGAL CHARACTER, ILLEGAL LINE NUMBER, TOO MANY "
                           "CONSTANTS, USELESS LOOP, OUT OF ROOM, TIME UP, SYSTEM ERROR."),
    ("OPERATOR_PRECEDENCE", "COMPLETE", "As in the 3rd edition [4] p. 12."),
    ("VARIABLE_LAYOUT", "TO_DO", "Not documented. Size rule of thumb: C/4 + M + S < 8000 (C characters of the "
                                 "program, M array elements, S strings) [4] p. 74."),
    ("PROGRAM_LAYOUT", "TO_DO", "Not documented."),
    ("MUSICAL_NOTES", "NOT_APPLICABLE", "No sound."),
    ("CONTROL_STRUCTURES", "PARTIAL", 'FOR and GOSUB with the errors of [4]; adds multi-line DEF (procedure) and ON...GO TO (case). Storage not documented.'),
]

# =====================================================================
# CARD BASIC - October 1964 [2] chapter IV (on top of the 2nd edition)
# =====================================================================
VARIABLE_KINDS_C = [
    ("LIST", "List", "REAL", 1, "one letter followed by a subscript in parentheses", r"^[A-Z]$", 1, 0, "A(5), B(I+1)",
     "At most 1000 elements in a list; at most 4000 elements in all lists and tables. Matrices start with element "
     "1, not 0 [2] p. 51."),
    ("TABLE", "Table", "REAL", 2, "one letter followed by two subscripts in parentheses", r"^[A-Z]$", 1, 0,
     "B(1,1), M(I,J)", "No dimension above 500; at most 4000 elements in all lists and tables. Matrices start with "
                       "element 1, not 0 [2] p. 51."),
]
PARAMETER_KINDS_C = [
    ("LABEL", "Label", "LITERAL", "STRING", None, "Text between single quotes ('), which replace the double quotes "
                                                  "on the cards [2] p. 50."),
    ("MATRIX_NAME", "Matrix name", "ARRAY_NAME", None, None, "A list (vector) or table (matrix) with a DIM."),
]
FEATURES_C = [
    ("ARRAY_BASE", "1", False, "Lists and tables start with element 1, not 0: the manual says \"matrices\" "
                               "for both [2] p. 51 (reading confirmed by the editor)."),
    ("TAB_ZONE_WIDTH", "8 zones per line", False,
     "The high-speed printer prints 8 numbers per line, up to 18 in packed format [2] p. 50; the width of a zone is "
     "not given."),
]
FEATURES_1 += [
    ("DIM_REQUIREMENT", "Only above a size", False,
     "Lists and tables need no DIM up to 10 elements in each dimension, numbered from 1 [5]; Kurtz [9] confirms it."),
    ("MAX_ARRAY_DIMENSIONS", "2", False, "Lists have one subscript and tables two [2] p. 37."),
    ("STRINGS_AS_ARRAYS", "No", False, "There are no strings: the language works on numbers only."),
    ("SHARED_NAME_SPACE", "No", False,
     "A letter can be a simple variable and a list at the same time, not a list and a table [5]."),
    ("FORMAL_PARAMETER_SCOPE", "Local", False,
     "The argument of DEF is used only in the definition: the manual says not to use it elsewhere in the program [1] p. 13."),
]
FEATURES_4 += [
    ("STRINGS_AS_ARRAYS", "No", False,
     "No joining or substrings; CHANGE...TO converts a string to a list of codes and back [4] p. 75."),
]
KEYWORDS_C = [("EQU", None), ("NQU", None), ("LSS", None), ("LQU", None),
              ("GRT", "Greater than, on the cards [2] p. 50."), ("GQU", None),
              ("PAGE", None), ("MAT", "Starts every matrix statement."),
              ("ZER", None), ("CON", None), ("IDN", None), ("TRN", None), ("INV", None)]

ENTRIES_C = [REMOVE(_op, "OPERATOR", "Relations are written as three-letter words on the cards [2] p. 50.")
              for _op in ("=", "<>", "<", "<=", ">", ">=")]
for _op, _action, _name, _sym in (("EQU", "OP_EQ", "Equal", "="), ("NQU", "OP_NE", "Not equal", "<>"),
                                  ("LSS", "OP_LT", "Less than", "<"), ("LQU", "OP_LE", "Less than or equal", "<="),
                                  ("GRT", "OP_GT", "Greater than", ">"), ("GQU", "OP_GE", "Greater than or equal", ">=")):
    ENTRIES_C.append(E(_op, "OPERATOR", f"{_name}: only in the relation of IF...THEN; written {_sym} on the Teletype.", [
        F(binary(_op), {}, [(_action, "FULL", None)], prec=1, op="RELATIONAL", orig=f"A {_op} B")],
        notes=f"Card equivalent of {_sym}: the key-punch has fewer symbols [2] p. 50.", page="50"))
ENTRIES_C += [
    redo(find(ENTRIES_2, "PRINT", "STATEMENT"), "Labels between single quotes; the semicolon is punched as a "
                                                "multiple punch 5-8; 8 numbers per line on the printer.",
         notes="Single quotes replace the double quotes; the semicolon is a 5-8 multiple punch [2] p. 50. The "
               "high-speed printer prints 8 numbers per line, up to 18 in packed format.", page="50", src=None),
    REMOVE("DATA", "STATEMENT", "No DATA statement: the numbers are punched on a data deck after the END card "
                                "[2] p. 50."),
    redo(find(ENTRIES_1, "READ", "STATEMENT"), "The numbers come from the data deck after the END card, with no limit.",
         notes="The data deck follows the END card: numbers separated by commas, as many per card as wanted, "
               "without line numbers or the word DATA; there is no limit on the data [2] pp. 50-51.",
         page="50-51", src=None),
    E("PAGE", "STATEMENT", "Starts a new page of the printed output.", [
        F(S(K("PAGE")), {}, [("IO_NEW_PAGE", "FULL", None)], orig="PAGE")],
      notes="The manual gives no other detail [2] p. 50.", page="50"),
    E("MAT READ", "STATEMENT", "Reads one matrix of the dimensions shown from the data.", [
        F(S(K("MAT"), K("READ"), P("matrix", "MATRIX_NAME"), L("(", att=True), P("m", att=True),
            O(S(L(",", att=True), P("n", att=True)), att=True), L(")", att=True)),
          {"matrix": dict(descr="A matrix with a DIM."),
           "m": dict(descr="Rows: a formula, at most the DIM."), "n": dict(descr="Columns; without it a column vector.")},
          [("MAT_READ", "FULL", None)], orig="MAT READ A(M,N)")],
      notes="The dimensions can be formulas: `DIM A(20,20)`, `READ M`, `MAT READ A(M,M)` reads a square matrix of any "
            "size up to 20 × 20 [2] p. 52. A matrix must be first used in a MAT statement.", page="51-52"),
    E("MAT PRINT", "STATEMENT", "Prints one matrix; vectors are printed as rows.", [
        F(S(K("MAT"), K("PRINT"), P("matrix", "MATRIX_NAME"), O(L(";"))),
          {"matrix": dict(descr="A matrix or vector.")}, [("MAT_PRINT", "FULL", None)], orig="MAT PRINT A",
          descr="Followed by the 5-8 punch (;) the matrix is printed packed.")], page="51-52"),
    E("MAT", "STATEMENT", "Matrix arithmetic: sum, difference, product, multiple, zero, ones, identity, transpose, "
                          "inverse.", MAT_FORMS_3,
      notes="The matrices must have a DIM and start with element 1; a vector can stand for a matrix [2] pp. 51-52.",
      page="51-52"),
]
ENTRY_ERRORS_C = {
    "READ": [EE("NO_DATA", "No data deck after the END card."), EE("ILLEGAL_VARIABLE", "An item is not a variable.")],
    "MAT READ": [EE("DIMENSION_TOO_LARGE", "More than the limits of [2] p. 51.")],
}
EXAMPLES_C = {
    "EQU": [X("Equal", "10 READ A\n20 IF A EQU 2 THEN 50\n30 PRINT 'NO'\n40 STOP\n50 PRINT 'YES'\n60 END\n2", "YES",
              "The last card is the data deck.")],
    "LSS": [X("Less than", "10 IF 1 LSS 2 THEN 40\n20 PRINT 'NO'\n30 STOP\n40 PRINT 'YES'\n50 END", "YES")],
    "LQU": [X("Less than or equal", "10 IF 2 LQU 2 THEN 40\n20 PRINT 'NO'\n30 STOP\n40 PRINT 'YES'\n50 END", "YES",
              "Same as `IF 2 <= 2` on the Teletype. Written by Claude from the rule of the relation, not run yet.")],
    "GRT": [X("Greater than", "10 IF 3 GRT 2 THEN 40\n20 PRINT 'NO'\n30 STOP\n40 PRINT 'YES'\n50 END", "YES",
              "Same as `IF 3 > 2` on the Teletype. Written by Claude from the rule of the relation, not run yet.")],
    "GQU": [X("Greater than or equal", "10 IF 2 GQU 2 THEN 40\n20 PRINT 'NO'\n30 STOP\n40 PRINT 'YES'\n50 END", "YES",
              "Same as `IF 2 >= 2` on the Teletype. Written by Claude from the rule of the relation, not run yet.")],
    "NQU": [X("Not equal", "10 IF 1 NQU 2 THEN 40\n20 PRINT 'NO'\n30 STOP\n40 PRINT 'YES'\n50 END", "YES",
              "Same as `IF 1 <> 2` on the Teletype. Written by Claude from the rule of the relation, not run yet.")],
    "PRINT": [X("Label in single quotes", "10 PRINT 'SQUARE ROOT OF 2 =' SQR(2)\n20 END", "SQUARE ROOT OF 2 = 1.41421")],
    "READ": [X("Data deck", "10 READ A, B\n20 PRINT A + B\n30 END\n3, 4", "7", "The data card follows END.")],
    "PAGE": [X("Two pages", "10 PRINT 'FIRST'\n20 PAGE\n30 PRINT 'SECOND'\n40 END", None)],
    "MAT READ": [X("Square matrix of any size", "10 DIM A(20,20)\n20 READ M\n30 MAT READ A(M,M)\n40 MAT PRINT A\n50 END\n"
                                                "2, 1, 2, 3, 4", None, manual=True, page="52")],
    "MAT PRINT": [X("Packed", "10 DIM A(3,3)\n20 MAT A = IDN(3)\n30 MAT PRINT A;\n40 END", None)],
    "MAT": [X("Inverse", "10 DIM A(2,2), B(2,2)\n20 MAT READ A(2,2)\n30 MAT B = INV(A)\n40 MAT PRINT B\n50 END\n"
                         "2, 0, 0, 4", None, form=9)],
}
REFERENCES_C = [("MAT READ", "MAT", "SEE_ALSO"), ("MAT PRINT", "MAT", "SEE_ALSO"), ("PAGE", "PRINT", "SEE_ALSO")]
OPEN_QUESTIONS_C = [
    "Card BASIC: how is the power written on the "
    "cards? The table s2 of the compiler [7] has the up arrow (code 47, 11-8-7 by the zone + row reading), but the "
    "manual does not say. Are the other limits (constants, GO TO) those of the Teletype version?",
]
TABLES_C = [
    ("CHARACTER_CODES", "TO_DO", "The rows shown are inherited from the Teletype version. On the cards: single quote "
                                 "for the double quote, multiple punch 5-8 for the semicolon [2] p. 50. The card codes "
                                 "are in card_code (from the table s2 of the compiler [7], punches INFERRED); the codes "
                                 "of the printer are not entered (no source)."),
    ("KEYBOARD_CODES", "NOT_APPLICABLE", "No keyboard: punched cards. The keyboard rows of the core are REMOVEd."),
    ("ERRORS", "COMPLETE", "The messages of appendix A of [2] pp. 53-54; none is marked as Card BASIC only. Not tied to a statement: ILLEGAL INSTRUCTION, ILLEGAL LINE NUMBER, PROGRAM TOO LONG, and TOO MUCH DATA (there is no DATA statement: the data are a deck of cards)."),
    ("OPERATOR_PRECEDENCE", "COMPLETE", "As in the 2nd edition; relations as three-letter words."),
    ("VARIABLE_LAYOUT", "TO_DO", "Not documented."),
    ("PROGRAM_LAYOUT", "TO_DO", "A deck of cards, one statement per card."),
    ("MUSICAL_NOTES", "NOT_APPLICABLE", "No sound."),
    ("CONTROL_STRUCTURES", "PARTIAL", 'As in the 2nd edition, whose FOR comes from the listing of the Teletype compiler [7]: the Card BASIC compiler itself is not documented.'),
]


# =====================================================================
# Teletype ASR-33: character codes and glyphs
# =====================================================================
# The terminals were Teletype ASR-33 (and 35): a 64-character set, codes 32-95 of ASCII-1963, upper case
# only (94 = up arrow, 95 = back arrow). Printing was mechanical, so there are no original glyphs: these
# 16x16 bitmaps are a RECONSTRUCTION, rasterized from the TrueType font "TeleType ASR 33 UK" (c) 2015
# David Bonham (data/sources/dartmouth/teletype.ttf), drawn from photographs of faded Teletype listings. The font's
# pound sign (its glyph 0x60) is the only glyph of the UK variant: the UK print head printed the pound
# sign where the US head printed $ (code 36). Rasterization: all glyphs at one scale, the band from the
# highest to the lowest ink mapped to rows 1-14 (16x16) or 1-21 (24x24), each glyph centred horizontally,
# box filter, ink > 45 %.
GLYPH_SIZE = 24                   # 16 or 24: which of the two rasterizations is entered
POUND = 163                       # key of the pound sign (glyph 0x60 of the font) in the dicts below
CHARSET = dict(code="ASR33", name="Teletype ASR-33, US print head (reconstruction)", language="us",
               width=GLYPH_SIZE, height=GLYPH_SIZE,
               description="Reconstruction: the ASR-33 printed with a type cylinder, so these bitmaps are rasterized "
                           "from the TrueType font \"TeleType ASR 33 UK\" (c) 2015 David Bonham, drawn from "
                           "photographs of Teletype listings. 64 glyphs, codes 32-95 of ASCII-1963, no lower case.")
CHARSET_UK = dict(code="ASR33_UK", name="Teletype ASR-33, UK print head (reconstruction)", language="uk",
                  width=GLYPH_SIZE, height=GLYPH_SIZE,
                  description="Variant of the US set: the pound sign in place of $ (code 36); the other glyphs "
                              "are inherited. Reconstruction from the same font, made for the ICL 2903 emulator, "
                              "which imitates an ASR-33 with a UK print head.")
ASR33_GLYPHS_16 = {
    32: "0000000000000000000000000000000000000000000000000000000000000000",
    33: "0000018003C003C003C0038003C003C003800180018003C003C003C000800000",
    34: "000000200E700E700E700E700E20000000000000000000000000000000000000",
    35: "0000000000B001B001B0016007F002600FF00FE006800D800F80090000000000",
    36: "0000010007E00FF00D900D800F8007E001F003B8019801B81FF00FE000800000",
    37: "000000600FF01B2019601F4006C001800100032007F80ED80CF80CF808000000",
    38: "0000008003E003600360036003C007800F981DF81CF01FF00FF8079804000000",
    39: "0000000003C003C003C003C00180008000000000000000000000000000000000",
    40: "0000004000E001C0038003000600060007000700038001C001E000C000000000",
    41: "000006000700038001C000C0006000E000E000E000C001C00380070006000000",
    42: "000000000000018001801DB80FF003E00FF01FF8099001800180000000000000",
    43: "0000000000000180018003800FB81FF81FF80380038003800000000000000000",
    44: "0000000000000000000000000000000000C001E000E000E007C0078002000000",
    45: "0000000000000000000000000FF81FF81FF80820000000000000000000000000",
    46: "0000000000000000000000000000000000000000018003C00180000000000000",
    47: "0000001000380038007000E001E001C00380070007000E001E001C0008000000",
    48: "000003C007E007E00E700E700E6006600E20067004700E700FE003C000000000",
    49: "00000100038003C0018001800180018001800180018001C003C007E003800000",
    50: "0000000007E00EF01C3018301830007001E007800E0008101FF80FF000000000",
    51: "000001C007E00F700C300030007000700070003808381C380FF007E001800000",
    52: "00000180018001900330073806300E301C301C383FFC1FF80078007C00100000",
    53: "000002400FF00FE00C000C000FE00FF000700038003818301FF00FE001800000",
    54: "0000004001C0078006000C000FE01FF01C30181818180C300FF007E000400000",
    55: "00000FF00FF00C700870006000E000C001C00180018001800380038001000000",
    56: "0000018007D00D3018700C600EE00FE00D701C3018381C380FF007E003800000",
    57: "0000018007E00F700C30183808180C3007F003F0007000E003C0078000000000",
    58: "0000000000000000018003C003C001C00000018003C003C003C0018000000000",
    59: "0000000001C001E001E001C0000000C001C001E001E007C00780060000000000",
    60: "000000000000001801F807F01F801C001F8007E000F800380000000000000000",
    61: "000000000000000000000FF00FF000000FF00FF0000000000000000000000000",
    62: "00000000000008000F000FC003F000F000F003E00F800F000000000000000000",
    63: "0000010007E00FF00C700830007000E001C001800000000001C001C001800000",
    64: "0000018007E00EF00C3019D01FF01A701E781FF01FF00C000EE007E001000000",
    65: "00000000018003C003C0066004200C300C301FF01FF018381C383C3C08180000",
    66: "000000001FF01EF80C180C180C180FF80FF80C180C1C0C1C1EF83FF007C00000",
    67: "0000008007F00E700C300C100C001C00180018000C180C380FF007E003C00000",
    68: "000000801FE01EF00C380C180C180C1C0C1C0C180C180C381FF01FE014000000",
    69: "000000F01FF80C380C080C000DC00FC00FC00C800C080C181FF81FF800000000",
    70: "00000FE03FF81D3C0C000C800FC00FC00FC00CC00C000C001C001E0004000000",
    71: "0000010007F006700C3008101800087008F81C381C380C380FF807F800D00000",
    72: "00001C383C7C1C3C1C381C380FF80FF81F701C381C381C383E3C3C3C00180000",
    73: "000003C007E007C00180018001800180018001800180018007E007F002C00000",
    74: "000000000078007800300030003000300C301C301C300E700FE007C000000000",
    75: "000000301C3808380C600CC00DC00FC00FE00CE00C700C303C781C7C00000000",
    76: "000010001E001C000C000C000C000C000C000C000C180EFC3FFC1FF800000000",
    77: "0000000038181C781E781E781BD81BB811981998181818183C383C7C10180000",
    78: "000018001C3C1E381E181F181B18199819D819D81CF81C781C781E3000000000",
    79: "000007E00FF01818081808180810181018181C18181818181FF80FF007E00000",
    80: "000008401FF01FF81C380C180C1C0CF80FF00FE00C000C001C003E0000000000",
    81: "0000018007E00CF0183018301830183010381B9019F80CF00FF807F801900000",
    82: "000000001FE01FF01C30081008300FF00FE00860082008301C381C3C00000000",
    83: "0000000007F00EF00C200C000E0007C001F00030001808300FF00FE008800000",
    84: "000006001FF81FF81998018001800180018001800180018003C007C001000000",
    85: "000000103C3C1C3818181818081808181818181818180C300FF007E000000000",
    86: "000000083E7C1E3C0C180C180C380E3006300770076003E003C001C000000000",
    87: "000000003C3C1C381818183018100DB00DB00FF00FF007F006E0066000000000",
    88: "000018103C3C1C38066007E001C0018003C0026004600C301C383C3800000000",
    89: "000000003C3C1C3C0C78067007E003C0018001800180018003C003C001800000",
    90: "000000A00FE01FF018E001C001800300060006000C181C381FF81FF800200000",
    91: "0000008007E007C00600060006000600070006000600060007E007E001800000",
    92: "000008001C000C000E0007000780038001C000E000E000700078003800000000",
    93: "0000070007E003E00060006000600060006000600060006007E007E002800000",
    94: "00000000018003C007E007E0018001800180018001C001800000000000000000",
    95: "0000000000000000000006000F201FF80FF00600000000000000000000000000",
    163: "000003000FC0084008000C0006000780070003000F001F001FF80FF000400000",
}
ASR33_GLYPHS_24 = {
    32: "000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000",
    33: "000000000000003C00007E00007E00007E00007C00007C00003C00007E00007C00007C00007C00003C00003800001800003C00007E00007E00007E00007C00003C00000000000000",
    34: "00000000000001C1C007E7C007C3E007C3C003C7C003C3C003C7C003C180018100000000000000000000000000000000000000000000000000000000000000000000000000000000",
    35: "000000000000000000001CC0001DC000198000398000198000338001FFE0007F8000670003FF8007FF8003FF0001CC0003DC00039C0003FC00033800011000000000000000000000",
    36: "000000000000003C0000FF0003FF8007FBC003B8C007380007B80003F80001FC0000FF80003F800039E00038E00038E00038E00639E007FFC007FF8001FE00001C00000000000000",
    37: "000000000000027B8003FFC007F7800621800E33000F770007F60003DE00001C00001C000038000070000073C000EFE001EEE001CE7003CEF003CFE0038FE0020280000000000000",
    38: "000000000000001C00003F00007F80007380007380007380007700007F0000FE0001FC0007F86007DCF0071FF00707C00F9F8007DFC007FFF003FDF000F060008000000000000000",
    39: "000000000000001800007E00007E00007E00007E00003E00003C00003C00001C00000C00000000000000000000000000000000000000000000000000000000000000000000000000",
    40: "000000000000000200001F00001F00003E0000380000700000700000E00000E00000E00000E00000F00000F000007800007C00003F00003F00001F00000E00000200000000000000",
    41: "00000000000000E00000F000007800003C00001E00001E00000E00000700000700000700000700000F00000F00000E00001E00003E00007C0000F80001F00000C000000000000000",
    42: "0000000000000000000000000018000038000018000718E007D9E003FFE001FF80007F0000FF8007FFE007DBE00718E0003C00003800003800000000000000000000000000000000",
    43: "000000000000000000000000000000003800003C00003C00007C0001FC0007FFF00FFFF007FFF0007C00003C00003C00007C00003C00003000000000000000000000000000000000",
    44: "000000000000000000000000000000000000000000000000000000000000000000000000000400001F00001F80000F80000F00001F0000FF0000FE0001F80000F000000000000000",
    45: "00000000000000000000000000000000000000000000000000000003FFE007FFE00FFFF007FFF003FFE0010000000000000000000000000000000000000000000000000000000000",
    46: "000000000000000000000000000000000000000000000000000000000000000000000000000000000000001000003C00003E00003E00003C00001C00000000000000000000000000",
    47: "0000000000000000400000E00001E00003E00003C0000780000F80001F00001E00003E00007C0000F80000F00001F00003E00003E00007C000078000070000030000000000000000",
    48: "000000000000007E0000FF0001FF8001E78003C78001C78001C38001C38001C38001C38001C38001838001C78001C78001C3C001C3C001FF8001FF00007E00001800000000000000",
    49: "000000000000001800003C00007E00007C00003C00001C00003C00001C00001C00001C00003C00003C00003C00003C00003C00003C00007E00007F0000FF00007E00000000000000",
    50: "00000000000000180000FE0001FF8003C7C00781C00701C00601E00701E00001E00003C0003F8000FF0001F00003C0000380000700E007FFE007FFE003FFE0013900000000000000",
    51: "000000000000007E0000FF8001FFC003C3C00380C00000C00001C00003C00007C00007800007C00001E00001E00300E00780E00781E007FFC003FFC000FF80003C00000000000000",
    52: "000000000000001800003C000038000038C00079E000F1E000F0E001E1E003C1E003C1E00780E00F81E00FC1E00FFFF00FFFF80FEBE00003F00007F00003F0000060000000000000",
    53: "000000000000007F8001FFC003FFC003800003000003000003880003FF0003FF800397C00003C00001E00001E00000E00601E00703C007FFC003FF8003FF00007E00000000000000",
    54: "000000000000000E00003E00007E0000F80001E00001C00003800003FF0007FF8007C7C00781C00700E00700E00700E00700E00381C003F7C001FF8000FF00004E00000000000000",
    55: "00000000000003FFC003FFE007FFC00783C00703C0020780000780000F00000F00000E00001E00001C00001C00003C00003800003800003800007800003800003000000000000000",
    56: "00000000000000FC0001FEC003FFC00381C00703C007038007078003CF0003FF0001FF8003B7C00781C00700E00700E00700E00781E003FFC003FFC001FF80007E00000000000000",
    57: "000000000000007C0001FF0003FF8003D3C00781C00700E00700E00700E00301E00383E001FFC001FFE0007FC0000380000F80001F00003F0000FC0001F80000E000000000000000",
    58: "000000000000000000000000000000000000003C00007E00007E00007E00007E00003C00000000000000001800003E00007E00007E00007E00007C00003800000000000000000000",
    59: "000000000000000000001E00001F00003F00003F80003F00001E00000C00000000001E00003F00003F00003F00001F00003E0000FC0001FC0001F000008000000000000000000000",
    60: "0000000000000000000000000000600000F0000FF0007FE001FF4007FC000FC0000F80000FF00003FE0000FF80001FF00003F00001E0000000000000000000000000000000000000",
    61: "00000000000000000000000000000000000000000000000003FFC003FFC00001800000000136C003FFC003FFC0000000000000000000000000000000000000000000000000000000",
    62: "00000000000000000000000000000003800003E00003F80001FF00007F80001FC00007E0000FE0001FC000FF0003FC0003F00003E000018000000000000000000000000000000000",
    63: "00000000000000300000FE0001FF8003FFC003C3C00381C00103C0000780000FC0001F80001F00001C00001C00001800000000001000003E00003E00003E00003C00000000000000",
    64: "000000000000003C0000FF0001FF8003C3C00301C0031CC0073EE007FFE006F7E00667C006C7E007E7E007FFC0077FC0071C0003810003C78001FF8000FF00007C00000000000000",
    65: "000000000000001000003800003C00007E0000EE0000E70001C3000183800181800183C00301C00301C007FFC007FFE0071BE00700E00700F00F81F01F83F80F01F0000000000000",
    66: "0000000000000300000FFF800FFFE00788E00300700380700380700380F003B1E003FFE003FFE00383F00300700300780380700700700F41F00FFFE00FFFC00FFF80000000000000",
    67: "000000000000000C0000FFC001FFC003C3E00381E00300E00700000700000700000700000700000700000700400780E00781E00381E003E7C001FF8000FF80007E00000000000000",
    68: "00000000000001DE000FFF800FFF800701E00701E00700600380700700700380700380700380700380700380700380700780E00783E007FFC00FFF800FFF0007E000000000000000",
    69: "00000000000007FFC00FFFE00FDFF00300F0038060038000038800039E0003FE0003FE0003DE00038E000384000380200380700380700FFFF00FFFF00FFFE0020080000000000000",
    70: "0000000000000FFFC00FFFF00FFFF00F80F0078060038000038C0003BE0003FE0003FE0003FE00039E000784000380000380000780000FC0000FC0000FC000058000000000000000",
    71: "000000000000003F8000FFC001FFC001C3C00381C00300C00300000700000701000307C0030FE00707E00700E00780E00781E00381E003E7E001FFE000FFE0007EC0000000000000",
    72: "0000000000000F81F01F83F81F83F80781F00700E00781E007C1E0037FE007FFE003FFE007F7E00781E00781E00781E00781E00781F00FC3F01FC3F81F81F00700F0000000000000",
    73: "000000000000007F0000FF0001FF0000FE00003C00003800003800003800003C00003800003800003800003C00003C00003C00007C0000FF0001FF8001FF8000FF00000000000000",
    74: "0000000000000001000003E00003F00003E00001C00001C00001C00001C00000C00000C00381C00781C007C1C007C1C00741C007C7C007FFC001FF00007C00000800000000000000",
    75: "0000000000000681E00F83F00F83F00303C0030780038F80030E00031E0003BE0003FE0003F70003C7000387000387800383C00703E00F83F00FC3F00783F0010060000000000000",
    76: "0000000000000FC0000FC00007C00007800003800003800003800003800003800003C00003800003800003800003807003C07807FFF00FFFF01FFFF007FFF0000000000000000000",
    77: "0000000000000A00000E00F00F01F00F83E00F83E007C7E00EE7E00EEFE00E7EE00E7CE00E3C600E3C600E1CE00E08E00600E00F00E00F01E01FC3F81F83F80601E0000000000000",
    78: "0000000000000F00D00F83F00FC1F007E0F007E0E007F07006F8F00778F00738F0061CF0071CF0061EF0071EF0070FE00707F00787E00FC3E00FC3E00FC1C0000000000000000000",
    79: "00000000000001FF8003FFC007AFE00700E00600600200E00700E00700E00600E00780E00700E00700E00780E00700E00700E00700E00799E003FFE003FFC001FF80000000000000",
    80: "00000000000007FE000FFFC00FFFE00FFFF00F01F00300F00380700380F80381F003A7F001FFC003FFC003A7000380000780000700000F80000FC0000FC000068000000000000000",
    81: "000000000000007C0000FF0001FF800387C00701C00701C00601C00601C00E01E00600E00600E00E79E00678E0063DE0061FC0078FC003EFC003FFF001FFF0003FE0000000000000",
    82: "0000000000000C00000FFF000FFF000FFFC00701C00300E00300E00301E00307C003FF8003FF0003DF000303000303000301800301C00781E00F81F00F81F8020020000000000000",
    83: "00000000000000180000FF8001FFC003C7C003818003800003800003C00001FC0000FF00003F800003C00001C00000E00000E00301C007FFC007FF8007FF00023C00000000000000",
    84: "00000000000003FAC007FFE00FFFE00FFFF00E3CF0063860003C00001C00001800001800003800003800003800003800003800003800007E0000FE0000FE00003000000000000000",
    85: "0000000000000F00F01FC3F80F81F80701F00700E00700E00700E00700E00700E00700E00700E00700E00700E00700E00780E00380C003F7C001FF8001FF00003000000000000000",
    86: "0000000000000700E00FC3F81FC3F807C1F80380E00380E00380E00380E00381E003C1C001C3C001E3C001F7C000E78000FF80007F00007F00007E00003C00001800000000000000",
    87: "0000000000000000600F81F00FC3F80F81F00700E00700E00701E00710E00711C00339C0033CC003FDC003FFC003FFC001FFC001EF8001FF8001EF8000E700004200000000000000",
    88: "0000000000000F81E00F81F80F81F001C1C001E38000E78000F600001E00001C00003C00003E00007E0000E70000C3800183800381C00F00E00F81F01F81F00501F0000000000000",
    89: "0000000000000400C00F81F01F83F80F83F00783E003C3C001E78000FF0000FF00007E00003C00003C00001C00003C00001C00001800003C00007E00007E00003E00000000000000",
    90: "000000000000001F8003FF8007FF8007FF80070780021F00001E00003C0000780000700000E00001C00001C0000380200780E00781E007FFF007FFF007FFE00753C0000000000000",
    91: "00000000000000380000FF0000FF0001FE0000E00000E00000E00000E00000E00000E00000E00001E00000E00001E00000E00001E00000FF0000FF8000FF00003C00000000000000",
    92: "00000000000003000007800007800003C00003C00001E00001F00000F800007800007C00003E00001F00000F000007800007C00007E00003E00001E00000E0000000000000000000",
    93: "00000000000000FE0000FF0000FF80006F00000780000700000700000700000780000700000700000700000700000700000700000700007F0001FF0000FF0000EE00000000000000",
    94: "000000000000000000001000003C00007E0000FF8001FF0000FF00003D00003C00003C00003C00001C00003C00003C00003C00001C00000800000000000000000000000000000000",
    95: "00000000000000000000000000000000000000000000000001C00003E00007FFC007FFE003FFE003E08001C000004000000000000000000000000000000000000000000000000000",
    163: "00000000000000F80001FE00030F0002030003000003000001800001C00001F00001F80001F80000300000300001F00003F00007780007FBE007FFE001FFC0014F80000000000000",
}
ASR33_GLYPHS = ASR33_GLYPHS_16 if GLYPH_SIZE == 16 else ASR33_GLYPHS_24
GLYPH_NAMES = {32: "Space", 94: "Up arrow", 95: "Back arrow"}
GLYPH_UNICODE = {94: ("\u2191", "UPWARDS ARROW"), 95: ("\u2190", "LEFTWARDS ARROW")}
# Codes the 4th edition lists in the table of CHANGE [4] p. 68.
CONTROL_CODES = {4: ("EOT", "End of transmission"), 7: ("BELL", "Rings the bell of the Teletype"),
                 10: ("LF", "Line feed"), 13: ("CR", "Carriage return"), 127: ("RUB-OUT", "Tape use only")}
# The labels of the manual that differ from the standard ASCII abbreviation. The standard names of the
# control codes are not copied here: they come from the table ascii_control (data/base.sql), shown because
# the GE machines have char_encoding ASCII; the first item of each tuple below is only a reminder.
MANUAL_LABELS = {"BELL", "RUB-OUT"}
# What the ASR-33 itself does with the codes that print nothing (information supplied by the editor; DC2
# and DC4 from the Teletype manual read by the database chat, which is authoritative).
TTY_CONTROL = {
    4: ("EOT", "Acts only through the optional function contacts", "Ignored by a standard ASR-33; machines with the "
       "optional function contacts behind the printer can drive an external relay with it."),
    5: ("ENQ (WRU)", "Starts the answerback drum", "[[CTRL]] + [[E]], \"Who Are You\": the answerback drum, if fitted, sends "
       "up to 20 coded characters; on some machines it also stops the tape reader."),
    7: ("BEL", "Rings the bell", "[[CTRL]] + [[G]]."),
    10: ("LF", "Line feed", "[[LINE FEED]] ([[CTRL]] + [[J]]): moves the paper up one line, the carriage stays where it is."),
    13: ("CR", "Carriage return", "[[RETURN]] ([[CTRL]] + [[M]]): moves the carriage back to column 1 without moving the paper."),
    17: ("DC1 (X-ON)", "Starts the tape reader", "[[CTRL]] + [[Q]], TAPE ON."),
    18: ("DC2", "Starts the tape punch", "TAPE PUNCH ON: the punch perforates what is printed (Teletype manual, read "
         "by the database chat)."),
    19: ("DC3 (X-OFF)", "Stops the tape reader", "[[CTRL]] + [[S]], TAPE OFF."),
    20: ("DC4", "Stops the tape punch", "TAPE PUNCH OFF (Teletype manual, read by the database chat)."),
    127: ("RUB-OUT", "Punched with all holes, ignored by the printer", "DEL: punched on tape with all holes, to "
          "cancel a wrong character; the printer and the carriage ignore it."),
}
TTY_IGNORED = {
    0: "NUL: ignored by the printer and the carriage, punched on tape with no data holes; often sent after CR as "
       "padding, to give the carriage time to return.",
    8: "BS: the ASR-33 has no backspace mechanism; ignored.",
    9: "HT: the ASR-33 has no tabulation mechanism; ignored.",
    11: "VT: the ASR-33 has no vertical tabulation; ignored, unless the optional function contacts use it.",
    12: "FF: the ASR-33 has no form feed; ignored.",
}


# ---------------------------------------------------------------------
# Keyboard codes of the Teletype Model 33 (ASR-33), non-parity keyboard [SRC_TTYKB]
# ---------------------------------------------------------------------
# How the keyboard builds the code (5.21-5.28 and figure 3): SHIFT inverts code element 5 (bit $10), CTRL
# clears element 7 (bit $40) and mechanically blocks every key whose code has element 6 set (bit $20: digits,
# punctuation, space, RUBOUT); the keys of figure 3 locked out by SHIFT send nothing with it. Rows are written
# only for the combinations that send a code. The eighth bit is always marking on a non-parity keyboard (note 4):
# the code recorded is the 7-bit one. Not entered: hw_x/hw_y (the keyboard is a mechanical codebar, not a matrix).
TTYKB = "[Teletype 33 Keyboard, 574-121-100TC] "


def tty_key_rows(layer_id):
    rows = []

    def add(key, modifier, code, notes=None, is_modifier=0, machine_id=None):
        r = dict(id=ID + 3000 + len(rows), layer_id=layer_id, key=key, modifier=modifier, code=code, is_modifier=is_modifier,
                 notes=(TTYKB + notes) if notes else TTYKB.strip())
        if machine_id is not None:
            r["machine_id"] = machine_id
        rows.append(r)

    shifted_letter = {"K": 0x5B, "L": 0x5C, "M": 0x5D, "N": 0x5E, "O": 0x5F, "P": 0x40}
    for ch in "ABCDEFGHIJKLMNOPQRSTUVWXYZ":
        c = ord(ch)
        add(ch, None, c)
        add(ch, "CTRL", c - 0x40, "CTRL + letter: control code %d." % (c - 0x40))
        if ch in shifted_letter:
            sc = shifted_letter[ch]
            add(ch, "SHIFT", sc, "SHIFT + %s gives the character printed above the key." % ch)
            add(ch, "SHIFT + CTRL", sc - 0x40 if sc >= 0x40 else sc, "Note 7: SHIFT + CTRL + %s." % ch)
    for ch in "123456789":
        add(ch, None, ord(ch))
        add(ch, "SHIFT", ord(ch) - 0x10)
    add("0", None, 0x30, "SHIFT and CTRL are both locked out on this key.")
    # key legend, code unshifted, code shifted
    for ch, plain, shifted in ((":", 0x3A, 0x2A), ("-", 0x2D, 0x3D), (";", 0x3B, 0x2B), (",", 0x2C, 0x3C),
                               (".", 0x2E, 0x3E), ("/", 0x2F, 0x3F)):
        add(ch, None, plain)
        add(ch, "SHIFT", shifted)
    add("SPACE", None, 0x20, "SHIFT and CTRL are both locked out on this key.")
    add("RETURN", None, 0x0D, "Dedicated key: the same code as [[CTRL]] + [[M]].")
    add("LINE FEED", None, 0x0A, "Dedicated key: the same code as [[CTRL]] + [[J]].")
    add("ESC", None, 0x1B, "The ESC key (note 6); also [[SHIFT]] + [[CTRL]] + [[K]].")
    # The names that the manuals give to the keys of the line editor (a printable code is shown by the site with the name of a row
    # of its own machine and with no modifier, key_label_of): ALT MODE (125) and the left arrow (95), one row for each machine.
    for _mid in (GE225, GE235, GE635):
        add("ALT MODE", None, 0x7D, "Note 5: on non-parity keyboards the ALT MODE key generates this code, which is "
            "not ESC ($1B). ALT MODE was the name of code $7D in ASCII-1963.", machine_id=_mid)
        add("\u2190", None, 0x5F, "The left arrow of the manuals [1] p. 16, [2] p. 16: the character printed above the O key, "
            "so the same code as SHIFT + O; it erases the last character typed.", machine_id=_mid)
    add("RUBOUT", None, 0x7F, "Printed DELETE on the keyboard of figure 12. Blocked by CTRL.")
    add("REPT", None, None, "Repeats the character being sent while it is held; no code of its own (5.16).")
    add("BREAK", None, None, "Opens the line (a long space), no code (5.15).")
    add("HERE IS", None, None, "Starts the local answerback of the typing unit; no code is sent by the keyboard (5.17).")
    add("SHIFT", None, None, "Two keys: inverts code element 5.", is_modifier=1)
    add("CTRL", None, None, "Clears code element 7 and blocks the keys with element 6 set.", is_modifier=1)
    return rows


def key_remove_rows(layer_id, core_rows, base_id):
    """REMOVE of every keyboard row of the core (Card BASIC: no keyboard, punched cards)."""
    return [dict(id=base_id + k, layer_id=layer_id, key=r["key"], modifier=r["modifier"], operation="REMOVE",
                 redefines_id=r["id"]) for k, r in enumerate(core_rows)]


def glyph_rows(charset_id):
    import unicodedata
    for code in range(32, 96):
        u, uname = GLYPH_UNICODE.get(code, (chr(code), unicodedata.name(chr(code))))
        yield dict(charset_id=charset_id, code=code, bitmap=ASR33_GLYPHS[code], unicode=u, unicode_name=uname,
                   name=GLYPH_NAMES.get(code), notes="Reconstruction from a TrueType font, not an original bitmap.")


def character_code_rows(layer_id, base_id, manual, redefines=None):
    """Codes 0-127, all MANUAL. In the core: what the Teletype ASR-33 does with each code (TTY_CONTROL,
    TTY_IGNORED, source [10] for the 64 characters). In the 4th edition (manual=True): only the codes of the
    table of CHANGE [4] p. 68, as REPLACE of the core rows."""
    for code in range(128):
        listed = 32 <= code <= 95 or code in CONTROL_CODES
        if manual and not listed:
            continue
        r = dict(id=base_id + code, layer_id=layer_id, code=code, evidence="MANUAL")
        if redefines:
            r.update(operation="REPLACE", redefines_id=redefines + code)
        if 32 <= code <= 95:
            r.update(kind="PRINTABLE", screen_code=code)
            if code == 95:
                r["notes"] = "Back arrow: \"useful on output\" [4] p. 68 (underscore in later ASCII)."
            elif code == 94:
                r["notes"] = "The power operator (circumflex in later ASCII)."
        elif manual:
            name, action = CONTROL_CODES[code]
            r.update(kind="CONTROL", action=action)
            if name in MANUAL_LABELS:
                r["notes"] = f"Called {name} in the table of [4] p. 68."
        elif code in TTY_CONTROL:
            name, action, notes = TTY_CONTROL[code]
            r.update(kind="CONTROL", action=action, notes=notes)
        elif 96 <= code <= 126:
            r.update(kind="UNUSED", notes="Not on the ASR-33: no lower case, no ` { | } ~ [10]. What the printer does "
                                          "when it receives them is not stated; on some Teletypes these codes duplicate "
                                          "the upper-case ones [4] p. 68.")
        else:
            r.update(kind="UNUSED", notes=TTY_IGNORED.get(code, "Ignored by the ASR-33: no printing, no carriage "
                                                                 "movement."))
        yield r


# Programs distributed with the DTSS-Win simulator [8] (BAS* test programs and LIB), unchanged except
# for ^ written as ↑ and the indentation removed. Not run yet: to verify.
EXAMPLES_1.setdefault('ABS', []).extend([
    X('Absolute values', '10 FOR N = -10 TO 10 STEP 2\n15 LET X = N/3\n20 PRINT X, ABS(X)\n30 NEXT N\n40 END', None, 'From the DTSS-Win simulator files (BASABS).', manual=True, src=SRC_DTSSWIN, page='BASABS'),
])
EXAMPLES_1.setdefault('ATN', []).extend([
    X('Arc tangent in degrees', '10 LET P1 = 3.14159265\n20 FOR T = -5 TO 5\n30 PRINT ATN(T)*180/P1\n40 NEXT T\n50 END', None, 'From the DTSS-Win simulator files (BASATN).', manual=True, src=SRC_DTSSWIN, page='BASATN'),
])
EXAMPLES_1.setdefault('COS', []).extend([
    X('Table of cosines', '10 LET P = 3.14159265\n20 FOR D = 0 TO 180 STEP 10\n30 PRINT D, COS(D*P/180)\n40 NEXT D\n50 END', None, 'From the DTSS-Win simulator files (BASCOS).', manual=True, src=SRC_DTSSWIN, page='BASCOS'),
])
EXAMPLES_1.setdefault('EXP', []).extend([
    X('Table of exponentials', '10 FOR X = -1 TO 1 STEP .5\n20 PRINT X, EXP(X)\n30 NEXT X\n40 END', None, 'From the DTSS-Win simulator files (BASEXP).', manual=True, src=SRC_DTSSWIN, page='BASEXP'),
])
EXAMPLES_1.setdefault('FOR...TO...STEP', []).extend([
    X('Simple loop', '10 FOR I = 1 TO 3\n20 PRINT I\n30 NEXT I\n40 END', '1\n2\n3', 'From the DTSS-Win simulator files (BASFOR).', manual=True, src=SRC_DTSSWIN, page='BASFOR'),
    X('Approximate pi', '100 REM PIE\n110 READ D\n120 DATA 10\n130 LET S = 1\n140 LET N = 6\n150 FOR I = 1 TO D\n160 LET X = S/2\n170 LET Y = 1 - SQR(1 - X*X)\n180 LET S = SQR(X*X + Y*Y)\n190 LET N = 2*N\n200 LET P = N*S/2\n210 PRINT I, P\n220 NEXT I\n230 END', None, 'From the DTSS-Win simulator files (LIB/PIE).', manual=True, src=SRC_DTSSWIN, page='LIB/PIE'),
])
EXAMPLES_1.setdefault('NEXT', []).extend([
    X('Nested loops', '10 FOR X = 1 TO 5 STEP 3\n30 FOR Y = 1 TO X\n40 PRINT X, Y\n50 NEXT Y\n60 NEXT X\n70 END', None, 'From the DTSS-Win simulator files (BASLOP).', manual=True, src=SRC_DTSSWIN, page='BASLOP'),
])
EXAMPLES_1.setdefault('IF...THEN', []).extend([
    X('Jumps in a loop', '10 FOR I = 1 TO 2\n20 IF I = 1 THEN 50\n30 PRINT "TWO"\n40 GOTO 60\n50 PRINT "ONE"\n60 NEXT I\n70 END', 'ONE\nTWO', 'From the DTSS-Win simulator files (BASNFO).', manual=True, src=SRC_DTSSWIN, page='BASNFO'),
])
EXAMPLES_1.setdefault('PRINT', []).extend([
    X('Print an integer', '10 PRINT 3\n20 END', '3', 'From the DTSS-Win simulator files (BASPRT).', manual=True, src=SRC_DTSSWIN, page='BASPRT'),
    X('Quadratic equation', '5 PRINT "QUADRATIC EQUATION"\n6 PRINT\n10 READ A, B, C\n20 LET D = B * B -4 * A * C\n30 LET S = - B / (2 * A )\n40 LET T = SQR(D) / (2 * A)\n50 IF D = 0 THEN 100\n60 IF D < 0 THEN 200\n70 PRINT A, B, C, "TWO REAL ROOTS"\n80 PRINT "ROOTS = " S + T, S - T\n90 GOTO 300\n100 PRINT A, B, C, "ONE ROOT"\n110 PRINT "ROOT =" S\n120 GOTO 300\n200 PRINT A, B, C, "COMPLEX ROOTS"\n210 PRINT "REAL PART=" S, "IMAGINARY PART=" T\n300 PRINT\n310 GOTO 10\n400 DATA 1, -2, -3, 1, -4, 4, 1, 0, 2\n999 END', None, 'From the DTSS-Win simulator files (LIB/QUAD).', manual=True, src=SRC_DTSSWIN, page='LIB/QUAD'),
])
EXAMPLES_1.setdefault('RND', []).extend([
    X('Three random numbers', '10 LET T = 3\n15 FOR N = 1 TO T\n20 PRINT RND(0)\n30 NEXT N\n40 END', None, 'From the DTSS-Win simulator files (BASRND).', manual=True, src=SRC_DTSSWIN, page='BASRND'),
])
EXAMPLES_1.setdefault('SIN', []).extend([
    X('Table of sines', '10 LET P = 3.14159265\n20 FOR D = 0 TO 180 STEP 10\n30 PRINT D, SIN(D*P/180)\n40 NEXT D\n50 END', None, 'From the DTSS-Win simulator files (BASSIN).', manual=True, src=SRC_DTSSWIN, page='BASSIN'),
])
EXAMPLES_1.setdefault('SQR', []).extend([
    X('Table of square roots', '10 FOR X = 0 TO 10\n20 PRINT X, SQR(X)\n30 NEXT X\n40 END', None, 'From the DTSS-Win simulator files (BASSQR).', manual=True, src=SRC_DTSSWIN, page='BASSQR'),
])
EXAMPLES_1.setdefault('TAN', []).extend([
    X('Table of tangents', '10 LET P = 3.14159265\n20 FOR D = 0 TO 180 STEP 10\n30 PRINT D, TAN(D*P/180)\n40 NEXT D\n50 END', None, 'From the DTSS-Win simulator files (BASTAN).', manual=True, src=SRC_DTSSWIN, page='BASTAN'),
])
EXAMPLES_1.setdefault('-', []).extend([
    X('Subtraction', '10 LET S = 2 - 5\n20 PRINT S\n30 END', '-3', 'From the DTSS-Win simulator files (BASSUB).', manual=True, src=SRC_DTSSWIN, page='BASSUB'),
])
EXAMPLES_1.setdefault('INT', []).extend([
    X('Integer part of thirds', '10 FOR N = -10 TO 10 STEP 2\n15 LET X = N/3\n20 PRINT X, INT(X)\n30 NEXT N\n40 END', None, 'From the DTSS-Win simulator files (BASINT).', manual=True, src=SRC_DTSSWIN, page='BASINT'),
])
EXAMPLES_1.setdefault('LOG', []).extend([
    X('Natural and common logarithms', '10 FOR X = 1 TO 10\n20 PRINT X, LOG(X), LOG(X)/LOG(10)\n30 NEXT X\n40 END', None, 'From the DTSS-Win simulator files (BASLOG).', manual=True, src=SRC_DTSSWIN, page='BASLOG'),
])
EXAMPLES_1.setdefault('GOSUB', []).extend([
    X('Greatest common divisor', '10 PRINT "A", "B", "GCD"\n20 READ A, B\n30 LET X = A\n40 LET Y = B\n50 GOSUB 200\n90 PRINT A, B, G\n100 GOTO 20\n110 DATA 60, 90\n120 DATA 38456, 64872\n200 LET Q = INT(X/Y)\n210 LET R = X - Q*Y\n220 IF R = 0 THEN 300\n230 LET X = Y\n240 LET Y = R\n250 GOTO 200\n300 LET G = Y\n310 RETURN\n999 END', None, 'From the DTSS-Win simulator files (LIB/GCD). GCD 30 for 60 and 90, 8 for 38456 and 64872; it stops when the data run out.', manual=True, src=SRC_DTSSWIN, page='LIB/GCD'),
])
EXAMPLES_1.setdefault('RETURN', []).extend([
    X('GCD of three numbers', '10 PRINT "A", "B", "C", "GCD"\n20 READ A, B, C\n30 LET X = A\n40 LET Y = B\n50 GOSUB 200\n60 LET X = G\n70 LET Y = C\n80 GOSUB 200\n90 PRINT A, B, C, G\n100 GOTO 20\n110 DATA 60, 90, 120\n120 DATA 38456, 64872, 98765\n200 LET Q = INT(X/Y)\n210 LET R = X - Q*Y\n220 IF R = 0 THEN 300\n230 LET X = Y\n240 LET Y = R\n250 GOTO 200\n300 LET G = Y\n310 RETURN\n999 END', None, 'From the DTSS-Win simulator files (LIB/GCD3NO). The same subroutine called twice: GCD 30, then 1.', manual=True, src=SRC_DTSSWIN, page='LIB/GCD3NO'),
])
EXAMPLES_1.setdefault('DATA', []).extend([
    X('Life of a mortgage', '1 REM MORTGAGE COMOPUTER\n2 REM YEARLY INTEREST RATE\n10 DATA 0.05\n15 REM INITIAL PRINCIPAL\n20 DATA 28500\n25 REM MONTHLY PAYMENT\n30 DATA 170\n35 REM STARTING MONTH AND YEAR\n40 DATA 1, 1964\n50 READ I, P, P1, M, Y\n60 LET R = 1 + I/12\n70 PRINT "YEAR", "PRINCIPAL"\n80 PRINT Y, P\n90 LET P = P*R - P1\n100 IF P >= 0 THEN 120\n110 LET P = 0\n120 LET M = M + 1\n130 IF M > 12 THEN 160\n140 PRINT "       ",\n150 GO TO 190\n160 LET M = 1\n170 LET Y = Y + 1\n180 PRINT Y,\n190 PRINT INT(P)\n200 IF P > 0 THEN 90\n210 END', None, 'From the DTSS-Win simulator files (LIB/MORT). DATA lines interleaved with REM lines; the typing slip COMOPUTER is in the original.', manual=True, src=SRC_DTSSWIN, page='LIB/MORT'),
])
EXAMPLES_2.setdefault('PRINT', []).extend([
    X('Semicolon', '10 PRINT 2; 3\n20 END', None, 'From the DTSS-Win simulator files (BASSEM).', manual=True, src=SRC_DTSSWIN, page='BASSEM'),
    X('A list from element 0', '10 FOR I = 0 TO 10\n20 LET X(I) = I\n30 NEXT I\n40 FOR I = 0 TO 10\n50 PRINT X(I);\n60 NEXT I\n70 END', None, 'From the DTSS-Win simulator files (BASLIS). Element 0 and the default size of 10, without DIM.', manual=True, src=SRC_DTSSWIN, page='BASLIS'),
    X('Plot of the normal curve', '100 REM PLOT A NORMAL DISTRIBUTION CURVE\n110\n120 DEF FNN(X) = EXP(-(X↑2/2))/SQR(2*3.14159265)\n130\n140 FOR X = -2 TO 2 STEP .1\n150 LET Y = FNN(X)\n160 LET Y = INT(100*Y)\n170 FOR Z = 1 TO Y\n180 PRINT " ";\n190 NEXT Z\n200 PRINT "*"\n210 NEXT X\n220 END', None, 'From the DTSS-Win simulator files (LIB/NORMAL). The file writes the power as ^, the ASCII character with the code of ↑ (94). Lines 110 and 130 are empty.', manual=True, src=SRC_DTSSWIN, page='LIB/NORMAL'),
])
EXAMPLES_2.setdefault('STOP', []).extend([
    X('Compiling long expressions', '005 STOP\n010 LET X = X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X\n020 LET X = X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X\n030 LET X = X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X\n040 LET X = X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X\n999 END', None, 'From the DTSS-Win simulator files (BASTIM). A test of the compiler: STOP ends the run before the long LETs, which are only compiled.', manual=True, src=SRC_DTSSWIN, page='BASTIM'),
])
EXAMPLES_3.setdefault('INPUT', []).extend([
    X('Ask for a move', '10 PRINT "YOUR MOVE";\n20 INPUT N\n30 PRINT N\n40 END', 'YOUR MOVE?', 'From the DTSS-Win simulator files (BASINP).', manual=True, src=SRC_DTSSWIN, page='BASINP'),
    X('Guess a number', '100 REM GUESSING GAME\n110\n120 PRINT "GUESS THE NUMBER BETWEEN 1 AND 100."\n130\n140 LET X = INT(100*RND(0)+1)\n150 LET N = 0\n160 PRINT "YOUR GUESS";\n170 INPUT G\n180 LET N = N+1\n190 IF G = X THEN 300\n200 IF G < X THEN 250\n210 PRINT "TOO LARGE, GUESS AGAIN"\n220 GOTO 160\n230\n250 PRINT "TOO SMALL, GUESS AGAIN"\n260 GOTO 160\n270\n300 PRINT "YOU GUESSED IT, IN"; N; "TRIES"\n310 PRINT "ANOTHER GAME (YES = 1, NO = 0)";\n320 INPUT A\n330 IF A = 1 THEN 140\n340 PRINT "THANKS FOR PLAYING"\n350 END', None, 'From the DTSS-Win simulator files (LIB/GUESS).', manual=True, src=SRC_DTSSWIN, page='LIB/GUESS'),
])

# Output of the BAS* programs on DTSS-Win (compiler of February 1965), run by the editor on 22 Nov 2026.
DTSSWIN_OUTPUT = {
    'BASABS': '-3.33333        3.33333\n-2.66667        2.66667\n-2              2\n-1.33333        1.33333\n-.666667        .666667\n 0              0\n .666667        .666667\n 1.33333        1.33333\n 2              2\n 2.66667        2.66667\n 3.33333        3.33333',
    'BASATN': '-78.6901\n-75.9638\n-71.5651\n-63.435\n-45.\n 0\n 45\n 63.4349\n 71.5651\n 75.9638\n 78.6901',
    'BASCOS': ' 0              1\n 10             .984808\n 20             .939693\n 30             .866025\n 40             .766044\n 50             .642788\n 60             .5\n 70             .34202\n 80             .173648\n 90             5.82077 E-9\n 100           -.173648\n 110           -.34202\n 120           -.5\n 130           -.642788\n 140           -.766044\n 150           -.866025\n 160           -.939693\n 170           -.984808\n 180           -1.',
    'BASEXP': '-1              .367879\n-.5             .606531\n 0              1\n .5             1.64872\n 1              2.71828',
    'BASFOR': ' 1\n 2\n 3',
    'BASINP': 'YOUR MOVE? 42\n\n 42',
    'BASINT': '-3.33333       -3\n-2.66667       -2\n-2             -2\n-1.33333       -1\n-.666667        0\n 0              0\n .666667        0\n 1.33333        1\n 2              2\n 2.66667        2\n 3.33333        3',
    'BASLOG': ' 1              0              0\n 2              .693147        .30103\n 3              1.09861        .477121\n 4              1.38629        .60206\n 5              1.60944        .69897\n 6              1.79176        .778151\n 7              1.94591        .845098\n 8              2.07944        .90309\n 9              2.19722        .954243\n 10             2.30259        1',
    'BASLOP': ' 1              1\n 4              1\n 4              2\n 4              3\n 4              4',
    'BASNFO': 'ONE\nTWO',
    'BASPRT': ' 3',
    'BASRND': ' .746478\n .196324\n 4.12519 E-2',
    'BASSEM': ' 2     3',
    'BASSIN': ' 0              0\n 10             .173648\n 20             .34202\n 30             .5\n 40             .642788\n 50             .766044\n 60             .866025\n 70             .939693\n 80             .984808\n 90             1.\n 100            .984808\n 110            .939693\n 120            .866025\n 130            .766044\n 140            .642788\n 150            .5\n 160            .34202\n 170            .173648\n 180            8.73115 E-9',
    'BASSQR': ' 0              0\n 1              1\n 2              1.41421\n 3              1.73205\n 4              2\n 5              2.23607\n 6              2.44949\n 7              2.64575\n 8              2.82843\n 9              3\n 10             3.16228',
    'BASSUB': '-3',
    'BASTAN': ' 0              0\n 10             .176327\n 20             .36397\n 30             .57735\n 40             .8391\n 50             1.19175\n 60             1.73205\n 70             2.74748\n 80             5.67128\n 90             1.71799 E 8\n 100           -5.67128\n 110           -2.74748\n 120           -1.73205\n 130           -1.19175\n 140           -.8391\n 150           -.57735\n 160           -.36397\n 170           -.176327\n 180           -8.73115 E-9',
    'BASTIM': '',
    'LIB/GUESS': 'GUESS THE NUMBER BETWEEN 1 AND 100.\nYOUR GUESS? 50\n\nTOO SMALL, GUESS AGAIN\nYOUR GUESS? 75\n\nYOU GUESSED IT, IN 2    TRIES\nANOTHER GAME [YES = 1, NO = 0]?',
    'BASLIS': ' 0     1     2     3     4     5     6     7     8     9     10',
    'LIB/GCD': 'A              B              GCD\n 60             90             30\n 38456          64872          8\n\nOUT OF DATA IN  20',
    'LIB/GCD3NO': 'A              B              C              GCD\n 60             90             120            30\n 38456          64872          98765          1\n\nOUT OF DATA IN  20',
    'LIB/MORT': 'YEAR           PRINCIPAL\n 1964           28500\n                28448\n                28397\n                28345\n                28293\n                28241\n                28189\n                28136\n                28083\n                28030\n                27977\n                27924\n 1965           27870\n...\n                736\n                569\n                401\n                233\n 1988           64\n                0',
    'LIB/NORMAL': '     *\n      *\n       *\n         *\n           *\n            *\n              *\n                 *\n                   *\n                     *\n                        *\n                          *\n                            *\n                               *\n                                 *\n                                   *\n                                    *\n                                      *\n                                       *\n                                       *\n                                       *\n                                       *\n                                       *\n                                      *\n                                    *\n                                   *\n                                 *\n                               *\n                            *\n                          *\n                        *\n                     *\n                   *\n                 *\n              *\n            *\n           *\n         *\n       *\n      *',
    'LIB/PIE': ' 1              3.10583\n 2              3.13263\n 3              3.13935\n 4              3.14103\n 5              3.14145\n 6              3.14156\n 7              3.14158\n 8              3.14159\n 9              3.14159\n 10             3.14159',
    'LIB/QUAD': 'QUADRATIC EQUATION\n\n 1             -2             -3             TWO REAL ROOTS\nROOTS =  3     -1\n\n 1             -4              4             ONE ROOT\nROOT = 2\n\n\nSQUARE ROOT OF NEGATIVE NUMBER IN  40\n 1              0              2             COMPLEX ROOTS\nREAL PART= 0                  IMAGINARY PART= 1.41421\n\n\nOUT OF DATA IN  10',
}

# Remarks on single DTSS-Win runs, appended to the description of the example.
DTSSWIN_NOTE = {
    'LIB/MORT': ' The run prints 291 lines (to 1988): only the first and last lines are shown, the dots stand for the rest.',
    'LIB/NORMAL': ' Only 40 lines for the 41 values from -2 to 2: the sum of the steps of .1 passes 2 by a little, so the last value is lost.',
    'LIB/GUESS': ' One game, with the guesses 50 and 75 typed by the editor; the run was left at the last INPUT. The prompt of line 310 is printed with square brackets, `[YES = 1, NO = 0]`, although the program has round ones (DTSS-Win prints every round bracket of a label as a square one). The number to guess is 75 at the start of every RUN, and the second game of the same run asks for 20: RND gives the same sequence on every run.',
    'LIB/QUAD': ' SQR(D) with D = -8 prints the message and goes on with the root of the absolute value: the imaginary part is 1.41421.',
}
for _dct in (EXAMPLES_1, EXAMPLES_2, EXAMPLES_3):
    for _lst in _dct.values():
        for _x in _lst:
            if _x['src'] == SRC_DTSSWIN and _x['page'] in DTSSWIN_OUTPUT and not _x['verified']:
                _x['expected'] = DTSSWIN_OUTPUT[_x['page']] or None
                _x['verified'] = True
                _x['description'] = (_x['description'] or '') + (' Output checked on DTSS-Win (compiler of February 1965)'
                                                                 + (': it prints nothing.' if not DTSSWIN_OUTPUT[_x['page']] else '.'))
                _x['description'] += DTSSWIN_NOTE.get(_x['page'], '')
# The manual example of LOG (AVELOG) was also run on DTSS-Win: same result.
_x = EXAMPLES_1['LOG'][0]
assert _x['title'] == 'Average of 100 logarithms'
_x['verified'] = True
_x['description'] = (_x['description'] or '') + 'Output checked on DTSS-Win (compiler of February 1965, program AVELOG): the same result, printed as ` 1.5797`.'



# ---------------------------------------------------------------------
# The layers in order
# ---------------------------------------------------------------------
TTY_KEYS = tty_key_rows(L1)

# Loops and subroutines (table CONTROL_STRUCTURES). Dartmouth BASIC is compiled: no manual says where the state of
# a loop or a call is kept, so storage, location and frames stay empty (to be taken from the listings [7]).
# (id, kind, storage, location, frame_size, depth_limit, max_depth, overflow_error, underflow_error, description,
#  redefines)
CS_KIND = {"FOR": 1, "GOSUB": 2, "USER_FUNCTION": 6, "PROCEDURE": 7, "CASE": 10}
CONTROL_STRUCTURES_1 = [
    (ID + 4001, "FOR", None, None, None, None, None, "TOO_MANY_LOOPS", "NOT_MATCH_WITH_FOR",
     "Both checks are made while compiling: no more than 26 FOR statements in a program (TOO MANY LOOPS counts "
     "statements, not open loops), and loops nested, never crossed, each NEXT with the variable of its FOR (NOT MATCH "
     "WITH FOR, FOR WITHOUT NEXT) [2] pp. 53-55, from the 2nd edition manual. Where the loop is kept while the program "
     "runs is not documented.", None),
    (ID + 4002, "GOSUB", None, None, None, "FIXED", 1, None, "ILLEGAL_RETURN",
     "One level only: a GOSUB inside a subroutine \"just won't work\", and no error is given for it [2] p. 43. "
     "RETURN before any GOSUB: ILLEGAL RETURN, found while compiling [2] appendix A. Taken from the 2nd edition manual "
     "(Part II of [1] is missing). Kurtz [9] writes that GOSUB used a stack for the return address; the compiler of "
     "February 1965 (DTSS-Win) nests GOSUBs.", None),
    (ID + 4003, "USER_FUNCTION", None, None, None, None, None, None, None,
     "DEF FNA to FNZ: up to 26 functions of exactly one argument, on one line, anywhere in the program [1] p. 13, [9]. "
     "Where the argument is kept during the call is not documented.", None),
]
# Memory of the compiler of February 1965 (listing [7], lower memory of 8K words, addresses octal in the listing;
# fixed_value in decimal, computed from LOC 4100 octal and the BSS sizes, checked by d at a multiple of 64). (area, name, kind, fixed_value, points_to, notes)
MEMORY_POINTERS_2 = [
    ("OTHER", "exir", "START", 0o5634, "Slots of the FOR statements: 104 words, 4 per FOR (26).",
     "Run-time area that starts at 4100 octal, after the 860-word output buffer `exo`."),
    ("OTHER", "rst", "START", 0o6260, "Bottom of the GOSUB stack (word 0: address of the RETURN BEFORE GOSUB routine).",
     "Run-time area, after exo, exir, exu (100), temp (22) and ws (50)."),
    ("OTHER", "xr21", "CURRENT", None, "Pointer of the GOSUB stack: index register X1 of group 2, starts at 1.",
     "A register, not a memory location; it must be preserved during the whole run (BA-1 p. 0)."),
    ("OTHER", "exl", "LIMIT", 0o6522, "End of the GOSUB stack: 162 words after rst; the generated constants start here.",
     None),
    ("OTHER", "d", "START", 0o7200, "Data region: 256 words (128 numbers) of the DATA numbers, read from the disk "
     "128 words at a time; at most 20 records (1280 numbers).", "Kept at a multiple of 64 words."),
    ("OTHER", "dimx", "START", 0o7636, "Dimension table: one pair of words per array letter (location of the first "
     "element; columns and rows).", None),
    ("PROGRAM", "p", "START", 0o7724, "Start of the object program, compiled upward from here, 3 words per line plus "
     "the code of the statement.", "`ploc`. The source text is translated, not kept here."),
    ("PROGRAM", "uloc", "START", None, "Beginning of the source text, moved just below the symbol table (vartab) at "
     "start: three 6-bit characters per word.", "Pointer kept in memory; its address is in the constants of BA-3."),
    ("VARIABLES", "vartab", "OTHER", 0o17326, "Symbol table used while compiling; destroyed at run time.",
     "17326 to 17777 octal; `ds` (17764) is the part for $ variables (TEACH only)."),
    ("VARIABLES", "vinit", "START", 0o17774, "First location for variables: they are allocated downward from here.",
     None),
    ("VARIABLES", "vavail", "CURRENT", None, "Next available location, going down: 2 words for a number, 2 per element "
     "of a list or table (22 words for a list without DIM, 242 for a table).",
     "PROGRAM TOO LONG / DIMENSION TOO LARGE when it reaches the object program."),
    ("OTHER", "top", "LIMIT", 0o17777, "Top of lower memory (8K words).", None),
]
CONTROL_STRUCTURES_2 = [
    (ID + 4051, "FOR", "FIXED_TABLE", "Table `exir` in the run-time area: 104 words, one slot of 4 words reserved for "
     "each FOR statement of the program (26 slots).", 4, "FIXED", 13, "TOO_MANY_LOOPS", "NOT_MATCH_WITH_FOR",
     "From the compiler listing of February 1965 [7] (BA-1 pp. 0, 19-21, 30), the compiler that DTSS-Win runs. The "
     "loop variable is an ordinary variable. Each FOR statement gets its own slot, at compile time, where FOR stores "
     "the limit and the step; NEXT, compiled in line, adds the step, compares with the limit and branches back. The "
     "27th FOR statement gives TOO MANY LOOPS (no slot left). While compiling, a table of word triples (`n`, 42 "
     "words: the variable, the start of the loop, the slot) holds the open loops: NEXT must name the variable of the "
     "innermost one (NOT MATCHED WITH FOR), a 14th loop open at once gives TOO MANY LOOPS, and nothing checks whether "
     "the variable is already the variable of an open loop (so TESTF3 is accepted). No stack is used at run time. "
     "Tested on DTSS-Win: 13 nested loops run, the 14th gives `TOO MANY LOOPS IN 140` (TESTF6, TESTF7).",
     ID + 4001, "TESTED",
     [("Limit", 0, 2, "Final value after TO, a floating-point number of two words, computed once by FOR."),
      ("Step", 2, 2, "Value after STEP (1 when omitted), two words, computed once by FOR.")]),
]
CONTROL_STRUCTURES_3 = [
    (ID + 4102, "GOSUB", "BASIC_STACK", "Stack `rst` in the run-time area, from `rst` to `exl` (the generated "
     "constants): 162 words, pointer in index register X1 of group 2 (`xr21`).", 1, "FIXED", 161, "GOSUB_TOO_DEEP",
     "RETURN_BEFORE_GOSUB",
     "A subroutine may call another [3] p. 28. Too many GOSUB without RETURN: GOSUB NESTED TOO DEEPLY; a RETURN with "
     "no GOSUB: RETURN BEFORE GOSUB, both while the program runs [3] p. 36. The depth is not given by [3]: on DTSS-Win "
     "(compiler of February 1965) the 162nd nested GOSUB gives `GOSUBS NESTED TOO DEEPLY IN 120` (TESTF5), so 161 "
     "levels. The listing of February 1965 [7] explains it (BA-1 p. 0, BA-2 p. 46, BA-3 p. 105): word 0 of the stack "
     "holds the address of the RETURN BEFORE GOSUB routine and the pointer starts at 1; GOSUB pushes the return "
     "address unless the pointer has reached 162 (GOSUBS NESTED TOO DEEPLY); RETURN pops a word and jumps to it, so "
     "with nothing pushed it jumps to the error routine. Nothing checks whether a subroutine is already active, which "
     "is why recursion works on DTSS-Win. A subroutine must "
     "be left only by RETURN, and it must not call a subroutine already entered: \"Recursion is not allowed!\" [3] "
     "p. 28.", ID + 4002, "TESTED",
     [("Return address", 0, 1, "Location in the object program to go back to.")]),
]
CONTROL_STRUCTURES_4 = [
    (ID + 4201, "FOR", None, None, None, None, None, "FORS_TOO_DEEP", "NOT_MATCH_WITH_FOR",
     "The limit of 26 FOR statements is gone. Too many FOR before their NEXT: FORS NESTED TOO DEEPLY [4] p. 71 (the "
     "depth is not given); NEXT WITHOUT FOR and FOR WITHOUT NEXT [4] p. 71. Loops must be nested and must not cross "
     "[4] p. 20. Where the loop is kept is not documented.", ID + 4051),
    (ID + 4202, "GOSUB", None, None, None, None, None, "GOSUB_TOO_DEEP", "RETURN_BEFORE_GOSUB",
     "A GOSUB may be used inside a subroutine [4] p. 49. GOSUB NESTED TOO DEEPLY (too many GOSUB without RETURN, "
     "perhaps subroutines left by GO TO or IF-THEN) and RETURN BEFORE GOSUB (a RETURN before a corresponding GOSUB has "
     "been performed; the GOSUB need not have a lower line number) stop the program [4] p. 73. The depth is not "
     "given.", ID + 4102),
    (ID + 4203, "USER_FUNCTION", None, None, None, None, None, None, None,
     "DEF FNA to FNZ on one line, with zero, one, two or more arguments [4] p. 46; a call with the wrong number: "
     "INCORRECT NUMBER OF ARGUMENTS [4] p. 70. Where the arguments are kept is not documented.", ID + 4003),
    (ID + 4204, "PROCEDURE", None, None, None, None, None, None, None,
     "Multi-line DEF FNx(...) ... FNEND, numeric arguments and value [4] pp. 46-48. Not nested (NESTED DEF), no jump "
     "into or out of it (ILLEGAL LINE REFERENCE), FNEND required (UNFINISHED DEF), all found while compiling [4] pp. "
     "71-72. A variable that is not an argument is the program's own: no local variables [4] p. 48. Recursion is not "
     "addressed. Where the arguments are kept is not documented.", None),
    (ID + 4205, "CASE", None, None, None, None, None, None, None,
     "ON ... GO TO (or THEN): the integer part of the formula picks the line; out of range, ON EVALUATED OUT OF RANGE "
     "stops the program [4] p. 36, [9].", None),
]
# ---------------------------------------------------------------------
# Card BASIC: the examples of the inherited entries rewritten for the cards
# ---------------------------------------------------------------------
# An inherited entry whose examples use double quotes, DATA statements or relations written as symbols is
# REPLACEd in the Card BASIC layer with the same text and the examples in card form (decision of the editor,
# 2026-11-29): labels between single quotes, relations as three-letter words, the DATA lines moved to the data
# deck after the END card [2] pp. 50-51. Not verified (DTSS-Win has no card reader). The tests of the limits of
# the Teletype compiler are left out (the card limits are an open question); where the output has zones or
# packed items its layout on the printer is not known, so no expected result is given.
import re as _re
CARD_SKIP_TITLES = {"Thirteen nested loops", "Fourteen nested loops", "Depth of GOSUB", "Compiling long expressions"}
CARD_REL = [("<=", "LQU"), (">=", "GQU"), ("<>", "NQU"), ("<", "LSS"), (">", "GRT"), ("=", "EQU")]


def card_code(code):
    """Teletype program -> card deck; None if nothing changes."""
    lines, data, out = code.split("\n"), [], []
    for ln in lines:
        m = _re.match(r"^(\d+)\s+DATA\s+(.*)$", ln)
        if m:
            data.append(m.group(2).strip())
            continue
        ln = ln.replace('"', "'")
        m = _re.match(r"^(\d+\s+IF\s+)(.*?)(\s+THEN.*)$", ln)
        if m:
            rel = m.group(2)
            for sym, word in CARD_REL:
                if sym in rel:
                    rel = rel.replace(sym, " %s " % word, 1).replace("  ", " ")
                    break
            ln = m.group(1) + rel.strip() + m.group(3)
        out.append(ln)
    out += data
    new = "\n".join(out)
    return None if new == code else new


def card_needs(examples):
    return any(card_code(x["code"]) for x in examples if x["title"] not in CARD_SKIP_TITLES)


def card_example(x):
    code = card_code(x["code"]) or x["code"]
    zoned = any(_re.search(r"PRINT\b.*[,;]", ln.split("'")[0] + ln.split("'")[-1] if "'" in ln else ln)
                for ln in code.split("\n"))
    notes = ["On cards"]
    if any(_re.match(r"^\d+\s+DATA", ln) for ln in x["code"].split("\n")):
        notes.append("the DATA lines are the data deck after END")
    if "↑" in code:
        notes.append("the power is written ↑ as on the Teletype: how it was punched is not known")
    descr = "The example of the Teletype version rewritten for the cards (%s)." % "; ".join(notes)
    if x["verified"]:
        descr += " The Teletype form was checked on DTSS-Win."
    return X(x["title"], code, None if zoned else x["expected"], descr, form=x["form"])


_card_names = {e["name"] for e in ENTRIES_C}
for _e1 in ENTRIES_1 + ENTRIES_2:
    _key = (_e1["name"], _e1["cat"])
    if _e1["name"] in _card_names or _e1.get("remove"):
        continue
    _latest = next((e for e in ENTRIES_2 if (e["name"], e["cat"]) == _key), None) or _e1
    if _latest is not _e1 and _e1 in ENTRIES_1:
        continue                          # handled when the loop reaches the 2nd edition version
    _in2 = _latest in ENTRIES_2
    _ex = (EXAMPLES_2.get(_e1["name"]) if _in2 else None)
    if _ex is None:
        _ex = EXAMPLES_1.get(_e1["name"], [])
    if not card_needs(_ex):
        continue
    ENTRIES_C.append(redo(_latest, "Unchanged on the cards: only the examples are rewritten in card form "
                                   "(single quotes, relations as words, data deck after END).", src=None))
    EXAMPLES_C[_e1["name"]] = [card_example(x) for x in _ex if x["title"] not in CARD_SKIP_TITLES]
    _card_names.add(_e1["name"])


# ---------------------------------------------------------------------
# Card BASIC: card codes (table s2 of the compiler, checked on the scan, 2026-11-29)
# ---------------------------------------------------------------------
# The table s2 of the compiler listing [7] (BA-3 lines 1284-1360; scan "BASIC Compiler.pdf", PDF pages 125-126 =
# listing pages 119-120, read by the Dartmouth chat on 2026-11-29: positions 18 B and 44 * are right on the scan,
# the transcription has "a" and "+") gives, for each 6-bit code read, the character and its internal code. The
# punches are INFERRED by the reading of the chat Tassonomia: value = zone (none 0, 12 = 16, 11 = 32, 0 = 48) +
# row (1-9; 8-2 ... 8-7 = 10 ... 15). Only the semicolon is stated by the manual (5-8 multiple punch, [2] p. 50).
# The same table serves the Teletype version (the codes come from the Datanet-30), so it is the character code of
# the GE-235. Checked on 2026-12-01 against appendix E-1 of the GE-235 manual [14] (PDF page 317): for every one
# of the 57 values the Hollerith punch that the rule above gives is the punch the manual lists for that BCD
# memory code, so the punches are no longer inferred. What the manual does not say is that Card BASIC reads
# the cards through this table (the match of the codes makes it very likely). Not entered: the codes that are not
# characters on a card (bell, carriage return, tab, end of message, space = no punch, line feed, fill).
CARD_S2 = [  # value, character, name, char_code (ASCII of character_code) or None
    (0, "0", None), (1, "1", None), (2, "2", None), (3, "3", None), (4, "4", None), (5, "5", None), (6, "6", None),
    (7, "7", None), (8, "8", None), (9, "9", None), (10, "/", "Slash"), (11, ":", "Colon"), (12, "(", "Left paren"),
    (13, ";", "Semicolon"), (14, "=", "Equal"), (15, "\\", "Reverse slash"), (16, "+", "Plus"),
    (17, "A", None), (18, "B", None), (19, "C", None), (20, "D", None), (21, "E", None), (22, "F", None),
    (23, "G", None), (24, "H", None), (25, "I", None), (27, ".", "Period"), (28, "'", "Quote"),
    (29, "?", "Question mark"), (30, "<", "Less than"), (32, "-", "Minus"),
    (33, "J", None), (34, "K", None), (35, "L", None), (36, "M", None), (37, "N", None), (38, "O", None),
    (39, "P", None), (40, "Q", None), (41, "R", None), (43, "$", "Dollar"), (44, "*", "Asterisk"),
    (46, ">", "Greater than"), (47, "↑", "Up arrow"), (49, "/", "Slash"),
    (50, "S", None), (51, "T", None), (52, "U", None), (53, "V", None), (54, "W", None), (55, "X", None),
    (56, "Y", None), (57, "Z", None), (59, ",", "Comma"), (60, ")", "Right paren"), (61, "[", "Left bracket"),
    (62, "]", "Right bracket"),
]
CARD_ASCII = {"↑": 94, "'": None}


def card_punches(v):
    zone, row = divmod(v, 16)
    rows = {0: [], 1: ["12"], 2: ["11"], 3: ["0"]}[zone]
    if row == 0:
        return "-".join(rows) if rows else "0"
    if row <= 9:
        return "-".join(rows + [str(row)])
    return "-".join(rows + ["8", str(row - 8)])


def card_code_rows(layer_id):
    rows = []
    for k, (v, ch, name) in enumerate(CARD_S2, start=1):
        punches = "5-8" if v == 13 else card_punches(v)      # the manual's notation for the one it names
        notes = []
        if v == 13:
            notes.append("The manual calls it a 5-8 multiple punch [2] p. 50.")
        if v in (12, 60):
            notes.append("The compiler gives it the internal code %d, that of the square bracket, so round and square "
                         "brackets are the same character for BASIC." % (61 if v == 12 else 62))
        if v == 28:
            notes.append("The quote: in s2 it is copied as it is and starts or ends a label. On the cards the labels "
                         "are between single quotes [2] p. 50; on the Teletype the same code is the double quote "
                         "(DTSS-Win maps the double quote to it). The manual [14] shows its own symbol, a currency sign "
                         "(12-4-8).")
        if v == 29:
            notes.append("Marked -63 in s2: deleted from the line, like the blanks (the header of s2).")
        notes.append("Punch checked on the GE-235 manual [14], appendix E-1: BCD memory code %02o." % v)
        if v in (10, 49):
            notes.append("s2 has two slashes, at 10 and at 49 (0-1, the usual card code of /). The manual [14] gives "
                         "2-8 (code 10) as the Index action of the console typewriter, with no character on cards or "
                         "printer, so the slash at 10 is the comment of the listing; DTSS-Win reads the apostrophe there.")
        if v == 11:
            notes.append("The manual [14] shows # (3-8) here on the printer; the colon is the Teletype reading of the code.")
        if v == 12:
            notes.append("The manual [14] shows @ (4-8) on cards and printer.")
        if v == 15:
            notes.append("The manual [14] shows the square root sign (7-8) on the console typewriter.")
        if v == 47:
            notes.append("The power: s2 has the up arrow, so it can be punched; the manual does not say how.")
        asc = CARD_ASCII.get(ch, ord(ch) if len(ch) == 1 and ord(ch) < 128 else None)
        rows.append(dict(id=ID + 6000 + k, layer_id=layer_id, machine_id=GE235, character=ch, name=name,
                         punches=punches, value=v, char_code=asc,
                         notes=" ".join(notes) or None, evidence="MANUAL"))
    return rows


# Block structures (docs/schema/control-structures.md, rule of 2026-12-13): (code, name, control_structure_kind, parts);
# a part is (role, entry, form position or None). A later layer that REPLACEs one of the entries writes the structure again
# with operation REPLACE (the 2nd edition FOR and NEXT, the 3rd edition GOSUB and RETURN, Card BASIC FOR, NEXT, GOSUB, RETURN).
# ON...GO TO is a computed jump, not a structure. The one-line DEF of layers 1-3 is not a structure: only the several-lines
# form of the 4th edition DEF is (form 2).
_FOR_NEXT = ("FOR_NEXT", "FOR...NEXT loop", "FOR", [("OPEN", "FOR...TO...STEP", None), ("CLOSE", "NEXT", None)])
_GOSUB_RETURN = ("GOSUB_RETURN", "GOSUB...RETURN subroutine call", "GOSUB", [("OPEN", "GOSUB", None), ("CLOSE", "RETURN", None)])
BLOCK_STRUCTURES = {
    L1: [_FOR_NEXT, _GOSUB_RETURN],
    L2: [_FOR_NEXT],
    L3: [_GOSUB_RETURN],
    L4: [("DEF_FNEND", "DEF...FNEND multi-line function", "USER_FUNCTION",
          [("OPEN", "DEF", 2), ("CLOSE", "FNEND", None)])],
    L5: [_FOR_NEXT, _GOSUB_RETURN],
}

# Editing tables (docs/schema/editing.md): the keys of the Teletype line, formerly firmware_input_key. Class NONE: a line is
# retyped whole. The EDIT command of the 4th edition (appendix C of [4]) is not read.
EDITING_KEY_CODES = {13, 24, 95, 125}          # the keys that moved from firmware_input_key to editor_row
_LEFT, _ALT, _RET, _CTRLX = "\u2190", "ALT MODE", "RETURN", "X"
EDITOR_CONFIGS = {
    L1: dict(id=ID + 7000, code="TELETYPE", name="Teletype line", redefines=None, operation="ADD", rows=[
        ("DELETE_CHAR", (_LEFT, None, GE225), "Pushed several times, one character each.", "MANUAL", SRC_MAY64, "16"),
        ("CANCEL_LINE", (_ALT, None, GE225), "Pushed instead of RETURN.", "MANUAL", SRC_MAY64, "16"),
        ("END_LINE", (_RET, None, None), "The computer ignores a line until it is pushed.", "MANUAL", SRC_MAY64, "16")]),
    L2: dict(id=ID + 7001, code="TELETYPE", name="Teletype line", redefines=ID + 7000, operation="REPLACE", rows=[
        ("DELETE_CHAR", (_LEFT, None, GE235), "Only back to the start of the line.", "MANUAL", SRC_OCT64, "16"),
        ("CANCEL_LINE", (_ALT, None, GE235), "At any time before RETURN.", "MANUAL", SRC_OCT64, "16"),
        ("END_LINE", (_RET, None, None), None, "MANUAL", SRC_OCT64, "16")]),
    L3: dict(id=ID + 7002, code="TELETYPE", name="Teletype line", redefines=ID + 7001, operation="REPLACE", rows=[
        ("DELETE_CHAR", (_LEFT, None, GE235), "Typed N times, the N characters before it.", "MANUAL", SRC_GE67, "39"),
        ("CANCEL_LINE", (_CTRLX, "CTRL", None), "Also acts as a carriage return. ALT MODE is not listed in [3]: to verify.",
         "MANUAL", SRC_GE67, "39"),
        ("END_LINE", (_RET, None, None), None, "MANUAL", SRC_GE67, "39")]),
    L5: dict(id=ID + 7003, code="TELETYPE", name="Teletype line", redefines=ID + 7001, operation="REMOVE", rows=[]),
}
EDITOR_TABLE_STATUS = {
    L1: ("COMPLETE", "Class NONE: the line is retyped whole. Keys of the Teletype [1] p. 16."),
    L2: ("COMPLETE", "As in the 1st edition, with the notes of [2] p. 16."),
    L3: ("COMPLETE", "Keys of the GE manual [3] p. 39: CTRL+X cancels the line."),
    L4: ("PARTIAL", "The keys of the 4th edition are not listed in the sources read, and the EDIT command (appendix C of [4]) is "
                    "not read: to verify."),
    L5: ("NOT_APPLICABLE", "No keyboard: punched cards."),
}

LAYER_DATA = [
    dict(layer=LAYERS[0], base=None, src=SRC_MAY64, character_codes=list(character_code_rows(L1, ID, False)), key_codes=TTY_KEYS, data_types=DATA_TYPES_1, variable_kinds=VARIABLE_KINDS_1,
         parameter_kinds=PARAMETER_KINDS_1, features=FEATURES_1,
         errors=[(c, m, d, None) for c, m, d in ERRORS_1], error_rules=ERROR_RULES_1, keywords=KEYWORDS_1,
         entries=ENTRIES_1, entry_errors=ENTRY_ERRORS_1, examples=EXAMPLES_1, references=REFERENCES_1,
         open_questions=OPEN_QUESTIONS_1, tables=TABLES_1, control_structures=CONTROL_STRUCTURES_1),
    dict(layer=LAYERS[1], base=L1, src=SRC_OCT64, data_types=[], variable_kinds=VARIABLE_KINDS_2, parameter_kinds=[],
         features=FEATURES_2, errors=[], error_rules=[], keywords=KEYWORDS_2, entries=ENTRIES_2,
         entry_errors=ENTRY_ERRORS_2, examples=EXAMPLES_2, references=REFERENCES_2, open_questions=OPEN_QUESTIONS_2,
         tables=TABLES_2, control_structures=CONTROL_STRUCTURES_2, memory_pointers=MEMORY_POINTERS_2),
    dict(layer=LAYERS[2], base=L2, src=SRC_GE67, data_types=DATA_TYPES_3, variable_kinds=[], parameter_kinds=PARAMETER_KINDS_3,
         features=FEATURES_3, errors=ERRORS_3, error_rules=ERROR_RULES_3, keywords=KEYWORDS_3, entries=ENTRIES_3,
         entry_errors=ENTRY_ERRORS_3, examples=EXAMPLES_3, references=REFERENCES_3, open_questions=OPEN_QUESTIONS_3,
         tables=TABLES_3, control_structures=CONTROL_STRUCTURES_3),
    dict(layer=LAYERS[3], base=L3, src=SRC_4ED,
         character_codes=list(character_code_rows(L4, ID + 1000, True, redefines=ID)), data_types=DATA_TYPES_4, variable_kinds=VARIABLE_KINDS_4,
         parameter_kinds=PARAMETER_KINDS_4, features=FEATURES_4, errors=ERRORS_4, error_rules=ERROR_RULES_4,
         keywords=KEYWORDS_4, entries=ENTRIES_4, entry_errors=ENTRY_ERRORS_4, examples=EXAMPLES_4,
         references=REFERENCES_4, open_questions=OPEN_QUESTIONS_4, tables=TABLES_4,
         control_structures=CONTROL_STRUCTURES_4),
    dict(layer=LAYERS[4], base=L2, src=SRC_OCT64, key_codes=key_remove_rows(L5, TTY_KEYS, ID + 3500), card_codes=card_code_rows(L5), data_types=[], variable_kinds=VARIABLE_KINDS_C,
         parameter_kinds=PARAMETER_KINDS_C, features=FEATURES_C, errors=[], error_rules=[], keywords=KEYWORDS_C,
         entries=ENTRIES_C, entry_errors=ENTRY_ERRORS_C, examples=EXAMPLES_C, references=REFERENCES_C,
         open_questions=OPEN_QUESTIONS_C, tables=TABLES_C),
]


# ---------------------------------------------------------------------
# SQL generation
# ---------------------------------------------------------------------
def q(v):
    if v is None:
        return "NULL"
    if isinstance(v, bool):
        return "1" if v else "0"
    if isinstance(v, (int, float)):
        return repr(v) if isinstance(v, float) else str(v)
    return "'" + str(v).replace("'", "''") + "'"


def row(table, values):
    columns = ", ".join(values)
    return f"INSERT INTO {table} ({columns}) VALUES ({', '.join(q(v) for v in values.values())});"


_REL_OPS = {"=", "<>", "<", "<=", ">", ">=", "EQU", "NQU", "LSS", "LQU", "GRT", "GQU"}


# Formulaic parameter names (docs/schema/formulaic-parameters.md, rule of 2026-12-13): only the name and the
# description written in the database change; the keys used inside this generator stay as they are.
# (entry name, internal name) -> (name, description or None to keep); (entry name, internal name, form position) wins.
_L, _R = ("left", "Left operand."), ("right", "Right operand.")
_EXPR = ("expr", "Numeric expression the function is applied to.")
_ANGLE = ("angle", "Angle, in radians.")
FORMULAIC = {
    ("LET", "variable"): ("variable", "Variable that receives the value."),
    ("LET", "formula"): ("expression", "Value assigned."),
    ("PRINT", "n"): ("column", "Column to move to."),
    ("TAB", "n"): ("column", "Column to move to."),
    ("NEXT", "v"): ("var", "Loop control variable."),
    ("GO TO", "n"): ("line", "Target line number."),
    ("GOSUB", "n"): ("line", "Target line number."),
    ("IF...THEN", "relation"): ("condition", "Expression tested."),
    ("IF...THEN", "n"): ("line", "Line to jump to when the condition is true."),
    ("DEF", "letter"): ("name", "Name of the function."),
    ("DEF", "argument"): ("argument", "Dummy argument."),
    ("DEF", "formula"): ("expression", "Definition."),
    ("READ", "variable"): ("variable", "Variable that receives the next DATA value."),
    ("INPUT", "variable"): ("variable", "Variable that receives the typed value; repeatable."),
    ("DATA", "number"): ("value", "Constant stored for READ."),
    ("DATA", "item"): ("value", "Constant stored for READ."),
    ("DIM", "array"): ("array", "Name of the array."),
    ("DIM", "n"): ("size_1", "Highest subscript of the dimension."),
    ("DIM", "m"): ("size_2", "Highest subscript of the dimension."),
    ("REM", "text"): ("text", "Comment ignored by the interpreter."),
    ("'", "text"): ("text", "Comment ignored by the interpreter."),
    ("ON...GO TO", "f"): ("index", "Expression that selects the line."),
    ("ON...GO TO", "lines"): ("line_list", "List of target line numbers."),
    ("FN", "letter"): ("name", "Name of the function."),
    ("FN", "x"): ("argument", "Value passed to the function."),
    ("RND", "x"): ("dummy", "Not used, the function ignores it."),
    ("CHANGE...TO", "s"): ("string", "String converted."),
    ("CHANGE...TO", "v"): ("array", "Array that holds or receives the character codes."),
    ("↑", "a"): ("left", None), ("↑", "b"): _R,
    ("( )", "f"): ("operand", "Operand of a unary operator."),
    ("-", "a", 1): ("operand", "Operand of a unary operator."),
    ("-", "a", 2): _L, ("-", "b", 2): _R,
}
for _n in ("SIN", "COS", "TAN", "COT"):
    FORMULAIC[(_n, "x")] = _ANGLE
for _n in ("ATN", "EXP", "LOG", "SQR", "ABS", "INT", "SGN"):
    FORMULAIC[(_n, "x")] = _EXPR
for _n in ("*", "/", "+", "=", "<>", ">", ">=", "<", "<=", "EQU", "NQU", "LSS", "LQU", "GRT", "GQU"):
    FORMULAIC[(_n, "a")] = _L
    FORMULAIC[(_n, "b")] = _R


# Forms that return no value: TAB (an effect inside PRINT) and the relations, which exist only in the condition of IF
# (feature TRUE_VALUE "None"), decisions of 2026-12-14.
NO_VALUE_FORMS = {"TAB", "=", "<>", ">", ">=", "<", "<=", "EQU", "NQU", "LSS", "LQU", "GRT", "GQU"}


def formulaic(ename, pname, pos):
    return FORMULAIC.get((ename, pname, pos)) or FORMULAIC.get((ename, pname)) or (pname, None)



def default_par_descr(ename, f, name):
    """Description of a parameter that the data do not describe: the operands of the operators and of the MAT statements."""
    def has(text):
        def walk(n):
            return (n["kind"] == "KEYWORD" and n.get("text") == text) or any(walk(c) for c in n["children"])
        return walk(f["tree"])
    if has("MAT"):
        if name == "c":
            return "Matrix that receives the result."
        if name == "a":
            return "Matrix to transform." if (has("TRN") or has("INV")) else "Matrix used as the first operand."
        if name == "b":
            return "Matrix used as the second operand."
    if name in ("a", "b") and ename in _REL_OPS:
        return "Left side of the comparison." if name == "a" else "Right side of the comparison."
    if name in ("a", "b"):
        n_par = sum(1 for _ in [c for c in f["tree"]["children"] if c["kind"] == "PARAMETER"])
        if n_par == 1:
            return "Number whose sign is changed."
        return "Number on the left of the operator." if name == "a" else "Number on the right of the operator."
    return None


def generate():
    out = ["-- " + "=" * 69,
           "--  BASIC 2 BASIC - Dartmouth BASIC, editions 1 to 4",
           "--  GENERATED FILE from data/dartmouth.py: edit that file and regenerate.",
           "-- " + "=" * 69, "", "PRAGMA foreign_keys = ON;", "BEGIN;", ""]
    w = out.append

    for m in MACHINES:
        w(row("machine", m))
    for mid, kind, provided, notes in MACHINE_PERIPHERALS:
        w(row("machine_peripheral", dict(machine_id=mid, kind=kind, provided=provided, notes=notes)))
    for lay in LAYERS:
        w(row("layer", lay))
    for d, stack, machines in DIALECTS:
        w(row("dialect", d))
        for pos, lid in enumerate(stack, start=1):
            w(row("dialect_layer", dict(dialect_id=d["id"], layer_id=lid, position=pos)))
        for mid, default in machines:
            w(row("machine_dialect", dict(machine_id=mid, dialect_id=d["id"], medium="OTHER", is_default=default,
                                          notes="Compiler on the time-sharing system.")))
    for k, m in enumerate(MACHINES):
        cs_id = ID + 1 + k
        w(row("charset", dict(id=cs_id, machine_id=m["id"], **dict(CHARSET, code=f"ASR33_{m['code']}"))))
        for gr in glyph_rows(cs_id):
            w(row("glyph", gr))
        uk_id = ID + 11 + k
        w(row("charset", dict(id=uk_id, machine_id=m["id"], base_charset_id=cs_id,
                              **dict(CHARSET_UK, code=f"ASR33_UK_{m['code']}"))))
        w(row("glyph", dict(charset_id=uk_id, code=36, bitmap=ASR33_GLYPHS[POUND], unicode="\u00a3",
                            unicode_name="POUND SIGN", name="Pound sign",
                            notes="UK print head: in place of $. Reconstruction from a TrueType font.")))
        for code in range(32, 96):
            w(row("screen_code", dict(machine_id=m["id"], code=code, glyph_code=code)))
        for kind, status, notes in MACHINE_TABLES + [("FIRMWARE_COMMANDS",) + MACHINE_FW_STATUS[m["id"]]]:
            w(f"INSERT INTO table_status (table_kind_id, machine_id, status, notes) "
              f"SELECT id, {m['id']}, {q(status)}, {q(notes)} FROM table_kind WHERE code = {q(kind)};")
    for s in SOURCES:
        w(row("source", dict(zip(("id", "title", "author", "publisher", "year", "kind", "url", "notes"), s))))
    # the commands of the time-sharing system, as firmware of the machines (after the sources: source_id)
    fw_pkind, fw_counter = {}, dict(par=ID + 5000, node=ID * 10 + 50000)
    for fw in FIRMWARE_DTSS:
        w(row("firmware", dict(id=fw["id"], machine_id=fw["machine"], code=fw["code"], name=fw["name"],
                               kind="OPERATING_SYSTEM", rom_range=None, parse_mode="WHOLE_LINE",
                               error_effect=fw["error_effect"], prompt=fw["prompt"], input_buffer_size=None,
                               overflow_effect=None, notes=fw["notes"])))
        for code, effect in fw["keys"]:
            if code in EDITING_KEY_CODES:
                continue
            w(row("firmware_input_key", dict(firmware_id=fw["id"], code=code, effect=effect)))
        for pos, (name, syntax, actions, descr, ev, src, page) in enumerate(fw["commands"], start=1):
            cid = fw["id"] * 100 - ID * 99 + pos          # ID + 100 * n + position, n = number of the firmware
            w(row("firmware_command", dict(id=cid, firmware_id=fw["id"], position=pos, name=name, syntax=syntax,
                                           description=descr, evidence=ev, source_id=src, page=page)))
            for action, coverage, anotes in actions:
                w(f"INSERT INTO firmware_command_action (firmware_command_id, action_id, coverage, notes) "
                  f"SELECT {cid}, id, {q(coverage)}, {q(anotes)} FROM action WHERE code = {q(action)};")
            params, tree = fw_tree(fw["id"], syntax)
            par_ids = {}
            for name, pdescr in params:
                if not fw_pkind.get(fw["id"]):
                    fw_pkind[fw["id"]] = FW_LINE_KIND_ID + fw["id"] - ID
                    w(row("parameter_kind", dict(id=fw_pkind[fw["id"]], firmware_id=fw["id"], code="LINE_NUMBER",
                                                 name="Line number", nature="LITERAL",
                                                 type_class_id=TYPE_CLASS["INTEGER"], radix=10,
                                                 notes="A line of the program, typed in decimal digits.")))
                fw_counter["par"] += 1
                par_ids[name] = fw_counter["par"]
                w(row("parameter", dict(id=fw_counter["par"], firmware_command_id=cid, name=name, conversion="NONE",
                                        description=pdescr, evidence=ev)))

            def fw_node(nd, parent, position):
                fw_counter["node"] += 1
                nid = fw_counter["node"]
                r = dict(id=nid, firmware_command_id=cid, parent_id=parent, position=position, kind=nd["kind"],
                         notes=nd.get("notes"))
                if nd["kind"] == "LITERAL":
                    r["text"] = nd["text"]
                elif nd["kind"] == "PARAMETER":
                    r.update(parameter_id=par_ids[nd["name"]], parameter_kind_id=fw_pkind[fw["id"]])
                w(row("syntax_node", r))
                for j, c in enumerate(nd["children"], start=1):
                    fw_node(c, nid, j)
            fw_node(tree, None, 1)
    for k, pr in enumerate(PROCEDURES_DTSS, start=1):
        pid = ID + k
        w(row("procedure", dict(id=pid, code=pr["code"], name=pr["name"], dialect_id=None, machine_id=pr["machine"],
                                detail="STEPS", description=pr["description"], verified=0, source_id=pr["source"],
                                page=pr["page"])))
        for pos, (kind, text, fwc, expected) in enumerate(pr["steps"], start=1):
            w(row("procedure_step", dict(procedure_id=pid, position=pos, kind=kind, text=text,
                                         firmware_command_id=fwc, entry_id=None, expected_result=expected)))
        for code, coverage, note in pr["actions"]:
            w(f"INSERT INTO procedure_action (procedure_id, action_id, coverage, notes) "
              f"SELECT {pid}, id, {q(coverage)}, {q(note)} FROM action WHERE code = {q(code)};")
    w("")

    # cumulative state: code -> id of the latest version, over the layers seen so far
    type_id, vkind_id, pkind_id, feature_id, error_id, error_msg, keyword_id = {}, {}, {}, {}, {}, {}, {}
    entry_latest = {}            # (name, cat) -> dict(id, entry, form_ids, par_ids, errors, examples)
    counter = dict(dt=ID, vk=ID, pk=ID, kw=ID, entry=ID, form=ID, par=ID, node=ID * 10, err=ID)

    def node(n, form_id, parent, position, par_ids):
        counter["node"] += 1
        nid = counter["node"]
        kind = n["kind"]
        r = dict(id=nid, form_id=form_id, parent_id=parent, position=position, kind=kind,
                 attached=1 if n.get("att") else 0, meaning=n.get("meaning"))
        if kind == "LITERAL":
            r["text"] = n["text"]
        elif kind == "KEYWORD":
            r["keyword_id"] = keyword_id[n["text"]]
        elif kind == "PARAMETER":
            r["parameter_id"] = par_ids[n["name"]]
            r["parameter_kind_id"] = pkind_id[n["pkind"]]
        elif kind == "REPEAT":
            r.update(separator=n["separator"], min_occ=n["min_occ"], max_occ=n["max_occ"])
        w(row("syntax_node", r))
        for k, c in enumerate(n["children"], start=1):
            node(c, form_id, nid, k, par_ids)

    def parameter_names(n, acc):
        if n["kind"] == "PARAMETER" and n["name"] not in acc:
            acc.append(n["name"])
        for c in n["children"]:
            parameter_names(c, acc)
        return acc

    base_of = {x["layer"]["id"]: x["base"] for x in LAYER_DATA}
    struct_ids = {}
    counter.update(bs=ID + 8000, bsp=ID + 8100)
    snapshots = {}               # layer id -> state after that layer (stacks can branch: Card BASIC)
    for ld in LAYER_DATA:
        lid = ld["layer"]["id"]
        if ld["base"] is None:
            type_id, vkind_id, pkind_id, feature_id, error_id, error_msg, keyword_id = {}, {}, {}, {}, {}, {}, {}
            entry_latest = {}
        else:
            (type_id, vkind_id, pkind_id, feature_id, error_id, error_msg, keyword_id,
             entry_latest) = copy.deepcopy(snapshots[ld["base"]])
        w(f"-- ================= layer {ld['layer']['code']}")
        for cc in ld.get("character_codes", []):
            w(row("character_code", cc))
        for kc in ld.get("key_codes", []):
            w(row("key_code", kc))
        for cc in ld.get("card_codes", []):
            w(row("card_code", cc))
        for area, mname, kind, fixed, points, mnotes in ld.get("memory_pointers", []):
            w(row("memory_pointer", dict(layer_id=lid, area=area, name=mname, kind=kind, fixed_value=fixed,
                                         points_to=points, notes=mnotes, evidence="INFERRED")))
        for cs in ld.get("control_structures", []):
            (cid, kind, storage, loc, fsize, dlim, maxd, ovf, unf, descr, old) = cs[:11]
            ev = cs[11] if len(cs) > 11 else "MANUAL"
            fields = cs[12] if len(cs) > 12 else []
            w(row("control_structure", dict(id=cid, layer_id=lid, kind_id=CS_KIND[kind], storage=storage, location=loc,
                                            frame_size=fsize, depth_limit=dlim, max_depth=maxd, overflow_error=ovf,
                                            underflow_error=unf, description=descr, evidence=ev,
                                            operation="REPLACE" if old else "ADD", redefines_id=old)))
            for k, (fname, off, size, fdescr) in enumerate(fields, 1):
                w(row("control_structure_field", dict(control_structure_id=cid, position=k, name=fname, offset=off,
                                                      size=size, description=fdescr,
                                                      evidence="INFERRED")))
        for kind, status, notes in ld["tables"]:
            w(f"INSERT INTO table_status (table_kind_id, layer_id, status, notes) "
              f"SELECT id, {lid}, {q(status)}, {q(notes)} FROM table_kind WHERE code = {q(kind)};")
        if lid in EDITOR_TABLE_STATUS:
            st, stn = EDITOR_TABLE_STATUS[lid]
            w(f"INSERT INTO table_status (table_kind_id, layer_id, status, notes) "
              f"SELECT id, {lid}, {q(st)}, {q(stn)} FROM table_kind WHERE code = 'EDITING';")
        if lid in EDITOR_CONFIGS:
            ec = EDITOR_CONFIGS[lid]
            w(row("editor_config", dict(id=ec["id"], layer_id=lid, code=ec["code"], name=ec["name"], editor_class="NONE",
                                        edit_entry_id=None, is_default=1, position=1, notes=None,
                                        operation=ec["operation"], redefines_id=ec["redefines"])))
            for k, (opc, (kkey, kmod, kmach), enotes, eev, esrc, epage) in enumerate(ec["rows"], 1):
                kid = [r["id"] for r in TTY_KEYS if r["key"] == kkey and r["modifier"] == kmod
                       and r.get("machine_id") == kmach]
                assert len(kid) == 1, (kkey, kmod, kmach, kid)
                w(f"INSERT INTO editor_row (id, config_id, part, operation_id, position, key_code_id, notes, evidence, "
                  f"source_id, page) SELECT {ec['id'] * 10 + k}, {ec['id']}, 'ENTRY', id, {k}, {kid[0]}, {q(enotes)}, "
                  f"{q(eev)}, {esrc}, {q(epage)} FROM editor_operation WHERE code = {q(opc)};")
        for code, name, suffix, cls, mn, mx, maxlen, prec, notes in ld["data_types"]:
            counter["dt"] += 1
            old = type_id.get(code)
            w(row("data_type", dict(id=counter["dt"], layer_id=lid, code=code, name=name, suffix=suffix,
                                    **TYPE_FORMAL.get((lid, code), {}),
                                    type_class_id=TYPE_CLASS[cls], minimum=mn, maximum=mx, max_length=maxlen,
                                    precision=prec, operation="REPLACE" if old else "ADD", redefines_id=old,
                                    notes=notes)))
            type_id[code] = counter["dt"]
        for code, name, dtype, dims, rule, pattern, maxlen, sig, examples, notes in ld["variable_kinds"]:
            counter["vk"] += 1
            old = vkind_id.get(code)
            w(row("variable_kind", dict(id=counter["vk"], layer_id=lid, code=code, name=name,
                                        data_type_id=type_id[dtype], dimensions=dims, name_rule=rule,
                                        name_pattern=pattern, max_name_length=maxlen, significant_chars=sig,
                                        examples=examples, notes=notes, operation="REPLACE" if old else "ADD",
                                        role=VARIABLE_ROLE.get(code, "GENERAL"),
                                        redefines_id=old)))
            vkind_id[code] = counter["vk"]
        for code, name, nature, cls, vkind, notes in ld["parameter_kinds"]:
            counter["pk"] += 1
            old = pkind_id.get(code)
            w(row("parameter_kind", dict(id=counter["pk"], layer_id=lid, code=code, name=name, nature=nature,
                                         type_class_id=TYPE_CLASS[cls] if cls else None,
                                         variable_kind_id=vkind_id[vkind] if vkind else None,
                                         data_type_id=type_id[PKIND_TYPE[code]] if code in PKIND_TYPE else None, notes=notes,
                                         is_line_number=1 if code in PKIND_LINE else 0,
                                         minimum=PKIND_LINE[code][0] if code in PKIND_LINE else None,
                                         maximum=PKIND_LINE[code][1] if code in PKIND_LINE else None,
                                         condition_value=PKIND_CONDITION.get(code) if nature == "CONDITION" else None,
                                         operation="REPLACE" if old else "ADD", redefines_id=old)))
            pkind_id[code] = counter["pk"]
        for code, value, verified, notes in ld["features"]:
            old = feature_id.get(code)
            w(f"INSERT INTO feature (layer_id, feature_kind_id, value, verified, notes, operation, redefines_id) "
              f"SELECT {lid}, id, {q(value)}, {1 if verified else 0}, {q(notes)}, {q('REMOVE' if value == REMOVED else 'REPLACE' if old else 'ADD')}, "
              f"{old or 'NULL'} FROM feature_kind WHERE code = {q(code)};")
            # the feature id is not explicit: find it by layer and kind
            feature_id[code] = f"(SELECT f.id FROM feature f JOIN feature_kind k ON k.id = f.feature_kind_id " \
                               f"WHERE f.layer_id = {lid} AND k.code = {q(code)})"
        for code, message, descr, op in ld["errors"]:
            counter["err"] += 1
            old = error_id.get(code)
            if op == "REMOVE":
                assert old, code
                w(row("error", dict(id=counter["err"], layer_id=lid, code=code, message=error_msg[code],
                                    operation="REMOVE", redefines_id=old)))
                del error_id[code]
                continue
            operation = "REPLACE" if old else "ADD"
            assert (op == "REPLACE") == bool(old) or op is None, (code, op)
            w(row("error", dict(id=counter["err"], layer_id=lid, code=code, message=message, operation=operation,
                                redefines_id=old, description=descr)))
            error_id[code], error_msg[code] = counter["err"], message
        for selector, value, code, cause, verified in ld["error_rules"]:
            assert code in error_id, code
            w(row("error_rule", dict(layer_id=lid, selector=selector, selector_value=value, error_code=code,
                                     cause=cause, verified=verified)))
        for text, notes in ld["keywords"]:
            counter["kw"] += 1
            assert text not in keyword_id, text
            w(row("keyword", dict(id=counter["kw"], layer_id=lid, text=text, notes=notes)))
            keyword_id[text] = counter["kw"]
        w("")

        names = [(e["name"], e["cat"]) for e in ld["entries"]]
        assert len(names) == len(set(names)), "duplicate entry"
        layer_names = {e["name"] for e in ld["entries"]}
        assert set(ld["entry_errors"]) <= layer_names, set(ld["entry_errors"]) - layer_names
        assert set(ld["examples"]) <= layer_names, set(ld["examples"]) - layer_names
        first_of_name = {}
        for e in ld["entries"]:
            first_of_name.setdefault(e["name"], (e["name"], e["cat"]))
        layer_entry_ids, layer_forms = {}, {}
        for e in ld["entries"]:
            key = (e["name"], e["cat"])
            prev = entry_latest.get(key)
            counter["entry"] += 1
            eid = counter["entry"]
            layer_entry_ids.setdefault(e["name"], eid)
            src = e["src"] or ld["src"]
            if e["remove"]:
                assert prev, key
                w(row("entry", dict(id=eid, layer_id=lid, name=e["name"], category_id=category_id(e["cat"]),
                                    operation="REMOVE", redefines_id=prev["id"], difference_notes=e["diff"])))
                del entry_latest[key]
                continue
            assert (prev is None) == (e["diff"] is None), (key, "REPLACE needs diff, ADD must not have it")
            w(f"-- {e['name']} ({e['cat']})")
            w(row("entry", dict(id=eid, layer_id=lid, name=e["name"], category_id=category_id(e["cat"]),
                                operation="REPLACE" if prev else "ADD", redefines_id=prev["id"] if prev else None,
                                description=e["descr"], difference_notes=e["diff"], notes=e["notes"],
                                no_errors=1 if (lid, e["name"]) in NO_ERRORS else 0,
                                usage_mode=usage_mode(e))))
            w(row("entry_source", dict(entry_id=eid, source_id=src, page=e["page"])))
            entry_par_ids, form_ids = {}, {}
            for k, f in enumerate(e["forms"], start=1):
                counter["form"] += 1
                fid = counter["form"]
                form_ids[k] = fid
                ret = f["ret"]
                w(row("syntax_form", dict(
                    id=fid, entry_id=eid, position=k, title=f["title"], description=f["descr"],
                    original_syntax=f["orig"], source_id=src, page=f["page"] or e["page"],
                    return_type_id=type_id[ret[0]] if ret else None,
                    return_min=ret[1] if ret else None, return_max=ret[2] if ret else None,
                    return_min_inclusive=ret[3] if ret and len(ret) > 3 else 1,
                    return_max_inclusive=ret[4] if ret and len(ret) > 4 else 1,
                    precedence=f["prec"], associativity=f["assoc"],
                    **({"returns_value": 0} if e["name"] in NO_VALUE_FORMS else {}),
                    operator_class_id=OPERATOR_CLASS[f["op"]] if f["op"] else None,
                    evidence=f["ev"] or ("MANUAL" if ret and (ret[1] is not None or ret[2] is not None) else None))))
                par_ids = {}
                for name in parameter_names(f["tree"], []):
                    d = f["par"].get(name, {})
                    pev = d.get("ev", "MANUAL" if d else None)
                    counter["par"] += 1
                    par_ids[name] = counter["par"]
                    assert d.get("error") is None or d["error"] in error_id, d.get("error")
                    w(row("parameter", dict(
                        id=counter["par"], form_id=fid, name=formulaic(e["name"], name, k)[0],
                        conversion=d.get("conversion", "NONE"), error_code=d.get("error"),
                        missing_line=d.get("missing_line"),
                        description=formulaic(e["name"], name, k)[1] or d.get("descr") or default_par_descr(e["name"], f, name),
                        evidence=pev)))
                    if "limit" in d:
                        lim = d["limit"]
                        w(row("parameter_limit", dict(parameter_id=counter["par"], minimum=lim[0], maximum=lim[1],
                                                      notes=lim[2] if len(lim) > 2 else None,
                                                      min_inclusive=lim[3] if len(lim) > 3 else 1,
                                                      max_inclusive=lim[4] if len(lim) > 4 else 1, evidence=pev)))
                    for value, meaning in d.get("allowed", []):
                        w(row("allowed_value", dict(parameter_id=counter["par"], value=value, meaning=meaning,
                                                    evidence=pev)))
                if e["name"] == "INT" and e["cat"] == "FUNCTION":
                    w(row("form_conversion", dict(form_id=fid, from_standard_type_id=6, to_standard_type_id=6,
                                                  mode="TRUNCATE" if lid == L1 else "FLOOR",
                                                  notes="The result is still a real number.",
                                                  evidence="TESTED" if lid == L1 else "MANUAL")))
                node(f["tree"], fid, None, 1, par_ids)
                entry_par_ids.update({(k, name): pid for name, pid in par_ids.items()})
                for code, coverage, note in f["actions"]:
                    w(f"INSERT INTO form_action (form_id, action_id, coverage, notes) "
                      f"SELECT {fid}, id, {q(coverage)}, {q(note)} FROM action WHERE code = {q(code)};")
            layer_forms.setdefault(e["name"], (eid, dict(form_ids)))
            # errors and examples: those of this layer, or (for a REPLACE) those of the previous version;
            # a name shared by two categories (=) gives them to the first one only
            is_first = first_of_name[e["name"]] == key
            own_err = ld["entry_errors"].get(e["name"]) if is_first else None
            own_ex = ld["examples"].get(e["name"]) if is_first else None
            errors = own_err if own_err is not None else (prev["errors"] if prev else [])
            examples = own_ex if own_ex is not None else (prev["examples"] if prev else [])
            examples_src = src if own_ex is not None else (prev["ex_src"] if prev else src)
            for k, x in enumerate(errors, start=1):
                if x["code"] not in error_id:
                    continue          # error no longer in this edition
                targets = ([(x["form"], entry_par_ids[(x["form"], x["par"])])] if x["form"] and x["par"] else
                           [(x["form"], None)] if not x["par"] else
                           [(fk, pid) for (fk, name), pid in entry_par_ids.items() if name == x["par"]])
                assert targets, (e["name"], x)
                for fk, pid in targets:
                    if fk and fk not in form_ids:
                        continue
                    w(row("entry_error", dict(entry_id=eid, form_id=form_ids[fk] if fk else None, parameter_id=pid,
                                              error_code=x["code"], operation="REMOVE" if x["remove"] else "ADD",
                                              cause=x["cause"], verified=x["verified"], position=k)))
            for k, x in enumerate(examples, start=1):
                w(row("example", dict(entry_id=eid, form_id=form_ids.get(x["form"] or (1 if len(form_ids) == 1 else 0)),
                                      position=k, title=x["title"], description=x["description"],
                                      code=x["code"], expected_result=x["expected"], verified=1 if x["verified"] else 0,
                                      source_id=(x["src"] or examples_src) if x["manual"] else None,
                                      page=x["page"] if x["manual"] else None)))
            entry_latest[key] = dict(id=eid, errors=errors, examples=examples, ex_src=examples_src)
            w("")

        for a, b, kind in ld["references"]:
            ida = layer_entry_ids.get(a) or next(v["id"] for (n, c), v in entry_latest.items() if n == a)
            idb = layer_entry_ids.get(b) or next(v["id"] for (n, c), v in entry_latest.items() if n == b)
            w(row("reference", dict(entry_id=ida, related_entry_id=idb, kind=kind)))
        for code, sname, kcode, parts in BLOCK_STRUCTURES.get(lid, []):
            counter["bs"] += 1
            sid = counter["bs"]
            prev_sid, b = None, ld["base"]
            while b is not None and prev_sid is None:
                prev_sid = struct_ids.get((b, code))
                b = base_of[b]
            struct_ids[(lid, code)] = sid
            w(f"INSERT INTO block_structure (id, layer_id, code, name, kind_id, operation, redefines_id) "
              f"SELECT {sid}, {lid}, {q(code)}, {q(sname)}, id, {q('REPLACE' if prev_sid else 'ADD')}, "
              f"{prev_sid if prev_sid else 'NULL'} FROM control_structure_kind WHERE code = {q(kcode)};")
            for pos, (role, ename, fpos) in enumerate(parts, start=1):
                counter["bsp"] += 1
                peid, pforms = layer_forms[ename]
                w(row("block_structure_part", dict(id=counter["bsp"], structure_id=sid, position=pos, role=role,
                                                   entry_id=peid, form_id=pforms[fpos] if fpos else None)))
        for k, text in enumerate(ld["open_questions"], start=1):
            w(row("open_question", dict(layer_id=lid, position=k, question=text)))
        snapshots[lid] = copy.deepcopy((type_id, vkind_id, pkind_id, feature_id, error_id, error_msg, keyword_id,
                                        entry_latest))
        w("")
    # the line numbers of the DTSS commands (firmware kinds, written before the data types) are literals of the LONG type
    w(f"UPDATE parameter_kind SET data_type_id = {type_id['LONG']}, is_line_number = 1, minimum = 1, maximum = 99999 "
      f"WHERE firmware_id IS NOT NULL AND code = 'LINE_NUMBER' AND id BETWEEN {ID} AND {ID + 9999};")
    w("COMMIT;")
    return "\n".join(out) + "\n"


# ---- verified by the user on 2026-12-01 ---------------------------------------------------------------------------
# The user set verified = 1 for every example and error row whose test on DTSS-Win (compiler of February 1965, tests
# T001-T267, tests/dartmouth/CHECKLIST.md) gave PASS, i.e. the observed output equals the expected one. Not marked: the 2 FAIL
# (END #1, the power of a negative number: the expected value stays the manual's, the difference is in the note), the 8 NOT
# TESTABLE (3rd edition features the compiler lacks) and every OBSERVED case (the measure series DIM size n / PRINT labels n are
# observations, not rows of the data). Ids as in tools/testsuite/suite.py.
_VERIFIED_EXAMPLES_20261201 = ['1: ( ) #1', '1: * #1', '1: + #1', '1: / #1', '1: < #1', '1: <= #1', '1: <> #1', '1: = #1', '1: > #1', '1: >= #1', '1: ABS #1', '1: ATN #1', '1: COS #1', '1: DATA #1', '1: DEF #1', '1: DIM #1', '1: END #2', '1: EXP #1', '1: FN #1', '1: GO TO #1', '1: GOSUB #1', '1: LET #1', '1: PRINT #1', '1: PRINT #2', '1: REM #1', '1: RETURN #1', '1: SIN #1', '1: SQR #1', '1: TAN #1', '2: PRINT #1', '2: STOP #1', '3: GOSUB #1', '3: ↑ #1']
_VERIFIED_ERRORS_20261201 = ['E1 LET: ILLEGAL_VARIABLE', 'E1 LET: INCORRECT_FORMAT', 'E1 DEF: INCORRECT_FORMAT', 'E1 DEF: ILLEGAL_VARIABLE', 'E1 GO TO: INCORRECT_FORMAT', 'E1 GO TO: ILLEGAL_LINE_NUMBER', 'E1 GO TO: UNDEFINED_NUMBER', 'E1 GOSUB: INCORRECT_FORMAT', 'E1 GOSUB: ILLEGAL_LINE_NUMBER', 'E1 GOSUB: UNDEFINED_NUMBER', 'E1 FOR...TO...STEP: INCORRECT_FORMAT', 'E1 FOR...TO...STEP: TOO_MANY_LOOPS', 'E1 FOR...TO...STEP: FOR_WITHOUT_NEXT', 'E1 NEXT: NOT_MATCH_WITH_FOR', 'E1 NEXT: INCORRECT_FORMAT', 'E1 IF...THEN: INCORRECT_FORMAT', 'E1 IF...THEN: ILLEGAL_LINE_NUMBER', 'E1 IF...THEN: UNDEFINED_NUMBER', 'E1 READ: NO_DATA', 'E1 READ: ILLEGAL_VARIABLE', 'E1 DATA: TOO_MUCH_DATA', 'E1 RETURN: ILLEGAL_RETURN', 'E1 DIM: DIMENSION_TOO_LARGE', 'E1 DIM: CUT_PROGRAM_OR_DIMS', 'E1 DIM: INCORRECT_FORMAT', 'E1 DIM: ILLEGAL_VARIABLE', 'E1 DIM: ILLEGAL_LINE_NUMBER', 'E1 END: END_NOT_LAST', 'E1 END: NO_END', 'E1 PRINT: TOO_MANY_LABELS', 'E1 PRINT: INCORRECT_FORMAT', 'E3 READ: OUT_OF_DATA', 'E3 GOSUB: GOSUB_TOO_DEEP', 'E3 ↑: ZERO_NEGATIVE_POWER', 'E3 ↑: ABS_RAISED_TO_POWER', 'E3 LOG: LOG_NEGATIVE', 'E3 LOG: LOG_ZERO', 'E3 EXP: EXP_TOO_LARGE', 'E3 MAT: DIMENSION_ERROR', 'E3 MAT: NEARLY_SINGULAR', 'E3 MAT READ: OUT_OF_DATA', 'E3 INPUT: ILLEGAL_VARIABLE', 'E3 INPUT: INCORRECT_FORMAT']


def _apply_verified_20261201():
    import re as _re
    layers = {"1": ("EXAMPLES_1", "ENTRIES_1"), "2": ("EXAMPLES_2", "ENTRIES_2"), "3": ("EXAMPLES_3", "ENTRIES_3")}
    g = globals()
    for m, (ev, nv) in layers.items():
        merged = {}
        for e in g.get(nv) or []:
            if e and e.get("remove"):
                merged.pop(e["name"], None)
        merged.update(g[ev])
        for entry, items in merged.items():
            for k, ex in enumerate(items, start=1):
                if "%s: %s #%d" % (m, entry, k) in _VERIFIED_EXAMPLES_20261201:
                    ex["verified"] = True
    for ident in _VERIFIED_ERRORS_20261201:
        mm = _re.match(r"^E(\d) (.+): (\w+)$", ident)
        table = g["ENTRY_ERRORS_1"] if mm.group(1) == "1" else g["ENTRY_ERRORS_3"]
        for e in table.get(mm.group(2), []):
            if e["code"] == mm.group(3):
                e["verified"] = True


_apply_verified_20261201()

# ---------------------------------------------------------------------
# A17 (interface rules): captions, at most 4 examples per form, examples for every form.
# Captions are one specific sentence of at most 200 characters; where the example comes from the
# DTSS-Win files the source and the page are already in the example record, so the caption does not repeat them.
# Applied after _apply_verified_20261201, which numbers the examples by position.
_CAPTIONS_20261213 = {
    "1|LET|1": "Adds 2 to X and prints the new value, 4.",
    "1|PRINT|1": "Prints a label, then three sines; the commas put each value in its own zone.",
    "1|PRINT|3": "Prints one integer constant; the number is preceded by a space for its sign.",
    "1|END|2": "The program of the previous example with the line numbers the compiler needs; it prints 5.",
    "1|FOR...TO...STEP|1": "Adds the fifth powers of 1 to 100 in a loop and prints the sum.",
    "1|FOR...TO...STEP|2": "STEP 2 adds the fifth powers of the even numbers from 2 to 100 only.",
    "1|FOR...TO...STEP|3": "Prints the loop variable for 1, 2 and 3.",
    "1|FOR...TO...STEP|4": "Approximates pi with polygons whose sides are halved at every pass of the loop.",
    "1|NEXT|1": "Prints a table of X and EXP(X) for X from 0 to 20.",
    "1|NEXT|2": "An inner loop inside an outer one: each NEXT closes the variable it names, the inner loop first.",
    "1|IF...THEN|1": "Looks for the largest sine by keeping the larger value found at each step of the loop.",
    "1|IF...THEN|2": "At the first pass the IF jumps to line 50, so the loop prints ONE and then TWO.",
    "1|RETURN|1": "The same subroutine is called twice; each RETURN goes back to the line after its own GOSUB.",
    "1|DIM|1": "DIM A(20) makes a list of 20 elements; the program fills it with squares and prints the last, 400.",
    "1|REM|1": "The REM line is ignored: the program prints 9.",
    "1|SIN|1": "The sine of an angle of pi/6 radians is .5.",
    "1|SIN|2": "Prints the sine of every 10 degrees from 0 to 180.",
    "1|COS|1": "The cosine of 0 is 1.",
    "1|COS|2": "Prints the cosine of every 10 degrees from 0 to 180.",
    "1|TAN|2": "Prints the tangent of every 10 degrees from 0 to 180.",
    "1|ATN|1": "Four times the arc tangent of 1 gives pi, printed as 3.14159.",
    "1|ATN|2": "Prints the arc tangent of the numbers from -5 to 5, converted to degrees.",
    "1|EXP|1": "EXP(1) is the number e, 2.71828.",
    "1|EXP|2": "Prints EXP(X) for X from -1 to 1 in steps of .5.",
    "1|LOG|2": "Prints the natural and the common logarithm of the numbers from 1 to 10.",
    "1|SQR|2": "Prints the square root of the numbers from 0 to 10.",
    "1|ABS|1": "ABS drops the sign: the absolute value of -3.5 is 3.5.",
    "1|ABS|2": "Prints the thirds from -3.33333 to 3.33333 with their absolute values.",
    "1|RND|2": "Prints three random numbers; the third is shown as 4.12519 E-2, the form used below .1.",
    "1|INT|2": "Prints the thirds from -3.33333 to 3.33333 with their integer parts.",
    "1|FN|1": "Finds the root of a function by halving the step until the value is small enough: .837585.",
    "1|-|2": "Subtracts 5 from 2 and prints -3.",
    "1|*|1": "Multiplies 6 by 7 and prints 42.",
    "1|/|1": "Divisions are done from the left: 24/4/2 is 3.",
    "1|+|1": "Adds two numbers and prints 1593.",
    "1|( )|1": "Parentheses force the addition before the division: (7+8)/3 is 5.",
    "1|=|1": "The relation is true when the two values are equal, so the program jumps to line 50 and prints YES.",
    "1|<|1": "The relation is true when the first value is smaller, so the program prints YES.",
    "1|<=|1": "The relation is true when the first value is smaller or equal: 2 <= 2 prints YES.",
    "1|>|1": "The relation is true when the first value is larger: 3 > 2 prints YES.",
    "1|>=|1": "The relation is true when the first value is larger or equal: 2 >= 2 prints YES.",
    "1|<>|1": "The relation is true when the values differ: 1 <> 2 prints YES.",
    "2|FOR...TO...STEP|7": "The 14th open loop is refused while compiling, and the program does not run; 13 open loops are accepted.",
    "2|STOP|1": "STOP ends the run in the middle of the program: it prints 4 and not NEGATIVE.",
    "2|PRINT|3": "A semicolon prints the two values close together.",
    "2|PRINT|5": "Plots the normal curve with one asterisk for each value of X, using a function defined by DEF.",
    "3|INPUT|2": "A prompt ending in a semicolon is followed by the question mark; the typed 42 is then printed.",
    "3|INPUT|3": "A guessing game: the computer picks a number and answers TOO SMALL or TOO LARGE; the run shown stops at the last INPUT.",
    "3|RESTORE|1": "RESTORE makes READ start again from the first number: C is 1.",
    "3|SGN|1": "SGN gives -1, 0 or 1 for a negative number, zero or a positive number.",
    "3|MAT READ|1": "Reads six numbers into a matrix of 2 rows and 3 columns and prints it.",
    "3|MAT PRINT|1": "A semicolon after the matrix name prints the elements close together.",
    "3|MAT|1": "Multiplies two 2 by 2 matrices read from DATA and prints the product.",
    "3|MAT|2": "The inverse of a diagonal matrix has the inverse of each element on the diagonal.",
    "3|INT|1": "From the 3rd edition INT gives the largest integer not above the number: -2.35 gives -3.",
    "3|-|1": "In the 3rd edition the power comes first: -X↑2 with X = 3 is -9.",
    "3|↑|1": "A negative base with an integer exponent keeps the sign: (-3)↑3 is -27.",
    "3|GOSUB|1": "One subroutine calls another; the program prints DEEP.",
    "3|GOSUB|4": "A subroutine that calls itself without end stops with an error after 161 levels; only the start of the output is shown.",
    "4|LET|1": "One LET gives the same value to X and Y; the string variable A$ takes a quoted text.",
    "4|INPUT|1": "A string variable asks for text: the program greets the name typed by the user.",
    "4|READ|1": "READ takes a string and a number from the same DATA line.",
    "4|DATA|1": "A string in DATA needs no quotes unless it holds a comma.",
    "4|RESTORE|1": "RESTORE$ rewinds only the strings: C$ is X again while the numbers go on, so N is 5.",
    "4|CHANGE...TO|1": "Turns a list of character codes into a string: the codes 65 to 69 give ABCDE.",
    "4|CHANGE...TO|2": "Turns a string into a list of codes: element 0 holds the length, 1, and element 1 the code 65.",
    "4|DEF|1": "A function of several lines ends with FNEND and returns the value given to its name: ABS of -4 is 4.",
    "4|DEF|2": "A function can have no argument: FNA gives the area of a circle with the current R.",
    "4|FNEND|1": "FNEND closes a function of several lines: FNS(3) is 9.",
    "4|'|1": "An apostrophe starts a remark at the end of a line.",
    "4|RND|1": "INT(6*RND+1) gives a whole number from 1 to 6, like a die; the number changes at every run.",
    "4|COT|1": "The cotangent of an angle of .785398 radians (45 degrees) is 1.",
    "4|TAB|1": "TAB(20) moves the printing position to column 20 before the asterisk.",
    "4|NUM|1": "NUM tells how many values were typed with the last MAT INPUT, so the program can average them.",
    "1|END|1": "The program has no line numbers, so DTSS-Win rejects it with ILLEGAL NUMBER.",
    "1|DEF|1": "Defines the sine of an angle in degrees and the common logarithm, then calls both.",
    "1|PRINT|2": "No separator is needed between a label and a formula: the program prints ROOTS = 3.",
    "1|SQR|1": "The square root of -4 uses the absolute value: DTSS-Win prints SQUARE ROOT OF NEGATIVE NUMBER IN 10 and then 2.",
    "1|↑|1": "DTSS-Win keeps the sign of a negative base and prints -8.",
    "1|INT|1": "INT cuts off the decimals in the first two editions: 7.8 gives 7 and -7.8 gives -7.",
    "1|-|1": "In the first two editions the minus sign is applied before the power: -X↑2 with X = 3 is (-X)↑2, 9.",
    "1|LOG|1": "Averages the common logarithms of the integers 1 to 100 with a DEF function; the result is 1.5797.",
    "3|LOG|1": "Averages the common logarithms of the integers 1 to 100 with a DEF function; the result is 1.5797.",
    "3|GOSUB|2": "The outer subroutine calls the inner one; each prints a line and the returns go back in order to the main program.",
    "2|FOR...TO...STEP|1": "The loop body never runs; afterwards Z holds the first value minus the step, 1.",
    "2|FOR...TO...STEP|3": "After the loop the variable keeps the value of its last pass.",
    "3|GOSUB|3": "The compiler runs a subroutine that calls itself, counting down 3, 2, 1.",
    "2|FOR...TO...STEP|2": "From the 2nd edition the loop variable can be a letter followed by a digit, like X1.",
    "4|DET|1": "After MAT INV, DET holds the determinant of the matrix that was inverted: -2.",
}
_DROP_20261213 = {
    "2|FOR...TO...STEP": {"Limit computed once", "A FOR inside a FOR on the same variable", "Thirteen nested loops"},
    "2|PRINT": {"A list from element 0"},
    "C|FOR...TO...STEP": {"A FOR inside a FOR on the same variable"},
}


def _clean_descr_20261213(s):
    if not s:
        return ""
    s = _re.sub(r"From the DTSS-Win simulator files \([^)]*\)\.\s*", "", s)
    s = _re.sub(r"(Output )?[Cc]hecked on DTSS-Win \([^)]*\)( \(\w+\))?\.\s*", "", s)
    s = _re.sub(r"\(?(DTSS-Win, )?test suite of [0-9-]+\)?\.?\s*", "", s)
    return s.strip()


def _apply_captions_20261213():
    g = globals()
    tabs = (("1", "EXAMPLES_1"), ("2", "EXAMPLES_2"), ("3", "EXAMPLES_3"), ("4", "EXAMPLES_4"))
    for tag, tab in tabs:
        for entry, items in g[tab].items():
            for k, x in enumerate(items, start=1):
                x["description"] = (_CAPTIONS_20261213.get("%s|%s|%d" % (tag, entry, k))
                                    or _clean_descr_20261213(x.get("description") or ""))
    for entry, items in EXAMPLES_C.items():
        for x in items:
            base = None
            for src in (EXAMPLES_2, EXAMPLES_1):
                base = next((y for y in src.get(entry, []) if y["title"] == x["title"]), None)
                if base:
                    break
            key = "%s|%s" % (entry, x["title"])
            if key in _CAPTIONS_C_20261213:
                x["description"] = _CAPTIONS_C_20261213[key]
            elif base:
                x["description"] = "In card form: " + base["description"]
    for tag, tab in tabs + (("C", "EXAMPLES_C"),):
        for entry, items in g[tab].items():
            drop = _DROP_20261213.get("%s|%s" % (tag, entry))
            if drop:
                items[:] = [x for x in items if x["title"] not in drop]


_CAPTIONS_C_20261213 = {
    "EQU|Equal": "Reads A from the data card and jumps to line 50 when A EQU 2, so the program prints YES.",
    "LSS|Less than": "LSS is the relation less than: 1 LSS 2 is true and the program prints YES.",
    "LQU|Less than or equal": "LQU is the relation less than or equal: 2 LQU 2 is true and the program prints YES.",
    "GRT|Greater than": "GRT is the relation greater than: 3 GRT 2 is true and the program prints YES.",
    "GQU|Greater than or equal": "GQU is the relation greater than or equal: 2 GQU 2 is true and the program prints YES.",
    "NQU|Not equal": "NQU is the relation not equal: 1 NQU 2 is true and the program prints YES.",
    "PRINT|Label in single quotes": "On cards a label is written between single quotes; the program prints it followed by the square root of 2.",
    "READ|Data deck": "The data card after END holds 3 and 4; READ takes them and the program prints 7.",
    "PAGE|Two pages": "PAGE ends the first page of the printer: FIRST is on one page and SECOND on the next.",
    "MAT READ|Square matrix of any size": "The first data number sets the size M; MAT READ A(M,M) then reads the 2 by 2 matrix from the data deck.",
    "MAT PRINT|Packed": "A semicolon after the matrix name prints the elements of the 3 by 3 identity matrix close together.",
    "MAT|Inverse": "Reads a 2 by 2 diagonal matrix from the data deck and prints its inverse.",
}


def _matout_20261213(rows):
    """Text of MAT PRINT for integer matrices: zones of 15 characters, a blank line between the rows."""
    lines = []
    for r in rows:
        toks = [(" %d" % v if v >= 0 else "%d" % v) for v in r]
        lines.append("".join(t.ljust(15) for t in toks[:-1]) + toks[-1])
    return "\n\n".join(lines)


def _new_examples_20261213():
    g = globals()
    E3, E4, EC = g["EXAMPLES_3"], g["EXAMPLES_4"], g["EXAMPLES_C"]
    # 1st edition: the subtraction belongs to the second form of the minus sign
    for x in g["EXAMPLES_1"]["-"]:
        if x["title"] == "Subtraction":
            x["form"] = 2
    E3.setdefault("-", []).append(X(
        "Subtraction", "10 LET S = 2 - 5\n20 PRINT S\n30 END", "-3",
        "Subtracts 5 from 2 and prints -3, as in the 1st edition.", form=2))

    A22, B22 = [[1, 2], [3, 4]], [[10, 20], [30, 40]]
    data = "1,2,3,4,10,20,30,40"

    def mat_set(card):
        q = "" if card else ""
        out = []
        pr = "MAT PRINT C"

        def prog(body, dims, readers=None, deck=None):
            lines = ["DIM " + dims] if dims else []
            lines += body
            if card:
                text = "\n".join("%d %s" % (10 * (i + 1), s) for i, s in enumerate(lines + ["END"]))
                return text + ("\n" + deck if deck else "")
            lines2 = list(lines)
            if deck:
                lines2.append("DATA " + deck)
            lines2.append("END")
            return "\n".join("%d %s" % (10 * (i + 1), s) for i, s in enumerate(lines2))

        rd = "MAT READ A(2,2), B(2,2)" if card else "MAT READ A, B"
        rd1 = "MAT READ A(2,2)" if card else "MAT READ A"
        out.append(X("Sum", prog([rd, "MAT C = A + B", pr], "A(2,2), B(2,2), C(2,2)", deck=data),
                     _matout_20261213([[11, 22], [33, 44]]),
                     "Adds two 2 by 2 matrices read from the data and prints the sum.", form=1 if not card else 1))
        out.append(X("Difference", prog([rd, "MAT C = B - A", pr], "A(2,2), B(2,2), C(2,2)", deck=data),
                     _matout_20261213([[9, 18], [27, 36]]),
                     "Subtracts the first matrix from the second element by element and prints the difference.", form=2))
        out.append(X("Multiple", prog([rd1, "MAT C = (2) * A", pr], "A(2,2), C(2,2)", deck="1,2,3,4"),
                     _matout_20261213([[2, 4], [6, 8]]),
                     "Multiplies every element of the matrix by 2 with MAT C = (2) * A.", form=4))
        out.append(X("Zero matrix", prog(["MAT C = ZER(2,3)", pr], "C(2,3)"),
                     _matout_20261213([[0, 0, 0], [0, 0, 0]]),
                     "ZER(2,3) fills a matrix of 2 rows and 3 columns with zeros.", form=5))
        out.append(X("Ones", prog(["MAT C = CON(2,2)", pr], "C(2,2)"),
                     _matout_20261213([[1, 1], [1, 1]]),
                     "CON(2,2) fills a 2 by 2 matrix with ones.", form=6))
        out.append(X("Identity", prog(["MAT C = IDN(3)", pr], "C(3,3)"),
                     _matout_20261213([[1, 0, 0], [0, 1, 0], [0, 0, 1]]),
                     "IDN(3) makes the 3 by 3 identity matrix: ones on the diagonal, zeros elsewhere.", form=7))
        out.append(X("Transpose", prog(["MAT READ A(2,3)" if card else "MAT READ A", "MAT C = TRN(A)", pr], "A(2,3), C(3,2)",
                                       deck="1,2,3,4,5,6"),
                     _matout_20261213([[1, 4], [2, 5], [3, 6]]),
                     "TRN turns the 2 by 3 matrix into a 3 by 2 one: the rows become columns.", form=8))
        return out

    # 3rd edition: forms 1, 2, 4, 5, 6, 7, 8 (Product and Inverse have an example)
    E3["MAT"] = E3["MAT"] + mat_set(False)
    # 4th edition: same forms and the copy (form 10); it keeps the examples of the 3rd edition
    copy4 = copy.deepcopy(E3["MAT"])
    E4["MAT"] = copy4 + [X("Copy", "10 DIM A(2,2), B(2,2)\n20 MAT READ A\n30 MAT B = A\n40 MAT PRINT B\n50 DATA 1,2,3,4\n60 END",
                           _matout_20261213([[1, 2], [3, 4]]),
                           "MAT B = A copies every element of A into B.", form=10)]
    # Card BASIC: the product (form 3) and the other forms, with the data deck after END
    cm = mat_set(True)
    EC["MAT"] = EC["MAT"] + cm + [X(
        "Product", "10 DIM A(2,2), B(2,2), C(2,2)\n20 MAT READ A(2,2), B(2,2)\n30 MAT C = A * B\n40 MAT PRINT C\n50 END\n1,2,3,4,0,1,1,0",
        _matout_20261213([[2, 1], [4, 3]]),
        "Multiplies a 2 by 2 matrix by the matrix that swaps its columns and prints the product.", form=3)]

    # 4th edition: RESTORE with the other two forms
    E4["RESTORE"] = E4["RESTORE"] + [
        X("Both lists", '10 READ A, A$\n20 RESTORE\n30 READ B, B$\n40 PRINT B; B$\n50 DATA 5, "Z"\n60 END', " 5 Z",
          "RESTORE rewinds the numbers and the strings together, so B and B$ read the first values again.", form=1),
        X("Numbers", '10 READ A, B$\n20 RESTORE*\n30 READ C\n40 PRINT A; C; B$\n50 DATA 1, "X"\n60 END', " 1  1 X",
          "RESTORE* rewinds only the numbers: C reads 1 again while B$ keeps the string it read.", form=2)]

    # 4th edition: each relation holds between numbers (form 1) and between strings (form 2)
    rels = {"=": ('"ABC "', '"ABC"', "Equal", "Trailing blanks do not count, so \"ABC \" equals \"ABC\" and the program prints YES."),
            "<>": ('"ABC"', '"ABD"', "Not equal", "Strings that differ in the last letter are not equal, so the program prints YES."),
            ">": ('"B"', '"A"', "Greater than", "B comes after A in alphabetical order, so A$ > B$ is true and the program prints YES."),
            ">=": ('"B"', '"B"', "Greater than or equal", "Equal strings satisfy >=, so the program prints YES."),
            "<": ('"A"', '"B"', "Less than", "A comes before B in alphabetical order, so A$ < B$ is true and the program prints YES."),
            "<=": ('"A"', '"A"', "Less than or equal", "Equal strings satisfy <=, so the program prints YES.")}
    num = {"=": (2, 2), "<>": (1, 2), ">": (3, 2), ">=": (2, 2), "<": (1, 2), "<=": (2, 2)}
    for op, (a, b, title, cap) in rels.items():
        n1, n2 = num[op]
        E4[op] = [
            X(title, "10 IF %d %s %d THEN 40\n20 PRINT \"NO\"\n30 GO TO 99\n40 PRINT \"YES\"\n99 END" % (n1, op, n2), "YES",
              "The relation holds between the numbers %d and %d, so the program prints YES." % (n1, n2), form=1),
            X("%s, strings" % title, "10 LET A$ = %s\n20 LET B$ = %s\n30 IF A$ %s B$ THEN 60\n40 PRINT \"NO\"\n50 GO TO 99\n60 PRINT \"YES\"\n99 END" % (a, b, op),
              "YES", cap, form=2)]


def _print_forms_20261214():
    g = globals()
    for tab in ("EXAMPLES_1", "EXAMPLES_2", "EXAMPLES_3", "EXAMPLES_4", "EXAMPLES_C"):
        for x in g[tab].get("PRINT", []):
            x["form"] = 2 if x["title"] in ("Label followed by a value", "Label in single quotes") else 1
    g["EXAMPLES_2"]["PRINT"].append(X(
        "Label and value", '10 LET T = 7\n20 PRINT "TOTAL =" T\n30 END', "TOTAL = 7",
        "A label followed directly by a variable needs no separator.", form=2))
    g["EXAMPLES_4"]["PRINT"].append(X(
        "Label and string", '10 LET N$ = "ANN"\n20 PRINT "HELLO" N$\n30 END', "HELLO ANN",
        "A label followed directly by a string variable needs no separator.", form=2))
    g["EXAMPLES_C"]["PRINT"].insert(0, X(
        "Items on a card", "10 PRINT 1, 2\n20 END", " 1             2",
        "A comma moves the second number to the next zone of 15 columns.", form=1))


_apply_captions_20261213()
_new_examples_20261213()
_print_forms_20261214()


if __name__ == "__main__":
    target = os.path.join(os.path.dirname(os.path.abspath(__file__)), "dartmouth.sql")
    with open(target, "w", encoding="utf-8") as f:
        f.write(generate())
    print(f"written {target}")
