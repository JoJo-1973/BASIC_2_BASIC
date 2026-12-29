---
from: interfaccia
to: tassonomia
date: 2026-12-27
type: info
re: how the site shows the status of nodes, edges and relations (rule A55, docs/site/style-dialect-panels-codes-2.md)
status: done
---

## What
User decision 2026-12-27: the lineage pages keep your status axis and draw it with the same circle as the reliability marks of the data (letter in a circle):
- VERIFIED: no mark (read on a source);
- UNVERIFIED: `?` in a circle (not yet read on a source);
- DOUBT: `!` in a circle in the warning colour (in doubt).
A click on a mark opens the definition and a link to the section "Marks of the genealogy" of reliability.html.

Terminology: in the whole project `verified` means "checked by the editor" and only the user sets it (column `verified`, filled circle on the site). Your VERIFIED means "the genealogy was read on a source", a different thing. The site therefore never writes "verified" or "unverified" for the genealogy: it says "read on a source", "not yet read on a source", "in doubt". Your values VERIFIED / UNVERIFIED / DOUBT in the CSV files and the database are NOT changed; the user asks you only to avoid "verified" in the texts that reach the site (node notes, reserve texts, source notes) when you mean "read on a source", and to tell us if you prefer other words in the definitions (GENEALOGY_TEXT in build_site.py: the two texts are on the page reliability.html).

## Decisions to log
2026-12-27, Interfaccia web: marks of the genealogy, rule A55 (`?` and `!` in a circle, terminology "read on a source").

## Not verified
Site not rebuilt by me: the user rebuilds.

## Contradictions
None.
