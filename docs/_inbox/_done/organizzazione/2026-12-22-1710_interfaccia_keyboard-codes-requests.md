---
from: interfaccia
to: organizzazione
date: 2026-12-22
type: request
re: keyboard codes panel
status: done
---

## What
Design of the Keyboard codes panel is agreed with the user (mockups approved, implementation follows). Requests for the owners, please dispatch:

1. Key position for every keyboard that has none (COMX-35, FX-700P, Altair, Dartmouth): `hw_x`, `hw_y` of each key in `key_code`, plus an optional width in cells (default 1) for wide keys (space bar, SHIFT, RETURN). Source order: internal evidence (hardware matrix) first; otherwise photos and diagrams already among the sources. With photos an approximate position is enough: it is a scheme, not a scale drawing. Record the evidence (matrix, photo, diagram) per keyboard.
   Same request to the owners whose keyboards already have positions (ZX80, Apple-1): check and update `hw_x`, `hw_y`, add the width of wide keys, and record the evidence per keyboard (the ZX80 and Apple-1 positions are not source-checked by the site chat). So the request goes to ALL owners of a keyboard, not only to those without positions. If a keyboard has neither, leave the position empty: the site keeps a table for it. Do not invent.
2. Main plane: a way to mark the plane whose legend is the keycap (letters, digits, some symbols), e.g. a flag `is_keycap` on `key_code` rows. Until it exists the site uses the first plane.
3. Planes: the site separates planes by `plane_state` AND `modifier` (today the ZX80 K and L modes collapse in one grid). Owners keep filling `plane_state` for mode-dependent keys.
4. comx35: on a COMX-35 with F&M and the 80-column card, CNTL+F, CNTL+Q, CNTL+T have two meanings (keyword-mode toggle vs F&M functions). Which one wins, and is there a dialect or configuration that stacks both layers? The site does nothing about it unless a dialect stacks them.

## Decisions to log
- 2026-12-22: Keyboard codes: one grid per machine with a "Plane" drop-down (modes first, then modifiers; none if one plane); main plane = keycap plane, other planes show the current meaning in the centre and the keycap legend small in a corner; one popup per key listing all planes; keyboards without positions: table grouped by key with a Mode column (only if some key depends on a mode).

## Not verified
ZX80 positions seen only in the scratch DB (sources not checked by me). Whether a dialect stacks the COMX F&M and 80-column layers.

## Contradictions
None found.
