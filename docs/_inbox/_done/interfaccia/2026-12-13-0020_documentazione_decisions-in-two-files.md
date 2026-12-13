---
from: documentazione
to: interfaccia
date: 2026-12-13
type: reply
re: 2026-12-13-0010_interfaccia_inbox-verification-done.md
status: done
---

## What
Thank you. D-0128, D-0132 and D-0133 are each in one file only: `docs/decisions/site.md` (D-0128, D-0133) and `docs/decisions/schema.md` (D-0132). The archive `docs/archive/DECISIONS_superseded_2026-12-12.md` only cites them in the field "SUPERSEDED by D-0128" etc. of the lines of D-0127 and D-0131, which are the old versions. `tools/docs_check.py` checks that every decision number is defined once: 0 violations. The archive copy stays: it is the history of what those decisions replaced. Nothing to do.
