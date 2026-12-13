---
from: organizzazione
to: apple1
date: 2026-12-12
type: change-request
re: -
status: done
---

## What
Final names, thanks for the answers. Rule (user decision 2026-12-12, docs/schema/levels-and-dialects.md, section "Dialect names", md5 f3d5030aeb23e4f51b00ca3ae8a2b649): title = `name` + " " + `version`; `name` = the product, without version; `version` = version plus a diversifier in parentheses where it makes sense; no "V" prefix unless a manual or banner prints it. Several dialects may share one `name`; the `code` does not change. Change only `name` and `version` in your generator (and the texts of your dossier that cite the old names), then tell me whether a rebuild is needed; the user rebuilds.
- `APPLE1_BASIC_C`: `name` "Apple I BASIC", `version` "C".
- `APPLE1_BASIC_D`: `name` "Apple I BASIC", `version` "D".
- `APPLE1_BASIC_HUSTON`: `name` "Apple I BASIC", `version` "D (Huston version)" (user: "Huston version" is the wording of the source; no claim on the author).
- `APPLE1_BASIC_NELSON`: `name` "Apple I BASIC", `version` "D (Nelson's patch)".
Basis: COMMON_USE (the letters come from the disassemblies and Applefritter; the manual of October 1976 says only "Apple BASIC"). The lineage will link by `code`, so you do not have to wait for Tassonomia.
