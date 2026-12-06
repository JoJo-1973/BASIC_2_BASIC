---
owner: chat "Organizzazione del database"
scope: Layers: dialects as stacks of layers; consolidated 2026-12-06
status: stable
last_review: 2026-12-06
cap: 15 KB
---

# Layers: dialects as stacks of layers

## 1. Layers: dialects as stacks of layers

- A **layer** (`layer`) is a core (`CORE`) or an extension (`LAYER`): `BASIC_1.0_core`, `BASIC_2.0_layer`, `Simons_BASIC_layer`…
- A **dialect** is an ordered stack of layers (`dialect_layer.position`, 1 = core). The same layer can be reused in different stacks.
- A **machine** hosts one or more dialects (`machine_dialect`: ROM, cartridge, disk…).
- A dialect is a **family**, not a combination of modules: `dialect_layer.presence` is `REQUIRED` or `OPTIONAL` (the layer of a module that may or may not be installed; the core is always `REQUIRED`). See `hardware-modules.md` (modules, `layer_relation`, `v_dialect_conditional_item`).
- Every row that follows the layers has `layer_id`, `operation` (`ADD` / `REPLACE` / `REMOVE`) and `redefines_id`. **The layer with the highest position wins; `REMOVE` hides the row.**
- A redefinition **copies the whole entry**, not just the differences. `redefines_id` points to the previous entry and `difference_notes` explains what changes (e.g. INPUT that in the core accepts only numbers and in a later layer also strings and a prompt).
- These follow the layers: `entry`, `keyword`, `data_type`, `variable_kind`, `parameter_kind`, `error`, `construct`, `feature`. The `v_dialect_*` views return the rebuilt dialect.

Example: the C64 shows *BASIC 2.0* = core 1.0 + layer 2.0 and *Simons' BASIC* = core 1.0 + layer 2.0 + Simons layer.
