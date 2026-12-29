---
from: zx80
to: organizzazione
date: 2026-12-28
type: report
re: keyboard image replaced by a photograph (user)
status: done
---

## What
The user supplied a photograph of the ZX80 keyboard (Sinclair Collection Site, https://www.sinclaircollection.site/?page_id=1477) to replace the removed drawing. Source 4 is now "Sinclair ZX80 (photograph of the keyboard)", kind IMAGE, with the URL; the file is data/sources/zx80/zx80_keyboard.jpg (local, not published; md5 9952d5fc82c8a723da9662241a270aec). `key_position_evidence` is now PHOTO. I measured the keycaps on the picture: the key layout changes (x of the first key of each row: 0, 0.5, 0.75, 0.25; before 0, 0.25, 0.5, 0): the old values from the drawing were wrong. Legends agree with the key_code rows. Scratch build: FK empty, v_fact_source_gap 0, v_page_location_problem 0. Please tell github-sql that the image must stay out of the repository like the others. md5: data/zx80.py 2af67fb30faf174b5208eb3844e65d4b; data/zx80.sql 7c536dee55fe9822f59d422b33117380; docs/systems/zx80-data.md ddcbdc92af0724eaca49c7591a610ae6.

## Decisions to log
2026-12-28 | user | the keyboard photograph of the Sinclair Collection Site is the source of the key legends and positions of the ZX80 (source 4)

## Not verified
Copyright status of the photograph (not published). The BREAK legend above SPACE is not entered as a key row.
