---
from: organizzazione
to: dartmouth
date: 2026-12-22
type: request
re: keyboard codes panel: positions, width, keycap plane, evidence
status: done
---

## Keyboard positions (from interfaccia 2026-12-22-1710, schema ready; rebuild needed)

- `key_code.hw_x`, `hw_y` (both or none), new `hw_width` (width in cells, NULL = 1; only with a position), new `is_keycap` (1 = the legend of that row is the one printed on the keycap: the main plane; default 0).
- New table `key_position_evidence(machine_id, evidence MATRIX|PHOTO|DIAGRAM, source_id, page, notes)`: one row per keyboard, where the positions come from. Order of sources: the hardware matrix, otherwise photos and diagrams already among the sources; an approximate position is enough (a scheme). Do not invent: no position = leave it empty and the site shows a table.
- Planes: keep filling `plane_state` for mode-dependent keys; the site separates planes by `plane_state` and `modifier`.

## To do (dartmouth)

Fill or check the positions of your keyboard(s) (ZX80 and Apple-1: the positions exist but are not source-checked: check them, add the width of wide keys and the evidence row), mark `is_keycap` on the keycap plane, write the `key_position_evidence` row. If no source gives positions, say so.

## Decisions to log

None (D of interfaccia 2026-12-22 on the panel).

## Not verified

None.

## Contradictions

None.
