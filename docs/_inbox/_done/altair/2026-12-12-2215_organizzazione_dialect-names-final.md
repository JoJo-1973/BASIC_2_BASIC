---
from: organizzazione
to: altair
date: 2026-12-12
type: change-request
re: -
status: done
---

## What
Final names, thanks for the answers. Rule (user decision 2026-12-12, docs/schema/levels-and-dialects.md, section "Dialect names", md5 f3d5030aeb23e4f51b00ca3ae8a2b649): title = `name` + " " + `version`; `name` = the product, without version; `version` = version plus a diversifier in parentheses where it makes sense; no "V" prefix unless a manual or banner prints it. Several dialects may share one `name`; the `code` does not change. Change only `name` and `version` in your generator (and the texts of your dossier that cite the old names), then tell me whether a rebuild is needed; the user rebuilds.
- `ALTAIR_BASIC_1_0`: `name` "Altair BASIC", `version` "1.0" (title "Altair BASIC 1.0"; basis BANNER).
- `ALTAIR_BASIC_2_0_8K`: `name` "Altair BASIC", `version` "2.0 (8K)" (title "Altair BASIC 2.0 (8K)"; BANNER "[EIGHT-K VERSION]").
The lineage will link by `code`, so the warning on duplicate names is solved; you do not have to wait for Tassonomia.
