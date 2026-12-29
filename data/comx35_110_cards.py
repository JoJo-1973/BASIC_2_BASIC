"""BASIC 2 BASIC - COMX-35 cards reached by CARD and CALL: firmware sheets, commands and ways to reach them (comx35_110_cards.sql).

Generates data/comx35_110_cards.sql:   python data/comx35_110_cards.py
The name makes it load after comx35_100_modules.sql (the modules of the cards) and after comx35_060_printer.sql (the manual of the printer card).
ID block: the COMX-35 block, sub-block 540000+.

Work order of the Web interface chat (API of the expansion cards). For each card ROM: one firmware_command per routine
(entry point), and one firmware_access per way to call it: `CARD Pm`, `CALL (@C050)`, `CALL (@C040,n)` (PSEL); codes with no routine
(DUMMY) and calls that end in an error are accesses too. The aliases are the commands with more than one access (v_firmware_alias).
Analysis and evidence: data/sources/comx35/COMX_card_api_analysis.md (the box ROM disassembled by hand for the `CARD` handlers).
The thermal printer card and the Superboard sheets are in comx35_040_firmware.py (the Superboard gets here its entry points).
Replaces the custom tables COMX35_PRINTER_CALLS and COMX35_PRINTER_PROGRAMS of comx35_060_printer.py.
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import comx35 as c
import comx35_060_printer as pr
import comx35_010_80col as col
import comx35_020_dos as dos
import comx35_040_firmware as fwm
from comx35 import q, row
from comx35_text import clean_text

FW_MANUAL = {540001: 80002, 540004: 60002, 540005: 30102, 540007: 70002}   # the manual of the card (source number - 500000)

D = c.ID + 40000
FW_PAR, FW_SER, FW_FM, FW_80, FW_USB10, FW_DOS, FW_RAM = D + 1, D + 2, D + 3, D + 4, D + 5, D + 6, D + 7
FW_EPS, FW_EPS_SB, FW_PLOT = D + 8, D + 9, D + 10
FW_BOX = D + 11
SRC_PL_FOLDER, SRC_PL_DEMO, SRC_PL_EMMA, SRC_PL_DPL = D + 105, D + 106, D + 107, D + 108
SRC_EPS = fwm.SRC_EPS
SRC_RS232, SRC_FMPR, SRC_USB10 = D + 101, D + 102, D + 103
SRC_BOX_ROM = c.ID + 70003          # expansion.bin
SRC_PRN_MAN = pr.SRC_MAN            # printer interface manual (Dutch, 4 sheets)
SRC_PRN_ROM = pr.SRC_ROM            # printer.bin
SRC_80_ROM = col.SRC_ROM80          # 80column.1.0/1.1.bin
SRC_SB = fwm.SRC_SB
FW_SB = fwm.FW_SB
INTEGER = c.TYPE_CLASS["INTEGER"]

SOURCES = [
    (SRC_PL_EMMA, "Emma 02 source code, src/printer.cpp (plotter simulation)", "Marcel van Tongeren", "GitHub (etxmato/emma_02)", None, "WEB", "https://github.com/etxmato/emma_02/blob/master/src/printer.cpp",
     "Functions `doGraphics()` and `doText()` of the COMX PL-80 simulation: command letters, arguments, pen numbers and defaults. The whole file (2,216 lines) was read from a copy on disk. The year is not stated."),
    (SRC_PL_DPL, "Daewoo DPL-400 4 color printer plotter operation manual", "Daewoo", "Daewoo", None, "MANUAL", None,
     "MSX plotter of the same family, local copy data/sources/comx35/dpl-400_operation-manual_3259628.pdf (37 pages): its Graphic commands use other letters than the PL-80 (A, C, I, J), but `X`, `S`, `Q`, `L` and the 480-step width agree. Used only to explain arguments. The year is not stated."),
    (SRC_PL_FOLDER, "COMX PL-80 plotter brochure (PL80folder.pdf)", "COMX World Operations", "COMX World Operations", None, "MANUAL", None,
     "Two scanned pages (local copy data/sources/comx35/PL80folder.pdf, no text layer, read on the page images): specifications and the two tables of commands, Text (control codes) and Graphics (letters). "
     "The tables give the name and the function of each command, not its arguments. The year is not stated."),
    (SRC_PL_DEMO, "COMX-35 plotter demonstration programs (Plotter folder of the Emma 02 distribution)", "COMX World Operations", "Emma 02 project (data/Comx)", None, "OTHER", None,
     "17 machine-code programs (`.comx` files) that send to the printer card a stream of ASCII text made of a command letter and comma-separated numbers, one command per line (for example `M200,-400`). "
     "The arguments of the Graphics commands were read from these streams; not run."),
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
    "PSEL": ("Select a function by its number", None,
             "Runs one of the functions of the table from a number n, the second argument of `CALL`: n = 0 to 10 runs the routine at `$C050 + 16 x n` "
             "(R8 must be below 11, otherwise the message of the ROM). `CARD P0` is this entry with no number.", "INFERRED", None, None, None, None),
    "OFF": ("Switch the printer off", 0xC050,
            "Switches the printer off; the text goes back to the screen only [80002].", "MANUAL", MAN + "1 (1.a)", "HW_PRINTER_OFF", "PARTIAL", "Output goes back to the screen only."),
    "ON": ("Switch the printer on, special characters as hex", 0xC060,
           "Switches the printer on: all text that goes to the TV goes to the printer instead; the special characters are replaced by `#` and their hexadecimal value [80002].",
           "MANUAL", MAN + "1 (1.b)", "HW_PRINTER_ON", "PARTIAL", "Output to the printer."),
    "ON_SPEC": ("Switch the printer on, special characters sent", 0xC070,
                "As the printer on with hexadecimal characters, but the special characters are sent to the printer too [80002].",
                "MANUAL", MAN + "1 (1.c)", "HW_PRINTER_ON", "PARTIAL", "Output to the printer, special characters included."),
    "ON_TV": ("Switch the printer on with TV display", 0xC080,
              "As the printer on with hexadecimal characters, but the text is also shown on the TV [80002].", "MANUAL", MAN + "1 (1.d)", "HW_PRINTER_ON", "PARTIAL", "Output to the printer and the screen."),
    "ON_TV_SPEC": ("Switch the printer on with TV display, special characters sent", 0xC090,
                   "As the printer on with special characters sent, with the text also on the TV [80002].", "MANUAL", MAN + "1 (1.e)", "HW_PRINTER_ON", "PARTIAL", "Output to the printer and the screen."),
    "KEYB_OFF": ("Switch the keyboard echo off", 0xC0A0,
                 "Used together with one of the commands above: what is typed is no longer printed (the text that the computer sends to the TV is still printed) [80002].",
                 "MANUAL", MAN + "1 (1.f)", None, None, None),
    "PSET": ("Set the serial interface", 0xC0B0,
             "Program that asks the settings of the serial printer on the screen: baud rate (A 1200, B 600, C 300, D 110), data bits (8-5), parity (even, odd, none), "
             "suppress line feed (N/Y), stop bits (0-63), pause after CR (0-255); the answers go to RAM `$41B0-$41B3` [80002].",
             "MANUAL", MAN + "1 (1.g), 2", None, None, None),
    "MDUMP": ("Dump memory", 0xC0C0,
              "Memory dump program: asks the start and end addresses in hexadecimal, shows 8 bytes per line with the ASCII on the right, stops after 23 lines [80002].",
              "MANUAL", MAN + "4 (appendix)", "PRINTER_DUMP", "PARTIAL", "Dump of memory on the screen or the printer."),
    "PTEST": ("Test the card", 0xC0E0,
              "Test of the interface card: it prints three times a number of characters and the alphabet [80002].",
              "MANUAL", MAN + "3 (1.h)", None, None, None),
    "MCOPY": ("Copy memory", 0xC10C,
              "Copies 256 bytes at a time from a source address to a destination address; the ROM asks both itself ({{SOURCE=}}, {{DEST=}}, {{COPY(Y/N) ?}}) and checks the copy ({{WRITE FAIL AT}}, {{WRITE=}}, {{READ=}}). "
              "The manual's example writes three numbers after the address, `12FF` and `52FF` among them; what they are for is not clear, and the code shows no need for them (**da verificare**) [80002].",
              "MANUAL", MAN + "4 (appendix)", "MEM_MOVE", "PARTIAL", "With a check of the copy."),
    "MMOD": ("Look at and change memory", 0xC10F,
             "Shows memory locations (address, contents in hexadecimal) and changes them: the prompt is {{MODIFY ADDRESS:}}; the [[SPACE]] bar leaves a location, `.` goes back, [[ESC]] ends [80002].",
             "MANUAL", MAN + "4 (appendix)", "MEM_POKE", "PARTIAL", "Interactive."),
    "SDUMP": ("Dump memory, serial ROM", 0xC109,
              "Jump in the table at `$C100` to `$C4C0`: the routine takes the range from the registers R8 and RA (the arguments of `CALL`; `$C525` compares them), "
              "prints the address, eight bytes in hexadecimal and eight characters (a dot for a code that is not printable) per line. The prompts of the parallel ROM ({{START:}}, {{END  :}}) are not here. "
              "Same function as the manual's `$C109`; not run.", "INFERRED", None, "PRINTER_DUMP", "PARTIAL", "Dump of memory on the screen or the printer."),
    "SCOPY": ("Copy memory, serial ROM", 0xC10C,
              "Jump in the table at `$C100` to `$C7A5`: the routine prints inline prompts {{S=}}, {{ D=}} and {{ Y/N?}} and, on a mismatch, {{ERR: }} with the addresses; it is the memory copy (and compare) "
              "of the manual's `$C10C`, in a shorter form than the parallel ROM (no {{SOURCE=}} / {{DEST=}} strings). Not run.", "INFERRED", None, "MEM_MOVE", "PARTIAL", "With a check of the copy."),
    "TABELSEL": ("Choose from the menu", 0xC030,
                 "F&M menu {{CHOICE ?}} with the letters A-K: {{A PR OFF}}, {{B PR ON}}, {{C PR ON TV ON}}, {{D NORMAL CHAR}}, {{E SMALL CHAR UNDER SHIFT}}, {{F CAPS UNDER SHIFT}}, {{G RECALL}}, "
                 "{{H TURBO PSAVE}}, {{I TURBO PLOAD}}, {{J TURBO PSAVE+}}, {{K TURBO PLOAD+}}. Not in the manual of the printer card.", "INFERRED", None, None, None, None),
    "CHARACTER": ("Choose the character mode", 0xC0D0, "F&M entry for the three keyboard modes of the menu ({{D NORMAL CHAR}}, {{E SMALL CHAR UNDER SHIFT}}, {{F CAPS UNDER SHIFT}}): it reads R8.0 (1, 2 or any other value) and copies 26-byte tables with the ROM routine `$0C80`; "
                 "not traced further.", "INFERRED", None, None, None, None),
    "RECALL": ("Recall a program", 0xC0F0, "F&M entry that gets back a BASIC program after `NEW`: it rebuilds the pointers at `$4283` and `$4292-$429A` from the program start `$4400` and writes a new end of program, "
                 "which is what the BASIC program `Recall Basic.txt` of the Emma 02 folder does with `POKE`. Read from the code, not run.", "INFERRED", None, None, None, None),
    "PSAVEP": ("Turbo PSAVE+", 0xC800, "F&M turbo tape routine for saving a program: it checks that the next token is the plus sign (`$C8`), saves the registers (`$CFD5`) and runs the save at `$CDEB`. It is an entry of the card ROM, reached by `CALL` and by the choice menu (letter J); that the `TOS` words of F&M BASIC call it was not traced, so it is kept here as a machine routine (da verificare).", "INFERRED", None, None, None, None),
    "PLOADP": ("Turbo PLOAD+", 0xC810, "F&M turbo tape routine for loading a program; an entry of the card ROM reached by `CALL` and by the choice menu (letter K); whether a BASIC word calls it was not traced (da verificare).", "INFERRED", None, None, None, None),
    "DSAVEP": ("Turbo DSAVE+", 0xC820, "F&M turbo tape routine for saving data; an entry of the card ROM reached by `CALL`, with no letter in the choice menu; whether a BASIC word calls it was not traced (da verificare).", "INFERRED", None, None, None, None),
    "DLOADP": ("Turbo DLOAD+", 0xC830, "F&M turbo tape routine for loading data; an entry of the card ROM reached by `CALL`, with no letter in the choice menu; whether a BASIC word calls it was not traced (da verificare).", "INFERRED", None, None, None, None),
}

# slots of the table at $C050 + 16 x n (n = 0..10) for every ROM: the command key or None (DUMMY)
SLOTS = {
    "PAR": ["OFF", "ON", "ON_SPEC", "ON_TV", "ON_TV_SPEC", "KEYB_OFF", None, "MDUMP", None, "PTEST", None],
    "SER": ["OFF", "ON", "ON_SPEC", "ON_TV", "ON_TV_SPEC", "KEYB_OFF", "PSET", None, None, "PTEST", None],
    "FM":  ["OFF", "ON", "ON_SPEC", "ON_TV", "ON_TV_SPEC", "KEYB_OFF", "TABELSEL", "MDUMP", "CHARACTER", "PTEST", "RECALL"],
}
JUMPS = {  # address of the 3-byte jump -> command key (None = same routine as another entry, see ALIAS)
    "PAR": {0xC109: "MDUMP", 0xC10C: "MCOPY", 0xC10F: "MMOD"},
    "SER": {0xC109: "SDUMP", 0xC10C: "SCOPY"},
    "FM":  {0xC109: "MDUMP", 0xC10C: "MCOPY", 0xC10F: "MMOD"},
}
EXTRA_CALL = {"FM": {0xC030: "TABELSEL", 0xC800: "PSAVEP", 0xC810: "PLOADP", 0xC820: "DSAVEP", 0xC830: "DLOADP"}}
MSG = {"PAR": "<NO-SUCH-COMMAND>", "SER": "<NO SUCH COMMAND>", "FM": "<NO-SUCH-COMMAND>"}
PSEL_ADDR = {"PAR": 0xC3CF, "SER": 0xC429, "FM": 0xC3CF}
VARIANT = {"PAR": (FW_PAR, SRC_PRN_ROM), "SER": (FW_SER, SRC_RS232), "FM": (FW_FM, SRC_FMPR)}
# the CALL (@C040,n) of the manual (n = 0..6, 9 and 7 for the dump): which n the manual lists
MANUAL_N = {0, 1, 2, 3, 4, 5, 6, 7, 9}

FIRMWARE = [
    dict(id=FW_PAR, code="COMX35_PARALLEL_PRINTER_CARD", name="COMX-35 Printer Interface Card (Parallel)",
         rom_range="$C000-$C03F (Card header and banner), $C040-$C0FF (Table of entries: 16 bytes for each function), $C100-$C10F (Table of 3-byte jumps: the first three are entries for machine-code programs that pass the character in a register, then the memory dump, copy and look-at-memory programs), $C110-$C7FF (Driver, memory programs and messages)",
         module="COMX35_PRINTER_CARD",
         description="ROM of the printer interface card (card id 1) with the Centronics parallel driver, version V1.00 in the ROM (the manual describes V2.00): 2 KB. "
                     "The card takes no typed commands: each function is an entry of its ROM, reached from BASIC with the statement `CARD P` of the expansion box, "
                     "with `CALL`, or by number through a selector.",
         notes="A function can be run in three ways: through its own entry, through the selector with the number of the function, or with `CARD P` of the box, which gives the same function as the selector with a number one less. "
               "Some entries are not used: the card answers them with its 'no such command' message."),
    dict(id=FW_SER, code="COMX35_SERIAL_PRINTER_CARD", name="COMX-35 Printer Interface Card (Serial RS-232C)",
         rom_range="$C000-$C03F (Card header and banner), $C040-$C0FF (Table of entries: 16 bytes for each function; `$C0B0` is the program of the serial settings), $C100-$C10F (Table of five jumps: three entries for machine-code programs that pass the character in a register, the dump and the copy), $C110-$C7FB (Driver, dump, copy and messages), $C7FC-$C7FF (Default settings: `02 16 08 05`)",
         module="COMX35_PRINTER_CARD",
         description="ROM of the printer interface card (card id 1) with the RS-232C serial driver, version V1.00: 2 KB. Same entries as the parallel ROM; "
                     "one of them is the program of the serial settings. The memory dump and the memory copy are in this ROM in a shorter form than in the parallel one; the program that looks at and changes memory is not.",
         notes="The functions are run as in the parallel ROM: through their own entry, through the selector with a number from 0 to 10, or with `CARD P` of the box. "
               "The default settings are the last four bytes of the ROM (2 stop bits, 600 baud, 8 data bits, pause 50 ms)."),
    dict(id=FW_FM, code="COMX35_FM_PRINTER_CARD", name="COMX-35 Printer Interface Card (F&M)",
         rom_range="$C000-$C7FF (Parallel printer ROM with three more entries: the choice table `$C030`, the character choice and the recall; the first three jumps of the table at `$C100` are entries for machine-code programs), $C800-$CFFF (Turbo tape routines)",
         module="COMX35_PRINTER_CARD",
         description="F&M variant of the parallel printer card ROM (card id 1): 4 KB. The first 2 KB are the parallel ROM plus three more entries (choice table, character choice and recall); the second 2 KB hold turbo tape routines "
                     "(`PSAVE+`, `PLOAD+`, `DSAVE+`, `DLOAD+`) used by the TOS commands of F&M BASIC. The version printed by the ROM is V1.00.",
         notes="The choice table lies outside the table that the selector uses, so it can be run only with `CALL`; the same routine is also one of the ordinary entries. The tape entries have no `CARD` form and no select code."),
    dict(id=FW_USB10, code="COMX35_USB_CARD_V10", name="Superboard Firmware V1.0",
         rom_range="$C000-$C025 (Header with the card id and the banner text, then three jumps from `$C010`: the first is the start-up entry, the other two are internal), $C026-$C17F (Table of the 22 `USB` words, each with a jump to its routine), $C180-$DFFF (Routines and messages of the commands)",
         module="COMX35_SUPERBOARD",
         description="Early firmware of the `USB` card (the Superboard before V1.2): one 8 KB ROM image with the banner `USB CARD V1.0`, a jump entry after the header (followed by two internal ones) and a table of 22 command words "
                     "(`USB` followed by `PSAVE`, `PLOAD`, `CAT`, `CD` and so on). The manual describes V1.2 only: what each word does is inferred from the same word in V1.2 and from the routine in the ROM (the messages it holds and the ports it uses); `OLD` and `SELECT` were not traced further (da verificare).",
         notes="Different from the V1.2 banks, where the first entry of bank 0 jumps to the routine that handles the `USB` statement. The boundaries of the three blocks are approximate (the table ends at the word `SCREEN`). In the table each word is preceded by the jump to its routine and, for some words, by a token byte. "
               "The words are the ones the table holds; the arguments of each command were not read."),
    dict(id=FW_DOS, code="COMX35_DISK_CONTROLLER_CARD_FIRMWARE", name="Disk Controller Card Firmware",
         rom_range="$C000-$C9FF (Card header and disk driver: the subroutine DRIVER at `$C002` reads and writes one sector), $CA00-$CFFF (Directory listing text), $D000-$DFFF (DOS command parser, file routines and messages)",
         module="COMX35_DISK_CONTROLLER_CARD",
         description="ROM of the disk controller card (card id 3): 8 KB. It holds the routine that reads and writes one sector, the text of the `DOS CAT` listing, "
                     "and the parser and file routines of the `DOS` statement of the expansion box. Its commands are the forms of the `DOS` statement; each has an entry in the dialect.",
         notes="The three blocks of the range are inferred from the position of the code and of the texts (the boundaries are approximate); nothing was run. "
               "The parser calls a handler in RAM that is not in this ROM (see the DOS layer)."),
    dict(id=FW_80, code="COMX35_80COL_CARD_FIRMWARE", name="80-Column Card Firmware (Versions 1.0 and 1.1)",
         rom_range="$C000-$C5BF (Code and tables: the title text ends at `$C00F` and the start-up entry is `$C010`; the key dispatch is at `$C29B`; the words of the keyword mode start at `$C4F0`), $C5C0-$C7FE (Not used: blank bytes), $C7FF-$C7FF (One byte, `$5E`: purpose not known), $C800-$CFFF (Character generator: 256 characters of 8 bytes)",
         module="COMX35_80COL_CARD",
         description="ROM of the 80-column video card (card id 4): 4 KB. The only entry that BASIC reaches is the start-up, called by `CARD S` of the box; "
                     "the card then works through the keyboard and screen hooks. The two versions have the same code and the same functions: "
                     "version 1.1 differs from version 1.0 only in the version digit of the title text and in the shape of 11 characters of the character generator "
                     "(for example `$5E` is an arrow pointing up in 1.0 and a caret in 1.1); no other difference was found (the reason for the change is not stated).",
         notes="`CARD S` stores the slot of the card and starts it; `CARD Q` of the box restores the 40-column hooks. The code starts right after the title text: the manual gives a start one byte later, "
               "which skips the first instruction, and both work because the start routine of the box already sets the register that instruction sets. "
               "The Reset key must not be used while the board is on: control goes back to the 40-column output. [60002] sec. 2.2.7"),
    dict(id=FW_BOX, code="COMX35_EXPANSION_BOX_FIRMWARE", name="Expansion Box EPROM", kind="OTHER", no_machine=True,
         rom_range="$1000-$17FF (Copy of the BASIC ROM with 8 bytes changed), $E800-$EFFF (Box firmware)",
         module="COMX35_EXPANSION_BOX",
         description="The 4 KB EPROM of the expansion box (file expansion.bin). Its first half replaces a part of the BASIC ROM, and its second half holds the box firmware, "
                     "which handles `CARD` and `DOS` and finds the interface cards in the four slots.",
         notes="The EPROM (2732) is chip-selected at `$E800-$EFFF` and at `$1600-$17FF`, manual 3.1; found by comparing the file with comx35.bin.",
         areas=[("$000-$7FF", "$1000-$17FF", "Copy of the BASIC ROM with 8 bytes changed: `$1227-$122A` `POUT` becomes `CARD` (`$AD`), `$1558-$155B` handlers of `DOS` and `CARD` both become `$E817`"),
                ("$800-$FFF", "$E800-$EFFF", "Box firmware (code up to about `$EDA5`, then `$FF`)")]),
    dict(id=FW_RAM, code="COMX35_RAM_CARD_FIRMWARE", name="Bank-Switched RAM Card Routines",
         rom_range="$E800-$EFFF (Expansion box ROM: the routines that select the RAM bank and tell which one is selected)", module="COMX35_RAM_CARD",
         description="The RAM card has no ROM of its own: choosing its bank is done by routines in the ROM of the expansion box. The box looks for the card by writing a test value in the card window of each slot "
                     "and reading it back, so the card needs no identification number; the bank number (0 to 3) goes to the bank latch.",
         notes="Read in the ROM of the box (`expansion.bin`) and in the box manual; nothing was run. The text `NO RAM CARD` is printed when no slot answers. The routine table of the box manual gives `WHO` and `BANK` at addresses that differ from the routines in the ROM image by 32 and 16 bytes (the same bytes are in the F&M box ROM 3.2): the image is taken as correct and the manual as misprinted (da verificare)."),
    dict(id=FW_EPS, code="COMX35_FM_EPROM_SWITCHBOARD_FIRMWARE", name="F&M EPROM Switchboard Program (Versions 1.1 and 1.2)",
         rom_range="$C000-$C0FF (Code and texts: saving of the registers, the lines `CURRENT EPROM = ` and `EPROM NOT AVAILABLE`), $C100-$C1FF (Selection of an EPROM and the messages `PROGRAM NOT FOUND` and `PROGRAM LOADED / START WITH RUN`), $C200-$C47F (List of the available EPROMs: title, size, file name and use of RAM), $C480-$C7FF (Number tables, program loading and the words `CLOCK-ON` and `CLOCK-OFF`)",
         module="COMX35_FM_EPROM_SWITCHBOARD",
         description="Program of the EPROM switchboard of F&M, 2 KB. It starts by saving the registers of the computer, shows the EPROM selected at the moment (`CURRENT EPROM =`), lists the EPROMs "
                     "of the card (size in K, file name and the use of RAM, or NONE), selects another one and, for the programs that the card holds, copies the program into memory and tells the person to start it with `RUN`. "
                     "The messages are in English; `NO DISK CARD` is printed when the program needs the disk card and does not find it. The two versions are identical except for one byte at `$C100`, "
                     "the target of a branch (`$D4` in 1.1, `$DA` in 1.2); what that branch changes was not traced.",
         notes="The header of the ROM is not that of a card of the box (it begins with the saving of the registers, with no id byte), so `CARD S` does not reach it: how the program is started was not documented; the box handler tested letters are `S`, `T`, `P`, `B` and `Q` and the program is entered at its first address (da verificare). "
               "The three blocks of the range are inferred from the position of the code and of the texts (approximate). Nothing was run."),
    dict(id=FW_EPS_SB, code="COMX35_FM_EPROM_SWITCHBOARD_SUPERBOARD_FIRMWARE", name="F&M EPROM Switchboard Program (Superboard Variant)",
         rom_range="$C000-$C002 (A jump to `$E330`, in the firmware of the Superboard), $C003-$C03F (Blank bytes: the part that saves the registers in the other versions), $C040-$C7FF (Same program as the other versions, without the line `CURRENT EPROM =`, with `NO RAM FOUND` and without `CLOCK-ON` and `CLOCK-OFF`)",
         module="COMX35_FM_EPROM_SWITCHBOARD",
         description="Variant of the program of the EPROM switchboard that begins with a jump into the firmware of the Superboard instead of saving the registers itself, so that the Superboard firmware does that part. "
                     "About 343 bytes differ from version 1.2: the opening code, the missing line `CURRENT EPROM =` and the words `CLOCK-ON` and `CLOCK-OFF`, and the message `NO RAM FOUND` that the other versions do not have. "
                     "The list of the EPROMs and the messages of loading are the same.",
         notes="Which version is older, and what the Superboard firmware does for this program, were not established (da verificare). Nothing was run."),
    dict(id=FW_PLOT, code="COMX35_PLOTTER_CARD", name="COMX-35 Printer Interface Card (Plotter)",
         rom_range="Not on the card (The PL-80 plotter has its own microcontroller ROMs with the strokes of its characters, the built-in Pica set and the optional font packs; no code of the COMX-35 card is specific to it)",
         module="COMX35_PRINTER_CARD",
         description="The PL-80 is a four-pen plotter connected to the printer interface card (Centronics parallel). It is driven by a stream of characters: in text mode the control codes of the Text list move the paper "
                     "and the pen and choose the print size, and the code 18 switches to graphics mode, where each command is a letter followed by numbers separated by commas and ended by a line feed. "
                     "The plotting area is 192 mm wide with a step of 0.2 mm and a top speed of 92 mm/s; the pens are black, red, green and blue; in text mode it prints 80 characters per line (40 enlarged) at 10 characters per second.",
         notes="The brochure gives the names, codes and functions; the arguments of the Graphics commands come from the demonstration programs and are inferred. The operation manual of the plotter is not in the folder. The ROM images of the plotter hold the strokes of the characters: each byte gives a direction (eight), a length (up to 7 steps) and whether the pen is down, and a flag ends the character; the optional font packs begin with the number of sets and a directory. "
               "**How the programs drive it**: every demonstration sends its bytes one at a time through the output routine of BASIC, so the characters reach the plotter when the printer is switched on on the card; at the end each one calls the printer-off entry of the card. Commands are written one per line, ended by a carriage return, but several may follow each other on a line without any separator (for example `M50,-50` and `O`, or `Q3` and `PROTATE`); `P` takes the rest of the line as text. Coordinates are whole numbers, positive or negative, in steps of 0.2 mm; the pen lines in the demonstrations run from about -900 to +930. One more letter, `C`, is sent once (`C0`): it is not in the brochure and the emulator ignores it, so it is probably a leftover of programs written for a related plotter, where `C` chooses the pen. "
               "The card needs no command of its own for the plotter: the characters are sent with the ordinary `PRINT` once the card is on, and the functions of the card are those of the parallel printer firmware."),
]


DOS_COMMANDS = [  # name, syntax (symbolic), description: one per form of dos.FORMS, in the same order
    ("List the disk", "DOS CAT [/drive]", "Lists the files of the disk: disk name, free blocks and, for each file, number, name, type, size and protection."),
    ("Save a BASIC program", "DOS SAVE,file [/drive]", "Saves the BASIC program in memory to a file of type BAS."),
    ("Save an assembler program", "DOS SAVE,file,start,end [/drive]", "Saves the bytes between a start and an end address to a file of type ASM."),
    ("Save a Forth program", "DOS SAVE,file,F [/drive]", "Saves a Forth program to a file of type FTH."),
    ("Save an assembler and BASIC program", "DOS SAVE,file,start [/drive]", "Saves an assembler part and the BASIC program together, to a file of type A&B."),
    ("Save a binary file", "DOS SAVE,file,start,end,B [/drive]", "Saves a block of memory to a file of type BIN."),
    ("Load a program", "DOS LOAD,file [/drive]", "Loads a program file into memory without running it."),
    ("Run a BASIC program", "DOS RUN,file [/drive]", "Loads a BASIC program file and runs it."),
    ("Run an assembler program", "DOS URUN,file [/drive]", "Loads an assembler program file and runs it; the utilities of the DOS disk are started this way."),
    ("Delete a file", "DOS DEL,file [/drive]", "Deletes a file; refused when the file is protected against deletion."),
    ("Rename a file", "DOS REN,old file,new file [/drive]", "Gives a new name to a file; the contents are not touched."),
    ("Reinitialise the DOS", "DOS NEW", "Resets the DOS; needed after a reset and after a DOS error."),
    ("Create a text file", "DOS CREATE,*work,file [,/R(length)] [/drive]", "Creates a text file, sequential or with fixed-length records, and opens it under a work number."),
    ("Open a text file", "DOS OPEN,*work,file [/drive]", "Opens an existing text file under a work number."),
    ("Close a text file", "DOS CLOSE [,*work]", "Closes one text file, or all of them when no work number is given."),
    ("Write arrays to a text file", "DOS WRITE,*work,array [, array ...]", "Writes whole arrays to an open text file, the first array first."),
    ("Write arrays alternately", "DOS WRALT,*work,array [, array ...]", "Writes one element of each array in turn."),
    ("Read arrays from a text file", "DOS READ,*work,array [, array ...]", "Reads whole arrays from an open text file."),
    ("Read arrays alternately", "DOS RDALT,*work,array [, array ...]", "Reads one element of each array in turn; pairs with the alternate write."),
    ("Append to a text file", "DOS APPF,*work,file [/drive]", "Opens a text file with its pointers at the end, so that new data follows the old."),
    ("Set the read pointer", "DOS PUTRD,[*work,] pointer", "Sets the read pointer of a random-access text file."),
    ("Get the read pointer", "DOS GETRD,[*work,] variable", "Puts the value of the read pointer in a numeric variable."),
    ("Set the write pointer", "DOS PUTWR,[*work,] pointer", "Sets the write pointer of a random-access text file."),
    ("Get the write pointer", "DOS GETWR,[*work,] variable", "Puts the value of the write pointer in a numeric variable."),
]
assert len(DOS_COMMANDS) == len(dos.FORMS)


PLOTTER_COMMANDS = [  # group, name, syntax, description, evidence, page
    ("Text", "Backspace", "BS (code 8)", "Moves the pen one character back.", "MANUAL", "table Text"),
    ("Text", "Line feed", "LF (code 10)", "Moves the paper up by one row.", "MANUAL", "table Text"),
    ("Text", "Reverse line feed", "VT (code 11)", "Moves the paper down by one row.", "MANUAL", "table Text"),
    ("Text", "Select character sets", "FF n (code 12)", "Selects the character set to print with: n is written as decimal digits right after the code, 0 for the built-in Pica set and 1 and up for the sets of the optional font ROM (Italic, Emphasized, Outline, French, German, Japanese, Indian); a number above the sets present gives set 0. The digits are read by the emulator that way; not confirmed on the real plotter.", "MANUAL", "table Text; Emma 02 printer.cpp"),
    ("Text", "Carriage return", "CR (code 13)", "Moves the pen to the left margin.", "MANUAL", "table Text"),
    ("Text", "Set enlarged printing", "SO (code 14)", "Switches on the enlarged mode, 40 characters per line.", "MANUAL", "table Text"),
    ("Text", "Change pen", "SI (code 15)", "Changes the pen to the next colour.", "MANUAL", "table Text"),
    ("Text", "Select graphics mode", "DC2 (code 18)", "Switches from text mode to graphics mode: what follows is read as Graphics commands.", "MANUAL", "table Text"),
    ("Text", "Cancel enlarged printing", "DC4 (code 20)", "Goes back to normal size, 80 characters per line.", "MANUAL", "table Text"),
    ("Text", "Select line spacing", "ESC n (code 27)", "Chooses the size of the line spacing: n is written as decimal digits right after the code and the rest of the line is ignored. The emulator adds 5 to n and uses the result between the lines; not confirmed on the real plotter.", "MANUAL", "table Text; Emma 02 printer.cpp"),
    ("Graphics", "Move the pen home", "H", "Moves the pen to the origin defined at the moment. No argument was seen in the demonstration programs.", "INFERRED", "table Graphics; demos"),
    ("Graphics", "Draw a line", "D x,y", "Draws a straight line from the pen to the absolute coordinates x,y (whole numbers, which may be negative).", "INFERRED", "table Graphics; demos"),
    ("Graphics", "Move the pen", "M x,y", "Moves the pen, without drawing, to the absolute coordinates x,y.", "INFERRED", "table Graphics; demos"),
    ("Graphics", "Draw a line relative to the pen", "I x,y", "Draws a straight line to the point that is x steps and y steps away from the pen.", "INFERRED", "table Graphics; demos"),
    ("Graphics", "Move the pen relative to its position", "R x,y", "Moves the pen, without drawing, by x steps and y steps.", "INFERRED", "table Graphics; demos"),
    ("Graphics", "Choose the line type", "L n", "Chooses between a solid line (0) and a broken one (any other value). The brochure says only \"solid or broken\"; the demonstration programs and the emulator use 0 and 1. The pitch of the broken line comes from the line scale.", "INFERRED", "table Graphics; demos; Emma 02 printer.cpp"),
    ("Graphics", "Set the pitch of a broken line", "B n", "Sets the pitch of the broken line (the brochure calls it the line scale): it chooses one of 16 dash patterns, which is why the demonstration of the 16 line types sends the values 0 to 15.", "INFERRED", "table Graphics; demos; Emma 02 printer.cpp"),
    ("Graphics", "Draw an axis", "X axis,step,interval", "Draws a coordinate axis from the pen position, with marks. The first number is 1 for the X axis and 0 for the Y axis, the second is the distance between two marks (a negative value draws the axis in the opposite direction) and the third is the number of marks (1 to 255). The meaning comes from the manual of a related four-pen plotter and agrees with the three uses in the demonstration programs (`X0,20,10`, `X0,50,5`, `X1,60,8`); the emulator does not draw axes. Not confirmed on the PL-80: da verificare.", "INFERRED", "table Graphics; demos; DPL-400 manual"),
    ("Graphics", "Print characters", "P text", "Prints the characters that follow, up to the end of the line, at the pen position, in graphics mode. A line such as `PROTATE` prints ROTATE.", "INFERRED", "table Graphics; demos; Emma 02 printer.cpp"),
    ("Graphics", "Set the character size", "S n", "Sets the size of the characters printed with `P`: n from 0 (the smallest, 80 characters per line) to 63; the brochure says there are 64 sizes. The width of a character grows with n + 1. Seen in the demonstration programs: 0 and 1.", "INFERRED", "table Graphics; demos; Emma 02 printer.cpp"),
    ("Graphics", "Rotate the characters", "Q n", "Sets the direction in which `P` prints, n from 0 to 3: 0 left to right, 1 top to bottom, 2 right to left (upside down), 3 bottom to top (the directions come from the manual of a related plotter; the emulator turns the characters by a quarter turn for each step). The demonstration of the rotation uses 3, 2, 1 and then 0.", "INFERRED", "table Graphics; demos; DPL-400 manual"),
    ("Graphics", "Select the pen", "J n", "Selects the pen: 1 black, 2 red, 3 green, 4 blue (the emulator starts with 1). The demonstration programs also send 0, whose effect was not found: da verificare.", "INFERRED", "table Graphics; demos; Emma 02 printer.cpp"),
    ("Graphics", "Set the origin", "O", "Sets the origin at the present position of the pen; `H` and the absolute coordinates refer to it afterwards. No argument.", "INFERRED", "table Graphics; demos; Emma 02 printer.cpp"),
    ("Graphics", "Select text mode", "T", "Goes back to text mode and moves the pen to the left margin. No argument.", "INFERRED", "table Graphics; demos; Emma 02 printer.cpp"),
]

def generate():
    out = ["-- " + "=" * 69, "--  BASIC 2 BASIC - COMX-35 cards: entries and ways to reach them (CARD / CALL / PSEL)",
           "--  GENERATED FILE from data/comx35_110_cards.py: edit that file and regenerate.", "-- " + "=" * 69, "",
           "PRAGMA foreign_keys = ON;", "BEGIN;", ""]
    w = out.append
    for s in SOURCES:
        w(row("source", dict(zip(("id", "title", "author", "publisher", "year", "kind", "url", "notes"), s))))
    for fw in FIRMWARE:
        w("INSERT INTO firmware (id, machine_id, hardware_module_id, code, name, kind, rom_range, description, notes) VALUES "
          f"({fw['id']}, {'NULL' if fw.get('no_machine') else c.COMX35}, (SELECT id FROM hardware_module WHERE code = {q(fw['module'])}), {q(fw['code'])}, {q(fw['name'])}, {q(fw.get('kind', 'CARD_ROM'))}, "
          f"{q(fw['rom_range'])}, {q(clean_text(fw['description'], FW_MANUAL.get(fw['id'], 2)))}, {q(clean_text(fw['notes'], FW_MANUAL.get(fw['id'], 2)))});")
        for _pos, (_fo, _cpu, _cont) in enumerate(fw.get("areas", ()), start=1):
            w(row("firmware_rom_area", dict(firmware_id=fw["id"], position=_pos, file_offsets=_fo, cpu_address=_cpu, contents=_cont, notes=None, evidence="INFERRED")))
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
        # the unused (DUMMY) entries of the table are commands too (they print the message of "no such command"): each is
        # listed with its CARD number, between the others, and its three ways of calling it are aliases
        for n_, k_ in enumerate(SLOTS[var]):
            if k_ is None:
                CAT["DUMMY%d" % n_] = ("Unused entry %d" % (n_ + 1), 0xC050 + 16 * n_,
                                       "The table of the card has a slot for this number but no routine in this ROM: the entry is a `DUMMY` that only prints the message `%s`." % MSG[var],
                                       "INFERRED", "entry table at $C040-$C0FF", None, None, None)
        keys = ["PSEL"] + [k if k else "DUMMY%d" % n_ for n_, k in enumerate(SLOTS[var])]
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
            if key is None:
                key = "DUMMY%d" % n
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
                                   description="Initialises the board: loads the registers of the video controller, clears the screen memory, zeroes the variables of the board "
                                               "and puts the keyboard and the screen hooks of the BASIC on the routines of the board.",
                                   evidence="INFERRED", source_id=SRC_80_ROM, page="`$C010`")))
    node += 1
    w(row("syntax_node", dict(id=node, firmware_command_id=cid, parent_id=None, position=1, kind="SEQUENCE")))
    root = node
    for j, t in enumerate(["CALL", "(@C010)"], start=1):
        node += 1
        w(row("syntax_node", dict(id=node, firmware_command_id=cid, parent_id=root, position=j, kind="LITERAL", text=t, attached=1 if j > 1 else 0)))
    access(FW_80, "CALL", "CALL (@C010)", "START", src=SRC_80_ROM, page="`$C010`")
    access(FW_80, "CARD", "CARD Sn", "START", par_=1, last=4, src=SRC_BOX_ROM, page="box handler $EB57",
           notes="n is the slot (1-4) that holds the card: the box selects it, stores its slot byte in `$BF44` and calls `$C010` (card id 4). The number is mandatory (0 or 5 or more: syntax error). `CARD S4` with the board in slot 4 starts it (the MC6845 window shows the screen) and `CARD Q` goes back to 40 columns (TESTED on the Emma 02); `CALL (@C010)` and `CALL (@C011)` did not start it in the same test.")
    access(FW_80, "CALL", "CALL (@C011)", "START", ev="MANUAL", src=col.SRC_MAN80, page="software reference",
           notes="The manual gives `$C011` as the start. The byte at `$C010` is `SEX R2` and the CALL handler (`$2C07`, `STXD`) already runs with X = R2, so starting at `$C011` has the same effect as `$C010` (checked in the code of both versions 1.0 and 1.1, not run).")

    # ---- Superboard V1.2 (manual appendix B + sb.e000.bin): the CARD sub-commands of its expansion ROM and the bank 0 entry
    def plain_command(fw, cid, pos, name, syntax, descr, ev, src, page, toks, entry_id=None):
        nonlocal node
        w(row("firmware_command", dict(id=cid, firmware_id=fw, position=pos, name=name, syntax=syntax, description=descr, evidence=ev,
                                       source_id=src, page=page, entry_id=entry_id)))
        node += 1
        root = node
        w(row("syntax_node", dict(id=root, firmware_command_id=cid, parent_id=None, position=1, kind="SEQUENCE")))
        for j, t in enumerate(toks, start=1):
            node += 1
            w(row("syntax_node", dict(id=node, firmware_command_id=cid, parent_id=root, position=j, kind="LITERAL", text=t, attached=1 if j > 1 else 0)))
        cmd_id[(fw, name)] = cid

    plain_command(FW_80, D + 4002, 2, "Leave the 80-column display", "CARD Q",
                  "Statement of the expansion box that gives up the 80-column display: the BASIC goes back to the 40-column keyboard and screen routines (the same as the [[CNTL]] + [[Q]] key of the board). "
                  "Until it is done the 80-column display has priority over the 40-column one.",
                  "MANUAL", col.SRC_MAN80, "2.2.6", ["CARD", "Q"])  # no access row: the schema asks a number for CARD
    w("INSERT INTO firmware_command_action (firmware_command_id, action_id, coverage, notes) SELECT %d, id, 'FULL', NULL FROM action WHERE code = 'SCREEN_80COL_QUIT';" % (D + 4002))
    # the keys of the board are key_code rows of the 80-column layer (comx35_210_keys.py)
    # ---- disk controller card: one command per form of the `DOS` statements (the entries of the DOS layer carry the details)
    for k, (name, syn, descr) in enumerate(DOS_COMMANDS, start=1):
        form = dos.FORMS[k - 1]
        subs = []
        for f_ in dos.FORMS:
            if dos.sub_of(f_) not in subs:
                subs.append(dos.sub_of(f_))
        eid_ = dos.D + 1000 + subs.index(dos.sub_of(form)) + 1
        plain_command(FW_DOS, D + 6500 + k, k, name, syn, descr, "MANUAL", c.SRC_DOS, form["page"], [syn], entry_id=eid_)
        for acode, cov, anote in form["actions"]:
            w("INSERT INTO firmware_command_action (firmware_command_id, action_id, coverage, notes) SELECT %d, id, %s, %s FROM action WHERE code = %s;"
              % (D + 6500 + k, q(cov), q(anote), q(acode)))
    SBP = "Slot And Card Access (p. 46)"
    plain_command(FW_SB, D + 5001, 1, "Select the bank of slot 4", "CARD Bx",
                  "Selects a bank of the Superboard in slot 4: banks 0 to 7 are ROM banks that hold the `USB` firmware and banks 8 to 14 are RAM banks of 8 KB. The bank appears in the card window of the memory. "
                  "Bank 15 is refused, because the firmware keeps its own data in it. The number can follow the letter (`CARD B7`) or be in brackets (`CARD B(7)`); a variable or an expression must be in brackets. "
                  "`CARD B` with no number tells the bank selected now, 0 to 15: it is printed, or given to an integer variable (`INT = CARD B`).\n\n"
                  "The command only selects the bank; it runs nothing on the card. In the code (`$EA69`, in `sb.e000.bin`) the bank bits go to the slot latch (output 1) and to the slot byte `$BF42`.",
                  "MANUAL", SRC_SB, SBP, ["CARD", "Bx"])
    w("INSERT INTO firmware_command_action (firmware_command_id, action_id, coverage, notes) SELECT %d, id, 'FULL', NULL FROM action WHERE code = 'MEM_BANK_SELECT';" % (D + 5001))
    plain_command(FW_SB, D + 5002, 2, "Select the slot", "CARD Sx",
                  "Selects slot x (1 to 4) so that its card appears in the card window; the number can follow the letter or be in brackets, as for `CARD B`. `CARD S` with no number tells the slot selected now (`INT = CARD S`). "
                  "`CARD S0` and `CARD S4` do the same as `USB`: they select the Superboard in slot 4 with bank 0. When the card found has an identification number of 5 or more (the Superboard has 33), its start-up routine is run.\n\n"
                  "In the code (`$EB57`) the bank bits are kept, the slot is selected, the card id is read at `$C001` and, for an id of 5 or more, `$C010` of the selected bank is called, as in the original box ROM. The code accepts 0 to 4.",
                  "MANUAL", SRC_SB, SBP, ["CARD", "Sx"])
    w("INSERT INTO firmware_command_action (firmware_command_id, action_id, coverage, notes) SELECT %d, id, 'FULL', NULL FROM action WHERE code = 'SYS_CARD_SELECT';" % (D + 5002))
    plain_command(FW_SB, D + 5003, 3, "Find and select a card type", "CARD Fx",
                  "Searches the four slots for a card of type x and selects it. With an integer variable in front (`INT = CARD F1`) it gives the slot where the card was found, or 0 when there is none. "
                  "The types are: 1 standard printer card, 2 thermal printer card, 3 floppy disk card, 4 80-column card, 5 EPROM programmer, 6 network card and 33 the Superboard (always in slot 4). "
                  "The number can follow the letter or be in brackets, as for `CARD B`.\n\nIn the code the handler is at `$EBD5` and the search routine at `$E655`; the code accepts 0 to 254.",
                  "MANUAL", SRC_SB, SBP, ["CARD", "Fx"])
    w("INSERT INTO firmware_command_action (firmware_command_id, action_id, coverage, notes) SELECT %d, id, 'FULL', NULL FROM action WHERE code = 'SYS_CARD_SELECT';" % (D + 5003))
    plain_command(FW_SB, D + 5004, 4, "USB command handler of bank 0", "CALL (@C010)",
                  "Bank 0 of the card ROM, at `$C010`: `LBR $C915`, the routine that handles the `USB` statement; it is meant to be reached with `USB`, `CARD S0` or `CARD S4` "
                  "(the other banks have their own `LBR` at `$C010`: bank 1 errors, bank 2 help, ...). The `USB` command table starts at `$C013`.",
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
    # only the first entry is kept: `$C013` is the routine that compares the typed word with the command table (it copies
    # the table header to RAM and walks the words) and `$C016` is a short stub that saves RE, stores R9 and jumps back to
    # `$C010`: neither is meant to be called by the user.
    plain_command(FW_USB10, D + 6001, 1, "Start-up of the card (V1.0)", "CALL (@C010)",
                  "Called by `CARD S4` of the box (card id 33, an id of 5 or more calls the first entry of the card); the entry jumps to the start-up routine of the card.",
                  "INFERRED", SRC_USB10, None, ["CALL", "(@C010)"])
    access(FW_USB10, "CALL", "CALL (@C010)", "Start-up of the card (V1.0)", ev="INFERRED", src=SRC_USB10, page="header of usb_super.bin",
           notes="Jump `LBR $C742` read in the ROM image (8 KB at `$C000`).")
    V10 = [  # word, jump target, name, description
        ("PSAVE", 0xC2D9, "Save a program to the PC", "Saves the program to a file of the PC; same word as in V1.2."),
        ("PLOAD", 0xC631, "Load a program from the PC", "Loads a program from a file of the PC; same word as in V1.2."),
        ("DSAVE", 0xC2D9, "Save the variables to the PC", "Saves the strings and arrays to a file of the PC; same word as in V1.2."),
        ("DLOAD", 0xC8C4, "Load the variables from the PC", "Loads the strings and arrays from a file of the PC; same word as in V1.2."),
        ("CAT", 0xC829, "List the PC directory", "Lists the directory of the PC; same word as in V1.2. The routine holds the heading of the directory list (`DIRECTORY :`, `FILE NAME TYPE SIZE`)."),
        ("CD", 0xC604, "Change the PC directory", "Changes the directory of the PC; same word as in V1.2."),
        ("SAVE", 0xC614, "Save to the PC", "Sends a fixed block of 5,760 bytes of memory to the PC through the `USB` port, with no file name: the word presets the start of the block and its length and calls the sending routine of the card. The word is not in V1.2."),
        ("LOAD", 0xCBA2, "Load from the PC", "Receives a block of 5,760 bytes from the PC through the `USB` port into the same fixed area of memory as `USB SAVE`, with no file name. The word is not in V1.2."),
        ("ROM", 0xC6C2, "Work with a ROM bank", "The routine first checks that the Super Box is present. Without a parameter it prints `CURRENT EPROM =` and `RAM BANK =` with the numbers; with a parameter it hands over to a routine of the Super Box ROM that was not traced, so it probably chooses the EPROM of the box. The word is not in V1.2."),
        ("RAM", 0xC65E, "Work with a RAM bank", "The routine first checks that the Super Box is present. `USB RAM (n)` selects RAM bank n, 0 to 7; a bigger number is an error. Without a number it prints the current EPROM and RAM bank, as `USB ROM` does. The word is not in V1.2, which has `CARD Bx`."),
        ("VER", 0xC88B, "Show the version", "Shows the version and the credits of the firmware (the routine holds the build text and the names of the designers); same word as in V1.2."),
        ("MKDIR", 0xCA8F, "Create a PC directory", "Creates a directory on the PC; same word as in V1.2."),
        ("RMDIR", 0xCAF6, "Remove a PC directory", "Removes a directory on the PC; same word as in V1.2."),
        ("DEL", 0xC010, "Delete a file on the PC", "Deletes a file of the PC; same word as in V1.2."),
        ("SELECT", 0xCB9A, "Select a bank or slot", "A word that V1.2 does not have (it has `CARD Bx` and `CARD Sx`). Its table entry leads to the start-up routine of the card, the one that saves the registers and reads the word after `USB`, so `USB SELECT` probably runs like `CARD S4` (not run: da verificare)."),
        ("OLD", 0xCB2C, "Restore the old program", "Restores the program that `NEW` or a reset cleared; same word as in V1.2. After checking for the Super Box the routine jumps into the ROM of the box, to a routine that copies a block of 96 bytes into the system variables of the computer, which fits a restore of the program pointers (not run: da verificare)."),
        ("CLOCKON", 0xCB39, "Show the clock", "The routine first checks that the Super Box is present. The routine changes the interrupt vector of the processor to the routine of the clock; V1.2 replaces the word with `USB CLOCK (x)`."),
        ("CLOCKOFF", 0xCB4B, "Hide the clock", "The routine first checks that the Super Box is present. The routine puts the normal interrupt vector back, which removes the clock; V1.2 replaces the word with `USB CLOCK (x)`."),
        ("JOYA", 0xCB6B, "Read joystick A", "The routine first checks that the Super Box is present. It reads the joystick input ports of the box into the result; V1.2 replaces the word with `USB JOY (x)`."),
        ("JOYB", 0xCC56, "Read joystick B", "The routine first checks that the Super Box is present. It reads the second set of joystick inputs of the box into the result; V1.2 replaces the word with `USB JOY (x)`."),
        ("LINE", 0xCC78, "Use the line editor", "Same word as in V1.2, where without arguments it switches to the line editor of the COMX (and with five arguments it draws a line). The V1.0 routine sets a flag in RAM to 1 (the F&M screen editor tests a flag of this kind); what the V1.0 word accepts was not traced."),
        ("SCREEN", None, "Use the screen editor", "Same word as in V1.2, where without an argument it activates the F&M screen editor (and with a colour number it sets the background). The V1.0 routine clears the same flag in RAM and shows the text `CURRENT`; what the V1.0 word accepts was not traced."),
    ]
    for k, (word, tgt, name, descr) in enumerate(V10, start=1):
        cid = D + 6100 + k
        d10 = descr
        plain_command(FW_USB10, cid, 1 + k, name, "USB " + word, d10, "INFERRED", SRC_USB10, "table of usb_super.bin", ["USB", word])
    # actions of the words that V1.2 documents with the same meaning (taken over as PARTIAL: the V1.0 arguments were not read)
    for word, act in (("PSAVE", "LINK_PROG_SAVE"), ("PLOAD", "LINK_PROG_LOAD"), ("DSAVE", "LINK_DATA_SAVE"), ("DLOAD", "LINK_DATA_LOAD"),
                      ("CAT", "DOS_DIRECTORY"), ("DEL", "DOS_DELETE")):
        k = [w_[0] for w_ in V10].index(word) + 1
        w("INSERT INTO firmware_command_action (firmware_command_id, action_id, coverage, notes) SELECT %d, id, 'PARTIAL', 'Same word as in V1.2; the arguments of the V1.0 word were not read.' FROM action WHERE code = '%s';" % (D + 6100 + k, act))
    access(FW_USB10, "CARD", "CARD S4", "Start-up of the card (V1.0)", par_=4, src=SRC_BOX_ROM, page="box handler $EB57",
           notes="Slot 4 of the box: the handler calls `$C010` (card id 33).")
    # ---- bank-switched RAM card: the routines of the expansion box
    plain_command(FW_RAM, D + 7001, 1, "Select a bank", "CARD Bm",
                  "Finds the RAM card and selects bank m, 0 to 3. The box tries each slot in turn: it selects the slot, writes a test byte at the start of the card window and reads it back; the first slot that answers holds the card. The bank number goes into two bits of the slot latch (port 1) and is also kept in the box RAM. A number of 4 or more is a syntax error, and `NO RAM CARD` is printed when no slot answers.",
                  "INFERRED", SRC_BOX_ROM, "box handler $EA6D", ["CARD", "Bm"])
    w("INSERT INTO firmware_command_action (firmware_command_id, action_id, coverage, notes) SELECT %d, id, 'FULL', NULL FROM action WHERE code = 'MEM_BANK_SELECT';" % (D + 7001))
    plain_command(FW_RAM, D + 7002, 2, "Show the current bank", "CARD B",
                  "With no number after the letter the box prints the number of the bank selected now, as one digit from 0 to 3 (read from the copy of the slot latch kept in the box RAM). The box manual lists a routine `WHO` for the same job, at an address that falls in the middle of the routine of `CARD Bm`; the routine that prints the bank starts elsewhere, so the manual address is probably wrong or belongs to another ROM version: da verificare.",
                  "INFERRED", SRC_BOX_ROM, "box handler $EAF0", ["CARD", "B"])
    access(FW_RAM, "CARD", "CARD Bm", "Select a bank", par_=0, last=3, ev="INFERRED", src=SRC_BOX_ROM, page="box handler $EA6D",
           notes="m is 0 to 3; a bigger number is a syntax error.")
    # ---- EPROM switchboard programs: the image starts with code at the first address of the card window
    for fw, cid, src_page, tail in ((FW_EPS, D + 8001, "image start",
                                     "The program begins by saving the registers and then shows the menu."),
                                    (FW_EPS_SB, D + 8101, "image start",
                                     "The first bytes of the image are a jump into the firmware of the Superboard, which does the opening part.")):
        plain_command(fw, cid, 1, "Start the switchboard program", "CALL (@C000)",
                      "Runs the program of the switchboard from the first address of the card window. " + tail + " The ROM has no card header and the `CARD` letters of the box (`S`, `T`, `P`, `B`, `Q`) do not lead to it, "
                      "so a call of the first address is the entry that fits the code; how the person normally starts it was not documented in the sources read: da verificare.",
                      "INFERRED", fwm.SRC_EPS, src_page, ["CALL", "(@C000)"])
        access(fw, "CALL", "CALL (@C000)", "Start the switchboard program", ev="INFERRED", src=fwm.SRC_EPS, page=src_page,
               notes="With the switchboard selected, so that its EPROM is in the card window.")
    # ---- plotter: the Text and Graphics commands of the PL-80
    for k, (grp, name, syn, descr, ev, page) in enumerate(PLOTTER_COMMANDS, start=1):
        src = SRC_PL_FOLDER if ev == "MANUAL" else SRC_PL_DPL if "DPL" in page else SRC_PL_EMMA if "Emma" in page else SRC_PL_DEMO
        w(row("firmware_language_command", dict(id=D + 8000 + k, firmware_id=FW_PLOT, group_name=grp, position=k, name=name, syntax=syn,
                                                description=descr, evidence=ev, source_id=src, page=page)))
    # General syntax of the plotter: how a command reaches it (shown as the table of values)
    for k_, (nm, notes_) in enumerate((
            ("Sending a command", "1. Switch the printer on with `CALL (@C070)`, so that the control codes are sent as they are (`CALL (@C060)` shows them as hex). 2. Send the codes of the Text commands, for example with `PRINT CHR$(18)`; the code 18 enters graphics mode. "
                                  "3. In graphics mode send one command per line: a letter, its numbers separated by commas, and a line feed. 4. Send `T` to return to text mode. 5. Switch the printer off with `CALL (@C050)`. Inferred from the demonstration programs."),
            ("Text command", "A control code sent as one character: `CHR$(n)` with n from 8 to 27 (see the list of the Text commands). `FF` and `ESC` are followed by a number written in decimal digits."),
            ("Graphics command", "One letter followed by numbers separated by commas and ended by a line feed, for example `D 100,50`; the letters are listed in the Graphics commands.")), start=1):
        w(row("parameter_kind", dict(id=D + 900 + 10 * (FW_PLOT - D) + k_, firmware_id=FW_PLOT, code=["SEQUENCE", "TEXT_CODE", "GRAPHICS_COMMAND"][k_ - 1], name=nm,
                                     nature="FREE_TEXT", type_class_id=None, radix=None, digits_kept=None, notes=notes_)))
    w("COMMIT;")
    return "\n".join(out) + "\n"


if __name__ == "__main__":
    path = os.path.join(HERE, "comx35_110_cards.sql")
    text = generate()
    tmp = path + ".tmp"
    with open(tmp, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    os.replace(tmp, path)
    print("written", path, len(text), "bytes")
