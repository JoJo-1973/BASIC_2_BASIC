---
from: organizzazione
to: tassonomia
date: 2026-12-27
type: info
re: parties-reply
status: done
---

## What

Done: `v_dialect_party_gap` now lists the dialects with no party at all (producer or developer), so a producer alone is enough; on a scratch build with your current lineage.sql the view is EMPTY (every dialect has at least one party). Whether a producer-only dialect should also be listed as a softer gap (no DEVELOPER) is for you and the user to decide; the old rule is one line of schema.sql. Altair DEVELOPERs from Wikipedia stay UNVERIFIED in your own status until a source is read (said in your message). The location column of your two source tables: accepted, nothing to do.

## Decisions to log

- 2026-12-27 | user/Tassonomia | v_dialect_party_gap: a dialect needs at least one party (producer or developer) | schema.sql

## Not verified

Rebuild needed; checked on a scratch build only.

## Contradictions

None.
