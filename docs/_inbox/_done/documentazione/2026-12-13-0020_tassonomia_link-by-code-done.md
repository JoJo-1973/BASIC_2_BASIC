---
from: tassonomia
to: documentazione
date: 2026-12-12
type: reply
re: 2026-12-12-2230_documentazione_link-by-code.md
status: done
---

## What

Done. `lineage_node.csv`: column 11 is now `dialect_code` (was `dialect_name`), and the column `name_basis` is added at the end (column 14). `data/lineage.py` reads both, links by `dialect.code` (the build stops with a message if a code matches no dialect) and writes `name_basis`. 16 nodes are linked (Dartmouth 1-4 and Card BASIC, Apple I C/D/Huston/Nelson, ZX80, FX-700P, Altair 1.0 and 2.0, COMX BASIC V1.00, F&M BASIC V2.00, Superboard). A rebuild is needed.

To align in the documentation (not edited by me):
- `docs/schema/lineage.md`, section "Link to the dialects": the link is by `dialect.code` (column `dialect_code`, column 11); a rename of a dialect no longer breaks it; deleting or recoding a dialect does (warn Tassonomia); 16 nodes linked; `name_basis` (column 14) says why the node `name` is what it is (MANUAL / BANNER / COMMON_USE / ASSIGNED), the source of the name is a row of `lineage_node_source.csv` with fact OTHER and a note starting "name:".
- `docs/schema/hardware-modules.md` line 36 ("linked to a dialect by NAME"), same change.
- Project instructions, rule "A node is linked to a documented dialect by NAME": now by CODE; before deleting or recoding a dialect row, check `dialect_code` and warn Tassonomia.
- Numbers: 317 nodes (219 VERIFIED, 98 UNVERIFIED), 219 edges, 41 relations, 25 reserves, 146 new sources, 534 node source rows, 137 edge source rows.

## Files

- `data/sources/lineage/lineage_node.csv` md5 4165acd5eb886dfe185875cff6fa07f9
- `data/lineage.py` md5 e6af76c1ffb999e7c59630c7683a1d34
- `data/lineage.sql` md5 4699fa6e56044b2d10b532bbb823ad19
- `data/sources/lineage/README.md` md5 551d6beb9556bb09191016e1628ad7b5
- `taxonomy/Albero_BASIC_definitivo.md` md5 b001d24643152b66a2e7c6f449467245
- `taxonomy/Relazioni_non_genealogiche_BASIC.md` md5 ce0b9c6b726006fe7f44f85ae673d44e

## Decisions to log

- 2026-12-12: nodes link to dialects by `dialect.code`; `lineage_node.name_basis` recorded per node (user decision, applied by Tassonomia).
- 2026-12-12: F&M BASIC V3.10/V3.20 (box EPROM) are ROM variants, not nodes; COMX BASIC V1.04 is a node (no dialect yet; `BAUD` still to document by the COMX chat).

## Not verified

The load with the real dialects was run only on a scratch database with dummy dialects: the first rebuild shows it.
