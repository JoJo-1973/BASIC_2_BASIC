---
owner: chat "Interfaccia web"
scope: standing style rules (M1-M25) of the machine page: sections, firmware sub-sections, Description, UI, General syntax, Commands, ROM range, colours, palettes, Title Case of names, sources table (the general rules G are in docs/STYLE_SITE.md); checked by tests/site_rules.py
status: stable
last_review: 2026-12-11
cap: 15 KB
---

# Style rules of the machine page (owner: chat "Interfaccia web")

The general rules (G, T, E) are in `docs/STYLE_SITE.md`. Explanations: `docs/site/machine-page.md`.

- M1 Order: BASIC information (always open), Dialects, firmware sections, Colours, Palettes. Everything else starts closed.
- M2 Firmware sections: system firmware (MONITOR, OPERATING_SYSTEM, LOADER) first, then modules in slot order, then the
  peripherals they connect. A module with several firmware has one section for each, titled "<module name> – <firmware name>" (2026-12-05).
- M3 Every firmware section has exactly the sub-sections Description, UI, General syntax, Commands, in this order, and Errors after them when the firmware has errors (M25). An empty one
  shows the text "None".
- M4 Description: first sentences of the description (never `firmware.notes` as a whole), connection facts (connected to,
  requires, enables the dialect) and always the table ROM range | Content: where the firmware is mapped and what is there,
  never an empty Content; a firmware in non-contiguous blocks, or in contiguous blocks with different contents, has one row for
  each. Data form: `rom_range = "$C000-$CFFF (Monitor), $D000-$D3FF (Print driver)"`; without a stated content the row shows the
  name of the firmware, with no range "not recorded" (2026-12-06).
- M5 UI: only the interaction with the user, usually through the keyboard: how commands are entered, editing keys (one
  paragraph: prompt, buffer, overflow), table Key | Effect (key names, never codes like $04), one paragraph for the error effect.
  No other tables; the one-off tables of a layer are not shown on the machine page (2026-12-06).
- M6 General syntax: a short description (what a line is), then only the tables that apply (2026-12-06):
  Values (Type | Form | Rule) only when the firmware is used by typing a line or a call with values (a monitor, DOS-like
  commands, CALL statements), otherwise absent; Special characters (Character | Role) only when the firmware reads a typed line
  with reserved or ignored characters (not for CARD/CALL firmware), each character in its own mark; "What the firmware
  remembers" only when the firmware keeps something between commands: first a paragraph that says what it is for
  (`firmware.state_description`), then the table Kept | Set by | Used by | Starts as (only what lives between commands, not
  what lives within a line). Without the paragraph neither is shown. No table "Commands and state", no "Grammar of the line".
  Calls that run no command (error, not assigned) are rows of the Commands table (M19), not a table of their own. A firmware with none of these shows "None".
- M7 Commands table: Command (evidence mark beside the name) | Syntax | Description | Action. No Ev. column, no rebuilt-syntax
  boxes. Syntax column never wraps and lists every way to run the command, one per line. Action only when the firmware is not
  a MONITOR and some command has an action; several actions one under the other.
- M8 Order of the commands of a firmware with access modes: first those reached with CARD (by number), then those reached with
  CALL (@C040,n) and not with CARD (by n), then CALL-only (by address), then commands with no access (2026-12-05).
- M9 Moved to Diagnostics (section "Machine data"): Unicode coverage, hardware table states, one-off machine tables, colour
  attributes. Musical notes stay on the dialect page (confirmed by the user, 2026-12-05).
- M10 Colours: one table per `color.group_name`; luminance with 0.299/0.587/0.114; above 256 colours only the rule. Palettes:
  one table for output and keyboard echo with the same selector; variants are extra columns of the base row.
- M13 UI and General syntax only for a firmware with a pseudo-language (a monitor, the text and graphics commands of a plotter): a
  section without content is not shown, and a firmware without commands has neither.
- M14 Versions of the same firmware are listed in ascending order (1.0, 1.1, 2.0, 10.0): natural order of the firmware name.
- M15 The Description of a firmware that is a card, an expansion or the like always has the three fields Connected to (computer,
  expansion box, ...), Requires (box, other firmware) and Enables the dialect (list of dialects). A missing value is shown as
  "Not recorded" / "Nothing" / "None recorded" and the check reports "Connected to" not recorded.
- M16 The Description only describes ("The firmware adds support for a parallel printer interface ..."): no memory layout (that is
  ROM range | Content), no syntax of commands (General syntax and Commands), nothing about the command line (UI).
- M17 New error messages go into the error table of the dialect, not into the texts of the firmware.
- M18 The name of a command says what it does ("Select a slot"), never starts with the syntax ("CARD S: select a slot"): the Syntax
  column has the syntax. Descriptions of commands and firmware do not explain the meaning of the values of a parameter (function 0, 1,
  2 ...): that goes in the section of the device or in the form of the keyword entry.
- M19 Calls that run no command are rows at the end of the Commands table: Command = Not assigned / Error / Not known, Syntax, Description
  (the message of the computer between {{ }}, then the reason, ending with a full stop). No table "Calls that run no command". A range of
  parameters is not repeated as rows ("CARD P12 to P255"): it is described in the keyword entry.
- M20 Capitalization (user decision, 2026-12-11). Names of cards, modules, firmware and dialects are proper names: Title Case ("COMX-35 Printer
  Interface Card (Parallel)", "Dartmouth BASIC (1st Edition)"). Every significant word has a capital, also after a hyphen ("Bank-Switched");
  of, and, for, with, to, in, on, or, the, a, an, by, at stay lower case unless first or last; acronyms and versions keep their form
  (EPROM, RS-232C, DOS, F&M, V1.2). The qualifier in brackets follows the same rule. Titles of sections, sub-sections and table
  columns of the site are sentence case ("General syntax", "What the firmware remembers", "Enables the dialect"). Names of commands:
  short sentence case ("Select a slot", M18). Checked on the titles of the firmware and module sections, on the table of dialects of the
  machine page and on the titles of the dialect pages.
- M21 (user decision, 2026-12-11; replaces the part of M6 about "What the firmware remembers") What the firmware keeps between commands is
  a note at the top of the section Commands: the paragraph `firmware.state_description`, no heading and no table Kept | Set by | Used by |
  Starts as. General syntax no longer holds it. A firmware with state and without the paragraph is still reported (M12).
- M22 Colour tables (user decision, 2026-12-11): the Notes column is shown only when it says something; it never repeats the luminance
  (the Luminance column has it) or the source of the table (that goes in the note under the table). A tone table (CTONE) has one small
  table of 8 tones for each primary colour (tone 0 % to 100 %, the code 1 to 8 is the number of the tone, Notes the primary colour that
  the tone replaces), not one list of tones.
- M23 Palette table: fixed layout, columns of the same width, the header aligned with the cells; a note longer than 90 characters is a
  note under the table and the row quotes its number; the notes are written in plain language (what each index is, how it was found).
- M24 The Syntax column of Commands uses the grammar of the syntax of the dialect entries (`render_syntax.py`): `[ ]` optional part, `< a | b >`
  one of the choices, `...` the preceding expression can be repeated, everything else literal; the parameters are written by name, in plain
  words, without angle brackets (`CALL (@C10C, source, destination)`, `LIST [first line]`). Never the example values of the manual (they go in
  the description or in the notes); a parameter that may be omitted is in square brackets, so the syntax says what is required. Checked:
  brackets balanced, `<...>` only for choices, no braces, no literal value after the address of a `CALL`. (user decision, 2026-12-11)
- M25 Sub-section Errors of a firmware section (user decision of 2026-12-21, D-0321, approved on a mockup; `firmware_errors` in `build_site.py`, rows of `error` with `firmware_id`): after Commands, a fifth sub-section, present only when the firmware has errors or warnings (the others always exist, M3); the summary shows the counts. Same tables as the panel of the dialect (A37): a line with the counts, the table of errors (column No. only when some error has a number; Message, Meaning, Raised by; no Layer, a firmware has none), "Errors that cannot be trapped" only when there are any, and "Warnings" (Message, Behaviour `once` / `repeats` / `becomes error N` linked to its row, Meaning, Raised by). Order as in the panel. Raised by: the commands of the firmware that raise it (`firmware_error_command` and the accesses `firmware_access.error_id`), linked to their row in Commands by the syntax; more than five on a collapsed count; none is the grey "none recorded" (a data gap). Messages are literal, in a code mark. The errors of a statement that a layer adds to the language stay in the layer (D-0324). Test `check_firmware_errors`.
