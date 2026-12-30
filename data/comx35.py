"""BASIC 2 BASIC - data source for COMX-35 BASIC V1.00 (stage 1: machine, sources, colours, palettes, glyphs).

Generates data/comx35.sql:   python data/comx35.py

ID block of this dialect: 500000 (fx700p 100000, dartmouth 200000, apple1 300000, altair 400000).
One machine (COMX-35: PAL and NTSC versions, ROM revisions 1.01-1.04 and the 80-column board are not separate machines).

Stage 1 (this file): machine, layer, dialect, sources, colours, palettes, the five glyph tables. Stage 2a: the 103
keywords and their tokens. Stage 2b: the 73 errors and the first two features.
Later stages (not written yet): tokens, entries and forms, errors, examples; then the DOS layer and the 80-column
layers ("Andiamo per gradi", user decision 2026-12-04). Nothing here was tested on a real COMX-35: the facts come
from the manuals, the CDP1869 datasheet and the ROM images (see data/sources/comx35/*.md); what only the ROM or the
emulator says is INFERRED.

Glyph tables (user decisions 2026-12-04): five tables, one per distinct character set: 40-column V1.00,
V1.01-V1.03, V1.04, 80-column board v1.0 and v1.1. The 40-column glyphs are 9 rows of raw bytes (bits 7-6 colour
index, bits 5-0 dots); the NTSC machine uses only the first 8 rows (note, not a separate table).
"""

import csv
import os
import sys

ID = 500000
HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "sources", "comx35")

COMX35 = ID + 1
PERIPHERALS = [  # kind, name, provided, notes
    ("CASSETTE", None, "NATIVE", "Tape interface of the main board: PSAVE, PLOAD, DSAVE, DLOAD."),
    ("DISK", None, "EXPANSION", "Disk card (COMX DOS) in the expansion box."),
    ("PRINTER", None, "EXPANSION", "Parallel, serial (RS-232C) or thermal printer card in the expansion box."),
    ("OTHER", "Joystick", "NATIVE", "Keys 0-F and a built-in joystick read as keyboard codes 136-139."),
    ("OTHER", "80-column card", "EXPANSION", "Second video output with 80 columns."),
    ("OTHER", "RAM card", "EXPANSION", "Bank-switched RAM card of the expansion box."),
]
MACHINES = [
    dict(id=COMX35, test_means="EMULATOR", code="COMX35", name="COMX-35", manufacturer="COMX World Operations", year=1983,
         char_encoding="PROPRIETARY", cpu="RCA CDP1802",
         video_kind="TERMINAL_COLOR", video_graphics="TEXT_ONLY", video_provided="NATIVE", sound_kind="NATIVE",
         notes="One machine for the PAL and NTSC versions (the difference is a note: the NTSC machine uses 8 glyph rows "
               "instead of 9, the video mode is chosen by the EF2 line). Video: CDP1869/CDP1870 pair; the BASIC is "
               "in a 16 KB ROM (banner 'BASIC V1.00' in the first revision). Revisions 1.01-1.04 of the ROM and the "
               "80-column board are described in the layers and glyph tables. Not tested on a real machine. No bitmap graphics: the video is "
               "text only (video_graphics TEXT_ONLY, user decision 2026-12-05). A form of pseudo high resolution is possible by selecting the "
               "expanded-size characters, using them to cover part of the screen and redefining their glyphs (a tilemap-like primitive)."),
]

L_CORE = ID + 1
LAYERS = [
    dict(id=L_CORE, code="COMX35_V100_core", name="COMX-35 BASIC V1.00", kind="CORE", author=None, control_name_fallback="NONE", year=1983,
         notes='The BASIC of the first ROM revision, V1.00; revisions 1.01 to 1.04 differ by a few bytes.'),
]

DIALECTS = [
    (dict(id=ID + 1, code="COMX35_BASIC_V100", name="COMX BASIC", version="V1.00", author="COMX World Operations", year=1983,
          description="The BASIC of the COMX-35, a home computer of COMX World Operations, 1983: numbers on 32 bits, six-digit floating point, and words for tape, "
                      "disk and printer that need extra ROM cards.",
          notes="The BASIC of the ROM V1.00, with its words, errors and tables, read in the ROM and in the Introduction manual [2]. "
                "The versions V1.01 to V1.03 of the ROM are the same dialect. Line numbers up to 65534 are accepted; 65535 corrupts the screen (a known bug of this ROM, fixed in later releases) and 65536 wraps to line 0 (TESTED on the Emma 02)."),
     [L_CORE], [(COMX35, 1, "ROM")]),
    # The family of the expansion box (id fixed by comx35_030_expbox.py: DIALECT_EXP = ID + 70001). The row and the core are here
    # because comx35_020_dos.sql (procedures) loads before comx35_030_expbox.sql; the box layer and the optional layers of the
    # cards (DOS, printer, 80 columns) are stacked on it by comx35_030_expbox.py and comx35_100_modules.py.
    (dict(id=ID + 70001, code="COMX35_BASIC_V100_EXPBOX", name="COMX BASIC",
          version="V1.00 (Expansion Box)", author="COMX World Operations", year=None,
          description="The COMX-35 BASIC with the expansion box, which adds the CARD statement and lets a disk controller, a printer interface and an 80-column board be fitted.",
          notes="A family, not a single version: the core BASIC V1.00 plus the expansion box (required) and the optional layers of the cards that fit in it "
                "(disk controller, printer interface, 80-column board). One dialect covers every combination. Year not stated in the sources."),
     [L_CORE], [(COMX35, 0, "OTHER")]),
]

# ---------------------------------------------------------------------
# Sources
# ---------------------------------------------------------------------
SRC_ROM, SRC_MAN2, SRC_MAN1, SRC_TECH, SRC_CDP, SRC_DOS, SRC_ANALYSIS = (ID + k for k in range(1, 8))

# Pages of the Introduction to BASIC Programming (ver 2): the manual's own index (appendix A.4) and section 5.3 for the operators.
# Words the manual neither indexes nor describes (they are INFERRED from the ROM): no entry_source row for this manual.
MANUAL_PAGES = {
    "ABS": "p. 85", "ASC": "p. 93", "ATN": "p. 86", "CALL": "p. 120", "CHR$": "p. 58, 92", "CLD": "p. 105", "CLS": "p. 105",
    "COLOR": "p. 17", "COS": "p. 86", "CPOS": "p. 105", "CTONE": "p. 20", "DATA": "p. 116", "DEFINT": "p. 112", "DEFUS": "p. 112",
    "DEG": "p. 113", "DIM": "p. 114", "DLOAD": "p. 65", "DSAVE": "p. 65", "EDIT": "p. 55, 106", "END": "p. 100", "EOD": "p. 106",
    "EOP": "p. 106", "EXIT": "p. 100", "EXP": "p. 86", "FIXED": "p. 115", "FNUM": "p. 87", "FOR": "p. 47", "FORMAT": "p. 106",
    "FVAL": "p. 92", "GOSUB": "p. 51, 101", "GOTO": "p. 28, 102", "IF": "p. 102, 103", "INPUT": "p. 32, 118", "INT": "p. 87",
    "INUM": "p. 87", "KEY": "p. 74", "LEN": "p. 94", "LET": "p. 82", "LIST": "p. 30, 108", "LOG": "p. 88", "MEM": "p. 121",
    "MID$": "p. 95", "MOD": "p. 88", "MUSIC": "p. 21", "NEW": "p. 37, 108", "NEXT": "p. 47, 103", "NOISE": "p. 23",
    "PEEK": "p. 121", "PI": "p. 89", "PLOAD": "p. 66", "POKE": "p. 83", "PRINT": "p. 56, 119", "PSAVE": "p. 63", "RAD": "p. 115",
    "READ": "p. 116", "REM": "p. 115", "RENUMBER": "p. 108", "RESTORE": "p. 117", "RETURN": "p. 51, 103", "RND": "p. 89",
    "RUN": "p. 110", "SCREEN": "p. 19", "SGN": "p. 89", "SHAPE": "p. 60, 61", "SIN": "p. 89", "SQR": "p. 89", "TAB": "p. 121",
    "TIME": "p. 70", "TIMOUT": "p. 70", "TONE": "p. 24", "TRACE": "p. 111", "USR": "p. 122", "VOLUME": "p. 24", "WAIT": "p. 104",
    "+": "p. 82", "-": "p. 82", "*": "p. 82", "/": "p. 82", "^": "p. 82", "=": "p. 82, 83", "<>": "p. 83", ">": "p. 83", "<": "p. 83",
    ">=": "p. 83", "<=": "p. 83", "AND": "p. 83", "OR": "p. 83", "XOR": "p. 83", "NOT": "p. 83", "( )": "p. 84",
}
NO_MANUAL = {"STR$", "TOUT", "POUT", "DOS"}
# Words with no argument whose ROM code raises no error (handlers table of the V1.00 disassembly: no error code, no call of the argument parser).
# Only these four are set; every other word keeps "errors not recorded" until a source states them (rule A11).
NO_ERRORS = {"REM"}
NO_ERROR_NOTE = "The BASIC gives no error for this word (INFERRED, not run)."
SOURCES = [
    (SRC_ROM, "COMX-35 ROM images", "COMX World Operations", "Emma 02 project (data/Comx)", None, "OTHER", None,
     "comx35.bin (V1.00, md5 2abe3e8eca2bda786359e2e6cca432b2), comx35.1.1.bin (md5 f745a54377f31d264efc4f1ff4e2659f), "
     "comx35.1.2.bin (md5 8e1a4fddcc0f4ec251a677ec05578b6c), comx35.1.3.bin (md5 07d70fdf88caac196ac53d392f02e7d0), "
     "comx.1.04_hsdc.1.00_pal.bin (md5 125dde2b9cb99f490d3f65f3f95432bc), comx.1.04_hsdc.1.00_ntsc.bin (md5 26dc2114b4e8310eaa37fe906be9b3f2), "
     "comix.1.04_hsdc.1.00_pal.bin (md5 363c2a9e5c90a5d155bbaf1baa0221f5), comix.1.04_hsdc.1.00_ntsc.bin (md5 6fb5dd326df651ce0c56f958803fc4e7), "
     "80column.1.0.bin and 80column.1.1.bin (md5 in the source of the 80-column board). The 40-column glyph tables of these images "
     "(ROM $0605) and the 80-column tables ($0800) were compared byte by byte with the stored bitmaps by tools/1802/charset_check.py: all 128 or 256 glyphs of every set match. Kept in the Emma_02 folder, not copied into this project. Year not stated."),
    (SRC_MAN2, "COMX 35 - Introduction to BASIC Programming (ver2)", "COMX World Operations", "COMX World Operations",
     None, "MANUAL", None, "Local copy data/sources/comx35/COMX 35 - Introduction to BASIC Programming (ver2).pdf; "
     "the pages cited are the printed ones (PDF page = printed page + 23). Year not stated."),
    (SRC_MAN1, "COMX 35 Introduction to BASIC Programming (ver 1)", "COMX World Operations", "COMX World Operations",
     None, "MANUAL", None, "Local copy data/sources/comx35/; to compare section by section with ver2. Year not stated. Consulted, no fact cites it."),
    (SRC_TECH, "COMX 35 Technical Manual", "COMX World Operations", "COMX World Operations", None, "MANUAL", None,
     "Local copy data/sources/comx35/COMX35_Technical_Manual.pdf."),
    (SRC_CDP, "CDP1869C, CDP1870C, CDP1876C datasheet (CMOS Peripherals, p. 381)", "RCA", "RCA", None, "OTHER", None,
     "Local copy data/sources/datasheets/cdp1869.pdf (scan). Tables 3, 4 and 5 (colour control, colour format, colour "
     "select); no RGB values are given."),
    (SRC_DOS, "COMX 35 DOS Technical Manual", "COMX World Operations", "COMX World Operations", None, "MANUAL", None,
     "Local copy data/sources/comx35/COMX35_DOS_technical_manual.pdf (for the later DOS layer)."),
    (SRC_ANALYSIS, "COMX-35 ROM analysis notes (this project)", None, "BASIC 2 BASIC", 2026, "OTHER", None,
     "data/sources/comx35/COMX_*.md and COMX_BASIC_V1.00_handlers.csv, produced in the chat 'COMX-35 (e derivati)' with "
     "tools/1802/dis1802.py and emu1802.py; results are INFERRED until tested. Consulted, no fact cites it."),
]

# ---------------------------------------------------------------------
# Keywords and tokens of the V1.00 table (ROM $1100-$132F, 103 rows, 102 distinct tokens: the abbreviation PR shares $86 with PRINT and goes in the table abbreviation).
# As on the Apple I, punctuation and operators are tokens too. The values $B8, $CE, $CF, $D0, $D1, $D7, $E2 are
# internal markers made by the tokeniser (not keywords): string delimiters ($CF/$CE), hexadecimal constants
# (@hhhh -> $D0, #hh -> $E2), binary constants (\...\ -> $E6 ... $B8), variables ($D1 numeric, $D7 string). "!" is
# turned into $80 (REM) by the tokeniser: it is not a table entry, it is recorded as an abbreviation of REM.
# Source: the ROM image (INFERRED from the table layout); classes of the manual in COMX_BASIC_V1.00_analysis.md.
# ---------------------------------------------------------------------
TOKENS = [   # (text, token, ROM offset of the table entry, note)  - ROM V1.00 token table at $1100-$132F
    ('REM', '80', '1100', None),
    ('CLS', '81', '110D', None),
    ('NEW', '82', '1112', None),
    ('RUN', '83', '1117', None),
    ('END', '84', '111C', None),
    ('LET', '85', '1121', None),
    ('PRINT', '86', '1126', None),
    ('GOTO', '87', '1131', None),
    ('IF', '88', '1137', None),
    ('INPUT', '89', '113B', None),
    ('LIST', '8A', '1142', None),
    ('GOSUB', '8B', '1148', None),
    ('RETURN', '8C', '114F', None),
    ('WAIT', '8D', '1157', None),
    ('DIM', '8E', '115D', None),
    ('FOR', '8F', '1162', None),
    ('NEXT', '90', '1167', None),
    ('FIXED', '91', '116D', None),
    ('POKE', '92', '1174', None),
    ('DEG', '93', '117A', None),
    ('RAD', '94', '117F', None),
    ('MUSIC', '95', '1184', None),
    ('DEFINT', '96', '118B', None),
    ('PSAVE', '97', '1193', None),
    ('PLOAD', '98', '119A', None),
    ('DEFUS', '99', '11A1', 'define start of user space'),
    ('EOP', '9A', '11A8', 'prints end-of-program pointer'),
    ('DATA', '9B', '11AD', None),
    ('READ', '9C', '11B3', None),
    ('RESTORE', '9D', '11B9', None),
    ('EOD', '9E', '11C2', '(in manual index)'),
    ('CLD', '9F', '11C7', 'clear data'),
    ('DSAVE', 'A0', '11CC', None),
    ('DLOAD', 'A1', '11D3', None),
    ('TIMOUT', 'A2', '11DA', None),
    ('NOISE', 'A3', '11E2', None),
    ('SCREEN', 'A4', '11E9', None),
    ('COLOR', 'A5', '11F1', None),
    ('CTONE', 'A6', '11F8', None),
    ('TRACE', 'A7', '11FF', None),
    ('CALL', 'A8', '1206', None),
    ('VOLUME', 'A9', '120C', None),
    ('TONE', 'AA', '1214', None),
    ('SHAPE', 'AB', '121A', None),
    ('DOS', 'AC', '1221', 'not in the Introduction manual'),
    ('POUT', 'AD', '1226', 'not in the Introduction manual (emma02: replaced by CARD with the expansion box)'),
    ('EXIT', 'AE', '122C', None),
    ('TIME', 'AF', '1232', None),
    ('CPOS', 'B0', '1238', None),
    ('RENUMBER', 'B1', '123E', None),
    ('EDIT', 'B2', '1248', None),
    ('FORMAT', 'B3', '1105', 'token $B3 is out of order (after EDIT $B2, before TOUT $B4)'),
    ('TOUT', 'B4', '124E', 'not in the Introduction manual'),
    ('AND', 'B5', '12D1', None),
    ('XOR', 'B6', '12D6', None),
    ('OR', 'B7', '12DB', None),
    ('CHR$', 'B9', '12DF', None),
    ('MID$', 'BA', '12E5', None),
    ('^', 'BB', '12EB', 'exponentiation (manual prints it as an up arrow)'),
    ('TAB', 'BC', '12EE', None),
    ('>=', 'BD', '12F3', None),
    ('<=', 'BE', '12F7', None),
    ('<>', 'BF', '12FB', None),
    ('STEP', 'C0', '12FF', None),
    ('TO', 'C1', '1305', None),
    (',', 'C2', '1309', None),
    (';', 'C3', '130C', None),
    (')', 'C4', '130F', None),
    ('THEN', 'C5', '1312', None),
    ('<', 'C6', '1318', None),
    ('>', 'C7', '131B', None),
    ('+', 'C8', '131E', None),
    ('-', 'C9', '1321', None),
    ('*', 'CA', '1324', None),
    ('/', 'CB', '1327', None),
    ('=', 'CC', '132A', None),
    (':', 'CD', '132D', None),
    ('SIN', 'D4', '1254', None),
    ('COS', 'D5', '1259', None),
    ('(', 'D6', '125E', None),
    ('ATN', 'D8', '1261', None),
    ('EXP', 'D9', '1266', None),
    ('LOG', 'DA', '126B', None),
    ('SQR', 'DB', '1270', None),
    ('INT', 'DC', '1275', None),
    ('PEEK', 'DD', '127A', None),
    ('ABS', 'DE', '1280', None),
    ('RND', 'DF', '1285', None),
    ('USR', 'E0', '128A', None),
    ('INUM', 'E1', '128F', None),
    ('FNUM', 'E3', '1295', None),
    ('ASC', 'E4', '129B', None),
    ('LEN', 'E5', '12A0', None),
    ('SGN', 'E7', '12A8', None),
    ('MOD', 'E8', '12AD', None),
    ('NOT', 'EA', '12B2', None),
    ('PI', 'EB', '12B7', None),
    ('FVAL', 'EC', '12BB', None),
    ('STR$', 'ED', '12C1', None),
    ('MEM', 'EE', '12C7', None),
    ('KEY', 'F0', '12CC', 'function: ASCII code of the key pressed, 0 if none'),
]

# Markers the tokeniser writes in the line that are not keywords (ROM $1E30-$1EDC, INFERRED from the disassembly).
INTERNAL_TOKENS = [   # hex, name, role, payload, notes
    ("CF", "String constant start", "STRING_DELIMITER", "the characters up to the closing quote, then $CE",
     "Written for the opening quote."),
    ("CE", "String constant end", "STRING_DELIMITER", None, "Replaces the closing quote (or ends the line)."),
    ("D0", "16-bit hexadecimal constant", "NUMBER", "4 hexadecimal digits as typed", "Written for @."),
    ("E2", "8-bit hexadecimal constant", "NUMBER", "2 hexadecimal digits as typed", "Written for #."),
    ("E6", "Binary constant start", "NUMBER", "the digits typed up to the closing backslash, then $B8",
     "Written for the opening backslash. The ROM keyword table also has an entry for the backslash at $12A5: it is "
     "not stored as a keyword here because the value is an internal token."),
    ("B8", "Binary constant end", "MARKER", None, "Replaces the closing backslash."),
    ("D2", "Numeric constant", "NUMBER", "4 bytes (the value already converted)",
     "Written by the number-conversion code of the tokeniser (ROM $3109 for a zero value, $34EA for the others, then back to "
     "the tokeniser loop at $1E4F): a decimal constant is converted when the line is typed. INFERRED."),
    ("D3", "Numeric constant (second form)", "NUMBER", "4 bytes",
     "Alternative marker written at $34ED instead of $D2 (the choice follows bit 0 of the mode register R8.1: meaning "
     "not established, perhaps integer against floating point). INFERRED."),
    ("D1", "Numeric variable", "VARIABLE", "the name", "Written for a name that is not a keyword (INFERRED)."),
    ("D7", "String variable", "VARIABLE", "the name", "Written for a name ending with $ (INFERRED)."),
]
INTERNAL_ID = {t[0]: ID + 550 + n for n, t in enumerate(INTERNAL_TOKENS, start=1)}
# Marks of the numeric constants inside a numeric expression (parameter_kind_base_mark on NUM_EXPR, radix 10 unmarked).
BASE_MARKS = [   # mark, radix, end_mark, value_bits, internal token, error, notes
    ("#", 16, None, 8, "E2", None, "[2] sec. 5.2-5.3: #F8. Exactly 2 digits: #F and #0 give error 27, #FF is 255, #100 prints 16 and then gives error 30, #G gives error 14 (TESTED on the Emma 02, V1.00 and V1.04). Letter case not tested."),
    ("@", 16, None, 16, "D0", None, "Manual: @1F3, @1F23. Exactly 4 digits: @1F3 gives error 27, @FFFF is 65535, @10000 prints 4096 and then gives error 30 (TESTED on the Emma 02, V1.00 and V1.04). Letter case not tested."),
    ("\\", 2, "\\", 8, "E6", "E38", "Manual: \\10011010\\. Exactly 8 digits: any other count gives error 38 (TESTED on the Emma 02, V1.00 and V1.04)."),
]

# What the user can type instead of the keyword (table abbreviation): the second ROM table entry PR (token $86, entry
# at $112D) and the character ! that the tokeniser (ROM $1E55-$1E6E) replaces with the REM token.
ABBREVIATIONS = [
    ("PRINT", "PR", "Entry at $112D of the ROM token table with the same token $86 as PRINT (INFERRED from the table; "
                    "the manual does not list it). `PR 1+1` prints 2, `PRI 1` gives error 65 and `P. 1` error 21 (TESTED on the Emma 02)."),
    ("REM", "!", "Not in the token table: the tokeniser replaces ! with the REM token $80 and copies the rest of the "
                  "line (INFERRED from the disassembly). In a program `10 !HELLO` is listed as `10 REMHELLO` (no space); typed "
                  "in immediate mode it gives error 27 (TESTED on the Emma 02)."),
]

KEYWORD_ID = {}
KEYWORD_ROWS = []
TOKEN_ROWS = []
for _k, (_text, _tok, _off, _note) in enumerate(TOKENS, start=1):
    KEYWORD_ID[_text] = ID + 400 + _k
    KEYWORD_ROWS.append(dict(id=ID + 400 + _k, layer_id=L_CORE, text=_text, operation="ADD", redefines_id=None,
                             notes=_note))
    TOKEN_ROWS.append(dict(id=ID + 400 + _k, keyword_id=ID + 400 + _k, machine_id=None, hex_value=_tok, context=None,
                           notes="Entry of the ROM token table at $%s." % _off))


# ---------------------------------------------------------------------
# Features of the layer (table feature; only the ones answered so far - the others come with the language stage)
# ---------------------------------------------------------------------
FEATURES = [
    ("STATEMENT_SEPARATOR", ":", False,
     'It is the token `$CD` of the ROM table and ends the item list of PRINT (`$2800`) and the statements the handlers read. Not tested on the machine. [2] sec. 5.3'),
    ("MAX_ARRAY_DIMENSIONS", "2", False, "One or two dimensions, each of size 1 to 255. [2] sec. 5.6"),
    ("DIM_REQUIREMENT", "Always", False,
     "Numeric arrays must be dimensioned with DIM before use. [2] sec. 5.6 String arrays need no DIM: each element exists when it is generated. [2] sec. 5.5"),
    ("STRINGS_AS_ARRAYS", "No", True,
     'The index selects a string, not a character: with A$ = "BASIC", A$(2) gives error 54 (that string is not defined) and A$(2,3) error 35. TESTED on the Emma 02. [2] sec. 5.5'),
    ("LINE_MAX_CHARS", "95 characters", True,
     "The line number is counted. A longer line is cut without an error; a PRINT line cut before its closing quote gives error 22 and is not stored, and a cut inside a keyword can turn it into another word. TESTED on the Emma 02."),
    ("SHARED_NAME_SPACE", "No", True,
     "A scalar and an array with the same name are separate variables: after A = 9 and DIM A(3), A is 9 and A(1) is 0; A$ and A$(1) are separate too. TESTED on the Emma 02. [2] sec. 5.6"),
    ("DEFAULT_NUMERIC_TYPE", "Floating point", False,
     "Every variable letter starts as floating point; DEFINT makes the letters A..var integer. [2] sec. 5.9"),
    ("TYPE_DECLARATION", "By initial letter (DEFxxx)", False,
     "Only DEFINT exists, with the letter as the limit (A up to and including the letter); NEW reverts to floating point."),
    ("MIXED_NUMERIC_MODES", "Error", False,
     "The manual lists error 7 'MIXED MODE calculation encountered'; INUM rounds to integer and FVAL converts to "
     "floating point. ROM: error 7 is raised at $1BC0 only when bits 2 and 3 of R8.1 (the mode flags of the operands) are "
     "both set (ANI $0C / XRI $0C at $1BBA); the meaning of the two bits (integer / floating) is INFERRED. Not tested."),
    ("RELATIONAL_COMPOUND", "One token each", False,
     "<= ($BE), >= ($BD) and <> ($BF) have their own entries in the ROM token table ($12F3-$12FE), placed before < and > "
     "($1318, $131B): the keyword scan takes the first entry that matches, so the compound is found first. The condition "
     "code of IF (ROM $2674-$26AE) tests the single tokens > $C7, < $C6, = $CC, <> $BF, <= $BE, >= $BD; anything else "
     "raises error 16 (UNACCEPTABLE OPERATOR in CONDITIONAL statement). INFERRED from the disassembly; not tested."),
    ("RELATIONAL_REVERSED", "No", False,
     "=<, => and >< have no table entry, so they become two tokens (= and <, = and >, > and <); the condition code of IF "
     "takes the first as the operator and would then have to evaluate an operand that starts with < or >, which is not "
     "an expression. Not traced to the exact error: to verify. Spaces: the tokeniser (ROM $1E55) skips spaces before it "
     "scans the table, so `< >` or `> =` are two tokens, never the compound; INFERRED from the disassembly."),
]


# ---------------------------------------------------------------------
# Errors: the 73 numbers of the manual's appendix A.1 (ver2 p. 133-134, OCR text checked against the layout). The
# interpreter prints only the number ("ERR CODE 30", then "READY": manual section 1) - the ROM has no message text (no
# strings, error raised with CALL $1076 plus one inline byte, 76 call sites, INFERRED), so `message` is the line shown
# and `description` is the explanation of the manual.
# ---------------------------------------------------------------------
ERRORS = [   # (number, manual text of appendix A.1)
    (0, 'Program HALTED by USER'),
    (1, 'Syntax error in ASC or LEN function'),
    (2, 'ARRAY out of RANGE or NOT DIMENSIONED'),
    (3, 'DIMENSION error'),
    (4, 'DEFINT has illegal ending'),
    (5, 'PARENTHESES missing in ARGUMENT'),
    (6, 'ARGUMENT out of range'),
    (7, 'MIXED MODE calculation encountered'),
    (8, 'DIVIDE by ZERO error, or LOG of NEGATIVE NUMBER'),
    (9, 'NON-EXECUTABLE function encountered'),
    (10, 'EXIT command must be used with FOR/NEXT or GOSUB/RETURN'),
    (11, 'FOR/NEXT stack overflow, or FOR/NEXT executed directly'),
    (12, 'Syntax error in FOR'),
    (13, 'GOSUB stack overflow'),
    (14, 'UNACCEPTABLE character in HEXADECIMAL number'),
    (15, 'FLOATING POINT NUMBER too large to be converted to INTEGER or INTEGER MULTIPLY overflow'),
    (16, 'UNACCEPTABLE OPERATOR in CONDITIONAL statement'),
    (17, 'INPUT or FVAL can not be directly executed'),
    (18, 'Must have VARIABLE or STRING name in READ'),
    (19, 'Syntax error in READ or INPUT'),
    (20, 'Syntax error in LEN function'),
    (21, 'Syntax error in ASSIGNMENT statement'),
    (22, 'Missing QUOTE'),
    (23, 'Syntax error in LIST'),
    (24, 'No such WORD found in LIBRARY'),
    (25, 'Syntax error in MID$ function'),
    (26, 'UNACCEPTABLE variable name found in NEXT statement'),
    (27, 'Either a NUMBER or a LETTER is EXPECTED'),
    (28, 'Missing arithmetic PARENTHESES'),
    (29, 'Wrong number of ARGUMENTS in POKE statement'),
    (30, 'UNACCEPTABLE last character in PRINT statement'),
    (31, 'Syntax error in DATA statement'),
    (32, 'No more DATA found'),
    (33, 'No such STRING found in INPUT statement'),
    (34, 'Missing EQUAL sign in ASSIGNMENT statement'),
    (35, 'Missing PARENTHESES in STRING ARRAY'),
    (36, 'Too many ARGUMENTS in USR or CALL'),
    (37, 'Syntax error in CHR$ function'),
    (38, 'UNACCEPTABLE character in BINARY number'),
    (39, 'Line buffer OVERFLOW'),
    (40, 'File not opened for INPUT'),
    (41, 'File not opened for OUTPUT'),
    (42, 'UNACCEPTABLE line end or NON-EXECUTABLE statement'),
    (43, 'STACK OVERFLOW'),
    (44, 'Too many DIGITS in number'),
    (45, 'UNACCEPTABLE character in NUMBER fold'),
    (46, 'No such LINE NUMBER found'),
    (47, 'UNACCEPTABLE operation in IF statement'),
    (48, 'MEMORY OVERFLOW'),
    (49, 'Wrong number of arguments in MOD statement'),
    (50, 'Program TOO LARGE for memory'),
    (51, 'ARGUMENT out of RANGE'),
    (52, 'Wrong number of arguments'),
    (53, 'Wrong number of arguments'),
    (54, 'STRING variable not defined'),
    (55, 'TAPE READ error'),
    (56, 'TAPE WRITE error'),
    (57, 'FILE is not a BASIC program'),
    (58, 'FILE is not BASIC data'),
    (59, 'RESERVED'),
    (60, 'RESERVED'),
    (61, 'RESERVED'),
    (62, 'ROM or ROM CARD not PRESENT'),
    (63, 'Not enough MEMORY for RENUMBER to OPERATE'),
    (64, 'RENUMBER located LINE NUMBER error'),
    (65, 'No such SUBSCRIPT VARIABLE defined'),
    (66, 'STRING is over 127 characters'),
    (67, 'NUMBER OF ARGUMENTS in COLOR MUST BE 1'),
    (68, 'NUMBER OF ARGUMENTS in SCREEN MUST BE 1'),
    (69, 'NUMBER OF ARGUMENTS in CTONE MUST BE 1'),
    (70, 'NUMBER OF ARGUMENTS in VOLUME MUST BE 1'),
    (71, 'NUMBER OF ARGUMENTS in NOISE MUST BE 2'),
    (72, 'NUMBER OF ARGUMENTS in TONE or MUSIC MUST BE 3'),
]

ERROR_ROWS = []
for _n, _text in ERRORS:
    ERROR_ROWS.append(dict(id=ID + 600 + _n, layer_id=L_CORE, code="E%02d" % _n, number=_n,
                           message="ERR CODE %d" % _n, operation="ADD", redefines_id=None,
                           description=("Reserved: the manual gives no meaning." + (" The ROM raises it in LET (helper called by the handler at $2500, INFERRED)." if _n == 59 else "")) if _text == "RESERVED" else _text))


# ---------------------------------------------------------------------
# Data types and kinds of variables (manual ver2, sections 5.2, 5.9 and 3.x on arrays; MANUAL, not tested).
# 26 names per kind: one letter A-Z; the letter is shared by the scalar, the array and (with $) the string.
# The type of a variable is floating point until DEFINT makes the letters A..var integer (table type_declaration,
# added with the entry DEFINT); NEW restores floating point.
# ---------------------------------------------------------------------
TYPE_CLASS = {"NUMERIC": 1, "INTEGER": 2, "REAL": 3, "STRING": 4, "ANY": 5, "BOOLEAN": 6}
DATA_TYPES = [   # code, name, suffix, class, minimum, maximum, max_length, precision, bytes, notes
    ("INT32", "Integer", None, "INTEGER", -2147483647, 2147483647, None, "exact", 4,
     "32-bit signed integers; a number typed without a decimal point or exponent is an integer. [2] sec. 5.2"),
    ("FLOAT", "Floating point", None, "REAL", -0.170141e39, 0.170141e39, None, None, 4,
     "Six significant digits. [2] sec. 5.2"),
    ("STRING", "String", "$", "STRING", None, None, 127, None, None,
     "Up to 127 characters (error 66 beyond that); memory is allocated when the string is generated, no DIM needed."),
]
DATA_TYPE_ID = {t[0]: ID + 700 + k for k, t in enumerate(DATA_TYPES, start=1)}
VARIABLE_KINDS = [   # code, name, data type, dimensions, rule, pattern, max_name_length, significant, examples, notes
    ("FLOAT_VARIABLE", "Floating point variable", "FLOAT", 0, "A single letter A-Z", "^[A-Z]$", 1, 1, "A, Z",
     "Every letter starts as floating point; DEFINT can turn the letters A..var into integers."),
    ("INTEGER_VARIABLE", "Integer variable", "INT32", 0, "A single letter A-Z, declared with DEFINT", "^[A-Z]$", 1, 1,
     "A, D", "A letter of the range of the last DEFINT; NEW reverts it to floating point."),
    ("FLOAT_ARRAY", "Floating point array", "FLOAT", 2, "A single letter A-Z", "^[A-Z]\\($", 1, 1,
     "A(10), G(255,255)", "One or two dimensions, each from 1 to 255, DIM required. The mode is that of the letter."),
    ("INTEGER_ARRAY", "Integer array", "INT32", 2, "A single letter A-Z, declared with DEFINT",
     "^[A-Z]\\($", 1, 1, "B(20)", "As the floating point array; the mode is that of the letter."),
    ("STRING_VARIABLE", "String variable", "STRING", 0, "A single letter A-Z", "^[A-Z]\\$$", 1, 1, "A$, Z$",
     "A$ is the same as A$(0). 26 strings."),
    ("STRING_ARRAY", "String array", "STRING", 1, "A single letter A-Z", "^[A-Z]\\$\\($", 1, 1,
     "C$(10)", "One index, 0-255, no DIM; only the elements that have been generated exist (reading another is an "
     "error)."),
]
VARIABLE_KIND_ID = {t[0]: ID + 710 + k for k, t in enumerate(VARIABLE_KINDS, start=1)}


# ---------------------------------------------------------------------
# Language level: entries, forms, syntax trees, parameters, errors per entry, examples (stage 3).
# Small language for the syntax trees (same as zx80.py, fx700p.py, dartmouth.py, apple1.py).
# Evidence: the forms come from the manual (MANUAL) checked against the ROM handlers (what the ROM shows is marked
# INFERRED in the notes). Examples written by Claude are verified = 0; so are those of the manual (never tested here).
# ---------------------------------------------------------------------
import copy


def _n(kind, children=(), **o):
    return dict(kind=kind, children=list(children), **o)


def S(*c, **o): return _n("SEQUENCE", c, **o)
def C(*c, **o): return _n("CHOICE", c, **o)
def O(x, **o): return _n("OPTIONAL", [x], **o)
def R(x, sep=None, min=1, max=None, **o): return _n("REPEAT", [x], separator=sep, min_occ=min, max_occ=max, **o)
def L(t, **o): return _n("LITERAL", text=t, **o)
def P(name, kind="NUM_EXPR", **o): return _n("PARAMETER", name=name, pkind=kind, **o)
def K(t, **o): return _n("KEYWORD", text=t, **o)


def E(name, cat, descr, forms, notes=None, page=None, usage="BOTH", implemented=1, errors=(), examples=()):
    return dict(name=name, cat=cat, descr=descr, forms=forms, notes=notes, page=page, usage=usage,
                implemented=implemented, errors=list(errors), examples=list(examples))


def F(tree, par=None, actions=(), orig=None, title=None, ret=None, descr=None, ev="MANUAL", page=None,
      prec=None, assoc=None, op=None, noret=False):
    return dict(noret=noret, tree=tree, par=par or {}, actions=list(actions), orig=orig, title=title, ret=ret, descr=descr,
                ev=ev, page=page, prec=prec, assoc=assoc, op=op)


def EE(code, cause=None, verified=False, form=None, par=None):
    return dict(code="E%02d" % code, cause=cause, verified=verified, form=form, par=par)


def X(title, code, expected=None, description=None, form=None, manual=False, page=None):
    return dict(title=title, code=code, expected=expected, description=description, form=form, manual=manual, page=page)


OPERATOR_CLASS = {"ARITHMETIC": 1, "BITWISE": 2, "CONDITIONAL": 3, "LOGICAL": 4, "INDIRECTION": 5,
                  "RELATIONAL": 6, "STRING": 7, "GROUPING": 8, "UNARY_ARITHMETIC": 9, "FUNCTION_CALL": 10}
CATEGORY = {"STATEMENT": 1, "FUNCTION": 3, "OPERATOR": 4, "SYSTEM_VARIABLE": 5, "RESERVED_VARIABLE": 6}

PARAMETER_KINDS = [   # code, name, nature, type class, variable kind, notes
    ("NUM_EXPR", "Numeric expression", "EXPRESSION", "NUMERIC", None,
     "Integer or floating point; the mode follows the variables (DEFINT) and the first operand."),
    ("STR_EXPR", "String expression", "EXPRESSION", "STRING", None, None),
    ("ANY_EXPR", "Numeric or string expression", "EXPRESSION", "ANY", None, None),
    ("NUM_VAR", "Numeric variable name", "VARIABLE", None, "FLOAT_VARIABLE", None),
    ("STR_VAR", "String variable name", "VARIABLE", None, "STRING_VARIABLE", None),
    ("NUM_ARRAY_NAME", "Numeric array name", "ARRAY_NAME", None, "FLOAT_ARRAY", None),
    ("STATEMENT", "Statement", "STATEMENT", None, None, None),
    ("FREE_TEXT", "Free text", "FREE_TEXT", None, None, "Copied literally up to the end of the line."),    ("CONDITION", "Condition", "CONDITION", "BOOLEAN", None,
     "Only a relation is accepted, as in `IF 1<2`: a number or `NOT(0)` after IF gives error 9 or 16 (TESTED on the Emma 02)."),
    ("LINE_NUMBER", "Line number", "EXPRESSION", "NUMERIC", None, "The limits of the program lines are not stated by a source read: the minimum and the maximum are left out."),
]
PARAMETER_KIND_ID = {k[0]: ID + 800 + n for n, k in enumerate(PARAMETER_KINDS, start=1)}

ENTRIES = []          # filled below, one block per group of statements
TYPE_DECLARATIONS = []   # (entry name, data type, selection, reset_by, must_end_line, notes, evidence)


# --- first group: PRINT, GOTO, DEFINT (more groups follow) ------------
ENTRIES += [
    E("PRINT", "STATEMENT",
      "Prints the items on the screen at the cursor. A comma moves to the next column that is a multiple of eight, a "
      "semicolon prints the next item directly after the last one; a separator at the end of the list suppresses the "
      "line end. TAB (expr) and CHR$ (expr, ...) can be used as items. PR is accepted for PRINT.",
      [F(S(K("PRINT"), O(S(P("item", "ANY_EXPR"), O(R(S(C(K(","), K(";")), P("item", "ANY_EXPR")), min=1)),
                           O(C(K(","), K(";")))))),
         par=dict(item=dict(descr="A numeric or string expression; each numeric item may be in a different mode.",
                            error="E30")),
         actions=[("IO_PRINT", "FULL", None)], orig="PRINT [item [separator item] ... [separator]]")],
      notes="Ends on a carriage return or a colon. String items are recognised by the word after PRINT (a string variable, "
            "MID$, CHR$, a string constant or STR$), TAB moves the cursor and anything else is evaluated as a number; any other "
            "word raises error 30 (INFERRED from the ROM).",
      errors=[EE(30, "The list ends with something that is not a separator, or an item starts with a token PRINT "
                     "cannot print.", par="item")],
      examples=[X("Print a string", 'PR "HI COMX-35"', "HI COMX-35", manual=True)]),
    E("GOTO", "STATEMENT",
      "Branches to the line whose number is the value of the expression; the expression can be computed.",
      [F(S(K("GOTO"), P("line", "LINE_NUMBER")),
         par=dict(line=dict(descr="A numeric expression giving a line number (GOTO A+B and GOTO 100*(A-B) are allowed).",
                            error="E46", missing_line="ERROR")),
         actions=[("FLOW_GOTO", "FULL", None)], orig="GOTO expr")],
      errors=[EE(46, "The line number does not exist.", par="line")],
      usage=None,
      examples=[X("Computed branch", "GOTO 100*(A-B)", None, "Branches to the line 100*(A-B).", manual=True)]),
    E("DEFINT", "STATEMENT",
      "Defines integer variables: without an argument all variables (A-Z) and all arrays are floating point; with a "
      "variable name, all variables and arrays from A up to and including that name become integer. NEW reverts "
      "everything to floating point. Without an argument it must end the line (no colon after it).",
      [F(S(K("DEFINT"), O(P("last", "NUM_VAR"))),
         par=dict(last=dict(descr="The last letter of the integer range (A up to this letter).", error="E04")),
         orig="DEFINT [var name]")],
      errors=[EE(4, "DEFINT without an argument is followed by something other than the end of the line.", par="last")],
      usage=None,
      examples=[X("Four integer variables", "DEFINT D", None, "A, B, C and D (and the arrays A(), B(), C(), D()) are integer.",
                  manual=True)]),
]
# --- second group: control, command, declaration and data statements (manual 5.7-5.11) -----
def _op(*names):
    return C(*[K(n) for n in names])


ENTRIES += [
    E("END", "STATEMENT", "Stops the program and returns to direct mode; it can appear anywhere in the program.",
      [F(S(K("END")), actions=[("FLOW_END", "FULL", None)], orig="END")], usage=None),
    E("EXIT", "STATEMENT",
      "Branches to the line given by the expression and leaves one level of FOR/NEXT or GOSUB nesting (clears that "
      "entry of the stack).",
      [F(S(K("EXIT"), P("line", "LINE_NUMBER")),
         par=dict(line=dict(descr="Line number to branch to.", error="E46", missing_line="ERROR")),
         actions=[("FLOW_GOTO", "PARTIAL", "Also removes one FOR/NEXT or GOSUB level from the stack.")],
         orig="EXIT expr")],
      errors=[EE(10, "EXIT used outside a FOR/NEXT loop or a GOSUB.", par=None), EE(46, "The line does not exist.", par="line")],
      usage=None),
    E("FOR", "STATEMENT",
      "Starts a counted loop: the variable runs from the start value to the limit in steps of STEP (default 1). The "
      "mode of the variable (integer or floating point) is the mode of the three expressions. The sign of the step "
      "is tested with zero counted as positive.",
      [F(S(K("FOR"), P("var", "NUM_VAR"), K("="), P("start", "NUM_EXPR"), K("TO"), P("limit", "NUM_EXPR"),
          O(S(K("STEP"), P("incr", "NUM_EXPR")))),
         par=dict(var=dict(descr="Loop control variable.", error="E12"),
                  start=dict(descr="Initial value."), limit=dict(descr="Final value."),
                  incr=dict(descr="Increment; defaults to 1 if STEP is omitted.")),
         actions=[("FLOW_FOR", "FULL", None)], orig="FOR var = expr1 TO expr2 [STEP expr3]")],
      errors=[EE(11, "The FOR/NEXT stack overflows, or FOR/NEXT is executed directly."), EE(12, "Syntax error in FOR.")],
      usage="PROGRAM",
      examples=[X("Count to three", "10 FOR I=1 TO 3\n20 PRINT I\n30 NEXT I", "Prints 1, 2 and 3, one per line "
                  "(spacing of the numbers not checked)", None)]),
    E("NEXT", "STATEMENT",
      "Ends the loop of the last FOR. With a variable name it must be the variable of the last FOR; without one it "
      "closes the last FOR.",
      [F(S(K("NEXT"), O(P("variable", "NUM_VAR"))),
         par=dict(variable=dict(descr="The loop variable; must match the last FOR.", error="E26")),
         actions=[("FLOW_NEXT", "FULL", None)], orig="NEXT [var]")],
      errors=[EE(26, "The variable is not the one of the last FOR.", par="variable")], usage="PROGRAM"),
    E("GOSUB", "STATEMENT",
      "Calls the subroutine that starts at the line given by the expression; RETURN comes back to the next "
      "statement. Nesting is limited by the stack.",
      [F(S(K("GOSUB"), P("line", "LINE_NUMBER")),
         par=dict(line=dict(descr="Line number of the subroutine.", error="E46", missing_line="ERROR")),
         actions=[("FLOW_GOSUB", "FULL", None)], orig="GOSUB expr")],
      errors=[EE(13, "The GOSUB stack overflows."), EE(46, "The line does not exist.", par="line")], usage=None),
    E("RETURN", "STATEMENT", "Returns to the statement after the last GOSUB.",
      [F(S(K("RETURN")), actions=[("FLOW_RETURN", "FULL", None)], orig="RETURN")], usage=None),
    E("IF", "STATEMENT",
      "Executes the statement after the condition only when the comparison is true. THEN is optional. What follows "
      "must be an executable statement: IF A>N THEN 200 is wrong, IF A>B THEN GOTO 200 and IF A>B GOTO 200 are right. "
      "The mode of the first expression decides the mode of the second. Strings are compared only with = and <>. "
      "Observed in the Emma emulator (2026-12-04, user): IF N>127 AND N<144 GOTO 170 raised error 42 once N was "
      "above 127 (AND binds tighter than the relational operators, see the notes of AND); THEN GOTO itself works.",
      [F(S(K("IF"), P("condition", "CONDITION"), O(K("THEN")), P("then", "STATEMENT")),
         title="Condition", par=dict(condition=dict(descr="A relation between two numbers, or between two strings with = or <>.", error="E16")),
         actions=[("FLOW_IF", "FULL", None)], orig="IF condition [THEN] statement")],
      notes="The first word after IF selects the string comparison when it is a string variable, MID$, STR$ or CHR$ "
            "(INFERRED from the ROM); a string constant on the left is not in that list (to test).",
      errors=[EE(16, "A relational operator other than = or <> is used with strings, or the operator is not acceptable.",
                 par="condition"),
              EE(47, "Unacceptable operation in the IF statement."),
              EE(54, "A string variable of the condition has not been set (TESTED on the Emma 02: `IF A$ = \"LIST\" LET B=3 : GOTO 100` with A$ not set).",
                 par="condition")],
      usage=None,
      examples=[X("Several statements after the condition", 'IF A$ = "LIST" LET B=3 : GOTO 100', None,
                  "Both statements after the condition run only when A$ is LIST.", manual=True)]),
    E("WAIT", "STATEMENT",
      "Waits for the given number of units; one unit is about 16000 CPU clock cycles (roughly 8 ms).",
      [F(S(K("WAIT"), K("("), P("time", "NUM_EXPR", att=True), K(")")),
         par=dict(time=dict(descr="Number of units.", error="E06")), orig="WAIT (expr)")],
      errors=[EE(6, "The argument is out of range.", par="time")], usage=None),
    E("CLD", "STATEMENT", "Erases all strings and arrays and resets their pointers.",
      [F(S(K("CLD")), actions=[("VAR_CLEAR", "PARTIAL", "Only strings and arrays.")], orig="CLD")], usage=None),
    E("CLS", "STATEMENT", "Clears the screen from the current cursor position.",
      [F(S(K("CLS")), actions=[("SCREEN_CLS", "FULL", None)], orig="CLS")],
      notes="The clearing starts at the cursor (CPOS can place it) [2].", usage=None),
    E("CPOS", "STATEMENT",
      "Places the cursor at the row and column given; used before CLS, PRINT or SHAPE.",
      [F(S(K("CPOS"), K("("), P("row", "NUM_EXPR", att=True), K(","), P("column", "NUM_EXPR"), K(")")),
         par=dict(row=dict(descr="Row, 0 to 23.", error="E29"), column=dict(descr="Column, 0 to 39.")),
         actions=[("IO_POSITION", "FULL", None)], orig="CPOS (expr, expr)")],
      notes="A wrong argument gives error 29, whose message mentions POKE because the two words share code [2]. With the 80-column board on, CPOS does not move the cursor of the board, which keeps its own: the next PRINT appears on the row after RUN at column 0. TESTED on Emma, 40 columns without the board: the X appears at the given row and column.",
      errors=[EE(29, "Wrong number of arguments (the message speaks of POKE).")], usage=None),
    E("EDIT", "STATEMENT", "Opens the line given by the expression for character editing.",
      [F(S(K("EDIT"), P("line", "LINE_NUMBER")), par=dict(line=dict(descr="Line to edit.")), orig="EDIT expr")],
      usage="DIRECT"),
    E("EOD", "STATEMENT", "Prints the hexadecimal address of the end of the data space.",
      [F(S(K("EOD")), orig="EOD")], usage=None),
    E("EOP", "STATEMENT", "Prints the hexadecimal address of the end of the program.",
      [F(S(K("EOP")), orig="EOP")], usage=None),
    E("FORMAT", "STATEMENT",
      "Sets the field size of the numeric output (1 to 15); FORMAT 0 turns it off. The size is required: FORMAT alone gives error 9 (TESTED on Emma). A number too wide "
      "for the field prints asterisks (a negative number prints a minus sign and N-1 asterisks).",
      [F(S(K("FORMAT"), P("size", "NUM_EXPR")),
         par=dict(size=dict(descr="Field size, 1 to 15; 0 = off.", error="E06")),
         actions=[("IO_FORMAT", "FULL", None)], orig="FORMAT N", ev="TESTED")],
      notes="The word is in the ROM's word table but not in the keyword index of the manual [2]; the ROM raises error 6 for it.",
      errors=[EE(6, "The size is out of range.", par="size"), EE(9, "FORMAT typed without the size (TESTED on Emma).")], usage=None),
    E("LIST", "STATEMENT",
      "Lists the program: all of it, from a line, or between two lines. A line number that does not exist starts at "
      "the next existing line.",
      [F(S(K("LIST")), title="Whole program", actions=[("PROG_LIST", "FULL", None)], orig="LIST"),
       F(S(K("LIST"), P("first", "LINE_NUMBER")), title="From a line", actions=[("PROG_LIST", "FULL", None)],
         orig="LIST expr"),
       F(S(K("LIST"), P("first", "LINE_NUMBER"), K(","), P("last", "LINE_NUMBER")), title="Between two lines",
         actions=[("PROG_LIST", "FULL", None)], orig="LIST expr, expr")],
      errors=[EE(23, "Syntax error in LIST.")], usage="DIRECT"),
    E("NEW", "STATEMENT", "Erases the program, initialises BASIC, the user space and the data space, and resets all variables to floating point.",
      [F(S(K("NEW")), actions=[("PROG_NEW", "FULL", None)], orig="NEW")], usage=None),
    E("RENUMBER", "STATEMENT",
      "Renumbers the program with an increment of 10; with an argument the first line and the increment are that "
      "value. It prints the number of computed branches that cannot be renumbered. The targets known at that moment "
      "are changed.",
      [F(S(K("RENUMBER"), O(P("step", "NUM_EXPR"))),
         par=dict(step=dict(descr="First line and increment.")), orig="RENUMBER [N]")],
      errors=[EE(63, "Not enough memory for RENUMBER."), EE(64, "RENUMBER located a line number error.")],
      usage="DIRECT"),
    E("RUN", "STATEMENT",
      "Runs the program. RUN clears strings and arrays; RUN with a line number starts there and keeps the data; "
      "RUN + converts GOTO/GOSUB targets to absolute addresses (faster; a converted program must not be saved).",
      [F(S(K("RUN")), title="From the start", actions=[("PROG_RUN", "FULL", None)], orig="RUN"),
       F(S(K("RUN"), P("line", "LINE_NUMBER")), title="From a line", par=dict(line=dict(descr="Line number.",
                                                                                       error="E46")),
         actions=[("PROG_RUN", "FULL", None)], orig="RUN expr"),
       F(S(K("RUN"), K("+")), title="With converted branches", actions=[("PROG_RUN", "PARTIAL", "Also converts the targets.")],
         orig="RUN +")],
      errors=[EE(46, "The line does not exist.", form=2, par="line")], usage=None),
    E("TRACE", "STATEMENT",
      "With a non-zero value every executed line prints TR (line number); zero turns the trace off.",
      [F(S(K("TRACE"), P("flag", "NUM_EXPR")), par=dict(flag=dict(descr="Non-zero = on, zero = off.")),
         orig="TRACE expr")], usage=None),
    E("DEFUS", "STATEMENT",
      "Moves the start of the user space to the given address rounded down to a page, minimum $4400 (below that "
      "the program destroys itself); the program is destroyed. PSAVE then saves from $4200; DEFUS 4400 restores "
      "the default.",
      [F(S(K("DEFUS"), P("address", "NUM_EXPR")), par=dict(address=dict(descr="New start of the user space.")),
         actions=[("VAR_RESERVE", "PARTIAL", "Moves the start of the user space.")], orig="DEFUS expr")],
      usage=None),
    E("DEG", "STATEMENT", "Selects degrees as the angle unit of the trigonometric functions.",
      [F(S(K("DEG")), actions=[("MATH_ANGLE_UNIT", "FULL", None)], orig="DEG")], notes="RAD is the preset.",
      usage=None),
    E("RAD", "STATEMENT", "Selects radians as the angle unit of the trigonometric functions (the preset).",
      [F(S(K("RAD")), actions=[("MATH_ANGLE_UNIT", "FULL", None)], orig="RAD")], usage=None),
    E("DIM", "STATEMENT",
      "Reserves memory for numeric arrays of one or two dimensions, up to 255 in each. The mode of the array "
      "(integer or floating point) is that of its letter. Strings need no DIM. RUN with a line number does not clear "
      "the arrays.",
      [F(S(K("DIM"), R(S(P("array", "NUM_ARRAY_NAME"), K("("), P("rows", "NUM_EXPR", att=True),
                         O(S(K(","), P("columns", "NUM_EXPR"))), K(")")), sep=",")),
         par=dict(array=dict(descr="A letter A-Z.", error="E03"), rows=dict(descr="First dimension, 1 to 255."),
                  columns=dict(descr="Second dimension, 1 to 255.")),
         actions=[("VAR_DIM", "FULL", None)], orig="DIM var(expr[,expr]) [, var(expr[,expr])] ...")],
      errors=[EE(2, "Array out of range or not dimensioned."), EE(3, "Dimension error (for instance a second DIM).")],
      usage=None),
    E("FIXED", "STATEMENT",
      "Prints numbers with the given number of digits after the decimal point, rounding; a larger value "
      "returns to the normal output.",
      [F(S(K("FIXED"), P("digits", "NUM_EXPR")), par=dict(digits=dict(descr="Digits after the point.", error="E06")),
         actions=[("IO_FORMAT", "FULL", None)], orig="FIXED expr")],
      errors=[EE(6, "The argument is out of range.", par="digits")], usage=None),
    E("REM", "STATEMENT", "Comment: the rest of the line is ignored. The character ! can be used in its place.",
      [F(S(K("REM"), O(P("text", "FREE_TEXT"))), actions=[("PROG_REM", "FULL", None)], orig="REM text")],
      notes="Only at the start of a line is it guaranteed [2]; the rest of the line is kept as typed (INFERRED).", usage=None),
    E("DATA", "STATEMENT",
      "Holds the items that READ takes in order: expressions, variables and quoted strings.",
      [F(S(K("DATA"), R(P("item", "ANY_EXPR"), sep=",")), par=dict(item=dict(descr="An item.", error="E31")),
         orig="DATA item [, item] ...")],
      errors=[EE(31, "Syntax error in DATA.", par="item")], usage=None,
      examples=[X("Mixed items", 'DATA 2*A, A$(1), "HELLO", B', None, None, manual=True)]),
    E("READ", "STATEMENT",
      "Assigns the next DATA items to the variables; strings are read into string variables. Every READ gives error 21 in V1.04, also in immediate mode, and works in V1.00 (TESTED on the Emma 02).",
      [F(S(K("READ"), R(C(P("variable", "NUM_VAR"), P("string", "STR_VAR")), sep=",")),
         par=dict(variable=dict(descr="Numeric variable.", error="E18"), string=dict(descr="String variable.")),
         orig="READ var [, var] ...")],
      errors=[EE(18, "A READ item is not a variable or string name.", par="variable"),
              EE(19, "Syntax error in READ."), EE(32, "No more DATA found.")], usage=None),
    E("RESTORE", "STATEMENT", "Moves the DATA pointer back to the first DATA item.",
      [F(S(K("RESTORE")), orig="RESTORE")], usage=None),
    E("INPUT", "STATEMENT",
      "Reads values from the keyboard into variables, with the prompt ?. A string variable must be alone in the "
      "list. An optional quoted text is printed before the prompt.",
      [F(S(K("INPUT"), R(P("variable", "NUM_VAR"), sep=",")), title="Numeric variables",
         par=dict(variable=dict(descr="Numeric variable.", error="E19")),
         actions=[("IO_INPUT", "FULL", None)], orig="INPUT var [, var] ..."),
       F(S(K("INPUT"), O(P("prompt", "FREE_TEXT")), P("string", "STR_VAR")), title="String variable",
         par=dict(string=dict(descr="A single string variable; the answer is taken without quotes.", error="E33")),
         actions=[("IO_INPUT", "FULL", None)], orig="INPUT [\"text\"] A$")],
      errors=[EE(17, "INPUT executed directly."), EE(19, "Syntax error in INPUT."),
              EE(33, "No such string found in the INPUT statement.", form=2, par="string")],
      usage="PROGRAM"),
    E("LET", "STATEMENT",
      "Assigns the value of the expression to the variable. LET is optional.",
      [F(S(O(K("LET")), P("variable", "NUM_VAR"),
          O(S(K("(", att=True), P("row", "NUM_EXPR", att=True), O(S(K(","), P("column", "NUM_EXPR"))), K(")", att=True))),
          K("="), P("value", "NUM_EXPR")), title="Numeric",
         par=dict(variable=dict(descr="Numeric variable, or the name of a numeric array when subscripts follow.", error="E21"),
                  row=dict(descr="First subscript.", error="E02"), column=dict(descr="Second subscript.")),
         actions=[("VAR_LET", "FULL", None)], orig="[LET] var = expr"),
       F(S(O(K("LET")), P("string", "STR_VAR"),
           O(S(K("(", att=True), P("index", "NUM_EXPR", att=True), K(")", att=True))),
           K("="), P("text", "STR_EXPR")), title="String",
         par=dict(string=dict(descr="String variable, or the name of a string array when an index follows.", error="E21"),
                  index=dict(descr="Index of the string array, 0-255.")),
         actions=[("VAR_LET", "FULL", None)], orig="[LET] svar = sexpr")],
      notes="After the target the ROM accepts a string variable or a numeric one, then a subscript in parentheses, then the "
            "equal sign: array elements are valid targets (INFERRED from the ROM).",
      errors=[EE(21, "Syntax error in the assignment."), EE(34, "Missing equal sign in the assignment."),
              EE(2, "Array out of range or not dimensioned."),
              EE(27, "A number or a letter is expected: a hexadecimal constant with `@` has fewer than four digits (TESTED on the Emma 02: `@1F3` gives this error, `@01F3` is accepted).")], usage=None,
      examples=[X("Hexadecimal and decimal values", "LET B=#F8: C=@1F3", None, "The manual shows this line; on the Emma 02 `@1F3` gives ERR CODE 27 because `@` needs four hexadecimal digits: `@01F3` works (TESTED).", manual=True)]),
    E("POKE", "STATEMENT",
      "Writes the byte value into memory at the address; use with extreme caution.",
      [F(S(K("POKE"), K("("), P("address", "NUM_EXPR", att=True), K(","), P("value", "NUM_EXPR"), K(")")),
         par=dict(address=dict(descr="Memory address.", error="E29"), value=dict(descr="Byte to write.")),
         actions=[("MEM_POKE", "FULL", None)], orig="POKE (expr1, expr2)")],
      errors=[EE(29, "Wrong number of arguments in POKE.")], usage=None,
      examples=[X("With hexadecimal values", "POKE (@1F23, #FF)", None, None, manual=True)]),
]


# --- third group: functions and operators (manual 5.3-5.5) --------------------------------
FLT = ("FLOAT", None, None)
INTR = ("INT32", None, None)
STRR = ("STRING", None, None)
ONE = dict(expr=dict(descr="A numeric expression."))


def fn(name, kind="NUM_EXPR", arg="expr"):
    """Function written NAME (arg): the keyword, the token ( and ) are separate tokens."""
    return S(K(name), K("(", att=True), P(arg, kind, att=True), K(")", att=True))


def fent(name, descr, action, ret, notes=None, errors=(), kind="NUM_EXPR", par=None, orig=None, ev="MANUAL", examples=()):
    return E(name, "FUNCTION", descr,
             [F(fn(name, kind), par=par or (ONE if kind == "NUM_EXPR" else dict(expr=dict(descr="A string expression."))),
                actions=[(action, "FULL", None)] if action else [], ret=ret, orig=orig or f"{name} (expr)", ev=ev)],
             notes=notes, errors=errors, usage=None, examples=examples)


ENTRIES += [
    fent("ABS", "Absolute value of the expression.", "MATH_ABS", FLT),
    fent("SGN", "+1 for a positive value, 0 for zero, -1 for a negative one.", "MATH_SGN", ("FLOAT", -1, 1)),
    fent("SIN", "Sine of the angle (radians, or degrees after DEG).", "MATH_SIN", FLT, errors=[EE(15, "Argument too large to convert.")]),
    fent("COS", "Cosine of the angle (radians, or degrees after DEG).", "MATH_COS", FLT, errors=[EE(15, "Argument too large to convert.")]),
    fent("ATN", "Arctangent in radians (degrees after DEG).", "MATH_ATN", FLT,
         notes="The example of the manual [2] prints TAN where it means ATN, and PI/3 where the value is PI/4.",
         errors=[EE(15, "Argument too large to convert.")]),
    fent("EXP", "e raised to the power of the expression.", "MATH_EXP", FLT, errors=[EE(15, "Argument too large to convert.")],
         examples=[X("e squared", "PRINT EXP(6/3)", "7.38906", "The manual shows 7.3891; the machine prints 7.38906 (TESTED on the Emma 02).", manual=True)]),
    fent("LOG", "Natural logarithm of the expression.", "MATH_LN", FLT,
         errors=[EE(8, "The argument is negative."), EE(15, "Argument too large to convert.")]),
    fent("SQR", "Square root of the expression.", "MATH_SQR", FLT, errors=[EE(15, "Argument too large to convert.")]),
    fent("INT", "Integer part of the expression (it truncates); the result stays floating point. INUM is the "
                "function that converts to integer mode.", "MATH_INT", FLT),
    fent("INUM", "Converts the expression to integer mode, rounding to the nearest whole number.", "MATH_ROUND", INTR,
         errors=[EE(15, "The number is too large for an integer.")]),
    fent("FNUM", "Rounds the expression to the nearest whole number and converts it to floating point; the opposite of INUM.",
         "MATH_ROUND", FLT),
    E("MOD", "FUNCTION",
      "Remainder of the division: expr1 - (expr1/expr2)*expr2 after both are converted to integers; integer result.",
      [F(S(K("MOD"), K("(", att=True), P("dividend", "NUM_EXPR", att=True), K(","), P("divisor", "NUM_EXPR"),
          K(")", att=True)),
         par=dict(dividend=dict(descr="Dividend."), divisor=dict(descr="Divisor.", error="E49")),
         actions=[("OP_MOD", "FULL", None)], ret=INTR, orig="MOD (expr1, expr2)")],
      errors=[EE(49, "Wrong number of arguments.")], usage=None),
    E("PI", "FUNCTION", "The value 3.14159.",
      [F(S(K("PI")), actions=[("MATH_PI", "FULL", None)], ret=FLT, orig="PI")], usage=None),
    E("RND", "FUNCTION",
      "Without an argument, a random floating-point number from 0 to 1; with an argument, a random integer from 0 up "
      "to but not including the argument.",
      [F(S(K("RND")), title="Random fraction", actions=[("RND_VALUE", "FULL", None)], ret=FLT, orig="RND"),
       F(S(K("RND"), K("(", att=True), P("limit", "NUM_EXPR", att=True), K(")", att=True)), title="Random integer",
         par=dict(limit=dict(descr="Upper limit, not included.")), actions=[("RND_VALUE", "FULL", None)], ret=INTR,
         orig="RND (expr)")],
      notes="The list at the head of section 5.4.1 [2] prints RUN where it means RND.", usage=None),
    fent("PEEK", "Contents of the memory byte at the address, as a floating-point number.", "MEM_PEEK", ("FLOAT", 0, 255),
         par=dict(expr=dict(descr="Memory address.")), orig="PEEK (expr)"),
    E("USR", "FUNCTION", "Calls the machine-code routine at the address and returns its result.",
      [F(S(K("USR"), K("(", att=True), P("address", "NUM_EXPR"), O(S(K(","), P("argument", "NUM_EXPR"))), K(")", att=True)),
         par=dict(address=dict(descr="Address of the routine, in parentheses: USR without them gives error 5 (TESTED on Emma).", error="E05"),
                  argument=dict(descr="Argument passed to the routine; an extra argument is accepted (TESTED on Emma).")),
         actions=[("MEM_CALL", "FULL", None)], ret=FLT, orig="USR (expr [, expr])", ev="TESTED")],
      notes="The text of the manual [2] for USR and CALL has not been read yet: the forms are taken from the battery run on Emma.",
      usage=None),
    fent("ASC", "Code of the first character of the string.", "STR_CODE", FLT, kind="STR_EXPR",
         notes="The result is floating point unless an integer function is used.", errors=[EE(1, "Syntax error in ASC.")],
         orig="ASC (sexpr)"),
    E("CHR$", "FUNCTION",
      "String made of the characters whose codes are the expressions, one per expression; usable as a PRINT item.",
      [F(S(K("CHR$"), K("(", att=True), R(P("code", "NUM_EXPR"), sep=","), K(")", att=True)),
         par=dict(code=dict(descr="A character code.", error="E37")), actions=[("STR_CHR", "FULL", None),
                                                                           ("STR_FROM_CODES", "FULL", None)],
         ret=STRR, orig="CHR$ (expr [, expr] ...)")],
      errors=[EE(37, "Wrong number or value of the arguments.", par="code")], usage=None,
      examples=[X("Three characters", "PRINT CHR$(#41,#42,#43)", "ABC", manual=True)]),
    E("FVAL", "FUNCTION",
      "Evaluates the string as an expression (special to the COMX-35). The string is limited to about 48 characters.",
      [F(S(K("FVAL"), K("(", att=True), P("text", "STR_EXPR", att=True), K(")", att=True)),
         par=dict(text=dict(descr="A string holding an expression.")), actions=[("STR_TO_NUM", "PARTIAL", "Evaluates a whole expression.")],
         ret=FLT, orig="FVAL (sexpr)")],
      errors=[EE(17, "FVAL executed directly."), EE(1, "Syntax error in the string.")], usage="PROGRAM"),
    E("LEN", "FUNCTION", "Number of characters of the string variable, which must be defined.",
      [F(S(K("LEN"), K("(", att=True), P("string", "STR_VAR", att=True), K(")", att=True)),
         par=dict(string=dict(descr="A defined string variable.", error="E20")), actions=[("STR_LEN", "FULL", None)],
         ret=("FLOAT", 0, 127), orig="LEN (string var)")],
      errors=[EE(20, "Syntax error in LEN.", par="string"), EE(54, "The string is not defined.", par="string")],
      usage=None),
    E("MID$", "FUNCTION",
      "Substring of a string variable starting at the first expression (counted from 1), with the length of the second, "
      "or to the end when it is omitted. It replaces LEFT$ and RIGHT$.",
      [F(S(K("MID$"), K("(", att=True), P("string", "STR_VAR", att=True), K(","), P("start", "NUM_EXPR"),
          O(S(K(","), P("length", "NUM_EXPR"))), K(")", att=True)),
         par=dict(string=dict(descr="A string variable.", error="E25"), start=dict(descr="First character, from 1."),
                  length=dict(descr="Number of characters.")),
         actions=[("STR_SUBSTRING", "FULL", None)], ret=STRR, orig="MID$ (string var, expr1 [, expr2])")],
      errors=[EE(25, "Syntax error in MID$.", par="string")], usage=None),
    E("STR$", "FUNCTION", "Converts a number to a string (INFERRED).",
      [F(S(K("STR$"), K("(", att=True), P("value", "NUM_EXPR", att=True), K(")", att=True)),
         par=dict(value=dict(descr="A numeric expression.")), actions=[("STR_FROM_NUM", "FULL", None)], ret=STRR,
         orig="STR$ (expr)", ev="INFERRED")],
      notes="It is in the ROM's word table and PRINT accepts it as a string item, but the manual [2] does not describe it; "
            "the ROM raises error 9 (NON-EXECUTABLE function) for it. The form is a guess to test.",
      errors=[EE(9, "Function that cannot be executed.")], usage=None),
    E("TAB", "FUNCTION", "Moves the cursor to the column given (counted from 0); valid only inside PRINT.",
      [F(S(K("TAB"), K("(", att=True), P("column", "NUM_EXPR", att=True), K(")", att=True)),
         par=dict(column=dict(descr="Column.")), actions=[("IO_POSITION", "PARTIAL", "Only inside PRINT.")],
         noret=True, orig="TAB (expr)")],
      notes="Valid only inside PRINT, where it is an item that moves the cursor.", usage=None),
    E("MEM", "FUNCTION", "Amount of free memory (INFERRED from the name; token $EE).",
      [F(S(K("MEM")), actions=[("MEM_FREE", "FULL", None)], ret=INTR, orig="MEM", ev="INFERRED")],
      notes="The text of the manual [2] for MEM has not been read yet.", usage=None),
    E("KEY", "FUNCTION", "ASCII code of the key being pressed, or 0 if none.",
      [F(S(K("KEY")), actions=[("IO_KEY", "FULL", None)], ret=INTR, orig="KEY")], usage=None,
      notes="KEY takes no argument and is read only: it can stand wherever a value is accepted (K=KEY, PRINT KEY+1), but KEY=5 is a syntax error. TESTED in Emma.",
      examples=[X("Test a key", "IF KEY=65 THEN GOTO 100", None, "Branches while the A key is pressed.", manual=True)]),

    # ---- operators
]


def _bin(name, descr, action, prec, op, kind="NUM_EXPR", ret=FLT, title=None, notes=None, ev="MANUAL", errors=()):
    return E(name, "OPERATOR", descr,
             [F(S(P("a", kind), K(name), P("b", kind)), par=dict(a=dict(descr="Left operand."), b=dict(descr="Right operand.")),
                actions=[(action, "FULL", None)], title=title, ret=ret, prec=prec, op=op, assoc="LEFT",
                orig=f"expr {name} expr", ev=ev)],
             notes=notes, usage=None, errors=errors)


PREC_NOTE = ("Priorities [2]: unary minus and ^ first, * and / second, + and - third, equal priorities left to right; AND, OR, "
             "XOR and NOT have the priority of + and -. The manual [2] does not rank the relational operators: here they "
             "are placed below (INFERRED). Observed in the Emma emulator (2026-12-04, user): IF N>127 AND N<144 GOTO 170 "
             "raised error 42 once N was above 127 and ran while N was below: AND binds tighter than >, so the line is "
             "read as N > (127 AND N) < 144 and the second < is an unacceptable line end. Use a separate IF for each "
             "comparison, or parentheses.")
ENTRIES += [
    E("+", "OPERATOR", "Sum of two numbers; joins two strings.",
      [F(S(P("a", "NUM_EXPR"), K("+"), P("b", "NUM_EXPR")), par=dict(a=dict(descr="Left operand."), b=dict(descr="Right operand.")),
         actions=[("OP_ADD", "FULL", None)], title="Addition", ret=FLT, prec=3, op="ARITHMETIC", assoc="LEFT", orig="expr + expr"),
       F(S(P("a", "STR_EXPR"), K("+"), P("b", "STR_EXPR")), par=dict(a=dict(descr="Left string."), b=dict(descr="Right string.")),
         actions=[("STR_CONCAT", "FULL", None)], title="String concatenation", ret=STRR, prec=3, op="STRING",
         assoc="LEFT", orig="sexpr + sexpr", page="sec. 5.5"),
       F(S(K("+"), P("a", "NUM_EXPR")), par=dict(a=dict(descr="The operand.")), actions=[("OP_POS", "FULL", None)],
         title="Unary plus", ret=FLT, prec=5, op="UNARY_ARITHMETIC", assoc="NONE", orig="+expr", ev="TESTED",
         descr="Leaves the value as it is. Accepted only as the first token of an expression: after another operator, a sign (also a minus) gives error 9. TESTED on the Emma 02.")],
      notes=PREC_NOTE, usage=None),
    E("-", "OPERATOR", "Difference of two numbers; with one operand, the negative of the expression.",
      [F(S(P("a", "NUM_EXPR"), K("-"), P("b", "NUM_EXPR")), par=dict(a=dict(descr="Left operand."), b=dict(descr="Right operand.")),
         actions=[("OP_SUB", "FULL", None)], title="Subtraction", ret=FLT, prec=3, op="ARITHMETIC", assoc="LEFT",
         orig="expr - expr"),
       F(S(K("-"), P("a", "NUM_EXPR")), par=dict(a=dict(descr="The operand.")), actions=[("OP_NEG", "FULL", None)],
         title="Unary minus", ret=FLT, prec=5, op="UNARY_ARITHMETIC", assoc="NONE", orig="-expr")], usage=None),
    _bin("*", "Product of two numbers.", "OP_MUL", 4, "ARITHMETIC"),
    _bin("/", "Quotient of two numbers.", "OP_DIV", 4, "ARITHMETIC",
         errors=[EE(8, "Division by zero (TESTED on the Emma 02: `PRINT 1/0` with no printer on the screen shows ERR CODE 8).")]),
    _bin("^", "First number raised to the power of the second.", "OP_POWER", 5, "ARITHMETIC"),
    _bin("AND", "Logical AND of the two values after conversion to integers.", "OP_AND", 3, "LOGICAL", ret=INTR),
    _bin("OR", "Logical OR of the two values after conversion to integers.", "OP_OR", 3, "LOGICAL", ret=INTR),
    _bin("XOR", "Logical exclusive OR of the two values after conversion to integers.", "OP_OR", 3, "LOGICAL", ret=INTR,
         notes=None),
    E("NOT", "OPERATOR", "Logical NOT of the value after conversion to an integer; its operand must be in parentheses.",
      [F(S(K("NOT"), K("(", att=True), P("a", "NUM_EXPR", att=True), K(")", att=True)),
         par=dict(a=dict(descr="The operand.")), actions=[("OP_NOT", "FULL", None)], ret=INTR, prec=3, op="LOGICAL",
         assoc="NONE", orig="NOT (expr)")], usage=None),
]
for _n_, _d_, _a_, _a2_ in [("=", "True when the two values are equal.", "OP_EQ", "OP_STR_EQ"),
                            ("<>", "True when the two values differ.", "OP_NE", "OP_STR_NE"),
                            (">", "True when the first is greater than the second.", "OP_GT", None),
                            ("<", "True when the first is less than the second.", "OP_LT", None),
                            (">=", "True when the first is greater than or equal to the second.", "OP_GE", None),
                            ("<=", "True when the first is less than or equal to the second.", "OP_LE", None)]:
    _forms = [F(S(P("a", "NUM_EXPR"), K(_n_), P("b", "NUM_EXPR")), par=dict(a=dict(descr="Left operand."), b=dict(descr="Right operand.")),
                actions=[(_a_, "FULL", None)], title="Numbers", ret=("INT32", 0, 1), prec=2, op="RELATIONAL", assoc=None,
                orig="expr %s expr" % _n_, ev="INFERRED")]
    if _a2_:
        _forms.append(F(S(P("a", "STR_VAR"), K(_n_), P("b", "STR_EXPR")),
                        par=dict(a=dict(descr="Left string: a string variable. A string literal here gives error 9.", error="E09"),
                                 b=dict(descr="Right string: a variable or a literal.")),
                        actions=[(_a2_, "FULL", None)], title="Strings", ret=("INT32", 0, 1), prec=2, op="RELATIONAL",
                        assoc=None, orig="svar %s sexpr" % _n_, ev="TESTED"))
    ENTRIES.append(E(_n_, "OPERATOR", _d_ + " Only used in IF; the result is a condition, not a number.", _forms,
                     notes="Strings can be compared only with = and <>." if _a2_ else "Not defined for strings: an ordering comparison of strings gives error 47 (TESTED on Emma).", usage=None,
                     errors=[EE(9, "A string literal as the left operand of the comparison (TESTED on Emma).", par="a")] if _a2_ else ()))
ENTRIES += [
    E("( )", "OPERATOR", "Groups part of an expression.",
      [F(S(K("("), P("a", "NUM_EXPR", att=True), K(")", att=True)), par=dict(a=dict(descr="The grouped expression.", error="E28")),
         actions=[("OP_GROUP", "FULL", None)], ret=FLT, prec=6, op="GROUPING", assoc="NONE", orig="(expr)")],
      errors=[EE(28, "Parenthesis missing.", par="a")], usage=None),
]


# --- fourth group: system, cassette, sound and video statements (manual 3.13-3.16, 5.x) ---
def A(name, kind="NUM_EXPR", first=False):
    return P(name, kind, att=True) if first else P(name, kind)


def paren(*params):
    """( p1 , p2 , ... ) with the parenthesis attached to the keyword."""
    items = [K("(", att=True)]
    for k, p in enumerate(params):
        if k:
            items.append(K(","))
        items.append(p)
    items.append(K(")", att=True))
    return items


ENTRIES += [
    E("CALL", "STATEMENT", "Calls the machine-code routine at the address (INFERRED).",
      [F(S(K("CALL"), K("(", att=True), P("address", "NUM_EXPR"),
           O(S(K(","), P("argument1", "NUM_EXPR"), O(S(K(","), P("argument2", "NUM_EXPR"))))), K(")", att=True)),
         par=dict(address=dict(descr="Address of the routine, in parentheses: CALL 49152 without them gives error 5 (TESTED on Emma).", error="E05"),
                  argument1=dict(descr="First argument passed to the routine."), argument2=dict(descr="Second argument passed to the routine.")),
         actions=[("MEM_CALL", "FULL", None)], orig="CALL (expr [, expr [, expr]])", ev="TESTED")],
      notes="The text of the manual [2] for CALL and USR has not been read yet: the form is inferred from the ROM word table.",
      usage=None),
    E("TIME", "STATEMENT", "Sets the alarm clock: the number of units (50 per second on PAL) after which TIMOUT fires.",
      [F(S(K("TIME"), *paren(P("units", "NUM_EXPR", att=True))), par=dict(units=dict(descr="Units of 1/50 s.", error="E29")),
         orig="TIME (expr)")],
      notes="The manual [2] elsewhere speaks of 60 units per second on NTSC.", errors=[EE(29, "Wrong number of arguments (the message speaks of POKE).")],
      usage=None),
    E("TIMOUT", "STATEMENT",
      "When the time set by TIME has elapsed, branches to the subroutine at the line given; RETURN goes back to the "
      "statement after TIMOUT. The clock can be set again inside the subroutine.",
      [F(S(K("TIMOUT"), *paren(P("line", "LINE_NUMBER", att=True))), par=dict(line=dict(descr="Line of the subroutine called when the time has elapsed.", error="E46", missing_line="ERROR")),
         actions=[("FLOW_GOSUB", "PARTIAL", "Called when the time has elapsed.")], orig="TIMOUT (expr)")],
      notes="Spelled TIMOUT in the ROM; the Superboard list has TIMEOUT.", usage=None,
      examples=[X("Set the alarm subroutine", "TIMOUT(1000)", None, None, manual=True)]),
    E("PSAVE", "STATEMENT",
      "Saves the program to cassette from the start of the user space ($4200), machine code included.",
      [F(S(K("PSAVE")), actions=[("TAPE_PROG_SAVE", "FULL", None)], orig="PSAVE")], usage=None),
    E("PLOAD", "STATEMENT",
      "Loads a program from cassette after clearing the user memory; if the load fails the original program should remain.",
      [F(S(K("PLOAD")), actions=[("TAPE_PROG_LOAD", "FULL", None)], orig="PLOAD")],
      errors=[EE(57, "The file is not a BASIC program.")], usage=None),
    E("DSAVE", "STATEMENT", "Saves the data (numbers, strings and arrays) to cassette.",
      [F(S(K("DSAVE")), actions=[("TAPE_DATA_SAVE", "FULL", None)], orig="DSAVE")], usage=None),
    E("DLOAD", "STATEMENT",
      "Loads data from cassette after the program, overwriting the existing data and dimensioning the saved arrays; "
      "editing the program afterwards wipes the data.",
      [F(S(K("DLOAD")), actions=[("TAPE_DATA_LOAD", "FULL", None)], orig="DLOAD")],
      errors=[EE(57, "The file is not a BASIC program.")], usage=None),
    E("TOUT", "STATEMENT",
      "Has no visible effect when typed as a direct command on the bare machine; with the printer card switched on, the output that follows goes to the screen (TESTED). In a program line it hangs the machine. The Superboard replaces "
      "it with `USB` and the 1.04 ROM with `BAUD`.",
      [F(S(K("TOUT")), orig=None, ev="INFERRED")],
      notes="Not described in the Introduction manual [2]. It looks like the tone generator of the tape output (INFERRED, not fully "
            "understood). TESTED on the Emma 02: as a direct command it returns to READY; the line `10 TOUT` hangs the machine, a "
            "fault that the manual of the Superboard V1.2 [30102] lists when it replaces TOUT with USB. TESTED on the Emma 02 (2026-12-18) with a printer card switched on by `CARD P2`: after `TOUT` the commands typed next appear on the screen again.",
      usage=None),
    E("DOS", "STATEMENT", "Enters the disk operating system; without the ROM card it raises error 62 (INFERRED).",
      [F(S(K("DOS")), orig=None, ev="INFERRED")], errors=[EE(62, "ROM or ROM card not present.")],
      notes="Part of the DOS layer, to describe when that layer is added.", usage=None),
    E("POUT", "STATEMENT",
      "Starts the printer ROM card found in one of the three card slots; without such a card it raises error 62.",
      [F(S(K("POUT")), orig=None, ev="INFERRED")], errors=[EE(62, "ROM or ROM card not present.")],
      notes="Not described in the Introduction manual [2]. It works like DOS, which looks for the DOS card instead; the search for "
            "a printer card is INFERRED from the ROM, error 62 is TESTED on the Emma 02 without cards. With the box ROM, a program line `POUT` gave error 21 and, typed directly with the printer card on, the machine stopped answering (TESTED, cause not known). The expansion box and the "
            "Superboard replace POUT with CARD.", usage=None),
    E("VOLUME", "STATEMENT", "Sets the volume of the sound statements issued afterwards.",
      [F(S(K("VOLUME"), *paren(P("level", "NUM_EXPR", att=True))), par=dict(level=dict(descr="Volume; the range is to check (0-15).", error="E70")),
         orig="VOLUME (expr)")], errors=[EE(70, "The number of arguments must be 1.", par="level")], usage=None),
    E("MUSIC", "STATEMENT",
      "Plays a note until replaced: note 1-7 (DO to TI; 0 = off), octave 1-8, amplitude 0-15. MUSIC (0,0,0) stops it.",
      [F(S(K("MUSIC"), *paren(P("note", "NUM_EXPR", att=True), P("octave", "NUM_EXPR"), P("amplitude", "NUM_EXPR"))),
         par=dict(note=dict(descr="Note 1-7, 0 = off.", error="E72"), octave=dict(descr="Octave 1-8."),
                  amplitude=dict(descr="Amplitude 0-15; one program text of the manual says 0-9.")),
         orig="MUSIC (X, Y, Z)")], errors=[EE(72, "The number of arguments must be 3.", par="note")], usage=None),
    E("TONE", "STATEMENT", "Plays a continuous tone: frequency step (128 steps), octave 1-8, amplitude.",
      [F(S(K("TONE"), *paren(P("frequency", "NUM_EXPR", att=True), P("octave", "NUM_EXPR"), P("amplitude", "NUM_EXPR"))),
         par=dict(frequency=dict(descr="Frequency step.", error="E72"), octave=dict(descr="Octave 1-8."),
                  amplitude=dict(descr="Amplitude.")), orig="TONE (X, Y, Z)")],
      errors=[EE(72, "The number of arguments must be 3.", par="frequency")], usage=None),
    E("NOISE", "STATEMENT", "Plays noise: range 1-8 and amplitude 0-15; NOISE (0,0) stops it.",
      [F(S(K("NOISE"), *paren(P("range", "NUM_EXPR", att=True), P("amplitude", "NUM_EXPR"))),
         par=dict(range=dict(descr="Range 1-8, 0 = off.", error="E71"), amplitude=dict(descr="Amplitude 0-15.")),
         orig="NOISE (Y, Z)")], errors=[EE(71, "The number of arguments must be 2.", par="range")], usage=None),
    E("COLOR", "STATEMENT",
      "Selects the colour of the characters printed afterwards, 1 to 12; the default is 12.",
      [F(S(K("COLOR"), *paren(P("colour", "NUM_EXPR", att=True))),
         par=dict(colour=dict(descr="Colour 1-12.", error="E67")), orig="COLOR (X)")],
      errors=[EE(67, "The number of arguments must be 1.", par="colour")], notes="The colour numbers are in table 2.3.1 [2]. Values outside 1 to 12 raise no error: the ROM takes the group (1-4, 5-8, 9 and above) and the two low bits of the offset in the group, so 0 acts as 4, 13 as 9, 14 as 10, 15 as 11, 16 as 12, 17 as 9 and -1 as 11 (TESTED on Emma, 7 values).", usage=None),
    E("SCREEN", "STATEMENT", "Selects the background colour of the screen, 1 to 8; the default is 1.",
      [F(S(K("SCREEN"), *paren(P("colour", "NUM_EXPR", att=True))),
         par=dict(colour=dict(descr="Background 1-8.", error="E68")), orig="SCREEN (X)")],
      errors=[EE(68, "The number of arguments must be 1.", par="colour")], notes="The background numbers are in table 2.3.2 [2].", usage=None),
    E("CTONE", "STATEMENT", "Turns the colour-tone effect on (non-zero) or off (zero).",
      [F(S(K("CTONE"), *paren(P("flag", "NUM_EXPR", att=True))), par=dict(flag=dict(descr="Zero = off.", error="E69")),
         orig="CTONE (X)")],
      notes="Sets the CFC bit of the CDP1869: in this mode the character colour is a luminance of a single hue (INFERRED).",
      errors=[EE(69, "The number of arguments must be 1.", par="flag")], usage=None),
    E("SHAPE", "STATEMENT",
      "Redefines a character: the code and a string of 18 hex digits (PAL) or 16 (NTSC) for the 9 or 8 rows; extra digits are ignored.",
      [F(S(K("SHAPE"), *paren(P("code", "NUM_EXPR", att=True), P("rows", "STR_EXPR"))),
         par=dict(code=dict(descr="Character code.", error="E72"), rows=dict(descr="Hex digits of the rows.")),
         orig='SHAPE (code, "hex")')],
      errors=[EE(72, "The number of arguments must be 3 (message shared with TONE and MUSIC).", par="code")], usage=None),
]


# --- examples for the entries that had none (decision 2026-11-29: every entry has at least one example) -------------
# Written by Claude from the manual and the ROM: verified = 0 (to verify on the machine or an emulator).
EXTRA_EXAMPLES = {
    "( )": [X("Parentheses change the order", "PRINT (2+3)*4", "20", "The sum is computed first.")],
    "+": [X("Sum of numbers", "PRINT 2+3", "5"), X("Joining strings", 'LET A$="AB"+"CD"\nPRINT A$', "ABCD",
                                                  "Strings are joined with +.")],
    "-": [X("Subtraction", "PRINT 7-2", "5", form=1), X("Unary minus", "PRINT -4+1", "-3", form=2)],
    "*": [X("Product", "PRINT 6*7", "42")],
    "/": [X("Quotient", "PRINT 7/2", "3.5")],
    "^": [X("Power", "PRINT 2^3", "7.99999", "The result is not exact: the machine prints 7.99999 (TESTED on the Emma 02).")],
    "=": [X("Numbers", "IF 3=3 THEN PRINT 1", "1", form=1), X("Strings", 'LET A$="X"\nIF A$="X" THEN PRINT 1', "1", form=2)],
    "<>": [X("Numbers", "IF 3<>4 THEN PRINT 1", "1", form=1), X("Strings", 'LET A$="X"\nIF A$<>"Y" THEN PRINT 1', "1", form=2)],
    ">": [X("Greater than", "IF 4>3 THEN PRINT 1", "1")],
    "<": [X("Less than", "IF 3<4 THEN PRINT 1", "1")],
    ">=": [X("Greater or equal", "IF 4>=4 THEN PRINT 1", "1")],
    "<=": [X("Less or equal", "IF 4<=4 THEN PRINT 1", "1")],
    "AND": [X("Logical AND", "PRINT 12 AND 10", "8", "Both values are converted to integers: 1100 AND 1010 = 1000.")],
    "OR": [X("Logical OR", "PRINT 12 OR 10", "14", "1100 OR 1010 = 1110.")],
    "XOR": [X("Logical XOR", "PRINT 12 XOR 10", "6", "1100 XOR 1010 = 0110.")],
    "NOT": [X("Logical NOT", "PRINT NOT(0)", "255", "The operand must be in parentheses; the machine prints 255 (TESTED on the Emma 02).")],
    "ABS": [X("Absolute value", "PRINT ABS(-5)", "5")],
    "SGN": [X("Sign", "PRINT SGN(-5)", "-1")],
    "SIN": [X("Sine in radians", "PRINT SIN(0)", "0")],
    "COS": [X("Cosine in radians", "PRINT COS(0)", "1")],
    "ATN": [X("Arctangent", "PRINT ATN(1)", ".785399", "The result is PI/4 radians; the machine prints no zero before the point (TESTED on the Emma 02).")],
    "LOG": [X("Natural logarithm", "PRINT LOG(1)", "0")],
    "SQR": [X("Square root", "PRINT SQR(16)", "4")],
    "INT": [X("Integer part", "PRINT INT(3.7)", "3", "The result stays floating point.")],
    "INUM": [X("Rounding to integer", "PRINT INUM(3.7)", "4", "INUM rounds to the nearest whole number.")],
    "FNUM": [X("Rounding to floating point", "PRINT FNUM(3.7)", "4")],
    "MOD": [X("Remainder", "PRINT MOD(7,3)", "1")],
    "PI": [X("The constant", "PRINT PI", "3.14159")],
    "RND": [X("Random fraction", "PRINT RND", None, "A number from 0 up to 1, different at each run.", form=1),
            X("Random integer", "PRINT RND(6)", None, "An integer from 0 to 5.", form=2)],
    "PEEK": [X("Read a byte", "PRINT PEEK(@4200)", "80", "The byte at address $4200, the start of the user space; the Emma 02 gave 80 (TESTED).")],
    "USR": [X("Call and use the result", "PRINT USR(@4400)", None, "Runs the machine-code routine at $4400 (INFERRED form).")],
    "MEM": [X("Free memory", "PRINT MEM", None, "The amount of free memory (INFERRED).")],
    "ASC": [X("Code of a character", 'LET A$="A"\nPRINT ASC(A$)', "65")],
    "LEN": [X("Length of a string", 'LET A$="HELLO"\nPRINT LEN(A$)', "5")],
    "MID$": [X("Part of a string", 'LET A$="HELLO"\nPRINT MID$(A$,2,3)', "ELL")],
    "STR$": [X("Number to string", "PRINT STR$(12)", None, "INFERRED form: the ROM accepts STR$ as a PRINT item.")],
    "FVAL": [X("Evaluate a string", '10 LET A$="2*3"\n20 PRINT FVAL(A$)', "6", "Evaluates the expression held in the string; it cannot be executed directly. RUN clears the variables, so the string is set inside the program.")],
    "TAB": [X("Move the cursor", 'PRINT TAB(10);"X"', None, "Prints X at column 10.")],
    "END": [X("Stop the program", "10 PRINT 1\n20 END\n30 PRINT 2", "1", "Line 30 is not reached.")],
    "EXIT": [X("Leave a subroutine", "10 GOSUB 100\n20 END\n100 EXIT 20", None, "Branches to line 20 and removes the GOSUB level.")],
    "GOSUB": [X("Call a subroutine", '10 GOSUB 100\n20 END\n100 PRINT "SUB"\n110 RETURN', "SUB")],
    "RETURN": [X("Come back", '10 GOSUB 100\n20 PRINT "BACK"\n30 END\n100 RETURN', "BACK")],
    "NEXT": [X("Close a loop", "10 FOR I=1 TO 2\n20 PRINT I\n30 NEXT I", "1\n2")],
    "INPUT": [X("Read a number", "10 INPUT A\n20 PRINT A", None, "Waits for a number and prints it back; on the Emma 02 the answer 7 shows ?7 and then 7 (TESTED).")],
    "DIM": [X("Array of ten elements", "10 DIM A(10)\n20 LET A(1)=5\n30 PRINT A(1)", "5")],
    "REM": [X("Comment", "10 REM THE NEXT LINE PRINTS 1\n20 PRINT 1", "1")],
    "READ": [X("Read data", "10 READ A\n20 PRINT A\n30 DATA 5", "5")],
    "RESTORE": [X("Read again", "10 READ A\n20 RESTORE\n30 READ B\n40 PRINT A;B\n50 DATA 5", "55", "Both variables get the first item; the two numbers are printed with no space between them (TESTED on the Emma 02).")],
    "CLD": [X("Clear strings and arrays", 'LET A$="X"\nCLD', None, "A$ no longer exists afterwards.")],
    "CLS": [X("Clear the screen", "CLS", None, "The screen is cleared from the cursor.")],
    "CPOS": [X("Place the cursor", 'CPOS(5,10)\nPRINT "X"', None, "Prints X at row 5, column 10.")],
    "EDIT": [X("Edit a line", "EDIT 10", None, "Shows line 10 with the cursor on it.")],
    "EOD": [X("End of data", "EOD", None, "Prints the hexadecimal address of the end of the data space.")],
    "EOP": [X("End of program", "EOP", None, "Prints the hexadecimal address of the end of the program.")],
    "FIXED": [X("Two decimals", "FIXED 2\nPRINT 3.14159", "3.14")],
    "FORMAT": [X("Field of six", "FORMAT 6\nPRINT 12", None, "The number is printed in a field of six characters, so 12 comes out with four spaces before it (TESTED on the Emma 02).")],
    "LIST": [X("List a range", "LIST 10,30", None, "Lists the lines from 10 to 30.", form=3)],
    "NEW": [X("Erase the program", "NEW", None, "The program is erased and the variables become floating point.")],
    "RENUMBER": [X("Renumber by ten", "RENUMBER", None, "The lines are numbered 10, 20, 30...")],
    "RUN": [X("Run the program", "10 PRINT 1\nRUN", "1", form=1)],
    "TRACE": [X("Trace on", "TRACE 1", None, "Each executed line then prints TR and its number; TRACE 0 turns it off.")],
    "DEFUS": [X("Move the user space", "DEFUS @4800", None, "The program is destroyed and the user space starts at $4800.")],
    "DEG": [X("Degrees", "DEG\nPRINT SIN(90)", "1")],
    "RAD": [X("Radians", "RAD\nPRINT SIN(0)", "0")],
    "WAIT": [X("Short pause", "WAIT(100)", None, "Waits about 100 units of 8 ms.")],
    "CALL": [X("Call machine code", "CALL @4400", None, "Runs the routine at $4400 (INFERRED form).")],
    "TIME": [X("Set the alarm", "TIME(500)", None, "TIMOUT fires after 500 units (10 s on PAL).")],
    "PSAVE": [X("Save the program", "PSAVE", None, "Writes the program to the tape.")],
    "PLOAD": [X("Load a program", "PLOAD", None, "Loads a program from the tape after clearing the user memory.")],
    "DSAVE": [X("Save the data", "DSAVE", None, "Writes the variables to the tape.")],
    "DLOAD": [X("Load the data", "DLOAD", None, "Loads the variables from the tape.")],
    "TOUT": [X("Direct command", "TOUT", None, "Returns to READY with no visible effect on the bare machine; with the printer on, the output goes to the screen (TESTED on the Emma 02); as a program line it hangs.")],
    "DOS": [X("Without the card", "DOS", None, "Without the DOS ROM card the BASIC raises error 62.")],
    "POUT": [X("Without the card", "POUT", None, "Without a printer ROM card the BASIC raises error 62 (TESTED on the Emma 02).")],
    "VOLUME": [X("Volume 10", "VOLUME(10)", None, "Applies to the sound statements that follow.")],
    "MUSIC": [X("Play a note", "MUSIC(1,4,10)", None, "DO of octave 4, amplitude 10; MUSIC(0,0,0) stops it.")],
    "TONE": [X("Continuous tone", "TONE(64,4,10)", None, "A tone of frequency step 64, octave 4.")],
    "NOISE": [X("Noise", "NOISE(4,10)", None, "Noise of range 4, amplitude 10; NOISE(0,0) stops it.")],
    "COLOR": [X("Select a colour", "COLOR(3)\nPRINT \"X\"", None, "Prints in colour 3 of table 2.3.1 [2].")],
    "SCREEN": [X("Select the background", "SCREEN(2)", None, "Background colour 2 of table 2.3.2 [2].")],
    "CTONE": [X("Colour-tone mode", "CTONE(1)", None, "Turns the colour-tone effect on; CTONE(0) turns it off.")],
    "SHAPE": [X("Redefine a character", 'SHAPE(65,"FF818181818181FF81")', None, "Character 65 gets a new shape (PAL: 18 hex digits).")],
}
for _e in ENTRIES:
    _e["examples"] += EXTRA_EXAMPLES.pop(_e["name"], [])
assert not EXTRA_EXAMPLES, EXTRA_EXAMPLES.keys()

# --- actions of the forms that had none (decision 2026-11-29: every form has an action) ----------------------------
EXTRA_ACTIONS = {
    "DATA": [("DATA_DEFINE", "FULL", None)], "READ": [("DATA_READ", "FULL", None)],
    "RESTORE": [("DATA_RESTORE", "FULL", None)],
    "TOUT": [("SYS_NO_EFFECT", "FULL", "On the bare machine it has no visible effect as a direct command; with the printer on, the output goes to the screen (TESTED); in a program line it hangs.")],
    "DOS": [("SYS_NO_EFFECT", "FULL", "Without the DOS ROM card the word gives error 62 (the DOS layer gives it a meaning).")],
    "POUT": [("SYS_CARD_START", "FULL", "Starts the printer ROM card; error 62 when none is found.")],
    # actions added by the database chat (request 5, reply 2026-12-04); linked by code
    "DEFINT": [("VAR_TYPE_DECLARE", "FULL", None)], "EDIT": [("PROG_EDIT", "FULL", None)],
    "RENUMBER": [("PROG_RENUMBER", "FULL", None)], "TRACE": [("PROG_TRACE", "FULL", None)],
    "EOP": [("MEM_PROGRAM_END", "FULL", None)], "EOD": [("MEM_DATA_END", "FULL", None)],
    "WAIT": [("TIME_WAIT", "FULL", None)], "TIME": [("TIME_SET_TIMER", "FULL", None)],
    "TIMOUT": [("TIME_ON_TIMEOUT", "FULL", None)],
    "MUSIC": [("SOUND_NOTE", "FULL", None)], "TONE": [("SOUND_TONE", "FULL", None)],
    "NOISE": [("SOUND_NOISE", "FULL", None)], "VOLUME": [("SOUND_VOLUME", "FULL", None)],
    "COLOR": [("SCREEN_COLOR", "FULL", None)], "SCREEN": [("SCREEN_BACKGROUND", "FULL", None)],
    "CTONE": [("SCREEN_COLOR_MODE", "FULL", None)], "SHAPE": [("SCREEN_DEFINE_CHAR", "FULL", None)],
    "XOR": [("OP_XOR", "FULL", None)],
}
for _e in ENTRIES:
    if _e["name"] == "XOR":                      # OP_OR was a false equivalent: waits for OP_XOR (request 5)
        _e["forms"][0]["actions"] = []
    for _a in EXTRA_ACTIONS.pop(_e["name"], []):
        _e["forms"][0]["actions"].append(_a)
assert not EXTRA_ACTIONS

# --- descriptions of the parameters that had none ----------------------------------------------------------------
PAR_DESCR = {
    ("IF", "then"): "The statement executed when the condition is true (it can be a GOTO; a bare line number is not accepted).",
    ("LIST", "first"): "First line to list (a missing line starts at the next existing one).",
    ("LIST", "last"): "Last line to list.",
    ("REM", "text"): "The comment; the rest of the line is ignored.",
    ("INPUT", "prompt"): "Optional quoted text printed before the prompt.",
    ("LET", "value"): "The value assigned; its mode (integer or floating point) is that of the variable.",
    ("LET", "text"): "The string assigned (up to 127 characters).",
}
for _e in ENTRIES:
    for _f in _e["forms"]:
        for _name in list(PAR_DESCR):
            if _name[0] == _e["name"]:
                _f["par"].setdefault(_name[1], dict(descr=PAR_DESCR[_name]))
                if "descr" not in _f["par"][_name[1]]:
                    _f["par"][_name[1]]["descr"] = PAR_DESCR[_name]

# --- formulaic parameter names (rule of 2026-12-13, docs/schema/formulaic-parameters.md) -------------------------------
# (entry, old name) -> (new name, fixed description or None to keep). Two-operand operators: a/b -> left/right; single
# operand -> operand. The details that the old descriptions carried and the fixed text does not are added to the entry notes.
_EXPR = "Numeric expression the function is applied to."
FORMULAIC = {
    ("PRINT", "item"): ("item", "Value or text to print; repeatable."),
    ("GOTO", "line"): ("line", "Target line number."), ("GOSUB", "line"): ("line", "Target line number."),
    ("RUN", "line"): ("line", "Target line number."),
    ("NEXT", "variable"): ("var", "Loop control variable."),
    ("IF", "then"): ("statement", "Statement run when the condition is true."),
    ("LIST", "first"): ("first", "First line of the range."), ("LIST", "last"): ("last", "Last line of the range."),
    ("DIM", "array"): ("array", "Name of the array."),
    ("DIM", "rows"): ("size_1", "Highest subscript of the first dimension."),
    ("DIM", "columns"): ("size_2", "Highest subscript of the second dimension."),
    ("REM", "text"): ("text", "Comment ignored by the interpreter."),
    ("DATA", "item"): ("value", "Constant stored for READ."),
    ("READ", "variable"): ("variable", "Variable that receives the next DATA value."),
    ("READ", "string"): ("variable", "Variable that receives the next DATA value."),
    ("INPUT", "variable"): ("variable", "Variable that receives the typed value; repeatable."),
    ("INPUT", "string"): ("variable", "Variable that receives the typed value; repeatable."),
    ("INPUT", "prompt"): ("prompt", "Text shown before the question mark."),
    ("LET", "variable"): ("variable", "Variable that receives the value."),
    ("LET", "string"): ("variable", "Variable that receives the value."),
    ("LET", "value"): ("expression", "Value assigned."), ("LET", "text"): ("expression", "Value assigned."),
    ("LET", "row"): ("subscript_1", None), ("LET", "column"): ("subscript_2", None), ("LET", "index"): ("subscript", None),
    ("POKE", "value"): ("value", "Byte to store."),
    ("PEEK", "expr"): ("address", "Memory address read."),
    ("USR", "expr"): ("address", "Address of the machine-code routine."),
    ("CALL", "address"): ("address", "Address of the machine-code routine."),
    ("SIN", "expr"): ("angle", "Angle, in current angle unit."), ("COS", "expr"): ("angle", "Angle, in current angle unit."),
    ("MOD", "dividend"): ("expr_1", "Dividend."), ("MOD", "divisor"): ("expr_2", "Divisor."),
    ("ASC", "expr"): ("string", "String to examine."), ("LEN", "string"): ("string", "String to examine."),
    ("FVAL", "text"): ("string", "String to examine."), ("MID$", "string"): ("string", "String to examine."),
    ("MID$", "start"): ("start", "Position of the first character, counted from 1."),
    ("MID$", "length"): ("length", "Number of characters."),
    ("STR$", "value"): ("number", "Number to convert."),
    ("TAB", "column"): ("column", "Column to move to."),
    ("CPOS", "row"): ("row", "Row of the text cursor position."), ("CPOS", "column"): ("column", "Column of the text cursor position."),
    ("WAIT", "time"): ("time", "Duration, in the unit given by the dialect."),
    ("COLOR", "colour"): ("color", "Color code from the color table of the machine."),
}
for _fn in ("ABS", "SGN", "ATN", "EXP", "LOG", "SQR", "INT", "INUM", "FNUM"):
    FORMULAIC[(_fn, "expr")] = ("expr", _EXPR)
_OPERATORS = ("+", "-", "*", "/", "^", "AND", "OR", "XOR", "NOT", "=", "<>", ">", "<", ">=", "<=", "( )")
FORMULAIC_NOTES = {
    "LIST": "A first line that does not exist starts the listing at the next existing line.",
    "IF": "The statement after THEN can be a GOTO; a bare line number is not accepted.",
    "INPUT": "The quoted prompt text is optional.",
}


def _tree_params(n, acc):
    if n["kind"] == "PARAMETER" and n["name"] not in acc:
        acc.append(n["name"])
    for ch in n["children"]:
        _tree_params(ch, acc)
    return acc


def _rename_tree(n, mp):
    if n["kind"] == "PARAMETER" and n["name"] in mp:
        n["name"] = mp[n["name"]]
    for ch in n["children"]:
        _rename_tree(ch, mp)


def _formulaic(entry_name, forms, errors):
    emp = {o: n for (en, o), (n, _d) in FORMULAIC.items() if en == entry_name}
    for f in forms:
        if entry_name in _OPERATORS:
            mp = {"a": "operand"} if _tree_params(f["tree"], []) == ["a"] else {"a": "left", "b": "right"}
            dd = {"operand": "The grouped expression." if entry_name == "( )" else "Operand of a unary operator.",
                  "left": "Left operand.", "right": "Right operand."}
        else:
            mp = emp
            dd = {n: d for (en, o), (n, d) in FORMULAIC.items() if en == entry_name and d}
        _rename_tree(f["tree"], mp)
        newpar = {}
        for k, v in f["par"].items():
            nk = mp.get(k, k)
            v = dict(v)
            if nk in dd:
                v["descr"] = dd[nk]
            newpar[nk] = v
        f["par"] = newpar
    for x in errors:
        if x["par"] is not None and entry_name not in _OPERATORS:
            x["par"] = emp.get(x["par"], x["par"])


for _e in ENTRIES:
    if _e["name"] not in _OPERATORS and not any(en == _e["name"] for (en, _o) in FORMULAIC):
        continue
    _formulaic(_e["name"], _e["forms"], _e["errors"])
    if _e["name"] in FORMULAIC_NOTES:
        _e["notes"] = ((_e["notes"] + " ") if _e["notes"] else "") + FORMULAIC_NOTES[_e["name"]]
PARAMETER_RENAMES = {(en, o): n for (en, o), (n, _d) in FORMULAIC.items()}


# --- usage mode (decision 2026-12-04: the gap list of PROJECT.md asks for a value in every entry) ---------------------
# PROGRAM only: FOR/NEXT (error 11 when executed directly), INPUT and FVAL (error 17) were already set from the manual's
# error list; RETURN, EXIT (error 10 outside FOR/GOSUB) and DATA need an open frame or a program text. Everything else BOTH:
# the manual calls CLD, CLS, CPOS, EDIT, EOD, EOP, FORMAT, LIST, NEW, RENUMBER, RUN and TRACE "command statements
# normally executed in the immediate mode" (5.8), which is not a restriction (CLS and CPOS are used in programs).
for _e in ENTRIES:
    if _e["usage"] is None:
        _e["usage"] = "PROGRAM" if _e["name"] in ("RETURN", "EXIT", "DATA") else "BOTH"

FEATURES += [
    ("LINE_NUMBERS", "Up to 65534", False, 'The line number is a 16-bit integer; the ROM ends the program with a pseudo-line 65535 (END). Lowest number not checked. [4] sec. 4.2'),
    ("MULTIPLE_STATEMENTS", "Yes", False, 'The colon separates statements. [2] sec. 5.3'),
    ("LET", "Optional", False, 'LET is optional: a variable at the start of a statement is accepted. [2] sec. 5.3'),
    ("TRUE_VALUE", "TRUE", False, 'Expressions with relational operators are evaluated to true or false rather than to a numeric value. [2] sec. 5.3'),
    ("FALSE_VALUE", "FALSE", False, 'A false relation gives the false result. [2] sec. 5.3'),
    ("TRUTH_TEST", "Only comparisons", False, 'IF reads expression, relational operator, expression; a number alone is not a condition (errors 47 and 16 in appendix A.1). [2] sec. 5.3'),
    ("INTEGER_CONVERSION", "Truncation (INT); INUM rounds", False, 'INT returns the integer part and stays floating point; INUM rounds to an integer; AND, OR, XOR and NOT convert their operands to integers (rule not checked). [2] sec. 5.4'),
    ("FOR_RUNS_ONCE", "Yes", False, 'The test is made at NEXT, so the body always runs once. [2] sec. 5.7'),
    ("FOR_VARIABLE_CHANGEABLE", "Yes", False, 'The variable can be modified at any time during the loop. [2] sec. 5.7'),
    ("FOR_STEP", "Yes", False, "FOR var = expr TO expr [STEP expr]."),
    ("NEXT_VARIABLE", "Optional", False, 'Without a name NEXT returns to the last FOR; with a name it must match (error 26). [2] sec. 5.7'),
    ("FOR_LIMIT_EVALUATED", "Once, at FOR", False, "INFERRED from the ROM: the limit and the step are copied into the loop entry when FOR runs; not traced further."),
    ("FOR_VALUE_AFTER_LOOP", "The first value past the limit", False, 'The variable is incremented at NEXT and then compared; the loop ends when the sign does not match. [2] sec. 5.7'),
    ("FOR_NESTING_CHECK", "Yes: NEXT checks only the top frame", True, "TESTED in Emma (2026-12-04): leaving an inner FOR I with GOTO and then NEXT J gave error 26 at the NEXT; the open frame of I is not skipped (the ROM compares the variable with the top frame)."),
    ("FOR_REENTRY", "A new frame is pushed; the old one stays", True, "TESTED in Emma (2026-12-04, COMX_for_array_test2.bas): FOR K=1 TO 5 executed again and again without NEXT stopped with error 11 (FOR/NEXT stack overflow) at line 50 after 1536 executions (N = 1536), so frames of the same variable accumulate. The same variable reused in a nested FOR works (test A)."),
    ("MODAL_KEYBOARD", "No", False, 'The keywords are typed letter by letter; the keyboard has no keyword mode.'),
    ("TAB_ZONE_WIDTH", "8 columns", False, 'A comma moves to the next multiple-of-8 column. [2] sec. 5.11'),
    ("VARIABLE_TAB_STOPS", "Yes", False, 'TAB (expr) in PRINT moves the cursor to any column; the zones of the comma are fixed. [2] sec. 5.11'),
    ("ARRAY_BASE", "1", True, "TESTED in Emma (2026-12-04, COMX_stack_test.bas and COMX_arrays_test.bas): after DIM A(3), A(0) and A(4) stop with error 2 (array out of range) while A(3) is accepted, so the subscripts run from 1 to n. DIM reserves 4 x n + 5 bytes for n elements."),
    ("STRING_STORAGE", "Dynamic records after the arrays", True, 'TESTED in Emma (2026-12-04): each string is a record (letter, index, length + 1, characters, carriage return) in the string area that follows the arrays; a new array is inserted before it and the strings move up. Up to 127 characters. [2] sec. 5.5'),
    ("STRING_TERMINATOR", "Code 13", True, "TESTED in Emma (2026-12-04): each string record ends with a carriage return."),
    ("GOSUB_NESTING", "Yes", False, 'As deep as memory allows (the stack grows). [2] sec. 5.7'),
    ("GOSUB_RECURSION", "Yes", False, "INFERRED from the nesting rule: the return address goes on the stack, nothing prevents a subroutine from calling itself."),
]

# Rule of the closed lists (user 2026-12-27): the value of a feature of a LIST kind is the CODE of the list; the wording stays in the notes.
FEATURE_CODES = {
    "MULTIPLE_STATEMENTS": ("YES", None), "STATEMENT_SEPARATOR": ("COLON", None), "LET": ("OPTIONAL", None),
    "TRUTH_TEST": ("COMPARISON_ONLY", None),
    "INTEGER_CONVERSION": ("NOT_STATED", "For a parameter that needs an integer: `FORMAT 3.5` acts as `FORMAT 3` (TESTED on Emma, battery B30): the value is not rounded; truncation and floor are not separated (a negative fraction such as `FORMAT -0.5` would tell: truncation gives FORMAT 0, floor gives error 6). The function INT (integer part) and INUM (rounds) do not decide this feature."),
    "FOR_RUNS_ONCE": ("YES", None), "FOR_VARIABLE_CHANGEABLE": ("YES", None), "MODAL_KEYBOARD": ("TYPED_IN_FULL", None),
    "VARIABLE_TAB_STOPS": ("YES", None), "STRING_STORAGE": ("DYNAMIC", "Dynamic records after the arrays."),
    "FOR_STEP": ("YES", None), "NEXT_VARIABLE": ("OPTIONAL", None), "FOR_LIMIT_EVALUATED": ("ONCE_AT_FOR", None),
    "FOR_VALUE_AFTER_LOOP": ("FIRST_PAST_LIMIT", None), "FOR_NESTING_CHECK": ("TOP_FRAME_ONLY", None),
    "FOR_REENTRY": ("NESTED", "A new frame is pushed and the old one stays (not RESTARTS): to be confirmed by Organizzazione that this is the meaning of NESTED."),
    "GOSUB_NESTING": ("YES", None), "GOSUB_RECURSION": ("YES", None),
    "RELATIONAL_COMPOUND": ("ONE_TOKEN", None), "RELATIONAL_REVERSED": ("NO", None),
    "DEFAULT_NUMERIC_TYPE": ("FLOATING_POINT", None),
    "TYPE_DECLARATION": (["BY_INITIAL_LETTER", "BY_SUFFIX"], "BY_SUFFIX: string variables end in $ (TESTED on Emma: a number into a string variable gives error 54)."),
    "MIXED_NUMERIC_MODES": ("ERROR", None), "DIM_REQUIREMENT": ("ALWAYS", None), "STRINGS_AS_ARRAYS": ("NO", None),
    "SHARED_NAME_SPACE": ("NO", None),
    "LINE_NUMBERS": ("da verificare-65534", "Minimum: da verificare (asked to Test: lines 0, 1, 65534, 65535, 65536)."),
}
FEATURE_EVIDENCE = {"INTEGER_CONVERSION": "TESTED", "TYPE_DECLARATION": "MANUAL", "LINE_NUMBERS": "INFERRED"}

TYPE_DECLARATIONS += [
    ("DEFINT", "INT32", "ALL_OR_UP_TO_LETTER", "NEW", 1,
     "Without an argument all letters return to floating point (the statement must end the line); with a letter, A up "
     "to and including it become integer [2].", "MANUAL"),
]


# ---------------------------------------------------------------------
# Colours: the eight hardware colours (CDP1869/70 Table 5), code = RED*4 + BLUE*2 + GREEN
# ---------------------------------------------------------------------
COLORS = {}      # code -> id
COLOR_ROWS = []
for code, name, lum in ((0, "Black", 0), (1, "Green", 59), (2, "Blue", 11), (3, "Cyan", 70),
                        (4, "Red", 30), (5, "Yellow", 89), (6, "Magenta", 41), (7, "White", 100)):
    cid = ID + 100 + code
    COLORS[code] = cid
    r, b, g = (code >> 2) & 1, (code >> 1) & 1, code & 1
    COLOR_ROWS.append(dict(id=cid, machine_id=COMX35, code=code, name=name,
                           rgb="#%02X%02X%02X" % (r * 255, g * 255, b * 255), rgb_source="DERIVED",
                           notes=None))

# ---------------------------------------------------------------------
# Palettes: what the glyph colour index (bits 7-6 of the row byte = CCB1 CCB0) means.
# Datasheet Table 3: COLB1 COLB0 -> (RED, BLUE, GREEN) from (CCB0, CCB1, PCB) ...
# The manual Table 2.3.1 (COLOR (X), X = 1..12) is read as: X = 1-4 COLB 00, X = 5-8 COLB 01, X = 9-12 COLB 10
# (COLB 11 is identical to 10 in the datasheet as printed), the colour index shown being (X-1) mod 4; PCB = 0 for the
# computer output and 1 for the keyboard echo. This reproduces all 24 colours of the table (checked by hand).
# ---------------------------------------------------------------------
def _rbg(colb, ccb0, ccb1, pcb):
    if colb == 0:
        return ccb0, ccb1, pcb
    if colb == 1:
        return ccb0, pcb, ccb1
    return pcb, ccb0, ccb1          # COLB 10 and 11


PALETTES = []
PALETTE_ENTRIES = []
PALETTE_ID = {}
_pid = ID + 200
for colb, xs in ((0, "1-4"), (1, "5-8"), (2, "9-12")):
    for ctx, pcb in (("OUTPUT", 0), ("KEYBOARD_ECHO", 1)):
        _pid += 1
        code = "COMX_COLB%s_%s" % (format(colb, "02b"), ctx)
        PALETTE_ID[(colb, ctx)] = _pid
        PALETTES.append(dict(
            id=_pid, machine_id=COMX35, code=code,
            name="COLOR (%s), %s" % (xs, "computer output" if pcb == 0 else "keyboard echo"),
            selector="COLOR (%s); video chip COLB1 COLB0 = %s%s" % (xs, "00" if colb == 0 else "01" if colb == 1 else "1",
                                                                "" if colb < 2 else "x"),
            context=ctx, entry_id=None, evidence="MANUAL", source_id=SRC_CDP, page="Tables 3 and 5; manual Table 2.3.1",
            notes="Colour of each of the four glyph colour indexes. COLOR (X) also picks the index used for the "
                  "characters it writes ((X-1) mod 4); how the ROM sets the colour bits of the text it prints is not "
                  "read yet (INFERRED). Default COLOR (12): output index 3 = cyan, keyboard index 3 = white."))
        for idx in range(4):
            ccb0, ccb1 = idx & 1, idx >> 1
            r, b, g = _rbg(colb, ccb0, ccb1, pcb)
            PALETTE_ENTRIES.append(dict(palette_id=_pid, idx=idx, color_id=COLORS[r * 4 + b * 2 + g], role=None, notes=None))

# Background colour: SCREEN (X), X = 1..8 = black, green, blue, cyan, red, yellow, magenta, white (manual Table 2.3.2) =
# the hardware codes 0-7 in order; one palette of 8 indexes, index X-1 (it is not a glyph colour index).
BACKGROUND_PALETTE = ID + 230
PALETTES.append(dict(id=BACKGROUND_PALETTE, machine_id=COMX35, code="COMX_BACKGROUND", name="SCREEN (1-8), background",
                     selector="SCREEN (X)", context=None, entry_id=None, evidence="MANUAL", source_id=SRC_MAN2,
                     page="Table 2.3.2", notes="The background is one of the eight hardware colours, chosen directly "
                     "(not through the glyph colour index). Index = X - 1 = hardware colour code."))
for _i in range(8):
    PALETTE_ENTRIES.append(dict(palette_id=BACKGROUND_PALETTE, idx=_i, color_id=COLORS[_i], role="background", notes=None))

# ---------------------------------------------------------------------
# CTONE (CFC = 1) palettes, from the 16 screenshots of the Emma emulator (COMX_CTONE_test_results.md): the hue is that of
# the background (SCREEN 2-8), the luminance of a dot is that of the hardware colour with R = CCB0, B = CCB1, G = PCB.
# Tested with COLOR (12) only. Black background (SCREEN 1): the emulator shows the complementary scale in white (palettes
# COMX_CTONE_BLACK_*, added 2026-12-05 on the measurement of the Web interface chat, checked on the screenshots).
# ---------------------------------------------------------------------
# Luminances of the datasheet (Table 5: blue 11, red 30, magenta 41, green 59, cyan 70, yellow 89 %), not of the emulator
# (the emulator shows 76 % where the datasheet says 70 %; decision of the user, 2026-12-04).
# The eight tones of each background (the primary colours in the order of their luminance: Black 0, Blue 11, Red 30, Magenta 41, Green 59,
# Cyan 70, Yellow 89, White 100 %). With CTONE (1) each primary colour of the screen is shown as the tone of the background hue that has
# the same luminance; Black is black and White is the background colour itself. On a black background the emulator shows white at the
# complement of the luminance (100 - x). 8 backgrounds x 8 tones = 64 colours, one group for each background.
TONE_PRIMARIES = (("Black", 0), ("Blue", 11), ("Red", 30), ("Magenta", 41), ("Green", 59), ("Cyan", 70), ("Yellow", 89), ("White", 100))
CTONE_COLOR = {}                      # (hue code, level in percent) -> color id
for _hue in range(8):
    _bg = COLOR_ROWS[_hue]["name"]
    for _k, (_pname, _lum) in enumerate(TONE_PRIMARIES):
        _pc = _lum if _hue else 100 - _lum
        _cid = ID + 9000 + _hue * 8 + _k
        CTONE_COLOR[(_hue, _pc)] = _cid
        _v = int(_pc * 255 / 100 + 0.5)
        _r, _b, _g = ((_hue >> 2) & 1, (_hue >> 1) & 1, _hue & 1) if _hue else (1, 1, 1)
        _what = "White" if _hue == 0 else _bg
        COLOR_ROWS.append(dict(id=_cid, machine_id=COMX35, code=100 + _hue * 8 + _k, name="%s tone %d %%" % (_what, _pc),
                               rgb="#%02X%02X%02X" % (_r * _v, _g * _v, _b * _v), rgb_source="DERIVED",
                               group_name="CTONE tones on %s background" % _bg.lower(),
                               notes=_pname))
# (PCB, color index 0-3) -> level in percent for a background that is not black (0 = black, 100 = the hue itself)
CTONE_INDEX_LEVEL = {(0, 0): 0, (0, 1): 30, (0, 2): 11, (0, 3): 41, (1, 0): 59, (1, 1): 89, (1, 2): 70, (1, 3): 100}
CTONE_PALETTE_ID = {}
_pid = ID + 240
for _hue in range(1, 8):
    for _ctx, _pcb in (("OUTPUT", 0), ("KEYBOARD_ECHO", 1)):
        _pid += 1
        _name = COLOR_ROWS[_hue]["name"]
        CTONE_PALETTE_ID[(_hue, _ctx)] = _pid
        PALETTES.append(dict(
            id=_pid, machine_id=COMX35, code="COMX_CTONE_%s_%s" % (_name.upper(), _ctx),
            name="CTONE (1), %s background, %s" % (_name.lower(), "computer output" if _pcb == 0 else "keyboard echo"),
            selector="CTONE (1) with SCREEN (%d)" % (_hue + 1), context=_ctx, entry_id=None, evidence="MANUAL",
            background_color_id=COLORS[_hue],
            source_id=SRC_CDP, page="Tables 4 and 5; Emma screenshots data/sources/comx35/ctone_s%d_t1.png" % (_hue + 1),
            notes="Each of the four indexes shows the hue of the background at the luminance of the colour that the index has without CTONE; "
                  "the luminances are those of the datasheet (Table 5). Which index gets which luminance was seen in the Emma emulator with COLOR (12) only; "
                  "it was not checked on a real machine. The dots take the hue of the background, so index 0 of the output palette is black "
                  "and index 3 of the keyboard palette has the colour of the background (it cannot be seen). With COLOR (1) and COLOR (5) the emulator gives "
                  "each displayed colour the same level as with COLOR (12), so for these two groups the level follows the displayed colour and not the index: "
                  "the palettes here follow the datasheet reading and are exact only for COLOR (9) to COLOR (12)."))
        for _idx in range(4):
            PALETTE_ENTRIES.append(dict(palette_id=_pid, idx=_idx, color_id=CTONE_COLOR[(_hue, CTONE_INDEX_LEVEL[(_pcb, _idx)])],
                                        role=None, notes=None))

# SCREEN (1), black background: the Emma emulator draws the dots in white at the complement of the level of the other
# backgrounds (100 minus x: output 100, 70, 89, 59 %, echo 41, 11, 30, 0 %). The emulator measures 255, 178, 227, 150 (output) and
# 105, 28, 61, 0 (echo) out of 255; the palettes use the datasheet luminances like the others. Not known on a real machine.
for _ctx, _pcb, _levels in (("OUTPUT", 0, (100, 70, 89, 59)), ("KEYBOARD_ECHO", 1, (41, 11, 30, 0))):
    _pid += 1
    CTONE_PALETTE_ID[(0, _ctx)] = _pid
    PALETTES.append(dict(
        id=_pid, machine_id=COMX35, code="COMX_CTONE_BLACK_%s" % _ctx,
        name="CTONE (1), black background, %s" % ("computer output" if _pcb == 0 else "keyboard echo"),
        selector="CTONE (1) with SCREEN (1)", context=_ctx, entry_id=None, evidence="TESTED",
        background_color_id=COLORS[0],
        source_id=SRC_CDP, page="Tables 4 and 5; Emma screenshots data/sources/comx35/ctone_s1_t0.png and ctone_s1_t1.png",
        notes="Seen only in the Emma emulator with COLOR (12). On a black background the dots are white and the scale is the opposite of the one of "
              "the other backgrounds: each index shows white at 100 minus the luminance it has on the other backgrounds, so index 0 of the output palette "
              "is full white and index 3 of the keyboard palette is black, the colour of the background. The levels use the datasheet luminances (Table 5); "
              "the emulator draws 24 % instead of 30 % for index 2 of the keyboard palette, because it draws the 70 % tone at 76 %. "
              "The datasheet does not describe a black background, so it is not known whether the real chip does the same."))
    for _idx, _pc in enumerate(_levels):
        PALETTE_ENTRIES.append(dict(palette_id=_pid, idx=_idx, color_id=CTONE_COLOR[(0, _pc)], role=None, notes=None))

DEFAULT_PALETTE = PALETTE_ID[(2, "OUTPUT")]       # COLOR (12), computer output

# ---------------------------------------------------------------------
# Character sets and glyphs (the CSVs of data/sources/comx35)
# ---------------------------------------------------------------------
CHARSETS = [
    dict(id=ID + 301, code="COMX35_40COL_V100", name="40-column character set, ROM V1.00", width=8, height=9,
         csv="COMX_charset_40col_V1.00.csv", color=True,
         description="128 glyphs of 9 rows at ROM $0605 (V1.00), numbered by screen code 0-127 (the value in video memory with bit 7 removed; character codes are a different table). Raw row bytes: bits 7-6 colour index, bits 5-0 dots. "
                     "The NTSC machine uses the first 8 rows. The glyph $21 (!) has a dot in row 6 that the later "
                     "revisions do not have."),
    dict(id=ID + 302, code="COMX35_40COL_V101_V103", name="40-column character set, ROM V1.01-V1.03", width=8, height=9,
         csv="COMX_charset_40col_V1.01-V1.03.csv", color=True, base=ID + 301,
         description="Same table at ROM $0605 in V1.01, V1.02 and V1.03 (identical in the three images). "
                     "Differs from V1.00 only in glyph $21 (!), row 6: $08 became $00. Base set: V1.00 (only the differing glyph is stored)."),
    dict(id=ID + 303, code="COMX35_40COL_V104", name="40-column character set, ROM V1.04", width=8, height=9,
         csv="COMX_charset_40col_V1.04.csv", color=True, base=ID + 302,
         description="Same table in the four V1.04 images (PAL and NTSC, comx and comix). Differs from V1.01-V1.03 in "
                     "glyph $23 (#, rows 2 and 3 swapped) and glyph $26 (&, rows 1-8). Base set: V1.01-V1.03 (only these two glyphs are stored)."),
    dict(id=ID + 304, code="COMX35_80COL_V10", name="80-column board character set, v1.0", width=8, height=8,
         csv="COMX_charset_80col_v1.0.csv", color=False,
         description="256 glyphs of 8 rows in the 80-column board ROM (80column.1.0.bin, $0800-$0FFF); monochrome."),
    dict(id=ID + 305, code="COMX35_80COL_V11", name="80-column board character set, v1.1", width=8, height=8,
         csv="COMX_charset_80col_v1.1.csv", color=False, base=ID + 304,
         description="256 glyphs of 8 rows in the 80-column board ROM (80column.1.1.bin); differences from v1.0 in "
                     "data/sources/comx35/COMX_charsets.md. Base set: v1.0 (only the differing glyphs are stored)."),
]


# ---------------------------------------------------------------------
# Screen codes (machine) and character codes (core layer)
# Decision 2026-12-04 (user): the 128-glyph table is indexed by SCREEN codes; character codes go 0-255 and
# include control codes. Sources: manual ver2 A.2 (printed pp. 134-139, PDF pages 160-165) and ROM $0258
# (print routine), $0299 (table of the 7 output control codes $80-$86).
# ---------------------------------------------------------------------
SCREEN_CODE_ID = ID + 4300
CHARACTER_CODE_ID = ID + 4000

def screen_code_rows():
    for c in range(256):
        yield dict(id=SCREEN_CODE_ID + c, machine_id=COMX35, code=c, glyph_code=c & 0x7F, inverse=0, notes=None)

COLOUR_NOTE = ("Bits 7 and 6 of each row of a glyph are not printed: read as an index 0 to 3 (CCB1, CCB0) they select the colour of the palette "
               "that draws the row. [5] Table 3. Bit 7 of the screen code is taken as the PCB line of the CDP1869 and selects the second half of the "
               "palette (INFERRED). [2] App. A.2")

CC_CONTROL = {   # code: (name in the manual or None, action, notes)
    0x80: ("Vertical tab", "Moves the cursor up one row.",
           "ROM table entry `$041C`. TESTED in Emma (2026-12-04): the next character appears one row up in the same column."),
    0x81: ("Cursor right", "Moves the cursor one column to the right.",
           "Named after the tested action. Manual A.2 calls code 129 \"Cursor left\", which is wrong: the cursor moves one column to the RIGHT (TESTED in Emma; not checked on a real machine). The manual contradicts itself: its list of special keys gives Control-K as \"Cursor right\", and Control-K returns 129 (TESTED in Emma with KEY)."),
    0x82: ("Line feed", "Moves the cursor down one row.",
           "ROM `$032C`. TESTED in Emma (2026-12-04): the next character appears one row down in the same column."),
    0x83: ("Cursor left", "Moves the cursor one column to the left.",
           "Named after the tested action. Manual A.2 calls code 131 \"Cursor right\", which is wrong: the cursor moves one column to the LEFT (TESTED in Emma; not checked on a real machine). The manual contradicts itself: its list of special keys gives Control-J as \"Cursor left\", and Control-J returns 131 (TESTED in Emma with KEY)."),
    0x84: ("Carriage return", "Moves the cursor to the start of the row.",
           "TESTED in Emma: the next character appears in column 0 of the same row."),
    0x85: ("Clear to end of screen", "Blanks from the cursor to the end of the screen.",
           "ROM routine `$0441-$0463` writes spaces up to the pointer in RB, then restores the cursor. TESTED in Emma (2026-12-04, COMX_clear_test.bas)."),
    0x86: (None, "Moves the cursor one column to the left.",
           "The DEL key gives it (TESTED in Emma with KEY); manual A.2 gives 134 to CNTL + C and 141 to DEL, which is swapped on the ROMs tried. As output it moves the cursor one column to the left, like code 131. TESTED in Emma. The 80-column board treats it as a delete, see its layer."),
    0x0A: (None, "Moves the cursor down one row.",
           "Manual A.2 shows a graphic symbol for code 10, but the ROM treats it as a cursor move down, like code 130. The symbol is reachable only as a screen code. INFERRED from the ROM."),
    0x0D: (None, "Moves the cursor to the start of the row.",
           "Manual A.2 shows a graphic symbol for code 13, but the ROM treats it as a carriage return, like code 132. The symbol is reachable only as a screen code. INFERRED from the ROM."),
}
# Codes the 80-column board treats differently: the core rows are the 40-column ones (mode COLUMNS_40), the rows of the board are COLUMNS_80.
CC_COLUMNS_40 = {2, 6, 8, 10, 12, 13, 17, 20, 0x84, 0x85, 0x86}
CC_KEYBOARD_NAME = {0x87: "CNTL + S", 0x88: "Joystick up", 0x89: "Joystick right", 0x8A: "Joystick down", 0x8B: "Joystick left",
                    0x8C: "CNTL + R", 0x8D: "CNTL + C"}   # the key that gives the code (TESTED in Emma with KEY; manual A.2 gives 134 to CNTL + C and 141 to DEL)
CC_KEYBOARD = {0x87, 0x88, 0x89, 0x8A, 0x8B, 0x8C, 0x8D}   # read from the keyboard (manual A.2): printed as glyphs by the ROM
MODE_40_ID = ID + 4700


def character_mode_rows():
    yield dict(id=MODE_40_ID, layer_id=L_CORE, firmware_id=None, code="COLUMNS_40", name="40 columns", kind="DISPLAY",
               description="The normal 40-column display; the 80-column board changes the output codes listed in its layer.")


def character_code_rows():
    for c in range(256):
        notes = None
        name = None
        action = None
        unused = None
        if (c <= 0x7F or c >= 0x90) and c not in (0x0A, 0x0D) or c in CC_KEYBOARD:
            base = c & 0x7F
            kind = "PRINTABLE"
            if base < 32 or base >= 96:
                name = "Graphic symbol %d" % base
            else:
                name = chr(base) if base != 32 else "Space"
            sc = c
            if c in CC_KEYBOARD:
                name = CC_KEYBOARD_NAME[c]
                notes = "Manual A.2 lists it as a keyboard code, not as an output code; the ROM print routine (codes `$87` and above skip the control table, test at `$0278`) prints its glyph."
        elif c in CC_CONTROL:
            kind = "CONTROL"; sc = None
            name, action, notes = CC_CONTROL[c]
        else:
            kind = "UNUSED"; sc = c; unused = "DEFAULT_GLYPH"
            notes = "Blank in manual A.2 (neither output nor keyboard)."
        r = dict(kind=kind, screen_code=sc, action=action, name=name, notes=notes)
        if unused:
            r["unused_behaviour"] = unused
        r.update(id=CHARACTER_CODE_ID + c, layer_id=L_CORE, code=c, mode=None,
                 mode_id=MODE_40_ID if c in CC_COLUMNS_40 else None,
                 evidence="INFERRED" if (0x86 <= c <= 0x8F or c in (0x0A, 0x0D)) else "TESTED" if c in (0x81, 0x83) else "MANUAL", operation="ADD", redefines_id=None)
        extra = []
        if (c & 0x7F) in GLYPH_LOGO and (c <= 0x7F or c >= 0x90):
            extra.append("Glyph %d is part of the start-up logo (%s); see the glyph table." % (c & 0x7F, GLYPH_LOGO[c & 0x7F][0]))
        if 0xDA <= c <= 0xDF:
            extra.append("Manual A.2 prints the decimal column of this row wrongly (shifted by 2 from 'V' on); the hex value is the right one.")
        if extra:
            r["notes"] = " ".join(([r["notes"]] if r["notes"] else []) + extra)
        yield r

# ---------------------------------------------------------------------
# Memory, program and variable layout, control structures, notes, limits (2026-12-04)
# Sources: Technical Manual 4.1-4.2 (printed pages 53-60 of the PDF: system pointers, line format, memory dump of a
# demonstration program), ver2 manual 5.2 and 5.4 (numbers, arrays, strings), ROM $2F00 (NEXT), $2300 (FOR), $2F3C (GOSUB),
# $0B4D (MUSIC note table).
# ---------------------------------------------------------------------
MEMORY_AREAS = [
    ("PROGRAM",
     "12 bytes at the start of the user space (`$4400` by default; changed by DEFUS): byte 0 = `$00`, bytes 1-2 = program "
     "length (end of program minus start, big-endian; `$00AA` in the manual's dump), bytes 3-11 reserved (`$FF $FF $73 "
     "$FF $FF $FF $FF $FF $FF` in the dump). The first line starts at offset 12.",
     "End marker: a pseudo-line with number `$FFFF`, byte count `$03`, token `$84` (END) and `$0D` (5 bytes); the end-of-program "
     "pointer (EOP) points to the byte after it.",
     "Technical Manual 4.2: dump of a four-line program stored at `$4400` (EOP `$44AA`). The 12-byte header and the end marker "
     "are read from that dump, not from the ROM.", "MANUAL"),
    ("VARIABLES",
     "Arrays start at the pointer `$4294`; the strings start at the pointer `$4292` (end of arrays). The 26 simple numeric "
     "variables are not in this area: they sit in a fixed table at `$4300`.",
     "The end-of-data pointer `$4299` marks the first free byte (value shown by EOD); free memory lies between it and the "
     "system stack.",
     "Technical Manual 4.1 (pointers) and ver2 manual 5.4 (array header 5 bytes, 4 bytes per element). The fixed table at "
     "`$4300` is INFERRED from the NEXT handler (`$2F0E`: `$4300 + 4 x (letter - A)`).", "INFERRED"),
]

MEMORY_POINTERS = [
    # area, name, kind, address, size, fixed, points_to, notes, evidence
    ("PROGRAM", "USER_SPACE_START", "START", 0x4281, 2, None,
     "Start of the user space: the first byte of the 12-byte header; the first program line is 12 bytes above it.",
     "Big-endian (4281 = high byte). Default `$4400`, set again by DEFUS and by PLOAD.", "MANUAL"),
    ("PROGRAM", "EOP", "END", 0x4283, 2, None,
     "End of the program: the first byte left unused by the program (after the `$FFFF` end marker). Shown by EOP.",
     "Big-endian. The data (arrays, strings) are stored from here upward.", "MANUAL"),
    ("VARIABLES", "STRINGS_START", "START", 0x4292, 2, None,
     "End of the arrays and start of the strings.", "Big-endian. TESTED in Emma (2026-12-04, COMX_arrays2_test.bas): equal to the end of the program until the first DIM, then moved up by the size of each new array.", "TESTED"),
    ("VARIABLES", "ARRAYS_START", "START", 0x4294, 2, None, "Start of the arrays.", "Big-endian. TESTED (2026-12-04): equal to the end of the program (`$461C` in the test) and not moved by DIM.", "TESTED"),
    ("VARIABLES", "EOD", "END", 0x4299, 2, None,
     "End of the data: the first byte free after the program and its data. Shown by EOD.", "Big-endian. TESTED in Emma (2026-12-04, COMX_arrays2_test.bas): equal to the end of the strings; after A$=\"HELLO\" (a 9-byte record) it grew by 9.", "TESTED"),    ("OTHER", "PRINT_COLUMN", "CURRENT", 0x429B, 1, None,
     "Column of the next character of a PRINT, used by TAB and the comma zones: it counts the characters printed on the line and goes back to 0 at the end of the line.",
     "TESTED in Emma (2026-12-04, COMX_arrays2_test.bas and COMX_arrays3_test.bas): PEEK showed 33 and 35 inside a line that had printed that many characters, 4 after `P 0 `, 6 after `TAB 0 `, 8 after `AFTER 0 `.", "TESTED"),
    ("OTHER", "DEFAULT_USER_SPACE", "OTHER", None, None, 0x4400,
     "Default start of the user space after power-up or reset.", None, "MANUAL"),
    ("OTHER", "STACK_TOP", "LIMIT", None, None, 0xBDFF,
     "Top of the system stack (register R2); it grows downward from here.", "`$BE00-$BFFF` is reserved for the DOS and the OS buffer.", "MANUAL"),
    ("OTHER", "NUMERIC_VARIABLES", "START", None, None, 0x4300,
     "Table of the 26 simple numeric variables A-Z, 4 bytes each: variable X is at `$4300 + 4 x (X - A)`.",
     "TESTED in Emma (2026-12-04, COMX_numbers_test.bas): PEEK(17152 + 4 x n) returned the values assigned to A, B, C... (the NEXT handler computes the same address, `$2F0E-$2F16`).", "TESTED"),
]

PROGRAM_LAYOUT = [
    ("Line number", 0, 2, "BIG", "Line number as a 16-bit integer.", "MANUAL"),
    ("Byte count", 2, 1, None, "Number of bytes from this byte to the final `$0D`, both included (`$46` for the first line of the manual's dump, "
                               "`$440E-$4453`); the manual words it as the line length excluding the two line-number bytes.", "MANUAL"),
    ("Tokenised text", 3, None, None, "Keyword tokens (`$80`-`$FF`) and the other characters of the line. Strings are written `$CF text $CE`; "
                                      "decimal constants as `$D2` + four bytes for a literal without a decimal point or exponent (32-bit big-endian: 100 = `0 0 0 100`, 12345678, `0` = `0 0 0 0`) or `$D3` + four bytes for any literal with a point or an exponent (floating point format of the variables: 1.5 = `129 64 0 0`; also 100.0, 1E2, .5, 2.5E-3 and 0.0), unary minus as the token `$C9` before the constant (TESTED in Emma, COMX_numbers_test.bas, 2026-12-04); variable names as `$D1` (numeric) or `$D7` (string) "
                                      "plus the letter; `#`, `@` and `\\` constants with the tokens `$E2`, `$D0`, `$E6` (see internal_token).", "INFERRED"),
    ("End of line", None, 1, None, "`$0D`. The next line starts right after it (no link field).", "MANUAL"),
]

VARIABLE_LAYOUT = [
    # kind code, layout, layout name, position, name, offset, size, order, description, evidence
    ("FLOAT_VARIABLE", 1, "Simple variable A-Z", 1, "Exponent", 0, 1, None,
     "Excess-128 binary exponent: value = 0.1fff...b x 2^(exponent - 128) with an implied leading 1 bit; 0 means zero. The name is not stored: the variable is at `$4300 + 4 x (letter - A)`. "
     "TESTED in Emma (2026-12-04): 1 = `129 0 0 0`, 2 = `130 0 0 0`, 0.5 = `128 0 0 0`, 100 = `135 72 0 0`.", "TESTED"),
    ("FLOAT_VARIABLE", 1, "Simple variable A-Z", 2, "Sign and mantissa", 1, 3, None,
     "Bit 7 of the first byte is the sign (-1 = `129 128 0 0`); the other 23 bits are the fraction after the implied leading 1, most significant first (3.14159 = `130 73 15 208`, -0.1 = `125 204 204 205`, rounded).", "TESTED"),
    ("INTEGER_VARIABLE", 1, "Simple variable A-Z", 1, "Value", 0, 4, None,
     "32-bit two's complement integer, big-endian (-1 = `255 255 255 255`, 300 = `0 0 1 44`, 100000 = `0 1 134 160`, 65536 = `0 1 0 0`). Same table as the floating point variables: "
     "the type is set by DEFINT, not by the name. TESTED in Emma (2026-12-04, COMX_numbers_test.bas).", "TESTED"),
    ("FLOAT_ARRAY", 1, "Array A-Z", 1, "Header", 0, 5, None,
     "Five bytes: the letter; the record length minus 3 as a 16-bit little-endian number in two bytes (14 0 for DIM Q(3), 6 0 for X(1), 42 0 for Y(10), 26 0 for Z(2,3), 146 1 = 402 for B(100)); the number of dimensions (1 or 2); the size of the last dimension (3 for Z(2,3): the number of columns). "
     "DIM reserves 4 x elements + 5 bytes (ROM `$2146-$215D`). TESTED in Emma (2026-12-04, COMX_arrays_test.bas, COMX_arrays2_test.bas and COMX_arrays3_test.bas). The header does not store the number type.", "TESTED"),
    ("FLOAT_ARRAY", 1, "Array A-Z", 2, "Elements", 5, None, None,
     "Four bytes per element in the format of the variables, first element subscript 1 (Q(1) = `129 0 0 0`, Q(2) = `130 0 0 0`, Q(3) = `130 64 0 0`); Q(0) and Q(4) give error 2. One or two dimensions of at most 255. [2] sec. 5.6 The elements of a 2-D array are stored row by row (Z(1,1), Z(1,2), Z(1,3), Z(2,1)... = 11, 12, 13, 21... gave `132 48`, `132 64`, `132 80`, `133 40`...). DIM does not clear the elements: after DEFINT and DIM W(2) the first element held the old bytes `76 76 79 13` of a string that had been moved up (TESTED).", "TESTED"),
    ("INTEGER_ARRAY", 1, "Array A-Z", 1, "Header", 0, 5, None, "Same five bytes as for floating point arrays (`87 10 0 1 2` for DIM W(2) after DEFINT Z): the type is not stored, it follows the DEFINT limit at the moment of use: after DEFINT X the float element X(1) = 1.5 (`129 64 0 0`) printed as -2126512128, the same four bytes read as an integer, without conversion. TESTED in Emma (2026-12-04, COMX_arrays3_test.bas).", "TESTED"),
    ("INTEGER_ARRAY", 1, "Array A-Z", 2, "Elements", 5, None, None, "Four bytes per element, 32-bit signed integer, big-endian (W(2) = 7 gave `0 0 0 7`). TESTED in Emma (2026-12-04).", "TESTED"),
    ("STRING_VARIABLE", 1, "String A$-Z$", 1, "Name", 0, 1, None, "The letter of the variable (`A$` = 65), stored in the string area from the pointer `$4292`.", "TESTED"),
    ("STRING_VARIABLE", 1, "String A$-Z$", 2, "Index", 1, 1, None, "0 for a simple string variable (the index of a string array element, INFERRED).", "TESTED"),
    ("STRING_VARIABLE", 1, "String A$-Z$", 3, "Length", 2, 1, None, "Number of characters plus one (HELLO = 6, XY = 3), counting the terminator.", "TESTED"),
    ("STRING_VARIABLE", 1, "String A$-Z$", 4, "Characters", 3, None, None, "The characters followed by `$0D`; up to 127 characters. [2] sec. 5.5 `A$=\"HELLO\"` = `65 0 6 72 69 76 76 79 13`.", "TESTED"),
    ("STRING_ARRAY", 1, "String array A$-Z$", 1, "Strings", 0, None, None,
     "A string is chosen by a numeric index (maximum 255); `A$` has index 0. Record format as for simple strings with the index in the second byte (INFERRED, not dumped).", "INFERRED"),
]

CPU_CLOCK_NTSC = 2835000   # Hz, nominal: CDP1869 datasheet Table 1 (CPUCLK = 2.835 MHz = DOT 5.67 MHz / 2) and Technical Manual p. 3
CPU_CLOCK_PAL = 2813000    # Hz, nominal: datasheet (CPUCLK 2.813 MHz PAL = DOT 5.626 MHz / 2) and Technical Manual p. 3; the colour crystals do not enter
NOTE_NAMES = {1: "C", 2: "D", 3: "E", 4: "F", 5: "G", 6: "A", 7: "B"}
MUSIC_DIVISOR = {1: 0x56, 2: 0x4C, 3: 0x45, 4: 0x40, 5: 0x39, 6: 0x33, 7: 0x2E}   # ROM $0B4D-$0B53

PARAMETER_LIMITS = [
    # entry, parameter, min, max, evidence, notes
    ("COLOR", "colour", 1, 12, "MANUAL", "Table 2.3.1; the ROM splits the value into a group of four and an index ($0C2E-$0C45)."),
    ("SCREEN", "colour", 1, 8, "MANUAL", "Table 2.3.2; the ROM keeps the three low bits of X - 1 ($0BF1-$0BF4)."),
    ("MUSIC", "note", 0, 7, "MANUAL", "0 = off, 1-7 = DO to TI."),
    ("MUSIC", "octave", 1, 8, "MANUAL", None),
    ("MUSIC", "amplitude", 0, 15, "MANUAL", "One program text of the manual says 0-9."),
    ("NOISE", "range", 0, 8, "MANUAL", "0 with amplitude 0 = off; 1-8 = ranges."),
    ("NOISE", "amplitude", 0, 15, "MANUAL", None),
    ("TONE", "frequency", 1, 128, "INFERRED", "ROM $0B64-$0B67 sends (value - 1) AND $7F as the divider N of the CDP1869, so 0 and 128 give the same divisor (128); the manual says 128 steps. Whether the ROM rejects values outside 1-128 was not read."),
    ("TONE", "octave", 1, 8, "MANUAL", None),
    ("TONE", "amplitude", 0, 15, "MANUAL", None),
    ("VOLUME", "level", 0, 15, "INFERRED", "Manual: range to check."),
    ("FIXED", "digits", 0, 6, "MANUAL", "A larger value returns to the normal output."),
    ("CPOS", "row", 0, 23, "MANUAL", None),
    ("CPOS", "column", 0, 39, "MANUAL", None),
    ("FORMAT", "size", 0, 15, "MANUAL", "0 = off."),
    ("DIM", "rows", 1, 255, "MANUAL", None),
    ("DIM", "columns", 1, 255, "MANUAL", None),
    ("POKE", "address", 0, 65535, "INFERRED", "16-bit address."),
    ("POKE", "value", 0, 255, "MANUAL", None),
    ("CHR$", "code", 0, 255, "INFERRED", "One byte."),
    ("TAB", "column", 0, 39, "INFERRED", "Forty columns."),
]

ALLOWED_VALUES = [
    ("MUSIC", "note", [("0", "Rest (sound off)"), ("1", "DO (C)"), ("2", "RE (D)"), ("3", "MI (E)"), ("4", "FA (F)"),
                       ("5", "SOL (G)"), ("6", "LA (A)"), ("7", "TI (B)")], "MANUAL"),
    ("SCREEN", "colour", [("1", "Black"), ("2", "Green"), ("3", "Blue"), ("4", "Cyan"), ("5", "Red"), ("6", "Yellow"),
                          ("7", "Magenta"), ("8", "White")], "MANUAL"),
    ("CTONE", "flag", [("0", "Colour-tone effect off"), ("non-zero", "Colour-tone effect on")], "MANUAL"),
]

CONTROL_STRUCTURES = [
    # kind id, storage, location, depth, overflow, frame size, description, evidence, fields
    (1, "MACHINE_STACK", "Stack area shared with GOSUB and counted by MEM (the FOR handler addresses it through R9).", "MEMORY", "E11", 20,
     "Each FOR executed pushes a 20-byte frame (14 bytes of loop data and three saved links, bytes dumped with COMX_frames_test.bas), even for a variable that already has one: the old frame is not removed. NEXT compares "
     "its variable with the top frame only (mismatch: error 26); too many frames give error 11. TESTED in Emma (2026-12-04): MEM fell by "
     "200 bytes after 10 FOR executions (COMX_stack_test.bas) and `FOR K=1 TO 5` re-executed in a loop stopped with error 11 after "
     "1536 frames (COMX_for_array_test2.bas).", "TESTED",
     [("Variable address", None, 2, "LITTLE", "Address of the loop variable (`$4300 + 4 x (letter - A)`: `$4328` for K), pushed first, low byte at the higher address. TESTED in Emma (2026-12-04, COMX_frames_test.bas).", "TESTED"),
      ("Text pointer", None, 2, "LITTLE", "Program text address of the statement after FOR (`$448E` in the test), low byte at the higher address.", "TESTED"),
      ("Step sign", None, 1, None, "0 for a positive step, 128 (bit 7) for a negative one (STEP -1 gives 128); the ROM keeps `step AND $80` in RE (`$2341-$2343`) and pushes it at `$234D`. TESTED in Emma (2026-12-04, COMX_frames2_test.bas).", "TESTED"),
      ("Mode flags", None, 1, None, "4 for a floating point loop variable, 8 for an integer one (after DEFINT): R8.1 AND `$0C`, ROM `$2350`. TESTED in Emma (2026-12-04).", "TESTED"),
      ("Step", None, 4, None, "The step in the format of the loop variable, first byte at the lower address: floating point 2.0 = `130 0 0 0`, -1.0 = `129 128 0 0`, default step 1.0 = `129 0 0 0`; integer variable 2 = `0 0 0 2`. TESTED in Emma (2026-12-04).", "TESTED"),
      ("Limit", None, 4, None, "The limit, same format as the step: 4.0 = `131 0 0 0`, integer 4 = `0 0 0 4`. The limit is copied into the frame, so it is evaluated once at FOR (TESTED).", "TESTED"),
      ("Saved links", None, 6, "BIG", "Three SCRT return links, high byte first in the dump: `$42A2` (the return instruction of the RAM trampoline `$429F` that the dispatcher calls with the handler address), a return address inside the handler (`$2365` for FOR) and `$1C64` (the dispatcher, after `CALL $429F` at `$1C61`). NEXT and RETURN drop them again (`INC R2` x 3 at `$2F30`). The same three end the GOSUB frame (with `$2F68`). INFERRED from the addresses, bytes TESTED.", "TESTED")]),
    (2, "MACHINE_STACK", "Same stack area as FOR, counted by MEM.", "MEMORY", "E13", 8,
     "Each GOSUB pushes an 8-byte frame. TESTED in Emma (2026-12-04): MEM fell by 80 bytes after 10 GOSUB executions without RETURN "
     "(COMX_stack_test.bas); the bytes were dumped with COMX_frames_test.bas: a 2-byte return pointer and three 2-byte saved links.", "TESTED",
     [("Return pointer", None, 2, "LITTLE", "Program text address to resume at (`$44ED` in the test), low byte at the higher address. TESTED in Emma (2026-12-04, COMX_frames_test.bas).", "TESTED"),
      ("Saved links", None, 6, "BIG", "Three SCRT return links: `$42A2` (trampoline `$429F`), `$2F68` (inside the GOSUB handler) and `$1C64` (the statement dispatcher), as in the FOR frame.", "TESTED")]),
]

OPEN_QUESTIONS = [
    "The flag bytes `$4298` and `$429D` were 0 in every dump (the ROM sets `$4298` to `$FF` at `$054D` and clears it at `$163D`); what makes them change is not known.",
]

KEY_CODE_ROWS = (
    [("CNTL-" + chr(64 + c), c, "CNTL", chr(64 + c)) for c in (1, 2, 4, 5, 6, 7, 8, 12, 14, 15, 16, 17, 20, 21, 22, 23, 24, 25, 26)]
    + [("SHIFT-" + chr(c - 32), c, "SHIFT", chr(c - 32)) for c in range(97, 123)])


CHARSET_SELECTION = {
    "COMX35_40COL_V100": "Fixed in the ROM V1.00: the set of the machine, with no choice.",
    "COMX35_40COL_V101_V103": "Fixed in the ROM V1.01, V1.02 or V1.03: the set of the machine, with no choice.",
    "COMX35_40COL_V104": "Fixed in the ROM V1.04: the set of the machine, with no choice.",
    "COMX35_80COL_V10": "The 80-column board hooks, installed by the ROM v1.0 of the board; [[CNTL]] + [[Q]] returns to 40 columns.",
    "COMX35_80COL_V11": "The 80-column board hooks, installed by the ROM v1.1 of the board; [[CNTL]] + [[Q]] returns to 40 columns.",
}
# ROM sets and the dialects of their ROM version (the dialects stacked on the core layer carry the core ROM V1.00 to V1.03); the
# sets of the 80-column board have no row: they belong to the board, any dialect
CHARSET_DIALECTS = {
    ID + 301: (ID + 1, ID + 50001, ID + 70001, ID + 90001),
    ID + 302: (ID + 1, ID + 50001, ID + 70001, ID + 90001),
    ID + 303: (ID + 10001,),
}


def charset_row(cs):
    r = dict(id=cs["id"], machine_id=COMX35, code=cs["code"], name=cs["name"], base_charset_id=cs.get("base"), language=None,
             width=cs["width"], height=cs["height"], description=cs["description"])
    r.update(variant_kind="REVISION" if cs.get("base") else None, is_default=0 if cs["code"].startswith("COMX35_80COL") else 1,
             selection=CHARSET_SELECTION[cs["code"]])
    if cs["color"]:
        r.update(color_mode="row_bits", dot_bits="5-0", color_bits="7-6", default_palette_id=DEFAULT_PALETTE)
    else:
        r.update(color_mode="none", dot_bits=None, color_bits=None, default_palette_id=None)
    return r


sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tools", "unicode"))
import unicode_tables as ut   # Unicode column of every glyph (PROJECT.md, "Unicode for every glyph")

UNICODE_TABLE_FILE = {ID + 301: "x-comx35-40col.txt", ID + 302: "x-comx35-40col.txt", ID + 303: "x-comx35-40col.txt",
                      ID + 304: "x-comx35-80col-v1.0.txt", ID + 305: "x-comx35-80col-v1.1.txt"}
_UNICODE_TABLES = {}


def _complement(bm):
    return "".join("%02X" % (int(bm[i:i + 2], 16) ^ 0xFF) for i in range(0, len(bm), 2))


def _table(cs):
    """code -> bitmap (hex string) of the whole table in the CSV."""
    t = {}
    with open(os.path.join(SRC, cs["csv"]), newline="") as fh:
        for rec in csv.reader(fh):
            if rec[0] == "code_hex":
                continue
            assert len(rec) - 1 == cs["height"], (cs["code"], rec)
            t[int(rec[0], 16)] = "".join(rec[1:]).upper()
    return t


# Start-up logo (user question 2026-12-05; ROM reset routine $0112-$0176, traced in emu1802, INFERRED): the reset draws
# COMX in the expanded video mode (OUT 3 = $40: double width; 20 cells per page row) with the screen codes $78, $79, $FA,
# $FB, $FC and $7D. Codes $FA-$FC are glyphs $7A-$7C with bit 7 set (second colour half).
LOGO_INTRO = ("Character of the start-up logo (COMX in large letters) drawn by the reset routine at $0112-$0176 in the "
              "expanded video mode (double width and height, 20 columns). ")
GLYPH_LOGO = {
    0x78: ("Logo, upper line", "Green line in row 6 of the cell; shown 7 times side by side above the letters. "),
    0x79: ("Logo, large piece 1", "First piece of the large logo, the letter C in cyan, 8 rows tall. "),
    0x7A: ("Logo, large piece 2", "Second piece, the letter O; the logo uses it as screen code $FA (bit 7 set), so it is yellow. "),
    0x7B: ("Logo, large piece 3", "Third piece, the letter M; the logo uses it as screen code $FB (bit 7 set), so it is magenta. "),
    0x7C: ("Logo, large piece 4", "Fourth piece, the letter X; the logo uses it as screen code $FC (bit 7 set), so it is red. "),
    0x7D: ("Logo, lower line", "Green line in row 3 of the cell; shown 7 times side by side below the letters. "),
}


def glyph_rows(cs):
    """A set with a base (ROM revisions, decision 2026-12-04) holds only the glyphs that differ from it; the site shows
    the complete table through v_effective_glyph."""
    full = _table(cs)
    base = {}
    if cs.get("base"):
        base = _table(next(c for c in CHARSETS if c["id"] == cs["base"]))
        base = {k: v for k, v in dict(base).items()}
        # the base of V1.04 is V1.01-V1.03, whose own table is complete in its CSV
    tfile = UNICODE_TABLE_FILE[cs["id"]]
    if tfile not in _UNICODE_TABLES:
        _UNICODE_TABLES[tfile] = ut.load_table(tfile)
    utable = _UNICODE_TABLES[tfile]
    for code, bm in full.items():
        if base.get(code) == bm:
            continue
        uni = ut.glyph_unicode(utable, code)
        notes = ["Differs from the base set (%s)." % next(c["code"] for c in CHARSETS if c["id"] == cs["base"])] \
            if cs.get("base") else []
        if uni.get("notes"):
            notes.append(uni.pop("notes"))
        inverse = None
        # 80-column sets: codes $80-$FF are the inverse video of $00-$7F where the bitmap is the exact complement
        # (v1.0 has stray pixels in $DC, $DF, $E3, $E5, $E7: no inverse_of there, only the code point of the exact inverse;
        # the Unicode table gives every inverse code U+2588 or a private-use code point since 2026-12-23)
        if cs["id"] in (ID + 304, ID + 305) and code >= 0x80 and full.get(code - 0x80) == _complement(bm):
            inverse = code - 0x80
        gname = None
        if cs["id"] == ID + 301 and code in GLYPH_LOGO:
            gname = GLYPH_LOGO[code][0]
            notes.insert(0, (LOGO_INTRO + GLYPH_LOGO[code][1]).strip())
        yield dict(charset_id=cs["id"], code=code, bitmap=bm, inverse_of=inverse, unicode=uni.get("unicode"),
                   unicode_name=uni.get("unicode_name"), unicode_evidence="INFERRED" if uni.get("unicode") else None, no_unicode=uni.get("no_unicode", 0),
                   unicode_pua=uni.get("unicode_pua"), pua_name=uni.get("pua_name"), name=gname,
                   notes=" ".join(notes) or None)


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


# Place in a source (user decision 2026-12-27): `page` = the number as printed, `location` = everything else (ch., sec., App., Tab., Fig.,
# Pt., Sh., Col., Fn., Ex., Ln., @ address). The generators still write the old text in `page`; row() splits it with tools/page_split.py.
LOC_TABLES = {"color_space", "device_code", "editor_row", "entry_source", "example", "firmware_access", "firmware_command",
              "firmware_language_command", "function_call_precedence", "hardware_module", "key_position_evidence", "lineage_edge_source",
              "lineage_node_source", "palette", "procedure", "syntax_form"}
LOCATION_BY_HAND = {   # old text -> (page, location): decided from the text itself, nothing invented
    "entry table at $C040-$C0FF": (None, "@ entry table $C040-$C0FF"),
    "table of usb_super.bin": (None, "Tab. of usb_super.bin"),
    "`$C010`": (None, "@ $C010"),
    "Slot And Card Access (p. 46)": ("46", "sec. Slot And Card Access"),
    "Appendix B, SB ROM Bank 0": (None, "App. B; sec. SB ROM Bank 0"),
    "Tables 3 and 5; manual Table 2.3.1": (None, "Tab. 3 and 5; Tab. 2.3.1 (manual)"),
}


def _split_place(text):
    import importlib.util
    spec = importlib.util.spec_from_file_location("page_split", os.path.join(HERE, "..", "tools", "page_split.py"))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    if text in LOCATION_BY_HAND:
        return LOCATION_BY_HAND[text] + (None,)
    page, loc, rest = mod.split_page(text)
    extra, note = [], []
    for part in rest:
        if part.startswith("NL p.") or part.startswith("Emma screenshots"):
            note.append(part)    # another source or a file: not a place, goes to the notes of the row
        else:                    # an address or the name of a table of the ROM: "@ ..."
            extra.append("@ " + part)
    if extra:
        loc = "; ".join(([loc] if loc else []) + extra)
    if loc:
        loc = loc.replace("Sec. ", "sec. ")   # closed list of abbreviations (docs/schema/source-references.md)
    return page, loc, "; ".join(note) or None


from comx35_text import clean_values


# Source of a row (user decision 2026-12-28, message of Organizzazione 0400): written as a fact_source row, not in the old columns
# source_id / page / location (nor entry_source). The text of `page` is split into page, location and note as before.
FS_TABLES = {"syntax_form", "example", "editor_row", "firmware_command", "firmware_access", "firmware_language_command", "hardware_module",
             "palette", "procedure", "color_space", "device_code", "function_call_precedence"}


def _fact_source_row(table, rid, src, page, location=None):
    pg, loc, note = _split_place(page) if page is not None else (None, None, None)
    if location:
        loc = location if not loc else loc + "; " + location
    return ("INSERT INTO fact_source (table_name, row_id, source_id, page, location, notes) VALUES (%s, %s, %d, %s, %s, %s);"
            % (q(table), rid, src, q(pg), q(loc), q(note)))


def row(table, values):
    if table == "entry_source":
        return _fact_source_row("entry", str(values["entry_id"]), values["source_id"], values.get("page"), values.get("location"))
    if table in FS_TABLES and ("source_id" in values or "page" in values or "location" in values):
        values = dict(values)
        src, pg, lc = values.pop("source_id", None), values.pop("page", None), values.pop("location", None)
        main = row(table, values)
        if src is None:
            return main
        rid = str(values["id"]) if values.get("id") is not None else "last_insert_rowid()"   # rows without an explicit id: the one just inserted
        return main + "\n" + _fact_source_row(table, rid, src, pg, lc)
    if table in LOC_TABLES and values.get("page") is not None:
        values = dict(values)
        values["page"], values["location"], note = _split_place(values["page"])
        if values["location"]:
            values["location"] = values["location"].replace("Sec. ", "sec. ")   # closed list of abbreviations (docs/schema/source-references.md)
        if note:
            col = "notes" if "notes" in values else "description" if "description" in values else None
            if col is None:
                raise ValueError("no notes or description column to hold %r" % note)
            values[col] = ((values[col] + " ") if values[col] else "") + "(" + note + ")"
    values = clean_values(values, table)   # no evidence word in the free texts (comx35_text.py)
    return f"INSERT INTO {table} ({', '.join(values)}) VALUES ({', '.join(q(v) for v in values.values())});"


# Entry names of multi-keyword statements (rule of 2026-12-13): the full form of the statement as the manual gives it. The internal key of the
# entry stays the first word (tables above and in the other generators use it). FOR: heading of the statement page of the Introduction manual
# (ver2, p. 100: "FOR var = expr1 TO expr2 STEP expr3"); IF: both forms of the page "IF statement" show THEN (the ROM makes THEN optional).
ENTRY_TITLE = {"FOR": "FOR...TO...STEP", "IF": "IF...THEN"}


def generate():
    out = ["-- " + "=" * 69, "--  BASIC 2 BASIC - COMX-35 BASIC V1.00 (stage 1)",
           "--  GENERATED FILE from data/comx35.py: edit that file and regenerate.", "-- " + "=" * 69, "",
           "PRAGMA foreign_keys = ON;", "BEGIN;", ""]
    w = out.append
    for m in MACHINES:
        w(row("machine", m))
    for _kind, _name, _prov, _nt in PERIPHERALS:
        w(row("machine_peripheral", dict(machine_id=COMX35, kind=_kind, name=_name, provided=_prov, notes=_nt)))
    for s in SOURCES:
        w(row("source", dict(zip(("id", "title", "author", "publisher", "year", "kind", "url", "notes"), s))))
    for lay in LAYERS:
        w(row("layer", lay))
    for d, stack, machines in DIALECTS:
        w(row("dialect", d))
        for pos, lid in enumerate(stack, start=1):
            w(row("dialect_layer", dict(dialect_id=d["id"], layer_id=lid, position=pos)))
        for mid, default, medium in machines:
            w(row("machine_dialect", dict(machine_id=mid, dialect_id=d["id"], medium=medium, is_default=default)))
    for code, value, verified, notes in FEATURES:
        code_value, extra_note = FEATURE_CODES.get(code, (value, None))
        values = code_value if isinstance(code_value, list) else [code_value]
        for one in values:
            ev = FEATURE_EVIDENCE.get(code) or ("TESTED" if "TESTED" in notes else "INFERRED" if "INFERRED" in notes else "MANUAL")
            nt = notes + ((" " + extra_note) if extra_note else "")
            w(f"INSERT INTO feature (layer_id, feature_kind_id, value, evidence, verified, notes) "
              f"SELECT {L_CORE}, id, {q(one)}, {q(ev)}, {1 if verified else 0}, {q(nt)} FROM feature_kind WHERE code = {q(code)};")
    for code, name, suffix, cls, mn, mx, maxlen, prec, nbytes, notes in DATA_TYPES:
        w(row("data_type", dict(id=DATA_TYPE_ID[code], layer_id=L_CORE, code=code, name=name, suffix=suffix,
                                type_class_id=TYPE_CLASS[cls], minimum=mn, maximum=mx, max_length=maxlen, precision=prec,
                                bytes=nbytes, operation="ADD", redefines_id=None, notes=notes)))
    for code, name, dtype, dims, rule, pattern, maxlen, sig, examples, notes in VARIABLE_KINDS:
        w(row("variable_kind", dict(id=VARIABLE_KIND_ID[code], layer_id=L_CORE, code=code, name=name,
                                    data_type_id=DATA_TYPE_ID[dtype], dimensions=dims, name_rule=rule,
                                    name_pattern=pattern, max_name_length=maxlen, significant_chars=sig,
                                    examples=examples, notes=notes, operation="ADD", redefines_id=None)))
    for e in ERROR_ROWS:
        w(row("error", dict(e, trappable=None)))
    for k in KEYWORD_ROWS:
        w(row("keyword", k))
    for t in TOKEN_ROWS:
        w(row("token", t))
    for k, (kw, txt, note) in enumerate(ABBREVIATIONS, start=1):
        w(row("abbreviation", dict(id=ID + k, keyword_id=KEYWORD_ID[kw], machine_id=COMX35, text=txt, kind="SYMBOL" if txt == "!" else "ABBREVIATION", notes=note)))
    for c in COLOR_ROWS:
        w(row("color", c))
    for p in PALETTES:
        w(row("palette", p))
    for pe in PALETTE_ENTRIES:
        w(row("palette_entry", pe))
    for _cty, _std, _nt in (("HK", "PAL", "Sold in Hong Kong with the UHF PAL system."), ("US", "NTSC", "Sold in the U.S.A. with the VHF NTSC system."),
                            ("CA", "NTSC", "Sold in Canada with the VHF NTSC system."), ("MX", "NTSC", "Sold in Mexico with the VHF NTSC system.")):
        w(row("machine_market", dict(machine_id=COMX35, country=_cty, video_standard=_std, notes=_nt + " [2] sec. 1.1", evidence="MANUAL")))
    for _cty, _nm in (("NL", "the Netherlands"), ("GB", "the United Kingdom"), ("SE", "Sweden"), ("FI", "Finland"), ("NO", "Norway"), ("IT", "Italy")):
        w(row("machine_market", dict(machine_id=COMX35, country=_cty, video_standard="PAL", evidence="INFERRED",
                                     notes="Released in %s (Wikipedia, article COMX-35); the manual says Europe is PAL. [2] sec. 1.1" % _nm)))
    for cs in CHARSETS:
        w(row("charset", charset_row(cs)))
        for g in glyph_rows(cs):
            w(row("glyph", dict(g, evidence="MANUAL")))   # bitmap evidence (docs/schema/character-model.md): every table was read in a ROM dump whose md5 is in the source row (tools/1802/charset_check.py)
        if cs["color"]:
            w(row("charset_display", dict(charset_id=cs["id"], video_standard="PAL", rows_displayed=9, notes="The reset code tests the input line EF2 (`BN2` at `$0040`); the manual states two versions of the machine, PAL and NTSC, and PEEK (@41CA) tells which one it is: 9 here, with PEEK (@41C3) 128 (TESTED on the Emma 02). [2] p. 145", evidence="TESTED")))
            w(row("charset_display", dict(charset_id=cs["id"], video_standard="NTSC", rows_displayed=8, notes="Only the first 8 rows are displayed; the ninth row is not. PEEK (@41CA) gives 8 and PEEK (@41C3) 136 on an NTSC machine (TESTED on the Emma 02). [2] p. 145", evidence="TESTED")))
    w(row("attribute", dict(id=ID + 4600, machine_id=COMX35, position=1, name="CFC (CTONE)", bits="3", scope="GLOBAL",
                            location="Bit 3 of the byte sent to the video chip with OUT 3 (copy at $41C0); set by CTONE (X), "
                                     "1 when X is not zero (ROM $0D7C-$0D94).",
                            description="Colour format control of the CDP1869/70. 0: background and dots have their own "
                                        "colours (the colours of the palettes). 1: the hue of the dots is the hue of the "
                                        "background, only the luminance of each dot changes ('tone' mode).",
                            notes="TESTED in the Emma emulator (2026-12-04, 16 screenshots, data/sources/comx35/ctone_s*_t*.png, "
                                  "notes in COMX_CTONE_test_results.md): the luminance of a dot with CFC = 1 is that of the "
                                  "hardware colour with R = CCB0, B = CCB1, G = PCB (levels of the datasheet, the emulator draws one of them "
                                  "at 76 % instead of 70 %). Not seen on a real machine. With COLOR (1) and COLOR (5) (other COLB bits) the emulator draws the same levels per displayed colour, which is a different index-to-level assignment (see COMX_CTONE_test_results.md).")))
    for area, pro, epi, nt, ev in MEMORY_AREAS:
        w(row("memory_area", dict(layer_id=L_CORE, area=area, prologue=pro, epilogue=epi, notes=nt, evidence=ev,
                                  operation="ADD", redefines_id=None)))
    for area, nm, kind, addr, size, fixed, pto, nt, ev in MEMORY_POINTERS:
        w(row("memory_pointer", dict(layer_id=L_CORE, area=area, name=nm, kind=kind, address=addr, size=size,
                                     byte_order="BIG" if addr else None, fixed_value=fixed, points_to=pto, variable_kind_id=None,
                                     notes=nt, evidence="INFERRED" if ev == "TESTED" else ev,   # table STATIC: ceiling MANUAL; a value seen in a run has no document (2026-12-30)
                                     operation="ADD", redefines_id=None)))
    for k, (nm, off, size, order, descr, ev) in enumerate(PROGRAM_LAYOUT, 1):
        w(row("program_layout_field", dict(layer_id=L_CORE, position=k, name=nm, offset=off, size=size, byte_order=order,
                                           description=descr, evidence=ev, operation="ADD", redefines_id=None)))
    for kind, lay, layname, pos, nm, off, size, order, descr, ev in VARIABLE_LAYOUT:
        w("INSERT INTO variable_layout_field (variable_kind_id, layout, layout_name, position, name, offset, size, byte_order, description, evidence) "
          "VALUES ((SELECT id FROM variable_kind WHERE code = %s AND id BETWEEN %d AND %d), %d, %s, %d, %s, %s, %s, %s, %s, %s);"
          % (q(kind), ID, ID + 99999, lay, q(layname), pos, q(nm), q(off), q(size), q(order), q(descr), q(ev)))
    for kid, storage, loc, depth, over, fsize, descr, ev, fields in CONTROL_STRUCTURES:
        csid = ID + 4900 + kid
        w(row("control_structure", dict(id=csid, layer_id=L_CORE, kind_id=kid, storage=storage, location=loc, frame_size=fsize,
                                        depth_limit=depth, max_depth=None, overflow_error=over, underflow_error=None,
                                        variable_kind_id=None, description=descr, evidence=ev, operation="ADD", redefines_id=None)))
        for k, (nm, off, size, order, fd, fev) in enumerate(fields, 1):
            w(row("control_structure_field", dict(control_structure_id=csid, position=k, name=nm, offset=off, size=size,
                                                  byte_order=order, description=fd, evidence=fev)))
    for note in range(1, 8):
        for octave in range(1, 9):
            _div = (512 >> (octave - 1)) * MUSIC_DIVISOR[note] * 2
            w(row("musical_note", dict(layer_id=L_CORE, machine_id=COMX35, note=NOTE_NAMES[note], octave=octave, value=float(note),
                                       frequency_hz=None, frequency_pal_hz=round(CPU_CLOCK_PAL / _div, 2),
                                       frequency_ntsc_hz=round(CPU_CLOCK_NTSC / _div, 2),
                                       notes="MUSIC (%d, %d, amplitude): note %d, octave %d. ROM divisor $%02X (table at $0B4D, divisor = N + 1 of the CDP1869 OUT 4 byte), "
                                             "tone range %d. Computed from the datasheet [5] Table 1 with the nominal CPU clock, not measured." % (note, octave, note, octave, MUSIC_DIVISOR[note], octave - 1),
                                       operation="ADD", redefines_id=None)))
    w(row("musical_note_rule", dict(id=599950, layer_id=L_CORE, machine_id=COMX35, value_kind="PAIR", value_labels="note, octave",
          clock_pal_hz=CPU_CLOCK_PAL, clock_ntsc_hz=CPU_CLOCK_NTSC, freq_expression="clock / (512 / 2 ** (o - 1) * tab(v) * 2)",
          value_min=1, value_max=7, octave_min=1, octave_max=8, evidence="MANUAL", verified=0,
          formula="`MUSIC (n, o, a)` plays note n (1-7) in octave o (1-8). The CDP1869 divides its clock by the divisor of the note times the "
                  "octave factor: **f = clock / ((512 >> (o - 1)) x divisor(n) x 2)**, with the divisor taken from the ROM table at `$0B4D` "
                  "(`$56 $4C $45 $40 $39 $33 $2E` for n = 1 to 7; divisor = N + 1 of the CDP1869 OUT 4 byte). The clock is the processor clock "
                  "of the video standard: 2.835 MHz NTSC, 2.813 MHz PAL (the PAL machine is 0.8 % lower). Only the seven natural notes exist.",
          notes="Tone input = CPUCLK / 512 down to / 4 by range, then divided by N + 1 and by 2 [5] p. 381; Tab. 1. The clock is the nominal CPU clock: 2.835 MHz NTSC and 2.813 MHz PAL, half of the DOT crystal of 5.67 and 5.626 MHz; the colour crystals are not involved. Divisors from the ROM table. Frequencies are computed, not measured.")))
    w(_fact_source_row("musical_note_rule", "599950", 500005, "381", "Tab. 1"))
    w(_fact_source_row("musical_note_rule", "599950", 500001, None, "@ $0B4D"))
    for _pos in range(1, 8):
        w(row("musical_note_divisor", dict(id=599950 + _pos, rule_id=599950, position=_pos, divisor=float(MUSIC_DIVISOR[_pos]), evidence="MANUAL", verified=0)))
        w(_fact_source_row("musical_note_divisor", str(599950 + _pos), 500001, None, "@ $%04X" % (0x0B4D + _pos - 1)))
    for k, qtext in enumerate(OPEN_QUESTIONS, 1):
        w(row("open_question", dict(layer_id=L_CORE, machine_id=None, position=k, question=qtext, resolved=0, notes=None)))
    KEY_IDS = iter(range(599100, 599600))   # explicit ids of the core key rows (the key files use 599601-599899)
    for key, code, mod, label in KEY_CODE_ROWS:
        w(row("key_code", dict(id=next(KEY_IDS), layer_id=L_CORE, machine_id=COMX35, key=label, modifier=mod, code=code, read_with=None, keyword_id=None,
                               hw_code=None, hw_x=None, hw_y=None, is_modifier=0,
                               notes="Manual A.2 (graphic symbols, key pressed column).",
                               operation="ADD", redefines_id=None)))
    w(row("key_code", dict(id=next(KEY_IDS), layer_id=L_CORE, machine_id=COMX35, key="I", modifier="CNTL", code=9, read_with=None, keyword_id=None,
                           hw_code=None, hw_x=None, hw_y=None, is_modifier=0,
                           notes="Name from the Superboard manual p. 52 ([[CNTL]] + [[I]] inserts a space in the screen editor); code 9 follows the CNTL rule (letter - 64) and is not in manual A.2: INFERRED.",
                           operation="ADD", redefines_id=None)))
    w(row("key_code", dict(id=next(KEY_IDS), layer_id=L_CORE, machine_id=COMX35, key="SPACE", modifier=None, code=32, read_with=None, keyword_id=None,
                           hw_code=None, hw_x=None, hw_y=None, is_modifier=0,
                           notes="The space bar; its code is the ASCII 32 (INFERRED). The name SPACE is the one the manuals use (the SPACE bar in the memory modify of the box and in LIST).",
                           operation="ADD", redefines_id=None)))
    w(row("key_code", dict(id=next(KEY_IDS), layer_id=L_CORE, machine_id=COMX35, key="0", modifier="SHIFT", code=64, read_with=None, keyword_id=None,
                           hw_code=None, hw_x=None, hw_y=None, is_modifier=0,
                           notes="INFERRED from the keyboard drawing 7-001 of the Technical Manual [4] and the ROM input conversion table run on the internal emulator: the encoder gives the raw code 32 (hex 20) and the ROM converts it to the character 64, which KEY returns (IF KEY = 64). Not pressed on a machine.",
                           operation="ADD", redefines_id=None)))
    KEY_EMU = {0x80: "TESTED in Emma: KEY returns 128 for [[CNTL]] + [[I]]. Not in the manual.",
               0x81: "TESTED in Emma: KEY returns 129 for CNTL + K. Not in the manual.",
               0x82: "TESTED in Emma: KEY returns 130 for CNTL + M. Not in the manual.",
               0x83: "TESTED in Emma: KEY returns 131 for CNTL + J. Not in the manual.",
               0x84: "TESTED in Emma: KEY returns 132 for the CR key; the line editor turns it into 13. Not in the manual.",
               0x86: " TESTED in Emma: KEY returns 134 for the DEL key, not for CNTL + C as the manual says.",
               0x88: " TESTED in Emma: the arrow keys give 136 (up), 137 (right), 138 (down) and 139 (left).",
               0x8C: " TESTED in Emma: KEY returns 140 for CNTL + R; the line editor does not store it.",
               0x8D: " TESTED in Emma: KEY returns 141 for CNTL + C, not for DEL as the manual says; the line editor does not store it."}
    for code, label, kmod in ((0x80, "I", "CNTL"), (0x81, "K", "CNTL"), (0x82, "M", "CNTL"), (0x83, "J", "CNTL"), (0x84, "CR", None),
                              (0x86, "DEL", None), (0x87, "S", "CNTL"), (0x88, "Joystick up", None), (0x89, "Joystick right", None),
                              (0x8A, "Joystick down", None), (0x8B, "Joystick left", None), (0x8C, "R", "CNTL"), (0x8D, "C", "CNTL")):
        w(row("key_code", dict(id=next(KEY_IDS), layer_id=L_CORE, machine_id=COMX35, key=label, modifier=kmod, code=code, read_with=None, keyword_id=None,
                               hw_code=None, hw_x=None, hw_y=None, is_modifier=0,
                               notes=(KEY_EMU[code] if code < 0x85 else "Manual A.2, special characters 128-143, column 'Read from keyboard'." + (" TESTED in Emma: typed inside a string and read with KEY, CNTL + S gives 135." if code == 0x87 else KEY_EMU.get(code, "") if code != 0x89 and code != 0x8A and code != 0x8B else KEY_EMU[0x88])), operation="ADD", redefines_id=None)))
    for tk, status, scope, nt in (
            ("KEYBOARD_CODES", "PARTIAL", "layer", "Only the codes of manual A.2 for [[CNTL]] + a letter, [[SHIFT]] + a letter and the special keys; the key matrix is not read."),
            ("VARIABLE_LAYOUT", "PARTIAL", "layer", "Sizes of the values from the manual; array header, string storage and number formats not read."),
            ("PROGRAM_LAYOUT", "COMPLETE", "layer", "Line format and end marker from the Technical Manual dump."),
            ("MUSICAL_NOTES", "PARTIAL", "layer", "56 notes with PAL and NTSC frequencies computed from the datasheet and the ROM divisors (rule in musical_note_rule); not measured."),
            ("CONTROL_STRUCTURES", "PARTIAL", "layer", "FOR and GOSUB on the machine stack; field order not fully traced."),
            ("ERRORS", "COMPLETE", "layer", "Printed as ERR CODE n; errors 0-84 of the manual's appendix. No statement traps errors. INFERRED from the list of statements [2]."),
            ("OPERATOR_PRECEDENCE", "COMPLETE", "layer", "[2] sec. 5.3; relational operators INFERRED; AND/OR above them seen in Emma."),
            ("FIRMWARE_COMMANDS", "PARTIAL", "machine", "The commands of the card ROMs are listed (CARD and CALL routines of the printer, 80-column, disk, RAM and EPROM cards and the USB words of the Superboard). The monitors started by USB MON and USB DMON are menu programs operated with keys, so they have no command rows (see the notes of the two words)."),
            ("COLORS", "COMPLETE", "machine", "Eight hardware colours, palettes of COLOR and SCREEN, CTONE palettes and the CFC attribute."),
            ("GLYPHS", "COMPLETE", "machine", "Five glyph tables (40-column V1.00, V1.01-V1.03, V1.04; 80-column v1.0 and v1.1).")):
        w("INSERT INTO table_status (table_kind_id, %s_id, status, notes) SELECT id, %d, %s, %s FROM table_kind WHERE code = %s;"
          % (scope, L_CORE if scope == "layer" else COMX35, q(status), q(nt), q(tk)))
    for sc in screen_code_rows():
        w(row("screen_code", sc))
    for cm in character_mode_rows():
        w(row("character_mode", cm))
    for cc in character_code_rows():
        w(row("character_code", cc))
    w("INSERT INTO table_status (table_kind_id, machine_id, status, notes) SELECT id, %d, 'COMPLETE', %s "
      "FROM table_kind WHERE code = 'SCREEN_CODES';" % (COMX35, q("Codes 0-255 -> glyph code & $7F. " + COLOUR_NOTE)))
    w("INSERT INTO table_status (table_kind_id, layer_id, status, notes) SELECT id, %d, 'COMPLETE', %s "
      "FROM table_kind WHERE code = 'CHARACTER_CODES';"
      % (L_CORE, q("Codes 0-255 from manual A.2 and the ROM print routine; two output control codes disagree with the manual (see notes). " + COLOUR_NOTE)))
    for hx, name, role, payload, notes in INTERNAL_TOKENS:
        w(row("internal_token", dict(id=INTERNAL_ID[hx], layer_id=L_CORE, machine_id=None, hex_value=hx, name=name,
                                     role=role, payload=payload, notes=notes, evidence="INFERRED", operation="ADD",
                                     redefines_id=None)))
    for k, (code, name, nature, cls, vkind, notes) in enumerate(PARAMETER_KINDS, start=1):
        w(row("parameter_kind", dict(id=PARAMETER_KIND_ID[code], layer_id=L_CORE, code=code, name=name, nature=nature,
                                     type_class_id=TYPE_CLASS[cls] if cls else None,
                                     variable_kind_id=VARIABLE_KIND_ID[vkind] if vkind else None, notes=notes,
                                     radix=10 if code == "NUM_EXPR" else None,
                                     is_line_number=1 if code == "LINE_NUMBER" else 0,
                                     condition_value="BOOLEAN" if code == "CONDITION" else None,
                                     operation="ADD", redefines_id=None)))
    for mark, radix, end_mark, bits, itok, err, notes in BASE_MARKS:
        w(row("parameter_kind_base_mark", dict(parameter_kind_id=PARAMETER_KIND_ID["NUM_EXPR"], mark=mark, side="PREFIX",
                                               radix=radix, case_sensitive=0, end_mark=end_mark, min_digits=None,
                                               max_digits=None, value_bits=bits, internal_token_id=INTERNAL_ID[itok],
                                               error_code=err, evidence="INFERRED", notes=notes)))
    counter = dict(entry=ID + 1000, form=ID + 2000, par=ID + 3000, node=ID * 10)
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
            r["keyword_id"] = KEYWORD_ID[n["text"]]
            r["token_id"] = KEYWORD_ID[n["text"]]          # one token per keyword: same id (see TOKEN_ROWS)
        elif kind == "PARAMETER":
            r["parameter_id"] = par_ids[n["name"]]
            r["parameter_kind_id"] = PARAMETER_KIND_ID[n["pkind"]]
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

    error_codes = {e["code"] for e in ERROR_ROWS}
    for e in ENTRIES:
        counter["entry"] += 1
        eid = counter["entry"]
        entry_id[e["name"]] = eid
        w("-- %s (%s)" % (e["name"], e["cat"]))
        w(row("entry", dict(id=eid, layer_id=L_CORE, name=ENTRY_TITLE.get(e["name"], e["name"]), category_id=CATEGORY[e["cat"]], operation="ADD",
                            redefines_id=None, description=e["descr"], difference_notes=None,
                            notes=(((e["notes"] + " ") if e["notes"] else "") + NO_ERROR_NOTE) if e["name"] in NO_ERRORS else e["notes"],
                            usage_mode=e["usage"], implemented=e["implemented"], no_errors=1 if e["name"] in NO_ERRORS else 0)))
        if e["name"] in NO_MANUAL:
            w(row("entry_source", dict(entry_id=eid, source_id=SRC_ROM, page="word table of the ROM (not in the Introduction manual [2])")))
        else:
            w(row("entry_source", dict(entry_id=eid, source_id=SRC_MAN2, page=e["page"] or MANUAL_PAGES.get(e["name"]))))
        par_by = {}
        form_ids = {}
        for k, f in enumerate(e["forms"], start=1):
            counter["form"] += 1
            fid = counter["form"]
            form_ids[k] = fid
            w(row("syntax_form", dict(id=fid, entry_id=eid, position=k, title=f["title"], description=f["descr"],
                                      original_syntax=None if e["name"] in NO_MANUAL else f["orig"], source_id=None if e["name"] in NO_MANUAL else SRC_MAN2,
                                      page=None if e["name"] in NO_MANUAL else (f["page"] or e["page"] or MANUAL_PAGES.get(e["name"])),
                                      return_type_id=DATA_TYPE_ID[f["ret"][0]] if f["ret"] else None,
                                      return_min=f["ret"][1] if f["ret"] else None,
                                      return_max=f["ret"][2] if f["ret"] else None, precedence=f["prec"],
                                      associativity=f["assoc"], **({"returns_value": 0} if f["noret"] else {}),
                                      operator_class_id=OPERATOR_CLASS[f["op"]] if f["op"] else None,
                                      evidence=f["ev"])))
            par_ids = {}
            for name in parameter_names(f["tree"], []):
                d = f["par"].get(name, {})
                counter["par"] += 1
                par_ids[name] = counter["par"]
                par_by[(k, name)] = counter["par"]
                assert d.get("error") is None or d["error"] in error_codes, d.get("error")
                w(row("parameter", dict(id=counter["par"], form_id=fid, name=name, conversion=d.get("conversion", "NONE"),
                                        error_code=d.get("error"), missing_line=d.get("missing_line"),
                                        description=d.get("descr"), evidence="MANUAL" if d else None)))
            node(f["tree"], fid, None, 1, par_ids)
            for code, coverage, note in f["actions"]:
                w(f"INSERT INTO form_action (form_id, action_id, coverage, notes) "
                  f"SELECT {fid}, id, {q(coverage)}, {q(note)} FROM action WHERE code = {q(code)};")
        for pos, x in enumerate(e["errors"], start=1):
            assert x["code"] in error_codes, x["code"]
            fk = x["form"] or 1
            w(row("entry_error", dict(entry_id=eid, form_id=form_ids[fk], parameter_id=par_by.get((fk, x["par"])),
                                      error_code=x["code"], operation="ADD", cause=x["cause"],
                                      verified=0, position=pos)))   # verified = 1 only through data/verified.csv (Organizzazione)
        for pos, x in enumerate(e["examples"], start=1):
            w(row("example", dict(entry_id=eid, form_id=form_ids[x["form"] or 1], machine_id=None, position=pos,
                                  title=x["title"], description=x["description"] or x["title"].rstrip(".") + ".", code=x["code"],
                                  expected_result=x["expected"], verified=0,
                                  source_id=SRC_MAN2 if x["manual"] else None, page=x["page"] if x["manual"] else None)))
        w("")
    for name, dtype, selection, reset_by, must_end, notes, ev in TYPE_DECLARATIONS:
        w(row("type_declaration", dict(entry_id=entry_id[name], data_type_id=DATA_TYPE_ID[dtype], selection=selection,
                                       reset_by=reset_by, must_end_line=must_end, notes=notes, evidence=ev)))
    w("")
    # palette_selector (entry ids exist now): COLOR (X): palette group (X-1) div 4, index (X-1) mod 4, in both contexts
    for x in range(1, 13):
        for ctx in ("OUTPUT", "KEYBOARD_ECHO"):
            w(row("palette_selector", dict(entry_id=entry_id["COLOR"], value=x, palette_id=PALETTE_ID[((x - 1) // 4, ctx)],
                                           color_index=(x - 1) % 4, notes=None)))
    for x in range(1, 9):
        w(row("palette_selector", dict(entry_id=entry_id["SCREEN"], value=x, palette_id=BACKGROUND_PALETTE,
                                       color_index=x - 1, notes=None)))
    # Block structures (rule of 2026-12-13, docs/schema/control-structures.md): FOR...NEXT and GOSUB...RETURN of the core layer.
    # Ids: ID + 9001-9002 (structures) and ID + 9101-9102, ID + 9201-9203 (parts). FOR has one form (STEP is optional inside it).
    for sid, scode, sname, kind, desc, parts in (
            (ID + 9001, "FOR_NEXT", "FOR...NEXT loop", "FOR", "Counted loop with a control variable.", (("OPEN", "FOR"), ("CLOSE", "NEXT"))),
            (ID + 9002, "GOSUB_RETURN", "GOSUB...RETURN subroutine call", "GOSUB", "Subroutine call: jumps to a routine and comes back after the call.",
             (("OPEN", "GOSUB"), ("OPEN", "TIMOUT"), ("CLOSE", "RETURN")))):
        w("INSERT INTO block_structure (id, layer_id, code, name, kind_id, description) SELECT %d, %d, %s, %s, id, %s FROM control_structure_kind WHERE code = %s;"
          % (sid, L_CORE, q(scode), q(sname), q(desc), q(kind)))
        pos = 0
        for k, (role, wname) in enumerate(parts, start=1):
            if role != "OPEN" or k == 1:   # alternatives that open the same structure share position 1 (TIMOUT enters its routine like GOSUB)
                pos += 1
            w(row("block_structure_part", dict(id=sid + 100 * (sid - ID - 9000) + k, structure_id=sid, position=pos if role != "OPEN" else 1,
                                               role=role, entry_id=entry_id[wname], form_id=None, optional=0, repeatable=0,
                                               notes="Calls its routine when the timer runs out, and the routine ends with RETURN." if wname == "TIMOUT" else None)))
    w("UPDATE palette SET entry_id = %d WHERE code LIKE 'COMX_COLB%%';" % entry_id["COLOR"])
    w("UPDATE palette SET entry_id = %d WHERE code LIKE 'COMX_CTONE_%%';" % entry_id["CTONE"])
    w("UPDATE palette SET entry_id = %d WHERE code = 'COMX_BACKGROUND';" % entry_id["SCREEN"])
    def _pid(entry, par):
        return ("(SELECT p.id FROM parameter p JOIN syntax_form sf ON sf.id = p.form_id JOIN entry e ON e.id = sf.entry_id "
                "WHERE e.id BETWEEN %d AND %d AND e.name = %s AND p.name = %s)" % (ID, ID + 99999, q(ENTRY_TITLE.get(entry, entry)), q(par)))

    for entry, par, mn, mx, ev, nt in PARAMETER_LIMITS:
        par = PARAMETER_RENAMES.get((entry, par), par)
        w("INSERT INTO parameter_limit (parameter_id, machine_id, minimum, maximum, min_inclusive, max_inclusive, notes, evidence) "
          "VALUES (%s, NULL, %s, %s, 1, 1, %s, %s);" % (_pid(entry, par), q(float(mn)), q(float(mx)), q(nt), q(ev)))
    for entry, par, vals, ev in ALLOWED_VALUES:
        par = PARAMETER_RENAMES.get((entry, par), par)
        for v, meaning in vals:
            w("INSERT INTO allowed_value (parameter_id, machine_id, value, meaning, evidence) VALUES (%s, NULL, %s, %s, %s);"
              % (_pid(entry, par), q(v), q(meaning), q(ev)))
    w("COMMIT;")
    return "\n".join(out) + "\n"


if __name__ == "__main__":
    path = os.path.join(HERE, "comx35.sql")
    text = generate()                      # build everything first, then replace the file in one step
    tmp = path + ".tmp"                    # (other chats read the file: it must never be seen empty)
    with open(tmp, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    os.replace(tmp, path)
    print("written", path)
