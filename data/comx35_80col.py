"""BASIC 2 BASIC - COMX-35 80-column board layer (layer COMX35_80COL_layer; the dialect is the family of the expansion box, see comx35_zmodules.py).

Generates data/comx35_80col.sql:   python data/comx35_80col.py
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
LAYER = dict(id=L80, code="COMX35_80COL_layer", name="COMX-35 80-column board", kind="LAYER", author="COMX World Operations",
             year=1984,
             notes="The 80-column video card (MC6845). It replaces the 40-column output with an 80 x 24 text display with lower "
                   "case, inverse characters, shift lock and a software cursor, by changing the two RAM hooks of the BASIC "
                   "(input `$428A`, output `$428E`). It adds **no BASIC statement**: the manual describes none; the firmware "
                   "table at `$C4F0` that holds the words INPUT, DOSCAT, EDIT, LIST, NEW, PEEK, PR, POKE, CALL, CARD, DOSSAVE, "
                   "DOSDEL, RUN, READ and RETURN is not understood yet (open question). One layer for both ROM versions: the "
                   "code does not change, only the glyphs (two glyph tables).")
POINTERS = [  # name, kind, (address, size) or fixed value, points_to, evidence
    ("INPUT_HOOK", "CURRENT", ("addr", 0x428B, 2), "Address bytes of the RAM stub `$428A-$428D` (`CALL addr; RETURN`, 4 bytes) that the BASIC calls to read a key. The firmware writes `$C0E9` here (routine at `$C0E9`). The manual says `$C0EA`: one byte more than the value the code stores.", "INFERRED"),
    ("OUTPUT_HOOK", "CURRENT", ("addr", 0x428F, 2), "Address bytes of the RAM stub `$428E-$4291` that the BASIC calls to print a character (code in RF.1). The firmware writes `$C24A` here. The manual says `$C1BC`, which is the start of the self-test code, not of the output routine; and a stub range up to `$4292`.", "INFERRED"),
    ("SCREEN_HOME", "CURRENT", ("addr", 0x41D8, 2), "Offset in the 2 KB screen memory of the character shown at the top left (the hardware scroll moves it by 80 and writes it to CRTC registers R12/R13).", "INFERRED"),
    ("CURSOR_COLUMN", "CURRENT", ("addr", 0x41DA, 1), "Column of the cursor, 0-79 (RE.0 while the firmware runs). The manual's SPACES: the displacement of the cursor from the carriage-return position.", "INFERRED"),
    ("CURSOR_ROW", "CURRENT", ("addr", 0x41DB, 1), "Row of the cursor, 0-23 (RD.0). The manual's LCOUNT.", "INFERRED"),
    ("CURSOR_OFFSET", "CURRENT", ("addr", 0x41DC, 2), "Cursor displacement from the home address, high byte then low byte (RC). The manual's CURHI and CURLO.", "INFERRED"),
    ("REVERSE_MASK", "OTHER", ("addr", 0x41DE, 1), "Inverse flag: `$00` normal, `$80` inverse. It is XORed with every character code written to the screen. Toggled by CNTL-B. The manual's REVERSE.", "INFERRED"),
    ("KEYWORD_MODE", "OTHER", ("addr", 0x41DF, 1), "Keyword mode flag: 0 off, 1 on. Toggled by CNTL-F (not in the manual). While it is on, CNTL-A to CNTL-Z type a whole word from the table at `$C4F0`.", "INFERRED"),
    ("CASE_MASK", "OTHER", ("addr", 0x41E0, 1), "Case mask: `$20` at start-up, `$00` after CNTL-L. It is XORed with the code of a letter key (so the keys give lower case at start-up). The manual's CAP (shift lock flag).", "INFERRED"),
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
TABLES = [
    ("COMX35_80COL_CONTROL_KEYS", "80-column control keys (manual)",
     "Manual 2.2. The key codes are the ones of the core layer (CNTL-letter, manual A.2). The Reset key must not be used: control "
     "goes back to the 40-column output. [60002] sec. 2.2.7 CNTL-F is not in the manual: see the keyword mode table.",
     ("Key", "Code", "Function"),
     [("CNTL-L", "$0C", "Shift lock: lower case letters become upper case and vice versa; other keys unchanged. Again to leave. [60002] sec. 2.2.2"),
      ("CNTL-H", "$08", "Home: clears the screen and puts the cursor at the top left (2.2.3)."),
      ("CNTL-B", "$02", "Inverse display: new characters are dark on a bright background; again to leave (2.2.4)."),
      ("CNTL-T", "$14", "Built-in self test (2.2.5)."),
      ("CNTL-Q", "$11", "Back to the 40-column display (2.2.6).")]),
    ("COMX35_80COL_OUTPUT_CODES", "Codes handled by the 80-column output routine ($C24A)",
     "Read on the disassembly of `80column.1.1.bin` (identical code in v1.0): the dispatch at `$C29B` compares the code in RF.1 with these values in this order; "
     "any other code is written to the screen memory after XOR with the inverse mask (so codes 0-255 all have a glyph). INFERRED: nothing here was run on a board.",
     ("Code", "Name", "Effect in 80 columns", "Core layer (40 columns)"),
     [("$02 (2)", "CNTL-B", "Toggles the inverse mask `$41DE` (`$00` / `$80`).", "Graphic symbol 2"),
      ("$06 (6)", "CNTL-F", "Toggles the keyword mode flag `$41DF`. Not in the manual.", "Graphic symbol 6"),
      ("$08 (8)", "CNTL-H", "Home: reloads the 16 CRTC registers, clears the screen memory to spaces, home address and cursor to 0.", "Graphic symbol 8"),
      ("$0A (10)", "Line feed", "Cursor down one row, same column; below row 23 the screen scrolls (the start address moves by 80 and the new last row is blanked).", "Line feed (the print routine tests `$0A` before its table)"),
      ("$0C (12)", "CNTL-L", "Toggles the case mask `$41E0` (`$20` / `$00`).", "Graphic symbol 12"),
      ("$0D (13)", "Carriage return", "Cursor to column 0 of the same row (it does not go down).", "Carriage return (tested before the table)"),
      ("$11 (17)", "CNTL-Q", "Writes `$1409` and `$1406` back into the two hook stubs: the BASIC returns to the 40-column output.", "Graphic symbol 17"),
      ("$14 (20)", "CNTL-T", "Self test: reinitialises the board, fills the screen with the glyphs `$20-$7F` and `$A0-$FF` and tests the screen RAM; the loop stops on CNTL-Q (INFERRED).", "Graphic symbol 20"),
      ("$80 (128)", "Cursor up", "One row up; stops at row 0.", "Cursor up"),
      ("$81 (129)", "Cursor right", "One column right (wraps to the next row at column 79); also reads the character under the cursor into RF.1.", "Cursor right (moves right in the ROM, see the core layer)"),
      ("$82 (130)", "Cursor down", "Same as line feed.", "Line feed"),
      ("$83 (131)", "Cursor left", "One column left (wraps to the end of the previous row); stops at the top left.", "Cursor left"),
      ("$84 (132)", "-", "Not handled: written to the screen as a glyph.", "Carriage return"),
      ("$85 (133)", "-", "Not handled: written to the screen as a glyph.", "Clear to end of screen"),
      ("$86 (134)", "Delete", "One column left, then writes a space (wraps like `$83`).", "Same as `$83` (cursor left)")]),
    ("COMX35_80COL_INPUT", "How the 80-column input routine ($C0E9) treats the keys",
     "The routine is a screen editor: it polls `$41A3` until it is not zero, clears it, and handles the code. The ROM conversion routine `$0571` (table at `$057D`) is the one of the 40-column editor. INFERRED from the disassembly.",
     ("Key code", "Treatment"),
     [("$0C, $08, $02, $06", "Executed at once by the output routine (shift lock, home, inverse, keyword mode); the BASIC never sees them; the routine waits for the next key."),
      ("$80 (Enter)", "Replaced by `$0D`, echoed and returned to the BASIC."),
      ("$41-$5A and $61-$7A (letters)", "XOR with the case mask `$41E0` (at start-up the capital keys give lower case and [[SHIFT]] gives upper case), echoed and returned."),
      ("Other codes from $20", "Converted with `$0571`, echoed and returned."),
      ("Codes below $20 other than the four above", "Converted with `$0571`. Result `$81`: echoed and returned. Result below `$1F`: in keyword mode the word of the table is typed, otherwise the code is returned without echo (so the BASIC prints CNTL-Q and CNTL-T, which the output routine executes: INFERRED). Result `$1F-$83`: echoed and the routine waits for the next key (cursor keys). Result `$84` and above: returned without echo.")]),
    ("COMX35_80COL_KEYWORD_MODE", "Keyword mode (CNTL-F): words typed by CNTL-letter",
     "Not in the manual. With the mode on, the key whose converted code is n (CNTL-A = 1 ... CNTL-Z = 26) types the word at `$C4F0 + 8*(n-1)` into the line, one character at a time, up to the first space (routine `$C4B6`). Empty slots type nothing. The words are plain text: the manual does not say how the BASIC reads `DOSCAT`, `DOSSAVE`, `DOSDEL` (no space).",
     ("Code", "Key", "Word"),
     [("1", "CNTL-A", "INPUT"), ("4", "CNTL-D", "DOSCAT"), ("5", "CNTL-E", "EDIT"), ("7", "CNTL-G", "LIST"), ("14", "CNTL-N", "NEW"),
      ("15", "CNTL-O", "PEEK"), ("16", "CNTL-P", "PR"), ("17", "CNTL-Q", "POKE"), ("20", "CNTL-T", "CALL"), ("21", "CNTL-U", "CARD"),
      ("22", "CNTL-V", "DOSSAVE"), ("23", "CNTL-W", "DOSDEL"), ("24", "CNTL-X", "RUN"), ("25", "CNTL-Y", "READ"), ("26", "CNTL-Z", "RETURN")]),
    ("COMX35_80COL_RAM", "Firmware variables: manual and ROM",
     "The manual (4.4) gives addresses `$B000-$B005`; the code of both ROM versions uses `$41D8-$41E0` and never refers to `$B0xx`. The ROM addresses are the ones that matter on a real board.",
     ("Manual name", "Manual address", "ROM address", "Meaning"),
     [("SPACES", "$B000", "$41DA", "Column of the cursor"), ("LCOUNT", "$B001", "$41DB", "Row of the cursor"),
      ("CURHI, CURLO", "$B001, $B002 (overlap LCOUNT)", "$41DC, $41DD", "Cursor displacement from home (two consecutive bytes)"),
      ("CAP", "$B004", "$41E0", "Case mask (shift lock)"), ("REVERSE", "$B005", "$41DE", "Inverse mask"),
      ("-", "-", "$41D8, $41D9", "Home address (hardware scroll)"), ("-", "-", "$41DF", "Keyword mode flag")]),
    ("COMX35_80COL_CRTC_REGISTERS", "MC6845 register values loaded by the firmware ($C4E0)",
     "The 16 bytes at `$C4E0` of the ROM are written to registers R0-R15 by the initialisation (INFERRED from the disassembly of `$C011`; "
     "the descriptions are the manual's, 4.1). The dot clock is 14.31818 MHz divided by 7 for the character clock. [60002] sec. 3",
     ("Register", "Value", "Meaning"),
     [("R0", "$81", "Horizontal total (129)"), ("R1", "$50", "Horizontal displayed: 80 characters"),
      ("R2", "$66", "Horizontal sync position"), ("R3", "$14", "Sync width"), ("R4", "$22", "Vertical total"),
      ("R5", "$00", "Vertical total adjust"), ("R6", "$18", "Vertical displayed: 24 rows"), ("R7", "$1B", "Vertical sync position"),
      ("R8", "$00", "Interlace mode: non-interlaced"), ("R9", "$08", "Maximum scan line address (9 lines per row)"),
      ("R10", "$48", "Cursor start"), ("R11", "$08", "Cursor end"), ("R12", "$00", "Start address high"),
      ("R13", "$00", "Start address low"), ("R14", "$00", "Cursor address high"), ("R15", "$00", "Cursor address low")]),
]
# control codes whose meaning changes with the board: (code, kind, action, name, notes)
CHARCODES = [
    (2, "CONTROL", "Inverse toggle", "CNTL-B", "80-column board: toggles the inverse mask. In the 40-column BASIC this code prints graphic symbol 2."),
    (6, "CONTROL", "Keyword mode toggle", "CNTL-F", "80-column board: toggles the keyword mode (CNTL-A..Z type words). Not in the manual."),
    (8, "CONTROL", "Home and clear", "CNTL-H", "80-column board: clears the screen, cursor to the top left."),
    (10, "CONTROL", "Line feed", "Line feed", "80-column board: cursor down one row, scrolling at the bottom."),
    (12, "CONTROL", "Shift lock toggle", "CNTL-L", "80-column board: toggles the case mask."),
    (13, "CONTROL", "Carriage return", "Carriage return", "80-column board: cursor to column 0 of the same row."),
    (17, "CONTROL", "Back to 40 columns", "CNTL-Q", "80-column board: restores the 40-column hooks."),
    (20, "CONTROL", "Self test", "CNTL-T", "80-column board: runs the built-in test (loop ends on CNTL-Q)."),
    (132, "UNUSED", None, None, "Not handled by the 80-column output routine: written to the screen as a glyph (the 40-column BASIC treats it as carriage return)."),
    (133, "UNUSED", None, None, "Not handled by the 80-column output routine: written to the screen as a glyph (the 40-column BASIC clears to the end of the screen)."),
    (134, "CONTROL", "Delete", "Delete", "80-column board: one column left and a space written (in the 40-column BASIC the same as cursor left)."),
]
OPEN_QUESTIONS = [  # text, resolved, notes
    ("What is the table of 8-character words at `$C4F0`?", 1,
     "Solved on the disassembly: it is the keyword mode (CNTL-F), see the table COMX35_80COL_KEYWORD_MODE. It is not a statement table: the board adds no statement."),
    ("Where do the hooks point and where are the firmware variables?", 1,
     "Hooks: input `$C0E9`, output `$C24A` (the manual says `$C0EA` and `$C1BC`, which is the start of the self test). Variables: `$41D8-$41E0` (the manual's `$B000-$B005` are not used by the code; CURHI/CURLO are `$41DC/$41DD`, no overlap)."),
    ("What does the ROM contain and where is it?", 1,
     "The 4 KB image holds code and tables in `$C000-$C5FF` (the manual's `$C000-$C7FF`) and the font in `$C800-$CFFF` (offset `$800`, identical to Emma's `mc6845.comx.bin`)."),
    ("Is the activation `card n` or `card sn`?", 1,
     "Solved with the Expansion Box Manual (p. 4): the statement is `CARD Sn`, `S` being a literal letter (S = slot) and n the slot number 1-4 (the manual also prints `CARD Sm`). The 80-column ROM has no CARD handler: the statement is in the expansion box ROM (`$E817`, layer COMX35_EXPBOX_layer)."),
    ("Do the keys CNTL-Q and CNTL-T reach the output routine through the BASIC, or does the input routine call it?", 0,
     "From the code the input routine returns them without echo; the BASIC would then print them. To be tested on an emulator that has the 80-column board (Emma 02 has the font file)."),
    ("How does the BASIC read `DOSCAT`, `DOSSAVE`, `DOSDEL` typed by the keyword mode (no space after DOS)?", 0,
     "Not examined: needs the tokeniser of the DOS ROM."),
]


def generate():
    out = ["-- " + "=" * 69, "--  BASIC 2 BASIC - COMX-35 80-column board layer",
           "--  GENERATED FILE from data/comx35_80col.py: edit that file and regenerate.", "-- " + "=" * 69, "",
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
    for code, kind, action, name, notes in CHARCODES:
        w(row("character_code", dict(id=D + 7000 + code, layer_id=L80, code=code, mode=None, kind=kind, screen_code=None,
                                     action=action, name=name, notes=notes, evidence="INFERRED", operation="REPLACE",
                                     redefines_id=504000 + code)))
    for k, (code, title, descr, cols, rows_) in enumerate(TABLES, start=1):
        tid = D + 5000 + k
        w(row("custom_table", dict(id=tid, code=code, title=title, description=descr, layer_id=L80, machine_id=None, position=k)))
        for cpos, h in enumerate(cols, start=1):
            w(row("custom_column", dict(table_id=tid, position=cpos, header=h)))
        for rpos, cells in enumerate(rows_, start=1):
            rid = tid * 100 + rpos
            w(row("custom_row", dict(id=rid, table_id=tid, position=rpos)))
            for cpos, v in enumerate(cells, start=1):
                w(row("custom_cell", dict(row_id=rid, column_position=cpos, value=v)))
    for k, (text, res, nt) in enumerate(OPEN_QUESTIONS, start=1):
        w(row("open_question", dict(layer_id=L80, machine_id=None, position=k, question=text, resolved=res, notes=nt)))
    ts = [("ERRORS", "NOT_APPLICABLE", "The manual lists no message of the board."),
          ("KEYBOARD_CODES", "COMPLETE", "The board adds no key; the control keys and the keyword mode are in custom tables."),
          ("CHARACTER_CODES", "COMPLETE", "Only the codes whose behaviour differs from the core layer are listed (REPLACE rows); all others print the glyph of the same code.")]
    for code, status, note in ts:
        w("INSERT INTO table_status (table_kind_id, layer_id, status, notes) SELECT id, %d, %s, %s FROM table_kind WHERE code = %s;"
          % (L80, q(status), q(note), q(code)))
    w("COMMIT;")
    return "\n".join(out) + "\n"


if __name__ == "__main__":
    path = os.path.join(HERE, "comx35_80col.sql")
    text = generate()
    tmp = path + ".tmp"
    with open(tmp, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    os.replace(tmp, path)
    print("written", path)
