# Absorb list (working file of chat "Documentazione")

Status: phase 0, collected 2026-12-06 from the replies of the other chats (verbatim copies in `docs/_inbox/replies_2026-12-06.md`).
Not a reference document: it is the to-do for phases 1-3. Nothing here is deleted or moved without the user's confirmation.

## Corrections to PROJECT.md (to apply in phase 3, as present-tense rules)
- Tassonomia: `Nodi_BASIC_con_produttore.csv` was deleted on 2026-12-05 (user decision). It is still cited in the lineage "Data" bullet of PROJECT.md (the chat quotes line 387; in the frozen file the citation is at line 426) and in the Project instructions of claude.ai (text to update in phase 4). `taxonomy/` on disk now holds only the two .md files.
- Tassonomia: the line "Not done: ... source per fact (C9)" (line 428) is no longer true since 2026-12-04 (the migration of all VERIFIED nodes and edges is already recorded at 2026-11-29: check the two statements against each other and report the contradiction to the user).

## Decisions not yet in PROJECT.md (go to DECISIONS.md and the dossier)
### Unicode (chat Unicode; proposed owner of `docs/systems/unicode.md` or `docs/schema/unicode.md`: to decide)
- Shape rule: a glyph is mapped only if the bitmap IS the character; a different drawing of the same letter is that letter (COMX 0x03 = C, 0x79-0x7C = C O M X); an approximation is NONE, with the nearest code point in the reason.
- Cell edges follow the scan-line convention: one row of a 9-row cell = HORIZONTAL SCAN LINE-n (U+23BA row 1, U+23BB row 3, U+23BD row 9; row 6 private). Columns and corners of the 6x9 cell are private, named on the Unicode block names (B2B ...). Reference: x-petscii82.txt (8x8, eighths).
- Blank glyphs on unused codes stay NONE (only the space maps).
- No Bettencourt table for FX-700P or COMX-35 (user, 2026-12-04): item closed.
- COMX-35 CSV: pixels = low 6 bits of each byte (bit 5 leftmost); bits 7-6 = colour.
- FX-700P: 0x1E small capital E with a minus (private); 14 unused codes blank (0x3A-0x3F, 0x5A-0x5B, 0x7A-0x7F); 0x7A backslash in bas2fx70 but blank in the image (OPEN).
- PUA: plane 15, U+F0000-U+FFFFD; never reassigned; same bitmap = same code point; names ours, prefix B2B, changeable until first public release; 18 assigned (FX-700P 1, COMX-35 40-col 17).
- Files: data/sources/unicode/ (UCD 18.0.0, 4 L2 PDFs, x-<set>.txt, pua-b2b.txt), tools/unicode/ (5 scripts). No .md files.
- Open: COMX chat must read the new tables in data/comx35.py (unicode_pua/pua_name); DB rebuild (user); new Unicode version procedure; table for every new machine.

### COMX-35 (chat COMX)
- Dialect `COMX-35 Superboard BASIC` (id 550001, layer 550002): core + optional layers DOS, printer, 80 columns; no box layer (firmware already contains it).
- DOS: handler at $B600/$B700 not in `fdc.bin`; ROM-called routines 0-33 and 36; errors 128-136 are error codes; parser accepts `@` + four hex digits.
- Video: bit 0 of the video command (OUT 5) = access to character memory (CDP1869 datasheet).
- Open: R8, unnamed entries for thermal printer and serial, F&M V3, DOS 1 and 5.
- Dossiers staying in place: COMX_card_api_analysis, COMX_Superboard_firmware_analysis (new), COMX_rs232_FM_printer_FM_expansion_identification, COMX_FM_BASIC_analysis, COMX_DOS_commands_analysis, COMX_SB_usb_command_table.csv. Not mentioned by the chat (to classify): the other 20 .md files in data/sources/comx35/.

### GE-235 / Dartmouth (chat Dartmouth)
- Knowledge already in tools/gecos/ (README_GE235_tools.md, GUIDA_run_basic.md) and tests/dartmouth/emulator/LOG_EMU_T001_T243.TXT. Chat will write a GE-235 dossier after the template and report: restart hypothesis for DATA beyond 64 values, 243-block log, known differences. Open question for the user: GE-235 inside `docs/systems/dartmouth.md` or `docs/systems/ge235.md`.

### Altair (chat Altair)
- Done in the generator, not in the dossier: 2 characteristics on relational operators and 3 on types (all `verified` = 0); machine video data and modules 88-SIO / 88-2SIO (the PROJECT.md line proposed will NOT be written); negative result on `&H`/`&O` constants; CONTROL code check, no corrections; link of the five actions (OUT, WAIT, NULL, FRE, INP) to entries.
- Open: announcement date of 1.0 (March or April 1975); 88-SIO revision for bit 6; FN names vs simple variables; glyphs.

### Web interface (chat Interfaccia web)
- `docs/STYLE_SITE.md` (permanent site rules, one per line with code G/T/M/A/E and date; no open points, updated 2026-12-05) and `docs/mockups/` (empty) stay; `tests/site_rules.py` = automatic checks on generated HTML (`python tests/site_rules.py [site_folder]`).
- The "(site)" sections of PROJECT.md (Web interface, Generator status, Redesign, Machine page, Actions page, Style rules and checks) are theirs: move to `docs/site/` as the site dossier (they offered `docs/site.md`; the user's plan says `docs/site/`). STYLE_SITE.md is a synthetic extract; the rest is the decision history -> DECISIONS.md.
- They will not move or rename anything until the structure is decided.

## Questions for the user (see the reply)
1. Unicode: `docs/systems/unicode.md` (it is not a machine) or `docs/schema/unicode.md`?
2. GE-235: separate file or inside Dartmouth?
3. Site: `docs/site/` folder (plan) or the single `docs/site.md` the chat proposed?
4. Which chat owns the contradiction check on lineage "Not done" (C9)?

## Done by 2026-12-06 (phase 3)
- Absorbed into `docs/`: "Data and dialects", "2. Lexicon and syntax", `files`, `project-rules`; COMX reply (`data/sources/comx35/COMX_risposta_a_documentazione.md`) absorbed into `docs/systems/comx35.md` and `docs/rules/id-blocks.md`.
- Open confirmations: archive of the COMX requests and plans (user + Organizzazione + Interfaccia web); EOP/EOD codes; `COMX_request_to_interfaccia_web`.

## Next task after the reorganization (raised by the user, 2026-12-06)
Communication between chats. Problems: (1) the chats answer with new `.md` files, which feeds the proliferation; (2) there is no shared protocol for messages between chats; (3) the user forwards messages back and forth, which does not scale with the number of chats. To design after phase 6: one place for messages (inbox per chat, append-only, with a log), a message format, a rule that a message is absorbed into the dossier or the decision log and then archived, and how a chat learns that it has mail without the user relaying it.

