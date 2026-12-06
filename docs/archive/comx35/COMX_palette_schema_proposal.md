# Proposal for the "Organizzazione del database" chat: colour and palettes
From: chat "COMX-35 (e derivati)". Date: 2026-12-04. Status: PROPOSAL (nothing in schema.sql has been changed).

## Why now
The COMX-35 is the first colour computer to enter the database. The current schema has `color` (one list per machine: code, name, rgb), `attribute` (bit fields of an attribute byte) and `charset`/`glyph` (monochrome bitmaps). That is enough to *name* colours, not to say **which colour an index means** or **how a glyph carries colour**. Better to define the model once, with the COMX as the test case, than to patch it machine by machine.

## What the COMX needs (facts, sources in `data/sources/comx35/`)
1. Colour is stored in the glyph itself: each row byte of the 40-column font has bits 7-6 = colour index (0-3) and bits 5-0 = dots. The CoCo/Dragon semigraphic characters also carry colour in the glyph, but in the **character code**, not in the row bytes.
2. The meaning of index 0-3 depends on the statement `COLOR (X)` and on who wrote the character (program output vs keyboard echo). Default output: black, blue, green, cyan; keyboard echo: red, magenta, yellow, white. `SCREEN` changes the background and `CTONE` (INFERRED: CFC bit of the CDP1870 control byte) selects a low-intensity set.
3. The eight hardware colours are fixed (CDP1869/70 colour-select table: black, blue, red, magenta, green, cyan, yellow, white, luminance 0/11/30/41/59/70/89/100 %). The datasheet gives **no RGB values**: any `rgb` we store is a rule (0/255 per bit), not a measurement.

## Proposed changes
### 1. `charset`: how the glyph carries colour
```sql
-- new columns in charset
color_mode      TEXT NOT NULL DEFAULT 'none'
                CHECK (color_mode IN ('none','row_bits','glyph','cell')),
                -- none: monochrome; row_bits: colour index inside each row byte (COMX);
                -- glyph: each glyph has its own fixed colour (CoCo/Dragon semigraphics);
                -- cell: colour comes from a separate attribute memory (Spectrum, C64 colour RAM)
dot_bits        TEXT,   -- bits of the row byte that are dots, e.g. '5-0' (NULL = all bits are dots)
color_bits      TEXT,   -- bits of the row byte that are the colour index, e.g. '7-6' (row_bits only)
default_palette_id INTEGER REFERENCES palette(id)   -- palette used to draw the set by default
```
The bitmap keeps the **raw** row bytes (width 8 for the COMX), so nothing is lost and the trigger on the bitmap length is unchanged. The renderer uses `dot_bits`/`color_bits`.

### 2. `glyph`: fixed colour of a glyph
```sql
color_id  INTEGER REFERENCES color(id)   -- only for color_mode = 'glyph'; NULL otherwise
```

### 3. `palette` and `palette_entry`: what an index means
```sql
CREATE TABLE palette (
    id          INTEGER PRIMARY KEY,
    machine_id  INTEGER NOT NULL REFERENCES machine(id) ON DELETE CASCADE,
    code        TEXT NOT NULL,        -- 'COMX_OUT_COLOR12'
    name        TEXT NOT NULL,
    selector    TEXT,                 -- when it applies, in words: 'COLOR (12), program output'
    entry_id    INTEGER REFERENCES entry(id),   -- statement that selects it (COLOR, SCREEN, CTONE), if any
    evidence    TEXT NOT NULL DEFAULT 'INFERRED' CHECK (evidence IN ('MANUAL','TESTED','INFERRED')),
    source_id   INTEGER REFERENCES source(id),
    page        TEXT,
    notes       TEXT,
    UNIQUE (machine_id, code)
) STRICT;
CREATE TABLE palette_entry (
    palette_id  INTEGER NOT NULL REFERENCES palette(id) ON DELETE CASCADE,
    idx         INTEGER NOT NULL CHECK (idx >= 0),   -- colour index as stored in the glyph/attribute
    color_id    INTEGER NOT NULL REFERENCES color(id),
    role        TEXT,                                -- optional: 'ink', 'paper', 'border'
    notes       TEXT,
    PRIMARY KEY (palette_id, idx)
) STRICT;
```
Machines with a single fixed palette (most of them) get one `palette` row, or none. A machine like the COMX gets one palette per documented `COLOR(X)` value and context (output / keyboard), plus the low-intensity variants.

### 4. `color`: provenance of the RGB
```sql
luminance   REAL,     -- percent, when the hardware documents it
rgb_source  TEXT CHECK (rgb_source IN ('MEASURED','DATASHEET','DERIVED','REFERENCE'))
```
`DERIVED` = rule applied to the hardware bits (COMX 0/255); `REFERENCE` = taken from a screenshot (never used alone, in line with "verify against the ROM").

### 5. Existing `attribute`
Keep it for attribute bytes (Spectrum-style). For the COMX, document the colour-index bits there too (position, name `COLOR INDEX`, bits `7-6`) so queries on attributes find them.

## Not proposed (on purpose)
- A separate glyph table per colour: colour stays in the data, one glyph row per code.
- PAL/NTSC or monitor-specific RGB: note only, as already decided.

## Example for the COMX (to be loaded by `data/comx35.py`)
- 8 `color` rows (code = hardware RGB bits, to be finalised from datasheet page 11), `rgb_source = 'DERIVED'`.
- 5 `charset` rows, `color_mode = 'row_bits'`, `dot_bits = '5-0'`, `color_bits = '7-6'`, `default_palette_id` = output `COLOR(12)`.
- palettes: output and keyboard for each `COLOR(X)` of manual table 3.12.2, plus `CTONE` variants (INFERRED until tested).

## Questions for the chat
1. Is a `palette` per machine enough, or should palettes be shared between machines with the same video chip (CDP1869 appears in other RCA-based machines)?
2. Is `color_mode = 'cell'` worth defining now, or only when a Spectrum/C64 is added?
3. Should the HTML generator draw glyph tables in colour whenever `color_mode <> 'none'`?
