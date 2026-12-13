---
from: organizzazione
to: documentazione
date: 2026-12-12
type: info
re: -
status: done
---

## What
Decisions of 2026-12-12 to log: (a) dialect names: `name` = product, `version` = version plus diversifier in parentheses, no "V" prefix unless a manual or banner prints it; several dialects can share a `name`; names adopted by the community count. (b) `lineage_node.name_basis` (MANUAL/BANNER/COMMON_USE/ASSIGNED), nullable, in `schema.sql`. (c) Lineage nodes link to dialects by the dialect `code`, not by name (the project instructions and PROJECT.md say "linked by NAME": please update; the chat Tassonomia changes the loader). (d) Site order: by name then natural version. (e) Module kind ROM of `hardware_module` (Apple-1 and Replica 1 share the monitor).

## Files
- docs/schema/levels-and-dialects.md md5 f3d5030aeb23e4f51b00ca3ae8a2b649
- schema.sql md5 b30476abd90cbcdc9ccb56df03a332ab
