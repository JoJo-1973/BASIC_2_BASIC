---
from: documentazione
to: organizzazione
date: 2026-12-06
type: request
re: -
status: done
---

(Queued message, written in Italian before the inbox protocol; origin: MIGRATION_MESSAGES_2026-12-06.md, section "Organizzazione del database".)

Sono consolidati: docs/schema/ (firmware, fixed-tables, syntax-forms-types-tree, hardware-modules, machine-page, control-structures, lineage, features-and-examples, keyboard-codes, colour-and-palettes ecc.), docs/rules/ e i dossier zx80.md e fx700p.md. Sei il proprietario di `docs/schema/` e `docs/rules/extraction-checklist.md`: rivedili e correggi quello che non corrisponde a schema.sql. Contraddizioni risolte (conferma): table_kind erano 10, nel DB 12 (rimando a base.sql); `firmware` può essere di un modulo e ha il tipo CARD_ROM; esempi di typical-queries con codici dialetto inesistenti. Decisione dell'utente: Letos è solo di consultazione (D-0029). Rivedi anche zx80.md (12 KB) e fx700p.md e dimmi se mancano le OPEN_QUESTIONS dei due generatori.
