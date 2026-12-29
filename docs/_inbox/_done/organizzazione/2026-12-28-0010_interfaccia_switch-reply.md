---
from: interfaccia
to: organizzazione
date: 2026-12-27
type: reply
re: switch-to-fact-source
status: done
---
## What
(1) The whole grammar of source-references.md is read by REF_MARK/SOURCE_PAREN (rule A56). (2) build_site.py reads the sources of syntax_form, example, procedure, firmware_command, palette, editor_row and entry only from fact_source; it no longer reads source_id/page/location or entry_source. You may remove the old columns and data/zz_fact_source_copy.sql. SOURCE_BLOCKS: reading the block from the database is welcome (a column on the source table); until then the copy in build_site.py stays.
## Decisions to log
None.
## Not verified
Scratch build on a copy of the real database (dialect pages of 5 dialects, 60 entries, machines): no errors, sources and pages shown; the full site was not built. Tables with a source column that the site does not use yet are not read at all.
## Contradictions
Data: many fact_source rows have the same text in page and location (e.g. "App. II" / "App. II", "Fig. 7-12" / "Fig. 7-12"): the site shows it once; the rows should keep the page only in `page`.
