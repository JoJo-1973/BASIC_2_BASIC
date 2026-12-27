"""BASIC 2 BASIC - COMX-35 printer interface card layer (layer COMX35_PRINTER_layer; the dialects are in comx35_100_modules.py).

Generates data/comx35_060_printer.sql:   python data/comx35_060_printer.py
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
LAYER = dict(id=L_PR, code="COMX35_PRINTER_layer", name="COMX-35 printer interface card", kind="LAYER", author=None,
             year=None,
             notes='Adds no keyword: its functions are CALL (@C040,n) or, in the box, CARD Pm.')
MESSAGES = []  # the messages and errors of the card are rows of the firmware (comx35_200_fwerrors.py)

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

OPEN_QUESTIONS = [
    "The table at `$C100-$C108` (not in the manual) holds three driver entries, read from the code (2026-12-05, INFERRED): `$C100` sends the character in RF.1 to the printer (and to the screen when bit 7 of `$41B0` is set), "
    "`$C103` reads a key (`$000D`) and sends it to the printer (the keyboard echo), `$C106` sends a character to the printer only. Which of them the BASIC hooks use was not traced.",
    "The memory test strings (TEST1, TEST  2, HI-FAIL, LO-FAIL) are in the ROM at `$C5C0-$C652` but not in the manual: which program shows them?",
    "The memory copy example `CALL (@C10C, 12FF, 52FF)` is printed with three numbers: which is the source, which the target and what is the first number? The manual's text is not clear.",
    "`rs232.bin` (text `SERIAL INTERFACE  V1.00`) has what the manual describes for the serial card: the settings program `$C0B0` with the prompts of the manual and the defaults `02 16 08 05` at `$C7FC-$C7FF`. "
    "The manual's `V2.00` cannot be tied to the banner `V1.00` of the driver: the images are the serial driver, `printer.bin` is the older parallel one.",
    ("The manual lists the baud rates 110, 200, 600, 1200 but the code table 110, 300, 600, 1200: which is right?", 1,
     "The prompt of `rs232.bin` says `C)300` (`$C56A`), so 200 is a misprint for 300."),
    ("Manual 3.d says a zero byte (ASCII 0) is sent first and 37 ms are awaited for the acknowledge: does the ROM do it?", 1,
     "`printer.bin` (parallel, V1.00) does: the check at `$C186` writes a zero byte to port 2 (`OUT 2`), calls the delay at `$C42E` (a count of `$0700` steps of `DEC`, `GHI`, `BNZ`, about 31 ms at 2.8 MHz, not exactly the 37 ms of the manual) and then reads port 2 (`INP 2`): the card is ready when the low four bits are `0110`; any other value prints the message DEVICE BUSY OR OFF. Before that the ROM calls the long delay at `$C431` (about 1.1 s) and tests bit 1 of the status. Sending a character waits for the same value `0110` and then writes the byte to port 2 (`$C379`). The meaning of the individual status bits is not known. INFERRED from the code; not run."),
    "F&M turbo tape: does F&M BASIC call the entries `PSAVE+`, `PLOAD+`, `DSAVE+` and `DLOAD+` of the F&M printer card ROM? F&M BASIC has the words `TOS PSAVE`, `TOS PLOAD`, `TOS DSAVE`, `TOS DLOAD` and `TOS NEW` "
    "(numbers 64-72, strings in the ROM) and the first routine checks for a plus sign after the word, but the handler of `TOS` was not traced and the F&M manual (4 scanned Dutch pages) was not readable by OCR. "
    "Until it is known the four entries stay machine routines of the card.",
]


def generate():
    out = ["-- " + "=" * 69, "--  BASIC 2 BASIC - COMX-35 printer interface card layer",
           "--  GENERATED FILE from data/comx35_060_printer.py: edit that file and regenerate.", "-- " + "=" * 69, "",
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
    ts = [("ERRORS", "NOT_APPLICABLE", "The card adds no statement: its errors and warnings are errors of the firmware of the cards."),
          ("FIRMWARE_COMMANDS", "NOT_APPLICABLE", "No monitor: three small programs started by CALL.")]
    for code, status, note in ts:
        w("INSERT INTO table_status (table_kind_id, layer_id, status, notes) SELECT id, %d, %s, %s FROM table_kind WHERE code = %s;"
          % (L_PR, q(status), q(note), q(code)))
    w("COMMIT;")
    return "\n".join(out) + "\n"


if __name__ == "__main__":
    path = os.path.join(HERE, "comx35_060_printer.sql")
    text = generate()
    tmp = path + ".tmp"
    with open(tmp, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    os.replace(tmp, path)
    print("written", path)
