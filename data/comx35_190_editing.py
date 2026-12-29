"""BASIC 2 BASIC - COMX-35: editing tables (editor_config, editor_config_switch, editor_row).

Generates data/comx35_190_editing.sql:   python data/comx35_190_editing.py
Request of Organizzazione 2026-12-19 (D-0284, D-0285). Sources: [2] COMX 35 Introduction to BASIC Programming ver 2 (printed pages),
[30102] Superboard V1.2 manual p. 52, [90002] F&M BASIC V2.00 manual (Dutch, section 3 and page 1). verified stays 0.
The BASIC editing rows of firmware_input_key (Superboard firmware 530002) are moved here: data/comx35_040_firmware.py no longer writes them.
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from comx35 import q as _q, _split_place  # noqa: E402
from comx35_text import clean_text  # noqa: E402


def q(v):
    return _q(clean_text(v))

SRC_INTRO, SRC_SB, SRC_FM = 500002, 530102, 590002
L_CORE, L_SB, L_FM = 500001, 550002, 590001

CFG_LINE, CFG_SB_FM, CFG_FM = 599001, 599002, 599003

# config id, layer, code, name, class, edit entry (name, layer), default, position, notes
CONFIGS = [
    (CFG_LINE, L_CORE, "LINE_EDITOR", "COMX line editor", "EDIT_ENVIRONMENT", ("EDIT", L_CORE), 1, 1,
     "The editor of BASIC V1.00."),
    (CFG_SB_FM, L_SB, "FM_SCREEN_EDITOR", "F&M screen editor", "FULL_SCREEN", None, 0, 1,
     "The choice is kept in the NVRAM; the editor active at the first power-up is not stated, so no default is set."),
    (CFG_FM, L_FM, "FM_SCREEN_EDITOR", "F&M screen editor", "FULL_SCREEN", None, 1, 1,
     None),
]

KEY = lambda key, mod=None, layer=L_CORE: ("key", key, mod, layer)
ENT = lambda name, layer: ("entry", name, layer)
FWC = lambda syntax: ("fwc", syntax)
TXT = lambda text: ("text", text)

# config, part, operation code, what performs it (tuple or None), key_text/notes, evidence, source, page
ROWS = [
    # ---- COMX line editor (V1.00) -------------------------------------------------------------------------------
    (CFG_LINE, "ENTRY", "DELETE_CHAR", KEY("DEL"), None, "The key moves the cursor back one place.", "MANUAL", SRC_INTRO, "p. 11"),
    (CFG_LINE, "ENTRY", "CANCEL_LINE", KEY("C", "CNTL"), None, "The cursor goes to the start of the next row and the typed line is ignored.", "MANUAL", SRC_INTRO, "p. 8, 11"),
    (CFG_LINE, "ENTRY", "END_LINE", None, "CR", None, "MANUAL", SRC_INTRO, "p. 7"),
    (CFG_LINE, "EDIT", "RECALL_LINE", ENT("EDIT", L_CORE), None, "Shows the line given by the argument and starts the edit mode.", "MANUAL", SRC_INTRO, "p. 55"),
    (CFG_LINE, "EDIT", "CHOOSE_LINE", ENT("EDIT", L_CORE), None, "By the line number given as argument.", "MANUAL", SRC_INTRO, "p. 55"),
    (CFG_LINE, "EDIT", "MOVE_CURSOR", KEY("SPACE", None), None, "Moves the cursor to the right, to one character before the one to change; no other cursor key is described for this mode (to verify).", "MANUAL", SRC_INTRO, "p. 55"),
    (CFG_LINE, "EDIT", "INSERT", None, "I, then the characters", "The characters go in after the position of the cursor.", "MANUAL", SRC_INTRO, "p. 55"),
    (CFG_LINE, "EDIT", "DELETE_CHAR", None, "D, then SPACE once for each character", None, "MANUAL", SRC_INTRO, "p. 55"),
    (CFG_LINE, "EDIT", "REPLACE_CHAR", None, "C, then the new characters", None, "MANUAL", SRC_INTRO, "p. 55"),
    (CFG_LINE, "EDIT", "PUT_BACK", KEY("S", "CNTL"), None, "One option (I, D or C) per pass; a second press leaves the edit mode.", "MANUAL", SRC_INTRO, "p. 56"),
    (CFG_LINE, "EDIT", "CANCEL_LINE", KEY("C", "CNTL"), None, "Leaves the edit mode and keeps the line unchanged.", "MANUAL", SRC_INTRO, "p. 57"),
    (CFG_LINE, "EDIT", "DELETE_LINE", None, "The line number alone, then CR", None, "MANUAL", SRC_INTRO, "p. 31"),
    # ---- F&M screen editor of the Superboard (manual p. 52) -----------------------------------------------------
    (CFG_SB_FM, "EDIT", "MOVE_CURSOR", KEY("Joystick up"), None, "The manual says only 'joystick: move cursor'; the four joystick keys are listed, the direction of each is INFERRED from their names.", "INFERRED", SRC_SB, "p. 52"),
    (CFG_SB_FM, "EDIT", "MOVE_CURSOR", KEY("Joystick right"), None, None, "INFERRED", SRC_SB, "p. 52"),
    (CFG_SB_FM, "EDIT", "MOVE_CURSOR", KEY("Joystick down"), None, None, "INFERRED", SRC_SB, "p. 52"),
    (CFG_SB_FM, "EDIT", "MOVE_CURSOR", KEY("Joystick left"), None, None, "INFERRED", SRC_SB, "p. 52"),
    (CFG_SB_FM, "EDIT", "MOVE_CURSOR", KEY("E", "CNTL"), None, "To the end of the current line.", "MANUAL", SRC_SB, "p. 52"),
    (CFG_SB_FM, "EDIT", "DELETE_CHAR", KEY("D", "CNTL"), None, "At the cursor; the rest of the line moves left.", "MANUAL", SRC_SB, "p. 52"),
    (CFG_SB_FM, "EDIT", "DELETE_CHAR", KEY("W", "CNTL"), None, "From the cursor to the end of the line.", "MANUAL", SRC_SB, "p. 52"),
    (CFG_SB_FM, "EDIT", "INSERT", KEY("I", "CNTL"), None, "A space at the cursor; the rest of the line moves right.", "MANUAL", SRC_SB, "p. 52"),
    (CFG_SB_FM, "EDIT", "RECALL_LINE", KEY("R", "CNTL"), None, "The last line; eight lines are kept if a RAM chip is on the Superboard. How the key goes through the eight lines is not stated (to verify).", "MANUAL", SRC_SB, "p. 52"),
    (CFG_SB_FM, "EDIT", "RECALL_LINE", FWC("USB HISTORY"), None, "The last eight commands; the screen editor recalls them with the key above.", "MANUAL", SRC_SB, "p. 52"),
    (CFG_SB_FM, "EDIT", "COPY", KEY("X", "CNTL"), None, "The line of the cursor goes to a buffer of 96 characters; without a RAM chip the buffer of the recall key is used.", "MANUAL", SRC_SB, "p. 52"),
    (CFG_SB_FM, "EDIT", "PASTE", KEY("V", "CNTL"), None, "At the cursor.", "MANUAL", SRC_SB, "p. 52"),
    (CFG_SB_FM, "EDIT", "CLEAR_SCREEN", KEY("T", "CNTL"), None, "The cursor goes to the top left. The F&M manual gives the key for its own editor; the Superboard manual does not list it.", "INFERRED", SRC_FM, "sec. 3"),
    # ---- F&M BASIC V2.00 (manual section 3) ---------------------------------------------------------------------
    (CFG_FM, "ENTRY", "AUTO_NUMBER", ENT("AUTO", L_FM), None, None, "MANUAL", SRC_FM, "p. 1"),
    (CFG_FM, "ENTRY", "CANCEL_LINE", KEY("C", "CNTL"), None, "Ignores the line where the cursor is.", "MANUAL", SRC_FM, "sec. 3"),
    (CFG_FM, "EDIT", "RECALL_LINE", ENT("EDIT", L_FM), None, "Shows line X with the cursor on its first digit.", "MANUAL", SRC_FM, "sec. 3"),
    (CFG_FM, "EDIT", "RECALL_LINE", KEY("R", "CNTL"), None, "Repeats the last command, without a line number.", "MANUAL", SRC_FM, "sec. 3"),
    (CFG_FM, "EDIT", "CHOOSE_LINE", ENT("EDIT", L_FM), None, "By the line number given as argument.", "MANUAL", SRC_FM, "sec. 3"),
    (CFG_FM, "EDIT", "MOVE_CURSOR", KEY("Joystick up"), None, "The joystick corrects the line; the direction of each key is INFERRED from its name.", "INFERRED", SRC_FM, "sec. 3"),
    (CFG_FM, "EDIT", "MOVE_CURSOR", KEY("Joystick right"), None, None, "INFERRED", SRC_FM, "sec. 3"),
    (CFG_FM, "EDIT", "MOVE_CURSOR", KEY("Joystick down"), None, None, "INFERRED", SRC_FM, "sec. 3"),
    (CFG_FM, "EDIT", "MOVE_CURSOR", KEY("Joystick left"), None, None, "INFERRED", SRC_FM, "sec. 3"),
    (CFG_FM, "EDIT", "DELETE_CHAR", KEY("D", "CNTL"), None, "The character under the cursor.", "MANUAL", SRC_FM, "sec. 3"),
    (CFG_FM, "EDIT", "DELETE_CHAR", KEY("W", "CNTL"), None, "From the cursor to the end of the line.", "MANUAL", SRC_FM, "sec. 3"),
    (CFG_FM, "EDIT", "INSERT", KEY("I", "CNTL"), None, "A place is made under the cursor.", "MANUAL", SRC_FM, "sec. 3"),
    (CFG_FM, "EDIT", "PUT_BACK", None, "CR", "Puts the line back in memory.", "MANUAL", SRC_FM, "sec. 3"),
    (CFG_FM, "EDIT", "CLEAR_SCREEN", KEY("T", "CNTL"), None, "The cursor goes to the top left.", "MANUAL", SRC_FM, "sec. 3"),
]

# config selected, from (None = any), firmware command syntax, notes
SWITCHES = [
    (CFG_SB_FM, ("fwc", "USB SCREEN"), None),
    (CFG_LINE, ("fwc", "USB LINE"), None),
    (CFG_FM, ("entry", "CALL", L_CORE), "`CALL (@5000)` starts F&M BASIC; no other command selects it."),
]


def key_sub(key, mod, layer):
    cond = "key = %s" % q(key) + (" AND modifier = %s" % q(mod) if mod else " AND modifier IS NULL")
    return "(SELECT id FROM key_code WHERE layer_id = %d AND %s)" % (layer, cond)


def generate():
    out = ["-- " + "=" * 69, "--  BASIC 2 BASIC - COMX-35: editing tables", "--  GENERATED FILE from data/comx35_190_editing.py: edit that file and regenerate.",
           "-- " + "=" * 69, "", "PRAGMA foreign_keys = ON;", "BEGIN;", ""]
    w = out.append
    for cid, layer, code, name, cls, entry, default, pos, notes in CONFIGS:
        eid = "(SELECT id FROM entry WHERE name = %s AND layer_id = %d)" % (q(entry[0]), entry[1]) if entry else "NULL"
        op, redef = ("REPLACE", str(CFG_LINE)) if cid == CFG_FM else ("ADD", "NULL")
        w("INSERT INTO editor_config (id, layer_id, code, name, editor_class, edit_entry_id, is_default, position, notes, operation, redefines_id) VALUES "
          "(%d, %d, %s, %s, %s, %s, %d, %d, %s, '%s', %s);" % (cid, layer, q(code), q(name), q(cls), eid, default, pos, q(notes) if notes else "NULL", op, redef))
    for n, (cfg, what, notes) in enumerate(SWITCHES, start=1):
        if what[0] == "fwc":
            col, val = "firmware_command_id", "(SELECT id FROM firmware_command WHERE syntax = %s AND firmware_id = 530002)" % q(what[1])
        else:
            col, val = "entry_id", "(SELECT id FROM entry WHERE name = %s AND layer_id = %d)" % (q(what[1]), what[2])
        w("INSERT INTO editor_config_switch (id, config_id, from_config_id, %s, notes) VALUES (%d, %d, NULL, %s, %s);"
          % (col, 599500 + n, cfg, val, q(notes) if notes else "NULL"))
    pos = {}
    for n, (cfg, part, op, perf, text, notes, ev, src, page) in enumerate(ROWS, start=1):
        pos[(cfg, part)] = pos.get((cfg, part), 0) + 1
        keyid = entid = fwid = "NULL"
        if perf and perf[0] == "key":
            keyid = key_sub(perf[1], perf[2], perf[3])
        elif perf and perf[0] == "entry":
            entid = "(SELECT id FROM entry WHERE name = %s AND layer_id = %d)" % (q(perf[1]), perf[2])
        elif perf and perf[0] == "fwc":
            fwid = "(SELECT id FROM firmware_command WHERE syntax = %s AND firmware_id = 530002)" % q(perf[1])
        pg, loc, pnote = _split_place(page) if page else (None, None, None)
        if pnote:
            notes = ((notes.strip() + " ") if notes else "") + "(" + pnote + ")"
        w("INSERT INTO editor_row (id, config_id, part, operation_id, position, key_code_id, entry_id, firmware_command_id, key_text, notes, evidence) "
          "VALUES (%d, %d, %s, (SELECT id FROM editor_operation WHERE code = %s), %d, %s, %s, %s, %s, %s, %s);"
          % (599100 + n, cfg, q(part), q(op), pos[(cfg, part)], keyid, entid, fwid, q(text) if text else "NULL", q(notes.strip()) if notes else "NULL", q(ev)))
        w("INSERT INTO fact_source (table_name, row_id, source_id, page, location) VALUES ('editor_row', %d, %d, %s, %s);" % (599100 + n, src, _q(pg), _q(loc)))
    w("COMMIT;")
    return "\n".join(out) + "\n"


if __name__ == "__main__":
    path = os.path.join(HERE, "comx35_190_editing.sql")
    tmp = path + ".tmp"
    with open(tmp, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(generate())
    os.replace(tmp, path)
    print("written", path)
