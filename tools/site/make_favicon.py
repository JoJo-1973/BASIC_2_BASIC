"""Generates static/favicon.svg and static/favicon.ico (pixel art, 16x16): amber BASIC prompt sign
with a green cursor on a near-black background. Run from the project folder: python tools/site/make_favicon.py"""
import io
import os
from PIL import Image

FOLDER = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
BG, AMBER, GREEN = "#1a1100", "#ffb000", "#33ff66"
CHEVRON = ["XX...", ".XX..", "..XX.", "...XX", "..XX.", ".XX..", "XX..."]

grid = [[None] * 16 for _ in range(16)]
for y in range(16):
    for x in range(16):
        if (x in (0, 15)) and (y in (0, 15)):
            continue                      # rounded corners
        grid[y][x] = BG
for j, row in enumerate(CHEVRON):
    for i, ch in enumerate(row):
        if ch == "X":
            grid[4 + j][2 + i] = AMBER
for y in (10, 11):                        # cursor
    for x in range(8, 14):
        grid[y][x] = GREEN

# SVG: one rectangle per horizontal run of the same colour
rects = []
for y, row in enumerate(grid):
    x = 0
    while x < 16:
        c = row[x]
        if c is None:
            x += 1
            continue
        e = x
        while e < 16 and row[e] == c:
            e += 1
        rects.append('<rect x="%d" y="%d" width="%d" height="1" fill="%s"/>' % (x, y, e - x, c))
        x = e
svg = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 16 16" shape-rendering="crispEdges">'
       + "".join(rects) + "</svg>\n")
with open(os.path.join(FOLDER, "static", "favicon.svg"), "w", encoding="utf-8", newline="") as f:
    f.write(svg)

# ICO: 16, 32 and 48 pixels (nearest-neighbour enlargement)
img = Image.new("RGBA", (16, 16), (0, 0, 0, 0))
for y in range(16):
    for x in range(16):
        c = grid[y][x]
        if c:
            img.putpixel((x, y), tuple(int(c[k:k + 2], 16) for k in (1, 3, 5)) + (255,))
frames = [img.resize((n, n), Image.NEAREST) for n in (48, 32, 16)]
frames[0].save(os.path.join(FOLDER, "static", "favicon.ico"), format="ICO",
               sizes=[(48, 48), (32, 32), (16, 16)], append_images=frames[1:])
print("ok")
