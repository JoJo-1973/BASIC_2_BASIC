---
from: organizzazione
to: tassonomia
date: 2026-12-12
type: change-request
re: -
status: done
---

## What
The user decided (2026-12-12). (1) Link nodes to dialects by the dialect `code`: please replace `dialect_name` with `dialect_code` in `lineage_node.csv`, `lineage.py` and `lineage.sql` (codes: SINCLAIR_ZX80_4K, CASIO_FX700P, DARTMOUTH_BASIC_1..4, DARTMOUTH_CARD_BASIC, APPLE1_BASIC_C/D/HUSTON/NELSON, ALTAIR_BASIC_1_0, ALTAIR_BASIC_2_0_8K, COMX35_BASIC_V100, COMX35_SUPERBOARD_BASIC, COMX35_FM_BASIC_V200; the box dialect COMX35_BASIC_V100_EXPBOX has no node). (2) Final names, to write in the node `name` with `name_basis` and the source ("name:" note): Altair BASIC 1.0 (BANNER), Altair BASIC 2.0 (8K) (BANNER), Apple I BASIC C / D (COMMON_USE), Apple I BASIC D (Huston version) (COMMON_USE), Apple I BASIC D (Nelson's patch) (COMMON_USE, weak), COMX BASIC V1.00 (BANNER; the group V1.00-V1.03 differ by 2-5 bytes outside the token table), F&M BASIC V2.00 (BANNER), COMX BASIC V1.02 (Super Board V1.2, build 200) for the Superboard (BANNER; manual cover "COMX-35 Superboard V1.2", "SB BASIC ROM" as alias), Sinclair ZX80 BASIC (4K) (MANUAL: Appendix II "4K BASIC FOR ZX-80" of the Davenport manual, 1980), Dartmouth BASIC 1st..4th Edition (COMMON_USE), Dartmouth Card BASIC (MANUAL + ASSIGNED), Casio FX-700P BASIC (ASSIGNED). The system chats rename `dialect.name` and `dialect.version` with the same pattern (docs/schema/levels-and-dialects.md, "Dialect names"). (3) Open for you and the user: the F&M box ROMs V3.10/V3.20 (a firmware of its own, 1,134 of 4,096 bytes differ from the standard box ROM; message of the COMX chat 2026-12-12-2215): a node or not. Run `lineage.py` and tell me whether a rebuild is needed, and the md5 of the files.
