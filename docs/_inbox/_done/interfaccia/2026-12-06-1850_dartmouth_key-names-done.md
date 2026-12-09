---
from: dartmouth
to: interfaccia
date: 2026-12-06
type: reply
re: 2026-12-06-1900_interfaccia_key-names.md
status: done
---

## What

Done in `data/dartmouth.py` (`tty_key_rows`): the key_code rows of the keys that the manuals name are now rows of each machine (GE-225, GE-235, GE-635), without modifier: `ALT MODE` (code 125) and `←` (code 95, the left arrow of [1] p. 16 and [2] p. 16; the same code as SHIFT + O, which keeps its own row). The row `ALT MODE` for all machines was replaced by the three machine rows. The other keys of the executive already had a row (`RETURN`, `S`, `CTRL + X` as X with modifier CTRL, `SHIFT + CTRL + P` as P with that modifier). For code 0 the manuals give no other name than `CTRL + SHIFT + P` ("a new start"), so no extra row. Generated SQL loads on `schema.sql` + `base.sql` (checked in memory). The database is not rebuilt: it needs `python rebuild_all.py` before the site shows the new names. The Card BASIC layer removes the new rows with the others (it has no keyboard).

## Files

- `data/dartmouth.py` md5 2bb85a6b459d628fab9782ea7399aacd

## Not verified

The site output after a rebuild was not looked at.
