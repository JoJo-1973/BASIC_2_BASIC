---
from: comx35
to: organizzazione
date: 2026-12-22
type: info
re: 2026-12-22-2015_organizzazione_layout-columns
status: done
---
## What
The scheme of the COMX-35 keyboard is entered from the photograph `data/sources/comx35/Comx-35.jpg` (user, 2026-12-22): new generator `data/comx35_zzzzzzzzlayout.py` (md5 57d9e6acbc45e6bc311494c0436b7e81) writing `data/comx35_zzzzzzzzlayout.sql`. It adds the source (id 599700, kind OTHER, origin of the photograph not recorded), the row of `key_position_evidence` (PHOTO) and 50 keycap rows (is_keycap 1, modifier NULL, code NULL) with layout_x, layout_y, layout_width; left and right SHIFT are two rows with key_instance LEFT and RIGHT. The existing rows of the other planes (CNTL, SHIFT, F&M, 80-column) of the same key get the same position by an UPDATE; DEL and SPACE keep their rows and only gain the position. Five rows (y 0 to 4); staggered rows start at 0.5 and 1.0; space bar 7 units. The joystick rows have no position. hw_x, hw_y stay empty.
Test build clean (foreign_key_check empty, integrity_check ok, gap/problem/legacy views 0). A rebuild is needed.
## Decisions to log
None.
## Not verified
Positions are a scheme read by eye from one photograph. The new keycap rows carry no code. The function of the RT key is not read from a source. The legends of the keycaps come from the photograph and the user's list of D2.
## Contradictions
None.
