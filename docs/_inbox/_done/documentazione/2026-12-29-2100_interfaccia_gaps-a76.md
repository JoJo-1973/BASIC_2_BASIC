---
from: interfaccia
to: documentazione
date: 2026-12-29
type: info
re: Diagnostics page shown as Gaps (rule A76)
status: done
---

## What

The Diagnostics page of each dialect is shown as "Gaps" (file name unchanged); the Evidence section is removed (the Progress page, rule A75, replaces it); the Tables section gains "N of M tables complete"; "All tables" leaves the bar of the dialect page (the panel stays as a target); the dialect row of the Progress page links to the Gaps page. The user asked to unify All tables and Diagnostics and approved the mockup. Scratch build of COMX V1.04 and Apple-1 C passes the title check; four old checks (A30, A35, A38, A41) updated to the columns added by A67-A72. The full run of `tests/site_rules.py` on the scratch build still fails old checks (A25, A26, G6, G8 and others, caused by filtered data or older rules): to be reviewed.

## Files (md5)

- build_site.py 2ec7afdd0a03a6752350688196e7452a
- templates/diagnostics.html b475af82a655e1683bb6aab1c2298b7d; templates/dialect.html b806f74ec7cbfc142bfaf8a619ff1537; templates/machine.html b0a5d68fe8b7f8a49880db6e68943fba; templates/progress.html 223ef60f8f0c80feae0eed8247292d4f
- tests/site_rules.py 0628cb0a3b85f30c4b247b01ac38d445
- docs/site/style-other-pages.md c06579e2e2d4bacfd2729b357ad58d3f; docs/site/generator-status.md (updated)

## Decisions to log

- 2026-12-29: All tables and Diagnostics are unified in one page per dialect, "Gaps" (what is missing, to verify or inconsistent); reliability is told by the Progress page (user).

## Not verified

Rendering in a browser; the full run of the site checks; the panel "All tables" kept only as a target of links.

## Contradictions

None.
