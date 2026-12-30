"""BASIC 2 BASIC - COMX-35 hardware modules, their connections and the dialect family (generator of comx35_100_modules.sql).

Generates data/comx35_100_modules.sql:   python data/comx35_100_modules.py
The name makes the file load LAST of the COMX files (build_database.py reads data/*.sql in name order): it needs the
layers (core, box, DOS, 80 columns, printer), the sources and the firmware sheets, and it links them to the modules.
ID block: the COMX-35 block, sub-block 520000+ (hardware modules).

Model (PROJECT.md, "Hardware modules, dependencies and dialects as families"): a dialect is a family. The dialect of
the expansion box (comx35_030_expbox.py) stacks core, box (REQUIRED) and then the layers of the cards that can be put in
the box (OPTIONAL): DOS, printer, 80 columns. Modules are referenced by code (subselect), never by number.
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import comx35 as c
import comx35_030_expbox as ebx
import comx35_020_dos as dos
import comx35_060_printer as pr
import comx35_010_80col as col
import comx35_040_firmware as fwm
from comx35 import q, row

D = c.ID + 20000
SRC_BOX = c.ID + 70002          # COMX Expansion Box Manual
SRC_PR_MAN = pr.SRC_MAN
SRC_80_MAN = col.SRC_MAN80
SRC_THERMAL = c.ID + 30101      # thermal.bin
SRC_SB = c.ID + 30102           # Superboard V1.2 manual
SRC_FM_MAN = c.ID + 90002       # F&M BASIC manual
SRC_FM_ROM = fwm.SRC_EPS        # f&m.eprom.board.1.x.bin and eprom_super.bin
SRC_DOS_MAN = c.SRC_DOS         # COMX 35 DOS Technical Manual
SRC_MAN2 = c.SRC_MAN2           # Introduction to BASIC Programming (ver2)

CARD_ID_NOTE = ("Card type number {n} in the list of the cards of the Superboard manual (the number is the second byte of the "
                "card ROM).")

# code, name, kind, hardware_id, description, evidence, source, page, notes
MODULES = [
    ("COMX35_EXPANSION_BOX", "COMX-35 Expansion Box", "EXPANSION_UNIT", None,
     "Box with four interface-card slots and a 4 KB EPROM that holds its firmware and replaces a part of the BASIC ROM. "
     "Its firmware adds the statement `CARD` (the word `POUT` of the BASIC ROM becomes `CARD`) and routes `DOS` to the disk controller.",
     "MANUAL", SRC_BOX, None, "The disk, printer and 80-column cards are used through it (statement `CARD`). Layer COMX35_EXPBOX_layer."),
    ("COMX35_PRINTER_CARD", "COMX-35 Printer Interface Card", "CARD", 1,
     "Printer interface with a 2 KB ROM: parallel Centronics or serial RS-232C. Two ROM images exist, one for each type, "
     "both with card number 1: "
     "the user's reading is one card with two ROMs and a way to choose the printer type; the manual says the card finds the type from the signal lines of the cable "
     "and that the jumper J1 forces the parallel interface. Adds no keyword: every function is a `CALL`.",
     "MANUAL", SRC_PR_MAN, None,
     CARD_ID_NOTE.format(n=1) + " Layer COMX35_PRINTER_layer. The serial ROM ends with the default settings of the manual V2.00 (2 stop bits, 600 baud, 8 data bits, pause 50 ms); the parallel ROM has blank bytes there. F&M has a 4 KB variant of the parallel card (extra menu and turbo tape). The manual of the card says the card goes in the expansion connector; the box manual "
     "reaches it through `CARD P` (to verify if the card works without the box)."),
    ("COMX35_THERMAL_PRINTER_CARD", "COMX-35 Thermal Printer Interface Card", "CARD", 2,
     "Interface of the thermal printer; 4 KB ROM with a table of entry points that the expansion box reaches with `CARD T`. No layer: the entry points "
     "are the commands of the firmware section below.",
     "INFERRED", SRC_THERMAL, None, CARD_ID_NOTE.format(n=2) + " The functions `T1`-`T8` are described by the box manual; the rest was read on the ROM."),
    ("COMX35_DISK_CONTROLLER_CARD", "COMX-35 Disk Controller Card (DOS)", "CARD", 3,
     "Floppy disk controller whose ROM holds the COMX DOS: it adds the sub-commands of the statement `DOS`.",
     "MANUAL", SRC_DOS_MAN, None, CARD_ID_NOTE.format(n=3) + " Layer COMX35_DOS_layer."),
    ("COMX35_80COL_CARD", "COMX-35 80-Column Video Card", "CARD", 4,
     "Video card with the MC6845 CRT controller, 2 KB of screen RAM and a 4 KB firmware; 80 x 24 text with lower case. "
     "Adds no statement; it changes the two RAM hooks of the BASIC and the meaning of some control codes.",
     "MANUAL", SRC_80_MAN, None, CARD_ID_NOTE.format(n=4) + " Layer COMX35_80COL_layer. Two firmware versions (1.0 and 1.1, same code, two character generators)."),
    ("COMX35_EPROM_PROGRAMMER_CARD", "COMX-35 EPROM Programmer Card", "CARD", 5,
     "Card for programming EPROMs. Only its number and name are known; no manual or ROM has been read.",
     "MANUAL", SRC_SB, None, CARD_ID_NOTE.format(n=5) + " Nothing else is known."),
    ("COMX35_NETWORK_CARD", "COMX-35 Network Card", "CARD", 6,
     "Network interface card. Only its number and name are known; no manual or ROM has been read.",
     "MANUAL", SRC_SB, None, CARD_ID_NOTE.format(n=6) + " Nothing else is known."),
    ("COMX35_SUPERBOARD", "COMX-35 Superboard V1.2", "CARD", 33,
     "Card (firmware build 200) that goes in slot 4 of the expansion box, replaces the BASIC ROM and reproduces the firmware of the box, "
     "has ROM banks 0-7 and RAM banks 8-14, a `USB` link to a PC and a family of `USB` statements. It still supports the legacy cards in slots 1-3.",
     "MANUAL", SRC_SB, None, CARD_ID_NOTE.format(n=33) + " The `USB` statements are in the layer of the Superboard dialect."),
    ("COMX35_RAM_CARD", "COMX-35 Bank-Switched RAM Card", "CARD", None,
     "RAM card of the expansion box whose banks are selected with `CARD Bm`.",
     "MANUAL", SRC_BOX, None, "The card number is not known. The Superboard has its own RAM banks 8-14."),
    ("COMX35_FM_JOY_CARD", "F&M JOY-CARD", "CARD", None,
     "Joystick card of F&M with two joystick ports, read by the F&M BASIC words `J-ON`, `JOY1` and `JOY2`: `J-ON` switches the joysticks on and each of the two functions returns "
     "the direction (1 up, 2 down, 4 left, 8 right, and the sums for the diagonals) plus 16 when the button is pressed. F&M BASIC asks the person to buy the card when a joystick word "
     "is used without it. The card has no firmware: the two joysticks plug into its two ports and `JOY1` or `JOY2` activates the port (statement of the project owner, written source not yet found). The image `f&m.joycard.bin` of the Emma 02 folder is 2 bytes (`0A 10`, md5 4a9f2c29b64b7c06375c41bc83c993e8) and is not a ROM: it only tells the emulator to listen on the card ports.",
     "MANUAL", SRC_FM_MAN, None, "INFERRED: the meaning of the 2-byte image comes from the project owner, not from a source; the slot connection is assumed (see the machine link)."),
    ("COMX35_CASSETTE_INTERFACE", "COMX-35 Cassette Tape Interface", "EXTERNAL_DEVICE", None,
     "Tape interface of the main board for a cassette recorder: PSAVE, PLOAD, DSAVE, DLOAD.",
     "MANUAL", SRC_MAN2, None, "Part of the machine (BUILT_IN); the recorder is external."),
    ("COMX35_FM_EPROM_SWITCHBOARD", "F&M EPROM Switchboard", "CARD", None,
     "Card of F&M that holds several EPROMs (the folder of the emulator has the images of the F&M BASIC, the DOS and F&M utilities, the monitor and games) and lets the person choose "
     "which one is in use. Its own 2 KB program lists the EPROMs available, with their size, file name and use of RAM, and copies the chosen program into memory.",
     "INFERRED", SRC_FM_ROM, None, "Read on the ROM images only (disassembled, not run): the card has no manual in the folder. Two versions of the program (1.1 and 1.2) and a variant for the Superboard are known."),
]
MID = {m[0]: D + k for k, m in enumerate(MODULES, start=1)}

# machine link: code, connection, port, slot, host code, notes   (the host must come first)
LINKS = [
    ("COMX35_EXPANSION_BOX", "PORT", "expansion connector", None, None, None),
    ("COMX35_PRINTER_CARD", "SLOT", None, None, "COMX35_EXPANSION_BOX", "Any of slots 1-4."),
    ("COMX35_THERMAL_PRINTER_CARD", "SLOT", None, None, "COMX35_EXPANSION_BOX", "Any of slots 1-4."),
    ("COMX35_DISK_CONTROLLER_CARD", "SLOT", None, None, "COMX35_EXPANSION_BOX", "Any of slots 1-4."),
    ("COMX35_80COL_CARD", "SLOT", None, None, "COMX35_EXPANSION_BOX", "Any of slots 1-4."),
    ("COMX35_EPROM_PROGRAMMER_CARD", "SLOT", None, None, "COMX35_EXPANSION_BOX", "Any of slots 1-4."),
    ("COMX35_NETWORK_CARD", "SLOT", None, None, "COMX35_EXPANSION_BOX", "Any of slots 1-4."),
    ("COMX35_RAM_CARD", "SLOT", None, None, "COMX35_EXPANSION_BOX", "Any of slots 1-4."),
    ("COMX35_SUPERBOARD", "SLOT", None, "4", "COMX35_EXPANSION_BOX", "Slot 4 (Superboard manual); the legacy cards stay in slots 1-3."),
    ("COMX35_FM_EPROM_SWITCHBOARD", "SLOT", None, None, "COMX35_EXPANSION_BOX", "Assumed to be a card of the box (da verificare): no manual says how it is connected."),
    ("COMX35_FM_JOY_CARD", "SLOT", None, None, "COMX35_EXPANSION_BOX", "INFERRED: assumed to be a card of the box (da verificare); the F&M manual names a card but does not say how it is connected."),
    ("COMX35_CASSETTE_INTERFACE", "BUILT_IN", None, None, None, None),
]


def mod(code):
    return f"(SELECT id FROM hardware_module WHERE code = {q(code)})"


def lay(code):
    return f"(SELECT id FROM layer WHERE code = {q(code)})"


def generate():
    out = ["-- " + "=" * 69, "--  BASIC 2 BASIC - COMX-35 hardware modules and dialect family",
           "--  GENERATED FILE from data/comx35_100_modules.py: edit that file and regenerate.", "-- " + "=" * 69, "",
           "PRAGMA foreign_keys = ON;", "BEGIN;", ""]
    w = out.append
    for code, name, kind, hid, descr, ev, src, page, notes in MODULES:
        w(row("hardware_module", dict(id=MID[code], code=code, name=name, kind=kind, hardware_id=hid, description=descr,
                                      evidence=ev, source_id=src, page=page, notes=notes)))
    for code, conn, port, slot, host, notes in LINKS:
        w("INSERT INTO machine_hardware_module (machine_id, hardware_module_id, connection, port, slot, connects_to_id, notes) "
          f"VALUES ({c.COMX35}, {mod(code)}, {q(conn)}, {q(port)}, {q(slot)}, {mod(host) if host else 'NULL'}, {q(notes)});")
    # the modules whose effect on the language is a layer
    for lcode, mcode in [("COMX35_EXPBOX_layer", "COMX35_EXPANSION_BOX"), ("COMX35_DOS_layer", "COMX35_DISK_CONTROLLER_CARD"),
                         ("COMX35_PRINTER_layer", "COMX35_PRINTER_CARD"), ("COMX35_80COL_layer", "COMX35_80COL_CARD"), ("COMX35_THERMAL_layer", "COMX35_THERMAL_PRINTER_CARD")]:
        w(f"UPDATE layer SET hardware_module_id = {mod(mcode)} WHERE code = {q(lcode)};")
    # firmware sheets of cards
    for fcode, mcode in [("COMX35_THERMAL_PRINTER_CARD", "COMX35_THERMAL_PRINTER_CARD"), ("COMX35_SUPERBOARD_FW", "COMX35_SUPERBOARD")]:
        w(f"UPDATE firmware SET hardware_module_id = {mod(mcode)} WHERE code = {q(fcode)};")
    # peripherals of the machine page
    for kind, name, prov, mcode in [("DISK", None, "EXPANSION", "COMX35_DISK_CONTROLLER_CARD"),
                                    ("PRINTER", None, "EXPANSION", "COMX35_PRINTER_CARD"),
                                    ("CASSETTE", None, "NATIVE", "COMX35_CASSETTE_INTERFACE"),
                                    ("OTHER", "80-column card", "EXPANSION", "COMX35_80COL_CARD"),
                                    ("OTHER", "RAM card", "EXPANSION", "COMX35_RAM_CARD")]:
        w(f"UPDATE machine_peripheral SET hardware_module_id = {mod(mcode)} WHERE machine_id = {c.COMX35} AND kind = {q(kind)} "
          f"AND provided = {q(prov)} AND COALESCE(name, '') = {q(name or '')};")
    w(row("machine_peripheral", dict(machine_id=c.COMX35, kind="PRINTER", name="Thermal printer", provided="EXPANSION",
                                     notes="Thermal printer card in the expansion box.", hardware_module_id=None)).replace(
        "NULL);", f"{mod('COMX35_THERMAL_PRINTER_CARD')});"))
    # the family: the optional layers on top of core + box
    for pos, (lid, why) in enumerate([(dos.L_DOS, "DOS"), (pr.L_PR, "printer"), (col.L80, "80 columns"), (fwm.L_THERMAL, "thermal printer")], start=3):
        w(row("dialect_layer", dict(dialect_id=ebx.DIALECT_EXP, layer_id=lid, position=pos, presence="OPTIONAL")))
    for lid, notes in [
        (dos.L_DOS, "DOS needs the box: the `DOS` handler of the box firmware (`$E817`) finds the disk controller card in any slot. Written for DOS 1.3."),
        (pr.L_PR, "The box manual reaches the printer card with `CARD Pm`. The manual of the card says the card goes in the expansion connector, "
                  "so it may also work without the box: to verify."),
        (col.L80, "The 80-column board is activated with `CARD Sn`, a statement of the box firmware."),
        (fwm.L_THERMAL, "The thermal printer card is reached with `CARD Tm`, a statement of the box firmware."),
    ]:
        w(row("layer_relation", dict(layer_id=lid, other_layer_id=ebx.L_EXP, kind="REQUIRES", notes=notes)))
    w("COMMIT;")
    return "\n".join(out) + "\n"


if __name__ == "__main__":
    path = os.path.join(HERE, "comx35_100_modules.sql")
    text = generate()
    tmp = path + ".tmp"
    with open(tmp, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    os.replace(tmp, path)
    print("written", path, len(text), "bytes")
