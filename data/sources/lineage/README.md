# Lineage export (phase 0)

Machine-readable export of the BASIC genealogy tree, the node table and the non-genealogical relations,
shaped to match the tables proposed in `Proposta_integrazione_albero_nel_database.md` (C2-C8).
**Nothing here has been merged into the database.** Files: UTF-8, delimiter `;`, header row, text in English.
Source of truth for the Italian originals: `taxonomy/Albero_BASIC_definitivo.md`, `taxonomy/Relazioni_non_genealogiche_BASIC.md` (on disk since 29/11/2026). If they disagree with these CSVs, the tree is wrong until the taxonomy chat reconciles.
These CSVs are the working copy used by the generator `data/lineage.py` and are authoritative for edits since 28/11/2026 (the former copies in the Project docs are obsolete and were removed on 29/11/2026).

## Inclusion criterion (user decision 28/11/2026)
Only versions that show a real evolution of the BASIC dialect enter the taxonomy. Homemade variants of a few bytes
written only to adapt an interpreter to modern implementations of the hardware stay out (example: the Replica 1 /
Pom1 / a1basic.s image, the Pagetable image with 2 bytes changed, DSP $D0F2 -> $D012). A change that alters the
language itself (e.g. Nelson's 68 bytes: HIMEM=/LOMEM= no longer clear the program) stays in.

## Files (counts at 29/11/2026)
| File | Table | Rows |
|---|---|---|
| lineage_family.csv | lineage_family | 23 |
| lineage_node.csv | lineage_node | 301 |
| party.csv | party | 223 |
| lineage_node_party.csv | lineage_node_party | 552 |
| lineage_edge.csv | lineage_edge | 209 |
| lineage_relation.csv | lineage_relation | 39 |
| lineage_group.csv / lineage_group_member.csv | lineage_group(+member) | 1 / 9 |
| lineage_reserve.csv / lineage_reserve_node.csv | lineage_reserve(+node) | 20 / 48 |

All cross references use `code` columns (no numeric ids); the loader assigns ids.

## Conventions
- `lineage_node.code`: uppercase slug of the English name; unique (checked).
- `level`: D=DIALECT, v=VERSION, x=EXTENSION, S=STANDARD (203 verified / 98 unverified; 206 / 17 / 74 / 4).
- `status` VERIFIED only when the source was actually read (date in `verified_on`); otherwise UNVERIFIED. Gemini material is not a source.
- `dialect_code`: the `dialect.code` of the documented dialect linked to the node (16 nodes: Dartmouth x4, Card BASIC, ZX80, FX-700P, Apple I C, D, Huston and Nelson's patch, Altair 1.0 and 2.0, COMX BASIC V1.00, F&M BASIC V2.00, Superboard); empty otherwise. The link is by code, not by name (decision of 2026-12-12), so a rename of a dialect never breaks it.
- `name_basis` (last column): why the node `name` is what it is: MANUAL, BANNER, COMMON_USE or ASSIGNED; the source of the name is a row of `lineage_node_source.csv` with fact OTHER and a note starting `name:` (none for ASSIGNED without a source).
- Years: `year_from`/`year_to` only for plain years; any other wording is in `year_text`.
- `party`: `P_` = person, `O_` = organization. Variant spellings merged (e.g. Apple Computer -> Apple, Atari Inc. -> Atari, Acorn Computers -> Acorn).
  Renamed owners stay separate parties (DEC, Compaq, Hewlett-Packard, Agilent, Keysight); chains of ownership are several PRODUCER rows ordered by `position`, with a note.
  `lineage_node_party.notes` holds the role or ownership remark that was in braces in the working data.
- `lineage_edge`: `kind` is DESCENT unless the tree states otherwise (VERSION 24, PORT 6, REWRITE 1, LICENSED 1); status VERIFIED 118 / UNVERIFIED 65 / DOUBT 26. Validated: all endpoints exist, no duplicate edge, no cycle.
- `lineage_relation`: INFLUENCE and CONFORMS_TO are directed (a -> b); COMPATIBLE, SAME_HARDWARE, HOMONYM are symmetric and stored once with `node_a_code < node_b_code`.

## Changes to the Italian files made together with this export
- Casio: merged into the single node "Casio FX-700P / PB-100 BASIC" (user decision 27/11/2026); PB-500/FX-730P/FX-750P stays separate.
- Dartmouth: one node per edition (1st-7th), as in the database and the tree.
- Family fixed in the CSV to agree with the tree: Philips P2000, Laser 128, GS-BASIC, Hitachi Basic Master, Canon CX-1, AlphaBasic.
- ZX80 producer: Science of Cambridge Ltd (renamed Sinclair Computers Nov 1980, Sinclair Research Mar 1981), after the database's source.
- Card BASIC developers: Kemeny and Kurtz (October 1964 manual, read by the database chat).
- petcat-only extensions (29 nodes) attached to Commodore BASIC 2.0 (7.1 extension: to 7.0) as UNVERIFIED DESCENT.
- 29/11/2026: Altair BASIC 1.0 (verified on the tape) and 2.0 (unverified) added as VERSION nodes under Altair BASIC; notes of the Apple I C, D, Huston and Nelson nodes extended after the byte comparison of the chat "Apple I".

## Open points
- 69 nodes have no descent edge (isolated roots or tree-only mentions). Notably Tiny BASIC Design Note has no arrows to its implementations in the tree.
- Dartmouth -> HP Time-Shared BASIC is recorded as INFLUENCE, not descent.
- Structured sources per fact (C9): migrated on 29/11/2026 for every VERIFIED node and edge (466 node rows, 128 edge rows, 135 new sources; `source_note` stays as the original free text). `lineage.py` reads three optional files:
  - `sources.csv`: code;title;author;publisher;year;kind;url;notes;existing_source_id (optional: a source already in the database, no new row). A source with a URL carries `Retrieved on: YYYY-MM-DD` in notes; the 81 rows that existed before 2026-12-27 have the placeholder date 2026-12-01; new sources get the real date. New rows get ids 900001+ in file order (SOURCE_ID in data/lineage.py; 500000+ belongs to data/comx35.py).
  - `lineage_node_source.csv`: node_code;source_code;fact;page;location;notes. `page` is the printed page number only (no "p."); everything else (ch., sec., App., Tab., Fig., @) goes in `location`. `fact` is EXISTENCE, YEAR, AUTHOR, PRODUCER or OTHER; OTHER needs a note saying which fact.
  - `lineage_edge_source.csv`: parent_code;child_code;source_code;page;location;notes (no fact: the edge `kind` says the relation).
  - UNVERIFIED nodes get no rows. Weak rows are marked by placeholder sources: `S_TREE_ONLY` (the note cites only the tree), `S_WEB_SEARCH_ONLY` (\"web search\") and `S_WP_UNSPECIFIED` (\"Wikipedia\", page not named). They need a real source.
  - The first rows were generated by a one-off migration script that is no longer kept. Rows added later are written by hand. Progress: views `v_lineage_node_no_source` and `v_lineage_edge_no_source` (VERIFIED rows without a structured source).
- Reserves 1-20 are unresolved (`resolved` = 0).
- Altair BASIC: the other versions (3.x, 4.x, 5.0, 300-5-C/F, Timesharing, 680) wait for the analysis of the dumps (chat "Altair").
