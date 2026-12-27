"""Documentation sheet (PDF) of a character set: code chart with the glyphs drawn from the bitmaps, list of the glyphs, notes.

Only vector drawing and the base-14 PDF fonts (no embedded font), so the file is small and the same on every run
(reportlab invariant mode: no date or random id inside).
"""
from reportlab.lib.pagesizes import A4, landscape
from reportlab.lib.utils import simpleSplit
from reportlab.pdfgen import canvas

from fontfiles import rows_from_hex

PW, PH = landscape(A4)
M = 28
INK, GREY, TINT, LINE = (0.1, 0.1, 0.1), (0.45, 0.45, 0.45), (1.0, 0.93, 0.75), (0.8, 0.8, 0.8)


def _glyph(c, rows, width, x, y, s, color=INK):
    """Draw a bitmap with the lower left corner at (x, y), s points per pixel."""
    c.setFillColorRGB(*color)
    h = len(rows)
    for r, row in enumerate(rows):
        for col in range(width):
            if row >> (width - 1 - col) & 1:
                c.rect(x + col * s, y + (h - 1 - r) * s, s, s, stroke=0, fill=1)


def _cp(g):
    if g["unicode"]:
        return ord(g["unicode"]), g["unicode_name"], False
    if g["unicode_pua"]:
        return ord(g["unicode_pua"]), g["pua_name"], True
    return None, None, False


def _footer(c, slug, data, date, page):
    c.setFont("Helvetica", 6.5)
    c.setFillColorRGB(*GREY)
    c.drawString(M, 14, "BASIC 2 BASIC - charsets/%s - generated from the database on %s - Unicode %s" % (slug, date, data["unicode_version"]))
    c.drawRightString(PW - M, 14, "page %d" % page)


def _title(c, cfg, data, y):
    cs = data["charset"]
    c.setFillColorRGB(*INK)
    c.setFont("Helvetica-Bold", 17)
    c.drawString(M, y, cfg["title"])
    c.setFont("Helvetica", 8.5)
    n_pua = sum(1 for g in data["glyphs"].values() if _cp(g)[2])
    n_uni = sum(1 for g in data["glyphs"].values() if _cp(g)[0] and not _cp(g)[2])
    c.drawString(M, y - 15, "%s - set %s - %d glyphs of %d x %d pixels: %d with a Unicode character, %d with a private-use code point of the project" % (
        cfg["machine"], cs["code"], len(data["glyphs"]), cs["width"], cs["height"], n_uni, n_pua))


def _chart(c, cfg, data, top):
    g, cs = data["glyphs"], data["charset"]
    w, h = cs["width"], cs["height"]
    highs = sorted({code >> 4 for code in g})
    cw = (PW - 2 * M - 22) / 16
    avail = top - 62
    ch = min(54.0, avail / (len(highs) + 0.5))
    s = min(3.4, (ch - 17) / h, (cw - 8) / w)
    x0, y0 = M + 22, top
    c.setFont("Helvetica-Bold", 7)
    c.setFillColorRGB(*GREY)
    for col in range(16):
        c.drawCentredString(x0 + col * cw + cw / 2, y0 + 3, "%X" % col)
    for i, hi in enumerate(highs):
        ytop = y0 - i * ch
        c.setFont("Helvetica-Bold", 7)
        c.setFillColorRGB(*GREY)
        c.drawRightString(x0 - 5, ytop - ch / 2 - 2, "%X_" % hi)
        for col in range(16):
            code = hi * 16 + col
            x = x0 + col * cw
            if code not in g:
                continue
            cp, name, private = _cp(g[code])
            c.setStrokeColorRGB(*LINE)
            c.setLineWidth(0.4)
            if private:
                c.setFillColorRGB(*TINT)
                c.rect(x, ytop - ch, cw, ch, stroke=1, fill=1)
            else:
                c.rect(x, ytop - ch, cw, ch, stroke=1, fill=0)
            _glyph(c, rows_from_hex(g[code]["bitmap"], w), w, x + (cw - w * s) / 2, ytop - 5 - h * s, s)
            c.setFont("Helvetica", 5.5)
            c.setFillColorRGB(*GREY)
            c.drawString(x + 2, ytop - ch + 3, "%02X" % code)
            if cp is not None:
                c.setFillColorRGB(*INK)
                c.drawRightString(x + cw - 2, ytop - ch + 3, "U+%04X" % cp)
    yb = y0 - len(highs) * ch - 14
    c.setFillColorRGB(*TINT)
    c.rect(M + 22, yb - 2, 9, 7, stroke=1, fill=1)
    c.setFillColorRGB(*INK)
    c.setFont("Helvetica", 7)
    c.drawString(M + 35, yb, "private-use code point of the project (not a Unicode character)")
    c.drawString(M + 22 + 330, yb, "Rows: high digit of the glyph code; columns: low digit. Left digits: code; right: code point.")


def _list(c, cfg, data, slug, date, page):
    g, cs = data["glyphs"], data["charset"]
    w, h = cs["width"], cs["height"]
    s = min(1.2, 18.0 / h)
    rh = max(11.6, h * s + 2)
    cols = [M, M + 36, M + 36 + w * s + 26, M + 36 + w * s + 84, M + 36 + w * s + 84 + 330, M + 36 + w * s + 84 + 405]
    codes = sorted(g)
    i = 0
    while i < len(codes):
        c.showPage()
        page += 1
        y = PH - M - 6
        c.setFillColorRGB(*INK)
        c.setFont("Helvetica-Bold", 10)
        c.drawString(M, y, "%s - glyphs" % cfg["title"])
        y -= 16
        c.setFont("Helvetica-Bold", 7)
        for x, t in zip(cols, ("Code", "Glyph", "Code point", "Name", "Evidence", "Inverse of")):
            c.drawString(x, y, t)
        y -= 6
        c.setStrokeColorRGB(*LINE)
        c.line(M, y, PW - M, y)
        while i < len(codes) and y > M + 18:
            code = codes[i]
            gl = g[code]
            cp, name, private = _cp(gl)
            y -= rh
            if private:
                c.setFillColorRGB(*TINT)
                c.rect(M - 3, y - 3, PW - 2 * M + 6, rh, stroke=0, fill=1)
            _glyph(c, rows_from_hex(gl["bitmap"], w), w, cols[1], y + 3.8 - h * s / 2, s)
            c.setFillColorRGB(*INK)
            c.setFont("Helvetica", 7)
            c.drawString(cols[0], y, "0x%02X" % code)
            c.drawString(cols[2], y, ("U+%04X" % cp) if cp is not None else "-")
            c.drawString(cols[3], y, name or "(no Unicode character, no private-use code point)")
            c.drawString(cols[4], y, gl["unicode_evidence"] or "")
            c.drawString(cols[5], y, ("0x%02X" % gl["inverse_of"]) if gl["inverse_of"] is not None else "")
            i += 1
        _footer(c, slug, data, date, page)
    return page


def _notes(c, cfg, data, slug, date, page):
    c.showPage()
    page += 1
    g = data["glyphs"]
    ch = (cfg.get("cell") or (0, data["charset"]["height"]))[1]
    ev = {}
    for gl in g.values():
        ev[gl["unicode_evidence"] or "none"] = ev.get(gl["unicode_evidence"] or "none", 0) + 1
    paras = [
        ("Files", ("All files of this set are in charsets/%s/ and share the prefix %s: .ttf (outline font, every pixel an exact square), .bdf (bitmap font), .sheet.pdf (this sheet), " % (slug, slug))
                  + (".glyph.txt (glyph code -> character; the screen codes and the character codes of this set are not in the database yet, so they have no file). " if cfg.get("glyph_only") else
                     ".glyph.txt (glyph code -> character), .screen.txt (screen code -> character), .char-%s.txt (character code -> character; %s). " % (cfg["char_space"], cfg["char_space_note"]))
                  + "The mapping files are in the format of the mapping tables of the Unicode Consortium (Format A) with a comment line '# NONE' for a code that has no character."),
        ("Using the fonts", "The em of the TrueType font is the height of the cell: it renders without blur at a whole multiple of %d pixels (%d, %d, %d ...). The BDF font has one pixel per bit "
                            "and the size %d. Both are indexed by Unicode." % (ch, ch, ch * 2, ch * 3, ch)),
        ("Private-use code points", "A glyph whose shape is no Unicode character has a code point of the project in plane 15 (U+F0000-U+FFFFD, registry data/sources/unicode/pua-b2b.txt). "
                                    "They are not Unicode characters and mean nothing outside these fonts."
                                    + (" A name 'B2B INVERSE <name>' is the video-inverse of the character <name>, the same code point in every set that has it (the code point stands for the meaning; "
                                       "each font draws it its own way)." if any((x["pua_name"] or "").startswith("B2B INVERSE ") for x in g.values()) else "")
                                    + " The optional table pua-b2b-approx.txt gives the nearest Unicode character where there is one."),
        ("Evidence", "Unicode code points of the glyphs, by kind of evidence: " + ", ".join("%s %d" % (k, v) for k, v in sorted(ev.items())) +
                     ". MANUAL: a source states it; INFERRED: deduced from the shape. Only the user marks a fact as verified."),
        ("Rights", cfg["notice"] + " " + cfg["full_notice"]),
    ] + [(t, x) for t, x in cfg.get("sheet_notes", [])]
    if not any(x["unicode_pua"] for x in g.values()):    # no private-use code point in this set: nothing to explain
        paras = [p for p in paras if p[0] != "Private-use code points"]
    y = PH - M - 6
    c.setFillColorRGB(*INK)
    c.setFont("Helvetica-Bold", 10)
    c.drawString(M, y, "%s - notes" % cfg["title"])
    y -= 22
    for title, text in paras:
        c.setFont("Helvetica-Bold", 8.5)
        c.drawString(M, y, title)
        y -= 12
        c.setFont("Helvetica", 8)
        for line in simpleSplit(text, "Helvetica", 8, PW - 2 * M):
            c.drawString(M, y, line)
            y -= 10.5
        y -= 7
    _footer(c, slug, data, date, page)


def build(path, slug, cfg, data, date):
    c = canvas.Canvas(path, pagesize=landscape(A4), invariant=1, pageCompression=1)
    c.setTitle("%s (%s)" % (cfg["title"], slug))
    c.setAuthor("BASIC 2 BASIC")
    c.setSubject("Documentation sheet of the character set %s" % slug)
    _title(c, cfg, data, PH - M - 6)
    _chart(c, cfg, data, PH - M - 52)
    _footer(c, slug, data, date, 1)
    page = _list(c, cfg, data, slug, date, 1)
    _notes(c, cfg, data, slug, date, page)
    c.save()
