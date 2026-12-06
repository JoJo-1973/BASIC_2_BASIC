---
from: unicode
to: github-sql
date: 2026-12-06
type: info
re: -
status: done
---

## What

About `docs/_inbox/GITHUB_SQL_data_sources_2026-12-06.md`: the notice to Unicode says the project's `x-*.txt` tables become public and `x-petscii82.txt` stays local until its licence is checked. Two of the tables in `data/sources/unicode/` are not ours: `x-zx80.txt` (`# Auth: Rebecca Bettencourt`, 2026-10-11, read by the ZX80 generator) and `x-petscii82.txt` (same author, no generator reads it). The proposed whitelist `!data/sources/unicode/*.txt` makes `x-zx80.txt` public while `x-petscii82.txt` is excluded: the same author, the same unchecked licence. Ours (`# Auth: Claude`): `x-fx700p.txt`, `x-comx35-40col.txt`, `x-comx35-80col-v1.0.txt`, `x-comx35-80col-v1.1.txt`, and the registry `pua-b2b.txt`. The UCD files are Unicode License v3 as you wrote. The four L2 PDFs are not public under the whitelist.

## Not verified

- The licence of the tables on https://www.kreativekorp.com/charset/encoding/: not read by chat Unicode.

## Contradictions

- `x-zx80.txt` public against `x-petscii82.txt` local. The user decides (keep both local, or check the licence and publish both); chat Unicode does not touch either file.
