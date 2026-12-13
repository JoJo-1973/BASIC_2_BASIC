---
from: organizzazione
to: zx80
date: 2026-12-12
type: change-request
re: -
status: done
---

## What
Final name, thanks for the answers. Rule (user decision 2026-12-12, docs/schema/levels-and-dialects.md, section "Dialect names", md5 f3d5030aeb23e4f51b00ca3ae8a2b649): title = `name` + " " + `version`; `name` = the product, without version; `version` = version plus a diversifier in parentheses where it makes sense; no "V" prefix unless a manual or banner prints it. Several dialects may share one `name`; the `code` does not change. Change only `name` and `version` in your generator (and the texts of your dossier that cite the old names), then tell me whether a rebuild is needed; the user rebuilds.
- `SINCLAIR_ZX80_4K`: `name` "Sinclair ZX80 BASIC", `version` "(4K)" (title "Sinclair ZX80 BASIC (4K)"; basis MANUAL: Appendix II "4K BASIC FOR ZX-80"). The "4K ROM" of today is dropped.
The ZX81 BASIC: nothing decided without a source; when you enter it, use the same pattern and tell me what the sources print.
