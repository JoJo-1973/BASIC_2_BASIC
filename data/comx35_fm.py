"""BASIC 2 BASIC - F&M BASIC V2.00 for the COMX-35 (layer COMX35_FM_V200_layer, dialect COMX35_FM_BASIC_V200).

Generates data/comx35_fm.sql:   python data/comx35_fm.py
Needs data/comx35.sql loaded first (build_database.py reads data/*.sql in name order).
ID block: the COMX-35 block, sub-block 590000+.

F&M BASIC V2.00 is a program of 8 KB (memory image $4800-$67FF) loaded from tape or an EPROM and started with CALL (@5000);
it extends the BASIC V1.00 of the COMX-35 with 29 new words and changes LIST, EDIT, COLOR and DEFUS. Sources: the Dutch
manual FMBasicManual.pdf (4 scanned pages, read on the page images), the image f&m.basic.bin (the word table at $4BC7: 34
entries, each a handler address and a word) and the example programs of the Emma folder "F&M Basic" (tape files written
with F&M BASIC). Examples written here start with verified = 0; nothing was run.
"""
import copy
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import comx35 as c
from comx35 import S, C, O, R, L, P, K, E, F, EE, X, q, row

D = c.ID + 90000
L_FM = D + 1
DIALECT_FM = D + 1
SRC_MAN, SRC_ROM, SRC_EX = D + 2, D + 3, D + 4

SOURCES = [
    (SRC_MAN, "F&M BASIC V2.00 manual (FMBasicManual.pdf)", "F&M", "F&M", None, "MANUAL", None,
     "Dutch, 4 scanned pages (local copy data/sources/comx35/FMBasicManual.pdf; the pages are rotated): starting up, the screen editor, "
     "the [[CNTL]] keys, the function keys, the new BASIC commands, the TURBO, printer and JOY-CARD commands, the lists of words (LIJST 1 "
     "and 2) and the error messages 73-84. Read on the page images (notes in COMX_FH_BASIC_notes.md)."),
    (SRC_ROM, "F&M BASIC V2.00 memory image f&m.basic.bin", "F&M", "Emma 02 project (data/Comx/F&M EPROM Switchboard)", None, "OTHER", None,
     "8,192 bytes, md5 73188502d2b5756117060de35e26e238, image of the memory $4800-$67FF (base inferred: the banner text `F&M BASIC V2.00` follows the "
     "address $50E2 of QUIT at once). Banner `F&M BASIC` at offset $20, copyright `S.T.J. DE BRUYN` (cut in the image) at $857, "
     "word table at offset $3C7 (address $4BC7), strings `DOS CAT`... `TOS NEW` at $6E7, and at the end a BASIC loader program "
     "(REM lines `*** F&M BASIC V2.00 ***`, `~ COPYRIGHT F&M`, then POKE and `CALL (@5000)`)."),
    (SRC_EX, "Example programs of the Emma folder F&M Basic (Alpha X$.comx, SET(X).comx, TYP.comx)", "F&M", "Emma 02 project (data/Comx/F&M Basic)", None,
     "OTHER", None, "Tape files of three small programs written with F&M BASIC. They show how the new words are stored in a program: "
                    "`CALL (@6265)` for ALPHA, `CALL (@5E01)` for SET and `USR (@5E8D)` for TYP (the handler address of the word table)."),
]
LAYER = dict(id=L_FM, code="COMX35_FM_V200_layer", name="F&M BASIC V2.00", kind="LAYER", author="F&M",
             year=None,
             notes="An extension of the COMX-35 BASIC V1.00 written by F&M (copyright text and name `S.T.J. DE BRUYN` in the program), loaded from "
                   "tape or EPROM and started with `CALL (@5000)`; `RT` and the [[SPACE]] bar restart the BASIC without it, `CALL (@5000)` brings it back "
                   "with the program that is in memory. It adds 29 words (numbers 1-34 in the manual's list, with gaps for the changed words "
                   "READY, LIST, DEFUS, COLOR and EDIT), a screen editor with joystick cursor, [[CNTL]] function keys and the commands for the "
                   "printer, the TURBO tape system (TOS) and the F&M JOY-CARD. **Storage (INFERRED from the three example tape files and from the "
                   "strings `CALL(@50E2)` and `USR(@5E8D)` in the program): a new word typed in a line is stored as `CALL (@hhhh)` (statements) or "
                   "`USR (@hhhh)` (the functions POINT, TYP, JOY1 and JOY2, which carry a flag byte `$01` in the word table), where hhhh is the handler address of the word table, and shown again as the word when the program is listed.** The "
                   "COMX words keep their values (128 REM... 240 KEY). Programs written with the COMX BASIC load with BLOAD; a program saved with "
                   "BSAVE holds the BASIC part only, not F&M BASIC (which must be loaded again).")
DIALECT = dict(id=DIALECT_FM, code="COMX35_FM_BASIC_V200", name="F&M BASIC", version="V2.00", author="F&M", year=None,
               notes="The COMX-35 BASIC V1.00 core plus the F&M layer. A dialect derived from COMX BASIC V1.00 (the taxonomy chat decides its place in the tree).")

# (number in the manual's list, word, handler address from the table at $4BC7, kind, storage)
WORD_TABLE = [
    (1, "TEXT", 0x645C, "new", "CALL"), (2, "AUTO", 0x5A42, "new", "CALL"), (3, "POINT", 0x5A89, "new", "USR"),
    (4, "READY", 0x58FC, "changed", None), (5, "QUIT", 0x50E2, "new", "CALL"), (6, "LIST", 0x5AF8, "changed", None),
    (7, "TOS", 0x4D00, "new", "CALL"), (8, "MON", 0x5D74, "new", "CALL"), (9, "CARD", 0x5D5F, "new", "CALL"),
    (10, "PTEST", 0x5D7E, "new", "CALL"), (11, "P-OFF", 0x5D88, "new", "CALL"), (12, "P-ON", 0x5D9B, "new", "CALL"),
    (13, "PLIST", 0x5DA5, "new", "CALL"), (14, "CLIST", 0x5DCC, "new", "CALL"), (15, "PT-ON", 0x5DDF, "new", "CALL"),
    (16, "PC-ON", 0x5DE9, "new", "CALL"), (17, "SET", 0x5E01, "new", "CALL"), (18, "DEFUS", 0x5E79, "changed", None),
    (19, "TYP", 0x5E8D, "new", "USR"), (20, "DUMP", 0x5EE9, "new", "CALL"), (21, "CHAR", 0x6003, "new", "CALL"),
    (22, "COLOR", 0x617F, "changed", None), (23, "ALPHA", 0x6265, "new", "CALL"), (24, "EDIT", 0x63EC, "changed", None),
    (25, "JOY1", 0x64DB, "new", "USR"), (26, "JOY2", 0x64EA, "new", "USR"), (27, "J-ON", 0x6465, "new", "CALL"),
    (28, "F-ON", 0x4D96, "new", "CALL"), (29, "F-OFF", 0x4DA0, "new", "CALL"), (30, "BLOAD", 0x4DAA, "new", "CALL"),
    (31, "BSAVE", 0x4DC3, "new", "CALL"), (32, "P-SCR", 0x6500, "new", "CALL"), (33, "CDUMP", 0x65C0, "new", "CALL"),
    (34, "DEL", 0x6602, "new", "CALL"),
]
NEW_WORDS = [w for w in WORD_TABLE if w[3] == "new"]
KW = {w[1]: D + 10 + w[0] for w in NEW_WORDS}

ERRORS = [  # number, message of the manual (translated), entries that raise it
    (73, "One argument belongs to TEXT."), (74, "Two arguments belong to POINT."), (75, "Two arguments belong to DUMP."),
    (76, "One argument belongs to CHAR."), (77, "Wrong use of the instruction ALPHA."),
    (78, "Line number forgotten in the edit commands."), (79, "TOS not present."), (80, "This TOS instruction does not exist."),
    (81, "One argument belongs to P-SCR."), (82, "Not enough memory for P-SCR."), (83, "One or two arguments belong to DEL."),
    (84, "The first argument of DEL must be smaller than the last."),
]
ERR_ID = {n: D + 600 + k for k, (n, _) in enumerate(ERRORS, start=1)}

NUM = "NUM_EXPR"
INTR = ("INT32", None, None)


def paren(*params):
    items = [K("(", att=True)]
    for k, p in enumerate(params):
        if k:
            items.append(K(","))
        items.append(p)
    items.append(K(")", att=True))
    return items


# Calls of the printer card ROM that the handlers make (read in the image 2026-12-05, INFERRED). The handler addresses of the word table are run-time
# addresses: in the image the code of the words from MON to CDUMP lies `$8D` higher (image address = table address + `$8D`).
CARD_CALLS = {
    "MON": "It calls the memory-modify routine of the printer card ROM.",
    "PTEST": "It calls the test routine of the printer card ROM.",
    "P-OFF": "Standard card (id 1): switches the printer off through the card ROM (PMODE0); thermal card: its own routine.",
    "P-ON": "It calls the PMODE1 routine of the printer card ROM.",
    "PLIST": "Switches the printer and TV on through the card ROM, runs LIST, then switches the printer off again (thermal card: its own routine).",
    "CLIST": "Thermal card (the compressed list): it calls the card ROM.",
    "PT-ON": "It calls the PMODE3 routine of the printer card ROM.",
    "PC-ON": "Thermal card only (it looks for card id 2 first): it calls the card ROM.",
    "DUMP": "It calls the memory dump of the parallel card ROM.",
    "CDUMP": "It calls the screen dump routine of the thermal printer ROM directly.",
    "CARD": "Parses the sub-command and hands it to the CARD statement of the expansion box.",
}


def word_note(word):
    w = next(x for x in WORD_TABLE if x[1] == word)
    st = {"CALL": "a `CALL` of the handler of the word", "USR": "a `USR` of the handler of the word"}.get(w[4], "the handler of the word")
    note = ("Number %d in the word list [90002] (LIJST 2). Stored in a program as %s (INFERRED, see the layer notes)." % (w[0], st))
    if word in CARD_CALLS:
        note += " " + CARD_CALLS[word]
    return note


ENTRIES = [
    E("AUTO", "STATEMENT",
      "Automatic line numbering: the computer supplies the line numbers; ESC stops it. Without numbers it starts at 10 in steps of 10; X is the first "
      "line, Y the step.",
      [F(S(K("AUTO")), title="From 10 in steps of 10", actions=[("PROG_AUTO", "FULL", None)], orig="AUTO"),
       F(S(K("AUTO"), P("first", NUM)), title="From a line", actions=[("PROG_AUTO", "FULL", None)], orig="AUTO X",
         par=dict(first=dict(descr="First line number; the step is 10."))),
       F(S(K("AUTO"), P("first", NUM), K(","), P("step", NUM)), title="From a line with a step", actions=[("PROG_AUTO", "FULL", None)],
         orig="AUTO X,Y", par=dict(first=dict(descr="First line number."), step=dict(descr="Step between the lines.")))],
      notes=word_note("AUTO") + " [[CNTL + A]] is the function key of AUTO.", usage="DIRECT",
      examples=[X("Numbering from 6 in steps of 3", "AUTO 6,3", "The computer shows the line numbers 6, 9, 12 and so on.", None, form=3, manual=True, page="p. 1")]),
    E("EDIT", "STATEMENT",
      "Brings line X back for correction: the line is shown with the cursor on its first digit and can be corrected with the joystick and the [[CNTL]] keys; "
      "CR puts the line back in memory.", None, notes="REPLACE"),  # filled below from the core entry
    E("LIST", "STATEMENT", "Lists the program as the COMX LIST does; the listing stops and goes on again with the [[SPACE]] bar.", None, notes="REPLACE"),
    E("POINT", "FUNCTION", "Gives the ASCII code of the character that is on the screen at position x,y.",
      [F(S(K("POINT"), *paren(P("x", NUM, att=True), P("y", NUM))), ret=INTR, actions=[("SCREEN_READ_CHAR", "FULL", None)], orig="POINT (X,Y)",
         par=dict(x=dict(descr="Column.", error="E74"), y=dict(descr="Row.")))],
      notes=word_note("POINT") + " The manual's example prints an A at 0,0 and then the character found there.", usage=None,
      errors=[EE(74, "POINT needs two arguments.")],
      examples=[X("Read the screen", 'CPOS (0,0) : PRINT "A"\nCPOS (0,0)\nPRINT CHR$ (POINT (0,0))', "The A that is at 0,0.", None, manual=True, page="p. 1")]),
    E("QUIT", "STATEMENT", "Leaves F&M BASIC and goes back to the COMX BASIC.", [F(S(K("QUIT")), actions=[("SYS_QUIT_BASIC", "FULL", "Goes back to the COMX BASIC V1.00.")], orig="QUIT")],
      notes=word_note("QUIT") + " [[CNTL + Q]] is the function key of QUIT. CALL (@5000) starts F&M BASIC again.", usage=None),
    E("ALPHA", "STATEMENT",
      "Puts the string array X$ in alphabetical order; the strings of the arrays Y$ and Z$, if given, are moved along with their partners.",
      [F(S(K("ALPHA"), P("key", "STR_VAR")), title="One array", actions=[("STR_SORT", "FULL", None)], orig="ALPHA X$", par=dict(key=dict(descr="Array to sort.", error="E77"))),
       F(S(K("ALPHA"), P("key", "STR_VAR"), K("/"), P("second", "STR_VAR"), O(S(K(","), P("third", "STR_VAR")))),
         title="With one or two arrays that follow", actions=[("STR_SORT", "FULL", "The arrays after the slash are moved along with the sorted one.")], orig="ALPHA X$/Y$,Z$",
         par=dict(key=dict(descr="Array to sort.", error="E77"), second=dict(descr="Array sorted along."), third=dict(descr="Second array sorted along.")))],
      notes=word_note("ALPHA") + " The arrays must have the same number of elements (INFERRED from the example: the error 77 is `wrong use`).",
      usage=None, errors=[EE(77, "Wrong use of the instruction ALPHA.")],
      examples=[X("Sort words with their partners",
                  '10 A$(1)="FIETS" : B$(1)="BEL"\n20 A$(2)="HUIS" : B$(2)="DEUR"\n30 A$(3)="AUTO" : B$(3)="MAAT"\n40 ALPHA A$/B$\n50 FOR X=1 TO 3\n60 PRINT A$(X),B$(X)\n70 NEXT',
                  "A$ comes out in alphabetical order (AUTO, FIETS, HUIS) and each word of B$ stays with its partner (the BEL belongs to the FIETS).",
                  None, form=2, manual=True, page="p. 1")]),
    E("BSAVE", "STATEMENT", "Saves the BASIC program like PSAVE, but only the BASIC part: not F&M BASIC itself.",
      [F(S(K("BSAVE")), actions=[("TAPE_PROG_SAVE", "PARTIAL", "Only the BASIC part is saved.")], orig="BSAVE")],
      notes=word_note("BSAVE") + " [[CNTL + Z]] is the function key of BSAVE.", usage=None),
    E("BLOAD", "STATEMENT", "Loads a program saved with BSAVE, or a program written with the COMX BASIC (upward compatibility).",
      [F(S(K("BLOAD")), actions=[("TAPE_PROG_LOAD", "PARTIAL", "Loads the BASIC part into the memory left by F&M BASIC.")], orig="BLOAD")],
      notes=word_note("BLOAD") + " [[CNTL + X]] is the function key of BLOAD.", usage=None),
    E("DEL", "STATEMENT", "Deletes lines X to Y from the memory; with only X, line X and everything after it.",
      [F(S(K("DEL"), P("first", NUM)), title="From a line to the end", actions=[("PROG_DELETE", "FULL", None)], orig="DEL X",
         par=dict(first=dict(descr="First line of the range.", error="E83"))),
       F(S(K("DEL"), P("first", NUM), K(","), P("last", NUM)), title="A range of lines", actions=[("PROG_DELETE", "FULL", None)], orig="DEL X,Y",
         par=dict(first=dict(descr="First line of the range.", error="E83"), last=dict(descr="Last line of the range.", error="E84")))],
      notes=word_note("DEL"), usage="DIRECT", errors=[EE(83, "One or two arguments belong to DEL."), EE(84, "The first argument is not smaller than the last.")]),
    E("TEXT", "STATEMENT", "Chooses the colour of the text, the same for input and output (X = 1 to 8, see the table *TEXT colours*).",
      [F(S(K("TEXT"), *paren(P("colour", NUM, att=True))), actions=[("SCREEN_COLOR", "FULL", "Colour of the characters, 8 values; the same colour applies to what is typed and to what is printed (manual; handler not traced in the ROM).")], orig="TEXT (X)", par=dict(colour=dict(descr="1 normal ... 8 white.", error="E73")))],
      notes=word_note("TEXT") + " X = 1 is the normal colour: white for input, light blue for output.", usage=None,
      errors=[EE(73, "TEXT needs one argument.")]),
    E("CHAR", "STATEMENT",
      "Chooses the use of capital and small letters (X = 1 normal, 2 small letters under SHIFT, 3 capitals under SHIFT). The computer accepts capitals and small letters "
      "in commands and functions.",
      [F(S(K("CHAR"), *paren(P("mode", NUM, att=True))), actions=[("SCREEN_CASE_MODE", "FULL", None)], orig="CHAR (X)", par=dict(mode=dict(descr="1, 2 or 3.", error="E76")))],
      notes=word_note("CHAR") + " Not the COMX word SHAPE.", usage=None, errors=[EE(76, "CHAR needs one argument.")]),
    E("SET", "STATEMENT", "Sets the DATA pointer to item number X, so that the next READ takes that item.",
      [F(S(K("SET"), *paren(P("item", NUM, att=True))), actions=[("DATA_RESTORE", "PARTIAL", "Moves the pointer to item X instead of the first item.")],
         orig="SET (X)", par=dict(item=dict(descr="Number of the DATA item.")))],
      notes=word_note("SET"), usage=None,
      examples=[X("Pick a random name",
                  '10 X=INT(RND(5)+1)\n20 SET(X)\n30 READ A$\n40 PRINT A$\n50 DATA "MARCEL","FRANK","JOOP","PIET","JAN"',
                  "One of the five names is printed.", None, manual=True, page="p. 1")]),
    E("TYP", "FUNCTION", "Gives the type of the next DATA item: 1 = number, 2 = string, 3 = no more data.",
      [F(S(K("TYP")), ret=INTR, actions=[("DATA_NEXT_TYPE", "FULL", None)], orig="TYP")],
      notes=word_note("TYP") + " The example program TYP.comx shows `X = USR (@5E8D)`.", usage=None,
      examples=[X("Read all the data",
                  '10 X=TYP\n20 IF X=1 READ A : PRINT A\n30 IF X=2 READ A$ : PRINT A$\n40 IF X=3 PRINT "GEEN DATA MEER!" : END\n50 GOTO 10\n60 DATA "STRING",4,"AAP"',
                  "Prints STRING, 4, AAP and then GEEN DATA MEER!.", None, manual=True, page="p. 1")]),
    E("F-OFF", "STATEMENT", "Switches the function keys ([[CNTL]]) off: the normal characters come back on the screen.", [F(S(K("F-OFF")), actions=[("IO_FUNCTION_KEYS_OFF", "FULL", None)], orig="F-OFF")],
      notes=word_note("F-OFF"), usage=None),
    E("F-ON", "STATEMENT", "Switches the function keys ([[CNTL]]) on.", [F(S(K("F-ON")), actions=[("IO_FUNCTION_KEYS_ON", "FULL", None)], orig="F-ON")], notes=word_note("F-ON"), usage=None),
    E("MON", "STATEMENT", "Calls the monitor (for the owners of a printer card with a monitor).", [F(S(K("MON")), actions=[("MEM_EDIT", "FULL", None)], orig="MON")],
      notes=word_note("MON") + " The routine is a prompt that shows an address and lets the user change memory; it is not a monitor with typed commands, so it has no rows of its own: the routine is in the firmware table of the printer card (INFERRED from the ROM, not run).", usage=None),
    E("CARD", "STATEMENT", "Takes the place of POUT of the COMX BASIC; it is the CARD statement of the expansion box (`CARD Sn` selects a slot).",
      [F(S(K("CARD")), actions=[("SYS_CARD_SELECT", "PARTIAL", "Syntax not described in the F&M manual; the expansion box CARD Sn selects a slot.")], orig="CARD", ev="INFERRED")],
      notes=word_note("CARD") + " The syntax and effect are not described (open question): the card statement of the expansion box is `CARD Sn`, `CARD Tm`...", usage=None),
    E("PTEST", "STATEMENT", "Self test of the printer.", [F(S(K("PTEST")), actions=[("HW_PRINTER_TEST", "PARTIAL", "Test of the printer card.")], orig="PTEST")],
      notes=word_note("PTEST"), usage=None),
    E("P-ON", "STATEMENT", "Switches the printer on.", [F(S(K("P-ON")), actions=[("HW_PRINTER_ON", "PARTIAL", "Output to the printer.")], orig="P-ON")],
      notes=word_note("P-ON"), usage=None),
    E("PT-ON", "STATEMENT", "Switches the printer and the TV on.", [F(S(K("PT-ON")), actions=[("HW_PRINTER_ON", "PARTIAL", "Output to the printer and the screen.")], orig="PT-ON")],
      notes=word_note("PT-ON"), usage=None),
    E("P-OFF", "STATEMENT", "Switches the printer off.", [F(S(K("P-OFF")), actions=[("HW_PRINTER_OFF", "PARTIAL", "Output back to the screen only.")], orig="P-OFF")],
      notes=word_note("P-OFF"), usage=None),
    E("PLIST", "STATEMENT", "Makes a list of lines X to Y on the printer.",
      [F(S(K("PLIST"), P("first", NUM), K(","), P("last", NUM)), actions=[("PRINTER_LIST", "PARTIAL", "List on the printer.")], orig="PLIST X,Y",
         par=dict(first=dict(descr="First line of the range."), last=dict(descr="Last line of the range.")))],
      notes=word_note("PLIST"), usage=None),
    E("DUMP", "STATEMENT", "Memory dump of the addresses X to Y.",
      [F(S(K("DUMP"), P("first", NUM), K(","), P("last", NUM)), actions=[("PRINTER_DUMP", "PARTIAL", "Dump on the printer.")], orig="DUMP X,Y",
         par=dict(first=dict(descr="First address.", error="E75"), last=dict(descr="Last address.")))],
      notes=word_note("DUMP"), usage=None, errors=[EE(75, "DUMP needs two arguments.")]),
    E("PC-ON", "STATEMENT", "Thermal printer only: sets the printer to compressed mode.", [F(S(K("PC-ON")), actions=[("HW_PRINTER_MODE", "PARTIAL", "Thermal printer compressed mode.")], orig="PC-ON")],
      notes=word_note("PC-ON"), usage=None),
    E("CLIST", "STATEMENT", "Thermal printer only: compressed list of lines X to Y.",
      [F(S(K("CLIST"), P("first", NUM), K(","), P("last", NUM)), actions=[("PRINTER_LIST", "PARTIAL", "Compressed list on the thermal printer.")], orig="CLIST X,Y",
         par=dict(first=dict(descr="First line of the range."), last=dict(descr="Last line of the range.")))],
      notes=word_note("CLIST"), usage=None),
    E("P-SCR", "STATEMENT", "Thermal printer only: makes a copy of the screen; X gives the number of lines.",
      [F(S(K("P-SCR"), *paren(P("lines", NUM, att=True))), actions=[("PRINTER_COPY_SCREEN", "PARTIAL", "Screen copy on the thermal printer.")], orig="P-SCR (X)",
         par=dict(lines=dict(descr="Number of lines.", error="E81")))],
      notes=word_note("P-SCR"), usage=None, errors=[EE(81, "P-SCR needs one argument."), EE(82, "Not enough memory for P-SCR.")]),
    E("CDUMP", "STATEMENT", "Thermal printer only: compressed memory dump of the addresses X to Y.",
      [F(S(K("CDUMP"), P("first", NUM), K(","), P("last", NUM)), actions=[("PRINTER_DUMP", "PARTIAL", "Compressed dump on the thermal printer.")], orig="CDUMP X,Y",
         par=dict(first=dict(descr="First address."), last=dict(descr="Last address.")))],
      notes=word_note("CDUMP"), usage=None),
    E("J-ON", "STATEMENT", "Switches the joysticks on (F&M JOY-CARD).", [F(S(K("J-ON")), actions=[("HW_JOYSTICK_ENABLE", "FULL", None)], orig="J-ON")], notes=word_note("J-ON") + " [[CNTL + J]] is its function key.", usage=None),
    E("JOY1", "FUNCTION", "Value of joystick 1 (see the table *Joystick values*).", [F(S(K("JOY1")), ret=INTR, actions=[("IO_JOYSTICK", "FULL", "Joystick 1.")], orig="JOY1")],
      notes=word_note("JOY1"), usage=None),
    E("JOY2", "FUNCTION", "Value of joystick 2 (see the table *Joystick values*).", [F(S(K("JOY2")), ret=INTR, actions=[("IO_JOYSTICK", "FULL", "Joystick 2.")], orig="JOY2")],
      notes=word_note("JOY2"), usage=None),
    E("TOS", "STATEMENT",
      "Commands of the TURBO tape system: PSAVE, PLOAD, DSAVE and DLOAD as the COMX words but with the faster tape code, and NEW. They work only if the program TURBO V1.00, V2.00 or "
      "V3.00 is loaded and 'returned'; TOS RESET puts back the normal commands.",
      [F(S(K("TOS"), C(L("PSAVE"), L("PLOAD"), L("DSAVE"), L("DLOAD"), L("NEW"))), orig="TOS PSAVE | PLOAD | DSAVE | DLOAD | NEW",
         actions=[("TAPE_PROG_SAVE", "PARTIAL", "TOS PSAVE writes the program at the TURBO speed."), ("TAPE_PROG_LOAD", "PARTIAL", "TOS PLOAD reads it."), ("TAPE_DATA_SAVE", "PARTIAL", "TOS DSAVE writes the variables at the TURBO speed."), ("TAPE_DATA_LOAD", "PARTIAL", "TOS DLOAD reads them.")])],
      notes=word_note("TOS") + " The words after TOS are matched as text with the sub-words `TOS PSAVE` ... `TOS NEW` (numbers 68-72 in the list; `DOS CAT`, `SAVE`, `LOAD`, `RUN` are 64-67).",
      usage=None, errors=[EE(79, "TOS is not present."), EE(80, "This TOS instruction does not exist.")]),
]

TABLES = [
    ("COMX35_FM_WORD_TABLE", "F&M BASIC word table",
     "The 34 words of the table at `$4BC7` of the program (offset `$3C7` of f&m.basic.bin, 10 bytes per entry: four hex digits of the handler address then the word), read in the image; "
     "the numbers are the entry index, equal to the numbers of the manual's LIJST 2. The four functions POINT, TYP, JOY1 and JOY2 have a byte `$01` after the word (the others have none). Words marked changed are COMX words (or the prompt) for which F&M has its own handler.",
     ("No.", "Word", "Handler", "Kind", "Stored as"),
     [(str(n), w, "$%04X" % a, k, ("CALL (@%04X)" % a if s == "CALL" else "USR (@%04X)" % a if s == "USR" else "-")) for n, w, a, k, s in WORD_TABLE]),
    ("COMX35_FM_SUB_WORDS", "Sub-words DOS and TOS",
     "Strings `DOS CAT`... `TOS NEW` at `$6E7` of the image and numbers 64-72 of the manual's list: the DOS words typed in full and the five TOS commands.",
     ("No.", "Words"),
     [("64", "DOS CAT"), ("65", "DOS SAVE"), ("66", "DOS LOAD"), ("67", "DOS RUN"), ("68", "TOS PSAVE"), ("69", "TOS PLOAD"), ("70", "TOS DSAVE"),
      ("71", "TOS DLOAD"), ("72", "TOS NEW")]),
    ("COMX35_FM_TEXT_COLOURS", "TEXT colours", "Manual 5 (page 2), TEXT (X): X = 1 normal, input white and output light blue; the same colour for input and output otherwise.",
     ("X", "Colour"),
     [("1", "normal (input white, output light blue)"), ("2", "green"), ("3", "blue"), ("4", "light blue"), ("5", "red"), ("6", "yellow"), ("7", "pink"), ("8", "white")]),
    ("COMX35_FM_CHAR_MODES", "CHAR modes", "Manual 5, CHAR (X): shaped capital and small letters.",
     ("X", "Function"),
     [("1", "normal"), ("2", "small letters under SHIFT"), ("3", "capitals under SHIFT")]),
    ("COMX35_FM_JOYSTICK", "Joystick values (JOY1, JOY2)", "Manual 9: the value is the direction code plus 16 if the fire button is pressed (up-left 5, up 1, up-right 9, left 4, right 8, down-left 6, down 2, down-right 10; example: right and fire = 8 + 16 = 24 is not given; the manual's example is up and fire: 1 + 16 = 17).",
     ("Direction", "Value", "With fire"),
     [("up", "1", "17"), ("down", "2", "18"), ("left", "4", "20"), ("right", "8", "24"), ("up and left", "5", "21"), ("up and right", "9", "25"),
      ("down and left", "6", "22"), ("down and right", "10", "26"), ("none", "0", "16")]),
    ("COMX35_FM_CTRL_KEYS", "CNTL keys of the editor", "Manual 3: in the editor these [[CNTL]] keys do something; the other [[CNTL + A]] to [[CNTL + Z]] are function keys (next table). The F&M manual calls the key [[CTRL]]; it is the [[CNTL]] key of the COMX-35 keyboard.",
     ("Key", "Function"),
     [("CNTL-C", "ignore the line where the cursor is"), ("CNTL-D", "delete the character under the cursor"), ("CNTL-I", "insert (a place is made under the cursor)"),
      ("CNTL-R", "repeat the last command, without a line number"), ("CNTL-T", "clear the screen and put the cursor at the top left"),
      ("CNTL-W", "wipe the line from the cursor on")]),
    ("COMX35_FM_FUNCTION_KEYS", "Function keys (LIJST 1)",
     "Manual 4, LIJST 1: each [[CNTL]] key types its word; the word is kept in a RAM table that is changed with POKE (`POKE (@44A1,n)` for [[CNTL + A]] and so on, one address per letter from `$44A1` to `$44BA`). "
     "[[CNTL + C]], [[CNTL + D]], [[CNTL + I]], [[CNTL + R]], [[CNTL + T]] and [[CNTL + W]] are editor keys (previous table). The addresses are those printed in the manual.",
     ("Key", "Word", "Address"),
     [("CNTL-A", "AUTO", "$44A1"), ("CNTL-B", "RENUMBER", "$44A2"), ("CNTL-E", "EDIT", "$44A5"), ("CNTL-F", "FORMAT", "$44A6"), ("CNTL-G", "GOTO", "$44A7"),
      ("CNTL-H", "INPUT", "$44A8"), ("CNTL-J", "J-ON", "$44AA"), ("CNTL-K", "KEY", "$44AB"), ("CNTL-L", "LIST", "$44AC"), ("CNTL-M", "MUSIC", "$44AD"),
      ("CNTL-N", "NOISE", "$44AE"), ("CNTL-O", "CPOS", "$44AF"), ("CNTL-P", "PRINT", "$44B0"), ("CNTL-Q", "QUIT", "$44B1"), ("CNTL-S", "SCREEN", "$44B3"),
      ("CNTL-U", "RUN", "$44B5"), ("CNTL-V", "VOLUME", "$44B6"), ("CNTL-X", "BLOAD", "$44B8"), ("CNTL-Y", "COLOR", "$44B9"), ("CNTL-Z", "BSAVE", "$44BA")]),
]
POINTERS = [  # name, address (fixed), points_to
    ("START", 0x5000, "Entry of F&M BASIC: `CALL (@5000)` starts it, after loading and after RT and the [[SPACE]] bar."),
    ("IMAGE_START", 0x4800, "Start of the 8 KB image of the program in RAM (`$4800-$67FF`; INFERRED from the position of the banner in the image)."),
    ("WORD_TABLE", 0x4BC7, "Table of the 34 words: four hex digits (handler address) and the word, 10 bytes each."),
    ("FUNCTION_KEYS", 0x44A1, "Table of the words of the function keys, one byte per key [[CNTL + A]] (`$44A1`) to [[CNTL + Z]] (`$44BA`)."),
]
OPEN_QUESTIONS = [
    ("How exactly are the new words stored? The three example tape files show `CALL (@6265)`, `CALL (@5E01)` and `USR (@5E8D)`, so the numbers 1-34 of the manual's list seem to be only an index of the word table, not tokens. The word table marks POINT, TYP, JOY1 and JOY2 with a byte `$01` after the word (the functions: they use USR); only TYP is confirmed by an example file. Does the listing show the word again, and what are the other bytes after the words (`$00 $01` after TYP)?", 0, None),
    ("The word table also has READY, LIST, DEFUS, COLOR and EDIT with handlers of their own: what do the handlers of DEFUS and COLOR change? Only LIST (stops with the [[SPACE]] bar) and EDIT are described in the manual.", 0, None),
    ("CARD replaces POUT in the list of the manual but is not described. Is it the card statement of the expansion box (CARD Sn, T, P, B...), and what happened to POUT and TOUT of the COMX BASIC (not in the manual's list)?", 1,
     "The handler of CARD (`$5D5F`) parses its argument and calls the box handler `$E817`, so it is the statement of the expansion box. What happened to POUT and TOUT is not known."),
    ("Syntax of JOY1, JOY2 and TYP in a program: the manual gives no argument for them; the example file of TYP stores `USR (@5E8D)` without argument.", 0, None),
    ("Error numbers 79 and 80 are TOS errors here; the printer card manual also uses error 80 (printer not ready). Which program wins when both are present?", 0, None),
    ("The program's author: the image holds the name `S.T.J. DE BRUY...` (cut by padding in the image) near the copyright text: verify the full name on the original.", 0, None),
    ("Does TEXT (X) really set the colour of the characters, for input and output together? The form is linked to SCREEN_COLOR (FULL) on the strength of the manual only; If it does something else, the action must change.", 0,
     "Partly traced (2026-12-05, INFERRED): the handler addresses of the word table are run-time addresses, `$8D` below the image address, so the handler is at `$64E9` in the image: a `LBR $623D` (`$62CA` in the image), inside the code of COLOR. "
     "There the value of `$41C0` with bit 4 set is sent to the video chip (`OUT 3`) around a call of `$591C`, as the colour set-up of the BASIC does at `$0C9E`. So TEXT works on the colour register like COLOR, which supports the action; the effect on input and output together was not checked."),
    ("Which machine and ROM does V2.00 need? The manual says COMX-35 with the BASIC V1.00 (the words keep the same numbers); not checked on versions 1.01-1.04.", 0, None),
]


def generate():
    # REPLACE entries: copy forms of the core entry
    reps = {}
    for e in ENTRIES:
        if e["notes"] == "REPLACE":
            core = next(x for x in c.ENTRIES if x["name"] == e["name"])
            e["forms"] = copy.deepcopy(core["forms"])
            e["_core"] = core["name"]
            e["notes"] = None
            e["errors"] = []
            e["examples"] = []
    out = ["-- " + "=" * 69, "--  BASIC 2 BASIC - F&M BASIC V2.00 for the COMX-35",
           "--  GENERATED FILE from data/comx35_fm.py: edit that file and regenerate.", "-- " + "=" * 69, "",
           "PRAGMA foreign_keys = ON;", "BEGIN;", ""]
    w = out.append
    for s in SOURCES:
        w(row("source", dict(zip(("id", "title", "author", "publisher", "year", "kind", "url", "notes"), s))))
    w(row("layer", LAYER))
    w(row("dialect", DIALECT))
    w(row("dialect_layer", dict(dialect_id=DIALECT_FM, layer_id=c.L_CORE, position=1)))
    w(row("dialect_layer", dict(dialect_id=DIALECT_FM, layer_id=L_FM, position=2)))
    w(row("machine_dialect", dict(machine_id=c.COMX35, dialect_id=DIALECT_FM, medium="TAPE", is_default=0,
                                  notes="Loaded from tape or EPROM, started with CALL (@5000).")))
    for n, word, addr, kind, st in NEW_WORDS:
        w(row("keyword", dict(id=KW[word], layer_id=L_FM, text=word, operation="ADD", redefines_id=None,
                              notes=word_note(word))))
        w(row("token", dict(id=KW[word], keyword_id=KW[word], machine_id=None, hex_value="%02X" % n, context=None,
                            notes="Number %d of the word list; the program stores the word as a call to its handler (see the layer notes)." % n)))
    for num, text in ERRORS:
        w(row("error", dict(id=ERR_ID[num], layer_id=L_FM, code="E%d" % num, number=num, message="ERR CODE %d" % num, operation="ADD",
                            redefines_id=None, description=text)))
    counter = dict(entry=D + 1000, form=D + 2000, par=D + 3000, node=(D + 100000) * 10)
    core_ids = {x["name"]: c.ID + 1001 + k for k, x in enumerate(c.ENTRIES)}

    def kwid(t):
        return KW[t] if t in KW else c.KEYWORD_ID[t]

    def node(n, form_id, parent, position, par_ids):
        counter["node"] += 1
        nid = counter["node"]
        kind = n["kind"]
        r = dict(id=nid, form_id=form_id, parent_id=parent, position=position, kind=kind,
                 attached=1 if n.get("att") else 0, meaning=n.get("meaning"))
        if kind == "LITERAL":
            r["text"] = n["text"]
        elif kind == "KEYWORD":
            r["keyword_id"] = kwid(n["text"])
            r["token_id"] = kwid(n["text"])
        elif kind == "PARAMETER":
            r["parameter_id"] = par_ids[n["name"]]
            r["parameter_kind_id"] = c.PARAMETER_KIND_ID[n["pkind"]]
        elif kind == "REPEAT":
            r.update(separator=n["separator"], min_occ=n["min_occ"], max_occ=n["max_occ"])
        w(row("syntax_node", r))
        for k, ch in enumerate(n["children"], start=1):
            node(ch, form_id, nid, k, par_ids)

    def names(n, acc):
        if n["kind"] == "PARAMETER" and n["name"] not in acc:
            acc.append(n["name"])
        for ch in n["children"]:
            names(ch, acc)
        return acc

    for e in ENTRIES:
        counter["entry"] += 1
        eid = counter["entry"]
        rep = e.get("_core")
        cat = c.CATEGORY[e["cat"]]
        if rep:
            idx = next(x[0] for x in WORD_TABLE if x[1] == e["name"])
            note = ("Number %d in the word list [90002]; the program has its own handler for this COMX word. " % idx)
            if e["name"] == "LIST":
                diffn = "The listing stops and goes on again with the [[SPACE]] bar."
            else:
                diffn = ("Shows line X with the cursor on its first digit and corrects it with the joystick and the [[CNTL]] keys of the screen editor; CR puts the line back "
                         "in memory (the COMX EDIT opens the line for character editing).")
            w(row("entry", dict(id=eid, layer_id=L_FM, name=e["name"], category_id=cat, operation="REPLACE", redefines_id=core_ids[e["name"]],
                                description=e["descr"], difference_notes=diffn, notes=note, usage_mode="DIRECT", implemented=1)))
        else:
            w(row("entry", dict(id=eid, layer_id=L_FM, name=e["name"], category_id=cat, operation="ADD", redefines_id=None,
                                description=e["descr"], difference_notes=None, notes=e["notes"], usage_mode=e["usage"] or "BOTH", implemented=1)))
        w(row("entry_source", dict(entry_id=eid, source_id=SRC_MAN, page="p. 1-4")))
        if not rep:
            w(row("entry_source", dict(entry_id=eid, source_id=SRC_ROM, page="word table $4BC7")))
        form_ids = {}
        for k, f in enumerate(e["forms"], start=1):
            counter["form"] += 1
            fid = counter["form"]
            form_ids[k] = fid
            ret = f["ret"]
            w(row("syntax_form", dict(id=fid, entry_id=eid, position=k, title=f["title"], description=f["descr"], original_syntax=f["orig"],
                                      source_id=SRC_MAN, page=f["page"] or "p. 1-4", return_type_id=c.DATA_TYPE_ID[ret[0]] if ret else None,
                                      return_min=ret[1] if ret else None, return_max=ret[2] if ret else None, precedence=None,
                                      associativity=None, operator_class_id=None, evidence=f["ev"])))
            par_ids = {}
            for name in names(f["tree"], []):
                d = f["par"].get(name, {})
                counter["par"] += 1
                par_ids[name] = counter["par"]
                w(row("parameter", dict(id=counter["par"], form_id=fid, name=name, conversion="NONE",
                                        error_code=d.get("error"), missing_line=d.get("missing_line"), description=d.get("descr"),
                                        evidence="MANUAL")))
            node(f["tree"], fid, None, 1, par_ids)
            for code, coverage, note in f["actions"]:
                w("INSERT INTO form_action (form_id, action_id, coverage, notes) SELECT %d, id, %s, %s FROM action WHERE code = %s;"
                  % (fid, q(coverage), q(note), q(code)))
        pos = 0
        for er in e["errors"]:
            pos += 1
            w(row("entry_error", dict(entry_id=eid, form_id=form_ids[1], parameter_id=None, error_code=er["code"], operation="ADD",
                                      cause=er["cause"], verified=0, position=pos)))
        for pos, ex in enumerate(e["examples"], start=1):
            w(row("example", dict(entry_id=eid, form_id=form_ids[ex["form"] or 1], machine_id=None, position=pos, title=ex["title"],
                                  description=ex["description"] or ex["title"].rstrip(".") + ".", code=ex["code"], expected_result=ex["expected"], verified=0,
                                  source_id=SRC_MAN, page=ex["page"])))
    for k, (text, res, nt) in enumerate(OPEN_QUESTIONS, start=1):
        w(row("open_question", dict(layer_id=L_FM, machine_id=None, position=k, question=text, resolved=res, notes=nt)))
    for nm, addr, nt in POINTERS:
        w(row("memory_pointer", dict(layer_id=L_FM, area="OTHER", name=nm, kind="OTHER", address=None, size=None, byte_order=None,
                                     fixed_value=addr, points_to=nt, variable_kind_id=None, notes=None, evidence="INFERRED" if nm == "IMAGE_START" else "MANUAL",
                                     operation="ADD", redefines_id=None)))
    for k, (code, title, descr, cols, rows_) in enumerate(TABLES, start=1):
        tid = D + 5000 + k
        w(row("custom_table", dict(id=tid, code=code, title=title, description=descr, layer_id=L_FM, machine_id=None, position=k)))
        for cpos, h in enumerate(cols, start=1):
            w(row("custom_column", dict(table_id=tid, position=cpos, header=h)))
        for rpos, cells in enumerate(rows_, start=1):
            rid = tid * 100 + rpos
            w(row("custom_row", dict(id=rid, table_id=tid, position=rpos)))
            for cpos, v in enumerate(cells, start=1):
                w(row("custom_cell", dict(row_id=rid, column_position=cpos, value=v)))
    ts = [("ERRORS", "COMPLETE", "Errors 73-84 of the manual."), ("FIRMWARE_COMMANDS", "PARTIAL", "MON calls the memory examine and change routine of the printer card (action MEM_EDIT), which is listed in the firmware table of that card; it is not a monitor.")]
    for code, status, note in ts:
        w("INSERT INTO table_status (table_kind_id, layer_id, status, notes) SELECT id, %d, %s, %s FROM table_kind WHERE code = %s;"
          % (L_FM, q(status), q(note), q(code)))
    w("COMMIT;")
    return "\n".join(out) + "\n"


if __name__ == "__main__":
    path = os.path.join(HERE, "comx35_fm.sql")
    text = generate()
    tmp = path + ".tmp"
    with open(tmp, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    os.replace(tmp, path)
    print("written", path)
