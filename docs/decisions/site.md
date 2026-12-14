---
owner: chat "Documentazione"
scope: Site: design, machine page, style rules (decisions D-0032 to D-0171 moved from docs/DECISIONS.md, one line each; the newer ones, on the entry page, are in docs/decisions/site-entry-page.md)
status: stable
last_review: 2026-12-12
cap: 15 KB
---

# Decisions: Site: design, machine page, style rules

Format as in `docs/DECISIONS.md`. Newer decisions (those still in `docs/DECISIONS.md`) win over these.

D-0032 | 2026-12-04 | - | glyphs are drawn in colour only for sets with color_mode row_bits or glyph and a default palette with RGB; coloured glyphs on grey #808080 | docs/site/design-rules.md
D-0033 | 2026-12-05 | user | three themes (amber default, red, green) in light and dark; favicon: pixel-art BASIC prompt (option M) | docs/site/design-rules.md
D-0034 | 2026-12-05 | user | notes in tables follow one criterion: NOTE_SHARE 0.25, NOTE_MIN_ROWS 5, column notes as numbered references in the header | docs/site/design-rules.md
D-0035 | 2026-12-05 | user | site is a reference work: same information, same form everywhere; nothing is added (sections, buttons, columns) without agreement | docs/STYLE_SITE.md
D-0036 | 2026-12-05 | user | machine page: BASIC information always open; each firmware section has Description, UI, General syntax, Commands; empty = None | docs/site/machine-page.md
D-0037 | 2026-12-05 | user | no More button or collapsed text in descriptions; no Grammar of the line section; descriptions at full width; Syntax column never wraps | docs/site/machine-page.md
D-0038 | 2026-12-05 | user | Actions page: wide layout, scroll box with sticky header and first column, closed groups, category filter only (no dialect menu) | docs/site/machine-page.md
D-0039 | 2026-12-05 | user | Commands order: CARD by number, then CALL (@C040,n) without CARD, then CALL (@xxxx); the Syntax column lists every access | docs/site/machine-page.md
D-0041 | 2026-12-05 | user | firmware.notes is not shown as a whole; what matters must become structured data (commands, ROM table, messages) | docs/site/machine-page.md
D-0042 | 2026-12-05 | user | musical notes stay on the dialect page; Unicode coverage and hardware tables go to Diagnostics > Machine data | docs/site/machine-page.md
D-0043 | 2026-12-06 | user | site rules live in docs/STYLE_SITE.md and are checked by tests/site_rules.py after every scratch build | docs/STYLE_SITE.md
D-0110 | 2026-12-06 | Interfaccia web | typed text (commands, keys, reserved and ignored characters) is set apart from the running text; in the data it goes between backticks | docs/STYLE_SITE.md
D-0111 | 2026-12-06 | Interfaccia web | every firmware Description has the table ROM range | Content, never an empty Content, one row per block or per different content; no range shows "not recorded" | docs/STYLE_SITE.md
D-0112 | 2026-12-06 | Interfaccia web | UI holds only the interaction with the user (entering commands, editing keys) and the table Key | Effect with key names, never codes | docs/STYLE_SITE.md
D-0113 | 2026-12-06 | Interfaccia web | keys to press in texts are written [[KEY]] and shown as key caps; commands and characters stay in backticks (style B of the mock-up); the reference tip box is approved | docs/STYLE_SITE.md
D-0114 | 2026-12-06 | Interfaccia web | General syntax format for every firmware: description, Values and Special characters only when they apply (each character marked), "What the firmware remembers" = paragraph + table Kept/Set by/Used by/Starts as; "State" and "Commands and state" removed | docs/STYLE_SITE.md
D-0118 | 2026-12-06 | Interfaccia web | key names come from the machine keyboard table (key_code) and the dialect descriptions, ASCII names only as a fallback; the Key column of the UI table uses key caps like the running text | docs/STYLE_SITE.md
D-0119 | 2026-12-06 | Interfaccia web | Key column of the UI table: one name of the key per line (aliases from key_code), the effect never repeats the key name; the check G7 reports commands and keys not marked in the text | docs/STYLE_SITE.md
D-0120 | 2026-12-06 | Interfaccia web | references, keys and backticks are turned into marks on every page (entries, keywords, diagnostics, index included); tests/site_rules.py scans the whole site for what is left as text | docs/STYLE_SITE.md
D-0121 | 2026-12-06 | Interfaccia web | the answers of the computer are written {{READY}} in the data (fenced block marked output for several lines) and shown with a green tint (style B of the mock-up) | docs/STYLE_SITE.md
D-0124 | 2026-12-11 | Interfaccia web | general rules for machine pages M13-M17 and G11 (UI and General syntax only for a pseudo-language, ascending versions, Connected to / Requires / Enables the dialect for cards, Description only describes, errors in the dialect table, one key cap for each key); | build_site.py, templates/machine.html, tests/site_rules.py, docs/STYLE_SITE.md
D-0125 | 2026-12-11 | Interfaccia web | M18 (command names without the syntax, no meaning of parameter values in descriptions) and G12 (links machine:CODE#section, keyword with a form for each device linking to the machine page) | build_site.py, tests/site_rules.py, docs/STYLE_SITE.md
D-0126 | 2026-12-11 | Interfaccia web | M19: the calls that run no command are rows of the Commands table (Not assigned / Error / Not known), no separate table | build_site.py, templates/machine.html, tests/site_rules.py, docs/STYLE_SITE.md
D-0128 | 2026-12-11 | Interfaccia web | G13 changed: the number of a source is its place in the list of sources of the system, the same on all pages of the machine (not the order of appearance); the table Sources lists all the sources of the system; chapters and sections stay in the tip | build_site.py, tests/site_rules.py, docs/STYLE_SITE.md
D-0129 | 2026-12-11 | Interfaccia web | M20: Title Case for names of cards, modules, firmware and dialects; sentence case for site headings and command names; check in tests/site_rules.py | tests/site_rules.py, docs/STYLE_SITE.md
D-0130 | 2026-12-11 | Interfaccia web | M21: the paragraph on the state of a firmware is a note at the top of Commands; the table Kept | Set by | Used by | Starts as and the heading are removed for every firmware | templates/machine.html, tests/site_rules.py, docs/STYLE_SITE.md
D-0133 | 2026-12-11 | Interfaccia web | STYLE_SITE.md split by page (entry, docs/site/style-machine-page.md, docs/site/style-other-pages.md); General syntax shows the table firmware_language_command by group; M22-M23 colour and palette tables (Notes column only when useful, long notes under the table, fixed layout) | docs/STYLE_SITE.md, docs/site/style-machine-page.md, build_site.py, templates/machine.html, static/style.css, tests/site_rules.py
D-0136 | 2026-12-11 | Interfaccia web | G13: a source without year is accepted (shown n.d.) when it is of kind WEB with URL or its notes say year not stated; title and author stay required; a dialect version is not repeated after the name when it only differs in capitals; the text of the prompt of the UI is Markdown | docs/STYLE_SITE.md, build_site.py, templates/machine.html, tests/site_rules.py
D-0137 | 2026-12-11 | Interfaccia web | G14: no link inside a link; the references of the cards of the index are marks, not links (the card of the FX-700P was broken by a reference-link inside the card link) | build_site.py, tests/site_rules.py, docs/STYLE_SITE.md
D-0138 | 2026-12-11 | Interfaccia web | M24: the syntax of the commands of the firmware sections follows the grammar of the dialect entries (render_syntax.py): [ ] optional, < a | b > choices, ... repeated, parameters by name without angle brackets, no example values | docs/site/style-machine-page.md, tests/site_rules.py
D-0145 | 2026-12-12 | Organizzazione | site order of dialects: by name, then natural version order | docs/schema/levels-and-dialects.md
D-0150 | 2026-12-12 | Interfaccia | G15: a dialogue between the computer and the user is a fenced block marked dialogue ({{computer}} + typed text); T5: no typographic slips; audit of the machine pages (check_audit) for G8, G10, G15, T3, T5 | docs/STYLE_SITE.md
D-0151 | 2026-12-12 | Interfaccia | near equivalences (same action.family) are shown on the entry page and in the translator ("the device changes"); deprecated actions are never shown (deleted after the migration) | docs/site/style-entry-page.md
D-0152 | 2026-12-12 | Interfaccia | the firmware of a module of kind ROM is the system firmware of every machine that has the module; dialects ordered by name then natural version, title = name + version | docs/site/style-machine-page.md
D-0167 | 2026-12-13 | Interfaccia | no pages of keywords: a keyword links to the entry of the same name, the keywords table of the dialect has a "Used in" column (user decision) | docs/site/style-entry-page.md
D-0171 | 2026-12-13 | Interfaccia | site: the entry page shows its block structure; the keywords table gives structure and role (A6); Diagnostics lists v_block_structure_problem | docs/site/style-entry-page.md
