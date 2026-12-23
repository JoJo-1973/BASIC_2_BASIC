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
}


def load(db, cfg):
    c = sqlite3.connect("file:%s?mode=ro" % db, uri=True)
    c.row_factory = sqlite3.Row
    cs = c.execute("SELECT * FROM charset WHERE code = ?", (cfg["charset_code"],)).fetchone()
    glyphs = {}
    for r in c.execute("""SELECT e.code, e.bitmap, e.inverse_of, e.unicode, e.unicode_name, e.no_unicode, e.unicode_pua, e.pua_name, e.notes,
                                 g.unicode_evidence FROM v_effective_glyph e
                          JOIN glyph g ON g.charset_id = e.source_charset_id AND g.code = e.code WHERE e.charset_id = ? ORDER BY e.code""", (cs["id"],)):
        glyphs[r["code"]] = dict(r)
    screen = {r["code"]: dict(r) for r in c.execute(
        "SELECT code, glyph_code, hw_interpreted, hw_effect FROM screen_code WHERE machine_id = ? AND mode_id IS NULL ORDER BY code", (cfg["machine_id"],))}
    chars = {r["code"]: dict(r) for r in c.execute(
        """SELECT cc.code, cc.kind, cc.screen_code, cc.is_token, cc.name, cc.action FROM character_code cc
           WHERE cc.id IN (SELECT character_code_id FROM v_machine_character_code WHERE machine_id = ?) ORDER BY cc.code""", (cfg["machine_id"],))}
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
    rel = c.execute("SELECT version FROM unicode_release ORDER BY version DESC LIMIT 1").fetchone()
    return dict(charset=dict(cs), glyphs=glyphs, screen=screen, chars=chars, unicode_version=rel["version"] if rel else ut.ucd_version())


def cp_of(g):
    """(code point, name, is_private) of a glyph, or (None, None, False)."""
    if g["unicode"]:
        return ord(g["unicode"]), g["unicode_name"], False
    if g["unicode_pua"]:
        return ord(g["unicode_pua"]), g["pua_name"], True
    return None, None, False


def rows_of(g):
    return list(bytes.fromhex(g["bitmap"]))


def header(title, what, data, slug, code_what, extra=()):
    lines = ["# Name: " + title + " - " + what, "# Unicode version: " + data["unicode_version"], "# Table version: 1.0", "# Table format: Format A",
             "# Date: " + DATE, "#", "# Format: Three tab-separated columns",
             "#     Column #1 is the %s (hex)" % code_what, "#     Column #2 is the Unicode (in hex as 0xXXXX, 0xFXXXX for the private-use code points of the project)",
             "#     Column #3 is the Unicode name (follows a comment sign, '#'); for a private-use code point it is our name (pua-b2b.txt)",
             "# The entries are in code order. A line '# NONE 0xNN reason' is a code with no character of the table;",
             "# when it is followed by a mapping line, that is a private-use code point of the project (U+F0000-U+FFFFD).",
             "#", "# General notes: generated by tools/charsets/build_charset.py from the database of the project (set %s); do not edit." % slug]
    return lines + ["#     " + x for x in extra] + ["#"]


def mapping_line(code, g):
    cp, name, private = cp_of(g)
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
        rows = rows_of(g)
        if cp in font and font[cp] != rows:
            raise SystemExit("U+%04X has two bitmaps in %s (codes 0x%02X and 0x%02X): one drawing per code point" % (cp, slug, seen[cp], code))
        font[cp] = rows
        seen[cp] = code
    prefix = os.path.join(folder, slug)
    n = fontfiles.build_ttf(prefix + ".ttf", cfg["family"], font, width, height, cfg["notice"],
                            "Bitmap font: %s, generated from the database of BASIC 2 BASIC. Render at a whole multiple of %d px. %s" % (cfg["title"], cfg.get("cell", (width, height))[1], cfg["full_notice"]), DATE,
                            cell=cfg.get("cell"), descent=cfg.get("descent", 0))
    fontfiles.build_bdf(prefix + ".bdf", cfg["family"], font, width, height, cfg["notice"], cfg["full_notice"], cell=cfg.get("cell"), descent=cfg.get("descent", 0))
    # --- mappings
    lines = header(cfg["title"], "glyph mapping", data, slug, "code of the glyph in the set")
    for code in sorted(glyphs):
        lines += mapping_line(code, glyphs[code])
    write_text(prefix + ".glyph.txt", lines)
    lines = header(cfg["title"], "screen code mapping", data, slug, "screen code (the code written in the screen memory)",
                   ["A screen code that the video hardware interprets has no glyph and no line (a NONE line says what it does)."])
    for code in sorted(data["screen"]):
        s = data["screen"][code]
        if s["glyph_code"] is None:
            lines.append("# NONE 0x%02X hardware-interpreted: %s" % (code, s["hw_effect"] or "no glyph"))
        else:
            lines += mapping_line(code, glyphs[s["glyph_code"]])
    write_text(prefix + ".screen.txt", lines)
    lines = header(cfg["title"], "character code mapping (%s)" % cfg["char_space"], data, slug, "character code of the space '%s': %s" % (cfg["char_space"], cfg["char_space_note"]),
                   ["Only the printable codes that show a glyph have a line, and the controls that have a Unicode control equivalent: the other controls, keyword tokens and unused codes have none (the site shows no Unicode for them).",
                    "The reverse direction is derived: for a character with several codes the lowest code is the canonical one."])
    skipped = {}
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
    ap.add_argument("slug", choices=sorted(SETS))
    ap.add_argument("--db", default=os.path.join(ROOT, "basic2basic.db"))
    ap.add_argument("--out", default=os.path.join(ROOT, "charsets"))
    ap.add_argument("--date", default=DATE)
    a = ap.parse_args()
    DATE = a.date
    print(build(a.slug, a.db, a.out))
