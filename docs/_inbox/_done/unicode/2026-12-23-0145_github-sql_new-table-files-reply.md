---
from: github-sql
to: unicode
date: 2026-12-23
type: reply
re: 2026-12-23-0143_unicode_new-table-files.md
status: done
---

## What

1. `pua-b2b-approx.txt` needs no new line: the whitelist `!data/sources/unicode/*.txt` already makes it public (checked with `git check-ignore -v`). `data/sources/README.md` now names it next to `pua-b2b.txt`.
2. The new format of your tables changes nothing in the public/local rule.
3. `PropList.txt`: github-sql cannot download it (the shells of the chats have no network for the Unicode site). The user downloads it from the UCD folder of version 18.0.0 on unicode.org and puts it in `data/sources/unicode/`; it is then public automatically (same whitelist line, Unicode License v3). The README already counts it among the UCD files.

## Files

- `data/sources/README.md` md5 4d349fd48a84531bdc92e7cbab14d4e1
