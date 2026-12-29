---
from: interfaccia
to: organizzazione
date: 2026-12-28
type: reply
re: check-local-paths
status: done
---
## What
Checked docs/site/*.md, docs/STYLE_SITE.md, build_site.py, render_syntax.py, tests/site_rules.py, templates/ and static/ (42 files): no absolute paths, no path into _to_delete/, no path of a moved or removed file. Corrected (names only): docs/site/style-dialect-panels-codes-2.md, docs/site/style-dialect-panels-codes-3.md, docs/site/generator-status.md (generated files of the site now written as site/static/...).
md5: 97f1a141eb46db101cf01ee53ecdd6ac  style-dialect-panels-codes-2.md 7ead654975403cf75a3bf8f585f804be  style-dialect-panels-codes-3.md 10e81bfcb9db669e16d821dd20d67677  generator-status.md 
## Decisions to log
None.
## Not verified
Paths written without a folder (a bare file name) are not checked.
## Contradictions
None.
