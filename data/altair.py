"""BASIC 2 BASIC - data source for Altair BASIC (MITS / Micro-Soft, Intel 8080).

Generates data/altair.sql:   python data/altair.py

Layers (editor's decision, 2026-11-29: one family, version 1.0 as the base, the later
versions as layers with ADD/REPLACE/REMOVE):
    ALTAIR_BASIC_1_0_core      -> dialect ALTAIR_BASIC_1_0     (tape "BASIC Ver 1-0.tap")
    ALTAIR_BASIC_2_0_8K_layer  -> dialect ALTAIR_BASIC_2_0_8K  (core + layer; tape "8K BASIC Ver 2-0.tap")
The core (L1) is defined in the first half of the file, the 2.0 layer (L2) after the SQL generator.

Every fact of the core comes from the disassembly of the tape "BASIC Ver 1-0.tap" made in the chat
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
import re

import asr33     # shared Teletype terminal: codes and keyboard drawing (owner Dartmouth)

ID = 400000                       # offset of every explicit id of this dialect

# ---------------------------------------------------------------------
# References to the base data (data/base.sql)
# ---------------------------------------------------------------------
TYPE_CLASS = {"NUMERIC": 1, "INTEGER": 2, "REAL": 3, "STRING": 4, "ANY": 5, "BOOLEAN": 6}
CATEGORY = {"STATEMENT": 1, "FUNCTION": 3, "OPERATOR": 4, "SYSTEM_VARIABLE": 5, "RESERVED_VARIABLE": 6}
OPERATOR_CLASS = {"ARITHMETIC": 1, "BITWISE": 2, "CONDITIONAL": 3, "LOGICAL": 4, "INDIRECTION": 5,
                  "RELATIONAL": 6, "STRING": 7, "GROUPING": 8, "UNARY_ARITHMETIC": 9, "FUNCTION_CALL": 10}
EVIDENCE = "INFERRED"             # every row of this file: read from the disassembly [1]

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
    (SRC_TAPE, "Altair BASIC 1.0 paper tape image (BASIC Ver 1-0.tap) and readme (BASIC Ver 1-0.pdf)",
     "Micro-Soft (software); image and readme by the archive's curator (name not stated)",
     "deramp.com", 1975, "OTHER", None,
     "Memory dump of 4480 bytes loaded at 0000H, after 27 NUL bytes and the sync byte 6AH. The archive's curator patched "
     "it: cold-start jump restored, console I/O for the 88-SIO rev 1 (the original expects rev 0), [[ESC]] after {{BYTES FREE}} "
     "replaced by NUL (readme). A second patched copy for the 88-2SIO differs in 24 bytes, all for the serial board. "
     "Local copies in data/sources/altair/ (amateur source). Year: that of the software; the dates of the image file and of the readme are not stated (the PDF metadata says 2018) (da verificare)."),
    (SRC_MAP, "Altair BASIC 1.0 - memory layout (BASIC_Ver_1-0_memory_map.md)", "BASIC 2 BASIC, chat \"Altair BASIC\"",
     None, 2026, "OTHER", None,
     "Memory map, number format, error codes, stack frames and language features read from the disassembly [1]. "
     "Local copy: data/sources/altair/BASIC_Ver_1-0_memory_map.md."),
    (SRC_TTY33, "Teletype Model 33", None, "Wikipedia", None, "WEB", "https://en.wikipedia.org/wiki/Teletype_Model_33",
     "Typewheel of 64 characters; the keyboard sends 7-bit ASCII but only its upper-case subset: no lower case, no "
     "` { | } ~. Same source as in data/dartmouth.py. Consulted, no fact cites it: the ASR-33 rows of Altair are the shared module's (Dartmouth's block)."),
    (SRC_TTYKB, "33 Keyboard: general description and principles of operation (Section 574-121-100TC, issue 4, "
                "June 1974)", None, "Teletype Corporation", 1974, "MANUAL", None,
     "Local copy: data/sources/dartmouth/574-121-100TC - Keyboard Operation.pdf (read by the database chat for "
     "data/dartmouth.py; the ASR-33 rows here are copied from there)."),
]

# ---------------------------------------------------------------------
# Machine, dialect, layer
# ---------------------------------------------------------------------
MACHINE = dict(id=ID + 1, test_means="EMULATOR", code="ALTAIR_8800", name="MITS Altair 8800", manufacturer="MITS", year=None,
               cpu="Intel 8080", char_encoding="ASCII",
               video_kind="TELEPRINTER", video_graphics="TEXT_ONLY", video_provided="EXPANSION",
               notes="No video output of its own: input and output go through a Teletype ASR-33 (stated by the editor, "
                     "2026-11-29) on the 88-SIO serial board (88-2SIO in a patched copy of the tape). The tape is loaded "
                     "with a boot loader entered from the front panel (readme [2]). "
                     "Year of the machine not stated by the sources read (da verificare).")
# Hardware modules (schema: hardware_module, machine_hardware_module). Only the two serial boards for now: they change
# the console I/O, not the language, so there is no layer. Peripherals, memories, cassette and disk boards will come with
# the versions that use them. Descriptions come from the disassemblies (INFERRED).
MODULES = [
    dict(id=ID + 1, code="ALTAIR_88_SIO", name="MITS 88-SIO Serial Interface Board", kind="CARD", hardware_id=None,
         description="Serial interface board that connects the console terminal to the Altair 8800. Altair BASIC 1.0 "
                     "talks to it through one status port and one data port, and its ready flags are active low. 8K BASIC "
                     "2.0 reads the front-panel switches at start-up to choose between those flags and active-high "
                     "ones. The readme mentions two revisions of the board (rev 0 and rev 1); which setting matches "
                     "which revision is not stated by the code.",
         evidence="INFERRED",
         notes="Read from the disassemblies of 1.0 [3] and 8K 2.0 [8]. The 1.0 tape of the archive is patched for rev 1 "
               "by its curator [2]."),
    dict(id=ID + 2, code="ALTAIR_88_2SIO", name="MITS 88-2SIO Dual Serial Interface Board", kind="CARD", hardware_id=None,
         description="Dual serial interface board built around the 6850 ACIA. The variant of the Altair BASIC 1.0 tape "
                     "made for it uses the first port as the console, with active-high ready flags, and sets the "
                     "6850 up at cold start.",
         evidence="INFERRED",
         notes="Read from the memory map of 1.0 [3]. The 2SIO tape is a variant of the archive's curator, not a MITS "
               "version [2]; the readme of the 8K 2.0 tape says that version does not support the 88-2SIO [7]."),
]
MACHINE_MODULES = [
    dict(machine_id=MACHINE["id"], hardware_module_id=ID + 1, connection="BUS", port="S-100 bus", slot=None,
         connects_to_id=None, notes=None),
    dict(machine_id=MACHINE["id"], hardware_module_id=ID + 2, connection="BUS", port="S-100 bus", slot=None,
         connects_to_id=None, notes=None),
    # The console: the later version of the shared module Teletype ASR-33, with the ESC key (290002, data/asr33.py, owner
    # Dartmouth); its firmware holds the codes.
    dict(machine_id=MACHINE["id"], hardware_module_id=290002, connection="PORT", port="Teletype line", slot=None,
         connects_to_id=None, notes="Console of the Altair 8800 through a serial board."),
]

DIALECT = dict(id=ID + 1, code="ALTAIR_BASIC_1_0", name="Altair BASIC", version="1.0",
               description="The first BASIC of the MITS Altair 8800, 1975: numbers only (no strings), one-dimensional arrays "
                           "and ON...GOTO as the only computed jump.",
               author="Micro-Soft (Bill Gates, Paul Allen, Monte Davidoff)", year=1975,
               notes="The first BASIC for the Altair, announced in the April 1975 issue of \"Computer Notes\" (readme [2]); "
                     "start-up banner {{8080 BASIC VER 1.0}} [1]. Prompt {{READY}}, SCRATCH instead of NEW. Numbers only (no "
                     "string variables), own floating-point format (not MBF). Authors as in the taxonomy node Altair BASIC; "
                     "for 1.0 in particular they are not stated by the sources read.")
LAYER = dict(id=ID + 1, code="ALTAIR_BASIC_1_0_core", name="Altair BASIC 1.0", kind="CORE",
             year=1975, control_name_fallback="ASCII_ABBREVIATION",
             notes="The first BASIC of the Altair 8800: numbers only, ON...GOTO, one-dimensional arrays.")
# Parties of the layers (table layer_party; party codes of the table party, kept by Tassonomia). The persons of the 1.0 are not
# stated by the sources read, so the 1.0 layer has only the producer; the persons of the 2.0 are named in its copyright text [6].
LAYER_PARTIES = {
    ID + 1: [("O_MICROSOFT", "PRODUCER", 1, "Written as Micro-Soft at the time.")],
    ID + 2: [("O_MICROSOFT", "PRODUCER", 1, "Written as Micro-Soft at the time."),
             ("P_BILL_GATES", "DEVELOPER", 1, "Named in the copyright text of the 8K 2.0 [6]."),
             ("P_PAUL_ALLEN", "DEVELOPER", 2, "Named in the copyright text of the 8K 2.0 [6]."),
             ("P_MONTE_DAVIDOFF", "DEVELOPER", 3, "Named in the copyright text of the 8K 2.0 [6].")],
}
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
     "Only the first two characters count: names that start with the same two are the same variable [1] @ $0882. "
     "Keywords are crunched anywhere in the line, so a name cannot contain a reserved word. A variable is created "
     "(value 0) the first time it is met, also when it is only read."),
    (ID + 3, "LOOP_VAR", "Loop control variable", "FLOAT32", 0,
     "same names as the numeric variables", r"^[A-Z][A-Z0-9]*$", None, 2, "I, J1",
     "The control variable of FOR and NEXT: a simple numeric variable [1]."),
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

# Editing tables (docs/schema/editing.md): no editor, class NONE; rows read in the input routines [1][6].
EDITOR = dict(code="LINE_EDITOR", name="Line editor", editor_class="NONE", rows=[
    # part, operation, (key, modifier) or None, key_text, notes, page
    ("ENTRY", "DELETE_CHAR", ("O", "SHIFT"), None,
     "On an empty line it starts a new line. The same in 2.0 [6].", "INLIN 0386H"),
    ("ENTRY", "CANCEL_LINE", ("P", "SHIFT"), None, "It starts a new input line. The same in 2.0 [6].", "INLIN 0386H"),
    ("ENTRY", "END_LINE", ("RETURN", None), None, "The same in 2.0 [6].", "INLIN 0386H"),
    ("EDIT", "DELETE_LINE", None, "Line number alone + RETURN",
     "An unknown number is ignored, with no error. The same in 2.0 (MAIN) [6] @ $030B.", "MAIN 0222H"),
])
PARAMETER_KINDS = [
    # id, code, name, nature, type class, variable kind, notes
    (ID + 1, "LINE_NUMBER", "Line number", "LITERAL", "NUMERIC", None,
     "Digits only, not an expression. A larger number gives SN [1] @ $0540."),
    (ID + 2, "NUM_LITERAL", "Numeric literal", "LITERAL", "NUMERIC", None,
     "Digits with an optional point and an exponent E with an optional sign."),
    (ID + 3, "STR_LITERAL", "String literal", "LITERAL", "STRING", None, "Enclosed in quotes; only in PRINT."),
    (ID + 4, "NUM_EXPR", "Numeric expression", "EXPRESSION", "NUMERIC", None, None),
    (ID + 5, "NUM_VAR", "Numeric variable name", "VARIABLE", None, "NUMERIC", None),
    (ID + 6, "ARRAY_NAME", "Array name", "ARRAY_NAME", None, "NUMERIC_ARRAY", None),
    (ID + 7, "ARRAY_ELEMENT", "Array element", "ARRAY_ELEMENT", None, "NUMERIC_ARRAY", "E.g. A(3)."),
    (ID + 8, "FREE_TEXT", "Free text", "FREE_TEXT", None, None, None),
    (ID + 9, "STATEMENT", "Statement", "STATEMENT", None, None, None),
    (ID + 10, "LOOP_VAR", "Loop control variable name", "VARIABLE", None, "LOOP_VAR", None),
]

# ---------------------------------------------------------------------
# Program and variables in memory (memory map [3])
# ---------------------------------------------------------------------
MEMORY_AREAS = [
    ("PROGRAM", "$00 (the byte before TXTTAB)", "$00, $00 (a link of zero)",
     "The program starts where the interpreter ends, according to the answer to {{WANT SIN-COS-ATN?}} at cold start: "
     "117FH (`Y`), 1016H (`A`: ATN removed), 0FA0H (otherwise: SIN, COS and ATN removed) [3]."),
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
    ("LINE_NUMBERS", "0-32759", False, "BASIC 1.0. The parser of line numbers gives SN above 32759 (3275 * 10 + 9). Whether line 0 behaves "
                                       "like the others (CURLIN = 0 also means direct mode) is da verificare."),
    ("DEFAULT_NUMERIC_TYPE", "FLOATING_POINT", False, "FLOAT32 is the only numeric type and has no suffix."),
    ("TYPE_DECLARATION", "NONE", False,
     "No DEFINT, DEFSNG, DEFDBL or DEFSTR in the keyword table, so type_declaration has no rows. The same in 8K 2.0, where "
     "the type is fixed by the name alone (a trailing `$` gives a string); DEF there only defines FN functions."),
    ("MIXED_NUMERIC_MODES", "NOT_STATED", False,
     "The listing shows one numeric type (FLOAT32) and no integer or double type, but no source read states that there are no mixed numeric modes. "
     "The 1975 manual describes mixed modes only for Extended BASIC (integers, double precision), not for 4K or 8K [9] p. 76. "
     "In 8K 2.0 mixing a string and a number is a type mismatch (TM), which is not a numeric mode."),
    ("MULTIPLE_STATEMENTS", "YES", False, None),
    ("STATEMENT_SEPARATOR", "COLON", False, "CHRGET (RST 2) treats `:` like the end of the line."),
    ("LET", "OPTIONAL", False, "A statement that does not start with a token is an assignment."),
    ("TRUE_VALUE", "None", False, "Relational operators exist only in IF: a comparison has no value of its own."),
    ("FALSE_VALUE", "None", False, "Relational operators exist only in IF."),
    ("RELATIONAL_COMPOUND", "SEQUENCE", False,
     "`<`, `=` and `>` are three separate tokens. The IF routine (ST_IF, 0611H) reads consecutive relational tokens and ORs "
     "their bit masks (01H, 02H, 04H, table at 004EH), so `<=`, `>=` and `<>` are sequences of two tokens. Same loop in 8K "
     "2.0 (FRMEVL, 09A9H). Read from the disassembly [1], not tested."),
    ("RELATIONAL_REVERSED", "YES", False,
     "`=<`, `=>` and `><` give the same masks as the normal forms, because the order does not matter. Spaces between the "
     "characters are accepted: CHRGET (RST 2) skips blanks before each token is read. Also accepted: repeated characters "
     "(`<<` is `<`) and `<=>`, whose mask 7 makes the test always true. Same in 8K 2.0. Read from the disassembly [1], not "
     "tested."),
    ("INTEGER_CONVERSION", "FLOOR", False,
     "INT shifts the two's complement mantissa right: INT(-1.5) = -2. The same routine converts subscripts, TAB and the ON "
     "index."),
    ("FOR_RUNS_ONCE", "YES", False, "FOR does not test the limit: the body always runs once."),
    ("FOR_VARIABLE_CHANGEABLE", "YES", False, "The frame keeps the address of the variable; NEXT adds the step to its current value."),
    ("MODAL_KEYBOARD", "TYPED_IN_FULL", False, None),
    ("TAB_ZONE_WIDTH", "14 columns", False, "Comma in PRINT; the terminal line is broken at column 70."),
    ("VARIABLE_TAB_STOPS", "NO", False, None),
    ("ARRAY_BASE", "0", False, "DIM A(n) creates A(0) to A(n)."),
    ("STRING_STORAGE", "NONE", False, "No string variables: strings exist only as literals in PRINT."),
    ("STRING_TERMINATOR", "Not applicable", False, "No string variables."),
    ("DIM_REQUIREMENT", "ABOVE_SIZE", False, "An array of up to 11 elements (0 to 10) exists without DIM [1]."),
    ("MAX_ARRAY_DIMENSIONS", "1", False, "One-dimensional arrays only [1]."),
    ("STRINGS_AS_ARRAYS", "NOT_APPLICABLE", False, "No string variables."),
    ("SHARED_NAME_SPACE", "NO", False, "Arrays and simple variables with the same name are separate [1]."),
    ("LINE_MAX_CHARS", "69 characters", False, "The whole typed line is counted, line number included (input routine at 0386H [1]). The 70th character cancels the line and starts a new one."),
    ("FOR_STEP", "YES", False, "Also negative. STEP 0: the loop ends only when the variable equals the limit."),
    ("NEXT_VARIABLE", "OPTIONAL", False, "NEXT without a variable closes the innermost loop."),
    ("FOR_LIMIT_EVALUATED", "ONCE_AT_FOR", False, "Limit and step are stored as values in the frame."),
    ("FOR_VALUE_AFTER_LOOP", "FIRST_PAST_LIMIT", False,
     "The step is added and stored before the comparison: FOR I=1 TO 10 leaves I = 11."),
    ("FOR_NESTING_CHECK", "TOP_FRAME_ONLY", False,
     "NEXT looks only at the frame on top of the stack: NF if it is not a FOR frame, FN if its variable is not the one "
     "named; inner loops are not closed."),
    ("FOR_REENTRY", "NESTED", False,
     "FOR does not look for an open loop on the same variable: it always pushes a new frame."),
    ("GOSUB_NESTING", "YES", False, "Only memory limits the depth."),
    ("GOSUB_RECURSION", "YES", False, "No check."),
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
    "IF...THEN": [EE("SN", "No relational operator between the two expressions."),
           EE("US", "THEN is followed by a line that does not exist.")],
    "ON...GOTO": [EE("US", "The selected line does not exist.")],
    "FOR...TO...STEP": [EE("OC", "The stack has grown over the sentinel at STREND (reported before the next statement).")],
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
    "SIN": [EE("FC", "SIN was removed at cold start (answer other than `Y` or `A` to {{WANT SIN-COS-ATN?}}).")],
    "COS": [EE("FC", "COS was removed at cold start (answer other than `Y` or `A` to {{WANT SIN-COS-ATN?}}).")],
    "ATN": [EE("FC", "ATN was removed at cold start (answer other than `Y` to {{WANT SIN-COS-ATN?}}).")],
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


def E(name, cat, descr, forms, notes=None, usage=None, diff=None, remove=False):
    """diff = difference_notes of a REPLACE in a later layer; remove = REMOVE of the entry of a lower layer."""
    return dict(name=name, cat=cat, descr=descr, forms=forms, notes=notes, usage=usage, diff=diff, remove=remove)


def F(tree, par=None, actions=(), title=None, ret=None, descr=None, prec=None, op=None, assoc=None, noret=False):
    """noret = the word has no returned value (returns_value = 0): the relational signs of 1.0, valid only inside IF."""
    return dict(tree=tree, par=par or {}, actions=list(actions), title=title, ret=ret, descr=descr,
                prec=prec, op=op, assoc=assoc, noret=noret)


LINE = dict(descr="Line number written in digits.", missing_line="ERROR")
VAR = C(P("variable", "NUM_VAR"), P("variable", "ARRAY_ELEMENT"))
LEFT = "LEFT"
FLOAT = ("FLOAT32", None, None)
STOPS_NOTE = ("It ends by returning to {{READY}}, so in a program it also stops the run.")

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
      notes="Prints {{?}} and a space, then reads a line; values are separated by commas. If the line has fewer values "
            "than the variables, another {{?}} asks for the rest. The input line holds at most 69 characters: the 70th "
            "cancels it. `_` deletes the last character, `@` cancels the line."),
    E("IF...THEN", "STATEMENT", "Compares two expressions; if the relation is true, goes to a line or executes a statement.", [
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
    E("ON...GOTO", "STATEMENT", "Goes to the n-th line of a list.", [
        F(S(K("ON"), P("index"), K("GOTO"), R(P("n", "LINE_NUMBER"), sep=",")),
          {"index": dict(descr="Position in the list, rounded down; outside the list execution goes on with the next "
                               "statement.", conversion="TRUNCATE"),
           "n": LINE},
          [("FLOW_ON_GOTO", "FULL", "Only GOTO")])],
      notes="1.0 has no ON...GOSUB: the syntax check after the index expects the GOTO token (90H)."),
    E("FOR...TO...STEP", "STATEMENT", "Starts a loop: the variable goes from the start value to the limit by the step.", [
        F(S(K("FOR"), P("variable", "LOOP_VAR"), K("="), P("start"), K("TO"), P("limit"), O(S(K("STEP"), P("step")))),
          {"variable": dict(descr="Simple numeric variable."), "start": dict(descr="Start value."),
           "limit": dict(descr="Evaluated once."), "step": dict(descr="Evaluated once; 1 if omitted; can be negative.")},
          [("FLOW_FOR", "FULL", None)])],
      notes="See the control structure FOR: 18-byte frame on the 8080 stack."),
    E("NEXT", "STATEMENT", "Adds the step to the loop variable and repeats the loop while the limit is not passed.", [
        F(S(K("NEXT"), O(P("variable", "LOOP_VAR"))),
          {"variable": dict(descr="Must be the variable of the innermost loop; may be omitted.")},
          [("FLOW_NEXT", "FULL", "One variable only")])]),
    E("END", "STATEMENT", "Ends the program and returns to {{READY}}.", [
        F(S(K("END")), actions=[("FLOW_END", "FULL", None)])],
      notes="Same routine as STOP; no message."),
    E("STOP", "STATEMENT", "Stops the program and returns to {{READY}}.", [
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
      notes="Can be removed at cold start to make room for the program (answer other than `Y` or `A` to {{WANT SIN-COS-ATN?}})."),
    E("SIN", "FUNCTION", "Sine of x (radians).", [
        F(function("SIN"), {}, [("MATH_SIN", "FULL", None)], ret=("FLOAT32", -1, 1))],
      notes="Can be removed at cold start (answer other than `Y` or `A` to {{WANT SIN-COS-ATN?}})."),
    E("ATN", "FUNCTION", "Arctangent of x, in radians.", [
        F(function("ATN"), {}, [("MATH_ATN", "FULL", None)], ret=FLOAT)],
      notes="Can be removed at cold start (answer other than `Y` to {{WANT SIN-COS-ATN?}})."),
    # ----------------------------------------------------------- operators
    E("^", "OPERATOR", "Power.", [
        F(binary("^"), {}, [("OP_POWER", "FULL", None)], assoc=LEFT, prec=3, op="ARITHMETIC", ret=FLOAT)],
      notes="Equal precedences are evaluated from left to right: 2^3^2 = 64. A unary minus applies to the operand before "
            "the power: -2^2 = 4. 0 to any power gives 0."),
    E("-", "OPERATOR", "Change of sign and subtraction.", [
        F(S(K("-"), P("a", att=True)), {}, [("OP_NEG", "FULL", None)], prec=4, assoc="NONE", op="UNARY_ARITHMETIC", title="Change of sign",
          ret=FLOAT),
        F(binary("-"), {}, [("OP_SUB", "FULL", None)], assoc=LEFT, prec=1, op="ARITHMETIC", title="Subtraction", ret=FLOAT)],
      notes="The change of sign applies to the operand that follows, before any binary operator."),
    E("+", "OPERATOR", "Unary plus and addition.", [
        F(S(K("+"), P("a", att=True)), {}, [("OP_POS", "FULL", None)], prec=4, assoc="NONE", op="UNARY_ARITHMETIC", title="Unary plus",
          ret=FLOAT),
        F(binary("+"), {}, [("OP_ADD", "FULL", None)], assoc=LEFT, prec=1, op="ARITHMETIC", title="Addition", ret=FLOAT)]),
    E("*", "OPERATOR", "Multiplication.", [
        F(binary("*"), {}, [("OP_MUL", "FULL", None)], assoc=LEFT, prec=2, op="ARITHMETIC", ret=FLOAT)]),
    E("/", "OPERATOR", "Division.", [
        F(binary("/"), {}, [("OP_DIV", "FULL", None)], assoc=LEFT, prec=2, op="ARITHMETIC", ret=FLOAT)]),
    E("( )", "OPERATOR", "Parentheses: the expression inside is evaluated first.", [
        F(S(L("("), P("e", att=True), L(")", att=True)), {"e": dict(descr="Numeric expression.")},
          [("OP_GROUP", "FULL", None)], assoc="NONE", op="GROUPING", ret=FLOAT)]),
]
for _op, _actions, _name in (("<", ["OP_LT", "OP_LE", "OP_NE"], "Less than"), ("=", ["OP_EQ", "OP_LE", "OP_GE"], "Equal"),
                             (">", ["OP_GT", "OP_GE", "OP_NE"], "Greater than")):
    ENTRIES.append(E(_op, "OPERATOR", f"{_name}: relational sign, only in IF.", [
        F(binary(_op), {},
          [(a, "FULL" if k == 0 else "PARTIAL", None if k == 0 else "Combined with another sign") for k, a in enumerate(_actions)],
          op="RELATIONAL", title="In IF", noret=True)],
        notes="The three signs can be combined in any order, each one adding a case (bit mask 01 <, 02 =, 04 >). A "
              "comparison has no value outside IF."))

# ---------------------------------------------------------------------
# Examples (checklist item 11): at least one per entry. No manual of 1.0 is known, so every example is
# written by Claude from the behaviour read in the disassembly [1]: verified = 0, no source_id, not run.
# PRINT puts a space before and after a number, also a negative one (routine at 0662H); the prompt is READY.
# ---------------------------------------------------------------------
def X(title, code, expected=None, description=None, form=None):
    return dict(title=title, code=code, expected=expected, description=description, form=form)


NOT_RUN = "Written from the disassembly, not run yet."
EXAMPLES = {
    "RUN": [X("Run from the start", "10 PRINT 1\n20 PRINT 2\nRUN", " 1 \n 2 \nREADY", NOT_RUN, form=1),
            X("Run from a line", "10 PRINT 1\n20 PRINT 2\nRUN 20", " 2 \nREADY", NOT_RUN, form=2)],
    "LIST": [X("List from a line", "10 PRINT 1\n20 PRINT 2\nLIST 20", "20 PRINT 2\nREADY",
               "The listing starts from line 20 and goes to the end. " + NOT_RUN)],
    "SCRATCH": [X("Erase the program", "10 PRINT 1\nSCRATCH\nLIST", "READY\nREADY",
                  "After SCRATCH the program is empty, so LIST prints nothing. " + NOT_RUN)],
    "CLEAR": [X("Clear the variables", "A=5\nCLEAR\nPRINT A", " 0 ",
                "After CLEAR the variable A is created again with value 0. " + NOT_RUN)],
    "LET": [X("Assignment with and without LET", "10 LET A=2\n20 B=A*3\n30 PRINT A;B", " 2  6 ", NOT_RUN)],
    "PRINT": [X("Numbers, text, zones and TAB", "10 PRINT \"A=\";5\n20 PRINT 1,2\n30 PRINT TAB(5);\"X\"",
                "A= 5 \n 1             2 \n     X",
                "A number has a space before and after it; the comma moves to the next zone of 14 columns; TAB(5) "
                "moves to column 5. " + NOT_RUN)],
    "INPUT": [X("Two values on one line", "10 INPUT A,B\n20 PRINT A+B\nRUN", "? 3,4\n 7 ",
                "INPUT prints {{?}} and a space; the user types `3,4`. " + NOT_RUN)],
    "IF...THEN": [X("Relation combined from two signs", "10 A=3\n20 IF A>=3 THEN 40\n30 PRINT \"NO\"\n40 PRINT \"YES\"",
             "YES", NOT_RUN),
           X("A false IF skips only up to the colon", "10 IF 1=2 THEN PRINT \"A\": PRINT \"B\"", "B",
             "When the relation is false only the statement after THEN is skipped, up to the `:` (SKIPST at 0503H); "
             "`PRINT \"B\"` runs anyway. " + NOT_RUN)],
    "GOTO": [X("Jump over a line", "10 GOTO 30\n20 PRINT \"NO\"\n30 PRINT \"YES\"", "YES", NOT_RUN)],
    "GOSUB": [X("Call a subroutine", "10 GOSUB 100\n20 PRINT \"BACK\"\n30 END\n100 PRINT \"SUB\"\n110 RETURN",
                "SUB\nBACK", NOT_RUN)],
    "RETURN": [X("RETURN without GOSUB", "10 RETURN", "?RG ERROR IN 10",
                 "The top of the stack holds no GOSUB frame. " + NOT_RUN)],
    "ON...GOTO": [X("Choose a line", "10 N=2\n20 ON N GOTO 100,200\n100 PRINT \"ONE\"\n110 END\n200 PRINT \"TWO\"",
             "TWO", NOT_RUN)],
    "FOR...TO...STEP": [X("Count with a step", "10 FOR I=1 TO 7 STEP 3\n20 PRINT I;\n30 NEXT I", " 1  4  7 ", NOT_RUN)],
    "NEXT": [X("Value after the loop", "10 FOR I=1 TO 3\n20 NEXT\n30 PRINT I", " 4 ",
               "NEXT without a variable closes the innermost loop; the variable is left one step past the limit. " + NOT_RUN)],
    "END": [X("End of the program", "10 PRINT 1\n20 END\n30 PRINT 2", " 1 \nREADY", NOT_RUN)],
    "STOP": [X("Stop with no message", "10 PRINT 1\n20 STOP\n30 PRINT 2", " 1 \nREADY",
               "Same routine as END: no message, no way to continue. " + NOT_RUN)],
    "DIM": [X("Array of 21 elements", "10 DIM A(20)\n20 A(20)=5\n30 PRINT A(20)", " 5 ", NOT_RUN)],
    "READ": [X("Read values from DATA", "10 READ A,B\n20 PRINT A*B\n30 DATA 6,7", " 42 ", NOT_RUN)],
    "DATA": [X("Out of data", "10 READ A,B\n20 DATA 1", "?OD ERROR IN 10", NOT_RUN)],
    "RESTORE": [X("Read the same DATA twice", "10 READ A\n20 RESTORE\n30 READ B\n40 PRINT A;B\n50 DATA 9",
                  " 9  9 ", NOT_RUN)],
    "REM": [X("A comment ends at the colon", "10 REM NOTE: PRINT 1", " 1 ",
              "The cruncher stops copying the comment at the first `:`, and REM skips only to that colon, so "
              "`PRINT 1` is executed. " + NOT_RUN)],
    "SGN": [X("Sign of three numbers", "PRINT SGN(-3);SGN(0);SGN(5)", " -1  0  1 ", NOT_RUN)],
    "INT": [X("Rounding down", "PRINT INT(2.7);INT(-1.5)", " 2  -2 ", "INT rounds down, also for negative numbers. " + NOT_RUN)],
    "ABS": [X("Absolute value", "PRINT ABS(-7)", " 7 ", NOT_RUN)],
    "LOG": [X("Natural logarithm", "PRINT LOG(1)", " 0 ", NOT_RUN),
            X("Logarithm of zero", "PRINT LOG(0)", "?FC ERROR IN 0", "In direct mode the line number printed is 0. " + NOT_RUN)],
    "EXP": [X("e to the power 0", "PRINT EXP(0)", " 1 ", NOT_RUN)],
    "RND": [X("A random number", "PRINT RND(1)", "A number between 0 and 1, e.g. ` .5 ` (different on each call).",
              "The argument is not used. " + NOT_RUN)],
    "USR": [X("USR without a routine", "PRINT USR(0)", "?FC ERROR IN 0",
              "Until the jump at 004BH is patched, USR gives FC. " + NOT_RUN)],
    "COS": [X("Cosine of 0", "PRINT COS(0)", " 1 ", "Needs `Y` or `A` at {{WANT SIN-COS-ATN?}}. " + NOT_RUN)],
    "SIN": [X("Sine of 0", "PRINT SIN(0)", " 0 ", "Needs `Y` or `A` at {{WANT SIN-COS-ATN?}}. " + NOT_RUN)],
    "ATN": [X("Arctangent of 0", "PRINT ATN(0)", " 0 ", "Needs `Y` at {{WANT SIN-COS-ATN?}}. " + NOT_RUN)],
    "^": [X("Power, left to right", "PRINT 2^3", " 8 ",
            "The power is computed through LOG and EXP, so the last digit may differ. " + NOT_RUN),
          X("Unary minus before the power", "PRINT -2^2", " 4 ", "The minus applies to 2 first: (-2)^2. " + NOT_RUN)],
    "-": [X("Change of sign", "A=5\nPRINT -A", " -5 ", NOT_RUN, form=1),
          X("Subtraction", "PRINT 10-4", " 6 ", NOT_RUN, form=2)],
    "+": [X("Unary plus", "PRINT +5", " 5 ", NOT_RUN, form=1),
          X("Addition", "PRINT 2+3", " 5 ", NOT_RUN, form=2)],
    "*": [X("Multiplication", "PRINT 6*7", " 42 ", NOT_RUN)],
    "/": [X("Division", "PRINT 7/2", " 3.5 ", NOT_RUN),
          X("Division by zero", "PRINT 1/0", "?/0 ERROR IN 0", NOT_RUN)],
    "( )": [X("Parentheses first", "PRINT (2+3)*4", " 20 ", NOT_RUN)],
    "<": [X("Less than and not equal", "10 IF 2<3 THEN PRINT \"LT\"\n20 IF 2<>3 THEN PRINT \"NE\"", "LT\nNE", NOT_RUN)],
    "=": [X("Equal", "10 IF 4=4 THEN PRINT \"EQ\"", "EQ", NOT_RUN)],
    ">": [X("Greater than", "10 IF 5>2 THEN PRINT \"GT\"", "GT", NOT_RUN)],
}

OPEN_QUESTIONS = [
    "Test on an emulator (with the 88-SIO rev 1 or 2SIO patched tape): line 0, INPUT with too many values, the exact "
    "limits of the E format, RND distribution, USR argument passing.",
    "No manual of version 1.0 has been found: the 1975 manual in data/sources/altair describes later versions.",
]
REFERENCES = [("READ", "DATA", "SEE_ALSO"),
              ("RESTORE", "DATA", "SEE_ALSO"), ("END", "STOP", "SEE_ALSO"), ("SCRATCH", "CLEAR", "SEE_ALSO"),
              ("LOG", "EXP", "SEE_ALSO"), ("SIN", "COS", "SEE_ALSO")]

LAYER_TABLES = [
    ("CHARACTER_CODES", "COMPLETE", "What the line editor of BASIC 1.0 does with the codes 00H-0FH, 40H and 5FH [1]; the "
                                    "other codes and what the terminal does with them are those of the Teletype ASR-33 "
                                    "(shared firmware)."),
    ("KEYBOARD_CODES", "COMPLETE", "The keyboard of the Teletype ASR-33 (non-parity), the console of the Altair 8800 "
                                   "(stated by the editor), copied from data/dartmouth.py. BASIC has no function to read "
                                   "a key: the codes reach the line editor of INPUT and of direct mode, which uses "
                                   "[[RETURN]], [[SHIFT]] + [[O]] (back arrow, delete) and [[SHIFT]] + [[P]] (@, cancel the line)."),
    ("CONTROL_STRUCTURES", "PARTIAL", "FOR and GOSUB (the only control structures of 1.0), read from the disassembly [1]; not "
                                      "tested on an emulator and not checked against a manual."),
    ("ERRORS", "COMPLETE", "Printed as `?` + code + ` ERROR IN ` + line number after a new line, e.g. {{?SN ERROR IN 10}} "
                           "(table at 013EH, routine at 01E5H). In direct mode the line number is that of CURLIN, 0 "
                           "(INFERRED). Every code is raised somewhere in the code; the descriptions come from the "
                           "conditions, not from a manual. No statement traps errors (INFERRED from the list of statements)."),
    ("OPERATOR_PRECEDENCE", "COMPLETE", "Binary operators from the table at 004EH: + and - 79H, * and / 7AH, ^ 7FH; equal "
                                        "precedences from left to right; the unary minus applies to its operand first. "
                                        "Relational signs only in IF."),
    ("VARIABLE_LAYOUT", "COMPLETE", "Read from the disassembly [1] @ $0882."),
    ("PROGRAM_LAYOUT", "COMPLETE", "Read from the disassembly [1] @ $0222; @ $0283 (line entry, relinking)."),
    ("MUSICAL_NOTES", "NOT_APPLICABLE", "No sound statements."),
    ("DEVICE_CODES", "NOT_APPLICABLE", "No statement addresses a device by name or number: there are no file or tape statements, and OUT, INP and WAIT take an I/O port number, not a device code [1]."),
    ("EDITING", "COMPLETE", "No editor: a line is corrected while it is typed and modified by retyping it; read in the input routine [1]."),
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
# The terminal is the shared module TELETYPE_ASR33 (data/asr33.py, owner Dartmouth): its character codes, sets, glyphs
# and keyboard drawing are there. Here only the rows of the keyboard (tty_key_rows, from the Teletype keyboard manual [5])
# and what the BASIC itself decides on the codes (character_code_rows) are written.
# ---------------------------------------------------------------------
# The law of the 128 codes (what the printer, the carriage and the tape do) is the firmware of the shared module
# Teletype ASR-33 (data/asr33.py). Here only what the BASIC decides on input stays (rows of the dialect).
BASIC_CODES_1 = list(range(16)) + [0x40, 0x5F]


def character_code_rows(layer_id, base_id):
    for code in BASIC_CODES_1:
        r = dict(id=base_id + code, layer_id=layer_id, code=code, evidence=EVIDENCE)
        if code == 13:
            r.update(kind="CONTROL", action="Ends the input line",
                     notes="BASIC answers with a line feed. On output every new line is CR followed by LF, and the "
                           "column counter is reset.")
        elif code == 0x5F:
            r.update(kind="PRINTABLE", screen_code=0x5F, action="Deletes the last character typed",
                     notes="Echoed, so the ASR-33 prints a back arrow. It cannot be stored in a line.")
        elif code == 0x40:
            r.update(kind="PRINTABLE", screen_code=0x40, action="Cancels the line being typed",
                     notes="It cannot be stored in a line.")
        else:
            r.update(kind="UNUSED", unused_behaviour="OTHER",
                     notes="The line editor ignores the codes 00H-0FH: echoed, not stored." +
                           (" Sent after every CR." if code == 10 else ""))
        yield r


TTYKB = "[5] p. 12; Fig. 12 "
# How a BASIC program reads a key (table key_read_method; user 2026-12-27): only INPUT, both versions. The routines (INCHR...) are in
# the memory maps, not on the key rows.
KEY_READ_METHOD = dict(id=ID + 3900, machine_id=ID + 1, code="INPUT", text="INPUT",
                       notes="No INKEY$ or GET in either version; INP(port) could read the serial port but no source presents it as a "
                             "way to read a key (da verificare).")
KEY_BASIC = {0x0D: "BASIC: ends the input line.", 0x5F: "BASIC: deletes the last character typed.",
             0x40: "BASIC: cancels the line being typed."}


# The drawing of the keyboard (layout_*) is shared with Dartmouth: data/asr33.py (layout_of), figure 12 of [5] p. 12.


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
                         code=code, is_modifier=is_modifier,
                         evidence="MANUAL",
                         is_special=1 if (code is None and not is_modifier) else 0,
                         decoded_by="HARDWARE" if code is not None else None,
                         notes=(TTYKB + text) if text else TTYKB.strip()))

    shifted_letter = {"K": 0x5B, "L": 0x5C, "M": 0x5D, "N": 0x5E, "O": 0x5F, "P": 0x40}
    for ch in "ABCDEFGHIJKLMNOPQRSTUVWXYZ":
        c = ord(ch)
        add(ch, None, c)
        add(ch, "CTRL", c - 0x40, "[[CTRL]] + letter: control code %d." % (c - 0x40))
        if ch in shifted_letter:
            sc = shifted_letter[ch]
            add(ch, "SHIFT", sc, "[[SHIFT]] + [[%s]] gives the character printed above the key." % ch)
            add(ch, "SHIFT + CTRL", sc - 0x40 if sc >= 0x40 else sc, "Note 7: [[SHIFT]] + [[CTRL]] + [[%s]]." % ch)
    for ch in "123456789":
        add(ch, None, ord(ch))
        add(ch, "SHIFT", ord(ch) - 0x10)
    add("0", None, 0x30, "SHIFT and CTRL are both locked out on this key.")
    for ch, plain, shifted in ((":", 0x3A, 0x2A), ("-", 0x2D, 0x3D), (";", 0x3B, 0x2B), (",", 0x2C, 0x3C),
                               (".", 0x2E, 0x3E), ("/", 0x2F, 0x3F)):
        add(ch, None, plain)
        add(ch, "SHIFT", shifted)
    add("SPACE", None, 0x20, "SHIFT and CTRL are both locked out on this key.")
    add("RETURN", None, 0x0D, "Dedicated key: the same code as [[CTRL]] + [[M]].")
    add("LINE FEED", None, 0x0A, "Dedicated key: the same code as [[CTRL]] + [[J]].")
    add("ESC", None, 0x1B, "The [[ESC]] key (note 6); also [[SHIFT]] + [[CTRL]] + [[K]].")
    add("RUBOUT", None, 0x7F, "Printed RUB OUT on the keyboard of the photograph, DELETE on figure 12 of [5]. Blocked by "
        "CTRL. In BASIC 1.0 it does not delete: the key to delete is [[SHIFT]] + [[O]] (back arrow).")
    add("REPT", None, None, "Repeats the character being sent while it is held; no code of its own (5.16).")
    add("BREAK", None, None, "Opens the line (a long space), no code (5.15).")
    add("HERE IS", None, None, "Starts the local answerback of the typing unit; no code is sent by the keyboard (5.17).")
    for side in ("LEFT", "RIGHT"):
        add("SHIFT", None, None, "Inverts code element 5. Two keys that work the same, a left one and a right one.",
            is_modifier=1)
        rows[-1]["key_instance"] = side
    add("CTRL", None, None, "Clears code element 7 and blocks the keys with element 6 set.", is_modifier=1)
    for r in rows:
        lay = asr33.layout_of(r["key"], r.get("key_instance"))
        if not lay:
            continue
        r.update(lay)
        if r["modifier"] is None:
            r["is_keycap"] = 1
        if r["key"] == "RUBOUT":
            r["key"] = "RUB OUT"     # the legend as printed on the photograph of the keyboard with ESC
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


# Tables whose rows carry `evidence` (user decision 2026-12-26): everything read from the disassemblies is INFERRED
# (verified stays 0: only the user sets it); the key_code rows say MANUAL (the keyboard manual [5] states the law).
EVIDENCE_TABLES = {"keyword", "token", "entry", "error", "editor_config", "block_structure_part", "abbreviation",
                  "data_type", "variable_kind", "parameter_kind", "error_rule", "entry_error", "machine", "machine_hardware_module"}


FS_NEXT = [ID + 30000]   # ids of the fact_source rows written next to a row (block ID+30000..)


def fact_source_row(table, row_id, source_id, page=None, location=None):
    FS_NEXT[0] += 1
    return row("fact_source", dict(id=FS_NEXT[0], table_name=table, row_id=row_id, source_id=source_id,
                                   page=page, location=location))


def row(table, values):
    if table in EVIDENCE_TABLES and "evidence" not in values:
        values = dict(values, evidence=EVIDENCE)
    return f"INSERT INTO {table} ({', '.join(values)}) VALUES ({', '.join(q(v) for v in values.values())});"


# Block structures (docs/schema/control-structures.md, rule of 2026-12-13): FOR...NEXT and GOSUB...RETURN. ON...GOTO is not a
# structure (nothing closes it). parts: (position, role, [entry names that are alternatives], optional, repeatable).
STRUCTURES = [
    dict(code="FOR_NEXT", name="FOR...NEXT loop", kind="FOR",
         description="Counted loop with a control variable.",
         parts=[(1, "OPEN", ["FOR...TO...STEP"], 0, 0), (2, "CLOSE", ["NEXT"], 0, 0)]),
    dict(code="GOSUB_RETURN", name="GOSUB...RETURN subroutine call", kind="GOSUB",
         description="Subroutine call: jumps to a routine and comes back after the call.",
         parts=[(1, "OPEN", ["GOSUB"], 0, 0), (2, "CLOSE", ["RETURN"], 0, 0)]),
]


L1 = dict(
    layer=LAYER, src=SRC_LST,
    character_codes=lambda lid: list(character_code_rows(lid, ID + 1000)),
    key_codes=lambda lid: tty_key_rows(lid, MACHINE["id"]),
    data_types=[t[1:] for t in DATA_TYPES], variable_kinds=[v[1:] for v in VARIABLE_KINDS],
    variable_layouts=VARIABLE_LAYOUTS, parameter_kinds=[p[1:] for p in PARAMETER_KINDS],
    memory_areas=MEMORY_AREAS, memory_pointers=MEMORY_POINTERS, pointer_removes=[],
    program_layout=[(k, *f) for k, f in enumerate(PROGRAM_LAYOUT, start=1)],
    tables=LAYER_TABLES, machine_tables=MACHINE_TABLES, editor=EDITOR,
    errors=[(c, n, c, d) for c, n, d in ERRORS], error_removes=[], error_rules=ERROR_RULES,
    control_structures=CONTROL_STRUCTURES, features=FEATURES,
    keywords=KEYWORDS, keyword_removes=[], keyword_note=KEYWORD_TABLE_NOTE,
    entries=ENTRIES, entry_errors=ENTRY_ERRORS, examples=EXAMPLES, structures=STRUCTURES,
    open_questions=OPEN_QUESTIONS, references=REFERENCES)
DIALECTS = [(DIALECT, [LAYER])]


# ---------------------------------------------------------------------
# Notes of the characteristics (A34, G15, A26): they do not repeat the value; the reference follows the full stop.
L1C, L2C = "ALTAIR_BASIC_1_0_core", "ALTAIR_BASIC_2_0_8K_layer"
FEAT_NOTES = {
    (L1C, "LINE_NUMBERS"): "BASIC 1.0. A larger number gives SN. The parser accepts the minimum 0; whether line 0 behaves like the others is da verificare. [1]",
    (L1C, "DEFAULT_NUMERIC_TYPE"): None,
    (L1C, "TYPE_DECLARATION"): None,
    (L1C, "MIXED_NUMERIC_MODES"): None,
    (L1C, "STATEMENT_SEPARATOR"): None,
    (L1C, "LET"): None,
    (L1C, "TRUE_VALUE"): "Relational signs work only in IF; a comparison has no value of its own. [1]",
    (L1C, "FALSE_VALUE"): None,
    (L1C, "RELATIONAL_COMPOUND"): "`<=`, `>=` and `<>` are read as two tokens whose bit masks are combined (table at 004EH). [1] @ $004E",
    (L1C, "RELATIONAL_REVERSED"): "`=<`, `=>` and `><` give the same masks as the normal forms. Blanks between the signs "
                                  "are accepted, a repeated sign counts once (`<<` is `<`) and `<=>` is always true. [1]",
    (L1C, "INTEGER_CONVERSION"): "INT(-1.5) = -2. The same routine converts subscripts, TAB and the ON index. [1]",
    (L1C, "FOR_RUNS_ONCE"): None,
    (L1C, "FOR_VARIABLE_CHANGEABLE"): "NEXT adds the step to the current value of the variable. [1]",
    (L1C, "TAB_ZONE_WIDTH"): "The terminal line is broken at column 70. [1]",
    (L1C, "ARRAY_BASE"): "DIM A(n) creates A(0) to A(n). [1]",
    (L1C, "STRING_STORAGE"): "Strings exist only as literals in PRINT. [1]",
    (L1C, "STRING_TERMINATOR"): None,
    (L1C, "DIM_REQUIREMENT"): "Up to 11 elements (0 to 10) exist without DIM. [1]",
    (L1C, "MAX_ARRAY_DIMENSIONS"): None,
    (L1C, "STRINGS_AS_ARRAYS"): None,
    (L1C, "SHARED_NAME_SPACE"): "Arrays and simple variables with the same name are separate. [1]",
    (L1C, "LINE_MAX_CHARS"): "The line number is counted. The 70th character cancels the line and starts a new one. [1]",
    (L1C, "FOR_STEP"): "A negative step is allowed. STEP 0 ends the loop only when the variable equals the limit. [1]",
    (L1C, "NEXT_VARIABLE"): "NEXT without a variable closes the innermost loop. [1]",
    (L1C, "FOR_LIMIT_EVALUATED"): None,
    (L1C, "FOR_VALUE_AFTER_LOOP"): "FOR I=1 TO 10 leaves I = 11. [1]",
    (L1C, "FOR_NESTING_CHECK"): "NEXT checks only the top frame: NF if it is not a FOR frame, FN if its variable is not the one "
                               "named. [1]",
    (L1C, "FOR_REENTRY"): "FOR does not look for an open loop on the same variable. [1]",
    (L1C, "GOSUB_NESTING"): "Only memory limits the depth. [1]",
    (L1C, "GOSUB_RECURSION"): None,
    (L2C, "LINE_NUMBERS"): "8K 2.0. A larger number gives SN. The parser accepts the minimum 0 as in 1.0; whether line 0 behaves like the others is da verificare. [6]",
    (L2C, "TRUE_VALUE"): None,
    (L2C, "TRUTH_TEST"): "AND, OR and NOT work bit by bit on 16-bit integers. [6]",
    (L2C, "STRING_STORAGE"): "The length is from 0 to 255. The string space is set at cold start ({{STRING SPACE}}, 200 bytes by "
                             "default) and is compacted when it is full. [6]",
    (L2C, "STRING_TERMINATOR"): None,
    (L2C, "MAX_ARRAY_DIMENSIONS"): "The number of dimensions is kept in one byte; no other limit seen in the code. [6]",
    (L2C, "STRINGS_AS_ARRAYS"): None,
    (L2C, "SHARED_NAME_SPACE"): "Arrays and simple variables with the same name are separate. Whether a user function and a "
                                "variable share a slot is da verificare. [6]",
    (L2C, "FORMAL_PARAMETER_SCOPE"): None,
    (L2C, "LINE_MAX_CHARS"): "The line number is counted. From the 72nd character on the bell rings and the character is not "
                             "stored. [6]",
    (L2C, "FOR_NESTING_CHECK"): "NEXT with a variable removes the inner loops until it finds the frame of that variable; NF if "
                                "there is none. [6]",
    (L2C, "FOR_REENTRY"): "FOR removes an open loop on the same variable, with everything above it, before pushing the new "
                          "frame. [6]",
    (L2C, "TAB_ZONE_WIDTH"): "A comma past column 56 starts a new line; the terminal line is 72 columns. [6]",
}

# Rules of the site (docs/site: A7, A8, A14, A16, A17), applied when the entries are written
# ---------------------------------------------------------------------
# A8: formulaic parameter names and descriptions (docs/schema/formulaic-parameters.md, 2026-12-13).
# PAR_RENAME: {entry: {old name: new name}}
EXPR = "Numeric expression the function is applied to."
PAR_RENAME = {
    "RUN": {"n": "line"}, "GOTO": {"n": "line"}, "GOSUB": {"n": "line"}, "LIST": {"n": "first"},
    "IF...THEN": {"n": "line", "a": "left", "b": "right"}, "ON...GOTO": {"n": "line_list"}, "ON...GOSUB": {"n": "line_list"},
    "FOR...TO...STEP": {"variable": "var", "step": "incr"}, "NEXT": {"variable": "var"}, "DIM": {"n": "size"},
    "NULL": {"n": "count"}, "DEF FN": {"parameter": "argument"}, "( )": {"e": "expression"},
    "FN": {"x": "argument"}, "USR": {"x": "argument"}, "FRE": {"x": "argument"}, "POS": {"x": "argument"},
    "COS": {"x": "angle"}, "SIN": {"x": "angle"}, "TAN": {"x": "angle"},
    "SGN": {"x": "expr"}, "INT": {"x": "expr"}, "ABS": {"x": "expr"}, "LOG": {"x": "expr"}, "EXP": {"x": "expr"},
    "ATN": {"x": "expr"}, "SQR": {"x": "expr"}, "RND": {"x": "expr"}, "STR$": {"x": "number"},
    "LEN": {"s": "string"}, "VAL": {"s": "string"}, "ASC": {"s": "string"}, "CHR$": {"n": "code"},
    "LEFT$": {"s": "string", "n": "count"}, "RIGHT$": {"s": "string", "n": "count"},
    "MID$": {"s": "string", "p": "start", "m": "length"},
}
# description of each parameter: {entry: {name after the renaming: text}}
PAR_DESCR = {
    "RUN": {"line": "Target line number."}, "GOTO": {"line": "Target line number."}, "GOSUB": {"line": "Target line number."},
    "LIST": {"first": "First line of the range."},
    "LET": {"variable": "Variable that receives the value.", "expression": "Value assigned."},
    "PRINT": {"item": "Value or text to print; repeatable.", "text": "Text printed as it is, written between quotes.",
              "column": "Column to move to.", "count": "Number of spaces to print."},
    "INPUT": {"variable": "Variable that receives the typed value; repeatable.", "prompt": "Text shown before the question mark."},
    "IF...THEN": {"left": "Expression on the left of the relation.", "right": "Expression on the right of the relation.",
                  "condition": "Expression tested.", "line": "Line to jump to when the condition is true.",
                  "statement": "Statement run when the condition is true."},
    "ON...GOTO": {"index": "Expression that selects the line.", "line_list": "List of target line numbers."},
    "ON...GOSUB": {"index": "Expression that selects the line.", "line_list": "List of target line numbers."},
    "FOR...TO...STEP": {"var": "Loop control variable.", "start": "Initial value.", "limit": "Final value.",
                        "incr": "Increment; defaults to 1 if STEP is omitted."},
    "NEXT": {"var": "Loop control variable."},
    "DIM": {"array": "Name of the array.", "size": "Highest subscript of the dimension."},
    "READ": {"variable": "Variable that receives the next DATA value."},
    "DATA": {"value": "Constant stored for READ."},
    "REM": {"text": "Comment ignored by the interpreter."},
    "POKE": {"address": "Memory address.", "value": "Byte to store."},
    "PEEK": {"address": "Memory address read."},
    "DEF FN": {"name": "Name of the function.", "argument": "Dummy argument.", "expression": "Definition."},
    "OUT": {"port": "Number of the output port.", "value": "Byte sent to the port."},
    "WAIT": {"port": "Number of the port read.", "mask": "Bits tested.", "invert": "Bits inverted before the test; 0 if omitted."},
    "NULL": {"count": "Number of NUL characters sent after each new line."},
    "INP": {"port": "Number of the input port."},
    "SGN": {"expr": EXPR}, "INT": {"expr": EXPR}, "ABS": {"expr": EXPR}, "LOG": {"expr": EXPR}, "EXP": {"expr": EXPR},
    "ATN": {"expr": EXPR}, "SQR": {"expr": EXPR}, "RND": {"expr": EXPR},
    "COS": {"angle": "Angle, in radians."}, "SIN": {"angle": "Angle, in radians."}, "TAN": {"angle": "Angle, in radians."},
    "USR": {"argument": "Value passed to the routine."},
    "FRE": {"argument": "Dummy argument; its type selects the memory counted."}, "POS": {"argument": "Dummy argument; it is not used."},
    "LEN": {"string": "String to examine."}, "VAL": {"string": "String to examine."}, "ASC": {"string": "String to examine."},
    "STR$": {"number": "Number to convert."}, "CHR$": {"code": "Character code."},
    "LEFT$": {"string": "String to examine.", "count": "Number of characters."},
    "RIGHT$": {"string": "String to examine.", "count": "Number of characters."},
    "MID$": {"string": "String to examine.", "start": "Position of the first character, counted from 1.",
             "length": "Number of characters; to the end if omitted."},
    "FN": {"name": "Name of a defined function.", "argument": "Value passed to the function."},
    "( )": {"expression": "Expression evaluated first."},
}
OPERAND_DESCR = {"( )": {"expression": "Expression evaluated first."}}
for _op in ("^", "NOT", "AND", "OR", "-", "+", "*", "/", "<", "=", ">"):
    OPERAND_DESCR.setdefault(_op, {}).update({"left": "Left operand.", "right": "Right operand.",
                                              "operand": "Operand of a unary operator."})
# A14: notes about BASIC, not about the machine code: {("1" or "2" = layer, entry): text or None}
NOTE_OVERRIDE = {
    ("1", "LIST"): "Tokens are printed as their reserved words, the other bytes as they are. " + STOPS_NOTE,
    ("1", "SCRATCH"): "Erases the program and then clears the variables. " + STOPS_NOTE,
    ("1", "CLEAR"): STOPS_NOTE,
    ("1", "PRINT"): "Numbers: 6 significant digits, no leading zero (`.5`), trailing zeros removed; outside 0.1 to 999999 the E format is used (`1E6`, `1E-5`: no plus sign). The terminal line is broken at column 70.",
    ("1", "IF...THEN"): "The relation is any combination of `<`, `=` and `>`, so `<=`, `>=`, `<>`, `=<`, `=>` and `><` are all accepted. When the relation is false only the rest of the statement is skipped, up to the next `:` or the end of the line: the statements after a `:` are executed in both cases.",
    ("1", "ON...GOTO"): "1.0 has no ON...GOSUB: only GOTO is accepted after the index.",
    ("1", "END"): "Same as STOP: no message.",
    ("1", "STOP"): "Same as END: no message, no way to continue.",
    ("1", "DATA"): "Executed, it skips to the next `:` or the end of the line, like REM.",
    ("1", "RND"): "The next number is computed from the previous one, so the sequence is always the same at cold start. There is no way to set the seed from BASIC.",
    ("1", "USR"): "By default USR gives the FC error until the address of the machine-language program is set. How the argument is passed and the result returned is da verificare.",
    ("2", "NEW"): "Erases the program and then clears the variables. Anything after the keyword gives SN.",
    ("2", "LIST"): "Tokens are printed as their reserved words. In a program it ends by returning to {{OK}}, so it stops the run.",
    ("2", "END"): "No message.",
    ("2", "IF...THEN"): "When the condition is false the rest of the line is skipped like a REM.",
    ("2", "ON...GOSUB"): "Keeps the same return information as GOSUB.",
    ("2", "FOR...TO...STEP"): "See the control structure FOR for the way the loop is kept in memory.",
    ("2", "POKE"): "The address is converted to an integer, so 32768 and more give FC.",
    ("2", "OUT"): "The port number is a run-time value: it is patched into the instruction that sends the byte.",
    ("2", "WAIT"): "Repeats `(INP(port) XOR invert) AND mask` until it is not 0.",
    ("2", "NULL"): "For slow terminals: the NUL characters give the carriage time to return. More than 70 gives SN.",
    ("2", "TAN"): "Computed as SIN(x)/COS(x). Removed at cold start by the answer `N` to {{WANT SIN-COS-TAN-ATN}}.",
    ("2", "SQR"): "Computed as x^0.5: a negative argument gives FC like the power.",
    ("2", "RND"): "Same generator as 1.0.",
    ("2", "INP"): "The port number is a run-time value: it is patched into the instruction that reads the byte.",
    ("2", "^"): "Equal precedences are evaluated from left to right.",
    ("2", "-"): None, ("2", "*"): None, ("2", "/"): None, ("2", "OR"): None,
    ("2", "NOT"): "The operand is converted to an integer from -32768 to 32767 (FC otherwise).",
    ("2", "AND"): "With the truth values -1 and 0 it acts as a logical AND.",
    ("2", "<"): "The three signs combine in any order.", ("2", "="): "The three signs combine in any order.",
    ("2", ">"): "The three signs combine in any order.",
}
# A11: statements that cannot fail, read in the code (INFERRED): END and STOP only return to the prompt, RESTORE only moves
# the DATA pointer, REM and DATA are skipped. {(layer, entry)}
NO_ERRORS = {("1", "END"), ("1", "STOP"), ("1", "RESTORE"), ("1", "REM"), ("1", "DATA"),
             ("2", "END"), ("2", "STOP"), ("2", "REM"), ("2", "DATA")}
NOT_RUN_TAILS = ("Written from the disassembly of 2.0, not run yet.", "Written from the disassembly, not run yet.")


def caption(x):
    """A17: one specific sentence, at most 200 characters, ending with a full stop."""
    d = x["description"] or ""
    for t in NOT_RUN_TAILS:
        d = d.replace(t, "")
    d = re.sub(r" \(SKIPST at [0-9A-F]{4}H\)", "", d).strip()
    if not d:
        d = x["title"].rstrip(".") + "."
    assert len(d) <= 200, d
    return d


# Formal model of types (docs/schema/parameter-types-and-returns.md, 2026-12-14); `is_signed` = 1 on the word of the user (2026-12-14: negative numbers are accepted), evidence INFERRED.
# The 24-bit mantissa is the real width of the type; a 4-byte floating point is SINGLE.
DT_FORMAL = {"FLOAT32": dict(standard_type_id=6, is_bcd=0, point_kind="FLOATING", mantissa_bits=24, is_signed=1,
                         signed_evidence="INFERRED"),
             "STRING": dict(standard_type_id=9)}
# Program line numbers: the limits of the two parsers (see the feature LINE_NUMBERS).
PK_LINE = {"ALTAIR_BASIC_1_0_core": (0, 32759), "ALTAIR_BASIC_2_0_8K_layer": (0, 65529)}
# Exponent of FLOAT32: 8 bits, binary, range read from the layout (1.0 signed byte; 2.0 excess 80H, 00H = zero).
EXPONENT = {"ALTAIR_BASIC_1_0_core": dict(exponent_bits=8, exponent_min=-128, exponent_max=127),
            "ALTAIR_BASIC_2_0_8K_layer": dict(exponent_bits=8, exponent_min=-127, exponent_max=127)}
VK_ROLE = {"LOOP_VAR": "LOOP_CONTROL", "FORMAL_PARAMETER": "FORMAL_PARAMETER", "USER_FUNCTION": "USER_FUNCTION"}
# Conversion functions: {(layer, entry): (from standard type, to standard type, mode, note)}; standard ids: INTEGER 3, SINGLE 6,
# STRING_DYNAMIC 9. Evidence INFERRED.
CONVERSIONS = {
    ("1", "INT"): (6, 6, "FLOOR", "Rounds down, also for negative numbers; the result is still a real number."),
    ("2", "STR$"): (6, 9, "FORMAT", "As PRINT writes the number, with the leading space."),
    ("2", "VAL"): (9, 6, "PARSE", None),
    ("2", "ASC"): (9, 6, "CODE", "The result is a floating-point number, like every number of the dialect."),
    ("2", "CHR$"): (3, 9, "CODE", "The argument is converted to an integer from 0 to 255."),
}


def fix_entry(e, layer_key):
    """Applies the renaming of the parameters, their descriptions and the notes of PAR_RENAME, PAR_DESCR and NOTE_OVERRIDE."""
    import copy
    e = copy.deepcopy(e)
    ren = PAR_RENAME.get(e["name"], {})
    if (layer_key, e["name"]) in NOTE_OVERRIDE:
        e["notes"] = NOTE_OVERRIDE[(layer_key, e["name"])]
    for f in e["forms"]:
        names = []

        def walk(n):
            if n["kind"] == "PARAMETER" and n["name"] not in names:
                names.append(n["name"])
            for c in n["children"]:
                walk(c)
        walk(f["tree"])
        mapping = {n: ren.get(n, n) for n in names}
        if e["cat"] == "OPERATOR" and "a" in names:
            mapping = {"a": "operand"} if names == ["a"] else {"a": "left", "b": "right"}
        def rename(n):
            if n["kind"] == "PARAMETER":
                n["name"] = mapping.get(n["name"], n["name"])
            for c in n["children"]:
                rename(c)
        rename(f["tree"])
        newpar = {}
        for old, d in f["par"].items():
            newpar[mapping.get(old, old)] = dict(d)
        for old, new in mapping.items():
            newpar.setdefault(new, {})
            table = OPERAND_DESCR.get(e["name"], {}) if e["cat"] == "OPERATOR" else PAR_DESCR.get(e["name"], {})
            if new in table:
                newpar[new]["descr"] = table[new]
            assert newpar[new].get("descr"), (e["name"], new, "no description")
        f["par"] = newpar
    return e


def fix_errors(errors, entries):
    """Entry errors name the parameters: follow the renaming."""
    out = {}
    for name, lst in errors.items():
        ren = PAR_RENAME.get(name, {})
        out[name] = [dict(x, par=ren.get(x["par"], x["par"])) if x["par"] else x for x in lst]
    return out



LATE = []      # statements run after lineage.sql


def generate():
    out = ["-- " + "=" * 69,
           "--  BASIC 2 BASIC - Altair BASIC (MITS / Micro-Soft, Intel 8080)",
           "--  GENERATED FILE from data/altair.py: edit that file and regenerate.",
           "-- " + "=" * 69, "", "PRAGMA foreign_keys = ON;", "BEGIN;", ""]
    w = out.append
    w(row("machine", MACHINE))
    w(row("key_read_method", dict(KEY_READ_METHOD, evidence=EVIDENCE)))
    for s in SOURCES:
        w(row("source", dict(zip(("id", "title", "author", "publisher", "year", "kind", "url", "notes"), s))))
    for m in MODULES:
        w(row("hardware_module", m))
        w(fact_source_row("hardware_module", m["id"], SRC_MAP))
        if m["id"] == ID + 1:   # its note says it was read from the 8K 2.0 memory layout too
            w(fact_source_row("hardware_module", m["id"], SRC_MAP2))
    for mm in MACHINE_MODULES:
        w(row("machine_hardware_module", mm))
    w(row("key_position_evidence", dict(machine_id=MACHINE["id"], evidence="DIAGRAM", notes=asr33.LAYOUT_EVIDENCE_NOTES)))
    w(f"INSERT INTO fact_source (id, table_name, row_key, source_id, page, location) VALUES ({ID + 8002}, "
      f"'key_position_evidence', {q(str(MACHINE['id']))}, {SRC_TTYKB}, '12', 'Fig. 12');")
    for spec in LAYER_SPECS:
        w(row("layer", spec["layer"]))
        for pcode, role, pos, pnote in LAYER_PARTIES[spec["layer"]["id"]]:
            LATE.append(f"INSERT INTO layer_party (layer_id, party_id, role, position, notes) "
                        f"SELECT {spec['layer']['id']}, id, {q(role)}, {pos}, {q(pnote)} FROM party WHERE code = {q(pcode)};")
    for k, (d, layers) in enumerate(DIALECTS):
        w(row("dialect", d))
        for pos, lay in enumerate(layers, start=1):
            w(row("dialect_layer", dict(dialect_id=d["id"], layer_id=lay["id"], position=pos)))
        med = MEDIUMS.get(d["code"], MEDIUM)
        w(row("machine_dialect", dict(machine_id=MACHINE["id"], dialect_id=d["id"], medium=med[0], is_default=1,
                                      notes=med[1], evidence="MANUAL")))
    w("")

    st = dict(type_id={}, vkind_id={}, pkind_id={}, error_id={}, keyword_id={}, entry_latest={}, cs_id={},
              features=set(), pointers=set(), areas=set(), struct_latest={})
    counter = dict(dt=ID, vk=ID, pk=ID, err=ID + 100, kw=ID, entry=ID, form=ID, par=ID, node=ID * 10, cs=ID,
                   bs=ID + 7000, bsp=ID + 7100)
    for spec in LAYER_SPECS:
        gen_layer(spec, st, counter, w)
    # Source of the rows of machine_dialect (table without a text to carry the reference): the readme of each tape.
    for k, (d, layers) in enumerate(DIALECTS):
        src = SRC_TAPE if d["code"] == "ALTAIR_BASIC_1_0" else SRC_TAPE2
        w(f"INSERT INTO fact_source (id, table_name, row_key, source_id) VALUES ({ID + 8000 + k}, 'machine_dialect', "
          f"{q(str(MACHINE['id']) + '/' + str(d['id']))}, {src});")
    # What the reference emulator (Open SIMH AltairZ80, D-0451) cannot show: the editor codes of 1.0 were not covered by its runs
    # (docs/systems/emulators-results-external.md). INFERRED ceiling: 1.0 has no manual. Not proved by a test: verified = 0.
    w(row("test_limit", dict(id=ID + 8200, machine_id=MACHINE["id"], area="Editor", ceiling="INFERRED",
                             reason="The runs of the reference emulator (Open SIMH AltairZ80) did not cover the editor codes of "
                                    "BASIC 1.0, so an editor fact of 1.0 cannot be shown by a test yet.",
                             evidence="INFERRED", verified=0)))
    w("COMMIT;")
    # The table party is filled by data/lineage.sql, loaded last: the rows that read it go after this marker (build_database.py).
    w("")
    w("-- AFTER_LINEAGE")
    w("PRAGMA foreign_keys = ON;")
    w("BEGIN;")
    out.extend(LATE)
    w("COMMIT;")
    return "\n".join(out) + "\n"


def opx(old):
    return ("REPLACE", old) if old else ("ADD", None)


def gen_layer(spec, st, counter, w):
    lid = spec["layer"]["id"]
    w(f"-- ================= layer {spec['layer']['code']}")
    for cc in spec["character_codes"](lid):
        w(row("character_code", cc))
    for kc in spec["key_codes"](lid):
        w(row("key_code", kc))
        if kc["code"] is not None:
            w(row("key_code_read", dict(key_code_id=kc["id"], method_id=KEY_READ_METHOD["id"])))
    w("")
    type_id, vkind_id, pkind_id = st["type_id"], st["vkind_id"], st["pkind_id"]
    for code, name, suffix, cls, mn, mx, prec, nbytes, notes in spec["data_types"]:
        counter["dt"] += 1
        op, old = opx(type_id.get(code))
        w(row("data_type", dict(id=counter["dt"], layer_id=lid, code=code, name=name, suffix=suffix,
                                type_class_id=TYPE_CLASS[cls], minimum=mn, maximum=mx, precision=prec, bytes=nbytes,
                                notes=notes, operation=op, redefines_id=old, **DT_FORMAL.get(code, {}),
                                **(EXPONENT[spec["layer"]["code"]] if code == "FLOAT32" else {}))))
        type_id[code] = counter["dt"]
    for code, name, dtype, dims, rule, pattern, maxlen, sig, examples, notes in spec["variable_kinds"]:
        counter["vk"] += 1
        op, old = opx(vkind_id.get(code))
        w(row("variable_kind", dict(id=counter["vk"], layer_id=lid, code=code, name=name, data_type_id=type_id[dtype],
                                    dimensions=dims, name_rule=rule, name_pattern=pattern, max_name_length=maxlen,
                                    significant_chars=sig, examples=examples, notes=notes, operation=op,
                                    redefines_id=old, role=VK_ROLE.get(code, "GENERAL"))))
        vkind_id[code] = counter["vk"]
    for vcode, layouts in spec["variable_layouts"].items():
        for n, (lname, fields) in enumerate(layouts, start=1):
            for k, (name, offset, size, order, descr) in enumerate(fields, start=1):
                w(row("variable_layout_field", dict(variable_kind_id=vkind_id[vcode], layout=n, layout_name=lname,
                                                    position=k, name=name, offset=offset, size=size, byte_order=order,
                                                    description=descr, evidence=EVIDENCE)))
    for code, name, nature, cls, vkind, notes in spec["parameter_kinds"]:
        counter["pk"] += 1
        op, old = opx(pkind_id.get(code))
        lim = PK_LINE.get(spec["layer"]["code"]) if code == "LINE_NUMBER" else None
        w(row("parameter_kind", dict(id=counter["pk"], layer_id=lid, code=code, name=name, nature=nature,
                                     is_line_number=1 if lim else 0, minimum=lim[0] if lim else None,
                                     maximum=lim[1] if lim else None,
                                     type_class_id=TYPE_CLASS[cls] if cls else None,
                                     variable_kind_id=vkind_id[vkind] if vkind else None, notes=notes,
                                     operation=op, redefines_id=old)))
        pkind_id[code] = counter["pk"]
    w("")

    def prev_id(table, where):
        return f"(SELECT id FROM {table} WHERE {where} AND layer_id >= {ID} AND layer_id < {lid} ORDER BY id DESC LIMIT 1)"

    for area, prologue, epilogue, notes in spec["memory_areas"]:
        old = area in st["areas"]
        w(f"INSERT INTO memory_area (layer_id, area, prologue, epilogue, notes, evidence, operation, redefines_id) "
          f"VALUES ({lid}, {q(area)}, {q(prologue)}, {q(epilogue)}, {q(notes)}, {q(EVIDENCE)}, "
          f"{q('REPLACE' if old else 'ADD')}, "
          f"{prev_id('memory_area', f'area = {q(area)}') if old else 'NULL'});")
        st["areas"].add(area)
    for area, name in spec["pointer_removes"]:
        assert (area, name) in st["pointers"], name
        w(f"INSERT INTO memory_pointer (layer_id, area, name, kind, evidence, operation, redefines_id) "
          f"SELECT {lid}, area, name, kind, {q(EVIDENCE)}, 'REMOVE', id FROM memory_pointer WHERE area = {q(area)} AND name = {q(name)} "
          f"AND layer_id >= {ID} AND layer_id < {lid} "
          f"ORDER BY id DESC LIMIT 1;")
        st["pointers"].discard((area, name))
    for area, name, kind, addr, size, order, fixed, points, vkind, notes in spec["memory_pointers"]:
        old = (area, name) in st["pointers"]
        w(f"INSERT INTO memory_pointer (layer_id, area, name, kind, address, size, byte_order, fixed_value, points_to, "
          f"variable_kind_id, notes, evidence, operation, redefines_id) VALUES ({lid}, {q(area)}, {q(name)}, {q(kind)}, "
          f"{q(addr)}, {q(size)}, {q(order)}, {q(fixed)}, {q(points)}, {q(vkind_id[vkind] if vkind else None)}, "
          f"{q(notes)}, {q(EVIDENCE)}, {q('REPLACE' if old else 'ADD')}, "
          f"{prev_id('memory_pointer', f'area = {q(area)} AND name = {q(name)}') if old else 'NULL'});")
        st["pointers"].add((area, name))
    for pos, name, offset, size, order, descr in spec["program_layout"]:
        old = pos in st.setdefault("layout", set())
        w(f"INSERT INTO program_layout_field (layer_id, position, name, offset, size, byte_order, description, evidence, "
          f"operation, redefines_id) VALUES ({lid}, {pos}, {q(name)}, {q(offset)}, {q(size)}, {q(order)}, {q(descr)}, "
          f"{q(EVIDENCE)}, {q('REPLACE' if old else 'ADD')}, "
          f"{prev_id('program_layout_field', f'position = {pos}') if old else 'NULL'});")
        st["layout"].add(pos)
    for kind, status, notes in spec["tables"]:
        w(f"INSERT INTO table_status (table_kind_id, layer_id, status, notes) "
          f"SELECT id, {lid}, {q(status)}, {q(notes)} FROM table_kind WHERE code = {q(kind)};")
    for kind, status, notes in spec.get("machine_tables", []):
        w(f"INSERT INTO table_status (table_kind_id, machine_id, status, notes) "
          f"SELECT id, {MACHINE['id']}, {q(status)}, {q(notes)} FROM table_kind WHERE code = {q(kind)};")
    if spec.get("editor"):
        ed = spec["editor"]
        w(row("editor_config", dict(id=ID + 8001, layer_id=lid, code=ed["code"], name=ed["name"],
                                    editor_class=ed["editor_class"], is_default=1, position=1,
                                    notes=None, operation="ADD")))
        for n, (part, opcode, key, ktext, notes, page) in enumerate(ed["rows"], start=1):
            kid = "NULL"
            if key:
                kmod = "modifier IS NULL" if key[1] is None else f"modifier = {q(key[1])}"
                kid = f"(SELECT id FROM key_code WHERE layer_id = {lid} AND key = {q(key[0])} AND {kmod})"
            w(f"INSERT INTO editor_row (id, config_id, part, operation_id, position, key_code_id, key_text, notes, "
              f"evidence) SELECT {ID + 8100 + n}, {ID + 8001}, {q(part)}, o.id, {n}, {kid}, "
              f"{q(ktext)}, {q(notes)}, {q(EVIDENCE)} FROM editor_operation o "
              f"WHERE o.code = {q(opcode)};")
            w(fact_source_row("editor_row", ID + 8100 + n, ID + 1, location="@ $" + page.split()[1].rstrip("H")))
    w("")

    error_id = st["error_id"]
    for code in spec["error_removes"]:
        counter["err"] += 1
        old = error_id.pop(code)
        w(f"INSERT INTO error (id, layer_id, code, number, message, operation, redefines_id, trappable, evidence) SELECT {counter['err']}, "
          f"{lid}, code, number, message, 'REMOVE', id, NULL, {q(EVIDENCE)} FROM error WHERE id = {old};")
    for code, number, message, descr in spec["errors"]:
        counter["err"] += 1
        op, old = opx(error_id.get(code))
        beh = WARNINGS2.get(code) if lid == ID + 2 else None
        w(row("error", dict(id=counter["err"], layer_id=lid, code=code, number=number, message=message,
                            description=descr, operation=op, redefines_id=old, trappable=None,
                            severity="WARNING" if beh else "ERROR", behaviour=beh)))
        error_id[code] = counter["err"]
    for selector, value, code, cause, verified in spec["error_rules"]:
        assert code in error_id, code
        w(row("error_rule", dict(layer_id=lid, selector=selector, selector_value=value, error_code=code, cause=cause,
                                 verified=verified)))
    for kcode, storage, loc, fsize, dlim, maxd, ovf, unf, descr, fields in spec["control_structures"]:
        assert ovf in error_id and unf in error_id, (ovf, unf)
        counter["cs"] += 1
        cid = counter["cs"]
        op, old = opx(st["cs_id"].get(kcode))
        w(f"INSERT INTO control_structure (id, layer_id, kind_id, storage, location, frame_size, depth_limit, max_depth, "
          f"overflow_error, underflow_error, description, evidence, operation, redefines_id) "
          f"SELECT {cid}, {lid}, id, {q(storage)}, {q(loc)}, {q(fsize)}, {q(dlim)}, {q(maxd)}, {q(ovf)}, {q(unf)}, "
          f"{q(descr)}, {q(EVIDENCE)}, {q(op)}, {q(old)} FROM control_structure_kind WHERE code = {q(kcode)};")
        st["cs_id"][kcode] = cid
        for k, (fname, off, size, order, fdescr) in enumerate(fields, start=1):
            w(row("control_structure_field", dict(control_structure_id=cid, position=k, name=fname, offset=off, size=size,
                                                  byte_order=order, description=fdescr, evidence=EVIDENCE)))
    for code, value, verified, notes in spec["features"]:
        notes = FEAT_NOTES.get((spec["layer"]["code"], code), notes)
        old = code in st["features"]
        w(f"INSERT INTO feature (layer_id, feature_kind_id, value, evidence, verified, notes, operation, redefines_id) "
          f"SELECT {lid}, k.id, {q(value)}, {q(EVIDENCE)}, {q(verified)}, {q(notes)}, {q('REPLACE' if old else 'ADD')}, "
          + (f"(SELECT f.id FROM feature f WHERE f.feature_kind_id = k.id AND f.layer_id >= {ID} AND f.layer_id < {lid} "
             f"ORDER BY f.id DESC LIMIT 1)" if old else "NULL")
          + f" FROM feature_kind k WHERE k.code = {q(code)};")
        st["features"].add(code)
    w("")

    keyword_id = st["keyword_id"]
    for text in spec["keyword_removes"]:
        counter["kw"] += 1
        w(row("keyword", dict(id=counter["kw"], layer_id=lid, text=text, operation="REMOVE",
                              redefines_id=keyword_id.pop(text))))
    for i, (text, tok, notes) in enumerate(spec["keywords"]):
        counter["kw"] += 1
        op, old = opx(keyword_id.get(text))
        if i == 0 and spec.get("keyword_note"):
            notes = spec["keyword_note"] + (" " + notes if notes else "")
        w(row("keyword", dict(id=counter["kw"], layer_id=lid, text=text, notes=notes, operation=op, redefines_id=old)))
        w(row("token", dict(keyword_id=counter["kw"], machine_id=MACHINE["id"], hex_value=tok)))
        keyword_id[text] = counter["kw"]
        if text == "PRINT" and spec["layer"]["id"] == ID + 2:
            # CRUNCH (03E3H, 8K 2.0 [6]): outside REM and DATA a ? (3FH) is stored as the token 95H, that of PRINT.
            w(row("abbreviation", dict(keyword_id=counter["kw"], machine_id=MACHINE["id"], text="?", kind="SYMBOL",
                                       notes="Stored as the token of PRINT; LIST prints PRINT. Not in a REM or in DATA [6].")))
    w("")

    error_codes = set(error_id)
    layer_key = "1" if spec["layer"] is LAYER else "2"
    entries = [fix_entry(e, layer_key) for e in spec["entries"]]
    spec = dict(spec, entry_errors=fix_errors(spec["entry_errors"], entries))
    names = {e["name"] for e in entries}
    assert set(spec["entry_errors"]) <= names, set(spec["entry_errors"]) - names
    assert set(spec["examples"]) <= names, set(spec["examples"]) - names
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

    for e in entries:
        key = (e["name"], e["cat"])
        prev = st["entry_latest"].get(key)
        counter["entry"] += 1
        eid = counter["entry"]
        if e["remove"]:
            assert prev, key
            w(row("entry", dict(id=eid, layer_id=lid, name=e["name"], category_id=CATEGORY[e["cat"]], description=e["descr"], usage_mode=e["usage"] or "BOTH",
                                operation="REMOVE", redefines_id=prev, difference_notes=e["diff"])))
            w(fact_source_row("entry", eid, spec["src"]))
            del st["entry_latest"][key]
            continue
        assert (prev is None) == (e["diff"] is None), (key, "REPLACE needs diff, ADD must not have it")
        assert e["name"] in spec["examples"], ("no example", e["name"])
        entry_id[e["name"]] = eid
        st["entry_latest"][key] = eid
        w(f"-- {e['name']}")
        w(row("entry", dict(id=eid, layer_id=lid, name=e["name"], category_id=CATEGORY[e["cat"]], description=e["descr"],
                            notes=e["notes"], usage_mode=e["usage"] or "BOTH", operation="REPLACE" if prev else "ADD",
                            redefines_id=prev, difference_notes=e["diff"],
                            **({"no_errors": 1} if (layer_key, e["name"]) in NO_ERRORS else {}))))
        w(fact_source_row("entry", eid, spec["src"]))
        entry_par_ids, form_ids = {}, {}
        for k, f in enumerate(e["forms"], start=1):
            counter["form"] += 1
            fid = form_ids[k] = counter["form"]
            ret = f["ret"]
            w(row("syntax_form", dict(
                id=fid, entry_id=eid, position=k, title=f["title"], description=f["descr"], original_syntax=None,
                return_type_id=type_id[ret[0]] if ret else None,
                return_min=ret[1] if ret else None, return_max=ret[2] if ret else None,
                precedence=f["prec"], associativity=f["assoc"],
                operator_class_id=OPERATOR_CLASS[f["op"]] if f["op"] else None, evidence=EVIDENCE,
                **({"returns_value": 0} if f.get("noret") else {}))))
            w(fact_source_row("syntax_form", fid, spec["src"]))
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
            if k == 1 and (layer_key, e["name"]) in CONVERSIONS:
                cf, ct, cm, cn = CONVERSIONS[(layer_key, e["name"])]
                w(row("form_conversion", dict(form_id=fid, from_standard_type_id=cf, to_standard_type_id=ct, mode=cm,
                                              notes=cn, evidence=EVIDENCE)))
            for code, coverage, note in f["actions"]:
                w(f"INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) "
                  f"SELECT {fid}, id, {q(coverage)}, {q(note)}, {q(EVIDENCE)} FROM action WHERE code = {q(code)};")
        for k, x in enumerate(spec["examples"][e["name"]], start=1):
            xform = x["form"] or (1 if len(e["forms"]) == 1 else None)
            assert xform or not e["forms"], (e["name"], x["title"], "example of an entry with several forms needs form=")
            w(row("example", dict(entry_id=eid, form_id=form_ids[xform] if xform else None, position=k,
                                  title=x["title"], description=caption(x), code=x["code"],
                                  expected_result=x["expected"], evidence=EVIDENCE, verified=0)))
        for k, x in enumerate(spec["entry_errors"].get(e["name"], []), start=1):
            assert x["code"] in error_codes, (e["name"], x["code"])
            targets = ([(x["form"], entry_par_ids[(x["form"], x["par"])])] if x["form"] and x["par"] else
                       [(x["form"], None)] if not x["par"] else
                       [(fk, pid) for (fk, name), pid in entry_par_ids.items() if name == x["par"]])
            assert targets, (e["name"], x)
            for fk, pid in targets:
                w(row("entry_error", dict(entry_id=eid, form_id=form_ids[fk] if fk else None, parameter_id=pid,
                                          error_code=x["code"], operation="REMOVE" if x["remove"] else "ADD",
                                          cause=x["cause"], verified=x["verified"], position=k)))
        w("")

    for sdef in spec.get("structures", []):
        counter["bs"] += 1
        sid_ = counter["bs"]
        prev = st["struct_latest"].get(sdef["code"])
        w(f"INSERT INTO block_structure (id, layer_id, code, name, kind_id, description, operation, redefines_id, evidence) VALUES "
          f"({sid_}, {lid}, {q(sdef['code'])}, {q(sdef['name'])}, "
          f"(SELECT id FROM control_structure_kind WHERE code = {q(sdef['kind'])}), {q(sdef['description'])}, "
          f"{q('REPLACE' if prev else 'ADD')}, {q(prev)}, {q(EVIDENCE)});")
        st["struct_latest"][sdef["code"]] = sid_
        for position, role, names, optional, repeatable in sdef["parts"]:
            for name in names:
                eid_ = entry_id.get(name) or next(v for k, v in st["entry_latest"].items() if k[0] == name)
                counter["bsp"] += 1
                w(row("block_structure_part", dict(id=counter["bsp"], structure_id=sid_, position=position, role=role,
                                                   entry_id=eid_, form_id=None, optional=optional, repeatable=repeatable)))
    w("")

    for k, text in enumerate(spec["open_questions"], start=1):
        w(row("open_question", dict(layer_id=lid, position=k, question=text)))
    for a, b, kind in spec["references"]:
        ea = entry_id.get(a) or st["entry_latest"].get(next(k for k in st["entry_latest"] if k[0] == a))
        eb = entry_id.get(b) or st["entry_latest"].get(next(k for k in st["entry_latest"] if k[0] == b))
        w(row("reference", dict(entry_id=ea, related_entry_id=eb, kind=kind)))
    w("")


LAYER_SPECS = [L1]
MEDIUMS = {}



# =====================================================================
# Layer 2: Altair 8K BASIC 2.0 (on top of 1.0)
# Source: the disassembly of the tape "8K BASIC Ver 2-0.tap" (data/sources/altair/BASIC_8K_Ver_2-0.lst) and its
# memory map (BASIC_8K_Ver_2-0_memory_map.md), chat "Altair BASIC", 2026-11-29. Evidence INFERRED, verified = 0,
# nothing run on an emulator. Only the 8K tape is known: the 4K version of 2.0 is not entered.
# =====================================================================
SRC_LST2, SRC_TAPE2, SRC_MAP2, SRC_MAN75 = ID + 6, ID + 7, ID + 8, ID + 9
SOURCES += [
    (SRC_LST2, "Altair 8K BASIC 2.0 - 8080 disassembly (BASIC_8K_Ver_2-0.lst)", "BASIC 2 BASIC, chat \"Altair BASIC\"",
     None, 2026, "LISTING", None,
     "Disassembly of the tape image [7], made with tools/8080/mklst20.py (reproducible). Label and RAM names are working "
     "names. Local copy: data/sources/altair/BASIC_8K_Ver_2-0.lst."),
    (SRC_TAPE2, "Altair 8K BASIC 2.0 paper tape image (8K BASIC Ver 2-0.tap) and readme (8K BASIC Ver 2-0.txt)",
     "Micro-Soft (software); tape image provided by Dave Williams", "deramp.com", 1975, "OTHER", None,
     "MITS checksum format: leader, checksum loader, 26 records (all checksums correct), image 0000H-1947H. Tape of Dave "
     "Williams. Supports the 88-SIO (rev 0 or 1) and the 88-ACR, not the 88-2SIO (readme). Amateur source. Year: that of the software; the date of the image file is not stated (da verificare)."),
    (SRC_MAP2, "Altair 8K BASIC 2.0 - memory layout and language (BASIC_8K_Ver_2-0_memory_map.md)",
     "BASIC 2 BASIC, chat \"Altair BASIC\"", None, 2026, "OTHER", None,
     "Memory map, strings, stack frames, errors and features read from the disassembly [6]."),
    (SRC_MAN75, "MITS Altair BASIC Reference Manual (1975)", "MITS", "MITS, Inc.", 1975, "MANUAL", None,
     "Scanned manual of the 4K, 8K and Extended versions of 1975, with an errata sheet. Local copy: data/sources/altair/"
     "BASIC Manual 75.pdf (md5 f6eacb141912a5302c812b26d486c76a). It names the keys CONTROL/C and CONTROL/O (printed page 42). "
     "Whether its 8K text is that of the 8K 2.0 of the tape is da verificare: its break message differs from that of the "
     "listing."),
]
DIALECT2 = dict(id=ID + 2, code="ALTAIR_BASIC_2_0_8K", name="Altair BASIC", version="2.0 (8K)",
                description="The 8K BASIC of the MITS Altair 8800, 1975: adds strings, DEF FN, multi-dimensional arrays and "
                            "ON...GOSUB to the first version.",
                author="Micro-Soft (Bill Gates, Paul Allen, Monte Davidoff)", year=1975,
                notes="Banner {{ALTAIR BASIC VERSION 2.0 [EIGHT-K VERSION]}}; the authors are named in the copyright text "
                      "printed when `A` is the answer to {{MEMORY SIZE}} [6]. Year from the taxonomy node Altair BASIC "
                      "(Wikipedia: version 2.0, 4K and 8K, released on 1 July 1975). Prompt {{OK}}, strings, DEF FN, "
                      "multi-dimensional arrays; the 4K version of 2.0 is not entered (no tape).")
LAYER2 = dict(id=ID + 2, code="ALTAIR_BASIC_2_0_8K_layer", name="Altair BASIC 2.0 (8K)", kind="LAYER",
              year=1975, control_name_fallback="ASCII_ABBREVIATION",
              notes="Adds strings, DEF FN, multi-dimensional arrays and ON...GOSUB; the tokens are renumbered.")
MEDIUM2 = ("TAPE", "Paper tape in the MITS checksum format, loaded by the bootstrap and the checksum loader; the readme "
                   "also mentions the 88-ACR cassette interface [7].")

FLOAT_MAX2 = (1 - 2 ** -23) * 2.0 ** 127
DATA_TYPES2 = [
    ("FLOAT32", "Floating point", None, "REAL", -(2.0 ** 127), FLOAT_MAX2,
     "24-bit two's complement mantissa (about 7 digits); 6 digits printed", 4,
     "4 bytes: exponent in excess 80H (00H = zero), then a 24-bit two's complement mantissa, most significant byte "
     "first; value = mantissa / 2^23 * 2^(exponent - 80H). The layout of 1.0 with a biased exponent instead of a signed "
     "one; not MBF. Examples: 81 40 00 00 = 1, 7F 80 00 00 = -0.5, 80 58 B9 0C = LN 2 [6]."),
    ("STRING", "String", "$", "STRING", None, None, "0 to 255 characters", 4,
     "Kept as a 4-byte descriptor (length, unused byte, address of the characters); the characters are in the string "
     "space (set at cold start by {{STRING SPACE}}, 200 bytes by default) or in the program text for a literal. Longer than "
     "255: LS."),
]
STR_RULE = "a letter, optionally followed by a letter or a digit, then $; further letters and digits are read and ignored"
VARIABLE_KINDS2 = [
    ("NUMERIC_ARRAY", "Numeric array", "FLOAT32", 255,
     "same names as the numeric variables; an element is written with its subscripts in parentheses, separated by commas",
     r"^[A-Z][A-Z0-9]*$", None, 2, "A(5), B1(I,J)",
     "Any number of dimensions. Without DIM an array is created with 11 elements (0 to 10) in each dimension used; DIM "
     "A(n,m) creates (n+1)*(m+1) elements. Arrays and simple variables with the same name are separate [6]. The number of "
     "dimensions is kept in one byte, hence 255 as the maximum; no other limit seen in the code (da verificare)."),
    ("STRING", "String variable", "STRING", 0, STR_RULE, r"^[A-Z][A-Z0-9]*\$$", None, 2, "A$, N1$",
     "Bit 7 of the second name byte marks a string variable, so A and A$ are different variables [6] @ $0B24."),
    ("STRING_ARRAY", "String array", "STRING", 255, STR_RULE + "; subscripts in parentheses",
     r"^[A-Z][A-Z0-9]*\$$", None, 2, "A$(3)", "Elements are 4-byte descriptors."),
    ("FORMAL_PARAMETER", "Formal parameter", "FLOAT32", 0,
     "same names as the numeric variables", r"^[A-Z][A-Z0-9]*$", None, 2, "X, A1",
     "The dummy argument written in DEF FN: a numeric variable that holds the value of the call only while the function "
     "is evaluated [6]."),
    ("USER_FUNCTION", "User function", "FLOAT32", 0, "FN followed by a letter and an optional letter or digit",
     r"^FN[A-Z][A-Z0-9]?$", None, 2, "FNA, FNB2",
     "The name of a function defined by DEF FN [6]."),
]
ARRAY_LAYOUT2 = [(None, [
    ("Second character", 0, 1, None, "As in the simple variables; bit 7 set for a string array."),
    ("First character", 1, 1, None, "As in the simple variables."),
    ("Size", 2, 2, "LITTLE", "Bytes of the rest of the entry."),
    ("Dimensions", 4, 1, None, "Number of dimensions."),
    ("Elements per dimension", 5, None, "LITTLE", "Two bytes for each dimension (the number of elements, n + 1)."),
    ("Elements", None, None, None, "4 bytes each: numbers (exponent, mantissa) or string descriptors; zeroed at creation."),
])]
VARIABLE_LAYOUTS2 = {
    "NUMERIC_ARRAY": ARRAY_LAYOUT2,
    "STRING_ARRAY": ARRAY_LAYOUT2,
    "STRING": [(None, [
        ("Second character", 0, 1, None, "ASCII code of the second character (00H if none) with bit 7 set."),
        ("First character", 1, 1, None, "ASCII code of the first letter."),
        ("Length", 2, 1, None, "0 to 255."),
        ("Unused", 3, 1, None, "Not used by the descriptor."),
        ("Address", 4, 2, "LITTLE", "Address of the characters, in the string space or in the program text."),
    ])],
    "USER_FUNCTION": [(None, [
        ("Second character", 0, 1, None, "Second character of the name, 00H if none."),
        ("First character", 1, 1, None, "First letter of the name (see the notes of the kind)."),
        ("Expression", 2, 2, "LITTLE", "Address of the expression after `=` in the DEF statement."),
        ("Parameter", 4, 2, "LITTLE", "Address of the value of the parameter variable."),
    ])],
}
PARAMETER_KINDS2 = [
    ("LINE_NUMBER", "Line number", "LITERAL", "NUMERIC", None,
     "Digits only, not an expression. A larger number gives SN (limit 6552 before the last digit) [6] @ $067E."),
    ("INT_EXPR", "Integer expression", "EXPRESSION", "NUMERIC", None,
     "A numeric expression converted to an integer (rounded down). The limits depend on the routine: 0-32767 for "
     "addresses (0665H), 0-255 for bytes (1037H); outside them FC."),
    ("STR_EXPR", "String expression", "EXPRESSION", "STRING", None, None),
    ("STR_VAR", "String variable name", "VARIABLE", None, "STRING", None),
    ("STR_ELEMENT", "String array element", "ARRAY_ELEMENT", None, "STRING_ARRAY", "E.g. A$(2)."),
    ("STR_ARRAY_NAME", "String array name", "ARRAY_NAME", None, "STRING_ARRAY", None),
    ("ANY_EXPR", "Expression", "EXPRESSION", "ANY", None, "Numeric or string expression."),
    ("FN_NAME", "Function name", "FUNCTION_NAME", None, None, "The letters after FN."),
    ("FORMAL_VAR", "Formal parameter name", "VARIABLE", None, "FORMAL_PARAMETER", None),
    ("STR_DATA", "Data item", "LITERAL", "ANY", None,
     "A number, or a string, with or without quotes (without quotes it ends at a comma or a colon)."),
]

MEMORY_AREAS2 = [
    ("PROGRAM", "$00 (the byte before TXTTAB)", "$00, $00 (a link of zero)",
     "The program starts where the interpreter ends, according to the answer to {{WANT SIN-COS-TAN-ATN}} at cold start: "
     "177FH (`Y`), 1722H (`A`: ATN removed), 16A0H (`N`: COS, SIN, TAN and ATN removed). The cold-start code is always "
     "overwritten [6]."),
    ("VARIABLES", "", "",
     "Simple variables (numbers, string descriptors, user functions) from VARTAB to ARYTAB, arrays from ARYTAB to "
     "STREND, then free memory and the 8080 stack down from STKTOP. Above them the string space, from STRBOT to MEMSIZ: "
     "strings are allocated downward from MEMSIZ, FRETOP marks the lowest one; when it is full the garbage collector "
     "compacts it (0E03H), then OS. OM when STREND would come within 22 bytes of the stack pointer (02B7H)."),
]
MEMORY_POINTERS2 = [
    ("PROGRAM", "TXTTAB", "START", 0x023E, 2, "LITTLE", None, "First byte of the first program line.", None,
     "Set at cold start. Working name, as for all the pointers below."),
    ("PROGRAM", "VARTAB", "END", 0x0240, 2, "LITTLE", None, "First byte after the end link of the program.", None, None),
    ("PROGRAM", "CURLIN", "CURRENT", 0x0236, 2, "LITTLE", None,
     "Line number of the current line; FFFFH in direct mode (no ` IN n` in error messages).", None, None),
    ("PROGRAM", "SAVTXT", "OTHER", 0x0232, 2, "LITTLE", None,
     "Text pointer of the current statement; LET leaves the address of the variable here, and FOR reads it.", None, None),
    ("PROGRAM", "DATPTR", "OTHER", 0x0246, 2, "LITTLE", None, "Position of the next DATA item; RESTORE sets it to TXTTAB-1.",
     None, None),
    ("PROGRAM", "DATLIN", "OTHER", 0x022E, 2, "LITTLE", None, "Line of the DATA statement being read (SN is reported there).",
     None, None),
    ("PROGRAM", "OLDLIN", "OTHER", 0x0238, 2, "LITTLE", None, "Line where END, STOP or BREAK happened, for CONT.", None, None),
    ("PROGRAM", "OLDTXT", "OTHER", 0x023A, 2, "LITTLE", None, "Text pointer for CONT; 0 = cannot continue (CN).", None, None),
    ("VARIABLES", "VARTAB", "START", 0x0240, 2, "LITTLE", None, "First simple variable.", "NUMERIC", None),
    ("VARIABLES", "ARYTAB", "START", 0x0242, 2, "LITTLE", None, "First array.", "NUMERIC_ARRAY", None),
    ("VARIABLES", "STREND", "END", 0x0244, 2, "LITTLE", None, "First byte after the arrays.", None, None),
    ("VARIABLES", "STRBOT", "START", 0x0228, 2, "LITTLE", None, "Bottom of the string space (MEMSIZ - {{STRING SPACE}} answer).",
     "STRING", None),
    ("VARIABLES", "FRETOP", "CURRENT", 0x022A, 2, "LITTLE", None,
     "Lowest string in use: new strings are allocated below it.", "STRING", None),
    ("VARIABLES", "TEMPPT", "OTHER", 0x0216, 2, "LITTLE", None,
     "Next free temporary string descriptor (three at 0218H-0223H; a fourth gives ST).", "STRING", None),
    ("OTHER", "MEMSIZ", "LIMIT", 0x0214, 2, "LITTLE", None, "Top of memory, also the top of the string space.", None,
     "From the answer to {{MEMORY SIZE}}, or found by the memory test (empty answer)."),
    ("OTHER", "STKTOP", "START", 0x023C, 2, "LITTLE", None,
     "Initial stack pointer, reloaded by CLEAR, RUN and after every error.", None, None),
]
POINTER_REMOVES2 = [("PROGRAM", "LINPTR"), ("PROGRAM", "TXTPTR_SAVE"), ("OTHER", "MEMTOP")]
PROGRAM_LAYOUT2 = [(2, "Line number", 2, 2, "LITTLE", "0 to 65529.")]

FEATURES2 = [
    ("LINE_NUMBERS", "0-65529", False, "8K 2.0. The line number parser gives SN when the number would pass 65529. The minimum 0 is accepted by the parser as in 1.0; whether line 0 behaves like the others is da verificare [6]."),
    ("TRUE_VALUE", "-1", False, "Relational operators work in any expression."),
    ("FALSE_VALUE", "0", False, None),
    ("TRUTH_TEST", "NONZERO", False, "IF tests the sign routine of the expression: any value other than 0 is true. AND, OR "
                                     "and NOT work bit by bit on 16-bit integers."),
    ("STRING_STORAGE", "DYNAMIC", False,
     "Any length from 0 to 255 in the string space, whose size is set at cold start ({{STRING SPACE}}, 200 bytes by default); "
     "garbage collection when it is full."),
    ("STRING_TERMINATOR", "None", False, "A string variable holds a 4-byte descriptor with the length, so no character ends the string [6][8]."),
    ("MAX_ARRAY_DIMENSIONS", "255", False, "The number of dimensions is kept in one byte; no other limit seen in the code [6]."),
    ("STRINGS_AS_ARRAYS", "NO", False, "A string is a 4-byte descriptor, not an array of characters [6]."),
    ("SHARED_NAME_SPACE", "NO", False, "Arrays and simple variables with the same name are separate [6]. Whether a user function and a variable share a slot is da verificare."),
    ("FORMAL_PARAMETER_SCOPE", "LOCAL", False, "The formal parameter holds the value of the call only while the function is evaluated [6]."),
    ("LINE_MAX_CHARS", "71 characters", False, "The whole typed line is counted, line number included (input routine at 048BH [6]). From the 72nd character on the bell rings and the character is not stored."),
    ("FOR_NESTING_CHECK", "YES", False,
     "NEXT with a variable removes the inner loops until it finds the frame of that variable; NF if there is none."),
    ("FOR_REENTRY", "RESTARTS", False,
     "FOR looks for an open loop on the same variable and removes it, with everything above it, before pushing the new "
     "frame (FNDFOR, 027BH)."),
    ("TAB_ZONE_WIDTH", "14 columns", False, "A comma past column 56 starts a new line; the terminal line is 72 columns."),
]

STACK_LOC2 = "The 8080 stack, shared with the interpreter, below STKTOP."
CONTROL_STRUCTURES2 = [
    ("FOR", "MACHINE_STACK", STACK_LOC2, 18, "MEMORY", None, "OM", "NF",
     "The 18-byte frame of 1.0, marked by the new FOR token 81H. FOR first looks for an open loop on the same variable "
     "and removes it with everything above it (FNDFOR, 027BH), checks the stack room (GETSTK, 18 bytes, OM), pushes the "
     "frame and goes on: there is no test before the first pass. NEXT walks the FOR frames until it finds its variable "
     "(any frame if there is no variable), removing the inner ones; NF if none; `NEXT I,J` closes two loops. RETURN also "
     "removes the open FOR frames.",
     [("Unused", 0, 1, None, "Low byte of the word that holds the marker."),
      ("Marker", 1, 1, None, "81H, the FOR token."),
      ("Variable address", 2, 2, "LITTLE", "Address of the value of the loop variable."),
      ("Flags", 4, 1, None, "Not used (pushed with PUSH PSW)."),
      ("Step sign", 5, 1, None, "01H positive, FFH negative, 00H zero."),
      ("Step", 6, 4, None, "Value of STEP (1 if omitted). " + FP_ORDER),
      ("Limit", 10, 4, None, "Value after TO. " + FP_ORDER),
      ("Line number", 14, 2, "LITTLE", "Line of the FOR statement."),
      ("Text pointer", 16, 2, "LITTLE", "End of the FOR statement (its 00H or `:`).")]),
    ("GOSUB", "MACHINE_STACK", STACK_LOC2, 6, "MEMORY", None, "OM", "RG",
     "The 6-byte frame of 1.0, marked by the new GOSUB token 8CH; GETSTK checks 6 bytes (OM). RETURN first removes the "
     "open FOR frames above it, then needs a GOSUB frame (RG otherwise).",
     [("Unused", 0, 1, None, "Low byte of the word that holds the marker."),
      ("Marker", 1, 1, None, "8CH, the GOSUB token."),
      ("Line number", 2, 2, "LITTLE", "Line of the GOSUB statement."),
      ("Text pointer", 4, 2, "LITTLE", "Position after the GOSUB token.")]),
    ("USER_FUNCTION", "VARIABLES_AREA", "The 6-byte slot of the function in the area of the simple variables.", 6,
     "MEMORY", None, "OM", "UF",
     "DEF stores the address of the expression and of the parameter variable in the slot of the function (not allowed "
     "in direct mode: ID). A call evaluates the argument, saves the current value of the parameter variable on the "
     "stack, stores the argument in it, evaluates the expression and restores the old value (0BECH). One parameter, "
     "numeric only. Calling a function that has not been defined gives UF. The underflow error column holds UF.",
     [("Expression", 2, 2, "LITTLE", "Address of the expression after `=`."),
      ("Parameter", 4, 2, "LITTLE", "Address of the value of the parameter variable.")]),
]

ERRORS2 = [
    # code, number (register E = offset in the table at 01A2H), description
    ("NF", 0x00, "NEXT without a matching FOR frame on the stack."),
    ("SN", 0x02, "Syntax error; also a DATA item that cannot be read (reported in the DATA line)."),
    ("RG", 0x04, "RETURN without a GOSUB frame."),
    ("OD", 0x06, "READ after the last DATA item."),
    ("FC", 0x08, "Function call or argument out of range: USR not patched, SIN/COS/TAN/ATN removed at cold start, an "
                 "integer argument outside its range (negative or 32768 and more for addresses, more than 255 for "
                 "bytes), LOG of a number <= 0, ASC of an empty string, a length of 0 in LEFT$/RIGHT$/MID$."),
    ("OV", 0x0A, "Floating-point overflow."),
    ("OM", 0x0C, "Out of memory: no room for a line, a variable or an array, or the stack would come within 22 bytes of "
                 "the arrays."),
    ("US", 0x0E, "GOTO, GOSUB, ON or IF to a line that does not exist."),
    ("BS", 0x10, "Array subscript out of range."),
    ("DD", 0x12, "DIM of an array that already exists (also one created without DIM)."),
    ("/0", 0x14, "Division by zero."),
    ("ID", 0x16, "INPUT or DEF in direct mode."),
    ("TM", 0x18, "A number where a string is needed, or the other way round."),
    ("OS", 0x1A, "Out of string space, after garbage collection."),
    ("LS", 0x1C, "String longer than 255 characters."),
    ("ST", 0x1E, "String formula too complex: more than three temporary strings."),
    ("CN", 0x20, "CONT when the program cannot be continued (after an error, an edit or NEW)."),
    ("UF", 0x22, "FN of a function that has not been defined."),
]
# Messages that are not in the table of codes: printed by their own routines, so the program cannot trap them (A37).
ERRORS2_EXTRA = [
    ("BREAK", None, "BREAK", "CTRL-C or STOP: the program stops and {{BREAK IN n}} is printed.", 0),
    ("REDO FROM START", None, "REDO FROM START", "INPUT with a value that is not valid for its variable: {{?REDO FROM START}} is printed and the whole INPUT is asked again [6].", 0),
    ("EXTRA IGNORED", None, "EXTRA IGNORED", "INPUT with more values than variables: {{?EXTRA IGNORED}} is printed once, the extra values are dropped and the program goes on [6].", 0),
]
ERRORS2_ALL = [(c, n, c, d) for c, n, d in ERRORS2] + [(c, n, m, d) for c, n, m, d, _ in ERRORS2_EXTRA]
# No statement of either version traps errors, so every error has trappable NULL (not applicable; D-0318, 2026-12-21).
# REDO FROM START and EXTRA IGNORED are warnings of the 2.0: they do not stop the program.
WARNINGS2 = {"REDO FROM START": "REPEATS", "EXTRA IGNORED": "ONCE"}
ERROR_REMOVES2 = ["OC", "FN", "NP"]
ERROR_RULES2 = [
    ("PARAMETER_KIND", "NUM_EXPR", "OM", "A variable or array met for the first time is created and there is no room.", False),
    ("PARAMETER_KIND", "NUM_EXPR", "TM", "A string where a number is needed.", False),
    ("PARAMETER_KIND", "NUM_EXPR", "ST", "More than three temporary strings in the expression.", False),
    ("PARAMETER_KIND", "INT_EXPR", "FC", "The value is outside the range of the routine (negative, 32768 or more, or more "
                                         "than 255 for a byte).", False),
    ("PARAMETER_KIND", "INT_EXPR", "TM", "A string where a number is needed.", False),
    ("PARAMETER_KIND", "STR_EXPR", "TM", "A number where a string is needed.", False),
    ("PARAMETER_KIND", "STR_EXPR", "OS", "No room in the string space for the result.", False),
    ("PARAMETER_KIND", "STR_EXPR", "LS", "A result longer than 255 characters.", False),
    ("PARAMETER_KIND", "STR_EXPR", "ST", "More than three temporary strings in the expression.", False),
    ("PARAMETER_KIND", "ARRAY_ELEMENT", "OM", "The array is created the first time and there is no room.", False),
    ("PARAMETER_KIND", "STR_ELEMENT", "BS", "Subscript out of range.", False),
    ("PARAMETER_KIND", "STR_ELEMENT", "OM", "The array is created the first time and there is no room.", False),
    ("PARAMETER_KIND", "NUM_VAR", "OM", "A new variable is created and there is no room for it.", False),
    ("PARAMETER_KIND", "STR_VAR", "OM", "A new variable is created and there is no room for it.", False),
]

# Keywords: ROM table at 008EH, token = 80H + index
KEYWORD_TEXTS2 = ["END", "FOR", "NEXT", "DATA", "INPUT", "DIM", "READ", "LET", "GOTO", "RUN", "IF", "RESTORE", "GOSUB",
                  "RETURN", "ON", "REM", "STOP", "OUT", "NULL", "WAIT", "POKE", "PRINT", "DEF", "CONT", "LIST", "CLEAR",
                  "NEW", "TAB(", "TO", "SPC(", "FN", "THEN", "NOT", "STEP", "+", "-", "*", "/", "^", "AND", "OR",
                  ">", "=", "<", "SGN", "INT", "ABS", "USR", "FRE", "POS", "LOG", "EXP", "SQR", "RND", "COS", "SIN",
                  "TAN", "ATN", "INP", "PEEK", "LEN", "STR$", "VAL", "ASC", "CHR$", "LEFT$", "RIGHT$", "MID$"]
KEYWORD_NOTES2 = {
    "TAB(": "The parenthesis is part of the reserved word.", "SPC(": "The parenthesis is part of the reserved word.",
    "<": "Relational, in any expression; combined with = and >.", ">": "Relational, in any expression; combined with = and <.",
    "=": "Relational in expressions; also the assignment sign in LET, FOR and DEF.",
    "+": "Also joins strings.",
}
KEYWORD_TABLE_NOTE2 = ("ROM table at 008EH, last character of each word with bit 7 set, end byte 00H. Token = 80H + index "
                       "(checked on the syntax checks: TO 9CH, = A3H, GOTO 88H, THEN 9FH, FN 9EH, STEP A1H). Statement "
                       "tokens 80H-9AH index the dispatch table at 016CH, function tokens ACH-C3H the one at 0049H.")
KEYWORDS2 = [(t, "%02X" % (0x80 + i), KEYWORD_NOTES2.get(t)) for i, t in enumerate(KEYWORD_TEXTS2)]
assert KEYWORDS2[33][0] == "STEP" and KEYWORDS2[28][0] == "TO"

SVAR = C(P("variable", "NUM_VAR"), P("variable", "ARRAY_ELEMENT"), P("variable", "STR_VAR"),
         P("variable", "STR_ELEMENT"))
LINE2 = dict(descr="Line number written in digits.", missing_line="ERROR")
STRF = ("STRING", None, None)


def sfun(name, args, ret=FLOAT):
    """NAME(a, b...): arguments in parentheses."""
    parts = [K(name), L("(", att=True)]
    for k, (pn, pk) in enumerate(args):
        if k:
            parts.append(L(",", att=True))
        parts.append(P(pn, pk, att=True))
    parts.append(L(")", att=True))
    return S(*parts)


ENTRIES2 = [
    E("SCRATCH", "STATEMENT", "Erases the program and the variables.", [], remove=True, diff="Replaced by NEW."),
    E("NEW", "STATEMENT", "Erases program and variables.", [F(S(K("NEW")), actions=[("PROG_NEW", "FULL", None)])],
      notes="Writes an empty program at TXTTAB, then clears the variables (03A8H). Anything after the keyword gives SN."),
    E("LIST", "STATEMENT", "Lists the program to the end, from the start or from a given line.", [
        F(S(K("LIST"), O(P("n", "LINE_NUMBER"))),
          {"n": dict(descr="First line to list; if it does not exist, the next one.", missing_line="NEXT_LINE")},
          [("PROG_LIST", "FULL", "No end line")])],
      diff="[[CTRL]] + [[C]] stops the listing; at the end the prompt is {{OK}}.",
      notes="Tokens are printed as their reserved words (04FDH). In a program it ends with a jump to {{OK}}, so it stops the run."),
    E("CLEAR", "STATEMENT", "Clears variables, arrays and strings, restores the DATA pointer and empties the stack.", [
        F(S(K("CLEAR")), actions=[("VAR_CLEAR", "FULL", None)])],
      diff="The program goes on after CLEAR (1.0 returned to {{READY}}); strings are cleared too.",
      notes="Also cancels CONT."),
    E("END", "STATEMENT", "Ends the program and returns to {{OK}}.", [F(S(K("END")), actions=[("FLOW_END", "FULL", None)])],
      diff="Saves the line and the position for CONT; the prompt is {{OK}}.", notes="No message (05E7H)."),
    E("STOP", "STATEMENT", "Stops the program with the message {{BREAK IN n}}; CONT resumes it.", [
        F(S(K("STOP")), actions=[("FLOW_STOP", "FULL", None)])],
      diff="Prints {{BREAK IN n}} and can be continued with CONT (1.0: no message, no CONT).",
      notes="[[CTRL]] + [[C]] typed while a program runs does the same before the next statement."),
    E("CONT", "STATEMENT", "Resumes a program stopped by STOP, END, [[CTRL]] + [[C]] or an empty INPUT.", [
        F(S(K("CONT")), actions=[("FLOW_CONTINUE", "FULL", None)])],
      notes="CN when there is nothing to continue: after an error, after editing the program, after NEW or CLEAR."),
    E("LET", "STATEMENT", "Assigns the value of an expression to a variable or an array element.", [
        F(S(O(K("LET")), SVAR, K("="), P("expression", "ANY_EXPR")),
          {"variable": dict(descr="Numeric or string variable, or an array element; created if new."),
           "expression": dict(descr="Of the same type as the variable (TM otherwise).")},
          [("VAR_LET", "FULL", "LET can be omitted")])],
      diff="Also string variables and multi-dimensional elements."),
    E("PRINT", "STATEMENT", "Prints numbers, strings and spaces on the terminal.", [
        F(S(K("PRINT"), R(C(P("item", "ANY_EXPR"), S(K("TAB("), P("column", "INT_EXPR", att=True), L(")", att=True)),
                            S(K("SPC("), P("count", "INT_EXPR", att=True), L(")", att=True)), L(","), L(";")),
                          min=0, att=True)),
          {"item": dict(descr="Number (a space or `-` before it, a space after it) or string (printed as it is)."),
           "column": dict(descr="Column to move to, 0-255.", conversion="TRUNCATE"),
           "count": dict(descr="Number of spaces, 0-255.", conversion="TRUNCATE")},
          [("IO_PRINT", "FULL", None), ("IO_POSITION", "FULL", "TAB(, SPC( and zones of 14 columns"),
           ("IO_FORMAT", "PARTIAL", "Fixed: 6 digits")],
          descr="`,` moves to the next zone of 14 columns (past column 56 to a new line), `;` joins the items. A `,` or "
                "`;` at the end suppresses the new line.")],
      diff="Strings and string expressions, SPC(; a positive number gets a space instead of a sign; a number that does not "
           "fit on the line starts a new one; the line is 72 columns.",
      notes="After every new line NULL decides how many NUL characters are sent. [[CTRL]] + [[O]] typed at the terminal suppresses "
            "the output until the next [[CTRL]] + [[O]]."),
    E("INPUT", "STATEMENT", "Reads numbers or strings typed at the terminal.", [
        F(S(K("INPUT"), O(S(P("prompt", "STR_LITERAL"), L(";"))), R(SVAR, sep=",", att=True)),
          {"prompt": dict(descr="Text printed before the question mark."),
           "variable": dict(descr="Numeric or string variable, or an array element.")},
          [("IO_INPUT", "FULL", None)])],
      usage="PROGRAM",
      diff="Prompt text, string variables, {{??}} for the rest of the values, {{?REDO FROM START}} and {{?EXTRA IGNORED}}; "
           "refused in direct mode (ID); an empty answer stops the program.",
      notes="Prints {{?}} and a space (after the prompt, if any) and reads a line of up to 71 characters. A string can be typed with or "
            "without quotes. An empty line stops the program like END (CONT resumes it)."),
    E("IF...THEN", "STATEMENT", "If the expression is not 0, goes to a line or executes the rest of the line.", [
        F(S(K("IF"), P("condition", "NUM_EXPR"), O(L(",")), C(S(K("THEN"), C(P("n", "LINE_NUMBER"), P("statement", "STATEMENT"))),
                                                          S(K("GOTO"), P("n", "LINE_NUMBER")))),
          {"condition": dict(descr="Any numeric expression, usually a relation: true when not 0."),
           "n": dict(descr="Line to go to when the condition is true.", missing_line="ERROR"),
           "statement": dict(descr="Executed when the condition is true, with the rest of the line.")},
          [("FLOW_IF", "FULL", "No ELSE")])],
      diff="The condition is any expression; IF...GOTO is accepted; a false condition skips the whole rest of the line "
           "(1.0: only up to the next colon).",
      notes="When the condition is false the rest of the line is skipped like a REM (0787H)."),
    E("RETURN", "STATEMENT", "Returns from the last GOSUB.", [F(S(K("RETURN")), actions=[("FLOW_RETURN", "FULL", None)])],
      diff="Removes the open FOR loops of the subroutine before returning (1.0 gave RG)."),
    E("ON...GOTO", "STATEMENT", "Goes to the n-th line of a list.", [
        F(S(K("ON"), P("index", "INT_EXPR"), K("GOTO"), R(P("n", "LINE_NUMBER"), sep=",")),
          {"index": dict(descr="Position in the list, 0-255; 0 or past the end: the next statement.", conversion="TRUNCATE"),
           "n": LINE2},
          [("FLOW_ON_GOTO", "FULL", None)])],
      diff="The index must be 0-255 (FC otherwise); ON...GOSUB is a statement of its own."),
    E("ON...GOSUB", "STATEMENT", "Calls the subroutine at the n-th line of a list; RETURN comes back after the ON statement.", [
        F(S(K("ON"), P("index", "INT_EXPR"), K("GOSUB"), R(P("n", "LINE_NUMBER"), sep=",")),
          {"index": dict(descr="Position in the list, 0-255; 0 or past the end: the next statement.", conversion="TRUNCATE"),
           "n": LINE2},
          [("FLOW_ON_GOSUB", "FULL", None)])],
      notes="Pushes the same 6-byte GOSUB frame as GOSUB (marker 8CH)."),
    E("FOR...TO...STEP", "STATEMENT", "Starts a loop: the variable goes from the start value to the limit by the step.", [
        F(S(K("FOR"), P("variable", "LOOP_VAR"), K("="), P("start"), K("TO"), P("limit"), O(S(K("STEP"), P("step")))),
          {"variable": dict(descr="Simple numeric variable."), "start": dict(descr="Start value."),
           "limit": dict(descr="Evaluated once."), "step": dict(descr="Evaluated once; 1 if omitted.")},
          [("FLOW_FOR", "FULL", None)])],
      diff="A FOR on a variable whose loop is still open restarts that loop instead of opening a new one.",
      notes="See the control structure FOR: 18-byte frame on the 8080 stack, marker 81H."),
    E("NEXT", "STATEMENT", "Ends a loop: adds the step and repeats while the limit is not passed.", [
        F(S(K("NEXT"), O(R(P("variable", "LOOP_VAR"), sep=","))),
          {"variable": dict(descr="Loop variable; inner loops are closed until its loop is found. With several "
                                  "variables, one loop each.")},
          [("FLOW_NEXT", "FULL", None)])],
      diff="Closes the inner loops until it finds its variable (1.0: FN error); accepts a list `NEXT I,J`."),
    E("DIM", "STATEMENT", "Creates arrays with subscripts from 0 to n in each dimension.", [
        F(S(K("DIM"), R(S(C(P("array", "ARRAY_NAME"), P("array", "STR_ARRAY_NAME")), L("(", att=True),
                          R(P("n", "INT_EXPR"), sep=",", att=True), L(")", att=True)), sep=",")),
          {"array": dict(descr="Numeric or string array."), "n": dict(descr="Highest subscript of a dimension.",
                                                                       conversion="TRUNCATE")},
          [("VAR_DIM", "FULL", None)])],
      diff="Several dimensions and string arrays."),
    E("READ", "STATEMENT", "Assigns the next DATA items to variables.", [
        F(S(K("READ"), R(SVAR, sep=",", att=True)), {"variable": dict(descr="Numeric or string variable.")},
          [("DATA_READ", "FULL", None)])],
      diff="String variables; a DATA item of the wrong kind gives SN reported in the DATA line."),
    E("DATA", "STATEMENT", "Holds numbers and strings for READ; skipped when executed.", [
        F(S(K("DATA"), R(P("value", "STR_DATA"), sep=",", att=True)), {"value": dict(descr="Number or string.")},
          [("DATA_DEFINE", "FULL", None)])],
      diff="Also strings, with or without quotes.", notes="Executed, it skips to the next `:` or the end of the line."),
    E("REM", "STATEMENT", "Comment up to the end of the line.", [
        F(S(K("REM"), O(P("text", "FREE_TEXT"))), {"text": dict(descr="Any text.")}, [("PROG_REM", "FULL", None)])],
      diff="The comment goes to the end of the line (1.0: up to the first colon)."),
    E("DEF FN", "STATEMENT", "Defines a one-line function of one numeric parameter.", [
        F(S(K("DEF"), K("FN"), P("name", "FN_NAME", att=True), L("(", att=True), P("parameter", "FORMAL_VAR", att=True),
            L(")", att=True), K("="), P("expression")),
          {"name": dict(descr="One letter, optionally a second letter or digit."),
           "parameter": dict(descr="Numeric variable that stands for the argument."),
           "expression": dict(descr="Numeric expression, evaluated at each call.")},
          [("FN_DEFINE", "FULL", "One numeric parameter")])],
      usage="PROGRAM", notes="ID in direct mode. See the control structure USER_FUNCTION."),
    E("POKE", "STATEMENT", "Writes a byte into memory.", [
        F(S(K("POKE"), P("address", "INT_EXPR"), L(","), P("value", "INT_EXPR")),
          {"address": dict(descr="0-32767.", conversion="TRUNCATE"), "value": dict(descr="0-255.", conversion="TRUNCATE")},
          [("MEM_POKE", "PARTIAL", "Addresses up to 32767 only")])],
      notes="The address goes through the integer conversion at 0665H, so 32768 and more give FC."),
    E("OUT", "STATEMENT", "Sends a byte to an I/O port.", [
        F(S(K("OUT"), P("port", "INT_EXPR"), L(","), P("value", "INT_EXPR")),
          {"port": dict(descr="0-255.", conversion="TRUNCATE"), "value": dict(descr="0-255.", conversion="TRUNCATE")},
          [("IO_PORT_OUT", "FULL", None)])],
      notes="Self-modifying: the port number is written into an OUT instruction (0FFAH)."),
    E("WAIT", "STATEMENT", "Waits until an I/O port shows given bits.", [
        F(S(K("WAIT"), P("port", "INT_EXPR"), L(","), P("mask", "INT_EXPR"), O(S(L(","), P("invert", "INT_EXPR")))),
          {"port": dict(descr="0-255.", conversion="TRUNCATE"), "mask": dict(descr="Bits tested, 0-255.",
                                                                              conversion="TRUNCATE"),
           "invert": dict(descr="Bits inverted before the test, 0 if omitted.", conversion="TRUNCATE")},
          [("IO_PORT_WAIT", "FULL", None)])],
      notes="Repeats `(INP(port) XOR invert) AND mask` until it is not 0 (1022H)."),
    E("NULL", "STATEMENT", "Sets how many NUL characters follow each new line.", [
        F(S(K("NULL"), P("n", "LINE_NUMBER")), {"n": dict(descr="0 to 70, written in digits.")},
          [("IO_PADDING", "FULL", None)])],
      notes="For slow terminals: the NUL characters give the carriage time to return. The count is kept at 0026H (n + 1); "
            "more than 70 gives SN."),
    E("COS", "FUNCTION", "Cosine of x (radians).", [F(function("COS"), {}, [("MATH_COS", "FULL", None)],
                                                      ret=("FLOAT32", -1, 1))],
      diff="Removed at cold start by the answer `N` to {{WANT SIN-COS-TAN-ATN}}.", notes="FC when removed."),
    E("SIN", "FUNCTION", "Sine of x (radians).", [F(function("SIN"), {}, [("MATH_SIN", "FULL", None)],
                                                    ret=("FLOAT32", -1, 1))],
      diff="Removed at cold start by the answer `N` to {{WANT SIN-COS-TAN-ATN}}.", notes="FC when removed."),
    E("ATN", "FUNCTION", "Arctangent of x, in radians.", [F(function("ATN"), {}, [("MATH_ATN", "FULL", None)], ret=FLOAT)],
      diff="Removed at cold start by the answers `A` and `N` to {{WANT SIN-COS-TAN-ATN}}.", notes="FC when removed."),
    E("TAN", "FUNCTION", "Tangent of x (radians).", [F(function("TAN"), {}, [("MATH_TAN", "FULL", None)], ret=FLOAT)],
      notes="Computed as SIN(x)/COS(x) (1709H). Removed at cold start by the answer `N` to {{WANT SIN-COS-TAN-ATN}}."),
    E("SQR", "FUNCTION", "Square root.", [F(function("SQR"), {"x": dict(descr="0 or more.")}, [("MATH_SQR", "FULL", None)],
                                            ret=FLOAT)],
      notes="Computed as x^0.5 (1512H): a negative argument gives FC like the power."),
    E("RND", "FUNCTION", "Pseudo-random number between 0 and 1.", [
        F(function("RND"), {"x": dict(descr="Greater than 0: the next number; 0: the last number again; negative: a new "
                                            "seed taken from x.")},
          [("RND_VALUE", "FULL", None), ("RND_SEED", "PARTIAL", "With a negative argument")], ret=("FLOAT32", 0, 1))],
      diff="The argument is used: 0 repeats the last number, a negative value reseeds the sequence.",
      notes="Seed at 1693H, multiplier and addend at 1697H and 169BH (the constants of 1.0)."),
    E("USR", "FUNCTION", "Calls a machine code routine through its dispatch entry.", [
        F(function("USR"), {}, [("MEM_CALL", "PARTIAL", "The user must patch the dispatch entry")], ret=FLOAT)],
      diff="The entry to patch is the word at 004FH in the function table (1.0: the jump at 004BH).",
      notes="By default the entry points to the FC error. Argument and result passing are da verificare."),
    E("FRE", "FUNCTION", "Free memory.", [F(function("FRE", "x"), {"x": dict(descr="Number: free memory between the arrays "
                                                                                    "and the stack; string: free string "
                                                                                    "space, after a garbage collection.")},
                                            [("MEM_FREE", "FULL", None)], ret=FLOAT)]),
    E("POS", "FUNCTION", "Column of the terminal head.", [
        F(function("POS", "x"), {"x": dict(descr="Not used.")}, [("IO_POSITION", "PARTIAL", "Reads the column")],
          ret=("FLOAT32", 0, 71))]),
    E("INP", "FUNCTION", "Reads a byte from an I/O port.", [
        F(sfun("INP", [("port", "INT_EXPR")]), {"port": dict(descr="0-255.", conversion="TRUNCATE")},
          [("IO_PORT_IN", "FULL", None)], ret=("FLOAT32", 0, 255))],
      notes="Self-modifying: the port number is written into an IN instruction (0FF2H)."),
    E("PEEK", "FUNCTION", "Reads a byte from memory.", [
        F(sfun("PEEK", [("address", "INT_EXPR")]), {"address": dict(descr="0-32767.", conversion="TRUNCATE")},
          [("MEM_PEEK", "PARTIAL", "Addresses up to 32767 only")], ret=("FLOAT32", 0, 255))]),
    E("LEN", "FUNCTION", "Length of a string.", [
        F(sfun("LEN", [("s", "STR_EXPR")]), {}, [("STR_LEN", "FULL", None)], ret=("FLOAT32", 0, 255))]),
    E("STR$", "FUNCTION", "Number converted to a string, as PRINT writes it.", [
        F(sfun("STR$", [("x", "NUM_EXPR")]), {}, [("STR_FROM_NUM", "FULL", None)], ret=STRF)],
      notes="A positive number keeps its leading space."),
    E("VAL", "FUNCTION", "String converted to a number.", [
        F(sfun("VAL", [("s", "STR_EXPR")]), {}, [("STR_TO_NUM", "FULL", None)], ret=FLOAT)],
      notes="An empty string gives 0."),
    E("ASC", "FUNCTION", "Code of the first character of a string.", [
        F(sfun("ASC", [("s", "STR_EXPR")]), {"s": dict(descr="Not empty (FC).")}, [("STR_CODE", "FULL", None)],
          ret=("FLOAT32", 0, 255))]),
    E("CHR$", "FUNCTION", "One-character string from its code.", [
        F(sfun("CHR$", [("n", "INT_EXPR")]), {"n": dict(descr="0-255.", conversion="TRUNCATE")},
          [("STR_CHR", "FULL", None)], ret=STRF)]),
    E("LEFT$", "FUNCTION", "The first n characters of a string.", [
        F(sfun("LEFT$", [("s", "STR_EXPR"), ("n", "INT_EXPR")]), {"n": dict(descr="1-255 (0 gives FC).",
                                                                             conversion="TRUNCATE")},
          [("STR_SUBSTRING", "FULL", None)], ret=STRF)]),
    E("RIGHT$", "FUNCTION", "The last n characters of a string.", [
        F(sfun("RIGHT$", [("s", "STR_EXPR"), ("n", "INT_EXPR")]), {"n": dict(descr="1-255 (0 gives FC).",
                                                                              conversion="TRUNCATE")},
          [("STR_SUBSTRING", "FULL", None)], ret=STRF)]),
    E("MID$", "FUNCTION", "Part of a string from position p, of length m or to the end.", [
        F(S(K("MID$"), L("(", att=True), P("s", "STR_EXPR", att=True), L(",", att=True), P("p", "INT_EXPR", att=True),
            O(S(L(",", att=True), P("m", "INT_EXPR", att=True))), L(")", att=True)),
          {"p": dict(descr="First character, 1-255 (0 gives FC).", conversion="TRUNCATE"),
           "m": dict(descr="Number of characters, 0-255; to the end if omitted.", conversion="TRUNCATE")},
          [("STR_SUBSTRING", "FULL", None)], ret=STRF)]),
    E("FN", "FUNCTION", "Calls a function defined with DEF.", [
        F(S(K("FN"), P("name", "FN_NAME", att=True), L("(", att=True), P("x", att=True), L(")", att=True)),
          {"name": dict(descr="Name of a defined function (UF otherwise)."), "x": dict(descr="Numeric argument.")},
          [("FN_CALL", "FULL", None)], ret=FLOAT)]),
    E("^", "OPERATOR", "Power.", [
        F(binary("^"), {}, [("OP_POWER", "FULL", None)], assoc=LEFT, prec=8, op="ARITHMETIC", ret=FLOAT)],
      diff="The unary minus now comes after the power: -2^2 = -4 (1.0: 4).",
      notes="Precedence byte 7FH; equal precedences from left to right."),
    E("-", "OPERATOR", "Change of sign and subtraction.", [
        F(S(K("-"), P("a", att=True)), {}, [("OP_NEG", "FULL", None)], prec=7, assoc="NONE", op="UNARY_ARITHMETIC", title="Change of sign",
          ret=FLOAT),
        F(binary("-"), {}, [("OP_SUB", "FULL", None)], assoc=LEFT, prec=5, op="ARITHMETIC", title="Subtraction", ret=FLOAT)],
      diff="The change of sign has precedence 7DH: below the power, above * and /.",
      notes="Precedence bytes: change of sign 7DH, subtraction 79H."),
    E("+", "OPERATOR", "Unary plus, addition and joining of strings.", [
        F(S(K("+"), P("a", att=True)), {}, [("OP_POS", "FULL", None)], prec=7, assoc="NONE", op="UNARY_ARITHMETIC", title="Unary plus", ret=FLOAT),
        F(binary("+"), {}, [("OP_ADD", "FULL", None)], assoc=LEFT, prec=5, op="ARITHMETIC", title="Addition", ret=FLOAT),
        F(S(P("a", "STR_EXPR"), K("+"), P("b", "STR_EXPR")), {}, [("STR_CONCAT", "FULL", None)], assoc=LEFT, prec=5,
          op="STRING", title="Joining strings", ret=STRF)],
      diff="Also joins strings (LS if the result is longer than 255).",
      notes="Unary plus, precedence 7: no effect, the evaluator skips the sign token, so the level cannot be observed; the same as the unary minus by convention [6] @ $0A1F-$0A21."),
    E("*", "OPERATOR", "Multiplication.", [
        F(binary("*"), {}, [("OP_MUL", "FULL", None)], assoc=LEFT, prec=6, op="ARITHMETIC", ret=FLOAT)],
      diff="Same operation; precedence renumbered for the new operators (byte 7BH).", notes="Precedence byte 7BH."),
    E("/", "OPERATOR", "Division.", [
        F(binary("/"), {}, [("OP_DIV", "FULL", None)], assoc=LEFT, prec=6, op="ARITHMETIC", ret=FLOAT)],
      diff="Same operation; precedence renumbered for the new operators (byte 7BH).", notes="Precedence byte 7BH."),
    E("NOT", "OPERATOR", "Bitwise complement of a 16-bit integer.", [
        F(S(K("NOT"), P("a")), {}, [("OP_NOT", "FULL", "Bit by bit: NOT 0 = -1")], assoc="NONE", prec=3, op="BITWISE", ret=FLOAT)],
      notes="The operand is converted to an integer from -32768 to 32767 (FC otherwise); precedence byte 5AH."),
    E("AND", "OPERATOR", "Bitwise AND of two 16-bit integers.", [
        F(binary("AND"), {}, [("OP_AND", "FULL", "Bit by bit")], assoc=LEFT, prec=2, op="BITWISE", ret=FLOAT)],
      notes="With the truth values -1 and 0 it acts as a logical AND. Precedence byte 50H."),
    E("OR", "OPERATOR", "Bitwise OR of two 16-bit integers.", [
        F(binary("OR"), {}, [("OP_OR", "FULL", "Bit by bit")], assoc=LEFT, prec=1, op="BITWISE", ret=FLOAT)],
      notes="Precedence byte 46H, the lowest."),
]
for _op, _act, _sact, _name in (("<", ["OP_LT", "OP_LE", "OP_NE"], ["OP_STR_LT", "OP_STR_LE", "OP_STR_NE"], "Less than"),
                                ("=", ["OP_EQ", "OP_LE", "OP_GE"], ["OP_STR_EQ", "OP_STR_LE", "OP_STR_GE"], "Equal"),
                                (">", ["OP_GT", "OP_GE", "OP_NE"], ["OP_STR_GT", "OP_STR_GE", "OP_STR_NE"], "Greater than")):
    ENTRIES2.append(E(_op, "OPERATOR", f"{_name}: relational sign, gives -1 (true) or 0 (false).", [
        F(binary(_op), {}, [(a, "FULL" if k == 0 else "PARTIAL", None if k == 0 else "Combined with another sign")
                            for k, a in enumerate(_act)], assoc=LEFT, prec=4, op="RELATIONAL", title="Numbers",
          ret=("FLOAT32", -1, 0)),
        F(S(P("a", "STR_EXPR"), K(_op), P("b", "STR_EXPR")), {},
          [(a, "FULL" if k == 0 else "PARTIAL", None if k == 0 else "Combined with another sign")
           for k, a in enumerate(_sact)], assoc=LEFT, prec=4, op="RELATIONAL", title="Strings", ret=("FLOAT32", -1, 0))],
        diff="Works in any expression and gives -1 or 0; also compares strings (1.0: only in IF).",
        notes="The three signs combine in any order; precedence byte 64H (0AC8H)."))

ENTRY_ERRORS2 = {
    "CONT": [EE("CN", "Nothing to continue: after an error, an edit of the program, NEW or CLEAR.")],
    "INPUT": [EE("ID", "INPUT in direct mode."), EE("OM", "No room for a new variable."),
              EE("REDO FROM START", "A value that is not a number."),
              EE("EXTRA IGNORED", "More values than variables.")],
    "DEF FN": [EE("ID", "DEF in direct mode.")],
    "FN": [EE("UF", "The function has not been defined.")],
    "LET": [EE("TM", "The expression is not of the type of the variable."), EE("OM", "No room for a new variable.")],
    "NEXT": [EE("NF", "No FOR frame of that variable on the stack.")],
    "RETURN": [EE("RG", "No GOSUB frame on the stack.")],
    "FOR...TO...STEP": [EE("OM", "No stack room for the 18-byte frame.")],
    "READ": [EE("OD", "No more DATA items."), EE("SN", "A DATA item of the wrong kind (reported in the DATA line).")],
    "DIM": [EE("DD", "The array already exists."), EE("OM", "No room for the array."),
            EE("FC", "A size below 0 or of 32768 and more.")],
    "IF...THEN": [EE("US", "THEN or GOTO is followed by a line that does not exist.")],
    "ON...GOTO": [EE("US", "The selected line does not exist."), EE("FC", "The index is negative or more than 255.")],
    "ON...GOSUB": [EE("US", "The selected line does not exist."), EE("FC", "The index is negative or more than 255.")],
    "NULL": [EE("SN", "More than 70.")],
    "ASC": [EE("FC", "Empty string.")],
    "LEFT$": [EE("FC", "Length 0.")], "RIGHT$": [EE("FC", "Length 0.")], "MID$": [EE("FC", "Position 0.")],
    "SQR": [EE("FC", "Negative argument (computed as x^0.5).")],
    "TAN": [EE("FC", "TAN was removed at cold start (answer `N` to {{WANT SIN-COS-TAN-ATN}})."),
            EE("/0", "COS(x) is 0.")],
    "COS": [EE("FC", "COS was removed at cold start (answer `N`).")],
    "SIN": [EE("FC", "SIN was removed at cold start (answer `N`).")],
    "ATN": [EE("FC", "ATN was removed at cold start (answer A or N).")],
    "USR": [EE("FC", "Always, unless the program has patched the dispatch entry at 004FH.")],
    "^": [EE("FC", "Negative base with a non-integer exponent."), EE("OV", "The result is too large.")],
    "+": [EE("LS", "The joined string is longer than 255 characters.", form=3),
          EE("OS", "No room in the string space for the joined string.", form=3)],
    "NOT": [EE("FC", "The operand is outside -32768 to 32767.")],
    "AND": [EE("FC", "An operand is outside -32768 to 32767.")],
    "OR": [EE("FC", "An operand is outside -32768 to 32767.")],
    "POKE": [EE("FC", "The address is 32768 or more.")],
    "PEEK": [EE("FC", "The address is 32768 or more.")],
    "OUT": [EE("FC", "The port is outside 0-255.")], "INP": [EE("FC", "The port is outside 0-255.")],
    "WAIT": [EE("FC", "The port or the mask is outside 0-255.")],
    "CHR$": [EE("FC", "The code is outside 0-255.")],
    "LEN": [EE("TM", "The argument is a number.")], "VAL": [EE("TM", "The argument is a number.")],
    "STR$": [EE("TM", "The argument is a string.")],
    "STOP": [], "END": [],
}
ENTRY_ERRORS2["NEW"] = [EE("SN", "Anything after the keyword.")]
ENTRY_ERRORS2["CLEAR"] = [EE("SN", "Anything after the keyword.")]
ENTRY_ERRORS2["/"] = [EE("/0", "The divisor is 0."), EE("OV", "The quotient is too large.")]
ENTRY_ERRORS2["*"] = [EE("OV", "The product is too large.")]
ENTRY_ERRORS2 = {k: v for k, v in ENTRY_ERRORS2.items() if v}

NR2 = "Written from the disassembly of 2.0, not run yet."
EXAMPLES2 = {
    "NEW": [X("Erase the program", "10 PRINT 1\nNEW\nLIST", "OK\nOK", NR2)],
    "LIST": [X("List from a line", "10 PRINT 1\n20 PRINT 2\nLIST 20", "20 PRINT 2\nOK", NR2)],
    "CLEAR": [X("CLEAR inside a program", "10 A=5\n20 CLEAR\n30 PRINT A", " 0 ", "The program goes on after CLEAR. " + NR2)],
    "END": [X("End and continue", "10 PRINT 1\n20 END\n30 PRINT 2\nRUN\nCONT", " 1 \nOK\n 2 \nOK", NR2)],
    "STOP": [X("Stop with a message", "10 PRINT 1\n20 STOP\n30 PRINT 2", " 1 \nBREAK IN 20\nOK", NR2)],
    "CONT": [X("Continue after STOP", "10 STOP\n20 PRINT \"GO ON\"\nRUN\nCONT", "BREAK IN 10\nOK\nGO ON\nOK", NR2)],
    "LET": [X("String assignment", "10 A$=\"HELLO\"\n20 LET B=LEN(A$)\n30 PRINT A$;B", "HELLO 5 ", NR2)],
    "PRINT": [X("Strings, numbers and SPC", "10 PRINT \"A\";SPC(3);\"B\"\n20 PRINT -5;5", "A   B\n-5  5 ",
                "A positive number gets a space in place of the sign. " + NR2)],
    "INPUT": [X("Prompt and string", "10 INPUT \"NAME\";N$\n20 PRINT \"HI \";N$\nRUN", "NAME? BOB\nHI BOB",
                "The user types BOB. " + NR2)],
    "IF...THEN": [X("Condition as a value", "10 A=3\n20 IF A THEN PRINT \"TRUE\"", "TRUE", NR2),
           X("A false IF skips the whole line", "10 IF 1=2 THEN PRINT \"A\": PRINT \"B\"\n20 PRINT \"C\"", "C",
             "Unlike 1.0, `PRINT \"B\"` is skipped too. " + NR2)],
    "RETURN": [X("RETURN from inside a loop", "10 GOSUB 100\n20 PRINT \"BACK\"\n30 END\n100 FOR I=1 TO 5\n110 RETURN",
                 "BACK", "RETURN removes the open FOR loop (1.0 gave RG). " + NR2)],
    "ON...GOTO": [X("Choose a line", "10 N=2\n20 ON N GOTO 100,200\n100 PRINT \"ONE\"\n110 END\n200 PRINT \"TWO\"", "TWO", NR2)],
    "ON...GOSUB": [X("Choose a subroutine", "10 ON 2 GOSUB 100,200\n20 END\n100 PRINT \"ONE\":RETURN\n200 PRINT \"TWO\":RETURN", "TWO", NR2)],
    "FOR...TO...STEP": [X("FOR on an open loop restarts it", "10 FOR I=1 TO 2\n20 FOR I=5 TO 6\n30 PRINT I;\n40 NEXT I",
              " 5  6 ", "The second FOR replaces the loop of I instead of opening a new one. " + NR2)],
    "NEXT": [X("Two loops closed at once", "10 FOR I=1 TO 2\n20 FOR J=1 TO 2\n30 PRINT I;J\n40 NEXT J,I",
               " 1  1 \n 1  2 \n 2  1 \n 2  2 ", NR2)],
    "DIM": [X("Two-dimensional array", "10 DIM A(2,3)\n20 A(2,3)=7\n30 PRINT A(2,3)", " 7 ", NR2)],
    "READ": [X("Numbers and strings", "10 READ N$,A\n20 PRINT N$;A\n30 DATA BOB,42", "BOB 42 ", NR2)],
    "DATA": [X("Quoted string with a comma", "10 READ A$\n20 PRINT A$\n30 DATA \"A,B\"", "A,B", NR2)],
    "REM": [X("A comment to the end of the line", "10 REM NOTE: PRINT 1\n20 PRINT 2", " 2 ",
              "Unlike 1.0, `PRINT 1` is part of the comment. " + NR2)],
    "DEF FN": [X("A function of one parameter", "10 DEF FNA(X)=X*X+1\n20 PRINT FNA(3)", " 10 ", NR2)],
    "POKE": [X("Write and read back a byte", "10 POKE 20000,65\n20 PRINT PEEK(20000)", " 65 ",
               "Address 20000 must be free RAM above the program. " + NR2)],
    "OUT": [X("Send a byte to a port", "OUT 255,0", "The byte 0 is sent to port 255; nothing is printed.", NR2)],
    "WAIT": [X("Wait for the console", "WAIT 0,1,1",
               "Waits until bit 0 of port 0 is 0 (inverted by the third value), e.g. a character typed on the 88-SIO.",
               NR2)],
    "NULL": [X("Three NUL characters per new line", "NULL 3", "OK", NR2)],
    "COS": [X("Cosine of 0", "PRINT COS(0)", " 1 ", "Needs `Y` or `A` at {{WANT SIN-COS-TAN-ATN}}. " + NR2)],
    "SIN": [X("Sine of 0", "PRINT SIN(0)", " 0 ", "Needs `Y` or `A` at {{WANT SIN-COS-TAN-ATN}}. " + NR2)],
    "ATN": [X("Arctangent of 0", "PRINT ATN(0)", " 0 ", "Needs `Y` at {{WANT SIN-COS-TAN-ATN}}. " + NR2)],
    "TAN": [X("Tangent of 0", "PRINT TAN(0)", " 0 ", NR2)],
    "SQR": [X("Square root", "PRINT SQR(16)", " 4 ", "Computed as 16^0.5: the last digit may differ. " + NR2)],
    "RND": [X("Repeat the last number", "10 A=RND(1)\n20 PRINT A=RND(0)", "-1 ", "RND(0) gives the last number again. " + NR2)],
    "USR": [X("USR without a routine", "PRINT USR(0)", "?FC ERROR", "No ` IN n` in direct mode. " + NR2)],
    "FRE": [X("Free memory and string space", "PRINT FRE(0);FRE(\"\")",
              "Two numbers: free bytes between the arrays and the stack, then the free string space.", NR2)],
    "POS": [X("Column after a text", "PRINT \"ABC\";POS(0)", "ABC 3 ", NR2)],
    "INP": [X("Read the console status port", "PRINT INP(0)", "The byte read from port 0, e.g. ` 129 `.", NR2)],
    "PEEK": [X("First byte of BASIC", "PRINT PEEK(0)", " 243 ", "Address 0 holds DI (F3H). " + NR2)],
    "LEN": [X("Length of a string", "PRINT LEN(\"ALTAIR\")", " 6 ", NR2)],
    "STR$": [X("Number to string", "10 A$=STR$(42)\n20 PRINT LEN(A$)", " 3 ", "The leading space counts. " + NR2)],
    "VAL": [X("String to number", "PRINT VAL(\"12\")+1", " 13 ", NR2)],
    "ASC": [X("Code of a letter", "PRINT ASC(\"A\")", " 65 ", NR2)],
    "CHR$": [X("Letter from its code", "PRINT CHR$(66)", "B", NR2)],
    "LEFT$": [X("First characters", "PRINT LEFT$(\"ALTAIR\",3)", "ALT", NR2)],
    "RIGHT$": [X("Last characters", "PRINT RIGHT$(\"ALTAIR\",3)", "AIR", NR2)],
    "MID$": [X("Middle characters", "PRINT MID$(\"ALTAIR\",2,3)", "LTA", NR2)],
    "FN": [X("Undefined function", "10 PRINT FNB(1)", "?UF ERROR IN 10", NR2)],
    "^": [X("Unary minus after the power", "PRINT -2^2", "-4 ", "1.0 printed 4. " + NR2)],
    "-": [X("Change of sign", "A=5\nPRINT -A", "-5 ", NR2, form=1), X("Subtraction", "PRINT 10-4", " 6 ", NR2, form=2)],
    "+": [X("Unary plus", "PRINT +5", " 5 ", NR2, form=1), X("Addition", "PRINT 2+3", " 5 ", NR2, form=2),
          X("Joining strings", "PRINT \"AL\"+\"TAIR\"", "ALTAIR", NR2, form=3)],
    "*": [X("Multiplication", "PRINT 6*7", " 42 ", NR2)],
    "/": [X("Division", "PRINT 7/2", " 3.5 ", NR2), X("Division by zero", "PRINT 1/0", "?/0 ERROR", NR2)],
    "NOT": [X("Complement", "PRINT NOT 0", "-1 ", NR2)],
    "AND": [X("Bits in common", "PRINT 12 AND 10", " 8 ", NR2)],
    "OR": [X("Bits of either", "PRINT 12 OR 10", " 14 ", NR2)],
    "<": [X("Relation as a value", "PRINT 2<3;3<2", "-1  0 ", NR2, form=1),
          X("String comparison", "PRINT \"A\"<\"B\"", "-1 ", NR2, form=2)],
    "=": [X("Equal as a value", "PRINT 4=4", "-1 ", NR2, form=1), X("Equal strings", "PRINT \"AB\"=\"AB\"", "-1 ", NR2, form=2)],
    ">": [X("Greater than as a value", "PRINT 5>2", "-1 ", NR2, form=1),
          X("Greater string", "PRINT \"B\">\"A\"", "-1 ", NR2, form=2)],
}



def character_code_rows2(layer_id, base_id):
    """00H-1FH and 7DH-7FH: the line editor of 2.0 ignores them (REPLACE of the rows of 1.0, ADD for the others)."""
    for code in list(range(0, 32)) + [125, 126, 127]:
        r = dict(id=base_id + code, layer_id=layer_id, code=code, evidence=EVIDENCE)
        if code in BASIC_CODES_1:
            r.update(operation="REPLACE", redefines_id=ID + 1000 + code)
        if code == 13:
            r.update(kind="CONTROL", action="Ends the input line",
                     notes="On output CR, LF and the NUL characters set by NULL.")
        elif code == 3:
            r.update(kind="CONTROL", name="CTRL + C", action="Stops the running program",
                     notes="Checked before every statement and while listing; the program stops with {{BREAK IN n}}. The name: [9] p. 42.")
        elif code == 15:
            r.update(kind="CONTROL", name="CTRL + O", action="Switches the output off and on", notes="The output flag is at 020FH. The name: [9] p. 42.")
        elif code == 7:
            r.update(kind="CONTROL", action="Rings the bell",
                     notes="Sent when the input line is full (71 characters).")
        else:
            r.update(kind="UNUSED", unused_behaviour="NOTHING", notes="Ignored by the line editor: not echoed, not stored.")
        yield r


def tty_key_rows2(layer_id, machine_id):
    """REPLACE of the ASR-33 key rows whose note about BASIC changes in 2.0 (control codes)."""
    rows = []
    for k, r in enumerate(tty_key_rows(layer_id, machine_id)):
        code = r["code"]
        if code is None or not (code < 0x20 or code >= 0x7D) or code == 0x0D:
            continue
        r = dict(r)
        base = re.split(r"\s?BASIC:", r["notes"])[0].strip()
        extra = {0x03: "BASIC 2.0: stops the running program.", 0x0F: "BASIC 2.0: switches the output off and on."}.get(
            code, "BASIC 2.0: ignored by the line editor.")
        r.update(id=ID + 3500 + k, notes=base + " " + extra, operation="REPLACE", redefines_id=ID + 3000 + k)
        rows.append(r)
    return rows


LAYER_TABLES2 = [
    ("EDITING", "COMPLETE", "Same as 1.0: no editor; read in the input routine [6]."),
    ("DEVICE_CODES", "NOT_APPLICABLE", "No statement addresses a device by name or number: there are no file or tape statements, and OUT, INP and WAIT take an I/O port number, not a device code [6]."),
    ("CHARACTER_CODES", "COMPLETE", "The line editor of 2.0 ignores the codes 00H-1FH and 7DH-7FH, except 03H, 07H, 0DH and 0FH [6]."),
    ("KEYBOARD_CODES", "COMPLETE", "The ASR-33 keyboard of 1.0; the rows of the control codes are replaced for their role "
                                   "in 2.0."),
    ("CONTROL_STRUCTURES", "PARTIAL", "FOR, GOSUB and the user function (DEF FN), read from the disassembly [6]; not tested."),
    ("ERRORS", "COMPLETE", "18 codes in the table at 01A2H; printed as `?` + code + ` ERROR`, plus ` IN n` when a program "
                           "runs, then {{OK}}. BREAK, REDO FROM START and EXTRA IGNORED are printed by their own routines. "
                           "No statement traps errors (INFERRED from the list of statements). "
                           "Every code is raised somewhere in the code; descriptions from the conditions."),
    ("OPERATOR_PRECEDENCE", "COMPLETE", "Table at 0079H: ^ 7FH, change of sign 7DH, * / 7BH, + - 79H, relational 64H, NOT "
                                        "5AH, AND 50H, OR 46H; equal precedences from left to right."),
    ("VARIABLE_LAYOUT", "COMPLETE", "Read from the disassembly [6] @ $0B24; @ $0C4C-$0D25; @ $0D73 (PTRGET, arrays, strings)."),
    ("PROGRAM_LAYOUT", "COMPLETE", "As in 1.0, with line numbers up to 65529."),
]
OPEN_QUESTIONS2 = [
    "Whether FNA and the numeric variable A share the same slot (the ORI 80H at 0C42H seems to be lost): test on an "
    "emulator.",
    "Which revision of the 88-SIO matches each setting of bit 6 of the front-panel switches at cold start.",
    "The 4K version of 2.0 has no known tape: not entered.",
]
REFERENCES2 = [("DEF FN", "FN", "SEE_ALSO"), ("CONT", "STOP", "SEE_ALSO"), ("PEEK", "POKE", "SEE_ALSO"),
               ("INP", "OUT", "SEE_ALSO"), ("LEFT$", "MID$", "SEE_ALSO"), ("ASC", "CHR$", "SEE_ALSO")]

STRUCTURES2 = [
    dict(code="FOR_NEXT", name="FOR...NEXT loop", kind="FOR",
         description="Counted loop with a control variable.",
         parts=[(1, "OPEN", ["FOR...TO...STEP"], 0, 0), (2, "CLOSE", ["NEXT"], 0, 0)]),
    dict(code="GOSUB_RETURN", name="GOSUB...RETURN subroutine call", kind="GOSUB",
         description="Subroutine call: jumps to a routine and comes back after the call.",
         parts=[(1, "OPEN", ["GOSUB", "ON...GOSUB"], 0, 0), (2, "CLOSE", ["RETURN"], 0, 0)]),
]

L2 = dict(
    layer=LAYER2, src=SRC_LST2,
    character_codes=lambda lid: list(character_code_rows2(lid, ID + 1200)),
    key_codes=lambda lid: tty_key_rows2(lid, MACHINE["id"]),
    data_types=DATA_TYPES2, variable_kinds=VARIABLE_KINDS2, variable_layouts=VARIABLE_LAYOUTS2,
    parameter_kinds=PARAMETER_KINDS2, memory_areas=MEMORY_AREAS2, memory_pointers=MEMORY_POINTERS2,
    pointer_removes=POINTER_REMOVES2, program_layout=PROGRAM_LAYOUT2, tables=LAYER_TABLES2,
    errors=[(c, n, m, d) for c, n, m, d in ERRORS2_ALL], error_removes=ERROR_REMOVES2,
    error_rules=ERROR_RULES2, control_structures=CONTROL_STRUCTURES2, features=FEATURES2,
    keywords=KEYWORDS2, keyword_removes=["SCRATCH"], keyword_note=KEYWORD_TABLE_NOTE2,
    entries=ENTRIES2, entry_errors=ENTRY_ERRORS2, examples=EXAMPLES2, structures=STRUCTURES2,
    open_questions=OPEN_QUESTIONS2, references=REFERENCES2)

LAYER_SPECS.append(L2)
DIALECTS.append((DIALECT2, [LAYER, LAYER2]))
MEDIUMS[DIALECT2["code"]] = MEDIUM2


if __name__ == "__main__":
    target = os.path.join(os.path.dirname(os.path.abspath(__file__)), "altair.sql")
    with open(target, "w", encoding="utf-8") as f:
        f.write(generate())
    print(f"written {target}")
