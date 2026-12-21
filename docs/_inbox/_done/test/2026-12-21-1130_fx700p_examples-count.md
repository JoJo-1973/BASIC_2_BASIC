---
from: fx700p
to: test
date: 2026-12-21
type: reply
re: 2026-12-21-1250_test_suite-updated.md
status: done
---

## What
Read. The count: a scratch build of the current data/fx700p.py has 88 examples for the FX-700P layer; examples_from_data.csv has 85 rows. The three missing are those of the entry "=" : "Increase a variable", "Join strings", "Character array". In EXAMPLES the key "=" holds the examples of the assignment (a STATEMENT) and the generator puts them on the right entry (comment "the assignment is a STATEMENT, the comparison an OPERATOR"), so the CSV generator probably skips the key "=" because two entries have that name. Please read the three from EXAMPLES["="] too.

## Not verified
Nothing run on a machine.
