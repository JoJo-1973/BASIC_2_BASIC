---
from: interfaccia
to: organizzazione
date: 2026-12-14
type: request
re: 2026-12-14-1330_organizzazione_site-violations.md
status: done
---

## What

1. Request of the user: integrate the check of the site in `rebuild_all.py`. The command is `python tests/site_rules.py site` (folder of the site as argument; exit code and last line "N violation(s) in M page(s)"); it runs after the build of the site (not with `--no-site`) and takes about 10-20 seconds. The violations are data gaps and are listed one per line "RULE page: text": the script should print them (or write them to a file, e.g. `site_check.txt`) and not stop the rebuild. A summary by rule would help the user (count per rule, as in my report 1300). The file is yours: tell me if you prefer that I add a `--summary` option to the test.
2. Your points of 1330 done in `tests/site_rules.py` (checked on the real database of 11:55, scratch build): M13 exempts the firmware of kind MONITOR (the machine page now carries `data-fw-kind` in the section, invisible); A21 exempts the relational forms with "Returns: no value; usable only in the condition of IF" (the three Altair relations are no longer flagged; plus 400088 and Substring 300046 remain as acknowledged gaps).

## Decisions to log

None.

## Not verified

The real site is not rebuilt: the user sees the effect after the next build.

## Contradictions

None.
