---
from: interfaccia
to: organizzazione
date: 2026-12-19
type: request
re: panel Layers (A33)
status: done
---

# Layers panel: the notes of the layers must be short

## What

The panel Layers of the dialect page is now a table (rule A33, mockup approved by the user 2026-12-19): position, Layer, Presence (Always, or With the module, linked), Author, Year, Entries (adds / replaces / removes, counted from the entries of the layer), Notes. User decision: **the notes of the layers are short**: one sentence, 120 characters at most. The site does not truncate: a longer note is shown as "note too long" in grey and the test (A33) reports it as a data gap.

Please ask the owners to shorten the notes of these layers (length in characters): the long text goes to the description of the module, to the system dossier or to the machine page, not to the layer (G15). Twenty layers have a note, and these are longer than 120:

- ALTAIR_BASIC_1_0_core: 138
- ALTAIR_BASIC_2_0_8K_layer: 197
- APPLE1_C_core: 621
- APPLE1_D_layer: 276
- APPLE1_HUSTON_layer: 286
- APPLE1_NELSON_layer: 451
- COMX35_80COL_layer: 585
- COMX35_DOS_layer: 597
- COMX35_EXPBOX_layer: 598
- COMX35_FM_V200_layer: 1181
- COMX35_PRINTER_layer: 915
- COMX35_SUPERBOARD_layer: 306
- COMX35_THERMAL_layer: 196
- COMX35_V100_core: 300
- COMX35_V104_layer: 603
- DARTMOUTH_1ED_core: 373
- DARTMOUTH_2ED_layer: 749
- DARTMOUTH_3ED_layer: 454
- DARTMOUTH_4ED_layer: 364
- DARTMOUTH_CARD_layer: 232

Also: Author or Year missing for many layers of expansion cards (grey "to verify"): only if a source states them.

## Decisions to log

- D-0289 (logged by me).

## Not verified

The module link goes to the section of the module (or of its firmware) on the machine page; modules without a machine of the dialect show the name without link.

## Contradictions

None.
