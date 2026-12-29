"""BASIC 2 BASIC - COMX-35: keys with a word (F&M function keys, keyword mode of the 80-column card), 2026-12-21.

Generates data/comx35_210_keys.sql:   python data/comx35_210_keys.py
Loaded last (name order): it needs the keywords and the key_code rows of the core layer.
Nothing here is verified (verified stays 0).
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from comx35 import q as _q, row
from comx35_text import clean_text


def q(v):
    return _q(clean_text(v))

COMX35 = 500001
L_CORE, L_FM, L_80 = 500001, 590001, 560001
K0 = 599600   # ids of the key_code rows written here


def kw(word):
    return "(SELECT id FROM keyword WHERE text = %s AND id BETWEEN 500000 AND 599999 ORDER BY layer_id DESC LIMIT 1)" % q(word)


def base(letter):
    return "(SELECT id FROM key_code WHERE layer_id = %d AND key = %s AND modifier = 'CNTL' AND plane_state IS NULL)" % (L_CORE, q(letter))


# F&M BASIC V2.00, manual LIJST 1 (the Dutch manual, p. 4): letter, word
FM_KEYS = [("A", "AUTO"), ("B", "RENUMBER"), ("E", "EDIT"), ("F", "FORMAT"), ("G", "GOTO"), ("H", "INPUT"), ("J", "J-ON"), ("K", "KEY"), ("L", "LIST"),
           ("M", "MUSIC"), ("N", "NOISE"), ("O", "CPOS"), ("P", "PRINT"), ("Q", "QUIT"), ("S", "SCREEN"), ("U", "RUN"), ("V", "VOLUME"),
           ("X", "BLOAD"), ("Y", "COLOR"), ("Z", "BSAVE")]
FM_CONFLICT = {"F": "The 80-column card uses the same key to switch its keyword mode on and off.",
               "Q": "The 80-column card uses the same key to go back to the 40-column display."}

# 80-column card (firmware 540004): code of the key (1 = A), word typed in the keyword mode, effect with the mode off
KEYWORD_WORDS = {"A": ("INPUT", "INPUT"), "D": ("DOS", "DOSCAT"), "E": ("EDIT", "EDIT"), "G": ("LIST", "LIST"), "N": ("NEW", "NEW"), "O": ("PEEK", "PEEK"),
                 "P": ("PRINT", "PR"), "Q": ("POKE", "POKE"), "T": ("CALL", "CALL"), "U": ("CARD", "CARD"), "V": ("DOS", "DOSSAVE"),
                 "W": ("DOS", "DOSDEL"), "X": ("RUN", "RUN"), "Y": ("READ", "READ"), "Z": ("RETURN", "RETURN")}
ALWAYS = {"B": "Inverse display: new characters are dark on a bright background; pressed again, back to normal.",
          "F": "Keyword mode on or off (not in the manual).",
          "H": "Home: clears the screen and puts the cursor at the top left.",
          "L": "Shift lock: lower case letters become upper case and the other way round; pressed again, back to normal.",
          "Q": "Back to the 40-column display. With the keyword mode off; whether the key does this only then is not checked on the ROM: da verificare.",
          "T": "Self test of the board (ends with [[CNTL]] + [[Q]]). With the keyword mode off; whether the key does this only then is not checked on the ROM: da verificare."}


def generate():
    out = ["-- " + "=" * 69, "--  BASIC 2 BASIC - COMX-35: keys that type a word",
           "--  GENERATED FILE from data/comx35_210_keys.py: edit that file and regenerate.", "-- " + "=" * 69, "",
           "PRAGMA foreign_keys = ON;", "BEGIN;", ""]
    w = out.append
    n = 0

    def key(layer, letter, keyword_expr, code, plane, notes, always_base):
        nonlocal n
        n += 1
        cols = "id, layer_id, machine_id, key, modifier, code, keyword_id, plane_state, decoded_by, notes, operation, redefines_id"
        if always_base:   # replaces the row of the core layer when there is one
            op = "CASE WHEN %s IS NULL THEN 'ADD' ELSE 'REPLACE' END" % base(letter)
            red = base(letter)
        else:
            op, red = "'ADD'", "NULL"
        w("INSERT INTO key_code (%s) VALUES (%d, %d, %d, %s, 'CNTL', %s, %s, %s, 'ROM', %s, %s, %s);"
          % (cols, K0 + n, layer, COMX35, q(letter), q(code), keyword_expr, q(plane), q(notes), op, red))

    # F&M BASIC: the word typed at power-up; the key is a CNTL + letter
    for letter, word in FM_KEYS:
        note = "Types the word at power-up. Each word is kept in a RAM cell, one per letter, from `$44A1` for A; the manual gives `POKE (@44A1,...)` for a new word and does not say what the value is: da verificare."
        if letter in FM_CONFLICT:
            note += " " + FM_CONFLICT[letter] + " Which of the two works when both are present is not checked: da verificare."
        key(L_FM, letter, kw(word), ord(letter) - 64, None, note + " [90002] sec. 4", True)
    # 80-column card
    for letter in sorted(set(KEYWORD_WORDS) | set(ALWAYS)):
        code = ord(letter) - 64
        if letter in ALWAYS:
            key(L_80, letter, "NULL", code, None, ALWAYS[letter] + " [60002] sec. 2.2.7" if letter != "F" else ALWAYS[letter], True)
        if letter in KEYWORD_WORDS:
            word, typed = KEYWORD_WORDS[letter]
            extra = "" if typed == word else " It types `%s`." % typed
            key(L_80, letter, kw(word), code, "KEYWORD_MODE", "In keyword mode, types the word." + extra + " Decoded from the ROM (table of words at `$C4F0`): not in the manual.", False)
    w("INSERT INTO feature (layer_id, feature_kind_id, value, evidence, verified, notes) SELECT %d, id, 'KEY_ENTERS_KEYWORD', 'INFERRED', 0, %s FROM feature_kind WHERE code = 'MODAL_KEYBOARD';"
      % (L_80, q("With the board on, CNTL + F switches a keyword mode: CNTL + a letter then types a whole word. Decoded from the ROM; not in the manual.")))
    w("INSERT INTO key_plane_state (id, machine_id, code, text, notes) VALUES (599900, %d, 'KEYWORD_MODE', 'Keyword mode', %s);"
      % (COMX35, q("The 80-column board is switched to the keyword mode with CNTL + F: CNTL + a letter then types a whole word.")))
    w("INSERT OR IGNORE INTO table_status (table_kind_id, layer_id, status, notes) SELECT id, %d, 'COMPLETE', %s FROM table_kind WHERE code = 'KEYBOARD_CODES';"
      % (L_FM, q("The words are those at power-up; each is kept in a RAM table, one cell per letter, that POKE can change.")))
    w("COMMIT;")
    return "\n".join(out) + "\n"


if __name__ == "__main__":
    path = os.path.join(HERE, "comx35_210_keys.sql")
    text = generate()
    tmp = path + ".tmp"
    with open(tmp, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    os.replace(tmp, path)
    print("written", path)
