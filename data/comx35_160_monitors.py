"""BASIC 2 BASIC - the two menu monitors of the COMX-35 Superboard (USB MON and USB DMON).

Generates data/comx35_160_monitors.sql:   python data/comx35_160_monitors.py
Loaded after comx35_100_modules.sql and comx35_130_usb_text.sql (name order): the hardware module and the forms exist.

Rule of 2026-12-14 (docs/schema/fixed-tables.md): a monitor operated with keys from a menu is a firmware whose keys are in its UI
table (firmware_input_key: Key | Effect) and has no commands. Both monitors are programs of the card ROM (bank 4 and bank 6) that
the statements USB MON and USB DMON start.
ID block: COMX-35, sub-block 530000+ (firmware of the cards): D + 5 and D + 6.
Evidence: the menu texts are read in the ROM images (Usb FW/sb.c000-4.bin and sb.c000-6.bin); the key codes are the constants that
the key-reading routine of each bank compares with, read with the 1802 disassembler (INFERRED; the user ran both programs on
the Emma 02 and saw the menus; the main-menu loops are MON $C7B3, which reads $41A4 and subtracts $30, and DMON $C5A5, which reads $41A3; the ROM legends are screen codes $E1-$E5 and $EA, which the screen shows as the digits 1-5 and 0). The Superboard manual [30102] states only that the commands start the monitors.
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import comx35 as c
from comx35 import q, row

D = c.ID + 30000
FW_MON, FW_DMON = D + 5, D + 6

FIRMWARE = [
    dict(id=FW_MON, code="COMX35_SUPERBOARD_MON", name="Superboard Monitor (USB MON)", rom_range="$C000-$DFFF of ROM bank 4 of the Superboard",
         description="Memory monitor in the card ROM (bank 4, banner `SBV1.2 - MON`), started by `USB MON`. It is a menu program: the user picks an option "
                     "with a key and the screen shows the state of the memory; no command is typed. The options are change memory, hexdump, move a block, "
                     "auto-store and read registers.",
         notes="Slot, bank and NVRAM mode (hex or text) are set from the screens with the keys shown on them ([[S]] slot, [[K]] bank, [[N]] NVRAM, [[V]] mode; the routines compare the byte of $41A3 with $73, $6B, $6E and $76); the "
               "key codes of [[SHIFT]] + [[C]], [[SHIFT]] + [[P]], [[SHIFT]] + [[+]] and [[SHIFT]] + [[-]] and of [[CNTL]] + [[.]] are not read yet: da verificare. "
               "The ROM text says that registers are read by calling a routine of the card ROM from the user program, that R(F).1 is not read and R(F) is destroyed by the call, that AUTO-STORE does not change branches and that memory in ROM cannot be changed. Evidence: the menu texts are in the "
               "ROM image (read there) and the key codes are INFERRED from the disassembly; the user ran the menu on the Emma 02 (TESTED: the menu is a menu program)."),
    dict(id=FW_DMON, code="COMX35_SUPERBOARD_DMON", name="Superboard Disk Monitor (USB DMON)", rom_range="$C000-$DFFF of ROM bank 6 of the Superboard",
         description="Disk monitor in the card ROM (bank 6, banner `SBV1.2 - DMON`, title `DISK MONITOR`), started by `USB DMON`. It is a menu program: a first menu "
                     "offers change, hexdump and back to BASIC, and the screens are driven by keys.",
         notes="The first menu has three options (1 change, 2 hexdump, 3 back to BASIC). The change screen lets the user set the address, the track and the side and save or load a track. "
               "Key codes are the constants that the key routine compares with (INFERRED from the disassembly). "
               "The codes of the keys [[+]], [[-]], [[SHIFT]] + [[+]] and [[SHIFT]] + [[-]] and of [[CNTL]] + [[.]] are not read yet: da verificare."),
]

# firmware, key code, effect; the codes are those the key routine compares with
KEYS = [
    (FW_MON, 0x31, "Main menu, [[1]]: CHANGE (change memory)."),
    (FW_MON, 0x32, "Main menu, [[2]]: HEXDUMP (the screen asks for a start address; [[CR]] goes to the next page, [[DEL]] goes back)."),
    (FW_MON, 0x33, "Main menu, [[3]]: MOVE (move one block of memory to another location; the screen asks for the start address, the end address and the target)."),
    (FW_MON, 0x34, "Main menu, [[4]]: AUTO-STORE (load memory with one and the same byte, an instruction; the screen asks for the start address, the end address and the byte)."),
    (FW_MON, 0x35, "Main menu, [[5]]: READ REGISTERS (shows the registers saved by the last call of the register-read routine from the user program)."),
    (FW_MON, 0x30, "Main menu, [[0]]: STOP (leave the monitor)."),
    (FW_MON, 0x86, "[[DEL]]: back (the routine compares the byte read from $41A3 with $86, the code of the DEL key; the ROM text shows <DEL>=BACK)."),
    (FW_MON, 0x41, "CHANGE screen, [[SHIFT]] + [[A]]: AUTO-INCREMENT."),
    (FW_MON, 0x53, "CHANGE screen, [[SHIFT]] + [[S]]: STOP AUTO-INCR."),
    (FW_MON, 0x44, "CHANGE screen, [[SHIFT]] + [[D]]: DELETE."),
    (FW_MON, 0x49, "CHANGE screen, [[SHIFT]] + [[I]]: INSERT."),
    (FW_MON, 0x54, "CHANGE screen, [[SHIFT]] + [[T]]: TEXT CHECK."),
    (FW_MON, 0x4B, "CHANGE screen, [[SHIFT]] + [[K]]: TEXT COLOR."),
    (FW_MON, 0x73, "Screens CHANGE, HEXDUMP, MOVE and AUTO-STORE, [[S]]: set the slot (SLOT:)."),
    (FW_MON, 0x6B, "Screens CHANGE, HEXDUMP, MOVE and AUTO-STORE, [[K]]: set the bank (BANK:)."),
    (FW_MON, 0x6E, "CHANGE screen, [[N]]: set the NVRAM mode (NVRAM:)."),
    (FW_MON, 0x76, "HEXDUMP screen, [[V]]: switch the mode between hex and text (MODE:)."),
    (FW_MON, 0x80, "MOVE screen (and the other address entries), [[CNTL]] + [[I]]: accept the address typed (the entry routine at $CFE6 compares the byte with $80 and then builds the address from the digits; KEY returns 128 for [[CNTL]] + [[I]] on the Emma 02)."),
    (FW_DMON, 0x31, "First menu, [[1]]: CHANGE."),
    (FW_DMON, 0x32, "First menu, [[2]]: HEXDUMP."),
    (FW_DMON, 0x33, "First menu, [[3]]: BACK TO BASIC."),
    (FW_DMON, 0x86, "[[DEL]]: back (the routine compares the byte read from $41A3 with $86, the code of the DEL key; the ROM text shows <DEL>=BACK)."),
    (FW_DMON, 0x41, "CHANGE screen, [[SHIFT]] + [[A]]: set the address (ADRES:)."),
    (FW_DMON, 0x74, "CHANGE screen, [[T]]: set the track (TRACK:)."),
    (FW_DMON, 0x6B, "CHANGE screen, [[K]]: set the side (SIDE:)."),
    (FW_DMON, 0x73, "CHANGE screen, [[S]]: SAVE TRACK."),
    (FW_DMON, 0x6C, "CHANGE screen, [[L]]: LOAD TRACK."),
    (FW_DMON, 0x4B, "CHANGE screen, [[SHIFT]] + [[K]]: TEXT COLOR."),
]


def generate():
    out = ["-- " + "=" * 69, "--  BASIC 2 BASIC - menu monitors of the COMX-35 Superboard",
           "--  GENERATED FILE from data/comx35_160_monitors.py: edit that file and regenerate.", "-- " + "=" * 69, "",
           "PRAGMA foreign_keys = ON;", "BEGIN;", ""]
    w = out.append
    for fw in FIRMWARE:
        w(row("firmware", dict(id=fw["id"], machine_id=c.COMX35, code=fw["code"], name=fw["name"], kind="MONITOR", rom_range=fw["rom_range"],
                               parse_mode=None, error_effect=None, prompt=None, input_buffer_size=None, overflow_effect=None,
                               description=fw["description"], state_description=None, notes=fw["notes"])))
        w(f"UPDATE firmware SET hardware_module_id = (SELECT id FROM hardware_module WHERE code = 'COMX35_SUPERBOARD') WHERE id = {fw['id']};")
    for fid, code, effect in KEYS:
        w(row("firmware_input_key", dict(firmware_id=fid, code=code, effect=effect)))
    # SYS_MONITOR forms -> the firmware they start (the MON of F&M BASIC calls a routine of the printer card, whose firmware is not a MONITOR: no link)
    for entry, fid in ((560054, FW_MON), (560066, FW_DMON)):
        w(f"UPDATE form_action SET firmware_id = {fid} WHERE action_id = (SELECT id FROM action WHERE code = 'SYS_MONITOR') "
          f"AND form_id IN (SELECT id FROM syntax_form WHERE entry_id = {entry});")
    w("COMMIT;")
    return "\n".join(out) + "\n"


if __name__ == "__main__":
    path = os.path.join(HERE, "comx35_160_monitors.sql")
    text = generate()
    tmp = path + ".tmp"
    with open(tmp, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    os.replace(tmp, path)
    print("written", path)
