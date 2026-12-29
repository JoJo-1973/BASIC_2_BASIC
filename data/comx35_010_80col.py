"""BASIC 2 BASIC - COMX-35 80-column board layer (layer COMX35_80COL_layer; the dialect is the family of the expansion box, see comx35_100_modules.py).

Generates data/comx35_010_80col.sql:   python data/comx35_010_80col.py
Needs data/comx35.sql loaded first (build_database.py reads data/*.sql in name order).
ID block: the COMX-35 block, sub-block 560000+.

The board (MC6845 CRT controller, 2 KB screen RAM at $D000-$D7FF, 4 KB firmware at $C000) adds no statements that the
manual describes: it takes over the keyboard input and the character output of the BASIC through the two RAM hooks
and shows 80 x 24 text with lower case. ROM v1.0 and v1.1 have the same code; the 33 bytes that differ are the version
digit and the character generator (two glyph tables, see comx35.py). The manual (Chapters 1-5, 11 pages) was read on
the page images; the ROM was disassembled only where the manual leaves a doubt. Nothing here was run on a real board.
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import comx35 as c
from comx35 import q, row

D = c.ID + 60000
L80 = D + 1
MODE_80_ID = D + 7500
SRC_MAN80, SRC_ROM80 = D + 2, D + 3

SOURCES = [
    (SRC_MAN80, "The COMX 80-Column Card User Manual", "COMX World Operations", "COMX World Operations", None, "MANUAL", None,
     "11 pages (local copy data/sources/comx35/80colomcard.pdf): user guide, hardware reference, software reference "
     "(MC6845, firmware functions, system parameters), specifications. Read on the page images."),
    (SRC_ROM80, "COMX-35 80-column board firmware 80column.1.0.bin and 80column.1.1.bin", "COMX World Operations",
     "Emma 02 project (data/Comx)", None, "OTHER", None,
     "4 KB each: v1.0 md5 9d45f1d95e832d8ce45a9dcb8cc65199, v1.1 md5 267988762dd6f041c3d1affe1b57fb7b. Identical code; "
     "33 bytes differ (the version digit at offset $0F and the character generator)."),
]
LAYER = dict(id=L80, code="COMX35_80COL_layer", name="COMX-35 80-column board", kind="LAYER", author=None, control_name_fallback="NONE",
             year=1984,
             notes='The 80-column video card: an 80 x 24 text display, with no new BASIC statement.')
POINTERS = [  # name, kind, (address, size) or fixed value, points_to, evidence
    ("INPUT_HOOK", "CURRENT", ("addr", 0x428B, 2), "Address bytes of the RAM stub `$428A-$428D` (`CALL addr; RETURN`, 4 bytes) that the BASIC calls to read a key. The firmware writes `$C0E9` here (routine at `$C0E9`). The manual says `$C0EA`: one byte more than the value the code stores.", "INFERRED"),
    ("OUTPUT_HOOK", "CURRENT", ("addr", 0x428F, 2), "Address bytes of the RAM stub `$428E-$4291` that the BASIC calls to print a character (code in RF.1). The firmware writes `$C24A` here. The manual says `$C1BC`, which is the start of the self-test code, not of the output routine; and a stub range up to `$4292`.", "INFERRED"),
    ("SCREEN_HOME", "CURRENT", ("addr", 0x41D8, 2), "Offset in the 2 KB screen memory of the character shown at the top left (the hardware scroll moves it by 80 and writes it to CRTC registers R12/R13).", "INFERRED"),
    ("CURSOR_COLUMN", "CURRENT", ("addr", 0x41DA, 1), "Column of the cursor, 0-79 (RE.0 while the firmware runs). The manual's SPACES: the displacement of the cursor from the carriage-return position.", "INFERRED"),
    ("CURSOR_ROW", "CURRENT", ("addr", 0x41DB, 1), "Row of the cursor, 0-23 (RD.0). The manual's LCOUNT.", "INFERRED"),
    ("CURSOR_OFFSET", "CURRENT", ("addr", 0x41DC, 2), "Cursor displacement from the home address, high byte then low byte (RC). The manual's CURHI and CURLO.", "INFERRED"),
    ("REVERSE_MASK", "OTHER", ("addr", 0x41DE, 1), "Inverse flag: `$00` normal, `$80` inverse. It is XORed with every character code written to the screen. Toggled by [[CNTL]] + [[B]]. The manual's REVERSE.", "INFERRED"),
    ("KEYWORD_MODE", "OTHER", ("addr", 0x41DF, 1), "Keyword mode flag: 0 off, 1 on. Toggled by [[CNTL]] + [[F]] (not in the manual). While it is on, [[CNTL]] + [[A]] to [[CNTL]] + [[Z]] type a whole word from the table at `$C4F0`.", "INFERRED"),
    ("CASE_MASK", "OTHER", ("addr", 0x41E0, 1), "Case mask: `$20` at start-up, `$00` after [[CNTL]] + [[L]]. It is XORed with the code of a letter key (so the keys give lower case at start-up). The manual's CAP (shift lock flag).", "INFERRED"),
    ("KEY_CODE", "CURRENT", ("addr", 0x41A3, 1), "Location the input routine polls for the key code (0 = no key); it clears it after reading. Written by the BASIC keyboard interrupt/routine (not checked).", "INFERRED"),
    ("INIT_ENTRY", "OTHER", ("fixed", 0xC011), "Start of the initialisation: loads the CRTC registers from `$C4E0`, clears the screen memory to `$20`, zeroes `$41D8-$41DF`, sets `$41E0` to `$20` and writes the two hooks (ROM; the manual's `CALL (@C011)`).", "INFERRED"),
    ("CRTC_TABLE", "START", ("fixed", 0xC4E0), "16 register values of the MC6845.", "INFERRED"),
    ("KEYWORD_TABLE", "START", ("fixed", 0xC4F0), "Table of 8-character words for the keyword mode (word for code n at `$C4F0 + 8*(n-1)`, padded with spaces; `$FF` after the last).", "INFERRED"),
    ("FONT", "START", ("fixed", 0xC800), "256 glyphs x 8 bytes (`$0800-$0FFF` of the image); the code and the tables are in `$C000-$C5FF`.", "MANUAL"),
    ("SCREEN_MEMORY", "START", ("fixed", 0xD000), "2 KB of static RAM `$D000-$D7FF`, 80 x 24 = 1,920 bytes displayed; the CPU can write only during the retrace (flag EF4 low).", "MANUAL"),
    ("CRTC_ADDRESS", "OTHER", ("fixed", 0xD800), "CRTCA: address register of the MC6845 (register number).", "MANUAL"),
    ("CRTC_DATA", "OTHER", ("fixed", 0xD801), "CRTCD: data register of the MC6845.", "MANUAL"),
]
CTRL = "$%02X (%d)"
# control codes whose meaning changes with the board: (code, kind, action, name, notes)
TESTED_CODES = {2, 8, 17, 20, 129, 131, 134}  # Emma, B26-screen C1282-C1293
CHARCODES = [
    (2, "CONTROL", "Toggles the inverse mask.", None, "While the mask is on, the codes written get bit 7 set: ABC is stored as 193-195. In the 40-column BASIC this code prints graphic symbol 2. TESTED in Emma."),
    (6, "CONTROL", "Toggles the keyword mode.", None, "In keyword mode [[CNTL]] + [[A]] to [[Z]] type words. Not in the manual."),
    (8, "CONTROL", "Clears the screen and moves the cursor to the top left.", None, None),
    (10, "CONTROL", "Moves the cursor down one row, scrolling at the bottom.", None, None),
    (12, "CONTROL", "Toggles the case mask (shift lock).", None, None),
    (13, "CONTROL", "Moves the cursor to column 0 of the same row.", None, None),
    (17, "CONTROL", "Restores the 40-column hooks.", None, "The manual gives [[CNTL]] + [[Q]] for the change from 80 to 40 columns. TESTED in Emma: PRINT CHR$(17) sends the output back to the 40-column screen, and a new CARD S4 switches the board on again. [60002] p. 4"),
    (20, "CONTROL", "Runs the built-in test.", None, "The manual gives [[CNTL]] + [[T]] for the built-in self test. TESTED in Emma: PRINT CHR$(20) starts it and the screen is filled glyph after glyph. The loop ends on [[CNTL]] + [[Q]] (INFERRED from the ROM). [60002] p. 4"),
    (128, "CONTROL", "Moves the cursor up one row.", "Vertical tab", "As in the core layer. The direction was read from where the next characters landed in Emma."),
    (129, "CONTROL", "Moves the cursor one column to the right.", "Cursor right", "As in the core layer: named after the tested action; manual A.2 wrongly calls it \"Cursor left\". The cursor does not erase."),
    (130, "CONTROL", "Moves the cursor down one row.", "Line feed", "As in the core layer. The direction was read from where the next characters landed in Emma."),
    (131, "CONTROL", "Moves the cursor one column to the left.", "Cursor left", "As in the core layer: named after the tested action; manual A.2 wrongly calls it \"Cursor right\"."),
    (132, "UNUSED", None, None, "Not handled by the output routine of the board: written to the screen as a glyph."),
    (133, "UNUSED", None, None, "Not handled by the output routine of the board: written to the screen as a glyph."),
    (134, "CONTROL", "Moves one column left and writes a space.", None, None),
]
OPEN_QUESTIONS = [  # text, resolved, notes
    ("What is the table of 8-character words at `$C4F0`?", 1,
     "Solved on the disassembly: it is the keyword mode ([[CNTL]] + [[F]]), see the pointer KEYWORD_MODE. It is not a statement table: the board adds no statement."),
    ("Where do the hooks point and where are the firmware variables?", 1,
     "Hooks: input `$C0E9`, output `$C24A` (the manual says `$C0EA` and `$C1BC`, which is the start of the self test). Variables: `$41D8-$41E0` (the manual's `$B000-$B005` are not used by the code; CURHI/CURLO are `$41DC/$41DD`, no overlap)."),
    ("What does the ROM contain and where is it?", 1,
     "The 4 KB image holds code and tables in `$C000-$C5FF` (the manual's `$C000-$C7FF`) and the font in `$C800-$CFFF` (offset `$800`, identical to Emma's `mc6845.comx.bin`)."),
    ("Is the activation `card n` or `card sn`?", 1,
     "Solved with the Expansion Box Manual (p. 4): the statement is `CARD Sn`, `S` being a literal letter (S = slot) and n the slot number 1-4 (the manual also prints `CARD Sm`). The 80-column ROM has no CARD handler: the statement is in the expansion box ROM (`$E817`, layer COMX35_EXPBOX_layer)."),
    ("Do the keys [[CNTL]] + [[Q]] and [[CNTL]] + [[T]] reach the output routine through the BASIC, or does the input routine call it?", 0,
     "From the code the input routine returns them without echo; the BASIC would then print them. To be tested on an emulator that has the 80-column board (Emma 02 has the font file)."),
    ("How does the BASIC read `DOSCAT`, `DOSSAVE`, `DOSDEL` typed by the keyword mode (no space after DOS)?", 0,
     "Not examined: needs the tokeniser of the DOS ROM."),
]


def generate():
    out = ["-- " + "=" * 69, "--  BASIC 2 BASIC - COMX-35 80-column board layer",
           "--  GENERATED FILE from data/comx35_010_80col.py: edit that file and regenerate.", "-- " + "=" * 69, "",
           "PRAGMA foreign_keys = ON;", "BEGIN;", ""]
    w = out.append
    for s in SOURCES:
        w(row("source", dict(zip(("id", "title", "author", "publisher", "year", "kind", "url", "notes"), s))))
    w(row("layer", LAYER))
    for nm, kind, loc, nt, ev in POINTERS:
        if loc[0] == "addr":
            w(row("memory_pointer", dict(layer_id=L80, area="OTHER", name=nm, kind=kind, address=loc[1], size=loc[2],
                                         byte_order="BIG" if loc[2] > 1 else None, fixed_value=None, points_to=nt,
                                         variable_kind_id=None, notes=None, evidence=ev, operation="ADD", redefines_id=None)))
        else:
            w(row("memory_pointer", dict(layer_id=L80, area="OTHER", name=nm, kind=kind, address=None, size=None,
                                         byte_order=None, fixed_value=loc[1], points_to=nt,
                                         variable_kind_id=None, notes=None, evidence=ev, operation="ADD", redefines_id=None)))
    w(row("character_mode", dict(id=MODE_80_ID, layer_id=L80, firmware_id=None, code="COLUMNS_80", name="80 columns", kind="DISPLAY",
                                 description="The display of the 80-column board; the codes listed here differ from the 40-column ones of the core layer.")))
    listed = {x[0] for x in CHARCODES}
    for code in range(256):
        if code not in listed:
            w(row("character_code", dict(id=D + 7000 + code, layer_id=L80, code=code, mode=None, mode_id=MODE_80_ID, kind="PRINTABLE",
                                         screen_code=code, unused_behaviour=None, action=None, name=None, notes=None,
                                         evidence="INFERRED", operation="ADD", redefines_id=None)))
    for code in range(256):
        w(row("screen_code", dict(id=D + 7600 + code, machine_id=c.COMX35, hardware_module_id=None, code=code, mode_id=MODE_80_ID,
                                  glyph_code=code, inverse=0, hw_interpreted=0, hw_effect=None, name=None, selects_charset_id=None,
                                  primary_character_code=None,
                                  notes="Board RAM code. Codes 128-255 draw the inverse of the glyph of the code minus 128." if code == 128 else None)))
    for code, kind, action, name, notes in CHARCODES:
        w(row("character_code", dict(id=D + 7000 + code, layer_id=L80, code=code, mode=None, mode_id=MODE_80_ID, kind=kind, screen_code=None,
                                     unused_behaviour="OTHER" if kind == "UNUSED" else None,
                                     action=action, name=name, notes=notes, evidence="TESTED" if code in TESTED_CODES else "INFERRED", operation="ADD",
                                     redefines_id=None)))
    for k, (text, res, nt) in enumerate(OPEN_QUESTIONS, start=1):
        w(row("open_question", dict(layer_id=L80, machine_id=None, position=k, question=text, resolved=res, notes=nt)))
    ts = [("ERRORS", "NOT_APPLICABLE", "The manual lists no message of the board."),
          ("KEYBOARD_CODES", "COMPLETE", "The keys of the board ([[CNTL]] + a letter), with the keyword mode, are rows of the layer."),
          ("CHARACTER_CODES", "COMPLETE", "All 256 codes in mode COLUMNS_80. The output routine of the board writes every code that is not a control code to the board RAM, XOR the inverse mask, and the code drawn is the code stored (INFERRED from the ROM, TESTED on a few codes).")]
    for code, status, note in ts:
        w("INSERT INTO table_status (table_kind_id, layer_id, status, notes) SELECT id, %d, %s, %s FROM table_kind WHERE code = %s;"
          % (L80, q(status), q(note), q(code)))
    w("COMMIT;")
    return "\n".join(out) + "\n"


if __name__ == "__main__":
    path = os.path.join(HERE, "comx35_010_80col.sql")
    text = generate()
    tmp = path + ".tmp"
    with open(tmp, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    os.replace(tmp, path)
    print("written", path)
