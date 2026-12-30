"""BASIC 2 BASIC - data source for Casio FX-700P BASIC.

Generates data/fx700p.sql:   python data/fx700p.py

Syntax trees are written with the same small language as data/zx80.py:
    S(...)  sequence          C(...)  choice            O(x)  optional
    R(x, sep=",", min=1)      repeat
    K("PRINT")  keyword       L(",")  literal           P("name", "NUM_EXPR")  parameter
Common options: att=True (attached to the previous item), meaning="...".

Everything here comes from the manual [1] unless a note says otherwise, and
nothing has been tested on the real machine yet (some results of the PokecomGO2
simulator, source [9], are in the notes, never as verified): parameters, forms and tables are MANUAL (or
INFERRED where Claude deduced them), features, errors and examples are not
verified. original_syntax holds the formats of the Program Command List
(manual pp. 66-68) and of the function table (p. 61).

Every explicit id is ID + n, so that the rows never collide with those of
the other dialects (data/zx80.py uses 1, 2, 3...).

Sources: [1] Casio, "FX-700P Instruction Manual" (scan, 72 pages);
[2] Casio, "FX-730P Owner's Manual", section 4-8 "Using a PB-100 program";
[3] M. von Cube, "Casio utilities" (mvcsys.de); [4] P. Piatek, "Casio
FX-700P - hardware"; [5] P. Piatek, bas2fx70.c (converts an ASCII BASIC
program to the FX-700P tape image: keyword tokens, ASCII -> Casio character
table, line format); [6] image of the 128 glyphs, 5x7 pixels, 16x8 grid
(data/sources/fx700p/fx700p_charset.png); [7] P. Piatek, "Casio FX-700P - data
formats" (memory map, variables, program lines, file formats).
"""

import os
import re

ID = 100000                       # offset of every explicit id of this dialect

# ---------------------------------------------------------------------
# References to the base data (data/base.sql)
# ---------------------------------------------------------------------
TYPE_CLASS = {"NUMERIC": 1, "INTEGER": 2, "REAL": 3, "STRING": 4, "ANY": 5, "BOOLEAN": 6}
CATEGORY = {"STATEMENT": 1, "FUNCTION": 3, "OPERATOR": 4, "SYSTEM_VARIABLE": 5, "RESERVED_VARIABLE": 6}


def category_id(cat):
    """The category COMMAND is no longer used (2026-11-27): an entry written here as a COMMAND is
    stored as a STATEMENT with usage_mode DIRECT (see usage_mode())."""
    return CATEGORY["STATEMENT" if cat == "COMMAND" else cat]


# Statements usable manually and in a program (PB-100 manual, source [12], 5-6: PRINT examples typed in manual
# mode, VAC, SET, PUT, GET "manually or in a program", MODE as the key); the others are inferred as program only.
USAGE_BOTH = {"=", "PRINT", "VAC", "MODE", "SET", "PUT", "GET"}


def usage_mode(e, explicit=None):
    """entry.usage_mode: an explicit value, else DIRECT for the entries written as COMMAND, BOTH for functions,
    operators and the statements of USAGE_BOTH, PROGRAM for the other statements (inferred)."""
    if explicit or e.get("usage"):
        return explicit or e.get("usage")
    if e["cat"] == "COMMAND":
        return "DIRECT"
    return "BOTH" if e["cat"] in ("FUNCTION", "OPERATOR") or e["name"] in USAGE_BOTH else "PROGRAM"
OPERATOR_CLASS = {"ARITHMETIC": 1, "BITWISE": 2, "CONDITIONAL": 3, "LOGICAL": 4, "INDIRECTION": 5,
                  "RELATIONAL": 6, "STRING": 7, "GROUPING": 8, "UNARY_ARITHMETIC": 9, "FUNCTION_CALL": 10}

# ---------------------------------------------------------------------
# Dialect identity
# ---------------------------------------------------------------------
MACHINE = dict(id=2, code="FX700P", name="Casio FX-700P", manufacturer="Casio", year=None, char_encoding="PROPRIETARY",
               # Basic facts of the machine page (decision of the user, 2026-12-05): LCD of text characters, no sound.
               video_kind="TERMINAL_BW", video_graphics="TEXT_ONLY", video_provided="NATIVE", sound_kind="NONE",
               cpu="Hitachi HD61913A01 (4-bit, internal ROM) (source [4])",
               notes="Programmable calculator: 12-position 5x7 dot matrix LCD, 1568 program steps with "
                     "26 memories (up to 222), 10 program areas P0-P9. Two HD61914A RAM chips at $0000-$07FF and "
                     "$0800-$0FFF (source [4]). Options: FA-3 cassette interface, mini printer.")
# Machines that share the dialect: the same calculator with less memory and a keyboard
# without the F functions (according to the editor's sources).
# Video, sound and options are those of the FX-700P: only the installed RAM differs (statement of the user, 2026-12-05).
SAME_FACTS = dict(video_kind="TERMINAL_BW", video_graphics="TEXT_ONLY", video_provided="NATIVE", sound_kind="NONE")
OTHER_MACHINES = [
    dict(id=ID + 2, code="PB100", name="Casio PB-100", manufacturer="Casio", year=1982, char_encoding="PROPRIETARY", **SAME_FACTS,
         cpu="Hitachi HD61913A01, as in the FX-700P (service manual, checked by the editor)",
         notes="The FX-700P with less memory: 544 steps, 26 memories expandable to 94; with the OR-1 RAM pack "
               "as much as the FX-700P (222 memories, 1,568 steps: PB-100 manual, section on memory, and PC-4 service manual; "
               "the specifications page of the PB-100 manual reads 1,668 in its text layer). Keys with one or "
               "two operations ([[S]]); the functions have no [[F]] key and are typed letter by letter."),
    dict(id=ID + 3, code="TRS80_PC4", name="Tandy Radio Shack TRS-80 PC-4", manufacturer="Tandy Radio Shack", char_encoding="PROPRIETARY", **SAME_FACTS,
         year=1983,
         cpu="Hitachi HD61913A01, as in the FX-700P (service manual, checked by the editor)", notes="The Casio PB-100 sold under the Radio Shack name."),
]
DIALECT = dict(id=2, code="CASIO_FX700P", name="Casio FX-700P BASIC", version=None, author="Casio", year=None,
               description="The BASIC of the Casio FX-700P pocket computer, shared with the PB-100 and the TRS-80 PC-4: "
                           "statements and functions are typed with the [[S]] and [[F]] keys, there is no LET, and comparisons "
                           "are only possible inside IF.",
               notes="BASIC of a programmable calculator: numeric variables A-Z, character variables A$-Z$ "
                     "of up to 7 characters and the exclusive character variable $ of up to 30. The same "
                     "BASIC runs on the Casio PB-100 (less memory, no [[F]] key for the functions) and on its "
                     "rebrandings TRS-80 PC-4 and Olympia OP-544. Memory addresses in the tables are those "
                     "of the FX-700P.")
LAYER = dict(id=2, code="FX700P_core", name="Casio FX-700P BASIC", kind="CORE", year=None)
LAYER_PARTIES = [("O_CASIO", "DEVELOPER")]      # table layer_party; the party codes are those of the table party (Tassonomia)

SRC_MANUAL = ID + 1
SOURCES = [
    (SRC_MANUAL, "FX-700P Instruction Manual", None, "Casio", None, "MANUAL", None,
     "Scanned English manual, 72 pages; the pages cited are the printed ones."),
    (ID + 2, "FX-730P Owner's Manual, 4-8 Using a PB-100 Program", None, "Casio", None, "MANUAL",
     "https://www.manualslib.com/manual/1058309/Casio-Fx-730p.html?page=93",
     "Differences between the PB-100/FX-700P BASIC and the FX-730P one."),
    (ID + 3, "Casio utilities", "Marcus von Cube", None, None, "WEB", "https://www.mvcsys.de/doc/casioutil.html",
     "The FX-700P does not understand REM; the internal encoding is not ASCII."),
    (ID + 4, "Casio FX-700P - hardware", "Piotr Piatek", None, None, "WEB",
     "https://calculators.pdp-11.ru/hardware.htm", "Microprocessor and RAM chips."),
    (ID + 5, "bas2fx70.c", "Piotr Piatek", None, None, "WEB", "https://mk.bs0dd.net/piotr433/programs.htm",
     "C source of a converter from ASCII BASIC to the FX-700P tape image: keyword tokens, table from ASCII to "
     "the Casio character codes, format of a program line and of the tape file."),
    (ID + 6, "FX-700P character set (image)", "Piotr Piatek", None, None, "IMAGE", "https://mk.bs0dd.net/piotr433/charset1.png",
     "Image charset1.png of the page of source [7]: the 128 glyphs, 5x7 pixels, in a 16x8 grid for the codes 0-127. "
     "The local file data/sources/fx700p/fx700p_charset.png (80x56 pixels, one pixel per dot) holds the same grid."),
    (ID + 7, "Casio FX-700P - data formats", "Piotr Piatek", None, None, "WEB",
     "https://mk.bs0dd.net/piotr433/formats.htm",
     "Memory map, numeric and string variables, program lines, FOR and GOSUB stacks, tape file formats."),
    (ID + 8, "Model PC-4 Pocket Computer Programming Guide", None, "Tandy / Radio Shack", None, "MANUAL",
     "https://archive.org/details/Model_PC-4_Pocket_Computer_Programming_Guide_19xx_Tandy",
     "Tutorial for the TRS-80 PC-4 (the same BASIC; local copy data/sources/fx700p/Model_PC-4_Pocket_Computer_Programming_Guide_19xx_Tandy_text.pdf, 200 pages). Uses character arrays: K$(0) to K$(9) are the memories K to T."),
    (ID + 9, "PokecomGO2 (pokecom2)", "digihori (Horiuchi)", None, None, "WEB", "https://github.com/digihori/pokecom2",
     "Android PB-100 simulator: the BASIC is rewritten in Java (SBasic.java), the ROM is not used. Its results show "
     "what its author implemented, not what the machine does: the FOR stack has no limit, NEXT without FOR and "
     "RETURN without GOSUB give error 2, commands it does not run in a program (LIST, DEFM, VER, LOAD, SAVE, RUN) "
     "are skipped, CLEAR in a program works like VAC, READ/DATA/RESTORE/ON/BEEP/LET are added."),
    (ID + 10, "digihori - PB-100 (PokecomGO2 and tape tools)", "digihori (Horiuchi)", None, None, "WEB",
     "https://digihori.jimdofree.com/index/pb100/",
     "Page of the PokecomGO2 author. It calls the program a PB-100 simulator, not a true emulator. It describes how the "
     "simulator handles special characters (PB-SIM escape codes such as \\LE, \\NE, \\GE, \\PI), the READ-DATA "
     "limit it raised from 64 to 512 items, source files with [P0] sections, and the LOAD A sound data it produces "
     "(WAV 22,050 Hz, 8 bit, mono). It offers a Perl script, pbsavea.pl, that converts a .bas text file into a WAV "
     "file for a real PB-100, and modified bas730.c and list730.c from the CASsette IO Utilities (source [3]). "
     "These are the simulator author's own conventions, not facts about the real machine. Consulted, no fact cites it."),
    (ID + 11, "BASIC Comparison Sheet", "Marcus von Cube", None, None, "WEB", "http://www.mvcsys.de/doc/basic-compare.html",
     "Table comparing the BASIC of Casio, Sharp, HP and other pocket computers (last history entry 2012; local copy "
     "data/sources/fx700p/basic-compare.ods). The column of the PB-100, PB-300, FX-700P and FX-710P is a secondary "
     "source: it was read against the generator on 2026-12-06 and agrees with it; it adds that FOR I=1 TO 2 STEP -1 "
     "runs the body once and leaves I=0, that rounding to d decimals is RND(x,-d-1), that character arrays A$(...) exist "
     "and that the printer is an FA-3 with an FP-12S (the manual, p. 64, names no model). It is not a test on the machine. Consulted: cited only in open questions, no fact cites it."),
    (ID + 12, "Casio PB-100 Instruction Manual", "Casio", "Casio", None, "MANUAL", "https://www.manualslib.com/manual/3495998/Casio-Pb-100.html",
     "67 pages (local copy data/sources/fx700p/Casio-PB-100-Instruction-Manual.pdf, text layer). 544 steps and 26 memories, "
     "expandable to 94 (222 with the OR-1 RAM pack, 1,568 steps; the specifications page reads 1,668 in the text layer); "
     "cassette interface FA-3; \"an exclusive mini printer\" with no model named (year not stated)."),
    (ID + 13, "TRS-80 PC-4 Owner's Manual (Cat. No. 26-3650A)", "Tandy / Radio Shack", "Tandy / Radio Shack", None, "MANUAL", None,
     "Local copy data/sources/fx700p/PC-4_Owners_Manual_19xx_Tandy_text.pdf (72 pages, text layer). The PB-100 manual under the "
     "Radio Shack name: Shift In and Shift Out modes, numeric arrays only, RAM Expansion Pack Cat. No. 26-3653A, \"exclusive "
     "mini printer\" with no model named. The character arrays K$(0)-K$(9) are not in it (see source [8]) (year not stated)."),
    (ID + 14, "TRS-80 PC-4 Computer and Cassette Service Manual", None, "Tandy / Radio Shack", None, "MANUAL", None,
     "Local copy data/sources/fx700p/PC-4_Computer_and_Cassette_Service_Manual_19xx_Tandy_text.pdf (34 pages). CPU HD61913 "
     "(100,864 bits of ROM, 400 kHz clock), RAM HD61914 of 1 K byte each, memory map: system $000-$21F, user area $220-$7FF "
     "(RAM 1) and $800-$FFF (RAM 2, optional pack); 544 steps, 1,568 with the pack."),
    (ID + 15, "TRS-80 PC-4 Cassette Interface Owner's Manual (Cat. No. 26-3651)", "Tandy / Radio Shack", "Tandy / Radio Shack", None, "MANUAL", None,
     "Local copy data/sources/fx700p/PC-4_Cassette_Interface_Owners_Manual_19xx_Tandy_text.pdf (24 pages). The cassette "
     "interface sold with the PC-4 (year not stated)."),
    (ID + 16, "Casio FX-700P keyboard (photo)", None, "ledudu.com", None, "IMAGE", "https://casio.ledudu.com/pockets.asp?type=10&lg=eng",
     "High-resolution photo of the keyboard from the page of the FX-700P on casio.ledudu.com (the display of the unit shows the site name; local copy data/sources/fx700p/FX700p.jpg). "
     "The keys are labelled S and F; the keywords are printed above (S) and below (F) the letter keys."),
    (ID + 17, "Casio PB-100 keyboard (photo)", None, "ledudu.com", None, "IMAGE", "https://casio.ledudu.com/pockets.asp?lg=eng&type=2",
     "Photo of the keyboard from the page of the PB-100 on casio.ledudu.com (the display of the unit shows the site name; local copy data/sources/fx700p/pb100.jpg). The key S has "
     "the legend SHIFT beside it and there is no F key."),
    (ID + 18, "TRS-80 PC-4 keyboard (photo)", "Piotr433", "Wikimedia Commons", 2015, "IMAGE",
     "https://commons.wikimedia.org/wiki/File:Tandy_PC-4_pocket_computer.JPG",
     "High-resolution photo of the keyboard, file Tandy PC-4 pocket computer.JPG (1,698 x 822 pixels; local copy "
     "data/sources/fx700p/Tandy_PC-4_pocket_computer.jpg). The key S has the legend SHIFT beside it and there is no F key; "
     "the keywords printed above the letter keys differ from those of the FX-700P and the PB-100."),
]

# Formal model of the types (user answers 2026-12-14): REAL is a single-precision (SINGLE) decimal floating-point number,
# BCD, signed, with 12 mantissa digits in use; the strings have a fixed allocation in memory (STRING_FIXED).
TYPE_FORMAL = {
    "REAL": dict(standard_type_id=6, point_kind="FLOATING", is_bcd=1, mantissa_digits=12, is_signed=1,
                 signed_evidence="MANUAL", exponent_digits=2, exponent_min=-99, exponent_max=99),
    "STRING": dict(standard_type_id=8, max_length=7),
    "EXCLUSIVE_STRING": dict(standard_type_id=8, max_length=30, variable_use="SCALAR_ONLY"),
}
# Conversion functions: (entry, form position) -> (from standard type, to standard type, mode, note, evidence)
CONVERSIONS = {
    ("INT", 1): (6, 6, "FLOOR", "Largest integer not greater than the argument; the result is still a real number (no integer type).", "MANUAL"),
    ("VAL", 1): (8, 6, "PARSE", None, "MANUAL"),
}

DATA_TYPES = [
    # id, code, name, suffix, class, minimum, maximum, bytes, notes
    (ID + 1, "REAL", "Real number", None, "REAL", -9.999999999e99, 9.999999999e99, None,
     "Absolute values from 1E-99 to 9.999999999E99, and 0. Calculations use 12 mantissa digits; the display has 10 "
     "mantissa positions, minus sign included (8 with an exponent). [1] p. 69 The digits are stored as 12 decimal digits. [7] "
     "Below 1E-99 the result becomes 0. In a program a number is stored as its characters; the exponent is a "
     "character of its own: ᴇ (code $1F), or ᴇ- ($1E) for a negative exponent. [5] Ln. 269-274"),
    (ID + 2, "STRING", "Character string", "$", "STRING", None, None, None,
     "Only joining (+) and comparison are possible."),
    (ID + 3, "EXCLUSIVE_STRING", "Exclusive character string", None, "STRING", None, None, None,
     "Only joining (+) and comparison are possible; MID takes part of it."),
]

# Features: answers to the catalogue in data/base.sql (feature_kind).
# code, value, verified, notes. Nothing is verified on the real machine.
FEATURES = [
    ("LINE_NUMBERS", "1-9999", False, "A line with the same number as an existing one replaces it. A line number from 1 through 9999 uses 2 steps. [12] p. 22"),
    ("MULTIPLE_STATEMENTS", "Yes", False, "VAC and EXP cannot be used in a multistatement."),
    ("STATEMENT_SEPARATOR", ":", False, None),
    ("LET", "Absent", False, None),
    ("TRUE_VALUE", "None", False, "Comparisons can only be written in IF: they produce no value."),
    ("FALSE_VALUE", "None", False, None),
    ("TRUTH_TEST", "Comparison only", False, None),
    ("INTEGER_CONVERSION", "Truncation (the decimal part is cut off)", False,
     "Stated for the line and area numbers of GOTO and GOSUB, the position of CSR and the arguments of MID."),
    ("MODAL_KEYBOARD", "Both", False,
     "With [[S]] the alphabet keys give statements (one-key commands), with [[F]] functions; "
     "everything can also be typed letter by letter."),
    ("TAB_ZONE_WIDTH", "None", False,
     "After ',' the next item is shown on a cleared display, after ';' it follows the previous one."),
    ("VARIABLE_TAB_STOPS", "Yes", False, None),
    ("FOR_RUNS_ONCE", "Yes", False,
     "From the PokecomGO2 simulator: `FOR I=5 TO 1` executes the body once. [9] Weak evidence: in its code "
     "the test that should skip the loop always succeeds. Not tested on the real machine."),
    ("FOR_VARIABLE_CHANGEABLE", "Yes", False,
     "From the PokecomGO2 simulator: `I=I+4` inside `FOR I=1 TO 10` gives 5, then 10, then the loop "
     "ends. [9] Not tested on the real machine."),
    ("ARRAY_BASE", "0", False, None),
    ("DIM_REQUIREMENT", "Never", False, None),
    ("MAX_ARRAY_DIMENSIONS", "1", False, "Only arrays with one subscript appear in the manual. [1]"),
    ("STRINGS_AS_ARRAYS", "No", False, "MID takes part of $. Not tested."),
    ("SHARED_NAME_SPACE", "Yes", False,
     "A$ uses the memory of A, A(1) is B, and K$(0)-K$(9) are the memories K-T. [8]"),
    ("STRING_TERMINATOR", "None", False,
     "A$-Z$ store their length in the last nibble of the memory; the exclusive $ has a length byte and also ends "
     "with `$FF`. [7] Not tested."),
    ("LINE_MAX_CHARS", "62 characters", False,
     "The line number is counted. [12] p. 46 The display also accepts 62 characters of input. [12] p. 10 "
     "What happens beyond the limit is not stated. Not tested."),
    ("STRING_STORAGE", "Fixed", False, None),
    ("FOR_STEP", "Yes", False, None),
    ("NEXT_VARIABLE", "Required", False, None),
    ("FOR_LIMIT_EVALUATED", "Once, at FOR", False,
     "The FOR stack entry holds the value of TO and the value of STEP, so they are computed once. [7]"),
    ("GOSUB_NESTING", "Yes", False, None),
    ("GOSUB_RECURSION", "Yes", False, "Follows from the stack: a subroutine can call itself within the 8 levels. Not tested."),
    ("RELATIONAL_COMPOUND", "One token each", False, None),
    ("RELATIONAL_REVERSED", "Not applicable", False, None),
    ("DEFAULT_NUMERIC_TYPE", "Floating point", False, None),
    ("TYPE_DECLARATION", "None", False, None),
    ("MIXED_NUMERIC_MODES", "Not applicable", False, None),
]
# feature -> (code of the closed list or None when the kind is free text, evidence). MODAL_KEYBOARD is MULTI: one row per way.
FEATURE_CODES = {
    "MULTIPLE_STATEMENTS": ("YES", "MANUAL"), "STATEMENT_SEPARATOR": ("COLON", "MANUAL"), "LET": ("ABSENT", "MANUAL"),
    "TRUTH_TEST": ("COMPARISON_ONLY", "MANUAL"), "INTEGER_CONVERSION": ("TRUNCATE", "MANUAL"),
    "VARIABLE_TAB_STOPS": ("YES", "MANUAL"), "FOR_RUNS_ONCE": ("YES", "INFERRED"),
    "FOR_VARIABLE_CHANGEABLE": ("YES", "INFERRED"), "DIM_REQUIREMENT": ("NEVER", "MANUAL"),
    "STRINGS_AS_ARRAYS": ("NO", "INFERRED"), "SHARED_NAME_SPACE": ("YES", "MANUAL"), "STRING_STORAGE": ("FIXED", "MANUAL"),
    "FOR_STEP": ("YES", "MANUAL"), "NEXT_VARIABLE": ("REQUIRED", "MANUAL"), "FOR_LIMIT_EVALUATED": ("ONCE_AT_FOR", "MANUAL"),
    "GOSUB_NESTING": ("YES", "MANUAL"), "GOSUB_RECURSION": ("YES", "INFERRED"), "RELATIONAL_COMPOUND": ("ONE_TOKEN", "MANUAL"),
    "RELATIONAL_REVERSED": ("NOT_APPLICABLE", "INFERRED"), "DEFAULT_NUMERIC_TYPE": ("FLOATING_POINT", "MANUAL"),
    "TYPE_DECLARATION": ("NONE", "MANUAL"), "MIXED_NUMERIC_MODES": ("NOT_APPLICABLE", "INFERRED"),
    "MODAL_KEYBOARD": (("KEY_ENTERS_KEYWORD", "TYPED_IN_FULL"), "MANUAL"),
    # free text kinds
    "TRUE_VALUE": (None, "INFERRED"), "FALSE_VALUE": (None, "INFERRED"), "TAB_ZONE_WIDTH": (None, "MANUAL"),
    "ARRAY_BASE": (None, "MANUAL"), "MAX_ARRAY_DIMENSIONS": (None, "INFERRED"), "STRING_TERMINATOR": (None, "MANUAL"),
    "LINE_MAX_CHARS": (None, "MANUAL"), "LINE_NUMBERS": (None, "MANUAL"),
}

# Loops and subroutines in memory (source [7], the FX-700P data formats; words are 4-bit, sizes in nibbles).
# kind, storage, location, frame size, depth limit, max depth, overflow error, underflow error, variable kind,
# description, fields (name, offset, size, byte order, description)
CONTROL_STRUCTURES = [
    ("FOR", "FIXED_TABLE", "$0140-$01BF (128 nibbles).", 32, "FIXED", 4, "NESTING", "NESTING", None,
     "A table of 4 entries of 32 nibbles, with no stack pointer: FOR scans the table for the first free entry "
     "(status F) and fills it; the entry is marked free again when the loop ends. Sizes are in nibbles.",
     [("TO value", 0, 13, None, "The limit, in the format of a number: 2 nibbles last two exponent digits, 1 nibble "
                                "first exponent digit and sign, 10 nibbles mantissa."),
      ("Control variable", 13, 2, None, "Index of the memory: 00 = A, 10 = B, and so on."),
      ("Status", 15, 1, None, "F = free, 2 = occupied."),
      ("STEP value", 16, 13, None, "The step, in the same format as the TO value."),
      ("Resume address", 29, 3, None, "Address of the first character after the FOR statement, where NEXT resumes the loop.")]),
    ("GOSUB", "FIXED_TABLE", "$01C0-$01DF (32 nibbles).", 4, "FIXED", 8, "NESTING", "NESTING", None,
     "A table of 8 entries of 4 nibbles, with no stack pointer like the FOR table. RETURN frees the top entry by "
     "marking it F. Sizes are in nibbles.",
     [("Return address", 0, 3, None, "Address of the first character after the GOSUB statement."),
      ("Status", 3, 1, None, "F = free, 3 = occupied.")]),
]

# Errors (p. 65): code, number, description. There is no error 8.
ERRORS = [
    ("MEMORY_OVERFLOW", 1, "Memory overflow or system stack overflow: not enough program steps, or a formula "
                           "too complex for the stack."),
    ("SYNTAX", 2, "Syntax error: format error in the program, different formats on the two sides of an "
                  "assignment, etc."),
    ("MATHEMATICAL", 3, "Mathematical error: a result of 1E100 or more, an argument outside the range of a "
                        "function, or a result that is indefinite or impossible."),
    ("UNDEFINED_LINE", 4, "Undefined line number: the line of a GOTO or GOSUB does not exist."),
    ("ARGUMENT", 5, "Argument error: the argument of a command or function is outside its range."),
    ("VARIABLE", 6, "Variable error: a memory that has not been expanded, or the same memory used as a "
                    "numeric and as a character variable at the same time."),
    ("NESTING", 7, "Nesting error: RETURN without GOSUB, NEXT outside a FOR loop, more than 8 subroutine "
                   "levels or more than 4 FOR loops."),
    ("OPTION", 9, "Option error: no printer or tape recorder connected when PRT mode or a tape command "
                  "such as SAVE is used."),
]

# Errors given by every entry with a parameter of a kind, an action or an
# operator class: selector, value, error code, cause, verified.
EXPR_MATH = "A calculation in the expression goes out of range, or its result is indefinite or impossible."
EXPR_VAR = "The expression uses a memory that has not been expanded, or a numeric and a character variable " \
           "of the same letter."
ERROR_RULES = [
    ("PARAMETER_KIND", "NUM_EXPR", "MATHEMATICAL", EXPR_MATH, False),
    ("PARAMETER_KIND", "NUM_EXPR", "VARIABLE", EXPR_VAR, False),
    ("PARAMETER_KIND", "STR_EXPR", "VARIABLE", EXPR_VAR, False),
    ("PARAMETER_KIND", "CONDITION", "MATHEMATICAL", EXPR_MATH, False),
    ("PARAMETER_KIND", "CONDITION", "VARIABLE", EXPR_VAR, False),
    ("PARAMETER_KIND", "ARRAY_ELEMENT", "VARIABLE", "The element is beyond the memories in use (expand them with DEFM).", False),
    ("PARAMETER_KIND", "STR_ARRAY_ELEMENT", "VARIABLE", "The element is beyond the memories in use (expand them with DEFM), "
     "or its memory holds a number.", False),
    ("PARAMETER_KIND", "NUM_VAR", "VARIABLE", "The letter is in use as a character variable.", False),
    ("PARAMETER_KIND", "STR_VAR", "VARIABLE", "The letter is in use as a numeric variable.", False),
    ("OPERATOR_CLASS", "ARITHMETIC", "MATHEMATICAL", "The result is 1E100 or more, or it is indefinite or impossible.", False),
    ("ACTION", "TAPE_PROG_SAVE", "OPTION", "No tape recorder connected.", False),
    ("ACTION", "TAPE_PROG_LOAD", "OPTION", "No tape recorder connected.", False),
    ("ACTION", "TAPE_PROG_VERIFY", "OPTION", "No tape recorder connected.", False),
    ("ACTION", "TAPE_DATA_SAVE", "OPTION", "No tape recorder connected.", False),
    ("ACTION", "TAPE_DATA_LOAD", "OPTION", "No tape recorder connected.", False),
    ("ACTION", "HW_PRINTER_ON", "OPTION", "No printer connected.", False),
    ("ACTION", "HW_PRINTER_OFF", "OPTION", "No printer connected.", False),
]


def EE(code, cause=None, verified=False, form=None, par=None, remove=False):
    """Error of an entry. form = position of the form (None = every form); par = parameter name;
    remove=True: an error that a rule would give does not happen here."""
    return dict(code=code, cause=cause, verified=verified, form=form, par=par, remove=remove)


# Errors of each entry, besides those of the rules and of the parameters.
# Nothing is verified. ARGUMENT errors are inferred (the manual gives only the general rule).
# Entries without argument whose cause is in no line of the error list of the PB-100 manual [12] (entry.no_errors):
# inferred, not tested.
NO_ERRORS = {"STOP", "END", "KEY", "RAN#", "π", "CLEAR"}
NO_ERRORS_NOTE = ("No error is known: it has no argument and the list of errors gives no cause "
                  "for it (inferred, not tested). [12] p. 61")

ENTRY_ERRORS = {
    "VAC": [EE("SYNTAX", "Written in a multistatement (it cannot be used there [1]; the error is inferred).")],
    "EXP": [EE("SYNTAX", "An argument other than 1 (it can only be 1 [1]; the error is inferred).")],
    "FOR...TO...STEP": [EE("NESTING", "More than 4 nested FOR loops. [1] The FOR stack has 4 "
                                      "places. [7] The PokecomGO2 simulator has no limit. [9]")],
    "NEXT": [EE("NESTING", "NEXT outside a FOR loop. [1] The PokecomGO2 simulator gives error 2. [9]")],
    "GOSUB": [EE("NESTING", "More than 8 subroutine levels.")],
    "RETURN": [EE("NESTING", "RETURN without GOSUB. [1] The PokecomGO2 simulator gives error 2. [9]")],
    "VAL": [EE("SYNTAX", "The string holds no number (e.g. \"ABC\"); in a program the message is {{ERR 2}} "
                         "without program area and line.")],
    "DEFM": [EE("MEMORY_OVERFLOW", "Not enough free program steps for the memories asked for.")],
    "INPUT": [EE("SYNTAX", "Characters typed for a numeric variable (inferred: the manual only says that an "
                           "error occurs; [[AC]] returns to the question mark).")],
    "CSR": [EE("ARGUMENT", "Position outside 0-11 (inferred).")],
    "RUN": [EE("ARGUMENT", "Line number outside 1-9999 (inferred).")],
    "LIST": [EE("ARGUMENT", "Line number outside 1-9999 (inferred).", form=1)],
    "MID": [EE("ARGUMENT", "start or count outside 1-30, or start+count greater than the number of characters plus 1 (inferred).")],
    "SET": [EE("ARGUMENT", "digits outside 0-9 (inferred).")],
    "GOTO": [EE("ARGUMENT", "Program area outside 0-9 (inferred).", form=2)],
    "=": [EE("SYNTAX", "The two sides have different types (number and string).")],
}

# Keywords: text, notes. No token is known: the manual gives no codes.
KEYWORDS = [
    ("INPUT", None), ("PRINT", None), ("CSR", None), ("GOTO", None), ("IF", None), ("THEN", None),
    ("GOSUB", None), ("RETURN", None), ("FOR", None), ("TO", None), ("STEP", None), ("NEXT", None),
    ("STOP", None), ("END", None), ("VAC", None), ("LIST", None), ("RUN", None), ("CLEAR", None),
    ("MODE", None), ("SET", None), ("DEFM", None), ("KEY", None), ("LEN(", None), ("MID(", None),
    ("VAL(", None), ("SAVE", None), ("LOAD", None), ("PUT", None), ("GET", None), ("VER", None),
    ("SIN", None), ("COS", None), ("TAN", None), ("ASN", None), ("ACS", None), ("ATN", None),
    ("SQR", None), ("EXP", None), ("LN", None), ("LOG", None), ("INT", None), ("FRAC", None),
    ("ABS", None), ("SGN", None), ("RND(", None), ("RAN#", None),
    ("π", None),
    ("+", None), ("-", None), ("*", None), ("/", None), ("↑", None),
    ("=", None), ("≠", None),
    (">", None), ("≥", None), ("<", None), ("≤", None),
]

# Abbreviations: the key combination that types each keyword (manual pp. 5-7).
# "S + key" = shift-in mode, "F + key" = function mode; the key is named by its
# main symbol. E (in a box) is the exponent key. Keywords not listed: typed letter by letter.
# They go to key_code: S keys on all the machines, F keys on the FX-700P only.
_ABBR_RAW = {
    # S + alphabet keys: one-key commands
    "GOSUB": "S + A", "FOR": "S + S", "TO": "S + D", "STEP": "S + F", "NEXT": "S + G",
    "GOTO": "S + H", "IF": "S + J", "THEN": "S + K", "PRINT": "S + L",
    "RETURN": "S + Z", "STOP": "S + X", "END": "S + C", "DEFM": "S + V", "RUN": "S + B",
    "LIST": "S + N", "INPUT": "S + M",
    # F + alphabet keys: one-key functions
    "SIN": "F + A", "COS": "F + S", "TAN": "F + D", "ASN": "F + F", "ACS": "F + G",
    "ATN": "F + H", "LOG": "F + J", "LN": "F + K", "EXP": "F + L",
    "SQR": "F + Z", "ABS": "F + X", "SGN": "F + C", "INT": "F + V", "FRAC": "F + B",
    "RAN#": "F + N", "CSR": "F + M",
    # other keys
    "≥": "S + +", "≤": "S + -", ">": "S + *", "<": "S + /", "≠": "S + =",
    "↑": "S + .", "π": "S + E",
    "+": "+", "-": "-", "*": "*", "/": "/", "=": "=",
}

# Keyboard photos (sources [16] [17] [18], 2026-12-20): the operators and pi are the same on the three machines; the
# PB-100 is as the FX-700P (its photo has the caps of B and N swapped); the PC-4 has its own layout of the keywords above the letter keys.
_OPS_RAW = {k: _ABBR_RAW[k] for k in ("≥", "≤", ">", "<", "≠", "↑", "π")}
_PB_RAW = {k: v for k, v in _ABBR_RAW.items() if not v.startswith("F + ")}
_PC4_RAW = dict(_OPS_RAW, GOSUB="S + A", RETURN="S + S", GOTO="S + D", FOR="S + F", TO="S + G", NEXT="S + H",
                IF="S + J", THEN="S + K", LIST="S + L", PRINT="S + Z", INPUT="S + X", CLEAR="S + C", DEFM="S + V",
                LOAD="S + B", SAVE="S + N", RUN="S + M")
# Scheme of the keyboards from the photos [16] [17] [18] (units of one key, y downwards, quarter steps). Measured on the frontal
# photo of the FX-700P [16] (horizontal unit = key pitch of the letter rows; vertical unit = row pitch of the numeric block) and
# checked on [17] and [18] (differences up to about 0.15 unit, the photos are not exactly frontal): the letter rows are one
# block (x 0-9; rows MODE y 1.5, Q 2.25, A 3.25, Z 4); the numeric block (x 10-13; rows AC, 7, 4, 1, 0 at y 0-4) is next to it;
# the keys of the rows are not aligned between the two blocks in y. The three keyboards have the same grid, only the F key
# (FX-700P) is missing on the others. The order of the keys B and N is the same on the three. On the PB-100 photo [17] the caps of B and N are swapped (the unit was reassembled wrongly, user 2026-12-22); the legends of the panel and the manual [12] (RUN LIST INPUT over B N M) give the same order as the FX-700P. The matrix is not known.
def _layout():
    """Rows (machine ids or None for all, key, x, y, width)."""
    out = []
    for k, ch in enumerate("QWERTYUIOP"):
        out.append((None, ch, k, 2.25, None))
    for k, ch in enumerate(["A", "S", "D", "F", "G", "H", "J", "K", "L", "ANS"]):
        out.append((None, ch, k, 3.25, None))
    for k, ch in enumerate(["Z", "X", "C", "V"]):
        out.append((None, ch, k, 4, None))
    for k, ch in enumerate(["M", "SPC", "=", "E"]):
        out.append((None, ch, 6 + k, 4, None))
    for k, ch in enumerate("BN"):
        out.append((None, ch, 4 + k, 4, None))
    for k, ch in enumerate(["MODE", "⇦", "⇨"]):
        out.append((None, ch, 5 + k, 1.5, None))
    for k, row in enumerate((["AC", "DEL", "STOP", "/"], ["7", "8", "9", "*"], ["4", "5", "6", "-"],
                             ["1", "2", "3", "+"], ["0", "."])):
        for j, ch in enumerate(row):
            out.append((None, ch, 10 + j, k, None))
    out.append((None, "EXE", 12, 4, 2))
    return out


KEYSETS = {ID * 0 + 2: _ABBR_RAW, ID + 2: _PB_RAW, ID + 3: _PC4_RAW}      # machine id -> {keyword: key combination}
# PB-100 and TRS-80 PC-4 (PC-4 manual pp. 5-6, the same as the PB-100 manual; images from the
# editor, who read the key legends): the shift-in keys are those of the FX-700P (S + A = GOSUB,
# ..., S + . = ↑, S + E = π), but there is no F key: the functions are typed letter by letter.

# Tokens (source [5]): one byte, from $80. Operators and π are character codes,
# not tokens: their code is given too, with a note.
TOKENS = {
    "SIN": "80", "COS": "81", "TAN": "82", "ASN": "83", "ACS": "84", "ATN": "85", "LOG": "86", "LN": "87",
    "EXP": "88", "SQR": "89", "INT": "8A", "FRAC": "8B", "ABS": "8C", "SGN": "8D", "RND(": "8E", "RAN#": "8F",
    "LEN(": "90", "VAL(": "91", "MID(": "92", "KEY": "93", "CSR": "94", "TO": "95", "STEP": "96", "THEN": "97",
    "FOR": "A0", "NEXT": "A1", "GOTO": "A2", "GOSUB": "A3", "RETURN": "A4", "IF": "A5", "PRINT": "A6",
    "INPUT": "A7", "MODE": "A8", "STOP": "A9", "END": "AA",
    "VAC": "B0", "SET": "B1", "PUT": "B2", "GET": "B3",
    "DEFM": "C0", "SAVE": "C1", "LOAD": "C2", "VER": "C3", "LIST": "C4", "RUN": "C5", "CLEAR": "C6",
    # character codes
    "+": "01", "-": "02", "*": "03", "/": "04", "↑": "05", ">": "0A", "≥": "0B", "=": "0C", "≤": "0D",
    "<": "0E", "≠": "0F", "π": "1B",
}
CHARACTER_TOKENS = {"+", "-", "*", "/", "↑", ">", "≥", "=", "≤", "<", "≠", "π"}

# ---------------------------------------------------------------------
# Memory (source [7]). The RAM has 4-bit words (nibbles): a byte takes two
# addresses, low nibble first. Offsets and sizes are in bytes; fields that are
# not whole bytes have them NULL and give their nibbles in the description.
# The manual (p. 22) counts 2 steps for a line number, 1 for a token or a
# character and 1 for EXE: a step is a byte.
# ---------------------------------------------------------------------
PROGRAM_LAYOUT_EVIDENCE = "MANUAL"
PROGRAM_LAYOUT = [
    ("Line number", 0, 2, "LITTLE",
     "Binary-coded decimal, lower two digits first: line 1234 is the bytes `$34 $12`, i.e. the nibbles "
     "4 3 2 1 in memory."),
    ("Line text", 2, None, None,
     "Tokens ($80-$C6) and character codes ($00-$7F). Numbers are written as characters (digits $10-$19, point "
     "$1A, exponent $1F or $1E for a negative one); the colon between two statements is $FE (inside quotes the "
     "colon is the character $5F). Spaces outside quotes are not stored."),
    ("End of line", None, 1, None, "$FF, written when [[EXE]] stores the line."),
]
# Program and variables areas (FX-700P addresses, source [7]). Nothing before
# the programs and the variables is described: '' and the $E0 after each program
# area (as in the SAVE A files) are inferred.
MEMORY_AREAS_EVIDENCE = "INFERRED"
MEMORY_AREAS = [
    ("PROGRAM", "", "$E0 after each program area (assumed from the SAVE A files)",
     "The programs P0-P9 occupy $0220-$0E5F (3136 nibbles = 1568 steps). Memories expanded with DEFM take their "
     "room from the end of this area, 8 steps each."),
    ("VARIABLES", "", "",
     "The memories occupy the end of the RAM, 16 nibbles each, going down: A at $0FF0, B at $0FE0, ..., Z at "
     "$0E60, then the expanded memories. The exclusive $ is apart, at $01E0-$021F."),
]

# Fixed boundaries (source [7]; nibble addresses; no pointers are documented).
POINTERS_EVIDENCE = "INFERRED"
MEMORY_POINTERS = [
    ("PROGRAM", "PROGRAM_START", "START", 0x0220, "Start of the area of the programs P0-P9."),
    ("PROGRAM", "PROGRAM_END", "END", 0x0E5F, "Last nibble of the program area; the memories expanded with DEFM take room from this end."),
    ("VARIABLES", "STRING_START", "START", 0x01E0, "Start of the exclusive string variable $ (up to $021F)."),
    ("VARIABLES", "STRING_END", "END", 0x021F, "Last nibble of $."),
    ("VARIABLES", "MEMORY_Z", "OTHER", 0x0E60, "Memory Z; the memories A-Z are 16 nibbles each and go down from A at $0FF0."),
    ("VARIABLES", "MEMORY_A", "START", 0x0FF0, "Memory A, at the end of the RAM."),
    ("OTHER", "BUFFER", "START", 0x0000, "General purpose buffer, 256 nibbles ($0000-$00FF); a tape segment of up to "
                                         "63 bytes is loaded into the first 64 bytes."),
    ("OTHER", "ANS", "OTHER", 0x0100, "Variable ANS (the last result), 16 nibbles ($0100-$010F)."),
    ("OTHER", "RAN_SEED", "OTHER", 0x0110, "Seed of RAN#, 16 nibbles ($0110-$011F); initial value 0.43429448190."),
    ("OTHER", "MID_POSITION", "OTHER", 0x0120, "16 nibbles ($0120-$012F): the character position selected by the MID( "
                                               "function."),
    ("OTHER", "PRINTER_DATA", "OTHER", 0x0132, "2 nibbles ($0132-$0133): the data sent to the printer (source [4])."),
]

# Variables in memory (source [7]): kind -> [(name, offset, size, description)]
NUMBER_LAYOUT = [
    ("Exponent", 0, 1, "Nibbles 0-1: the last two digits of the exponent plus 100, units first "
                       "(exponent 2 → 102 → nibbles 2, 0)."),
    ("Sign and first exponent digit", None, None,
     "Nibble 2: the first digit of the exponent plus 100, plus 5 if the mantissa is negative: 0 = positive "
     "mantissa and negative exponent, 1 = positive and positive, 5 = negative and negative, 6 = negative "
     "and positive."),
    ("Mantissa", None, None, "Nibbles 3-14: the 12 digits of the mantissa (1.00000000000 to 9.99999999999), last "
                             "digit first."),
    ("Type", None, None, "Nibble 15: 0 for a number. Zero is stored as 8 bytes $00 (also the empty string)."),
]
STRING_LAYOUT = [
    ("Characters", 0, 7, "Nibbles 0-13: up to 7 character codes, each low nibble first; unused places $00."),
    ("Separator", None, None, "Nibble 14: 0."),
    ("Length", None, None, "Nibble 15: number of characters, 1-7. Not being 0, it tells a string from a number."),
]
VARIABLE_LAYOUTS = {
    "NUMERIC": NUMBER_LAYOUT,
    "NUMERIC_ARRAY": NUMBER_LAYOUT,
    "STRING": STRING_LAYOUT,
    "STRING_ARRAY": STRING_LAYOUT,
    "EXCLUSIVE_STRING": [
        ("Length", 0, 1, "Number of characters, 0-30."),
        ("Characters", 1, None, "The character codes."),
        ("End", None, 1, "$FF."),
    ],
}
VARIABLE_LAYOUT_EVIDENCE = "MANUAL"

# Why the original syntax of a form differs from the one rebuilt from the tree (table syntax_difference, user decision
# 2026-12-28). Only the forms where the reason is known are listed: the placeholders of the original are renamed in the
# tree, the structure is the same. (form id, kind, original name -> tree name, page of the original). No row = not explained.
def _names(pairs):
    return "; ".join(f"`{a}` is `{b}`" for a, b in pairs)

SYNTAX_DIFFERENCES = []
for _fid, _name, _arg in ((49, "ABS", "expr"), (41, "ACS", "expr"), (40, "ASN", "expr"), (42, "ATN", "expr"),
                          (47, "INT", "expr"), (45, "LN", "expr"), (46, "LOG", "expr"), (48, "FRAC", "expr"),
                          (50, "SGN", "expr"), (43, "SQR", "expr"), (38, "COS", "angle"), (37, "SIN", "angle"),
                          (39, "TAN", "angle")):
    SYNTAX_DIFFERENCES.append((_fid, "NOTATION",
        f"The original writes the argument of {_name} as `x`; the tree names it `{_arg}`. Same syntax. [1] p. 61"))
SYNTAX_DIFFERENCES += [
    (35, "NOTATION", "The original writes the two arguments of MID as `m` and `n`; the tree names them `start` and `count`. "
                     "Same syntax. [1] p. 55; [1] p. 68"),
    (51, "NOTATION", "The original writes the two arguments of RND as `x` and `y`; the tree names them `expr` and `power`. "
                     "Same syntax. [1] p. 61"),
    (22, "NOTATION", "The placeholders of the original (`v`, `e1`, `e2`, `e3`) are named `var`, `start`, `limit` and `incr` in "
                     "the tree. Same syntax. [1] p. 67"),
    (23, "NOTATION", "The original writes the loop variable of NEXT as `v`; the tree names it `var`. Same syntax. [1] p. 67"),
    (1, "NOTATION", "The original writes the optional line of RUN as `line number`; the tree names it `line`. Same syntax. "
                    "[1] p. 67"),
    (2, "NOTATION", "The original writes the optional line of LIST as `line number`; the tree names it `first`. Same syntax. "
                    "[1] p. 67"),
    (29, "NOTATION", "The original groups the three choices of SET with braces, `{En|Fn|N}`; the tree uses the choice mark and "
                     "names them `Edigits`, `Fdigits` and `N`. Same syntax. [1] p. 68"),
    (18, "NOTATION", "The original writes the two parts of the one-line IF as `comparison` and `command`; the tree names them "
                     "`condition` and `statement`. Same syntax. [1] p. 66"),
]


SYNTAX_DIFFERENCES += [
    (54, "NOTATION", "The original writes the operands of the power operator as `x` and `y`; the tree names them `left` and "
                     "`right`. Same syntax. [1] p. 12"),
    (34, "NOTATION", "The original writes `LEN (character variable)`; the tree names the argument `string` and restricts it to "
                     "a character variable, with no space before the parenthesis. Same syntax. [1] p. 55"),
    (36, "NOTATION", "The original writes `VAL (character variable)`; the tree names the argument `string` and restricts it to "
                     "a character variable, with no space before the parenthesis. Same syntax. [1] p. 56"),
    (27, "NOTATION", "The original lists the three choices of the angle unit, `{4|5|6}`; the tree has one parameter `unit` whose "
                     "allowed values are 4, 5 and 6. Same syntax. [1] p. 61; [1] p. 68"),
    (33, "NOTATION", "The original writes `CSR n` followed by the separator, `{;|,}`; the tree puts the separator in the PRINT "
                     "form and names the argument `position`, a numerical expression whose decimal part is cut off, from 0 to "
                     "11. Same syntax. [1] p. 53; [1] p. 66"),
    (7, "NOTATION", "The original writes the file name between quotes, `[\"filename\"]`; the tree names it `filename`, a "
                    "string literal, which is written between quotes. Same syntax. [1] p. 63"),
    (8, "NOTATION", "The original writes the file name between quotes, `[\"filename\"]`; the tree names it `filename`, a "
                    "string literal, which is written between quotes. Same syntax. [1] p. 63"),
    (9, "NOTATION", "The original writes the file name between quotes, `[\"filename\"]`; the tree names it `filename`, a "
                    "string literal, which is written between quotes. Same syntax. [1] p. 63"),
    (10, "NOTATION", "The original writes the file name between quotes, `[\"filename\"]`; the tree names it `filename`, a "
                     "string literal, which is written between quotes. Same syntax. [1] p. 63"),
    (11, "NOTATION", "The original writes the file name between quotes, `[\"filename\"]`; the tree names it `filename`, a "
                     "string literal, which is written between quotes. Same syntax. [1] p. 64"),
    (32, "OTHER", "The original shows the function inside its assignment, `Character variable = KEY`; the tree describes the "
                  "function alone, `KEY`, whose result is assigned to a character variable. [1] p. 52; [1] p. 66"),
    (15, "MANUAL_OMISSION", "The command list gives `GOTO {line number | variable}`; the text also allows a numerical "
                           "expression as the line, which the tree allows for `line`. [1] p. 37; [1] p. 66"),
    (19, "MANUAL_OMISSION", "The command list gives `GOSUB {line number | variable}`; the text also allows a "
                           "numerical expression as the line (its decimal part is cut off), which the tree allows for `line`. "
                           "[1] p. 56; [1] p. 66"),
    (17, "MANUAL_OMISSION", "The command list gives `IF comparison THEN line number`; the text adds that the line "
                           "can be a numerical expression and that `#n` (n from 0 to 9) jumps to a program area, which the "
                           "tree shows as `<line | #area>`. [1] p. 40; [1] p. 66"),
    (13, "MANUAL_OMISSION", "The command list gives `INPUT variable string`; the text gives the full format, with "
                            "an optional message before each variable and several variables in one statement, which the tree "
                            "follows. [1] p. 51; [1] p. 66"),
    (14, "MANUAL_OMISSION", "The command list gives `PRINT output control function {;|,} output element [{;|,} ...]`; the "
                            "examples of the manual put the output control function between items (`PRINT X;CSR 5;X\u21912`) and a "
                            "separator at the end (`PRINT A;`), which the tree allows. [1] p. 37; [1] p. 53; [1] p. 66"),
    (30, "MANUAL_OMISSION", "The command list gives `PUT [\"filename\"] variable`; the text gives `variable 1 "
                            "[, variable 2]`, the data of the variables from the first through the second, which the tree names "
                            "`first` and `last`. The file name is a string literal, written between quotes. [1] p. 64; [1] p. 68"),
    (31, "MANUAL_OMISSION", "The command list gives `GET [\"filename\"] variable`; the text gives `variable 1 "
                            "[, variable 2]`, the variables loaded from the first through the second, which the tree names "
                            "`first` and `last`. The file name is a string literal, written between quotes. [1] p. 64; [1] p. 68"),
]

# ---------------------------------------------------------------------
# Character set (source [6]): 128 glyphs of 5x7 pixels for the codes 0-127.
# Bitmaps: 7 bytes in hexadecimal, one row per byte, bit 7 = leftmost pixel
# (only bits 7-3 are used). Codes from $80 are tokens: there are no glyphs.
# ---------------------------------------------------------------------
CHARSET = dict(id=ID + 1, code="FX700P_LCD", name="LCD character set", width=5, height=7, is_default=1,
               description="128 characters of 5x7 dots: capital and small letters, digits, operators and symbols. "
                           "The order of the glyphs is the internal character code, which is not ASCII.")

FX700P_GLYPHS = [
    "00000000000000", "002020F8202000", "000000F8000000", "0020A870A82000", "00081020408000", "2070A820202020", "20202020200020", "50505000000000",
    "5050F850F85050", "2078A07028F020", "40201008102040", "80402010F800F8", "0000F800F80000", "08102040F800F8", "10204080402010", "0040F820F81000",
    "708898A8C88870", "20602020202070", "708808102040F8", "F8102010088870", "10305090F81010", "F880F008088870", "304080F0888870", "F8081020202020",
    "70888870888870", "70888878081060", "00000000006060", "0000F850505098", "40201010102040", "10204040402010", "3800E080E080E0", "0000F080E080F0",
    "708888F8888888", "F08888F08888F0", "70888080808870", "E09088888890E0", "F88080F08080F8", "F88080F0808080", "708880B8888878", "888888F8888888",
    "70202020202070", "38101010109060", "8890A0C0A09088", "808080808080F8", "88D8A8A8888888", "8888C8A8988888", "70888888888870", "F08888F0808080",
    "70888888A89068", "F08888F0A09088", "788080700808F0", "F8202020202020", "88888888888870", "88888888885020", "888888A8A8D888", "88885020508888",
    "88885020202020", "F80810204080F8", "00000000000000", "00000000000000", "00000000000000", "00000000000000", "00000000000000", "00000000000000",
    "00007008788878", "8080B0C8888870", "00007080808870", "08086898888878", "00007088F88070", "10282070202020", "00007888780870", "8080B0C8888888",
    "20006020202070", "10001010109060", "40404850605048", "60202020202070", "0000D0A8A8A8A8", "0000B0C8888888", "00007088888870", "0000F088F08080",
    "00007888780808", "00005860404040", "000078807008F0", "00207020202810", "00008888889868", "00008888885020", "00008888A8A850", "0000C830206098",
    "000088483020C0", "0000F8102040F8", "00000000000000", "00000000000000", "70880810200020", "00000000602040", "00606000602040", "00606000606000",
    "00708888887000", "F88840204088F8", "60909060000000", "00002050F80000", "70880868A8A870", "00885020508800", "002000F8002000", "2070F8F8A82070",
    "002040F8402000", "0050F8F8702000", "002070F8702000", "7020F8F8202070", "00009090E88080", "708888885050D8", "20202020A87020", "002010F8102000",
    "C0C81020409818", "8850F820F82020", "00F8888888F800", "70404040404070", "6090A040A89068", "000000000000F8", "60204000000000", "00000060600000",
    "70101010101070", "F8F8F8F8F8F8F8", "00000000000000", "00000000000000", "00000000000000", "00000000000000", "00000000000000", "00000000000000",
]

# Unicode equivalent of each glyph: table x-fx700p.txt (format of Rebecca Bettencourt, written for this project
# by tools/unicode/classify_fx700p.py and checked on the bitmaps), official names from UnicodeData.txt 18.0.0.
# Rule: PROJECT.md, "Unicode for every glyph" (decision of 2026-12-04).
import sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tools", "unicode"))
import unicode_tables as ut
FX700P_UNICODE_TABLE = ut.load_table("x-fx700p.txt")

FX700P_NAMES = {0x00: "Space", 0x1E: "Exponent sign, negative exponent", 0x1F: "Exponent sign"}
BLANK_CODES = [0x3A, 0x3B, 0x3C, 0x3D, 0x3E, 0x3F, 0x5A, 0x5B, 0x7A, 0x7B, 0x7C, 0x7D, 0x7E, 0x7F]
CODE_NOTES = {
    0x05: "Power (^ in ASCII).",
    0x64: "bas2fx70 maps @ to $65, where the image shows ×: to be checked.",
    0x65: "bas2fx70 maps @ here; in the image @ is $64: to be checked.",
    0x76: "bas2fx70 maps both ' and ` here.",
    0x7A: "Blank in the image; bas2fx70 maps \\ here (the ¥ sign is $71): to be checked.",
}


def fx700p_glyphs(charset_id):
    for code in range(128):
        g = dict(charset_id=charset_id, code=code, bitmap=FX700P_GLYPHS[code],
                 name=FX700P_NAMES.get(code), **ut.glyph_unicode(FX700P_UNICODE_TABLE, code))
        if g.get("unicode") or g.get("unicode_pua"):
            g["unicode_evidence"] = "INFERRED"
        yield g


def fx700p_screen_codes(machine_id):
    """Assumed: the display shows, for each code 0-127, the glyph with the same number."""
    for code in range(128):
        yield dict(machine_id=machine_id, code=code, glyph_code=code, evidence="INFERRED")


def fx700p_character_codes(keyword_id):
    """Rows of the character_code table for the 256 codes."""
    token_of = {int(v, 16): k for k, v in TOKENS.items() if k not in CHARACTER_TOKENS}
    for code in range(256):
        r = dict(layer_id=LAYER["id"], code=code, evidence="MANUAL", notes=CODE_NOTES.get(code))
        if code in BLANK_CODES:
            r.update(kind="UNUSED", evidence="INFERRED", unused_behaviour="DEFAULT_GLYPH", screen_code=code,
                     notes=r["notes"] or "Blank in the image of the glyphs: probably not used.")
        elif code < 128:
            r.update(kind="PRINTABLE", screen_code=code)
        elif code in token_of:
            r.update(kind="PRINTABLE", is_token=1, keyword_id=keyword_id[token_of[code]])
        elif code == 0xFE:
            r.update(kind="CONTROL", name="COLON", action="Separates two statements on a line",
                     notes="The colon of a multistatement; the printable colon is $5F.")
        elif code == 0xFF:
            r.update(kind="CONTROL", name="EOL", action="Ends a program line")
        else:
            r.update(kind="UNUSED", evidence="INFERRED", notes="Not used by bas2fx70.")
        yield r


# State of the tables that always exist: (table kind, status, notes)
LAYER_TABLES = [
    ("CHARACTER_CODES", "PARTIAL", "From bas2fx70 [5] and the image of the glyphs [6]: the code of a character is "
                                   "the position of its glyph. $00-$7F characters, $80-$C6 tokens, $FE and $FF "
                                   "control codes. Codes with a blank glyph, and the @ and \\ of bas2fx70, to be "
                                   "checked."),
    ("DEVICE_CODES", "NOT_APPLICABLE", "The printer and the tape recorder are not addressed by a name or number: "
                                       "MODE 7 and 8 switch the printer on and off, and SAVE, LOAD, VER, PUT and GET "
                                       "use the tape recorder."),
    ("KEYBOARD_CODES", "TO_DO", "KEY gives the character of the key pressed; whether keys have codes is not known."),
    ("ERRORS", "COMPLETE", "No statement traps errors (inferred from the list of statements). Shown as {{ERRn Pa-l}}: n = error code, a = program area, l = line number "
                           "(in manual calculation only {{ERRn}}). There is no error 8."),
    ("OPERATOR_PRECEDENCE", "PARTIAL", "From p. 10: functions, power, multiplication and division, addition and "
                                      "subtraction; left to right at the same level (the manual's example "
                                      "`2+3*SIN(17+13)↑2` = 2.75 puts the function before the power). The change of "
                                      "sign is placed before the power as in the PokecomGO2 simulator, where "
                                      "`-2↑2` = 4. [9] Not tested on the real machine."),
    ("VARIABLE_LAYOUT", "COMPLETE", "From the data formats page. [7] The RAM has 4-bit words, so the fields are given in nibbles. "
                                    "Each memory takes 16 nibbles (8 steps). Memory map of the FX-700P: $0000-$00FF "
                                    "buffers, $0100 ANS, $0110 seed of RAN#, $0120 position for MID, $0140-$01BF FOR "
                                    "stack (4 entries), $01C0-$01DF GOSUB stack (8 entries), $01E0-$021F $, "
                                    "$0220-$0E5F programs, $0E60-$0FFF memories Z to A."),
    ("PROGRAM_LAYOUT", "COMPLETE", "From the data formats page, confirmed by bas2fx70 and by the step counts of p. 22. [7] [5] "
                                   "The end of each program area ($E0) is assumed."),
    ("MUSICAL_NOTES", "NOT_APPLICABLE", "The command list has no sound command."),
    ("EDITING", "PARTIAL", "One editor of class RECALL, from the PB-100 manual [12], which describes the same editing. The key symbols "
                           "are damaged in the scan: the keys are identified on the keyboard photos [16]."),
    ("CONTROL_STRUCTURES", "COMPLETE", "FOR and GOSUB only, from the table layouts of the data formats page. [7] The order of the fields "
                                       "in the FOR entry and the details of how NEXT finds its entry are not stated."),
]
MACHINE_TABLES = [
    ("GLYPHS", "COMPLETE", "128 glyphs of 5x7 dots for the codes 0-127, from the image [6]; 14 of them are blank."),
    ("SCREEN_CODES", "PARTIAL", "Assumed: the display shows for each code 0-127 the glyph with the same number."),
    ("COLORS", "NOT_APPLICABLE", "Monochrome LCD."),
    ("FIRMWARE_COMMANDS", "NOT_APPLICABLE", "No monitor: the machine runs BASIC only."),
]

# ---------------------------------------------------------------------
# Variable types: id, code, name, data type, dimensions, naming rule, name
# pattern, max name length, significant characters, examples, notes.
# ---------------------------------------------------------------------
VARIABLE_KINDS = [
    (ID + 1, "NUMERIC", "Numeric variable", "REAL", 0, "one letter", r"^[A-Z]$", 1, 0, "A, Z",
     "The 26 memories A-Z. The same letter cannot be used as a numeric and a character variable at the same time."),
    (ID + 2, "STRING", "Character variable", "STRING", 0, "one letter followed by $", r"^[A-Z]\$$", 1, 0, "A$, X$",
     "Uses the memory of the numeric variable with the same letter."),
    (ID + 3, "EXCLUSIVE_STRING", "Exclusive character variable", "EXCLUSIVE_STRING", 0, "the sign $ alone", r"^\$$", 1, 0, "$",
     "MID works on it only. It has no array. [1] p. 55"),
    (ID + 4, "NUMERIC_ARRAY", "Numeric array", "REAL", 1,
     "one letter followed by a subscript in parentheses", r"^[A-Z]$", 1, 0, "A(5), Z(10)",
     "A view of the memories: A(0) = A, A(1) = B, ..., A(25) = Z; in general the "
     "element X(i) is the memory i places after X, so B(24) = Z and Z(1) is the first expanded memory "
     "(A(221) = Z(196) with all 222 memories). Expand the memories with DEFM before using elements beyond Z."),
    (ID + 5, "STRING_ARRAY", "Character array", "STRING", 1,
     "one letter followed by $ and a subscript in parentheses", r"^[A-Z]\$$", 1, 0, "A$(5), K$(9)",
     "Like the numeric array, a view of the memories: A$(0) = A$, A$(1) = B$, ...; an element uses the memory "
     "of the numeric element with the same letter and subscript. `K$(0)` to `K$(9)` are the memories K to T, so "
     "they cannot be used together with K(0)-K(9). [8] p. 131 Only numeric arrays are shown for the FX-700P."),
]

# Parameter types: id, code, name, nature, type class, variable kind, notes
PARAMETER_KINDS = [
    (ID + 1, "NUM_LITERAL", "Numeric literal", "LITERAL", "NUMERIC", None, None),
    (ID + 2, "STR_LITERAL", "String literal", "LITERAL", "STRING", None, "Enclosed in quotes."),
    (ID + 3, "NUM_EXPR", "Numeric expression", "EXPRESSION", "NUMERIC", None, None),
    (ID + 4, "STR_EXPR", "Character expression", "EXPRESSION", "STRING", None,
     "String literal, character variable, character array element, $, MID or KEY, or a sum of them."),
    (ID + 5, "NUM_VAR", "Numeric variable", "VARIABLE", None, "NUMERIC", None),
    (ID + 6, "STR_VAR", "Character variable", "VARIABLE", None, "STRING", None),
    (ID + 7, "ARRAY_ELEMENT", "Array element", "ARRAY_ELEMENT", None, "NUMERIC_ARRAY", "E.g. A(5)."),
    (ID + 11, "STR_ARRAY_ELEMENT", "Character array element", "ARRAY_ELEMENT", None, "STRING_ARRAY",
     "E.g. K$(3). Described in a PC-4 guide, not tested on the FX-700P. [8] p. 131"),
    (ID + 9, "CONDITION", "Comparison", "CONDITION", "NUMERIC", None,
     "Two expressions of the same type joined by = ≠ > ≥ < ≤. Strings are compared by their character codes."),
    (ID + 10, "STATEMENT", "Statement", "STATEMENT", None, None, None),
    (ID + 13, "LINE_EXPR", "Line number", "EXPRESSION", "NUMERIC", None, "A constant, a variable or an expression."),
    (ID + 14, "LINE_LITERAL", "Line number (constant)", "LITERAL", "NUMERIC", None, None),
    (ID + 12, "PROGRAM_AREA", "Program area", "PROGRAM_AREA", None, None, "The digit 0-9 of a program area P0-P9, written after #."),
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


FN_TREES = set()


def fn(name, arg="expr"):
    """Function written without parentheses: SIN x."""
    t = S(K(name), P(arg))
    FN_TREES.add(id(t))
    return t


def binary(op, kind="NUM_EXPR"):
    return S(P("left", kind), K(op), P("right", kind))


LEFT = "LEFT"
FN_NOTE = ("The argument can be a constant, a variable or a numeric expression. Without parentheses only the "
           "number or variable that follows is the argument, since functions come first: `SIN A+B` is `(SIN A)+B`.")
ANGLE = "Angle, in current angle unit."
EXPR = "Numeric expression the function is applied to."


# Parameters: name -> dict(descr, conversion, error, limit=(min, max, note, min_incl, max_incl),
#                          allowed=[(value, meaning)], missing_line, ev)
# Forms: F(tree, par, actions=[(code, coverage, note)], orig, title, ret=(type, min, max[, min_incl, max_incl]),
#          descr, prec, op, assoc, ev, page)
def E(name, cat, descr, forms, notes=None, page=None):
    return dict(name=name, cat=cat, descr=descr, forms=forms, notes=notes, page=page)


def F(tree, par=None, actions=(), orig=None, title=None, ret=None, descr=None, prec=None, op=None, assoc=None,
      ev=None, page=None, rv=1):
    if descr is None and id(tree) in FN_TREES:
        descr = FN_NOTE
    return dict(tree=tree, par=par or {}, actions=list(actions), orig=orig, title=title, ret=ret, descr=descr,
                prec=prec, op=op, assoc=assoc, ev=ev, page=page, rv=rv)


_NOT_KNOWN = "In a program: not known on the real machine."
IN_PROGRAM_IGNORED = ("{head} The PokecomGO2 simulator (source [9]) accepts the line and skips the "
                      "command when it is reached, with no error.")

A_NOTE = ("The `A` of the \"all areas\" form is the letter A, not a keyword: it has no token of its own "
          "(the token tables of bas2fx70 have only LIST, CLEAR, SAVE and LOAD). [5] Ln. 35-77")

LINE = dict(descr="Target line number.", conversion="TRUNCATE",
            limit=(1, 9999), missing_line="ERROR", error="UNDEFINED_LINE")
AREA = dict(descr="Program area whose first line is the target.", conversion="TRUNCATE", limit=(0, 9))
IF_LINE = dict(LINE, descr="Line to jump to when the condition is true.")
IF_AREA = dict(AREA, descr="Program area whose first line is the jump target when the condition is true.")
OPERANDS = {"left": dict(descr="Left operand.", ev=None), "right": dict(descr="Right operand.", ev=None)}
STR_OPERANDS = OPERANDS
FILENAME = dict(descr="Name of the file or program.")

ENTRIES = [
    # ------------------------------------------------------------ commands
    E("RUN", "COMMAND", "Runs the program of the current area.", [
        F(S(K("RUN"), O(P("line", "LINE_LITERAL"))), {"line": dict(descr="Target line number.", limit=(1, 9999))},
          [("PROG_RUN", "FULL", None)], orig="RUN [line number]")],
      notes="A program can also be started with S and the number of its area (S 0 to S 9) in RUN mode.\n\n"
            "In a program: not known on the real machine. The PokecomGO2 simulator (source [9]) gives error 2 for "
            "`10 RUN 20`, probably because it skips RUN and then reads the 20 as a syntax error.", page="27"),
    E("LIST", "COMMAND", "Lists the program of the current area, or (LIST A) the programs of all areas and the "
                         "data in all memories.", [
        F(S(K("LIST"), O(P("first", "LINE_LITERAL"))), {"first": dict(descr="First line of the range.", limit=(1, 9999))},
          [("PROG_LIST", "FULL", None)], orig="LIST [line number]", title="Current area", page="28"),
        F(S(K("LIST"), L("A", meaning="All program areas P0-P9")), {}, [("PROG_LIST", "FULL", "All areas, and the variables too")],
          orig="LIST A", title="All areas", page="64")],
      notes=A_NOTE + "\n\n" + IN_PROGRAM_IGNORED.format(head="In a program: the command cannot be written there. [12] p. 55") + " Tried with `10 LIST`.", page="28"),
    E("CLEAR", "COMMAND", "Erases the program of the current area, or (CLEAR A) the programs of all areas P0-P9.", [
        F(S(K("CLEAR")), {}, [("PROG_NEW", "PARTIAL", "Only the current program area")], orig="CLEAR",
          title="Current area"),
        F(S(K("CLEAR"), L("A", meaning="All program areas P0-P9")), {}, [("PROG_NEW", "FULL", None)], orig="CLEAR A", title="All areas")],
      notes=A_NOTE + "\n\nIn a program: not known on the real machine. In the PokecomGO2 simulator (source [9]) "
            "CLEAR in a program clears the variables like VAC (a comment of its author in the source).", page="26"),
    E("DEFM", "COMMAND", "Turns program steps into memories (variables), or shows how many memories there are.", [
        F(S(K("DEFM"), O(P("memories", "NUM_LITERAL"))),
          {"memories": dict(descr="Memories to add to the 26 of A-Z: DEFM 30 gives 56. Each memory takes 8 steps. "
                                  "Without it, the number of memories is shown.", limit=(0, 196))},
          [("VAR_RESERVE", "FULL", None)], orig=None)],
      notes="The answer is shown as {{***VAR:56}}. The exclusive character variable $ is not counted. DEFM can "
            "only be used manually on the PB-100 and FX-700P (as stated for the FX-730P). [2] sec. 4-8\n\n" + IN_PROGRAM_IGNORED.format(head=_NOT_KNOWN) +
            " Tried with `10 DEFM 5`.", page="8"),
    E("SAVE", "COMMAND", "Records on tape the program of the current area, or (SAVE A) the programs of all areas.", [
        F(S(K("SAVE"), O(P("filename", "STR_LITERAL"))), {"filename": FILENAME},
          [("TAPE_PROG_SAVE", "PARTIAL", "Only the current program area")], orig='SAVE ["filename"]', title="Current area"),
        F(S(K("SAVE"), L("A", meaning="All program areas P0-P9"), O(P("filename", "STR_LITERAL"))), {"filename": FILENAME},
          [("TAPE_PROG_SAVE", "FULL", None)], orig='SAVE A ["filename"]', title="All areas")],
      notes=A_NOTE + "\n\nOnly manually. `SAVE A` records the ten programs in one file; an empty program is recorded "
            "as empty. The name has up to 8 characters, in quotes; without it, the first file found. "
            "The tape format is in the dossier. [5] Ln. 355-395 [7]", page="63"),
    E("LOAD", "COMMAND", "Loads from tape a program into the current area, or (LOAD A) the programs of all areas "
                         "recorded with SAVE A.", [
        F(S(K("LOAD"), O(P("filename", "STR_LITERAL"))), {"filename": FILENAME},
          [("TAPE_PROG_LOAD", "FULL", None)], orig='LOAD ["filename"]', title="Current area",
          descr="The display shows {{PF:}} and the file name. The old program is erased from the first line number "
                "of the loaded one."),
        F(S(K("LOAD"), L("A", meaning="All program areas P0-P9"), O(P("filename", "STR_LITERAL"))), {"filename": FILENAME},
          [("TAPE_PROG_LOAD", "FULL", None)], orig='LOAD A ["filename"]', title="All areas",
          descr="Only manually. The display shows {{AF:}} and the file name; all the old programs are cleared.")],
      notes=A_NOTE, page="63"),
    E("VER", "COMMAND", "Checks that a program or data file has been recorded correctly on tape.", [
        F(S(K("VER"), O(P("filename", "STR_LITERAL"))), {"filename": FILENAME},
          [("TAPE_PROG_VERIFY", "FULL", None)], orig='VER ["filename"]')],
      notes=IN_PROGRAM_IGNORED.format(head=_NOT_KNOWN) + " Tried with `10 VER`.", page="64"),
    # ---------------------------------------------------------- statements
    E("=", "STATEMENT", "Assignment: gives a variable the value of an expression.", [
        F(C(S(C(P("variable", "NUM_VAR"), P("variable", "ARRAY_ELEMENT")), K("="), P("expression", "NUM_EXPR")),
            S(C(P("variable", "STR_VAR"), P("variable", "STR_ARRAY_ELEMENT")), K("="), P("expression", "STR_EXPR"))),
          {"variable": dict(descr="Variable that receives the value."),
           "expression": dict(descr="Value assigned.")},
          [("VAR_LET", "FULL", None)], orig="Variable = Numeric Expression")],
      notes="The expression must be of the same type as the variable. There is no LET keyword. `=` means \"assign\": `I=I+1` increases I by 1.", page="25"),
    E("INPUT", "STATEMENT", "Stops the program and reads values from the keyboard.", [
        F(S(K("INPUT"), R(S(O(S(P("prompt", "STR_LITERAL"), L(",", att=True))),
                            C(P("variable", "NUM_VAR"), P("variable", "STR_VAR"), P("variable", "ARRAY_ELEMENT"),
                              P("variable", "STR_ARRAY_ELEMENT"))),
                          sep=",")),
          {"prompt": dict(descr="Text shown before the question mark."),
           "variable": dict(descr="Variable that receives the typed value.")},
          [("IO_INPUT", "FULL", None)], orig="INPUT variable string",
          descr="For a number an expression or a variable can be typed (`14*25`, `X`).")],
      notes="[[AC]] does not end the wait for input; [[MODE]] then [[0]] stops the program.", page="51"),
    E("PRINT", "STATEMENT", "Shows numbers and strings on the display.", [
        F(S(K("PRINT"),
            C(S(K("CSR"), P("position")), P("item", "NUM_EXPR"), P("item", "STR_EXPR")),
            R(S(C(L(";"), L(",")),
                C(S(K("CSR"), P("position")), P("item", "NUM_EXPR"), P("item", "STR_EXPR"))), min=0),
            O(C(L(";"), L(",")))),
          {"item": dict(descr="Value or text to print."),
           "position": dict(descr="Display position where the next item starts.", conversion="TRUNCATE",
                            limit=(0, 11))},
          [("IO_PRINT", "FULL", None), ("IO_POSITION", "FULL", "CSR n")],
          orig="PRINT output control function {;|,} output element [{;|,} ...]",
          descr="';' shows the next item after the previous one; ',' shows it after the display has been cleared. "
                "The program stops with {{STOP}} on the display until [[EXE]] is pressed. A number is shown with a sign "
                "position, so `PRINT \"N=\";N` shows {{N= 15}}.")],
      notes="With the printer on (MODE 7) the output is also printed.", page="52"),
    E("GOTO", "STATEMENT", "Jumps to a line, or to the start of another program area.", [
        F(S(K("GOTO"), P("line", "LINE_EXPR")), {"line": LINE}, [("FLOW_GOTO", "FULL", "Accepts an expression")],
          orig="GOTO {line number | variable}", title="Line"),
        F(S(K("GOTO"), L("#"), P("area", "PROGRAM_AREA", att=True)), {"area": AREA},
          [("FLOW_GOTO", "PARTIAL", "To the first line of program area P0-P9")], title="Program area")],
      page="35"),
    E("IF", "STATEMENT", "Conditional jump or statement: if the comparison is false, the program goes on with "
                         "the next line.", [
        F(S(K("IF"), P("condition", "CONDITION"), K("THEN"), C(P("line", "LINE_EXPR"), S(L("#"), P("area", "PROGRAM_AREA", att=True)))),
          {"condition": dict(descr="Expression tested."), "line": IF_LINE, "area": IF_AREA},
          [("FLOW_IF", "FULL", "No ELSE")], orig="IF comparison THEN line number", title="Jump",
          descr="The condition is one comparison."),
        F(S(K("IF"), P("condition", "CONDITION"), L(";"), P("statement", "STATEMENT")),
          {"condition": dict(descr="Expression tested."),
           "statement": dict(descr="Statement run when the condition is true.")},
          [("FLOW_IF", "FULL", "No ELSE")], orig="IF comparison ; command", title="Statement",
          descr="The condition is one comparison; the statement is a command or an assignment.")],
      notes="When the comparison is false the rest of the line is skipped as well.", page="40"),
    E("GOSUB", "STATEMENT", "Calls a subroutine; RETURN goes back to the statement after GOSUB.", [
        F(S(K("GOSUB"), P("line", "LINE_EXPR")), {"line": LINE}, [("FLOW_GOSUB", "FULL", "Accepts an expression")],
          orig="GOSUB {line number | variable}", title="Line"),
        F(S(K("GOSUB"), L("#"), P("area", "PROGRAM_AREA", att=True)), {"area": AREA},
          [("FLOW_GOSUB", "PARTIAL", "Subroutine at the start of program area P0-P9")], title="Program area")],
      notes="Up to 8 levels.", page="56"),
    E("RETURN", "STATEMENT", "Ends a subroutine and goes back to the statement after the GOSUB.", [
        F(S(K("RETURN")), {}, [("FLOW_RETURN", "FULL", None)], orig="RETURN")], page="56"),
    E("FOR...TO...STEP", "STATEMENT", "Starts a loop: the variable goes from the start value to the end value "
                                      "in steps of the given increment.", [
        F(S(K("FOR"), P("var", "NUM_VAR"), K("="), P("start"), K("TO"), P("limit"), O(S(K("STEP"), P("incr")))),
          {"var": dict(descr="Loop control variable."), "start": dict(descr="Initial value."),
           "limit": dict(descr="Final value."), "incr": dict(descr="Increment; defaults to 1 if STEP is omitted.")},
          [("FLOW_FOR", "FULL", None)], orig="FOR v=e1 TO e2 [STEP e3]",
          descr="To count down the increment must be negative (`STEP -1`).")],
      notes="The loop is repeated `[(e2-e1)/e3]+1` times. Up to 4 nested loops; a loop can be left with a jump "
            "but not entered. Numbers are decimal inside, so steps like 0.01 add up exactly.", page="45"),
    E("NEXT", "STATEMENT", "Ends a FOR loop: if the variable plus the increment does not pass the end value, "
                           "the loop is repeated.", [
        F(S(K("NEXT"), P("var", "NUM_VAR")), {"var": dict(descr="Loop control variable.")},
          [("FLOW_NEXT", "FULL", None)], orig="NEXT v")], page="45"),
    E("STOP", "STATEMENT", "Stops the program for a while: [[EXE]] continues it.", [
        F(S(K("STOP")), {}, [("FLOW_STOP", "FULL", None), ("FLOW_CONTINUE", "PARTIAL", "With the [[EXE]] key")],
          orig="STOP")], page="33"),
    E("END", "STATEMENT", "Ends the program; it cannot be continued with [[EXE]].", [
        F(S(K("END")), {}, [("FLOW_END", "FULL", None)], orig="END")],
      notes="It can be omitted at the end of a program, but it marks where the subroutines begin.", page="26"),
    E("VAC", "STATEMENT", "Clears all variables (sets them to 0).", [
        F(S(K("VAC")), {}, [("VAR_CLEAR", "FULL", None)], orig="VAC")],
      notes="It cannot be used in a multistatement.", page="38"),
    E("MODE", "STATEMENT", "Chooses the angle unit, or switches the printer on and off.", [
        F(S(K("MODE"), P("unit", "NUM_LITERAL")),
          {"unit": dict(descr="Number selecting the angle unit.", allowed=[("4", "degrees"), ("5", "radians"), ("6", "gradians")])},
          [("MATH_ANGLE_UNIT", "FULL", None)], orig="MODE {4|5|6}", title="Angle unit"),
        F(S(K("MODE"), P("printer", "NUM_LITERAL")),
          {"printer": dict(descr="Number switching printing on or off.", allowed=[("7", "printing on (PRT)"), ("8", "printing off")])},
          [("HW_PRINTER_ON", "FULL", "MODE 7"), ("HW_PRINTER_OFF", "FULL", "MODE 8")], title="Printer")],
      notes="With the [[MODE]] key, [[MODE]] then [[0]] (RUN), [[1]] (WRT), [[2]] and [[3]] (trace on and off) and [[MODE]] then [[.]] (extension, small "
            "letters and symbols) are key operations. After `MODE 7`, write `MODE 8` before the end of the program.",
      page="47"),
    E("SET", "STATEMENT", "Chooses how many significant digits or decimal places the numbers are shown with.", [
        F(S(K("SET"), C(S(L("E"), P("digits", "NUM_LITERAL", att=True)), S(L("F"), P("digits", "NUM_LITERAL", att=True)), L("N"))),
          {"digits": dict(descr="Number of significant digits or decimal places.", limit=(0, 9))},
          [("IO_FORMAT", "FULL", None)], orig="SET {En|Fn|N}")],
      notes="SET E n: n significant digits (SET E0 gives 8); SET F n: n decimal places; SET N: back to normal. "
            "Only the display is rounded: the value in memory does not change.", page="54"),
    E("PUT", "STATEMENT", "Records variables on tape.", [
        F(S(K("PUT"), O(P("filename", "STR_LITERAL")), C(P("first", "NUM_VAR"), P("first", "STR_VAR"), P("first", "ARRAY_ELEMENT"), P("first", "STR_ARRAY_ELEMENT")), O(S(L(","), C(P("last", "NUM_VAR"), P("last", "STR_VAR"), P("last", "ARRAY_ELEMENT"), P("last", "STR_ARRAY_ELEMENT"))))),
          {"filename": FILENAME,
           "first": dict(descr="First variable; with $, write it first."),
           "last": dict(descr="Last variable: all the memories from the first to the last are recorded.")},
          [("TAPE_DATA_SAVE", "FULL", None)], orig='PUT ["filename"] variable')],
      notes="The variables are recorded without their names. The tape format is in the dossier. [7]",
      page="64"),
    E("GET", "STATEMENT", "Loads variables from tape.", [
        F(S(K("GET"), O(P("filename", "STR_LITERAL")), C(P("first", "NUM_VAR"), P("first", "STR_VAR"), P("first", "ARRAY_ELEMENT"), P("first", "STR_ARRAY_ELEMENT")), O(S(L(","), C(P("last", "NUM_VAR"), P("last", "STR_VAR"), P("last", "ARRAY_ELEMENT"), P("last", "STR_ARRAY_ELEMENT"))))),
          {"filename": FILENAME, "first": dict(descr="First variable that receives data."), "last": dict(descr="Last variable that receives data.")},
          [("TAPE_DATA_LOAD", "FULL", None)], orig='GET ["filename"] variable')], page="64"),
    # ----------------------------------------------------------- functions
    E("KEY", "FUNCTION", "Character of the key being pressed, without waiting; empty if no key is pressed.", [
        F(S(K("KEY")), {}, [("IO_KEY", "FULL", None)], orig="Character variable = KEY", ret=("STRING", None, None))],
      notes="Used as `character variable = KEY`.", page="52"),
    E("CSR", "FUNCTION", "Inside PRINT: shows the next item from the given position of the display.", [
        F(S(K("CSR"), P("position")), {"position": dict(descr="Display position where the next item starts.", conversion="TRUNCATE",
                                          limit=(0, 11))},
          [("IO_POSITION", "FULL", None)], orig="CSR n {;|,}", rv=0)],
      notes="After CSR n, ';' shows the next item from position n; ',' shows nothing until the display is cleared.",
      page="53"),
    E("LEN", "FUNCTION", "Number of characters of a character variable.", [
        F(S(K("LEN("), P("string", "STR_VAR", att=True), L(")", att=True)),
          {"string": dict(descr="String to examine.")},
          [("STR_LEN", "FULL", None)], orig="LEN (character variable)", ret=("REAL", 0, 30))], page="55"),
    E("MID", "FUNCTION", "Part of the exclusive character variable $.", [
        F(S(K("MID("), P("start", att=True), O(S(L(",", att=True), P("count", att=True))), L(")", att=True)),
          {"start": dict(descr="Position of the first character, counted from 1.", conversion="TRUNCATE", limit=(1, 30)),
           "count": dict(descr="Number of characters.",
                         conversion="TRUNCATE", limit=(1, 30))},
          [("STR_SUBSTRING", "PARTIAL", "Only on the exclusive variable $")], orig="MID (m [, n])",
          ret=("STRING", None, None))],
      notes="Without the count, all the characters up to the end are taken. With $=\"ABCDEFGHIJ\": `MID(3,4)` = CDEF, `MID(1,2)` = AB, `MID(5)` = EFGHIJ.", page="55"),
    E("VAL", "FUNCTION", "Number written in a character variable.", [
        F(S(K("VAL("), P("string", "STR_VAR", att=True), L(")", att=True)),
          {"string": dict(descr="String to examine.")},
          [("STR_TO_NUM", "FULL", None)], orig="VAL (character variable)", ret=("REAL", None, None))], page="56"),
    E("SIN", "FUNCTION", "Sine, in the current angle unit.", [
        F(fn("SIN", "angle"), {"angle": dict(descr=ANGLE, limit=(-1440, 1440, "In degrees; 8π in radians, 1600 in gradians.", 0, 0),
                                error="MATHEMATICAL")},
          [("MATH_SIN", "FULL", None)], orig="SIN x", ret=("REAL", -1, 1))], page="61"),
    E("COS", "FUNCTION", "Cosine, in the current angle unit.", [
        F(fn("COS", "angle"), {"angle": dict(descr=ANGLE, limit=(-1440, 1440, "In degrees; 8π in radians, 1600 in gradians.", 0, 0),
                                error="MATHEMATICAL")},
          [("MATH_COS", "FULL", None)], orig="COS x", ret=("REAL", -1, 1))], page="61"),
    E("TAN", "FUNCTION", "Tangent, in the current angle unit.", [
        F(fn("TAN", "angle"), {"angle": dict(descr=ANGLE, limit=(-1440, 1440, "In degrees; 8π in radians, 1600 in gradians.", 0, 0),
                                error="MATHEMATICAL")},
          [("MATH_TAN", "FULL", None)], orig="TAN x", ret=("REAL", None, None))], page="61"),
    E("ASN", "FUNCTION", "Arc sine, in the current angle unit.", [
        F(fn("ASN"), {"expr": dict(descr=EXPR, limit=(-1, 1), error="MATHEMATICAL")},
          [("MATH_ASN", "FULL", None)], orig="ASN x", ret=("REAL", None, None))], page="61"),
    E("ACS", "FUNCTION", "Arc cosine, in the current angle unit.", [
        F(fn("ACS"), {"expr": dict(descr=EXPR, limit=(-1, 1), error="MATHEMATICAL")},
          [("MATH_ACS", "FULL", None)], orig="ACS x", ret=("REAL", None, None))], page="61"),
    E("ATN", "FUNCTION", "Arc tangent, in the current angle unit.", [
        F(fn("ATN"), {"expr": dict(descr=EXPR)},
          [("MATH_ATN", "FULL", None)], orig="ATN x", ret=("REAL", None, None))], page="61"),
    E("SQR", "FUNCTION", "Square root.", [
        F(fn("SQR"), {"expr": dict(descr=EXPR, limit=(0, None), error="MATHEMATICAL")},
          [("MATH_SQR", "FULL", None)], orig="SQR x", ret=("REAL", 0, None))], page="61"),
    E("EXP", "FUNCTION", "The number e (2.718281828...).", [
        F(S(K("EXP"), L("1")), {}, [("MATH_EXP", "PARTIAL", "Only EXP 1, the constant e")], orig="EXP 1",
          ret=("REAL", None, None))],
      notes="It is called a command that calls out the value of the exponential table: the argument can "
            "only be 1. [1] p. 61 It cannot be used in a continuous calculation nor in a multistatement. [1] p. 62 For e↑x, assign "
            "EXP 1 to a variable and use ↑.", page="61"),
    E("LN", "FUNCTION", "Natural logarithm.", [
        F(fn("LN"), {"expr": dict(descr=EXPR, limit=(0, None, None, 0, 1), error="MATHEMATICAL")},
          [("MATH_LN", "FULL", None)], orig="LN x", ret=("REAL", None, None))], page="61"),
    E("LOG", "FUNCTION", "Common (base 10) logarithm.", [
        F(fn("LOG"), {"expr": dict(descr=EXPR, limit=(0, None, None, 0, 1), error="MATHEMATICAL")},
          [("MATH_LOG", "FULL", None)], orig="LOG x", ret=("REAL", None, None))], page="61"),
    E("INT", "FUNCTION", "Largest integer not greater than the argument.", [
        F(fn("INT"), {"expr": dict(descr=EXPR)}, [("MATH_INT", "FULL", None)], orig="INT x", ret=("REAL", None, None))],
      page="61"),
    E("FRAC", "FUNCTION", "The argument without its integer part.", [
        F(fn("FRAC"), {"expr": dict(descr=EXPR)}, [("MATH_FRAC", "FULL", None)], orig="FRAC x", ret=("REAL", None, None))],
      page="61"),
    E("ABS", "FUNCTION", "Absolute value.", [
        F(fn("ABS"), {"expr": dict(descr=EXPR)}, [("MATH_ABS", "FULL", None)], orig="ABS x", ret=("REAL", 0, None))],
      page="61"),
    E("SGN", "FUNCTION", "Sign: 1 if positive, 0 if zero, -1 if negative.", [
        F(fn("SGN"), {"expr": dict(descr=EXPR)}, [("MATH_SGN", "FULL", None)], orig="SGN x", ret=("REAL", -1, 1))],
      page="61"),
    E("RND", "FUNCTION", "Rounds x at the digit of 10 to the power y.", [
        F(S(K("RND("), P("expr", att=True), L(",", att=True), P("power", att=True), L(")", att=True)),
          {"expr": dict(descr=EXPR), "power": dict(descr="Power of 10 of the digit to keep: -2 rounds to hundredths.")},
          [("MATH_ROUND", "FULL", None)], orig="RND (x, y)", ret=("REAL", None, None))],
      notes="The parentheses are required. Not a random number: see RAN#. The manual rounds 12.3*4.56 = 56.088 to "
            "10^-2 and shows 56.1 (to be checked). [1] p. 20", page="61"),
    E("RAN#", "FUNCTION", "Random number between 0 and 1.", [
        F(S(K("RAN#")), {}, [("RND_VALUE", "PARTIAL", "Only between 0 and 1")], orig="RAN #",
          ret=("REAL", 0, 1, 0, 0))],
      notes="10 significant digits: `RND(RAN#,-4)*1000` gives a three-digit number.", page="61"),
    E("π", "FUNCTION", "The number pi (3.141592654).", [
        F(S(K("π")), {}, [("MATH_PI", "FULL", None)], orig=None, ret=("REAL", None, None))], page="23"),
    # ----------------------------------------------------------- operators
    E("↑", "OPERATOR", "Raise to a power.", [
        F(S(P("left"), K("↑"), P("right")),
          {"left": dict(descr="Left operand.", ev=None), "right": dict(descr="Right operand.", ev=None)},
          [("OP_POWER", "FULL", None)], orig="x↑y", assoc=LEFT, prec=4, op="ARITHMETIC", ret=("REAL", None, None))],
      notes="The left operand can be negative only when the right operand is a natural number.", page="12"),
    E("-", "OPERATOR", "Change of sign and subtraction.", [
        F(S(K("-"), P("operand", att=True)), {"operand": dict(descr="Operand of a unary operator.", ev=None)}, [("OP_NEG", "FULL", None)], orig=None, prec=5, assoc="NONE", op="UNARY_ARITHMETIC",
          title="Change of sign", ret=("REAL", None, None)),
        F(binary("-"), OPERANDS, [("OP_SUB", "FULL", None)], orig=None, assoc=LEFT, prec=2, op="ARITHMETIC",
          title="Subtraction", ret=("REAL", None, None))],
      notes="The manual does not say where the change of sign stands in the order of calculation. [1] p. 69 It is placed "
            "**before** the power as in the PokecomGO2 simulator (source [9]), where `-2↑2` gives 4, that is "
            "`(-2)↑2`, not -4; there it can also follow another operator (`2↑-2` = 0.25, `3--2` = 5, `-2*-3` = 6) "
            "or a function (`SIN -30` = -0.5 in MODE 4). Not tested on the real machine.", page="10"),
    E("*", "OPERATOR", "Multiplication.", [
        F(binary("*"), OPERANDS, [("OP_MUL", "FULL", None)], orig=None, assoc=LEFT, prec=3, op="ARITHMETIC",
          ret=("REAL", None, None))], page="10"),
    E("/", "OPERATOR", "Division.", [
        F(binary("/"), OPERANDS, [("OP_DIV", "FULL", None)], orig=None, assoc=LEFT, prec=3, op="ARITHMETIC",
          ret=("REAL", None, None))], page="10"),
    E("+", "OPERATOR", "Addition, and joining of strings.", [
        F(binary("+"), OPERANDS, [("OP_ADD", "FULL", None)], orig=None, assoc=LEFT, prec=2, op="ARITHMETIC",
          title="Addition", ret=("REAL", None, None)),
        F(S(P("left", "STR_EXPR"), K("+"), P("right", "STR_EXPR")), STR_OPERANDS, [("STR_CONCAT", "FULL", None)], orig=None,
          assoc=LEFT, prec=2, op="STRING", title="Joining", ret=("STRING", None, None))],
      notes="`A$=\"123\"`, `B$=\"456\"`: `A$+B$` = \"123456\". The result must fit the variable "
            "(7 characters, 30 for $).", page="24"),
    E("( )", "OPERATOR", "Parentheses: the expression inside is calculated first.", [
        F(S(L("("), P("expression", "NUM_EXPR", att=True), L(")", att=True)), {"expression": dict(descr="Numeric expression calculated first.")},
          [("OP_GROUP", "FULL", None)], orig=None, assoc="NONE", op="GROUPING", ret=("REAL", None, None))], page="10"),
]

for _op, _action, _name in (("=", "OP_EQ", "Equal"), ("≠", "OP_NE", "Not equal"), (">", "OP_GT", "Greater than"),
                            ("≥", "OP_GE", "Greater than or equal"), ("<", "OP_LT", "Less than"),
                            ("≤", "OP_LE", "Less than or equal")):
    ENTRIES.append(E(_op, "OPERATOR", f"{_name}: only in the comparison of IF.", [
        F(binary(_op), OPERANDS, [(_action, "FULL", None)], orig=None, prec=1, op="RELATIONAL", title="Between numbers", rv=0),
        F(S(P("left", "STR_EXPR"), K(_op), P("right", "STR_EXPR")), STR_OPERANDS, [(_action.replace("OP_", "OP_STR_"), "FULL", None)],
          orig=None, prec=1,
          op="RELATIONAL", title="Between strings", rv=0)],
      notes="Strings are compared by their character codes (stated to be ASCII); a number cannot be compared "
            "with a string. [1] p. 41", page="40"))


# ---------------------------------------------------------------------
# Usage examples. All TO BE VERIFIED. manual=True: taken from the manual
# (page = printed page); the others are written by Claude.
# ---------------------------------------------------------------------
def X(title, code, expected=None, description=None, form=None, manual=False, page=None, verified=False):
    return dict(title=title, code=code, expected=expected, description=description, form=form, manual=manual,
                page=page, verified=verified)


EXAMPLES = {
    "RUN": [X("Run from a line", "RUN 30", None, "Runs the program of the current area from line 30.")],
    "LIST": [X("List from a line", "LIST 20", None, "Lists the current program one line at a time, starting from line 20.",
               form=1),
             X("List everything", "LIST A", None, "Lists all programs P0-P9 and the contents of the memories.", form=2)],
    "CLEAR": [X("Erase the current area", "CLEAR", None, "Only the program of the current area is erased.",
                form=1, manual=True, page="26"),
              X("Erase all programs", "CLEAR A", None, "The programs of P0-P9 are erased.", form=2, manual=True,
                page="26")],
    "DEFM": [X("Expand the memories", "DEFM 30", "***VAR:56", "26 + 30 memories; 240 program steps are used.",
               manual=True, page="8"),
             X("Show the memories", "DEFM", "***VAR:56", "Without a number the display shows how many memories there are.",
               manual=True, page="8")],
    "SAVE": [X("Record a program", 'SAVE "ABC"', None, "The tape recorder must be recording.", form=1, manual=True,
               page="63"),
             X("Record all programs", 'SAVE A "FX-700P"', None, "Records the programs of all areas under the name FX-700P.",
               form=2, manual=True, page="63")],
    "LOAD": [X("Load a program", 'LOAD "ABC"', "PF:ABC", "Shown while loading.", form=1, manual=True, page="63"),
             X("Load all programs", 'LOAD A "FX-700P"', "AF:FX-700P", "Shown while loading.", form=2, manual=True,
               page="63")],
    "VER": [X("Check a recording", 'VER "ABC"', None, "Works like LOAD, without changing the memory.")],
    "INPUT": [X("Input with a message", '10 INPUT "A=",A\n20 PRINT A*2', "A=?",
                "Type `21` and press [[EXE]]: {{42}} is shown.", manual=True, page="51")],
    "PRINT": [X("Text and number", '10 N=15\n20 PRINT "N=";N', "N= 15", "The space is the sign position.",
                manual=True, page="40"),
              X("Position on the display", "10 X=3\n20 PRINT X;CSR 5;X↑2", None,
                "{{3}} is shown, then {{9}} from position 5.", manual=True, page="53")],
    "GOTO": [X("Computed jump", "10 INPUT A\n20 GOTO A*100", None,
               "With A = 1, 2 or 3 the program goes on at line 100, 200 or 300.", form=1, manual=True, page="38"),
             X("Another program area", "GOTO #5", None, "Jumps to the first line of P5.", form=2, manual=True, page="35")],
    "IF": [X("Conditional jump", "10 INPUT A\n20 IF A>10 THEN 50\n30 PRINT \"SMALL\"\n40 END\n50 PRINT \"LARGE\"",
             None, "Type 15: {{LARGE}} is shown.", form=1),
           X("Conditional statement", "70 IF A>B;B=A", None, "B gets the value of A when A is greater.",
             form=2, manual=True, page="41")],
    "GOSUB": [X("Call a subroutine", "10 A=2\n20 GOSUB 100\n30 PRINT A\n40 END\n100 A=A*A\n110 RETURN", "4",
                "The subroutine at line 100 squares A, then line 30 prints 4.", form=1),
              X("Subroutine in another area", '10 GOSUB #1\n20 PRINT "BACK"\n30 END', None,
                "Calls the subroutine that starts at the first line of program area P1, which must end with RETURN.",
                form=2)],
    "RETURN": [X("End of a subroutine", "10 GOSUB 100\n20 PRINT \"BACK\"\n30 END\n100 PRINT \"SUB\"\n110 RETURN",
                 "SUB\nBACK", "The subroutine prints SUB, then RETURN goes back to line 20, which prints BACK.")],
    "FOR...TO...STEP": [X("Sum of squares", "10 B=0\n20 FOR I=1 TO 10\n30 B=B+I↑2\n40 NEXT I\n50 PRINT B", "385",
                          "Adds the squares of 1 to 10 and prints the total."),
                        X("Count down", "10 FOR I=3 TO 1 STEP -1\n20 PRINT I\n30 NEXT I", "3\n2\n1",
                          "A negative increment counts down from 3 to 1."),
                        X("Body executed at least once", '10 FOR I=5 TO 1\n20 PRINT I\n30 NEXT I\n40 PRINT "FINE"',
                          "5\nFINE", "The end value is smaller than the start, but the body runs once "
                          "(as in the PokecomGO2 simulator [9])."),
                        X("Changing the loop variable", "10 FOR I=1 TO 10\n20 I=I+4\n30 PRINT I\n40 NEXT I",
                          "5\n10", "NEXT adds 1 to the changed value; after 10 the loop ends (so in PokecomGO2 [9]).")],
    "NEXT": [X("Steps of 2", "10 FOR I=1 TO 10 STEP 2\n20 PRINT I;\n30 NEXT I", "1 3 5 7 9",
               "NEXT adds the increment of 2, so the odd numbers from 1 to 9 are printed.")],
    "STOP": [X("Pause", '10 PRINT "A"\n20 STOP\n30 PRINT "B"', "A", "[[EXE]] continues and shows {{B}}.")],
    "END": [X("End before the subroutines", "10 GOSUB 100\n20 END\n100 PRINT 1\n110 RETURN", "1",
              "The subroutine prints 1 when called; END at line 20 keeps the program from running it a second time.")],
    "VAC": [X("Clear the variables", "10 A=5\n20 VAC\n30 PRINT A", "0", "VAC sets A back to 0, so the program prints 0.")],
    "MODE": [X("Degrees", "10 MODE 4\n20 PRINT SIN 30", "0.5", "MODE 4 selects degrees, so SIN 30 is 0.5.", form=1,
               manual=True, page="62"),
             X("Print a result", "100 MODE 7\n110 PRINT A\n120 MODE 8", None, "A is printed too.", form=2,
               manual=True, page="64")],
    "SET": [X("Significant digits", "SET E4\n100/6", "1.667E01", "Shows 100/6 with 4 significant digits.", manual=True,
              page="20"),
            X("Decimal places", "SET F2\n123/7", "17.57", "Shows 123/7 with 2 decimal places.", manual=True, page="20"),
            X("Back to normal", "SET N\n1/3", "0.3333333333", "SET N goes back to the normal display of 1/3.",
              manual=True, page="20")],
    "PUT": [X("Record variables", 'PUT "1-2" A,Z', None, "Records the variables from A to Z.", manual=True, page="64"),
            X("Record $ and an array", 'PUT "DT" $,A,Z(10)', None, "$ must come first.", manual=True, page="64")],
    "GET": [X("Load variables", 'GET "1-2" A,Z', None, "Loads the variables from A to Z.")],
    "KEY": [X("Wait for a key", '10 A$=KEY:IF A$="" THEN 10\n20 PRINT A$', None,
              "Line 10 repeats until a key is pressed.", manual=True, page="52")],
    "CSR": [X("Position", "PRINT CSR 5;\"A\"", None, "{{A}} is shown at position 5.")],
    "LEN": [X("Length", '10 C$="ABCDE"\n20 D=LEN(C$)\n30 PRINT D', "5", "LEN counts the 5 characters of C$.")],
    "MID": [X("Part of $", '10 $="ABCDEFGHIJ"\n20 PRINT MID(3,4)', "CDEF",
              "MID(3,4) takes 4 characters of $ starting from the third.", manual=True, page="55"),
            X("To the end", '10 $="ABCDEFGHIJ"\n20 PRINT MID(5)', "EFGHIJ",
              "MID(5) takes all the characters of $ from the fifth on.", manual=True, page="55")],
    "VAL": [X("Number from a string", '10 Z$="78963"\n20 PRINT VAL(Z$)', "78963",
              "VAL turns the string 78963 into a number.", manual=True, page="56")],
    "SIN": [X("Sine in degrees", "MODE 4\nSIN 30", "0.5", "The sine of 30 degrees is 0.5."),
            X("Function before power", "MODE 4\nPRINT SIN 30↑2", "0.25",
              "The function is calculated first: (SIN 30)↑2, not SIN 900 (so in PokecomGO2 [9] and in the "
              "order of calculation of the manual [1]).")],
    "COS": [X("Cosine in degrees", "MODE 4\nCOS 60", "0.5", "The cosine of 60 degrees is 0.5.")],
    "TAN": [X("Tangent in degrees", "MODE 4\nTAN 45", "1", "The tangent of 45 degrees is 1.")],
    "ASN": [X("Arc sine", "MODE 4\nASN 0.5", "30", "The angle whose sine is 0.5 is 30 degrees.")],
    "ACS": [X("Arc cosine", "MODE 4\nACS 0.5", "60", "The angle whose cosine is 0.5 is 60 degrees.")],
    "ATN": [X("Arc tangent", "MODE 4\nATN 1", "45", "The angle whose tangent is 1 is 45 degrees.")],
    "SQR": [X("Sum of roots", "SQR 2+SQR 5", "3.65028154", "Adds the square roots of 2 and 5.", manual=True,
              page="20")],
    "EXP": [X("Power of e", "10 E=EXP 1\n20 INPUT A,B\n30 C=(A+E↑1.5)/B\n40 PRINT C", None,
              "e is put in E, then (A+e↑1.5)/B is calculated.", manual=True, page="62")],
    "LN": [X("Natural logarithm", "LN 90", "4.49980967", "The natural logarithm of 90.", manual=True, page="19")],
    "LOG": [X("Gain in dB", "10 INPUT X,Y\n20 Z=20*LOG (Y/X)\n30 PRINT Z", None,
              "Calculates a gain in decibels from the input value X and the output value Y.", manual=True, page="62")],
    "INT": [X("Integer part", "INT (7800/96)", "81", "INT drops the decimal part of 81.25.", manual=True, page="20")],
    "FRAC": [X("Fractional part", "FRAC (7800/96)", "0.25", "FRAC keeps only the decimal part of 81.25.", manual=True,
               page="20")],
    "ABS": [X("Absolute value", "ABS (-78.9/5.6)", "14.08928571", "ABS removes the sign of -78.9/5.6.", manual=True,
              page="20")],
    "SGN": [X("Sign", "SGN -2", "-1", "SGN gives -1 for a negative number.", manual=True, page="20")],
    "RND": [X("Round", "RND (12.3*4.56,-2)", "56.1", "As printed in the manual [1] (56.088 rounded).",
              manual=True, page="20")],
    "RAN#": [X("Three-digit random number", "10 N=RND(RAN#,-4)*1000\n20 PRINT N\n30 END", None,
               "Rounds a random number and scales it to get a three-digit number.", manual=True, page="62")],
    "π": [X("Area of a circle", "10 INPUT R\n20 S=π*R↑2\n30 PRINT S", None, "Type 2: {{12.56637061}}.",
            manual=True, page="23")],
    "↑": [X("Power", "2↑10", "1024", "Raises 2 to the tenth power."),
          X("Negative exponent", "2↑-2", "0.25", "The change of sign can follow the power sign (so in PokecomGO2 [9]).")],
    "-": [X("Subtraction", "2431-1593", "838", "Subtracts 1593 from 2431.", form=2, manual=True, page="12"),
          X("Change of sign and power", "-2↑2", "4", "The change of sign is calculated first: (-2)↑2 (so in PokecomGO2 [9]).",
            form=1),
          X("Minus after minus", "3--2", "5", "Subtraction of a negative number (so in PokecomGO2 [9]).", form=2),
          X("Minus after times", "-2*-3", "6", "So in PokecomGO2 [9].", form=1)],
    "*": [X("Multiplication", "838*2", "1676", "Multiplies 838 by 2.", manual=True, page="12")],
    "/": [X("Division", "1E5/7", "14285.71429", "Divides 100000 by 7.", manual=True, page="10")],
    "+": [X("Addition", "741+852", "1593", "Adds 741 and 852.", form=1, manual=True, page="12"),
          X("Joining strings", '10 A$="AB":B$="CD"\n20 PRINT A$+B$', "ABCD", "Joins the two strings into ABCD.",
            form=2)],
    "( )": [X("Order of calculation", "MODE 4\n2+3*SIN(17+13)↑2", "2.75",
              "The parentheses make 17+13 the argument of SIN; the sine is squared, multiplied by 3 and added to 2.",
              manual=True, page="10")],
    "=": [X("Equal numbers", '10 A=5\n20 IF A=5 THEN 40\n30 END\n40 PRINT "SAME"', "SAME",
            "A holds 5, so the condition is true and line 40 prints SAME.", form=1),
          X("Equal strings", '10 A$="XYZ"\n20 IF A$="XYZ" THEN 40\n30 END\n40 PRINT "SAME"', "SAME",
            "The two strings are equal, so the program jumps to line 40.", form=2)],
    "≠": [X("Different numbers", '10 A=5\n20 IF A≠6 THEN 40\n30 END\n40 PRINT "DIFF"', "DIFF",
            "5 is not 6, so the program jumps to line 40.", form=1),
          X("Different strings", '10 P$="A":Q$="B"\n20 IF P$≠Q$ THEN 40\n30 END\n40 PRINT "DIFF"', "DIFF",
            "The two strings differ, so the program jumps to line 40.", form=2)],
    ">": [X("Greater", "10 A=12\n20 IF A>10 THEN 40\n30 END\n40 PRINT \"YES\"", "YES",
            "12 is greater than 10, so the program prints YES.", form=1),
          X("Greater strings", '10 A$="B":B$="A"\n20 IF A$>B$ THEN 40\n30 END\n40 PRINT "YES"', "YES",
            "B comes after A in the character codes, so the condition is true.", form=2)],
    "≥": [X("Greater or equal", "10 X=5:Y=5\n20 IF X≥Y THEN 40\n30 END\n40 PRINT \"YES\"", "YES",
            "5 is equal to 5, so the condition is true.", form=1),
          X("Greater or equal strings", '10 A$="AB":B$="AB"\n20 IF A$≥B$ THEN 40\n30 END\n40 PRINT "YES"', "YES",
            "The two strings are equal, so the condition is true.", form=2)],
    "<": [X("Less", "10 A=3\n20 IF A<10 THEN 40\n30 END\n40 PRINT \"YES\"", "YES",
            "3 is less than 10, so the program prints YES.", form=1),
          X("Less strings", '10 A$="A":B$="B"\n20 IF A$<B$ THEN 40\n30 END\n40 PRINT "YES"', "YES",
            "A comes before B in the character codes, so the condition is true.", form=2)],
    "≤": [X("Less or equal", "10 A=10\n20 IF A≤10 THEN 40\n30 END\n40 PRINT \"YES\"", "YES",
            "10 is equal to 10, so the condition is true.", form=1),
          X("Less or equal strings", '10 A$="A":B$="A"\n20 IF A$≤B$ THEN 40\n30 END\n40 PRINT "YES"', "YES",
            "The two strings are equal, so the condition is true.", form=2)],
}
# "=" is both an assignment (STATEMENT) and a comparison (OPERATOR): EXAMPLES holds the
# examples of the comparison, EXAMPLES_BY_CATEGORY those of the assignment.
EXAMPLES_BY_CATEGORY = {("=", "STATEMENT"): [
    X("Increase a variable", "10 I=0\n20 I=I+1\n30 PRINT I", "1", "I=I+1 adds 1 to I, so the program prints 1."),
    X("Join strings", '10 A$="123":B$="456"\n20 C$=A$+B$\n30 PRINT C$', "123456",
      "The two strings are joined and the result is stored in C$.", manual=True, page="24"),
    X("Character array", '10 K$(0)="ADA":K$(1)="BOB"\n20 PRINT K$(1);L$', "BOBBOB",
      "K$(1) is the memory L, so L$ holds the same string (source [8]).")]}

# Block structures (docs/schema/control-structures.md): code, name, control_structure_kind code, description, parts as (entry, role).
BLOCK_STRUCTURES = [
    ("FOR_NEXT", "FOR...NEXT", "FOR", "Counted loop with a control variable.",
     [("FOR...TO...STEP", "OPEN"), ("NEXT", "CLOSE")]),
    ("GOSUB_RETURN", "GOSUB...RETURN", "GOSUB", "Subroutine call: jumps to a routine and comes back after the call.",
     [("GOSUB", "OPEN"), ("RETURN", "CLOSE")]),
]

REFERENCES = [("SAVE", "LOAD", "SEE_ALSO"), ("PUT", "GET", "SEE_ALSO"),
              ("STOP", "END", "SEE_ALSO"),
              ("MID", "LEN", "SEE_ALSO"), ("KEY", "INPUT", "SEE_ALSO"), ("RND", "RAN#", "SEE_ALSO"),
              ("VAC", "DEFM", "SEE_ALSO"), ("CSR", "PRINT", "SEE_ALSO"), ("EXP", "LN", "SEE_ALSO")]

# Things still to do that are not tied to one row (table open_question).
OPEN_QUESTIONS = [
    "Character codes $3A-$3F, $5A, $5B, $7A-$7F have a blank glyph: are they used? bas2fx70 maps @ to $65 "
    "(× in the image, @ is $64) and \\ to $7A (blank): which is right? bas730.c (casutil.zip, source [3]; its "
    "comments refer to the format of Piotr, so it is not independent) maps @ to $64, as the "
    "image does, and \\ to $7A, as bas2fx70 does; it also names $3A-$3F, $5A, $5B and $7A-$7E as characters, but "
    "for the whole PB-100 / FX-730P family, which does not show that the FX-700P has them.",
    "Does each program area end with $E0 in memory, as in the SAVE A files?",
    "RND: the manual rounds 56.088 to 10^-2 and shows 56.1; check what RND(x,y) really does. The BASIC Comparison "
    "Sheet (source [11]) gives RND(x,-d-1) to round to d decimals, which would make y the power of 10 minus one "
    "(RND(x,-2) rounds at 10^-1, giving 56.1): a secondary source, not a test.",
    "Commands in a program (LIST, CLEAR, DEFM, VER, RUN, LOAD, SAVE): what does the real machine do? The PokecomGO2 "
    "simulator skips them (CLEAR works like VAC) and is no evidence.",
    "FOR: body executed at least once (the BASIC Comparison Sheet, source [11], says FOR I=1 TO 2 STEP -1 runs once and "
    "leaves I=0: secondary source, not a test)? loop variable changeable inside? at most 4 nested loops (manual, source [7])? "
    "Error of NEXT without FOR and RETURN without GOSUB (7 in the manual, 2 in PokecomGO2)?",
    "Order of the change of sign against the power (`-2↑2`: 4 in PokecomGO2, not tested on the real machine).",
    "A memory holds a number or a string (nibble 15 tells which; error 6 if read the other way, manual). Piatek writes that zero "
    "is 8 bytes $00, \"also the empty string\": after A$=\"\" does reading A give 0 with no error, and after A=0 does reading A$ "
    "give the empty string? Not stated by the manual; to test on the real machine.",
]


# ---------------------------------------------------------------------
# SQL generation
# ---------------------------------------------------------------------
_REF = re.compile(r"(?<!\[)\[(\d+)\](?!\])")


def cite(t):
    """A26: a source reference goes after the full stop of its sentence: `text. [1] [7]`."""
    if not _REF.search(t) or re.search(r"\[\d+\]\s+(?:pp?\.|sec\.)", t):
        return t        # already written as `text. [n] p. 5`
    parts = re.split(r"(?<=[^\s.])\.(?=\s+(?:[A-Z`(\"{\\]|\[\d))", t)
    items = []
    for i, sent in enumerate(parts):
        carry = []
        lead = re.match(r"\s*((?:\[\d+\]\s*)+)", sent) if i else None
        if lead:
            carry = _REF.findall(lead.group(1))
            sent = sent[lead.end():]
        refs = []

        def grab(m):
            refs.extend(_REF.findall(m.group(0)))
            return ""
        sent = re.sub(r"(?:,\s*|\s*)\(?\b[Ss]ources?\s+\[\d+\](?:,\s*\[\d+\])*\)?", grab, sent)
        sent = re.sub(r"\s*(?<!\[)\[\d+\](?!\])(?:\s*\[\d+\])*", grab, sent)
        sent = re.sub(r";\s*\)", ")", sent)
        sent = re.sub(r",\s*\)", ")", sent)
        items.append([sent.rstrip(), refs, carry])
    out = []
    for i, (sent, refs, carry) in enumerate(items):
        allrefs = []
        for r in refs + (items[i + 1][2] if i + 1 < len(items) else []):
            if r not in allrefs:
                allrefs.append(r)
        last = i == len(items) - 1
        if not last and not sent.endswith("."):
            sent += "."
        if allrefs:
            if not sent.endswith("."):
                sent += "."
            sent += " " + " ".join(f"[{r}]" for r in allrefs)
        out.append(sent.strip())
    return " ".join(out)


def q(v):
    if v is None:
        return "NULL"
    if isinstance(v, bool):
        return "1" if v else "0"
    if isinstance(v, (int, float)):
        return repr(v) if isinstance(v, float) else str(v)
    return "'" + cite(str(v)).replace("'", "''") + "'"


_EVIDENCE_WORDS = [(re.compile(r"The FX-700P manual shows numeric arrays only\."), "Only numeric arrays are shown for the FX-700P."),
                   (re.compile(r"\(the manual says (the tape commands work only manually|it cannot be used there|it can only be 1)"), r"(\1"),
                   (re.compile(r"the error list of the manual gives no cause"), "the list of errors gives no cause"),
                   (re.compile(r"The manual calls it a command"), "It is called a command"),
                   (re.compile(r"\(the manual says ASCII\)"), "(stated to be ASCII)"),
                   (re.compile(r"\(inferred from the list of statements\)"), "(see the list of statements)"),
                   (re.compile(r"\(inferred:\s*"), "("), (re.compile(r":\s*not tested(?=\.)"), ""),
                   (re.compile(r"\s*\(inferred, not tested\)"), ""), (re.compile(r"\s*\(inferred\)"), ""),
                   (re.compile(r";\s*the error is inferred"), ""), (re.compile(r"\s*Not tested( on the real machine)?\."), ""),
                   (re.compile(r",\s*not tested on the (real machine|FX-700P)"), "")]


def clean(text):
    """Free texts carry no evidence word: the evidence is in the column `evidence` (rule of 2026-12-27)."""
    if not isinstance(text, str):
        return text
    for rx, sub in _EVIDENCE_WORDS:
        text = rx.sub(sub, text)
    return text


# Sources of the rows: every [N] of a free text that has no locator becomes a fact_source row without page (the rows with
# a locator are derived by the build). [10] [11] are consulted only: no fact cites them.
_FS = {}
_REF_LOC = re.compile(r"\[(\d{1,2})\]\s*(?:p\.|pp\.|ch\.|sec\.|App\.|Tab\.|Fig\.|Pt\.|Sh\.|Col\.|Fn\.|Ex\.|Ln\.|@)")
_REF_ANY = re.compile(r"(?<!\[)\[(\d{1,2})\](?!\])")


def note_refs(table, rid, *texts):
    if not isinstance(rid, int):
        return
    for t in texts:
        if not isinstance(t, str):
            continue
        located = {m.group(1) for m in _REF_LOC.finditer(t)}
        for m in _REF_ANY.finditer(t):
            n = int(m.group(1))
            if m.group(1) not in located and n not in (10, 11) and 1 <= n <= 18:
                _FS.setdefault((table, rid), set()).add(ID + n)


_FSX = []


def fsx(table, rid, sid, page=None, key=None):
    """Source of a row (table fact_source). rid is an id or a SQL expression that gives it; key is the row_key."""
    _FSX.append((table, rid, key, sid, page))


def row(table, values):
    if table != "source":
        values = {c: (clean(v) if c in ("notes", "cause", "description", "action", "question") else v) for c, v in values.items()}
        if table not in ("entry_source", "key_position_evidence"):
            note_refs(table, values.get("id"), *(values.get(c) for c in ("notes", "cause", "description", "action")))
    columns = ", ".join(values)
    return f"INSERT INTO {table} ({columns}) VALUES ({', '.join(q(v) for v in values.values())});"


# Editing tables: one configuration (the manual describes one editor). Rows: (part, operation, entry, key_text, notes,
# evidence, page). The key names are not readable in the scan of [12] (symbols damaged): the rows say "to verify".
EDITOR_CONFIG = dict(id=ID + 1, code="LINE_EDITOR", name="Line editor", editor_class="RECALL", is_default=1,
                     notes="Works in the WRT mode, with a program area designated. LIST n brings a line back.")
EDITOR_ROWS = [
    ("ENTRY", "DELETE_CHAR", None, "[[DEL]]", "Key identified on the keyboard photos. [16]", "INFERRED", "19"),
    ("ENTRY", "CANCEL_LINE", None, "[[AC]]", "Key identified on the keyboard photos. [16]", "INFERRED", None),
    ("ENTRY", "END_LINE", None, "[[EXE]]", "Key identified on the keyboard photos. [16]", "INFERRED", "36"),
    ("EDIT", "RECALL_LINE", "LIST", None, None, "MANUAL", "34-35"),
    ("EDIT", "CHOOSE_LINE", "LIST", "Line number after LIST", None, "MANUAL", "34"),
    ("EDIT", "CHOOSE_LINE", None, "[[EXE]] on a line that has not been changed", "Shows the next line. Key identified on the keyboard photos. [16]", "INFERRED", "34"),
    ("EDIT", "CHOOSE_LINE", None, "[[S]] then [[EXE]]", "Shows the previous line. Statement of the user, not in the pages read. Not tested.", "INFERRED", None),
    ("EDIT", "MOVE_CURSOR", None, "Cursor keys, left and right", "Held for more than 1 second the cursor moves continuously.", "MANUAL", "18, 35"),
    ("EDIT", "REPLACE_CHAR", None, "Type over the character at the cursor", None, "MANUAL", "18"),
    ("EDIT", "INSERT", None, "[[S]] then [[DEL]]", "Opens one character space. The legend INS is printed above [[DEL]]; that it is reached with [[S]] is to verify. [16]", "INFERRED", "19"),
    ("EDIT", "DELETE_CHAR", None, "[[DEL]]", "Key identified on the keyboard photos. [16]", "INFERRED", "19"),
    ("EDIT", "PUT_BACK", None, "[[EXE]]", "Without it only the display changes. Key identified on the keyboard photos. [16]", "INFERRED", "35"),
    ("EDIT", "CANCEL_LINE", None, "[[AC]]", "Releases the change condition of a line. Key identified on the keyboard photos. [16]", "INFERRED", "37"),
    ("EDIT", "DELETE_LINE", None, "Line number alone, then [[EXE]]", None, "MANUAL", "38"),
]


CASSETTE_NOTES = {"PB100": "FA-3 cassette interface (option), as in the PB-100 manual (source [12]).",
                  "TRS80_PC4": "PC-4 Cassette Interface, Cat. No. 26-3651 (option; sources [13], [15])."}


def generate():
    out = ["-- " + "=" * 69,
           "--  BASIC 2 BASIC - Casio FX-700P BASIC",
           "--  GENERATED FILE from data/fx700p.py: edit that file and regenerate.",
           "-- " + "=" * 69, "", "PRAGMA foreign_keys = ON;", "BEGIN;", ""]
    w = out.append
    layer_id = LAYER["id"]

    w(row("machine", dict(MACHINE, source_block=ID, test_means="NONE", evidence="MANUAL")))
    for m in OTHER_MACHINES:
        w(row("machine", dict(m, source_block=ID, test_means="NONE", evidence="MANUAL")))
    # Peripherals of the FX-700P: the options named in the machine notes (the model of the printer is not in the sources).
    w(row("machine_peripheral", dict(machine_id=MACHINE["id"], kind="CASSETTE", provided="EXPANSION", evidence="MANUAL",
                                     notes="FA-3 cassette interface (option), selected by the CE2 line of the expansion port; a tape command "
                                           "that gets no answer gives ERR 9 (source [4]).")))
    w(row("machine_peripheral", dict(machine_id=MACHINE["id"], kind="PRINTER", provided="EXPANSION", evidence="MANUAL",
                                     notes="Mini printer (option); MODE 7 switches printing on. The data to print pass through the RAM "
                                           "locations $0132-$0133 (source [4]).")))
    for m in OTHER_MACHINES:       # same options (statement of the user); no model names: they may differ
        w(row("machine_peripheral", dict(machine_id=m["id"], kind="CASSETTE", provided="EXPANSION", evidence="MANUAL",
                                         notes=CASSETTE_NOTES[m["code"]])))
        w(row("machine_peripheral", dict(machine_id=m["id"], kind="PRINTER", provided="EXPANSION", evidence="MANUAL",
                                         notes="Mini printer (option), as on the FX-700P; the manual names no model (sources [12], [13]).")))
    w(row("dialect", dict(DIALECT, source_block=ID)))
    w(row("layer", LAYER))
    w(row("dialect_layer", dict(dialect_id=DIALECT["id"], layer_id=layer_id, position=1)))
    machines = [MACHINE] + OTHER_MACHINES
    for m in machines:
        w(row("machine_dialect", dict(machine_id=m["id"], dialect_id=DIALECT["id"], medium="ROM", is_default=1, evidence="MANUAL")))
    w("")
    # each machine has its own copy of the character set (same glyphs)
    for k, m in enumerate(machines):
        charset = dict(CHARSET, id=CHARSET["id"] + k, code=CHARSET["code"] + ("" if k == 0 else f"_{m['code']}"))
        w(row("charset", dict(machine_id=m["id"], **charset)))
        for g in fx700p_glyphs(charset["id"]):
            w(row("glyph", dict(g, evidence="INFERRED")))   # bitmap evidence: read from the image of the glyphs [6], not from a ROM dump (user, 2026-12-27)
        for sc in fx700p_screen_codes(m["id"]):
            w(row("screen_code", sc))
    w("")
    for area, name, kind, fixed, points in MEMORY_POINTERS:
        w(row("memory_pointer", dict(layer_id=layer_id, area=area, name=name, kind=kind, fixed_value=fixed,
                                     points_to=points, evidence=POINTERS_EVIDENCE)))
    for area, prologue, epilogue, notes in MEMORY_AREAS:
        w(row("memory_area", dict(layer_id=layer_id, area=area, prologue=prologue, epilogue=epilogue, notes=notes,
                                  evidence=MEMORY_AREAS_EVIDENCE)))
    for k, (name, offset, size, order, descr) in enumerate(PROGRAM_LAYOUT, start=1):
        w(row("program_layout_field", dict(layer_id=layer_id, position=k, name=name, offset=offset, size=size,
                                           byte_order=order, description=descr, evidence=PROGRAM_LAYOUT_EVIDENCE)))
    for kind, status, notes in LAYER_TABLES:
        w(f"INSERT INTO table_status (table_kind_id, layer_id, status, notes) "
          f"SELECT id, {layer_id}, {q(status)}, {q(clean(notes))} FROM table_kind WHERE code = {q(kind)};")
    for m in machines:
        for kind, status, notes in MACHINE_TABLES:
            w(f"INSERT INTO table_status (table_kind_id, machine_id, status, notes) "
              f"SELECT id, {m['id']}, {q(status)}, {q(clean(notes))} FROM table_kind WHERE code = {q(kind)};")
    w("")
    for s in SOURCES:
        w(row("source", dict(zip(("id", "title", "author", "publisher", "year", "kind", "url", "notes"), s))))
    w("")
    type_id = {}
    for tid, code, name, suffix, cls, mn, mx, nbytes, notes in DATA_TYPES:
        type_id[code] = tid
        w(row("data_type", dict(id=tid, layer_id=layer_id, code=code, name=name, suffix=suffix,
                                type_class_id=TYPE_CLASS[cls], minimum=mn, maximum=mx, bytes=nbytes, notes=notes, evidence="MANUAL",
                                **TYPE_FORMAL.get(code, {}))))
    w("")
    variable_kind_id = {}
    for vid, code, name, dtype, dims, rule, pattern, max_length, significant, examples, notes in VARIABLE_KINDS:
        variable_kind_id[code] = vid
        w(row("variable_kind", dict(id=vid, layer_id=layer_id, code=code, name=name, data_type_id=type_id[dtype],
                                    dimensions=dims, name_rule=rule, name_pattern=pattern, max_name_length=max_length,
                                    significant_chars=significant, examples=examples, notes=notes,
                                    role="GENERAL", evidence="MANUAL")))
    for code, fields in VARIABLE_LAYOUTS.items():
        for k, (name, offset, size, descr) in enumerate(fields, start=1):
            w(row("variable_layout_field", dict(variable_kind_id=variable_kind_id[code], position=k, name=name,
                                                offset=offset, size=size, description=descr,
                                                evidence=VARIABLE_LAYOUT_EVIDENCE)))
    w("")
    parameter_kind_id = {}
    for pid, code, name, nature, cls, vkind, notes in PARAMETER_KINDS:
        parameter_kind_id[code] = pid
        w(row("parameter_kind", dict(id=pid, layer_id=layer_id, code=code, name=name, nature=nature,
                                     type_class_id=TYPE_CLASS[cls] if cls else None,
                                     variable_kind_id=variable_kind_id[vkind] if vkind else None, notes=notes, evidence="MANUAL",
                                     **({"is_line_number": 1, "minimum": 1, "maximum": 9999} if code.startswith("LINE_") else {}),
                                     **({"condition_value": "BOOLEAN"} if nature == "CONDITION" else {}))))
    w("")
    for (kcode, storage, loc, fsize, dlimit, maxd, ovf, unf, vk, descr, fields) in CONTROL_STRUCTURES:
        w(f"INSERT INTO control_structure (layer_id, kind_id, storage, location, frame_size, depth_limit, max_depth, "
          f"overflow_error, underflow_error, variable_kind_id, description, evidence) "
          f"SELECT {layer_id}, id, {q(storage)}, {q(loc)}, {fsize}, {q(dlimit)}, {q(maxd)}, {q(ovf)}, {q(unf)}, "
          f"NULL, {q(descr)}, 'INFERRED' FROM control_structure_kind WHERE code = {q(kcode)};")
        for k, (fname, off, size, order, fdescr) in enumerate(fields, start=1):
            w(f"INSERT INTO control_structure_field (control_structure_id, position, name, offset, size, byte_order, description, evidence) "
              f"SELECT cs.id, {k}, {q(fname)}, {off}, {size}, {q(order)}, {q(fdescr)}, 'INFERRED' FROM control_structure cs "
              f"JOIN control_structure_kind sk ON sk.id = cs.kind_id WHERE cs.layer_id = {layer_id} AND sk.code = {q(kcode)};")
    assert {f[0] for f in FEATURES} == set(FEATURE_CODES), {f[0] for f in FEATURES} ^ set(FEATURE_CODES)
    for code, value, verified, notes in FEATURES:
        fcode, fev = FEATURE_CODES[code]
        for v in ((fcode,) if isinstance(fcode, str) else fcode if fcode else (value,)):
            w(f"INSERT INTO feature (layer_id, feature_kind_id, value, evidence, verified, notes) "
              f"SELECT {layer_id}, id, {q(v)}, {q(fev)}, {1 if verified else 0}, {q(clean(notes))} FROM feature_kind WHERE code = {q(code)};")
    w("")
    error_codes = {x[0] for x in ERRORS}
    for code, number, descr in ERRORS:
        w(row("error", dict(layer_id=layer_id, code=code, number=number, message=f"ERR{number}", description=descr, trappable=None, evidence="MANUAL")))
    w(row("function_call_precedence", dict(layer_id=layer_id, kind="INTRINSIC", precedence=6, evidence="MANUAL",
                                           notes="Functions are calculated first, before the power.")))
    fsx("function_call_precedence", f"(SELECT id FROM function_call_precedence WHERE layer_id = {layer_id} AND kind = 'INTRINSIC')", SRC_MANUAL, "10")
    for selector, value, code, cause, verified in ERROR_RULES:
        assert code in error_codes, code
        w(row("error_rule", dict(layer_id=layer_id, selector=selector, selector_value=value, error_code=code,
                                 cause=cause, verified=verified, evidence="MANUAL")))
    w("")
    keyword_id = {}
    assert all(set(ks) <= {k[0] for k in KEYWORDS} for ks in KEYSETS.values()), KEYSETS
    assert set(TOKENS) <= {k[0] for k in KEYWORDS}, set(TOKENS) - {k[0] for k in KEYWORDS}
    for i, (text, notes) in enumerate(KEYWORDS, start=1):
        keyword_id[text] = ID + i
        w(row("keyword", dict(id=ID + i, layer_id=layer_id, text=text, notes=notes, evidence="MANUAL")))
        # the key sequences are in key_code; a keyword without one has no row (user, 2026-12-21)
        if text in TOKENS:
            w(row("token", dict(keyword_id=ID + i, hex_value=TOKENS[text], evidence="MANUAL",
                                notes="Character code, not a token." if text in CHARACTER_TOKENS else None)))
    for cc in fx700p_character_codes(keyword_id):
        w(row("character_code", cc))
    # how a BASIC program reads a key (table key_read_method): the statement INPUT and the function KEY, on the three machines.
    # Which keys each way reads is not stated, so there are no key_code_read rows.
    for k, mid in enumerate([2, ID + 2, ID + 3]):
        w(row("key_read_method", dict(id=ID + 9100 + 2 * k + 1, machine_id=mid, code="KEY", text="KEY", evidence="MANUAL",
                                      notes="Function: the character of the key pressed, without waiting. [1] p. 52")))
        w(row("key_read_method", dict(id=ID + 9100 + 2 * k + 2, machine_id=mid, code="INPUT", text="INPUT", evidence="MANUAL",
                                      notes="Statement: waits for the value typed, ended with [[EXE]]. [1] p. 51")))
    for k, (mid, pcode, ptext) in enumerate([(2, "SHIFT_IN_MODE", "Shift-in mode"), (2, "FUNCTION_MODE", "Function mode"),
                                             (ID + 2, "SHIFT_IN_MODE", "Shift-in mode"), (ID + 3, "SHIFT_IN_MODE", "Shift-in mode")], start=1):
        w(row("key_plane_state", dict(id=ID + 9000 + k, machine_id=mid, code=pcode, text=ptext,
                                      notes="Reached by pressing the key [[S]] (or [[F]]) before the key; the state ends with that key.")))
    # keys that type the keywords, from the photos of the keyboards: one row for all the machines when they agree,
    # else one row per machine
    NOTE_OF = {MACHINE["id"]: "[1] pp. 5-7 [16]", OTHER_MACHINES[0]["id"]: "[17]", OTHER_MACHINES[1]["id"]: "[18]"}
    for text, _n in KEYWORDS:
        combos = {}
        for m in machines:
            v = KEYSETS[m["id"]].get(text, "")
            if " + " in v:
                combos.setdefault(v, []).append(m["id"])
        for v, ids in combos.items():
            mod, key = v.split(" + ")
            state = "SHIFT_IN_MODE" if mod == "S" else "FUNCTION_MODE"
            groups = [(mid, NOTE_OF[mid]) for mid in ids]      # one row per machine: the plane states are per machine
            if key == "E":
                groups = [(g, "The exponent key (E in a box), not the letter E. " + n) for g, n in groups]
            for mid, note in groups:
                w(row("key_code", dict(layer_id=layer_id, machine_id=mid, key=key, plane_state=state,
                                       key_instance="EXPONENT" if key == "E" else None,
                                       keyword_id=keyword_id[text], evidence="MANUAL", notes=note)))
    # the keys pressed BEFORE the key to modify (manual: "and then"): they set the plane_state of the next key
    w(row("key_code", dict(layer_id=layer_id, machine_id=None, key="S", is_modifier=1, is_keycap=1, key_instance="MODIFIER", evidence="MANUAL", layout_x=8, layout_y=1.5,
                           notes="Pressed before the key, not together. On the PB-100 and PC-4 the legend SHIFT is printed "
                                 "where the FX-700P has the [[F]] key; it is only informative. [1] pp. 5-7 [16] [17] [18]")))
    w(row("key_code", dict(layer_id=layer_id, machine_id=MACHINE["id"], key="F", is_modifier=1, is_keycap=1, key_instance="MODIFIER", evidence="MANUAL", layout_x=9, layout_y=1.5,
                           notes="Pressed before the key, not together. [1] pp. 5-7 [16]")))
    # the caps of the other keys (S and F are above), with the scheme of the keyboard
    for mid, key, x, y, width in _layout():
        expo = key == "E" and x == 9
        w(row("key_code", dict(layer_id=layer_id, machine_id=mid, key=key, is_keycap=1, evidence="MANUAL", layout_x=x, layout_y=y,
                               layout_width=width, key_instance="EXPONENT" if expo else None,
                               notes="The exponent key (E in a box), not the letter E." if expo else None)))
    for m, src in zip(machines, (ID + 16, ID + 17, ID + 18)):
        w(row("key_position_evidence", dict(machine_id=m["id"], evidence="PHOTO",
                                            notes="Scheme read on the photo; the three keyboards have the same grid. The "
                                                  "hardware matrix is not known.")))
        fsx("key_position_evidence", None, src, key=str(m["id"]))
    w("")

    names = [(e["name"], e["cat"]) for e in ENTRIES]
    assert len(names) == len(set(names)), "duplicate entry"
    entry_names = {e["name"] for e in ENTRIES}
    assert set(ENTRY_ERRORS) <= entry_names, set(ENTRY_ERRORS) - entry_names
    assert set(EXAMPLES) <= entry_names, set(EXAMPLES) - entry_names
    counter = dict(entry=ID, form=ID, par=ID, node=ID * 10)
    entry_id = {}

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
            r["parameter_kind_id"] = parameter_kind_id[n["pkind"]]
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

    for e in ENTRIES:
        counter["entry"] += 1
        eid = counter["entry"]
        entry_id.setdefault(e["name"], eid)            # the first entry with the name (references, examples)
        w(f"-- {e['name']} ({e['cat']})")
        w(row("entry", dict(id=eid, layer_id=layer_id, name=e["name"], category_id=category_id(e["cat"]),
                            description=e["descr"],
                            notes=(((e["notes"] + "\n\n") if e["notes"] else "") + NO_ERRORS_NOTE)
                            if e["name"] in NO_ERRORS else e["notes"],
                            usage_mode=usage_mode(e), no_errors=1 if e["name"] in NO_ERRORS else 0, evidence="MANUAL")))
        fsx("entry", eid, SRC_MANUAL, e["page"])
        entry_par_ids = {}
        for k, f in enumerate(e["forms"], start=1):
            counter["form"] += 1
            fid = counter["form"]
            ret = f["ret"]
            w(row("syntax_form", dict(
                id=fid, entry_id=eid, position=k, title=f["title"], description=f["descr"],
                original_syntax=f["orig"],
                return_type_id=type_id[ret[0]] if ret else None,
                return_min=ret[1] if ret else None, return_max=ret[2] if ret else None,
                return_min_inclusive=ret[3] if ret and len(ret) > 3 else 1,
                return_max_inclusive=ret[4] if ret and len(ret) > 4 else 1,
                precedence=f["prec"], associativity=f["assoc"],
                operator_class_id=OPERATOR_CLASS[f["op"]] if f["op"] else None,
                evidence=f["ev"] or "MANUAL",
                **({"returns_value": 0} if not f["rv"] else {}))))
            fsx("syntax_form", fid, SRC_MANUAL, f["page"] or e["page"])
            if (e["name"], k) in CONVERSIONS:
                cf, ct, cm, cn, cev = CONVERSIONS[(e["name"], k)]
                w(row("form_conversion", dict(form_id=fid, from_standard_type_id=cf, to_standard_type_id=ct,
                                              mode=cm, notes=cn, evidence=cev)))
            par_ids = {}
            for name in parameter_names(f["tree"], []):
                d = f["par"].get(name, {})
                pev = d.get("ev") or "MANUAL"
                counter["par"] += 1
                par_ids[name] = counter["par"]
                assert d.get("error") is None or d["error"] in error_codes, d.get("error")
                w(row("parameter", dict(
                    id=counter["par"], form_id=fid, name=name,
                    conversion=d.get("conversion", "NONE"), error_code=d.get("error"),
                    missing_line=d.get("missing_line"), description=d.get("descr"), evidence=pev)))
                if "limit" in d:
                    lim = d["limit"]
                    w(row("parameter_limit", dict(parameter_id=counter["par"], minimum=lim[0], maximum=lim[1],
                                                  notes=lim[2] if len(lim) > 2 else None,
                                                  min_inclusive=lim[3] if len(lim) > 3 else 1,
                                                  max_inclusive=lim[4] if len(lim) > 4 else 1, evidence=pev)))
                for value, meaning in d.get("allowed", []):
                    w(row("allowed_value", dict(parameter_id=counter["par"], value=value, meaning=meaning,
                                                evidence=pev)))
            node(f["tree"], fid, None, 1, par_ids)
            entry_par_ids.update({(k, name): pid for name, pid in par_ids.items()})
            for code, coverage, note in f["actions"]:
                w(f"INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) "
                  f"SELECT {fid}, id, {q(coverage)}, {q(clean(note))}, 'INFERRED' FROM action WHERE code = {q(code)};")
        form_ids = {k: counter["form"] - len(e["forms"]) + k for k in range(1, len(e["forms"]) + 1)}
        # errors and examples of "=" go to the right entry: the assignment is a STATEMENT, the comparison an OPERATOR
        is_first = entry_id[e["name"]] == eid
        errors = ENTRY_ERRORS.get(e["name"], []) if is_first else []
        examples = EXAMPLES_BY_CATEGORY.get((e["name"], e["cat"]), EXAMPLES.get(e["name"], []))
        for k, x in enumerate(errors, start=1):
            assert x["code"] in error_codes, x["code"]
            targets = ([(x["form"], entry_par_ids[(x["form"], x["par"])])] if x["form"] and x["par"] else
                       [(x["form"], None)] if not x["par"] else
                       [(fk, pid) for (fk, name), pid in entry_par_ids.items() if name == x["par"]])
            assert targets, (e["name"], x)
            for fk, pid in targets:
                w(row("entry_error", dict(entry_id=eid, form_id=form_ids[fk] if fk else None, parameter_id=pid,
                                          error_code=x["code"], operation="REMOVE" if x["remove"] else "ADD",
                                          cause=x["cause"], verified=x["verified"], position=k,
                                          evidence="INFERRED" if "inferred" in x["cause"].lower() else "MANUAL")))
        for k, x in enumerate(examples, start=1):
            xf = x["form"] or (1 if len(e["forms"]) == 1 else None)
            assert xf, (e["name"], x["title"])
            w(row("example", dict(entry_id=eid, form_id=form_ids[xf],
                                  position=k, title=x["title"], description=x["description"],
                                  code=x["code"], expected_result=x["expected"], verified=1 if x["verified"] else 0,
                                  evidence="MANUAL" if x["manual"] else "INFERRED")))
            if x["manual"]:
                fsx("example", f"(SELECT id FROM example WHERE entry_id = {eid} AND position = {k})", SRC_MANUAL, x["page"])
        w("")

    for a, b, kind in REFERENCES:
        w(row("reference", dict(entry_id=entry_id[a], related_entry_id=entry_id[b], kind=kind)))
    part_id = ID
    for k, (code, name, kind, bdescr, parts) in enumerate(BLOCK_STRUCTURES, start=1):
        w(f"INSERT INTO block_structure (id, layer_id, code, name, kind_id, description, evidence) VALUES ({ID + k}, {layer_id}, {q(code)}, {q(name)}, "
          f"(SELECT id FROM control_structure_kind WHERE code = {q(kind)}), {q(bdescr)}, 'MANUAL');")
        for pos, (entry, role) in enumerate(parts, start=1):
            part_id += 1
            w(row("block_structure_part", dict(id=part_id, structure_id=ID + k, position=pos, role=role,
                                               entry_id=entry_id[entry], evidence="MANUAL")))
    ec = EDITOR_CONFIG
    w(row("editor_config", dict(id=ec["id"], layer_id=layer_id, code=ec["code"], name=ec["name"],
                                editor_class=ec["editor_class"], is_default=ec["is_default"], position=1, evidence="INFERRED", notes=ec["notes"])))
    for k, (part, oper, ent, key, notes, evid, page) in enumerate(EDITOR_ROWS, start=1):
        w(f"INSERT INTO editor_row (id, config_id, part, operation_id, position, entry_id, key_text, notes, evidence) "
          f"VALUES ({ec['id'] * 1 + k}, {ec['id']}, {q(part)}, (SELECT id FROM editor_operation WHERE code = {q(oper)}), {k}, "
          + (f"(SELECT id FROM entry WHERE layer_id = {layer_id} AND name = {q(ent)})" if ent else "NULL")
          + f", {q(key)}, {q(clean(notes))}, {q(evid)});")
        fsx("editor_row", ec["id"] * 1 + k, ID + 12, page)
        note_refs("editor_row", ec["id"] * 1 + k, clean(notes))
    for k, text in enumerate(OPEN_QUESTIONS, start=1):
        w(row("open_question", dict(layer_id=layer_id, position=k, question=text)))
    w("")
    w("-- fact_source: sources named without a locator (page unknown), keywords, parameters (source of their form)")
    for table, rid, key, sid, page in _FSX:
        if key is not None:
            w(f"INSERT OR IGNORE INTO fact_source (table_name, row_key, source_id, page) VALUES ({q(table)}, {q(key)}, {sid}, {q(page)});")
        else:
            w(f"INSERT OR IGNORE INTO fact_source (table_name, row_id, source_id, page) VALUES ({q(table)}, {rid}, {sid}, {q(page)});")
    for (t, rid), sids in sorted(_FS.items()):
        for sid in sorted(sids):
            w(f"INSERT OR IGNORE INTO fact_source (table_name, row_id, source_id) VALUES ({q(t)}, {rid}, {sid});")
    w(f"INSERT OR IGNORE INTO fact_source (table_name, row_id, source_id) "
      f"SELECT 'keyword', id, {ID + 1} FROM keyword WHERE layer_id = {layer_id} AND evidence = 'MANUAL';")
    w(f"INSERT OR IGNORE INTO fact_source (table_name, row_id, source_id, page, location) "
      f"SELECT 'parameter', p.id, s.source_id, s.page, s.location FROM parameter p JOIN fact_source s "
      f"ON s.table_name = 'syntax_form' AND s.row_id = p.form_id "
      f"WHERE p.evidence = 'MANUAL' AND p.id BETWEEN {ID} AND {ID + 99999};")
    for t, ids_sql, srcs in [
            ("parameter_kind", f"SELECT id FROM parameter_kind WHERE layer_id = {layer_id}", [ID + 1]),
            ("variable_kind", f"SELECT id FROM variable_kind WHERE layer_id = {layer_id}", [ID + 1]),
            ("data_type", f"SELECT id FROM data_type WHERE layer_id = {layer_id}", [ID + 1]),
            ("block_structure", f"SELECT id FROM block_structure WHERE layer_id = {layer_id}", [ID + 1]),
            ("block_structure_part", f"SELECT p.id FROM block_structure_part p JOIN block_structure b ON b.id = p.structure_id WHERE b.layer_id = {layer_id}", [ID + 1]),
            ("machine", f"SELECT id FROM machine WHERE id = {ID + 2}", [ID + 12, ID + 14]),
            ("machine", f"SELECT id FROM machine WHERE id = {ID + 3}", [ID + 13])]:
        for sid in srcs:
            w(f"INSERT OR IGNORE INTO fact_source (table_name, row_id, source_id) SELECT {q(t)}, id, {sid} FROM ({ids_sql}) "
              f"WHERE id IN (SELECT id FROM {t} WHERE evidence = 'MANUAL');")
    # Rows with auto ids (outside the block): chosen by owner. Source without page unless stated.
    M3 = f"({ID + 2}, {ID + 3}, {ID + 4})" if False else f"(2, {ID + 2}, {ID + 3})"
    FS_SEL = [
        ("error", f"layer_id = {layer_id}", [(ID + 1, "65")]),
        ("error_rule", f"layer_id = {layer_id}", [(ID + 1, None)]),
        ("entry_error", f"entry_id IN (SELECT id FROM entry WHERE layer_id = {layer_id})", [(ID + 1, None)]),
        ("form_conversion", f"form_id IN (SELECT id FROM syntax_form WHERE entry_id IN (SELECT id FROM entry WHERE layer_id = {layer_id}))", [(ID + 1, None)]),
        ("character_code", f"layer_id = {layer_id} AND is_token = 0 AND kind = 'PRINTABLE'", [(ID + 6, None)]),
        ("character_code", f"layer_id = {layer_id} AND (is_token = 1 OR kind = 'CONTROL')", [(ID + 5, None)]),
        ("key_code", f"layer_id = {layer_id} AND machine_id = 2", [(ID + 1, None), (ID + 16, None)]),
        ("key_code", f"layer_id = {layer_id} AND machine_id = {ID + 2}", [(ID + 12, None), (ID + 17, None)]),
        ("key_code", f"layer_id = {layer_id} AND machine_id = {ID + 3}", [(ID + 8, None), (ID + 18, None)]),
        ("key_code", f"layer_id = {layer_id} AND machine_id IS NULL", [(ID + 16, None), (ID + 17, None), (ID + 18, None)]),
        ("machine_dialect", f"dialect_id = 2 AND machine_id = 2", [(ID + 1, None)]),
        ("machine_dialect", f"dialect_id = 2 AND machine_id = {ID + 2}", [(ID + 12, None)]),
        ("machine_dialect", f"dialect_id = 2 AND machine_id = {ID + 3}", [(ID + 13, None)])]
    for t, cond, srcs in FS_SEL:
        for sid, page in srcs:
            key = "id" if t != "machine_dialect" else None
            if key:
                w(f"INSERT OR IGNORE INTO fact_source (table_name, row_id, source_id, page) SELECT {q(t)}, id, {sid}, {q(page)} "
                  f"FROM {t} WHERE {cond} AND evidence = 'MANUAL';")
            else:
                w(f"INSERT OR IGNORE INTO fact_source (table_name, row_key, source_id, page) SELECT {q(t)}, machine_id || '/' || dialect_id, {sid}, {q(page)} "
                  f"FROM {t} WHERE {cond} AND evidence = 'MANUAL';")
    for mid, kind, srcs in [(ID + 1 if False else 2, "CASSETTE", [ID + 4]), (2, "PRINTER", [ID + 4]),
                            (ID + 2, "CASSETTE", [ID + 12]), (ID + 2, "PRINTER", [ID + 12, ID + 13]),
                            (ID + 3, "CASSETTE", [ID + 13, ID + 15]), (ID + 3, "PRINTER", [ID + 12, ID + 13])]:
        for sid in srcs:
            w(f"INSERT OR IGNORE INTO fact_source (table_name, row_id, source_id) SELECT 'machine_peripheral', id, {sid} "
              f"FROM machine_peripheral WHERE machine_id = {mid} AND kind = {q(kind)} AND evidence = 'MANUAL';")
    w(f"INSERT OR IGNORE INTO fact_source (table_name, row_id, source_id) SELECT 'feature', id, {ID + 1} "
      f"FROM feature WHERE layer_id = {layer_id} AND evidence = 'MANUAL';")
    w(f"INSERT OR IGNORE INTO fact_source (table_name, row_id, source_id) SELECT 'token', id, {ID + 5} "
      f"FROM token WHERE keyword_id IN (SELECT id FROM keyword WHERE layer_id = {layer_id}) AND evidence = 'MANUAL';")
    for t, col in (("parameter_limit", "parameter_id"), ("allowed_value", "parameter_id")):
        w(f"INSERT OR IGNORE INTO fact_source (table_name, row_id, source_id, page, location) "
          f"SELECT {q(t)}, x.id, f.source_id, f.page, f.location FROM {t} x JOIN fact_source f "
          f"ON f.table_name = 'parameter' AND f.row_id = x.{col} WHERE x.evidence = 'MANUAL' AND x.{col} BETWEEN {ID} AND {ID + 99999};")
    for k, (fid, kind, descr) in enumerate(SYNTAX_DIFFERENCES, start=1):
        w(row("syntax_difference", dict(id=ID + k, form_id=ID + fid, kind=kind, description=descr, evidence="MANUAL",
                                        verified=0)))
    for sid in (ID + 7,):
        w(f"INSERT OR IGNORE INTO fact_source (table_name, row_id, source_id) SELECT 'program_layout_field', id, {sid} "
          f"FROM program_layout_field WHERE layer_id = {layer_id} AND evidence = 'MANUAL';")
        w(f"INSERT OR IGNORE INTO fact_source (table_name, row_id, source_id) SELECT 'variable_layout_field', id, {sid} "
          f"FROM variable_layout_field WHERE variable_kind_id IN (SELECT id FROM variable_kind WHERE layer_id = {layer_id}) "
          f"AND evidence = 'MANUAL';")
    w("COMMIT;")
    w("-- AFTER_LINEAGE")
    for pcode, role in LAYER_PARTIES:
        w(f"INSERT INTO layer_party (layer_id, party_id, role, position, notes) "
          f"SELECT {LAYER['id']}, id, {q(role)}, 1, NULL FROM party WHERE code = {q(pcode)};")
    return "\n".join(out) + "\n"


if __name__ == "__main__":
    target = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fx700p.sql")
    with open(target, "w", encoding="utf-8") as f:
        f.write(generate())
    print(f"written {target}")
