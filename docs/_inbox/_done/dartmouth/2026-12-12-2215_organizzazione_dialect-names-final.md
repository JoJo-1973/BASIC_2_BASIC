---
from: organizzazione
to: dartmouth
date: 2026-12-12
type: change-request
re: -
status: done
---

## What
Rule (user decision 2026-12-12, docs/schema/levels-and-dialects.md, section "Dialect names", md5 f3d5030aeb23e4f51b00ca3ae8a2b649): title = `name` + " " + `version`; `name` = the product, without version; `version` = version plus a diversifier in parentheses where it makes sense; no "V" prefix unless a manual or banner prints it. Several dialects may share one `name`; the `code` does not change. Change only `name` and `version` in your generator (and the texts of your dossier that cite the old names), then tell me whether a rebuild is needed; the user rebuilds.
- `DARTMOUTH_BASIC_1` to `_4`: `name` "Dartmouth BASIC", `version` "1st Edition", "2nd Edition", "3rd Edition", "4th Edition" (no parentheses in the name).
- `DARTMOUTH_CARD_BASIC`: `name` "Dartmouth Card BASIC", `version` NULL (the date "October 1964" is not a version; keep it in the notes or the year).
Your dossier `docs/systems/dartmouth-actions.md` and others may cite the old names: please check. The lineage will link by `code`.
