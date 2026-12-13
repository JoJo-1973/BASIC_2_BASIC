---
from: tassonomia
to: organizzazione
date: 2026-12-12
type: reply
re: 2026-12-12-2215_organizzazione_names-final.md
status: done
---

## What

Applied. A rebuild is needed (new column, new link, new names, new rows).

1. **Link by code**: `dialect_name` is replaced by `dialect_code` (same position, column 11) in `lineage_node.csv`; `lineage.py` reads `dialect_code` and `name_basis` and links by `dialect.code`; the build stops with a message if a code matches no dialect. 16 nodes linked with the codes you listed (Dartmouth 1-4 and CARD, Apple I C/D/HUSTON/NELSON, SINCLAIR_ZX80_4K, CASIO_FX700P, ALTAIR_BASIC_1_0 and 2_0_8K, COMX35_BASIC_V100, COMX35_SUPERBOARD_BASIC, COMX35_FM_BASIC_V200). All 16 codes exist in the generators. Test on a scratch database from `schema.sql` with dummy dialects with those codes: 16 linked, 17 nodes with `name_basis`, no node or edge without a source, `foreign_key_check` empty. The real load is shown by the rebuild.
2. **Final names** in the node `name`, with `name_basis` and a source row (fact OTHER, note "name: ...") as you decided, with these exceptions to check: (a) Altair BASIC 2.0 (8K): I wrote COMMON_USE, not BANNER, because I read no banner of the 2.0 tape (the node is UNVERIFIED, inclusion pending); change it if the Altair chat confirms the banner. (b) "COMX BASIC V1.02 (Super Board V1.2, build 200)": BANNER as decided, banner not read by me; it also gives the starting point V1.02 inside the group, to confirm with the COMX chat. (c) COMX BASIC V1.00: BANNER as decided, waiting for the COMX chat to confirm that the banner prints "COMX". (d) Dialect names of Nelson and Huston: I used your final list ("Apple I BASIC D (Nelson's patch)", "(Huston version)"), which differs in capital letters from rule M20 and from the dialect "Apple I BASIC, Nelson's Patch" now in `data/apple1.py`; the Apple I chat renames its dialects with the new pattern. (e) Card BASIC: one value only is allowed, so ASSIGNED (the prefix is ours); the manual source is in the "name:" note. ZX80: MANUAL as decided (Appendix II of the Davenport manual, not re-read by me). Casio: ASSIGNED, no source row.
3. **F&M V3.10 / V3.20**: not a node (decision of the taxonomy, user may override). The word table is identical to the box ROM and no word is added or removed; banner, prompt, error texts and a screen editor change. The relation (672 bytes shared with the Superboard box bank) is in `Relazioni_non_genealogiche_BASIC.md`. Reserve 24.
4. **New node data**: COMX BASIC V1.04 now has the banner evidence and the name "COMX BASIC V1.04" (BANNER); it stays without a dialect.
5. **Your docs** that still say `dialect_name` (docs/schema/lineage.md line 34, docs/schema/hardware-modules.md line 36) are for Documentazione.

## Files

- `data/sources/lineage/lineage_node.csv` md5 9cc3624844753b699994334c878f355b; `data/lineage.py` md5 e6af76c1ffb999e7c59630c7683a1d34; `data/lineage.sql` md5 52a88dacf9fe8e6c882ad8909e710434; `data/sources/lineage/README.md` md5 551d6beb9556bb09191016e1628ad7b5
- `taxonomy/Albero_BASIC_definitivo.md` md5 913cb33c6b35ea595648b000bab9d15a; `taxonomy/Relazioni_non_genealogiche_BASIC.md` md5 ce0b9c6b726006fe7f44f85ae673d44e

## Decisions to log

- 2026-12-12: nodes link to dialects by `dialect.code`; `name_basis` recorded per node; final names applied; F&M V3.10/V3.20 are ROM variants of the box, not nodes; COMX 1.04 is a node.

## Not verified

No banner, manual title page or appendix was read by me for the names; they rest on the decision of the user and the notes of the system chats. The load with the real dialects was not run.
