"""BASIC 2 BASIC - the Teletype Model 33 ASR terminal: hardware module, firmware and the law of its 128 character codes.

Shared data (loaded BEFORE all the other data files by build_database.py): used by the Dartmouth machines and by the Altair 8800.
Run `python data/asr33.py` to write data/asr33.sql. Owner: chat "Dartmouth". Id block 290000-299999.
Sources: the Teletype manual and the 4th edition manual [4] p. 68 (table of CHANGE); evidence MANUAL.
"""
import os

ID = 290000
MODULE = ID + 1
FIRMWARE = ID + 1
CHARSET_US, CHARSET_UK_ID = ID + 2, ID + 3     # the two sets of the module
CODE_BASE = ID + 1000          # character_code of code n: CODE_BASE + n
# The second version of the terminal: the keyboard of 1974 has ESC (code 27) where the original of 1963 has ALT MODE.
MODULE_ESC = ID + 2
FIRMWARE_ESC = ID + 2
CHARSET_US_ESC, CHARSET_UK_ESC = ID + 4, ID + 5
CODE_BASE_ESC = ID + 2000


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
# Names of the control codes: the legend printed on the key, one spelling per version, as printed (D-0398; user rule 2026-12-24:
# a legend only where a figure shows it). BELL and RUB-OUT in the notes are the 4th edition manual's spelling [4] p. 68.
# 1963: Teletype Bulletin 273B, figure 7-12, page 7-12: WRU on E, TAPE on R, TAPE struck through on T, TAB on I, X OFF on S,
# EOT on D, RU on F (the user remembered RJ), BELL on G, VT on K, FORM on L, keys LINE FEED, RE-TURN, RUB OUT, ALT MODE.
# Q has no legend, so code 17 has no name here (the site shows DC1).
KEY_NAMES = {4: "EOT", 5: "WRU", 6: "RU", 7: "BELL", 9: "TAB", 10: "LINE FEED", 11: "VT", 12: "FORM", 13: "RETURN",
             18: "TAPE", 19: "X OFF", 20: "TAPE (struck through)", 125: "ALT MODE", 127: "RUB OUT"}
# Later version (ESC): where a photograph and a diagram differ, the photograph wins (user rule 2026-12-24). The photograph is
# data/sources/dartmouth/Teletype Model 33_files/teletype-model-33-top.jpg (a keyboard with ESC, undated): Q X-ON, S X OFF,
# G BELL, keys LINE FEED, RE-TURN, RUB OUT, ESC; no other control legend. (Figure 12 of 574-121-100TC issue 4, June 1974, a
# diagram, prints the ASCII abbreviations on the letters and DELETE for code 127: not used.)
KEY_NAMES_ESC = {7: "BELL", 10: "LINE FEED", 13: "RETURN", 17: "X-ON", 19: "X OFF", 27: "ESC", 127: "RUB OUT"}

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


# Names of the control codes, one spelling per module (user decision 2026-12-27: each version of the terminal uses the short and
# long names of the standard of its time). Original module (1963): ASA X3.4-1963, code table p. 5 and legend pp. 5-6 (data/sources/
# dartmouth/ASCII_X3.4-1963.pdf, md5 910fe9f3e9f682fa06af9056a0f7ebbb): (short name, long name as the legend writes it). Code 125
# is the "unassigned control" of the standard, which the ALT MODE key of the Teletype sends: name as printed on the key.
# Codes 124 (ACK) and 126 (ESC) are named as the table writes them; what the ASR-33 does with them is not stated.
NAMES_1963 = {
    0: ("NULL", "Null/Idle"), 1: ("SOM", "Start of message"), 2: ("EOA", "End of address"), 3: ("EOM", "End of message"),
    4: ("EOT", "End of transmission"), 5: ("WRU", "\"Who are you?\""), 6: ("RU", "\"Are you...?\""),
    7: ("BELL", "Audible signal"), 8: ("FE0", "Format effector"), 9: ("HT/SK", "Horizontal tabulation; skip (punched card)"),
    10: ("LF", "Line feed"), 11: ("VTAB", "Vertical tabulation"), 12: ("FF", "Form feed"), 13: ("CR", "Carriage return"),
    14: ("SO", "Shift out"), 15: ("SI", "Shift in"), 16: ("DC0", "Device control reserved for data link escape"),
    17: ("DC1", "Device control"), 18: ("DC2", "Device control"), 19: ("DC3", "Device control"),
    20: ("DC4", "Device control (stop)"), 21: ("ERR", "Error"), 22: ("SYNC", "Synchronous idle"),
    23: ("LEM", "Logical end of media"), **{24 + k: (f"S{k}", "Separator (information)") for k in range(8)},
    124: ("ACK", "Acknowledge"), 125: ("ALT MODE", "Unassigned control"), 126: ("ESC", "Escape"),
    127: ("DEL", "Delete/Idle"),
}
# Later module (ESC): USA Standard Code for Information Interchange, USAS X3.4-1968, approved October 10, 1968, section 4.1
# legend p. 7 (data/sources/dartmouth/ASCII_X3.4-1968.pdf, md5 a2c74a2a2ae736a9d8bf30a88cf40c45; the same names as RFC 20):
# (abbreviation, name as the legend writes it, without the class tags CC/FE/IS).
NAMES_1968 = {
    0: ("NUL", "Null"), 1: ("SOH", "Start of Heading"), 2: ("STX", "Start of Text"), 3: ("ETX", "End of Text"),
    4: ("EOT", "End of Transmission"), 5: ("ENQ", "Enquiry"), 6: ("ACK", "Acknowledge"),
    7: ("BEL", "Bell (audible or attention signal)"), 8: ("BS", "Backspace"),
    9: ("HT", "Horizontal Tabulation (punched card skip)"), 10: ("LF", "Line Feed"), 11: ("VT", "Vertical Tabulation"),
    12: ("FF", "Form Feed"), 13: ("CR", "Carriage Return"), 14: ("SO", "Shift Out"), 15: ("SI", "Shift In"),
    16: ("DLE", "Data Link Escape"), 17: ("DC1", "Device Control 1"), 18: ("DC2", "Device Control 2"),
    19: ("DC3", "Device Control 3"), 20: ("DC4", "Device Control 4 (Stop)"), 21: ("NAK", "Negative Acknowledge"),
    22: ("SYN", "Synchronous Idle"), 23: ("ETB", "End of Transmission Block"), 24: ("CAN", "Cancel"),
    25: ("EM", "End of Medium"), 26: ("SUB", "Substitute"), 27: ("ESC", "Escape"), 28: ("FS", "File Separator"),
    29: ("GS", "Group Separator"), 30: ("RS", "Record Separator"), 31: ("US", "Unit Separator"), 127: ("DEL", "Delete"),
}


def character_code_rows(variant="ORIGINAL"):
    """Codes 0-127: what the Teletype ASR-33 does with each code. Printable: 32-95 (64 characters, upper case only).
    variant ORIGINAL: the terminal of 1963 (ALT MODE, code 125); ESC: the later terminal (ESC key, code 27)."""
    esc = variant == "ESC"
    for code in range(128):
        r = dict(id=(CODE_BASE_ESC if esc else CODE_BASE) + code, firmware_id=FIRMWARE_ESC if esc else FIRMWARE, code=code,
                 evidence="MANUAL")
        std = NAMES_1968 if esc else NAMES_1963
        if code in std:
            r["name"], r["full_name"] = std[code]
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
            if code in (124, 126) and not esc:
                r["notes"] = ("Named ACK (124) and ESC (126) by the code table of ASA X3.4-1963 p. 5, which has them in its last "
                              "column; whether the ASR-33 sends them or what the printer does with them is not stated.")
            if code == 125 and not esc:
                r["notes"] = ("Sent by the ALT MODE key of the keyboard of 1963. [15] Fig. 7-12 The "
                              "Dartmouth systems read it as \"delete the line being typed\". [1] p. 16 What the printer does "
                              "with it is not stated.")
        else:
            r.update(kind="UNUSED", unused_behaviour="NOTHING", notes=TTY_IGNORED.get(code))
            if code == 27 and esc:
                r["notes"] = ("Sent by the ESC key of the keyboard of 1974, the key "
                              "that the keyboard of 1963 has as ALT MODE. [11] Fig. 12 What the printer does with it is not stated "
                              "(to verify); what a program does with it belongs to the dialect.")
        cap = (KEY_NAMES_ESC if esc else KEY_NAMES).get(code)
        if cap:
            r["notes"] = ((r.get("notes") + " ") if r.get("notes") else "") + f"Keycap legend: {cap}."
        yield r


# ---------------------------------------------------------------------
# The drawing of the keyboard (layout_x, layout_y, layout_width of key_code; units of one key, steps of a quarter)
# ---------------------------------------------------------------------
# Read on figure 12 of the Teletype manual 574-121-100TC (page 12, "Typical Alphanumeric Keyboard Arrangement"; evidence
# DIAGRAM, approximate) by measuring the centres of the key circles on the page rendered at 300 dpi: pitch of the keys
# 101 px; the rows are staggered (digits from 0.5, Q from 1, A from 1.25, Z from 1.75) and the circles of CTRL and
# SHIFT (three keys) are larger but sit on the same pitch. x is the left edge of the cell of the key, y the row (0 = digits).
# These are not matrix positions (hw_x, hw_y stay empty: the keyboard is a mechanical codebar). Used by the Dartmouth
# machines (data/dartmouth.py) and by the Altair (data/altair.py).
_LAYOUT = {}
for _y, _x0, _keys in ((0, 0.5, "1234567890:-"), (1, 1.0, "QWERTYUIOP"), (2, 1.25, "ASDFGHJKL;"), (3, 1.75, "ZXCVBNM,./")):
    for _i, _k in enumerate(_keys):
        _LAYOUT[_k] = (_x0 + _i, _y)
_LAYOUT.update({"HERE IS": (12.5, 0), "ESC": (0.0, 1), "LINE FEED": (11.0, 1), "RETURN": (12.0, 1), "CTRL": (0.25, 2),
                "RUBOUT": (11.25, 2), "REPT": (12.25, 2), "BREAK": (13.25, 2), "SPACE": (5.0, 4)})
_LAYOUT_WIDTH = {"SPACE": 4}                                  # the others are 1
_SHIFT_LAYOUT = {"LEFT": (0.75, 3), "RIGHT": (11.75, 3)}      # the two SHIFT keys, width 1

LAYOUT_EVIDENCE_NOTES = ("A typical alphanumeric keyboard of the Teletype 33: the drawing of four rows "
                         "and the space bar (layout_x, layout_y, layout_width, units of one key, quarter steps), measured on "
                         "the centres of the key circles; approximate.")


def layout_of(key, key_instance=None):
    """The layout_* columns of a key of the ASR-33 keyboard ({} if the key is not on the drawing)."""
    if key == "SHIFT":
        x, y = _SHIFT_LAYOUT[key_instance]
    elif key in _LAYOUT:
        x, y = _LAYOUT[key]
    else:
        return {}
    r = {"layout_x": x, "layout_y": y}
    if key in _LAYOUT_WIDTH:
        r["layout_width"] = _LAYOUT_WIDTH[key]
    return r


# ---------------------------------------------------------------------
# Character sets and glyphs of the terminal (owner: the hardware module, user decision 2026-12-23)
# ---------------------------------------------------------------------
# The terminals were Teletype ASR-33 (and 35): a 64-character set, codes 32-95 of ASCII-1963, upper case
# only (94 = up arrow, 95 = back arrow). Printing was mechanical, so there are no original glyphs: these
# 24x24 bitmaps are a RECONSTRUCTION, rasterized from the TrueType font "TeleType ASR 33 UK" (c) 2015
# David Bonham (data/sources/dartmouth/teletype.ttf), drawn from photographs of faded Teletype listings. The font's
# pound sign (its glyph 0x60) is the only glyph of the UK variant: the UK print head printed the pound
# sign where the US head printed $ (code 36). Rasterization: all glyphs at one scale, the band from the
# highest to the lowest ink mapped to rows 1-21, each glyph centred horizontally,
# box filter, ink > 45 %.
# The 24x24 table (the one entered) is cleaned of the ragged edge of the printout (user-approved proposal of the
# chat Unicode, 2026-12-23): each glyph rendered at 800 px, the ink band of all glyphs mapped to rows 1-21, Gaussian
# smoothing (sigma 30 px; 10-22 px for the thin glyphs - = ' " . , : ; _ # % & @), binarized at 50 %, reduced to the cell with
# the box filter and the 45 % threshold. By decision of the user: ! (33) and X (88) are the earlier glyphs lightly cleaned,
# $ (36) is unchanged, the up arrow (94) is the earlier glyph minus two stray pixels, the pound sign (163) is the earlier
# glyph lightly cleaned with the eyelet redrawn.
GLYPH_SIZE = 24
POUND = 163                       # key of the pound sign (glyph 0x60 of the font) in the dicts below
CHARSET = dict(code="ASR33", name="Teletype ASR-33, US print head (reconstruction)", language="en", country="US", is_default=1,
               width=GLYPH_SIZE, height=GLYPH_SIZE,
               description="Reconstruction: the ASR-33 printed with a type cylinder, so these bitmaps are rasterized "
                           "from the TrueType font \"TeleType ASR 33 UK\" (c) 2015 David Bonham, drawn from "
                           "photographs of Teletype listings. 64 glyphs, codes 32-95 of ASCII-1963, no lower case.")
CHARSET_UK = dict(code="ASR33_UK", name="Teletype ASR-33, UK print head (reconstruction)", language="en", country="GB",
                  selection="The type cylinder is changed by hand.",
                  width=GLYPH_SIZE, height=GLYPH_SIZE,
                  description="Variant of the US set: the pound sign in place of $ (code 36); the other glyphs "
                              "are inherited. Reconstruction from the same font, made for the ICL 2903 emulator, "
                              "which imitates an ASR-33 with a UK print head.")

ASR33_GLYPHS_24 = {
    32: "000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000",
    33: "000000000000003C00007E00007E00007E00007C00007C00003C00007E00007C00007C00007C00003C00003800001800003C00007E00007E00007E00007C00003C00000000000000",
    34: "00000000000003C38007C7C007C7C00787C007878003878003C780038300000000000000000000000000000000000000000000000000000000000000000000000000000000000000",
    35: "000000000000000000000CC0001CC0001CC00019C00019C000FFE000FFC000378000F78003FFC003FFC001EE0001CE0001DC0003DC0003BC00019800000000000000000000000000",
    36: "000000000000003C0000FF0003FF8007FBC003B8C007380007B80003F80001FC0000FF80003F800039E00038E00038E00038E00639E007FFC007FF8001FE00001C00000000000000",
    37: "00000000000003FF8007FF800FE3800E63000E66000FEE0007FE00001C0000180000380000700000600000E78001FFE003DCE0039CE0079FE0078FC0060780000000000000000000",
    38: "000000000000007C00007E0000FF0000E70000E70000E70000FE0001FE0003FC0007F0000FF9E00F3FE00E3FC00F1F800FBF800FFFE007FFE003F9E0018000000000000000000000",
    39: "000000000000003C00007E00007E00007E00003E00003E00003C00003C00001C00000000000000000000000000000000000000000000000000000000000000000000000000000000",
    40: "000000000000000600000F00001E00003C0000780000700000F00000E00000E00000E00000F00000F00000F000007800003E00003F00001F00000F00000600000000000000000000",
    41: "00000000000000F000007800007C00003C00001E00000E00000F00000700000700000700000700000F00000E00001E00003E00007C0000780000F00000E000000000000000000000",
    42: "00000000000000000000000000180000380000380003BDE007FFE003FFC000FF8000FF8003FFC007FFE007FDE0003C00003C00003800000000000000000000000000000000000000",
    43: "000000000000000000000000000000001C00003C00003C00007E0003FFE007FFF007FFF001FFE0003E00003C00003C00003C00001800000000000000000000000000000000000000",
    44: "000000000000000000000000000000000000000000000000000000000000000000000000001E00001F00001F00001F00001F00007E0000FE0001F80001F000000000000000000000",
    45: "00000000000000000000000000000000000000000000000000E88007FFE00FFFF00FFFF007FFE00399C0000000000000000000000000000000000000000000000000000000000000",
    46: "000000000000000000000000000000000000000000000000000000000000000000000000000000000000003800007C00007C00007C00003800000000000000000000000000000000",
    47: "0000000000000000E00001E00001E00003C00007C0000F80000F80001F00003E00007C0000FC0000F80001F00001E00003E00007C00007C000078000030000000000000000000000",
    48: "00000000380000FE0001FF0003FF0003CF8003C78003878003878003870003830003830003838003878003878003878003878003EF8001FF0001FE00007C00000000000000000000",
    49: "000000000000001C00003C00003E00003E00001E00001C00001C00001C00001C00001C00001C00001C00001C00001C00003E00003E00007F00007F00007F00001800000000000000",
    50: "000000000000007E0001FF0003FF800783C00701C00701E00601E00001E00003C0000FC0003F0000FC0001E00003C0000780000780E007FFE007FFE003FFC0000000000000000000",
    51: "00000000000000FF0001FF8003FFC00381C00101C00001C00001C00003C00007C00007C00003C00001E00001E00701E00781E007C3E003FFC001FF8000FF00000000000000000000",
    52: "0000000000000018000038000038000038C00079C000F1E000E1E001E1E001C1E003C1E007C1E00FC1E00FFFF00FFFF007FFF00087F00003F00003F00001F0000000000000000000",
    53: "00000000000000FF8001FF8003FF0003800003000003800007FC0003FF0003FF800007C00003C00001E00001E00001E00203E00787C007FFC003FF8000FE00000000000000000000",
    54: "000000000000001E00003E00007C0000F00001C00003C00003E00007FF0007FF8007C3C00781C00700E00700E00700E00781E003C3C003FFC001FF80007E00000000000000000000",
    55: "00000000070001FFE003FFE003FFE00383E00103C0000380000780000700000700000E00000E00001E00001C00001C00001C00003C00003C00003800001800000000000000000000",
    56: "00000000000000FE0001FFC003FFC00383C00303C003838003C78003FF8001FF8001FFC003C3C00781E00700E00700E00781E003C1E003FFC001FF8000FF00001800000000000000",
    57: "00000000000000FE0001FF0003FF800783C00701C00701E00700E00701E00381E003C7E001FFC000FFC0003FC0000F80000F00003F00007E0000FC0000F000000000000000000000",
    58: "000000000000000000000000000000001800003C00007E00007E00007E00003C00001800000000000000003C00007E00007E00007E00007C00003C00001800000000000000000000",
    59: "000000000000000800001E00003F00007F00007F00003E00001C00000000000800003E00003E00003F00003E00003E00007C0001F80001F80001E000000000000000000000000000",
    60: "0000000000000000000000000000F00007F0001FF000FFC003FE0007F0000FC0000FE00007F80001FF00007FC0000FE00003E00000C0000000000000000000000000000000000000",
    61: "00000000000000000000000000000000000000000001FFC003FFE001FFC000000000000001FFE003FFE001E7C0000000000000000000000000000000000000000000000000000000",
    62: "00000000000000000000000000000001C00003F00001FC0000FF80003FC0001FE0000FE0000FE0003FC001FF0003FC0003F00003C000000000000000000000000000000000000000",
    63: "00000000000000780001FE0003FF0003FF80038780000780000780000F80001F00001E00003C00003800001800000000000000003800003C00003C00003800001000000000000000",
    64: "000000000000007E0001FF8001FFC00381C00300E0073CE007FFE007FFE006F7E007E7E007E7E007FFE007FFC007BF8003840003830001FF8000FF80007E00000000000000000000",
    65: "000000000000001000003C00007C00007E0000FE0000C70001C3000183800183800381C00383C003FFC007FFC007FFC00701E00701E00F81F00F81F00F81F0000000000000000000",
    66: "00000000000007FF0007FFE007FFF00780F003807003803003807003C0F003FFF003FFF003FFF00380F80380780380380380780780780FFFF00FFFE00FFFC0000C00000000000000",
    67: "000000000000003F8000FFC001FFE003C1E00380E00300000700000700000700000700000700000700000700000780E00781E003C3E003FFC001FF8000FF00001C00000000000000",
    68: "00000000000007FE000FFF800FFFC00781E00700E00700E00700700700700700700300700300700300F00300F00780E00781E007C7C00FFFC00FFF000FFE00000000000000000000",
    69: "00000000000007FFC00FFFE00787E0030060030000030000038C0003FE0003FE0003FE0003FE0003800003800003802007807007FFF00FFFF00FFFE007FFC0000000000000000000",
    70: "000000001C000FFFE00FFFF00FFFF0078070078000038000039C0003FE0003FE0003FE0003FE0003CC000380000380000780000780000FC0000FC000078000000000000000000000",
    71: "000000000000007F8000FFC001FFC003C3C00381C00300000300000700000701800707C00707E00703E00781E00781E00781E003C3E001FFE001FFE0007FC0000000000000000000",
    72: "0000000600001F83F01F83F01F03F00F01E00F01E00781E00783E007FFC007FFC007FFC00FC7C00F83C00F03C00F03E00F83E00F83F01F83F01F83F00F01E0000000000000000000",
    73: "00000000000000FF0000FF0000FE00007C00003C00003800003800003800003800003800003800003C00003C00003C00003C0000FE0001FF8001FF8001FF80000000000000000000",
    74: "0000000000000001C00003E00003E00001C00001C00001C00001C00001C00001C00001C00381C00781C00781C007C3C007C3C003FF8003FF0000FE00001800000000000000000000",
    75: "0000000000000701E00F03F00703E00303C0030780030F00031E0003BE0003FE0003FE0003EF000387000387800783800703C00783E00F83F00F83F00301E0000000000000000000",
    76: "00000000000007800007C00007800007800003800003800003800003800003800003800003800003800003800003C07007C1F007FFF00FFFF00FFFE000FCC0000000000000000000",
    77: "0000000000000600300F00F80F81F007C3F007C3F007E3F007FFF0077FF0063FF0063E70063C70071C700708700700700700F00F80F00F81F80FC1F80780F8000000000000000000",
    78: "0000000000000F01F00F81F00FC1F007E0F007E0E007F0E007F0F00778F00638F0061CF0061EF0061FE0070FE0070FE00F87E00F87E00F83E00F81C0060080000000000000000000",
    79: "00000000000001FF8003FFC00701E00700E00600E00200E00600E00600E00700E00700E00700E00700E00700E00700E00700E00781E007FFE003FFC003FFC000F000000000000000",
    80: "00000000000007FF000FFFC00FFFE00787F00781F00380F00380F00381F00383F003FFE003FFC003FF800380000380000780000780000F80000FC000078000000000000000000000",
    81: "000000000000007F0000FF8001FFC00383C00301C00700E00700E00700E00600E00600E00600E00638E0063CE0071FE0039FE003FFE003FFF001FFF0007FF0000000000000000000",
    82: "00000000000007FC000FFF000FFF800FFFC00781C00300E00300C00383C003FFC003FF8003FF800387000303000301000301800701C00F81F00F81F00700F0000000000000000000",
    83: "000000000000007E0001FF8003FF8003870003800003800003800003E00001FC0000FF00001F800003800001C00001C00001C00783C007FF8007FF0003FE00000000000000000000",
    84: "00000000000007FF800FFFC00FFFE00FFFE00E38E0003800003800003800003800003800003800003800003800003800003800007C0000FC0000FC00007800000000000000000000",
    85: "0000000000000F80F80F81F80F80F80700F00700F00700600700600700600300600700600700700700700700F00780F00380E003C1E003FFC001FF8000FF00000000000000000000",
    86: "0000000000000780F00FC1F80FC1F807C0F00380F00380F00380E003C0E003C1E003C1E001E1E001E3C001F7C000FF8000FF80007F00007F00003E00001C00000000000000000000",
    87: "0000000000000700E00F81F00F81F00781E00700E00700E00700E00701C00311C003B9C003FFC003FFC003FFC001FFC001FF8001FF8001FF8000E700004300000000000000000000",
    88: "0000000000000F81E00F81F00F81F003C1C001E38000E78000FF00003E00001C00003C00003E00007E0000E70000C3800183800381C00F81E00F81F00F81F00701F0000000000000",
    89: "0000000000000601E00F81F00F83F00783E003C3E001C7C000FF8000FF00007E00007C00003C00003C00003C00003C00003C00003C00003C00007E00003C00000000000000000000",
    90: "00000000000001FF8003FFC007FFC0079F80030F80000F00001E00003C0000380000700000E00000E00001C00003C0000380F007C3F007FFF007FFF003FFE0000000000000000000",
    91: "000000000000003F00007F0000FF0000FC0000E00000E00000E00000E00000E00000F00000F00000F00000F00000E00000F00000FE0000FF8000FF80007F00000000000000000000",
    92: "00000000000007000007000007800003C00003C00001E00001F00000F800007800007C00003E00001E00000F00000F800007800007C00003C00001C0000080000000000000000000",
    93: "00000000200000FF0000FF80007F80000780000780000780000780000780000780000780000780000780000780000780000780000F80007F8000FF8000FF00000000000000000000",
    94: "000000000000000000001000003C00007E0000FF8001FF0000FF00003C00003C00003C00003C00001C00003C00003C00003C00001C00000000000000000000000000000000000000",
    95: "00000000000000000000000000000000000000000000C00001C00003F38007FFE007FFE003FFC001C00000C000000000000000000000000000000000000000000000000000000000",
    163: "00000000000000F80001FE00030F0003030003000003000001800001C00001F00001F80001F80000700000700001F00003F00007780007FFE007FFE003FFC000CF80000000000000",
}
ASR33_GLYPHS = ASR33_GLYPHS_24
GLYPH_GENERATOR = "TrueType font TeleType ASR 33 UK (David Bonham, 2015), rasterized by data/asr33.py"
GLYPH_NAMES = {32: "Space", 94: "Up arrow", 95: "Back arrow"}
GLYPH_UNICODE = {94: ("\u2191", "UPWARDS ARROW"), 95: ("\u2190", "LEFTWARDS ARROW")}


def glyph_rows(charset_id):
    import unicodedata
    for code in range(32, 96):
        u, uname = GLYPH_UNICODE.get(code, (chr(code), unicodedata.name(chr(code))))
        yield dict(charset_id=charset_id, code=code, bitmap=ASR33_GLYPHS[code], unicode=u, unicode_name=uname,
                   name=GLYPH_NAMES.get(code), source="RECONSTRUCTED", generator=GLYPH_GENERATOR, unicode_evidence="INFERRED" if code in GLYPH_UNICODE else "MANUAL")


def generate():
    out = ["PRAGMA foreign_keys = ON;", "BEGIN;", ""]
    out.append(row("hardware_module", dict(
        id=MODULE, code="TELETYPE_ASR33", name="Teletype Model 33 ASR (keyboard of 1963)", kind="EXTERNAL_DEVICE",
        description="The terminal of the time-sharing systems of the 1960s and of the first microcomputers: keyboard, printer "
                    "with a type cylinder (64 characters, upper case only), paper tape reader and punch.",
        evidence="MANUAL")))
    out.append(row("firmware", dict(
        id=FIRMWARE, machine_id=None, hardware_module_id=MODULE, code="TELETYPE_ASR33_CODES",
        name="Teletype ASR-33 terminal", kind="OTHER",
        notes="The law of the 128 character codes: what the printer, the carriage and the tape do with each code.",
        evidence="MANUAL")))
    for r in character_code_rows():
        out.append(row("character_code", r))
    out.append(row("charset", dict(id=CHARSET_US, hardware_module_id=MODULE, **CHARSET)))
    for gr in glyph_rows(CHARSET_US):
        out.append(row("glyph", dict(gr, evidence="INFERRED")))   # RECONSTRUCTED from a TrueType font = INFERRED (docs/schema/character-model.md)
    out.append(row("charset", dict(id=CHARSET_UK_ID, hardware_module_id=MODULE, base_charset_id=CHARSET_US, **CHARSET_UK)))
    out.append(row("glyph", dict(charset_id=CHARSET_UK_ID, code=36, bitmap=ASR33_GLYPHS[POUND], unicode="\u00a3",
                                 unicode_name="POUND SIGN", name="Pound sign", source="RECONSTRUCTED", generator=GLYPH_GENERATOR,
                                 unicode_evidence="INFERRED", evidence="INFERRED")))
    for code in range(32, 96):
        out.append(row("screen_code", dict(hardware_module_id=MODULE, code=code, glyph_code=code, evidence="INFERRED",
                                          **({"name": "SPACE"} if code == 32 else {}))))
    # The later version of the terminal (user decision 2026-12-24): its own module, firmware, codes and screen codes; its
    # sets inherit the glyphs of the original ones (base_charset_id), so nothing is drawn twice.
    out.append(row("hardware_module", dict(
        id=MODULE_ESC, code="TELETYPE_ASR33_ESC", name="Teletype Model 33 ASR (keyboard of 1974)", kind="EXTERNAL_DEVICE",
        description="The later version of the terminal: same printer, tape reader and punch as TELETYPE_ASR33; the keyboard "
                    "(Teletype 574-121-100TC, issue 4, June 1974) has an [[ESC]] key (code 27) where the original of 1963 has [[ALT "
                    "MODE]] (code 125). The years in which each version was in use, and which computer used which, are not known.",
        evidence="MANUAL")))
    out.append(row("firmware", dict(
        id=FIRMWARE_ESC, machine_id=None, hardware_module_id=MODULE_ESC, code="TELETYPE_ASR33_ESC_CODES",
        name="Teletype ASR-33 terminal (keyboard of 1974)", kind="OTHER",
        notes="The law of the 128 character codes of the later version: as the original, with ESC at code 27.",
        evidence="MANUAL")))
    for r in character_code_rows("ESC"):
        out.append(row("character_code", r))
    out.append(row("charset", dict(id=CHARSET_US_ESC, hardware_module_id=MODULE_ESC, base_charset_id=CHARSET_US,
                                    variant_kind="REVISION", code="ASR33_ESC",
                                    name="Teletype ASR-33, US print head, keyboard of 1974 (reconstruction)", language=None,
                                    country=None, is_default=1, width=GLYPH_SIZE, height=GLYPH_SIZE,
                                    description="The print head does not change: all the glyphs are those of ASR33.")))
    out.append(row("charset", dict(id=CHARSET_UK_ESC, hardware_module_id=MODULE_ESC, base_charset_id=CHARSET_UK_ID,
                                    variant_kind="REVISION", code="ASR33_UK_ESC",
                                    name="Teletype ASR-33, UK print head, keyboard of 1974 (reconstruction)", language=None,
                                    country=None, selection="The type cylinder is changed by hand.", width=GLYPH_SIZE,
                                    height=GLYPH_SIZE, description="The glyphs are those of ASR33_UK.")))
    for code in range(32, 96):
        out.append(row("screen_code", dict(hardware_module_id=MODULE_ESC, code=code, glyph_code=code, evidence="INFERRED",
                                          **({"name": "SPACE"} if code == 32 else {}))))
    out.append("COMMIT;")
    return "\n".join(out) + "\n"


if __name__ == "__main__":
    target = os.path.join(os.path.dirname(os.path.abspath(__file__)), "asr33.sql")
    with open(target, "w", encoding="utf-8") as f:
        f.write(generate())
    print(f"written {target}")
