---
owner: chat "Interfaccia web"
scope: entry file of the style rules of the site: general rules G, T, E and the open points; list of the files of the rules by page; checked by tests/site_rules.py
status: stable
last_review: 2026-12-06
cap: 15 KB
---

# Style rules of the site (owner: chat "Interfaccia web")

Read this file before every change to `build_site.py`, `templates/`, `static/`. After every build run
`python tests/site_rules.py` (on the scratch copy) and fix every violation before reporting. Each complaint of the user becomes
a rule here AND a check in `tests/site_rules.py` in the same turn. Newer decisions beat older ones; the date is the decision.
The explanations are in `docs/site/` (machine-page, generator-status, design-rules, dialect-page-panels); the history is in `docs/DECISIONS.md`.

## Files of the rules

| File | Rules |
|---|---|
| `docs/STYLE_SITE.md` (this one) | G1-G15 general, T1-T5 text, E1 evidence, open points |
| `docs/site/style-machine-page.md` | M1-M25 machine page |
| `docs/site/style-other-pages.md` | A1-A3 Actions page and the other pages |
| `docs/site/style-entry-page.md` | A4-A12 entry page: header, Syntax, Equivalents, Errors, Tables |
| `docs/site/style-dialect-page.md` | A25, A25b, A27, A28 dialect page: header, revisions, ancestors and descendants, list of the entries |
| `docs/site/style-entry-sections.md` | A13-A22 entry page: Keywords, Notes, Related entries, Structures, Examples, Sources, order, layers, operators, navigation |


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
  A key is written as it is on its key cap (user, 2026-12-30): the letter key alone is `S` (capital, even when the machine reads the lower-case
  code), the shifted one is `SHIFT + S`; the code that the program reads ($73, $53) goes in the text, not in the case of the letter.

- G9 Key | Effect table: the Key column lists every name of the key, one per line (← and SHIFT + O are two lines); the Effect
  never repeats the key name that the Key column has (2026-12-06). The check G7 looks in the running text for commands and key
  names that are not marked.

- G10 What the computer answers (READY, the output of HELLO, error messages as printed) is written between double braces in the
  texts of the data, {{READY}}, and shown with a green tint, apart from commands and keys; a block of several lines is a fenced
  block marked output (three backticks followed by the word output). Style B of the mock-up (2026-12-06).
- G11 A combination of keys is one key cap for each key: [[SHIFT]] + [[CNTL]] + [[A]], never [[SHIFT + CNTL + A]]; the site also splits
  "SHIFT + O" of the Key column and "CNTL-A".
- G12 A link to a machine page is written [text](machine:CODE#section) in the data; the site turns it into the relative address and
  the check verifies that the machine and the section exist. A keyword with several forms (CARD S, T, P, B, Q, M, V) has one form for
  each device: what it does, syntax, range of the parameters and a link to the machine page for the detail.
- G13 Sources (user decision, 2026-12-11): the sources belong to the machine, not to the dialect or the page. A reference [n] in the data
  (the number is the index in the block of ids of the system, up to six digits) is shown as the number of the source in the list of its
  system (sources of the block ordered by id: [1], [2], ...), the same on every page of the machine: machine, dialects, entries,
  keywords. It links to the row of the table Sources of the machine page, which is the last section and the last table of the machine
  page: # | Title | Author | Publisher | Year | URL, one row for each source of the system. Pages, chapters and sections
  ("p. 12", "ch. 3", "section 1.a") stay in the tip and never make a new source. Title and author are required for the sources a page cites ("Unknown" when the source does not state it); the year too, shown "n.d." when the source is of kind WEB with a URL, or when its notes say "year not stated" (user decision, 2026-12-11).

- G14 When in doubt, ask (user rule, 2026-12-14): this holds for everything, not for one kind of text. Whenever the right choice is not certain (a wording the automatic rewriting cannot fix, a data value, a layout, a name, the reading of a request), the chat does not decide alone: it shows the case (file, line, current text when there is one), proposes one or two alternatives and waits for the user's choice. Only then the data or the page is changed and the change reported to Organizzazione and to the owner chat.
- G15 No redundancy (user rule, repeated many times, 2026-12-19): a note, a description or a cell never repeats what another column of the same table, another table or the data model already says (a name rule that says "followed by $" when the suffix is in Data types; "26 strings" when the rule of the name gives it; a count that follows from the limits; the memory layout, which belongs to the tables of memory). Text that only repeats is removed by the owner chat; text that the table cannot hold elsewhere stays. When unsure whether a text is redundant, G14 applies.
  tip, not a link to the table Sources. Checked on every page of the site.
- G15 A dialogue between the computer and the user (the HELLO sequence, a prompt with the answers typed after it) is a fenced block marked
  dialogue (three backticks and the word dialogue): what the computer says is between double braces ({{USER NUMBER--}}), the rest of the
  line is what the user types. The site shows the computer in green and the typed text as typed text, one line for each exchange
  (user decision, 2026-12-12). Never a dialogue in one code mark. Checked on the machine pages (audit).
- G14 Text the tools cannot fix by themselves (user rule, 2026-12-14): when a check finds a wording that the automatic rewriting does not cover, the text is never changed on my own. The chat lists each occurrence (file, line, current text), proposes one or two alternatives, and waits for the user's choice; only then the data is changed and the change reported to Organizzazione and to the owner chat.

## Text
- T1 Never a "More" button or any collapsed part of a description. Descriptions show the first sentences only, the rest is
  not shown on that page (2026-12-05).
- T2 Descriptions use the full width of the page; no max-width on `.readable`.
- T3 Long free text is Markdown (filters `md`, `mdi`, `readable`); no raw HTML.
- T4 Notes in tables follow the note criterion (NOTE_SHARE = 0.25, NOTE_MIN_ROWS = 5) on every table of the site.
- T5 No typographic slip in the texts: no double full stop, no empty parentheses, no space before a comma (what is left when a mark
  is missing). The audit of the machine pages (`check_audit` in `tests/site_rules.py`) also looks for raw markup in a code mark (T3),
  answers of the computer that are not marks (G10) and keys written in two ways or described instead of named (G8).

## Evidence
- E1 Marks: I (inferred, red), M (manual, outlined), small check (tested), nothing = unknown; shown next to the fact, never as
  a separate Ev. column on the machine page (the dialect memory tables keep their Ev. column).

## Open points (to decide with the user)
- None.
- G16 Keys to press (user rule, 2026-12-20, style A of five mockups): everywhere on the site, popups included, a key is a key cap (`kbd`: neutral grey border, thicker base), one cap for each key, as G11. Keys pressed together are joined by a plain "+" (not highlighted): [[CAPS SHIFT]] + [[SYMBOL SHIFT]]. Separate presses, in running text, are joined by words ("then"): press [[CAPS SHIFT]] + [[SYMBOL SHIFT]], then [[SYMBOL SHIFT]] + [[F]]. In compact places (tables, lists of abbreviations or of descriptions) the separate presses are written as macro-sequences separated by a plain comma and space: [[CAPS SHIFT]] + [[SYMBOL SHIFT]], [[SYMBOL SHIFT]] + [[F]]; the reader of such a list already knows that the first press changes the mode. The text to type stays in the code style (G10 and the earlier rule of 2026-12-06). The style is only in the CSS of `kbd`; nothing is written by hand on a page. Details (user, 2026-12-20): the key "+" itself is a key cap like any other, joined by the plain connector: [[SHIFT]] + [[+]] (so are [[,]], [[.]], [[-]]); a single typed character is a key, not code: hold [[SHIFT]] and press [[Q]] in running text, [[SHIFT]] + [[Q]] in compact places; a typed word with a key held stays in words in running text (hold [[CNTL]] while typing `RUN`) and is written [[CNTL]] + `RUN` in compact places; a repeated key is written in words, always: press [[CR]] twice (compact: [[CR]] twice), never [[CR]], [[CR]] or a multiplier; a long press (keep [[BREAK]] pressed) stays in words.
