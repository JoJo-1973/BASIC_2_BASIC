"""BASIC 2 BASIC - the Teletype Model 33 ASR terminal: hardware module, firmware and the law of its 128 character codes.

Shared data (loaded BEFORE all the other data files by build_database.py): used by the Dartmouth machines and by the Altair 8800.
Run `python data/asr33.py` to write data/asr33.sql. Owner: chat "Dartmouth". Id block 290000-299999.
Sources: the Teletype manual and the 4th edition manual [4] p. 68 (table of CHANGE); evidence MANUAL.
"""
import os

ID = 290000
MODULE = ID + 1
FIRMWARE = ID + 1
CODE_BASE = ID + 1000          # character_code of code n: CODE_BASE + n


def q(v):
    if v is None:
        return "NULL"
    if isinstance(v, bool):
        return "1" if v else "0"
    if isinstance(v, (int, float)):
        return repr(v) if isinstance(v, float) else str(v)
    return "'" + str(v).replace("'", "''") + "'"


def row(table, values):
    columns = ", ".join(values)
    return f"INSERT INTO {table} ({columns}) VALUES ({', '.join(q(v) for v in values.values())});"


# Names that the 4th edition manual [4] p. 68 gives to two codes (the others are the standard ASCII names).
MANUAL_NAMES = {7: "BELL", 127: "RUB-OUT"}

# What the ASR-33 itself does with the codes that print nothing (information supplied by the editor; DC2
# and DC4 from the Teletype manual read by the database chat, which is authoritative).
TTY_CONTROL = {
    4: ("EOT", "Acts only through the optional function contacts", "Ignored by a standard ASR-33; machines with the "
       "optional function contacts behind the printer can drive an external relay with it."),
    5: ("ENQ (WRU)", "Starts the answerback drum", "\"Who Are You\": the answerback drum, if fitted, sends "
       "up to 20 coded characters; on some machines it also stops the tape reader."),
    7: ("BEL", "Rings the bell", None),
    10: ("LF", "Line feed", "Moves the paper up one line, the carriage stays where it is."),
    13: ("CR", "Carriage return", "Moves the carriage back to column 1 without moving the paper."),
    17: ("DC1 (X-ON)", "Starts the tape reader", None),
    18: ("DC2", "Starts the tape punch", "The punch perforates what is printed."),
    19: ("DC3 (X-OFF)", "Stops the tape reader", None),
    20: ("DC4", "Stops the tape punch", None),
    127: ("RUB-OUT", "Punched with all holes, ignored by the printer", "Punched on tape with all holes, to "
          "cancel a wrong character; the printer and the carriage ignore it."),
}
TTY_IGNORED = {
    0: "Punched on tape with no data holes; often sent after CR as padding, to give the carriage time to return.",
    8: "The ASR-33 has no backspace mechanism.",
    9: "The ASR-33 has no tabulation mechanism.",
    11: "The ASR-33 has no vertical tabulation, unless the optional function contacts use it.",
    12: "The ASR-33 has no form feed.",
}


def character_code_rows():
    """Codes 0-127: what the Teletype ASR-33 does with each code. Printable: 32-95 (64 characters, upper case only)."""
    for code in range(128):
        r = dict(id=CODE_BASE + code, firmware_id=FIRMWARE, code=code, evidence="MANUAL")
        if code in MANUAL_NAMES:
            r["name"] = MANUAL_NAMES[code]
        if 32 <= code <= 95:
            r.update(kind="PRINTABLE", screen_code=code)
            if code == 95:
                r["notes"] = "Back arrow: \"useful on output\" [4] p. 68 (underscore in later ASCII)."
            elif code == 94:
                r["notes"] = "The power operator (circumflex in later ASCII)."
        elif code in TTY_CONTROL:
            _name, action, notes = TTY_CONTROL[code]
            r.update(kind="CONTROL", action=action, notes=notes)
        elif 96 <= code <= 126:
            r.update(kind="UNUSED", unused_behaviour="OTHER",
                     notes="Not on the ASR-33 (no lower case). What the printer does when it receives them is not stated; "
                           "on some Teletypes these codes duplicate the upper-case ones. [10] [4] p. 68")
        else:
            r.update(kind="UNUSED", unused_behaviour="NOTHING", notes=TTY_IGNORED.get(code))
        yield r


def generate():
    out = ["PRAGMA foreign_keys = ON;", "BEGIN;", ""]
    out.append(row("hardware_module", dict(
        id=MODULE, code="TELETYPE_ASR33", name="Teletype Model 33 ASR", kind="EXTERNAL_DEVICE",
        description="The terminal of the time-sharing systems of the 1960s and of the first microcomputers: keyboard, printer "
                    "with a type cylinder (64 characters, upper case only), paper tape reader and punch.",
        evidence="MANUAL")))
    out.append(row("firmware", dict(
        id=FIRMWARE, machine_id=None, hardware_module_id=MODULE, code="TELETYPE_ASR33_CODES",
        name="Teletype ASR-33 terminal", kind="OTHER",
        notes="The law of the 128 character codes: what the printer, the carriage and the tape do with each code.")))
    for r in character_code_rows():
        out.append(row("character_code", r))
    out.append("COMMIT;")
    return "\n".join(out) + "\n"


if __name__ == "__main__":
    target = os.path.join(os.path.dirname(os.path.abspath(__file__)), "asr33.sql")
    with open(target, "w", encoding="utf-8") as f:
        f.write(generate())
    print(f"written {target}")
