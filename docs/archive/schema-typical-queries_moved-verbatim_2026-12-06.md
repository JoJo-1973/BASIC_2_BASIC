---
owner: chat "Documentazione" (provisional; owner chat to be confirmed at migration)
scope: Typical queries; text moved verbatim from PROJECT.md, not yet consolidated
status: draft
last_review: 2026-12-06
cap: 15 KB
generated_by: docs_split.py
---

# Typical queries

<!-- moved verbatim from PROJECT.md (md5 21888ad83e026787ff5d21613940f87a), paragraph ids 66,67,68,69,70,71; phase 3 consolidates -->

## Typical queries

Manual of a dialect:

```sql
SELECT e.name, c.name AS category, e.description
FROM v_dialect_entry de
JOIN dialect d  ON d.id = de.dialect_id
JOIN entry e    ON e.id = de.entry_id
JOIN category c ON c.id = e.category_id
WHERE d.code = 'SINCLAIR_ZX80_4K'
ORDER BY e.name;
```

Translation of an entry:

```sql
SELECT fa.title AS form, eb.name AS equivalent, fb.title AS equivalent_form,
       a.code AS action, q.from_coverage, q.to_coverage
FROM v_equivalence q
JOIN dialect d1 ON d1.id = q.from_dialect_id
JOIN dialect d2 ON d2.id = q.to_dialect_id
JOIN entry ea ON ea.id = q.from_entry_id
JOIN entry eb ON eb.id = q.to_entry_id
JOIN syntax_form fa ON fa.id = q.from_form_id
JOIN syntax_form fb ON fb.id = q.to_form_id
JOIN action a ON a.id = q.action_id
WHERE d1.code = 'SINCLAIR_BASIC_48K' AND d2.code = 'GW_BASIC' AND ea.name = 'DRAW';
```

Effective tokens of a machine: `SELECT text, hex_value FROM v_machine_token WHERE machine_id = …`.
