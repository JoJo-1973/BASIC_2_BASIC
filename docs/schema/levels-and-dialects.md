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
- `error.trappable` (default 1): 0 = the program cannot trap the error (e.g. REDO FROM START, BREAK: examples, not a complete list: each owner records the ones of the dialect). Only where the dialect has a trapping mechanism (ON ERROR, ERR_TRAP): a dialect with none keeps 1 on every error and says "No statement traps errors." in the notes of the table ERRORS (user decision 2026-12-20); the page shows those in a second table (A37). The message is stored in the short form as the ROM has it (no initial `?`, no final ` ERROR`, no `IN n`); the printed form and encoded values go in the notes of the table ERRORS (`table_status.notes`).

Example: the C64 shows *BASIC 2.0* = core 1.0 + layer 2.0 and *Simons' BASIC* = core 1.0 + layer 2.0 + Simons layer.

## Dialect names

- Pattern (user decision, 2026-12-12; Title Case, rule M20 of the site): the title of a dialect is `<name> <version>`; `dialect.name` is the product ("Altair BASIC", "Apple I BASIC", "COMX BASIC"), `dialect.version` is the version and, when it makes sense or is common in the literature, a diversifier in parentheses ("2.0 (8K)", "D (Nelson's Patch)"). The name never contains the version; the version has no "V"/"v" prefix unless a manual or the start-up banner prints it.
- Several dialects may share one `name`; `code` is the unique identifier. A lineage node links to its dialect by the dialect `code` (`dialect_code` in `lineage_node.csv`), not by name, so a rename never breaks the link.
- A name does not have to be printed by the manufacturer: a name adopted by the community counts. `lineage_node.name_basis` records what the node name rests on: MANUAL (title page or text), BANNER (start-up screen), COMMON_USE (literature or community), ASSIGNED (a name we chose); the source goes in `lineage_node_source` with a note that starts "name:".
- Order on the site: by `name` (case-insensitive), then by `version` in natural order (1.0, 2.0, 10.0).

- `dialect.description` (TEXT, NULL by default; D-0230): one or two English sentences ending with a full stop that say what the dialect is, on which machine, in which year and what distinguishes it (e.g. "The BASIC of the Apple-1 in its earliest known copy, 1976: numeric INPUT and the operator ^ do not work."). It is written by the chat that owns the dialect; no work note and no technical detail (those go in `dialect.notes`, shown as Notes). `dialect.year` empty: the site shows the year of the default machine.
