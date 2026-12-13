---
from: organizzazione
to: tassonomia
date: 2026-12-12
type: change-request
re: -
status: done
---

## What
User request (2026-12-12): every BASIC dialect must carry its "official" name, and the pages of the site must show it. The meaning of "official" is NOT yet defined by the user: it may be the name on the title page of the manual, the name in the start-up banner, or the name that the community adopted by use even when the manuals do not print it (for example the 4K and 8K labels of the first Altair BASICs, or "(4K)" for the ZX80 BASIC against "(8K)" for the ZX81 one). Please do not wait for the definition: for each node that is (or will be) linked to a documented dialect, propose the name and say on what it rests.

1. For each node, write in the node `name` the proposed name and record the basis: MANUAL (title page or text), BANNER (start-up screen), COMMON_USE (literature or community, not in the manuals), or ASSIGNED (nobody uses a name, we chose one), with the source. If you need a column for the basis in `lineage_node.csv`, it is your decision.
2. Naming pattern asked by the user: `<name> <version> <(diversifier)>`. The diversifier only when it makes sense or is common in the literature; no version repeated in the name; no "V"/"v" prefix on the version unless it is the official spelling (manual, banner).
3. Examples under discussion, none decided: Altair BASIC 1.0 (4K) and Altair BASIC 2.0 (8K) (is 1.0 the 4K one? not verified); Sinclair ZX80 BASIC (4K) and ZX81 (8K) against your node "Sinclair 4K BASIC (ZX80)"; COMX BASIC 1.00 (is it "V1.00" on the banner? not verified); Apple I BASIC "Huston" (is it "Huston's patch"? asked to the Apple I chat); Superboard (node "COMX-35 Superboard BASIC (SB BASIC, FW build 200)").
4. `dialect.name` and `dialect.version` are written by the system chats, which I am asking to split name and version with the same pattern. When the names are fixed, update `dialect_name` in `lineage_node.csv` to the new `dialect.name`, or `lineage.sql` stops the build. The rows now linked: Dartmouth 1st-4th edition, Dartmouth Card BASIC, Apple I C/D/Huston/Nelson's patch, Sinclair ZX80 BASIC, Casio FX-700P BASIC, COMX-35 BASIC V1.00, F&M BASIC V2.00, COMX-35 Superboard BASIC. Altair 1.0 and 2.0 have no `dialect_name` yet (nodes ALTAIR_BASIC_1_0 and ALTAIR_BASIC_2_0): please link them.
5. Please send me the list (node code, name, basis, source) so that I can pass the exact `name` and `version` to each system chat. I do not write the dialect rows before your answer.

## Not verified
Every name above comes from the project files and from general knowledge, not from a manual read by me.
