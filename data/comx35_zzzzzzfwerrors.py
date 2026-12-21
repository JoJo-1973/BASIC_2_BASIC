"""BASIC 2 BASIC - COMX-35: errors and warnings printed by the firmware of the cards (2026-12-21).

Generates data/comx35_zzzzzzfwerrors.sql:   python data/comx35_zzzzzzfwerrors.py
Loaded last (name order): it needs the firmware, firmware_command and firmware_access rows of the other generators.
Rule (D-0321): a message sits where the ROM prints it. Nothing here is verified (verified stays 0).
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from comx35 import q, row

E0 = 598000          # id block of the firmware errors (500000-599999 is the COMX-35 block)
SRC_PRN = "[80002]"  # the printer interface manual (source 580002 is not named here: the text cites it by number)

FW_PAR, FW_SER, FW_FM, FW_THERMAL = 540001, 540002, 540003, 530001

# code, number, message, severity, behaviour, escalates to (code), description
PARALLEL = [
    ("PRN_ERR_248", 248, "ERR CODE 248", "ERROR", None, None,
     "The printer is not ready: the program stops. Tested on the Emma 02 with `printer.bin` and with the F&M printer ROM 1.2: `CARD P2` ends with this error at the first and at the second call. "
     "The manual gives error 80 for this case. [80002] sec. 3.c A warning of the driver that is not solved ends here."),
    ("PRN_DEVICE_BUSY_OR_OFF", None, "DEVICE BUSY OR OFF", "WARNING", "ESCALATES", "PRN_ERR_248",
     "After a `CALL` the printer is not ready (paper out, off-line); a key press is awaited and the start is tried again. [80002] sec. 3.c"),
    ("PRN_ACKNOWLEDGE_FAULT", None, "ACKNOWLEDGE FAULT", "WARNING", "ESCALATES", "PRN_ERR_248",
     "During printing the printer does not acknowledge a character within 37 ms (the code 0 is sent first), or it signals a fault. The program waits for a key. [80002] sec. 3.c "
     "The ROM prints it when bit 0 of the status read from the card is 1. INFERRED from the disassembly of `printer.bin`."),
    ("PRN_DEVICE_BUSY", None, "DEVICE BUSY", "WARNING", "ESCALATES", "PRN_ERR_248",
     "Printed with the other status messages when bit 1 of the status read from the card is 0. INFERRED from the disassembly of `printer.bin`; the ROM prints the status messages with the same routine as ACKNOWLEDGE FAULT."),
    ("PRN_PAPER_EMPTY", None, "PAPER EMPTY", "WARNING", "ESCALATES", "PRN_ERR_248",
     "Printed when bit 2 of the status read from the card is 0. INFERRED from the disassembly of `printer.bin`."),
    ("PRN_DEVICE_NOT_SELECTED", None, "DEVICE NOT SELECTED", "WARNING", "ESCALATES", "PRN_ERR_248",
     "Printed when bit 3 of the status read from the card is 1. The manual spells it DEVICE NOT SELECT. [80002] sec. 3.c INFERRED from the disassembly of `printer.bin`."),
    ("PRN_CHECK_DEVICE", None, "CHECK DEVICE & HIT ANY KEY TO CONTINUE", "WARNING", "ESCALATES", "PRN_ERR_248",
     "Closes the status messages above and waits for a key. INFERRED from the disassembly of `printer.bin`."),
    ("PRN_NO_SUCH_COMMAND", None, "NO-SUCH-COMMAND", "ERROR", None, None,
     "`CALL (@C040,n)` with n of 11 or more. INFERRED from the disassembly of `printer.bin`; the manual does not say it."),
]
SERIAL = [
    ("PRN_ERR_248", 248, "ERR CODE 248", "ERROR", None, None,
     "The printer is not ready: the program stops. The manual gives error 80 for this case; not tested on the serial card. [80002] sec. 5.1.c A warning of the driver that is not solved ends here."),
    ("PRN_DEVICE_NOT_READY", None, "DEVICE NOT READY", "WARNING", "ESCALATES", "PRN_ERR_248",
     "After a `CALL` the DTR line (pin 20 of the RS-232 plug) is not high: the printer is not ready; a key press is awaited. [80002] sec. 5.1.c"),
    ("PRN_NO_SUCH_COMMAND", None, "NO SUCH COMMAND", "ERROR", None, None,
     "`CALL (@C040,n)` with n of 11 or more. INFERRED from the disassembly of the serial ROM; the manual does not say it."),
]
FMPRN = [
    ("PRN_ERR_248", 248, "ERR CODE 248", "ERROR", None, None,
     "The printer is not ready: the program stops. Tested on the Emma 02 with the F&M printer ROM 1.2: `CARD P2` ends with this error at the first and at the second call."),
    ("PRN_NO_SUCH_COMMAND", None, "NO-SUCH-COMMAND", "ERROR", None, None,
     "`CALL (@C040,n)` with n of 11 or more. INFERRED from the disassembly of the ROM; the manual does not say it."),
]
THERMAL = [
    ("THM_WRONG_SELECT_CODE", None, "WRONG SELECT CODE", "ERROR", None, None,
     "The select code of `CALL (@C040,n)` is one that the routine does not accept (2, 4, 6, 7 and 10). INFERRED from the disassembly of the thermal card ROM."),
    ("THM_START_AFTER_END", None, "STARTING ADDR = OR > ENDING ADDR", "ERROR", None, None,
     "The memory dump (`CARD T5`, `CALL (@C0C0)`) is asked with a start address equal to or above the end address. INFERRED from the disassembly of the thermal card ROM."),
]

SB_TABLE = [  # number, message (the table of the Superboard manual V1.2, p. 95-96)
    (86, 'Only one parameter (B, I, R, T) allowed'),
    (87, 'Invalid parameter'),
    (88, 'Program will not fit into 8K RAM bank'),
    (89, 'Number of arguments in USB MOVE must be 3, 4 or 6'),
    (90, 'Syntax error in CARD statement'),
    (91, 'No rtc or nvram found, or nvram not initiated'),
    (92, 'No valid data in RAM bank'),
    (93, 'Could not delete file'),
    (94, 'No data to save'),
    (95, 'No disk card or disk not initiated'),
    (96, 'Too many parameters'),
    (97, 'Nvram write enable error'),
    (98, 'Specify date string'),
    (99, 'Incorrect date string format'),
    (138, 'Incorrect I/O port specified'),
    (139, 'Number of arguments in USB OUT must be 2'),
    (140, 'Number of arguments in USB PPOKE or USB NVPOKE must be 2'),
    (141, 'NVPOKE or NVSTART address out of nvram range'),
    (142, 'USB command not recognized'),
    (143, 'Help for command not found'),
    (144, 'Command ROM not detected'),
    (145, 'Unknown or incorrect file format'),
    (146, 'F&M BASIC not loaded'),
    (147, 'File name too long'),
    (148, 'No filename specified'),
    (149, 'Address range required'),
    (150, 'End address required'),
    (151, 'Invalid RAM bank'),
    (152, 'Invalid directory'),
    (153, 'Could not create directory'),
    (154, 'Specify start < end address'),
    (155, 'Could not delete directory'),
    (156, 'Specify start address'),
    (157, 'Incorrect line number'),
    (158, 'Number of arguments in USB CPOS must be 2'),
    (159, 'Specify start <= DEFUS address'),
    (160, 'Program cannot be loaded in F&M BASIC'),
    (161, 'Number of arguments in USB NVPUT must be 3'),
    (162, 'NVRAM full, data not stored'),
    (163, 'Software ID not found'),
    (164, 'Number of arguments in USB NVGET must be 2'),
    (165, 'Number of arguments in USB NVIGET , NVSGET, NVDEL and NVSTART must be 1'),
    (166, 'Requested NVRAM size to small to fit current data'),
    (167, 'Software ID should be between 1 and 255'),
    (168, 'Label or date string too long'),
    (169, 'No label or date string specified'),
    (170, 'No or incorrect printer card found'),
    (171, 'Printer not on'),
    (172, 'Number of arguments in USB MEMDUMP and USB PMEMDUMP must be 3'),
    (173, 'Wrong disk format, image is single sided/ single density'),
    (174, 'Wrong disk format, image is single sided/double density'),
    (175, 'Wrong disk format, image is double sided/single density'),
    (176, 'Incorrect EF flag specified'),
    (177, '80 column card not found'),
    (178, 'RAM bank file not found'),
    (179, 'USB transfer timeout'),
    (180, 'USB transfer error'),
    (181, 'Two file names required'),
    (182, 'Card type not found'),
    (183, 'Network error'),
    (184, 'Online features disabled'),
    (185, 'Server error'),
    (186, 'URL not found'),
    (187, 'Number of arguments in USB PLOT must be 3 or 4'),
    (188, 'Number of arguments in USB LINE or USB ELLIPSE must be 5'),
    (189, 'Number of arguments in USB CIRCLE must be 4'),
    (190, 'Number of arguments in USB CPEEK must be 1 or 2'),
    (191, 'No REM statement found'),
    (192, 'Number of arguments in USB CPOKE must be 2 or 3'),
]

# the messages of the 13 that the user listed: number -> (extra text, command ids that raise it)
STRING_RULE = " With a string variable in front of the USB command the message goes into the string and the program goes on; without it the error stops the program."
SB_COMMANDS = {
    93: ("Printed by USB DEL when the file cannot be deleted.", [551016]),
    162: ("Returned by USB NVPUT when the NVRAM has no room for the data.", [551057]),
    91: ("Returned by USB NVPUT when no clock or NVRAM is found, or the NVRAM was not initiated. The manual spells it `inititiated` in the lists of the returned strings and `initiated` in its table; the ROM holds `initiated`.", [551057]),
    97: ("Returned by USB NVPUT when the NVRAM cannot be written.", [551057]),
    163: ("Returned by USB NVGET when no data is stored under the identification number.", [551060]),
    179: ("Returned by USB HSWEB, USB URL and USB URLGET when the PC does not answer in time.", [551099, 551103, 551101]),
    180: ("Returned by USB HSWEB, USB URL and USB URLGET when the transfer from the PC fails.", [551099, 551103, 551101]),
    183: ("Returned by USB HSWEB and USB URLGET when the network is not reachable.", [551099, 551101]),
    185: ("Returned by USB HSWEB when the server answers with an error.", [551099]),
    184: ("Returned by USB HSWEB, USB URL and USB URLGET when the online features are off (see USB ONLINE).", [551099, 551103, 551101]),
    186: ("Returned by USB URLGET when the address is not found.", [551101]),
    87: ("Seen on the Emma 02 with `USB AIBO X`; the table gives it as a general message. It cannot be trapped (user, 2026-12-21).", [551108]),
}

USB10 = [  # code, message, description, commands
    ("USB10_INVALID_DIRECTORY", "INVALID DIRECTORY", "The directory given to USB CD does not exist on the PC.", [546106]),
    ("USB10_COULD_NOT_CREATE_DIRECTORY", "COULD NOT CREATE DIRECTORY", "The PC could not create the directory asked by USB MKDIR.", [546112]),
    ("USB10_COULD_NOT_DELETE_DIRECTORY", "COULD NOT DELETE DIRECTORY", "The PC could not remove the directory asked by USB RMDIR.", [546113]),
    ("USB10_COULD_NOT_DELETE_FILE", "COULD NOT DELETE FILE", "The PC could not delete the file asked by USB DEL.", [546114]),
    ("USB10_NO_SUPER_BOX_FOUND", "NO SUPER BOX FOUND", "The Super Box is not present: the commands that need it check this first.", [546109, 546110, 546117, 546118, 546119, 546120]),
    ("USB10_INVALID_RAM_BANK", "INVALID RAM BANK", "USB RAM was given a bank number above 7.", [546110]),
]

# (firmware, rows, command ids that raise the error by code)
GROUPS = [(FW_PAR, PARALLEL), (FW_SER, SERIAL), (FW_FM, FMPRN), (FW_THERMAL, THERMAL)]
RAISED_BY = {  # (firmware, code) -> command ids
    (FW_PAR, "PRN_ERR_248"): [541003, 541004, 541005, 541006], (FW_PAR, "PRN_DEVICE_BUSY_OR_OFF"): [541003, 541004, 541005, 541006],
    (FW_PAR, "PRN_ACKNOWLEDGE_FAULT"): [541003, 541004, 541005, 541006],
    (FW_PAR, "PRN_DEVICE_BUSY"): [541003, 541004, 541005, 541006],
    (FW_PAR, "PRN_PAPER_EMPTY"): [541003, 541004, 541005, 541006],
    (FW_PAR, "PRN_DEVICE_NOT_SELECTED"): [541003, 541004, 541005, 541006],
    (FW_PAR, "PRN_CHECK_DEVICE"): [541003, 541004, 541005, 541006],
    (FW_FM, "PRN_ERR_248"): [543003, 543004, 543005, 543006],

    (FW_PAR, "PRN_NO_SUCH_COMMAND"): [541001], (FW_SER, "PRN_NO_SUCH_COMMAND"): [542001], (FW_FM, "PRN_NO_SUCH_COMMAND"): [543001],
    (FW_SER, "PRN_ERR_248"): [542003, 542004, 542005, 542006], (FW_SER, "PRN_DEVICE_NOT_READY"): [542003, 542004, 542005, 542006],
    (FW_THERMAL, "THM_WRONG_SELECT_CODE"): [531001], (FW_THERMAL, "THM_START_AFTER_END"): [531006],
}


def generate():
    out = ["-- " + "=" * 69, "--  BASIC 2 BASIC - COMX-35: errors and warnings of the firmware of the cards",
           "--  GENERATED FILE from data/comx35_zzzzzzfwerrors.py: edit that file and regenerate.", "-- " + "=" * 69, "",
           "PRAGMA foreign_keys = ON;", "BEGIN;", ""]
    w = out.append
    ids = {}
    n = 0
    for fw, rows in GROUPS:
        for code, *_ in rows:
            n += 1
            ids[(fw, code)] = E0 + n
    for fw, rows in GROUPS:
        # the targets of the escalation first: ERROR rows come before the warnings that point to them
        for code, number, msg, sev, beh, esc, descr in sorted(rows, key=lambda r: r[3] != "ERROR"):
            w(row("error", dict(id=ids[(fw, code)], layer_id=None, firmware_id=fw, code=code, number=number, message=msg, operation="ADD",
                                redefines_id=None, description=descr, severity=sev, behaviour=beh,
                                escalates_to_error_id=ids[(fw, esc)] if esc else None, trappable=None)))
        for code, *_ in rows:
            for cid in RAISED_BY.get((fw, code), []):
                w(row("firmware_error_command", dict(error_id=ids[(fw, code)], firmware_id=fw, firmware_command_id=cid, notes=None)))
    # Superboard V1.2 (530002): the numbered table of the manual, then the one message without a number
    FW_SB = 530002
    sb_ids = {}
    for k, (num, msg) in enumerate(SB_TABLE, start=1):
        sb_ids[num] = E0 + 100 + k
        extra, cmds = SB_COMMANDS.get(num, (None, []))
        page = "p. 95" if num <= 167 else "p. 96"
        msg_text = msg
        descr = "Error %d of the table of the Superboard manual. [30102] %s" % (num, page)
        if extra:
            descr = extra + (STRING_RULE if num != 87 else "") + " [30102] " + page
        w(row("error", dict(id=sb_ids[num], layer_id=None, firmware_id=FW_SB, code="SB_E%d" % num, number=num, message=msg_text, operation="ADD",
                            redefines_id=None, description=descr, severity="ERROR", behaviour=None, escalates_to_error_id=None,
                            trappable=0 if num == 87 else 1)))
        for cid in cmds:
            w(row("firmware_error_command", dict(error_id=sb_ids[num], firmware_id=FW_SB, firmware_command_id=cid, notes=None)))
    nm = E0 + 200
    w(row("error", dict(id=nm, layer_id=None, firmware_id=FW_SB, code="SB_NO_MORE_DATA", number=None, message="No more data found", operation="ADD",
                        redefines_id=None, description="Returned by USB URLGET when the page has no more screens. The PC program answers with the code F4h. [30102] sec. USB URLGET"
                        + STRING_RULE, severity="ERROR", behaviour=None, escalates_to_error_id=None, trappable=1)))
    w(row("firmware_error_command", dict(error_id=nm, firmware_id=FW_SB, firmware_command_id=551101, notes=None)))
    # USB card V1.0 (540005): the ROM holds the text; when it is printed was not traced
    for k, (code, msg, descr, cmds) in enumerate(USB10, start=1):
        eid = E0 + 300 + k
        w(row("error", dict(id=eid, layer_id=None, firmware_id=540005, code=code, number=None, message=msg, operation="ADD",
                            redefines_id=None, description=descr + " INFERRED: the ROM holds the text; when it is printed was not traced.", severity="ERROR",
                            behaviour=None, escalates_to_error_id=None, trappable=None)))
        for cid in cmds:
            w(row("firmware_error_command", dict(error_id=eid, firmware_id=540005, firmware_command_id=cid, notes=None)))
    # the accesses that end in an error
    for fw, code, msg in [(FW_THERMAL, "THM_WRONG_SELECT_CODE", "WRONG SELECT CODE"), (FW_PAR, "PRN_NO_SUCH_COMMAND", "<NO-SUCH-COMMAND>"),
                          (FW_SER, "PRN_NO_SUCH_COMMAND", "<NO SUCH COMMAND>"), (FW_FM, "PRN_NO_SUCH_COMMAND", "<NO-SUCH-COMMAND>")]:
        w(f"UPDATE firmware_access SET error_id = {ids[(fw, code)]} WHERE firmware_id = {fw} AND message = {q(msg)};")
    w("COMMIT;")
    return "\n".join(out) + "\n"


if __name__ == "__main__":
    path = os.path.join(HERE, "comx35_zzzzzzfwerrors.sql")
    text = generate()
    tmp = path + ".tmp"
    with open(tmp, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    os.replace(tmp, path)
    print("written", path)
