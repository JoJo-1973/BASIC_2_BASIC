"""BASIC 2 BASIC - firmware sheets of two COMX-35 expansion cards: the thermal printer card and the Superboard.

Generates data/comx35_firmware.sql:   python data/comx35_firmware.py
Needs data/comx35.sql and data/comx35_expbox.sql (the source id of the Expansion Box Manual) loaded first: build_database.py reads
data/*.sql in name order, so comx35_firmware.sql comes after comx35_expbox.sql.

ID block: the COMX-35 block, sub-block 530000+ (firmware sheets of the cards; no layer: the rows belong to the machine).
Both firmware are attached to the machine COMX35 for now; when the schema has hardware modules (proposal to the chat
Organizzazione, 2026-12-05) they will point to the module of their card.

Thermal printer card: the ROM image thermal.bin (4 KB, read with the 1802 disassembler; nothing was run) and the Expansion Box
Manual (the CARD T functions). The card is driven by calls to the entry points of its ROM; it has no command line, so the
"commands" of the sheet are the entry points.
Superboard: the manual Superboard_V1_2_Manual.pdf (FW build 200). The USB commands are BASIC statements (token $F816 in the
Superboard ROM) and will be entries of a Superboard layer, not commands of this sheet; here: description, memory map, screen
editor keys, the settings kept in NVRAM and the buffers.
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import comx35 as c
from comx35 import q, row

D = c.ID + 30000
FW_THERMAL, FW_SB = D + 1, D + 2
SRC_THERMAL, SRC_SB = D + 101, D + 102
SRC_BOX_MANUAL = c.ID + 70002           # COMX Expansion Box Manual (comx35_expbox.py)
INTEGER = c.TYPE_CLASS["INTEGER"]

SOURCES = [
    (SRC_THERMAL, "COMX-35 thermal printer interface card firmware thermal.bin", "COMX World Operations", "Emma 02 project (data/Comx)", None,
     "OTHER", None,
     "4,096 bytes, md5 a1261cbab733664dd18d8aa46be610bb, ROM of the card: the second byte is the card id (2), the image is read at $C000-$CFFF "
     "(the entry points and the jumps fit that base). Banner `001 THERMAL PRINTER INTERFACE` at $C010. Disassembled, not run."),
    (SRC_SB, "COMX-35 Superboard V1.2 manual (FW build 200, PC software build 91)", "Ed Keefe, Marcel van Tongeren", "self-published", 2016,
     "MANUAL", None,
     "99 pages in English (local copy data/sources/comx35/Superboard_V1_2_Manual.pdf, read as text): PC software, the USB commands, "
     "screen editor, other features, bug fixes, memory maps (appendices A and B), headers, error messages (appendix D), command table (appendix E)."),
]

FIRMWARE = [
    dict(id=FW_THERMAL, machine=c.COMX35, code="COMX35_THERMAL_PRINTER_CARD", name="Thermal printer interface card firmware",
         kind="CARD_ROM", rom_range="$C000-$CFFF", parse_mode=None, error_effect=None, prompt=None, input_buffer_size=None,
         overflow_effect=None,
         description="ROM of the thermal printer interface card (card id 2): 4 KB that appear at `$C000-$CFFF` when the slot of the card is "
                     "selected in the expansion box. It has **no command line**: the card is driven by calls to the entry points of its ROM, "
                     "from BASIC with `CARD Tm` (the expansion box ROM) or `CALL (@C0x0)`. It switches the printer on and off, prints text "
                     "with or without the TV display, switches the keyboard input off, dumps memory, makes a screen image (graphic dump) "
                     "and has a self test; three small programs (memory dump, copy and modify) have their own prompts.",
         notes="**Entry points** (ROM table at `$C040-$C10F`, 16 bytes each from `$C040`: `LBR addr`, `$01`, the name in ASCII, then `$FF`): `$C040` "
               "PSEL, `$C050` PMODE0, `$C060` PMODE1, `$C080` PMODE2, `$C0A0` PMODE3, `$C0C0` PMODE4, `$C0D0` PMODE5, `$C0E0` PMODE6, "
               "`$C0F0` PMODE7; the gaps are `$FF`. Behind them a table of 3-byte jumps at `$C100`: `$C100` (-> `$C1D7`) and `$C103` (-> `$C2BB`) have no "
               "text in the ROM, `$C106` (-> `$C12E`), `$C109` (-> `$C184`, the routine of PMODE4), `$C10C` (-> `$C99B`) and `$C10F` (-> `$CA32`). "
               "The ROM prints its own list of the entries (`$CB05`): C050 printer off (LF), C060 text (SP), C080 text (TV,SP), C0A0 keyboard off, "
               "C0C0 memory dump, C0D0 text (no SP), C0E0 self test, C0F0 graphic dump, C106 printer off (no LF), C10C memory move, C10F memory modify.\n\n"
               "**Messages in the ROM**: `OUTPUT TO SCREEN(S) OR PRINTER(P) :`, `PRINTER NOT READY`, `ENERGIZING TIME > 1.6 MS.` followed "
               "by `AFFECT PRINTER OPERATION` (a warning about the energizing time of the thermal head), `WRONG SELECT CODE`, "
               "`STARTING ADDR = OR > ENDING ADDR`; in the programs `SOURCE=`, `DEST=`, `COPY(Y/N) ?`, `FAIL AT`, `WR=`, `RD=`, `MEM ADDR:`, "
               "`CHANGE FAIL: M=`; in the self test a sheet with `SERIAL NO.`, `DATE`, `TESTED BY`, `(ROM)=` and `(COUNTER)`; "
               "a 5x7 dot font at `$CC00`.\n\n"
               "**PSEL** (`$C2EE`) compares the select code of `CALL (@C040,n)` with 0, 1, 3, 5, 8, 9 and 11 and jumps to `$C112`, `$C14D`, `$C163`, "
               "`$C13D`, `$C158`, `$CDE1` and `$CB05` (the list above); any other code goes to `WRONG SELECT CODE`. (INFERRED from the listing; not run.) "
               "PMODE4 and PMODE7 have no select code there.\n\n"
               "The functions of the expansion box statement are in the table *CARD T and CARD P functions* of the expansion box layer "
               "(T0 `$C040` ... T8 `$C0F0`); they agree with the ROM list. Nothing was run on a real card."),
    dict(id=FW_SB, machine=c.COMX35, code="COMX35_SUPERBOARD_FW", name="Superboard firmware (USB card, FW build 200)",
         kind="CARD_ROM",
         rom_range="$0000-$3FFF (SB BASIC ROM), $C000-$DFFF (banks 0-7), $E000-$E7FF, $E800-$EFFF, $F800-$FFFF",
         parse_mode=None, error_effect="Every error is shown as text instead of `ERR CODE n` (BASIC, DOS, F&M BASIC, printer and USB codes; appendix D).",
         prompt=None, input_buffer_size=None, overflow_effect=None,
         state_description="The Superboard keeps its settings in the NVRAM of the card, so they survive a power-off: the clock display, the boot message, the character set (`USB CHAR`), the 80-column start-up (`USB GO80`), the logo tune, the editor (line or screen), the format of time and date, the online status, the printer settings, the flash of the screen and the volume are set with the `USB` statements (and `VOLUME`) and read again at start-up. Two text buffers belong to the screen editor: the repeat buffer of [[CNTL-R]] (the last eight lines, at `$4000-$405F`) and the copy buffer filled by [[CNTL-X]] and pasted by [[CNTL-V]] (96 characters); both need a RAM chip on the card and start empty.",
         description="Firmware of the Superboard, a card for the expansion box (slot 4) that adds a USB link to a PC, a real-time clock with "
                     "NVRAM, 8 ROM banks and 7 RAM banks of 8 KB, and replaces the BASIC ROM by the **SB BASIC ROM**: the COMX BASIC with its bugs "
                     "fixed, the `USB` statement in place of `TOUT`, expressions allowed wherever a number was, error messages in text, the F&M screen "
                     "editor (switched with `USB SCREEN` and `USB LINE`), a joystick-to-keyboard map, and the firmware of the expansion box "
                     "(`CARD` instead of `POUT`). The USB commands (PC disk access, RAM banks, clock, NVRAM, internet, turbo tape, printer, "
                     "F&M monitor, games, graphics...) are statements of the BASIC: see the layer of the Superboard.",
         notes="**Memory map** (appendix A of the manual): `$0000-$3FFF` SB BASIC ROM; `$C000-$DFFF` slots 1-3 for three expansion cards, the Superboard "
               "in slot 4 with ROM banks 0-7 (USB firmware) and RAM banks 8-14 (7 x 8 KB; bank 15 is reserved for the firmware); `$E000-$E7FF` SB firmware "
               "(replaces the part of the COMX BASIC ROM that the expansion ROM replaced); `$E800-$EFFF` expansion box ROM; `$F000-$F3FF` NVRAM and real-time "
               "clock; `$F400-$F7FF` character memory; `$F800-$FFFF` page memory when written, SB firmware when read. Bank and slot are chosen with `OUT 1` "
               "(bit 0: 0 ROM bank, 1 RAM bank; bits 5-7: bank number).\n\n"
               "**EPROM content**: EPROM 1 (banks 0-3): main command handling, error handling, NVLIST and VER, help, printer commands, MEMDUMP, DOS and "
               "tape commands; EPROM 2 (banks 4-7): MON and SYSDISP, TENNIS, DMON, WORM, JOY, Q, MOVE, TV, graphics and the other small commands. "
               "The system ROM image has the SB firmware at `$4000-$47FF` and `$7800-$7FFF`.\n\n"
               "**Start-up**: `W` held at start-up gives a warm start (BASIC is not reset); `C` shows the copyright screen; with an 80-column card the machine can "
               "start directly in 80 columns (slots 1-3 are searched); the boot screen has longer texts and a logo tune; `DOS NEW` is called at start-up if "
               "DOS was booted before the reset; the keyboard is cleared after every ESC.\n\n"
               "**PC link**: FTDI USB serial port, 57600 or 115200 baud (jumper on the card; default 57600), PC program 'COMX USB Interface'.\n\n"
               "**Cards**: `CARD Sx`, `CARD Bx`, `CARD Fx` find and select cards (card types 1 standard printer, 2 thermal printer, 3 disk, 4 80-column, "
               "5 EPROM programmer, 6 network, 33 USB firmware: always slot 4). Not tested here: nothing of the Superboard was run."),
]

# firmware, position, name, syntax, description, evidence, source, page, action, coverage, action note, tree (list of literals, attached flags)
THERMAL_COMMANDS = [
    ("Select code (PSEL)", "CALL (@C040,n)",
     "Entry that chooses a function from a select code n: 0, 1, 3, 5, 8, 9 and 11 run `$C112`, `$C14D`, `$C163`, `$C13D`, `$C158`, `$CDE1` and `$CB05` (the "
     "list of the entries); another code gives `WRONG SELECT CODE`.",
     "INFERRED", SRC_THERMAL, None, None, None, None, ["CALL", "(@C040,", ("PARAM", "code"), ")"]),
    ("Printer off with line feed (PMODE0)", "CALL (@C050)",
     "Switches the printer off; the ROM list says `PRINTER OFF (LF)`, the box manual says with 8 line feeds. `CARD T1` of the expansion box.",
     "MANUAL", SRC_BOX_MANUAL, "p. 4", "IO_PRINTER", "PARTIAL", "Output goes back to the screen only.", ["CALL", "(@C050)"]),
    ("Text mode (PMODE1)", "CALL (@C060)",
     "Enters the text mode of the thermal printer (ROM list: `TEXT (SP)`). `CARD T2`.",
     "MANUAL", SRC_BOX_MANUAL, "p. 4", "IO_PRINTER", "PARTIAL", "Output to the thermal printer.", ["CALL", "(@C060)"]),
    ("Text mode with TV display (PMODE2)", "CALL (@C080)",
     "Switches the printer on and keeps the TV display (ROM list: `TEXT (TV,SP)`). `CARD T3`.",
     "MANUAL", SRC_BOX_MANUAL, "p. 4", "IO_PRINTER", "PARTIAL", "Output to the thermal printer and the screen.", ["CALL", "(@C080)"]),
    ("Keyboard input off (PMODE3)", "CALL (@C0A0)",
     "Stops what is typed from reaching the printer (ROM list: `KEYBOARD OFF`). `CARD T4`.",
     "MANUAL", SRC_BOX_MANUAL, "p. 4", None, None, None, ["CALL", "(@C0A0)"]),
    ("Memory dump (PMODE4)", "CALL (@C0C0)",
     "Dumps memory on the printer in hexadecimal and ASCII; asks for the output (`OUTPUT TO SCREEN(S) OR PRINTER(P) :`) and the addresses "
     "(`STARTING ADDR = OR > ENDING ADDR` is the error). `CARD T5`; `CALL (@C109)` runs the same routine.",
     "MANUAL", SRC_BOX_MANUAL, "p. 4", "IO_PRINTER", "PARTIAL", "Dump of memory on the printer.", ["CALL", "(@C0C0)"]),
    ("Text without line space (PMODE5)", "CALL (@C0D0)",
     "Text mode without the space between the lines (ROM list: `TEXT (NO SP)`). `CARD T6`.",
     "MANUAL", SRC_BOX_MANUAL, "p. 4", "IO_PRINTER", "PARTIAL", "Output to the thermal printer, lines without space.", ["CALL", "(@C0D0)"]),
    ("Self test (PMODE6)", "CALL (@C0E0)",
     "Runs the self test of the card and the printer (prints a sheet with serial number, date, tester, ROM check and counter). `CARD T7`.",
     "MANUAL", SRC_BOX_MANUAL, "p. 4", None, None, None, ["CALL", "(@C0E0)"]),
    ("Graphic dump of the screen (PMODE7)", "CALL (@C0F0)",
     "Prints an image of the screen (ROM list: `GRAPHIC DUMP`). `CARD T8`.",
     "MANUAL", SRC_BOX_MANUAL, "p. 4", "IO_PRINTER", "PARTIAL", "Screen image on the thermal printer.", ["CALL", "(@C0F0)"]),
    ("Printer off without line feed", "CALL (@C106)",
     "Switches the printer off without the line feed (ROM list: `PRINTER OFF (NO LF)`); only in the ROM list, not in the manual.",
     "INFERRED", SRC_THERMAL, None, "IO_PRINTER", "PARTIAL", "Output back to the screen only.", ["CALL", "(@C106)"]),
    ("Memory move", "CALL (@C10C)",
     "Copies a block of memory: asks `SOURCE=` and `DEST=` and `COPY(Y/N) ?`; the strings `FAIL AT`, `WR=` and `RD=` suggest that the copy is "
     "checked (not traced). Only in the ROM list.",
     "INFERRED", SRC_THERMAL, None, "MEM_MOVE", "PARTIAL", "With a prompt and apparently a check of the copy.", ["CALL", "(@C10C)"]),
    ("Memory modify", "CALL (@C10F)",
     "Changes memory: asks `MEM ADDR:`; `CHANGE FAIL: M=` suggests that the changed byte is read back (not traced). Only in the ROM list.",
     "INFERRED", SRC_THERMAL, None, "MEM_POKE", "PARTIAL", "Interactive, with a check of the byte.", ["CALL", "(@C10F)"]),
    ("Unnamed entry at $C100", "CALL (@C100)",
     "Jump in the table at `$C100` (target `$C1D7`); the ROM has no text for it and it is not in the list of the entries. Not traced.",
     "INFERRED", SRC_THERMAL, None, None, None, None, ["CALL", "(@C100)"]),
    ("Unnamed entry at $C103", "CALL (@C103)",
     "Jump in the table at `$C100` (target `$C2BB`); the ROM has no text for it and it is not in the list of the entries. Not traced.",
     "INFERRED", SRC_THERMAL, None, None, None, None, ["CALL", "(@C103)"]),
    ("List of the entries (PSEL 11)", "CALL (@C040,11)",
     "Routine at `$CB05` that prints the list of the entries of the ROM (the text `$CB09`...); reached only through PSEL with the select code 11.",
     "INFERRED", SRC_THERMAL, None, None, None, None, ["CALL", "(@C040,11)"]),
]

# keys of the screen editor (manual p. 52): code as the keyboard sends it, effect. CNTL-R and CNTL-S are the keyboard codes $8C and $87
# (manual A.2, "read from the keyboard"), not letter - 64; CNTL-I is 9 by the CNTL rule (not in A.2; INFERRED).
SB_KEYS = [
    (4, "Delete the character at the cursor and shift the rest of the line left."),
    (5, "Move the cursor to the end of the current line."),
    (9, "Insert a space at the cursor and shift the rest of the line right."),
    (140, "Repeat the last line; eight lines are kept in a buffer if a RAM chip is installed on the Superboard."),
    (135, "Clear the screen and put the character size back to normal."),
    (22, "Paste the content of the copy buffer at the cursor."),
    (23, "Wipe the current line from the cursor."),
    (24, "Copy the line of the cursor to the copy buffer (96 characters); on a longer line the cursor goes after the characters copied; "
          "without a RAM chip the buffer of [[CNTL-R]] is used."),
    (32, "Pause the listing during `LIST` until the next press of the [[SPACE]] bar."),
    (136, "Moves the cursor up (the manual says only 'joystick: move cursor'; the codes are those of the joystick keys)."),
    (137, "Moves the cursor right."),
    (138, "Moves the cursor down."),
    (139, "Moves the cursor left."),
]

# code, name, description, lifetime, initial value
SB_STATES = [
    ("CLOCK_DISPLAY", "Clock display", "Clock display on or off; kept in NVRAM and started at power-up.", "PERSISTENT", "not stated"),
    ("BOOT_MESSAGE", "Boot message", "Boot message (with W for warm start) on or off; kept in NVRAM (`USB BOOTMSG`).", "PERSISTENT", "not stated"),
    ("CHARACTER_SET", "Selected character set", "Set chosen with `USB CHAR`; kept in NVRAM.", "PERSISTENT",
     "`USB CHAR (0)`, the normal COMX character set (stated as the default of the PC program's case conversion)"),
    ("EIGHTY_COLUMN_START", "80-column auto start-up", "Start directly in 80 columns when an 80-column card is found; kept in NVRAM (`USB GO80`).", "PERSISTENT", "not stated"),
    ("LOGO_TUNE", "Logo tune", "Tune played with the logo screen; kept in NVRAM (`USB LOGOTUNE`).", "PERSISTENT", "not stated"),
    ("EDITOR_MODE", "Line editor or screen editor", "Which editor is active: the COMX line editor (`USB LINE`) or the F&M screen editor (`USB SCREEN`); "
     "kept in NVRAM. The firmware byte `$42A8` is 0 for the line editor, 1 for the screen editor and 2 while `USB BROWSER` runs.", "PERSISTENT", "not stated"),
    ("TIME_DATE_FORMAT", "Time and date format", "Format of the time and the date; kept in NVRAM.", "PERSISTENT", "not stated"),
    ("VOLUME", "Volume", "Volume set with `VOLUME`; kept in NVRAM.", "PERSISTENT", "not stated"),
    ("PRINTER_SETTINGS", "Printer settings", "Settings of the printer commands (PCNTL, PTV, PKB, PSET); kept in NVRAM.", "PERSISTENT", "not stated"),
    ("ONLINE_STATUS", "Online status", "Online features on or off (`USB ONLINE`); kept in NVRAM.", "PERSISTENT", "not stated"),
    ("SCREEN_FLASH", "Screen flash", "Flash of the screen with SHAPE, COLOR and `USB CHAR`; kept in NVRAM (`USB FLASH`).", "PERSISTENT", "not stated"),
    ("COPY_BUFFER", "Copy buffer", "96 characters, filled by [[CNTL-X]] and pasted by [[CNTL-V]]; if no RAM chip is installed the [[CNTL-R]] buffer is used.", "PERSISTENT", "empty (INFERRED)"),
    ("REPEAT_BUFFER", "Repeat buffer", "The last eight lines for [[CNTL-R]], kept at `$4000-$405F` (copied to the command line buffer at `$4200`); needs a RAM chip on the Superboard.",
     "PERSISTENT", "empty (INFERRED)"),
]


def generate():
    out = ["-- " + "=" * 69, "--  BASIC 2 BASIC - firmware sheets of the thermal printer card and the Superboard (COMX-35)",
           "--  GENERATED FILE from data/comx35_firmware.py: edit that file and regenerate.", "-- " + "=" * 69, "",
           "PRAGMA foreign_keys = ON;", "BEGIN;", ""]
    w = out.append
    for s in SOURCES:
        w(row("source", dict(zip(("id", "title", "author", "publisher", "year", "kind", "url", "notes"), s))))
    for fw in FIRMWARE:
        w(row("firmware", dict(id=fw["id"], machine_id=fw["machine"], code=fw["code"], name=fw["name"], kind=fw["kind"],
                               rom_range=fw["rom_range"], parse_mode=fw["parse_mode"], error_effect=fw["error_effect"],
                               prompt=fw["prompt"], input_buffer_size=fw["input_buffer_size"],
                               overflow_effect=fw["overflow_effect"], description=fw["description"],
                               state_description=fw.get("state_description"), notes=fw["notes"])))
    # Superboard: screen editor keys and states
    for code, effect in SB_KEYS:
        w(row("firmware_input_key", dict(firmware_id=FW_SB, code=code, effect=effect)))
    for k, (code, name, descr, life, init) in enumerate(SB_STATES, start=1):
        w(row("firmware_state", dict(id=D + 500 + k, firmware_id=FW_SB, code=code, name=name, description=descr, lifetime=life,
                                     initial_value=init)))
    # thermal card: one parameter kind (the select code) and the entry points
    pk = D + 900
    w(row("parameter_kind", dict(id=pk, firmware_id=FW_THERMAL, code="SELECT_CODE", name="Select code", nature="LITERAL",
                                 type_class_id=INTEGER, radix=10, digits_kept=None,
                                 notes="Number given to PSEL as second argument of CALL: 0, 1, 3, 5, 8, 9 or 11 (INFERRED from the listing).")))
    node = (D + 150000) * 10
    par = D + 950
    for k, (name, syntax, descr, ev, src, page, action, cov, anote, tree) in enumerate(THERMAL_COMMANDS, start=1):
        cid = D + 1000 + k
        w(row("firmware_command", dict(id=cid, firmware_id=FW_THERMAL, position=k, name=name, syntax=syntax, description=descr,
                                       evidence=ev, source_id=src, page=page)))
        if action:
            w("INSERT INTO firmware_command_action (firmware_command_id, action_id, coverage, notes) SELECT %d, id, %s, %s FROM action WHERE code = %s;"
              % (cid, q(cov), q(anote), q(action)))
        node += 1
        root = node
        w(row("syntax_node", dict(id=root, firmware_command_id=cid, parent_id=None, position=1, kind="SEQUENCE")))
        for j, t in enumerate(tree, start=1):
            node += 1
            if isinstance(t, tuple):
                par += 1
                w(row("parameter", dict(id=par, firmware_command_id=cid, name=t[1], conversion="NONE",
                                        description="Select code of PSEL.", evidence="INFERRED")))
                w(row("syntax_node", dict(id=node, firmware_command_id=cid, parent_id=root, position=j, kind="PARAMETER",
                                          parameter_id=par, parameter_kind_id=pk, attached=1)))
            else:
                w(row("syntax_node", dict(id=node, firmware_command_id=cid, parent_id=root, position=j, kind="LITERAL", text=t,
                                          attached=1 if j > 1 else 0)))
    # ways to reach the routines (firmware_access). Command number k = position in THERMAL_COMMANDS.
    BOX_ROM = c.ID + 70003      # expansion.bin (comx35_expbox.py)
    def cmd(k):
        return D + 1000 + k
    def acc(via, syntax, k=None, par=None, last=None, outcome="RUNS", msg=None, notes=None, ev="INFERRED", src=SRC_THERMAL, page=None):
        w(row("firmware_access", dict(firmware_id=FW_THERMAL, firmware_command_id=cmd(k) if k else None, via=via, syntax=syntax,
                                      parameter=par, parameter_last=last, outcome=outcome, message=msg, notes=notes, evidence=ev,
                                      source_id=src, page=page)))
    calls = {1: 0xC040, 2: 0xC050, 3: 0xC060, 4: 0xC080, 5: 0xC0A0, 6: 0xC0C0, 7: 0xC0D0, 8: 0xC0E0, 9: 0xC0F0}
    for k, addr in calls.items():
        m = k - 1
        if k == 1:
            continue        # PSEL: CARD T0 and CALL (@C040) are written below, with their notes
        acc("CALL", "CALL (@%04X)" % addr, k, page="entry table at $C040-$C0FF")
        acc("CARD", "CARD T%d" % m, k, par=m, src=BOX_ROM, page="box handler $E8FB",
            notes="The box handler calls `$%04X` (a chain of comparisons, not a formula: m = 0-8 give `$C040, $C050, $C060, $C080, $C0A0, $C0C0, $C0D0, $C0E0, $C0F0`). "
                  "m is mandatory." % addr)
    acc("CALL", "CALL (@C106)", 10, page="3-byte jumps at $C100")
    acc("CALL", "CALL (@C109)", 6, page="3-byte jumps at $C100",
        notes="Jumps to `$C184`, the routine of `$C0C0` (PMODE4): the same routine as `CARD T5`.")
    acc("CALL", "CALL (@C10C)", 11, page="3-byte jumps at $C100")
    acc("CALL", "CALL (@C10F)", 12, page="3-byte jumps at $C100")
    acc("CALL", "CALL (@C100)", 13, page="3-byte jumps at $C100")
    acc("CALL", "CALL (@C103)", 14, page="3-byte jumps at $C100")
    # PSEL: the select codes are not the T numbers
    sel = {0: 2, 1: 3, 3: 4, 5: 5, 8: 7, 9: 8}
    for n, k in sel.items():
        acc("CALL_SELECT", "CALL (@C040,%d)" % n, k, par=n, page="PSEL $C2EE",
            notes="PSEL runs the body of this routine (the same target as the entry of the table); the select code is not the number of `CARD Tm`.")
    acc("CALL_SELECT", "CALL (@C040,11)", 15, par=11, page="PSEL $C2EE")
    for n, last in [(2, None), (4, None), (6, 7), (10, None), (12, 255)]:
        syn = "CALL (@C040,%d)" % n if last is None else "CALL (@C040,%d to %d)" % (n, last)
        acc("CALL_SELECT", syn, None, par=n, last=last, outcome="ERROR", msg="WRONG SELECT CODE", page="PSEL $C2EE",
            notes="Select code that PSEL does not accept." + (" The upper end of the range was not checked (255 is where a byte ends)." if last == 255 else ""))
    acc("CARD", "CARD T0", 1, par=0, src=BOX_ROM, page="box handler $E8FB",
        notes="The box calls `$C040` (PSEL) without loading the select code (R8 holds whatever it had): **da verificare**.")
    acc("CALL", "CALL (@C040)", 1, page="entry table at $C040-$C0FF",
        notes="Without the second argument the `CALL` statement does not load R8: the select code is what R8 held (not in the manual: **da verificare**).")
    acc("CARD", "CARD T9", None, par=9, last=255, outcome="ERROR", msg="SYNTAX ERROR", src=BOX_ROM, page="box handler $E8FB",
        notes="m above 8 (or no number) is a syntax error of the box. The syntax shown is the first value: any m from 9 to 255.")
    w("COMMIT;")
    return "\n".join(out) + "\n"


if __name__ == "__main__":
    path = os.path.join(HERE, "comx35_firmware.sql")
    text = generate()
    tmp = path + ".tmp"
    with open(tmp, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    os.replace(tmp, path)
    print("written", path)
