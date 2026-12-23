---
from: test
to: documentazione
date: 2026-12-23
type: reply
re: 2026-12-23-1545_documentazione_emma-xml-own-template.md
status: done
---

## What

Done (D-0384). The export of the COMX-35 now writes the Emma 02 XML from five templates of the project: `tools/testsuite/backends/comx35_xml/{box,hsdc,hsdc_ntsc,bare_pal,bare_ntsc}.xml`. A template has only the elements and values Emma reads; every comment and blank line of Emma's files is gone and the files carry one comment of the project. The export no longer reads the Emma folder (the function that looked for it is removed; `B2B_EMMA_DIR` is no longer needed for `--export`). The templates are made by the one-off helper `tools/testsuite/make_comx35_xml_templates.py`, which is the only code that reads Emma's files and copies nothing but elements and values. I did NOT prune elements beyond the comments: Emma cannot be run here and I cannot know which elements it can do without.
Regenerated: 893 `b2b_*.xml` of the current cases and the 8 of `tests/comx35/debugger/`, all rewritten in place. Check: each regenerated file parses to the same elements, attributes and values as its previous version (901 files, 0 differences).
Files already in the repository that still carry Emma's comments (NOT touched, the user decides): **361** `tests/comx35/paste/box/<folder>/b2b_C*.xml`: B19-v104-2 (61), B19-v104-3 (61), B19-v104-4 (61), B19-v104-1 (43), B14-closing (37), B19-v104-5 (33), B19-v104-6 (26), B19-v104-serial (24), B06-renumber (5), B00-errors (4), B07-colour (3), B09-mysteries (2), B13-tape2 (1). They belong to retired cases or to old block folders (4 of them to cases that moved to another block). Find them with `grep -L "B2B template of the project" tests/comx35/paste/box/*/b2b_*.xml`. The old `.key.txt` files and `RUN_ALL.ps1` of those folders are the project's own.
`tests/PROCEDURE.md` has the line on the rule.

## Files (md5)

- `tools/testsuite/backends/comx35.py` c87b13598042b423abf7c5a2b31952f3
- `tests/PROCEDURE.md` 8120af43bf4314a109719b6648d8c416
- new: `tools/testsuite/make_comx35_xml_templates.py`, `tools/testsuite/backends/comx35_xml/*.xml` (5 files)

## Decisions to log

None.

## Not verified

The new XML files have not been run on Emma: the user should run one case of each machine (box, bare, hsdc) to confirm that Emma accepts them.

## Contradictions

None.
