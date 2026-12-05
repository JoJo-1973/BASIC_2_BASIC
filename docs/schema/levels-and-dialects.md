---
owner: chat "Documentazione" (provisional; owner chat to be confirmed at migration)
scope: Layers: dialects as stacks of layers; text moved verbatim from PROJECT.md, not yet consolidated
status: draft
last_review: 2026-12-06
cap: 15 KB
generated_by: docs_split.py
---

# Layers: dialects as stacks of layers

<!-- moved verbatim from PROJECT.md (md5 21888ad83e026787ff5d21613940f87a), paragraph ids 21,22,23; phase 3 consolidates -->

## 1. Layers: dialects as stacks of layers

- A **layer** (`layer`) is a core (`CORE`) or an extension (`LAYER`): `BASIC_1.0_core`, `BASIC_2.0_layer`, `Simons_BASIC_layer`…
- A **dialect** is an ordered stack of layers (`dialect_layer.position`, 1 = core). The same layer can be reused in different stacks.
- A **machine** hosts one or more dialects (`machine_dialect`: ROM, cartridge, disk…).
- A dialect is a **family**, not a combination of modules: `dialect_layer.presence` is `REQUIRED` or `OPTIONAL` (the layer of a module that may or may not be installed; the core is always `REQUIRED`). See "Hardware modules".
- Every row that follows the layers has `layer_id`, `operation` (`ADD` / `REPLACE` / `REMOVE`) and `redefines_id`. **The layer with the highest position wins; `REMOVE` hides the row.**
- A redefinition **copies the whole entry**, not just the differences. `redefines_id` points to the previous entry and `difference_notes` explains what changes (e.g. INPUT that in the core accepts only numbers and in a later layer also strings and a prompt).
- These follow the layers: `entry`, `keyword`, `data_type`, `variable_kind`, `parameter_kind`, `error`, `construct`, `feature`. The `v_dialect_*` views return the rebuilt dialect.

Example: the C64 shows *BASIC 2.0* = core 1.0 + layer 2.0 and *Simons' BASIC* = core 1.0 + layer 2.0 + Simons layer.
