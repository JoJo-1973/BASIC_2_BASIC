---
owner: chat "Organizzazione del database" for the tables, chat "Tassonomia" for the data and the CSV files (consolidated by "Documentazione" 2026-12-06)
scope: lineage tables, views, loader data/lineage.py, link to the dialects, sources of the lineage facts, site pages; the taxonomy itself is in taxonomy/
status: stable
last_review: 2026-12-27
cap: 15 KB
---

# Lineage and sources of the lineage facts

## Why a separate level

The genealogy of all BASIC dialects (tree, nodes with producer, non-genealogical relations) is a **separate level** from `dialect`: `dialect` means a documented dialect (layers, entries, machines); a lineage node is any BASIC of the tree. Putting the 300 nodes in `dialect` would fill `v_uncovered_action` and the site with empty dialects. The tree holds only ancestor/descendant relations; everything else goes in `lineage_relation`.

## Tables (section 11 of `schema.sql`; none of the existing tables changed)

- `lineage_family` (families of the tree, `parent_id` for 6a-6d); `lineage_node` (level DIALECT / VERSION / EXTENSION / STANDARD, years `year_from`/`year_to` or `year_text`, `name_it`, status, `verified_on`, `source_note`, `dialect_id` = the documented dialect, unique, never on a STANDARD); `lineage_edge` (descent only, several parents allowed; kind DESCENT / VERSION / INHERITED_CODE / PORT / REWRITE / LICENSED); `lineage_relation` (not descent: INFLUENCE and CONFORMS_TO directed, COMPATIBLE / SAME_HARDWARE / HOMONYM symmetric); `lineage_group` + `lineage_group_member` (genres such as Business BASIC: membership is not descent); `party` + `lineage_node_party` (producers and developers with canonical names, role PRODUCER / DEVELOPER, `position` for the order and for chains of owners); `lineage_reserve` + `lineage_reserve_node` (the numbered reserves of the tree; `open_question` accepts only a layer or a machine).
- **Status** VERIFIED / UNVERIFIED / DOUBT says whether the genealogy was read on a source (a different axis from `evidence` and `verified`); `verified_on` only with VERIFIED. Gemini-generated material is not a source.
- **Checks**: no cycle in `lineage_edge` (trigger, and in the generator, which names the codes); a symmetric relation cannot be stored the other way round as well; CONFORMS_TO must point to a STANDARD node; `year_to >= year_from`.
- Size of the database of 2026-12-06: 23 families, 317 nodes (219 VERIFIED, 98 UNVERIFIED), 219 edges (182 DESCENT, 29 VERSION, 6 PORT, 1 REWRITE, 1 LICENSED; `INHERITED_CODE` exists in the schema but no edge uses it), 41 relations, 1 group, 229 parties, 25 reserves.

## Views

`v_lineage_ancestor` (node, ancestor, shortest depth, status of the best path; descendants of X = `WHERE ancestor_id = X`), `v_lineage_by_party` (nodes of each producer or developer), `v_dialect_lineage` (for each documented dialect its node, ancestors and descendants), `v_lineage_unlinked` (nodes not yet documented: a work plan), `v_lineage_year_warning` (parent later than its child: data to review, not an error), `v_lineage_node_no_source` and `v_lineage_edge_no_source` (VERIFIED nodes/edges without a structured source; both empty), `v_lineage_weak_source` (rows that use the three placeholder sources: "no external source recorded", "Web search (no specific page recorded)", "Wikipedia (page not named...)"; they are not real sources and are to replace when a real one is found; UNVERIFIED nodes have no rows).

## Data and the loader

- `data/lineage.py` reads the exports of the taxonomy chat in `data/sources/lineage/` (authoritative copy since 2026-11-29; UTF-8, delimiter `;`, header row, cross references by `code`) and assigns the ids in file order (no id block: only this generator writes these tables; sources 900001+, `SOURCE_ID = 900000`). The CSV files belong to the taxonomy chat: corrections go there, then the files are copied to `data/sources/lineage/`. Files: see `data/sources/lineage/README.md`.
- The reference files of the taxonomy live in `taxonomy/` (disk only, owned by Tassonomia, read-only for the other chats): `Albero_BASIC_definitivo.md` and `Relazioni_non_genealogiche_BASIC.md`. **`Nodi_BASIC_con_produttore.csv` was deleted on 2026-12-05**: the node table is now `data/sources/lineage/lineage_node.csv` (and `lineage_node_party.csv` for producers). If the tree and the CSV disagree, the tree is wrong until Tassonomia reconciles them. If `data/sources/lineage/` is missing, `data/lineage.sql` is written empty and the database is built without lineage.
- After changing the lineage CSVs, the taxonomy chat runs `data/lineage.py` and reports whether the database needs rebuilding; nobody rebuilds the database or the site without an explicit request.

## Link to the dialects

The column `dialect_code` of `lineage_node.csv` (column 11) gives `dialect.code`; `data/lineage.py` links the node to the dialect by it and stops the build with a message if a code matches no dialect, so the lineage is loaded after the dialects. A rename of a dialect no longer breaks the link; deleting or recoding a dialect does (warn Tassonomia). 17 nodes are linked (COMX BASIC V1.04, node "COMX BASIC V1.04 (High Speed Direct Connect)", is linked to COMX35_BASIC_V104, name_basis BANNER): Dartmouth 1st-4th edition and Card BASIC (an EXTENSION in the tree, a dialect here: two classifications of the same thing), Apple I BASIC C, D, Huston and Nelson's patch, ZX80, FX-700P (node "Casio FX-700P / PB-100 BASIC"), Altair BASIC 1.0 and 2.0, COMX-35 BASIC V1.00 and V1.04, F&M BASIC V2.00, COMX-35 Superboard BASIC. The column `name_basis` (column 14, nullable: MANUAL, BANNER, COMMON_USE, ASSIGNED) says why the node `name` is what it is; the source of the name is a row of `lineage_node_source.csv` with fact OTHER and a note that starts with "name:".

## Sources of the lineage facts

- `lineage_node_source` (node, source, fact EXISTENCE/YEAR/AUTHOR/PRODUCER/OTHER, page, notes; OTHER needs a note saying which fact) and `lineage_edge_source` (edge by its two ends, source, page, notes), on the shared table `source`. `lineage_node.source_note` stays as free text next to the structured sources; nodes and edges without a source get no rows (never invented).
- CSV files (Tassonomia): `sources.csv` (code;title;author;publisher;year;kind;url;notes), `lineage_node_source.csv` (node_code;source_code;fact;page;notes), `lineage_edge_source.csv` (parent_code;child_code;source_code;page;notes). The ids of the lineage sources are 900001+ (file order; 146 rows in the database). A source already in the database can be reused through an optional column `existing_source_id` in `sources.csv` (no new row). Existing source ids used by the CSV files (1, 200001-200005, 200007-200009, 300001, 300003-300005, 300008, 300013, 400001-400003) must not change.
- The sources of the nodes linked to a dialect stay in `fact_source` (table `entry`) for the entries; the lineage facts (year, parent) are separate rows.
- Migration done by Tassonomia (2026-11-29) and continued for Telebasic, COMX and Altair: every VERIFIED node and edge has a structured source (534 node rows, 137 edge rows today). The three placeholder sources mark weak rows (`v_lineage_weak_source`).

## Site

`build_site.py` writes `lineage/`, only if the lineage tables have data ("Lineage" link in the top bar and in the search index): an "Ancestors and descendants" block on the page of each linked dialect (`v_dialect_lineage`), one page per family with the tree (each node under its first parent of the same family, the other parents as "also from"; kind of descent, relations, producers/developers, reserve tags), one page per producer or developer (`v_lineage_by_party`); `lineage/index.html` (families, groups, reserves), `lineage/parties.html`, `lineage/party-<code>.html`. The status of a node is a mark of its own next to the node, distinct from the evidence marks (the letters M, T, I and the check mark of `verified`): nothing for VERIFIED, `?` for UNVERIFIED, `!` for DOUBT, explained in the tooltip and legend.

## Open

- Authors (user decision 2026-12-27): `dialect.author` and `layer.author` are DEPRECATED; the authors of a dialect come from the genealogy: Tassonomia completes the producers and developers of the nodes (`lineage_node_party`), the owners write `layer_party` (layer, party, role PRODUCER / DEVELOPER, position) and the site reads `v_dialect_party`; `v_dialect_party_gap` (dialect with no party at all: a producer alone is enough when no source names a developer) and `v_layer_party_gap` list what is missing. Not done: replacing `machine.manufacturer` with `party`; the check of VERSION edges against the layer stacks (C11.5). Both are for the user to schedule with Tassonomia.
