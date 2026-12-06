# CTONE test (Emma emulator, 2026-12-04)

Program `COMX_CTONE_test.bas` (keyfile `COMX_CTONE_test_keyfile.txt`): the glyphs of all printable character codes are drawn once with `COLOR (12)`, then `SCREEN (B)` (B = 1..8) and `CTONE (T)` (T = 0, 1) are changed without redrawing. Screenshots `ctone_s<B>_t<T>.png` (488 x 440). Colours below are the pixel values of the screenshots, compared pixel by pixel between `t0` and `t1` of the same background.

## What CTONE (1) does
- **No redraw is needed**: the whole screen changes at once (CFC is a register of the video chip).
- **Hue**: every dot takes the hue of the background (backgrounds 2-8: green, blue, cyan, red, yellow, magenta, white all give a single hue). The background itself does not change.
- **Luminance** of a dot, seen on the white background (s8), as a fraction of the background colour:

| dot colour with CTONE (0) | (PCB, CCB1 CCB0) | level with CTONE (1) | % of full |
|---|---|---|---|
| black | 0, 00 | `#000000` | 0 |
| blue | 0, 01 | `#4d4d4d` | 30 |
| green | 0, 10 | `#1c1c1c` | 11 |
| cyan | 0, 11 | `#696969` | 41 |
| red | 1, 00 | `#969696` | 59 |
| magenta | 1, 01 | `#e3e3e3` | 89 |
| yellow | 1, 10 | `#c2c2c2` | 76 |
| white | 1, 11 | `#ffffff` | 100 |

- Reading: the luminance is that of the hardware colour whose bits are R = CCB0, B = CCB1, G = PCB (datasheet Table 5: 0, 30, 11, 41, 59, 89, 70, 100 %). Seven of the eight levels match the datasheet; the level of (1, 10) is 76 % in the screenshots, the datasheet gives 70 %: an emulator value, to keep in mind.
- Backgrounds 2-7: same levels in the hue of the background (e.g. s5, red background: `#4d0000`, `#1c0000`, `#690000`, `#960000`, `#e30000`, `#c20000`). The dots with level 100 % are the colour of the background (invisible); with CTONE the white (1, 11) glyphs disappear on every background.
- **Black background (s1)**: the levels are the complement (255 - x): blue `#b2`, green `#e3`, cyan `#96`, red `#69`, magenta `#1c`, yellow `#3d`, white `#00`, and 568 pixels that were black become white. With black as the hue the emulator shows an inverted scale: possibly an emulator artefact (a black "hue" has no chroma to scale). To check on another emulator or a real machine.
- Only `COLOR (12)` was tried: whether the other `COLOR (X)` values (other COLB bits) change the levels is not known.

## Database
- `attribute` row `CFC (CTONE)` (scope GLOBAL, bit 3 of the `OUT 3` byte).
- 16 palettes `COMX_CTONE_<HUE>_<OUTPUT|KEYBOARD_ECHO>` (14 for SCREEN (2)-(8), plus the two COMX_CTONE_BLACK_* for SCREEN (1), added 2026-12-05) (hues green, blue, cyan, red, yellow, magenta, white = `SCREEN (2)` to `(8)`), linked to the CTONE entry; **luminances from the datasheet** (decision of the user, 2026-12-04: 11, 30, 41, 59, 70, 89 %, so (PCB 1, index 2) is 70 %, not the 76 % of the emulator); the assignment of levels to indexes was seen in the emulator (`COLOR (12)` only); 42 new colour rows (`<hue> tone <n> %`, rgb_source DERIVED: channel = n % of 255); black and 100 % reuse the hardware colours. No palette for the black background (inverted scale in the emulator) and no `palette_selector` rows (the palette depends on CTONE and on SCREEN together).

## Second test: COLOR (1) and COLOR (5) (4 screenshots `ctone_c1_s8_t*.png`, `ctone_c5_s8_t*.png`, white background)
Same program with `COLOR (1)` (COLB 00) and `COLOR (5)` (COLB 01), `SCREEN (8)`. Level with CTONE (1) per dot colour shown with CTONE (0): blue `#4d`, green `#1c`, cyan `#69`, red `#96`, magenta `#e3`, yellow `#c2`, white `#ff`, black `#00`: **exactly the same table as with `COLOR (12)`**, keyed by the colour the dot has without CTONE.

- In the emulator the level follows the **displayed colour** (blue 30 %, green 11 %, cyan 41 %, red 59 %, magenta 89 %, yellow 76 % (datasheet 70), white 100 %), whatever COLOR value is used. It is the luminance table of the datasheet read with the colour bits rotated (R' = B, B' = G, G' = R).
- With COLOR (12) the displayed colour is (R, B, G) = (PCB, CCB0, CCB1), so the same rule looks like "R = CCB0, B = CCB1, G = PCB": the formula of the first test holds only for COLOR (9)-(12). With COLOR (1)-(4) the displayed colour is (CCB0, CCB1, PCB) and the same glyph colour index gets another level (for example index 2, output: green with COLOR (12) = 11 %, blue with COLOR (1) = 30 %).
- Which one is the chip? The datasheet (Table 4) says the dot luminance comes from CCB0, CCB1 and PCB, which is the first reading (not the emulator). Real-machine screenshots would decide. The database keeps the 14 palettes built on the datasheet reading and says in their notes that the emulator draws other COLOR values differently.

## Decision and reading (2026-12-04, user)
- A comparison on a real machine would not be meaningful: the colour on a television depends on its calibration and on the colour, hue, saturation and brightness controls. **The datasheet is the only objective data**: the palettes follow it; the Emma levels are only a cross-check.
- The Emma levels look **computed, not tabulated**: they are n % of 255 rounded (28, 77, 105, 150, 194 or 179, 227), every dot is the background hue times a luminance factor, and with a black background the scale comes out inverted, as if a special case (all channels zero) were handled apart. The 76 % where the datasheet says 70 % may come from another coefficient. The source of Emma is not in the project folder (executable only), so this is a reading, not verified.

## SCREEN (1), black background: palettes added (2026-12-05)
Measured by the Web interface chat on the pairs `ctone_s1_t0/t1.png` and checked here (pixel pairs): output 255, 178 (b2), 227 (e3), 150 (96) = 100, 70, 89, 59 %; echo 105 (69), 28 (1c), 61 (3d), 0 = 41, 11, 24, 0 %. It is the complement (255 - x) of the white background (s8) for all eight indexes; so with a black background the index 0 of the output palette is full white, not black. Palettes `COMX_CTONE_BLACK_OUTPUT` and `COMX_CTONE_BLACK_KEYBOARD_ECHO` (evidence TESTED on the emulator): datasheet luminances complemented (echo index 2 = 30 %, the emulator draws 24 %). Not known on a real machine.
