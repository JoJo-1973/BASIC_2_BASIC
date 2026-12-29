"""Fonts, mapping files and documentation sheet of a character set, generated from the database.

    python tools/charsets/build_charset.py zx80-rom [--db basic2basic.db] [--out charsets] [--date 2026-12-23]

Writes charsets/<slug>/<slug>.ttf, .bdf, .sheet.pdf, .glyph.txt, .screen.txt and .char-<space>.txt (see docs/schema/unicode-charsets.md).
Read-only on the database. Everything comes from the database (the glyph bitmaps, the Unicode and private-use code points, the screen
and character codes), nothing from a table file, so what the site shows and what the files say cannot differ.
"""
import argparse
import os
import sqlite3
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import fontfiles  # noqa: E402
import sheet  # noqa: E402

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")
sys.path.insert(0, os.path.join(ROOT, "tools", "unicode"))
import unicode_tables as ut  # noqa: E402

DATE = "2026-12-23"
NOTICE = "BASIC 2 BASIC, derived from the ROM of the %s; rights not assessed."
# Third-party notice of docs/rules/rights-and-licence.md (user decision 2026-12-23), in every font file and sheet.
FULL_NOTICE = ("Glyph shapes and other material derived from the ROM, manuals or products of the %s are the property of their respective rights holders. "
               "They are reproduced here for non-commercial documentation and preservation only, without any claim of ownership. "
               "No licence is granted on them by this project. Rights holders who object can contact the maintainer, and the material will be removed promptly.")

ASR_NOTICE = 'BASIC 2 BASIC, reconstruction of the print of the Teletype ASR-33, from the TrueType font "TeleType ASR 33 UK" (c) 2015 David Bonham; rights not assessed.'
ASR_FULL = ('The glyph shapes are rasterized and cleaned from the TrueType font "TeleType ASR 33 UK" (c) 2015 David Bonham (drawn from photographs of Teletype listings); the Teletype ASR-33 and its type cylinder belong to their respective rights holders. They are reproduced here for non-commercial documentation and preservation only, without any claim of ownership. No licence is granted on them by this project. Rights holders who object can contact the maintainer, and the material will be removed promptly.')
ASR_NOTES = [("What is in the set", "64 characters, codes 0x20-0x5F of ASCII-1963, upper case only (0x5E is the up arrow and 0x5F the back arrow, which later ASCII turned into the circumflex and the underscore). "
                                    "The terminal printed with a type cylinder, so it has no bitmaps of its own: the glyphs are a reconstruction. Each shape was rasterized from the TrueType font above at a high "
                                    "resolution, smoothed to lose the ragged edge of a worn printout and reduced to a 24 x 24 cell; the shapes of ! and X, the up arrow and the pound sign were then touched up by hand "
                                    "(the up arrow lost two stray dots, the pound sign has the eyelet of the font drawn back in). In the UK variant the pound sign takes the place of the dollar sign (code 0x24). "
                                    "The codes 0x00-0x1F and 0x7F have no glyph: the terminal can send every one of them (CTRL, the tape) and what a machine does with them is its own choice, so the character-code file maps all of them to the control of the same number.")]

COMX_NOTES = [("What is in the set", "128 glyphs of the character generator of the CDP1869 video chip, drawn in 6 x 9 dots (the ROM stores each row in the low six bits of a byte; the two high bits are not pixels and are dropped). "
                                     "Capital letters, digits and punctuation are 5 x 7 dots with a blank column and two blank rows; the rows under the baseline (the last two) are used by the descending marks and by "
                                     "the graphic symbols, so the baseline of the fonts is above the last two rows. The screen codes 128-255 show the glyph of the code 0-127 (the machine has no inverse glyphs in 40 columns). "
                                     "The codes 0x1B-0x1F are blank and have no character; some graphic symbols have private-use code points. The three ROM revisions have three sets: V1.01-V1.03 differ from V1.00 "
                                     "by the stray pixel in the exclamation mark, V1.04 by the order of the rows of the number sign and by the position of the ampersand. "
                                     "The character-code file lists the codes of the core BASIC (the 80-column board layer treats a few codes as controls). Of the control codes only 10 and 130 (line feed), 13 and 132 (carriage return), 128 (vertical tab) and 134 (delete) map to the C0 controls of the same function; the cursor codes and 133 (clear to end of screen) have no equivalent and no line.")]

# One entry per set. char_spaces: the spaces of character codes with a mapping file (name -> description).
SETS = {
    "zx80-rom": dict(charset_code="ZX80_ROM", machine_id=1, machine="Sinclair ZX80", title="Sinclair ZX80 ROM character set",
                     family="B2B ZX80 ROM", char_space="zx80",
                     char_space_note="the codes of the ZX80 (CHR$ and the program text), 0-255",
                     controls={118: 0x000D},   # NEWLINE ends a line: CARRIAGE RETURN (user decision 2026-12-23)
                     notice=NOTICE % "Sinclair ZX80", full_notice=FULL_NOTICE % "Sinclair ZX80",
                     sheet_notes=[("What is in the set", "The ROM draws 64 characters (codes 0x00-0x3F) and their video-inverse copies (codes 0x80-0xBF); the other codes have no glyph. "
                                                          "The ROM shows an unused character code as '?' and a keyword token as its keyword, so neither has a glyph here. Code 0x76 (NEWLINE) ends a line "
                                                          "and is interpreted by the video hardware. The inverse of a blank is a full block; the inverse of the quadrants and of the shades are other "
                                                          "block characters of Unicode, every other inverse glyph has a private-use code point.")]),
    "casio-lcd": dict(charset_code="FX700P_LCD", same_charsets=["FX700P_LCD_PB100", "FX700P_LCD_TRS80_PC4"], machine_id=2, same_machines=[100002, 100003],
                      machine="Casio FX-700P, Casio PB-100, Tandy Radio Shack TRS-80 PC-4", title="Casio LCD character set (FX-700P, PB-100, TRS-80 PC-4)",
                      family="B2B Casio LCD", char_space="casio", cell=(6, 8), descent=1,
                      char_space_note="the internal character codes of the FX-700P, PB-100 and PC-4 (not ASCII), 0-255",
                      notice=NOTICE % "Casio FX-700P, Casio PB-100 and Tandy Radio Shack TRS-80 PC-4",
                      full_notice=FULL_NOTICE % "Casio FX-700P, Casio PB-100 and Tandy Radio Shack TRS-80 PC-4",
                      sheet_notes=[("What is in the set", "128 glyphs of 5 x 7 dots in the order of the internal character code of the machines (not ASCII). The FX-700P, the PB-100 and the "
                                                           "TRS-80 PC-4 have the same glyphs, the same screen codes and the same character codes (checked in the database), so they share this set. "
                                                           "Code 0x1E, the exponent sign of a negative exponent (a small capital E with a minus), has a private-use code point. Codes 0x3A-0x3F, 0x5A, 0x5B and 0x7A-0x7F "
                                                           "are blank and have no character (0x7A: another converter, bas2fx70, maps the backslash there; not confirmed). "
                                                           "The character cell of the fonts is 6 x 8: the bitmap of 5 x 7 plus one empty column on the right and one empty row under the baseline.")]),
    "apple1": dict(charset_code="APPLE1_DISPLAY", machine_id=300001,
                   machine="Apple-1", title="Apple-1 display character set (Signetics 2513)", family="B2B Apple1", char_space="apple1",
                   char_space_note="the 8-bit codes that the display of the Apple-1 receives (bit 7 is ignored), 0-255",
                   controls={**{c: c for c in range(0x20)}, **{c: c - 0x80 for c in range(0x80, 0xA0)}, 0xDF: 0x005F},   # the keyboard always sends bit 7 set (hardware): by meaning 0x80-0x9F are the controls 0x00-0x1F, which the display can receive too; 0xDF is the underscore (the monitor treats it as backspace, the mapping follows the glyph) (user decisions 2026-12-23)
                   notice=NOTICE % "Apple-1 (Signetics 2513 CM2140 character generator)",
                   full_notice=FULL_NOTICE % "Apple-1 (Signetics 2513 CM2140 datasheet)",
                   sheet_notes=[("What is in the set", "64 glyphs of the Signetics 2513 CM2140 character generator: codes 0x20-0x5F of ASCII, upper case only, 5 x 7 dots in a cell of 7 x 8 "
                                                       "(the top row and the two outer columns are empty). The Replica 1 has its own set (its video firmware has other bitmaps for 8 glyphs). The display ignores bit 7, and the lower-case codes 0x60-0x7E show the glyph of the upper-case code 0x40-0x5E, "
                                                       "so the character-code file has several codes for one character (the lowest is canonical). "
                                                       "The keyboard always sends bit 7 set, a consequence of the hardware, so by meaning the codes 0x80-0x9F (CTRL and a key) are the controls 0x00-0x1F: they map to U+0000-U+001F (0x84 is CTRL-D, 0x8D new line, 0x9B ESC), and so do the codes 0x00-0x1F themselves (software can write them to the display). The code 0xDF is the underscore key: the display shows an underscore, and the monitor and BASIC use it as backspace; the mapping follows the glyph (U+005F), what a program does with the code is in the data of the character code. "
                                                       "The chip also exists as CM4800 with katakana: not entered.")]),
    "comx35-40col-v1.00": dict(charset_code="COMX35_40COL_V100", machine_id=500001, layer_id=500001, machine="COMX-35 (40 columns)", title="COMX-35 40-column character set, ROM V1.00",
                       family="B2B COMX35 40 V1.00", char_space="comx35", crop=(2, 6), cell=(6, 9), below=2, controls={10: 0x0A, 13: 0x0D, 128: 0x0B, 130: 0x0A, 132: 0x0D, 134: 0x7F},
                       char_space_note="the codes of the COMX-35 (CHR$ and the program text) in the core BASIC, 0-255",
                       notice=NOTICE % "COMX-35 (character set of the ROM V1.00)", full_notice=FULL_NOTICE % "COMX-35 (ROM V1.00)", sheet_notes=COMX_NOTES),
    "comx35-40col-v1.01-v1.03": dict(charset_code="COMX35_40COL_V101_V103", machine_id=500001, layer_id=500001, machine="COMX-35 (40 columns)", title="COMX-35 40-column character set, ROM V1.01-V1.03",
                       family="B2B COMX35 40 V1.01-V1.03", char_space="comx35", crop=(2, 6), cell=(6, 9), below=2, controls={10: 0x0A, 13: 0x0D, 128: 0x0B, 130: 0x0A, 132: 0x0D, 134: 0x7F},
                       char_space_note="the codes of the COMX-35 (CHR$ and the program text) in the core BASIC, 0-255",
                       notice=NOTICE % "COMX-35 (character set of the ROM V1.01-V1.03)", full_notice=FULL_NOTICE % "COMX-35 (ROM V1.01-V1.03)", sheet_notes=COMX_NOTES),
    "comx35-40col-v1.04": dict(charset_code="COMX35_40COL_V104", machine_id=500001, layer_id=500001, machine="COMX-35 (40 columns)", title="COMX-35 40-column character set, ROM V1.04",
                       family="B2B COMX35 40 V1.04", char_space="comx35", crop=(2, 6), cell=(6, 9), below=2, controls={10: 0x0A, 13: 0x0D, 128: 0x0B, 130: 0x0A, 132: 0x0D, 134: 0x7F},
                       char_space_note="the codes of the COMX-35 (CHR$ and the program text) in the core BASIC, 0-255",
                       notice=NOTICE % "COMX-35 (character set of the ROM V1.04)", full_notice=FULL_NOTICE % "COMX-35 (ROM V1.04)", sheet_notes=COMX_NOTES),
    "asr33-us": dict(charset_code="ASR33", module_id=290001, firmware_id=290001, machine="Teletype ASR-33 terminal (US print head)",
                     title="Teletype ASR-33 character set (US print head)", family="B2B ASR33 US", char_space="ascii1963",
                     char_space_note="the codes of ASCII-1963 as the ASR-33 receives them, 0-127",
                     controls={c: c for c in list(range(32)) + [127]},   # the keyboard (CTRL), the tape and the host can send every control code: the C0 control of the same number (user decision 2026-12-23)
                     notice=ASR_NOTICE, full_notice=ASR_FULL, sheet_notes=ASR_NOTES),
    "asr33-uk": dict(charset_code="ASR33_UK", module_id=290001, firmware_id=290001, machine="Teletype ASR-33 terminal (UK print head)",
                     title="Teletype ASR-33 character set (UK print head)", family="B2B ASR33 UK", char_space="ascii1963",
                     char_space_note="the codes of ASCII-1963 as the ASR-33 receives them, 0-127",
                     controls={c: c for c in list(range(32)) + [127]},
                     notice=ASR_NOTICE, full_notice=ASR_FULL, sheet_notes=ASR_NOTES),
}

# The Replica 1 (Briel Computers): its own glyphs from the video firmware r1_video_rev_c.asm (bitmap evidence MANUAL, user decision 2026-12-28); screen codes and character codes are those of the Apple-1 in the database (unchecked on a Replica 1).
SETS["replica1"] = dict(SETS["apple1"], charset_code="APPLE1_DISPLAY_REPLICA1", machine_id=300002, machine="Replica 1", title="Replica 1 display character set (video firmware)",
                        family="B2B Replica1", char_space="replica1", controls={0x0D: 0x000D, 0x8D: 0x000D, 0xDF: 0x005F},   # firmware: only $01 (clear screen), $02 (home) and $0D (new line) act, the other codes below $20 are ignored: only the new line has a Unicode equivalent of certain meaning (as for the COMX-35)
                        char_space_note="the 8-bit codes that the display of the Replica 1 receives (bit 7 is ignored), 0-255",
                        notice=NOTICE % "Replica 1 (Briel Computers, video firmware Rev C)", full_notice=FULL_NOTICE % "Replica 1 (video firmware Rev C of Briel Computers)",
                        sheet_notes=[("What is in the set", "64 glyphs of the video firmware of the Replica 1 (ATmega8, Rev C of Briel Computers; the listing is GPL v2 with the added condition that commercial use is prohibited): "
                                                            "codes 0x20-0x5F of ASCII, upper case only, 5 x 7 dots in a cell of 6 x 8 (the left column is empty, the underscore is on the eighth row). "
                                                            "Eight glyphs differ from the Apple-1 (Signetics 2513): : @ G J R W Y _. The data tables of the firmware also hold shapes for 0x60 (a grave accent), 0x6D (a single dot), 0x7B-0x7E (parts of { | } ~), blank glyphs for the other codes 0x61-0x7A, and a full block for each of 0x80-0xFF: not entered (whether the video program ever displays them is not checked). "
                                                            "The screen codes and the character codes are those of the Apple-1 as in the database; they were not checked on a Replica 1. "
                                                            "The display ignores bit 7 (the keyboard always sends it set; the codes 0x80-0xFF show the glyph of the code without bit 7). Of the codes below 0x20 the video firmware acts on three only: 0x01 clears the screen, 0x02 puts the cursor at the top left, 0x0D is the new line; the others are ignored. Only the new line (0x0D and 0x8D, U+000D) has a Unicode control of certain meaning, so no line is written for the other codes. The code 0xDF is the underscore key (U+005F). "
                                                            "The bitmaps are MANUAL: they are the data tables of the firmware listing.")])

NTSC_MAP_NOTES = ["NTSC: the PAL machine displays the 9 rows of each glyph, the NTSC machine only the first 8 (a limit of the video hardware, TESTED on the Emma 02).",
                  "The code points are those of the PAL glyphs, so that the mappings of the two standards are equal (user decision 2026-12-25). Where the ninth row had pixels the NTSC shape",
                  "is cut and the name no longer describes it exactly (a line marked '[NTSC: the shape is cut]'); 0x08 (U+23BD, scan line 9) has no pixel left and is blank on NTSC."]

# The COMX-35 40 columns: the database holds the full PAL glyph of 9 rows; the NTSC machine displays the first 8 rows only (charset_display).
for _slug in [k for k in SETS if k.startswith("comx35-40col-v")]:
    _pal = SETS.pop(_slug)
    SETS[_slug + "-pal"] = dict(_pal, title=_pal["title"] + ", PAL", machine="COMX-35 PAL (40 columns)", family=_pal["family"] + " PAL")
    SETS[_slug + "-ntsc"] = dict(_pal, title=_pal["title"] + ", NTSC", machine="COMX-35 NTSC (40 columns)", family=_pal["family"] + " NTSC", map_notes=NTSC_MAP_NOTES, rows=8, cell=(6, 8), below=1,
                                 sheet_notes=[("What is in the set", COMX_NOTES[0][1].replace("drawn in 6 x 9 dots", "drawn in 6 x 9 dots, of which the NTSC machine displays the first 8 rows (6 x 8 here)").replace(
                                     "the last two) are used", "the last two; the NTSC machine shows only the first) are used"))] + [("NTSC", "The ninth row of the PAL glyph is not displayed on the NTSC machine (PEEK (@41CA) gives 8; TESTED on the Emma 02). "
                                     "The glyphs that use the ninth row (the block and corner graphics) are cut; the code points are those of the PAL glyphs, whose names (for instance a ninth of a block) describe the PAL shape.")])


COMX80_NOTES = [("What is in the set", "256 glyphs of 8 x 8 pixels of the ROM of the 80-column board (80column.1.0.bin, $0800-$0FFF), monochrome. The board stores the printed code in its RAM and the code is the "
                                       "glyph code: the glyph of the code n + 128 is the glyph of the code n in video-inverse (TESTED on the Emma 02, block B26-screen: bit 7 of the stored code is the inverse). "
                                       "The inverse glyphs of this table are therefore glyphs of the set, reached by a code, and carry the private-use code point 'B2B INVERSE <name>' of the character they invert, "
                                       "the same in every set. The codes 128-134 are output control codes of the board when printed (cursor, delete), but the table has their glyphs. "
                                       "The screen code is the glyph code (the board RAM holds the printed code). Of the control codes of the board only 10 (line feed), 13 (carriage return) and 134 (delete) map to a Unicode control; the others (inverse and case toggles, clear screen, cursor movement, back to 40 columns, self test) have no equivalent and no line. "
                                       "The versions 1.0 and 1.1 of the board ROM differ in a few glyphs.")]
for _v, _code, _t in (("v1.0", "COMX35_80COL_V10", "v1.0"), ("v1.1", "COMX35_80COL_V11", "v1.1")):
    SETS["comx35-80col-" + _v] = dict(charset_code=_code, machine_id=500001, machine="COMX-35 with the 80-column board", title="COMX-35 80-column board character set, %s" % _t,
                                      family="B2B COMX35 80 " + _v.upper(), char_space="comx35", char_space_note="the codes of the COMX-35 with the 80-column board on (printed codes), 0-255", layer_id=560001, screen_mode_id=567500, controls={10: 0x0A, 13: 0x0D, 134: 0x7F},
                                      notice=NOTICE % "COMX-35 (80-column board)", full_notice=FULL_NOTICE % "COMX-35 (80-column board)", sheet_notes=COMX80_NOTES)


def load(db, cfg):
    c = sqlite3.connect("file:%s?mode=ro" % db, uri=True)
    c.row_factory = sqlite3.Row
    cs = c.execute("SELECT * FROM charset WHERE code = ?", (cfg["charset_code"],)).fetchone()
    glyphs = {}
    for r in c.execute("""SELECT e.code, e.bitmap, e.inverse_of, e.unicode, e.unicode_name, e.no_unicode, e.unicode_pua, e.pua_name, e.notes,
                                 g.unicode_evidence FROM v_effective_glyph e
                          JOIN glyph g ON g.charset_id = e.source_charset_id AND g.code = e.code WHERE e.charset_id = ? ORDER BY e.code""", (cs["id"],)):
        glyphs[r["code"]] = dict(r)
    if "module_id" in cfg:    # a set of a hardware module (a terminal), not of a machine: its screen codes and the character codes of its firmware
        screen = {r["code"]: dict(r) for r in c.execute(
            "SELECT code, glyph_code, hw_interpreted, hw_effect FROM screen_code WHERE hardware_module_id = ? AND mode_id IS NULL ORDER BY code", (cfg["module_id"],))}
        chars = {r["code"]: dict(r) for r in c.execute(
            "SELECT code, kind, screen_code, is_token, name, action FROM character_code WHERE firmware_id = ? ORDER BY code", (cfg["firmware_id"],))}
    else:
        screen = {r["code"]: dict(r) for r in c.execute(
            "SELECT code, glyph_code, hw_interpreted, hw_effect FROM screen_code WHERE machine_id = ? AND %s ORDER BY code" % (
                "mode_id = %d" % cfg["screen_mode_id"] if "screen_mode_id" in cfg else "mode_id IS NULL"), (cfg["machine_id"],))}
        chars = {r["code"]: dict(r) for r in c.execute(
            """SELECT cc.code, cc.kind, cc.screen_code, cc.is_token, cc.name, cc.action FROM character_code cc
               WHERE cc.id IN (SELECT character_code_id FROM v_machine_character_code WHERE machine_id = ?%s) ORDER BY cc.code""" % (
                " AND layer_id = %d" % cfg["layer_id"] if "layer_id" in cfg else ""), (cfg["machine_id"],))}
    for other in cfg.get("same_charsets", []):
        o = c.execute("SELECT id FROM charset WHERE code = ?", (other,)).fetchone()
        og = {r["code"]: (r["bitmap"], r["unicode"], r["unicode_pua"]) for r in c.execute("SELECT code, bitmap, unicode, unicode_pua FROM v_effective_glyph WHERE charset_id = ?", (o["id"],))}
        if og != {k: (v["bitmap"], v["unicode"], v["unicode_pua"]) for k, v in glyphs.items()}:
            raise SystemExit("the set %s is not the same as %s: they cannot share one folder" % (other, cfg["charset_code"]))
    for m in cfg.get("same_machines", []):
        s2 = {r["code"]: (r["glyph_code"], r["hw_interpreted"]) for r in c.execute("SELECT * FROM screen_code WHERE machine_id = ? AND mode_id IS NULL", (m,))}
        c2 = {r["code"]: (r["kind"], r["screen_code"], r["is_token"]) for r in c.execute(
            "SELECT cc.* FROM character_code cc WHERE cc.id IN (SELECT character_code_id FROM v_machine_character_code WHERE machine_id = ?)", (m,))}
        if s2 != {k: (v["glyph_code"], v["hw_interpreted"]) for k, v in screen.items()} or c2 != {k: (v["kind"], v["screen_code"], v["is_token"]) for k, v in chars.items()}:
            raise SystemExit("machine %s has other screen or character codes than machine %s: they cannot share one set of files" % (m, cfg["machine_id"]))
    if "crop" in cfg:    # the pixels are some of the bits of the row (COMX: the low six bits of a byte): keep only those, left-aligned
        skip, count = cfg["crop"]
        full = cs["width"]
        bpr = (count + 7) // 8
        for g in glyphs.values():
            g["bitmap"] = "".join("%0*X" % (2 * bpr, ((r >> (full - skip - count)) & ((1 << count) - 1)) << (bpr * 8 - count)) for r in fontfiles.rows_from_hex(g["bitmap"], full))
        cs = dict(cs, width=count)
    if "rows" in cfg:    # only the first rows of the bitmap are displayed (COMX NTSC: 8 of the 9 rows)
        n, bpr = cfg["rows"], (cs["width"] + 7) // 8
        for g in glyphs.values():
            g["cut"] = any(int(g["bitmap"][i:i + 2], 16) for i in range(2 * bpr * n, len(g["bitmap"]), 2))    # a row that is not displayed had pixels
            g["bitmap"] = g["bitmap"][:2 * bpr * n]
        cs = dict(cs, height=n)
    rel = c.execute("SELECT version FROM unicode_release ORDER BY version DESC LIMIT 1").fetchone()
    return dict(charset=dict(cs), glyphs=glyphs, screen=screen, chars=chars, unicode_version=rel["version"] if rel else ut.ucd_version())


def cp_of(g):
    """(code point, name, is_private) of a glyph, or (None, None, False)."""
    if g["unicode"]:
        return ord(g["unicode"]), g["unicode_name"], False
    if g["unicode_pua"]:
        return ord(g["unicode_pua"]), g["pua_name"], True
    return None, None, False


def rows_of(g, width):
    return fontfiles.rows_from_hex(g["bitmap"], width)


def header(title, what, data, slug, code_what, extra=(), notes=()):
    lines = ["# Name: " + title + " - " + what, "# Unicode version: " + data["unicode_version"], "# Table version: 1.0", "# Table format: Format A",
             "# Date: " + DATE, "#", "# Format: Three tab-separated columns",
             "#     Column #1 is the %s (hex)" % code_what, "#     Column #2 is the Unicode (in hex as 0xXXXX, 0xFXXXX for the private-use code points of the project)",
             "#     Column #3 is the Unicode name (follows a comment sign, '#'); for a private-use code point it is our name (pua-b2b.txt)",
             "# The entries are in code order. A line '# NONE 0xNN reason' is a code with no character of the table;",
             "# when it is followed by a mapping line, that is a private-use code point of the project (U+F0000-U+FFFFD).",
             "#", "# General notes: generated by tools/charsets/build_charset.py from the database of the project (set %s); do not edit." % slug]
    return lines + ["#     " + x for x in extra] + ["#     " + x for x in notes] + ["#"]


def mapping_line(code, g):
    cp, name, private = cp_of(g)
    if g.get("cut") and cp is not None:
        name += " [NTSC: the shape is cut, see the notes]"
    if cp is None:
        return ["# NONE 0x%02X no Unicode character and no private-use code point" % code]
    if private:
        return ["# NONE 0x%02X no Unicode character has this shape: private-use code point of the project" % code, "0x%02X\t0x%04X\t# %s" % (code, cp, name)]
    return ["0x%02X\t0x%04X\t# %s" % (code, cp, name)]


def write_text(path, lines):
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(lines) + "\n")


def build(slug, db, out):
    cfg = SETS[slug]
    data = load(db, cfg)
    cs, glyphs = data["charset"], data["glyphs"]
    width, height = cs["width"], cs["height"]
    folder = os.path.join(out, slug)
    os.makedirs(folder, exist_ok=True)
    # --- fonts: one bitmap per code point
    font, seen = {}, {}
    for code, g in glyphs.items():
        cp, name, private = cp_of(g)
        if cp is None:
            continue
        rows = rows_of(g, width)
        if cp in font and font[cp] != rows:
            raise SystemExit("U+%04X has two bitmaps in %s (codes 0x%02X and 0x%02X): one drawing per code point" % (cp, slug, seen[cp], code))
        font[cp] = rows
        seen[cp] = code
    prefix = os.path.join(folder, slug)
    n = fontfiles.build_ttf(prefix + ".ttf", cfg["family"], font, width, height, cfg["notice"],
                            "Bitmap font: %s, generated from the database of BASIC 2 BASIC. Render at a whole multiple of %d px. %s" % (cfg["title"], cfg.get("cell", (width, height))[1], cfg["full_notice"]), DATE,
                            cell=cfg.get("cell"), descent=cfg.get("descent", 0), below=cfg.get("below", 0))
    fontfiles.build_bdf(prefix + ".bdf", cfg["family"], font, width, height, cfg["notice"], cfg["full_notice"], cell=cfg.get("cell"), descent=cfg.get("descent", 0), below=cfg.get("below", 0))
    # --- mappings
    notes = cfg.get("map_notes", ())
    lines = header(cfg["title"], "glyph mapping", data, slug, "code of the glyph in the set", notes=notes)
    for code in sorted(glyphs):
        lines += mapping_line(code, glyphs[code])
    write_text(prefix + ".glyph.txt", lines)
    skipped = {}
    if not cfg.get("glyph_only"):
        lines = header(cfg["title"], "screen code mapping", data, slug, "screen code (the code written in the screen memory)",
                       ["A screen code that the video hardware interprets has no glyph and no line (a NONE line says what it does)."], notes=notes)
        for code in sorted(data["screen"]):
            s = data["screen"][code]
            if s["glyph_code"] is None:
                lines.append("# NONE 0x%02X hardware-interpreted: %s" % (code, s["hw_effect"] or "no glyph"))
            else:
                lines += mapping_line(code, glyphs[s["glyph_code"]])
        write_text(prefix + ".screen.txt", lines)
        lines = header(cfg["title"], "character code mapping (%s)" % cfg["char_space"], data, slug, "character code of the space '%s': %s" % (cfg["char_space"], cfg["char_space_note"]),
                       ["Only the printable codes that show a glyph have a line, and the controls that have a Unicode control equivalent: the other controls, keyword tokens and unused codes have none (the site shows no Unicode for them).",
                        "The reverse direction is derived: for a character with several codes the lowest code is the canonical one."], notes=notes)
        for code in sorted(data["chars"]):
            ch = data["chars"][code]
            if code in cfg.get("controls", {}):
                cp = cfg["controls"][code]
                lines.append("0x%02X\t0x%04X\t# %s" % (code, cp, ut.name(cp)))
                continue
            if ch["kind"] != "PRINTABLE" or ch["is_token"] or ch["screen_code"] is None:
                skipped[ch["kind"] + (" token" if ch["is_token"] else "")] = skipped.get(ch["kind"] + (" token" if ch["is_token"] else ""), 0) + 1
                continue
            s = data["screen"][ch["screen_code"]]
            lines += mapping_line(code, glyphs[s["glyph_code"]])
        write_text(prefix + ".char-%s.txt" % cfg["char_space"], lines)
    # --- sheet
    sheet.build(prefix + ".sheet.pdf", slug, cfg, data, DATE)
    return dict(font_glyphs=n, glyphs=len(glyphs), skipped=skipped, folder=folder)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("slug", nargs="?", choices=sorted(SETS), help="the set to build (see SETS)")
    ap.add_argument("--all", action="store_true", help="build every set")
    ap.add_argument("--db", default=os.path.join(ROOT, "basic2basic.db"))
    ap.add_argument("--out", default=os.path.join(ROOT, "charsets"))
    ap.add_argument("--date", default=DATE)
    a = ap.parse_args()
    DATE = a.date
    if a.all == bool(a.slug):
        ap.error("give a slug or --all")
    for name in sorted(SETS) if a.all else [a.slug]:
        result = build(name, a.db, a.out)
        print(name if a.all else "%s %s" % (name, result))
