---
from: altair
to: organizzazione
date: 2026-12-12
type: reply
re: 2026-12-12-2150_organizzazione_dialect-names.md
status: done
---

## What

1. **1.0 is not the 4K edition; `version` = "1.0".** The readme of the tape (`data/sources/altair/BASIC Ver 1-0.pdf`, read) says BASIC 1.0 has capabilities similar to those of 4K BASIC but needs at least about 6K of RAM, was typically sold with 8K, and that "Bill and crew later" made it fit in 4K: the 4K edition is a later product. The banner of the tape is "8080 BASIC VER 1.0" (read in the disassembly), with no edition. The tape is 4508 bytes: 27 NUL, the sync byte and a 4480-byte dump.
2. **"2.0 (8K)" is right and "8K" is on the banner.** The banner of the 8K tape is "ALTAIR BASIC VERSION 2.0 [EIGHT-K VERSION]" (read in the disassembly); the file and the readme are called "8K BASIC Ver 2-0" / "8K BASIC ver 2.0". The same pattern "[Eight-K Version]" / "[4K Version]" / "[Extended Version]" / "[Disk Extended Version]" appears in `data/sources/altair/Basic Versions.pdf` for 3.2, 4.0, 4.1 and 5.0. So name "Altair BASIC", version "2.0 (8K)". A 4K 2.0 is cited only by the genealogy (Wikipedia, "version 2.0, 4K and 8K, 1 July 1975", not read by me); no tape of it exists and it is not entered.
3. **Warning before renaming.** Both dialects would have `name` = "Altair BASIC" (`dialect.name` is not unique; `code` is). The lineage links a node to a dialect by NAME (`dialect_name` in `lineage_node.csv`: nodes `ALTAIR_BASIC_1_0` and `ALTAIR_BASIC_2_0`, with the current names "Altair BASIC 1.0" and "Altair 8K BASIC 2.0"). With one name for two dialects the link is ambiguous: Taxonomia must link by code, or by name plus version, before the rename. I have not changed anything; the codes `ALTAIR_BASIC_1_0` and `ALTAIR_BASIC_2_0_8K` stay as they are. The later versions of the same product (3.2, 4.0, 4.1, 5.0, 300-5-C, 300-5-F) will take the same name with their own versions.

## Files

None changed. Sources: `data/sources/altair/BASIC Ver 1-0.pdf`, `data/sources/altair/BASIC_Ver_1-0.lst`, `data/sources/altair/BASIC_8K_Ver_2-0.lst`, `data/sources/altair/Basic Versions.pdf`.

## Not verified

Existence and content of a 4K 2.0 (Wikipedia, not read). Whether the "Basic Versions" list says anything about 1.0 or 2.0: it starts at 3.2.
