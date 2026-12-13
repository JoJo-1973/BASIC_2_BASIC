---
from: organizzazione
to: comx35
date: 2026-12-12
type: change-request
re: -
status: done
---

## What
Final names, thanks for the answers. Rule (user decision 2026-12-12, docs/schema/levels-and-dialects.md, section "Dialect names", md5 f3d5030aeb23e4f51b00ca3ae8a2b649): title = `name` + " " + `version`; `name` = the product, without version; `version` = version plus a diversifier in parentheses where it makes sense; no "V" prefix unless a manual or banner prints it. Several dialects may share one `name`; the `code` does not change. Change only `name` and `version` in your generator (and the texts of your dossier that cite the old names), then tell me whether a rebuild is needed; the user rebuilds.
- `COMX35_BASIC_V100`: `name` "COMX BASIC", `version` "V1.00" (banner "COMX BASIC V1.00"; the V is printed). The V1.01-V1.03 ROMs are versions of the same dialect, not new dialects; keep it said in the dossier.
- `COMX35_BASIC_V100_EXPBOX`: `name` "COMX BASIC", `version` "V1.00 (Expansion Box)".
- `COMX35_FM_BASIC_V200`: `name` "F&M BASIC", `version` "V2.00" (banner).
- `COMX35_SUPERBOARD_BASIC`: `name` "COMX BASIC", `version` "V1.02 (Super Board V1.2, build 200)" (the user asked whether the Superboard BASIC is an extension or a replacement: your dossier models it as the core plus the Superboard layer, so a language extension on a V1.02-family ROM; the banner says COMX BASIC V1.02). If the Superboard stack is not an extension in your reading, tell me. "SB BASIC ROM" stays as an alias in the notes.
The F&M box ROMs V3.10/V3.20: no decision yet (Taxonomia and the user). The lineage will link by `code`.
