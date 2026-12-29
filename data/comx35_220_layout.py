"""BASIC 2 BASIC - COMX-35: scheme of the keyboard (layout_x, layout_y, layout_width), 2026-12-22.

Generates data/comx35_220_layout.sql:   python data/comx35_220_layout.py
Loaded last (name order): it updates the key_code rows written by the other generators and adds the keycap rows.
The positions are read from a photograph (data/sources/comx35/Comx-35.jpg), in units of one ordinary key and steps of
a quarter of a unit; they are a scheme, not a scale drawing. The matrix (hw_x, hw_y) is not entered. Nothing here is verified.
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from comx35 import q

COMX35 = 500001
L_CORE = 500001
SRC_PHOTO = 599700
K0 = 599800   # ids of the key_code rows written here

# (label, x, y, width, instance, kind)  kind: K keycap, M modifier, S special
KEYS = [("RT", 0, 0, 0.75, None, "S")]
KEYS += [(c, 1 + i, 0, None, None, "K") for i, c in enumerate("1234567890<=>")]
KEYS += [("ESC", 0, 1, 1.25, None, "S")]
KEYS += [(c, 1.5 + i, 1, None, None, "K") for i, c in enumerate("QWERTYUIOP")]
KEYS += [("\\", 11.5, 1, None, None, "K"), ("CR", 12.5, 1, 1.25, None, "K")]
KEYS += [("CNTL", 0, 2, 0.75, None, "M"), ("?", 1, 2, None, None, "K")]
KEYS += [(c, 2 + i, 2, None, None, "K") for i, c in enumerate("ASDFGHJKL")]
KEYS += [("+", 11, 2, None, None, "K"), ("-", 12, 2, None, None, "K"), ("*", 13, 2, None, None, "K")]
KEYS += [("DEL", 0, 3, 0.75, None, "K"), ("SHIFT", 1, 3, 1.25, "LEFT", "M")]
KEYS += [(c, 2.5 + i, 3, None, None, "K") for i, c in enumerate("ZXCVBNM")]
KEYS += [(",", 9.5, 3, None, None, "K"), (".", 10.5, 3, None, None, "K"), ("/", 11.5, 3, None, None, "K"),
         ("SHIFT", 12.5, 3, 1.25, "RIGHT", "M")]
KEYS += [("SPACE", 3.5, 4, 6.75, None, "K")]
# the four joystick directions: keys of the core layer (codes of the cursor moves), centred on the printed arrows
JOY = [("Joystick up", 15, 1), ("Joystick left", 14, 2), ("Joystick right", 16, 2), ("Joystick down", 15, 3)]
EXISTING = {"DEL", "SPACE"}   # unmodified rows written by other generators: only the position is added


def num(v):
    return "NULL" if v is None else repr(float(v))


def generate():
    out = ["BEGIN;"]
    w = out.append
    w("INSERT INTO source (id, title, author, publisher, year, kind, url, notes) VALUES (%d, %s, 'Stefan de Bruin (Etxmato)', 'Wikimedia Commons', 2008, 'WEB', 'https://commons.wikimedia.org/wiki/File:Comx-35.jpg', %s);"
      % (SRC_PHOTO, q("Photograph of a COMX 35 (Wikipedia)"), q("Local copy data/sources/comx35/Comx-35.jpg. Taken from Wikimedia Commons (page given by the user, 2026-12-22). Description: The COMX 35; home made picture, transferred from en.wikipedia; date 30 May 2008 (original upload; original text 2006). Licence: Creative Commons Attribution-Share Alike 3.0 Unported, or the GNU Free Documentation License 1.2 or later (both on the page).")))
    w("INSERT INTO fact_source (table_name, row_key, source_id) VALUES ('key_position_evidence', '%d', %d);" % (COMX35, SRC_PHOTO))
    w("INSERT INTO key_position_evidence (machine_id, evidence, notes) VALUES (%d, 'PHOTO', %s);"
      % (COMX35, q("Scheme read from the photograph: five rows, the staggered rows start at 0.5, the space bar is 6.75 units wide, the narrow orange keys 0.75 and the wide ones 1.25. "
                              "The joystick directions are placed on the arrows printed around the stick. The matrix of the keyboard (hw_x, hw_y) is not entered.")))
    n = 0
    for label, x, y, width, inst, kind in KEYS:
        inst_sql = "NULL" if inst is None else q(inst)
        # the rows of the other planes (CNTL, SHIFT) of the same key get the same position
        w("UPDATE key_code SET layout_x = %s, layout_y = %s, layout_width = %s%s WHERE key = %s AND layer_id BETWEEN 500001 AND 599999%s;"
          % (num(x), num(y), num(width), ", is_keycap = 1" if label in EXISTING else "", q(label),
             "" if kind != "M" else " AND 0"))
        if label in EXISTING:
            continue
        n += 1
        if label == "RT":
            note = "The RT (RESET) key resets the computer to the power-on state: the screen is cleared, the start-up message appears and all user memory is erased. It works only while the space bar is held down, to prevent an accidental reset. [2] p. 7"
        elif kind == "M":
            note = "Modifier key (photograph). The key has no code of its own in the data."
        else:
            note = "Keycap of the photograph; the code of this plane is not entered in this row."
        w("INSERT INTO key_code (id, layer_id, machine_id, key, modifier, code, read_with, keyword_id, hw_code, hw_x, hw_y, layout_x, layout_y, "
          "layout_width, key_instance, is_keycap, is_modifier, is_special, plane_state, decoded_by, notes, operation, redefines_id) "
          "VALUES (%d, %d, %d, %s, NULL, NULL, NULL, NULL, NULL, NULL, NULL, %s, %s, %s, %s, %d, %d, %d, NULL, NULL, %s, 'ADD', NULL);"
          % (K0 + n, L_CORE, COMX35, q(label), num(x), num(y), num(width), inst_sql, 1 if kind == "K" else 0,
             1 if kind == "M" else 0, 1 if kind == "S" else 0, q(note)))
    for label, x, y in JOY:
        w("UPDATE key_code SET layout_x = %s, layout_y = %s WHERE key = %s AND layer_id BETWEEN 500001 AND 599999;" % (num(x), num(y), q(label)))
    w("COMMIT;")
    return "\n".join(out) + "\n"


if __name__ == "__main__":
    path = os.path.join(HERE, "comx35_220_layout.sql")
    text = generate()
    tmp = path + ".tmp"
    with open(tmp, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    os.replace(tmp, path)
    print("written", path)
