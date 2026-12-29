---
owner: chat "Interfaccia web"
scope: standing style rules A58-A60, A63-A64 of the panels of the codes: several keyboards, card codes, syntax difference, hardware view of the keyboards, token codes (A61-A62 are in style-dialect-panels-screen-codes.md)
status: stable
last_review: 2026-12-29
cap: 15 KB
---

# Style rules A58-A60, A63-A64 of the panels of the codes (owner: chat "Interfaccia web")

## A58 — Several keyboards of a machine (user decision 2026-12-28, mockup)

A machine with several rows in `keyboard` shows one button per keyboard above the drawing (the first is the default, `is_default`); the button of a variant carries the tag "variant". A keyboard has its own legend (`keyboard.description`, else `machine.keyboard_description`), its planes and its popups. A variant is drawn from `v_effective_key` (its own rows over those of the base keyboard) on the scheme of its base; a key that differs is highlighted with the colour `--par` of the theme (class `k-diff`, 22% over the paper), its popup says "Differs from the base keyboard", and a line under the legend counts them. A keyboard with no scheme (the PS/2 keyboard of the Replica 1) has no button: its keys are in the table "Keys without a drawing", which then has a Keyboard column. In a keyboard of PS2_SET2 the position line of the popup reads "PS/2 set 2 scan code $E075". The key rows of the dialect are read with a query that tells the keyboards apart (`v_dialect_key_code` does not). A machine with no row in `keyboard` is drawn as before.

A46 and A54 together: in a glyph cell the code number is at the top centre, the dot "typed on the keyboard" at the top left (only for a code that is typed), the mark "tok" (symbol typed as a token; never together with the dot) at the top left, small, and the reliability mark at the bottom left (user decision 2026-12-28). No two marks share a corner.

## A59 — Card codes like the character codes (user decision 2026-12-28, mockup)

The cells of the grid of the card codes use the signs of the glyph grids: the reliability mark is the circle with the letter (A54) at the bottom left, one mark for each distinct evidence of the cell (no scale, D-0423), in a cell tall enough to keep it apart from the text (character, punches, software code); the triangle at the corner is gone. A click opens the popup of the cell like that of the character codes: title "Card value N ($XX)", then for each character punched with the value its name, punches, software code, note and sources from `fact_source` ('card_code'). The table Notes has the columns Character, Punches, Note (with the source chips) and Ev.; it lists the rows that have a note. A note holds only what the grid does not say: the evidence words, the source and the BCD memory code are not written in it (the code has a column of its own).
The popup of a card code also shows the BCD memory code (`card_code.bcd_code`, two octal digits) when the row has one; the circle is filled when `verified` is 1.

## A60 — Why the manual syntax differs (user decision 2026-12-28, mockup)

Entry page: next to the tag "differs from the rebuilt syntax" the site shows the kind of `syntax_difference` (Manual error, Manual omission, Notation, Another version, Example, Other), the reliability circle of the row (A54) and, under the line, the description with the source chips from `fact_source` ('syntax_difference'). A form that differs and has no row keeps the tag and gets "not explained". A row for a form whose syntax is the same is shown as a note with its kind. Status page, group Syntax: the table has the column Why with the kind and the circle, or "to explain" when there is no row. "Not explained" (no row) is not the kind Other (explained, but none of the other kinds fits): when a case needs Other, the closed list is discussed with the owner (Organizzazione).

## A63 — Keyboard codes: hardware view, circles, drawing line (user decision 2026-12-29, mockups)

- The View menu of a keyboard (it was Plane) lists first "Hardware code" (only when a key of the keyboard has `hw_code` or `hw_x`/`hw_y`), then the planes as in A42 (Unmodified, SHIFT...). The default is the hardware view, so for the keyboards that have it the keycap view is no longer the opening one; the menu still marks the keycap plane "(keycap)". A keyboard without hardware data (Altair, COMX-35, FX-700P..., the Apple II keyboard of the Replica 1, where the port code is the character code and changes with the plane) has no such entry and opens on its keycap plane. The rule holds for every machine whose keyboard is in the same case.
- Cell of the hardware view: the legend of the key (small, top); the scan code (or key number) in large type, in the format `$XX`; under it the position in the matrix in small type, `X,Y` (X = column, Y = row for the machines that read a matrix with rows and columns, as the ZX80 and the Commodores; where the documentation names the lines otherwise, as the X and Y lines of the MM5740 encoder of the Apple-1, its names win and the popup says so). With no scan code the matrix is the main text and "X,Y" the small one. A key with no hardware code shows "no code" in a dashed, grey style; every key that has a code has the same style, modifiers included. The format of the code follows the documentation of the machine (user decision); `keyboard.hw_code_format` (HEX or DEC; NULL = hexadecimal) says it. The popup writes the position as "X n, Y n (X column, Y row)" or with `keyboard.hw_xy_notes` when the documentation names the lines otherwise.
- Cells are 3.4 rem wide (before 3.1). The reliability circle (A54) is at the bottom left of a cell: one per distinct evidence of the rows the cell shows in that view (hardware view: the rows with hardware data), empty when not verified, filled when verified.
- Popup of a key: first its hardware lines (Scan code or Hardware code with its format and the circle and source chips, Matrix X, Y, Decoded by: the hardware or the ROM (software)); a key of a keyboard with hardware data and none of its own shows "Hardware code: no code". Then every plane that has data, each line with its circle and source chips. Lines with no data are not written. The popup always shows everything the key has, whatever the view.
- Under the keyboard: "Drawing:" with `keyboard.layout_evidence` as a tag (photo, diagram...) or "scheme drawn by the project" when it is empty, then `layout_notes`. Then the note "No key pressed: ..." when the keyboard has `no_key_kind` (table `keyboard_no_key`: `kind` VALUE or SILENT, `value`, `notes`, own evidence and sources; no row = no note), with its circle and sources.
- Keys without a drawing (table): columns Hardware (code or position and "decoded by") and Ev. (circle and source chips) are added.
- Events of release and repeat of a key are not described: BASIC cannot see them as events (user decision 2026-12-29).
- Test: `check_keyboard_hardware`.

## A64 — Token codes: popup, circles, x n (user decision 2026-12-29, mockups)

- The grid is as before (bytes in 16 columns, only the rows in use). The cell is 4 rem wide: the keywords one under the other (plain text, no link), the byte `$XX` small; top right "×n" when the byte has n uses (several keywords or contexts); bottom left one reliability circle (A54) for each distinct evidence of the uses (empty when not verified, filled when verified). The tooltip is removed (A39: no hover).
- Popup (click or Enter on a used or internal cell): title "Token $XX" with the decimal value and "n uses"; one block for each use: Keyword (link to its entry, or to the keywords table when several entries use it; the context after a dash; tag "not implemented"; circle and source chips of the token row), Notes, Also (the other bytes of the same keyword on the machine, with their context: "the keyword # is also $3A (string not-equal)"). An internal token has a line Internal: name, role, what follows, circle, sources, notes. Free cells have no popup. Lines with no data are not written.
- Cell styles unchanged: used, not implemented (hatched), internal (italic name). Legend: circles and "click a cell".
- The data of a token: `token.evidence`, `verified`, `notes`, `fact_source` (table "token"). Test: `check_token_popups`.

Rules A61 (Screen codes) and A62 (primary and secondary character codes) are in `docs/site/style-dialect-panels-screen-codes.md`.
