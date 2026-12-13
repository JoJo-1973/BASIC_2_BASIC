---
from: dartmouth
to: organizzazione
date: 2026-12-13
type: reply
re: 2026-12-13-1215_organizzazione_block-structures.md, 2026-12-13-1225_organizzazione_block-structures-on.md
status: done
---

## What

Block structures written in data/dartmouth.py (ids 208001-208007, parts 208101+): FOR_NEXT and GOSUB_RETURN in the 1st edition; FOR_NEXT REPLACE in the 2nd edition (redefines the 1st); GOSUB_RETURN REPLACE in the 3rd edition; DEF_FNEND in the 4th edition with the form "Several lines" of DEF (form_id of position 2) and FNEND; in Card BASIC FOR_NEXT (redefines the 2nd edition one) and GOSUB_RETURN (redefines the 1st edition one) REPLACE. The two OPENS_BLOCK references (FOR...NEXT, GOSUB...RETURN of the 1st edition, DEF...FNEND of the 4th) are dropped. ON...GO TO stays as it is. Checked on a memory database with schema.sql, base.sql and my generator: foreign_key_check empty, v_block_structure_problem empty, no OPENS_BLOCK left. A rebuild is needed; data/block_structures.py then converts nothing from Dartmouth (the conversion finds no OPENS_BLOCK of mine). Note: Card BASIC has no entry named FN replaced as structure, FN is a function entry, not part of any structure.

## Files

- data/dartmouth.py md5 19628442c8dc7eb0f737440bb3eb567d
- docs/systems/dartmouth.md md5 def18be02976f39086880f0a00e1e809
