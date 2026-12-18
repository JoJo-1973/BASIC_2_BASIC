"""BASIC 2 BASIC - COMX-35 printer interface card layer (layer COMX35_PRINTER_layer; the dialects are in comx35_zmodules.py).

Generates data/comx35_printer.sql:   python data/comx35_printer.py
Needs data/comx35.sql loaded first (build_database.py reads data/*.sql in name order).
ID block: the COMX-35 block, sub-block 580000+.

The card adds NO keyword: it is driven with the core statement CALL, in the form CALL (@C040,n) (n = 0..10) or by the
direct address of each routine. Sources: the Dutch manual "Gebruiksaanwijzing COMX printer interface kaart" (4 printed
sheets, read on the page images) and the ROM printer.bin (2 KB, parallel output interface V1.00). Nothing was run on a
real card. The manual describes V2.00 (serial and parallel), the ROM is V1.00 (parallel only): the differences are listed.
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import comx35 as c
from comx35 import q, row

D = c.ID + 80000
L_PR = D + 1
SRC_MAN, SRC_ROM = D + 2, D + 3

SOURCES = [
    (SRC_MAN, "Gebruiksaanwijzing COMX printer interface kaart", "COMX World Operations", "COMX World Operations", None, "MANUAL",
     None, "Year not stated. Dutch, 4 scanned sheets of two printed pages (local copy data/sources/comx35/comxprinterinterfacemanual.pdf): "
          "connecting the printer, the CALL commands, parallel printers (chapter 3), version numbers (4), RS-232C serial printers (5), "
          "the RAM settings, the appendix with the three machine code programs. Describes version V2.00. Read on the page images."),
    (SRC_ROM, "COMX-35 printer interface card firmware printer.bin", "COMX World Operations", "Emma 02 project (data/Comx)", None,
     "OTHER", None, "2,048 bytes at $C000-$C7FF, md5 3b93a1cb59106134c2a335b502e4f2ca; title `001 PARALLEL OUTPUT INTERFACE`, messages "
                    "`PARALLEL INTERFACE  V1.00`. Parallel interface only: the serial routines and the defaults at $C7FC-$C7FF of the "
                    "manual are not in it ($C7FC-$C7FF are $FF)."),
]
LAYER = dict(id=L_PR, code="COMX35_PRINTER_layer", name="COMX-35 printer interface card", kind="LAYER", author="COMX World Operations",
             year=None,
             notes="The printer interface card (parallel Centronics, or RS-232C serial in the version V2.00 described by the manual) has a 2 KB "
                   "ROM at `$C000-$C7FF` while the card is selected. It adds **no keyword**: every function is a `CALL`. `CALL (@C040,n)` "
                   "jumps to the routine at `$C050 + 16 x n` (n = 0 to 10; 11 or more prints `<NO-SUCH-COMMAND>`), so n = 0 is the same as "
                   "`CALL (@C050)`. With the expansion box the same routines are reached by `CARD Pm`, where m = n + 1. Once switched "
                   "on, the card sends to the printer every character that the BASIC prints (the output hook is changed), until "
                   "`CALL (@C050)` or a reset. The card checks by itself if the printer is serial or parallel (through the signal lines "
                   "of the cable; jumper J1 forces the parallel interface). Version numbers: the letter V and three digits; the first "
                   "changes with big changes, the second with changes that need a new assembly, the third with small ones.")
MESSAGES = [  # code, number, text, cause
    ("PRN_ERR_248", 248, "ERR CODE 248", "The printer is not ready (parallel card, after the key press that follows the driver messages): the program stops with this error and BASIC goes on normally. TESTED on the Emma 02 (2026-12-18): with `printer.bin` and with the F&M printer ROM 1.2, the first and the second call of `CARD P2` both end with `ERR CODE 248`. The manual (3.c) says error 80 for this case; the serial card (5.1.c) has the same text in the manual and was not tested."),
]

POINTERS = [  # name, kind, address, size, fixed, points_to, notes, evidence
    ("PSEL", "OTHER", None, None, 0xC040, "Entry of `CALL (@C040,n)`: it checks that n is 0 to 10 and jumps to `$C050 + 16 x n` (ROM `$C3CF`).", "Checked on the ROM: if the high byte of the parameter is not zero or the low byte is 11 or more, the routine jumps to the message `<NO-SUCH-COMMAND>` (`$C3F7`). Not stated in the manual.", "INFERRED"),
    ("INIT_FLAG", "OTHER", 0x41AE, 1, None, "Cleared by the reset (RT and [[SPACE]] bar). After the first `CALL` the card writes the initial values in `$41B0-$41B3` and sets bit 0 here; a later `CALL` does not copy them again, so the changes made with POKE survive.", None, "MANUAL"),
    ("SETTINGS_41B0", "OTHER", 0x41B0, 1, None, "Bits 0-5: number of stop bits (1 to 64; never set to 0). Bit 6: 1 = the special characters go straight to the printer, 0 = they are replaced by their hexadecimal value. Bit 7: 1 = the text is also shown on the TV, 0 = only on the printer.", "ROM default (V2.00) `$C7FC` = `$02`. See the table *Printer settings in RAM*.", "MANUAL"),
    ("SETTINGS_41B1", "OTHER", 0x41B1, 1, None, "Baud rate code: `$80` = 110, `$2E` = 300, `$16` = 600, `$0A` = 1200 baud.", "ROM default `$C7FD` = `$16` (600 baud).", "MANUAL"),
    ("SETTINGS_41B2", "OTHER", 0x41B2, 1, None, "Bits 0-3: data bits (5, 7 or 8). Bit 4: 1 = the parity bit is sent. Bit 5: 1 = even parity, 0 = odd (only if bit 4 is 1). Bit 6: 1 = the line feed characters are NOT sent to the printer.", "ROM default `$C7FE` = `$08` (8 data bits, no parity, line feed sent).", "MANUAL"),
    ("SETTINGS_41B3", "OTHER", 0x41B3, 1, None, "Pause after a carriage return, in units of 10 ms (0 to 255, so up to 2.55 s).", "ROM default `$C7FF` = `$05` (50 ms).", "MANUAL"),
    ("ROM_DEFAULTS", "START", None, None, 0xC7FC, "Four bytes of the V2.00 ROM that hold the initial values copied to `$41B0-$41B3`; to change them for good a new EPROM must be programmed.", "In the ROM of the file printer.bin (V1.00) these four bytes are `$FF`: the version has no serial settings.", "MANUAL"),
    ("MEMORY_DUMP", "OTHER", None, None, 0xC109, "Memory dump program (`CALL (@C109)` or `CALL (@C040,7)`).", None, "MANUAL"),
    ("MEMORY_COPY", "OTHER", None, None, 0xC10C, "Memory copy program, 256 bytes at a time.", None, "MANUAL"),
    ("MEMORY_MODIFY", "OTHER", None, None, 0xC10F, "Program to look at and change memory locations.", None, "MANUAL"),
]

TABLES = [
    ("COMX35_PRINTER_SETTINGS_RAM", "Printer settings in RAM (RS-232C card, V2.00)",
     "Manual 5.1 and 5.2 (the table of the RAM and ROM addresses and the bits). The values are those of the manual: the ROM printer.bin V1.00 does not have them.",
     ("RAM", "ROM", "Default", "Contents"),
     [("$41B0", "$C7FC", "$02", "bits 0-5 stop bits; bit 6 special characters to the printer (1) or replaced by hex (0); bit 7 TV also (1)"),
      ("$41B1", "$C7FD", "$16", "baud rate code: 110 = $80, 300 = $2E, 600 = $16, 1200 = $0A"),
      ("$41B2", "$C7FE", "$08", "bits 0-3 data bits (5, 7, 8); bit 4 send parity; bit 5 even parity; bit 6 no line feed"),
      ("$41B3", "$C7FF", "$05", "pause after CR in units of 10 ms")]),
    ("COMX35_PRINTER_SERIAL_PARAMETERS", "Serial interface parameters (RS-232C)",
     "Manual 1.g and 5.2: the choices asked by the settings program (C0B0), with the default. The manual's first list gives 110, 200, 600 and 1200 baud and "
     "the second 110, 200, 600, 1200 as well, but the baud code table has 300 and no 200: 300 is meant (INFERRED). The pause is 0-255 in the first list "
     "and 10-2550 ms in the second (units of 10 ms).",
     ("Parameter", "Possible values", "Default"),
     [("Baud rate", "110, 300, 600, 1200", "600"), ("Number of data bits", "5, 7, 8", "8"), ("Parity bit", "even, odd, none", "none"),
      ("Line feed character", "suppressed, not suppressed", "not suppressed"), ("Number of stop bits", "1 - 64", "2"),
      ("Pause after CR", "10 - 2550 ms (0 - 255 units)", "50 ms")]),
    ("COMX35_PRINTER_MESSAGES", "Messages of the card",
     "Manual 3 (parallel) and 5.1 (serial), and the ROM strings of printer.bin. The manual is V2.00, the ROM V1.00: the title text and the spelling of DEVICE NOT SELECT(ED) differ.",
     ("Where", "Text", "When"),
     [("Serial, V2.00 manual", "PRINTER DRIVER V2.00 / DEVICE NOT READY", "After a CALL, the DTR line (pin 20 of the RS-232 plug) is not high: the printer is not ready; the user must make it ready and press a key. If still not ready the program stops with an error (80 in the manual; 248 seen on the parallel card, see the table of errors)."),
      ("Parallel, V2.00 manual", "PARALLEL INTERFACE V2.00 / DEVICE BUSY OR OFF", "After a CALL the printer is not ready (paper out, off-line...); press a key to try again; an error if it is still not ready (80 in the manual; 248 tested)."),
      ("Parallel, V2.00 manual", "PRINTER DRIVER V2.00 / ACKNOWLEDGE FAULT, DEVICE NOT SELECT, DEVICE BUSY, PAPER EMPTY, DEVICE NOT SELECT, CHECK DEVICE HIT ANY KEY TO CONTINUE", "During printing: no acknowledge within 37 ms after a character (ASCII 0 is sent first), or the printer signals a fault. The program is not stopped until the key is pressed."),
      ("ROM V1.00 (`$C14F`)", "PARALLEL INTERFACE  V1.00 / <DEVICE  BUSY OR OFF>", "As the V2.00 text above."),
      ("ROM V1.00 (`$C19D-$C232`)", "PARALLEL INTERFACE  V1.00 / <ACKNOWLEDGE FAULT> <DEVICE BUSY> <PAPER EMPTY> <DEVICE NOT SELECTED> <CHECK DEVICE & HIT ANY KEY TO CONTINUE>", "As above."),
      ("ROM V1.00 (`$C3FC`)", "<NO-SUCH-COMMAND>", "`CALL (@C040,n)` with n of 11 or more.")]),
    ("COMX35_PRINTER_PARALLEL_START", "Start conditions of a parallel printer",
     "Manual 3.a-d: the printer is started only if all four conditions hold. A printer that does not set a line shows the messages of the table of messages. Manual 3.c: if the printer is not ready a key press is expected and an error follows (80 in the manual; 248 tested on the parallel card).",
     ("Signal", "Required"),
     [("BUSY", "low"), ("PAPER EMPTY", "low"), ("SELECTED", "high"), ("ACKNOWLEDGE", "received (within 37 ms after the first character, ASCII 0)")]),
    ("COMX35_PRINTER_EXAMPLES", "Examples in the manual",
     "Manual 2 (printed page 4): the three examples of the printer commands and the two examples in 1.b. None was run: the effects are the manual's.",
     ("Program", "Effect"),
     [("CALL (@C040,1): LIST: CALL (@C040,0)", "Prints the whole program on the printer (nothing on the TV). To print only lines 100 to 200: `CALL (@C040,1): LIST 100,200: CALL (@C040,0)`."),
      ("CPOS (0,0): CLS: CALL (@C040,1): LIST: CALL (@C040,0)", "Variant 1: nothing on the TV; with `CALL (@C040,3)` the short program is also shown on the TV."),
      ("CALL (@C060): LIST: CALL (@C050)", "Example 1: prints the whole program and switches the card off; the special characters are replaced by their hexadecimal value."),
      ("CALL (@C070): LIST: CALL (@C050)", "Example 2: as 1, but the special characters are printed too."),
      ("10 CALL (@C070)  20 FOR I=1 TO 128  30 PRINT I;CHR$(I);  40 NEXT  50 CALL (@C050)", "Example 3: line 10 switches the card on, line 30 prints the numbers and characters 1 to 128 (the printer may receive control characters and do strange things), line 50 switches off. The program can be stopped with CONTROL-P: the card is switched off automatically.")]),
    ("COMX35_PRINTER_ROM_MESSAGES", "Strings of the programs in printer.bin",
     "Read in the ROM (INFERRED, not in the manual): `START:` (`$C455`), `END  :` (`$C46D`), `TEST1` (`$C5C0`), `TEST  2` (`$C60F`), `HI-FAIL` (`$C635`), `LO-FAIL` (`$C652`), "
     "`SOURCE=` (`$C673`), `DEST=` (`$C684`), `COPY(Y/N) ?` (`$C697`), `WRITE FAIL AT` (`$C6C9`), `WRITE=` (`$C6E3`), `READ=` (`$C6F4`), `MODIFY ADDRESS:` (`$C714`), `CHANGE FAIL: M=` (`$C771`).",
     ("String", "Program"),
     [("START: / END  :", "memory dump (prompts)"), ("TEST1, TEST  2, HI-FAIL, LO-FAIL", "memory test of the dump program (not in the manual)"),
      ("SOURCE= / DEST= / COPY(Y/N) ? / WRITE FAIL AT / WRITE= / READ=", "memory copy"), ("MODIFY ADDRESS: / CHANGE FAIL: M=", "modify memory")]),
]
OPEN_QUESTIONS = [
    "The table at `$C100-$C108` (not in the manual) holds three driver entries, read from the code (2026-12-05, INFERRED): `$C100` sends the character in RF.1 to the printer (and to the screen when bit 7 of `$41B0` is set), "
    "`$C103` reads a key (`$000D`) and sends it to the printer (the keyboard echo), `$C106` sends a character to the printer only. Which of them the BASIC hooks use was not traced.",
    "The memory test strings (TEST1, TEST  2, HI-FAIL, LO-FAIL) are in the ROM at `$C5C0-$C652` but not in the manual: which program shows them?",
    "The memory copy example `CALL (@C10C, 12FF, 52FF)` is printed with three numbers: which is the source, which the target and what is the first number? The manual's text is not clear.",
    "`rs232.bin` (text `SERIAL INTERFACE  V1.00`) has what the manual describes for the serial card: the settings program `$C0B0` with the prompts of the manual and the defaults `02 16 08 05` at `$C7FC-$C7FF`. "
    "The manual's `V2.00` cannot be tied to the banner `V1.00` of the driver: the images are the serial driver, `printer.bin` is the older parallel one.",
    "The manual lists the baud rates 110, 200, 600, 1200 but the code table 110, 300, 600, 1200: the prompt of `rs232.bin` says `C)300` (`$C56A`), so 200 is a misprint for 300.",
    "Manual 3.d says a zero byte (ASCII 0) is sent first and 37 ms are awaited for the acknowledge; the ROM routine was not read to check the time.",
    "F&M turbo tape: does F&M BASIC call the entries `PSAVE+`, `PLOAD+`, `DSAVE+` and `DLOAD+` of the F&M printer card ROM? F&M BASIC has the words `TOS PSAVE`, `TOS PLOAD`, `TOS DSAVE`, `TOS DLOAD` and `TOS NEW` "
    "(numbers 64-72, strings in the ROM) and the first routine checks for a plus sign after the word, but the handler of `TOS` was not traced and the F&M manual (4 scanned Dutch pages) was not readable by OCR. "
    "Until it is known the four entries stay machine routines of the card.",
]


def generate():
    out = ["-- " + "=" * 69, "--  BASIC 2 BASIC - COMX-35 printer interface card layer",
           "--  GENERATED FILE from data/comx35_printer.py: edit that file and regenerate.", "-- " + "=" * 69, "",
           "PRAGMA foreign_keys = ON;", "BEGIN;", ""]
    w = out.append
    for s in SOURCES:
        w(row("source", dict(zip(("id", "title", "author", "publisher", "year", "kind", "url", "notes"), s))))
    w(row("layer", LAYER))
    for k, (code, number, text, cause) in enumerate(MESSAGES, start=1):
        w(row("error", dict(id=D + 600 + k, layer_id=L_PR, code=code, number=number, message=text, operation="ADD",
                            redefines_id=None, description=cause)))
    for k, text in enumerate(OPEN_QUESTIONS, start=1):
        w(row("open_question", dict(layer_id=L_PR, machine_id=None, position=k, question=text, resolved=0, notes=None)))
    for nm, kind, addr, size, fixed, points, notes, ev in POINTERS:
        w(row("memory_pointer", dict(layer_id=L_PR, area="OTHER", name=nm, kind=kind, address=addr, size=size,
                                     byte_order=None, fixed_value=fixed, points_to=points, variable_kind_id=None,
                                     notes=notes, evidence=ev, operation="ADD", redefines_id=None)))
    for k, (code, title, descr, cols, rows_) in enumerate(TABLES, start=1):
        tid = D + 5000 + k
        w(row("custom_table", dict(id=tid, code=code, title=title, description=descr, layer_id=L_PR, machine_id=None, position=k)))
        for cpos, h in enumerate(cols, start=1):
            w(row("custom_column", dict(table_id=tid, position=cpos, header=h)))
        for rpos, cells in enumerate(rows_, start=1):
            rid = tid * 100 + rpos
            w(row("custom_row", dict(id=rid, table_id=tid, position=rpos)))
            for cpos, v in enumerate(cells, start=1):
                w(row("custom_cell", dict(row_id=rid, column_position=cpos, value=v)))
    ts = [("ERRORS", "PARTIAL", "Only the printer-not-ready error is in the manual (as 80; tested as 248); the card messages are in the table of messages."),
          ("FIRMWARE_COMMANDS", "NOT_APPLICABLE", "No monitor: three small programs started by CALL (table of programs).")]
    for code, status, note in ts:
        w("INSERT INTO table_status (table_kind_id, layer_id, status, notes) SELECT id, %d, %s, %s FROM table_kind WHERE code = %s;"
          % (L_PR, q(status), q(note), q(code)))
    w("COMMIT;")
    return "\n".join(out) + "\n"


if __name__ == "__main__":
    path = os.path.join(HERE, "comx35_printer.sql")
    text = generate()
    tmp = path + ".tmp"
    with open(tmp, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    os.replace(tmp, path)
    print("written", path)
