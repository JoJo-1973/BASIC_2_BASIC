"""BASIC 2 BASIC - COMX-35 cards reached by CARD and CALL: firmware sheets, commands and ways to reach them (comx35_zzcards.sql).

Generates data/comx35_zzcards.sql:   python data/comx35_zzcards.py
The name makes it load after comx35_zmodules.sql (the modules of the cards) and after comx35_printer.sql (the manual of the printer card).
ID block: the COMX-35 block, sub-block 540000+.

Work order of the Web interface chat (API of the expansion cards). For each card ROM: one firmware_command per routine
(entry point), and one firmware_access per way to call it: `CARD Pm`, `CALL (@C050)`, `CALL (@C040,n)` (PSEL); codes with no routine
(DUMMY) and calls that end in an error are accesses too. The aliases are the commands with more than one access (v_firmware_alias).
Analysis and evidence: data/sources/comx35/COMX_card_api_analysis.md (the box ROM disassembled by hand for the `CARD` handlers).
The thermal printer card and the Superboard sheets are in comx35_firmware.py (the Superboard gets here its entry points).
Replaces the custom tables COMX35_PRINTER_CALLS and COMX35_PRINTER_PROGRAMS of comx35_printer.py.
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import comx35 as c
import comx35_printer as pr
import comx35_80col as col
import comx35_firmware as fwm
from comx35 import q, row

D = c.ID + 40000
FW_PAR, FW_SER, FW_FM, FW_80, FW_USB10, FW_DOS = D + 1, D + 2, D + 3, D + 4, D + 5, D + 6
SRC_RS232, SRC_FMPR, SRC_USB10 = D + 101, D + 102, D + 103
SRC_BOX_ROM = c.ID + 70003          # expansion.bin
SRC_PRN_MAN = pr.SRC_MAN            # printer interface manual (Dutch, 4 sheets)
SRC_PRN_ROM = pr.SRC_ROM            # printer.bin
SRC_80_ROM = col.SRC_ROM80          # 80column.1.0/1.1.bin
SRC_SB = fwm.SRC_SB
FW_SB = fwm.FW_SB
INTEGER = c.TYPE_CLASS["INTEGER"]

SOURCES = [
    (SRC_RS232, "COMX-35 serial printer interface card firmware rs232.bin", "COMX World Operations", "Emma 02 project (data/Comx)", None, "OTHER", None,
     "2,048 bytes at `$C000-$C7FF`, md5 742d71f8acb8e5c2f0e394a9ddc0d009; title `001 RS-232C SERIAL OUTPUT INTERFACE`, `SERIAL INTERFACE  V1.00`; the last "
     "four bytes `$C7FC-$C7FF` are `02 16 08 05` (the V2.00 defaults of the manual). Disassembled, not run."),
    (SRC_FMPR, "F&M printer interface card firmware f&m.printer.1.2.bin", "F&M", "Emma 02 project (data/Comx)", None, "OTHER", None,
     "4,096 bytes at `$C000-$CFFF`, md5 094626fa4b684973cc5616a8d87ba8d9; the first 2 KB are `printer.bin` plus the entries TABELSEL, CHARACTER and RECALL; "
     "the second 2 KB hold the turbo tape routines. Disassembled only for the entry tables, not run."),
    (SRC_USB10, "Superboard card firmware usb_super.bin (USB CARD V1.0)", "Ed Keefe, Marcel van Tongeren", "Emma 02 project (data/Comx)", None, "OTHER", None,
     "8,192 bytes at `$C000-$DFFF`, md5 ef8e0ec92761c900d29e2d76bf243e7b; header `00 21 0B` (id 33, slot code `$0B`) and the text `USB CARD V1.0`, three `LBR` entries at `$C010`. "
     "An older firmware than the V1.2 of the manual (whose bank 0 says `SBV1.2 - MAIN`, `LBR $C915`). Not run."),
]

# ---------------------------------------------------------------------------------------------------------------
# The command catalogue of the printer cards: key -> (name, syntax address, description, evidence, page, action, coverage, action note)
MAN = "sheet "
CAT = {
    "PSEL": ("Select code (PSEL)", None,
             "Entry that runs one of the functions of the table from a number n: `CALL (@C040,n)` runs the routine at `$C050 + 16 x n` for n = 0 to 10 "
             "(R8 must be below 11, otherwise the message of the ROM). `CARD P0` is this entry with no number.", "INFERRED", None, None, None, None),
    "OFF": ("Printer off (PMODE0)", 0xC050,
            "Switches the printer off; the text goes back to the screen only (manual 1.a).", "MANUAL", MAN + "1 (1.a)", "IO_PRINTER", "PARTIAL", "Output goes back to the screen only."),
    "ON": ("Printer on, special characters as hex (PMODE1)", 0xC060,
           "Switches the printer on: all text that goes to the TV goes to the printer instead; the special characters are replaced by `#` and their hexadecimal value (manual 1.b).",
           "MANUAL", MAN + "1 (1.b)", "IO_PRINTER", "PARTIAL", "Output to the printer."),
    "ON_SPEC": ("Printer on, special characters sent (PMODE2)", 0xC070,
                "As `$C060`, but the special characters are sent to the printer too (manual 1.c).",
                "MANUAL", MAN + "1 (1.c)", "IO_PRINTER", "PARTIAL", "Output to the printer, special characters included."),
    "ON_TV": ("Printer on with TV display (PMODE3)", 0xC080,
              "As `$C060`, but the text is also shown on the TV (manual 1.d).", "MANUAL", MAN + "1 (1.d)", "IO_PRINTER", "PARTIAL", "Output to the printer and the screen."),
    "ON_TV_SPEC": ("Printer on with TV display, special characters sent (PMODE4)", 0xC090,
                   "As `$C070`, with the text also on the TV (manual 1.e).", "MANUAL", MAN + "1 (1.e)", "IO_PRINTER", "PARTIAL", "Output to the printer and the screen."),
    "KEYB_OFF": ("Keyboard echo off (PMODE5)", 0xC0A0,
                 "Used together with one of the commands above: what is typed is no longer printed (the text that the computer sends to the TV is still printed) (manual 1.f).",
                 "MANUAL", MAN + "1 (1.f)", None, None, None),
    "PSET": ("Settings of the serial interface (PSET)", 0xC0B0,
             "Program that asks the settings of the serial printer on the screen: baud rate (A 1200, B 600, C 300, D 110), data bits (8-5), parity (even, odd, none), "
             "suppress line feed (N/Y), stop bits (0-63), pause after CR (0-255); the answers go to RAM `$41B0-$41B3` (manual 1.g and 5).",
             "MANUAL", MAN + "1 (1.g), 2", None, None, None),
    "MDUMP": ("Memory dump (MDUMP)", 0xC0C0,
              "Memory dump program: asks the start and end addresses in hexadecimal, shows 8 bytes per line with the ASCII on the right, stops after 23 lines "
              "(manual appendix; `CALL (@C109)` or `CALL (@C040,7)`).", "MANUAL", MAN + "4 (appendix)", "IO_PRINTER", "PARTIAL", "Dump of memory on the screen or the printer."),
    "PTEST": ("Self test of the card (PTEST)", 0xC0E0,
              "Test of the interface card: it prints three times a number of characters and the alphabet (manual 1.h).",
              "MANUAL", MAN + "3 (1.h)", None, None, None),
    "MCOPY": ("Memory copy", 0xC10C,
              "Copies 256 bytes at a time from a start address to another address (`CALL (@C10C, 12FF, 52FF)` in the manual's example); the copy is checked "
              "(`WRITE FAIL AT`, `WRITE=`, `READ=`) (manual appendix).", "MANUAL", MAN + "4 (appendix)", "MEM_MOVE", "PARTIAL", "With a check of the copy."),
    "MMOD": ("Look at and change memory", 0xC10F,
             "Shows memory locations (address, contents in hexadecimal) and changes them: `MODIFY ADDRESS:`; space bar leaves a location, `.` goes back, `ESC` ends (manual appendix).",
             "MANUAL", MAN + "4 (appendix)", "MEM_POKE", "PARTIAL", "Interactive."),
    "U100": ("Print a character (driver entry $C100)", 0xC100,
             "Driver entry for machine code, not in the manual: the character in RF.1 is sent to the printer, and also to the screen through `$0010` when bit 7 of `$41B0` is set "
             "(the TV flag of PMODE3/4); line feed and carriage return get the special treatment of the card. Read from the code, not run.", "INFERRED", None, None, None, None),
    "U103": ("Read a key and print it (driver entry $C103)", 0xC103,
             "Driver entry, not in the manual: reads a key with the ROM routine `$000D` and sends it to the printer through `$C106` (the keyboard echo that PMODE5 switches off); "
             "a carriage return also sends a line feed unless the settings forbid it. Read from the code, not run.", "INFERRED", None, None, None, None),
    "U106": ("Print a character, printer only (driver entry $C106)", 0xC106,
             "Driver entry, not in the manual: sends the character in RF.1 to the printer only (the same routine as `$C100` without the screen). Read from the code, not run.",
             "INFERRED", None, None, None, None),
    "SDUMP": ("Memory dump (serial ROM)", 0xC109,
              "Jump in the table at `$C100` to `$C4C0`: the routine takes the range from the registers R8 and RA (the `CALL` arguments; `$C525` compares them), "
              "prints the address, eight bytes in hexadecimal and eight characters (a dot for a code that is not printable) per line. The prompts of the parallel ROM (`START:`, `END  :`) are not here. "
              "Same function as the manual's `$C109`; not run.", "INFERRED", None, "IO_PRINTER", "PARTIAL", "Dump of memory on the screen or the printer."),
    "SCOPY": ("Memory copy (serial ROM)", 0xC10C,
              "Jump in the table at `$C100` to `$C7A5`: the routine prints inline prompts `S=`, ` D=` and ` Y/N?` and, on a mismatch, `ERR: ` with the addresses; it is the memory copy (and compare) "
              "of the manual's `$C10C`, in a shorter form than the parallel ROM (no `SOURCE=` / `DEST=` strings). Not run.", "INFERRED", None, "MEM_MOVE", "PARTIAL", "With a check of the copy."),
    "TABELSEL": ("Choice table (TABELSEL)", 0xC030,
                 "F&M menu {{CHOICE ?}} with the letters A-K: {{A PR OFF}}, {{B PR ON}}, {{C PR ON TV ON}}, {{D NORMAL CHAR}}, {{E SMALL CHAR UNDER SHIFT}}, {{F CAPS UNDER SHIFT}}, {{G RECALL}}, "
                 "{{H TURBO PSAVE}}, {{I TURBO PLOAD}}, {{J TURBO PSAVE+}}, {{K TURBO PLOAD+}}. Not in the manual of the printer card.", "INFERRED", None, None, None, None),
    "CHARACTER": ("Character choice (CHARACTER)", 0xC0D0, "F&M entry for the three keyboard modes of the menu ({{D NORMAL CHAR}}, {{E SMALL CHAR UNDER SHIFT}}, {{F CAPS UNDER SHIFT}}): it reads R8.0 (1, 2 or any other value) and copies 26-byte tables with the ROM routine `$0C80`; "
                 "not traced further.", "INFERRED", None, None, None, None),
    "RECALL": ("Recall (RECALL)", 0xC0F0, "F&M entry that gets back a BASIC program after NEW: it rebuilds the pointers at `$4283` and `$4292-$429A` from the program start `$4400` and writes a new end of program, "
                 "which is what the BASIC program `Recall Basic.txt` of the Emma 02 folder does with POKEs. Read from the code, not run.", "INFERRED", None, None, None, None),
    "PSAVEP": ("Turbo PSAVE+ (PSAVE+)", 0xC800, "F&M turbo tape routine (the TOS words of F&M BASIC: `TOS PSAVE`...): it checks that the next token is the plus sign (`$C8`), saves the registers (`$CFD5`) and runs the save at `$CDEB`; not traced further.", "INFERRED", None, None, None, None),
    "PLOADP": ("Turbo PLOAD+ (PLOAD+)", 0xC810, "F&M turbo tape routine; not traced.", "INFERRED", None, None, None, None),
    "DSAVEP": ("Turbo DSAVE+ (DSAVE+)", 0xC820, "F&M turbo tape routine; not traced.", "INFERRED", None, None, None, None),
    "DLOADP": ("Turbo DLOAD+ (DLOAD+)", 0xC830, "F&M turbo tape routine; not traced.", "INFERRED", None, None, None, None),
}

# slots of the table at $C050 + 16 x n (n = 0..10) for every ROM: the command key or None (DUMMY)
SLOTS = {
    "PAR": ["OFF", "ON", "ON_SPEC", "ON_TV", "ON_TV_SPEC", "KEYB_OFF", None, "MDUMP", None, "PTEST", None],
    "SER": ["OFF", "ON", "ON_SPEC", "ON_TV", "ON_TV_SPEC", "KEYB_OFF", "PSET", None, None, "PTEST", None],
    "FM":  ["OFF", "ON", "ON_SPEC", "ON_TV", "ON_TV_SPEC", "KEYB_OFF", "TABELSEL", "MDUMP", "CHARACTER", "PTEST", "RECALL"],
}
JUMPS = {  # address of the 3-byte jump -> command key (None = same routine as another entry, see ALIAS)
    "PAR": {0xC100: "U100", 0xC103: "U103", 0xC106: "U106", 0xC109: "MDUMP", 0xC10C: "MCOPY", 0xC10F: "MMOD"},
    "SER": {0xC100: "U100", 0xC103: "U103", 0xC106: "U106", 0xC109: "SDUMP", 0xC10C: "SCOPY"},
    "FM":  {0xC100: "U100", 0xC103: "U103", 0xC106: "U106", 0xC109: "MDUMP", 0xC10C: "MCOPY", 0xC10F: "MMOD"},
}
EXTRA_CALL = {"FM": {0xC030: "TABELSEL", 0xC800: "PSAVEP", 0xC810: "PLOADP", 0xC820: "DSAVEP", 0xC830: "DLOADP"}}
MSG = {"PAR": "<NO-SUCH-COMMAND>", "SER": "<NO SUCH COMMAND>", "FM": "<NO-SUCH-COMMAND>"}
PSEL_ADDR = {"PAR": 0xC3CF, "SER": 0xC429, "FM": 0xC3CF}
VARIANT = {"PAR": (FW_PAR, SRC_PRN_ROM), "SER": (FW_SER, SRC_RS232), "FM": (FW_FM, SRC_FMPR)}
# the CALL (@C040,n) of the manual (n = 0..6, 9 and 7 for the dump): which n the manual lists
MANUAL_N = {0, 1, 2, 3, 4, 5, 6, 7, 9}

FIRMWARE = [
    dict(id=FW_PAR, code="COMX35_PARALLEL_PRINTER_CARD", name="Printer interface card firmware, parallel (printer.bin)", rom_range="$C000-$C7FF", module="COMX35_PRINTER_CARD",
         description="ROM of the printer interface card (card id 1) with the Centronics parallel driver, version `V1.00` in the ROM (the manual describes V2.00): 2 KB at `$C000-$C7FF`. "
                     "No command line: the card is driven by entries of its ROM, from BASIC with `CARD Pm` (the expansion box ROM) or `CALL (@C0x0)`, or by the selector `CALL (@C040,n)`.",
         notes="Table of 16-byte entries from `$C040` (`LBR addr`, `$01`, name, `$FF`) and a table of 3-byte jumps at `$C100`. `CARD Pm` runs `$C040 + 16 x m` for m = 0-11; `CALL (@C040,n)` runs "
               "`$C050 + 16 x n` for n = 0-10, so `CARD Pm` = `CALL (@C040,m-1)`. The entries `$C0B0`, `$C0D0` and `$C0F0` are `DUMMY` (the message `<NO-SUCH-COMMAND>`). Messages: `PARALLEL INTERFACE  V1.00`, "
               "`<DEVICE  BUSY OR OFF>`, `<ACKNOWLEDGE FAULT>`, `<DEVICE BUSY>`, `<PAPER EMPTY>`, `<DEVICE NOT SELECTED>`, `<CHECK DEVICE & HIT ANY KEY TO CONTINUE>`. Analysis: COMX_card_api_analysis.md."),
    dict(id=FW_SER, code="COMX35_SERIAL_PRINTER_CARD", name="Printer interface card firmware, serial RS-232C (rs232.bin)", rom_range="$C000-$C7FF", module="COMX35_PRINTER_CARD",
         description="ROM of the printer interface card (card id 1) with the RS-232C serial driver, `SERIAL INTERFACE  V1.00`: 2 KB at `$C000-$C7FF`. Same entry table as the parallel ROM; "
                     "`$C0B0` is the program of the serial settings. The dump (`$C109`) and the copy (`$C10C`) are in this ROM in a shorter form than in the parallel one; the modify program of the manual (`$C10F`) is not.",
         notes="`CARD Pm` runs `$C040 + 16 x m`, `CALL (@C040,n)` runs `$C050 + 16 x n` (n = 0-10), as in the parallel ROM. The defaults of the settings are the four bytes `$C7FC-$C7FF` = `02 16 08 05` "
               "(2 stop bits, 600 baud, 8 data bits, pause 50 ms). Messages: `<DEVICE NOT READY>`, `<NO SUCH COMMAND>`, `ERR: `. The jump table at `$C100` holds five jumps (`$C216, $C1CA, $C20F` unnamed, `$C4C0` dump, `$C7A5` copy)."),
    dict(id=FW_FM, code="COMX35_FM_PRINTER_CARD", name="Printer interface card firmware of F&M (f&m.printer.1.2.bin)", rom_range="$C000-$CFFF", module="COMX35_PRINTER_CARD",
         description="F&M variant of the parallel printer card ROM (card id 1): 4 KB. The first 2 KB are `printer.bin` plus three more entries (`TABELSEL`, `CHARACTER`, `RECALL`); the second 2 KB hold turbo tape routines "
                     "(`PSAVE+`, `PLOAD+`, `DSAVE+`, `DLOAD+`) used by the TOS commands of F&M BASIC. The text in the ROM says `V1.00` although the file is called 1.2.",
         notes="The entry `$C030` (TABELSEL) is outside the table that PSEL uses, so it is reached by `CALL (@C030)` only; the same routine is also at `$C0B0`. The tape entries `$C800-$C830` have no `CARD` form and no select code."),
    dict(id=FW_USB10, code="COMX35_USB_CARD_V10", name="Superboard card firmware V1.0 (usb_super.bin)", rom_range="$C000-$DFFF", module="COMX35_SUPERBOARD",
         description="Early firmware of the USB card (the Superboard before V1.2): one 8 KB ROM image with the header `USB CARD V1.0` and three jump entries at `$C010`. "
                     "The commands of this version are not listed in the manual (which describes V1.2); only the entries are read.",
         notes="Different from the V1.2 banks (`sb.c000-0.bin` ... `-7.bin` in `Usb FW`), where `$C010` of bank 0 is `LBR $C915`."),
    dict(id=FW_DOS, code="COMX35_DISK_CONTROLLER_CARD_FIRMWARE", name="Disk controller card firmware (fdc.bin)",
         rom_range="$C000-$C9FF (card header and disk driver), $CA00-$CFFF (directory listing text), $D000-$DFFF (DOS command parser, file routines and messages)",
         module="COMX35_DISK_CONTROLLER_CARD",
         description="ROM of the disk controller card (card id 3): 8 KB at `$C000-$DFFF`. It holds the DRIVER subroutine (`$C002`) that reads and writes one sector, the text of the `DOS CAT` listing, "
                     "and the parser and file routines of the `DOS` statement of the expansion box; the layer of the DOS describes the commands.",
         notes="The three blocks of the range are INFERRED from the positions of the code and of the texts in `fdc.bin` (the boundaries are approximate); nothing was run. "
               "The routine numbers `CALL $B700` of the parser point to a handler in RAM that is not in this ROM (see the DOS layer)."),
    dict(id=FW_80, code="COMX35_80COL_CARD_FIRMWARE", name="80-column card firmware (80column.1.0 / 1.1)", rom_range="$C000-$CFFF", module="COMX35_80COL_CARD",
         description="ROM of the 80-column video card (card id 4): code and tables in `$C000-$C5FF`, the font in `$C800-$CFFF`. The only entry that BASIC reaches is the start-up at `$C010`, "
                     "called by `CARD Sn` of the box; the card then works through the keyboard and screen hooks.",
         notes="`CARD Sn` stores the slot in `$BF44` and calls `$C010` (box handler `$EB57`, id 4). `CARD Q` (box) restores the 40-column hooks. The title text `80-COLUMN V1.x` ends at `$C00F`; the code starts at `$C010` with `SEX R2` (the manual gives `$C011`, which skips it: the CALL handler already has X = R2). "
               "Details of the layer: COMX_80col_analysis.md."),
]


def generate():
    out = ["-- " + "=" * 69, "--  BASIC 2 BASIC - COMX-35 cards: entries and ways to reach them (CARD / CALL / PSEL)",
           "--  GENERATED FILE from data/comx35_zzcards.py: edit that file and regenerate.", "-- " + "=" * 69, "",
           "PRAGMA foreign_keys = ON;", "BEGIN;", ""]
    w = out.append
    for s in SOURCES:
        w(row("source", dict(zip(("id", "title", "author", "publisher", "year", "kind", "url", "notes"), s))))
    for fw in FIRMWARE:
        w("INSERT INTO firmware (id, machine_id, hardware_module_id, code, name, kind, rom_range, description, notes) VALUES "
          f"({fw['id']}, {c.COMX35}, (SELECT id FROM hardware_module WHERE code = {q(fw['module'])}), {q(fw['code'])}, {q(fw['name'])}, 'CARD_ROM', "
          f"{q(fw['rom_range'])}, {q(fw['description'])}, {q(fw['notes'])});")
    node = (D + 300000) * 10
    par = D + 950
    pks = {}
    cmd_id = {}      # (firmware id, key) -> id

    def command(fw, pos, key, syntax, name, descr, ev, src, page, action=None, cov=None, anote=None, tree=None):
        nonlocal node, par
        cid = D + 1000 * (fw - D) + pos
        cmd_id[(fw, key)] = cid
        w(row("firmware_command", dict(id=cid, firmware_id=fw, position=pos, name=name, syntax=syntax, description=descr, evidence=ev,
                                       source_id=src, page=page)))
        if action:
            w("INSERT INTO firmware_command_action (firmware_command_id, action_id, coverage, notes) SELECT %d, id, %s, %s FROM action WHERE code = %s;"
              % (cid, q(cov), q(anote), q(action)))
        node += 1
        root = node
        w(row("syntax_node", dict(id=root, firmware_command_id=cid, parent_id=None, position=1, kind="SEQUENCE")))
        for j, t in enumerate(tree or syntax.split(" ", 1), start=1):
            node += 1
            if isinstance(t, tuple):
                par += 1
                w(row("parameter", dict(id=par, firmware_command_id=cid, name=t[1], conversion="NONE", description="Select code n of PSEL (0 to 10).",
                                        evidence="INFERRED")))
                w(row("syntax_node", dict(id=node, firmware_command_id=cid, parent_id=root, position=j, kind="PARAMETER", parameter_id=par,
                                          parameter_kind_id=pks[fw], attached=1)))
            else:
                w(row("syntax_node", dict(id=node, firmware_command_id=cid, parent_id=root, position=j, kind="LITERAL", text=t, attached=1 if j > 1 else 0)))

    def access(fw, via, syntax, key=None, par_=None, last=None, outcome="RUNS", msg=None, notes=None, ev="INFERRED", src=None, page=None):
        cid = cmd_id[(fw, key)] if key else None
        w(row("firmware_access", dict(firmware_id=fw, firmware_command_id=cid, via=via, syntax=syntax, parameter=par_, parameter_last=last,
                                      outcome=outcome, message=msg, notes=notes, evidence=ev, source_id=src, page=page)))

    for var in ("PAR", "SER", "FM"):
        fw, rom = VARIANT[var]
        pk = D + 900 + (fw - D)
        pks[fw] = pk
        w(row("parameter_kind", dict(id=pk, firmware_id=fw, code="SELECT_CODE", name="Select code", nature="LITERAL", type_class_id=INTEGER, radix=10,
                                     digits_kept=None, notes="Number n of `CALL (@C040,n)`: 0 to 10 (the ROM refuses 11 and more).")))
        # commands: PSEL first, then the table slots in order, then the jumps, then the extra entries
        pos = 0
        keys = ["PSEL"] + [k for k in SLOTS[var] if k]
        for addr, k in JUMPS[var].items():
            if k not in keys:
                keys.append(k)
        for addr, k in EXTRA_CALL.get(var, {}).items():
            if k not in keys:
                keys.append(k)
        for key in keys:
            pos += 1
            name, addr, descr, ev, page, action, cov, anote = CAT[key]
            if key == "PSEL":
                syntax, tree = "CALL (@C040,n)", ["CALL", "(@C040,", ("PARAM", "n"), ")"]
                descr = descr + " Routine at `$%04X`." % PSEL_ADDR[var]
                src = rom
            else:
                syntax, tree = "CALL (@%04X)" % addr, None
                src = SRC_PRN_MAN if ev == "MANUAL" else rom
            command(fw, pos, key, syntax, name, descr, ev, src, page, action, cov, anote, tree)
        # --- accesses
        access(fw, "CALL", "CALL (@C040)", "PSEL", notes="With no second argument the `CALL` statement does not load R8: the select code is whatever R8 held (the manual does not say: **da verificare**).",
               src=rom, page="entry table at $C040")
        access(fw, "CARD", "CARD P0", "PSEL", par_=0, notes="The box calls `$C040` without loading R8 (**da verificare**: as `CALL (@C040)`).", src=SRC_BOX_ROM, page="box handler $E9AA")
        for n, key in enumerate(SLOTS[var]):
            addr = 0xC050 + 16 * n
            m = n + 1
            if key:
                manual = CAT[key][3] == "MANUAL"
                access(fw, "CALL", "CALL (@%04X)" % addr, key, ev="MANUAL" if manual else "INFERRED", src=SRC_PRN_MAN if manual else rom,
                       page=CAT[key][4] if manual else "entry table at $C040-$C0FF")
                access(fw, "CARD", "CARD P%d" % m, key, par_=m, src=SRC_BOX_ROM, page="box handler $E9AA",
                       notes="The box handler calls `$%04X` (`$C040 + 16 x m`, m = 0-11; the number is mandatory)." % addr)
                access(fw, "CALL_SELECT", "CALL (@C040,%d)" % n, key, par_=n, ev="MANUAL" if (CAT[key][3] == "MANUAL" and n in MANUAL_N) else "INFERRED",
                       src=SRC_PRN_MAN if (CAT[key][3] == "MANUAL" and n in MANUAL_N) else rom,
                       page=CAT[key][4] if (CAT[key][3] == "MANUAL" and n in MANUAL_N) else "PSEL $%04X" % PSEL_ADDR[var])
            else:
                access(fw, "CALL", "CALL (@%04X)" % addr, None, outcome="NOT_ASSIGNED", msg=MSG[var], notes="`DUMMY` entry of the ROM table.", src=rom, page="entry table at $C040-$C0FF")
                access(fw, "CARD", "CARD P%d" % m, None, par_=m, outcome="NOT_ASSIGNED", msg=MSG[var], notes="The box calls the `DUMMY` entry `$%04X`." % addr, src=SRC_BOX_ROM, page="box handler $E9AA")
                access(fw, "CALL_SELECT", "CALL (@C040,%d)" % n, None, par_=n, outcome="NOT_ASSIGNED", msg=MSG[var], notes="PSEL jumps to the `DUMMY` entry.", src=rom, page="PSEL $%04X" % PSEL_ADDR[var])
        access(fw, "CALL_SELECT", "CALL (@C040,11 to 65535)", None, par_=11, last=65535, outcome="ERROR", msg=MSG[var],
               notes="PSEL refuses a number whose high byte is not 0 or whose low byte is 11 or more (the ROM message).", src=rom, page="PSEL $%04X" % PSEL_ADDR[var])
        access(fw, "CARD", "CARD P12 to P255", None, par_=12, last=255, outcome="ERROR", msg="SYNTAX ERROR",
               notes="The box accepts m = 0-11 only; a bigger number, or no number, is a syntax error of the box.", src=SRC_BOX_ROM, page="box handler $E9AA")
        for addr, key in list(JUMPS[var].items()) + list(EXTRA_CALL.get(var, {}).items()):
            note = None
            if key in ("SDUMP", "SCOPY"):
                note = "Reached only by `CALL`: this ROM has no table slot for it (the entries `$C0C0` and `$C0F0` are `DUMMY`); the manual lists the address."
            elif key == "MDUMP":
                note = "`$C109` jumps to the routine of `$C0C0`: the same routine as `CARD P8` and `CALL (@C040,7)`."
            elif key in ("MCOPY", "MMOD") and var != "SER":
                note = "Reached only by `CALL`: no `CARD` form and no select code."
            elif key.startswith(("PSAVEP", "PLOADP", "DSAVEP", "DLOADP")):
                note = "Reached only by `CALL`: no `CARD` form and no select code."
            man = CAT[key][3] == "MANUAL"
            if addr == 0xC030:
                note = "`$C030` is outside the table of PSEL; the same routine as the entry `$C0B0`."
            access(fw, "CALL", "CALL (@%04X)" % addr, key, notes=note, ev="MANUAL" if man else "INFERRED", src=SRC_PRN_MAN if man else rom,
                   page=CAT[key][4] if man else "jump table at $C100" if 0xC100 <= addr <= 0xC10F else "entry table")

    # ---- 80-column card: the start-up
    cid = D + 4000 + 1
    cmd_id[(FW_80, "START")] = cid
    w(row("firmware_command", dict(id=cid, firmware_id=FW_80, position=1, name="Start-up of the board", syntax="CALL (@C010)",
                                   description="Initialises the board: loads the registers of the MC6845 from `$C4E0`, clears the screen memory `$D000-$D7FF`, zeroes the variables `$41D8-$41DF` "
                                               "and puts the two hooks (`$428A` input, `$428E` output) on the routines of the board.",
                                   evidence="INFERRED", source_id=SRC_80_ROM, page="`$C010`")))
    node += 1
    w(row("syntax_node", dict(id=node, firmware_command_id=cid, parent_id=None, position=1, kind="SEQUENCE")))
    root = node
    for j, t in enumerate(["CALL", "(@C010)"], start=1):
        node += 1
        w(row("syntax_node", dict(id=node, firmware_command_id=cid, parent_id=root, position=j, kind="LITERAL", text=t, attached=1 if j > 1 else 0)))
    access(FW_80, "CALL", "CALL (@C010)", "START", src=SRC_80_ROM, page="`$C010`")
    access(FW_80, "CARD", "CARD Sn", "START", par_=1, last=4, src=SRC_BOX_ROM, page="box handler $EB57",
           notes="n is the slot (1-4) that holds the card: the box selects it, stores its slot byte in `$BF44` and calls `$C010` (card id 4). The number is mandatory (0 or 5 or more: syntax error).")
    access(FW_80, "CALL", "CALL (@C011)", "START", ev="MANUAL", src=col.SRC_MAN80, page="software reference",
           notes="The manual gives `$C011` as the start. The byte at `$C010` is `SEX R2` and the CALL handler (`$2C07`, `STXD`) already runs with X = R2, so starting at `$C011` has the same effect as `$C010` (checked in the code of both versions 1.0 and 1.1, not run).")

    # ---- Superboard V1.2 (manual appendix B + sb.e000.bin): the CARD sub-commands of its expansion ROM and the bank 0 entry
    def plain_command(fw, cid, pos, name, syntax, descr, ev, src, page, toks):
        nonlocal node
        w(row("firmware_command", dict(id=cid, firmware_id=fw, position=pos, name=name, syntax=syntax, description=descr, evidence=ev,
                                       source_id=src, page=page)))
        node += 1
        root = node
        w(row("syntax_node", dict(id=root, firmware_command_id=cid, parent_id=None, position=1, kind="SEQUENCE")))
        for j, t in enumerate(toks, start=1):
            node += 1
            w(row("syntax_node", dict(id=node, firmware_command_id=cid, parent_id=root, position=j, kind="LITERAL", text=t, attached=1 if j > 1 else 0)))
        cmd_id[(fw, name)] = cid

    SBP = "Slot And Card Access (p. 46)"
    plain_command(FW_SB, D + 5001, 1, "Select the bank of slot 4", "CARD Bx",
                  "Selects ROM bank (0-7, USB firmware) or RAM bank (8-14) of the Superboard in slot 4; bank 15 is reserved for the firmware and is refused. `()` are optional for a constant "
                  "and mandatory for a variable or an expression. Without x (`CARD B`) it prints the current bank (0-15), or returns it in `INT = CARD B`. The code (`$EA69`, in `sb.e000.bin`) "
                  "puts the bank bits in the slot latch (output 1) and the slot byte `$BF42`; it does not call the card.",
                  "MANUAL", SRC_SB, SBP, ["CARD", "Bx"])
    plain_command(FW_SB, D + 5002, 2, "Select the slot", "CARD Sx",
                  "Selects slot x (1-4; the code accepts 0-4). Slot 0 and slot 4 do what `USB` does. `INT = CARD S` returns the selected slot. The code (`$EB57`) keeps the bank bits, "
                  "selects the slot, reads the card id at `$C001` and, for an id of 5 or more, calls `$C010` of the selected bank (as the original expansion box ROM).",
                  "MANUAL", SRC_SB, SBP, ["CARD", "Sx"])
    plain_command(FW_SB, D + 5003, 3, "Find and select a card type", "CARD Fx",
                  "Searches the slots for the card with id x (0 to 254) and selects it; returns the slot (0 if not found) in `INT = CARD Fx`. Known ids: 1 standard printer, 2 thermal printer, "
                  "3 floppy disk, 4 80 column, 5 EPROM programmer, 6 network, 33 USB firmware (always slot 4). Handler `$EBD5`, search routine `$E655`.",
                  "MANUAL", SRC_SB, SBP, ["CARD", "Fx"])
    plain_command(FW_SB, D + 5004, 4, "USB command handler of bank 0", "CALL (@C010)",
                  "Bank 0 of the card ROM, at `$C010`: `LBR $C915`, the routine that handles the `USB` statement; it is meant to be reached with `USB`, `CARD S0` or `CARD S4` "
                  "(the other banks have their own `LBR` at `$C010`: bank 1 errors, bank 2 help, ...). The USB command table starts at `$C013`.",
                  "MANUAL", SRC_SB, "Appendix B, SB ROM Bank 0", ["CALL", "(@C010)"])
    access(FW_SB, "CARD", "CARD Bx", "Select the bank of slot 4", par_=0, last=14, ev="MANUAL", src=SRC_SB, page=SBP,
           notes="Box handler `$EA69`; x from 0 to 14 (`$EA9B`).")
    access(FW_SB, "CARD", "CARD B15", None, par_=15, outcome="ERROR", ev="MANUAL", src=SRC_SB, page=SBP,
           notes="Bank 15 is refused by the command (it holds data of the firmware); the error code was not read: **da verificare**.")
    access(FW_SB, "CARD", "CARD Sx", "Select the slot", par_=1, last=4, ev="MANUAL", src=SRC_SB, page=SBP, notes="Box handler `$EB57`.")
    access(FW_SB, "CARD", "CARD S0", "USB command handler of bank 0", par_=0, ev="MANUAL", src=SRC_SB, page="USB (p. 47)",
           notes="Same as `USB` (selects slot 4 and bank 0 and runs the handler); the manual says so, the code of `$EB57` was not followed for x = 0.")
    access(FW_SB, "CARD", "CARD Fx", "Find and select a card type", par_=0, last=254, ev="MANUAL", src=SRC_SB, page=SBP,
           notes="Box handler `$EBD5`.")
    access(FW_SB, "CALL", "CALL (@C010)", "USB command handler of bank 0", ev="MANUAL", src=SRC_SB, page="Appendix B, SB ROM Bank 0",
           notes="Only with the Superboard bank 0 selected.")

    # ---- Superboard card ROM V1.0 (usb_super.bin, 8 KB, header `USB CARD V1.0`): older firmware, three jumps
    for k, (addr, tgt, name, descr) in enumerate([
            (0xC010, 0xC742, "Start-up of the card (V1.0)", "Called by `CARD S4` of the box (card id 33, an id of 5 or more calls `$C010`); jumps to `$C742`. Not traced."),
            (0xC013, 0xC453, "Entry at $C013 (V1.0)", "Second jump after the header (target `$C453`); not traced."),
            (0xC016, 0xCD00, "Entry at $C016 (V1.0)", "Third jump after the header (target `$CD00`); not traced.")], start=1):
        cid = D + 6000 + k
        plain_command(FW_USB10, cid, k, name, "CALL (@%04X)" % addr, descr, "INFERRED", SRC_USB10, None, ["CALL", "(@%04X)" % addr])
        access(FW_USB10, "CALL", "CALL (@%04X)" % addr, name, ev="INFERRED", src=SRC_USB10, page="header of usb_super.bin",
               notes="Jump `LBR $%04X` read in the ROM image (8 KB at `$C000`)." % tgt)
    access(FW_USB10, "CARD", "CARD S4", "Start-up of the card (V1.0)", par_=4, src=SRC_BOX_ROM, page="box handler $EB57",
           notes="Slot 4 of the box: the handler calls `$C010` (card id 33).")
    w("COMMIT;")
    return "\n".join(out) + "\n"


if __name__ == "__main__":
    path = os.path.join(HERE, "comx35_zzcards.sql")
    text = generate()
    tmp = path + ".tmp"
    with open(tmp, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    os.replace(tmp, path)
    print("written", path, len(text), "bytes")
