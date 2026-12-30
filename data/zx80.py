"""BASIC 2 BASIC - data source for Sinclair ZX80 BASIC (4K).

Generates data/zx80.sql:   python data/zx80.py

Syntax trees are written with a few functions:
    S(...)  sequence          C(...)  choice            O(x)  optional
    R(x, sep=",", min=1)      repeat
    K("PRINT")  keyword       L(",")  literal           P("name", "NUM_EXPR")  parameter
The second argument of P is the parameter type (PARAMETER_KINDS, default
NUM_EXPR). A parameter that accepts several types is written as a choice of
P with the same name: C(P("x", "NUM_VAR"), P("x", "STR_VAR")).
Common options: att=True (attached to the previous item), meaning="...".

original_syntax holds the headings of appendix II, section 3, of the
manual (None where the manual has none).

Sources: [1] H. Davenport, "Sinclair ZX80 Operating Manual", 2nd ed., 1980
(chapters 3-14, appendices I-III); [2] G. Wearmouth, "An Assembly Listing
of the ROM of the Sinclair ZX80"; [3] Wikipedia, "ZX80 character set".
"""

import os
import sys

# ---------------------------------------------------------------------
# References to the base data (data/base.sql)
# ---------------------------------------------------------------------
TYPE_CLASS = {"NUMERIC": 1, "INTEGER": 2, "REAL": 3, "STRING": 4, "ANY": 5, "BOOLEAN": 6}
CATEGORY = {"STATEMENT": 1, "FUNCTION": 3, "OPERATOR": 4, "SYSTEM_VARIABLE": 5, "RESERVED_VARIABLE": 6}


def category_id(cat):
    """The category COMMAND is no longer used (2026-11-27): an entry written here as a COMMAND is
    stored as a STATEMENT with usage_mode DIRECT (see usage_mode())."""
    return CATEGORY["STATEMENT" if cat == "COMMAND" else cat]


def usage_mode(e, explicit=None):
    """entry.usage_mode: an explicit value, else DIRECT for the entries written as COMMAND, else not known."""
    return explicit or e.get("usage") or ("DIRECT" if e["cat"] == "COMMAND" else None)
OPERATOR_CLASS = {"ARITHMETIC": 1, "BITWISE": 2, "CONDITIONAL": 3, "LOGICAL": 4, "INDIRECTION": 5,
                  "RELATIONAL": 6, "STRING": 7, "GROUPING": 8, "UNARY_ARITHMETIC": 9, "FUNCTION_CALL": 10}

# ---------------------------------------------------------------------
# Dialect identity
# ---------------------------------------------------------------------
MACHINE = dict(id=1, source_block=0, test_means="EMULATOR", code="ZX80", name="Sinclair ZX80", manufacturer="Science of Cambridge (Sinclair)",
               char_encoding="PROPRIETARY",
               # Basic facts of the machine page. Graphics = pseudo-graphic text characters (blocks), as with the
               # SAA5050 or the MC6847 text modes: the display is text only (decision of the user, 2026-12-05).
               video_kind="TERMINAL_BW", video_graphics="TEXT_ONLY", video_provided="NATIVE", sound_kind="NONE",
               year=1980, cpu="Z80A (NEC µPD780C-1), 3.25 MHz",
               notes="1 KB of RAM as standard. The ZX81 8K ROM was available as an upgrade: it is a different dialect.")
# Explicit ids of the rows that used to be autoincrement: block 0, range 90001-99999 (above the autoincrement rows of the other chats).
ZX80_ID_BASE = 90000
DIALECT = dict(id=1, source_block=0, code="SINCLAIR_ZX80_4K", name="Sinclair ZX80 BASIC", version="(4K)",
               author="John Grant (Nine Tiles)", year=1980,
               description="The 4K integer BASIC of the Sinclair ZX80, 1980: numbers are 16-bit integers, strings have one-letter names and whole keywords are typed with one key.",
               notes="Integer-only BASIC: numbers are 16-bit signed integers and there is no floating point.")
LAYER = dict(id=1, code="ZX80_4K_core", name="Sinclair ZX80 BASIC (4K)", kind="CORE", year=1980, control_name_fallback="NONE")

SOURCES = [
    (1, "Sinclair ZX80 Operating Manual - A Course in BASIC Programming", "Hugo Davenport",
     "Science of Cambridge Ltd", 1980, "MANUAL", None, "Second edition"),
    (2, "An Assembly Listing of the ROM of the Sinclair ZX80", "Geoff Wearmouth",
     None, 2002, "LISTING", None,
     "Commented disassembly of the 4K ROM, kept locally (no address recorded); file Sinclair-ZX80.asm md5 50e1e1891c9ec7981ba7bcf4024d8f24; assembled it equals the ROM image"),
    (3, "ZX80 character set", "Wikipedia", None, None, "WEB",
     "https://en.wikipedia.org/wiki/ZX80_character_set", None),
    (5, "ZX80 ROM image (zx80.rom)", "Sinclair (ROM of the machine)", "EightyOne and ZEsarUX emulators (identical files)", None, "OTHER", None,
     "4096 bytes, md5 e03bd725f98be45aac39c85f7fd41ce4; files tools/emulators/external/EightyOne/ROMs/zx80.rom and tools/emulators/external/ZEsarUX/zx80.rom (not published). The listing assembled with tools/z80/asm_z80.py equals it byte by byte; the char-set table is at $0E00"),
    (4, "Sinclair ZX80 (photograph of the keyboard)", "Sinclair Collection Site", None, None, "IMAGE",
     "https://www.sinclaircollection.site/?page_id=1477",
     "Photograph of the ZX80 with its keyboard (original file 000zx80uk.jpg), kept as data/sources/zx80/zx80_keyboard.jpg "
     "(local file, not published). Legends and positions of the keys are read from it."),
]

SYS_NOTE_LIST = (" It is a system command: in a program it is executed and the run then stops, with no report.")
SYS_NOTE_SAVE = SYS_NOTE_LIST
SYS_NOTE_LOAD = SYS_NOTE_LIST

# Keyboard matrix of the ZX80: (x = bit 0-4 of the port byte, y = half-row 0-7 from port $FEFE to $7FFE, key legend, code unshifted,
# code with SHIFT, what SHIFT gives). From MAIN-KEYS of the ROM listing [2]; the SHIFT key itself is x=0 y=0 and is not in the table.
KEY_MATRIX = [
    (1, 0, 'Z', 0x3F, 0x0E, "':'"),
    (2, 0, 'X', 0x3D, 0xD7, "';'"),
    (3, 0, 'C', 0x28, 0x0F, "'?'"),
    (4, 0, 'V', 0x3B, 0xDF, "'/'"),
    (0, 1, 'A', 0x26, 0x09, 'mosaic $09'),
    (1, 1, 'S', 0x38, 0x08, 'mosaic $08'),
    (2, 1, 'D', 0x29, 0x06, 'mosaic $06'),
    (3, 1, 'F', 0x2B, 0x07, 'mosaic $07'),
    (4, 1, 'G', 0x2C, 0x0B, 'mosaic $0B'),
    (0, 2, 'Q', 0x36, 0x02, 'mosaic $02'),
    (1, 2, 'W', 0x3C, 0x03, 'mosaic $03'),
    (2, 2, 'E', 0x2A, 0x04, 'mosaic $0A'),
    (3, 2, 'R', 0x37, 0x05, 'mosaic $04'),
    (4, 2, 'T', 0x39, 0x0A, 'mosaic $05'),
    (0, 3, '1', 0x1D, 0xDB, "'NOT'"),
    (1, 3, '2', 0x1E, 0xE0, "'AND'"),
    (2, 3, '3', 0x1F, 0xD5, "'THEN'"),
    (3, 3, '4', 0x20, 0xD6, "'TO'"),
    (4, 3, '5', 0x21, 0x72, 'cursor left'),
    (0, 4, '0', 0x1C, 0x77, '[ RUBOUT ]'),
    (1, 4, '9', 0x25, 0x74, '[ HOME ]'),
    (2, 4, '8', 0x24, 0x73, 'cursor right'),
    (3, 4, '7', 0x23, 0x70, 'cursor up'),
    (4, 4, '6', 0x22, 0x71, 'cursor down'),
    (0, 5, 'P', 0x35, 0xDE, "'*'"),
    (1, 5, 'O', 0x34, 0xD9, "')'"),
    (2, 5, 'I', 0x2E, 0xDA, "'('"),
    (3, 5, 'U', 0x3A, 0x0D, "'$'"),
    (4, 5, 'Y', 0x3E, 0x01, '\'"\''),
    (0, 6, 'NEWLINE', 0x76, 0x75, '[ EDIT ]'),
    (1, 6, 'L', 0x31, 0xE3, "'='"),
    (2, 6, 'K', 0x30, 0xDD, "'+'"),
    (3, 6, 'J', 0x2F, 0xDC, "'-'"),
    (4, 6, 'H', 0x2D, 0xE2, "'**'"),
    (0, 7, 'SPACE', 0x00, 0x0C, 'uk currency symbol'),
    (1, 7, '.', 0x1B, 0xD8, "','"),
    (2, 7, 'M', 0x32, 0xE4, "'>'"),
    (3, 7, 'N', 0x33, 0xE5, "'<'"),
    (4, 7, 'B', 0x27, 0xE1, "'OR'"),
]



# Photograph of the keyboard (source 4, zx80_keyboard.jpg): four rows; units of one key (107 pixels in the picture), steps of
# a quarter unit. Measured on the keycaps (left edge): the second row starts at 0.5, the third at 0.75, the SHIFT row at 0.25.
LAYOUT_ROWS = [
    (0, 0, ["1", "2", "3", "4", "5", "6", "7", "8", "9", "0"]),
    (0.5, 1, ["Q", "W", "E", "R", "T", "Y", "U", "I", "O", "P"]),
    (0.75, 2, ["A", "S", "D", "F", "G", "H", "J", "K", "L", "NEWLINE"]),
    (0.25, 3, ["SHIFT", "Z", "X", "C", "V", "B", "N", "M", ".", "SPACE"]),
]
LAYOUT = {key: (x0 + i, y) for x0, y, keys in LAYOUT_ROWS for i, key in enumerate(keys)}
LAYOUT["NEWLINE"] = (9.75, 2)


def shift_note(code, what):
    """Note of a key in the SHIFT plane, from the label in the ROM listing."""
    if 0x02 <= code <= 0x0B:
        return "Graphic character."
    if code == 0x0C:
        return "UK currency symbol (pound sign)."
    if 0x70 <= code <= 0x77:
        return "Editing key: %s." % what.strip("[] ").lower()
    return None


def zx80_key_rows(keyword_id):
    """key_code rows. Planes: 'K mode' and 'L mode' (unshifted: the system decides which one applies, from the point of the line
    where the cursor is; they differ only for the 26 letter keys, which in K mode enter a keyword) and 'SHIFT' (the same in both modes).
    A key with the same code in K and L has one row without plane. hw_x/hw_y: the matrix as the ROM reads it (see KEY_MATRIX)."""
    by_token = {tok: text for text, tok, _ in KEYWORDS if tok}
    kid = lambda code: keyword_id[by_token["%02X" % code]] if "%02X" % code in by_token else None
    rows = [dict(key="SHIFT", modifier=None, code=None, keyword_id=None, hw_x=0, hw_y=0, is_modifier=1, decoded_by="ROM",
                 notes="Bit 0 of the first half-row (port $FEFE). The routine folds it into the result: it selects the second half of the "
                       "key table. [2] @ $013F; @ $006C")]
    for x, y, legend, plain, shifted, what in KEY_MATRIX:
        base = dict(key=legend, hw_x=x, hw_y=y, is_modifier=0, decoded_by="ROM")
        if 0x26 <= plain <= 0x3F:        # letter key
            k_code = plain + 0xC0
            k_word = kid(k_code)
            rows.append(dict(base, modifier=None, plane_state="L_MODE", code=plain, keyword_id=None, notes=None))
            rows.append(dict(base, modifier=None, plane_state="K_MODE", code=k_code, keyword_id=k_word,
                             notes=None))
        else:
            note = {0x76: "NEWLINE: ends and enters the line.", 0x00: "Space."}.get(plain)
            rows.append(dict(base, modifier=None, code=plain, keyword_id=kid(plain), notes=note))
        rows.append(dict(base, modifier="SHIFT", code=shifted, keyword_id=kid(shifted),
                         notes=shift_note(shifted, what)))
    for r in rows:
        r["layout_x"], r["layout_y"] = LAYOUT[r["key"]]
        r["is_keycap"] = 1 if r["modifier"] is None and r.get("plane_state") in (None, "L_MODE") else 0
    return rows


DATA_TYPES = [
    # id, code, name, suffix, class, minimum, maximum, bytes, notes
    (1, "INT16", "Integer", None, "INTEGER", -32768, 32767, 2,
     "The only numeric type."),
    (2, "STRING", "String", "$", "STRING", None, None, None,
     "Any length, including empty, limited only by memory. The character with code 1 acts as terminator."),
]

# Closed lists of the feature values (data/base.sql, feature_value): the CODE is written in feature.value.
FEATURE_CODE = {
    ("MULTIPLE_STATEMENTS", "No"): ["NO"], ("STATEMENT_SEPARATOR", "None"): ["NONE"], ("LET", "Mandatory"): ["MANDATORY"],
    ("INTEGER_CONVERSION", "Truncation towards zero"): ["NOT_STATED"],
    ("FOR_RUNS_ONCE", "Yes"): ["YES"], ("FOR_VARIABLE_CHANGEABLE", "Yes"): ["YES"],
    ("MODAL_KEYBOARD", "Yes"): ["KEY_ENTERS_KEYWORD", "TYPED_IN_FULL"], ("VARIABLE_TAB_STOPS", "No"): ["NO"],
    ("DIM_REQUIREMENT", "Always"): ["ALWAYS"], ("STRINGS_AS_ARRAYS", "No"): ["NO"], ("SHARED_NAME_SPACE", "No"): ["NO"],
    ("STRING_STORAGE", "Dynamic"): ["DYNAMIC"], ("FOR_STEP", "No"): ["NO"], ("NEXT_VARIABLE", "Required"): ["REQUIRED"],
    ("FOR_LIMIT_EVALUATED", "Once, at FOR"): ["ONCE_AT_FOR"], ("FOR_VALUE_AFTER_LOOP", "Limit + 1"): ["FIRST_PAST_LIMIT"],
    ("FOR_NESTING_CHECK", "No"): ["NO"], ("FOR_REENTRY", "Restarts the loop"): ["RESTARTS"],
    ("GOSUB_NESTING", "Yes"): ["YES"], ("GOSUB_RECURSION", "Yes"): ["YES"], ("RELATIONAL_COMPOUND", "None"): ["NONE"],
    ("RELATIONAL_REVERSED", "Not applicable"): ["NOT_APPLICABLE"], ("DEFAULT_NUMERIC_TYPE", "16-bit integer"): ["INTEGER_16"],
    ("TYPE_DECLARATION", "None"): ["NONE"], ("MIXED_NUMERIC_MODES", "Not applicable"): ["NOT_APPLICABLE"],
}
# Features a source states (manual or ROM listing [2]); the others are deduced from the listing or an emulator run (INFERRED).
FEATURE_MANUAL = {"MODAL_KEYBOARD", "LET", "STATEMENT_SEPARATOR", "MULTIPLE_STATEMENTS", "DEFAULT_NUMERIC_TYPE", "TYPE_DECLARATION",
                  "RELATIONAL_COMPOUND", "STRING_TERMINATOR", "MIXED_NUMERIC_MODES"}

# Features: answers to the catalogue in data/base.sql (feature_kind).
# code, value, verified, notes. verified=False when the answer is not certain.
# All verified by the editor on 2026-11-21.
FEATURES = [
    ("LINE_NUMBERS", "1-9999", True,
     "Line 0 is not stored: what follows the number runs as a direct command (`0 PRINT 1` prints {{1}} and ends with report {{0/-2}}). "
     "A number above 9999 (e.g. `10000 PRINT 1`) is rejected by the syntax check (run on an emulator with the ROM)."),
    ("MULTIPLE_STATEMENTS", "No", True, None),
    ("STATEMENT_SEPARATOR", "None", True, None),
    ("LET", "Mandatory", True, "Every statement starts with a keyword."),
    ("TRUE_VALUE", "-1", True, None),
    ("FALSE_VALUE", "0", True, None),
    ("TRUTH_TEST", "NONZERO", True, "AND, OR and NOT work bit by bit: NOT 1 = -2, which is true."),
    ("INTEGER_CONVERSION", "Truncation towards zero", True, "There are no floating-point values: no parameter ever receives one."),
    ("FOR_RUNS_ONCE", "Yes", True, None),
    ("FOR_VARIABLE_CHANGEABLE", "Yes", True, None),
    ("MODAL_KEYBOARD", "Yes", True,
     "With the K cursor a key enters the whole keyword; functions are typed letter by letter."),
    ("TAB_ZONE_WIDTH", "8 columns", True, None),
    ("VARIABLE_TAB_STOPS", "No", True, None),
    ("ARRAY_BASE", "0", True, None),
    ("DIM_REQUIREMENT", "Always", False, None),
    ("MAX_ARRAY_DIMENSIONS", "1", False, None),
    ("STRINGS_AS_ARRAYS", "No", False, None),
    ("SHARED_NAME_SPACE", "No", False, "An array can have the same name as a variable: they are different variables."),
    ("STRING_STORAGE", "Dynamic", False, "The empty string is allowed; there is no DIM for strings."),
    ("STRING_TERMINATOR", "Code 1", False, "The empty string is just the terminator."),
    ("FOR_STEP", "No", True, None),
    ("NEXT_VARIABLE", "Required", True, None),
    ("FOR_LIMIT_EVALUATED", "Once, at FOR", True, "The limit is stored in the loop variable when FOR runs."),
    ("FOR_VALUE_AFTER_LOOP", "Limit + 1", True, None),
    ("FOR_NESTING_CHECK", "No", True, "NEXT looks only at the variable it names; the nesting of loops is not checked."),
    ("FOR_REENTRY", "Restarts the loop", True, "A second FOR on the same letter rewrites the same variable (value, limit and line)."),
    ("GOSUB_NESTING", "Yes", True, None),
    ("GOSUB_RECURSION", "Yes", True, None),
    ("RELATIONAL_COMPOUND", "None", False, "Only `=`, `>` and `<` exist."),
    ("RELATIONAL_REVERSED", "Not applicable", False, None),
    ("DEFAULT_NUMERIC_TYPE", "16-bit integer", False, None),
    ("TYPE_DECLARATION", "None", False, None),
    ("MIXED_NUMERIC_MODES", "Not applicable", False, None),
]

# Loops and subroutines in memory (ROM listing [2]: FOR L08C4, NEXT L08F9, GOSUB L0943, RETURN L0965).
# kind, storage, location, frame_size, depth_limit, max_depth, overflow, underflow, variable_kind, description, fields
CONTROL_STRUCTURES = [
    ("FOR", "VARIABLES_AREA", "In the variables area: the loop variable itself.", 7, None, None, "OUT_OF_MEMORY",
     "NEXT_WITHOUT_FOR", "LOOP_CONTROL",
     "There is no loop stack. FOR turns the variable into a loop variable (bit 7 of the letter byte set: pattern 111xxxxx) "
     "holding the current value, the limit and the line to go back to. If the letter was already a plain variable, FOR "
     "makes room for 4 more bytes. NEXT finds the variable, reports 1 (NEXT without FOR) when bit 7 is not set, adds 1, "
     "compares with the limit and goes back to the stored line while the limit is not exceeded. The body always runs "
     "at least once.",
     [("Value", 1, 2, "LITTLE", "Current value of the counter."),
      ("Limit", 3, 2, "LITTLE", "Limit given after TO."),
      ("Line", 5, 2, "LITTLE", "Line after the FOR line, where NEXT goes back (PPC+1).")]),
    ("GOSUB", "MACHINE_STACK", "The Z80 stack, below the return address of the command routine.", 2, "MEMORY", None,
     "OUT_OF_MEMORY", "RETURN_WITHOUT_GOSUB", None,
     "GOSUB pushes the number of the next line (a line holds one statement) and goes to the line; it then checks that 6 "
     "bytes are free (TEST-ROOM), otherwise reports 4. RETURN pops the number: if its high byte is $3F (the marker "
     "pushed at start-up) it reports 7, otherwise it goes to that line. Only memory limits the depth. CLEAR and RUN "
     "do not empty the stack.",
     [("Return line", 0, 2, "LITTLE", "Line number to go back to.")]),
]

ERRORS = [
    # code, number, description
    ("OK", 0, "No error: command executed, end of program, [[BREAK]] pressed, or GO TO a line beyond the end of the program."),
    ("NEXT_WITHOUT_FOR", 1, "NEXT with a variable that is not the counter of an active FOR loop."),
    ("VARIABLE_NOT_FOUND", 2, "Undefined variable (also an array that has not been dimensioned)."),
    ("SUBSCRIPT_OUT_OF_RANGE", 3, "Array subscript out of range, or error while computing the subscript."),
    ("OUT_OF_MEMORY", 4, "Out of memory for a new variable, a longer string or the screen."),
    ("SCREEN_FULL", 5, "No more room on the screen (PRINT)."),
    ("OVERFLOW", 6, "Result outside the range from -32768 to 32767."),
    ("RETURN_WITHOUT_GOSUB", 7, "RETURN without a matching GO SUB."),
    ("INPUT_AS_COMMAND", 8, "INPUT can only be used in a program."),
    ("STOP", 9, "STOP statement executed; CONTINUE resumes from the next line."),
]

# Errors given by every entry with a parameter of a kind, an action or an
# operator class: selector, value, error code, cause, verified.
# Proposed by Claude, verified against the ROM listing [2] on 2026-11-28 (ERROR-02 variable not found, ERROR-03 subscript, ERROR-06 overflow).
EXPR_VARIABLE = "A variable in the expression is not defined."
EXPR_SUBSCRIPT = "An array element in the expression has a subscript out of range."
EXPR_OVERFLOW = "A calculation in the expression goes outside the range from -32768 to 32767."
ERROR_RULES = [
    ("PARAMETER_KIND", "NUM_EXPR", "VARIABLE_NOT_FOUND", EXPR_VARIABLE, True),
    ("PARAMETER_KIND", "NUM_EXPR", "SUBSCRIPT_OUT_OF_RANGE", EXPR_SUBSCRIPT, True),
    ("PARAMETER_KIND", "NUM_EXPR", "OVERFLOW", EXPR_OVERFLOW, True),
    ("PARAMETER_KIND", "LINE_NUM", "VARIABLE_NOT_FOUND", EXPR_VARIABLE, True),
    ("PARAMETER_KIND", "LINE_NUM", "SUBSCRIPT_OUT_OF_RANGE", EXPR_SUBSCRIPT, True),
    ("PARAMETER_KIND", "LINE_NUM", "OVERFLOW", EXPR_OVERFLOW, True),
    ("PARAMETER_KIND", "STR_EXPR", "VARIABLE_NOT_FOUND", EXPR_VARIABLE, True),
    ("PARAMETER_KIND", "STR_EXPR", "SUBSCRIPT_OUT_OF_RANGE", EXPR_SUBSCRIPT, True),
    ("PARAMETER_KIND", "STR_EXPR", "OVERFLOW", EXPR_OVERFLOW, True),
    ("PARAMETER_KIND", "CONDITION", "VARIABLE_NOT_FOUND", EXPR_VARIABLE, True),
    ("PARAMETER_KIND", "CONDITION", "SUBSCRIPT_OUT_OF_RANGE", EXPR_SUBSCRIPT, True),
    ("PARAMETER_KIND", "CONDITION", "OVERFLOW", EXPR_OVERFLOW, True),
    ("PARAMETER_KIND", "ARRAY_ELEMENT", "VARIABLE_NOT_FOUND", "The array has not been dimensioned.", True),
    ("PARAMETER_KIND", "ARRAY_ELEMENT", "SUBSCRIPT_OUT_OF_RANGE",
     "Subscript out of range, or an error while computing it.", True),
    ("OPERATOR_CLASS", "ARITHMETIC", "OVERFLOW", "The result is outside the range from -32768 to 32767.", True),
    ("OPERATOR_CLASS", "UNARY_ARITHMETIC", "OVERFLOW", "The result is outside the range from -32768 to 32767.", True),
]


def EE(code, cause=None, verified=False, form=None, par=None, remove=False):
    """Error of an entry. form = position of the form (None = every form); par = parameter name
    (in that form, or in every form); remove=True: an error that a rule would give does not happen here."""
    return dict(code=code, cause=cause, verified=verified, form=form, par=par, remove=remove)


# Errors of each entry, besides those of the rules above and of the parameters
# (error= in the parameters). verified=True only where the data already said so.
ENTRY_ERRORS = {
    "LIST": [EE(c, "An error while computing n is not reported.", True, par="line", remove=True)
             for c in ("VARIABLE_NOT_FOUND", "SUBSCRIPT_OUT_OF_RANGE", "OVERFLOW")] +
            [EE("OUT_OF_MEMORY", "No room to add a character to the display file (PRINT-A tests the room for every character).", True)],
    "LET": [EE("OUT_OF_MEMORY", "No room for a new variable or for a longer string (BC-SPACES).", True)],
    "PRINT": [EE("SCREEN_FULL", "No more room on the upper part of the screen.", True),
              EE("OUT_OF_MEMORY", "No room to add a character to the display file (PRINT-A tests the room for every character).", True)],
    "INPUT": [EE("INPUT_AS_COMMAND", "Used as a command, outside a program.", True),
              EE("OUT_OF_MEMORY", "No room for the input line, or for a new variable or a longer string.", True)],
    "GO SUB": [EE("OUT_OF_MEMORY", "Fewer than 6 bytes free after the return address is stacked.", True)],
    "RETURN": [EE("RETURN_WITHOUT_GOSUB", "No GO SUB to go back to.", True)],
    "FOR...TO": [EE("OUT_OF_MEMORY", "No room for a new control variable (done by LET). The 4 bytes added to a variable that already "
                    "exists are not covered.", True)],
    "NEXT": [EE("VARIABLE_NOT_FOUND", "The variable does not exist (LV-FIND).", True)],
    "STOP": [EE("STOP", "Always: it is the report STOP gives.", True)],
    "DIM": [EE("OUT_OF_MEMORY", "No room for the array.", True),
            EE("SUBSCRIPT_OUT_OF_RANGE", "Size above 255 or negative (the high byte of the size must be 0).", True)],
    "CHR$": [EE("OUT_OF_MEMORY", "No room in the workspace for the result: the function returns the empty string and the "
                "report is given when the statement ends.", True)],
    "STR$": [EE("OUT_OF_MEMORY", "No room in the workspace for the result: the function returns the empty string and the "
                "report is given when the statement ends.", True)],
    "/": [EE("OVERFLOW", "Division by zero.", True)],
    "**": [EE("OVERFLOW", "Negative exponent (even 1 ** -1), or a partial product outside the range.", True)],
}

# Keywords: text, token (hexadecimal code or None), notes
KEYWORDS = [
    ('"', "01", "String delimiter. A typed quote is stored in the program as $01 (on an emulator: "
                "10 PRINT \"ABC\" is stored as $00 $0A $F4 $01 $26 $27 $28 $01 $76), although the token table of the manual "
                "lists $D4. $01 is not printable; the printable quote is code $D4."),
    ("THEN", "D5", None), ("TO", "D6", None),
    (";", "D7", None), (",", "D8", None),
    (")", "D9", None),
    ("(", "DA", None),
    ("NOT", "DB", None), ("-", "DC", None),
    ("+", "DD", None),
    ("*", "DE", None),
    ("/", "DF", None),
    ("AND", "E0", None), ("OR", "E1", None), ("**", "E2", "Multi-character operator reduced to a single code."),
    ("=", "E3", None),
    (">", "E4", "The printed table lists the two codes swapped. [1] App. II"),
    ("<", "E5", "The printed table lists the two codes swapped. [1] App. II"),
    ("LIST", "E6", None), ("RETURN", "E7", None), ("CLS", "E8", None), ("DIM", "E9", None),
    ("SAVE", "EA", None), ("FOR", "EB", None), ("GO TO", "EC", None), ("POKE", "ED", None),
    ("INPUT", "EE", None), ("RANDOMISE", "EF", None), ("LET", "F0", None), ("NEXT", "F3", None),
    ("PRINT", "F4", None), ("NEW", "F6", None), ("RUN", "F7", None), ("STOP", "F8", None),
    ("CONTINUE", "F9", None), ("IF", "FA", None), ("GO SUB", "FB", None), ("LOAD", "FC", None),
    ("CLEAR", "FD", None), ("REM", "FE", None),
    # Functions: no token, typed letter by letter
    ("ABS", None, None),
    ("CHR$", None, None),
    ("CODE", None, None),
    ("PEEK", None, None),
    ("RND", None, None),
    ("STR$", None, None),
    ("TL$", None, None),
    ("USR", None, None),
]


# ---------------------------------------------------------------------
# Abbreviations (key sequences) are not stored: the rows of key_code, which carry the keyword, say which key types it (user decision 2026-12-20).


# ---------------------------------------------------------------------
# Machine character set (source: the ROM image [5], table at $0E00, label L0E00 in the listing [2]; image data/sources/zx80/zx80_charset.png)
# 8x8 bitmaps: 8 bytes in hexadecimal, one row per byte, bit 7 = leftmost pixel.
# The first 64 glyphs are codes 0-63, the other 64 are codes 128-191 (inverse).
# ---------------------------------------------------------------------
CHARSET = dict(id=1, code="ZX80_ROM", name="ROM character set", width=8, height=8, is_default=1,
               description="64 characters and their inverses; non-printable codes appear as '?' and tokens as their keyword.")

ZX80_GLYPHS = [
    "0000000000000000", "0014140000000000", "F0F0F0F0F0F0F0F0", "00000000FFFFFFFF", "F0F0F0F000000000", "0F0F0F0F00000000", "00000000F0F0F0F0", "000000000F0F0F0F",
    "0F0F0F0FF0F0F0F0", "AA55AA55AA55AA55", "00000000AA55AA55", "AA55AA5500000000", "001E217820207F00", "00083E483E093E08", "0000000800000800", "003E410608000800",
    "0004080808080400", "0010080808081000", "000000003E000000", "000008083E080800", "00002A1C081C2A00", "0000020408102000", "0000003E003E0000", "0000100804081000",
    "0000040810080400", "0000080000080810", "0000000000080810", "00000000000C0C00", "001C224141221C00", "000C140404041E00", "003E41013E407F00", "003E410601413E00",
    "000C1424447F0400", "007F407E01413E00", "003E407E41413E00", "007F010204080800", "003E413E41413E00", "003E41413F013E00", "003E41417F414100", "007E417E41417E00",
    "001E214040211E00", "007C424141427C00", "007F407C40407F00", "007F407C40404000", "001E214047211E00", "0041417F41414100", "003E080808083E00", "0002020242221C00",
    "0042447844424100", "0040404040407F00", "0041635549414100", "0061514945434100", "003E414141413E00", "007E41417E404000", "003E414149453E00", "007E41417E444200",
    "003E403E01413E00", "007F080808080800", "0041414141413E00", "0041414122140800", "0041414149552200", "0021120C0C122100", "0041221C08080800", "007F020408107F00",
    "FFFFFFFFFFFFFFFF", "FFEBEBFFFFFFFFFF", "0F0F0F0F0F0F0F0F", "FFFFFFFF00000000", "0F0F0F0FFFFFFFFF", "F0F0F0F0FFFFFFFF", "FFFFFFFF0F0F0F0F", "FFFFFFFFF0F0F0F0",
    "F0F0F0F00F0F0F0F", "55AA55AA55AA55AA", "FFFFFFFF55AA55AA", "55AA55AAFFFFFFFF", "FFE1DE87DFDF80FF", "FFF7C1B7C1F6C1F7", "FFFFFFF7FFFFF7FF", "FFC1BEF9F7FFF7FF",
    "FFFBF7F7F7F7FBFF", "FFEFF7F7F7F7EFFF", "FFFFFFFFC1FFFFFF", "FFFFF7F7C1F7F7FF", "FFFFD5E3F7E3D5FF", "FFFFFDFBF7EFDFFF", "FFFFFFC1FFC1FFFF", "FFFFEFF7FBF7EFFF",
    "FFFFFBF7EFF7FBFF", "FFFFF7FFFFF7F7EF", "FFFFFFFFFFF7F7EF", "FFFFFFFFFFF3F3FF", "FFE3DDBEBEDDE3FF", "FFF3EBFBFBFBE1FF", "FFC1BEFEC1BF80FF", "FFC1BEF9FEBEC1FF",
    "FFF3EBDBBB80FBFF", "FF80BF81FEBEC1FF", "FFC1BF81BEBEC1FF", "FF80FEFDFBF7F7FF", "FFC1BEC1BEBEC1FF", "FFC1BEBEC0FEC1FF", "FFC1BEBE80BEBEFF", "FF81BE81BEBE81FF",
    "FFE1DEBFBFDEE1FF", "FF83BDBEBEBD83FF", "FF80BF83BFBF80FF", "FF80BF83BFBFBFFF", "FFE1DEBFB8DEE1FF", "FFBEBE80BEBEBEFF", "FFC1F7F7F7F7C1FF", "FFFDFDFDBDDDE3FF",
    "FFBDBB87BBBDBEFF", "FFBFBFBFBFBF80FF", "FFBE9CAAB6BEBEFF", "FF9EAEB6BABCBEFF", "FFC1BEBEBEBEC1FF", "FF81BEBE81BFBFFF", "FFC1BEBEB6BAC1FF", "FF81BEBE81BBBDFF",
    "FFC1BFC1FEBEC1FF", "FF80F7F7F7F7F7FF", "FFBEBEBEBEBEC1FF", "FFBEBEBEDDEBF7FF", "FFBEBEBEB6AADDFF", "FFDEEDF3F3EDDEFF", "FFBEDDE3F7F7F7FF", "FF80FDFBF7EF80FF",
]

# Unicode of every glyph: the exact table of the chat "Unicode" (data/sources/unicode/x-zx80-b2b.txt): 75 characters and 53
# private-use code points of the project for the inverse glyphs whose complement is not a character.
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tools", "unicode"))
import unicode_tables as ut
UNICODE_TABLE = ut.load_table("x-zx80-b2b.txt")

ZX80_NAMES = {0: "space", 1: "quote", 128: "inverse space"}
ZX80_NAMES.update({i: "graphic" for i in range(2, 12)})
ZX80_NAMES.update({128 + i: "inverse graphic" for i in range(2, 12)})

# In K mode the keyboard routine adds $C0 to the code of a letter key and, from $E6 up, enters the sum as a command token: the keys
# Z, L, M and P give these four codes, which are not keywords (ROM listing [2], KEY-LINE and EDC-2; the keyword/key pairs of the
# other letters agree with the key_code rows).
KEY_OF_UNUSED_TOKEN = {255: " (entered in K mode by the key [[Z]])", 241: " (entered in K mode by the key [[L]])",
                       242: " (entered in K mode by the key [[M]])", 245: " (entered in K mode by the key [[P]])"}
# Codes $70-$77 are produced by SHIFT and a key and acted on by the line editor (manual pp. 103-105, ROM listing [2]); $76 is NEWLINE.
EDITOR_CODES = {0x70: ("↑", "Line editor: chooses the preceding line"),
                0x71: ("↓", "Line editor: chooses the next line"),
                0x72: ("←", "Line editor: moves the cursor left"),
                0x73: ("→", "Line editor: moves the cursor right"),
                0x74: ("HOME", "Line editor: chooses no line (line 0)"),
                0x75: ("EDIT", "Line editor: brings the chosen line back for editing"),
                0x77: ("RUBOUT", "Line editor: deletes the symbol to the left of the cursor")}
TOKEN_KEYWORD = {tok: i for i, (_text, tok, _n) in enumerate(KEYWORDS, start=1) if tok}   # token code -> keyword id
PRINTED_AS_QUESTION_MARK = set(range(64, 128)) - set(EDITOR_CODES) - {0x76} | set(range(192, 212)) | {241, 242, 245, 255}


GLYPH_CODES = list(range(64)) + list(range(128, 192))     # glyph number = screen code


def zx80_glyphs():
    """Rows of the glyph table: 128 glyphs, numbered like the screen codes."""
    for i, code in enumerate(GLYPH_CODES):
        uni = ut.glyph_unicode(UNICODE_TABLE, code)
        evidence = "MANUAL" if uni.get("unicode") else ("INFERRED" if uni.get("unicode_pua") else None)
        yield dict(charset_id=CHARSET["id"], code=code, bitmap=ZX80_GLYPHS[i],
                   inverse_of=code - 128 if code >= 128 else None,
                   unicode=uni.get("unicode"), unicode_name=uni.get("unicode_name"), unicode_evidence=evidence,
                   no_unicode=uni.get("no_unicode", 0), unicode_pua=uni.get("unicode_pua"), pua_name=uni.get("pua_name"),
                   name=ZX80_NAMES.get(code), notes=uni.get("notes"))


def zx80_screen_codes():
    """Rows of the screen_code table: each screen code shows the glyph with the same number."""
    for code in GLYPH_CODES:
        # screen code 15 (`?`) is printed by 81 character codes: 15 and the 80 unused ones; the primary is code 15
        # (rule A62: the codes a key gives alone, 241, 242, 245 and 255 in K mode, are undefined tokens, not the character `?`)
        extra = dict(primary_character_code=15) if code == 15 else {}
        yield dict(machine_id=MACHINE["id"], code=code, glyph_code=code, **extra)
    yield dict(machine_id=MACHINE["id"], code=0x76, glyph_code=None, name="NEWLINE", hw_interpreted=1,
               hw_effect="NEWLINE: ends a line of the display file; the rest of the screen line stays blank.")


def zx80_character_codes():
    """Rows of the character_code table for the 256 codes."""
    for code in range(256):
        # tested on an emulator: 1, 212 and 118; the others come from the manual and the character set image
        r = dict(layer_id=LAYER["id"], code=code, evidence="INFERRED")
        if code == 0x01:
            # glyph 1 is the quote, but code 1 does not print it: it ends the strings
            r.update(kind="CONTROL", name="QUOTE", action="Ends a string",
                     notes="PRINT CHR$(1) prints nothing. It is also the byte with which typed quotes are stored in the program. "
                           "The printable quote is code $D4.")
        elif code == 212:
            r.update(kind="PRINTABLE", screen_code=1,
                     notes="Printable quote: cannot be typed from the keyboard, but can be put in string variables.")
        elif code < 64 or 128 <= code < 192:
            r.update(kind="PRINTABLE", screen_code=code)
        elif code == 0x76:
            r.update(kind="CONTROL", name="NEWLINE", action="Ends a program line", screen_code=0x76,
                     notes="PRINT CHR$(118) does not end the screen line: like the codes 112-117 and 119 it prints `?` "
                           "(screen code $0F), because PRINT sends every code with bit 6 set below $D4 to the token routine, "
                           "which prints `?`. The code ends a line only in the display file and in the program text. "
                           "[2] @ $070C; @ $0584")
        elif code in EDITOR_CODES:
            name, action = EDITOR_CODES[code]
            r.update(kind="CONTROL", name=name, action=action, evidence="MANUAL",
                     full_name={"↑": "Cursor up", "↓": "Cursor down", "←": "Cursor left", "→": "Cursor right"}.get(name))
        elif code in PRINTED_AS_QUESTION_MARK:
            r.update(kind="UNUSED", unused_behaviour="DEFAULT_GLYPH", screen_code=15)
        else:
            r.update(kind="PRINTABLE", is_token=1, keyword_id=TOKEN_KEYWORD["%02X" % code])
        yield r


# Program and variables in memory (source: the manual, entered by the editor on 2026-11-21;
# not yet checked on an emulator).
# Evidence of all the memory rows (MANUAL, TESTED, INFERRED; None = not assessed yet).
MEMORY_EVIDENCE = "MANUAL"
# memory areas: area, prologue, epilogue ('' = nothing)
MEMORY_AREAS = [
    ("PROGRAM", "", "$00, $00", None),
    ("VARIABLES", "", "$80", None),
]
# memory pointers (ROM listing [2], system variables): area, name, kind, address, size, byte order, fixed value,
# points to, notes
POINTERS_EVIDENCE = "INFERRED"
MEMORY_POINTERS = [
    ("PROGRAM", "PROGRAM_START", "START", None, None, None, 0x4028, "First byte of the first line.",
     "The program follows the 40 ($28) system variables; the start is fixed."),
    ("PROGRAM", "VARS", "END", 0x4008, 2, "LITTLE", None, "First byte after the last program line (= start of the variables).",
     "No end marker in the program: the end is the start of the variables."),
    ("PROGRAM", "CH_ADD", "CURRENT", 0x4026, 2, "LITTLE", None, "Address of the next character to be interpreted.", None),
    ("PROGRAM", "PPC", "CURRENT", 0x4002, 2, "LITTLE", None, "Line number (not an address) of the current line.", None),
    ("VARIABLES", "VARS", "START", 0x4008, 2, "LITTLE", None, "First byte of the variables area.",
     "Numbers, strings, arrays and loop variables are in the same area, one after the other."),
    ("VARIABLES", "E_LINE", "END", 0x400A, 2, "LITTLE", None,
     "First byte after the end marker $80 (= start of the edit line).", None),
    ("OTHER", "D_FILE", "START", 0x400C, 2, "LITTLE", None, "Start of the display file.", None),
    ("OTHER", "DF_EA", "OTHER", 0x400E, 2, "LITTLE", None, "Start of the lower screen.", None),
    ("OTHER", "DF_END", "END", 0x4010, 2, "LITTLE", None, "End of the display file.", None),
]
# program line: name, offset, size, byte order, description (None = variable)
PROGRAM_LAYOUT = [
    ("Line number", 0, 2, "BIG", None),
    ("Line text", 2, None, None, "Tokenized text of the line."),
    ("NEWLINE", None, 1, None, "$76."),
]
# variables: variable type code -> layouts: (layout name, [(name, offset, size, byte order, description)])
VARIABLE_LAYOUTS = {
    "NUMERIC": [
        ("Name of one character", [
            ("Name", 0, 1, None, "Character code of the letter OR $60."),
            ("Value", 1, 2, "LITTLE", None),
        ]),
        ("Name of more than one character", [
            ("First letter", 0, 1, None, "Character code of the first letter AND $1F OR $40."),
            ("Following letters", 1, None, None, "Character codes of the letters from the second to the last but one."),
            ("Last letter", None, 1, None, "Character code of the last letter AND $1F OR $80."),
            ("Value", None, 2, "LITTLE", None),
        ]),
    ],
    "STRING": [
        (None, [
            ("Name", 0, 1, None, "Character code of the letter AND $1F OR $80."),
            ("Characters", 1, None, None, "Character codes of the string, from the first to the last."),
            ("Terminator", None, 1, None, "$01."),
        ]),
    ],
    "NUMERIC_ARRAY": [
        (None, [
            ("Name", 0, 1, None, "Character code of the letter AND $1F OR $A0."),
            ("Size", 1, 1, None, "Size of the array, n."),
            ("Elements", 2, None, "LITTLE", "Elements from 0 to n, 2 bytes each: element k at offset 2*(k+1)."),
        ]),
    ],
    "LOOP_CONTROL": [
        (None, [
            ("Name", 0, 1, None, "Character code of the letter AND $1F OR $E0."),
            ("Value", 1, 2, "LITTLE", None),
            ("Upper limit", 3, 2, "LITTLE", "End value of the FOR loop."),
            ("FOR line", 5, 2, "LITTLE", "Number of the line where the FOR loop is defined, plus 1."),
        ]),
    ],
}


# State of the tables that always exist: (table kind, status, notes)
LAYER_TABLES = [
    ("CHARACTER_CODES", "COMPLETE", None),
    ("KEYBOARD_CODES", "PARTIAL", "The ZX80 BASIC has no INKEY$: the codes are those the editor receives from the keyboard routine "
                                 "(table MAIN-KEYS of the ROM listing), entered for the whole keyboard: planes K mode, L mode and SHIFT "
                                 "and the position in the matrix. The unshifted key codes of the other planes and the way a program "
                                 "can read the keys (the routine at $013F, or IN on port $FE) are not entered. [2] @ $006C"),
    ("CONTROL_STRUCTURES", "COMPLETE", "FOR and GOSUB only: the ZX80 has no other loops or user functions. [2] @ $08C4; @ $08F9"),
    ("ERRORS", "COMPLETE", "Reports are shown as n/m: n = error code (0 = no error), m = line number (-1 or -2 for a direct command). No statement traps errors."),
    ("OPERATOR_PRECEDENCE", "COMPLETE", None),
    ("VARIABLE_LAYOUT", "COMPLETE", "Checked against the ROM listing (FOR, NEXT, DIM, LOOK-VARS, NEXT-ONE). [2] @ $08C4; @ $08F9; @ $0AAD; @ $0CD3; @ $0624"),
    ("PROGRAM_LAYOUT", "COMPLETE", "Checked against the ROM listing (MAIN-ADD, LINE-ADDR, NEXT-ONE). [2] @ $04BA; @ $060A; @ $0624"),
    ("MUSICAL_NOTES", "NOT_APPLICABLE", "The ZX80 has no sound."),
    ("EDITING", "PARTIAL", "Find, replace, copy, undo and deletion of a whole line with one key are not found in the sources: to verify with tests."),
    ("DEVICE_CODES", "NOT_APPLICABLE", "No statement addresses a device by name or number: SAVE and LOAD use the tape sockets with no file name and there is no printer or disk command."),
]
# Editing tables (docs/schema/editing.md). One configuration: class RECALL (the EDIT key brings a line back, cursor keys and RUBOUT correct it;
# no EDIT command, no find or replace). Rows: (part, operation, key legend, plane, key_text, evidence, page, notes). Source [1], manual.
EDITOR_CONFIG = dict(code="LINE_EDITOR", name="Line editor", editor_class="RECALL", is_default=1,
                     notes="The same editor works in the input area for a command and for a program line.")
EDITOR_ROWS = [
    ("ENTRY", "DELETE_CHAR", "0", "SHIFT", None, "MANUAL", "104", "RUBOUT."),
    ("ENTRY", "CANCEL_LINE", "NEWLINE", "SHIFT", "[[SHIFT]] + [[NEWLINE]], [[NEWLINE]]", "MANUAL", "105", "EDIT replaces the input line with a program line, or with an empty one if there is no program; NEWLINE then submits it."),
    ("ENTRY", "END_LINE", "NEWLINE", None, None, "MANUAL", "105", "Ignored while the inverse S symbol (syntax error) is shown."),
    ("EDIT", "RECALL_LINE", "NEWLINE", "SHIFT", None, "MANUAL", "104", "EDIT."),
    ("EDIT", "CHOOSE_LINE", "7", "SHIFT", None, "MANUAL", "103", "Cursor up: the preceding line."),
    ("EDIT", "CHOOSE_LINE", "6", "SHIFT", None, "MANUAL", "103", "Cursor down: the next line."),
    ("EDIT", "CHOOSE_LINE", "9", "SHIFT", None, "MANUAL", "103", "HOME: no line is chosen (line 0)."),
    ("EDIT", "MOVE_CURSOR", "5", "SHIFT", None, "MANUAL", "104", "Cursor left, over one symbol or token."),
    ("EDIT", "MOVE_CURSOR", "8", "SHIFT", None, "MANUAL", "104", "Cursor right, over one symbol or token."),
    ("EDIT", "INSERT", None, None, "any character or keyword key", "MANUAL", "104", "Inserted to the left of the cursor."),
    ("EDIT", "DELETE_CHAR", "0", "SHIFT", None, "MANUAL", "104", "RUBOUT: the symbol or token to the left of the cursor."),
    ("EDIT", "CANCEL_LINE", "NEWLINE", "SHIFT", "[[SHIFT]] + [[NEWLINE]], [[NEWLINE]]", "MANUAL", "105", "Throws away the input line."),
    ("EDIT", "PUT_BACK", "NEWLINE", None, None, "MANUAL", "105", "The whole line is submitted, not only the part left of the cursor; a line with the same number is replaced."),
    ("EDIT", "END_LINE", "NEWLINE", None, None, "MANUAL", "105", "Ignored while the inverse S symbol is shown."),
    ("EDIT", "DELETE_LINE", None, None, "line number alone, [[NEWLINE]]", "MANUAL", "105", None),
]

MACHINE_TABLES = [
    ("GLYPHS", "COMPLETE", None),
    ("SCREEN_CODES", "COMPLETE", None),
    ("COLORS", "NOT_APPLICABLE", "Black and white display."),
    ("FIRMWARE_COMMANDS", "NOT_APPLICABLE", "No monitor: the ROM starts BASIC at power-on."),
]


# ---------------------------------------------------------------------
# Variable types: code, name, data type, dimensions, naming rule, name
# Parameter kinds that are line numbers: code -> (minimum, maximum) of the program lines (MANUAL, LINE_NUMBERS 1-9999).
LINE_KINDS = {"LINE_NUM": (1, 9999)}
# Condition kinds: code -> condition_value (any number, zero is false).
CONDITION_KINDS = {"CONDITION": "NUMERIC"}
# Formal model of types: data type -> (standard_type_id, is_bcd). 3 = INTEGER, 9 = STRING_DYNAMIC; 16-bit binary integers.
STANDARD_TYPE = {"INT16": (3, 0, 1, "MANUAL"), "STRING": (9, None, None, None)}   # + is_signed, signed_evidence (user decision 2026-12-17: INT16 signed; the manual gives -32768 to 32767)
# Conversion functions: entry -> (from standard type, to standard type, mode, notes). 3 = INTEGER, 9 = STRING_DYNAMIC.
CONVERSIONS = {"STR$": (3, 9, "FORMAT", "Decimal digits, with a minus sign for a negative number."),
               "CODE": (9, 3, "CODE", "Code of the first character in the ZX80 character set; the empty string gives 1."),
               "CHR$": (3, 9, "CODE", "The ZX80 character set, not ASCII; the code is taken modulo 256.")}

# pattern, examples, notes. The memory layout is not entered yet.
# ---------------------------------------------------------------------
VARIABLE_KINDS = [
    (1, "NUMERIC", "Numeric variable", "INT16", 0, "letter followed by letters or digits",
     r"^[A-Z][A-Z0-9]*$", 0, 0, "A, AB3", None),
    (2, "STRING", "String variable", "STRING", 0, "one letter followed by $",
     r"^[A-Z]\$$", 1, 0, "A$, Z$", None),
    (3, "NUMERIC_ARRAY", "Numeric array", "INT16", 1,
     "one letter; an element is written with one integer subscript in parentheses",
     r"^[A-Z]$", 1, 0, "B(5), F(12)",
     "An array can have the same name as a variable (not recommended)."),
    (4, "LOOP_CONTROL", "Loop control variable", "INT16", 0, "one letter",
     r"^[A-Z]$", 1, 0, "I", None),
]

# Parameter types: code, name, nature, type class (LITERAL/EXPRESSION),
# variable kind (VARIABLE/ARRAY_*), notes
PARAMETER_KINDS = [
    (1, "NUM_LITERAL", "Numeric literal", "LITERAL", "NUMERIC", None, None),
    (2, "STR_LITERAL", "String literal", "LITERAL", "STRING", None, "Enclosed in quotes."),
    (3, "NUM_EXPR", "Numeric expression", "EXPRESSION", "NUMERIC", None, None),
    (4, "STR_EXPR", "String expression", "EXPRESSION", "STRING", None, None),
    (5, "NUM_VAR", "Numeric variable name", "VARIABLE", None, "NUMERIC", None),
    (6, "STR_VAR", "String variable name", "VARIABLE", None, "STRING", None),
    (7, "ARRAY_NAME", "Numeric array name", "ARRAY_NAME", None, "NUMERIC_ARRAY", None),
    (8, "ARRAY_ELEMENT", "Numeric array element", "ARRAY_ELEMENT", None, "NUMERIC_ARRAY", "E.g. B(3)."),
    (9, "LOOP_VAR", "Loop control variable name", "VARIABLE", None, "LOOP_CONTROL", None),
    (10, "FREE_TEXT", "Free text", "FREE_TEXT", None, None, None),
    (11, "STATEMENT", "Statement", "STATEMENT", None, None, None),
    (12, "CONDITION", "Condition", "CONDITION", "NUMERIC", None,
     "Usually a relational expression, whose terms can also be strings (A$=\"Y\")."),
    (13, "LINE_NUM", "Line number", "EXPRESSION", "NUMERIC", None, "An expression is accepted."),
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


def function(name, arg, kind="NUM_EXPR"):
    """NAME(arg): ZX80 functions need parentheses."""
    return S(K(name), K("(", att=True), P(arg, kind, att=True), K(")", att=True))


def binary(op, kind="NUM_EXPR"):
    return S(P("left", kind), K(op), P("right", kind))


# At equal precedence the ZX80 evaluates from left to right: A>B>C means (A>B)>C.
LEFT = "LEFT"


# Parameters: name -> dict(descr, conversion, error, limit=(min, max[, note]), missing_line)
# Forms: dict(title, orig, tree, par, actions=[(code, coverage, note)], ret=(type, min, max))
def E(name, cat, descr, forms, examples=(), notes=None):
    return dict(name=name, cat=cat, descr=descr, forms=forms, examples=list(examples), notes=notes)


# prec = operator precedence; op = operator class (OPERATOR_CLASS); assoc = associativity
# ev = evidence of the returned range and of the description (MANUAL, TESTED, INFERRED);
# by default MANUAL when the form has a returned range, otherwise not assessed.
# In the parameters, ev= gives the evidence of the parameter (default MANUAL when it has
# a description or other facts, otherwise not assessed); its limits share it.
def F(tree, par=None, actions=(), orig=None, title=None, ret=None, descr=None, prec=None, op=None, assoc=None, ev=None):
    return dict(tree=tree, par=par or {}, actions=list(actions), orig=orig, title=title, ret=ret, descr=descr,
                prec=prec, op=op, assoc=assoc, ev=ev)


# A line number that does not exist: the next existing line is used.
LINE_NO = dict(descr="Target line number.", missing_line="NEXT_LINE")
LINE_NO_NOTE = ("The line can be an expression. If there is no such line, the next line with a higher number is used; "
                "beyond the end of the program the execution stops with {{0/m}}.")

ENTRIES = [
    # ------------------------------------------------------------ commands
    E("LIST", "COMMAND", "Makes a line the current line and lists the program on the upper screen.", [
        F(S(K("LIST"), O(P("line", "LINE_NUM"))),
          {"line": dict(descr="Line that becomes the current line.")},
          [("PROG_LIST", "FULL", None)], orig="LIST n",
          descr="The current line is shown with an inverse > after its number in the listing; without an argument it is 0. "
                "If there is no such line, no line is marked. It is not the first line listed: it is not a range.")],
      notes="Can also be used in a program."+SYS_NOTE_LIST+
            " LIST n does not start the listing at line n: the automatic listing starts at the top line of the screen, "
            "unless the current line comes before it; if the current line does not appear on the screen, the top line moves down "
            "one line at a time until it does (for short programs, on our emulator)."),
    E("RUN", "COMMAND", "Runs the program: same as CLEAR followed by GO TO n.", [
        F(S(K("RUN"), O(P("line", "LINE_NUM"))),
          {"line": dict(descr="Target line number.", missing_line="NEXT_LINE")},
          [("PROG_RUN", "FULL", "Also clears the variables")], orig="RUN n", descr="Without an argument it starts from line 1.")],
      notes="Can also be used in a program."),
    E("NEW", "COMMAND", "Returns the computer to its power-on state: erases program and variables.", [
        F(S(K("NEW")), actions=[("PROG_NEW", "FULL", None)], orig="NEW")],
      notes="Can also be used in a program: it erases everything, program and variables, and the program stops. NEW is no more than a reset: it clears all the memory, so the line kept for CONTINUE is 0 again."),
    E("CONTINUE", "COMMAND", "Resumes execution from the line of the last {{n/m}} report; after STOP ({{9/m}}) from line m+1.", [
        F(S(K("CONTINUE")), actions=[("FLOW_CONTINUE", "FULL", None)], orig="CONTINUE")],
      notes="Can also be used in a program. CONTINUE resumes from the line kept after the last report other than 0 "
            "(normal end of a program): the line where the error happened or, after STOP (report 9), the next line; a normal end (report 0) "
            "leaves it unchanged. "
            "Switching on and NEW clear all the memory, so before any interruption the kept line is 0 and CONTINUE acts like GO TO 0: the program starts again and loops "
            "until the screen is full (report {{5/20}} in the example). The kept line stays until the next interruption, and RUN and CLEAR do not reset it, so a later direct CONTINUE, "
            "or a new RUN reaching CONTINUE, resumes from the same line (see the examples).\n\nIt is not a system command, but it can be used in a program."),
    E("SAVE", "COMMAND", "Saves system variables, program and variables to tape, preceded by 5 seconds of silence.", [
        F(S(K("SAVE")), actions=[("TAPE_PROG_SAVE", "FULL", "No file name: it also saves the variables")], orig="SAVE")],
      notes="Can also be used in a program."+SYS_NOTE_SAVE),
    E("LOAD", "COMMAND", "Loads from tape system variables, program and variables saved with SAVE.", [
        F(S(K("LOAD")), actions=[("TAPE_PROG_LOAD", "FULL", "No file name: it loads the first program found")], orig="LOAD")],
      notes="[[BREAK]] during the leader keeps the program in memory; [[BREAK]] after the data has started is the same as NEW.\n\nCan also be used in a program."+SYS_NOTE_LOAD),
    # ---------------------------------------------------------- statements
    E("LET", "STATEMENT", "Assigns a value to a variable.", [
        F(S(K("LET"),
            C(S(C(P("variable", "NUM_VAR"), P("variable", "ARRAY_ELEMENT")), K("="), P("expression", "NUM_EXPR")),
              S(P("variable", "STR_VAR"), K("="), P("expression", "STR_EXPR")))),
          {"variable": dict(descr="Variable that receives the value."),
           "expression": dict(descr="Value assigned.")},
          [("VAR_LET", "FULL", None)], orig="LET variable = expression",
          descr="The variable is numeric, string or an array element; the expression has the same type as the variable.")],
      notes="An empty string is made only of the name byte and the terminator $01."),
    E("PRINT", "STATEMENT", "Writes on the upper part of the screen.", [
        F(S(K("PRINT"), O(C(P("item", "NUM_EXPR"), P("item", "STR_EXPR"))),
            R(S(C(K(";"), K(",")), O(C(P("item", "NUM_EXPR"), P("item", "STR_EXPR")), att=True)), min=0, att=True)),
          {"item": dict(descr="Value or text to print.")},
          [("IO_PRINT", "FULL", None)], orig="PRINT <list>",
          descr="Strings appear without quotes, numbers as with STR$. ';' joins the items; ',' moves to the next zone (columns 9, 17, 25). A trailing separator suppresses the new line.")]),
    E("INPUT", "STATEMENT", "Reads a value from the keyboard and assigns it to a variable.", [
        F(S(K("INPUT"), C(P("variable", "NUM_VAR"), P("variable", "STR_VAR"), P("variable", "ARRAY_ELEMENT"))),
          {"variable": dict(descr="Variable that receives the typed value.")},
          [("IO_INPUT", "PARTIAL", "One variable only, no prompt")], orig="INPUT dest",
          descr="The variable is numeric, string or an array element; an expression can be typed as the value.")],
      notes="Only inside a program: as a command it gives error 8. For a string the quotes appear, and they can be deleted."),
    E("IF...THEN", "STATEMENT", "Executes the statement after THEN if the condition is not zero.", [
        F(S(K("IF"), P("condition", "CONDITION"), K("THEN"), P("statement", "STATEMENT")),
          {"condition": dict(descr="Expression tested."),
           "statement": dict(descr="Statement run when the condition is true.")},
          [("FLOW_IF", "FULL", "No ELSE")], orig="IF n THEN statement",
          descr="The condition is false if 0, true otherwise; comparisons give -1 or 0. The statement is any statement, with its keyword.")]),
    E("GO TO", "STATEMENT", "Jumps to the given line.", [
        F(S(K("GO TO"), P("line", "LINE_NUM")), {"line": LINE_NO}, [("FLOW_GOTO", "FULL", "Accepts an expression")], orig="GO TO n", descr=LINE_NO_NOTE)]),
    E("GO SUB", "STATEMENT", "Calls the subroutine that starts at the given line; RETURN goes back to the next line.", [
        F(S(K("GO SUB"), P("line", "LINE_NUM")), {"line": LINE_NO}, [("FLOW_GOSUB", "FULL", "Accepts an expression")], orig="GO SUB n", descr=LINE_NO_NOTE)],
      notes="Subroutines can call themselves."),
    E("RETURN", "STATEMENT", "Goes back to the line after the last GO SUB executed.", [
        F(S(K("RETURN")), actions=[("FLOW_RETURN", "FULL", None)], orig="RETURN")],
      notes="Without a matching GO SUB: error 7."),
    E("FOR...TO", "STATEMENT", "Starts a loop: the counter goes from the start value to the end value in steps of 1.", [
        F(S(K("FOR"), P("var", "LOOP_VAR"), K("="), P("start"), K("TO"), P("limit")),
          {"var": dict(descr="Loop control variable."),
           "start": dict(descr="Initial value."),
           "limit": dict(descr="Final value.")},
          [("FLOW_FOR", "PARTIAL", "Step fixed at 1: there is no STEP")], orig="FOR a = n TO n",
          descr="The control variable is a single letter; there is no STEP, the counter goes up by 1.")],
      notes="At the end of the loop the counter is end+1. NEXT is matched dynamically. "
            "Since the line to return to is not kept on a stack, FOR loops that are not nested can be written "
            "without causing errors."),
    E("NEXT", "STATEMENT", "Increments the counter and goes back to the statement after FOR if it has not passed the end value.", [
        F(S(K("NEXT"), P("var", "LOOP_VAR")),
          {"var": dict(descr="Loop control variable.", error="NEXT_WITHOUT_FOR")},
          [("FLOW_NEXT", "FULL", None)], orig="NEXT a")],
      notes="Since the line to return to of a FOR loop is not kept on a stack, FOR loops that are not nested "
            "can be written without causing errors."),
    E("STOP", "STATEMENT", "Stops the program with code 9; CONTINUE resumes from the next line.", [
        F(S(K("STOP")), actions=[("FLOW_STOP", "FULL", None)], orig="STOP")]),
    E("DIM", "STATEMENT", "Creates an array with subscripts from 0 to n.", [
        F(S(K("DIM"), P("array", "ARRAY_NAME"), K("(", att=True), P("size", "NUM_EXPR", att=True), K(")", att=True)),
          {"array": dict(descr="Name of the array."),
           "size": dict(descr="Highest subscript of the dimension.")},
          [("VAR_DIM", "PARTIAL", "One dimension only, integers only")], orig="DIM a(n)",
          descr="The array name is a single letter; the array has size + 1 elements.")],
      notes="If the array already exists, the new space is reserved but the old array is still used."),
    E("CLEAR", "STATEMENT", "Clears all variables.", [
        F(S(K("CLEAR")), actions=[("VAR_CLEAR", "FULL", None)], orig="CLEAR")]),
    E("CLS", "STATEMENT", "Clears the upper part of the screen.", [
        F(S(K("CLS")), actions=[("SCREEN_CLS", "FULL", None)], orig="CLS")]),
    E("POKE", "STATEMENT", "Writes a byte to memory.", [
        F(S(K("POKE"), P("address"), K(",", att=True), P("value", att=True)),
          {"address": dict(descr="Memory address."),
           "value": dict(descr="Byte to store.")},
          [("MEM_POKE", "FULL", None)], orig="POKE n,n", descr="The value is taken modulo 256.")]),
    E("RANDOMISE", "STATEMENT", "Seeds the random number generator.", [
        F(S(K("RANDOMISE"), O(P("seed"))),
          {"seed": dict(descr="Value that starts the random sequence.")},
          [("RND_SEED", "FULL", None)], orig="RANDOMISE n", descr="Without an argument, or with 0, the video frame counter is used.")],
      notes="Sets the seed n of the pseudo-random generator used by RND (the algorithm is in the notes of RND). "
            "A negative seed is read as an unsigned 16-bit number: RANDOMISE -5 is the same as a seed of 65531."),
    E("REM", "STATEMENT", "Comment: it has no effect.", [
        F(S(K("REM"), O(P("text", "FREE_TEXT"))), {"text": dict(descr="Comment ignored by the interpreter.")},
          [("PROG_REM", "FULL", None)], orig="REM any text")],
      notes="**Bug**: a REM with no text after it swallows the next line. The first character met after REM, here the end of the line, is skipped "
            "without being compared, and the search for the end of the comment goes on through the next program line, whose line number is skipped too "
            "(seen on the machine). The next line is therefore never executed (and not even syntax-checked "
            "as a line of its own). The search stops early only if the value 118 is met in that line number, i.e. when its low byte is 118 "
            "(lines 118, 374, 630...). With text after REM the bug does not appear (run on our emulator, not on a real machine)."),
    # ----------------------------------------------------------- functions
    E("ABS", "FUNCTION", "Absolute value.", [
        F(function("ABS", "expr"), {"expr": dict(descr="Numeric expression the function is applied to.")}, [("MATH_ABS", "FULL", None)],
          orig="ABS(n)", ret=("INT16", 0, 32767))],
      notes="`ABS(-32768)` cannot be typed, because the syntax check rejects the number 32768, but an expression "
            "can reach that value: `ABS(-32767-1)` wrongly gives -32768, without any error. "
            "This is a bug of the ROM: the returned value stays 0 to 32767 for every other argument."),
    E("CHR$", "FUNCTION", "Character with the given code.", [
        F(function("CHR$", "code"), {"code": dict(descr="Character code.", ev="INFERRED")},
          [("STR_CHR", "FULL", "The ZX80's own character set, not ASCII")], orig="CHR$(n)", ret=("STRING", None, None),
          descr="The code is taken modulo 256: `CHR$(256+38)` is `CHR$(38)`. CHR$(1) gives the empty string; CHR$(212) gives the quote.")]),
    E("CODE", "FUNCTION", "Code of the first character of a string.", [
        F(function("CODE", "string", "STR_EXPR"), {"string": dict(descr="String to examine.")},
          [("STR_CODE", "FULL", "The ZX80's own character set, not ASCII")], orig="CODE(s)", ret=("INT16", 0, 255))],
      notes='`CODE("")` gives 1, the code of the string terminator.'),
    E("PEEK", "FUNCTION", "Byte stored at the given address.", [
        F(function("PEEK", "address"), {"address": dict(descr="Memory address read.")},
          [("MEM_PEEK", "FULL", None)], orig="PEEK(n)", ret=("INT16", 0, 255))]),
    E("RND", "FUNCTION", "Random integer.", [
        F(function("RND", "expr"), {"expr": dict(descr="Numeric expression the function is applied to.", ev="INFERRED")},
          [("RND_VALUE", "FULL", "Integer from 1 to n")], orig="RND(n)", ret=("INT16", None, None),
          descr="With n>0 the result goes from 1 to n; with n<0 it goes from 1 to 32767 or from -32768 to n "
                "(see the algorithm in the notes); with n=0 it is 1.")],
      notes="Algorithm (compared with the sequences of `RANDOMISE 5` with `RND(100)` and "
            "`RND(-10)`, and of `RANDOMISE -5`):\n"
            "\n"
            "1. Let n be the seed of the pseudo-random generator (a negative seed is read as an unsigned "
            "16-bit number: -5 becomes 65531).\n"
            "2. If n = 0, let n = 65536.\n"
            "3. Let `m = (n*77) MOD 65537`.\n"
            "4. If m = 65536, let m = 0.\n"
            "5. `RND(x)` gives `u*m/65536 + 1` (integer division), where u is x read as an unsigned 16-bit "
            "number (`x AND 65535`: -10 becomes 65526); the result is read as a signed 16-bit integer.\n"
            "6. Let n = m and go back to step 2."),
    E("STR$", "FUNCTION", "Number converted to a decimal string (1 to 6 characters, including any minus sign).", [
        F(function("STR$", "number"), {"number": dict(descr="Number to convert.")},
          [("STR_FROM_NUM", "FULL", None)], orig="STR$(n)", ret=("STRING", None, None))]),
    E("TL$", "FUNCTION", "The string without its first character.", [
        F(function("TL$", "string", "STR_EXPR"), {"string": dict(descr="String whose first character is removed.")},
          [("STR_SUBSTRING", "PARTIAL", "Only removes the first character")], orig="TL$(s)", ret=("STRING", None, None))],
      notes='`TL$("")` gives the empty string, without any error.'),
    E("USR", "FUNCTION", "Calls a machine code routine and returns its value.", [
        F(function("USR", "address"), {"address": dict(descr="Address of the machine-code routine.")},
          [("MEM_CALL", "FULL", "Returns HL, or n if HL does not change")], orig="USR(n)", ret=("INT16", None, None))]),
    # ----------------------------------------------------------- operators
    E("**", "OPERATOR", "Raise to a power.", [
        F(binary("**"), {"left": dict(descr="Left operand."), "right": dict(descr="Right operand.")}, [("OP_POWER", "FULL", None)], orig=None, assoc=LEFT, prec=10, op="ARITHMETIC", ret=("INT16", None, None))]),
    E("-", "OPERATOR", "Change of sign and subtraction.", [
        F(S(K("-"), P("operand", att=True)), {"operand": dict(descr="Operand of a unary operator.")},
          [("OP_NEG", "FULL", None)], orig=None, assoc="NONE", prec=9, op="UNARY_ARITHMETIC", title="Change of sign", ret=("INT16", None, None)),
        F(binary("-"), {"left": dict(descr="Left operand."), "right": dict(descr="Right operand.")},
          [("OP_SUB", "FULL", None)], orig=None, assoc=LEFT, prec=6, op="ARITHMETIC", title="Subtraction", ret=("INT16", None, None))]),
    E("*", "OPERATOR", "Multiplication.", [
        F(binary("*"), {"left": dict(descr="Left operand."), "right": dict(descr="Right operand.")}, [("OP_MUL", "FULL", None)], orig=None, assoc=LEFT, prec=8, op="ARITHMETIC", ret=("INT16", None, None))]),
    E("/", "OPERATOR", "Integer division, truncated towards zero.", [
        F(binary("/"), {"left": dict(descr="Left operand."), "right": dict(descr="Right operand.")}, [("OP_DIV", "PARTIAL", "Integer division only")], orig=None, assoc=LEFT, prec=7, op="ARITHMETIC", ret=("INT16", None, None))]),
    E("+", "OPERATOR", "Addition.", [
        F(binary("+"), {"left": dict(descr="Left operand."), "right": dict(descr="Right operand.")}, [("OP_ADD", "FULL", None)], orig=None, assoc=LEFT, prec=6, op="ARITHMETIC", ret=("INT16", None, None))]),
]

for _op, _action, _name in (("=", "OP_EQ", "Equal"), (">", "OP_GT", "Greater than"), ("<", "OP_LT", "Less than")):
    _str_action = _action.replace("OP_", "OP_STR_")
    ENTRIES.append(E(_op, "OPERATOR", f"{_name}: -1 if true, 0 if false.", [
        F(binary(_op), {"left": dict(descr="Left operand."), "right": dict(descr="Right operand.")}, [(_action, "FULL", None)], orig=None, assoc=LEFT, prec=5, op="RELATIONAL",
          title="Between numbers", ret=("INT16", -1, 0), ev="INFERRED"),
        F(S(P("left", "STR_EXPR"), K(_op), P("right", "STR_EXPR")), {"left": dict(descr="Left operand."), "right": dict(descr="Right operand.")},
          [(_str_action, "FULL", None)], orig=f"s{_op}s", assoc=LEFT, prec=5, op="RELATIONAL", title="Between strings", ret=("INT16", -1, 0), ev="INFERRED")]))

BITWISE_NOTE = ("With truth values (comparisons give -1 if true, 0 if false) it also behaves as a conditional "
                "operator: this is a side effect of working bit by bit on signed 16-bit integers, the only numeric type.")

# Truth tables of one bit, in Markdown (each of the 16 bits is computed this way)
NOT_TABLE = ("Each bit of the result:\n\n"
             "| a | `NOT a` |\n|---|---|\n| 0 | 1 |\n| 1 | 0 |\n\n")
AND_TABLE = ("Each bit of the result:\n\n"
             "| a | b | `a AND b` |\n|---|---|---|\n| 0 | 0 | 0 |\n| 0 | 1 | 0 |\n| 1 | 0 | 0 |\n| 1 | 1 | 1 |\n\n")
OR_TABLE = ("Each bit of the result:\n\n"
            "| a | b | `a OR b` |\n|---|---|---|\n| 0 | 0 | 0 |\n| 0 | 1 | 1 |\n| 1 | 0 | 1 |\n| 1 | 1 | 1 |\n\n")

ENTRIES += [
    E("NOT", "OPERATOR", "Bitwise negation: NOT n is -n-1.", [
        F(S(K("NOT"), P("operand")), {"operand": dict(descr="Operand of a unary operator.")}, [("OP_NOT", "FULL", "Bitwise")], orig=None, assoc="NONE", prec=4, op="BITWISE", ret=("INT16", None, None))], notes=NOT_TABLE + BITWISE_NOTE),
    E("AND", "OPERATOR", "Bitwise conjunction.", [
        F(binary("AND"), {"left": dict(descr="Left operand."), "right": dict(descr="Right operand.")}, [("OP_AND", "FULL", "Bitwise")], orig=None, assoc=LEFT, prec=3, op="BITWISE", ret=("INT16", None, None))], notes=AND_TABLE + BITWISE_NOTE),
    E("OR", "OPERATOR", "Bitwise disjunction.", [
        F(binary("OR"), {"left": dict(descr="Left operand."), "right": dict(descr="Right operand.")}, [("OP_OR", "FULL", "Bitwise")], orig=None, assoc=LEFT, prec=2, op="BITWISE", ret=("INT16", None, None))], notes=OR_TABLE + BITWISE_NOTE),
    E("( )", "OPERATOR", "Parentheses: the expression inside is evaluated before what surrounds it.", [
        F(S(L("("), P("expression", "NUM_EXPR", att=True), L(")", att=True)),
          {"expression": dict(descr="Numeric expression to evaluate first.")},
          [("OP_GROUP", "FULL", None)], orig=None, assoc="NONE", op="GROUPING", ret=("INT16", None, None), title="Numeric expression"),
        F(S(L("("), P("expression", "STR_EXPR", att=True), L(")", att=True)),
          {"expression": dict(descr="String expression to evaluate first.")},
          [("OP_GROUP", "FULL", None)], orig=None, assoc="NONE", op="GROUPING", ret=("STRING", None, None), title="String expression")]),
]

# ---------------------------------------------------------------------
# Usage examples. All of them are TO BE VERIFIED (verified = 0) until they
# are tried on a ZX80 or an emulator. verified=True only marks the evidence; the column verified is always 0 (data/verified.csv sets 1).
# manual=True: taken from the manual.
# form = position of the form the example shows (None = the entry in general).
# ---------------------------------------------------------------------
def X(title, code, expected=None, description=None, form=None, manual=False, verified=False):
    return dict(title=title, code=code, expected=expected, description=description, form=form, manual=manual,
                verified=verified)


EXAMPLES = {
    # ------------------------------------------------------------ commands
    "LIST": [
        X("Make a line current", "10 PRINT 1\n20 PRINT 2\n30 PRINT 3\nLIST 20", "All three lines are listed; line 20 is marked with > after its number.",
          "LIST 20 makes line 20 the current line. The listing starts at the top of the program, not at line 20. With LIST 15 "
          "(no such line) the same listing appears with no line marked.", verified=True),
    ],
    "RUN": [
        X("Run the program", "RUN", None, "Clears the variables and runs the program from the first line.", verified=True),
        X("Run from a line", "RUN 100", None, "Clears the variables and runs the program from line 100.", verified=True),
    ],
    "NEW": [
        X("Erase everything", "NEW", "An empty screen.", "Program and variables are erased, as at power-on.", verified=True),
        X("NEW in a program", '10 PRINT "NOW YOU SEE ME..."\n20 NEW\n30 PRINT "AND NOW YOU DONT"',
          "A blank screen with only the cursor; no program is left.",
          "Line 10 prints its text, then NEW erases program and variables and clears the screen, so line 30 never runs.", verified=True),
    ],
    "CONTINUE": [
        X("CONTINUE in a program", '10 PRINT "LINE1"\n20 PRINT "LINE2"\n30 CONTINUE\n40 PRINT "LINE3"',
          "LINE1 and LINE2 alternate until the screen is full: report 5/20.",
          "Run it right after switching on (no earlier interruption): CONTINUE at line 30 acts like GO TO 0. "
          "Program written by the editor.", verified=True),
        X("CONTINUE after that run", "CONTINUE", "A screen full of LINE2.",
          "Typed after the previous example: the system variable still holds the line of the last interruption.", verified=True),
        X("RUN after that run", "RUN", "LINE1 once, then LINE2 until the screen is full.",
          "Same program, run again: the system variable is not reset, so CONTINUE at line 30 no longer goes back to the start.", verified=True),
        X("Resume after STOP", '10 STOP\n20 PRINT "AGAIN"\nRUN\nCONTINUE', "9/10\nAGAIN",
          "RUN stops at line 10 with report {{9/10}}; CONTINUE resumes from line 20.", verified=True),
    ],
    "SAVE": [
        X("Save to tape", "SAVE", None,
          "Start the tape recorder in record before pressing [[NEWLINE]]: system variables, program and variables are saved.", verified=True),
    ],
    "LOAD": [
        X("Load from tape", "LOAD", None,
          "Start the tape recorder in play: the first program found is loaded with its variables.", verified=True),
    ],
    # ---------------------------------------------------------- statements
    "LET": [
        X("Numeric variable", "10 LET A=5\n20 PRINT A*2", "10", "A holds 5 and the program prints twice its value.", form=1, verified=True),
        X("String variable", '10 LET N$="ZX80"\n20 PRINT N$', "ZX80", "N$ holds the text ZX80 and the program prints it.", form=1, verified=True),
        X("Array element", "10 DIM B(3)\n20 LET B(2)=7\n30 PRINT B(2)", "7", "An element of an array dimensioned with DIM receives a value and is read back.", form=1, verified=True),
    ],
    "PRINT": [
        X("String and number together", 'PRINT "A=";A', None,
          "Prints a string followed by the value of A, without spaces.", verified=True),
        X("Print zones", 'PRINT 1,2,3,4', "Four numbers in the four 8-column zones of the line.",
          "The comma moves to the next zone (columns 9, 17, 25).", verified=True),
    ],
    "INPUT": [
        X("Read a number", "10 INPUT N\n20 PRINT N*2", "42", "Run the program, type `21` and press [[NEWLINE]].", verified=True),
        X("Read a string", "10 INPUT A$\n20 PRINT A$", "HELLO",
          "Run the program, type `HELLO` and press [[NEWLINE]] (the quotes appear by themselves).", verified=True),
    ],
    "IF...THEN": [
        X("Conditional jump", "IF J = 152 THEN GO TO 60", None, "Jumps to line 60 if J is 152.", manual=True, verified=True),
        X("Comparing strings", '10 INPUT A$\n20 IF A$="Y" THEN PRINT "YES"', "YES",
          "Run the program, type `Y` and press [[NEWLINE]].", verified=True),
    ],
    "GO TO": [
        X("Endless loop", '10 PRINT "LOOP"\n20 GO TO 10', "LOOP on every line until the screen is full, then 5/10.",
          "Report 5 means the screen is full.", verified=True),
        X("Missing line", '10 GO TO 15\n20 PRINT "HERE"', "HERE",
          "Line 15 does not exist: execution goes on from the next line, 20.", verified=True),
    ],
    "GO SUB": [
        X("Call a subroutine", '10 GO SUB 100\n20 STOP\n100 PRINT "SUB"\n110 RETURN', "SUB\n9/20", "The subroutine at line 100 prints its text; after RETURN, STOP at line 20 ends the run with {{9/20}}.", verified=True),
    ],
    "RETURN": [
        X("Return from a subroutine", '10 GO SUB 100\n20 PRINT "BACK"\n30 STOP\n100 RETURN', "BACK\n9/30", "RETURN goes back to the line after the GO SUB, so BACK is printed before STOP.", verified=True),
        X("RETURN without GO SUB", "10 RETURN", "7/10", "Report 7: RETURN without a matching GO SUB.", verified=True),
    ],
    "FOR...TO": [
        X("Expressions as limits", "FOR I = D*10 TO D*200", None, "Start and end can be expressions.", manual=True, verified=True),
        X("Count from 1 to 3", "10 FOR I=1 TO 3\n20 PRINT I\n30 NEXT I", "1\n2\n3", "The loop runs three times and prints the counter each time.", verified=True),
    ],
    "NEXT": [
        X("End of the loop", "10 FOR I=1 TO 3\n20 PRINT I\n30 NEXT I\n40 PRINT I", "1\n2\n3\n4",
          "After the loop the counter is end+1.", verified=True),
        X("NEXT without FOR", "10 LET I=1\n20 NEXT I", "1/20",
          "Report 1: I exists but is not the counter of an active FOR loop. If I did not exist at all the report would be 2 "
          "(variable not found).", verified=True),
    ],
    "STOP": [
        X("Stop the program", '10 PRINT "A"\n20 STOP\n30 PRINT "B"', "A\n9/20", "CONTINUE would print {{B}}.", verified=True),
    ],
    "DIM": [
        X("Array with a variable size", "DIM A(B)", None, "Creates array A with elements from A(0) to A(B).", manual=True, verified=True),
        X("Use an array", "10 DIM A(5)\n20 LET A(0)=1\n30 LET A(5)=6\n40 PRINT A(0)+A(5)", "7", "DIM A(5) gives the elements 0 to 5; the first and the last are set and added.", verified=True),
        X("Negative size", "DIM A(-10)", "3/-2", "Subscript out of range.", verified=True),
    ],
    "CLEAR": [
        X("Variables are lost", "10 LET A=5\n20 CLEAR\n30 PRINT A", "2/30",
          "After CLEAR, A no longer exists: report 2, variable not found.", verified=True),
    ],
    "CLS": [
        X("Clear the screen", '10 PRINT "HELLO"\n20 CLS', "An empty screen.", "HELLO is printed and then cleared.", verified=True),
    ],
    "POKE": [
        X("Write and read back a byte", "10 LET A=17000\n20 POKE A,123\n30 PRINT PEEK(A)", "123",
          "A must be the address of a free memory location: 17000 is free with a short program and a small screen, but it "
          "depends on the memory fitted and on the program.", verified=True),
    ],
    "RANDOMISE": [
        X("Same numbers every time", "10 RANDOMISE 1\n20 PRINT RND(100)", "The same number every time the program is run.", "The same seed gives the same sequence of random numbers at every run.", verified=True),
        X("Different numbers", "10 RANDOMISE\n20 PRINT RND(100)", "A different number at each run.",
          "Without an argument the seed comes from the video frame counter.", verified=True),
        X("Negative seed", "10 RANDOMISE -5\n20 PRINT RND(100)\n30 GO TO 20", "100\n46\n21\n70\n30\n36\n43\n71\n…",
          "-5 is used as the seed 65531.", verified=True),
    ],
    "REM": [
        X("Comment", "10 REM GUESS THE NUMBER", None, "The line has no effect.", verified=True),
        X("REM with no text", '10 PRINT "A"\n20 REM\n30 PRINT "B"', "A\n0/20",
          "Only {{A}} is printed: the empty REM at line 20 swallows line 30 (ROM bug, see the notes). By the ROM, with `20 REM X` the program prints {{A}} and {{B}}. "
          "Program written by the editor.", verified=True),
    ],
    # ----------------------------------------------------------- functions
    "ABS": [
        X("Absolute value", "PRINT ABS(-5)", "5", "The absolute value of -5 is 5.", verified=True),
        X("The value -32768", "PRINT ABS(-32767-1)", "-32768", "Wrong result, without any error.", verified=True),
    ],
    "CHR$": [
        X("Character from its code", "PRINT CHR$(38)", "A", "In the ZX80 character set A has code 38.", verified=True),
        X("Codes above 255", "PRINT CHR$(256+38)", "A", "The code is taken modulo 256.", verified=True),
    ],
    "CODE": [
        X("Code of a character", 'PRINT CODE("A")', "38", "The letter A has code 38 in the ZX80 character set, which is not ASCII.", verified=True),
        X("Only the first character counts", 'PRINT CODE("ZX80")', "63", "Z has code 63.", verified=True),
        X("Empty string", 'PRINT CODE("")', "1", "The code of the string terminator.", verified=True),
    ],
    "PEEK": [
        X("Read a byte", "PRINT PEEK(16384)", "A number from 0 to 255.",
          "16384 is the first address of the RAM, where the system variables are.", verified=True),
    ],
    "RND": [
        X("Throw a die", "PRINT RND(6)", "A number from 1 to 6.", "RND(6) gives a whole number from 1 to 6, like a die.", verified=True),
        X("A known sequence", "10 RANDOMISE 5\n20 PRINT RND(100)\n30 GO TO 20",
          "1\n46\n84\n93\n10\n4\n82\n59\n69\n86\n16\n90\n54\n27\n69\n97\n94\n97\n62\n45\n92\n54\n52\n…",
          "With the same seed the sequence is always the same; it follows the algorithm in the notes.", verified=True),
        X("Negative argument", "10 RANDOMISE 5\n20 PRINT RND(-10)\n30 GO TO 20",
          "385\n29641\n-11137\n-5037\n5989\n2394\n-12280\n-27507\n-20552\n-9238\n10119\n-7211\n-30416\n17606\n"
          "-20466\n-2617\n-4290\n-2037\n-25164\n28863\n-5507\n-30205\n-31686\n…",
          "-10 is used as 65526: the results go from 1 to 32767 or from -32768 to -10.", verified=True),
    ],
    "STR$": [
        X("Number to string", "STR$(1234)", None, 'Gives the string "1234".', manual=True, verified=True),
        X("Negative number", "PRINT STR$(-56)", "-56", "The minus sign is part of the string.", verified=True),
    ],
    "TL$": [
        X("Remove the first character", 'PRINT TL$("ZX80")', "X80", "TL$ returns the string without its first character.", verified=True),
        X("Empty string", 'PRINT TL$("")', "An empty line.", "The result is the empty string.", verified=True),
    ],
    "USR": [
        X("Call machine code", "10 POKE 17000,33\n20 POKE 17001,100\n30 POKE 17002,0\n40 POKE 17003,201\n50 PRINT USR(17000)", "100",
          "The four bytes are the routine LD HL,100 and RET, and USR returns the value left in HL, here 100.", verified=True),
    ],
    # ----------------------------------------------------------- operators
    "**": [
        X("Power", "PRINT 2**10", "1024", "Two to the power of ten.", verified=True),
        X("Overflow", "10 PRINT 2**15", "6/10", "32768 is out of range: report 6, overflow.", verified=True),
    ],
    "-": [
        X("Change of sign", "PRINT -5", "-5", "The minus sign before a number changes its sign.", form=1, verified=True),
        X("Subtraction", "PRINT 10-3", "7", "Ten minus three.", form=2, verified=True),
    ],
    "*": [
        X("Multiplication", "PRINT 6*7", "42", "Six times seven.", verified=True),
    ],
    "/": [
        X("Integer division", "PRINT 7/2", "3", "The result is truncated.", verified=True),
        X("Truncated towards zero", "PRINT -7/2", "-3", "The quotient -3.5 is cut towards zero, not rounded down.", verified=True),
        X("Division by zero", "PRINT 1/0", "6/-2", "Overflow.", verified=True),
    ],
    "+": [
        X("Addition", "PRINT 2+3", "5", "Two plus three.", verified=True),
    ],
    "=": [
        X("Equal numbers", "PRINT 2=2", "-1", "True gives -1.", form=1, verified=True),
        X("Equal strings", '10 LET A$="YES"\n20 PRINT A$="YES"', "-1", "Two equal strings give -1, which stands for true.", form=2, verified=True),
    ],
    ">": [
        X("Greater than", "PRINT 3>2", "-1", "True gives -1.", form=1, verified=True),
        X("Chained comparisons", "PRINT 3>2>1", "0", "(3>2)>1 means -1>1, which is false.", form=1, verified=True),
        X("Between strings", '10 LET A$="B"\n20 PRINT A$>"A"', "-1", "B comes after A in the character set, so the comparison is true.", form=2),
    ],
    "<": [
        X("Less than", "PRINT 3<2", "0", "False gives 0.", form=1, verified=True),
        X("Between strings", '10 LET A$="A"\n20 PRINT A$<"B"', "-1", "A comes before B in the character set, so the comparison is true.", form=2),
    ],
    "NOT": [
        X("NOT of zero", "PRINT NOT 0", "-1", "Prints -1.", verified=True),
        X("NOT of a number", "PRINT NOT 5", "-6", "Prints -6: NOT n is -n-1.", verified=True),
    ],
    "AND": [
        X("No bits in common", "PRINT 85 AND 170", "0", "Prints 0: no bits in common.", verified=True),
        X("As a condition", "PRINT (3>2) AND (2>1)", "-1", "-1 AND -1 is -1: true.", verified=True),
    ],
    "OR": [
        X("All the bits", "PRINT 85 OR 170", "255", "Prints 255.", verified=True),
    ],
    "( )": [
        X("Change the order", "PRINT (2+3)*4", "20", "Without parentheses, 2+3*4 gives 14.", form=1, verified=True),
        X("Parenthesised string", 'PRINT ("AB")', "AB", "A string in parentheses is the same string.", form=2),
    ],
}

# Things still to do that are not tied to one row (table open_question).
OPEN_QUESTIONS = [
    "Compare the `original_syntax` headings with the printed manual: they come from an OCR transcription.",
]

# Block structures (docs/schema/control-structures.md): FOR...NEXT and GO SUB...RETURN. IF has one line only, so no structure.
# parts: (position, role, [entry names], optional, repeatable); the ids follow the ZX80 block (1, 2, ...).
STRUCTURES = [
    dict(code="FOR_NEXT", name="FOR...NEXT loop", kind="FOR",
         description="Counted loop with a control variable.",
         parts=[(1, "OPEN", ["FOR...TO"], 0, 0), (2, "CLOSE", ["NEXT"], 0, 0)]),
    dict(code="GOSUB_RETURN", name="GO SUB...RETURN subroutine call", kind="GOSUB",
         description="Subroutine call: jumps to a routine and comes back after the call.",
         parts=[(1, "OPEN", ["GO SUB"], 0, 0), (2, "CLOSE", ["RETURN"], 0, 0)]),
]

REFERENCES = [("STOP", "CONTINUE", "SEE_ALSO"), ("RUN", "CLEAR", "SEE_ALSO"),
              ("CHR$", "CODE", "SEE_ALSO"), ("PEEK", "POKE", "SEE_ALSO"),
              ("RND", "RANDOMISE", "SEE_ALSO"), ("SAVE", "LOAD", "SEE_ALSO")]


# ---------------------------------------------------------------------
# SQL generation
# ---------------------------------------------------------------------
def q(v):
    if v is None:
        return "NULL"
    if isinstance(v, bool):
        return "1" if v else "0"
    if isinstance(v, (int, float)):
        return str(v)
    return "'" + str(v).replace("'", "''") + "'"


# Where an entry can be used (entry.usage_mode); entries not listed: not known.
# Tested on the machine: LIST, RUN, CONTINUE, LOAD, SAVE and NEW also work in a program (BOTH);
# INPUT is the only PROGRAM-only entry.
USAGE_MODE = {"INPUT": "PROGRAM",    # as a direct command it gives error 8
              "LIST": "BOTH", "RUN": "BOTH", "CONTINUE": "BOTH", "LOAD": "BOTH", "SAVE": "BOTH", "NEW": "BOTH"}
# Every other entry works both typed alone and in a program: the interpreter runs a direct command like a program line
# (line 0, ROM listing [2]); functions and operators are parts of expressions, so they follow the statements.
for _e in ENTRIES:
    USAGE_MODE.setdefault(_e["name"], "BOTH")

# Entries whose routine in the ROM listing [2] never calls the error restart: they cannot cause a report (entry.no_errors).
NO_ERRORS = {"CLEAR", "CLS", "REM", "NEW", "SAVE", "LOAD", "CONTINUE"}


def row(table, values):
    columns = ", ".join(values)
    return f"INSERT INTO {table} ({columns}) VALUES ({', '.join(q(v) for v in values.values())});"



# ---------------------------------------------------------------------------
# Procedures (table procedure): things the BASIC cannot do alone.
# ---------------------------------------------------------------------------
# INKEY$ emulation: one scan of the keyboard, no waiting. Machine code routine of 80 bytes
# (claude/tools/z80/zx80_inkey.asm) hidden in a REM line and called with USR.
# Checked with our own Z80 emulator (claude/tools/z80/zx80_keys.py): for all 78 keys (39 plain + 39 with SHIFT)
# the value returned equals the MAIN-KEYS table of the ROM; no key = -1, several keys = -2.
# NOT tested on a real ZX80 or on a reference emulator: verified = 0.
INKEY_CODE = bytes([33, 255, 255, 6, 254, 72, 237, 120, 246, 1, 246, 224, 87, 47, 254, 1, 159, 176, 165, 111, 124, 162,
                    103, 203, 0, 237, 120, 56, 237, 31, 203, 20, 68, 77, 121, 60, 40, 38, 203, 40, 159, 246, 38, 46, 5,
                    149, 133, 55, 203, 25, 56, 250, 12, 32, 17, 72, 45, 46, 1, 32, 241, 95, 22, 0, 33, 107, 0, 25, 110,
                    38, 0, 201, 33, 254, 255, 201, 33, 255, 255, 201])
INKEY_ADDR = 16427     # first byte after the REM token of line 1: 16384 + 40 (system variables) + 2 (line number) + 1 (REM)
assert len(INKEY_CODE) == 80

PROCEDURES = [dict(
    code="ZX80_INKEY",
    name="INKEY$ emulation (read one key without waiting)",
    description=(
        "The ZX80 has no INKEY$: the keyboard is read only by the editor, which waits for a key. This routine of 80 bytes "
        "scans the keyboard **once** and returns at once, so a BASIC loop can poll the keys (games, menus). "
        "It is hidden in a REM line (the program text is never moved, so the address is fixed) and called with `USR`.\n\n"
        "**Result** (a number, the ZX80 takes the result of USR from the HL register): the code of the key as in the ROM key table "
        "(L mode, with the SHIFT plane if [[SHIFT]] is held: letters 38-63, digits 28-37, and so on); **-1** = no key; "
        "**-2** = more than one key. [[SHIFT]] alone counts as no key. The code is the same that `CODE` gives for the character.\n\n"
        "**Caveats.** (1) While the BASIC loops, the screen goes blank: the ZX80 builds the picture only inside the keyboard routine "
        "and the editor; a game must accept this or show the picture another way. "
        "A variant that waits for a key and keeps the display (calling the ROM keyboard routine at $013F, result also in HL) "
        "is possible but is not INKEY$. (2) The routine uses no system variable and preserves IY, as USR requires. "
        "(3) Line 1 must stay: if the REM line is edited, deleted, or the program is moved, the address changes."),
    steps=[
        ("BASIC", "1 REM" + " X" * 40,
         "Line 1: a REM with exactly 80 characters after the keyword (here 40 times a space and X, any characters do): "
         "this reserves the 80 bytes at 16427-16506.", "REM",
         "The line is listed with the 80 characters."),
        ("TEXT", "Type the 80 POKE commands, one by one as direct commands (the ZX80 has no DATA and no multi-statement line):\n" +
         "\n".join("POKE %d,%d" % (INKEY_ADDR + i, b) for i, b in enumerate(INKEY_CODE)) +
         "\nThis writes the machine code over the REM text.", None, None,
         "No report is printed for POKE; line 1 now lists as garbage (the bytes are shown as characters), which is normal."),
        ("BASIC", "LET K=USR(%d)" % INKEY_ADDR, None, "USR",
         "K = -1 with no key pressed (take care to release every key), the key code otherwise. "
         "In a program, repeat this line in a loop: `20 LET K=USR(16427)` / `30 IF K=-1 THEN GOTO 20`."),
        ("BASIC", "PRINT K", None, "PRINT",
         "Shows the value: with the key [[A]] held while the line runs (from a program), K = 38, the character code of A; "
         "with no key, -1."),
    ],
    actions=[("IO_KEY", "PARTIAL", "Returns a number (-1 = no key), not a string; the screen is blank while a loop runs.")],
)]


FS = [("glyph", 2, None, "@ $0E00-$0FFF"), ("glyph", 5, None, "@ $0E00-$0FFF"), ("screen_code", 3, None, None),
      ("character_code", 1, "103-105", None), ("keyword", 1, None, "App. II"), ("token", 1, None, "App. II")]
FS += [(tb, 1, None, None) for tb in ("block_structure", "block_structure_part", "data_type", "editor_config",
       "key_read_method", "machine", "machine_peripheral")]
FS += [("error", 1, "99", None)]                      # manual, Appendix I: table of the report codes
FS += [(tb, 1, "106-109", None) for tb in ("memory_area", "program_layout_field", "variable_kind", "variable_layout_field")]
FS += [(tb, 1, None, "App. II") for tb in ("parameter", "parameter_kind")]
FS += [("feature", 1, None, None)]
FS_TABLES = sorted({r[0] for r in FS})


def generate():
    ids = {t: ZX80_ID_BASE for t in ("error_rule", "feature", "entry_error", "example")}   # explicit ids of the tables that were autoincrement
    def next_id(table):
        ids[table] += 1
        return ids[table]
    out = ["-- " + "=" * 69,
           "--  BASIC 2 BASIC - Sinclair ZX80 BASIC (4K)",
           "--  GENERATED FILE from data/zx80.py: edit that file and regenerate.",
           "-- " + "=" * 69, "", "PRAGMA foreign_keys = ON;", "BEGIN;", ""]
    w = out.append
    # ids present in the tables that get fact_source rows before this file adds its rows: the rows of this file are the
    # others (ids can be generated or explicit, so a range of ids is not a safe way to select them)
    w("CREATE TEMP TABLE zx80_before (tb TEXT NOT NULL, id INTEGER NOT NULL, PRIMARY KEY (tb, id));")
    for tb in FS_TABLES:
        w(f"INSERT INTO zx80_before SELECT {q(tb)}, id FROM {tb};")
    w("")
    fs_next = [40000]

    def fact_source(table, row_id, source, page=None, location=None, row_key=None):
        """One fact_source row; row_id may be an SQL expression (the id of the row just inserted)."""
        fs_next[0] += 1
        rid = "NULL" if row_id is None else str(row_id)
        key = "NULL" if row_key is None else q(row_key)
        w(f"INSERT INTO fact_source (id, table_name, row_id, row_key, source_id, page, location) "
          f"VALUES ({fs_next[0]}, {q(table)}, {rid}, {key}, {source}, {q(page)}, {q(location)});")

    layer_id = LAYER["id"]

    w(row("machine", MACHINE))
    w(row("machine_peripheral", dict(machine_id=MACHINE["id"], kind="CASSETTE", provided="NATIVE",
                                     notes="MIC and EAR sockets for a cassette recorder.")))
    w(row("dialect", DIALECT))
    w(row("layer", LAYER))
    w(row("dialect_layer", dict(dialect_id=DIALECT["id"], layer_id=layer_id, position=1)))
    w(row("machine_dialect", dict(machine_id=MACHINE["id"], dialect_id=DIALECT["id"], medium="ROM", is_default=1)))
    w("")
    w(row("charset", dict(machine_id=MACHINE["id"], **CHARSET)))
    for g in zx80_glyphs():
        w(row("glyph", dict(g, evidence="MANUAL")))   # bitmap evidence: the 64 glyphs and their inverses equal the char-set table of the ROM image [5] at $0E00 (tools/z80/zx80_charset_check.py)
    for sc in zx80_screen_codes():
        w(row("screen_code", dict(sc, evidence="MANUAL")))
    w("")
    for area, name, kind, addr, size, order, fixed, points, notes in MEMORY_POINTERS:
        w(row("memory_pointer", dict(layer_id=layer_id, area=area, name=name, kind=kind, address=addr, size=size,
                                     byte_order=order, fixed_value=fixed, points_to=points, notes=notes,
                                     evidence=POINTERS_EVIDENCE)))
    for area, prologue, epilogue, notes in MEMORY_AREAS:
        w(row("memory_area", dict(layer_id=layer_id, area=area, prologue=prologue, epilogue=epilogue, notes=notes,
                                  evidence=MEMORY_EVIDENCE)))
    for k, (name, offset, size, order, descr) in enumerate(PROGRAM_LAYOUT, start=1):
        w(row("program_layout_field", dict(layer_id=layer_id, position=k, name=name, offset=offset, size=size,
                                           byte_order=order, description=descr, evidence=MEMORY_EVIDENCE)))
    for kind, status, notes in LAYER_TABLES:
        w(f"INSERT INTO table_status (table_kind_id, layer_id, status, notes) "
          f"SELECT id, {layer_id}, {q(status)}, {q(notes)} FROM table_kind WHERE code = {q(kind)};")
    for kind, status, notes in MACHINE_TABLES:
        w(f"INSERT INTO table_status (table_kind_id, machine_id, status, notes) "
          f"SELECT id, {MACHINE['id']}, {q(status)}, {q(notes)} FROM table_kind WHERE code = {q(kind)};")
    w("")
    w("")
    for s in SOURCES:
        w(row("source", dict(zip(("id", "title", "author", "publisher", "year", "kind", "url", "notes"), s))))
    w("")
    type_id = {}
    for t in DATA_TYPES:
        tid, code, name, suffix, cls, mn, mx, nbytes, notes = t
        type_id[code] = tid
        std, bcd, signed, signed_ev = STANDARD_TYPE[code]
        w(row("data_type", dict(id=tid, layer_id=layer_id, code=code, name=name, suffix=suffix,
                                type_class_id=TYPE_CLASS[cls], minimum=mn, maximum=mx, bytes=nbytes, notes=notes,
                                standard_type_id=std, is_bcd=bcd, is_signed=signed, signed_evidence=signed_ev,
                                variable_use="SCALAR_ONLY" if code == "STRING" else "SCALAR_AND_INDEXED")))
    w("")
    variable_kind_id = {}
    for vid, code, name, dtype, dims, rule, pattern, max_length, significant, examples, notes in VARIABLE_KINDS:
        variable_kind_id[code] = vid
        w(row("variable_kind", dict(id=vid, layer_id=layer_id, code=code, name=name, data_type_id=type_id[dtype],
                                    dimensions=dims, name_rule=rule, name_pattern=pattern, max_name_length=max_length, significant_chars=significant, examples=examples,
                                    notes=notes, role="LOOP_CONTROL" if code == "LOOP_CONTROL" else "GENERAL")))
    for vcode, layouts in VARIABLE_LAYOUTS.items():
        vid = next(v[0] for v in VARIABLE_KINDS if v[1] == vcode)
        for n, (lname, fields) in enumerate(layouts, start=1):
            for k, (name, offset, size, order, descr) in enumerate(fields, start=1):
                w(row("variable_layout_field", dict(variable_kind_id=vid, layout=n, layout_name=lname, position=k,
                                                    name=name, offset=offset, size=size, byte_order=order,
                                                    description=descr, evidence=MEMORY_EVIDENCE)))
    w("")
    parameter_kind_id = {}
    for pid, code, name, nature, cls, vkind, notes in PARAMETER_KINDS:
        parameter_kind_id[code] = pid
        w(row("parameter_kind", dict(id=pid, layer_id=layer_id, code=code, name=name, nature=nature,
                                     type_class_id=TYPE_CLASS[cls] if cls else None,
                                     variable_kind_id=variable_kind_id[vkind] if vkind else None, notes=notes,
                                     is_line_number=1 if code in LINE_KINDS else 0,
                                     minimum=LINE_KINDS[code][0] if code in LINE_KINDS else None,
                                     maximum=LINE_KINDS[code][1] if code in LINE_KINDS else None,
                                     condition_value=CONDITION_KINDS.get(code))))
    w("")
    for (kcode, storage, loc, fsize, dlimit, maxd, ovf, unf, vk, descr, fields) in CONTROL_STRUCTURES:
        w(f"INSERT INTO control_structure (layer_id, kind_id, storage, location, frame_size, depth_limit, max_depth, "
          f"overflow_error, underflow_error, variable_kind_id, description, evidence) "
          f"SELECT {layer_id}, id, {q(storage)}, {q(loc)}, {fsize}, {q(dlimit)}, {q(maxd)}, {q(ovf)}, {q(unf)}, "
          f"{next(v[0] for v in VARIABLE_KINDS if v[1] == vk) if vk else 'NULL'}, {q(descr)}, 'INFERRED' FROM control_structure_kind WHERE code = {q(kcode)};")
        for k, (fname, off, size, order, fdescr) in enumerate(fields, start=1):
            w(f"INSERT INTO control_structure_field (control_structure_id, position, name, offset, size, byte_order, description, evidence) "
              f"SELECT cs.id, {k}, {q(fname)}, {off}, {size}, {q(order)}, {q(fdescr)}, 'INFERRED' FROM control_structure cs "
              f"JOIN control_structure_kind sk ON sk.id = cs.kind_id WHERE cs.layer_id = {layer_id} AND sk.code = {q(kcode)};")
    for code, value, verified, notes in FEATURES:
        for fvalue in FEATURE_CODE.get((code, value), [value]):
            w(f"INSERT INTO feature (id, layer_id, feature_kind_id, value, evidence, verified, notes) "
              f"SELECT {next_id('feature')}, {layer_id}, id, {q(fvalue)}, {q('MANUAL' if code in FEATURE_MANUAL else 'INFERRED')}, 0, {q(notes)} "
              f"FROM feature_kind WHERE code = {q(code)};")
    w("")
    for code, number, descr in ERRORS:
        w(row("error", dict(layer_id=layer_id, code=code, number=number, message=f"{number}/m", description=descr, trappable=None, evidence="MANUAL")))
    error_codes = {x[0] for x in ERRORS}
    for selector, value, code, cause, verified in ERROR_RULES:
        assert code in error_codes, code
        w(row("error_rule", dict(id=next_id("error_rule"), layer_id=layer_id, selector=selector, selector_value=value, error_code=code,
                                 cause=cause, verified=0)))
    w("")
    keyword_id = {}
    for i, (text, tok, notes) in enumerate(KEYWORDS, start=1):
        keyword_id[text] = i
        w(row("keyword", dict(id=i, layer_id=layer_id, text=text, notes=notes, evidence="INFERRED" if tok == "01" else "MANUAL")))
        if tok:
            w(row("token", dict(keyword_id=i, hex_value=tok, evidence="INFERRED" if tok == "01" else "MANUAL")))
    for cc in zx80_character_codes():
        w(row("character_code", cc))
    w(row("key_position_evidence", dict(machine_id=MACHINE["id"], evidence="PHOTO",
                                        notes="Photograph of the keyboard; positions measured on the picture (left edge of each keycap, one key = 107 pixels), in quarter-unit steps: the second row starts 0.5 key from the left, the third 0.75, the SHIFT row 0.25.")))
    fact_source("key_position_evidence", None, 4, row_key=str(MACHINE["id"]))
    for kr in zx80_key_rows(keyword_id):
        w(row("key_code", dict(layer_id=layer_id, machine_id=MACHINE["id"], operation="ADD", evidence="INFERRED", **kr)))
    w("")
    w(row("editor_config", dict(layer_id=layer_id, position=1, evidence="MANUAL", **EDITOR_CONFIG)))
    cfg = f"(SELECT id FROM editor_config WHERE layer_id = {layer_id} AND code = {q(EDITOR_CONFIG['code'])})"
    for k, (part, op, key, plane, ktext, ev, page, enote) in enumerate(EDITOR_ROWS, start=1):
        kid_sql = "NULL"
        if key:
            kid_sql = (f"(SELECT id FROM key_code WHERE layer_id = {layer_id} AND key = {q(key)} AND "
                       + (f"modifier = {q(plane)}" if plane else "modifier IS NULL") + ")")
        w(f"INSERT INTO editor_row (config_id, part, operation_id, position, key_code_id, key_text, notes, evidence) "
          f"SELECT {cfg}, {q(part)}, id, {k}, {kid_sql}, {q(ktext)}, {q(enote)}, {q(ev)} "
          f"FROM editor_operation WHERE code = {q(op)};")
        fact_source("editor_row", "last_insert_rowid()", 1, page=page)

    assert set(ENTRY_ERRORS) <= {e["name"] for e in ENTRIES}, set(ENTRY_ERRORS) - {e["name"] for e in ENTRIES}
    counter = dict(entry=0, form=0, par=0, node=0)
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
        eid = entry_id[e["name"]] = counter["entry"]
        w(f"-- {e['name']}")
        w(row("entry", dict(id=eid, layer_id=layer_id, name=e["name"], category_id=category_id(e["cat"]),
                            description=e["descr"], notes=e["notes"], usage_mode=usage_mode(e, USAGE_MODE.get(e["name"])),
                            no_errors=1 if e["name"] in NO_ERRORS else 0, evidence="MANUAL")))
        fact_source("entry", eid, 1, location="App. II")
        entry_par_ids = {}                    # (form position, parameter name) -> parameter id
        for k, f in enumerate(e["forms"], start=1):
            counter["form"] += 1
            fid = counter["form"]
            ret = f["ret"]
            w(row("syntax_form", dict(
                id=fid, entry_id=eid, position=k, title=f["title"], description=f["descr"],
                original_syntax=f["orig"],
                return_type_id=type_id[ret[0]] if ret else None,
                return_min=ret[1] if ret else None, return_max=ret[2] if ret else None,
                precedence=f["prec"], associativity=f["assoc"],
                operator_class_id=OPERATOR_CLASS[f["op"]] if f["op"] else None,
                evidence=f["ev"] or "MANUAL")))
            fact_source("syntax_form", fid, 1, location="App. II")
            par_ids = {}
            for name in parameter_names(f["tree"], []):
                d = f["par"].get(name, {})
                pev = d.get("ev", "MANUAL" if d else None)
                counter["par"] += 1
                par_ids[name] = counter["par"]
                w(row("parameter", dict(
                    id=counter["par"], form_id=fid, name=name,
                    conversion=d.get("conversion", "NONE"), error_code=d.get("error"),
                    missing_line=d.get("missing_line"), description=d.get("descr"), evidence=pev)))
                if "limit" in d:
                    lim = d["limit"]
                    w(row("parameter_limit", dict(parameter_id=counter["par"], minimum=lim[0], maximum=lim[1],
                                                  notes=lim[2] if len(lim) > 2 else None, evidence=pev)))
            node(f["tree"], fid, None, 1, par_ids)
            entry_par_ids.update({(k, name): pid for name, pid in par_ids.items()})
            if k == 1 and e["name"] in CONVERSIONS:
                cf, ct, cm, cn = CONVERSIONS[e["name"]]
                w(row("form_conversion", dict(form_id=fid, from_standard_type_id=cf, to_standard_type_id=ct, mode=cm,
                                              notes=cn, evidence="INFERRED")))
            for code, coverage, note in f["actions"]:
                w(f"INSERT INTO form_action (form_id, action_id, coverage, notes) "
                  f"SELECT {fid}, id, {q(coverage)}, {q(note)} FROM action WHERE code = {q(code)};")
        form_ids = {k: counter["form"] - len(e["forms"]) + k for k in range(1, len(e["forms"]) + 1)}
        for k, x in enumerate(ENTRY_ERRORS.get(e["name"], []), start=1):
            assert x["code"] in error_codes, x["code"]
            # a parameter without a form: one row for each form that has it
            targets = ([(x["form"], entry_par_ids[(x["form"], x["par"])])] if x["form"] and x["par"] else
                       [(x["form"], None)] if not x["par"] else
                       [(fk, pid) for (fk, name), pid in entry_par_ids.items() if name == x["par"]])
            assert targets, (e["name"], x)
            for fk, pid in targets:
                w(row("entry_error", dict(id=next_id("entry_error"), entry_id=eid, form_id=form_ids[fk] if fk else None, parameter_id=pid,
                                          error_code=x["code"], operation="REMOVE" if x["remove"] else "ADD",
                                          cause=x["cause"], verified=0, position=k)))
        for k, x in enumerate(EXAMPLES.get(e["name"], []), start=1):
            if not x["form"]:
                assert len(e["forms"]) == 1, ("example without form on a multi-form entry", e["name"], x["title"])
                x = dict(x, form=1)
            w(row("example", dict(id=next_id("example"), entry_id=eid, form_id=form_ids[x["form"]],
                                  position=k, title=x["title"], description=x["description"],
                                  code=x["code"], expected_result=x["expected"], verified=0,
                                  evidence="INFERRED" if x["verified"] else ("MANUAL" if x["manual"] else "INFERRED"))))
            if x["manual"]:
                fact_source("example", "last_insert_rowid()", 1)
        w("")

    for k, text in enumerate(OPEN_QUESTIONS, start=1):
        w(row("open_question", dict(layer_id=layer_id, position=k, question=text)))
    part_id = 0
    for k, sdef in enumerate(STRUCTURES, start=1):
        w(f"INSERT INTO block_structure (id, layer_id, code, name, kind_id, description, operation, redefines_id) VALUES "
          f"({k}, {layer_id}, {q(sdef['code'])}, {q(sdef['name'])}, "
          f"(SELECT id FROM control_structure_kind WHERE code = {q(sdef['kind'])}), {q(sdef['description'])}, 'ADD', NULL);")
        w(f"UPDATE block_structure SET evidence = 'MANUAL' WHERE id = {k};")
        for position, role, names, optional, repeatable in sdef["parts"]:
            for name in names:
                part_id += 1
                w(row("block_structure_part", dict(id=part_id, structure_id=k, position=position, role=role,
                                                   entry_id=entry_id[name], form_id=None, optional=optional, repeatable=repeatable, evidence="MANUAL")))
    for a, b, kind in REFERENCES:
        w(row("reference", dict(entry_id=entry_id[a], related_entry_id=entry_id[b], kind=kind)))
    for k, pr in enumerate(PROCEDURES, start=1):
        w(row("procedure", dict(id=k, code=pr["code"], name=pr["name"], dialect_id=DIALECT["id"], machine_id=None,
                                detail="STEPS", description=pr["description"], verified=0, evidence="INFERRED")))
        for pos, (kind, text, _expl, entry, expected) in enumerate(pr["steps"], start=1):
            w(row("procedure_step", dict(procedure_id=k, position=pos, kind=kind, text=text,
                                         entry_id=entry_id[entry] if entry else None, expected_result=expected)))
        for code, coverage, note in pr["actions"]:
            w(f"INSERT INTO procedure_action (procedure_id, action_id, coverage, notes) "
              f"SELECT {k}, id, {q(coverage)}, {q(note)} FROM action WHERE code = {q(code)};")
    w("")
    w("INSERT INTO key_plane_state (machine_id, code, text) VALUES (%d, 'K_MODE', 'K mode'), (%d, 'L_MODE', 'L mode');" % (MACHINE["id"], MACHINE["id"]))
    # evidence of the rows that state facts of the machine and of its BASIC (message of organizzazione, 2026-12-27)
    for table, join, ev in [
            ("entry_error", "entry_id IN (SELECT id FROM entry WHERE layer_id = %d)" % layer_id, "INFERRED"),
            ("error_rule", "layer_id = %d" % layer_id, "INFERRED"),
            ("parameter_kind", "layer_id = %d" % layer_id, "MANUAL"),
            ("data_type", "layer_id = %d" % layer_id, "MANUAL"),
            ("variable_kind", "layer_id = %d" % layer_id, "MANUAL"),
            ("form_action", "form_id IN (SELECT f.id FROM syntax_form f JOIN entry e ON e.id = f.entry_id WHERE e.layer_id = %d)" % layer_id, "INFERRED"),
            ("procedure_action", "procedure_id IN (SELECT id FROM procedure WHERE dialect_id = %d)" % DIALECT["id"], "INFERRED"),
            ("procedure_step", "procedure_id IN (SELECT id FROM procedure WHERE dialect_id = %d)" % DIALECT["id"], "INFERRED"),
            ("machine", "id = %d" % MACHINE["id"], "MANUAL"),
            ("machine_peripheral", "machine_id = %d" % MACHINE["id"], "MANUAL"),
            ("machine_dialect", "machine_id = %d" % MACHINE["id"], "MANUAL")]:
        w(f"UPDATE {table} SET evidence = {q(ev)} WHERE {join};")
    w("INSERT INTO key_read_method (machine_id, code, text, notes, evidence) VALUES (%d, 'INPUT', 'INPUT', 'The only statement that reads the keyboard: a typed line ended by NEWLINE; there is no INKEY$ or GET.', 'MANUAL');" % MACHINE["id"])
    w("INSERT INTO key_code_read (key_code_id, method_id) SELECT k.id, m.id FROM key_code k, key_read_method m "
      "WHERE k.machine_id = %d AND k.layer_id = %d AND m.machine_id = %d AND m.code = 'INPUT' AND k.is_modifier = 0 "
      "AND (k.plane_state IS NULL OR k.plane_state = 'L_MODE') AND k.code NOT IN (112, 113, 114, 115, 116, 117, 119);" % (MACHINE["id"], layer_id, MACHINE["id"]))
    # source of every MANUAL row without a text reference (message of organizzazione, 2026-12-27): ids from 10001 on
    fs_id = 10000
    for tb, src, page, loc in FS:
        w(f"INSERT INTO fact_source (id, table_name, row_id, source_id, page, location) "
          f"SELECT {fs_id} + ROW_NUMBER() OVER (ORDER BY t.id), {q(tb)}, t.id, {src}, {q(page)}, {q(loc)} FROM {tb} t "
          f"WHERE t.evidence = 'MANUAL' AND t.id NOT IN (SELECT id FROM zx80_before WHERE tb = {q(tb)}){' AND t.id NOT IN (SELECT row_id FROM fact_source WHERE table_name = ' + q(tb) + ' AND source_id = ' + str(src) + ')' };")
        fs_id += 1000
    w("INSERT INTO fact_source (id, table_name, row_key, source_id) SELECT 90001, 'machine_dialect', machine_id || '/' || dialect_id, 1 FROM machine_dialect WHERE machine_id = %d;" % MACHINE["id"])
    # why the syntax of the manual differs from the rebuilt one (message of organizzazione, 2026-12-28): the manual writes the
    # parameters by type ("n" any integer expression, "s" any string expression, "a" an integer variable, "dest" a target of
    # INPUT), the rebuilt syntax by role. Read in the manual: the convention is stated in section 3(a) (page 110).
    CONV = "The printed syntax names a parameter by its type (n integer expression, s string expression), the rebuilt syntax by its role. "
    SD = [("LIST", None, "The printed syntax gives `LIST n` and says in a separate line that LIST alone is the same as LIST 0; the rebuilt syntax shows the optional line number. [1] p. 114"),
          ("RUN", None, "The printed syntax gives `RUN n` and says in a separate line that RUN alone is the same as RUN 1; the rebuilt syntax shows the optional line number. [1] p. 113"),
          ("PRINT", None, "The printed syntax writes `PRINT <list>` and defines the list in a grammar of its own; the rebuilt syntax expands the list into items separated by semicolon or comma. [1] p. 114"),
          ("INPUT", None, "The printed syntax calls the target `dest` (an integer variable, an array element or a string variable); the rebuilt syntax says variable. [1] p. 113"),
          ("IF...THEN", None, CONV + "The condition is an integer expression, true unless it is zero. [1] p. 113"),
          ("GO TO", None, CONV + "The line number is an integer expression. [1] p. 115"),
          ("GO SUB", None, CONV + "The line number is an integer expression. [1] p. 115"),
          ("FOR...TO", None, CONV + "The control variable `a` is an integer variable with a single-character name. [1] p. 115"),
          ("NEXT", None, "The printed syntax calls the variable `a`, an integer variable with a single-character name; the rebuilt syntax says var. [1] p. 115"),
          ("DIM", None, CONV + "The array name is written `a`. [1] p. 115"),
          ("POKE", None, CONV + "Both parameters are integer expressions: an address and a value. [1] p. 115"),
          ("RANDOMISE", None, "The printed syntax gives `RANDOMISE n` and says in a separate line that RANDOMISE alone uses the number of frames displayed; the rebuilt syntax shows the optional seed. [1] p. 115"),
          ("REM", None, "The printed syntax writes `REM any text`; the rebuilt syntax writes the optional text. [1] p. 113"),
          ("ABS", None, CONV + "[1] p. 112"),
          ("CHR$", None, CONV + "[1] p. 110"),
          ("CODE", None, CONV + "[1] p. 111"),
          ("PEEK", None, CONV + "[1] p. 111"),
          ("RND", None, CONV + "[1] p. 112"),
          ("STR$", None, CONV + "[1] p. 110"),
          ("TL$", None, CONV + "[1] p. 110"),
          ("USR", None, CONV + "[1] p. 112"),
          ("=", "Between strings", CONV + "The printed syntax writes the operands as `s`. [1] p. 111"),
          (">", "Between strings", CONV + "The printed syntax writes the operands as `s`. [1] p. 111"),
          ("<", "Between strings", CONV + "The printed syntax writes the operands as `s`. [1] p. 111")]
    for ename, ftitle, text in SD:
        cond = "f.title = %s" % q(ftitle) if ftitle else "f.title IS NULL"
        w(f"INSERT INTO syntax_difference (form_id, kind, description, evidence, verified) "
          f"SELECT f.id, 'NOTATION', {q(text)}, 'MANUAL', 0 FROM syntax_form f JOIN entry e ON e.id = f.entry_id "
          f"WHERE e.layer_id = {layer_id} AND e.name = {q(ename)} AND {cond};")
    # what the reference means (emulators) cannot show (message of emulatori and organizzazione, 2026-12-29)
    for tl_id, (ename, page, what) in enumerate([("LOAD", "112", "loading"), ("SAVE", "113", "saving")], 1):
        w(f"INSERT INTO test_limit (id, machine_id, entry_id, ceiling, reason, evidence, verified) "
          f"SELECT {tl_id}, {MACHINE['id']}, id, 'MANUAL', "
          f"{q('The emulators used as reference (EightyOne, MAME) do not show the ' + what + ' of a cassette (the .o tape format). [1] p. ' + page)}, "
          f"'INFERRED', 0 FROM entry WHERE layer_id = {layer_id} AND name = {q(ename)};")
    for tl_id, (area, ceiling, reason) in enumerate([
            ("Memory and hardware", "MANUAL",
             "The emulators used as reference (EightyOne, MAME) do not show the timing and flicker of the display (the ZX80 builds the "
             "picture only while the ROM waits for a key) or any difference from a real ZX80; the RAM size checks stop at the stack "
             "values for 1K and 16K."),
            ("Keyboard", "MANUAL",
             "The keys are set by the test tool at the level of the keyboard matrix: bounce, held keys and the feel of a real "
             "keyboard are not shown.")], 3):
        w(f"INSERT INTO test_limit (id, machine_id, area, ceiling, reason, evidence, verified) "
          f"VALUES ({tl_id}, {MACHINE['id']}, {q(area)}, {q(ceiling)}, {q(reason)}, 'INFERRED', 0);")
    w("DROP TABLE zx80_before;")
    w("COMMIT;")
    # parties of the layer: the table party is filled by data/lineage.sql, loaded last
    w("")
    w("-- AFTER_LINEAGE")
    for code, role, pos in [("P_JOHN_GRANT", "DEVELOPER", 1), ("O_NINE_TILES", "DEVELOPER", 2), ("O_SCIENCE_OF_CAMBRIDGE_LTD", "PRODUCER", 1)]:
        w(f"INSERT INTO layer_party (layer_id, party_id, role, position) SELECT {layer_id}, id, {q(role)}, {pos} FROM party WHERE code = {q(code)};")
    return "\n".join(out) + "\n"


if __name__ == "__main__":
    target = os.path.join(os.path.dirname(os.path.abspath(__file__)), "zx80.sql")
    with open(target, "w", encoding="utf-8") as f:
        f.write(generate())
    print(f"written {target}")
