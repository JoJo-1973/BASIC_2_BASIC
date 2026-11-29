"""BASIC 2 BASIC - data source for Altair BASIC (MITS / Micro-Soft, Intel 8080).

Generates data/altair.sql:   python data/altair.py

Layers: for now only the CORE layer, Altair BASIC 1.0 (editor's decision, 2026-11-29:
one dialect family ALTAIR_BASIC, version 1.0 as the base; 2.0 4K/8K, 3.x, 4.x will be
added later as layers with ADD/REPLACE/REMOVE).

Every fact comes from the disassembly of the tape "BASIC Ver 1-0.tap" made in the chat
"Altair BASIC" (data/sources/altair/BASIC_Ver_1-0.lst, memory map in
data/sources/altair/BASIC_Ver_1-0_memory_map.md): evidence INFERRED, verified = 0,
nothing tested on an emulator yet. The 1975 manual in data/sources/altair describes
the later versions (OK, NEW, ...), not 1.0: it is not used as a source here. Gemini is
not a source. Where the listing does not show a fact it is not entered ("da verificare").

Every explicit id is ID + n (zx80: 1, 2...; fx700p: 100000; dartmouth: 200000;
apple1: 300000).

Syntax trees (as in data/zx80.py):
    S(...) sequence   C(...) choice   O(x) optional   R(x, sep=",", min=1) repeat
    K("PRINT") keyword   L(",") literal   P("name", "NUM_EXPR") parameter
"""

import os

ID = 400000                       # offset of every explicit id of this dialect

# ---------------------------------------------------------------------
# References to the base data (data/base.sql)
# ---------------------------------------------------------------------
TYPE_CLASS = {"NUMERIC": 1, "INTEGER": 2, "REAL": 3, "STRING": 4, "ANY": 5, "BOOLEAN": 6}
CATEGORY = {"STATEMENT": 1, "FUNCTION": 3, "OPERATOR": 4, "SYSTEM_VARIABLE": 5, "RESERVED_VARIABLE": 6}
OPERATOR_CLASS = {"ARITHMETIC": 1, "BITWISE": 2, "CONDITIONAL": 3, "LOGICAL": 4, "MEMORY": 5,
                  "RELATIONAL": 6, "STRING": 7, "GROUPING": 8}
EVIDENCE = "INFERRED"             # every row of this file: read from the disassembly

# ---------------------------------------------------------------------
# Sources
# ---------------------------------------------------------------------
SRC_LST, SRC_TAPE, SRC_MAP, SRC_TTY33, SRC_TTYKB = ID + 1, ID + 2, ID + 3, ID + 4, ID + 5
SOURCES = [
    (SRC_LST, "Altair BASIC 1.0 - 8080 disassembly (BASIC_Ver_1-0.lst)", "BASIC 2 BASIC, chat \"Altair BASIC\"", None,
     2026, "LISTING", None,
     "Disassembly of the tape image [2], made with tools/8080/mklst.py (static trace, Intel mnemonics, hex and octal "
     "addresses). Label names are working names, not those of a MITS listing. Local copy: "
     "data/sources/altair/BASIC_Ver_1-0.lst."),
    (SRC_TAPE, "Altair BASIC 1.0 paper tape image (BASIC Ver 1-0.tap) and readme (BASIC Ver 1-0.pdf)", None,
     "deramp.com", None, "OTHER", None,
     "Memory dump of 4480 bytes loaded at 0000H, after 27 NUL bytes and the sync byte 6AH. The archive's curator patched "
     "it: cold-start jump restored, console I/O for the 88-SIO rev 1 (the original expects rev 0), ESC after BYTES FREE "
     "replaced by NUL (readme). A second patched copy for the 88-2SIO differs in 24 bytes, all for the serial board. "
     "Local copies in data/sources/altair/ (amateur source)."),
    (SRC_MAP, "Altair BASIC 1.0 - memory layout (BASIC_Ver_1-0_memory_map.md)", "BASIC 2 BASIC, chat \"Altair BASIC\"",
     None, 2026, "OTHER", None,
     "Memory map, number format, error codes, stack frames and language features read from the disassembly [1]. "
     "Local copy: data/sources/altair/BASIC_Ver_1-0_memory_map.md."),
    (SRC_TTY33, "Teletype Model 33", None, "Wikipedia", None, "WEB", "https://en.wikipedia.org/wiki/Teletype_Model_33",
     "Typewheel of 64 characters; the keyboard sends 7-bit ASCII but only its upper-case subset: no lower case, no "
     "` { | } ~. Same source as in data/dartmouth.py."),
    (SRC_TTYKB, "33 Keyboard: general description and principles of operation (Section 574-121-100TC, issue 4, "
                "June 1974)", None, "Teletype Corporation", 1974, "MANUAL", None,
     "Local copy: data/sources/dartmouth/574-121-100TC - Keyboard Operation.pdf (read by the database chat for "
     "data/dartmouth.py; the ASR-33 rows here are copied from there)."),
]

# ---------------------------------------------------------------------
# Machine, dialect, layer
# ---------------------------------------------------------------------
MACHINE = dict(id=ID + 1, code="ALTAIR_8800", name="MITS Altair 8800", manufacturer="MITS", year=None,
               cpu="Intel 8080", char_encoding="ASCII",
               notes="No video output of its own: input and output go through a Teletype ASR-33 (stated by the editor, "
                     "2026-11-29) on the 88-SIO serial board (88-2SIO in a patched copy of the tape). The tape is loaded "
                     "with a boot loader entered from the front panel (readme [2]). "
                     "Year of the machine not stated by the sources read (da verificare).")
DIALECT = dict(id=ID + 1, code="ALTAIR_BASIC_1_0", name="Altair BASIC 1.0", version="1.0",
               author="Micro-Soft (Bill Gates, Paul Allen, Monte Davidoff)", year=1975,
               notes="The first BASIC for the Altair, announced in the April 1975 issue of \"Computer Notes\" (readme [2]); "
                     "start-up banner \"8080 BASIC VER 1.0\" [1]. Prompt READY, SCRATCH instead of NEW. Numbers only (no "
                     "string variables), own floating-point format (not MBF). Authors as in the taxonomy node Altair BASIC; "
                     "for 1.0 in particular they are not stated by the sources read.")
LAYER = dict(id=ID + 1, code="ALTAIR_BASIC_1_0_core", name="Altair BASIC 1.0", kind="CORE",
             author="Micro-Soft", year=1975,
             notes="Read from the disassembly of the curator's patched tape [1][2]; the patches touch only the console I/O "
                   "and the start-up, not the language.")
MEDIUM = ("TAPE", "Paper tape, a raw memory dump without checksum loader (readme [2]).")

# ---------------------------------------------------------------------
# Data types and variables
# ---------------------------------------------------------------------
FLOAT_MAX = (1 - 2 ** -23) * 2.0 ** 127
DATA_TYPES = [
    # id, code, name, suffix, class, minimum, maximum, precision, bytes, notes
    (ID + 1, "FLOAT32", "Floating point", None, "REAL", -(2.0 ** 127), FLOAT_MAX,
     "24-bit two's complement mantissa (about 7 digits); 6 digits printed", 4,
     "The only type. 4 bytes: exponent (signed byte, two's complement), then a 24-bit two's complement mantissa, most "
     "significant byte first; value = mantissa / 2^23 * 2^exponent. Normalised: |mantissa| / 2^23 in [0.5, 1); zero has "
     "a zero mantissa. Not Microsoft Binary Format. Examples: 01 40 00 00 = 1, FF 80 00 00 = -0.5, 00 58 B9 0C = LN 2 "
     "(all the constant tables of the ROM decode to the expected values) [1]. Overflow gives OV; the smallest normalised "
     "magnitude is 0.5 * 2^-128."),
]

VARIABLE_KINDS = [
    # id, code, name, data type, dimensions, naming rule, pattern, max name length, significant chars, examples, notes
    (ID + 1, "NUMERIC", "Numeric variable", "FLOAT32", 0,
     "a letter, optionally followed by a letter or a digit; further letters and digits are read and ignored",
     r"^[A-Z][A-Z0-9]*$", None, 2, "A, B1, XY",
     "Only the first two characters count: names that start with the same two are the same variable [1] (routine at "
     "0882H). Keywords are crunched anywhere in the line, so a name cannot contain a reserved word. A variable is created "
     "(value 0) the first time it is met, also when it is only read."),
    (ID + 2, "NUMERIC_ARRAY", "Numeric array", "FLOAT32", 1,
     "same names as the numeric variables; an element is written with one subscript in parentheses",
     r"^[A-Z][A-Z0-9]*$", None, 2, "A(5), B1(I)",
     "One dimension. Without DIM an array is created with 11 elements (0 to 10) the first time it is used; DIM A(n) "
     "creates n+1 elements. Arrays and simple variables with the same name are separate [1]."),
]

# variable layouts: code -> [(layout name, [(name, offset, size, byte order, description)])]
VARIABLE_LAYOUTS = {
    "NUMERIC": [(None, [
        ("Second character", 0, 1, None, "ASCII code of the second character of the name, 00H if there is none."),
        ("First character", 1, 1, None, "ASCII code of the first letter."),
        ("Exponent", 2, 1, None, "Signed byte (two's complement)."),
        ("Mantissa", 3, 3, "BIG", "24-bit two's complement, most significant byte first; value = mantissa / 2^23 * 2^exponent."),
    ])],
    "NUMERIC_ARRAY": [(None, [
        ("Second character", 0, 1, None, "As in the simple variables."),
        ("First character", 1, 1, None, "As in the simple variables."),
        ("Size", 2, 2, "LITTLE", "Bytes of the elements that follow: 4 * number of elements (002CH = 44 for an array "
                                  "created without DIM)."),
        ("Elements", 4, None, None, "4 bytes each, same format as a simple variable's value (exponent, mantissa); element k at "
                                     "offset 4 + 4k. Zeroed when the array is created."),
    ])],
}

PARAMETER_KINDS = [
    # id, code, name, nature, type class, variable kind, notes
    (ID + 1, "LINE_NUMBER", "Line number", "LITERAL", "NUMERIC", None,
     "Digits only (not an expression), 0 to 32759: a larger number gives SN (routine at 0540H)."),
    (ID + 2, "NUM_LITERAL", "Numeric literal", "LITERAL", "NUMERIC", None,
     "Digits with an optional point and an exponent E with an optional sign."),
    (ID + 3, "STR_LITERAL", "String literal", "LITERAL", "STRING", None, "Enclosed in quotes; only in PRINT."),
    (ID + 4, "NUM_EXPR", "Numeric expression", "EXPRESSION", "NUMERIC", None, None),
    (ID + 5, "NUM_VAR", "Numeric variable name", "VARIABLE", None, "NUMERIC", None),
    (ID + 6, "ARRAY_NAME", "Array name", "ARRAY_NAME", None, "NUMERIC_ARRAY", None),
    (ID + 7, "ARRAY_ELEMENT", "Array element", "ARRAY_ELEMENT", None, "NUMERIC_ARRAY", "E.g. A(3)."),
    (ID + 8, "FREE_TEXT", "Free text", "FREE_TEXT", None, None, None),
    (ID + 9, "STATEMENT", "Statement", "STATEMENT", None, None, None),
]

# ---------------------------------------------------------------------
# Program and variables in memory (memory map [3])
# ---------------------------------------------------------------------
MEMORY_AREAS = [
    ("PROGRAM", "$00 (the byte before TXTTAB)", "$00, $00 (a link of zero)",
     "The program starts where the interpreter ends, according to the answer to WANT SIN-COS-ATN? at cold start: "
     "117FH (Y), 1016H (A: ATN removed), 0FA0H (otherwise: SIN, COS and ATN removed) [3]."),
    ("VARIABLES", "", "six $FF bytes (sentinel)",
     "Simple variables from VARTAB to ARYTAB, arrays from ARYTAB to STREND. CLEAR and DIM write six FFH bytes at "
     "STREND; before every statement the interpreter checks the first four, and gives OC if the stack has overwritten "
     "them. Free memory and the 8080 stack follow, the stack growing down from MEMTOP."),
]
MEMORY_POINTERS = [
    # area, name, kind, address, size, byte order, fixed value, points to, variable kind, notes
    ("PROGRAM", "TXTTAB", "START", 0x01C8, 2, "LITTLE", None, "First byte of the first program line.", None,
     "Set at cold start (117FH on the tape). Working name, as for all the pointers below."),
    ("PROGRAM", "VARTAB", "END", 0x01CA, 2, "LITTLE", None,
     "First byte after the end link of the program (= start of the simple variables).", None, None),
    ("PROGRAM", "CURLIN", "CURRENT", 0x01C4, 2, "LITTLE", None, "Line number (not an address) of the current line; 0 in direct mode.",
     None, None),
    ("PROGRAM", "LINPTR", "OTHER", 0x01C0, 2, "LITTLE", None,
     "Address of the line found by the line search; also the address of the variable just assigned by LET (read by FOR).",
     None, None),
    ("PROGRAM", "TXTPTR_SAVE", "OTHER", 0x01C2, 2, "LITTLE", None, "Text pointer saved during the evaluation of an expression.",
     None, None),
    ("PROGRAM", "DATPTR", "OTHER", 0x01D0, 2, "LITTLE", None, "Position of the next DATA item; RESTORE sets it to TXTTAB-1.",
     None, None),
    ("VARIABLES", "VARTAB", "START", 0x01CA, 2, "LITTLE", None, "First simple variable.", "NUMERIC", None),
    ("VARIABLES", "ARYTAB", "START", 0x01CC, 2, "LITTLE", None, "First array (= end of the simple variables).", "NUMERIC_ARRAY",
     None),
    ("VARIABLES", "STREND", "END", 0x01CE, 2, "LITTLE", None, "First byte after the arrays, where the six-byte sentinel is.", None,
     "Out of memory (OC) when it would exceed the stack pointer minus 12 (routine at 0990H)."),
    ("OTHER", "MEMTOP", "LIMIT", 0x01C6, 2, "LITTLE", None,
     "Top of memory: initial stack pointer, reloaded by CLEAR, RUN and after every error.", None,
     "Set at cold start from the answer to MEMSIZ (number - 1); not a number: the word at 114AH, 1770H = top of a 6000-byte "
     "memory."),
]
PROGRAM_LAYOUT = [
    ("Link", 0, 2, "LITTLE", "Address of the next line; 0000H ends the program."),
    ("Line number", 2, 2, "LITTLE", "0 to 32759."),
    ("Line text", 4, None, None, "Crunched text: reserved words as tokens 80H + 2 * index, other characters (spaces included) as "
                                 "typed; text between quotes and after REM (up to a colon) is not crunched."),
    ("Terminator", None, 1, None, "$00."),
]

# ---------------------------------------------------------------------
# Features (catalogue feature_kind in data/base.sql): code, value, verified, notes
# ---------------------------------------------------------------------
FEATURES = [
    ("LINE_NUMBERS", "0-32759", False, "The parser of line numbers gives SN above 32759 (3275 * 10 + 9). Whether line 0 behaves "
                                       "like the others (CURLIN = 0 also means direct mode) is da verificare."),
    ("MULTIPLE_STATEMENTS", "Yes", False, None),
    ("STATEMENT_SEPARATOR", ":", False, "CHRGET (RST 2) treats `:` like the end of the line."),
    ("LET", "Optional", False, "A statement that does not start with a token is an assignment."),
    ("TRUE_VALUE", "None", False, "Relational operators exist only in IF: a comparison has no value of its own."),
    ("FALSE_VALUE", "None", False, "Relational operators exist only in IF."),
    ("INTEGER_CONVERSION", "Rounding down (floor)", False,
     "INT shifts the two's complement mantissa right: INT(-1.5) = -2. The same routine converts subscripts, TAB and the ON "
     "index."),
    ("FOR_RUNS_ONCE", "Yes", False, "FOR does not test the limit: the body always runs once."),
    ("FOR_VARIABLE_CHANGEABLE", "Yes", False, "The frame keeps the address of the variable; NEXT adds the step to its current value."),
    ("MODAL_KEYBOARD", "No", False, None),
    ("TAB_ZONE_WIDTH", "14 columns", False, "Comma in PRINT; the terminal line is broken at column 70."),
    ("VARIABLE_TAB_STOPS", "No", False, None),
    ("ARRAY_BASE", "0", False, "DIM A(n) creates A(0) to A(n)."),
    ("STRING_STORAGE", "None", False, "No string variables: strings exist only as literals in PRINT."),
    ("FOR_STEP", "Yes", False, "Also negative. STEP 0: the loop ends only when the variable equals the limit."),
    ("NEXT_VARIABLE", "Optional", False, "NEXT without a variable closes the innermost loop."),
    ("FOR_LIMIT_EVALUATED", "Once, at FOR", False, "Limit and step are stored as values in the frame."),
    ("FOR_VALUE_AFTER_LOOP", "First value past the limit", False,
     "The step is added and stored before the comparison: FOR I=1 TO 10 leaves I = 11."),
    ("FOR_NESTING_CHECK", "Yes", False,
     "NEXT looks only at the frame on top of the stack: NF if it is not a FOR frame, FN if its variable is not the one "
     "named; inner loops are not closed."),
    ("FOR_REENTRY", "Opens a nested loop", False,
     "FOR does not look for an open loop on the same variable: it always pushes a new frame."),
    ("GOSUB_NESTING", "Yes", False, "Only memory limits the depth."),
    ("GOSUB_RECURSION", "Yes", False, "No check."),
]

# ---------------------------------------------------------------------
# Control structures (table control_structure, memory map [3] section 6)
# kind, storage, location, frame size, depth limit, max depth, overflow, underflow, description, fields
# ---------------------------------------------------------------------
STACK_LOC = "The 8080 stack, shared with the interpreter, between the sentinel at STREND and MEMTOP."
FP_ORDER = ("4-byte number pushed as two words: in memory mantissa middle, mantissa low, exponent, mantissa high "
            "(neither big nor little endian).")
CONTROL_STRUCTURES = [
    ("FOR", "MACHINE_STACK", STACK_LOC, 18, "MEMORY", None, "OC", "NF",
     "FOR assigns the start value (through LET), evaluates limit and step once and pushes an 18-byte frame marked by the "
     "FOR token 82H, then goes on with the next statement: there is no test before the first pass. NEXT checks the frame "
     "on top of the stack (NF if it is not a FOR frame, FN if the variable named is another), adds the step, stores the "
     "variable, compares with the limit taking the sign of the step, and either goes back to the end of the FOR statement "
     "or removes the frame. FOR does not search the stack for an open loop on the same variable. Overflow is noticed by "
     "the sentinel check before the next statement (OC). Errors, RUN, CLEAR and entering a line reset the stack to "
     "MEMTOP. A GOTO out of a loop leaves its frame on the stack.",
     [("Unused", 0, 1, None, "Low byte of the word that holds the marker."),
      ("Marker", 1, 1, None, "82H, the FOR token."),
      ("Variable address", 2, 2, "LITTLE", "Address of the value of the loop variable."),
      ("Flags", 4, 1, None, "Not used (pushed with PUSH PSW)."),
      ("Step sign", 5, 1, None, "01H positive, FFH negative, 00H zero."),
      ("Step", 6, 4, None, "Value of STEP (1 if omitted). " + FP_ORDER),
      ("Limit", 10, 4, None, "Value after TO. " + FP_ORDER),
      ("Line number", 14, 2, "LITTLE", "Line of the FOR statement (restored into CURLIN by NEXT)."),
      ("Text pointer", 16, 2, "LITTLE", "End of the FOR statement (its 00H or `:`), where the next pass starts.")]),
    ("GOSUB", "MACHINE_STACK", STACK_LOC, 6, "MEMORY", None, "OC", "RG",
     "GOSUB pushes a 6-byte frame marked by the GOSUB token 98H and jumps to the line. RETURN checks the frame on top of "
     "the stack (RG if it is not a GOSUB frame, for example an open FOR inside the subroutine), restores the line number "
     "and continues after the GOSUB statement. Only memory limits the depth; recursion is allowed.",
     [("Unused", 0, 1, None, "Low byte of the word that holds the marker."),
      ("Marker", 1, 1, None, "98H, the GOSUB token."),
      ("Line number", 2, 2, "LITTLE", "Line of the GOSUB statement."),
      ("Text pointer", 4, 2, "LITTLE", "Position after the GOSUB token; RETURN skips the rest of the statement from there.")]),
]

# ---------------------------------------------------------------------
# Errors: code (as printed), number (register E), description
# ---------------------------------------------------------------------
ERRORS = [
    ("SN", 1, "Syntax: a syntax check (RST 1) fails, a statement starts with a token that is not a statement, a name "
              "does not start with a letter, a line number is above 32759, IF without a relational operator, or "
              "something follows CLEAR or SCRATCH."),
    ("RG", 2, "RETURN when the frame on top of the stack is not a GOSUB frame."),
    ("OD", 3, "READ after the last DATA item."),
    ("FC", 4, "USR when its vector at 004BH has not been patched; SIN, COS or ATN removed at cold start; LOG of a number "
              "<= 0; a negative number raised to a non-integer power."),
    ("OV", 5, "Floating-point overflow (multiplication, division, EXP and the power). This error also runs CLEAR."),
    ("OC", 6, "Out of memory: no room for a line, a variable or an array (STREND above the stack pointer minus 12), or "
              "the stack has overwritten the sentinel at STREND (checked before every statement)."),
    ("US", 7, "GOTO, GOSUB, ON...GOTO, IF...THEN or RUN to a line that does not exist."),
    ("BS", 8, "Array subscript below 0 or above the last element."),
    ("FN", 9, "NEXT names a variable that is not the one of the FOR frame on top of the stack."),
    ("DD", 10, "DIM of an array that already exists (also one created without DIM)."),
    ("/0", 11, "Division by zero."),
    ("NF", 12, "NEXT when the frame on top of the stack is not a FOR frame."),
    ("NP", 13, "RUN without a line number when there is no program."),
]

EXPR_CAUSE = {
    "SN": "The expression is malformed (missing operand, parenthesis or operator).",
    "OV": "A calculation in the expression overflows.",
    "/0": "A division by zero in the expression.",
    "FC": "A function in the expression gives FC (LOG, USR, removed SIN/COS/ATN, power of a negative number).",
    "BS": "An array element in the expression has a subscript out of range.",
    "OC": "A variable or array met for the first time is created and there is no room for it.",
}
ERROR_RULES = [("PARAMETER_KIND", "NUM_EXPR", code, cause, False) for code, cause in EXPR_CAUSE.items()] + [
    ("PARAMETER_KIND", "ARRAY_ELEMENT", "BS", "Subscript below 0 or above the last element.", False),
    ("PARAMETER_KIND", "ARRAY_ELEMENT", "OC", "The array is created (11 elements) the first time and there is no room.", False),
    ("PARAMETER_KIND", "NUM_VAR", "OC", "A new variable is created and there is no room for it.", False),
    ("PARAMETER_KIND", "NUM_VAR", "SN", "The name does not start with a letter.", False),
    ("PARAMETER_KIND", "LINE_NUMBER", "SN", "The number is above 32759.", False),
    ("OPERATOR_CLASS", "ARITHMETIC", "OV", "The result overflows.", False),
]


def EE(code, cause=None, verified=False, form=None, par=None, remove=False):
    return dict(code=code, cause=cause, verified=verified, form=form, par=par, remove=remove)


ENTRY_ERRORS = {
    "RUN": [EE("NP", "No line number and no program in memory.", form=1),
            EE("US", "The line given does not exist.", form=2)],
    "LIST": [EE("SN", "The argument is not a line number.")],
    "CLEAR": [EE("SN", "Anything after the keyword.")],
    "SCRATCH": [EE("SN", "Anything after the keyword.")],
    "GOTO": [EE("US", "The line does not exist.")],
    "GOSUB": [EE("US", "The line does not exist."),
              EE("OC", "The stack has grown over the sentinel at STREND (reported before the next statement).")],
    "RETURN": [EE("RG", "The frame on top of the stack is not a GOSUB frame.")],
    "IF": [EE("SN", "No relational operator between the two expressions."),
           EE("US", "THEN is followed by a line that does not exist.")],
    "ON": [EE("US", "The selected line does not exist.")],
    "FOR": [EE("OC", "The stack has grown over the sentinel at STREND (reported before the next statement).")],
    "NEXT": [EE("NF", "The frame on top of the stack is not a FOR frame."),
             EE("FN", "The variable named is not the one of the FOR frame on top of the stack.")],
    "READ": [EE("OD", "No more DATA items.")],
    "DIM": [EE("DD", "The array already exists."),
            EE("OC", "No room for the array.")],
    "LET": [EE("OC", "No room for a new variable.")],
    "INPUT": [EE("OC", "No room for a new variable.")],
    "LOG": [EE("FC", "The argument is 0 or negative.")],
    "EXP": [EE("OV", "The result is too large.")],
    "USR": [EE("FC", "Always, unless the program has patched the jump at 004BH (by default it jumps to the FC error).")],
    "SIN": [EE("FC", "SIN was removed at cold start (answer other than Y or A to WANT SIN-COS-ATN?).")],
    "COS": [EE("FC", "COS was removed at cold start (answer other than Y or A to WANT SIN-COS-ATN?).")],
    "ATN": [EE("FC", "ATN was removed at cold start (answer other than Y to WANT SIN-COS-ATN?).")],
    "/": [EE("/0", "The divisor is 0."), EE("OV", "The quotient is too large.")],
    "*": [EE("OV", "The product is too large.")],
    "^": [EE("FC", "Negative base with a non-integer exponent (the power is computed as EXP(y*LOG(x)))."),
          EE("OV", "The result is too large.")],
}

# ---------------------------------------------------------------------
# Keywords: the ROM table at 0060H, in order; token = 80H + 2 * index
# ---------------------------------------------------------------------
KEYWORD_TEXTS = ["END", "FOR", "NEXT", "DATA", "INPUT", "DIM", "READ", "LET", "GOTO", "RUN", "IF", "RESTORE", "GOSUB",
                 "RETURN", "ON", "REM", "STOP", "PRINT", "LIST", "CLEAR", "SCRATCH", "TAB(", "TO", "THEN", "STEP",
                 "<", "=", ">", "+", "-", "*", "/", "^",
                 "SGN", "INT", "ABS", "LOG", "EXP", "RND", "USR", "COS", "SIN", "ATN"]
KEYWORD_NOTES = {
    "TAB(": "The parenthesis is part of the reserved word.",
    "<": "Relational: only in IF; combined with = and > in any order (bit mask table at 004EH: 01, 02, 04).",
    "=": "Relational in IF (bit 02H); also the assignment sign in LET and FOR.",
    ">": "Relational: only in IF; combined with < and = in any order.",
    "+": "Also crunched in numbers: the sign of an exponent is stored as this token.",
    "-": "Also crunched in numbers: the sign of an exponent is stored as this token.",
}
KEYWORD_TABLE_NOTE = ("ROM table at 0060H, last character of each word with bit 7 set, end byte 00H. Token = 80H + 2 * position "
                      "in the table (checked on the syntax checks: '=' B4H, TO ACH, STEP B0H, THEN AEH, GOTO 90H). The "
                      "statement tokens 80H-A8H index the dispatch table at 00FFH, the function tokens C2H-D4H the one at 00EBH.")
KEYWORDS = [(t, "%02X" % (0x80 + 2 * i), KEYWORD_NOTES.get(t)) for i, t in enumerate(KEYWORD_TEXTS)]


# ---------------------------------------------------------------------
# Syntax trees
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


def function(name, arg="x"):
    """NAME(x): one argument in parentheses (routine at 0855H)."""
    return S(K(name), L("(", att=True), P(arg, att=True), L(")", att=True))


def binary(op):
    return S(P("a"), K(op), P("b"))


def E(name, cat, descr, forms, notes=None, usage=None):
    return dict(name=name, cat=cat, descr=descr, forms=forms, notes=notes, usage=usage)


def F(tree, par=None, actions=(), title=None, ret=None, descr=None, prec=None, op=None, assoc=None):
    return dict(tree=tree, par=par or {}, actions=list(actions), title=title, ret=ret, descr=descr,
                prec=prec, op=op, assoc=assoc)


LINE = dict(descr="Line number written in digits.", missing_line="ERROR")
VAR = C(P("variable", "NUM_VAR"), P("variable", "ARRAY_ELEMENT"))
LEFT = "LEFT"
FLOAT = ("FLOAT32", None, None)
STOPS_NOTE = ("It ends with a jump to READY, so in a program it also stops the run.")

ENTRIES = [
    # ------------------------------------------------------------ program
    E("RUN", "STATEMENT", "Clears the variables and runs the program, from the start or from a given line.", [
        F(S(K("RUN")), actions=[("PROG_RUN", "FULL", "Also clears variables, arrays, DATA pointer and stack")],
          title="From the start"),
        F(S(K("RUN"), P("n", "LINE_NUMBER")), {"n": LINE}, [("PROG_RUN", "FULL", None)], title="From a line")]),
    E("LIST", "STATEMENT", "Lists the program to the end, from the start or from a given line.", [
        F(S(K("LIST"), O(P("n", "LINE_NUMBER"))),
          {"n": dict(descr="First line to list; if it does not exist, the next one.", missing_line="NEXT_LINE")},
          [("PROG_LIST", "FULL", "No end line")])],
      notes="Tokens are printed as their reserved words, the other bytes as they are. " + STOPS_NOTE),
    E("SCRATCH", "STATEMENT", "Erases program and variables.", [
        F(S(K("SCRATCH")), actions=[("PROG_NEW", "FULL", None)])],
      notes="Writes an empty program at TXTTAB, then falls into CLEAR. " + STOPS_NOTE),
    E("CLEAR", "STATEMENT", "Clears variables and arrays, restores the DATA pointer and empties the stack.", [
        F(S(K("CLEAR")), actions=[("VAR_CLEAR", "FULL", None)])],
      notes=STOPS_NOTE),
    # ----------------------------------------------------------- statements
    E("LET", "STATEMENT", "Assigns the value of an expression to a variable or an array element.", [
        F(S(O(K("LET")), VAR, K("="), P("expression")),
          {"variable": dict(descr="Numeric variable or array element; created if new."),
           "expression": dict(descr="Numeric expression.")},
          [("VAR_LET", "FULL", "LET can be omitted")])]),
    E("PRINT", "STATEMENT", "Prints numbers, quoted strings and spaces on the terminal.", [
        F(S(K("PRINT"), R(C(P("item"), P("text", "STR_LITERAL"),
                            S(K("TAB("), P("column", att=True), L(")", att=True)), L(","), L(";")), min=0, att=True)),
          {"item": dict(descr="Numeric expression, printed with a space before and after; a minus sign if negative."),
           "text": dict(descr="Characters between quotes, printed as they are."),
           "column": dict(descr="Column to move to (rounded down); nothing happens if the head is already past it.",
                          conversion="TRUNCATE")},
          [("IO_PRINT", "FULL", None), ("IO_POSITION", "FULL", "TAB( and zones of 14 columns"),
           ("IO_FORMAT", "PARTIAL", "Fixed: 6 digits, E format outside 0.1-999999")],
          descr="`,` moves to the next zone of 14 columns, `;` joins the items; items can also follow each other "
                "with no separator. A `,` or `;` at the end suppresses the new line.")],
      notes="Numbers: 6 significant digits, no leading zero (`.5`), trailing zeros removed; outside 0.1 to 999999 the E "
            "format is used (`1E6`, `1E-5`: no plus sign) [1] (routine at 0E79H). The terminal line is broken at "
            "column 70."),
    E("INPUT", "STATEMENT", "Reads numbers typed at the terminal into variables.", [
        F(S(K("INPUT"), R(VAR, sep=",", att=True)),
          {"variable": dict(descr="Numeric variable or array element.")},
          [("IO_INPUT", "PARTIAL", "No prompt text")])],
      notes="Prints `?` and a space, then reads a line; values are separated by commas. If the line has fewer values "
            "than the variables, another `?` asks for the rest. The input line holds at most 69 characters: the 70th "
            "cancels it. `_` deletes the last character, `@` cancels the line."),
    E("IF", "STATEMENT", "Compares two expressions; if the relation is true, goes to a line or executes a statement.", [
        F(S(K("IF"), P("a"), R(C(K("<"), K("="), K(">")), min=1, max=3, meaning="relation"), P("b"), K("THEN"),
            C(P("n", "LINE_NUMBER"), P("statement", "STATEMENT"))),
          {"a": dict(descr="First expression."), "b": dict(descr="Second expression."),
           "n": dict(descr="Line to go to when the relation is true.", missing_line="ERROR"),
           "statement": dict(descr="Statement executed when the relation is true; an assignment without LET is allowed.")},
          [("FLOW_IF", "FULL", "No ELSE")])],
      notes="The relation is any combination of `<`, `=` and `>` (each sets a bit: 1, 2, 4), so `<=`, `>=`, `<>`, `=<`, `=>` "
            "and `><` are all accepted. When the relation is false only the rest of the statement is skipped, up to the "
            "next `:` or the end of the line: the statements after a `:` are executed in both cases [1] (SKIPST at 0503H)."),
    E("GOTO", "STATEMENT", "Jumps to a line.", [
        F(S(K("GOTO"), P("n", "LINE_NUMBER")), {"n": LINE}, [("FLOW_GOTO", "FULL", "Line number only, no expression")])],
      notes="The search starts from the current line when the target is after it, otherwise from the start."),
    E("GOSUB", "STATEMENT", "Calls the subroutine at a line; RETURN comes back after the GOSUB.", [
        F(S(K("GOSUB"), P("n", "LINE_NUMBER")), {"n": LINE}, [("FLOW_GOSUB", "FULL", None)])]),
    E("RETURN", "STATEMENT", "Returns from the last GOSUB.", [
        F(S(K("RETURN")), actions=[("FLOW_RETURN", "FULL", None)])]),
    E("ON", "STATEMENT", "Goes to the n-th line of a list.", [
        F(S(K("ON"), P("index"), K("GOTO"), R(P("n", "LINE_NUMBER"), sep=",")),
          {"index": dict(descr="Position in the list, rounded down; outside the list execution goes on with the next "
                               "statement.", conversion="TRUNCATE"),
           "n": LINE},
          [("FLOW_ON_GOTO", "FULL", "Only GOTO")])],
      notes="ON accepts only GOTO: the syntax check after the index expects the GOTO token (90H)."),
    E("FOR", "STATEMENT", "Starts a loop: the variable goes from the start value to the limit by the step.", [
        F(S(K("FOR"), P("variable", "NUM_VAR"), K("="), P("start"), K("TO"), P("limit"), O(S(K("STEP"), P("step")))),
          {"variable": dict(descr="Simple numeric variable."), "start": dict(descr="Start value."),
           "limit": dict(descr="Evaluated once."), "step": dict(descr="Evaluated once; 1 if omitted; can be negative.")},
          [("FLOW_FOR", "FULL", None)])],
      notes="See the control structure FOR: 18-byte frame on the 8080 stack."),
    E("NEXT", "STATEMENT", "Adds the step to the loop variable and repeats the loop while the limit is not passed.", [
        F(S(K("NEXT"), O(P("variable", "NUM_VAR"))),
          {"variable": dict(descr="Must be the variable of the innermost loop; may be omitted.")},
          [("FLOW_NEXT", "FULL", "One variable only")])]),
    E("END", "STATEMENT", "Ends the program and returns to READY.", [
        F(S(K("END")), actions=[("FLOW_END", "FULL", None)])],
      notes="Same routine as STOP; no message."),
    E("STOP", "STATEMENT", "Stops the program and returns to READY.", [
        F(S(K("STOP")), actions=[("FLOW_STOP", "PARTIAL", "No message and no way to continue")])],
      notes="Same routine as END: the dispatch table points both to 0514H."),
    E("DIM", "STATEMENT", "Creates arrays with subscripts from 0 to n.", [
        F(S(K("DIM"), R(S(P("array", "ARRAY_NAME"), L("(", att=True), P("n", att=True), L(")", att=True)), sep=",")),
          {"array": dict(descr="Array name."), "n": dict(descr="Highest subscript, rounded down: n+1 elements.",
                                                          conversion="TRUNCATE")},
          [("VAR_DIM", "PARTIAL", "One dimension only")])]),
    E("READ", "STATEMENT", "Assigns the next DATA values to variables.", [
        F(S(K("READ"), R(VAR, sep=",", att=True)), {"variable": dict(descr="Numeric variable or array element.")},
          [("DATA_READ", "FULL", None)])]),
    E("DATA", "STATEMENT", "Holds values for READ; skipped when executed.", [
        F(S(K("DATA"), R(P("value", "NUM_LITERAL"), sep=",", att=True)),
          {"value": dict(descr="Number.")}, [("DATA_DEFINE", "FULL", "Numbers only")])],
      notes="Executed, it skips to the next `:` or the end of the line (same routine as REM)."),
    E("RESTORE", "STATEMENT", "Sets the DATA pointer back to the start of the program.", [
        F(S(K("RESTORE")), actions=[("DATA_RESTORE", "FULL", None)])]),
    E("REM", "STATEMENT", "Comment.", [
        F(S(K("REM"), O(P("text", "FREE_TEXT"))), {"text": dict(descr="Any text up to a colon.")},
          [("PROG_REM", "PARTIAL", "Ends at a colon")])],
      notes="The comment ends at the first `:`: what follows is crunched and executed (the cruncher copies the text after "
            "REM up to a colon, and REM, like DATA, skips to the next `:`) [1]."),
    # ----------------------------------------------------------- functions
    E("SGN", "FUNCTION", "Sign: -1, 0 or 1.", [
        F(function("SGN"), {}, [("MATH_SGN", "FULL", None)], ret=("FLOAT32", -1, 1))]),
    E("INT", "FUNCTION", "Largest integer not greater than x.", [
        F(function("INT"), {}, [("MATH_INT", "FULL", "Rounds down: INT(-1.5) = -2")], ret=FLOAT)]),
    E("ABS", "FUNCTION", "Absolute value.", [
        F(function("ABS"), {}, [("MATH_ABS", "FULL", None)], ret=FLOAT)]),
    E("LOG", "FUNCTION", "Natural logarithm.", [
        F(function("LOG"), {"x": dict(descr="Greater than 0.")}, [("MATH_LN", "FULL", None)], ret=FLOAT)]),
    E("EXP", "FUNCTION", "e to the power x.", [
        F(function("EXP"), {}, [("MATH_EXP", "FULL", None)], ret=FLOAT)]),
    E("RND", "FUNCTION", "Next pseudo-random number between 0 and 1.", [
        F(function("RND"), {"x": dict(descr="Evaluated but not used.")}, [("RND_VALUE", "FULL", None)],
          ret=("FLOAT32", 0, 1))],
      notes="seed = seed * 11879546 + 3.9276777E-8 (constants at 0DDAH and 0DDEH), then the bytes are rearranged, the "
            "exponent set to 0, the number normalised and made positive; the seed is kept at 0DE2H [1]. There is no way to "
            "set the seed from BASIC."),
    E("USR", "FUNCTION", "Calls a machine code routine through the jump at 004BH.", [
        F(function("USR"), {}, [("MEM_CALL", "PARTIAL", "Through a fixed jump that the user must patch")], ret=FLOAT)],
      notes="By default the jump at 004BH goes to the FC error. How the argument is passed and the result returned is da "
            "verificare."),
    E("COS", "FUNCTION", "Cosine of x (radians).", [
        F(function("COS"), {}, [("MATH_COS", "FULL", None)], ret=("FLOAT32", -1, 1))],
      notes="Can be removed at cold start to make room for the program (answer other than Y or A to WANT SIN-COS-ATN?)."),
    E("SIN", "FUNCTION", "Sine of x (radians).", [
        F(function("SIN"), {}, [("MATH_SIN", "FULL", None)], ret=("FLOAT32", -1, 1))],
      notes="Can be removed at cold start (answer other than Y or A to WANT SIN-COS-ATN?)."),
    E("ATN", "FUNCTION", "Arctangent of x, in radians.", [
        F(function("ATN"), {}, [("MATH_ATN", "FULL", None)], ret=FLOAT)],
      notes="Can be removed at cold start (answer other than Y to WANT SIN-COS-ATN?)."),
    # ----------------------------------------------------------- operators
    E("^", "OPERATOR", "Power.", [
        F(binary("^"), {}, [("OP_POWER", "FULL", None)], assoc=LEFT, prec=3, op="ARITHMETIC", ret=FLOAT)],
      notes="Equal precedences are evaluated from left to right: 2^3^2 = 64. A unary minus applies to the operand before "
            "the power: -2^2 = 4. 0 to any power gives 0."),
    E("-", "OPERATOR", "Change of sign and subtraction.", [
        F(S(K("-"), P("a", att=True)), {}, [("OP_NEG", "FULL", None)], prec=4, op="ARITHMETIC", title="Change of sign",
          ret=FLOAT),
        F(binary("-"), {}, [("OP_SUB", "FULL", None)], assoc=LEFT, prec=1, op="ARITHMETIC", title="Subtraction", ret=FLOAT)],
      notes="The change of sign applies to the operand that follows, before any binary operator."),
    E("+", "OPERATOR", "Unary plus and addition.", [
        F(S(K("+"), P("a", att=True)), {}, [("OP_POS", "FULL", None)], prec=4, op="ARITHMETIC", title="Unary plus",
          ret=FLOAT),
        F(binary("+"), {}, [("OP_ADD", "FULL", None)], assoc=LEFT, prec=1, op="ARITHMETIC", title="Addition", ret=FLOAT)]),
    E("*", "OPERATOR", "Multiplication.", [
        F(binary("*"), {}, [("OP_MUL", "FULL", None)], assoc=LEFT, prec=2, op="ARITHMETIC", ret=FLOAT)]),
    E("/", "OPERATOR", "Division.", [
        F(binary("/"), {}, [("OP_DIV", "FULL", None)], assoc=LEFT, prec=2, op="ARITHMETIC", ret=FLOAT)]),
    E("( )", "OPERATOR", "Parentheses: the expression inside is evaluated first.", [
        F(S(L("("), P("e", att=True), L(")", att=True)), {"e": dict(descr="Numeric expression.")},
          [("OP_GROUP", "FULL", None)], op="GROUPING")]),
]
for _op, _actions, _name in (("<", ["OP_LT", "OP_LE", "OP_NE"], "Less than"), ("=", ["OP_EQ", "OP_LE", "OP_GE"], "Equal"),
                             (">", ["OP_GT", "OP_GE", "OP_NE"], "Greater than")):
    ENTRIES.append(E(_op, "OPERATOR", f"{_name}: relational sign, only in IF.", [
        F(binary(_op), {},
          [(a, "FULL" if k == 0 else "PARTIAL", None if k == 0 else "Combined with another sign") for k, a in enumerate(_actions)],
          op="RELATIONAL", title="In IF")],
        notes="The three signs can be combined in any order, each one adding a case (bit mask 01 <, 02 =, 04 >). A "
              "comparison has no value outside IF."))

OPEN_QUESTIONS = [
    "Test on an emulator (with the 88-SIO rev 1 or 2SIO patched tape): line 0, INPUT with too many values, the exact "
    "limits of the E format, RND distribution, USR argument passing.",
    "No manual of version 1.0 has been found: the 1975 manual in data/sources/altair describes later versions.",
]
REFERENCES = [("FOR", "NEXT", "OPENS_BLOCK"), ("GOSUB", "RETURN", "OPENS_BLOCK"), ("READ", "DATA", "SEE_ALSO"),
              ("RESTORE", "DATA", "SEE_ALSO"), ("END", "STOP", "SEE_ALSO"), ("SCRATCH", "CLEAR", "SEE_ALSO"),
              ("LOG", "EXP", "SEE_ALSO"), ("SIN", "COS", "SEE_ALSO")]

LAYER_TABLES = [
    ("CHARACTER_CODES", "COMPLETE", "Codes 0-127: what BASIC 1.0 does with each one [1] and what the Teletype ASR-33, its "
                                    "console, does with it (ASR-33 facts copied from data/dartmouth.py). The screen code of "
                                    "a printable character is its ASCII code, the position on the typewheel: the glyphs "
                                    "are an open question (Tassonomia decision of 2026-11-28)."),
    ("KEYBOARD_CODES", "COMPLETE", "The keyboard of the Teletype ASR-33 (non-parity), the console of the Altair 8800 "
                                   "(stated by the editor), copied from data/dartmouth.py. BASIC has no function to read "
                                   "a key: the codes reach the line editor of INPUT and of direct mode, which uses "
                                   "RETURN, SHIFT + O (back arrow, delete) and SHIFT + P (@, cancel the line)."),
    ("CONTROL_STRUCTURES", "PARTIAL", "FOR and GOSUB (the only control structures of 1.0), read from the disassembly; not "
                                      "tested on an emulator and not checked against a manual."),
    ("ERRORS", "COMPLETE", "Printed as `?` + code + ` ERROR IN ` + line number after a new line, e.g. `?SN ERROR IN 10` "
                           "(table at 013EH, routine at 01E5H). In direct mode the line number is that of CURLIN, 0 "
                           "(INFERRED). Every code is raised somewhere in the code; the descriptions come from the "
                           "conditions, not from a manual."),
    ("OPERATOR_PRECEDENCE", "COMPLETE", "Binary operators from the table at 004EH: + and - 79H, * and / 7AH, ^ 7FH; equal "
                                        "precedences from left to right; the unary minus applies to its operand first. "
                                        "Relational signs only in IF."),
    ("VARIABLE_LAYOUT", "COMPLETE", "Read from the disassembly (routine at 0882H)."),
    ("PROGRAM_LAYOUT", "COMPLETE", "Read from the disassembly (line entry at 0222H, relinking at 0283H)."),
    ("MUSICAL_NOTES", "NOT_APPLICABLE", "No sound statements."),
]
MACHINE_TABLES = [
    ("GLYPHS", "NOT_APPLICABLE", "No video output of its own: BASIC writes to a serial terminal chosen by the user "
                                 "(decision of Tassonomia, 2026-11-28)."),
    ("SCREEN_CODES", "NOT_APPLICABLE", "No video memory."),
    ("COLORS", "NOT_APPLICABLE", "No video output of its own."),
    ("FIRMWARE_COMMANDS", "NOT_APPLICABLE", "No monitor: the boot loader is entered from the front panel (readme [2])."),
]


# ---------------------------------------------------------------------
# The console: a Teletype ASR-33 (stated by the editor, 2026-11-29)
# Character codes = what BASIC 1.0 does with each code [1] plus what the ASR-33 does with it; keyboard = the
# ASR-33 keyboard. The ASR-33 facts are copied from data/dartmouth.py (TTY_CONTROL, TTY_IGNORED, tty_key_rows,
# sources [4] and [5] there: Wikipedia and the Teletype keyboard manual; TTY_CONTROL partly from the editor).
# Glyphs are left open (Tassonomia decision of 2026-11-28 under review): screen_code of a printable row is
# the ASCII code itself, the position on the typewheel.
# ---------------------------------------------------------------------
TTY_CONTROL = {
    4: ("EOT", "Acts only through the optional function contacts", "Ignored by a standard ASR-33; machines with the "
       "optional function contacts behind the printer can drive an external relay with it."),
    5: ("ENQ (WRU)", "Starts the answerback drum", "CTRL + E, \"Who Are You\": the answerback drum, if fitted, sends "
       "up to 20 coded characters; on some machines it also stops the tape reader."),
    7: ("BEL", "Rings the bell", "CTRL + G."),
    10: ("LF", "Line feed", "LINE FEED (CTRL + J): moves the paper up one line, the carriage stays where it is."),
    13: ("CR", "Carriage return", "RETURN (CTRL + M): moves the carriage back to column 1 without moving the paper."),
    17: ("DC1 (X-ON)", "Starts the tape reader", "CTRL + Q, TAPE ON."),
    18: ("DC2", "Starts the tape punch", "TAPE PUNCH ON: the punch perforates what is printed."),
    19: ("DC3 (X-OFF)", "Stops the tape reader", "CTRL + S, TAPE OFF."),
    20: ("DC4", "Stops the tape punch", "TAPE PUNCH OFF."),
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
# What BASIC 1.0 does on input (INCHR 03F1H, INLIN 0386H) and output (OUTCHR 03D4H) [1].
BASIC_IN = ("BASIC: the console routine masks bit 7 and echoes every character it receives; the line editor ignores the "
            "codes 00H-0FH (they are echoed but not stored).")
BASIC_STORED = "BASIC: stored in the input line like a printable character (only 00H-0FH are ignored)."


def character_code_rows(layer_id, base_id):
    for code in range(128):
        r = dict(id=base_id + code, layer_id=layer_id, code=code, evidence=EVIDENCE)
        notes = []
        if 32 <= code <= 95:
            r.update(kind="PRINTABLE", screen_code=code)
            if code == 94:
                notes.append("Printed as an up arrow by the ASR-33: it is the power operator ^ of BASIC.")
            elif code == 95:
                r.update(kind="CONTROL", screen_code=None, action="Deletes the last character typed",
                         name="Back arrow")
                notes.append("BASIC: in the line editor it deletes the last character of the input line (it is echoed, "
                             "so the ASR-33 prints a back arrow). It cannot be stored in a line.")
            elif code == 64:
                r.update(kind="CONTROL", screen_code=None, action="Cancels the line being typed")
                notes.append("BASIC: in the line editor `@` discards the line typed so far and starts a new line; it "
                             "cannot be stored in a line.")
            elif code == 34:
                notes.append("BASIC: delimits a string; the text inside is not crunched.")
            elif code == 58:
                notes.append("BASIC: separates statements; it also ends a REM.")
        elif code == 13:
            r.update(kind="CONTROL", action="Ends the input line", name="CR")
            notes.append("BASIC: ends the input line (BASIC answers with a line feed). On output every new line is CR "
                         "followed by LF, and the column counter is reset.")
        elif code == 10:
            name, action, n = TTY_CONTROL[code]
            r.update(kind="CONTROL", action=action, name=name)
            notes.append(n + " BASIC: sent after every CR; ignored on input (below 10H).")
        elif code in TTY_CONTROL:
            name, action, n = TTY_CONTROL[code]
            r.update(kind="CONTROL", action=action, name=name)
            notes.append(n + " " + (BASIC_IN if code < 16 else BASIC_STORED))
        elif 96 <= code <= 126:
            r.update(kind="UNUSED")
            notes.append("Not on the ASR-33: no lower case, no ` { | } ~ [4]. " + BASIC_STORED +
                         " Not converted to upper case, so it is not recognised in keywords.")
        else:
            r.update(kind="UNUSED")
            notes.append(TTY_IGNORED.get(code, "Ignored by the ASR-33: no printing, no carriage movement.") + " " +
                         (BASIC_IN if code < 16 else BASIC_STORED))
        r["notes"] = " ".join(notes)
        yield r


TTYKB = "[Teletype 33 Keyboard, 574-121-100TC] "
KEY_READ = "INCHR (03F1H): the line editor of INPUT and of direct mode"
KEY_BASIC = {0x0D: "BASIC: ends the input line.", 0x5F: "BASIC: deletes the last character typed.",
             0x40: "BASIC: cancels the line being typed."}


def tty_key_rows(layer_id, machine_id):
    """The ASR-33 non-parity keyboard, as in data/dartmouth.py (SHIFT inverts bit $10, CTRL clears bit $40 and blocks
    the keys with bit $20; rows only for the combinations that send a code)."""
    rows = []

    def add(key, modifier, code, notes=None, is_modifier=0):
        extra = KEY_BASIC.get(code) if code is not None else None
        if code is not None and code < 16 and code != 0x0D and not is_modifier:
            extra = "BASIC: ignored by the line editor (code below 10H)."
        text = " ".join(x for x in (notes, extra) if x)
        rows.append(dict(id=ID + 3000 + len(rows), layer_id=layer_id, machine_id=machine_id, key=key, modifier=modifier,
                         code=code, read_with=KEY_READ if code is not None else None, is_modifier=is_modifier,
                         notes=(TTYKB + text) if text else TTYKB.strip()))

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
    for ch, plain, shifted in ((":", 0x3A, 0x2A), ("-", 0x2D, 0x3D), (";", 0x3B, 0x2B), (",", 0x2C, 0x3C),
                               (".", 0x2E, 0x3E), ("/", 0x2F, 0x3F)):
        add(ch, None, plain)
        add(ch, "SHIFT", shifted)
    add("SPACE", None, 0x20, "SHIFT and CTRL are both locked out on this key.")
    add("RETURN", None, 0x0D, "Dedicated key: the same code as CTRL + M.")
    add("LINE FEED", None, 0x0A, "Dedicated key: the same code as CTRL + J.")
    add("ESC", None, 0x1B, "The ESC key (note 6); also SHIFT + CTRL + K.")
    add("ALT MODE", None, 0x7D, "Note 5: on non-parity keyboards the ALT MODE key generates this code, which is "
        "not ESC ($1B).")
    add("RUBOUT", None, 0x7F, "Printed DELETE on the keyboard of figure 12. Blocked by CTRL. In BASIC 1.0 it does not "
        "delete: the key to delete is SHIFT + O (back arrow).")
    add("REPT", None, None, "Repeats the character being sent while it is held; no code of its own (5.16).")
    add("BREAK", None, None, "Opens the line (a long space), no code (5.15).")
    add("HERE IS", None, None, "Starts the local answerback of the typing unit; no code is sent by the keyboard (5.17).")
    add("SHIFT", None, None, "Two keys: inverts code element 5.", is_modifier=1)
    add("CTRL", None, None, "Clears code element 7 and blocks the keys with element 6 set.", is_modifier=1)
    return rows


# ---------------------------------------------------------------------
# SQL generation
# ---------------------------------------------------------------------
def q(v):
    if v is None:
        return "NULL"
    if isinstance(v, bool):
        return "1" if v else "0"
    if isinstance(v, float):
        return repr(v)
    if isinstance(v, int):
        return str(v)
    return "'" + str(v).replace("'", "''") + "'"


def row(table, values):
    return f"INSERT INTO {table} ({', '.join(values)}) VALUES ({', '.join(q(v) for v in values.values())});"


def generate():
    out = ["-- " + "=" * 69,
           "--  BASIC 2 BASIC - Altair BASIC 1.0 (MITS / Micro-Soft, Intel 8080)",
           "--  GENERATED FILE from data/altair.py: edit that file and regenerate.",
           "-- " + "=" * 69, "", "PRAGMA foreign_keys = ON;", "BEGIN;", ""]
    w = out.append
    lid = LAYER["id"]

    w(row("machine", MACHINE))
    w(row("dialect", DIALECT))
    w(row("layer", LAYER))
    w(row("dialect_layer", dict(dialect_id=DIALECT["id"], layer_id=lid, position=1)))
    w(row("machine_dialect", dict(machine_id=MACHINE["id"], dialect_id=DIALECT["id"], medium=MEDIUM[0], is_default=1,
                                  notes=MEDIUM[1])))
    for s in SOURCES:
        w(row("source", dict(zip(("id", "title", "author", "publisher", "year", "kind", "url", "notes"), s))))
    w("")
    for cc in character_code_rows(lid, ID + 1000):
        w(row("character_code", cc))
    for kc in tty_key_rows(lid, MACHINE["id"]):
        w(row("key_code", kc))
    w("")

    type_id = {}
    for tid, code, name, suffix, cls, mn, mx, prec, nbytes, notes in DATA_TYPES:
        type_id[code] = tid
        w(row("data_type", dict(id=tid, layer_id=lid, code=code, name=name, suffix=suffix, type_class_id=TYPE_CLASS[cls],
                                minimum=mn, maximum=mx, precision=prec, bytes=nbytes, notes=notes)))
    vkind_id = {}
    for vid, code, name, dtype, dims, rule, pattern, maxlen, sig, examples, notes in VARIABLE_KINDS:
        vkind_id[code] = vid
        w(row("variable_kind", dict(id=vid, layer_id=lid, code=code, name=name, data_type_id=type_id[dtype],
                                    dimensions=dims, name_rule=rule, name_pattern=pattern, max_name_length=maxlen,
                                    significant_chars=sig, examples=examples, notes=notes)))
    for vcode, layouts in VARIABLE_LAYOUTS.items():
        for n, (lname, fields) in enumerate(layouts, start=1):
            for k, (name, offset, size, order, descr) in enumerate(fields, start=1):
                w(row("variable_layout_field", dict(variable_kind_id=vkind_id[vcode], layout=n, layout_name=lname,
                                                    position=k, name=name, offset=offset, size=size, byte_order=order,
                                                    description=descr, evidence=EVIDENCE)))
    pkind_id = {}
    for pid, code, name, nature, cls, vkind, notes in PARAMETER_KINDS:
        pkind_id[code] = pid
        w(row("parameter_kind", dict(id=pid, layer_id=lid, code=code, name=name, nature=nature,
                                     type_class_id=TYPE_CLASS[cls] if cls else None,
                                     variable_kind_id=vkind_id[vkind] if vkind else None, notes=notes)))
    w("")
    for area, prologue, epilogue, notes in MEMORY_AREAS:
        w(row("memory_area", dict(layer_id=lid, area=area, prologue=prologue, epilogue=epilogue, notes=notes,
                                  evidence=EVIDENCE)))
    for area, name, kind, addr, size, order, fixed, points, vkind, notes in MEMORY_POINTERS:
        w(row("memory_pointer", dict(layer_id=lid, area=area, name=name, kind=kind, address=addr, size=size,
                                     byte_order=order, fixed_value=fixed, points_to=points,
                                     variable_kind_id=vkind_id[vkind] if vkind else None, notes=notes, evidence=EVIDENCE)))
    for k, (name, offset, size, order, descr) in enumerate(PROGRAM_LAYOUT, start=1):
        w(row("program_layout_field", dict(layer_id=lid, position=k, name=name, offset=offset, size=size,
                                           byte_order=order, description=descr, evidence=EVIDENCE)))
    for kind, status, notes in LAYER_TABLES:
        w(f"INSERT INTO table_status (table_kind_id, layer_id, status, notes) "
          f"SELECT id, {lid}, {q(status)}, {q(notes)} FROM table_kind WHERE code = {q(kind)};")
    for kind, status, notes in MACHINE_TABLES:
        w(f"INSERT INTO table_status (table_kind_id, machine_id, status, notes) "
          f"SELECT id, {MACHINE['id']}, {q(status)}, {q(notes)} FROM table_kind WHERE code = {q(kind)};")
    w("")

    error_codes = {e[0] for e in ERRORS}
    for code, number, descr in ERRORS:
        w(row("error", dict(layer_id=lid, code=code, number=number, message=f"?{code} ERROR IN n", description=descr)))
    for selector, value, code, cause, verified in ERROR_RULES:
        assert code in error_codes, code
        w(row("error_rule", dict(layer_id=lid, selector=selector, selector_value=value, error_code=code, cause=cause,
                                 verified=verified)))
    for cid, (kcode, storage, loc, fsize, dlim, maxd, ovf, unf, descr, fields) in enumerate(CONTROL_STRUCTURES, start=ID + 1):
        assert ovf in error_codes and unf in error_codes
        w(f"INSERT INTO control_structure (id, layer_id, kind_id, storage, location, frame_size, depth_limit, max_depth, "
          f"overflow_error, underflow_error, description, evidence) "
          f"SELECT {cid}, {lid}, id, {q(storage)}, {q(loc)}, {q(fsize)}, {q(dlim)}, {q(maxd)}, {q(ovf)}, {q(unf)}, "
          f"{q(descr)}, {q(EVIDENCE)} FROM control_structure_kind WHERE code = {q(kcode)};")
        for k, (fname, off, size, order, fdescr) in enumerate(fields, start=1):
            w(row("control_structure_field", dict(control_structure_id=cid, position=k, name=fname, offset=off, size=size,
                                                  byte_order=order, description=fdescr, evidence=EVIDENCE)))
    for code, value, verified, notes in FEATURES:
        w(f"INSERT INTO feature (layer_id, feature_kind_id, value, verified, notes) "
          f"SELECT {lid}, id, {q(value)}, {q(verified)}, {q(notes)} FROM feature_kind WHERE code = {q(code)};")
    w("")

    keyword_id = {}
    for i, (text, tok, notes) in enumerate(KEYWORDS, start=1):
        keyword_id[text] = ID + i
        if i == 1:
            notes = KEYWORD_TABLE_NOTE
        w(row("keyword", dict(id=ID + i, layer_id=lid, text=text, notes=notes)))
        w(row("token", dict(keyword_id=ID + i, machine_id=MACHINE["id"], hex_value=tok)))
    w("")

    assert set(ENTRY_ERRORS) <= {e["name"] for e in ENTRIES}, set(ENTRY_ERRORS) - {e["name"] for e in ENTRIES}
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

    for e in ENTRIES:
        counter["entry"] += 1
        eid = entry_id[e["name"]] = counter["entry"]
        w(f"-- {e['name']}")
        w(row("entry", dict(id=eid, layer_id=lid, name=e["name"], category_id=CATEGORY[e["cat"]], description=e["descr"],
                            notes=e["notes"], usage_mode=e["usage"])))
        w(row("entry_source", dict(entry_id=eid, source_id=SRC_LST, page=None)))
        entry_par_ids = {}
        form_ids = {}
        for k, f in enumerate(e["forms"], start=1):
            counter["form"] += 1
            fid = form_ids[k] = counter["form"]
            ret = f["ret"]
            w(row("syntax_form", dict(
                id=fid, entry_id=eid, position=k, title=f["title"], description=f["descr"], original_syntax=None,
                source_id=SRC_LST, return_type_id=type_id[ret[0]] if ret else None,
                return_min=ret[1] if ret else None, return_max=ret[2] if ret else None,
                precedence=f["prec"], associativity=f["assoc"],
                operator_class_id=OPERATOR_CLASS[f["op"]] if f["op"] else None, evidence=EVIDENCE)))
            par_ids = {}
            for name in parameter_names(f["tree"], []):
                d = f["par"].get(name, {})
                counter["par"] += 1
                par_ids[name] = counter["par"]
                w(row("parameter", dict(id=counter["par"], form_id=fid, name=name, conversion=d.get("conversion", "NONE"),
                                        error_code=d.get("error"), missing_line=d.get("missing_line"),
                                        description=d.get("descr"), evidence=EVIDENCE if d else None)))
            node(f["tree"], fid, None, 1, par_ids)
            entry_par_ids.update({(k, name): pid for name, pid in par_ids.items()})
            for code, coverage, note in f["actions"]:
                w(f"INSERT INTO form_action (form_id, action_id, coverage, notes) "
                  f"SELECT {fid}, id, {q(coverage)}, {q(note)} FROM action WHERE code = {q(code)};")
        for k, x in enumerate(ENTRY_ERRORS.get(e["name"], []), start=1):
            assert x["code"] in error_codes, x["code"]
            targets = ([(x["form"], entry_par_ids[(x["form"], x["par"])])] if x["form"] and x["par"] else
                       [(x["form"], None)] if not x["par"] else
                       [(fk, pid) for (fk, name), pid in entry_par_ids.items() if name == x["par"]])
            assert targets, (e["name"], x)
            for fk, pid in targets:
                w(row("entry_error", dict(entry_id=eid, form_id=form_ids[fk] if fk else None, parameter_id=pid,
                                          error_code=x["code"], operation="REMOVE" if x["remove"] else "ADD",
                                          cause=x["cause"], verified=x["verified"], position=k)))
        w("")

    for k, text in enumerate(OPEN_QUESTIONS, start=1):
        w(row("open_question", dict(layer_id=lid, position=k, question=text)))
    for a, b, kind in REFERENCES:
        w(row("reference", dict(entry_id=entry_id[a], related_entry_id=entry_id[b], kind=kind)))
    w("")
    w("COMMIT;")
    return "\n".join(out) + "\n"


if __name__ == "__main__":
    target = os.path.join(os.path.dirname(os.path.abspath(__file__)), "altair.sql")
    with open(target, "w", encoding="utf-8") as f:
        f.write(generate())
    print(f"written {target}")
