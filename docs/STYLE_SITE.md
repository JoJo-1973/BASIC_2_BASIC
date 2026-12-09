---
owner: chat "Interfaccia web"
scope: standing style rules of the site, one per line with code and date; checked by tests/site_rules.py
status: stable
last_review: 2026-12-06
cap: 15 KB
---

# Style rules of the site (owner: chat "Interfaccia web")

Read this file before every change to `build_site.py`, `templates/`, `static/`. After every build run
`python tests/site_rules.py` (on the scratch copy) and fix every violation before reporting. Each complaint of the user becomes
a rule here AND a check in `tests/site_rules.py` in the same turn. Newer decisions beat older ones; the date is the decision.
The explanations are in `docs/site/` (machine-page, generator-status, design-rules, dialect-page-panels); the history is in `docs/DECISIONS.md`.

## Principles
- G1 The site is a reference work: clear, readable, standardized. The same kind of information has the same form in every
  dialect and every machine (2026-12-05).
- G2 Never add a section, button, column or table that was not agreed. When in doubt, ask or make a mock-up first (2026-12-05).
- G3 Follow the approved mock-up (`docs/mockups/`). The user describes problems in words, not screenshots: re-check against
  the mock-up yourself before reporting.
- G4 Do not rebuild the real database or site. Edit files, test on the scratch copy, tell the user which command to run
  (`python build_site.py` or `python rebuild_all.py`).
- G5 All texts of the site, DB and code are in English; unverified facts are marked, never guessed.

- G6 A reference ([n], also "[1] pp. 1-2") shows the details of the source (title, author, publisher, year, URL, pages cited)
  when the cursor is over it; the pages never stay in the running text. `[n]` is the source whose id is the first id of the
  system's block + n (2026-12-06). The block is the one of the dialect's id, or of the machine's for a machine page; the first
  systems whose own rows have small ids are listed in `SOURCE_BLOCKS` of `build_site.py`. The rule holds on every page of the
  site; `tests/site_rules.py` scans all pages for references, `[[KEY]]` and backticks left as text.
- G7 What the user types is set apart from the running text. In the texts of the data: commands, reserved and ignored characters
  between backticks (`E000R`) are shown highlighted; a key to press between double brackets ([[CR]], [[RESET]]) is shown as a
  key cap. Example: Press [[RESET]], type `E000R`, then press [[CR]] (2026-12-06, style B of the mock-up).

- G8 The name of a key is the one the machine's keyboard and the dialect's descriptions use (RETURN, CNTL, ALT MODE), taken from
  `key_code`; the standard ASCII name (CR, ESC) is only the fallback when the machine has no such key. Everywhere a key is
  shown it is a key cap, in the Key column of the UI table too (2026-12-06).

- G9 Key | Effect table: the Key column lists every name of the key, one per line (← and SHIFT + O are two lines); the Effect
  never repeats the key name that the Key column has (2026-12-06). The check G7 looks in the running text for commands and key
  names that are not marked.

- G10 What the computer answers (READY, the output of HELLO, error messages as printed) is written between double braces in the
  texts of the data, {{READY}}, and shown with a green tint, apart from commands and keys; a block of several lines is a fenced
  block marked output (three backticks followed by the word output). Style B of the mock-up (2026-12-06).

## Text
- T1 Never a "More" button or any collapsed part of a description. Descriptions show the first sentences only, the rest is
  not shown on that page (2026-12-05).
- T2 Descriptions use the full width of the page; no max-width on `.readable`.
- T3 Long free text is Markdown (filters `md`, `mdi`, `readable`); no raw HTML.
- T4 Notes in tables follow the note criterion (NOTE_SHARE = 0.25, NOTE_MIN_ROWS = 5) on every table of the site.

## Machine page
- M1 Order: BASIC information (always open), Dialects, firmware sections, Colours, Palettes. Everything else starts closed.
- M2 Firmware sections: system firmware (MONITOR, OPERATING_SYSTEM, LOADER) first, then modules in slot order, then the
  peripherals they connect. A module with several firmware has one section for each, titled "<module name> – <firmware name>" (2026-12-05).
- M3 Every firmware section has exactly the sub-sections Description, UI, General syntax, Commands, in this order. An empty one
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
  The table "Calls that run no command" stays when the firmware has some. A firmware with none of these shows "None".
- M7 Commands table: Command (evidence mark beside the name) | Syntax | Description | Action. No Ev. column, no rebuilt-syntax
  boxes. Syntax column never wraps and lists every way to run the command, one per line. Action only when the firmware is not
  a MONITOR and some command has an action; several actions one under the other.
- M8 Order of the commands of a firmware with access modes: first those reached with CARD (by number), then those reached with
  CALL (@C040,n) and not with CARD (by n), then CALL-only (by address), then commands with no access (2026-12-05).
- M9 Moved to Diagnostics (section "Machine data"): Unicode coverage, hardware table states, one-off machine tables, colour
  attributes. Musical notes stay on the dialect page (confirmed by the user, 2026-12-05).
- M10 Colours: one table per `color.group_name`; luminance with 0.299/0.587/0.114; above 256 colours only the rule. Palettes:
  one table for output and keyboard echo with the same selector; variants are extra columns of the base row.

## Actions page
- A1 Wide layout, compact rows, table in a box with its own scroll, sticky header row and first column.
- A2 Groups collapsible and closed at first; choosing a category opens its group; `#CODE` opens the group and highlights the row.
- A3 The only filter is the category menu; no dialect menu (2026-12-05: only the redesign of that day holds).

## Evidence
- E1 Marks: I (inferred, red), M (manual, outlined), small check (tested), nothing = unknown; shown next to the fact, never as
  a separate Ev. column on the machine page (the dialect memory tables keep their Ev. column).

## Open points (to decide with the user)
- None.
