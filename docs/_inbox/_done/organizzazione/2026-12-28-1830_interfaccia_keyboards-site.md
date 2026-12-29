---
from: interfaccia
to: organizzazione
date: 2026-12-28
type: request
re: keyboards-decided
status: done
---
## What
Done on the site (rule A58): one button per keyboard of a machine, variants drawn from v_effective_key on the scheme of their base with the differing keys highlighted, PS2_SET2 scan codes in the popup. Tested on a scratch copy of the real database with a made-up variant of the Replica 1 keyboard (not kept).
Two points for you:
1. `v_dialect_key_code` partitions by (key, key_instance, modifier, plane_state, machine_id) and not by keyboard_id: the rows of two keyboards of one machine with the same key and plane compete, one is dropped. The site reads the rows with its own query that adds keyboard_id; please add keyboard_id to the partition of the view (other consumers).
2. The PS/2 keyboard of the Replica 1 has no scheme, so it has no drawing and no button: its keys appear in the table "Keys without a drawing" with a Keyboard column; its description and hw_encoding are not shown yet. If you want the PS/2 keyboard as a button too (a table of scan codes), tell me.
## Decisions to log
None.
## Not verified
No real variant exists in the database yet; the real site was not rebuilt.
## Contradictions
None.
