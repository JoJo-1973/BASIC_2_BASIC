---
owner: chat "Organizzazione del database" (consolidated by "Documentazione" 2026-12-06)
scope: hardware modules (expansion units, cards, cartridges, devices), their dependencies, dialects as families, firmware access; columns are in schema.sql
status: stable
last_review: 2026-12-27
cap: 15 KB
---

# Hardware modules and dialects as families

For machines with expansion units, cards, cartridges or connectable devices (COMX-35 box and cards; also Spectrum Interface 1 and Microdrive, BBC extra ROMs, C64 cartridges and drive, TRS-80 expansion interface, Apple II cards).

## Tables

- `hardware_module` (code, name, kind EXPANSION_UNIT / CARD / CARTRIDGE / ROM_REPLACEMENT / EXTERNAL_DEVICE / ROM, `hardware_id` read from the hardware, description, evidence, `source_id`, page, notes): what the module is, not a machine; the same module (the 1541 drive) can serve several machines. A module with no layer and no firmware is still a module.
- `machine_hardware_module` (machine, module): `connection` SLOT (in a slot of another module: `connects_to_id` mandatory) / PORT / BUS / BUILT_IN (no slot, no host), `port`, `slot`, `connects_to_id`, notes. The host must be installed on the same machine (composite foreign key): insert the unit before its cards.
- `layer.hardware_module_id`: the layer is the effect on the language of that module (NULL = not a module's). A module can have no layer, a layer no module.
- `layer_relation` (layer, other layer, kind REQUIRES / SUPERSEDES, notes): REQUIRES = works only if the other layer is present (DOS, 80 columns and printer REQUIRE the box); SUPERSEDES = replaces the other where they overlap (Superboard: the ROM of the box and the BASIC ROM). A dependency on a version goes in `notes`. CONFLICTS is not in the schema until a real case exists. The stack stays ordered by `dialect_layer.position`; the relation documents it and the site uses it to warn.
- `machine_peripheral.hardware_module_id` (optional): the module that provides the peripheral; it must be installed on that machine (trigger). View `v_machine_module` (machine, module, kind, hardware id, connection, port, slot, host, layer, firmware) feeds the machine page.
- Modules are referenced by `code` (subselect), not by number: one chat can create a module and another use it. Ids of modules created by a chat are in that chat's block (COMX: 500000; `rules/id-blocks.md`).

- **Evidence**: `machine_hardware_module` (how a module is connected: connection, slot, port) and `machine_dialect` (medium, default dialect) carry `evidence` (MANUAL / TESTED / INFERRED, never NULL once the owner has filled it; see the paragraph "Evidence" of `docs/rules/project-rules.md`), like `hardware_module` and `machine` (user decision 2026-12-27).

## Dialects are families

- `dialect_layer.presence`: `REQUIRED` / `OPTIONAL`; an OPTIONAL layer holds only if its module is installed. **A dialect is a family; never one dialect per subset of modules.** An OPTIONAL layer should only ADD; what it replaces or removes (an item with `operation` other than `ADD`, or one that takes the place of an item of a lower layer of the same dialect) is listed by `v_dialect_conditional_item` and the site shows both behaviours. `v_dialect_entry` has the column `presence`; the other `v_dialect_*` views rebuild the dialect with all its layers.

## Firmware of a module

- **One firmware for several machines** (2026-12-12, request of the Apple I chat: Apple-1 and Replica 1 carry the same monitor ROM): a `hardware_module` of kind `ROM` (the ROM the machines carry unchanged), installed on each machine with `connection` BUILT_IN in `machine_hardware_module`, and the firmware with `hardware_module_id` and no `machine_id`. Commands, parameters, states and syntax trees are written once; `v_action_cover` and `v_equivalence` follow the machines through `machine_hardware_module`. A difference of one machine goes in the `notes` of its `machine_hardware_module` row.

- `firmware.machine_id` is optional, with `firmware.hardware_module_id`; at least one is required (CHECK). A firmware with only the module belongs to every machine that uses it (`v_action_cover` and `v_equivalence` follow `machine_hardware_module`). With both, the module must be installed on that machine (trigger). `firmware.kind` has `CARD_ROM` for a card ROM. The DOS of a drive is a firmware (`OPERATING_SYSTEM`) of the drive module; its commands are `firmware_command`. A card without a command line has description, `rom_range` and hardware id; its entry points are `firmware_command` rows (one per routine) with their `firmware_access` rows (how each is called), and it has no `parse_mode`.
- Ways to reach a firmware's routines (`firmware_access`, `v_firmware_alias`): `firmware.md`.

## Taxonomy

- Only the nodes where the language changes are in the tree; modules and dependencies are non-genealogical relations read from `hardware_module` and `layer_relation`.
- A lineage node is linked to a dialect by `dialect.code` (`dialect_code`, column 11 of `data/sources/lineage/lineage_node.csv`, separator `;`) and `lineage.sql` aborts if the code matches no dialect. 17 nodes are linked (V1.04 of the COMX included): Dartmouth editions 1-4 and Card BASIC, the four Apple I nodes, ZX80, FX-700P, Altair 1.0 and 2.0, and the three COMX nodes (COMX BASIC V1.00, F&M BASIC V2.00, Superboard BASIC). A rename of `dialect.name` does not touch the link; before changing or deleting a `dialect.code`, warn the Taxonomy chat (details: `docs/schema/lineage.md`).
