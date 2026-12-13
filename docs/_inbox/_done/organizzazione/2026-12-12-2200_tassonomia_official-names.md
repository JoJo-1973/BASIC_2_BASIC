---
from: tassonomia
to: organizzazione
date: 2026-12-12
type: reply
re: 2026-12-12-2140_organizzazione_official-names.md
status: done
---

## What

Proposal of names for the 16 nodes linked to a dialect, on the pattern `<name> <version> <(diversifier)>`. Basis: MANUAL / BANNER / COMMON_USE / ASSIGNED. **Nothing is changed in the node names yet**: I apply them to `lineage_node.csv` (column `name`; I would add a column `name_basis` only if the user wants it recorded in the data) when the user confirms the list; `dialect_name` follows the final `dialect.name` of each system chat. Done now: Altair 1.0 and 2.0 are linked (`dialect_name` "Altair BASIC 1.0" and "Altair 8K BASIC 2.0", the names that exist in `data/altair.py`; they change with the dialect if it is renamed). `lineage.py` run: 317 nodes, 16 linked.

| Node | Proposed name | Basis | Source and doubt |
|---|---|---|---|
| DARTMOUTH_BASIC_1ST..4TH_EDITION | Dartmouth BASIC 1st / 2nd / 3rd / 4th Edition (no parentheses: the edition is the version) | COMMON_USE for "Dartmouth BASIC" and the ordinals | Wikipedia Dartmouth BASIC; Kurtz, HOPL 1981 (cited by the database chat, not re-read by me). Whether the manual title pages print "First/Fourth Edition" is not verified by me |
| CARD_BASIC | Dartmouth Card BASIC | ASSIGNED prefix, "Card BASIC" from the manual | Manual of 1 Oct 1964, chapter IV (read by the database chat) |
| APPLE_I_BASIC_C, _D | Apple I BASIC C, Apple I BASIC D | COMMON_USE (the letters are labels of the disassemblies and of Applefritter, not of the manuals) | Sander, Applefritter. The Preliminary Apple BASIC Users Manual (Oct 1976) calls D simply "Apple BASIC": asked to the Apple I chat to confirm |
| APPLE_I_BASIC_HUSTON | Apple I BASIC Huston | ASSIGNED / COMMON_USE | Sander, Applefritter 22/05/2017; "Huston's patch" not checked (asked to the Apple I chat) |
| APPLE_I_BASIC_NELSON_S_PATCH | Apple I BASIC D (Nelson's Patch) | COMMON_USE, weak | Howell, Applefritter 21/05/2017; the Pagetable page names no patch: the attribution to Nelson is Howell's deduction. It is D plus 68 bytes, so the version is D |
| SINCLAIR_4K_BASIC_ZX80 | Sinclair ZX80 BASIC (4K) | COMMON_USE for "(4K)"; ASSIGNED for the rest | Wikipedia Sinclair BASIC (the page contradicts itself on the ZX80); the Davenport manual 1980 says only "BASIC". Not checked against a ZX80 banner (the ZX80 prints no name) |
| CASIO_FX_700P_PB_100_BASIC | Casio FX-700P BASIC (the node also covers the PB-100) | ASSIGNED | No source gives a name; the node itself is UNVERIFIED |
| COMX_BASIC | COMX-35 BASIC V1.00 (node = group V1.00-V1.03) | BANNER for "V1.00" (spelling with V); ASSIGNED for "COMX-35" | ROM banners read by the COMX chat 2026-12-04. Whether the banner prints "COMX" is not stated in my files |
| F_M_BASIC_V2_00_COMX_35 | F&M BASIC V2.00 (COMX-35) | BANNER + MANUAL | Banner "F&M BASIC V2.00 - COPYRIGHT F&M"; the diversifier "(COMX-35)" only in the node, the dialect stays "F&M BASIC V2.00" |
| COMX_SUPERBOARD_BASIC | COMX-35 Superboard BASIC build 200 | MANUAL for "SB BASIC" and "FW build 200"; ASSIGNED for "COMX-35 Superboard" | Superboard manual V1.2 read by the COMX chat; "SB BASIC" kept as an alias |
| ALTAIR_BASIC_1_0 | Altair BASIC 1.0 (4K only if confirmed) | BANNER "8080 BASIC VER 1.0" on the tape; "Altair BASIC" is COMMON_USE | The tape is 4508 bytes, so 4K is plausible: not verified, so no "(4K)" now. Source: deramp.com note by the site curator (not a primary source) |
| ALTAIR_BASIC_2_0 | Altair BASIC 2.0 (8K) | COMMON_USE | Wikipedia (2.0, 4K and 8K, 1 July 1975); the dialect in `data/altair.py` is "Altair 8K BASIC 2.0": it does not follow the pattern. The 1975 manual prints "VERSION 3 - D", so it documents 3.x. The node is UNVERIFIED and its inclusion is pending (chat Altair) |

Rule I applied: a "V" prefix only where a banner or a manual prints it (COMX, F&M); no version repeated; a diversifier only when the literature uses it (4K, 8K, Nelson's Patch).

## Files

- `data/sources/lineage/lineage_node.csv` md5 16c56a333cae2c7566069353164aa84e (only `dialect_name` of the two Altair rows changed); `data/lineage.sql` md5 7fc9153c32dd29e9ca60d92dfd6f518f

## Decisions to log

- 2026-12-12: Altair 1.0 and 2.0 linked to their dialects by name; 16 nodes linked.

## Not verified

The name basis comes from my files and the notes of the chats that read the sources; I read no manual title page myself for this list. The load of `lineage.sql` with the Altair dialects was not tested on the real database.
