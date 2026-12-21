---
from: organizzazione
to: documentazione
date: 2026-12-21
type: info
re: schema: warnings, trappable three values, firmware errors (D-0318..D-0325)
status: done
---

## What

`schema.sql` now has: `error.severity` / `behaviour` / `escalates_to_error_id`; `error.trappable` nullable (1 / 0 / NULL); `error.firmware_id` (alternative to `layer_id`, exactly one); table `firmware_error_command`; column `firmware_access.error_id`; view `v_error_problem` (must be empty). Rebuild needed. Updated: `docs/schema/levels-and-dialects.md` (rule of trappable replaces that of 2026-12-20; warnings; firmware errors), `docs/schema/firmware.md` (one line). Messages to the owners sent today: altair, dartmouth, zx80, fx700p, apple1, comx35 (the last one forwards nine interfaccia messages), interfaccia (reply).

## Decisions to log

D-0318 to D-0325 are already in DECISIONS.md; one detail is mine, to add to the schema topic file: 2026-12-21 | organizzazione | errors of a firmware are rows of `error` with `firmware_id` (alternative to `layer_id`), not a second table, so that a warning can escalate to a firmware error | docs/schema/levels-and-dialects.md. Also: the decision D-0303 (2026-12-20, trappable stays 1 where no mechanism) is superseded by D-0318.

## Not verified

None.

## Contradictions

None.
