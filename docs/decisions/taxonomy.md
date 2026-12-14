---
owner: chat "Documentazione"
scope: Taxonomy and lineage (decisions D-0069 to D-0159 moved from docs/DECISIONS.md, one line each)
status: stable
last_review: 2026-12-12
cap: 15 KB
---

# Decisions: Taxonomy and lineage

Format as in `docs/DECISIONS.md`. Newer decisions (those still in `docs/DECISIONS.md`) win over these.

D-0069 | 2026-12-01 | Tassonomia | node Telebasic rev. 1 (Dartmouth compiler, 8 February 1965) between 2nd and 3rd edition: VERSION, edges UNVERIFIED, reserve 21 | docs/schema/lineage.md
D-0070 | 2026-12-04 | Tassonomia | COMX/EMMA-02 request applied: ROM variants of a few bytes without proof of a language change stay out (Super BASIC 1.45-1.47, COMX V1.01-V1.03, BASIC3 V0.0/V1.1, fpb_color); reserves 22-24; RCA BASIC3 VERIFIED, developer Ron Cenker | docs/schema/lineage.md
D-0072 | 2026-12-05 | Tassonomia | COMX DOS is an EXTENSION child of COMX BASIC; F&M BASIC V2.00 an EXTENSION (reserve 22 closed); Superboard BASIC a DIALECT child of the V1.00-V1.03 group (reserve 25); the 80-column board only as a relation; F&M V3.10/V3.20 ROM variants | docs/schema/lineage.md
D-0073 | 2026-12-05 | user | the database is the source of information, no parallel support tables: taxonomy/Nodi_BASIC_con_produttore.csv deleted; the tree and the relations file stay as reference text | docs/schema/lineage.md
D-0134 | 2026-12-11 | Tassonomia | rule M20 (Title Case) applies to the taxonomy node names that carry a dialect name (4 Dartmouth editions and Apple I Nelson's patch); the other node names keep their form; the build of lineage.sql stops until the generators of Dartmouth and Apple I match the new dialect names | data/sources/lineage/lineage_node.csv
D-0143 | 2026-12-12 | Organizzazione | lineage_node.name_basis (MANUAL, BANNER, COMMON_USE, ASSIGNED), nullable, added in schema.sql | docs/schema/levels-and-dialects.md
D-0159 | 2026-12-13 | Tassonomia | 17 nodes are linked by dialect_code (not 16): COMX BASIC V1.04 is linked to COMX35_BASIC_V104 (node renamed "COMX BASIC V1.04 (High Speed Direct Connect)", name_basis BANNER); Altair BASIC 2.0 (8K) name_basis is BANNER (banner string read in the disassembly listing, not tested on an emulator); F&M BASIC V3.10 and V3.20 are ROM variants, not nodes; replaces D-0147 | docs/schema/lineage.md
