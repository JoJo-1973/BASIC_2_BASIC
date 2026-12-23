"""TTF and BDF files of a bitmap character set (builder of the charsets/ folder, owner: chat "Unicode").

A glyph is a list of rows, each an integer of `width` bits, leftmost pixel in the most significant bit (rows_from_hex reads the database's glyph.bitmap, one or more bytes per row).
The TrueType font draws every pixel as a square of PIXEL font units, so the outline is exact; the em is the height of the cell
(units per em = PIXEL * height), the baseline is the bottom of the cell. A font renders without blur at any whole multiple of
the cell height in pixels (8, 16, 24 for an 8x8 set). Everything is deterministic: no timestamp of the day goes into a file.
"""
import datetime

from fontTools.fontBuilder import FontBuilder
from fontTools.pens.ttGlyphPen import TTGlyphPen

PIXEL = 100


def rows_from_hex(bitmap, width):
    """Rows of a glyph.bitmap (hex): ceil(width / 8) bytes per row, the pixels left-aligned in the bytes. Returns one integer of `width` bits per row."""
    data = bytes.fromhex(bitmap)
    bpr = (width + 7) // 8
    return [int.from_bytes(data[i:i + bpr], "big") >> (bpr * 8 - width) for i in range(0, len(data), bpr)]


def _pixels(rows, width):
    return {(r, c) for r, row in enumerate(rows) for c in range(width) if row >> (width - 1 - c) & 1}


def contours(rows, width, height):
    """Outline of the lit pixels as closed polygons in font units (outer contours clockwise, holes counter-clockwise,
    as TrueType wants). Two pixels that touch only at a corner stay two separate polygons."""
    edges = set()
    for r, c in _pixels(rows, width):
        x0, x1 = c * PIXEL, (c + 1) * PIXEL
        y1 = (height - r) * PIXEL
        y0 = y1 - PIXEL
        for a, b in (((x0, y0), (x0, y1)), ((x0, y1), (x1, y1)), ((x1, y1), (x1, y0)), ((x1, y0), (x0, y0))):
            if (b, a) in edges:
                edges.remove((b, a))
            else:
                edges.add((a, b))
    out = {}
    for a, b in edges:
        out.setdefault(a, []).append(b)
    polygons = []
    while out:
        start = min(out)
        pts, cur, prev = [start], start, None
        while True:
            cands = out[cur]
            if len(cands) > 1:
                dx, dy = cur[0] - prev[0], cur[1] - prev[1]
                nxt = min(cands, key=lambda q: dx * (q[1] - cur[1]) - dy * (q[0] - cur[0]))   # sharpest right turn
            else:
                nxt = cands[0]
            cands.remove(nxt)
            if not cands:
                del out[cur]
            prev, cur = cur, nxt
            if cur == start and start not in out:
                break
            pts.append(cur)
        # drop the points in the middle of a straight run
        n = len(pts)
        keep = [pts[i] for i in range(n)
                if (pts[i][0] - pts[i - 1][0]) * (pts[(i + 1) % n][1] - pts[i][1]) != (pts[i][1] - pts[i - 1][1]) * (pts[(i + 1) % n][0] - pts[i][0])]
        polygons.append(keep)
    return polygons


def glyph_name(cp):
    return "uni%04X" % cp if cp <= 0xFFFF else "u%05X" % cp


def build_ttf(path, family, glyphs, width, height, copyright_text, description, date, cell=None, descent=0, below=0):
    """glyphs: {code point: rows}. cell = (width, height) of the character cell when it is larger than the bitmap (a gap on the right
    and `descent` rows under the baseline, the baseline being the bottom of the bitmap); below = the number of bottom rows of the bitmap that hang under the baseline
    (descenders: the baseline is then `below` rows above the bottom of the bitmap). Returns the number of glyphs written."""
    cell_w, cell_h = cell or (width, height)
    em = PIXEL * cell_h
    dt = descent + below      # rows under the baseline in the cell
    order = [".notdef"] + [glyph_name(cp) for cp in sorted(glyphs)]
    fb = FontBuilder(em, isTTF=True)
    fb.font.recalcTimestamp = False
    fb.setupGlyphOrder(order)
    fb.setupCharacterMap({cp: glyph_name(cp) for cp in glyphs})
    drawn, lsb = {}, {}
    boxes = {".notdef": [[(0, -dt * PIXEL), (0, em - dt * PIXEL), (cell_w * PIXEL, em - dt * PIXEL), (cell_w * PIXEL, -dt * PIXEL)],
                         [(PIXEL, PIXEL - dt * PIXEL), (cell_w * PIXEL - PIXEL, PIXEL - dt * PIXEL), (cell_w * PIXEL - PIXEL, em - PIXEL - dt * PIXEL), (PIXEL, em - PIXEL - dt * PIXEL)]]}
    for name in order:
        pen = TTGlyphPen(None)
        polys = boxes[name] if name == ".notdef" else contours(glyphs[int(name[3:], 16) if name.startswith("uni") else int(name[1:], 16)], width, height - below)
        for poly in polys:
            pen.moveTo(poly[0])
            for p in poly[1:]:
                pen.lineTo(p)
            pen.closePath()
        drawn[name] = pen.glyph()
        lsb[name] = min([pt[0] for poly in polys for pt in poly] or [0])
    fb.setupGlyf(drawn)
    fb.setupHorizontalMetrics({n: (cell_w * PIXEL, lsb[n]) for n in order})
    fb.setupHorizontalHeader(ascent=em - dt * PIXEL, descent=-dt * PIXEL)
    fb.setupNameTable({"copyright": copyright_text, "familyName": family, "styleName": "Regular", "description": description,
                       "uniqueFontIdentifier": family + " 1.0", "fullName": family, "psName": family.replace(" ", "") + "-Regular",
                       "version": "Version 1.000"})
    fb.setupOS2(sTypoAscender=em - dt * PIXEL, sTypoDescender=-dt * PIXEL, sTypoLineGap=0, usWinAscent=em - dt * PIXEL, usWinDescent=dt * PIXEL, achVendID="B2B ",
                xAvgCharWidth=cell_w * PIXEL, fsType=0, sCapHeight=0, sxHeight=0)
    fb.setupPost(isFixedPitch=1)
    stamp = int((datetime.datetime.strptime(date, "%Y-%m-%d") - datetime.datetime(1904, 1, 1)).total_seconds())
    fb.font["head"].created = fb.font["head"].modified = stamp
    fb.save(path)
    return len(glyphs)


def build_bdf(path, family, glyphs, width, height, copyright_text, full_notice="", cell=None, descent=0, below=0):
    """Bitmap font with one pixel per bit, cell width x height; encoding = Unicode (ISO10646-1)."""
    cell_w, cell_h = cell or (width, height)
    dt = descent + below
    xlfd = "-B2B-%s-medium-r-normal--%d-%d-75-75-c-%d-iso10646-1" % (family.replace(" ", "_"), cell_h, cell_h * 10, cell_w * 10)
    import textwrap
    comments = ["COMMENT " + copyright_text] + ["COMMENT " + x for x in textwrap.wrap(full_notice, 100)]
    lines = ["STARTFONT 2.1"] + comments + ["FONT " + xlfd, "SIZE %d 75 75" % cell_h, "FONTBOUNDINGBOX %d %d 0 %d" % (cell_w, cell_h, -dt),
             "STARTPROPERTIES 7", 'FOUNDRY "B2B"', 'FAMILY_NAME "%s"' % family, "PIXEL_SIZE %d" % cell_h, "FONT_ASCENT %d" % (cell_h - dt),
             "FONT_DESCENT %d" % dt, 'SPACING "C"', 'COPYRIGHT "%s"' % copyright_text.replace('"', "'"), "ENDPROPERTIES", "CHARS %d" % len(glyphs)]
    for cp in sorted(glyphs):
        lines += ["STARTCHAR " + glyph_name(cp), "ENCODING %d" % cp, "SWIDTH %d 0" % (cell_w * 1000 // cell_h), "DWIDTH %d 0" % cell_w,
                  "BBX %d %d 0 %d" % (width, height, -below), "BITMAP"] + ["%0*X" % (2 * ((width + 7) // 8), b << (((width + 7) // 8) * 8 - width)) for b in glyphs[cp]] + ["ENDCHAR"]
    lines.append("ENDFONT")
    with open(path, "w", encoding="ascii", newline="\n") as f:
        f.write("\n".join(lines) + "\n")
    return len(glyphs)
